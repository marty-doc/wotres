# gui.server_events

- **Source:** REPL
- **Source Status:** CONFIRMED
- **Topic:** Client-Server Communication
- **Identifier:** REPL://module/gui.server_events
- **Objects:** 194
- **Updated:** 2026-12-02 11:16:00

## Objects

### gui.server_events

- Type: module
- Evidence Levels: CONFIRMED

**Representation:**

scripts/client/gui/server_events/__init__.pyc

**Attributes and Metadata (JSON):**

{
  "attribute_count": 40, 
  "attribute_names": [
    "EventsCache", 
    "IBattleMattersController", 
    "IEventsCache", 
    "_EventsCache", 
    "anniversary_helper", 
    "awards", 
    "awards_formatters", 
    "battle_royale_formatters", 
    "bonuses", 
    "bonuses_wot_plus", 
    "caches", 
    "cond_formatters", 
    "conditions", 
    "daily_quests", 
    "event_items", 
    "events_constants", 
    "events_dispatcher", 
    "events_helpers", 
    "finders", 
    "formatters", 
    "getBattleMattersController", 
    "getServerEventsConfig", 
    "modifiers", 
    "parsers", 
    "personal_missions_cache", 
    "personal_missions_navigation", 
    "personal_progress", 
    "pm_constants", 
    "prefetcher", 
    "recruit_helper", 
    "settings", 
    "weekly_quests"
  ]
}

**Additional Topics:** Equipment and Consumables, Events and Handlers, User Interface

### gui.server_events.IBattleMattersController

- Type: class
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "attribute_count": 43, 
  "attribute_names": [
    "fini", 
    "getBattleMattersQuests", 
    "getCompensationBattleMattersQuests", 
    "getCompletedBattleMattersQuests", 
    "getCompletedBattleMattersQuestsCount", 
    "getCountBattleMattersQuests", 
    "getCurrentQuest", 
    "getDelayedRewardCurrencyToken", 
    "getDelayedRewardToken", 
    "getFinalQuest", 
    "getIntermediateQuests", 
    "getNotCompletedBattleMattersQuests", 
    "getQuestByIdx", 
    "getQuestProgress", 
    "getQuestsWithDelayedReward", 
    "getRegularBattleMattersQuests", 
    "getSelectedVehicle", 
    "hasAccessToken", 
    "hasDelayedRewards", 
    "hasDelayedRewardsInQuest", 
    "hasLinkedIntermediateQuest", 
    "init", 
    "isActive", 
    "isBattleMattersQuest", 
    "isBattleMattersQuestID", 
    "isCompensationBattleMattersQuest", 
    "isCompensationBattleMattersQuestID", 
    "isEnabled", 
    "isFinalQuest", 
    "isFinished", 
    "isIntermediateBattleMattersQuest", 
    "isIntermediateBattleMattersQuestID", 
    "isPaused", 
    "isRegularBattleMattersQuest", 
    "isRegularBattleMattersQuestID", 
    "onFinish", 
    "onStateChanged", 
    "progressWatcher", 
    "showAwardView"
  ], 
  "bases": [
    "__builtin__.object"
  ]
}

**Additional Topics:** Battle Logic, Entities and Components, Equipment and Consumables, Events and Handlers

### gui.server_events.IBattleMattersController.fini

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.server_events.IBattleMattersController"
}

**Additional Topics:** Battle Logic, Entities and Components, Equipment and Consumables, Events and Handlers

### gui.server_events.IBattleMattersController.getBattleMattersQuests

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.server_events.IBattleMattersController"
}

**Additional Topics:** Battle Logic, Entities and Components, Equipment and Consumables, Events and Handlers

### gui.server_events.IBattleMattersController.getCompensationBattleMattersQuests

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.server_events.IBattleMattersController"
}

**Additional Topics:** Battle Logic, Entities and Components, Equipment and Consumables, Events and Handlers

### gui.server_events.IBattleMattersController.getCompletedBattleMattersQuests

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.server_events.IBattleMattersController"
}

**Additional Topics:** Battle Logic, Entities and Components, Equipment and Consumables, Events and Handlers

### gui.server_events.IBattleMattersController.getCompletedBattleMattersQuestsCount

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.server_events.IBattleMattersController"
}

**Additional Topics:** Battle Logic, Entities and Components, Equipment and Consumables, Events and Handlers

### gui.server_events.IBattleMattersController.getCountBattleMattersQuests

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.server_events.IBattleMattersController"
}

**Additional Topics:** Battle Logic, Entities and Components, Equipment and Consumables, Events and Handlers

### gui.server_events.IBattleMattersController.getCurrentQuest

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.server_events.IBattleMattersController"
}

**Additional Topics:** Battle Logic, Entities and Components, Equipment and Consumables, Events and Handlers

### gui.server_events.IBattleMattersController.getDelayedRewardCurrencyToken

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.server_events.IBattleMattersController"
}

**Additional Topics:** Progression and Economy, Battle Logic, Entities and Components, Equipment and Consumables

### gui.server_events.IBattleMattersController.getDelayedRewardToken

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.server_events.IBattleMattersController"
}

**Additional Topics:** Battle Logic, Entities and Components, Equipment and Consumables, Events and Handlers

### gui.server_events.IBattleMattersController.getFinalQuest

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.server_events.IBattleMattersController"
}

**Additional Topics:** Battle Logic, Entities and Components, Equipment and Consumables, Events and Handlers

### gui.server_events.IBattleMattersController.getIntermediateQuests

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.server_events.IBattleMattersController"
}

**Additional Topics:** Battle Logic, Entities and Components, Equipment and Consumables, Events and Handlers

### gui.server_events.IBattleMattersController.getNotCompletedBattleMattersQuests

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.server_events.IBattleMattersController"
}

**Additional Topics:** Battle Logic, Entities and Components, Equipment and Consumables, Events and Handlers

### gui.server_events.IBattleMattersController.getQuestByIdx

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, questIdx)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.server_events.IBattleMattersController"
}

**Additional Topics:** Battle Logic, Entities and Components, Equipment and Consumables, Events and Handlers

### gui.server_events.IBattleMattersController.getQuestProgress

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, quest)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.server_events.IBattleMattersController"
}

**Additional Topics:** Battle Logic, Entities and Components, Equipment and Consumables, Events and Handlers

### gui.server_events.IBattleMattersController.getQuestsWithDelayedReward

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.server_events.IBattleMattersController"
}

**Additional Topics:** Battle Logic, Entities and Components, Equipment and Consumables, Events and Handlers

### gui.server_events.IBattleMattersController.getRegularBattleMattersQuests

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.server_events.IBattleMattersController"
}

**Additional Topics:** Battle Logic, Entities and Components, Equipment and Consumables, Events and Handlers

### gui.server_events.IBattleMattersController.getSelectedVehicle

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.server_events.IBattleMattersController"
}

**Additional Topics:** Battle Logic, Entities and Components, Equipment and Consumables, Events and Handlers

### gui.server_events.IBattleMattersController.hasAccessToken

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.server_events.IBattleMattersController"
}

**Additional Topics:** Battle Logic, Entities and Components, Equipment and Consumables, Events and Handlers

### gui.server_events.IBattleMattersController.hasDelayedRewards

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.server_events.IBattleMattersController"
}

**Additional Topics:** Battle Logic, Entities and Components, Equipment and Consumables, Events and Handlers

### gui.server_events.IBattleMattersController.hasDelayedRewardsInQuest

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, quest)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.server_events.IBattleMattersController"
}

**Additional Topics:** Battle Logic, Entities and Components, Equipment and Consumables, Events and Handlers

### gui.server_events.IBattleMattersController.hasLinkedIntermediateQuest

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, quest)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.server_events.IBattleMattersController"
}

**Additional Topics:** Battle Logic, Entities and Components, Equipment and Consumables, Events and Handlers

### gui.server_events.IBattleMattersController.init

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.server_events.IBattleMattersController"
}

**Additional Topics:** Battle Logic, Entities and Components, Equipment and Consumables, Events and Handlers

### gui.server_events.IBattleMattersController.isActive

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.server_events.IBattleMattersController"
}

**Additional Topics:** Battle Logic, Entities and Components, Equipment and Consumables, Events and Handlers

### gui.server_events.IBattleMattersController.isBattleMattersQuest

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (quest)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.server_events.IBattleMattersController"
}

**Additional Topics:** Battle Logic, Entities and Components, Equipment and Consumables, Events and Handlers

### gui.server_events.IBattleMattersController.isBattleMattersQuestID

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (questID)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.server_events.IBattleMattersController"
}

**Additional Topics:** Battle Logic, Entities and Components, Equipment and Consumables, Events and Handlers

### gui.server_events.IBattleMattersController.isCompensationBattleMattersQuest

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (quest)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.server_events.IBattleMattersController"
}

**Additional Topics:** Battle Logic, Entities and Components, Equipment and Consumables, Events and Handlers

### gui.server_events.IBattleMattersController.isCompensationBattleMattersQuestID

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (questID)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.server_events.IBattleMattersController"
}

**Additional Topics:** Battle Logic, Entities and Components, Equipment and Consumables, Events and Handlers

### gui.server_events.IBattleMattersController.isEnabled

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.server_events.IBattleMattersController"
}

**Additional Topics:** Battle Logic, Entities and Components, Equipment and Consumables, Events and Handlers

### gui.server_events.IBattleMattersController.isFinalQuest

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, quest)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.server_events.IBattleMattersController"
}

**Additional Topics:** Battle Logic, Entities and Components, Equipment and Consumables, Events and Handlers

