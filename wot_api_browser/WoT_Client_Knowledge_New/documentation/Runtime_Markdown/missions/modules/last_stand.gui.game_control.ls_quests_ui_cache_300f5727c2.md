# last_stand.gui.game_control.ls_quests_ui_cache

- **Source:** REPL
- **Source Status:** CONFIRMED
- **Topic:** Missions and Objectives
- **Identifier:** REPL://module/last_stand.gui.game_control.ls_quests_ui_cache
- **Objects:** 74
- **Updated:** 2026-12-02 11:20:35

## Objects

### last_stand.gui.game_control.ls_quests_ui_cache

- Type: module
- Evidence Levels: CONFIRMED

**Representation:**

last_stand/scripts/client/last_stand/gui/game_control/ls_quests_ui_cache.pyc

**Attributes and Metadata (JSON):**

{
  "attribute_count": 17, 
  "attribute_names": [
    "EVENT_CLIENT_DATA", 
    "Event", 
    "IEventsCache", 
    "ILSQuestsUICache", 
    "LSQuestsUICache", 
    "LS_QUESTS_PREFIX", 
    "absolute_import", 
    "dependency", 
    "g_clientUpdateManager", 
    "typing", 
    "viewitems"
  ]
}

**Additional Topics:** Equipment and Consumables, User Interface

### last_stand.gui.game_control.ls_quests_ui_cache.EVENT_CLIENT_DATA

- Type: class
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "attribute_count": 30, 
  "attribute_names": [
    "ACTION", 
    "ACTION_ENTITIES", 
    "ACTION_ENTITIES_REV", 
    "ACTION_REV", 
    "ANNOUNCED_ACTION_DATA", 
    "ANNOUNCED_ACTION_DATA_REV", 
    "DAILY_QUESTS", 
    "DAILY_QUESTS_REV", 
    "FALLOUT", 
    "FALLOUT_REV", 
    "FEATURES_SWITCH", 
    "FEATURES_SWITCH_REV", 
    "INGAME_EVENTS", 
    "INGAME_EVENTS_REV", 
    "NOTIFICATIONS", 
    "NOTIFICATIONS_REV", 
    "NUMBER_OF_ANNOUNCED_ACTIONS_STEPS", 
    "OFFER", 
    "OFFER_REV", 
    "PERSONAL_QUEST", 
    "PERSONAL_QUEST_REV", 
    "QUEST", 
    "QUEST_REV", 
    "REVISION", 
    "SQUAD_BONUSES", 
    "SQUAD_BONUSES_REV", 
    "WEEKLY_QUESTS", 
    "WEEKLY_QUESTS_REV"
  ], 
  "bases": []
}

**Additional Topics:** Client-Server Communication, Equipment and Consumables, Events and Handlers, User Interface

### last_stand.gui.game_control.ls_quests_ui_cache.EVENT_CLIENT_DATA.REVISION

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (id)

**Attributes and Metadata (JSON):**

{
  "owner_class": "last_stand.gui.game_control.ls_quests_ui_cache.EVENT_CLIENT_DATA"
}

**Additional Topics:** Client-Server Communication, Equipment and Consumables, Events and Handlers, User Interface

### last_stand.gui.game_control.ls_quests_ui_cache.Event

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

**Additional Topics:** Equipment and Consumables, Events and Handlers, User Interface

### last_stand.gui.game_control.ls_quests_ui_cache.Event.clear

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "last_stand.gui.game_control.ls_quests_ui_cache.Event"
}

**Additional Topics:** Equipment and Consumables, Events and Handlers, User Interface

### last_stand.gui.game_control.ls_quests_ui_cache.IEventsCache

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

### last_stand.gui.game_control.ls_quests_ui_cache.IEventsCache.clear

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "last_stand.gui.game_control.ls_quests_ui_cache.IEventsCache"
}

**Additional Topics:** Equipment and Consumables, Events and Handlers, User Interface

### last_stand.gui.game_control.ls_quests_ui_cache.IEventsCache.dailyQuests

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "last_stand.gui.game_control.ls_quests_ui_cache.IEventsCache"
}

**Additional Topics:** Equipment and Consumables, Events and Handlers, User Interface

### last_stand.gui.game_control.ls_quests_ui_cache.IEventsCache.fini

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "last_stand.gui.game_control.ls_quests_ui_cache.IEventsCache"
}

**Additional Topics:** Equipment and Consumables, Events and Handlers, User Interface

### last_stand.gui.game_control.ls_quests_ui_cache.IEventsCache.getActionEntities

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "last_stand.gui.game_control.ls_quests_ui_cache.IEventsCache"
}

**Additional Topics:** Equipment and Consumables, Events and Handlers, User Interface

### last_stand.gui.game_control.ls_quests_ui_cache.IEventsCache.getActions

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "last_stand.gui.game_control.ls_quests_ui_cache.IEventsCache"
}

**Additional Topics:** Equipment and Consumables, Events and Handlers, User Interface

### last_stand.gui.game_control.ls_quests_ui_cache.IEventsCache.getActiveQuests

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "last_stand.gui.game_control.ls_quests_ui_cache.IEventsCache"
}

