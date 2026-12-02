# web.web_client_api.shop.actions

- **Source:** REPL
- **Source Status:** CONFIRMED
- **Topic:** Client-Server Communication
- **Identifier:** REPL://module/web.web_client_api.shop.actions
- **Objects:** 64
- **Updated:** 2026-12-02 11:23:44

## Objects

### web.web_client_api.shop.actions

- Type: module
- Evidence Levels: CONFIRMED

**Representation:**

scripts/client/web/web_client_api/shop/actions.pyc

**Attributes and Metadata (JSON):**

{
  "attribute_count": 15, 
  "attribute_names": [
    "ActionsWebApiMixin", 
    "IEventsCache", 
    "W2CSchema", 
    "_filterActions", 
    "absolute_import", 
    "dependency", 
    "formatters", 
    "getAllActionsInfoIterator", 
    "w2c"
  ]
}

**Additional Topics:** Equipment and Consumables, Store and Purchases

### web.web_client_api.shop.actions.ActionsWebApiMixin

- Type: class
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "attribute_count": 6, 
  "attribute_names": [
    "eventsCache", 
    "getActions"
  ], 
  "bases": [
    "__builtin__.object"
  ]
}

**Additional Topics:** Equipment and Consumables, Store and Purchases

### web.web_client_api.shop.actions.ActionsWebApiMixin.getActions

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (*args, **kwargs)

**Attributes and Metadata (JSON):**

{
  "owner_class": "web.web_client_api.shop.actions.ActionsWebApiMixin"
}

**Additional Topics:** Equipment and Consumables, Store and Purchases

### web.web_client_api.shop.actions.IEventsCache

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

**Additional Topics:** Equipment and Consumables, Events and Handlers, Store and Purchases

### web.web_client_api.shop.actions.IEventsCache.clear

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "web.web_client_api.shop.actions.IEventsCache"
}

**Additional Topics:** Equipment and Consumables, Events and Handlers, Store and Purchases

### web.web_client_api.shop.actions.IEventsCache.dailyQuests

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "web.web_client_api.shop.actions.IEventsCache"
}

**Additional Topics:** Equipment and Consumables, Events and Handlers, Missions and Objectives, Store and Purchases

### web.web_client_api.shop.actions.IEventsCache.fini

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "web.web_client_api.shop.actions.IEventsCache"
}

**Additional Topics:** Equipment and Consumables, Events and Handlers, Store and Purchases

### web.web_client_api.shop.actions.IEventsCache.getActionEntities

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "web.web_client_api.shop.actions.IEventsCache"
}

**Additional Topics:** Equipment and Consumables, Events and Handlers, Store and Purchases

### web.web_client_api.shop.actions.IEventsCache.getActions

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "web.web_client_api.shop.actions.IEventsCache"
}

**Additional Topics:** Equipment and Consumables, Events and Handlers, Store and Purchases

### web.web_client_api.shop.actions.IEventsCache.getActiveQuests

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "web.web_client_api.shop.actions.IEventsCache"
}

**Additional Topics:** Equipment and Consumables, Events and Handlers, Missions and Objectives, Store and Purchases

### web.web_client_api.shop.actions.IEventsCache.getAdvisableQuests

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "web.web_client_api.shop.actions.IEventsCache"
}

**Additional Topics:** Equipment and Consumables, Events and Handlers, Missions and Objectives, Store and Purchases

### web.web_client_api.shop.actions.IEventsCache.getAffectedAction

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, item)

**Attributes and Metadata (JSON):**

{
  "owner_class": "web.web_client_api.shop.actions.IEventsCache"
}

**Additional Topics:** Equipment and Consumables, Events and Handlers, Store and Purchases

### web.web_client_api.shop.actions.IEventsCache.getAllEvents

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "web.web_client_api.shop.actions.IEventsCache"
}

**Additional Topics:** Equipment and Consumables, Events and Handlers, Store and Purchases

### web.web_client_api.shop.actions.IEventsCache.getAllQuests

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "web.web_client_api.shop.actions.IEventsCache"
}

**Additional Topics:** Equipment and Consumables, Events and Handlers, Missions and Objectives, Store and Purchases