### gui.server_events.IBattleMattersController.isFinished

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.server_events.IBattleMattersController"
}

**Additional Topics:** Battle Logic, Entities and Components, Equipment and Consumables, Events and Handlers

### gui.server_events.IBattleMattersController.isIntermediateBattleMattersQuest

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (quest)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.server_events.IBattleMattersController"
}

**Additional Topics:** Battle Logic, Entities and Components, Equipment and Consumables, Events and Handlers

### gui.server_events.IBattleMattersController.isIntermediateBattleMattersQuestID

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (questID)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.server_events.IBattleMattersController"
}

**Additional Topics:** Battle Logic, Entities and Components, Equipment and Consumables, Events and Handlers

### gui.server_events.IBattleMattersController.isPaused

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.server_events.IBattleMattersController"
}

**Additional Topics:** Battle Logic, Entities and Components, Equipment and Consumables, Events and Handlers

### gui.server_events.IBattleMattersController.isRegularBattleMattersQuest

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (quest)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.server_events.IBattleMattersController"
}

**Additional Topics:** Battle Logic, Entities and Components, Equipment and Consumables, Events and Handlers

### gui.server_events.IBattleMattersController.isRegularBattleMattersQuestID

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (questID)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.server_events.IBattleMattersController"
}

**Additional Topics:** Battle Logic, Entities and Components, Equipment and Consumables, Events and Handlers

### gui.server_events.IBattleMattersController.progressWatcher

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.server_events.IBattleMattersController"
}

**Additional Topics:** Battle Logic, Entities and Components, Equipment and Consumables, Events and Handlers

### gui.server_events.IBattleMattersController.showAwardView

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.server_events.IBattleMattersController"
}

**Additional Topics:** User Interface, Battle Logic, Entities and Components, Equipment and Consumables

### gui.server_events.IEventsCache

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

**Additional Topics:** Equipment and Consumables, Events and Handlers, User Interface

### gui.server_events.IEventsCache.clear

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.server_events.IEventsCache"
}

**Additional Topics:** Equipment and Consumables, Events and Handlers, User Interface

### gui.server_events.IEventsCache.dailyQuests

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.server_events.IEventsCache"
}

**Additional Topics:** Equipment and Consumables, Events and Handlers, User Interface, Missions and Objectives

### gui.server_events.IEventsCache.fini

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.server_events.IEventsCache"
}

**Additional Topics:** Equipment and Consumables, Events and Handlers, User Interface

### gui.server_events.IEventsCache.getActionEntities

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.server_events.IEventsCache"
}

**Additional Topics:** Equipment and Consumables, Events and Handlers, User Interface

### gui.server_events.IEventsCache.getActions

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.server_events.IEventsCache"
}

**Additional Topics:** Equipment and Consumables, Events and Handlers, User Interface

### gui.server_events.IEventsCache.getActiveQuests

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.server_events.IEventsCache"
}

**Additional Topics:** Equipment and Consumables, Events and Handlers, User Interface, Missions and Objectives

### gui.server_events.IEventsCache.getAdvisableQuests

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.server_events.IEventsCache"
}

**Additional Topics:** Equipment and Consumables, Events and Handlers, User Interface, Missions and Objectives

### gui.server_events.IEventsCache.getAffectedAction

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, item)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.server_events.IEventsCache"
}

**Additional Topics:** Equipment and Consumables, Events and Handlers, User Interface

### gui.server_events.IEventsCache.getAllEvents

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.server_events.IEventsCache"
}

**Additional Topics:** Equipment and Consumables, Events and Handlers, User Interface

### gui.server_events.IEventsCache.getAllQuests

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.server_events.IEventsCache"
}

**Additional Topics:** Equipment and Consumables, Events and Handlers, User Interface, Missions and Objectives

### gui.server_events.IEventsCache.getAnnouncedActions

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.server_events.IEventsCache"
}

**Additional Topics:** Equipment and Consumables, Events and Handlers, User Interface

### gui.server_events.IEventsCache.getBalancedSquadBounds

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.server_events.IEventsCache"
}

**Additional Topics:** Equipment and Consumables, Events and Handlers, User Interface

### gui.server_events.IEventsCache.getBattleQuests

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.server_events.IEventsCache"
}

**Additional Topics:** Battle Logic, Equipment and Consumables, Events and Handlers, User Interface

### gui.server_events.IEventsCache.getBoosterAction

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.server_events.IEventsCache"
}

**Additional Topics:** Equipment and Consumables, Events and Handlers, User Interface

### gui.server_events.IEventsCache.getCompensation

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, tokenID)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.server_events.IEventsCache"
}

**Additional Topics:** Equipment and Consumables, Events and Handlers, User Interface

### gui.server_events.IEventsCache.getCurrentEvents

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.server_events.IEventsCache"
}

**Additional Topics:** Equipment and Consumables, Events and Handlers, User Interface

### gui.server_events.IEventsCache.getDailyEpicQuest

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.server_events.IEventsCache"
}

**Additional Topics:** Equipment and Consumables, Events and Handlers, User Interface, Missions and Objectives

### gui.server_events.IEventsCache.getDailyQuests

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.server_events.IEventsCache"
}

**Additional Topics:** Equipment and Consumables, Events and Handlers, User Interface, Missions and Objectives

### gui.server_events.IEventsCache.getEconomicsAction

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, name)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.server_events.IEventsCache"
}

**Additional Topics:** Equipment and Consumables, Events and Handlers, User Interface

### gui.server_events.IEventsCache.getEvents

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.server_events.IEventsCache"
}

**Additional Topics:** Equipment and Consumables, Events and Handlers, User Interface

### gui.server_events.IEventsCache.getFutureEvents

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.server_events.IEventsCache"
}

**Additional Topics:** Equipment and Consumables, Events and Handlers, User Interface

### gui.server_events.IEventsCache.getGroups

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.server_events.IEventsCache"
}

**Additional Topics:** Equipment and Consumables, Events and Handlers, User Interface

### gui.server_events.IEventsCache.getHiddenQuests

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.server_events.IEventsCache"
}

**Additional Topics:** Equipment and Consumables, Events and Handlers, User Interface, Missions and Objectives

### gui.server_events.IEventsCache.getItemAction

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.server_events.IEventsCache"
}

**Additional Topics:** Equipment and Consumables, Events and Handlers, User Interface

### gui.server_events.IEventsCache.getLobbyHeaderTabCounter

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.server_events.IEventsCache"
}

**Additional Topics:** Statistics and Analytics, Equipment and Consumables, Events and Handlers, User Interface

### gui.server_events.IEventsCache.getLockedPersonalMissions

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.server_events.IEventsCache"
}

**Additional Topics:** Missions and Objectives, Equipment and Consumables, Events and Handlers, User Interface

### gui.server_events.IEventsCache.getLockedQuestTypes

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, branch)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.server_events.IEventsCache"
}

**Additional Topics:** Equipment and Consumables, Events and Handlers, User Interface, Missions and Objectives

### gui.server_events.IEventsCache.getMotiveQuests

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.server_events.IEventsCache"
}

**Additional Topics:** Equipment and Consumables, Events and Handlers, User Interface, Missions and Objectives

### gui.server_events.IEventsCache.getPersonalMissions

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.server_events.IEventsCache"
}

**Additional Topics:** Missions and Objectives, Equipment and Consumables, Events and Handlers, User Interface

### gui.server_events.IEventsCache.getPremiumQuests

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.server_events.IEventsCache"
}

**Additional Topics:** Equipment and Consumables, Events and Handlers, User Interface, Missions and Objectives

### gui.server_events.IEventsCache.getProgressiveReward

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.server_events.IEventsCache"
}

**Additional Topics:** Equipment and Consumables, Events and Handlers, User Interface, Progression and Economy

### gui.server_events.IEventsCache.getQuestByID

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, qID)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.server_events.IEventsCache"
}

**Additional Topics:** Equipment and Consumables, Events and Handlers, User Interface, Missions and Objectives

### gui.server_events.IEventsCache.getQuests

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.server_events.IEventsCache"
}

**Additional Topics:** Equipment and Consumables, Events and Handlers, User Interface, Missions and Objectives

### gui.server_events.IEventsCache.getQuestsByIDs

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, qIDs)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.server_events.IEventsCache"
}

**Additional Topics:** Equipment and Consumables, Events and Handlers, User Interface, Missions and Objectives

### gui.server_events.IEventsCache.getQuestsByTokenBonus

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, token)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.server_events.IEventsCache"
}

**Additional Topics:** Equipment and Consumables, Events and Handlers, User Interface, Missions and Objectives

### gui.server_events.IEventsCache.getQuestsByTokenRequirement

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, token)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.server_events.IEventsCache"
}

**Additional Topics:** Equipment and Consumables, Events and Handlers, User Interface, Missions and Objectives

### gui.server_events.IEventsCache.getQuestsDossierBonuses

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.server_events.IEventsCache"
}

**Additional Topics:** Equipment and Consumables, Events and Handlers, User Interface, Missions and Objectives

### gui.server_events.IEventsCache.getRankedQuests

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.server_events.IEventsCache"
}

**Additional Topics:** Battle Modes and Scenarios, Equipment and Consumables, Events and Handlers, User Interface

### gui.server_events.IEventsCache.getRentAction

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, item, rentPackage)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.server_events.IEventsCache"
}

**Additional Topics:** Equipment and Consumables, Events and Handlers, User Interface

### gui.server_events.IEventsCache.getSquadBonusLevelDistance

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.server_events.IEventsCache"
}

**Additional Topics:** Equipment and Consumables, Events and Handlers, User Interface

