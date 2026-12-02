# gui.server_events.cond_formatters.tokens

- **Source:** REPL
- **Source Status:** CONFIRMED
- **Topic:** Client-Server Communication
- **Identifier:** REPL://module/gui.server_events.cond_formatters.tokens
- **Objects:** 95
- **Updated:** 2026-12-02 11:16:11

## Objects

### gui.server_events.cond_formatters.tokens

- Type: module
- Evidence Levels: CONFIRMED

**Representation:**

scripts/client/gui/server_events/cond_formatters/tokens.pyc

**Attributes and Metadata (JSON):**

{
  "attribute_count": 19, 
  "attribute_names": [
    "ConditionFormatter", 
    "ConditionsFormatter", 
    "IEventsCache", 
    "PreFormattedTokenCondition", 
    "SoftException", 
    "TOKEN_SIZES", 
    "TokenConditionFormatter", 
    "TokensConditionFormatter", 
    "TokensMarathonFormatter", 
    "_PreFormattedTokenCondition", 
    "dependency", 
    "namedtuple", 
    "text_styles"
  ]
}

**Additional Topics:** Equipment and Consumables, Events and Handlers, User Interface

### gui.server_events.cond_formatters.tokens.ConditionFormatter

- Type: class
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "attribute_count": 7, 
  "attribute_names": [
    "_format", 
    "_getSortKey", 
    "format"
  ], 
  "bases": [
    "__builtin__.object"
  ]
}

**Additional Topics:** Equipment and Consumables, Events and Handlers, User Interface

### gui.server_events.cond_formatters.tokens.ConditionFormatter._format

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, condition, event)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.server_events.cond_formatters.tokens.ConditionFormatter"
}

**Additional Topics:** Equipment and Consumables, Events and Handlers, User Interface

### gui.server_events.cond_formatters.tokens.ConditionFormatter._getSortKey

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, condition)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.server_events.cond_formatters.tokens.ConditionFormatter"
}

**Additional Topics:** Equipment and Consumables, Events and Handlers, User Interface

### gui.server_events.cond_formatters.tokens.ConditionFormatter.format

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, condition, event)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.server_events.cond_formatters.tokens.ConditionFormatter"
}

**Additional Topics:** Equipment and Consumables, Events and Handlers, User Interface

### gui.server_events.cond_formatters.tokens.ConditionsFormatter

- Type: class
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "attribute_count": 12, 
  "attribute_names": [
    "_getFormattedField", 
    "_packCondition", 
    "_packConditions", 
    "addFormatter", 
    "format", 
    "getConditionFormatter", 
    "hasFormatter"
  ], 
  "bases": [
    "__builtin__.object"
  ]
}

**Additional Topics:** Equipment and Consumables, Events and Handlers, User Interface

### gui.server_events.cond_formatters.tokens.ConditionsFormatter._getFormattedField

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, *args, **kwargs)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.server_events.cond_formatters.tokens.ConditionsFormatter"
}

**Additional Topics:** Equipment and Consumables, Events and Handlers, User Interface

### gui.server_events.cond_formatters.tokens.ConditionsFormatter._packCondition

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, *args, **kwargs)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.server_events.cond_formatters.tokens.ConditionsFormatter"
}

**Additional Topics:** Equipment and Consumables, Events and Handlers, User Interface

### gui.server_events.cond_formatters.tokens.ConditionsFormatter._packConditions

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, *args, **kwargs)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.server_events.cond_formatters.tokens.ConditionsFormatter"
}

**Additional Topics:** Equipment and Consumables, Events and Handlers, User Interface

### gui.server_events.cond_formatters.tokens.ConditionsFormatter.addFormatter

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, formatters)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.server_events.cond_formatters.tokens.ConditionsFormatter"
}

**Additional Topics:** Equipment and Consumables, Events and Handlers, User Interface

### gui.server_events.cond_formatters.tokens.ConditionsFormatter.format

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, *args, **kwargs)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.server_events.cond_formatters.tokens.ConditionsFormatter"
}

**Additional Topics:** Equipment and Consumables, Events and Handlers, User Interface

### gui.server_events.cond_formatters.tokens.ConditionsFormatter.getConditionFormatter

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, conditionName)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.server_events.cond_formatters.tokens.ConditionsFormatter"
}

**Additional Topics:** Equipment and Consumables, Events and Handlers, User Interface

### gui.server_events.cond_formatters.tokens.ConditionsFormatter.hasFormatter

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, conditionName)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.server_events.cond_formatters.tokens.ConditionsFormatter"
}

**Additional Topics:** Equipment and Consumables, Events and Handlers, User Interface

### gui.server_events.cond_formatters.tokens.IEventsCache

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

### gui.server_events.cond_formatters.tokens.IEventsCache.clear

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.server_events.cond_formatters.tokens.IEventsCache"
}

**Additional Topics:** Equipment and Consumables, Events and Handlers, User Interface

### gui.server_events.cond_formatters.tokens.IEventsCache.dailyQuests

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.server_events.cond_formatters.tokens.IEventsCache"
}

**Additional Topics:** Equipment and Consumables, Events and Handlers, User Interface, Missions and Objectives

### gui.server_events.cond_formatters.tokens.IEventsCache.fini

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.server_events.cond_formatters.tokens.IEventsCache"
}

**Additional Topics:** Equipment and Consumables, Events and Handlers, User Interface

### gui.server_events.cond_formatters.tokens.IEventsCache.getActionEntities

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.server_events.cond_formatters.tokens.IEventsCache"
}

**Additional Topics:** Equipment and Consumables, Events and Handlers, User Interface

### gui.server_events.cond_formatters.tokens.IEventsCache.getActions

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.server_events.cond_formatters.tokens.IEventsCache"
}

**Additional Topics:** Equipment and Consumables, Events and Handlers, User Interface