### web.web_client_api.shop.actions.IEventsCache.getAnnouncedActions

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "web.web_client_api.shop.actions.IEventsCache"
}

**Additional Topics:** Equipment and Consumables, Events and Handlers, Store and Purchases

### web.web_client_api.shop.actions.IEventsCache.getBalancedSquadBounds

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "web.web_client_api.shop.actions.IEventsCache"
}

**Additional Topics:** Equipment and Consumables, Events and Handlers, Store and Purchases

### web.web_client_api.shop.actions.IEventsCache.getBattleQuests

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "web.web_client_api.shop.actions.IEventsCache"
}

**Additional Topics:** Battle Logic, Equipment and Consumables, Events and Handlers, Missions and Objectives

### web.web_client_api.shop.actions.IEventsCache.getBoosterAction

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "web.web_client_api.shop.actions.IEventsCache"
}

**Additional Topics:** Equipment and Consumables, Events and Handlers, Store and Purchases

### web.web_client_api.shop.actions.IEventsCache.getCompensation

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, tokenID)

**Attributes and Metadata (JSON):**

{
  "owner_class": "web.web_client_api.shop.actions.IEventsCache"
}

**Additional Topics:** Equipment and Consumables, Events and Handlers, Store and Purchases

### web.web_client_api.shop.actions.IEventsCache.getCurrentEvents

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "web.web_client_api.shop.actions.IEventsCache"
}

**Additional Topics:** Equipment and Consumables, Events and Handlers, Store and Purchases

### web.web_client_api.shop.actions.IEventsCache.getDailyEpicQuest

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "web.web_client_api.shop.actions.IEventsCache"
}

**Additional Topics:** Equipment and Consumables, Events and Handlers, Missions and Objectives, Store and Purchases

### web.web_client_api.shop.actions.IEventsCache.getDailyQuests

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "web.web_client_api.shop.actions.IEventsCache"
}

**Additional Topics:** Equipment and Consumables, Events and Handlers, Missions and Objectives, Store and Purchases

### web.web_client_api.shop.actions.IEventsCache.getEconomicsAction

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, name)

**Attributes and Metadata (JSON):**

{
  "owner_class": "web.web_client_api.shop.actions.IEventsCache"
}

**Additional Topics:** Equipment and Consumables, Events and Handlers, Store and Purchases

### web.web_client_api.shop.actions.IEventsCache.getEvents

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "web.web_client_api.shop.actions.IEventsCache"
}

**Additional Topics:** Equipment and Consumables, Events and Handlers, Store and Purchases

### web.web_client_api.shop.actions.IEventsCache.getFutureEvents

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "web.web_client_api.shop.actions.IEventsCache"
}

**Additional Topics:** Equipment and Consumables, Events and Handlers, Store and Purchases

### web.web_client_api.shop.actions.IEventsCache.getGroups

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "web.web_client_api.shop.actions.IEventsCache"
}

**Additional Topics:** Equipment and Consumables, Events and Handlers, Store and Purchases

### web.web_client_api.shop.actions.IEventsCache.getHiddenQuests

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "web.web_client_api.shop.actions.IEventsCache"
}

**Additional Topics:** Equipment and Consumables, Events and Handlers, Missions and Objectives, Store and Purchases

### web.web_client_api.shop.actions.IEventsCache.getItemAction

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "web.web_client_api.shop.actions.IEventsCache"
}

**Additional Topics:** Equipment and Consumables, Events and Handlers, Store and Purchases

### web.web_client_api.shop.actions.IEventsCache.getLobbyHeaderTabCounter

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "web.web_client_api.shop.actions.IEventsCache"
}

**Additional Topics:** Statistics and Analytics, Equipment and Consumables, Events and Handlers, Store and Purchases

### web.web_client_api.shop.actions.IEventsCache.getLockedPersonalMissions

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "web.web_client_api.shop.actions.IEventsCache"
}

**Additional Topics:** Missions and Objectives, Equipment and Consumables, Events and Handlers, Store and Purchases

### web.web_client_api.shop.actions.IEventsCache.getLockedQuestTypes

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, branch)