### gui.server_events.IEventsCache.getSquadPenaltyLevelDistance

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.server_events.IEventsCache"
}

**Additional Topics:** Equipment and Consumables, Events and Handlers, User Interface

### gui.server_events.IEventsCache.getSquadXPFactor

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.server_events.IEventsCache"
}

**Additional Topics:** Equipment and Consumables, Events and Handlers, User Interface

### gui.server_events.IEventsCache.getSquadZeroBonuses

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.server_events.IEventsCache"
}

**Additional Topics:** Equipment and Consumables, Events and Handlers, User Interface

### gui.server_events.IEventsCache.getUngroupedBasicQuestByID

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, qID)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.server_events.IEventsCache"
}

**Additional Topics:** Equipment and Consumables, Events and Handlers, User Interface, Missions and Objectives

### gui.server_events.IEventsCache.getWeeklyQuests

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.server_events.IEventsCache"
}

**Additional Topics:** Equipment and Consumables, Events and Handlers, User Interface, Missions and Objectives

### gui.server_events.IEventsCache.hasQuestDelayedRewards

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, questID)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.server_events.IEventsCache"
}

**Additional Topics:** Equipment and Consumables, Events and Handlers, User Interface, Missions and Objectives

### gui.server_events.IEventsCache.init

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.server_events.IEventsCache"
}

**Additional Topics:** Equipment and Consumables, Events and Handlers, User Interface

### gui.server_events.IEventsCache.isBalancedSquadEnabled

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.server_events.IEventsCache"
}

**Additional Topics:** Equipment and Consumables, Events and Handlers, User Interface

### gui.server_events.IEventsCache.isSquadXpFactorsEnabled

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.server_events.IEventsCache"
}

**Additional Topics:** Equipment and Consumables, Events and Handlers, User Interface

### gui.server_events.IEventsCache.isStarted

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.server_events.IEventsCache"
}

**Additional Topics:** Equipment and Consumables, Events and Handlers, User Interface

### gui.server_events.IEventsCache.prefetcher

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.server_events.IEventsCache"
}

**Additional Topics:** Equipment and Consumables, Events and Handlers, User Interface

### gui.server_events.IEventsCache.questsProgress

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.server_events.IEventsCache"
}

**Additional Topics:** Equipment and Consumables, Events and Handlers, User Interface, Missions and Objectives

### gui.server_events.IEventsCache.start

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.server_events.IEventsCache"
}

**Additional Topics:** Equipment and Consumables, Events and Handlers, User Interface

### gui.server_events.IEventsCache.stop

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.server_events.IEventsCache"
}

**Additional Topics:** Equipment and Consumables, Events and Handlers, User Interface

### gui.server_events.IEventsCache.update

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.server_events.IEventsCache"
}

**Additional Topics:** Equipment and Consumables, Events and Handlers, User Interface

### gui.server_events.IEventsCache.waitForSync

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.server_events.IEventsCache"
}

**Additional Topics:** Equipment and Consumables, Events and Handlers, User Interface

### gui.server_events._EventsCache

- Type: class
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "attribute_count": 105, 
  "attribute_names": [
    "USER_QUESTS", 
    "_EventsCache__battleRoyaleController", 
    "_EventsCache__clearCache", 
    "_EventsCache__clearInvalidateCallback", 
    "_EventsCache__clearQuestsItemsCache", 
    "_EventsCache__convertQuests2actions", 
    "_EventsCache__epicController", 
    "_EventsCache__getActionsData", 
    "_EventsCache__getActionsEntitiesData", 
    "_EventsCache__getAnnouncedActions", 
    "_EventsCache__getCommonQuestsIterator", 
    "_EventsCache__getDailyQuestsData", 
    "_EventsCache__getDailyQuestsIterator", 
    "_EventsCache__getEventsData", 
    "_EventsCache__getPersonalMissionsHiddenQuests", 
    "_EventsCache__getPersonalQuestsData", 
    "_EventsCache__getQuestsData", 
    "_EventsCache__getUnitData", 
    "_EventsCache__getUnitRestrictions", 
    "_EventsCache__getUnitXpFactors", 
    "_EventsCache__getWeeklyQuestsData", 
    "_EventsCache__getWeeklyQuestsIterator", 
    "_EventsCache__invalidateCompensations", 
    "_EventsCache__invalidateData", 
    "_EventsCache__loadInvalidateCallback", 
    "_EventsCache__onDailyQuestsInfoChange", 
    "_EventsCache__onInvalidateNearestQuests", 
    "_EventsCache__onLockedQuestsChanged", 
    "_EventsCache__onServerSettingsChange", 
    "_EventsCache__onWeeklyQuestsInfoChange", 
    "_EventsCache__syncActionsWithQuests", 
    "_getActions", 
    "_getActionsGroups", 
    "_getCachedQuest", 
    "_getDailyQuests", 
    "_getQuests", 
    "_getQuestsGroups", 
    "_makeAction", 
    "_makeQuest", 
    "_makeQuestsRelations", 
    "battle_matters", 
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
    "lobbyContext", 
    "prefetcher", 
    "questsProgress", 
    "rankedController", 
    "rareAchievesCache", 
    "requestQuestProgress", 
    "start", 
    "stop", 
    "update", 
    "waitForSync", 
    "weeklyQuests"
  ], 
  "bases": [
    "skeletons.gui.server_events.IEventsCache"
  ]
}

**Additional Topics:** Equipment and Consumables, Events and Handlers, User Interface

### gui.server_events._EventsCache._EventsCache__clearCache

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.server_events._EventsCache"
}

**Additional Topics:** Equipment and Consumables, Events and Handlers, User Interface

### gui.server_events._EventsCache._EventsCache__clearInvalidateCallback

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.server_events._EventsCache"
}

**Additional Topics:** Events and Handlers, Equipment and Consumables, User Interface, Security and Validation

### gui.server_events._EventsCache._EventsCache__clearQuestsItemsCache

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.server_events._EventsCache"
}

**Additional Topics:** Equipment and Consumables, Events and Handlers, User Interface, Missions and Objectives

### gui.server_events._EventsCache._EventsCache__convertQuests2actions

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.server_events._EventsCache"
}

**Additional Topics:** Equipment and Consumables, Events and Handlers, User Interface, Missions and Objectives

### gui.server_events._EventsCache._EventsCache__getActionsData

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.server_events._EventsCache"
}

**Additional Topics:** Equipment and Consumables, Events and Handlers, User Interface

### gui.server_events._EventsCache._EventsCache__getActionsEntitiesData

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.server_events._EventsCache"
}

**Additional Topics:** Equipment and Consumables, Events and Handlers, User Interface

### gui.server_events._EventsCache._EventsCache__getAnnouncedActions

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.server_events._EventsCache"
}

**Additional Topics:** Equipment and Consumables, Events and Handlers, User Interface

### gui.server_events._EventsCache._EventsCache__getCommonQuestsIterator

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.server_events._EventsCache"
}

**Additional Topics:** Equipment and Consumables, Events and Handlers, User Interface, Missions and Objectives

### gui.server_events._EventsCache._EventsCache__getDailyQuestsData

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.server_events._EventsCache"
}

**Additional Topics:** Equipment and Consumables, Events and Handlers, User Interface, Missions and Objectives

### gui.server_events._EventsCache._EventsCache__getDailyQuestsIterator

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.server_events._EventsCache"
}

**Additional Topics:** Equipment and Consumables, Events and Handlers, User Interface, Missions and Objectives

### gui.server_events._EventsCache._EventsCache__getEventsData

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (cls, eventsTypeName)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.server_events._EventsCache"
}

**Additional Topics:** Equipment and Consumables, Events and Handlers, User Interface

### gui.server_events._EventsCache._EventsCache__getPersonalMissionsHiddenQuests

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.server_events._EventsCache"
}

**Additional Topics:** Missions and Objectives

### gui.server_events._EventsCache._EventsCache__getPersonalQuestsData

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.server_events._EventsCache"
}

**Additional Topics:** Equipment and Consumables, Events and Handlers, User Interface, Missions and Objectives

### gui.server_events._EventsCache._EventsCache__getQuestsData

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.server_events._EventsCache"
}

**Additional Topics:** Equipment and Consumables, Events and Handlers, User Interface, Missions and Objectives

### gui.server_events._EventsCache._EventsCache__getUnitData

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.server_events._EventsCache"
}

**Additional Topics:** Equipment and Consumables, Events and Handlers, User Interface

### gui.server_events._EventsCache._EventsCache__getUnitRestrictions

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.server_events._EventsCache"
}

**Additional Topics:** Equipment and Consumables, Events and Handlers, User Interface

### gui.server_events._EventsCache._EventsCache__getUnitXpFactors

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.server_events._EventsCache"
}

**Additional Topics:** Equipment and Consumables, Events and Handlers, User Interface

### gui.server_events._EventsCache._EventsCache__getWeeklyQuestsData

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.server_events._EventsCache"
}

**Additional Topics:** Equipment and Consumables, Events and Handlers, User Interface, Missions and Objectives

### gui.server_events._EventsCache._EventsCache__getWeeklyQuestsIterator

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.server_events._EventsCache"
}

**Additional Topics:** Equipment and Consumables, Events and Handlers, User Interface, Missions and Objectives

### gui.server_events._EventsCache._EventsCache__invalidateCompensations

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.server_events._EventsCache"
}

**Additional Topics:** Equipment and Consumables, Events and Handlers, User Interface, Security and Validation

### gui.server_events._EventsCache._EventsCache__invalidateData

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.server_events._EventsCache"
}

