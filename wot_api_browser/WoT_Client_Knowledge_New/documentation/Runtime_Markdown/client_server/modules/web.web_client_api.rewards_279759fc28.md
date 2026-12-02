# web.web_client_api.rewards

- **Source:** REPL
- **Source Status:** CONFIRMED
- **Topic:** Client-Server Communication
- **Identifier:** REPL://module/web.web_client_api.rewards
- **Objects:** 86
- **Updated:** 2026-12-02 11:23:44

## Objects

### web.web_client_api.rewards

- Type: module
- Evidence Levels: CONFIRMED

**Representation:**

scripts/client/web/web_client_api/rewards/__init__.pyc

**Attributes and Metadata (JSON):**

{
  "attribute_count": 28, 
  "attribute_names": [
    "ACCOUNT_DOSSIER_BLOCKS", 
    "DB_ID_TO_RECORD", 
    "Field", 
    "HIDDEN_BONUSES", 
    "IEventsCache", 
    "IItemsCache", 
    "RewardsWebApi", 
    "W2CSchema", 
    "WebCommandException", 
    "_RequestAchievementsSchema", 
    "_RequestMedalsSchema", 
    "_RequestQuestBonusSchema", 
    "_achievementBlockValidator", 
    "absolute_import", 
    "basestring", 
    "dependency", 
    "getAchievementFactory", 
    "itertools", 
    "viewitems", 
    "w2c", 
    "w2capi"
  ]
}

**Additional Topics:** Equipment and Consumables, Progression and Economy

### web.web_client_api.rewards.Field

- Type: class
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "attribute_count": 12, 
  "attribute_names": [
    "default", 
    "deprecated", 
    "hasType", 
    "hasValidator", 
    "required", 
    "type", 
    "validator"
  ], 
  "bases": [
    "__builtin__.object"
  ]
}

**Additional Topics:** Equipment and Consumables, Progression and Economy

### web.web_client_api.rewards.Field.hasType

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "web.web_client_api.rewards.Field"
}

**Additional Topics:** Equipment and Consumables, Progression and Economy

### web.web_client_api.rewards.Field.hasValidator

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "web.web_client_api.rewards.Field"
}

**Additional Topics:** Equipment and Consumables, Progression and Economy

### web.web_client_api.rewards.IEventsCache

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

**Additional Topics:** Equipment and Consumables, Events and Handlers, Progression and Economy

### web.web_client_api.rewards.IEventsCache.clear

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "web.web_client_api.rewards.IEventsCache"
}

**Additional Topics:** Equipment and Consumables, Events and Handlers, Progression and Economy

### web.web_client_api.rewards.IEventsCache.dailyQuests

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "web.web_client_api.rewards.IEventsCache"
}

**Additional Topics:** Equipment and Consumables, Events and Handlers, Missions and Objectives, Progression and Economy

### web.web_client_api.rewards.IEventsCache.fini

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "web.web_client_api.rewards.IEventsCache"
}

**Additional Topics:** Equipment and Consumables, Events and Handlers, Progression and Economy

### web.web_client_api.rewards.IEventsCache.getActionEntities

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "web.web_client_api.rewards.IEventsCache"
}

**Additional Topics:** Equipment and Consumables, Events and Handlers, Progression and Economy

### web.web_client_api.rewards.IEventsCache.getActions

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "web.web_client_api.rewards.IEventsCache"
}

**Additional Topics:** Equipment and Consumables, Events and Handlers, Progression and Economy

### web.web_client_api.rewards.IEventsCache.getActiveQuests

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "web.web_client_api.rewards.IEventsCache"
}

**Additional Topics:** Equipment and Consumables, Events and Handlers, Missions and Objectives, Progression and Economy

### web.web_client_api.rewards.IEventsCache.getAdvisableQuests

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "web.web_client_api.rewards.IEventsCache"
}

**Additional Topics:** Equipment and Consumables, Events and Handlers, Missions and Objectives, Progression and Economy

### web.web_client_api.rewards.IEventsCache.getAffectedAction

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, item)

**Attributes and Metadata (JSON):**

{
  "owner_class": "web.web_client_api.rewards.IEventsCache"
}

**Additional Topics:** Equipment and Consumables, Events and Handlers, Progression and Economy

### web.web_client_api.rewards.IEventsCache.getAllEvents

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "web.web_client_api.rewards.IEventsCache"
}

**Additional Topics:** Equipment and Consumables, Events and Handlers, Progression and Economy

### web.web_client_api.rewards.IEventsCache.getAllQuests

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "web.web_client_api.rewards.IEventsCache"
}

**Additional Topics:** Equipment and Consumables, Events and Handlers, Missions and Objectives, Progression and Economy