### gui.server_events.cond_formatters.tokens.IEventsCache.getActiveQuests

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.server_events.cond_formatters.tokens.IEventsCache"
}

**Additional Topics:** Equipment and Consumables, Events and Handlers, User Interface, Missions and Objectives

### gui.server_events.cond_formatters.tokens.IEventsCache.getAdvisableQuests

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.server_events.cond_formatters.tokens.IEventsCache"
}

**Additional Topics:** Equipment and Consumables, Events and Handlers, User Interface, Missions and Objectives

### gui.server_events.cond_formatters.tokens.IEventsCache.getAffectedAction

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, item)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.server_events.cond_formatters.tokens.IEventsCache"
}

**Additional Topics:** Equipment and Consumables, Events and Handlers, User Interface

### gui.server_events.cond_formatters.tokens.IEventsCache.getAllEvents

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.server_events.cond_formatters.tokens.IEventsCache"
}

**Additional Topics:** Equipment and Consumables, Events and Handlers, User Interface

### gui.server_events.cond_formatters.tokens.IEventsCache.getAllQuests

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.server_events.cond_formatters.tokens.IEventsCache"
}

**Additional Topics:** Equipment and Consumables, Events and Handlers, User Interface, Missions and Objectives

### gui.server_events.cond_formatters.tokens.IEventsCache.getAnnouncedActions

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.server_events.cond_formatters.tokens.IEventsCache"
}

**Additional Topics:** Equipment and Consumables, Events and Handlers, User Interface

### gui.server_events.cond_formatters.tokens.IEventsCache.getBalancedSquadBounds

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.server_events.cond_formatters.tokens.IEventsCache"
}

**Additional Topics:** Equipment and Consumables, Events and Handlers, User Interface

### gui.server_events.cond_formatters.tokens.IEventsCache.getBattleQuests

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.server_events.cond_formatters.tokens.IEventsCache"
}

**Additional Topics:** Battle Logic, Equipment and Consumables, Events and Handlers, User Interface

### gui.server_events.cond_formatters.tokens.IEventsCache.getBoosterAction

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.server_events.cond_formatters.tokens.IEventsCache"
}

**Additional Topics:** Equipment and Consumables, Events and Handlers, User Interface

### gui.server_events.cond_formatters.tokens.IEventsCache.getCompensation

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, tokenID)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.server_events.cond_formatters.tokens.IEventsCache"
}

**Additional Topics:** Equipment and Consumables, Events and Handlers, User Interface

### gui.server_events.cond_formatters.tokens.IEventsCache.getCurrentEvents

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.server_events.cond_formatters.tokens.IEventsCache"
}

**Additional Topics:** Equipment and Consumables, Events and Handlers, User Interface

### gui.server_events.cond_formatters.tokens.IEventsCache.getDailyEpicQuest

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.server_events.cond_formatters.tokens.IEventsCache"
}

**Additional Topics:** Equipment and Consumables, Events and Handlers, User Interface, Missions and Objectives

### gui.server_events.cond_formatters.tokens.IEventsCache.getDailyQuests

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.server_events.cond_formatters.tokens.IEventsCache"
}

**Additional Topics:** Equipment and Consumables, Events and Handlers, User Interface, Missions and Objectives

### gui.server_events.cond_formatters.tokens.IEventsCache.getEconomicsAction

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, name)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.server_events.cond_formatters.tokens.IEventsCache"
}

**Additional Topics:** Equipment and Consumables, Events and Handlers, User Interface

### gui.server_events.cond_formatters.tokens.IEventsCache.getEvents

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.server_events.cond_formatters.tokens.IEventsCache"
}

**Additional Topics:** Equipment and Consumables, Events and Handlers, User Interface

### gui.server_events.cond_formatters.tokens.IEventsCache.getFutureEvents

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.server_events.cond_formatters.tokens.IEventsCache"
}

**Additional Topics:** Equipment and Consumables, Events and Handlers, User Interface

### gui.server_events.cond_formatters.tokens.IEventsCache.getGroups

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.server_events.cond_formatters.tokens.IEventsCache"
}

**Additional Topics:** Equipment and Consumables, Events and Handlers, User Interface

### gui.server_events.cond_formatters.tokens.IEventsCache.getHiddenQuests

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.server_events.cond_formatters.tokens.IEventsCache"
}

**Additional Topics:** Equipment and Consumables, Events and Handlers, User Interface, Missions and Objectives

### gui.server_events.cond_formatters.tokens.IEventsCache.getItemAction

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.server_events.cond_formatters.tokens.IEventsCache"
}

**Additional Topics:** Equipment and Consumables, Events and Handlers, User Interface

### gui.server_events.cond_formatters.tokens.IEventsCache.getLobbyHeaderTabCounter

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.server_events.cond_formatters.tokens.IEventsCache"
}

**Additional Topics:** Statistics and Analytics, Equipment and Consumables, Events and Handlers, User Interface

### gui.server_events.cond_formatters.tokens.IEventsCache.getLockedPersonalMissions

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.server_events.cond_formatters.tokens.IEventsCache"
}

**Additional Topics:** Missions and Objectives, Equipment and Consumables, Events and Handlers, User Interface

### gui.server_events.cond_formatters.tokens.IEventsCache.getLockedQuestTypes

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, branch)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.server_events.cond_formatters.tokens.IEventsCache"
}

**Additional Topics:** Equipment and Consumables, Events and Handlers, User Interface, Missions and Objectives

### gui.server_events.cond_formatters.tokens.IEventsCache.getMotiveQuests

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.server_events.cond_formatters.tokens.IEventsCache"
}

**Additional Topics:** Equipment and Consumables, Events and Handlers, User Interface, Missions and Objectives

### gui.server_events.cond_formatters.tokens.IEventsCache.getPersonalMissions

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.server_events.cond_formatters.tokens.IEventsCache"
}

