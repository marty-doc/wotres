# grinch_progression.gui.impl.lobby.views.quests_helper

- **Source:** REPL
- **Source Status:** CONFIRMED
- **Topic:** User Interface
- **Identifier:** REPL://module/grinch_progression.gui.impl.lobby.views.quests_helper
- **Objects:** 85
- **Updated:** 2026-12-02 11:00:37

## Objects

### grinch_progression.gui.impl.lobby.views.quests_helper

- Type: module
- Evidence Levels: CONFIRMED

**Representation:**

grinch_progression/scripts/client/grinch_progression/gui/impl/lobby/views/quests_helper.pyc

**Attributes and Metadata (JSON):**

{
  "attribute_count": 37, 
  "attribute_names": [
    "CHAPTER", 
    "Complexity", 
    "IEventsCache", 
    "PREFIX", 
    "RANDOM", 
    "SEPARATOR", 
    "SPECIAL_ADD_PREFIX", 
    "VehicleRole", 
    "VehicleRoleStr", 
    "_STRING_TYPES", 
    "_splitQuestID", 
    "absolute_import", 
    "areAllQuestsCompleted", 
    "dependency", 
    "getChupterNum", 
    "getDailyModifiersQuest", 
    "getRoleStr", 
    "getSpecialQuestQuestByToken", 
    "getSpecialQuestQuests", 
    "getWeekendQuests", 
    "isDailyModifiersQuest", 
    "isGrinchQuest", 
    "isGrinchRandom", 
    "isGrinchWeekendQuestID", 
    "isSpecialQuest", 
    "isSpecialQuestQuest", 
    "makeSpecialQuestIDFromToken", 
    "sortRandomDailyQuestKey", 
    "sortWeekendQuestKey", 
    "typing", 
    "vehicleRoleStrToModel"
  ]
}

**Additional Topics:** Equipment and Consumables, Missions and Objectives, Progression and Economy

### grinch_progression.gui.impl.lobby.views.quests_helper.CHAPTER

- Type: constant
- Evidence Levels: CONFIRMED

**Representation:**

chapter

**Attributes and Metadata (JSON):**

{
  "value_type": "__builtin__.str"
}

**Additional Topics:** Equipment and Consumables, Missions and Objectives, Progression and Economy

### grinch_progression.gui.impl.lobby.views.quests_helper.Complexity

- Type: class
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "attribute_count": 8, 
  "attribute_names": [
    "ALL", 
    "EASY", 
    "HARD", 
    "MEDIUM"
  ], 
  "bases": [
    "__builtin__.object"
  ]
}

**Additional Topics:** Equipment and Consumables, Missions and Objectives, Progression and Economy

### grinch_progression.gui.impl.lobby.views.quests_helper.IEventsCache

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

**Additional Topics:** Equipment and Consumables, Events and Handlers, Missions and Objectives, Progression and Economy

### grinch_progression.gui.impl.lobby.views.quests_helper.IEventsCache.clear

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "grinch_progression.gui.impl.lobby.views.quests_helper.IEventsCache"
}

**Additional Topics:** Equipment and Consumables, Events and Handlers, Missions and Objectives, Progression and Economy

### grinch_progression.gui.impl.lobby.views.quests_helper.IEventsCache.dailyQuests

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "grinch_progression.gui.impl.lobby.views.quests_helper.IEventsCache"
}

**Additional Topics:** Equipment and Consumables, Events and Handlers, Missions and Objectives, Progression and Economy

### grinch_progression.gui.impl.lobby.views.quests_helper.IEventsCache.fini

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "grinch_progression.gui.impl.lobby.views.quests_helper.IEventsCache"
}

**Additional Topics:** Equipment and Consumables, Events and Handlers, Missions and Objectives, Progression and Economy

### grinch_progression.gui.impl.lobby.views.quests_helper.IEventsCache.getActionEntities

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "grinch_progression.gui.impl.lobby.views.quests_helper.IEventsCache"
}

**Additional Topics:** Equipment and Consumables, Events and Handlers, Missions and Objectives, Progression and Economy

### grinch_progression.gui.impl.lobby.views.quests_helper.IEventsCache.getActions

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "grinch_progression.gui.impl.lobby.views.quests_helper.IEventsCache"
}

**Additional Topics:** Equipment and Consumables, Events and Handlers, Missions and Objectives, Progression and Economy

### grinch_progression.gui.impl.lobby.views.quests_helper.IEventsCache.getActiveQuests

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "grinch_progression.gui.impl.lobby.views.quests_helper.IEventsCache"
}

**Additional Topics:** Equipment and Consumables, Events and Handlers, Missions and Objectives, Progression and Economy

### grinch_progression.gui.impl.lobby.views.quests_helper.IEventsCache.getAdvisableQuests

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "grinch_progression.gui.impl.lobby.views.quests_helper.IEventsCache"
}

**Additional Topics:** Equipment and Consumables, Events and Handlers, Missions and Objectives, Progression and Economy

### grinch_progression.gui.impl.lobby.views.quests_helper.IEventsCache.getAffectedAction

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, item)

**Attributes and Metadata (JSON):**

{
  "owner_class": "grinch_progression.gui.impl.lobby.views.quests_helper.IEventsCache"
}

**Additional Topics:** Equipment and Consumables, Events and Handlers, Missions and Objectives, Progression and Economy

### grinch_progression.gui.impl.lobby.views.quests_helper.IEventsCache.getAllEvents

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "grinch_progression.gui.impl.lobby.views.quests_helper.IEventsCache"
}