### web.web_client_api.rewards.IEventsCache.getAnnouncedActions

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "web.web_client_api.rewards.IEventsCache"
}

**Additional Topics:** Equipment and Consumables, Events and Handlers, Progression and Economy

### web.web_client_api.rewards.IEventsCache.getBalancedSquadBounds

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "web.web_client_api.rewards.IEventsCache"
}

**Additional Topics:** Equipment and Consumables, Events and Handlers, Progression and Economy

### web.web_client_api.rewards.IEventsCache.getBattleQuests

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "web.web_client_api.rewards.IEventsCache"
}

**Additional Topics:** Battle Logic, Equipment and Consumables, Events and Handlers, Missions and Objectives

### web.web_client_api.rewards.IEventsCache.getBoosterAction

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "web.web_client_api.rewards.IEventsCache"
}

**Additional Topics:** Equipment and Consumables, Events and Handlers, Progression and Economy

### web.web_client_api.rewards.IEventsCache.getCompensation

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, tokenID)

**Attributes and Metadata (JSON):**

{
  "owner_class": "web.web_client_api.rewards.IEventsCache"
}

**Additional Topics:** Equipment and Consumables, Events and Handlers, Progression and Economy

### web.web_client_api.rewards.IEventsCache.getCurrentEvents

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "web.web_client_api.rewards.IEventsCache"
}

**Additional Topics:** Equipment and Consumables, Events and Handlers, Progression and Economy

### web.web_client_api.rewards.IEventsCache.getDailyEpicQuest

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "web.web_client_api.rewards.IEventsCache"
}

**Additional Topics:** Equipment and Consumables, Events and Handlers, Missions and Objectives, Progression and Economy

### web.web_client_api.rewards.IEventsCache.getDailyQuests

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "web.web_client_api.rewards.IEventsCache"
}

**Additional Topics:** Equipment and Consumables, Events and Handlers, Missions and Objectives, Progression and Economy

### web.web_client_api.rewards.IEventsCache.getEconomicsAction

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, name)

**Attributes and Metadata (JSON):**

{
  "owner_class": "web.web_client_api.rewards.IEventsCache"
}

**Additional Topics:** Equipment and Consumables, Events and Handlers, Progression and Economy

### web.web_client_api.rewards.IEventsCache.getEvents

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "web.web_client_api.rewards.IEventsCache"
}

**Additional Topics:** Equipment and Consumables, Events and Handlers, Progression and Economy

### web.web_client_api.rewards.IEventsCache.getFutureEvents

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "web.web_client_api.rewards.IEventsCache"
}

**Additional Topics:** Equipment and Consumables, Events and Handlers, Progression and Economy

### web.web_client_api.rewards.IEventsCache.getGroups

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "web.web_client_api.rewards.IEventsCache"
}

**Additional Topics:** Equipment and Consumables, Events and Handlers, Progression and Economy

### web.web_client_api.rewards.IEventsCache.getHiddenQuests

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "web.web_client_api.rewards.IEventsCache"
}

**Additional Topics:** Equipment and Consumables, Events and Handlers, Missions and Objectives, Progression and Economy

### web.web_client_api.rewards.IEventsCache.getItemAction

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "web.web_client_api.rewards.IEventsCache"
}

**Additional Topics:** Equipment and Consumables, Events and Handlers, Progression and Economy

### web.web_client_api.rewards.IEventsCache.getLobbyHeaderTabCounter

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "web.web_client_api.rewards.IEventsCache"
}

**Additional Topics:** Statistics and Analytics, Equipment and Consumables, Events and Handlers, Progression and Economy

### web.web_client_api.rewards.IEventsCache.getLockedPersonalMissions

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "web.web_client_api.rewards.IEventsCache"
}

**Additional Topics:** Missions and Objectives, Equipment and Consumables, Events and Handlers, Progression and Economy

### web.web_client_api.rewards.IEventsCache.getLockedQuestTypes

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, branch)

**Attributes and Metadata (JSON):**

{
  "owner_class": "web.web_client_api.rewards.IEventsCache"
}

**Additional Topics:** Equipment and Consumables, Events and Handlers, Missions and Objectives, Progression and Economy

### web.web_client_api.rewards.IEventsCache.getMotiveQuests

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "web.web_client_api.rewards.IEventsCache"
}

**Additional Topics:** Equipment and Consumables, Events and Handlers, Missions and Objectives, Progression and Economy

### web.web_client_api.rewards.IEventsCache.getPersonalMissions

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "web.web_client_api.rewards.IEventsCache"
}

**Additional Topics:** Missions and Objectives, Equipment and Consumables, Events and Handlers, Progression and Economy