**Attributes and Metadata (JSON):**

{
  "owner_class": "web.web_client_api.shop.actions.IEventsCache"
}

**Additional Topics:** Equipment and Consumables, Events and Handlers, Missions and Objectives, Store and Purchases

### web.web_client_api.shop.actions.IEventsCache.getMotiveQuests

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "web.web_client_api.shop.actions.IEventsCache"
}

**Additional Topics:** Equipment and Consumables, Events and Handlers, Missions and Objectives, Store and Purchases

### web.web_client_api.shop.actions.IEventsCache.getPersonalMissions

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "web.web_client_api.shop.actions.IEventsCache"
}

**Additional Topics:** Missions and Objectives, Equipment and Consumables, Events and Handlers, Store and Purchases

### web.web_client_api.shop.actions.IEventsCache.getPremiumQuests

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "web.web_client_api.shop.actions.IEventsCache"
}

**Additional Topics:** Store and Purchases, Equipment and Consumables, Events and Handlers, Missions and Objectives

### web.web_client_api.shop.actions.IEventsCache.getProgressiveReward

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "web.web_client_api.shop.actions.IEventsCache"
}

**Additional Topics:** Equipment and Consumables, Events and Handlers, Progression and Economy, Store and Purchases

### web.web_client_api.shop.actions.IEventsCache.getQuestByID

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, qID)

**Attributes and Metadata (JSON):**

{
  "owner_class": "web.web_client_api.shop.actions.IEventsCache"
}

**Additional Topics:** Equipment and Consumables, Events and Handlers, Missions and Objectives, Store and Purchases

### web.web_client_api.shop.actions.IEventsCache.getQuests

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "web.web_client_api.shop.actions.IEventsCache"
}

**Additional Topics:** Equipment and Consumables, Events and Handlers, Missions and Objectives, Store and Purchases

### web.web_client_api.shop.actions.IEventsCache.getQuestsByIDs

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, qIDs)

**Attributes and Metadata (JSON):**

{
  "owner_class": "web.web_client_api.shop.actions.IEventsCache"
}

**Additional Topics:** Equipment and Consumables, Events and Handlers, Missions and Objectives, Store and Purchases

### web.web_client_api.shop.actions.IEventsCache.getQuestsByTokenBonus

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, token)

**Attributes and Metadata (JSON):**

{
  "owner_class": "web.web_client_api.shop.actions.IEventsCache"
}

**Additional Topics:** Equipment and Consumables, Events and Handlers, Missions and Objectives, Store and Purchases

### web.web_client_api.shop.actions.IEventsCache.getQuestsByTokenRequirement

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, token)

**Attributes and Metadata (JSON):**

{
  "owner_class": "web.web_client_api.shop.actions.IEventsCache"
}

**Additional Topics:** Equipment and Consumables, Events and Handlers, Missions and Objectives, Store and Purchases

### web.web_client_api.shop.actions.IEventsCache.getQuestsDossierBonuses

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "web.web_client_api.shop.actions.IEventsCache"
}

**Additional Topics:** Equipment and Consumables, Events and Handlers, Missions and Objectives, Store and Purchases

### web.web_client_api.shop.actions.IEventsCache.getRankedQuests

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "web.web_client_api.shop.actions.IEventsCache"
}

**Additional Topics:** Battle Modes and Scenarios, Equipment and Consumables, Events and Handlers, Missions and Objectives

### web.web_client_api.shop.actions.IEventsCache.getRentAction

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, item, rentPackage)

**Attributes and Metadata (JSON):**

{
  "owner_class": "web.web_client_api.shop.actions.IEventsCache"
}

**Additional Topics:** Equipment and Consumables, Events and Handlers, Store and Purchases

### web.web_client_api.shop.actions.IEventsCache.getSquadBonusLevelDistance

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "web.web_client_api.shop.actions.IEventsCache"
}

**Additional Topics:** Equipment and Consumables, Events and Handlers, Store and Purchases

### web.web_client_api.shop.actions.IEventsCache.getSquadPenaltyLevelDistance

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "web.web_client_api.shop.actions.IEventsCache"
}