**Additional Topics:** Missions and Objectives, Equipment and Consumables, Events and Handlers, User Interface

### gui.server_events.cond_formatters.tokens.IEventsCache.getPremiumQuests

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.server_events.cond_formatters.tokens.IEventsCache"
}

**Additional Topics:** Equipment and Consumables, Events and Handlers, User Interface, Missions and Objectives

### gui.server_events.cond_formatters.tokens.IEventsCache.getProgressiveReward

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.server_events.cond_formatters.tokens.IEventsCache"
}

**Additional Topics:** Equipment and Consumables, Events and Handlers, User Interface, Progression and Economy

### gui.server_events.cond_formatters.tokens.IEventsCache.getQuestByID

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, qID)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.server_events.cond_formatters.tokens.IEventsCache"
}

**Additional Topics:** Equipment and Consumables, Events and Handlers, User Interface, Missions and Objectives

### gui.server_events.cond_formatters.tokens.IEventsCache.getQuests

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.server_events.cond_formatters.tokens.IEventsCache"
}

**Additional Topics:** Equipment and Consumables, Events and Handlers, User Interface, Missions and Objectives

### gui.server_events.cond_formatters.tokens.IEventsCache.getQuestsByIDs

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, qIDs)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.server_events.cond_formatters.tokens.IEventsCache"
}

**Additional Topics:** Equipment and Consumables, Events and Handlers, User Interface, Missions and Objectives

### gui.server_events.cond_formatters.tokens.IEventsCache.getQuestsByTokenBonus

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, token)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.server_events.cond_formatters.tokens.IEventsCache"
}

**Additional Topics:** Equipment and Consumables, Events and Handlers, User Interface, Missions and Objectives

### gui.server_events.cond_formatters.tokens.IEventsCache.getQuestsByTokenRequirement

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, token)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.server_events.cond_formatters.tokens.IEventsCache"
}

**Additional Topics:** Equipment and Consumables, Events and Handlers, User Interface, Missions and Objectives

### gui.server_events.cond_formatters.tokens.IEventsCache.getQuestsDossierBonuses

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.server_events.cond_formatters.tokens.IEventsCache"
}

**Additional Topics:** Equipment and Consumables, Events and Handlers, User Interface, Missions and Objectives

### gui.server_events.cond_formatters.tokens.IEventsCache.getRankedQuests

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.server_events.cond_formatters.tokens.IEventsCache"
}

**Additional Topics:** Battle Modes and Scenarios, Equipment and Consumables, Events and Handlers, User Interface

### gui.server_events.cond_formatters.tokens.IEventsCache.getRentAction

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, item, rentPackage)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.server_events.cond_formatters.tokens.IEventsCache"
}

**Additional Topics:** Equipment and Consumables, Events and Handlers, User Interface

### gui.server_events.cond_formatters.tokens.IEventsCache.getSquadBonusLevelDistance

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.server_events.cond_formatters.tokens.IEventsCache"
}

**Additional Topics:** Equipment and Consumables, Events and Handlers, User Interface

### gui.server_events.cond_formatters.tokens.IEventsCache.getSquadPenaltyLevelDistance

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.server_events.cond_formatters.tokens.IEventsCache"
}

**Additional Topics:** Equipment and Consumables, Events and Handlers, User Interface

### gui.server_events.cond_formatters.tokens.IEventsCache.getSquadXPFactor

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.server_events.cond_formatters.tokens.IEventsCache"
}

**Additional Topics:** Equipment and Consumables, Events and Handlers, User Interface

### gui.server_events.cond_formatters.tokens.IEventsCache.getSquadZeroBonuses

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.server_events.cond_formatters.tokens.IEventsCache"
}

**Additional Topics:** Equipment and Consumables, Events and Handlers, User Interface

### gui.server_events.cond_formatters.tokens.IEventsCache.getUngroupedBasicQuestByID

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, qID)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.server_events.cond_formatters.tokens.IEventsCache"
}

**Additional Topics:** Equipment and Consumables, Events and Handlers, User Interface, Missions and Objectives

### gui.server_events.cond_formatters.tokens.IEventsCache.getWeeklyQuests

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.server_events.cond_formatters.tokens.IEventsCache"
}

**Additional Topics:** Equipment and Consumables, Events and Handlers, User Interface, Missions and Objectives

### gui.server_events.cond_formatters.tokens.IEventsCache.hasQuestDelayedRewards

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, questID)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.server_events.cond_formatters.tokens.IEventsCache"
}

**Additional Topics:** Equipment and Consumables, Events and Handlers, User Interface, Missions and Objectives

### gui.server_events.cond_formatters.tokens.IEventsCache.init

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.server_events.cond_formatters.tokens.IEventsCache"
}

**Additional Topics:** Equipment and Consumables, Events and Handlers, User Interface

### gui.server_events.cond_formatters.tokens.IEventsCache.isBalancedSquadEnabled

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.server_events.cond_formatters.tokens.IEventsCache"
}

**Additional Topics:** Equipment and Consumables, Events and Handlers, User Interface

### gui.server_events.cond_formatters.tokens.IEventsCache.isSquadXpFactorsEnabled

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.server_events.cond_formatters.tokens.IEventsCache"
}

**Additional Topics:** Equipment and Consumables, Events and Handlers, User Interface

### gui.server_events.cond_formatters.tokens.IEventsCache.isStarted

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.server_events.cond_formatters.tokens.IEventsCache"
}

**Additional Topics:** Equipment and Consumables, Events and Handlers, User Interface

### gui.server_events.cond_formatters.tokens.IEventsCache.prefetcher

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.server_events.cond_formatters.tokens.IEventsCache"
}

**Additional Topics:** Equipment and Consumables, Events and Handlers, User Interface

### gui.server_events.cond_formatters.tokens.IEventsCache.questsProgress

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.server_events.cond_formatters.tokens.IEventsCache"
}