**Additional Topics:** Equipment and Consumables, Events and Handlers, Missions and Objectives, Progression and Economy

### grinch_progression.gui.impl.lobby.views.quests_helper.IEventsCache.getAllQuests

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "grinch_progression.gui.impl.lobby.views.quests_helper.IEventsCache"
}

**Additional Topics:** Equipment and Consumables, Events and Handlers, Missions and Objectives, Progression and Economy

### grinch_progression.gui.impl.lobby.views.quests_helper.IEventsCache.getAnnouncedActions

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "grinch_progression.gui.impl.lobby.views.quests_helper.IEventsCache"
}

**Additional Topics:** Equipment and Consumables, Events and Handlers, Missions and Objectives, Progression and Economy

### grinch_progression.gui.impl.lobby.views.quests_helper.IEventsCache.getBalancedSquadBounds

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "grinch_progression.gui.impl.lobby.views.quests_helper.IEventsCache"
}

**Additional Topics:** Equipment and Consumables, Events and Handlers, Missions and Objectives, Progression and Economy

### grinch_progression.gui.impl.lobby.views.quests_helper.IEventsCache.getBattleQuests

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "grinch_progression.gui.impl.lobby.views.quests_helper.IEventsCache"
}

**Additional Topics:** Battle Logic, Equipment and Consumables, Events and Handlers, Missions and Objectives

### grinch_progression.gui.impl.lobby.views.quests_helper.IEventsCache.getBoosterAction

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "grinch_progression.gui.impl.lobby.views.quests_helper.IEventsCache"
}

**Additional Topics:** Equipment and Consumables, Events and Handlers, Missions and Objectives, Progression and Economy

### grinch_progression.gui.impl.lobby.views.quests_helper.IEventsCache.getCompensation

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, tokenID)

**Attributes and Metadata (JSON):**

{
  "owner_class": "grinch_progression.gui.impl.lobby.views.quests_helper.IEventsCache"
}

**Additional Topics:** Equipment and Consumables, Events and Handlers, Missions and Objectives, Progression and Economy

### grinch_progression.gui.impl.lobby.views.quests_helper.IEventsCache.getCurrentEvents

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "grinch_progression.gui.impl.lobby.views.quests_helper.IEventsCache"
}

**Additional Topics:** Equipment and Consumables, Events and Handlers, Missions and Objectives, Progression and Economy

### grinch_progression.gui.impl.lobby.views.quests_helper.IEventsCache.getDailyEpicQuest

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "grinch_progression.gui.impl.lobby.views.quests_helper.IEventsCache"
}

**Additional Topics:** Equipment and Consumables, Events and Handlers, Missions and Objectives, Progression and Economy

### grinch_progression.gui.impl.lobby.views.quests_helper.IEventsCache.getDailyQuests

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "grinch_progression.gui.impl.lobby.views.quests_helper.IEventsCache"
}

**Additional Topics:** Equipment and Consumables, Events and Handlers, Missions and Objectives, Progression and Economy

### grinch_progression.gui.impl.lobby.views.quests_helper.IEventsCache.getEconomicsAction

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, name)

**Attributes and Metadata (JSON):**

{
  "owner_class": "grinch_progression.gui.impl.lobby.views.quests_helper.IEventsCache"
}

**Additional Topics:** Equipment and Consumables, Events and Handlers, Missions and Objectives, Progression and Economy

### grinch_progression.gui.impl.lobby.views.quests_helper.IEventsCache.getEvents

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "grinch_progression.gui.impl.lobby.views.quests_helper.IEventsCache"
}

**Additional Topics:** Equipment and Consumables, Events and Handlers, Missions and Objectives, Progression and Economy

### grinch_progression.gui.impl.lobby.views.quests_helper.IEventsCache.getFutureEvents

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "grinch_progression.gui.impl.lobby.views.quests_helper.IEventsCache"
}

**Additional Topics:** Equipment and Consumables, Events and Handlers, Missions and Objectives, Progression and Economy

### grinch_progression.gui.impl.lobby.views.quests_helper.IEventsCache.getGroups

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "grinch_progression.gui.impl.lobby.views.quests_helper.IEventsCache"
}

**Additional Topics:** Equipment and Consumables, Events and Handlers, Missions and Objectives, Progression and Economy

### grinch_progression.gui.impl.lobby.views.quests_helper.IEventsCache.getHiddenQuests

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "grinch_progression.gui.impl.lobby.views.quests_helper.IEventsCache"
}

**Additional Topics:** Equipment and Consumables, Events and Handlers, Missions and Objectives, Progression and Economy

### grinch_progression.gui.impl.lobby.views.quests_helper.IEventsCache.getItemAction

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "grinch_progression.gui.impl.lobby.views.quests_helper.IEventsCache"
}

**Additional Topics:** Equipment and Consumables, Events and Handlers, Missions and Objectives, Progression and Economy

### grinch_progression.gui.impl.lobby.views.quests_helper.IEventsCache.getLobbyHeaderTabCounter

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "grinch_progression.gui.impl.lobby.views.quests_helper.IEventsCache"
}

**Additional Topics:** Statistics and Analytics, Equipment and Consumables, Events and Handlers, Missions and Objectives

### grinch_progression.gui.impl.lobby.views.quests_helper.IEventsCache.getLockedPersonalMissions

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "grinch_progression.gui.impl.lobby.views.quests_helper.IEventsCache"
}

**Additional Topics:** Missions and Objectives

### grinch_progression.gui.impl.lobby.views.quests_helper.IEventsCache.getLockedQuestTypes

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, branch)

**Attributes and Metadata (JSON):**