**Additional Topics:** Equipment and Consumables, Events and Handlers, User Interface, Security and Validation

### gui.server_events._EventsCache._EventsCache__loadInvalidateCallback

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, duration)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.server_events._EventsCache"
}

**Additional Topics:** Events and Handlers, Equipment and Consumables, User Interface, Security and Validation

### gui.server_events._EventsCache._EventsCache__onDailyQuestsInfoChange

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.server_events._EventsCache"
}

**Additional Topics:** Equipment and Consumables, Events and Handlers, User Interface, Missions and Objectives

### gui.server_events._EventsCache._EventsCache__onInvalidateNearestQuests

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.server_events._EventsCache"
}

**Additional Topics:** Equipment and Consumables, Events and Handlers, User Interface, Missions and Objectives

### gui.server_events._EventsCache._EventsCache__onLockedQuestsChanged

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.server_events._EventsCache"
}

**Additional Topics:** Equipment and Consumables, Events and Handlers, User Interface, Missions and Objectives

### gui.server_events._EventsCache._EventsCache__onServerSettingsChange

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, *args, **kwargs)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.server_events._EventsCache"
}

**Additional Topics:** Equipment and Consumables, Events and Handlers, User Interface, Resources and Configuration

### gui.server_events._EventsCache._EventsCache__onWeeklyQuestsInfoChange

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.server_events._EventsCache"
}

**Additional Topics:** Equipment and Consumables, Events and Handlers, User Interface, Missions and Objectives

### gui.server_events._EventsCache._EventsCache__syncActionsWithQuests

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.server_events._EventsCache"
}

**Additional Topics:** Equipment and Consumables, Events and Handlers, User Interface, Missions and Objectives

### gui.server_events._EventsCache._getActions

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.server_events._EventsCache"
}

**Additional Topics:** Equipment and Consumables, Events and Handlers, User Interface

### gui.server_events._EventsCache._getActionsGroups

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.server_events._EventsCache"
}

**Additional Topics:** Equipment and Consumables, Events and Handlers, User Interface

### gui.server_events._EventsCache._getCachedQuest

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, qID)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.server_events._EventsCache"
}

**Additional Topics:** Equipment and Consumables, Events and Handlers, User Interface, Missions and Objectives

### gui.server_events._EventsCache._getDailyQuests

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.server_events._EventsCache"
}

**Additional Topics:** Equipment and Consumables, Events and Handlers, User Interface, Missions and Objectives

### gui.server_events._EventsCache._getQuests

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.server_events._EventsCache"
}

**Additional Topics:** Equipment and Consumables, Events and Handlers, User Interface, Missions and Objectives

### gui.server_events._EventsCache._getQuestsGroups

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.server_events._EventsCache"
}

**Additional Topics:** Equipment and Consumables, Events and Handlers, User Interface, Missions and Objectives

### gui.server_events._EventsCache._makeAction

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, aID, aData)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.server_events._EventsCache"
}

**Additional Topics:** Equipment and Consumables, Events and Handlers, User Interface

### gui.server_events._EventsCache._makeQuest

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.server_events._EventsCache"
}

**Additional Topics:** Equipment and Consumables, Events and Handlers, User Interface, Missions and Objectives

### gui.server_events._EventsCache._makeQuestsRelations

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (cls, quests)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.server_events._EventsCache"
}

**Additional Topics:** Equipment and Consumables, Events and Handlers, User Interface, Missions and Objectives

### gui.server_events._EventsCache.clear

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.server_events._EventsCache"
}

**Additional Topics:** Equipment and Consumables, Events and Handlers, User Interface

### gui.server_events._EventsCache.dailyQuests

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.server_events._EventsCache"
}

**Additional Topics:** Equipment and Consumables, Events and Handlers, User Interface, Missions and Objectives

### gui.server_events._EventsCache.fini

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.server_events._EventsCache"
}

**Additional Topics:** Equipment and Consumables, Events and Handlers, User Interface

### gui.server_events._EventsCache.getActionEntities

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.server_events._EventsCache"
}

**Additional Topics:** Equipment and Consumables, Events and Handlers, User Interface

### gui.server_events._EventsCache.getActions

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.server_events._EventsCache"
}

**Additional Topics:** Equipment and Consumables, Events and Handlers, User Interface

### gui.server_events._EventsCache.getActiveQuests

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.server_events._EventsCache"
}

**Additional Topics:** Equipment and Consumables, Events and Handlers, User Interface, Missions and Objectives

### gui.server_events._EventsCache.getAdvisableQuests

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.server_events._EventsCache"
}

**Additional Topics:** Equipment and Consumables, Events and Handlers, User Interface, Missions and Objectives

### gui.server_events._EventsCache.getAffectedAction

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, item)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.server_events._EventsCache"
}

**Additional Topics:** Equipment and Consumables, Events and Handlers, User Interface

### gui.server_events._EventsCache.getAllEvents

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.server_events._EventsCache"
}

**Additional Topics:** Equipment and Consumables, Events and Handlers, User Interface

### gui.server_events._EventsCache.getAllQuests

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.server_events._EventsCache"
}

**Additional Topics:** Equipment and Consumables, Events and Handlers, User Interface, Missions and Objectives

### gui.server_events._EventsCache.getAnnouncedActions

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.server_events._EventsCache"
}

**Additional Topics:** Equipment and Consumables, Events and Handlers, User Interface

### gui.server_events._EventsCache.getBalancedSquadBounds

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.server_events._EventsCache"
}

**Additional Topics:** Equipment and Consumables, Events and Handlers, User Interface

### gui.server_events._EventsCache.getBattleQuests

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.server_events._EventsCache"
}

**Additional Topics:** Battle Logic, Equipment and Consumables, Events and Handlers, User Interface

### gui.server_events._EventsCache.getBoosterAction

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.server_events._EventsCache"
}

**Additional Topics:** Equipment and Consumables, Events and Handlers, User Interface

### gui.server_events._EventsCache.getCompensation

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, tokenID)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.server_events._EventsCache"
}

**Additional Topics:** Equipment and Consumables, Events and Handlers, User Interface

### gui.server_events._EventsCache.getCurrentEvents

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.server_events._EventsCache"
}

**Additional Topics:** Equipment and Consumables, Events and Handlers, User Interface

### gui.server_events._EventsCache.getDailyEpicQuest

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.server_events._EventsCache"
}

**Additional Topics:** Equipment and Consumables, Events and Handlers, User Interface, Missions and Objectives

### gui.server_events._EventsCache.getDailyQuests

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.server_events._EventsCache"
}

**Additional Topics:** Equipment and Consumables, Events and Handlers, User Interface, Missions and Objectives

### gui.server_events._EventsCache.getEconomicsAction

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, name)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.server_events._EventsCache"
}

**Additional Topics:** Equipment and Consumables, Events and Handlers, User Interface

### gui.server_events._EventsCache.getEvents

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.server_events._EventsCache"
}

**Additional Topics:** Equipment and Consumables, Events and Handlers, User Interface

### gui.server_events._EventsCache.getFutureEvents

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.server_events._EventsCache"
}

**Additional Topics:** Equipment and Consumables, Events and Handlers, User Interface

### gui.server_events._EventsCache.getGroups

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.server_events._EventsCache"
}

**Additional Topics:** Equipment and Consumables, Events and Handlers, User Interface

### gui.server_events._EventsCache.getHiddenQuests

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.server_events._EventsCache"
}

**Additional Topics:** Equipment and Consumables, Events and Handlers, User Interface, Missions and Objectives

### gui.server_events._EventsCache.getItemAction

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.server_events._EventsCache"
}

**Additional Topics:** Equipment and Consumables, Events and Handlers, User Interface

### gui.server_events._EventsCache.getLobbyHeaderTabCounter

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.server_events._EventsCache"
}

**Additional Topics:** Statistics and Analytics, Equipment and Consumables, Events and Handlers, User Interface

### gui.server_events._EventsCache.getLockedPersonalMissions

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.server_events._EventsCache"
}

**Additional Topics:** Missions and Objectives, Equipment and Consumables, Events and Handlers, User Interface

### gui.server_events._EventsCache.getLockedQuestTypes

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, branch)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.server_events._EventsCache"
}

**Additional Topics:** Equipment and Consumables, Events and Handlers, User Interface, Missions and Objectives

### gui.server_events._EventsCache.getMotiveQuests

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.server_events._EventsCache"
}

**Additional Topics:** Equipment and Consumables, Events and Handlers, User Interface, Missions and Objectives

### gui.server_events._EventsCache.getPersonalMissions

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.server_events._EventsCache"
}

**Additional Topics:** Missions and Objectives, Equipment and Consumables, Events and Handlers, User Interface

### gui.server_events._EventsCache.getPremiumQuests

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.server_events._EventsCache"
}

**Additional Topics:** Equipment and Consumables, Events and Handlers, User Interface, Missions and Objectives

### gui.server_events._EventsCache.getProgressiveReward

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.server_events._EventsCache"
}

**Additional Topics:** Equipment and Consumables, Events and Handlers, User Interface, Progression and Economy

### gui.server_events._EventsCache.getQuestByID

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, qID)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.server_events._EventsCache"
}

**Additional Topics:** Equipment and Consumables, Events and Handlers, User Interface, Missions and Objectives

### gui.server_events._EventsCache.getQuests

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.server_events._EventsCache"
}

**Additional Topics:** Equipment and Consumables, Events and Handlers, User Interface, Missions and Objectives

### gui.server_events._EventsCache.getQuestsByIDs

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, qIDs)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.server_events._EventsCache"
}

