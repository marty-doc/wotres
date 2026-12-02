# gui.shared.utils.requesters.common

- **Source:** REPL
- **Source Status:** CONFIRMED
- **Topic:** Client-Server Communication
- **Identifier:** REPL://module/gui.shared.utils.requesters.common
- **Objects:** 73
- **Updated:** 2026-12-02 11:17:31

## Objects

### gui.shared.utils.requesters.common

- Type: module
- Evidence Levels: CONFIRMED

**Representation:**

scripts/client/gui/shared/utils/requesters/common.pyc

**Attributes and Metadata (JSON):**

{
  "attribute_count": 13, 
  "attribute_names": [
    "BaseDelta", 
    "BigWorld", 
    "IEventsCache", 
    "RequestProcessor", 
    "absolute_import", 
    "dependency", 
    "typing"
  ]
}

**Additional Topics:** Equipment and Consumables, User Interface, Missions and Objectives

### gui.shared.utils.requesters.common.BaseDelta

- Type: class
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "attribute_count": 16, 
  "attribute_names": [
    "_getDataIterator", 
    "_getDefaultValue", 
    "_hasEntryChanged", 
    "_initializePrevValues", 
    "_removeOutdatedValues", 
    "clear", 
    "eventsCache", 
    "getPrevValue", 
    "hasDiff", 
    "update", 
    "updatePrevValueToCurrentValue"
  ], 
  "bases": [
    "__builtin__.object"
  ]
}

**Additional Topics:** Equipment and Consumables, User Interface, Missions and Objectives

### gui.shared.utils.requesters.common.BaseDelta._getDataIterator

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, data)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.shared.utils.requesters.common.BaseDelta"
}

**Additional Topics:** Equipment and Consumables, User Interface, Missions and Objectives

### gui.shared.utils.requesters.common.BaseDelta._getDefaultValue

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.shared.utils.requesters.common.BaseDelta"
}

**Additional Topics:** Equipment and Consumables, User Interface, Missions and Objectives

### gui.shared.utils.requesters.common.BaseDelta._hasEntryChanged

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, entryId)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.shared.utils.requesters.common.BaseDelta"
}

**Additional Topics:** Equipment and Consumables, User Interface, Missions and Objectives

### gui.shared.utils.requesters.common.BaseDelta._initializePrevValues

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.shared.utils.requesters.common.BaseDelta"
}

**Additional Topics:** Equipment and Consumables, User Interface, Missions and Objectives

### gui.shared.utils.requesters.common.BaseDelta._removeOutdatedValues

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.shared.utils.requesters.common.BaseDelta"
}

**Additional Topics:** Equipment and Consumables, User Interface, Missions and Objectives

### gui.shared.utils.requesters.common.BaseDelta.clear

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.shared.utils.requesters.common.BaseDelta"
}

**Additional Topics:** Equipment and Consumables, User Interface, Missions and Objectives

### gui.shared.utils.requesters.common.BaseDelta.getPrevValue

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, entryId)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.shared.utils.requesters.common.BaseDelta"
}

**Additional Topics:** Equipment and Consumables, User Interface, Missions and Objectives

### gui.shared.utils.requesters.common.BaseDelta.hasDiff

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, entryId)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.shared.utils.requesters.common.BaseDelta"
}

**Additional Topics:** Equipment and Consumables, User Interface, Missions and Objectives

### gui.shared.utils.requesters.common.BaseDelta.update

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, data)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.shared.utils.requesters.common.BaseDelta"
}

**Additional Topics:** Equipment and Consumables, User Interface, Missions and Objectives

### gui.shared.utils.requesters.common.BaseDelta.updatePrevValueToCurrentValue

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, entryId)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.shared.utils.requesters.common.BaseDelta"
}

**Additional Topics:** Equipment and Consumables, User Interface, Missions and Objectives

### gui.shared.utils.requesters.common.IEventsCache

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

### gui.shared.utils.requesters.common.IEventsCache.clear

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.shared.utils.requesters.common.IEventsCache"
}

**Additional Topics:** Equipment and Consumables, Events and Handlers, User Interface, Missions and Objectives