{
  "owner_class": "grinch_progression.gui.impl.lobby.views.quests_helper.IEventsCache"
}

**Additional Topics:** Equipment and Consumables, Events and Handlers, Missions and Objectives, Progression and Economy

### grinch_progression.gui.impl.lobby.views.quests_helper.IEventsCache.getMotiveQuests

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "grinch_progression.gui.impl.lobby.views.quests_helper.IEventsCache"
}

**Additional Topics:** Equipment and Consumables, Events and Handlers, Missions and Objectives, Progression and Economy

### grinch_progression.gui.impl.lobby.views.quests_helper.IEventsCache.getPersonalMissions

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "grinch_progression.gui.impl.lobby.views.quests_helper.IEventsCache"
}

**Additional Topics:** Missions and Objectives

### grinch_progression.gui.impl.lobby.views.quests_helper.IEventsCache.getPremiumQuests

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "grinch_progression.gui.impl.lobby.views.quests_helper.IEventsCache"
}

**Additional Topics:** Equipment and Consumables, Events and Handlers, Missions and Objectives, Progression and Economy

### grinch_progression.gui.impl.lobby.views.quests_helper.IEventsCache.getProgressiveReward

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "grinch_progression.gui.impl.lobby.views.quests_helper.IEventsCache"
}

**Additional Topics:** Progression and Economy, Equipment and Consumables, Events and Handlers, Missions and Objectives

### grinch_progression.gui.impl.lobby.views.quests_helper.IEventsCache.getQuestByID

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, qID)

**Attributes and Metadata (JSON):**

{
  "owner_class": "grinch_progression.gui.impl.lobby.views.quests_helper.IEventsCache"
}

**Additional Topics:** Equipment and Consumables, Events and Handlers, Missions and Objectives, Progression and Economy

### grinch_progression.gui.impl.lobby.views.quests_helper.IEventsCache.getQuests

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "grinch_progression.gui.impl.lobby.views.quests_helper.IEventsCache"
}

**Additional Topics:** Equipment and Consumables, Events and Handlers, Missions and Objectives, Progression and Economy

### grinch_progression.gui.impl.lobby.views.quests_helper.IEventsCache.getQuestsByIDs

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, qIDs)

**Attributes and Metadata (JSON):**

{
  "owner_class": "grinch_progression.gui.impl.lobby.views.quests_helper.IEventsCache"
}

**Additional Topics:** Equipment and Consumables, Events and Handlers, Missions and Objectives, Progression and Economy

### grinch_progression.gui.impl.lobby.views.quests_helper.IEventsCache.getQuestsByTokenBonus

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, token)

**Attributes and Metadata (JSON):**

{
  "owner_class": "grinch_progression.gui.impl.lobby.views.quests_helper.IEventsCache"
}

**Additional Topics:** Equipment and Consumables, Events and Handlers, Missions and Objectives, Progression and Economy

### grinch_progression.gui.impl.lobby.views.quests_helper.IEventsCache.getQuestsByTokenRequirement

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, token)

**Attributes and Metadata (JSON):**

{
  "owner_class": "grinch_progression.gui.impl.lobby.views.quests_helper.IEventsCache"
}

**Additional Topics:** Equipment and Consumables, Events and Handlers, Missions and Objectives, Progression and Economy

### grinch_progression.gui.impl.lobby.views.quests_helper.IEventsCache.getQuestsDossierBonuses

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "grinch_progression.gui.impl.lobby.views.quests_helper.IEventsCache"
}

**Additional Topics:** Equipment and Consumables, Events and Handlers, Missions and Objectives, Progression and Economy

### grinch_progression.gui.impl.lobby.views.quests_helper.IEventsCache.getRankedQuests

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "grinch_progression.gui.impl.lobby.views.quests_helper.IEventsCache"
}

**Additional Topics:** Battle Modes and Scenarios, Equipment and Consumables, Events and Handlers, Missions and Objectives

### grinch_progression.gui.impl.lobby.views.quests_helper.IEventsCache.getRentAction

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, item, rentPackage)

**Attributes and Metadata (JSON):**

{
  "owner_class": "grinch_progression.gui.impl.lobby.views.quests_helper.IEventsCache"
}

**Additional Topics:** Equipment and Consumables, Events and Handlers, Missions and Objectives, Progression and Economy

### grinch_progression.gui.impl.lobby.views.quests_helper.IEventsCache.getSquadBonusLevelDistance

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "grinch_progression.gui.impl.lobby.views.quests_helper.IEventsCache"
}

**Additional Topics:** Equipment and Consumables, Events and Handlers, Missions and Objectives, Progression and Economy

### grinch_progression.gui.impl.lobby.views.quests_helper.IEventsCache.getSquadPenaltyLevelDistance

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "grinch_progression.gui.impl.lobby.views.quests_helper.IEventsCache"
}

**Additional Topics:** Equipment and Consumables, Events and Handlers, Missions and Objectives, Progression and Economy

### grinch_progression.gui.impl.lobby.views.quests_helper.IEventsCache.getSquadXPFactor

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "grinch_progression.gui.impl.lobby.views.quests_helper.IEventsCache"
}

**Additional Topics:** Equipment and Consumables, Events and Handlers, Missions and Objectives, Progression and Economy

### grinch_progression.gui.impl.lobby.views.quests_helper.IEventsCache.getSquadZeroBonuses

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "grinch_progression.gui.impl.lobby.views.quests_helper.IEventsCache"
}

**Additional Topics:** Equipment and Consumables, Events and Handlers, Missions and Objectives, Progression and Economy