**Additional Topics:** Equipment and Consumables, Events and Handlers, User Interface, Missions and Objectives

### gui.server_events._EventsCache.getQuestsByTokenBonus

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, token)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.server_events._EventsCache"
}

**Additional Topics:** Equipment and Consumables, Events and Handlers, User Interface, Missions and Objectives

### gui.server_events._EventsCache.getQuestsByTokenRequirement

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, token)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.server_events._EventsCache"
}

**Additional Topics:** Equipment and Consumables, Events and Handlers, User Interface, Missions and Objectives

### gui.server_events._EventsCache.getQuestsDossierBonuses

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.server_events._EventsCache"
}

**Additional Topics:** Equipment and Consumables, Events and Handlers, User Interface, Missions and Objectives

### gui.server_events._EventsCache.getRankedQuests

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.server_events._EventsCache"
}

**Additional Topics:** Battle Modes and Scenarios, Equipment and Consumables, Events and Handlers, User Interface

### gui.server_events._EventsCache.getRentAction

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, item, rentPackage)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.server_events._EventsCache"
}

**Additional Topics:** Equipment and Consumables, Events and Handlers, User Interface

### gui.server_events._EventsCache.getSquadBonusLevelDistance

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.server_events._EventsCache"
}

**Additional Topics:** Equipment and Consumables, Events and Handlers, User Interface

### gui.server_events._EventsCache.getSquadPenaltyLevelDistance

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.server_events._EventsCache"
}

**Additional Topics:** Equipment and Consumables, Events and Handlers, User Interface

### gui.server_events._EventsCache.getSquadXPFactor

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.server_events._EventsCache"
}

**Additional Topics:** Equipment and Consumables, Events and Handlers, User Interface

### gui.server_events._EventsCache.getSquadZeroBonuses

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.server_events._EventsCache"
}

**Additional Topics:** Equipment and Consumables, Events and Handlers, User Interface

### gui.server_events._EventsCache.getUngroupedBasicQuestByID

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, qID)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.server_events._EventsCache"
}

**Additional Topics:** Equipment and Consumables, Events and Handlers, User Interface, Missions and Objectives

### gui.server_events._EventsCache.getWeeklyQuests

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.server_events._EventsCache"
}

**Additional Topics:** Equipment and Consumables, Events and Handlers, User Interface, Missions and Objectives

### gui.server_events._EventsCache.hasQuestDelayedRewards

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, questID)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.server_events._EventsCache"
}

**Additional Topics:** Equipment and Consumables, Events and Handlers, User Interface, Missions and Objectives

### gui.server_events._EventsCache.init

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.server_events._EventsCache"
}

**Additional Topics:** Equipment and Consumables, Events and Handlers, User Interface

### gui.server_events._EventsCache.isBalancedSquadEnabled

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.server_events._EventsCache"
}

**Additional Topics:** Equipment and Consumables, Events and Handlers, User Interface

### gui.server_events._EventsCache.isSquadXpFactorsEnabled

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.server_events._EventsCache"
}

**Additional Topics:** Equipment and Consumables, Events and Handlers, User Interface

### gui.server_events._EventsCache.isStarted

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.server_events._EventsCache"
}

**Additional Topics:** Equipment and Consumables, Events and Handlers, User Interface

### gui.server_events._EventsCache.prefetcher

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.server_events._EventsCache"
}

**Additional Topics:** Equipment and Consumables, Events and Handlers, User Interface

### gui.server_events._EventsCache.questsProgress

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.server_events._EventsCache"
}

**Additional Topics:** Equipment and Consumables, Events and Handlers, User Interface, Missions and Objectives

### gui.server_events._EventsCache.requestQuestProgress

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, quest)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.server_events._EventsCache"
}

**Additional Topics:** Equipment and Consumables, Events and Handlers, User Interface, Missions and Objectives

### gui.server_events._EventsCache.start

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.server_events._EventsCache"
}

**Additional Topics:** Equipment and Consumables, Events and Handlers, User Interface

### gui.server_events._EventsCache.stop

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.server_events._EventsCache"
}

**Additional Topics:** Equipment and Consumables, Events and Handlers, User Interface

### gui.server_events._EventsCache.update

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (*args, **kwargs)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.server_events._EventsCache"
}

**Additional Topics:** Equipment and Consumables, Events and Handlers, User Interface

### gui.server_events._EventsCache.waitForSync

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.server_events._EventsCache"
}

**Additional Topics:** Equipment and Consumables, Events and Handlers, User Interface

### gui.server_events._EventsCache.weeklyQuests

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.server_events._EventsCache"
}

**Additional Topics:** Equipment and Consumables, Events and Handlers, User Interface, Missions and Objectives

### gui.server_events.getBattleMattersController

- Type: function
- Evidence Levels: CONFIRMED
- Signature: (manager)

**Attributes and Metadata (JSON):**

{
  "callable": true
}

**Additional Topics:** Battle Logic, Entities and Components, Equipment and Consumables, Events and Handlers

### gui.server_events.getServerEventsConfig

- Type: function
- Evidence Levels: CONFIRMED
- Signature: (manager)

**Attributes and Metadata (JSON):**

{
  "callable": true
}

**Additional Topics:** Equipment and Consumables, Events and Handlers, User Interface, Resources and Configuration

## Relationships