### gui.shared.utils.requesters.common.IEventsCache.dailyQuests

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.shared.utils.requesters.common.IEventsCache"
}

**Additional Topics:** Equipment and Consumables, Events and Handlers, User Interface, Missions and Objectives

### gui.shared.utils.requesters.common.IEventsCache.fini

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.shared.utils.requesters.common.IEventsCache"
}

**Additional Topics:** Equipment and Consumables, Events and Handlers, User Interface, Missions and Objectives

### gui.shared.utils.requesters.common.IEventsCache.getActionEntities

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.shared.utils.requesters.common.IEventsCache"
}

**Additional Topics:** Equipment and Consumables, Events and Handlers, User Interface, Missions and Objectives

### gui.shared.utils.requesters.common.IEventsCache.getActions

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.shared.utils.requesters.common.IEventsCache"
}

**Additional Topics:** Equipment and Consumables, Events and Handlers, User Interface, Missions and Objectives

### gui.shared.utils.requesters.common.IEventsCache.getActiveQuests

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.shared.utils.requesters.common.IEventsCache"
}

**Additional Topics:** Equipment and Consumables, Events and Handlers, User Interface, Missions and Objectives

### gui.shared.utils.requesters.common.IEventsCache.getAdvisableQuests

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.shared.utils.requesters.common.IEventsCache"
}

**Additional Topics:** Equipment and Consumables, Events and Handlers, User Interface, Missions and Objectives

### gui.shared.utils.requesters.common.IEventsCache.getAffectedAction

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, item)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.shared.utils.requesters.common.IEventsCache"
}

**Additional Topics:** Equipment and Consumables, Events and Handlers, User Interface, Missions and Objectives

### gui.shared.utils.requesters.common.IEventsCache.getAllEvents

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.shared.utils.requesters.common.IEventsCache"
}

**Additional Topics:** Equipment and Consumables, Events and Handlers, User Interface, Missions and Objectives

### gui.shared.utils.requesters.common.IEventsCache.getAllQuests

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.shared.utils.requesters.common.IEventsCache"
}

**Additional Topics:** Equipment and Consumables, Events and Handlers, User Interface, Missions and Objectives

### gui.shared.utils.requesters.common.IEventsCache.getAnnouncedActions

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.shared.utils.requesters.common.IEventsCache"
}

**Additional Topics:** Equipment and Consumables, Events and Handlers, User Interface, Missions and Objectives

### gui.shared.utils.requesters.common.IEventsCache.getBalancedSquadBounds

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.shared.utils.requesters.common.IEventsCache"
}

**Additional Topics:** Equipment and Consumables, Events and Handlers, User Interface, Missions and Objectives

### gui.shared.utils.requesters.common.IEventsCache.getBattleQuests

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.shared.utils.requesters.common.IEventsCache"
}

**Additional Topics:** Battle Logic, Equipment and Consumables, Events and Handlers, User Interface

### gui.shared.utils.requesters.common.IEventsCache.getBoosterAction

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.shared.utils.requesters.common.IEventsCache"
}

**Additional Topics:** Equipment and Consumables, Events and Handlers, User Interface, Missions and Objectives

### gui.shared.utils.requesters.common.IEventsCache.getCompensation

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, tokenID)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.shared.utils.requesters.common.IEventsCache"
}

**Additional Topics:** Equipment and Consumables, Events and Handlers, User Interface, Missions and Objectives

### gui.shared.utils.requesters.common.IEventsCache.getCurrentEvents

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.shared.utils.requesters.common.IEventsCache"
}

**Additional Topics:** Equipment and Consumables, Events and Handlers, User Interface, Missions and Objectives

### gui.shared.utils.requesters.common.IEventsCache.getDailyEpicQuest

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.shared.utils.requesters.common.IEventsCache"
}

**Additional Topics:** Equipment and Consumables, Events and Handlers, User Interface, Missions and Objectives

### gui.shared.utils.requesters.common.IEventsCache.getDailyQuests

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.shared.utils.requesters.common.IEventsCache"
}

**Additional Topics:** Equipment and Consumables, Events and Handlers, User Interface, Missions and Objectives