### web.web_client_api.rewards.IEventsCache.getPremiumQuests

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "web.web_client_api.rewards.IEventsCache"
}

**Additional Topics:** Equipment and Consumables, Events and Handlers, Missions and Objectives, Progression and Economy

### web.web_client_api.rewards.IEventsCache.getProgressiveReward

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "web.web_client_api.rewards.IEventsCache"
}

**Additional Topics:** Equipment and Consumables, Events and Handlers, Progression and Economy

### web.web_client_api.rewards.IEventsCache.getQuestByID

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, qID)

**Attributes and Metadata (JSON):**

{
  "owner_class": "web.web_client_api.rewards.IEventsCache"
}

**Additional Topics:** Equipment and Consumables, Events and Handlers, Missions and Objectives, Progression and Economy

### web.web_client_api.rewards.IEventsCache.getQuests

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "web.web_client_api.rewards.IEventsCache"
}

**Additional Topics:** Equipment and Consumables, Events and Handlers, Missions and Objectives, Progression and Economy

### web.web_client_api.rewards.IEventsCache.getQuestsByIDs

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, qIDs)

**Attributes and Metadata (JSON):**

{
  "owner_class": "web.web_client_api.rewards.IEventsCache"
}

**Additional Topics:** Equipment and Consumables, Events and Handlers, Missions and Objectives, Progression and Economy

### web.web_client_api.rewards.IEventsCache.getQuestsByTokenBonus

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, token)

**Attributes and Metadata (JSON):**

{
  "owner_class": "web.web_client_api.rewards.IEventsCache"
}

**Additional Topics:** Equipment and Consumables, Events and Handlers, Missions and Objectives, Progression and Economy

### web.web_client_api.rewards.IEventsCache.getQuestsByTokenRequirement

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, token)

**Attributes and Metadata (JSON):**

{
  "owner_class": "web.web_client_api.rewards.IEventsCache"
}

**Additional Topics:** Equipment and Consumables, Events and Handlers, Missions and Objectives, Progression and Economy

### web.web_client_api.rewards.IEventsCache.getQuestsDossierBonuses

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "web.web_client_api.rewards.IEventsCache"
}

**Additional Topics:** Equipment and Consumables, Events and Handlers, Missions and Objectives, Progression and Economy

### web.web_client_api.rewards.IEventsCache.getRankedQuests

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "web.web_client_api.rewards.IEventsCache"
}

**Additional Topics:** Battle Modes and Scenarios, Equipment and Consumables, Events and Handlers, Missions and Objectives

### web.web_client_api.rewards.IEventsCache.getRentAction

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, item, rentPackage)

**Attributes and Metadata (JSON):**

{
  "owner_class": "web.web_client_api.rewards.IEventsCache"
}

**Additional Topics:** Equipment and Consumables, Events and Handlers, Progression and Economy

### web.web_client_api.rewards.IEventsCache.getSquadBonusLevelDistance

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "web.web_client_api.rewards.IEventsCache"
}

**Additional Topics:** Equipment and Consumables, Events and Handlers, Progression and Economy

### web.web_client_api.rewards.IEventsCache.getSquadPenaltyLevelDistance

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "web.web_client_api.rewards.IEventsCache"
}

**Additional Topics:** Equipment and Consumables, Events and Handlers, Progression and Economy

### web.web_client_api.rewards.IEventsCache.getSquadXPFactor

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "web.web_client_api.rewards.IEventsCache"
}

**Additional Topics:** Equipment and Consumables, Events and Handlers, Progression and Economy

### web.web_client_api.rewards.IEventsCache.getSquadZeroBonuses

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "web.web_client_api.rewards.IEventsCache"
}

**Additional Topics:** Equipment and Consumables, Events and Handlers, Progression and Economy

### web.web_client_api.rewards.IEventsCache.getUngroupedBasicQuestByID

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, qID)

**Attributes and Metadata (JSON):**

{
  "owner_class": "web.web_client_api.rewards.IEventsCache"
}

**Additional Topics:** Equipment and Consumables, Events and Handlers, Missions and Objectives, Progression and Economy

### web.web_client_api.rewards.IEventsCache.getWeeklyQuests

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "web.web_client_api.rewards.IEventsCache"
}

**Additional Topics:** Equipment and Consumables, Events and Handlers, Missions and Objectives, Progression and Economy

### web.web_client_api.rewards.IEventsCache.hasQuestDelayedRewards

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, questID)

**Attributes and Metadata (JSON):**

{
  "owner_class": "web.web_client_api.rewards.IEventsCache"
}

**Additional Topics:** Equipment and Consumables, Events and Handlers, Missions and Objectives, Progression and Economy

### web.web_client_api.rewards.IEventsCache.init

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "web.web_client_api.rewards.IEventsCache"
}