- gui.server_events - **IMPORTS** -> gui.server_events.weekly_quests (Runtime module namespace reference)
- gui.server_events - **IMPORTS** -> gui.server_events.events_dispatcher (Runtime module namespace reference)
- gui.server_events - **IMPORTS** -> gui.server_events.personal_missions_cache (Runtime module namespace reference)
- gui.server_events - **IMPORTS** -> gui.server_events.recruit_helper (Runtime module namespace reference)
- gui.server_events - **IMPORTS** -> gui.server_events.battle_royale_formatters (Runtime module namespace reference)
- gui.server_events - **IMPORTS** -> gui.server_events.bonuses_wot_plus (Runtime module namespace reference)
- gui.server_events - **IMPORTS** -> gui.server_events.daily_quests (Runtime module namespace reference)
- gui.server_events - **IMPORTS** -> gui.server_events.prefetcher (Runtime module namespace reference)
- gui.server_events - **IMPORTS** -> gui.server_events.parsers (Runtime module namespace reference)
- gui.server_events - **IMPORTS** -> gui.server_events.awards (Runtime module namespace reference)
- gui.server_events - **IMPORTS** -> gui.server_events.event_items (Runtime module namespace reference)
- gui.server_events - **IMPORTS** -> gui.server_events.formatters (Runtime module namespace reference)
- gui.server_events - **IMPORTS** -> gui.server_events.finders (Runtime module namespace reference)
- gui.server_events - **IMPORTS** -> gui.server_events.EventsCache (Runtime module namespace reference)
- gui.server_events - **IMPORTS** -> gui.server_events.cond_formatters (Runtime module namespace reference)
- gui.server_events - **IMPORTS** -> gui.server_events.personal_missions_navigation (Runtime module namespace reference)
- gui.server_events - **IMPORTS** -> gui.server_events.awards_formatters (Runtime module namespace reference)
- gui.server_events - **IMPORTS** -> gui.server_events.settings (Runtime module namespace reference)
- gui.server_events.IEventsCache - **INHERITS** -> __builtin__.object (Runtime class __bases__)
- gui.server_events.IEventsCache - **DECLARES_PROPERTY** -> gui.server_events.IEventsCache.dailyQuests (Runtime property descriptor)
- gui.server_events.IEventsCache - **DECLARES_METHOD** -> gui.server_events.IEventsCache.getSquadXPFactor (Runtime class dictionary)
- gui.server_events.IEventsCache - **DECLARES_METHOD** -> gui.server_events.IEventsCache.getGroups (Runtime class dictionary)
- gui.server_events.IEventsCache - **DECLARES_PROPERTY** -> gui.server_events.IEventsCache.prefetcher (Runtime property descriptor)
- gui.server_events.IEventsCache - **DECLARES_METHOD** -> gui.server_events.IEventsCache.fini (Runtime class dictionary)
- gui.server_events.IEventsCache - **DECLARES_METHOD** -> gui.server_events.IEventsCache.getAnnouncedActions (Runtime class dictionary)
- gui.server_events.IEventsCache - **DECLARES_METHOD** -> gui.server_events.IEventsCache.getActiveQuests (Runtime class dictionary)
- gui.server_events.IEventsCache - **DECLARES_METHOD** -> gui.server_events.IEventsCache.getAllQuests (Runtime class dictionary)
- gui.server_events.IEventsCache - **DECLARES_PROPERTY** -> gui.server_events.IEventsCache.questsProgress (Runtime property descriptor)
- gui.server_events.IEventsCache - **DECLARES_METHOD** -> gui.server_events.IEventsCache.getCompensation (Runtime class dictionary)
- gui.server_events.IEventsCache - **DECLARES_METHOD** -> gui.server_events.IEventsCache.getQuestsByIDs (Runtime class dictionary)
- gui.server_events.IEventsCache - **DECLARES_METHOD** -> gui.server_events.IEventsCache.getLobbyHeaderTabCounter (Runtime class dictionary)
- gui.server_events.IEventsCache - **DECLARES_METHOD** -> gui.server_events.IEventsCache.isBalancedSquadEnabled (Runtime class dictionary)
- gui.server_events.IEventsCache - **DECLARES_METHOD** -> gui.server_events.IEventsCache.getBattleQuests (Runtime class dictionary)
- gui.server_events.IEventsCache - **DECLARES_METHOD** -> gui.server_events.IEventsCache.getQuestsByTokenRequirement (Runtime class dictionary)
- gui.server_events.IEventsCache - **DECLARES_PROPERTY** -> gui.server_events.IEventsCache.isStarted (Runtime property descriptor)
- gui.server_events.IEventsCache - **DECLARES_METHOD** -> gui.server_events.IEventsCache.getCurrentEvents (Runtime class dictionary)
- gui.server_events.IEventsCache - **DECLARES_METHOD** -> gui.server_events.IEventsCache.start (Runtime class dictionary)
- gui.server_events.IEventsCache - **DECLARES_METHOD** -> gui.server_events.IEventsCache.isSquadXpFactorsEnabled (Runtime class dictionary)
- gui.server_events.IEventsCache - **DECLARES_METHOD** -> gui.server_events.IEventsCache.getQuests (Runtime class dictionary)
- gui.server_events.IEventsCache - **DECLARES_METHOD** -> gui.server_events.IEventsCache.getPremiumQuests (Runtime class dictionary)
- gui.server_events.IEventsCache - **DECLARES_METHOD** -> gui.server_events.IEventsCache.getMotiveQuests (Runtime class dictionary)
- gui.server_events.IEventsCache - **DECLARES_METHOD** -> gui.server_events.IEventsCache.getDailyQuests (Runtime class dictionary)
- gui.server_events.IEventsCache - **DECLARES_PROPERTY** -> gui.server_events.IEventsCache.waitForSync (Runtime property descriptor)
- gui.server_events.IEventsCache - **DECLARES_METHOD** -> gui.server_events.IEventsCache.stop (Runtime class dictionary)
- gui.server_events.IEventsCache - **DECLARES_METHOD** -> gui.server_events.IEventsCache.getLockedPersonalMissions (Runtime class dictionary)
- gui.server_events.IEventsCache - **DECLARES_METHOD** -> gui.server_events.IEventsCache.getUngroupedBasicQuestByID (Runtime class dictionary)
- gui.server_events.IEventsCache - **DECLARES_METHOD** -> gui.server_events.IEventsCache.getActionEntities (Runtime class dictionary)
- gui.server_events.IEventsCache - **DECLARES_METHOD** -> gui.server_events.IEventsCache.getRankedQuests (Runtime class dictionary)
- gui.server_events.IEventsCache - **DECLARES_METHOD** -> gui.server_events.IEventsCache.init (Runtime class dictionary)
- gui.server_events.IEventsCache - **DECLARES_METHOD** -> gui.server_events.IEventsCache.getAllEvents (Runtime class dictionary)
- gui.server_events.IEventsCache - **DECLARES_METHOD** -> gui.server_events.IEventsCache.getWeeklyQuests (Runtime class dictionary)
- gui.server_events.IEventsCache - **DECLARES_METHOD** -> gui.server_events.IEventsCache.clear (Runtime class dictionary)
- gui.server_events.IEventsCache - **DECLARES_METHOD** -> gui.server_events.IEventsCache.getHiddenQuests (Runtime class dictionary)
- gui.server_events.IEventsCache - **DECLARES_METHOD** -> gui.server_events.IEventsCache.getQuestByID (Runtime class dictionary)
- gui.server_events.IEventsCache - **DECLARES_METHOD** -> gui.server_events.IEventsCache.getAffectedAction (Runtime class dictionary)
- gui.server_events.IEventsCache - **DECLARES_METHOD** -> gui.server_events.IEventsCache.getSquadBonusLevelDistance (Runtime class dictionary)
- gui.server_events.IEventsCache - **DECLARES_METHOD** -> gui.server_events.IEventsCache.getProgressiveReward (Runtime class dictionary)
- gui.server_events.IEventsCache - **DECLARES_METHOD** -> gui.server_events.IEventsCache.getRentAction (Runtime class dictionary)
- gui.server_events.IEventsCache - **DECLARES_METHOD** -> gui.server_events.IEventsCache.getEvents (Runtime class dictionary)
- gui.server_events.IEventsCache - **DECLARES_METHOD** -> gui.server_events.IEventsCache.getEconomicsAction (Runtime class dictionary)
- gui.server_events.IEventsCache - **DECLARES_METHOD** -> gui.server_events.IEventsCache.getLockedQuestTypes (Runtime class dictionary)
- gui.server_events.IEventsCache - **DECLARES_METHOD** -> gui.server_events.IEventsCache.hasQuestDelayedRewards (Runtime class dictionary)
- gui.server_events.IEventsCache - **DECLARES_METHOD** -> gui.server_events.IEventsCache.getActions (Runtime class dictionary)
- gui.server_events.IEventsCache - **DECLARES_METHOD** -> gui.server_events.IEventsCache.getSquadZeroBonuses (Runtime class dictionary)
- gui.server_events.IEventsCache - **DECLARES_METHOD** -> gui.server_events.IEventsCache.getBalancedSquadBounds (Runtime class dictionary)
- gui.server_events.IEventsCache - **DECLARES_METHOD** -> gui.server_events.IEventsCache.update (Runtime class dictionary)
- gui.server_events.IEventsCache - **DECLARES_METHOD** -> gui.server_events.IEventsCache.getAdvisableQuests (Runtime class dictionary)
- gui.server_events.IEventsCache - **DECLARES_METHOD** -> gui.server_events.IEventsCache.getPersonalMissions (Runtime class dictionary)
- gui.server_events.IEventsCache - **DECLARES_METHOD** -> gui.server_events.IEventsCache.getQuestsByTokenBonus (Runtime class dictionary)
- gui.server_events.IEventsCache - **DECLARES_METHOD** -> gui.server_events.IEventsCache.getItemAction (Runtime class dictionary)
- gui.server_events.IEventsCache - **DECLARES_METHOD** -> gui.server_events.IEventsCache.getBoosterAction (Runtime class dictionary)
- gui.server_events.IEventsCache - **DECLARES_METHOD** -> gui.server_events.IEventsCache.getDailyEpicQuest (Runtime class dictionary)
- gui.server_events.IEventsCache - **DECLARES_METHOD** -> gui.server_events.IEventsCache.getSquadPenaltyLevelDistance (Runtime class dictionary)
- gui.server_events.IEventsCache - **DECLARES_METHOD** -> gui.server_events.IEventsCache.getQuestsDossierBonuses (Runtime class dictionary)
- gui.server_events.IEventsCache - **DECLARES_METHOD** -> gui.server_events.IEventsCache.getFutureEvents (Runtime class dictionary)
- gui.server_events - **IMPORTS** -> gui.server_events.events_constants (Runtime module namespace reference)
- gui.server_events._EventsCache - **INHERITS** -> skeletons.gui.server_events.IEventsCache (Runtime class __bases__)
- gui.server_events._EventsCache - **DECLARES_PROPERTY** -> gui.server_events._EventsCache.dailyQuests (Runtime property descriptor)
- gui.server_events._EventsCache - **DECLARES_METHOD** -> gui.server_events._EventsCache.getSquadXPFactor (Runtime class dictionary)
- gui.server_events._EventsCache - **DECLARES_METHOD** -> gui.server_events._EventsCache._getQuestsGroups (Runtime class dictionary)
- gui.server_events._EventsCache - **DECLARES_METHOD** -> gui.server_events._EventsCache.getGroups (Runtime class dictionary)
- gui.server_events._EventsCache - **DECLARES_METHOD** -> gui.server_events._EventsCache._makeQuest (Runtime class dictionary)
- gui.server_events._EventsCache - **DECLARES_PROPERTY** -> gui.server_events._EventsCache.prefetcher (Runtime property descriptor)
- gui.server_events._EventsCache - **DECLARES_METHOD** -> gui.server_events._EventsCache.fini (Runtime class dictionary)
- gui.server_events._EventsCache - **DECLARES_METHOD** -> gui.server_events._EventsCache._EventsCache__getPersonalMissionsHiddenQuests (Runtime class dictionary)
- gui.server_events._EventsCache - **DECLARES_METHOD** -> gui.server_events._EventsCache.getAnnouncedActions (Runtime class dictionary)
- gui.server_events._EventsCache - **DECLARES_METHOD** -> gui.server_events._EventsCache.getActiveQuests (Runtime class dictionary)
- gui.server_events._EventsCache - **DECLARES_METHOD** -> gui.server_events._EventsCache.getAllQuests (Runtime class dictionary)
- gui.server_events._EventsCache - **DECLARES_METHOD** -> gui.server_events._EventsCache.getActionEntities (Runtime class dictionary)
- gui.server_events._EventsCache - **DECLARES_METHOD** -> gui.server_events._EventsCache.getCompensation (Runtime class dictionary)
- gui.server_events._EventsCache - **DECLARES_METHOD** -> gui.server_events._EventsCache._getCachedQuest (Runtime class dictionary)
- gui.server_events._EventsCache - **DECLARES_METHOD** -> gui.server_events._EventsCache._EventsCache__invalidateCompensations (Runtime class dictionary)
- gui.server_events._EventsCache - **DECLARES_METHOD** -> gui.server_events._EventsCache.getQuestsByIDs (Runtime class dictionary)
- gui.server_events._EventsCache - **DECLARES_METHOD** -> gui.server_events._EventsCache.getLobbyHeaderTabCounter (Runtime class dictionary)
- gui.server_events._EventsCache - **DECLARES_METHOD** -> gui.server_events._EventsCache._EventsCache__getWeeklyQuestsData (Runtime class dictionary)
- gui.server_events._EventsCache - **DECLARES_METHOD** -> gui.server_events._EventsCache.isBalancedSquadEnabled (Runtime class dictionary)
- gui.server_events._EventsCache - **DECLARES_METHOD** -> gui.server_events._EventsCache.getBattleQuests (Runtime class dictionary)
- gui.server_events._EventsCache - **DECLARES_METHOD** -> gui.server_events._EventsCache.getQuestsByTokenRequirement (Runtime class dictionary)
- gui.server_events._EventsCache - **DECLARES_PROPERTY** -> gui.server_events._EventsCache.isStarted (Runtime property descriptor)
- gui.server_events._EventsCache - **DECLARES_METHOD** -> gui.server_events._EventsCache._makeQuestsRelations (Runtime class dictionary)
- gui.server_events._EventsCache - **DECLARES_METHOD** -> gui.server_events._EventsCache.getCurrentEvents (Runtime class dictionary)
- gui.server_events._EventsCache - **DECLARES_METHOD** -> gui.server_events._EventsCache.start (Runtime class dictionary)
- gui.server_events._EventsCache - **DECLARES_METHOD** -> gui.server_events._EventsCache.init (Runtime class dictionary)
- gui.server_events._EventsCache - **DECLARES_METHOD** -> gui.server_events._EventsCache._EventsCache__invalidateData (Runtime class dictionary)
- gui.server_events._EventsCache - **DECLARES_METHOD** -> gui.server_events._EventsCache.getQuests (Runtime class dictionary)
- gui.server_events._EventsCache - **DECLARES_METHOD** -> gui.server_events._EventsCache.getPremiumQuests (Runtime class dictionary)
- gui.server_events._EventsCache - **DECLARES_METHOD** -> gui.server_events._EventsCache._makeAction (Runtime class dictionary)
- gui.server_events._EventsCache - **DECLARES_METHOD** -> gui.server_events._EventsCache._EventsCache__getWeeklyQuestsIterator (Runtime class dictionary)
- gui.server_events._EventsCache - **DECLARES_METHOD** -> gui.server_events._EventsCache.getMotiveQuests (Runtime class dictionary)
- gui.server_events._EventsCache - **DECLARES_METHOD** -> gui.server_events._EventsCache.getDailyQuests (Runtime class dictionary)
- gui.server_events._EventsCache - **DECLARES_METHOD** -> gui.server_events._EventsCache.getProgressiveReward (Runtime class dictionary)
- gui.server_events._EventsCache - **DECLARES_METHOD** -> gui.server_events._EventsCache._getQuests (Runtime class dictionary)
- gui.server_events._EventsCache - **DECLARES_PROPERTY** -> gui.server_events._EventsCache.waitForSync (Runtime property descriptor)
- gui.server_events._EventsCache - **DECLARES_METHOD** -> gui.server_events._EventsCache._EventsCache__clearQuestsItemsCache (Runtime class dictionary)
- gui.server_events._EventsCache - **DECLARES_METHOD** -> gui.server_events._EventsCache.stop (Runtime class dictionary)
- gui.server_events._EventsCache - **DECLARES_METHOD** -> gui.server_events._EventsCache.getLockedPersonalMissions (Runtime class dictionary)
- gui.server_events._EventsCache - **DECLARES_METHOD** -> gui.server_events._EventsCache._EventsCache__getEventsData (Runtime class dictionary)
- gui.server_events._EventsCache - **DECLARES_METHOD** -> gui.server_events._EventsCache._EventsCache__loadInvalidateCallback (Runtime class dictionary)
- gui.server_events._EventsCache - **DECLARES_METHOD** -> gui.server_events._EventsCache._EventsCache__getActionsEntitiesData (Runtime class dictionary)
- gui.server_events._EventsCache - **DECLARES_METHOD** -> gui.server_events._EventsCache._EventsCache__getActionsData (Runtime class dictionary)
- gui.server_events._EventsCache - **DECLARES_METHOD** -> gui.server_events._EventsCache._getActionsGroups (Runtime class dictionary)
- gui.server_events._EventsCache - **DECLARES_PROPERTY** -> gui.server_events._EventsCache.questsProgress (Runtime property descriptor)
- gui.server_events._EventsCache - **DECLARES_METHOD** -> gui.server_events._EventsCache._EventsCache__getUnitData (Runtime class dictionary)
- gui.server_events._EventsCache - **DECLARES_METHOD** -> gui.server_events._EventsCache.getRankedQuests (Runtime class dictionary)
- gui.server_events._EventsCache - **DECLARES_METHOD** -> gui.server_events._EventsCache._EventsCache__getDailyQuestsIterator (Runtime class dictionary)
- gui.server_events._EventsCache - **DECLARES_METHOD** -> gui.server_events._EventsCache._EventsCache__getPersonalQuestsData (Runtime class dictionary)
- gui.server_events._EventsCache - **DECLARES_METHOD** -> gui.server_events._EventsCache._EventsCache__getAnnouncedActions (Runtime class dictionary)
- gui.server_events._EventsCache - **DECLARES_METHOD** -> gui.server_events._EventsCache.getAllEvents (Runtime class dictionary)
- gui.server_events._EventsCache - **DECLARES_METHOD** -> gui.server_events._EventsCache.getWeeklyQuests (Runtime class dictionary)
- gui.server_events._EventsCache - **DECLARES_METHOD** -> gui.server_events._EventsCache._EventsCache__clearCache (Runtime class dictionary)
- gui.server_events._EventsCache - **DECLARES_METHOD** -> gui.server_events._EventsCache._EventsCache__clearInvalidateCallback (Runtime class dictionary)
- gui.server_events._EventsCache - **DECLARES_METHOD** -> gui.server_events._EventsCache.clear (Runtime class dictionary)
- gui.server_events._EventsCache - **DECLARES_METHOD** -> gui.server_events._EventsCache._EventsCache__convertQuests2actions (Runtime class dictionary)
- gui.server_events._EventsCache - **DECLARES_METHOD** -> gui.server_events._EventsCache._EventsCache__getUnitXpFactors (Runtime class dictionary)
- gui.server_events._EventsCache - **DECLARES_METHOD** -> gui.server_events._EventsCache._EventsCache__getUnitRestrictions (Runtime class dictionary)
- gui.server_events._EventsCache - **DECLARES_METHOD** -> gui.server_events._EventsCache.requestQuestProgress (Runtime class dictionary)
- gui.server_events._EventsCache - **DECLARES_METHOD** -> gui.server_events._EventsCache.getQuestByID (Runtime class dictionary)
- gui.server_events._EventsCache - **DECLARES_METHOD** -> gui.server_events._EventsCache.getDailyEpicQuest (Runtime class dictionary)
- gui.server_events._EventsCache - **DECLARES_METHOD** -> gui.server_events._EventsCache.getSquadBonusLevelDistance (Runtime class dictionary)
- gui.server_events._EventsCache - **DECLARES_METHOD** -> gui.server_events._EventsCache._EventsCache__onDailyQuestsInfoChange (Runtime class dictionary)
- gui.server_events._EventsCache - **DECLARES_METHOD** -> gui.server_events._EventsCache._EventsCache__syncActionsWithQuests (Runtime class dictionary)
- gui.server_events._EventsCache - **DECLARES_METHOD** -> gui.server_events._EventsCache.getRentAction (Runtime class dictionary)
- gui.server_events._EventsCache - **DECLARES_METHOD** -> gui.server_events._EventsCache._EventsCache__onServerSettingsChange (Runtime class dictionary)
- gui.server_events._EventsCache - **DECLARES_METHOD** -> gui.server_events._EventsCache._EventsCache__onInvalidateNearestQuests (Runtime class dictionary)
- gui.server_events._EventsCache - **DECLARES_PROPERTY** -> gui.server_events._EventsCache.weeklyQuests (Runtime property descriptor)
- gui.server_events._EventsCache - **DECLARES_METHOD** -> gui.server_events._EventsCache._EventsCache__onLockedQuestsChanged (Runtime class dictionary)
- gui.server_events._EventsCache - **DECLARES_METHOD** -> gui.server_events._EventsCache._getDailyQuests (Runtime class dictionary)
- gui.server_events._EventsCache - **DECLARES_METHOD** -> gui.server_events._EventsCache.getEvents (Runtime class dictionary)
- gui.server_events._EventsCache - **DECLARES_METHOD** -> gui.server_events._EventsCache._getActions (Runtime class dictionary)
- gui.server_events._EventsCache - **DECLARES_METHOD** -> gui.server_events._EventsCache.getUngroupedBasicQuestByID (Runtime class dictionary)
- gui.server_events._EventsCache - **DECLARES_METHOD** -> gui.server_events._EventsCache.getLockedQuestTypes (Runtime class dictionary)
- gui.server_events._EventsCache - **DECLARES_METHOD** -> gui.server_events._EventsCache.hasQuestDelayedRewards (Runtime class dictionary)
- gui.server_events._EventsCache - **DECLARES_METHOD** -> gui.server_events._EventsCache.getActions (Runtime class dictionary)
- gui.server_events._EventsCache - **DECLARES_METHOD** -> gui.server_events._EventsCache.getSquadZeroBonuses (Runtime class dictionary)
- gui.server_events._EventsCache - **DECLARES_METHOD** -> gui.server_events._EventsCache.getBalancedSquadBounds (Runtime class dictionary)
- gui.server_events._EventsCache - **DECLARES_METHOD** -> gui.server_events._EventsCache.update (Runtime class dictionary)
- gui.server_events._EventsCache - **DECLARES_METHOD** -> gui.server_events._EventsCache._EventsCache__getQuestsData (Runtime class dictionary)
- gui.server_events._EventsCache - **DECLARES_METHOD** -> gui.server_events._EventsCache._EventsCache__getDailyQuestsData (Runtime class dictionary)
- gui.server_events._EventsCache - **DECLARES_METHOD** -> gui.server_events._EventsCache.getAdvisableQuests (Runtime class dictionary)
- gui.server_events._EventsCache - **DECLARES_METHOD** -> gui.server_events._EventsCache._EventsCache__onWeeklyQuestsInfoChange (Runtime class dictionary)
- gui.server_events._EventsCache - **DECLARES_METHOD** -> gui.server_events._EventsCache.getQuestsDossierBonuses (Runtime class dictionary)
- gui.server_events._EventsCache - **DECLARES_METHOD** -> gui.server_events._EventsCache.getQuestsByTokenBonus (Runtime class dictionary)
- gui.server_events._EventsCache - **DECLARES_METHOD** -> gui.server_events._EventsCache.getItemAction (Runtime class dictionary)
- gui.server_events._EventsCache - **DECLARES_METHOD** -> gui.server_events._EventsCache.getBoosterAction (Runtime class dictionary)
- gui.server_events._EventsCache - **DECLARES_METHOD** -> gui.server_events._EventsCache.getHiddenQuests (Runtime class dictionary)
- gui.server_events._EventsCache - **DECLARES_METHOD** -> gui.server_events._EventsCache.getAffectedAction (Runtime class dictionary)
- gui.server_events._EventsCache - **DECLARES_METHOD** -> gui.server_events._EventsCache.getSquadPenaltyLevelDistance (Runtime class dictionary)
- gui.server_events._EventsCache - **DECLARES_METHOD** -> gui.server_events._EventsCache.isSquadXpFactorsEnabled (Runtime class dictionary)
- gui.server_events._EventsCache - **DECLARES_METHOD** -> gui.server_events._EventsCache.getEconomicsAction (Runtime class dictionary)
- gui.server_events._EventsCache - **DECLARES_METHOD** -> gui.server_events._EventsCache._EventsCache__getCommonQuestsIterator (Runtime class dictionary)
- gui.server_events._EventsCache - **DECLARES_METHOD** -> gui.server_events._EventsCache.getPersonalMissions (Runtime class dictionary)
- gui.server_events._EventsCache - **DECLARES_METHOD** -> gui.server_events._EventsCache.getFutureEvents (Runtime class dictionary)
- gui.server_events - **IMPORTS** -> gui.server_events.bonuses (Runtime module namespace reference)
- gui.server_events - **IMPORTS** -> gui.server_events.events_helpers (Runtime module namespace reference)
- gui.server_events.IBattleMattersController - **INHERITS** -> __builtin__.object (Runtime class __bases__)
- gui.server_events.IBattleMattersController - **DECLARES_METHOD** -> gui.server_events.IBattleMattersController.isRegularBattleMattersQuest (Runtime class dictionary)
- gui.server_events.IBattleMattersController - **DECLARES_METHOD** -> gui.server_events.IBattleMattersController.getQuestProgress (Runtime class dictionary)
- gui.server_events.IBattleMattersController - **DECLARES_METHOD** -> gui.server_events.IBattleMattersController.isRegularBattleMattersQuestID (Runtime class dictionary)
- gui.server_events.IBattleMattersController - **DECLARES_METHOD** -> gui.server_events.IBattleMattersController.isIntermediateBattleMattersQuest (Runtime class dictionary)
- gui.server_events.IBattleMattersController - **DECLARES_METHOD** -> gui.server_events.IBattleMattersController.fini (Runtime class dictionary)
- gui.server_events.IBattleMattersController - **DECLARES_METHOD** -> gui.server_events.IBattleMattersController.hasLinkedIntermediateQuest (Runtime class dictionary)
- gui.server_events.IBattleMattersController - **DECLARES_METHOD** -> gui.server_events.IBattleMattersController.isFinalQuest (Runtime class dictionary)
- gui.server_events.IBattleMattersController - **DECLARES_METHOD** -> gui.server_events.IBattleMattersController.hasDelayedRewards (Runtime class dictionary)
- gui.server_events.IBattleMattersController - **DECLARES_METHOD** -> gui.server_events.IBattleMattersController.getCountBattleMattersQuests (Runtime class dictionary)
- gui.server_events.IBattleMattersController - **DECLARES_METHOD** -> gui.server_events.IBattleMattersController.getIntermediateQuests (Runtime class dictionary)
- gui.server_events.IBattleMattersController - **DECLARES_METHOD** -> gui.server_events.IBattleMattersController.isEnabled (Runtime class dictionary)
- gui.server_events.IBattleMattersController - **DECLARES_METHOD** -> gui.server_events.IBattleMattersController.init (Runtime class dictionary)
- gui.server_events.IBattleMattersController - **DECLARES_METHOD** -> gui.server_events.IBattleMattersController.getRegularBattleMattersQuests (Runtime class dictionary)
- gui.server_events.IBattleMattersController - **DECLARES_METHOD** -> gui.server_events.IBattleMattersController.getCurrentQuest (Runtime class dictionary)
- gui.server_events.IBattleMattersController - **DECLARES_METHOD** -> gui.server_events.IBattleMattersController.getCompensationBattleMattersQuests (Runtime class dictionary)
- gui.server_events.IBattleMattersController - **DECLARES_METHOD** -> gui.server_events.IBattleMattersController.isCompensationBattleMattersQuest (Runtime class dictionary)
- gui.server_events.IBattleMattersController - **DECLARES_METHOD** -> gui.server_events.IBattleMattersController.getNotCompletedBattleMattersQuests (Runtime class dictionary)
- gui.server_events.IBattleMattersController - **DECLARES_METHOD** -> gui.server_events.IBattleMattersController.hasAccessToken (Runtime class dictionary)
- gui.server_events.IBattleMattersController - **DECLARES_METHOD** -> gui.server_events.IBattleMattersController.isFinished (Runtime class dictionary)
- gui.server_events.IBattleMattersController - **DECLARES_METHOD** -> gui.server_events.IBattleMattersController.getDelayedRewardCurrencyToken (Runtime class dictionary)
- gui.server_events.IBattleMattersController - **DECLARES_METHOD** -> gui.server_events.IBattleMattersController.hasDelayedRewardsInQuest (Runtime class dictionary)
- gui.server_events.IBattleMattersController - **DECLARES_METHOD** -> gui.server_events.IBattleMattersController.isIntermediateBattleMattersQuestID (Runtime class dictionary)
- gui.server_events.IBattleMattersController - **DECLARES_METHOD** -> gui.server_events.IBattleMattersController.getQuestByIdx (Runtime class dictionary)
- gui.server_events.IBattleMattersController - **DECLARES_METHOD** -> gui.server_events.IBattleMattersController.getDelayedRewardToken (Runtime class dictionary)
- gui.server_events.IBattleMattersController - **DECLARES_PROPERTY** -> gui.server_events.IBattleMattersController.progressWatcher (Runtime property descriptor)
- gui.server_events.IBattleMattersController - **DECLARES_METHOD** -> gui.server_events.IBattleMattersController.isBattleMattersQuest (Runtime class dictionary)
- gui.server_events.IBattleMattersController - **DECLARES_METHOD** -> gui.server_events.IBattleMattersController.getCompletedBattleMattersQuests (Runtime class dictionary)
- gui.server_events.IBattleMattersController - **DECLARES_METHOD** -> gui.server_events.IBattleMattersController.isActive (Runtime class dictionary)
- gui.server_events.IBattleMattersController - **DECLARES_METHOD** -> gui.server_events.IBattleMattersController.getBattleMattersQuests (Runtime class dictionary)
- gui.server_events.IBattleMattersController - **DECLARES_METHOD** -> gui.server_events.IBattleMattersController.showAwardView (Runtime class dictionary)
- gui.server_events.IBattleMattersController - **DECLARES_METHOD** -> gui.server_events.IBattleMattersController.getQuestsWithDelayedReward (Runtime class dictionary)
- gui.server_events.IBattleMattersController - **DECLARES_METHOD** -> gui.server_events.IBattleMattersController.getSelectedVehicle (Runtime class dictionary)
- gui.server_events.IBattleMattersController - **DECLARES_METHOD** -> gui.server_events.IBattleMattersController.isCompensationBattleMattersQuestID (Runtime class dictionary)
- gui.server_events.IBattleMattersController - **DECLARES_METHOD** -> gui.server_events.IBattleMattersController.getCompletedBattleMattersQuestsCount (Runtime class dictionary)
- gui.server_events.IBattleMattersController - **DECLARES_METHOD** -> gui.server_events.IBattleMattersController.isPaused (Runtime class dictionary)
- gui.server_events.IBattleMattersController - **DECLARES_METHOD** -> gui.server_events.IBattleMattersController.isBattleMattersQuestID (Runtime class dictionary)
- gui.server_events.IBattleMattersController - **DECLARES_METHOD** -> gui.server_events.IBattleMattersController.getFinalQuest (Runtime class dictionary)
- gui.server_events - **IMPORTS** -> gui.server_events.modifiers (Runtime module namespace reference)
- gui.server_events - **IMPORTS** -> gui.server_events.anniversary_helper (Runtime module namespace reference)
- gui.server_events - **IMPORTS** -> gui.server_events.personal_progress (Runtime module namespace reference)
- gui.server_events - **IMPORTS** -> gui.server_events.conditions (Runtime module namespace reference)
- gui.server_events - **IMPORTS** -> gui.server_events.pm_constants (Runtime module namespace reference)
- gui.server_events - **IMPORTS** -> gui.server_events.caches (Runtime module namespace reference)