### grinch_progression.gui.impl.lobby.views.quests_helper.IEventsCache.getUngroupedBasicQuestByID

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, qID)

**Attributes and Metadata (JSON):**

{
  "owner_class": "grinch_progression.gui.impl.lobby.views.quests_helper.IEventsCache"
}

**Additional Topics:** Equipment and Consumables, Events and Handlers, Missions and Objectives, Progression and Economy

### grinch_progression.gui.impl.lobby.views.quests_helper.IEventsCache.getWeeklyQuests

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "grinch_progression.gui.impl.lobby.views.quests_helper.IEventsCache"
}

**Additional Topics:** Equipment and Consumables, Events and Handlers, Missions and Objectives, Progression and Economy

### grinch_progression.gui.impl.lobby.views.quests_helper.IEventsCache.hasQuestDelayedRewards

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, questID)

**Attributes and Metadata (JSON):**

{
  "owner_class": "grinch_progression.gui.impl.lobby.views.quests_helper.IEventsCache"
}

**Additional Topics:** Progression and Economy, Equipment and Consumables, Events and Handlers, Missions and Objectives

### grinch_progression.gui.impl.lobby.views.quests_helper.IEventsCache.init

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "grinch_progression.gui.impl.lobby.views.quests_helper.IEventsCache"
}

**Additional Topics:** Equipment and Consumables, Events and Handlers, Missions and Objectives, Progression and Economy

### grinch_progression.gui.impl.lobby.views.quests_helper.IEventsCache.isBalancedSquadEnabled

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "grinch_progression.gui.impl.lobby.views.quests_helper.IEventsCache"
}

**Additional Topics:** Equipment and Consumables, Events and Handlers, Missions and Objectives, Progression and Economy

### grinch_progression.gui.impl.lobby.views.quests_helper.IEventsCache.isSquadXpFactorsEnabled

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "grinch_progression.gui.impl.lobby.views.quests_helper.IEventsCache"
}

**Additional Topics:** Equipment and Consumables, Events and Handlers, Missions and Objectives, Progression and Economy

### grinch_progression.gui.impl.lobby.views.quests_helper.IEventsCache.isStarted

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "grinch_progression.gui.impl.lobby.views.quests_helper.IEventsCache"
}

**Additional Topics:** Equipment and Consumables, Events and Handlers, Missions and Objectives, Progression and Economy

### grinch_progression.gui.impl.lobby.views.quests_helper.IEventsCache.prefetcher

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "grinch_progression.gui.impl.lobby.views.quests_helper.IEventsCache"
}

**Additional Topics:** Equipment and Consumables, Events and Handlers, Missions and Objectives, Progression and Economy

### grinch_progression.gui.impl.lobby.views.quests_helper.IEventsCache.questsProgress

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "grinch_progression.gui.impl.lobby.views.quests_helper.IEventsCache"
}

**Additional Topics:** Equipment and Consumables, Events and Handlers, Missions and Objectives, Progression and Economy

### grinch_progression.gui.impl.lobby.views.quests_helper.IEventsCache.start

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "grinch_progression.gui.impl.lobby.views.quests_helper.IEventsCache"
}

**Additional Topics:** Equipment and Consumables, Events and Handlers, Missions and Objectives, Progression and Economy

### grinch_progression.gui.impl.lobby.views.quests_helper.IEventsCache.stop

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "grinch_progression.gui.impl.lobby.views.quests_helper.IEventsCache"
}

**Additional Topics:** Equipment and Consumables, Events and Handlers, Missions and Objectives, Progression and Economy

### grinch_progression.gui.impl.lobby.views.quests_helper.IEventsCache.update

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "grinch_progression.gui.impl.lobby.views.quests_helper.IEventsCache"
}

**Additional Topics:** Equipment and Consumables, Events and Handlers, Missions and Objectives, Progression and Economy

### grinch_progression.gui.impl.lobby.views.quests_helper.IEventsCache.waitForSync

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "grinch_progression.gui.impl.lobby.views.quests_helper.IEventsCache"
}

**Additional Topics:** Client-Server Communication, Equipment and Consumables, Events and Handlers, Missions and Objectives

### grinch_progression.gui.impl.lobby.views.quests_helper.PREFIX

- Type: constant
- Evidence Levels: CONFIRMED

**Representation:**

grinch

**Attributes and Metadata (JSON):**

{
  "value_type": "__builtin__.str"
}

**Additional Topics:** Equipment and Consumables, Missions and Objectives, Progression and Economy

### grinch_progression.gui.impl.lobby.views.quests_helper.RANDOM

- Type: constant
- Evidence Levels: CONFIRMED

**Representation:**

daily

**Attributes and Metadata (JSON):**

{
  "value_type": "__builtin__.str"
}

**Additional Topics:** Equipment and Consumables, Missions and Objectives, Progression and Economy

### grinch_progression.gui.impl.lobby.views.quests_helper.SEPARATOR

- Type: constant
- Evidence Levels: CONFIRMED

**Representation:**

:

**Attributes and Metadata (JSON):**

{
  "value_type": "__builtin__.str"
}

**Additional Topics:** Equipment and Consumables, Missions and Objectives, Progression and Economy

### grinch_progression.gui.impl.lobby.views.quests_helper.SPECIAL_ADD_PREFIX

- Type: constant
- Evidence Levels: CONFIRMED

**Representation:**

progression

**Attributes and Metadata (JSON):**

{
  "value_type": "__builtin__.str"
}

**Additional Topics:** Equipment and Consumables, Missions and Objectives, Progression and Economy