**Additional Topics:** Equipment and Consumables, Events and Handlers, User Interface, Missions and Objectives

### gui.server_events.cond_formatters.tokens.IEventsCache.start

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.server_events.cond_formatters.tokens.IEventsCache"
}

**Additional Topics:** Equipment and Consumables, Events and Handlers, User Interface

### gui.server_events.cond_formatters.tokens.IEventsCache.stop

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.server_events.cond_formatters.tokens.IEventsCache"
}

**Additional Topics:** Equipment and Consumables, Events and Handlers, User Interface

### gui.server_events.cond_formatters.tokens.IEventsCache.update

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.server_events.cond_formatters.tokens.IEventsCache"
}

**Additional Topics:** Equipment and Consumables, Events and Handlers, User Interface

### gui.server_events.cond_formatters.tokens.IEventsCache.waitForSync

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.server_events.cond_formatters.tokens.IEventsCache"
}

**Additional Topics:** Equipment and Consumables, Events and Handlers, User Interface

### gui.server_events.cond_formatters.tokens.PreFormattedTokenCondition

- Type: class
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "attribute_count": 8, 
  "attribute_names": [
    "eventsCache", 
    "getCounterText", 
    "getImage", 
    "gotCount", 
    "title"
  ], 
  "bases": [
    "gui.server_events.cond_formatters.tokens._PreFormattedTokenCondition"
  ]
}

**Additional Topics:** Equipment and Consumables, Events and Handlers, User Interface

### gui.server_events.cond_formatters.tokens.PreFormattedTokenCondition.getCounterText

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.server_events.cond_formatters.tokens.PreFormattedTokenCondition"
}

**Additional Topics:** Statistics and Analytics, Equipment and Consumables, Events and Handlers, User Interface

### gui.server_events.cond_formatters.tokens.PreFormattedTokenCondition.getImage

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, size)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.server_events.cond_formatters.tokens.PreFormattedTokenCondition"
}

**Additional Topics:** Equipment and Consumables, Events and Handlers, User Interface

### gui.server_events.cond_formatters.tokens.PreFormattedTokenCondition.gotCount

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.server_events.cond_formatters.tokens.PreFormattedTokenCondition"
}

**Additional Topics:** Equipment and Consumables, Events and Handlers, User Interface

### gui.server_events.cond_formatters.tokens.PreFormattedTokenCondition.title

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.server_events.cond_formatters.tokens.PreFormattedTokenCondition"
}

**Additional Topics:** Equipment and Consumables, Events and Handlers, User Interface

### gui.server_events.cond_formatters.tokens.SoftException

- Type: class
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "attribute_count": 3, 
  "attribute_names": [], 
  "bases": [
    "exceptions.Exception"
  ]
}

**Additional Topics:** Equipment and Consumables, Events and Handlers, User Interface, Logging and Diagnostics

### gui.server_events.cond_formatters.tokens.TOKEN_SIZES

- Type: class
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "attribute_count": 5, 
  "attribute_names": [
    "BIG", 
    "MEDIUM", 
    "SMALL"
  ], 
  "bases": [
    "shared_utils.CONST_CONTAINER"
  ]
}

**Additional Topics:** Equipment and Consumables, Events and Handlers, User Interface

### gui.server_events.cond_formatters.tokens.TokenConditionFormatter

- Type: class
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "attribute_count": 3, 
  "attribute_names": [
    "format"
  ], 
  "bases": [
    "gui.server_events.cond_formatters.formatters.ConditionFormatter"
  ]
}

**Additional Topics:** Equipment and Consumables, Events and Handlers, User Interface

### gui.server_events.cond_formatters.tokens.TokenConditionFormatter.format

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, condition, event)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.server_events.cond_formatters.tokens.TokenConditionFormatter"
}

**Additional Topics:** Equipment and Consumables, Events and Handlers, User Interface

### gui.server_events.cond_formatters.tokens.TokensConditionFormatter

- Type: class
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "attribute_count": 7, 
  "attribute_names": [
    "_getFormattedField", 
    "_packCondition", 
    "_packConditions", 
    "format"
  ], 
  "bases": [
    "gui.server_events.cond_formatters.formatters.ConditionsFormatter"
  ]
}

**Additional Topics:** Equipment and Consumables, Events and Handlers, User Interface

### gui.server_events.cond_formatters.tokens.TokensConditionFormatter._getFormattedField

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, *args, **kwargs)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.server_events.cond_formatters.tokens.TokensConditionFormatter"
}

**Additional Topics:** Equipment and Consumables, Events and Handlers, User Interface

### gui.server_events.cond_formatters.tokens.TokensConditionFormatter._packCondition

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, *args, **kwargs)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.server_events.cond_formatters.tokens.TokensConditionFormatter"
}

**Additional Topics:** Equipment and Consumables, Events and Handlers, User Interface

### gui.server_events.cond_formatters.tokens.TokensConditionFormatter._packConditions

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, *args, **kwargs)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.server_events.cond_formatters.tokens.TokensConditionFormatter"
}

**Additional Topics:** Equipment and Consumables, Events and Handlers, User Interface

### gui.server_events.cond_formatters.tokens.TokensConditionFormatter.format

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, conditions, event)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.server_events.cond_formatters.tokens.TokensConditionFormatter"
}

**Additional Topics:** Equipment and Consumables, Events and Handlers, User Interface

### gui.server_events.cond_formatters.tokens.TokensMarathonFormatter

- Type: class
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "attribute_count": 7, 
  "attribute_names": [
    "BIG_ICONS_COUNT", 
    "format"
  ], 
  "bases": [
    "__builtin__.object"
  ]
}

**Additional Topics:** Equipment and Consumables, Events and Handlers, User Interface

### gui.server_events.cond_formatters.tokens.TokensMarathonFormatter.format

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, event)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.server_events.cond_formatters.tokens.TokensMarathonFormatter"
}