### gui.shared.utils.requesters.common.IEventsCache.getEconomicsAction

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, name)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.shared.utils.requesters.common.IEventsCache"
}

**Additional Topics:** Equipment and Consumables, Events and Handlers, User Interface, Missions and Objectives

### gui.shared.utils.requesters.common.IEventsCache.getEvents

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.shared.utils.requesters.common.IEventsCache"
}

**Additional Topics:** Equipment and Consumables, Events and Handlers, User Interface, Missions and Objectives

### gui.shared.utils.requesters.common.IEventsCache.getFutureEvents

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.shared.utils.requesters.common.IEventsCache"
}

**Additional Topics:** Equipment and Consumables, Events and Handlers, User Interface, Missions and Objectives

### gui.shared.utils.requesters.common.IEventsCache.getGroups

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.shared.utils.requesters.common.IEventsCache"
}

**Additional Topics:** Equipment and Consumables, Events and Handlers, User Interface, Missions and Objectives

### gui.shared.utils.requesters.common.IEventsCache.getHiddenQuests

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.shared.utils.requesters.common.IEventsCache"
}

**Additional Topics:** Equipment and Consumables, Events and Handlers, User Interface, Missions and Objectives

### gui.shared.utils.requesters.common.IEventsCache.getItemAction

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.shared.utils.requesters.common.IEventsCache"
}

**Additional Topics:** Equipment and Consumables, Events and Handlers, User Interface, Missions and Objectives

### gui.shared.utils.requesters.common.IEventsCache.getLobbyHeaderTabCounter

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.shared.utils.requesters.common.IEventsCache"
}

**Additional Topics:** Statistics and Analytics, Equipment and Consumables, Events and Handlers, User Interface

### gui.shared.utils.requesters.common.IEventsCache.getLockedPersonalMissions

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.shared.utils.requesters.common.IEventsCache"
}

**Additional Topics:** Missions and Objectives

### gui.shared.utils.requesters.common.IEventsCache.getLockedQuestTypes

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, branch)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.shared.utils.requesters.common.IEventsCache"
}

**Additional Topics:** Equipment and Consumables, Events and Handlers, User Interface, Missions and Objectives

### gui.shared.utils.requesters.common.IEventsCache.getMotiveQuests

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.shared.utils.requesters.common.IEventsCache"
}

**Additional Topics:** Equipment and Consumables, Events and Handlers, User Interface, Missions and Objectives

### gui.shared.utils.requesters.common.IEventsCache.getPersonalMissions

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.shared.utils.requesters.common.IEventsCache"
}

**Additional Topics:** Missions and Objectives

### gui.shared.utils.requesters.common.IEventsCache.getPremiumQuests

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.shared.utils.requesters.common.IEventsCache"
}

**Additional Topics:** Equipment and Consumables, Events and Handlers, User Interface, Missions and Objectives

### gui.shared.utils.requesters.common.IEventsCache.getProgressiveReward

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.shared.utils.requesters.common.IEventsCache"
}

**Additional Topics:** Equipment and Consumables, Events and Handlers, User Interface, Missions and Objectives

### gui.shared.utils.requesters.common.IEventsCache.getQuestByID

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, qID)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.shared.utils.requesters.common.IEventsCache"
}

**Additional Topics:** Equipment and Consumables, Events and Handlers, User Interface, Missions and Objectives

### gui.shared.utils.requesters.common.IEventsCache.getQuests

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.shared.utils.requesters.common.IEventsCache"
}

**Additional Topics:** Equipment and Consumables, Events and Handlers, User Interface, Missions and Objectives

### gui.shared.utils.requesters.common.IEventsCache.getQuestsByIDs

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, qIDs)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.shared.utils.requesters.common.IEventsCache"
}

**Additional Topics:** Equipment and Consumables, Events and Handlers, User Interface, Missions and Objectives

### gui.shared.utils.requesters.common.IEventsCache.getQuestsByTokenBonus

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, token)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.shared.utils.requesters.common.IEventsCache"
}

**Additional Topics:** Equipment and Consumables, Events and Handlers, User Interface, Missions and Objectives