**Additional Topics:** Equipment and Consumables, Events and Handlers, User Interface

### last_stand.gui.game_control.ls_quests_ui_cache.IEventsCache.getAdvisableQuests

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "last_stand.gui.game_control.ls_quests_ui_cache.IEventsCache"
}

**Additional Topics:** Equipment and Consumables, Events and Handlers, User Interface

### last_stand.gui.game_control.ls_quests_ui_cache.IEventsCache.getAffectedAction

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, item)

**Attributes and Metadata (JSON):**

{
  "owner_class": "last_stand.gui.game_control.ls_quests_ui_cache.IEventsCache"
}

**Additional Topics:** Equipment and Consumables, Events and Handlers, User Interface

### last_stand.gui.game_control.ls_quests_ui_cache.IEventsCache.getAllEvents

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "last_stand.gui.game_control.ls_quests_ui_cache.IEventsCache"
}

**Additional Topics:** Equipment and Consumables, Events and Handlers, User Interface

### last_stand.gui.game_control.ls_quests_ui_cache.IEventsCache.getAllQuests

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "last_stand.gui.game_control.ls_quests_ui_cache.IEventsCache"
}

**Additional Topics:** Equipment and Consumables, Events and Handlers, User Interface

### last_stand.gui.game_control.ls_quests_ui_cache.IEventsCache.getAnnouncedActions

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "last_stand.gui.game_control.ls_quests_ui_cache.IEventsCache"
}

**Additional Topics:** Equipment and Consumables, Events and Handlers, User Interface

### last_stand.gui.game_control.ls_quests_ui_cache.IEventsCache.getBalancedSquadBounds

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "last_stand.gui.game_control.ls_quests_ui_cache.IEventsCache"
}

**Additional Topics:** Equipment and Consumables, Events and Handlers, User Interface

### last_stand.gui.game_control.ls_quests_ui_cache.IEventsCache.getBattleQuests

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "last_stand.gui.game_control.ls_quests_ui_cache.IEventsCache"
}

**Additional Topics:** Battle Logic, Equipment and Consumables, Events and Handlers, User Interface

### last_stand.gui.game_control.ls_quests_ui_cache.IEventsCache.getBoosterAction

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "last_stand.gui.game_control.ls_quests_ui_cache.IEventsCache"
}

**Additional Topics:** Equipment and Consumables, Events and Handlers, User Interface

### last_stand.gui.game_control.ls_quests_ui_cache.IEventsCache.getCompensation

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, tokenID)

**Attributes and Metadata (JSON):**

{
  "owner_class": "last_stand.gui.game_control.ls_quests_ui_cache.IEventsCache"
}

**Additional Topics:** Equipment and Consumables, Events and Handlers, User Interface

### last_stand.gui.game_control.ls_quests_ui_cache.IEventsCache.getCurrentEvents

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "last_stand.gui.game_control.ls_quests_ui_cache.IEventsCache"
}

**Additional Topics:** Equipment and Consumables, Events and Handlers, User Interface

### last_stand.gui.game_control.ls_quests_ui_cache.IEventsCache.getDailyEpicQuest

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "last_stand.gui.game_control.ls_quests_ui_cache.IEventsCache"
}

**Additional Topics:** Equipment and Consumables, Events and Handlers, User Interface

### last_stand.gui.game_control.ls_quests_ui_cache.IEventsCache.getDailyQuests

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "last_stand.gui.game_control.ls_quests_ui_cache.IEventsCache"
}

**Additional Topics:** Equipment and Consumables, Events and Handlers, User Interface

### last_stand.gui.game_control.ls_quests_ui_cache.IEventsCache.getEconomicsAction

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, name)

**Attributes and Metadata (JSON):**

{
  "owner_class": "last_stand.gui.game_control.ls_quests_ui_cache.IEventsCache"
}

**Additional Topics:** Equipment and Consumables, Events and Handlers, User Interface

### last_stand.gui.game_control.ls_quests_ui_cache.IEventsCache.getEvents

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "last_stand.gui.game_control.ls_quests_ui_cache.IEventsCache"
}

**Additional Topics:** Equipment and Consumables, Events and Handlers, User Interface

### last_stand.gui.game_control.ls_quests_ui_cache.IEventsCache.getFutureEvents

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "last_stand.gui.game_control.ls_quests_ui_cache.IEventsCache"
}

**Additional Topics:** Equipment and Consumables, Events and Handlers, User Interface

### last_stand.gui.game_control.ls_quests_ui_cache.IEventsCache.getGroups

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "last_stand.gui.game_control.ls_quests_ui_cache.IEventsCache"
}

**Additional Topics:** Equipment and Consumables, Events and Handlers, User Interface

### last_stand.gui.game_control.ls_quests_ui_cache.IEventsCache.getHiddenQuests

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "last_stand.gui.game_control.ls_quests_ui_cache.IEventsCache"
}

**Additional Topics:** Equipment and Consumables, Events and Handlers, User Interface