**Additional Topics:** Equipment and Consumables, Events and Handlers, Store and Purchases

### web.web_client_api.shop.actions.IEventsCache.getSquadXPFactor

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "web.web_client_api.shop.actions.IEventsCache"
}

**Additional Topics:** Equipment and Consumables, Events and Handlers, Store and Purchases

### web.web_client_api.shop.actions.IEventsCache.getSquadZeroBonuses

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "web.web_client_api.shop.actions.IEventsCache"
}

**Additional Topics:** Equipment and Consumables, Events and Handlers, Store and Purchases

### web.web_client_api.shop.actions.IEventsCache.getUngroupedBasicQuestByID

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, qID)

**Attributes and Metadata (JSON):**

{
  "owner_class": "web.web_client_api.shop.actions.IEventsCache"
}

**Additional Topics:** Equipment and Consumables, Events and Handlers, Missions and Objectives, Store and Purchases

### web.web_client_api.shop.actions.IEventsCache.getWeeklyQuests

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "web.web_client_api.shop.actions.IEventsCache"
}

**Additional Topics:** Equipment and Consumables, Events and Handlers, Missions and Objectives, Store and Purchases

### web.web_client_api.shop.actions.IEventsCache.hasQuestDelayedRewards

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, questID)

**Attributes and Metadata (JSON):**

{
  "owner_class": "web.web_client_api.shop.actions.IEventsCache"
}

**Additional Topics:** Equipment and Consumables, Events and Handlers, Missions and Objectives, Progression and Economy

### web.web_client_api.shop.actions.IEventsCache.init

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "web.web_client_api.shop.actions.IEventsCache"
}

**Additional Topics:** Equipment and Consumables, Events and Handlers, Store and Purchases

### web.web_client_api.shop.actions.IEventsCache.isBalancedSquadEnabled

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "web.web_client_api.shop.actions.IEventsCache"
}

**Additional Topics:** Equipment and Consumables, Events and Handlers, Store and Purchases

### web.web_client_api.shop.actions.IEventsCache.isSquadXpFactorsEnabled

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "web.web_client_api.shop.actions.IEventsCache"
}

**Additional Topics:** Equipment and Consumables, Events and Handlers, Store and Purchases

### web.web_client_api.shop.actions.IEventsCache.isStarted

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "web.web_client_api.shop.actions.IEventsCache"
}

**Additional Topics:** Equipment and Consumables, Events and Handlers, Store and Purchases

### web.web_client_api.shop.actions.IEventsCache.prefetcher

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "web.web_client_api.shop.actions.IEventsCache"
}

**Additional Topics:** Equipment and Consumables, Events and Handlers, Store and Purchases

### web.web_client_api.shop.actions.IEventsCache.questsProgress

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "web.web_client_api.shop.actions.IEventsCache"
}

**Additional Topics:** Equipment and Consumables, Events and Handlers, Missions and Objectives, Store and Purchases

### web.web_client_api.shop.actions.IEventsCache.start

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "web.web_client_api.shop.actions.IEventsCache"
}

**Additional Topics:** Equipment and Consumables, Events and Handlers, Store and Purchases

### web.web_client_api.shop.actions.IEventsCache.stop

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "web.web_client_api.shop.actions.IEventsCache"
}

**Additional Topics:** Equipment and Consumables, Events and Handlers, Store and Purchases

### web.web_client_api.shop.actions.IEventsCache.update

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "web.web_client_api.shop.actions.IEventsCache"
}

**Additional Topics:** Equipment and Consumables, Events and Handlers, Store and Purchases

### web.web_client_api.shop.actions.IEventsCache.waitForSync

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "web.web_client_api.shop.actions.IEventsCache"
}

**Additional Topics:** Equipment and Consumables, Events and Handlers, Store and Purchases

### web.web_client_api.shop.actions.W2CSchema

- Type: class
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "attribute_count": 6, 
  "attribute_names": [
    "_W2CSchemaMeta__methods", 
    "_W2CSchemaMeta__schema"
  ], 
  "bases": [
    "web.web_client_api.Schema"
  ]
}

**Additional Topics:** Equipment and Consumables, Store and Purchases