**Additional Topics:** Equipment and Consumables, Events and Handlers, Progression and Economy

### web.web_client_api.rewards.IEventsCache.isBalancedSquadEnabled

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "web.web_client_api.rewards.IEventsCache"
}

**Additional Topics:** Equipment and Consumables, Events and Handlers, Progression and Economy

### web.web_client_api.rewards.IEventsCache.isSquadXpFactorsEnabled

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "web.web_client_api.rewards.IEventsCache"
}

**Additional Topics:** Equipment and Consumables, Events and Handlers, Progression and Economy

### web.web_client_api.rewards.IEventsCache.isStarted

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "web.web_client_api.rewards.IEventsCache"
}

**Additional Topics:** Equipment and Consumables, Events and Handlers, Progression and Economy

### web.web_client_api.rewards.IEventsCache.prefetcher

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "web.web_client_api.rewards.IEventsCache"
}

**Additional Topics:** Equipment and Consumables, Events and Handlers, Progression and Economy

### web.web_client_api.rewards.IEventsCache.questsProgress

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "web.web_client_api.rewards.IEventsCache"
}

**Additional Topics:** Equipment and Consumables, Events and Handlers, Missions and Objectives, Progression and Economy

### web.web_client_api.rewards.IEventsCache.start

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "web.web_client_api.rewards.IEventsCache"
}

**Additional Topics:** Equipment and Consumables, Events and Handlers, Progression and Economy

### web.web_client_api.rewards.IEventsCache.stop

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "web.web_client_api.rewards.IEventsCache"
}

**Additional Topics:** Equipment and Consumables, Events and Handlers, Progression and Economy

### web.web_client_api.rewards.IEventsCache.update

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "web.web_client_api.rewards.IEventsCache"
}

**Additional Topics:** Equipment and Consumables, Events and Handlers, Progression and Economy

### web.web_client_api.rewards.IEventsCache.waitForSync

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "web.web_client_api.rewards.IEventsCache"
}

**Additional Topics:** Equipment and Consumables, Events and Handlers, Progression and Economy

### web.web_client_api.rewards.IItemsCache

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

**Additional Topics:** Equipment and Consumables, Progression and Economy

### web.web_client_api.rewards.IItemsCache.compatVehiclesCache

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "web.web_client_api.rewards.IItemsCache"
}

**Additional Topics:** Equipment and Consumables, Progression and Economy, Vehicles

### web.web_client_api.rewards.IItemsCache.fini

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "web.web_client_api.rewards.IItemsCache"
}

**Additional Topics:** Equipment and Consumables, Progression and Economy

### web.web_client_api.rewards.IItemsCache.init

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "web.web_client_api.rewards.IItemsCache"
}

**Additional Topics:** Equipment and Consumables, Progression and Economy

### web.web_client_api.rewards.IItemsCache.items

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "web.web_client_api.rewards.IItemsCache"
}

**Additional Topics:** Equipment and Consumables, Progression and Economy

### web.web_client_api.rewards.IItemsCache.onDisconnected

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "web.web_client_api.rewards.IItemsCache"
}

**Additional Topics:** Equipment and Consumables, Progression and Economy

### web.web_client_api.rewards.IItemsCache.update

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "web.web_client_api.rewards.IItemsCache"
}

**Additional Topics:** Equipment and Consumables, Progression and Economy

### web.web_client_api.rewards.IItemsCache.waitForSync

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "web.web_client_api.rewards.IItemsCache"
}

**Additional Topics:** Equipment and Consumables, Progression and Economy

### web.web_client_api.rewards.RewardsWebApi

- Type: class
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "attribute_count": 12, 
  "attribute_names": [
    "_RewardsWebApi__getBonusesInfoByQuestsBaseToken", 
    "_W2CSchemaMeta__methods", 
    "_W2CSchemaMeta__schema", 
    "eventsCache", 
    "getAchievements", 
    "getHandlers", 
    "itemsCache", 
    "requestQuestBonusesInfo", 
    "requestRewardInfo", 
    "w2c_name"
  ], 
  "bases": [
    "web.web_client_api.W2CSchema"
  ]
}

**Additional Topics:** Equipment and Consumables, Progression and Economy

### web.web_client_api.rewards.RewardsWebApi._RewardsWebApi__getBonusesInfoByQuestsBaseToken

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, questIdBase)

**Attributes and Metadata (JSON):**

{
  "owner_class": "web.web_client_api.rewards.RewardsWebApi"
}

**Additional Topics:** Equipment and Consumables, Missions and Objectives, Progression and Economy

### web.web_client_api.rewards.RewardsWebApi.getAchievements

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (*args, **kwargs)