### last_stand.gui.game_control.ls_quests_ui_cache.IEventsCache.getItemAction

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "last_stand.gui.game_control.ls_quests_ui_cache.IEventsCache"
}

**Additional Topics:** Equipment and Consumables, Events and Handlers, User Interface

### last_stand.gui.game_control.ls_quests_ui_cache.IEventsCache.getLobbyHeaderTabCounter

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "last_stand.gui.game_control.ls_quests_ui_cache.IEventsCache"
}

**Additional Topics:** Statistics and Analytics, Equipment and Consumables, Events and Handlers, User Interface

### last_stand.gui.game_control.ls_quests_ui_cache.IEventsCache.getLockedPersonalMissions

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "last_stand.gui.game_control.ls_quests_ui_cache.IEventsCache"
}

### last_stand.gui.game_control.ls_quests_ui_cache.IEventsCache.getLockedQuestTypes

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, branch)

**Attributes and Metadata (JSON):**

{
  "owner_class": "last_stand.gui.game_control.ls_quests_ui_cache.IEventsCache"
}

**Additional Topics:** Equipment and Consumables, Events and Handlers, User Interface

### last_stand.gui.game_control.ls_quests_ui_cache.IEventsCache.getMotiveQuests

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "last_stand.gui.game_control.ls_quests_ui_cache.IEventsCache"
}

**Additional Topics:** Equipment and Consumables, Events and Handlers, User Interface

### last_stand.gui.game_control.ls_quests_ui_cache.IEventsCache.getPersonalMissions

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "last_stand.gui.game_control.ls_quests_ui_cache.IEventsCache"
}

### last_stand.gui.game_control.ls_quests_ui_cache.IEventsCache.getPremiumQuests

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "last_stand.gui.game_control.ls_quests_ui_cache.IEventsCache"
}

**Additional Topics:** Equipment and Consumables, Events and Handlers, User Interface, Store and Purchases

### last_stand.gui.game_control.ls_quests_ui_cache.IEventsCache.getProgressiveReward

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "last_stand.gui.game_control.ls_quests_ui_cache.IEventsCache"
}

**Additional Topics:** Equipment and Consumables, Events and Handlers, User Interface, Progression and Economy

### last_stand.gui.game_control.ls_quests_ui_cache.IEventsCache.getQuestByID

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, qID)

**Attributes and Metadata (JSON):**

{
  "owner_class": "last_stand.gui.game_control.ls_quests_ui_cache.IEventsCache"
}

**Additional Topics:** Equipment and Consumables, Events and Handlers, User Interface

### last_stand.gui.game_control.ls_quests_ui_cache.IEventsCache.getQuests

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "last_stand.gui.game_control.ls_quests_ui_cache.IEventsCache"
}

**Additional Topics:** Equipment and Consumables, Events and Handlers, User Interface

### last_stand.gui.game_control.ls_quests_ui_cache.IEventsCache.getQuestsByIDs

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, qIDs)

**Attributes and Metadata (JSON):**

{
  "owner_class": "last_stand.gui.game_control.ls_quests_ui_cache.IEventsCache"
}

**Additional Topics:** Equipment and Consumables, Events and Handlers, User Interface

### last_stand.gui.game_control.ls_quests_ui_cache.IEventsCache.getQuestsByTokenBonus

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, token)

**Attributes and Metadata (JSON):**

{
  "owner_class": "last_stand.gui.game_control.ls_quests_ui_cache.IEventsCache"
}

**Additional Topics:** Equipment and Consumables, Events and Handlers, User Interface

### last_stand.gui.game_control.ls_quests_ui_cache.IEventsCache.getQuestsByTokenRequirement

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, token)

**Attributes and Metadata (JSON):**

{
  "owner_class": "last_stand.gui.game_control.ls_quests_ui_cache.IEventsCache"
}

**Additional Topics:** Equipment and Consumables, Events and Handlers, User Interface

### last_stand.gui.game_control.ls_quests_ui_cache.IEventsCache.getQuestsDossierBonuses

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "last_stand.gui.game_control.ls_quests_ui_cache.IEventsCache"
}

**Additional Topics:** Equipment and Consumables, Events and Handlers, User Interface

### last_stand.gui.game_control.ls_quests_ui_cache.IEventsCache.getRankedQuests

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "last_stand.gui.game_control.ls_quests_ui_cache.IEventsCache"
}

**Additional Topics:** Battle Modes and Scenarios, Equipment and Consumables, Events and Handlers, User Interface

### last_stand.gui.game_control.ls_quests_ui_cache.IEventsCache.getRentAction

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, item, rentPackage)

**Attributes and Metadata (JSON):**

{
  "owner_class": "last_stand.gui.game_control.ls_quests_ui_cache.IEventsCache"
}

**Additional Topics:** Equipment and Consumables, Events and Handlers, User Interface

### last_stand.gui.game_control.ls_quests_ui_cache.IEventsCache.getSquadBonusLevelDistance

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "last_stand.gui.game_control.ls_quests_ui_cache.IEventsCache"
}

**Additional Topics:** Equipment and Consumables, Events and Handlers, User Interface