### web.web_client_api.shop.actions._filterActions

- Type: function
- Evidence Levels: CONFIRMED
- Signature: (act)

**Attributes and Metadata (JSON):**

{
  "callable": true
}

**Additional Topics:** Equipment and Consumables, Store and Purchases

### web.web_client_api.shop.actions.getAllActionsInfoIterator

- Type: function
- Evidence Levels: CONFIRMED
- Signature: (actions, entities)

**Attributes and Metadata (JSON):**

{
  "callable": true
}

**Additional Topics:** Equipment and Consumables, Store and Purchases

### web.web_client_api.shop.actions.w2c

- Type: function
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "callable": true
}

**Additional Topics:** Equipment and Consumables, Store and Purchases

## Relationships

- web.web_client_api.shop.actions.ActionsWebApiMixin - **INHERITS** -> __builtin__.object (Runtime class __bases__)
- web.web_client_api.shop.actions.ActionsWebApiMixin - **DECLARES_METHOD** -> web.web_client_api.shop.actions.ActionsWebApiMixin.getActions (Runtime class dictionary)
- web.web_client_api.shop.actions.W2CSchema - **INHERITS** -> web.web_client_api.Schema (Runtime class __bases__)
- web.web_client_api.shop.actions - **IMPORTS** -> web.web_client_api.shop.formatters (Runtime module namespace reference)
- web.web_client_api.shop.actions - **IMPORTS** -> helpers.dependency (Runtime module namespace reference)
- web.web_client_api.shop.actions.IEventsCache - **INHERITS** -> __builtin__.object (Runtime class __bases__)
- web.web_client_api.shop.actions.IEventsCache - **DECLARES_PROPERTY** -> web.web_client_api.shop.actions.IEventsCache.dailyQuests (Runtime property descriptor)
- web.web_client_api.shop.actions.IEventsCache - **DECLARES_METHOD** -> web.web_client_api.shop.actions.IEventsCache.getSquadXPFactor (Runtime class dictionary)
- web.web_client_api.shop.actions.IEventsCache - **DECLARES_METHOD** -> web.web_client_api.shop.actions.IEventsCache.getGroups (Runtime class dictionary)
- web.web_client_api.shop.actions.IEventsCache - **DECLARES_PROPERTY** -> web.web_client_api.shop.actions.IEventsCache.prefetcher (Runtime property descriptor)
- web.web_client_api.shop.actions.IEventsCache - **DECLARES_METHOD** -> web.web_client_api.shop.actions.IEventsCache.fini (Runtime class dictionary)
- web.web_client_api.shop.actions.IEventsCache - **DECLARES_METHOD** -> web.web_client_api.shop.actions.IEventsCache.getAnnouncedActions (Runtime class dictionary)
- web.web_client_api.shop.actions.IEventsCache - **DECLARES_METHOD** -> web.web_client_api.shop.actions.IEventsCache.getActiveQuests (Runtime class dictionary)
- web.web_client_api.shop.actions.IEventsCache - **DECLARES_METHOD** -> web.web_client_api.shop.actions.IEventsCache.getAllQuests (Runtime class dictionary)
- web.web_client_api.shop.actions.IEventsCache - **DECLARES_PROPERTY** -> web.web_client_api.shop.actions.IEventsCache.questsProgress (Runtime property descriptor)
- web.web_client_api.shop.actions.IEventsCache - **DECLARES_METHOD** -> web.web_client_api.shop.actions.IEventsCache.getCompensation (Runtime class dictionary)
- web.web_client_api.shop.actions.IEventsCache - **DECLARES_METHOD** -> web.web_client_api.shop.actions.IEventsCache.getQuestsByIDs (Runtime class dictionary)
- web.web_client_api.shop.actions.IEventsCache - **DECLARES_METHOD** -> web.web_client_api.shop.actions.IEventsCache.getLobbyHeaderTabCounter (Runtime class dictionary)
- web.web_client_api.shop.actions.IEventsCache - **DECLARES_METHOD** -> web.web_client_api.shop.actions.IEventsCache.isBalancedSquadEnabled (Runtime class dictionary)
- web.web_client_api.shop.actions.IEventsCache - **DECLARES_METHOD** -> web.web_client_api.shop.actions.IEventsCache.getBattleQuests (Runtime class dictionary)
- web.web_client_api.shop.actions.IEventsCache - **DECLARES_METHOD** -> web.web_client_api.shop.actions.IEventsCache.getQuestsByTokenRequirement (Runtime class dictionary)
- web.web_client_api.shop.actions.IEventsCache - **DECLARES_PROPERTY** -> web.web_client_api.shop.actions.IEventsCache.isStarted (Runtime property descriptor)
- web.web_client_api.shop.actions.IEventsCache - **DECLARES_METHOD** -> web.web_client_api.shop.actions.IEventsCache.getCurrentEvents (Runtime class dictionary)
- web.web_client_api.shop.actions.IEventsCache - **DECLARES_METHOD** -> web.web_client_api.shop.actions.IEventsCache.start (Runtime class dictionary)
- web.web_client_api.shop.actions.IEventsCache - **DECLARES_METHOD** -> web.web_client_api.shop.actions.IEventsCache.isSquadXpFactorsEnabled (Runtime class dictionary)
- web.web_client_api.shop.actions.IEventsCache - **DECLARES_METHOD** -> web.web_client_api.shop.actions.IEventsCache.getQuests (Runtime class dictionary)
- web.web_client_api.shop.actions.IEventsCache - **DECLARES_METHOD** -> web.web_client_api.shop.actions.IEventsCache.getPremiumQuests (Runtime class dictionary)
- web.web_client_api.shop.actions.IEventsCache - **DECLARES_METHOD** -> web.web_client_api.shop.actions.IEventsCache.getMotiveQuests (Runtime class dictionary)
- web.web_client_api.shop.actions.IEventsCache - **DECLARES_METHOD** -> web.web_client_api.shop.actions.IEventsCache.getDailyQuests (Runtime class dictionary)
- web.web_client_api.shop.actions.IEventsCache - **DECLARES_PROPERTY** -> web.web_client_api.shop.actions.IEventsCache.waitForSync (Runtime property descriptor)
- web.web_client_api.shop.actions.IEventsCache - **DECLARES_METHOD** -> web.web_client_api.shop.actions.IEventsCache.stop (Runtime class dictionary)
- web.web_client_api.shop.actions.IEventsCache - **DECLARES_METHOD** -> web.web_client_api.shop.actions.IEventsCache.getLockedPersonalMissions (Runtime class dictionary)
- web.web_client_api.shop.actions.IEventsCache - **DECLARES_METHOD** -> web.web_client_api.shop.actions.IEventsCache.getUngroupedBasicQuestByID (Runtime class dictionary)
- web.web_client_api.shop.actions.IEventsCache - **DECLARES_METHOD** -> web.web_client_api.shop.actions.IEventsCache.getActionEntities (Runtime class dictionary)
- web.web_client_api.shop.actions.IEventsCache - **DECLARES_METHOD** -> web.web_client_api.shop.actions.IEventsCache.getRankedQuests (Runtime class dictionary)
- web.web_client_api.shop.actions.IEventsCache - **DECLARES_METHOD** -> web.web_client_api.shop.actions.IEventsCache.init (Runtime class dictionary)
- web.web_client_api.shop.actions.IEventsCache - **DECLARES_METHOD** -> web.web_client_api.shop.actions.IEventsCache.getAllEvents (Runtime class dictionary)
- web.web_client_api.shop.actions.IEventsCache - **DECLARES_METHOD** -> web.web_client_api.shop.actions.IEventsCache.getWeeklyQuests (Runtime class dictionary)
- web.web_client_api.shop.actions.IEventsCache - **DECLARES_METHOD** -> web.web_client_api.shop.actions.IEventsCache.clear (Runtime class dictionary)
- web.web_client_api.shop.actions.IEventsCache - **DECLARES_METHOD** -> web.web_client_api.shop.actions.IEventsCache.getHiddenQuests (Runtime class dictionary)
- web.web_client_api.shop.actions.IEventsCache - **DECLARES_METHOD** -> web.web_client_api.shop.actions.IEventsCache.getQuestByID (Runtime class dictionary)
- web.web_client_api.shop.actions.IEventsCache - **DECLARES_METHOD** -> web.web_client_api.shop.actions.IEventsCache.getAffectedAction (Runtime class dictionary)
- web.web_client_api.shop.actions.IEventsCache - **DECLARES_METHOD** -> web.web_client_api.shop.actions.IEventsCache.getSquadBonusLevelDistance (Runtime class dictionary)
- web.web_client_api.shop.actions.IEventsCache - **DECLARES_METHOD** -> web.web_client_api.shop.actions.IEventsCache.getProgressiveReward (Runtime class dictionary)
- web.web_client_api.shop.actions.IEventsCache - **DECLARES_METHOD** -> web.web_client_api.shop.actions.IEventsCache.getRentAction (Runtime class dictionary)
- web.web_client_api.shop.actions.IEventsCache - **DECLARES_METHOD** -> web.web_client_api.shop.actions.IEventsCache.getEvents (Runtime class dictionary)
- web.web_client_api.shop.actions.IEventsCache - **DECLARES_METHOD** -> web.web_client_api.shop.actions.IEventsCache.getEconomicsAction (Runtime class dictionary)
- web.web_client_api.shop.actions.IEventsCache - **DECLARES_METHOD** -> web.web_client_api.shop.actions.IEventsCache.getLockedQuestTypes (Runtime class dictionary)
- web.web_client_api.shop.actions.IEventsCache - **DECLARES_METHOD** -> web.web_client_api.shop.actions.IEventsCache.hasQuestDelayedRewards (Runtime class dictionary)
- web.web_client_api.shop.actions.IEventsCache - **DECLARES_METHOD** -> web.web_client_api.shop.actions.IEventsCache.getActions (Runtime class dictionary)
- web.web_client_api.shop.actions.IEventsCache - **DECLARES_METHOD** -> web.web_client_api.shop.actions.IEventsCache.getSquadZeroBonuses (Runtime class dictionary)
- web.web_client_api.shop.actions.IEventsCache - **DECLARES_METHOD** -> web.web_client_api.shop.actions.IEventsCache.getBalancedSquadBounds (Runtime class dictionary)
- web.web_client_api.shop.actions.IEventsCache - **DECLARES_METHOD** -> web.web_client_api.shop.actions.IEventsCache.update (Runtime class dictionary)
- web.web_client_api.shop.actions.IEventsCache - **DECLARES_METHOD** -> web.web_client_api.shop.actions.IEventsCache.getAdvisableQuests (Runtime class dictionary)
- web.web_client_api.shop.actions.IEventsCache - **DECLARES_METHOD** -> web.web_client_api.shop.actions.IEventsCache.getPersonalMissions (Runtime class dictionary)
- web.web_client_api.shop.actions.IEventsCache - **DECLARES_METHOD** -> web.web_client_api.shop.actions.IEventsCache.getQuestsByTokenBonus (Runtime class dictionary)
- web.web_client_api.shop.actions.IEventsCache - **DECLARES_METHOD** -> web.web_client_api.shop.actions.IEventsCache.getItemAction (Runtime class dictionary)
- web.web_client_api.shop.actions.IEventsCache - **DECLARES_METHOD** -> web.web_client_api.shop.actions.IEventsCache.getBoosterAction (Runtime class dictionary)
- web.web_client_api.shop.actions.IEventsCache - **DECLARES_METHOD** -> web.web_client_api.shop.actions.IEventsCache.getDailyEpicQuest (Runtime class dictionary)
- web.web_client_api.shop.actions.IEventsCache - **DECLARES_METHOD** -> web.web_client_api.shop.actions.IEventsCache.getSquadPenaltyLevelDistance (Runtime class dictionary)
- web.web_client_api.shop.actions.IEventsCache - **DECLARES_METHOD** -> web.web_client_api.shop.actions.IEventsCache.getQuestsDossierBonuses (Runtime class dictionary)
- web.web_client_api.shop.actions.IEventsCache - **DECLARES_METHOD** -> web.web_client_api.shop.actions.IEventsCache.getFutureEvents (Runtime class dictionary)