**Attributes and Metadata (JSON):**

{
  "owner_class": "web.web_client_api.rewards.RewardsWebApi"
}

**Additional Topics:** Progression and Economy, Equipment and Consumables

### web.web_client_api.rewards.RewardsWebApi.getHandlers

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (api)

**Attributes and Metadata (JSON):**

{
  "owner_class": "web.web_client_api.rewards.RewardsWebApi"
}

**Additional Topics:** Equipment and Consumables, Events and Handlers, Progression and Economy

### web.web_client_api.rewards.RewardsWebApi.requestQuestBonusesInfo

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (*args, **kwargs)

**Attributes and Metadata (JSON):**

{
  "owner_class": "web.web_client_api.rewards.RewardsWebApi"
}

**Additional Topics:** Equipment and Consumables, Missions and Objectives, Progression and Economy

### web.web_client_api.rewards.RewardsWebApi.requestRewardInfo

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (*args, **kwargs)

**Attributes and Metadata (JSON):**

{
  "owner_class": "web.web_client_api.rewards.RewardsWebApi"
}

**Additional Topics:** Equipment and Consumables, Missions and Objectives, Progression and Economy

### web.web_client_api.rewards.W2CSchema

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

**Additional Topics:** Equipment and Consumables, Progression and Economy

### web.web_client_api.rewards.WebCommandException

- Type: class
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "attribute_count": 2, 
  "attribute_names": [], 
  "bases": [
    "soft_exception.SoftException"
  ]
}

**Additional Topics:** Equipment and Consumables, Logging and Diagnostics, Progression and Economy

### web.web_client_api.rewards._RequestAchievementsSchema

- Type: class
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "attribute_count": 6, 
  "attribute_names": [
    "_W2CSchemaMeta__methods", 
    "_W2CSchemaMeta__schema", 
    "achievement_block", 
    "medal_ids"
  ], 
  "bases": [
    "web.web_client_api.W2CSchema"
  ]
}

**Additional Topics:** Progression and Economy, Equipment and Consumables, Missions and Objectives

### web.web_client_api.rewards._RequestMedalsSchema

- Type: class
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "attribute_count": 5, 
  "attribute_names": [
    "_W2CSchemaMeta__methods", 
    "_W2CSchemaMeta__schema", 
    "medal_ids"
  ], 
  "bases": [
    "web.web_client_api.W2CSchema"
  ]
}

**Additional Topics:** Equipment and Consumables, Missions and Objectives, Progression and Economy

### web.web_client_api.rewards._RequestQuestBonusSchema

- Type: class
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "attribute_count": 5, 
  "attribute_names": [
    "_W2CSchemaMeta__methods", 
    "_W2CSchemaMeta__schema", 
    "quest_id_base"
  ], 
  "bases": [
    "web.web_client_api.W2CSchema"
  ]
}

**Additional Topics:** Equipment and Consumables, Missions and Objectives, Progression and Economy

### web.web_client_api.rewards._achievementBlockValidator

- Type: function
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "callable": true
}

**Additional Topics:** Progression and Economy, Equipment and Consumables

### web.web_client_api.rewards.basestring

- Type: class
- Evidence Levels: CONFIRMED

**Documentation:**

Type basestring cannot be instantiated; it is the base for str and unicode.

**Attributes and Metadata (JSON):**

{
  "attribute_count": 2, 
  "attribute_names": [], 
  "bases": [
    "__builtin__.object"
  ]
}

**Additional Topics:** Equipment and Consumables, Localization and Text, Progression and Economy

### web.web_client_api.rewards.getAchievementFactory

- Type: function
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "callable": true
}

**Additional Topics:** Progression and Economy, Equipment and Consumables

### web.web_client_api.rewards.viewitems

- Type: function
- Evidence Levels: CONFIRMED
- Signature: (obj, **kwargs)

**Attributes and Metadata (JSON):**

{
  "callable": true
}

**Additional Topics:** Equipment and Consumables, User Interface, Progression and Economy

### web.web_client_api.rewards.w2c

- Type: function
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "callable": true
}

**Additional Topics:** Equipment and Consumables, Progression and Economy

### web.web_client_api.rewards.w2capi

- Type: function
- Evidence Levels: CONFIRMED
- Signature: (name=, key=, finiHandlerName=)

**Attributes and Metadata (JSON):**

{
  "callable": true
}

**Additional Topics:** Equipment and Consumables, Progression and Economy

## Relationships