### last_stand.gui.game_control.ls_quests_ui_cache.IEventsCache.getSquadPenaltyLevelDistance

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "last_stand.gui.game_control.ls_quests_ui_cache.IEventsCache"
}

**Additional Topics:** Equipment and Consumables, Events and Handlers, User Interface

### last_stand.gui.game_control.ls_quests_ui_cache.IEventsCache.getSquadXPFactor

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "last_stand.gui.game_control.ls_quests_ui_cache.IEventsCache"
}

**Additional Topics:** Equipment and Consumables, Events and Handlers, User Interface

### last_stand.gui.game_control.ls_quests_ui_cache.IEventsCache.getSquadZeroBonuses

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "last_stand.gui.game_control.ls_quests_ui_cache.IEventsCache"
}

**Additional Topics:** Equipment and Consumables, Events and Handlers, User Interface

### last_stand.gui.game_control.ls_quests_ui_cache.IEventsCache.getUngroupedBasicQuestByID

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, qID)

**Attributes and Metadata (JSON):**

{
  "owner_class": "last_stand.gui.game_control.ls_quests_ui_cache.IEventsCache"
}

**Additional Topics:** Equipment and Consumables, Events and Handlers, User Interface

### last_stand.gui.game_control.ls_quests_ui_cache.IEventsCache.getWeeklyQuests

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "last_stand.gui.game_control.ls_quests_ui_cache.IEventsCache"
}

**Additional Topics:** Equipment and Consumables, Events and Handlers, User Interface

### last_stand.gui.game_control.ls_quests_ui_cache.IEventsCache.hasQuestDelayedRewards

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, questID)

**Attributes and Metadata (JSON):**

{
  "owner_class": "last_stand.gui.game_control.ls_quests_ui_cache.IEventsCache"
}

**Additional Topics:** Equipment and Consumables, Events and Handlers, User Interface, Progression and Economy

### last_stand.gui.game_control.ls_quests_ui_cache.IEventsCache.init

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "last_stand.gui.game_control.ls_quests_ui_cache.IEventsCache"
}

**Additional Topics:** Equipment and Consumables, Events and Handlers, User Interface

### last_stand.gui.game_control.ls_quests_ui_cache.IEventsCache.isBalancedSquadEnabled

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "last_stand.gui.game_control.ls_quests_ui_cache.IEventsCache"
}

**Additional Topics:** Equipment and Consumables, Events and Handlers, User Interface

### last_stand.gui.game_control.ls_quests_ui_cache.IEventsCache.isSquadXpFactorsEnabled

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "last_stand.gui.game_control.ls_quests_ui_cache.IEventsCache"
}

**Additional Topics:** Equipment and Consumables, Events and Handlers, User Interface

### last_stand.gui.game_control.ls_quests_ui_cache.IEventsCache.isStarted

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "last_stand.gui.game_control.ls_quests_ui_cache.IEventsCache"
}

**Additional Topics:** Equipment and Consumables, Events and Handlers, User Interface

### last_stand.gui.game_control.ls_quests_ui_cache.IEventsCache.prefetcher

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "last_stand.gui.game_control.ls_quests_ui_cache.IEventsCache"
}

**Additional Topics:** Equipment and Consumables, Events and Handlers, User Interface

### last_stand.gui.game_control.ls_quests_ui_cache.IEventsCache.questsProgress

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "last_stand.gui.game_control.ls_quests_ui_cache.IEventsCache"
}

**Additional Topics:** Equipment and Consumables, Events and Handlers, User Interface

### last_stand.gui.game_control.ls_quests_ui_cache.IEventsCache.start

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "last_stand.gui.game_control.ls_quests_ui_cache.IEventsCache"
}

**Additional Topics:** Equipment and Consumables, Events and Handlers, User Interface

### last_stand.gui.game_control.ls_quests_ui_cache.IEventsCache.stop

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "last_stand.gui.game_control.ls_quests_ui_cache.IEventsCache"
}

**Additional Topics:** Equipment and Consumables, Events and Handlers, User Interface

### last_stand.gui.game_control.ls_quests_ui_cache.IEventsCache.update

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "last_stand.gui.game_control.ls_quests_ui_cache.IEventsCache"
}

**Additional Topics:** Equipment and Consumables, Events and Handlers, User Interface

### last_stand.gui.game_control.ls_quests_ui_cache.IEventsCache.waitForSync

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "last_stand.gui.game_control.ls_quests_ui_cache.IEventsCache"
}

**Additional Topics:** Client-Server Communication, Equipment and Consumables, Events and Handlers, User Interface

### last_stand.gui.game_control.ls_quests_ui_cache.ILSQuestsUICache

- Type: class
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "attribute_count": 5, 
  "attribute_names": [
    "getQuests", 
    "onCacheUpdated", 
    "onSyncCompleted"
  ], 
  "bases": [
    "skeletons.gui.game_control.IGameController"
  ]
}

**Additional Topics:** Equipment and Consumables, User Interface

### last_stand.gui.game_control.ls_quests_ui_cache.ILSQuestsUICache.getQuests

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "last_stand.gui.game_control.ls_quests_ui_cache.ILSQuestsUICache"
}