**Additional Topics:** Equipment and Consumables, Events and Handlers, User Interface

### gui.server_events.cond_formatters.tokens._PreFormattedTokenCondition

- Type: class
- Evidence Levels: CONFIRMED

**Documentation:**

_PreFormattedTokenCondition(tokenID, styleID, eventID, needCount)

**Attributes and Metadata (JSON):**

{
  "attribute_count": 16, 
  "attribute_names": [
    "_asdict", 
    "_fields", 
    "_make", 
    "_replace", 
    "eventID", 
    "needCount", 
    "styleID", 
    "tokenID"
  ], 
  "bases": [
    "__builtin__.tuple"
  ]
}

**Additional Topics:** Vehicle Customization, Equipment and Consumables, Events and Handlers, User Interface

### gui.server_events.cond_formatters.tokens._PreFormattedTokenCondition._asdict

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (t)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.server_events.cond_formatters.tokens._PreFormattedTokenCondition"
}

**Additional Topics:** Equipment and Consumables, Events and Handlers, User Interface

### gui.server_events.cond_formatters.tokens._PreFormattedTokenCondition._make

- Type: method
- Evidence Levels: CONFIRMED

**Documentation:**

Make a new _PreFormattedTokenCondition object from a sequence or iterable

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.server_events.cond_formatters.tokens._PreFormattedTokenCondition"
}

**Additional Topics:** Equipment and Consumables, Events and Handlers, User Interface

### gui.server_events.cond_formatters.tokens._PreFormattedTokenCondition._replace

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (_self, **kwds)

**Documentation:**

Return a new _PreFormattedTokenCondition object replacing specified fields with new values

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.server_events.cond_formatters.tokens._PreFormattedTokenCondition"
}

**Additional Topics:** Equipment and Consumables, Events and Handlers, User Interface

### gui.server_events.cond_formatters.tokens._PreFormattedTokenCondition.eventID

- Type: property
- Evidence Levels: CONFIRMED

**Documentation:**

Alias for field number 2

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.server_events.cond_formatters.tokens._PreFormattedTokenCondition"
}

**Additional Topics:** Equipment and Consumables, Events and Handlers, User Interface

### gui.server_events.cond_formatters.tokens._PreFormattedTokenCondition.needCount

- Type: property
- Evidence Levels: CONFIRMED

**Documentation:**

Alias for field number 3

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.server_events.cond_formatters.tokens._PreFormattedTokenCondition"
}

**Additional Topics:** Equipment and Consumables, Events and Handlers, User Interface

### gui.server_events.cond_formatters.tokens._PreFormattedTokenCondition.styleID

- Type: property
- Evidence Levels: CONFIRMED

**Documentation:**

Alias for field number 1

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.server_events.cond_formatters.tokens._PreFormattedTokenCondition"
}

**Additional Topics:** Vehicle Customization, Equipment and Consumables, Events and Handlers, User Interface

### gui.server_events.cond_formatters.tokens._PreFormattedTokenCondition.tokenID

- Type: property
- Evidence Levels: CONFIRMED

**Documentation:**

Alias for field number 0

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.server_events.cond_formatters.tokens._PreFormattedTokenCondition"
}

**Additional Topics:** Equipment and Consumables, Events and Handlers, User Interface

### gui.server_events.cond_formatters.tokens.namedtuple

- Type: function
- Evidence Levels: CONFIRMED
- Signature: (*args, **kwargs)

**Attributes and Metadata (JSON):**

{
  "callable": true
}

**Additional Topics:** Equipment and Consumables, Events and Handlers, User Interface

## Relationships