### gui.shared.utils.requesters.common.IEventsCache.getQuestsByTokenRequirement

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, token)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.shared.utils.requesters.common.IEventsCache"
}

**Additional Topics:** Equipment and Consumables, Events and Handlers, User Interface, Missions and Objectives

### gui.shared.utils.requesters.common.IEventsCache.getQuestsDossierBonuses

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.shared.utils.requesters.common.IEventsCache"
}

**Additional Topics:** Equipment and Consumables, Events and Handlers, User Interface, Missions and Objectives

### gui.shared.utils.requesters.common.IEventsCache.getRankedQuests

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.shared.utils.requesters.common.IEventsCache"
}

**Additional Topics:** Battle Modes and Scenarios, Equipment and Consumables, Events and Handlers, User Interface

### gui.shared.utils.requesters.common.IEventsCache.getRentAction

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, item, rentPackage)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.shared.utils.requesters.common.IEventsCache"
}

**Additional Topics:** Equipment and Consumables, Events and Handlers, User Interface, Missions and Objectives

### gui.shared.utils.requesters.common.IEventsCache.getSquadBonusLevelDistance

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.shared.utils.requesters.common.IEventsCache"
}

**Additional Topics:** Equipment and Consumables, Events and Handlers, User Interface, Missions and Objectives

### gui.shared.utils.requesters.common.IEventsCache.getSquadPenaltyLevelDistance

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.shared.utils.requesters.common.IEventsCache"
}

**Additional Topics:** Equipment and Consumables, Events and Handlers, User Interface, Missions and Objectives

### gui.shared.utils.requesters.common.IEventsCache.getSquadXPFactor

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.shared.utils.requesters.common.IEventsCache"
}

**Additional Topics:** Equipment and Consumables, Events and Handlers, User Interface, Missions and Objectives

### gui.shared.utils.requesters.common.IEventsCache.getSquadZeroBonuses

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.shared.utils.requesters.common.IEventsCache"
}

**Additional Topics:** Equipment and Consumables, Events and Handlers, User Interface, Missions and Objectives

### gui.shared.utils.requesters.common.IEventsCache.getUngroupedBasicQuestByID

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, qID)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.shared.utils.requesters.common.IEventsCache"
}

**Additional Topics:** Equipment and Consumables, Events and Handlers, User Interface, Missions and Objectives

### gui.shared.utils.requesters.common.IEventsCache.getWeeklyQuests

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.shared.utils.requesters.common.IEventsCache"
}

**Additional Topics:** Equipment and Consumables, Events and Handlers, User Interface, Missions and Objectives

### gui.shared.utils.requesters.common.IEventsCache.hasQuestDelayedRewards

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, questID)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.shared.utils.requesters.common.IEventsCache"
}

**Additional Topics:** Equipment and Consumables, Events and Handlers, User Interface, Missions and Objectives

### gui.shared.utils.requesters.common.IEventsCache.init

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.shared.utils.requesters.common.IEventsCache"
}

**Additional Topics:** Equipment and Consumables, Events and Handlers, User Interface, Missions and Objectives

### gui.shared.utils.requesters.common.IEventsCache.isBalancedSquadEnabled

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.shared.utils.requesters.common.IEventsCache"
}

**Additional Topics:** Equipment and Consumables, Events and Handlers, User Interface, Missions and Objectives

### gui.shared.utils.requesters.common.IEventsCache.isSquadXpFactorsEnabled

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.shared.utils.requesters.common.IEventsCache"
}

**Additional Topics:** Equipment and Consumables, Events and Handlers, User Interface, Missions and Objectives

### gui.shared.utils.requesters.common.IEventsCache.isStarted

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.shared.utils.requesters.common.IEventsCache"
}

**Additional Topics:** Equipment and Consumables, Events and Handlers, User Interface, Missions and Objectives

### gui.shared.utils.requesters.common.IEventsCache.prefetcher

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.shared.utils.requesters.common.IEventsCache"
}

**Additional Topics:** Equipment and Consumables, Events and Handlers, User Interface, Missions and Objectives

### gui.shared.utils.requesters.common.IEventsCache.questsProgress

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.shared.utils.requesters.common.IEventsCache"
}