**Additional Topics:** Equipment and Consumables, User Interface

### last_stand.gui.game_control.ls_quests_ui_cache.LSQuestsUICache

- Type: class
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "attribute_count": 10, 
  "attribute_names": [
    "_eventsCache", 
    "_onQuestsUpdated", 
    "_onSyncCompleted", 
    "_updateCache", 
    "fini", 
    "getQuests", 
    "onLobbyStarted"
  ], 
  "bases": [
    "last_stand.skeletons.ls_quests_ui_cache.ILSQuestsUICache"
  ]
}

**Additional Topics:** Equipment and Consumables, User Interface

### last_stand.gui.game_control.ls_quests_ui_cache.LSQuestsUICache._onQuestsUpdated

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, _)

**Attributes and Metadata (JSON):**

{
  "owner_class": "last_stand.gui.game_control.ls_quests_ui_cache.LSQuestsUICache"
}

**Additional Topics:** Equipment and Consumables, User Interface

### last_stand.gui.game_control.ls_quests_ui_cache.LSQuestsUICache._onSyncCompleted

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, *_)

**Attributes and Metadata (JSON):**

{
  "owner_class": "last_stand.gui.game_control.ls_quests_ui_cache.LSQuestsUICache"
}

**Additional Topics:** Client-Server Communication, Equipment and Consumables, User Interface

### last_stand.gui.game_control.ls_quests_ui_cache.LSQuestsUICache._updateCache

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "last_stand.gui.game_control.ls_quests_ui_cache.LSQuestsUICache"
}

**Additional Topics:** Equipment and Consumables, User Interface

### last_stand.gui.game_control.ls_quests_ui_cache.LSQuestsUICache.fini

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "last_stand.gui.game_control.ls_quests_ui_cache.LSQuestsUICache"
}

**Additional Topics:** Equipment and Consumables, User Interface

### last_stand.gui.game_control.ls_quests_ui_cache.LSQuestsUICache.getQuests

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "last_stand.gui.game_control.ls_quests_ui_cache.LSQuestsUICache"
}

**Additional Topics:** Equipment and Consumables, User Interface

### last_stand.gui.game_control.ls_quests_ui_cache.LSQuestsUICache.onLobbyStarted

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, ctx)

**Attributes and Metadata (JSON):**

{
  "owner_class": "last_stand.gui.game_control.ls_quests_ui_cache.LSQuestsUICache"
}

**Additional Topics:** Equipment and Consumables, User Interface

### last_stand.gui.game_control.ls_quests_ui_cache.LS_QUESTS_PREFIX

- Type: constant
- Evidence Levels: CONFIRMED

**Representation:**

ls_

**Attributes and Metadata (JSON):**

{
  "value_type": "__builtin__.str"
}

**Additional Topics:** Equipment and Consumables, User Interface

### last_stand.gui.game_control.ls_quests_ui_cache.g_clientUpdateManager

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

**Additional Topics:** Client-Server Communication, Equipment and Consumables, User Interface

### last_stand.gui.game_control.ls_quests_ui_cache.viewitems

- Type: function
- Evidence Levels: CONFIRMED
- Signature: (obj, **kwargs)

**Attributes and Metadata (JSON):**

{
  "callable": true
}

**Additional Topics:** User Interface, Equipment and Consumables

## Relationships