### grinch_progression.gui.impl.lobby.views.quests_helper.VehicleRole

- Type: class
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "attribute_count": 14, 
  "attribute_names": [
    "ASSAULT", 
    "CARRIER", 
    "SUPPORT", 
    "_member_map_", 
    "_member_names_", 
    "_member_type_", 
    "_value2member_map_"
  ], 
  "bases": [
    "enum.Enum"
  ]
}

**Additional Topics:** Equipment and Consumables, Missions and Objectives, Progression and Economy, Vehicles

### grinch_progression.gui.impl.lobby.views.quests_helper.VehicleRole._member_type_

- Type: method
- Evidence Levels: CONFIRMED

**Documentation:**

The most base type

**Attributes and Metadata (JSON):**

{
  "owner_class": "grinch_progression.gui.impl.lobby.views.quests_helper.VehicleRole"
}

**Additional Topics:** Equipment and Consumables, Missions and Objectives, Progression and Economy, Vehicles

### grinch_progression.gui.impl.lobby.views.quests_helper.VehicleRoleStr

- Type: class
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "attribute_count": 8, 
  "attribute_names": [
    "ALL", 
    "ASSAULT", 
    "CARRIER", 
    "SUPPORT"
  ], 
  "bases": [
    "__builtin__.object"
  ]
}

**Additional Topics:** Equipment and Consumables, Missions and Objectives, Progression and Economy, Vehicles

### grinch_progression.gui.impl.lobby.views.quests_helper._splitQuestID

- Type: function
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "callable": true
}

**Additional Topics:** Equipment and Consumables, Missions and Objectives, Progression and Economy

### grinch_progression.gui.impl.lobby.views.quests_helper.areAllQuestsCompleted

- Type: function
- Evidence Levels: CONFIRMED
- Signature: (quests)

**Attributes and Metadata (JSON):**

{
  "callable": true
}

**Additional Topics:** Equipment and Consumables, Missions and Objectives, Progression and Economy

### grinch_progression.gui.impl.lobby.views.quests_helper.getChupterNum

- Type: function
- Evidence Levels: CONFIRMED
- Signature: (quest)

**Attributes and Metadata (JSON):**

{
  "callable": true
}

**Additional Topics:** Equipment and Consumables, Missions and Objectives, Progression and Economy

### grinch_progression.gui.impl.lobby.views.quests_helper.getDailyModifiersQuest

- Type: function
- Evidence Levels: CONFIRMED
- Signature: (*args, **kwargs)

**Attributes and Metadata (JSON):**

{
  "callable": true
}

**Additional Topics:** Equipment and Consumables, Missions and Objectives, Progression and Economy

### grinch_progression.gui.impl.lobby.views.quests_helper.getRoleStr

- Type: function
- Evidence Levels: CONFIRMED
- Signature: (quest)

**Attributes and Metadata (JSON):**

{
  "callable": true
}

**Additional Topics:** Equipment and Consumables, Missions and Objectives, Progression and Economy

### grinch_progression.gui.impl.lobby.views.quests_helper.getSpecialQuestQuestByToken

- Type: function
- Evidence Levels: CONFIRMED
- Signature: (*args, **kwargs)

**Attributes and Metadata (JSON):**

{
  "callable": true
}

**Additional Topics:** Equipment and Consumables, Missions and Objectives, Progression and Economy

### grinch_progression.gui.impl.lobby.views.quests_helper.getSpecialQuestQuests

- Type: function
- Evidence Levels: CONFIRMED
- Signature: (*args, **kwargs)

**Attributes and Metadata (JSON):**

{
  "callable": true
}

**Additional Topics:** Equipment and Consumables, Missions and Objectives, Progression and Economy

### grinch_progression.gui.impl.lobby.views.quests_helper.getWeekendQuests

- Type: function
- Evidence Levels: CONFIRMED
- Signature: (*args, **kwargs)

**Attributes and Metadata (JSON):**

{
  "callable": true
}

**Additional Topics:** Equipment and Consumables, Missions and Objectives, Progression and Economy

### grinch_progression.gui.impl.lobby.views.quests_helper.isDailyModifiersQuest

- Type: function
- Evidence Levels: CONFIRMED
- Signature: (questID)

**Attributes and Metadata (JSON):**

{
  "callable": true
}

**Additional Topics:** Equipment and Consumables, Missions and Objectives, Progression and Economy

### grinch_progression.gui.impl.lobby.views.quests_helper.isGrinchQuest

- Type: function
- Evidence Levels: CONFIRMED
- Signature: (qID)

**Attributes and Metadata (JSON):**

{
  "callable": true
}

**Additional Topics:** Equipment and Consumables, Missions and Objectives, Progression and Economy

### grinch_progression.gui.impl.lobby.views.quests_helper.isGrinchRandom

- Type: function
- Evidence Levels: CONFIRMED
- Signature: (token)

**Attributes and Metadata (JSON):**

{
  "callable": true
}

**Additional Topics:** Equipment and Consumables, Missions and Objectives, Progression and Economy

### grinch_progression.gui.impl.lobby.views.quests_helper.isGrinchWeekendQuestID

- Type: function
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "callable": true
}

**Additional Topics:** Equipment and Consumables, Missions and Objectives, Progression and Economy

### grinch_progression.gui.impl.lobby.views.quests_helper.isSpecialQuest

- Type: function
- Evidence Levels: CONFIRMED
- Signature: (quest)

**Attributes and Metadata (JSON):**

{
  "callable": true
}

**Additional Topics:** Equipment and Consumables, Missions and Objectives, Progression and Economy