- web.web_client_api.rewards._RequestAchievementsSchema - **INHERITS** -> web.web_client_api.W2CSchema (Runtime class __bases__)
- web.web_client_api.rewards.WebCommandException - **INHERITS** -> soft_exception.SoftException (Runtime class __bases__)
- web.web_client_api.rewards.RewardsWebApi - **INHERITS** -> web.web_client_api.W2CSchema (Runtime class __bases__)
- web.web_client_api.rewards.RewardsWebApi - **DECLARES_METHOD** -> web.web_client_api.rewards.RewardsWebApi.requestRewardInfo (Runtime class dictionary)
- web.web_client_api.rewards.RewardsWebApi - **DECLARES_METHOD** -> web.web_client_api.rewards.RewardsWebApi.getHandlers (Runtime class dictionary)
- web.web_client_api.rewards.RewardsWebApi - **DECLARES_METHOD** -> web.web_client_api.rewards.RewardsWebApi.getAchievements (Runtime class dictionary)
- web.web_client_api.rewards.RewardsWebApi - **DECLARES_METHOD** -> web.web_client_api.rewards.RewardsWebApi._RewardsWebApi__getBonusesInfoByQuestsBaseToken (Runtime class dictionary)
- web.web_client_api.rewards.RewardsWebApi - **DECLARES_METHOD** -> web.web_client_api.rewards.RewardsWebApi.requestQuestBonusesInfo (Runtime class dictionary)
- web.web_client_api.rewards._RequestMedalsSchema - **INHERITS** -> web.web_client_api.W2CSchema (Runtime class __bases__)
- web.web_client_api.rewards.Field - **INHERITS** -> __builtin__.object (Runtime class __bases__)
- web.web_client_api.rewards.Field - **DECLARES_METHOD** -> web.web_client_api.rewards.Field.hasType (Runtime class dictionary)
- web.web_client_api.rewards.Field - **DECLARES_METHOD** -> web.web_client_api.rewards.Field.hasValidator (Runtime class dictionary)
- web.web_client_api.rewards.IItemsCache - **INHERITS** -> skeletons.gui.shared.utils.requesters.IRequester (Runtime class __bases__)
- web.web_client_api.rewards.IItemsCache - **DECLARES_PROPERTY** -> web.web_client_api.rewards.IItemsCache.waitForSync (Runtime property descriptor)
- web.web_client_api.rewards.IItemsCache - **DECLARES_PROPERTY** -> web.web_client_api.rewards.IItemsCache.items (Runtime property descriptor)
- web.web_client_api.rewards.IItemsCache - **DECLARES_PROPERTY** -> web.web_client_api.rewards.IItemsCache.compatVehiclesCache (Runtime property descriptor)
- web.web_client_api.rewards.IItemsCache - **DECLARES_METHOD** -> web.web_client_api.rewards.IItemsCache.update (Runtime class dictionary)
- web.web_client_api.rewards.IItemsCache - **DECLARES_METHOD** -> web.web_client_api.rewards.IItemsCache.fini (Runtime class dictionary)
- web.web_client_api.rewards.IItemsCache - **DECLARES_METHOD** -> web.web_client_api.rewards.IItemsCache.init (Runtime class dictionary)
- web.web_client_api.rewards.IItemsCache - **DECLARES_METHOD** -> web.web_client_api.rewards.IItemsCache.onDisconnected (Runtime class dictionary)
- web.web_client_api.rewards.W2CSchema - **INHERITS** -> web.web_client_api.Schema (Runtime class __bases__)
- web.web_client_api.rewards.basestring - **INHERITS** -> __builtin__.object (Runtime class __bases__)
- web.web_client_api.rewards.IEventsCache - **INHERITS** -> __builtin__.object (Runtime class __bases__)
- web.web_client_api.rewards.IEventsCache - **DECLARES_PROPERTY** -> web.web_client_api.rewards.IEventsCache.dailyQuests (Runtime property descriptor)
- web.web_client_api.rewards.IEventsCache - **DECLARES_METHOD** -> web.web_client_api.rewards.IEventsCache.getSquadXPFactor (Runtime class dictionary)
- web.web_client_api.rewards.IEventsCache - **DECLARES_METHOD** -> web.web_client_api.rewards.IEventsCache.getGroups (Runtime class dictionary)
- web.web_client_api.rewards.IEventsCache - **DECLARES_PROPERTY** -> web.web_client_api.rewards.IEventsCache.prefetcher (Runtime property descriptor)
- web.web_client_api.rewards.IEventsCache - **DECLARES_METHOD** -> web.web_client_api.rewards.IEventsCache.fini (Runtime class dictionary)
- web.web_client_api.rewards.IEventsCache - **DECLARES_METHOD** -> web.web_client_api.rewards.IEventsCache.getAnnouncedActions (Runtime class dictionary)
- web.web_client_api.rewards.IEventsCache - **DECLARES_METHOD** -> web.web_client_api.rewards.IEventsCache.getActiveQuests (Runtime class dictionary)
- web.web_client_api.rewards.IEventsCache - **DECLARES_METHOD** -> web.web_client_api.rewards.IEventsCache.getAllQuests (Runtime class dictionary)
- web.web_client_api.rewards.IEventsCache - **DECLARES_PROPERTY** -> web.web_client_api.rewards.IEventsCache.questsProgress (Runtime property descriptor)
- web.web_client_api.rewards.IEventsCache - **DECLARES_METHOD** -> web.web_client_api.rewards.IEventsCache.getCompensation (Runtime class dictionary)
- web.web_client_api.rewards.IEventsCache - **DECLARES_METHOD** -> web.web_client_api.rewards.IEventsCache.getQuestsByIDs (Runtime class dictionary)
- web.web_client_api.rewards.IEventsCache - **DECLARES_METHOD** -> web.web_client_api.rewards.IEventsCache.getLobbyHeaderTabCounter (Runtime class dictionary)
- web.web_client_api.rewards.IEventsCache - **DECLARES_METHOD** -> web.web_client_api.rewards.IEventsCache.isBalancedSquadEnabled (Runtime class dictionary)
- web.web_client_api.rewards.IEventsCache - **DECLARES_METHOD** -> web.web_client_api.rewards.IEventsCache.getBattleQuests (Runtime class dictionary)
- web.web_client_api.rewards.IEventsCache - **DECLARES_METHOD** -> web.web_client_api.rewards.IEventsCache.getQuestsByTokenRequirement (Runtime class dictionary)
- web.web_client_api.rewards.IEventsCache - **DECLARES_PROPERTY** -> web.web_client_api.rewards.IEventsCache.isStarted (Runtime property descriptor)
- web.web_client_api.rewards.IEventsCache - **DECLARES_METHOD** -> web.web_client_api.rewards.IEventsCache.getCurrentEvents (Runtime class dictionary)
- web.web_client_api.rewards.IEventsCache - **DECLARES_METHOD** -> web.web_client_api.rewards.IEventsCache.start (Runtime class dictionary)
- web.web_client_api.rewards.IEventsCache - **DECLARES_METHOD** -> web.web_client_api.rewards.IEventsCache.isSquadXpFactorsEnabled (Runtime class dictionary)
- web.web_client_api.rewards.IEventsCache - **DECLARES_METHOD** -> web.web_client_api.rewards.IEventsCache.getQuests (Runtime class dictionary)
- web.web_client_api.rewards.IEventsCache - **DECLARES_METHOD** -> web.web_client_api.rewards.IEventsCache.getPremiumQuests (Runtime class dictionary)
- web.web_client_api.rewards.IEventsCache - **DECLARES_METHOD** -> web.web_client_api.rewards.IEventsCache.getMotiveQuests (Runtime class dictionary)
- web.web_client_api.rewards.IEventsCache - **DECLARES_METHOD** -> web.web_client_api.rewards.IEventsCache.getDailyQuests (Runtime class dictionary)
- web.web_client_api.rewards.IEventsCache - **DECLARES_PROPERTY** -> web.web_client_api.rewards.IEventsCache.waitForSync (Runtime property descriptor)
- web.web_client_api.rewards.IEventsCache - **DECLARES_METHOD** -> web.web_client_api.rewards.IEventsCache.stop (Runtime class dictionary)
- web.web_client_api.rewards.IEventsCache - **DECLARES_METHOD** -> web.web_client_api.rewards.IEventsCache.getLockedPersonalMissions (Runtime class dictionary)
- web.web_client_api.rewards.IEventsCache - **DECLARES_METHOD** -> web.web_client_api.rewards.IEventsCache.getUngroupedBasicQuestByID (Runtime class dictionary)
- web.web_client_api.rewards.IEventsCache - **DECLARES_METHOD** -> web.web_client_api.rewards.IEventsCache.getActionEntities (Runtime class dictionary)
- web.web_client_api.rewards.IEventsCache - **DECLARES_METHOD** -> web.web_client_api.rewards.IEventsCache.getRankedQuests (Runtime class dictionary)
- web.web_client_api.rewards.IEventsCache - **DECLARES_METHOD** -> web.web_client_api.rewards.IEventsCache.init (Runtime class dictionary)
- web.web_client_api.rewards.IEventsCache - **DECLARES_METHOD** -> web.web_client_api.rewards.IEventsCache.getAllEvents (Runtime class dictionary)
- web.web_client_api.rewards.IEventsCache - **DECLARES_METHOD** -> web.web_client_api.rewards.IEventsCache.getWeeklyQuests (Runtime class dictionary)
- web.web_client_api.rewards.IEventsCache - **DECLARES_METHOD** -> web.web_client_api.rewards.IEventsCache.clear (Runtime class dictionary)
- web.web_client_api.rewards.IEventsCache - **DECLARES_METHOD** -> web.web_client_api.rewards.IEventsCache.getHiddenQuests (Runtime class dictionary)
- web.web_client_api.rewards.IEventsCache - **DECLARES_METHOD** -> web.web_client_api.rewards.IEventsCache.getQuestByID (Runtime class dictionary)
- web.web_client_api.rewards.IEventsCache - **DECLARES_METHOD** -> web.web_client_api.rewards.IEventsCache.getAffectedAction (Runtime class dictionary)
- web.web_client_api.rewards.IEventsCache - **DECLARES_METHOD** -> web.web_client_api.rewards.IEventsCache.getSquadBonusLevelDistance (Runtime class dictionary)
- web.web_client_api.rewards.IEventsCache - **DECLARES_METHOD** -> web.web_client_api.rewards.IEventsCache.getProgressiveReward (Runtime class dictionary)
- web.web_client_api.rewards.IEventsCache - **DECLARES_METHOD** -> web.web_client_api.rewards.IEventsCache.getRentAction (Runtime class dictionary)
- web.web_client_api.rewards.IEventsCache - **DECLARES_METHOD** -> web.web_client_api.rewards.IEventsCache.getEvents (Runtime class dictionary)
- web.web_client_api.rewards.IEventsCache - **DECLARES_METHOD** -> web.web_client_api.rewards.IEventsCache.getEconomicsAction (Runtime class dictionary)
- web.web_client_api.rewards.IEventsCache - **DECLARES_METHOD** -> web.web_client_api.rewards.IEventsCache.getLockedQuestTypes (Runtime class dictionary)
- web.web_client_api.rewards.IEventsCache - **DECLARES_METHOD** -> web.web_client_api.rewards.IEventsCache.hasQuestDelayedRewards (Runtime class dictionary)
- web.web_client_api.rewards.IEventsCache - **DECLARES_METHOD** -> web.web_client_api.rewards.IEventsCache.getActions (Runtime class dictionary)
- web.web_client_api.rewards.IEventsCache - **DECLARES_METHOD** -> web.web_client_api.rewards.IEventsCache.getSquadZeroBonuses (Runtime class dictionary)
- web.web_client_api.rewards.IEventsCache - **DECLARES_METHOD** -> web.web_client_api.rewards.IEventsCache.getBalancedSquadBounds (Runtime class dictionary)
- web.web_client_api.rewards.IEventsCache - **DECLARES_METHOD** -> web.web_client_api.rewards.IEventsCache.update (Runtime class dictionary)
- web.web_client_api.rewards.IEventsCache - **DECLARES_METHOD** -> web.web_client_api.rewards.IEventsCache.getAdvisableQuests (Runtime class dictionary)
- web.web_client_api.rewards.IEventsCache - **DECLARES_METHOD** -> web.web_client_api.rewards.IEventsCache.getPersonalMissions (Runtime class dictionary)
- web.web_client_api.rewards.IEventsCache - **DECLARES_METHOD** -> web.web_client_api.rewards.IEventsCache.getQuestsByTokenBonus (Runtime class dictionary)
- web.web_client_api.rewards.IEventsCache - **DECLARES_METHOD** -> web.web_client_api.rewards.IEventsCache.getItemAction (Runtime class dictionary)
- web.web_client_api.rewards.IEventsCache - **DECLARES_METHOD** -> web.web_client_api.rewards.IEventsCache.getBoosterAction (Runtime class dictionary)
- web.web_client_api.rewards.IEventsCache - **DECLARES_METHOD** -> web.web_client_api.rewards.IEventsCache.getDailyEpicQuest (Runtime class dictionary)
- web.web_client_api.rewards.IEventsCache - **DECLARES_METHOD** -> web.web_client_api.rewards.IEventsCache.getSquadPenaltyLevelDistance (Runtime class dictionary)
- web.web_client_api.rewards.IEventsCache - **DECLARES_METHOD** -> web.web_client_api.rewards.IEventsCache.getQuestsDossierBonuses (Runtime class dictionary)
- web.web_client_api.rewards.IEventsCache - **DECLARES_METHOD** -> web.web_client_api.rewards.IEventsCache.getFutureEvents (Runtime class dictionary)
- web.web_client_api.rewards._RequestQuestBonusSchema - **INHERITS** -> web.web_client_api.W2CSchema (Runtime class __bases__)
- web.web_client_api.rewards - **IMPORTS** -> helpers.dependency (Runtime module namespace reference)
- web.web_client_api.rewards - **IMPORTS** -> itertools (Runtime module namespace reference)