- last_stand.gui.game_control.ls_quests_ui_cache.IEventsCache - **INHERITS** -> __builtin__.object (Runtime class __bases__)
- last_stand.gui.game_control.ls_quests_ui_cache.IEventsCache - **DECLARES_PROPERTY** -> last_stand.gui.game_control.ls_quests_ui_cache.IEventsCache.dailyQuests (Runtime property descriptor)
- last_stand.gui.game_control.ls_quests_ui_cache.IEventsCache - **DECLARES_METHOD** -> last_stand.gui.game_control.ls_quests_ui_cache.IEventsCache.getSquadXPFactor (Runtime class dictionary)
- last_stand.gui.game_control.ls_quests_ui_cache.IEventsCache - **DECLARES_METHOD** -> last_stand.gui.game_control.ls_quests_ui_cache.IEventsCache.getGroups (Runtime class dictionary)
- last_stand.gui.game_control.ls_quests_ui_cache.IEventsCache - **DECLARES_PROPERTY** -> last_stand.gui.game_control.ls_quests_ui_cache.IEventsCache.prefetcher (Runtime property descriptor)
- last_stand.gui.game_control.ls_quests_ui_cache.IEventsCache - **DECLARES_METHOD** -> last_stand.gui.game_control.ls_quests_ui_cache.IEventsCache.fini (Runtime class dictionary)
- last_stand.gui.game_control.ls_quests_ui_cache.IEventsCache - **DECLARES_METHOD** -> last_stand.gui.game_control.ls_quests_ui_cache.IEventsCache.getAnnouncedActions (Runtime class dictionary)
- last_stand.gui.game_control.ls_quests_ui_cache.IEventsCache - **DECLARES_METHOD** -> last_stand.gui.game_control.ls_quests_ui_cache.IEventsCache.getActiveQuests (Runtime class dictionary)
- last_stand.gui.game_control.ls_quests_ui_cache.IEventsCache - **DECLARES_METHOD** -> last_stand.gui.game_control.ls_quests_ui_cache.IEventsCache.getAllQuests (Runtime class dictionary)
- last_stand.gui.game_control.ls_quests_ui_cache.IEventsCache - **DECLARES_PROPERTY** -> last_stand.gui.game_control.ls_quests_ui_cache.IEventsCache.questsProgress (Runtime property descriptor)
- last_stand.gui.game_control.ls_quests_ui_cache.IEventsCache - **DECLARES_METHOD** -> last_stand.gui.game_control.ls_quests_ui_cache.IEventsCache.getCompensation (Runtime class dictionary)
- last_stand.gui.game_control.ls_quests_ui_cache.IEventsCache - **DECLARES_METHOD** -> last_stand.gui.game_control.ls_quests_ui_cache.IEventsCache.getQuestsByIDs (Runtime class dictionary)
- last_stand.gui.game_control.ls_quests_ui_cache.IEventsCache - **DECLARES_METHOD** -> last_stand.gui.game_control.ls_quests_ui_cache.IEventsCache.getLobbyHeaderTabCounter (Runtime class dictionary)
- last_stand.gui.game_control.ls_quests_ui_cache.IEventsCache - **DECLARES_METHOD** -> last_stand.gui.game_control.ls_quests_ui_cache.IEventsCache.isBalancedSquadEnabled (Runtime class dictionary)
- last_stand.gui.game_control.ls_quests_ui_cache.IEventsCache - **DECLARES_METHOD** -> last_stand.gui.game_control.ls_quests_ui_cache.IEventsCache.getBattleQuests (Runtime class dictionary)
- last_stand.gui.game_control.ls_quests_ui_cache.IEventsCache - **DECLARES_METHOD** -> last_stand.gui.game_control.ls_quests_ui_cache.IEventsCache.getQuestsByTokenRequirement (Runtime class dictionary)
- last_stand.gui.game_control.ls_quests_ui_cache.IEventsCache - **DECLARES_PROPERTY** -> last_stand.gui.game_control.ls_quests_ui_cache.IEventsCache.isStarted (Runtime property descriptor)
- last_stand.gui.game_control.ls_quests_ui_cache.IEventsCache - **DECLARES_METHOD** -> last_stand.gui.game_control.ls_quests_ui_cache.IEventsCache.getCurrentEvents (Runtime class dictionary)
- last_stand.gui.game_control.ls_quests_ui_cache.IEventsCache - **DECLARES_METHOD** -> last_stand.gui.game_control.ls_quests_ui_cache.IEventsCache.start (Runtime class dictionary)
- last_stand.gui.game_control.ls_quests_ui_cache.IEventsCache - **DECLARES_METHOD** -> last_stand.gui.game_control.ls_quests_ui_cache.IEventsCache.isSquadXpFactorsEnabled (Runtime class dictionary)
- last_stand.gui.game_control.ls_quests_ui_cache.IEventsCache - **DECLARES_METHOD** -> last_stand.gui.game_control.ls_quests_ui_cache.IEventsCache.getQuests (Runtime class dictionary)
- last_stand.gui.game_control.ls_quests_ui_cache.IEventsCache - **DECLARES_METHOD** -> last_stand.gui.game_control.ls_quests_ui_cache.IEventsCache.getPremiumQuests (Runtime class dictionary)
- last_stand.gui.game_control.ls_quests_ui_cache.IEventsCache - **DECLARES_METHOD** -> last_stand.gui.game_control.ls_quests_ui_cache.IEventsCache.getMotiveQuests (Runtime class dictionary)
- last_stand.gui.game_control.ls_quests_ui_cache.IEventsCache - **DECLARES_METHOD** -> last_stand.gui.game_control.ls_quests_ui_cache.IEventsCache.getDailyQuests (Runtime class dictionary)
- last_stand.gui.game_control.ls_quests_ui_cache.IEventsCache - **DECLARES_PROPERTY** -> last_stand.gui.game_control.ls_quests_ui_cache.IEventsCache.waitForSync (Runtime property descriptor)
- last_stand.gui.game_control.ls_quests_ui_cache.IEventsCache - **DECLARES_METHOD** -> last_stand.gui.game_control.ls_quests_ui_cache.IEventsCache.stop (Runtime class dictionary)
- last_stand.gui.game_control.ls_quests_ui_cache.IEventsCache - **DECLARES_METHOD** -> last_stand.gui.game_control.ls_quests_ui_cache.IEventsCache.getLockedPersonalMissions (Runtime class dictionary)
- last_stand.gui.game_control.ls_quests_ui_cache.IEventsCache - **DECLARES_METHOD** -> last_stand.gui.game_control.ls_quests_ui_cache.IEventsCache.getUngroupedBasicQuestByID (Runtime class dictionary)
- last_stand.gui.game_control.ls_quests_ui_cache.IEventsCache - **DECLARES_METHOD** -> last_stand.gui.game_control.ls_quests_ui_cache.IEventsCache.getActionEntities (Runtime class dictionary)
- last_stand.gui.game_control.ls_quests_ui_cache.IEventsCache - **DECLARES_METHOD** -> last_stand.gui.game_control.ls_quests_ui_cache.IEventsCache.getRankedQuests (Runtime class dictionary)
- last_stand.gui.game_control.ls_quests_ui_cache.IEventsCache - **DECLARES_METHOD** -> last_stand.gui.game_control.ls_quests_ui_cache.IEventsCache.init (Runtime class dictionary)
- last_stand.gui.game_control.ls_quests_ui_cache.IEventsCache - **DECLARES_METHOD** -> last_stand.gui.game_control.ls_quests_ui_cache.IEventsCache.getAllEvents (Runtime class dictionary)
- last_stand.gui.game_control.ls_quests_ui_cache.IEventsCache - **DECLARES_METHOD** -> last_stand.gui.game_control.ls_quests_ui_cache.IEventsCache.getWeeklyQuests (Runtime class dictionary)
- last_stand.gui.game_control.ls_quests_ui_cache.IEventsCache - **DECLARES_METHOD** -> last_stand.gui.game_control.ls_quests_ui_cache.IEventsCache.clear (Runtime class dictionary)
- last_stand.gui.game_control.ls_quests_ui_cache.IEventsCache - **DECLARES_METHOD** -> last_stand.gui.game_control.ls_quests_ui_cache.IEventsCache.getHiddenQuests (Runtime class dictionary)
- last_stand.gui.game_control.ls_quests_ui_cache.IEventsCache - **DECLARES_METHOD** -> last_stand.gui.game_control.ls_quests_ui_cache.IEventsCache.getQuestByID (Runtime class dictionary)
- last_stand.gui.game_control.ls_quests_ui_cache.IEventsCache - **DECLARES_METHOD** -> last_stand.gui.game_control.ls_quests_ui_cache.IEventsCache.getAffectedAction (Runtime class dictionary)
- last_stand.gui.game_control.ls_quests_ui_cache.IEventsCache - **DECLARES_METHOD** -> last_stand.gui.game_control.ls_quests_ui_cache.IEventsCache.getSquadBonusLevelDistance (Runtime class dictionary)
- last_stand.gui.game_control.ls_quests_ui_cache.IEventsCache - **DECLARES_METHOD** -> last_stand.gui.game_control.ls_quests_ui_cache.IEventsCache.getProgressiveReward (Runtime class dictionary)
- last_stand.gui.game_control.ls_quests_ui_cache.IEventsCache - **DECLARES_METHOD** -> last_stand.gui.game_control.ls_quests_ui_cache.IEventsCache.getRentAction (Runtime class dictionary)
- last_stand.gui.game_control.ls_quests_ui_cache.IEventsCache - **DECLARES_METHOD** -> last_stand.gui.game_control.ls_quests_ui_cache.IEventsCache.getEvents (Runtime class dictionary)
- last_stand.gui.game_control.ls_quests_ui_cache.IEventsCache - **DECLARES_METHOD** -> last_stand.gui.game_control.ls_quests_ui_cache.IEventsCache.getEconomicsAction (Runtime class dictionary)
- last_stand.gui.game_control.ls_quests_ui_cache.IEventsCache - **DECLARES_METHOD** -> last_stand.gui.game_control.ls_quests_ui_cache.IEventsCache.getLockedQuestTypes (Runtime class dictionary)
- last_stand.gui.game_control.ls_quests_ui_cache.IEventsCache - **DECLARES_METHOD** -> last_stand.gui.game_control.ls_quests_ui_cache.IEventsCache.hasQuestDelayedRewards (Runtime class dictionary)
- last_stand.gui.game_control.ls_quests_ui_cache.IEventsCache - **DECLARES_METHOD** -> last_stand.gui.game_control.ls_quests_ui_cache.IEventsCache.getActions (Runtime class dictionary)
- last_stand.gui.game_control.ls_quests_ui_cache.IEventsCache - **DECLARES_METHOD** -> last_stand.gui.game_control.ls_quests_ui_cache.IEventsCache.getSquadZeroBonuses (Runtime class dictionary)
- last_stand.gui.game_control.ls_quests_ui_cache.IEventsCache - **DECLARES_METHOD** -> last_stand.gui.game_control.ls_quests_ui_cache.IEventsCache.getBalancedSquadBounds (Runtime class dictionary)
- last_stand.gui.game_control.ls_quests_ui_cache.IEventsCache - **DECLARES_METHOD** -> last_stand.gui.game_control.ls_quests_ui_cache.IEventsCache.update (Runtime class dictionary)
- last_stand.gui.game_control.ls_quests_ui_cache.IEventsCache - **DECLARES_METHOD** -> last_stand.gui.game_control.ls_quests_ui_cache.IEventsCache.getAdvisableQuests (Runtime class dictionary)
- last_stand.gui.game_control.ls_quests_ui_cache.IEventsCache - **DECLARES_METHOD** -> last_stand.gui.game_control.ls_quests_ui_cache.IEventsCache.getPersonalMissions (Runtime class dictionary)
- last_stand.gui.game_control.ls_quests_ui_cache.IEventsCache - **DECLARES_METHOD** -> last_stand.gui.game_control.ls_quests_ui_cache.IEventsCache.getQuestsByTokenBonus (Runtime class dictionary)
- last_stand.gui.game_control.ls_quests_ui_cache.IEventsCache - **DECLARES_METHOD** -> last_stand.gui.game_control.ls_quests_ui_cache.IEventsCache.getItemAction (Runtime class dictionary)
- last_stand.gui.game_control.ls_quests_ui_cache.IEventsCache - **DECLARES_METHOD** -> last_stand.gui.game_control.ls_quests_ui_cache.IEventsCache.getBoosterAction (Runtime class dictionary)
- last_stand.gui.game_control.ls_quests_ui_cache.IEventsCache - **DECLARES_METHOD** -> last_stand.gui.game_control.ls_quests_ui_cache.IEventsCache.getDailyEpicQuest (Runtime class dictionary)
- last_stand.gui.game_control.ls_quests_ui_cache.IEventsCache - **DECLARES_METHOD** -> last_stand.gui.game_control.ls_quests_ui_cache.IEventsCache.getSquadPenaltyLevelDistance (Runtime class dictionary)
- last_stand.gui.game_control.ls_quests_ui_cache.IEventsCache - **DECLARES_METHOD** -> last_stand.gui.game_control.ls_quests_ui_cache.IEventsCache.getQuestsDossierBonuses (Runtime class dictionary)
- last_stand.gui.game_control.ls_quests_ui_cache.IEventsCache - **DECLARES_METHOD** -> last_stand.gui.game_control.ls_quests_ui_cache.IEventsCache.getFutureEvents (Runtime class dictionary)
- last_stand.gui.game_control.ls_quests_ui_cache.LSQuestsUICache - **INHERITS** -> last_stand.skeletons.ls_quests_ui_cache.ILSQuestsUICache (Runtime class __bases__)
- last_stand.gui.game_control.ls_quests_ui_cache.LSQuestsUICache - **DECLARES_METHOD** -> last_stand.gui.game_control.ls_quests_ui_cache.LSQuestsUICache._onSyncCompleted (Runtime class dictionary)
- last_stand.gui.game_control.ls_quests_ui_cache.LSQuestsUICache - **DECLARES_METHOD** -> last_stand.gui.game_control.ls_quests_ui_cache.LSQuestsUICache._onQuestsUpdated (Runtime class dictionary)
- last_stand.gui.game_control.ls_quests_ui_cache.LSQuestsUICache - **DECLARES_METHOD** -> last_stand.gui.game_control.ls_quests_ui_cache.LSQuestsUICache.onLobbyStarted (Runtime class dictionary)
- last_stand.gui.game_control.ls_quests_ui_cache.LSQuestsUICache - **DECLARES_METHOD** -> last_stand.gui.game_control.ls_quests_ui_cache.LSQuestsUICache.fini (Runtime class dictionary)
- last_stand.gui.game_control.ls_quests_ui_cache.LSQuestsUICache - **DECLARES_METHOD** -> last_stand.gui.game_control.ls_quests_ui_cache.LSQuestsUICache.getQuests (Runtime class dictionary)
- last_stand.gui.game_control.ls_quests_ui_cache.LSQuestsUICache - **DECLARES_METHOD** -> last_stand.gui.game_control.ls_quests_ui_cache.LSQuestsUICache._updateCache (Runtime class dictionary)
- last_stand.gui.game_control.ls_quests_ui_cache.Event - **INHERITS** -> __builtin__.list (Runtime class __bases__)
- last_stand.gui.game_control.ls_quests_ui_cache.Event - **DECLARES_METHOD** -> last_stand.gui.game_control.ls_quests_ui_cache.Event.clear (Runtime class dictionary)
- last_stand.gui.game_control.ls_quests_ui_cache - **IMPORTS** -> helpers.dependency (Runtime module namespace reference)
- last_stand.gui.game_control.ls_quests_ui_cache - **EXPOSES_RUNTIME_INSTANCE** -> gui.ClientUpdateManager._ClientUpdateManager (Instance found in module global namespace)
- last_stand.gui.game_control.ls_quests_ui_cache - **IMPORTS** -> typing (Runtime module namespace reference)
- last_stand.gui.game_control.ls_quests_ui_cache.EVENT_CLIENT_DATA - **DECLARES_METHOD** -> last_stand.gui.game_control.ls_quests_ui_cache.EVENT_CLIENT_DATA.REVISION (Runtime class dictionary)
- last_stand.gui.game_control.ls_quests_ui_cache.ILSQuestsUICache - **INHERITS** -> skeletons.gui.game_control.IGameController (Runtime class __bases__)
- last_stand.gui.game_control.ls_quests_ui_cache.ILSQuestsUICache - **DECLARES_METHOD** -> last_stand.gui.game_control.ls_quests_ui_cache.ILSQuestsUICache.getQuests (Runtime class dictionary)