### grinch_progression.gui.impl.lobby.views.quests_helper.isSpecialQuestQuest

- Type: function
- Evidence Levels: CONFIRMED
- Signature: (questID)

**Attributes and Metadata (JSON):**

{
  "callable": true
}

**Additional Topics:** Equipment and Consumables, Missions and Objectives, Progression and Economy

### grinch_progression.gui.impl.lobby.views.quests_helper.makeSpecialQuestIDFromToken

- Type: function
- Evidence Levels: CONFIRMED
- Signature: (token)

**Attributes and Metadata (JSON):**

{
  "callable": true
}

**Additional Topics:** Equipment and Consumables, Missions and Objectives, Progression and Economy

### grinch_progression.gui.impl.lobby.views.quests_helper.sortRandomDailyQuestKey

- Type: function
- Evidence Levels: CONFIRMED
- Signature: (quest)

**Attributes and Metadata (JSON):**

{
  "callable": true
}

**Additional Topics:** Equipment and Consumables, Missions and Objectives, Progression and Economy

### grinch_progression.gui.impl.lobby.views.quests_helper.sortWeekendQuestKey

- Type: function
- Evidence Levels: CONFIRMED
- Signature: (quest)

**Attributes and Metadata (JSON):**

{
  "callable": true
}

**Additional Topics:** Equipment and Consumables, Missions and Objectives, Progression and Economy

### grinch_progression.gui.impl.lobby.views.quests_helper.vehicleRoleStrToModel

- Type: function
- Evidence Levels: CONFIRMED
- Signature: (roleStr)

**Attributes and Metadata (JSON):**

{
  "callable": true
}

**Additional Topics:** Battle Modes and Scenarios, Equipment and Consumables, Missions and Objectives, Progression and Economy

## Relationships