- gui.server_events.cond_formatters.tokens.TokenConditionFormatter - **INHERITS** -> gui.server_events.cond_formatters.formatters.ConditionFormatter (Runtime class __bases__)
- gui.server_events.cond_formatters.tokens.TokenConditionFormatter - **DECLARES_METHOD** -> gui.server_events.cond_formatters.tokens.TokenConditionFormatter.format (Runtime class dictionary)
- gui.server_events.cond_formatters.tokens.PreFormattedTokenCondition - **INHERITS** -> gui.server_events.cond_formatters.tokens._PreFormattedTokenCondition (Runtime class __bases__)
- gui.server_events.cond_formatters.tokens.PreFormattedTokenCondition - **DECLARES_METHOD** -> gui.server_events.cond_formatters.tokens.PreFormattedTokenCondition.getCounterText (Runtime class dictionary)
- gui.server_events.cond_formatters.tokens.PreFormattedTokenCondition - **DECLARES_PROPERTY** -> gui.server_events.cond_formatters.tokens.PreFormattedTokenCondition.gotCount (Runtime property descriptor)
- gui.server_events.cond_formatters.tokens.PreFormattedTokenCondition - **DECLARES_PROPERTY** -> gui.server_events.cond_formatters.tokens.PreFormattedTokenCondition.title (Runtime property descriptor)
- gui.server_events.cond_formatters.tokens.PreFormattedTokenCondition - **DECLARES_METHOD** -> gui.server_events.cond_formatters.tokens.PreFormattedTokenCondition.getImage (Runtime class dictionary)
- gui.server_events.cond_formatters.tokens._PreFormattedTokenCondition - **INHERITS** -> __builtin__.tuple (Runtime class __bases__)
- gui.server_events.cond_formatters.tokens._PreFormattedTokenCondition - **DECLARES_PROPERTY** -> gui.server_events.cond_formatters.tokens._PreFormattedTokenCondition.eventID (Runtime property descriptor)
- gui.server_events.cond_formatters.tokens._PreFormattedTokenCondition - **DECLARES_PROPERTY** -> gui.server_events.cond_formatters.tokens._PreFormattedTokenCondition.tokenID (Runtime property descriptor)
- gui.server_events.cond_formatters.tokens._PreFormattedTokenCondition - **DECLARES_METHOD** -> gui.server_events.cond_formatters.tokens._PreFormattedTokenCondition._make (Runtime class dictionary)
- gui.server_events.cond_formatters.tokens._PreFormattedTokenCondition - **DECLARES_PROPERTY** -> gui.server_events.cond_formatters.tokens._PreFormattedTokenCondition.needCount (Runtime property descriptor)
- gui.server_events.cond_formatters.tokens._PreFormattedTokenCondition - **DECLARES_METHOD** -> gui.server_events.cond_formatters.tokens._PreFormattedTokenCondition._replace (Runtime class dictionary)
- gui.server_events.cond_formatters.tokens._PreFormattedTokenCondition - **DECLARES_METHOD** -> gui.server_events.cond_formatters.tokens._PreFormattedTokenCondition._asdict (Runtime class dictionary)
- gui.server_events.cond_formatters.tokens._PreFormattedTokenCondition - **DECLARES_PROPERTY** -> gui.server_events.cond_formatters.tokens._PreFormattedTokenCondition.styleID (Runtime property descriptor)
- gui.server_events.cond_formatters.tokens.ConditionFormatter - **INHERITS** -> __builtin__.object (Runtime class __bases__)
- gui.server_events.cond_formatters.tokens.ConditionFormatter - **DECLARES_METHOD** -> gui.server_events.cond_formatters.tokens.ConditionFormatter._getSortKey (Runtime class dictionary)
- gui.server_events.cond_formatters.tokens.ConditionFormatter - **DECLARES_METHOD** -> gui.server_events.cond_formatters.tokens.ConditionFormatter.format (Runtime class dictionary)
- gui.server_events.cond_formatters.tokens.ConditionFormatter - **DECLARES_METHOD** -> gui.server_events.cond_formatters.tokens.ConditionFormatter._format (Runtime class dictionary)
- gui.server_events.cond_formatters.tokens.TokensConditionFormatter - **INHERITS** -> gui.server_events.cond_formatters.formatters.ConditionsFormatter (Runtime class __bases__)
- gui.server_events.cond_formatters.tokens.TokensConditionFormatter - **DECLARES_METHOD** -> gui.server_events.cond_formatters.tokens.TokensConditionFormatter._packCondition (Runtime class dictionary)
- gui.server_events.cond_formatters.tokens.TokensConditionFormatter - **DECLARES_METHOD** -> gui.server_events.cond_formatters.tokens.TokensConditionFormatter._packConditions (Runtime class dictionary)
- gui.server_events.cond_formatters.tokens.TokensConditionFormatter - **DECLARES_METHOD** -> gui.server_events.cond_formatters.tokens.TokensConditionFormatter.format (Runtime class dictionary)
- gui.server_events.cond_formatters.tokens.TokensConditionFormatter - **DECLARES_METHOD** -> gui.server_events.cond_formatters.tokens.TokensConditionFormatter._getFormattedField (Runtime class dictionary)
- gui.server_events.cond_formatters.tokens.TokensMarathonFormatter - **INHERITS** -> __builtin__.object (Runtime class __bases__)
- gui.server_events.cond_formatters.tokens.TokensMarathonFormatter - **DECLARES_METHOD** -> gui.server_events.cond_formatters.tokens.TokensMarathonFormatter.format (Runtime class dictionary)
- gui.server_events.cond_formatters.tokens.ConditionsFormatter - **INHERITS** -> __builtin__.object (Runtime class __bases__)
- gui.server_events.cond_formatters.tokens.ConditionsFormatter - **DECLARES_METHOD** -> gui.server_events.cond_formatters.tokens.ConditionsFormatter._packConditions (Runtime class dictionary)
- gui.server_events.cond_formatters.tokens.ConditionsFormatter - **DECLARES_METHOD** -> gui.server_events.cond_formatters.tokens.ConditionsFormatter.format (Runtime class dictionary)
- gui.server_events.cond_formatters.tokens.ConditionsFormatter - **DECLARES_METHOD** -> gui.server_events.cond_formatters.tokens.ConditionsFormatter.addFormatter (Runtime class dictionary)
- gui.server_events.cond_formatters.tokens.ConditionsFormatter - **DECLARES_METHOD** -> gui.server_events.cond_formatters.tokens.ConditionsFormatter._packCondition (Runtime class dictionary)
- gui.server_events.cond_formatters.tokens.ConditionsFormatter - **DECLARES_METHOD** -> gui.server_events.cond_formatters.tokens.ConditionsFormatter.hasFormatter (Runtime class dictionary)
- gui.server_events.cond_formatters.tokens.ConditionsFormatter - **DECLARES_METHOD** -> gui.server_events.cond_formatters.tokens.ConditionsFormatter.getConditionFormatter (Runtime class dictionary)
- gui.server_events.cond_formatters.tokens.ConditionsFormatter - **DECLARES_METHOD** -> gui.server_events.cond_formatters.tokens.ConditionsFormatter._getFormattedField (Runtime class dictionary)
- gui.server_events.cond_formatters.tokens - **IMPORTS** -> helpers.dependency (Runtime module namespace reference)
- gui.server_events.cond_formatters.tokens - **IMPORTS** -> gui.shared.formatters.text_styles (Runtime module namespace reference)
- gui.server_events.cond_formatters.tokens.TOKEN_SIZES - **INHERITS** -> shared_utils.CONST_CONTAINER (Runtime class __bases__)
- gui.server_events.cond_formatters.tokens.IEventsCache - **INHERITS** -> __builtin__.object (Runtime class __bases__)
- gui.server_events.cond_formatters.tokens.IEventsCache - **DECLARES_PROPERTY** -> gui.server_events.cond_formatters.tokens.IEventsCache.dailyQuests (Runtime property descriptor)
- gui.server_events.cond_formatters.tokens.IEventsCache - **DECLARES_METHOD** -> gui.server_events.cond_formatters.tokens.IEventsCache.getSquadXPFactor (Runtime class dictionary)
- gui.server_events.cond_formatters.tokens.IEventsCache - **DECLARES_METHOD** -> gui.server_events.cond_formatters.tokens.IEventsCache.getGroups (Runtime class dictionary)
- gui.server_events.cond_formatters.tokens.IEventsCache - **DECLARES_PROPERTY** -> gui.server_events.cond_formatters.tokens.IEventsCache.prefetcher (Runtime property descriptor)
- gui.server_events.cond_formatters.tokens.IEventsCache - **DECLARES_METHOD** -> gui.server_events.cond_formatters.tokens.IEventsCache.fini (Runtime class dictionary)
- gui.server_events.cond_formatters.tokens.IEventsCache - **DECLARES_METHOD** -> gui.server_events.cond_formatters.tokens.IEventsCache.getAnnouncedActions (Runtime class dictionary)
- gui.server_events.cond_formatters.tokens.IEventsCache - **DECLARES_METHOD** -> gui.server_events.cond_formatters.tokens.IEventsCache.getActiveQuests (Runtime class dictionary)
- gui.server_events.cond_formatters.tokens.IEventsCache - **DECLARES_METHOD** -> gui.server_events.cond_formatters.tokens.IEventsCache.getAllQuests (Runtime class dictionary)
- gui.server_events.cond_formatters.tokens.IEventsCache - **DECLARES_PROPERTY** -> gui.server_events.cond_formatters.tokens.IEventsCache.questsProgress (Runtime property descriptor)
- gui.server_events.cond_formatters.tokens.IEventsCache - **DECLARES_METHOD** -> gui.server_events.cond_formatters.tokens.IEventsCache.getCompensation (Runtime class dictionary)
- gui.server_events.cond_formatters.tokens.IEventsCache - **DECLARES_METHOD** -> gui.server_events.cond_formatters.tokens.IEventsCache.getQuestsByIDs (Runtime class dictionary)
- gui.server_events.cond_formatters.tokens.IEventsCache - **DECLARES_METHOD** -> gui.server_events.cond_formatters.tokens.IEventsCache.getLobbyHeaderTabCounter (Runtime class dictionary)
- gui.server_events.cond_formatters.tokens.IEventsCache - **DECLARES_METHOD** -> gui.server_events.cond_formatters.tokens.IEventsCache.isBalancedSquadEnabled (Runtime class dictionary)
- gui.server_events.cond_formatters.tokens.IEventsCache - **DECLARES_METHOD** -> gui.server_events.cond_formatters.tokens.IEventsCache.getBattleQuests (Runtime class dictionary)
- gui.server_events.cond_formatters.tokens.IEventsCache - **DECLARES_METHOD** -> gui.server_events.cond_formatters.tokens.IEventsCache.getQuestsByTokenRequirement (Runtime class dictionary)
- gui.server_events.cond_formatters.tokens.IEventsCache - **DECLARES_PROPERTY** -> gui.server_events.cond_formatters.tokens.IEventsCache.isStarted (Runtime property descriptor)
- gui.server_events.cond_formatters.tokens.IEventsCache - **DECLARES_METHOD** -> gui.server_events.cond_formatters.tokens.IEventsCache.getCurrentEvents (Runtime class dictionary)
- gui.server_events.cond_formatters.tokens.IEventsCache - **DECLARES_METHOD** -> gui.server_events.cond_formatters.tokens.IEventsCache.start (Runtime class dictionary)
- gui.server_events.cond_formatters.tokens.IEventsCache - **DECLARES_METHOD** -> gui.server_events.cond_formatters.tokens.IEventsCache.isSquadXpFactorsEnabled (Runtime class dictionary)
- gui.server_events.cond_formatters.tokens.IEventsCache - **DECLARES_METHOD** -> gui.server_events.cond_formatters.tokens.IEventsCache.getQuests (Runtime class dictionary)
- gui.server_events.cond_formatters.tokens.IEventsCache - **DECLARES_METHOD** -> gui.server_events.cond_formatters.tokens.IEventsCache.getPremiumQuests (Runtime class dictionary)
- gui.server_events.cond_formatters.tokens.IEventsCache - **DECLARES_METHOD** -> gui.server_events.cond_formatters.tokens.IEventsCache.getMotiveQuests (Runtime class dictionary)
- gui.server_events.cond_formatters.tokens.IEventsCache - **DECLARES_METHOD** -> gui.server_events.cond_formatters.tokens.IEventsCache.getDailyQuests (Runtime class dictionary)
- gui.server_events.cond_formatters.tokens.IEventsCache - **DECLARES_PROPERTY** -> gui.server_events.cond_formatters.tokens.IEventsCache.waitForSync (Runtime property descriptor)
- gui.server_events.cond_formatters.tokens.IEventsCache - **DECLARES_METHOD** -> gui.server_events.cond_formatters.tokens.IEventsCache.stop (Runtime class dictionary)
- gui.server_events.cond_formatters.tokens.IEventsCache - **DECLARES_METHOD** -> gui.server_events.cond_formatters.tokens.IEventsCache.getLockedPersonalMissions (Runtime class dictionary)
- gui.server_events.cond_formatters.tokens.IEventsCache - **DECLARES_METHOD** -> gui.server_events.cond_formatters.tokens.IEventsCache.getUngroupedBasicQuestByID (Runtime class dictionary)
- gui.server_events.cond_formatters.tokens.IEventsCache - **DECLARES_METHOD** -> gui.server_events.cond_formatters.tokens.IEventsCache.getActionEntities (Runtime class dictionary)
- gui.server_events.cond_formatters.tokens.IEventsCache - **DECLARES_METHOD** -> gui.server_events.cond_formatters.tokens.IEventsCache.getRankedQuests (Runtime class dictionary)
- gui.server_events.cond_formatters.tokens.IEventsCache - **DECLARES_METHOD** -> gui.server_events.cond_formatters.tokens.IEventsCache.init (Runtime class dictionary)
- gui.server_events.cond_formatters.tokens.IEventsCache - **DECLARES_METHOD** -> gui.server_events.cond_formatters.tokens.IEventsCache.getAllEvents (Runtime class dictionary)
- gui.server_events.cond_formatters.tokens.IEventsCache - **DECLARES_METHOD** -> gui.server_events.cond_formatters.tokens.IEventsCache.getWeeklyQuests (Runtime class dictionary)
- gui.server_events.cond_formatters.tokens.IEventsCache - **DECLARES_METHOD** -> gui.server_events.cond_formatters.tokens.IEventsCache.clear (Runtime class dictionary)
- gui.server_events.cond_formatters.tokens.IEventsCache - **DECLARES_METHOD** -> gui.server_events.cond_formatters.tokens.IEventsCache.getHiddenQuests (Runtime class dictionary)
- gui.server_events.cond_formatters.tokens.IEventsCache - **DECLARES_METHOD** -> gui.server_events.cond_formatters.tokens.IEventsCache.getQuestByID (Runtime class dictionary)
- gui.server_events.cond_formatters.tokens.IEventsCache - **DECLARES_METHOD** -> gui.server_events.cond_formatters.tokens.IEventsCache.getAffectedAction (Runtime class dictionary)
- gui.server_events.cond_formatters.tokens.IEventsCache - **DECLARES_METHOD** -> gui.server_events.cond_formatters.tokens.IEventsCache.getSquadBonusLevelDistance (Runtime class dictionary)
- gui.server_events.cond_formatters.tokens.IEventsCache - **DECLARES_METHOD** -> gui.server_events.cond_formatters.tokens.IEventsCache.getProgressiveReward (Runtime class dictionary)
- gui.server_events.cond_formatters.tokens.IEventsCache - **DECLARES_METHOD** -> gui.server_events.cond_formatters.tokens.IEventsCache.getRentAction (Runtime class dictionary)
- gui.server_events.cond_formatters.tokens.IEventsCache - **DECLARES_METHOD** -> gui.server_events.cond_formatters.tokens.IEventsCache.getEvents (Runtime class dictionary)
- gui.server_events.cond_formatters.tokens.IEventsCache - **DECLARES_METHOD** -> gui.server_events.cond_formatters.tokens.IEventsCache.getEconomicsAction (Runtime class dictionary)
- gui.server_events.cond_formatters.tokens.IEventsCache - **DECLARES_METHOD** -> gui.server_events.cond_formatters.tokens.IEventsCache.getLockedQuestTypes (Runtime class dictionary)
- gui.server_events.cond_formatters.tokens.IEventsCache - **DECLARES_METHOD** -> gui.server_events.cond_formatters.tokens.IEventsCache.hasQuestDelayedRewards (Runtime class dictionary)
- gui.server_events.cond_formatters.tokens.IEventsCache - **DECLARES_METHOD** -> gui.server_events.cond_formatters.tokens.IEventsCache.getActions (Runtime class dictionary)
- gui.server_events.cond_formatters.tokens.IEventsCache - **DECLARES_METHOD** -> gui.server_events.cond_formatters.tokens.IEventsCache.getSquadZeroBonuses (Runtime class dictionary)
- gui.server_events.cond_formatters.tokens.IEventsCache - **DECLARES_METHOD** -> gui.server_events.cond_formatters.tokens.IEventsCache.getBalancedSquadBounds (Runtime class dictionary)
- gui.server_events.cond_formatters.tokens.IEventsCache - **DECLARES_METHOD** -> gui.server_events.cond_formatters.tokens.IEventsCache.update (Runtime class dictionary)
- gui.server_events.cond_formatters.tokens.IEventsCache - **DECLARES_METHOD** -> gui.server_events.cond_formatters.tokens.IEventsCache.getAdvisableQuests (Runtime class dictionary)
- gui.server_events.cond_formatters.tokens.IEventsCache - **DECLARES_METHOD** -> gui.server_events.cond_formatters.tokens.IEventsCache.getPersonalMissions (Runtime class dictionary)
- gui.server_events.cond_formatters.tokens.IEventsCache - **DECLARES_METHOD** -> gui.server_events.cond_formatters.tokens.IEventsCache.getQuestsByTokenBonus (Runtime class dictionary)
- gui.server_events.cond_formatters.tokens.IEventsCache - **DECLARES_METHOD** -> gui.server_events.cond_formatters.tokens.IEventsCache.getItemAction (Runtime class dictionary)
- gui.server_events.cond_formatters.tokens.IEventsCache - **DECLARES_METHOD** -> gui.server_events.cond_formatters.tokens.IEventsCache.getBoosterAction (Runtime class dictionary)
- gui.server_events.cond_formatters.tokens.IEventsCache - **DECLARES_METHOD** -> gui.server_events.cond_formatters.tokens.IEventsCache.getDailyEpicQuest (Runtime class dictionary)
- gui.server_events.cond_formatters.tokens.IEventsCache - **DECLARES_METHOD** -> gui.server_events.cond_formatters.tokens.IEventsCache.getSquadPenaltyLevelDistance (Runtime class dictionary)
- gui.server_events.cond_formatters.tokens.IEventsCache - **DECLARES_METHOD** -> gui.server_events.cond_formatters.tokens.IEventsCache.getQuestsDossierBonuses (Runtime class dictionary)
- gui.server_events.cond_formatters.tokens.IEventsCache - **DECLARES_METHOD** -> gui.server_events.cond_formatters.tokens.IEventsCache.getFutureEvents (Runtime class dictionary)
- gui.server_events.cond_formatters.tokens.SoftException - **INHERITS** -> exceptions.Exception (Runtime class __bases__)