**Additional Topics:** Equipment and Consumables, Events and Handlers, User Interface, Missions and Objectives

### gui.shared.utils.requesters.common.IEventsCache.start

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.shared.utils.requesters.common.IEventsCache"
}

**Additional Topics:** Equipment and Consumables, Events and Handlers, User Interface, Missions and Objectives

### gui.shared.utils.requesters.common.IEventsCache.stop

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.shared.utils.requesters.common.IEventsCache"
}

**Additional Topics:** Equipment and Consumables, Events and Handlers, User Interface, Missions and Objectives

### gui.shared.utils.requesters.common.IEventsCache.update

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.shared.utils.requesters.common.IEventsCache"
}

**Additional Topics:** Equipment and Consumables, Events and Handlers, User Interface, Missions and Objectives

### gui.shared.utils.requesters.common.IEventsCache.waitForSync

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.shared.utils.requesters.common.IEventsCache"
}

**Additional Topics:** Equipment and Consumables, Events and Handlers, User Interface, Missions and Objectives

### gui.shared.utils.requesters.common.RequestProcessor

- Type: class
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "attribute_count": 8, 
  "attribute_names": [
    "_RequestProcessor__cooldownCallback", 
    "cancel", 
    "isFired"
  ], 
  "bases": [
    "__builtin__.object"
  ]
}

**Additional Topics:** Equipment and Consumables, User Interface, Missions and Objectives, Platform and System Integration

### gui.shared.utils.requesters.common.RequestProcessor._RequestProcessor__cooldownCallback

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.shared.utils.requesters.common.RequestProcessor"
}

**Additional Topics:** Equipment and Consumables, Events and Handlers, User Interface, Missions and Objectives

### gui.shared.utils.requesters.common.RequestProcessor.cancel

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.shared.utils.requesters.common.RequestProcessor"
}

**Additional Topics:** Equipment and Consumables, User Interface, Missions and Objectives, Platform and System Integration

### gui.shared.utils.requesters.common.RequestProcessor.isFired

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.shared.utils.requesters.common.RequestProcessor"
}

**Additional Topics:** Equipment and Consumables, User Interface, Missions and Objectives, Platform and System Integration

## Relationships