- grinch_progression.gui.impl.lobby.views.quests_helper.VehicleRole - **INHERITS** -> enum.Enum (Runtime class __bases__)
- grinch_progression.gui.impl.lobby.views.quests_helper.VehicleRole - **DECLARES_METHOD** -> grinch_progression.gui.impl.lobby.views.quests_helper.VehicleRole._member_type_ (Runtime class dictionary)
- grinch_progression.gui.impl.lobby.views.quests_helper.VehicleRoleStr - **INHERITS** -> __builtin__.object (Runtime class __bases__)
- grinch_progression.gui.impl.lobby.views.quests_helper - **IMPORTS** -> helpers.dependency (Runtime module namespace reference)
- grinch_progression.gui.impl.lobby.views.quests_helper.IEventsCache - **INHERITS** -> __builtin__.object (Runtime class __bases__)
- grinch_progression.gui.impl.lobby.views.quests_helper.IEventsCache - **DECLARES_PROPERTY** -> grinch_progression.gui.impl.lobby.views.quests_helper.IEventsCache.dailyQuests (Runtime property descriptor)
- grinch_progression.gui.impl.lobby.views.quests_helper.IEventsCache - **DECLARES_METHOD** -> grinch_progression.gui.impl.lobby.views.quests_helper.IEventsCache.getSquadXPFactor (Runtime class dictionary)
- grinch_progression.gui.impl.lobby.views.quests_helper.IEventsCache - **DECLARES_METHOD** -> grinch_progression.gui.impl.lobby.views.quests_helper.IEventsCache.getGroups (Runtime class dictionary)
- grinch_progression.gui.impl.lobby.views.quests_helper.IEventsCache - **DECLARES_PROPERTY** -> grinch_progression.gui.impl.lobby.views.quests_helper.IEventsCache.prefetcher (Runtime property descriptor)
- grinch_progression.gui.impl.lobby.views.quests_helper.IEventsCache - **DECLARES_METHOD** -> grinch_progression.gui.impl.lobby.views.quests_helper.IEventsCache.fini (Runtime class dictionary)
- grinch_progression.gui.impl.lobby.views.quests_helper.IEventsCache - **DECLARES_METHOD** -> grinch_progression.gui.impl.lobby.views.quests_helper.IEventsCache.getAnnouncedActions (Runtime class dictionary)
- grinch_progression.gui.impl.lobby.views.quests_helper.IEventsCache - **DECLARES_METHOD** -> grinch_progression.gui.impl.lobby.views.quests_helper.IEventsCache.getActiveQuests (Runtime class dictionary)
- grinch_progression.gui.impl.lobby.views.quests_helper.IEventsCache - **DECLARES_METHOD** -> grinch_progression.gui.impl.lobby.views.quests_helper.IEventsCache.getAllQuests (Runtime class dictionary)
- grinch_progression.gui.impl.lobby.views.quests_helper.IEventsCache - **DECLARES_PROPERTY** -> grinch_progression.gui.impl.lobby.views.quests_helper.IEventsCache.questsProgress (Runtime property descriptor)
- grinch_progression.gui.impl.lobby.views.quests_helper.IEventsCache - **DECLARES_METHOD** -> grinch_progression.gui.impl.lobby.views.quests_helper.IEventsCache.getCompensation (Runtime class dictionary)
- grinch_progression.gui.impl.lobby.views.quests_helper.IEventsCache - **DECLARES_METHOD** -> grinch_progression.gui.impl.lobby.views.quests_helper.IEventsCache.getQuestsByIDs (Runtime class dictionary)
- grinch_progression.gui.impl.lobby.views.quests_helper.IEventsCache - **DECLARES_METHOD** -> grinch_progression.gui.impl.lobby.views.quests_helper.IEventsCache.getLobbyHeaderTabCounter (Runtime class dictionary)
- grinch_progression.gui.impl.lobby.views.quests_helper.IEventsCache - **DECLARES_METHOD** -> grinch_progression.gui.impl.lobby.views.quests_helper.IEventsCache.isBalancedSquadEnabled (Runtime class dictionary)
- grinch_progression.gui.impl.lobby.views.quests_helper.IEventsCache - **DECLARES_METHOD** -> grinch_progression.gui.impl.lobby.views.quests_helper.IEventsCache.getBattleQuests (Runtime class dictionary)
- grinch_progression.gui.impl.lobby.views.quests_helper.IEventsCache - **DECLARES_METHOD** -> grinch_progression.gui.impl.lobby.views.quests_helper.IEventsCache.getQuestsByTokenRequirement (Runtime class dictionary)
- grinch_progression.gui.impl.lobby.views.quests_helper.IEventsCache - **DECLARES_PROPERTY** -> grinch_progression.gui.impl.lobby.views.quests_helper.IEventsCache.isStarted (Runtime property descriptor)
- grinch_progression.gui.impl.lobby.views.quests_helper.IEventsCache - **DECLARES_METHOD** -> grinch_progression.gui.impl.lobby.views.quests_helper.IEventsCache.getCurrentEvents (Runtime class dictionary)
- grinch_progression.gui.impl.lobby.views.quests_helper.IEventsCache - **DECLARES_METHOD** -> grinch_progression.gui.impl.lobby.views.quests_helper.IEventsCache.start (Runtime class dictionary)
- grinch_progression.gui.impl.lobby.views.quests_helper.IEventsCache - **DECLARES_METHOD** -> grinch_progression.gui.impl.lobby.views.quests_helper.IEventsCache.isSquadXpFactorsEnabled (Runtime class dictionary)
- grinch_progression.gui.impl.lobby.views.quests_helper.IEventsCache - **DECLARES_METHOD** -> grinch_progression.gui.impl.lobby.views.quests_helper.IEventsCache.getQuests (Runtime class dictionary)
- grinch_progression.gui.impl.lobby.views.quests_helper.IEventsCache - **DECLARES_METHOD** -> grinch_progression.gui.impl.lobby.views.quests_helper.IEventsCache.getPremiumQuests (Runtime class dictionary)
- grinch_progression.gui.impl.lobby.views.quests_helper.IEventsCache - **DECLARES_METHOD** -> grinch_progression.gui.impl.lobby.views.quests_helper.IEventsCache.getMotiveQuests (Runtime class dictionary)
- grinch_progression.gui.impl.lobby.views.quests_helper.IEventsCache - **DECLARES_METHOD** -> grinch_progression.gui.impl.lobby.views.quests_helper.IEventsCache.getDailyQuests (Runtime class dictionary)
- grinch_progression.gui.impl.lobby.views.quests_helper.IEventsCache - **DECLARES_PROPERTY** -> grinch_progression.gui.impl.lobby.views.quests_helper.IEventsCache.waitForSync (Runtime property descriptor)
- grinch_progression.gui.impl.lobby.views.quests_helper.IEventsCache - **DECLARES_METHOD** -> grinch_progression.gui.impl.lobby.views.quests_helper.IEventsCache.stop (Runtime class dictionary)
- grinch_progression.gui.impl.lobby.views.quests_helper.IEventsCache - **DECLARES_METHOD** -> grinch_progression.gui.impl.lobby.views.quests_helper.IEventsCache.getLockedPersonalMissions (Runtime class dictionary)
- grinch_progression.gui.impl.lobby.views.quests_helper.IEventsCache - **DECLARES_METHOD** -> grinch_progression.gui.impl.lobby.views.quests_helper.IEventsCache.getUngroupedBasicQuestByID (Runtime class dictionary)
- grinch_progression.gui.impl.lobby.views.quests_helper.IEventsCache - **DECLARES_METHOD** -> grinch_progression.gui.impl.lobby.views.quests_helper.IEventsCache.getActionEntities (Runtime class dictionary)
- grinch_progression.gui.impl.lobby.views.quests_helper.IEventsCache - **DECLARES_METHOD** -> grinch_progression.gui.impl.lobby.views.quests_helper.IEventsCache.getRankedQuests (Runtime class dictionary)
- grinch_progression.gui.impl.lobby.views.quests_helper.IEventsCache - **DECLARES_METHOD** -> grinch_progression.gui.impl.lobby.views.quests_helper.IEventsCache.init (Runtime class dictionary)
- grinch_progression.gui.impl.lobby.views.quests_helper.IEventsCache - **DECLARES_METHOD** -> grinch_progression.gui.impl.lobby.views.quests_helper.IEventsCache.getAllEvents (Runtime class dictionary)
- grinch_progression.gui.impl.lobby.views.quests_helper.IEventsCache - **DECLARES_METHOD** -> grinch_progression.gui.impl.lobby.views.quests_helper.IEventsCache.getWeeklyQuests (Runtime class dictionary)
- grinch_progression.gui.impl.lobby.views.quests_helper.IEventsCache - **DECLARES_METHOD** -> grinch_progression.gui.impl.lobby.views.quests_helper.IEventsCache.clear (Runtime class dictionary)
- grinch_progression.gui.impl.lobby.views.quests_helper.IEventsCache - **DECLARES_METHOD** -> grinch_progression.gui.impl.lobby.views.quests_helper.IEventsCache.getHiddenQuests (Runtime class dictionary)
- grinch_progression.gui.impl.lobby.views.quests_helper.IEventsCache - **DECLARES_METHOD** -> grinch_progression.gui.impl.lobby.views.quests_helper.IEventsCache.getQuestByID (Runtime class dictionary)
- grinch_progression.gui.impl.lobby.views.quests_helper.IEventsCache - **DECLARES_METHOD** -> grinch_progression.gui.impl.lobby.views.quests_helper.IEventsCache.getAffectedAction (Runtime class dictionary)
- grinch_progression.gui.impl.lobby.views.quests_helper.IEventsCache - **DECLARES_METHOD** -> grinch_progression.gui.impl.lobby.views.quests_helper.IEventsCache.getSquadBonusLevelDistance (Runtime class dictionary)
- grinch_progression.gui.impl.lobby.views.quests_helper.IEventsCache - **DECLARES_METHOD** -> grinch_progression.gui.impl.lobby.views.quests_helper.IEventsCache.getProgressiveReward (Runtime class dictionary)
- grinch_progression.gui.impl.lobby.views.quests_helper.IEventsCache - **DECLARES_METHOD** -> grinch_progression.gui.impl.lobby.views.quests_helper.IEventsCache.getRentAction (Runtime class dictionary)
- grinch_progression.gui.impl.lobby.views.quests_helper.IEventsCache - **DECLARES_METHOD** -> grinch_progression.gui.impl.lobby.views.quests_helper.IEventsCache.getEvents (Runtime class dictionary)
- grinch_progression.gui.impl.lobby.views.quests_helper.IEventsCache - **DECLARES_METHOD** -> grinch_progression.gui.impl.lobby.views.quests_helper.IEventsCache.getEconomicsAction (Runtime class dictionary)
- grinch_progression.gui.impl.lobby.views.quests_helper.IEventsCache - **DECLARES_METHOD** -> grinch_progression.gui.impl.lobby.views.quests_helper.IEventsCache.getLockedQuestTypes (Runtime class dictionary)
- grinch_progression.gui.impl.lobby.views.quests_helper.IEventsCache - **DECLARES_METHOD** -> grinch_progression.gui.impl.lobby.views.quests_helper.IEventsCache.hasQuestDelayedRewards (Runtime class dictionary)
- grinch_progression.gui.impl.lobby.views.quests_helper.IEventsCache - **DECLARES_METHOD** -> grinch_progression.gui.impl.lobby.views.quests_helper.IEventsCache.getActions (Runtime class dictionary)
- grinch_progression.gui.impl.lobby.views.quests_helper.IEventsCache - **DECLARES_METHOD** -> grinch_progression.gui.impl.lobby.views.quests_helper.IEventsCache.getSquadZeroBonuses (Runtime class dictionary)
- grinch_progression.gui.impl.lobby.views.quests_helper.IEventsCache - **DECLARES_METHOD** -> grinch_progression.gui.impl.lobby.views.quests_helper.IEventsCache.getBalancedSquadBounds (Runtime class dictionary)
- grinch_progression.gui.impl.lobby.views.quests_helper.IEventsCache - **DECLARES_METHOD** -> grinch_progression.gui.impl.lobby.views.quests_helper.IEventsCache.update (Runtime class dictionary)
- grinch_progression.gui.impl.lobby.views.quests_helper.IEventsCache - **DECLARES_METHOD** -> grinch_progression.gui.impl.lobby.views.quests_helper.IEventsCache.getAdvisableQuests (Runtime class dictionary)
- grinch_progression.gui.impl.lobby.views.quests_helper.IEventsCache - **DECLARES_METHOD** -> grinch_progression.gui.impl.lobby.views.quests_helper.IEventsCache.getPersonalMissions (Runtime class dictionary)
- grinch_progression.gui.impl.lobby.views.quests_helper.IEventsCache - **DECLARES_METHOD** -> grinch_progression.gui.impl.lobby.views.quests_helper.IEventsCache.getQuestsByTokenBonus (Runtime class dictionary)
- grinch_progression.gui.impl.lobby.views.quests_helper.IEventsCache - **DECLARES_METHOD** -> grinch_progression.gui.impl.lobby.views.quests_helper.IEventsCache.getItemAction (Runtime class dictionary)
- grinch_progression.gui.impl.lobby.views.quests_helper.IEventsCache - **DECLARES_METHOD** -> grinch_progression.gui.impl.lobby.views.quests_helper.IEventsCache.getBoosterAction (Runtime class dictionary)
- grinch_progression.gui.impl.lobby.views.quests_helper.IEventsCache - **DECLARES_METHOD** -> grinch_progression.gui.impl.lobby.views.quests_helper.IEventsCache.getDailyEpicQuest (Runtime class dictionary)
- grinch_progression.gui.impl.lobby.views.quests_helper.IEventsCache - **DECLARES_METHOD** -> grinch_progression.gui.impl.lobby.views.quests_helper.IEventsCache.getSquadPenaltyLevelDistance (Runtime class dictionary)
- grinch_progression.gui.impl.lobby.views.quests_helper.IEventsCache - **DECLARES_METHOD** -> grinch_progression.gui.impl.lobby.views.quests_helper.IEventsCache.getQuestsDossierBonuses (Runtime class dictionary)
- grinch_progression.gui.impl.lobby.views.quests_helper.IEventsCache - **DECLARES_METHOD** -> grinch_progression.gui.impl.lobby.views.quests_helper.IEventsCache.getFutureEvents (Runtime class dictionary)
- grinch_progression.gui.impl.lobby.views.quests_helper.Complexity - **INHERITS** -> __builtin__.object (Runtime class __bases__)
- grinch_progression.gui.impl.lobby.views.quests_helper - **IMPORTS** -> typing (Runtime module namespace reference)