- gui.shared.utils.requesters.common.RequestProcessor - **INHERITS** -> __builtin__.object (Runtime class __bases__)
- gui.shared.utils.requesters.common.RequestProcessor - **DECLARES_METHOD** -> gui.shared.utils.requesters.common.RequestProcessor.cancel (Runtime class dictionary)
- gui.shared.utils.requesters.common.RequestProcessor - **DECLARES_METHOD** -> gui.shared.utils.requesters.common.RequestProcessor._RequestProcessor__cooldownCallback (Runtime class dictionary)
- gui.shared.utils.requesters.common.RequestProcessor - **DECLARES_PROPERTY** -> gui.shared.utils.requesters.common.RequestProcessor.isFired (Runtime property descriptor)
- gui.shared.utils.requesters.common.BaseDelta - **INHERITS** -> __builtin__.object (Runtime class __bases__)
- gui.shared.utils.requesters.common.BaseDelta - **DECLARES_METHOD** -> gui.shared.utils.requesters.common.BaseDelta._removeOutdatedValues (Runtime class dictionary)
- gui.shared.utils.requesters.common.BaseDelta - **DECLARES_METHOD** -> gui.shared.utils.requesters.common.BaseDelta.updatePrevValueToCurrentValue (Runtime class dictionary)
- gui.shared.utils.requesters.common.BaseDelta - **DECLARES_METHOD** -> gui.shared.utils.requesters.common.BaseDelta._hasEntryChanged (Runtime class dictionary)
- gui.shared.utils.requesters.common.BaseDelta - **DECLARES_METHOD** -> gui.shared.utils.requesters.common.BaseDelta.clear (Runtime class dictionary)
- gui.shared.utils.requesters.common.BaseDelta - **DECLARES_METHOD** -> gui.shared.utils.requesters.common.BaseDelta.hasDiff (Runtime class dictionary)
- gui.shared.utils.requesters.common.BaseDelta - **DECLARES_METHOD** -> gui.shared.utils.requesters.common.BaseDelta.getPrevValue (Runtime class dictionary)
- gui.shared.utils.requesters.common.BaseDelta - **DECLARES_METHOD** -> gui.shared.utils.requesters.common.BaseDelta.update (Runtime class dictionary)
- gui.shared.utils.requesters.common.BaseDelta - **DECLARES_METHOD** -> gui.shared.utils.requesters.common.BaseDelta._getDefaultValue (Runtime class dictionary)
- gui.shared.utils.requesters.common.BaseDelta - **DECLARES_METHOD** -> gui.shared.utils.requesters.common.BaseDelta._initializePrevValues (Runtime class dictionary)
- gui.shared.utils.requesters.common.BaseDelta - **DECLARES_METHOD** -> gui.shared.utils.requesters.common.BaseDelta._getDataIterator (Runtime class dictionary)
- gui.shared.utils.requesters.common - **IMPORTS** -> helpers.dependency (Runtime module namespace reference)
- gui.shared.utils.requesters.common - **IMPORTS** -> typing (Runtime module namespace reference)
- gui.shared.utils.requesters.common.IEventsCache - **INHERITS** -> __builtin__.object (Runtime class __bases__)
- gui.shared.utils.requesters.common.IEventsCache - **DECLARES_PROPERTY** -> gui.shared.utils.requesters.common.IEventsCache.dailyQuests (Runtime property descriptor)
- gui.shared.utils.requesters.common.IEventsCache - **DECLARES_METHOD** -> gui.shared.utils.requesters.common.IEventsCache.getSquadXPFactor (Runtime class dictionary)
- gui.shared.utils.requesters.common.IEventsCache - **DECLARES_METHOD** -> gui.shared.utils.requesters.common.IEventsCache.getGroups (Runtime class dictionary)
- gui.shared.utils.requesters.common.IEventsCache - **DECLARES_PROPERTY** -> gui.shared.utils.requesters.common.IEventsCache.prefetcher (Runtime property descriptor)
- gui.shared.utils.requesters.common.IEventsCache - **DECLARES_METHOD** -> gui.shared.utils.requesters.common.IEventsCache.fini (Runtime class dictionary)
- gui.shared.utils.requesters.common.IEventsCache - **DECLARES_METHOD** -> gui.shared.utils.requesters.common.IEventsCache.getAnnouncedActions (Runtime class dictionary)
- gui.shared.utils.requesters.common.IEventsCache - **DECLARES_METHOD** -> gui.shared.utils.requesters.common.IEventsCache.getActiveQuests (Runtime class dictionary)
- gui.shared.utils.requesters.common.IEventsCache - **DECLARES_METHOD** -> gui.shared.utils.requesters.common.IEventsCache.getAllQuests (Runtime class dictionary)
- gui.shared.utils.requesters.common.IEventsCache - **DECLARES_PROPERTY** -> gui.shared.utils.requesters.common.IEventsCache.questsProgress (Runtime property descriptor)
- gui.shared.utils.requesters.common.IEventsCache - **DECLARES_METHOD** -> gui.shared.utils.requesters.common.IEventsCache.getCompensation (Runtime class dictionary)
- gui.shared.utils.requesters.common.IEventsCache - **DECLARES_METHOD** -> gui.shared.utils.requesters.common.IEventsCache.getQuestsByIDs (Runtime class dictionary)
- gui.shared.utils.requesters.common.IEventsCache - **DECLARES_METHOD** -> gui.shared.utils.requesters.common.IEventsCache.getLobbyHeaderTabCounter (Runtime class dictionary)
- gui.shared.utils.requesters.common.IEventsCache - **DECLARES_METHOD** -> gui.shared.utils.requesters.common.IEventsCache.isBalancedSquadEnabled (Runtime class dictionary)
- gui.shared.utils.requesters.common.IEventsCache - **DECLARES_METHOD** -> gui.shared.utils.requesters.common.IEventsCache.getBattleQuests (Runtime class dictionary)
- gui.shared.utils.requesters.common.IEventsCache - **DECLARES_METHOD** -> gui.shared.utils.requesters.common.IEventsCache.getQuestsByTokenRequirement (Runtime class dictionary)
- gui.shared.utils.requesters.common.IEventsCache - **DECLARES_PROPERTY** -> gui.shared.utils.requesters.common.IEventsCache.isStarted (Runtime property descriptor)
- gui.shared.utils.requesters.common.IEventsCache - **DECLARES_METHOD** -> gui.shared.utils.requesters.common.IEventsCache.getCurrentEvents (Runtime class dictionary)
- gui.shared.utils.requesters.common.IEventsCache - **DECLARES_METHOD** -> gui.shared.utils.requesters.common.IEventsCache.start (Runtime class dictionary)
- gui.shared.utils.requesters.common.IEventsCache - **DECLARES_METHOD** -> gui.shared.utils.requesters.common.IEventsCache.isSquadXpFactorsEnabled (Runtime class dictionary)
- gui.shared.utils.requesters.common.IEventsCache - **DECLARES_METHOD** -> gui.shared.utils.requesters.common.IEventsCache.getQuests (Runtime class dictionary)
- gui.shared.utils.requesters.common.IEventsCache - **DECLARES_METHOD** -> gui.shared.utils.requesters.common.IEventsCache.getPremiumQuests (Runtime class dictionary)
- gui.shared.utils.requesters.common.IEventsCache - **DECLARES_METHOD** -> gui.shared.utils.requesters.common.IEventsCache.getMotiveQuests (Runtime class dictionary)
- gui.shared.utils.requesters.common.IEventsCache - **DECLARES_METHOD** -> gui.shared.utils.requesters.common.IEventsCache.getDailyQuests (Runtime class dictionary)
- gui.shared.utils.requesters.common.IEventsCache - **DECLARES_PROPERTY** -> gui.shared.utils.requesters.common.IEventsCache.waitForSync (Runtime property descriptor)
- gui.shared.utils.requesters.common.IEventsCache - **DECLARES_METHOD** -> gui.shared.utils.requesters.common.IEventsCache.stop (Runtime class dictionary)
- gui.shared.utils.requesters.common.IEventsCache - **DECLARES_METHOD** -> gui.shared.utils.requesters.common.IEventsCache.getLockedPersonalMissions (Runtime class dictionary)
- gui.shared.utils.requesters.common.IEventsCache - **DECLARES_METHOD** -> gui.shared.utils.requesters.common.IEventsCache.getUngroupedBasicQuestByID (Runtime class dictionary)
- gui.shared.utils.requesters.common.IEventsCache - **DECLARES_METHOD** -> gui.shared.utils.requesters.common.IEventsCache.getActionEntities (Runtime class dictionary)
- gui.shared.utils.requesters.common.IEventsCache - **DECLARES_METHOD** -> gui.shared.utils.requesters.common.IEventsCache.getRankedQuests (Runtime class dictionary)
- gui.shared.utils.requesters.common.IEventsCache - **DECLARES_METHOD** -> gui.shared.utils.requesters.common.IEventsCache.init (Runtime class dictionary)
- gui.shared.utils.requesters.common.IEventsCache - **DECLARES_METHOD** -> gui.shared.utils.requesters.common.IEventsCache.getAllEvents (Runtime class dictionary)
- gui.shared.utils.requesters.common.IEventsCache - **DECLARES_METHOD** -> gui.shared.utils.requesters.common.IEventsCache.getWeeklyQuests (Runtime class dictionary)
- gui.shared.utils.requesters.common.IEventsCache - **DECLARES_METHOD** -> gui.shared.utils.requesters.common.IEventsCache.clear (Runtime class dictionary)
- gui.shared.utils.requesters.common.IEventsCache - **DECLARES_METHOD** -> gui.shared.utils.requesters.common.IEventsCache.getHiddenQuests (Runtime class dictionary)
- gui.shared.utils.requesters.common.IEventsCache - **DECLARES_METHOD** -> gui.shared.utils.requesters.common.IEventsCache.getQuestByID (Runtime class dictionary)
- gui.shared.utils.requesters.common.IEventsCache - **DECLARES_METHOD** -> gui.shared.utils.requesters.common.IEventsCache.getAffectedAction (Runtime class dictionary)
- gui.shared.utils.requesters.common.IEventsCache - **DECLARES_METHOD** -> gui.shared.utils.requesters.common.IEventsCache.getSquadBonusLevelDistance (Runtime class dictionary)
- gui.shared.utils.requesters.common.IEventsCache - **DECLARES_METHOD** -> gui.shared.utils.requesters.common.IEventsCache.getProgressiveReward (Runtime class dictionary)
- gui.shared.utils.requesters.common.IEventsCache - **DECLARES_METHOD** -> gui.shared.utils.requesters.common.IEventsCache.getRentAction (Runtime class dictionary)
- gui.shared.utils.requesters.common.IEventsCache - **DECLARES_METHOD** -> gui.shared.utils.requesters.common.IEventsCache.getEvents (Runtime class dictionary)
- gui.shared.utils.requesters.common.IEventsCache - **DECLARES_METHOD** -> gui.shared.utils.requesters.common.IEventsCache.getEconomicsAction (Runtime class dictionary)
- gui.shared.utils.requesters.common.IEventsCache - **DECLARES_METHOD** -> gui.shared.utils.requesters.common.IEventsCache.getLockedQuestTypes (Runtime class dictionary)
- gui.shared.utils.requesters.common.IEventsCache - **DECLARES_METHOD** -> gui.shared.utils.requesters.common.IEventsCache.hasQuestDelayedRewards (Runtime class dictionary)
- gui.shared.utils.requesters.common.IEventsCache - **DECLARES_METHOD** -> gui.shared.utils.requesters.common.IEventsCache.getActions (Runtime class dictionary)
- gui.shared.utils.requesters.common.IEventsCache - **DECLARES_METHOD** -> gui.shared.utils.requesters.common.IEventsCache.getSquadZeroBonuses (Runtime class dictionary)
- gui.shared.utils.requesters.common.IEventsCache - **DECLARES_METHOD** -> gui.shared.utils.requesters.common.IEventsCache.getBalancedSquadBounds (Runtime class dictionary)
- gui.shared.utils.requesters.common.IEventsCache - **DECLARES_METHOD** -> gui.shared.utils.requesters.common.IEventsCache.update (Runtime class dictionary)
- gui.shared.utils.requesters.common.IEventsCache - **DECLARES_METHOD** -> gui.shared.utils.requesters.common.IEventsCache.getAdvisableQuests (Runtime class dictionary)
- gui.shared.utils.requesters.common.IEventsCache - **DECLARES_METHOD** -> gui.shared.utils.requesters.common.IEventsCache.getPersonalMissions (Runtime class dictionary)
- gui.shared.utils.requesters.common.IEventsCache - **DECLARES_METHOD** -> gui.shared.utils.requesters.common.IEventsCache.getQuestsByTokenBonus (Runtime class dictionary)
- gui.shared.utils.requesters.common.IEventsCache - **DECLARES_METHOD** -> gui.shared.utils.requesters.common.IEventsCache.getItemAction (Runtime class dictionary)
- gui.shared.utils.requesters.common.IEventsCache - **DECLARES_METHOD** -> gui.shared.utils.requesters.common.IEventsCache.getBoosterAction (Runtime class dictionary)
- gui.shared.utils.requesters.common.IEventsCache - **DECLARES_METHOD** -> gui.shared.utils.requesters.common.IEventsCache.getDailyEpicQuest (Runtime class dictionary)
- gui.shared.utils.requesters.common.IEventsCache - **DECLARES_METHOD** -> gui.shared.utils.requesters.common.IEventsCache.getSquadPenaltyLevelDistance (Runtime class dictionary)
- gui.shared.utils.requesters.common.IEventsCache - **DECLARES_METHOD** -> gui.shared.utils.requesters.common.IEventsCache.getQuestsDossierBonuses (Runtime class dictionary)
- gui.shared.utils.requesters.common.IEventsCache - **DECLARES_METHOD** -> gui.shared.utils.requesters.common.IEventsCache.getFutureEvents (Runtime class dictionary)
- gui.shared.utils.requesters.common - **IMPORTS** -> BigWorld (Runtime module namespace reference)