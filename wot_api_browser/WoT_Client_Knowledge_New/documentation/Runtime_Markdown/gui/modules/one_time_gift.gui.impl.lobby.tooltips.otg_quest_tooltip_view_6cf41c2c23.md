# one_time_gift.gui.impl.lobby.tooltips.otg_quest_tooltip_view

- **Source:** REPL
- **Source Status:** CONFIRMED
- **Topic:** User Interface
- **Identifier:** REPL://module/one_time_gift.gui.impl.lobby.tooltips.otg_quest_tooltip_view
- **Objects:** 102
- **Updated:** 2026-12-02 11:22:13

## Objects

### one_time_gift.gui.impl.lobby.tooltips.otg_quest_tooltip_view

- Type: module
- Evidence Levels: CONFIRMED

**Representation:**

one_time_gift/scripts/client/one_time_gift/gui/impl/lobby/tooltips/otg_quest_tooltip_view.pyc

**Attributes and Metadata (JSON):**

{
  "attribute_count": 20, 
  "attribute_names": [
    "IEventsCache", 
    "IItemsCache", 
    "OTGQuestTooltipView", 
    "OtgQuestTooltipViewModel", 
    "PersonalQuest", 
    "R", 
    "ViewImpl", 
    "ViewSettings", 
    "_logger", 
    "absolute_import", 
    "dependency", 
    "first", 
    "logging", 
    "typing"
  ]
}

**Additional Topics:** Equipment and Consumables, Missions and Objectives

### one_time_gift.gui.impl.lobby.tooltips.otg_quest_tooltip_view.IEventsCache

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

**Additional Topics:** Equipment and Consumables, Events and Handlers, Missions and Objectives

### one_time_gift.gui.impl.lobby.tooltips.otg_quest_tooltip_view.IEventsCache.clear

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "one_time_gift.gui.impl.lobby.tooltips.otg_quest_tooltip_view.IEventsCache"
}

**Additional Topics:** Equipment and Consumables, Events and Handlers, Missions and Objectives

### one_time_gift.gui.impl.lobby.tooltips.otg_quest_tooltip_view.IEventsCache.dailyQuests

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "one_time_gift.gui.impl.lobby.tooltips.otg_quest_tooltip_view.IEventsCache"
}

**Additional Topics:** Equipment and Consumables, Events and Handlers, Missions and Objectives

### one_time_gift.gui.impl.lobby.tooltips.otg_quest_tooltip_view.IEventsCache.fini

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "one_time_gift.gui.impl.lobby.tooltips.otg_quest_tooltip_view.IEventsCache"
}

**Additional Topics:** Equipment and Consumables, Events and Handlers, Missions and Objectives

### one_time_gift.gui.impl.lobby.tooltips.otg_quest_tooltip_view.IEventsCache.getActionEntities

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "one_time_gift.gui.impl.lobby.tooltips.otg_quest_tooltip_view.IEventsCache"
}

**Additional Topics:** Equipment and Consumables, Events and Handlers, Missions and Objectives

### one_time_gift.gui.impl.lobby.tooltips.otg_quest_tooltip_view.IEventsCache.getActions

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "one_time_gift.gui.impl.lobby.tooltips.otg_quest_tooltip_view.IEventsCache"
}

**Additional Topics:** Equipment and Consumables, Events and Handlers, Missions and Objectives

### one_time_gift.gui.impl.lobby.tooltips.otg_quest_tooltip_view.IEventsCache.getActiveQuests

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "one_time_gift.gui.impl.lobby.tooltips.otg_quest_tooltip_view.IEventsCache"
}

**Additional Topics:** Equipment and Consumables, Events and Handlers, Missions and Objectives

### one_time_gift.gui.impl.lobby.tooltips.otg_quest_tooltip_view.IEventsCache.getAdvisableQuests

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "one_time_gift.gui.impl.lobby.tooltips.otg_quest_tooltip_view.IEventsCache"
}

**Additional Topics:** Equipment and Consumables, Events and Handlers, Missions and Objectives

### one_time_gift.gui.impl.lobby.tooltips.otg_quest_tooltip_view.IEventsCache.getAffectedAction

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, item)

**Attributes and Metadata (JSON):**

{
  "owner_class": "one_time_gift.gui.impl.lobby.tooltips.otg_quest_tooltip_view.IEventsCache"
}

**Additional Topics:** Equipment and Consumables, Events and Handlers, Missions and Objectives

### one_time_gift.gui.impl.lobby.tooltips.otg_quest_tooltip_view.IEventsCache.getAllEvents

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "one_time_gift.gui.impl.lobby.tooltips.otg_quest_tooltip_view.IEventsCache"
}

**Additional Topics:** Equipment and Consumables, Events and Handlers, Missions and Objectives

### one_time_gift.gui.impl.lobby.tooltips.otg_quest_tooltip_view.IEventsCache.getAllQuests

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "one_time_gift.gui.impl.lobby.tooltips.otg_quest_tooltip_view.IEventsCache"
}

**Additional Topics:** Equipment and Consumables, Events and Handlers, Missions and Objectives

### one_time_gift.gui.impl.lobby.tooltips.otg_quest_tooltip_view.IEventsCache.getAnnouncedActions

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "one_time_gift.gui.impl.lobby.tooltips.otg_quest_tooltip_view.IEventsCache"
}

**Additional Topics:** Equipment and Consumables, Events and Handlers, Missions and Objectives

### one_time_gift.gui.impl.lobby.tooltips.otg_quest_tooltip_view.IEventsCache.getBalancedSquadBounds

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "one_time_gift.gui.impl.lobby.tooltips.otg_quest_tooltip_view.IEventsCache"
}

**Additional Topics:** Equipment and Consumables, Events and Handlers, Missions and Objectives

### one_time_gift.gui.impl.lobby.tooltips.otg_quest_tooltip_view.IEventsCache.getBattleQuests

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "one_time_gift.gui.impl.lobby.tooltips.otg_quest_tooltip_view.IEventsCache"
}

**Additional Topics:** Battle Logic, Equipment and Consumables, Events and Handlers, Missions and Objectives

### one_time_gift.gui.impl.lobby.tooltips.otg_quest_tooltip_view.IEventsCache.getBoosterAction

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "one_time_gift.gui.impl.lobby.tooltips.otg_quest_tooltip_view.IEventsCache"
}

**Additional Topics:** Equipment and Consumables, Events and Handlers, Missions and Objectives

### one_time_gift.gui.impl.lobby.tooltips.otg_quest_tooltip_view.IEventsCache.getCompensation

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, tokenID)

**Attributes and Metadata (JSON):**

{
  "owner_class": "one_time_gift.gui.impl.lobby.tooltips.otg_quest_tooltip_view.IEventsCache"
}

**Additional Topics:** Equipment and Consumables, Events and Handlers, Missions and Objectives

### one_time_gift.gui.impl.lobby.tooltips.otg_quest_tooltip_view.IEventsCache.getCurrentEvents

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "one_time_gift.gui.impl.lobby.tooltips.otg_quest_tooltip_view.IEventsCache"
}

**Additional Topics:** Equipment and Consumables, Events and Handlers, Missions and Objectives

### one_time_gift.gui.impl.lobby.tooltips.otg_quest_tooltip_view.IEventsCache.getDailyEpicQuest

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "one_time_gift.gui.impl.lobby.tooltips.otg_quest_tooltip_view.IEventsCache"
}

**Additional Topics:** Equipment and Consumables, Events and Handlers, Missions and Objectives

### one_time_gift.gui.impl.lobby.tooltips.otg_quest_tooltip_view.IEventsCache.getDailyQuests

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "one_time_gift.gui.impl.lobby.tooltips.otg_quest_tooltip_view.IEventsCache"
}

**Additional Topics:** Equipment and Consumables, Events and Handlers, Missions and Objectives

### one_time_gift.gui.impl.lobby.tooltips.otg_quest_tooltip_view.IEventsCache.getEconomicsAction

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, name)

**Attributes and Metadata (JSON):**

{
  "owner_class": "one_time_gift.gui.impl.lobby.tooltips.otg_quest_tooltip_view.IEventsCache"
}

**Additional Topics:** Equipment and Consumables, Events and Handlers, Missions and Objectives

### one_time_gift.gui.impl.lobby.tooltips.otg_quest_tooltip_view.IEventsCache.getEvents

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "one_time_gift.gui.impl.lobby.tooltips.otg_quest_tooltip_view.IEventsCache"
}

**Additional Topics:** Equipment and Consumables, Events and Handlers, Missions and Objectives

### one_time_gift.gui.impl.lobby.tooltips.otg_quest_tooltip_view.IEventsCache.getFutureEvents

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "one_time_gift.gui.impl.lobby.tooltips.otg_quest_tooltip_view.IEventsCache"
}

**Additional Topics:** Equipment and Consumables, Events and Handlers, Missions and Objectives

### one_time_gift.gui.impl.lobby.tooltips.otg_quest_tooltip_view.IEventsCache.getGroups

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "one_time_gift.gui.impl.lobby.tooltips.otg_quest_tooltip_view.IEventsCache"
}

**Additional Topics:** Equipment and Consumables, Events and Handlers, Missions and Objectives

### one_time_gift.gui.impl.lobby.tooltips.otg_quest_tooltip_view.IEventsCache.getHiddenQuests

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "one_time_gift.gui.impl.lobby.tooltips.otg_quest_tooltip_view.IEventsCache"
}

**Additional Topics:** Equipment and Consumables, Events and Handlers, Missions and Objectives

### one_time_gift.gui.impl.lobby.tooltips.otg_quest_tooltip_view.IEventsCache.getItemAction

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "one_time_gift.gui.impl.lobby.tooltips.otg_quest_tooltip_view.IEventsCache"
}

**Additional Topics:** Equipment and Consumables, Events and Handlers, Missions and Objectives

### one_time_gift.gui.impl.lobby.tooltips.otg_quest_tooltip_view.IEventsCache.getLobbyHeaderTabCounter

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "one_time_gift.gui.impl.lobby.tooltips.otg_quest_tooltip_view.IEventsCache"
}

**Additional Topics:** Statistics and Analytics, Equipment and Consumables, Events and Handlers, Missions and Objectives

### one_time_gift.gui.impl.lobby.tooltips.otg_quest_tooltip_view.IEventsCache.getLockedPersonalMissions

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "one_time_gift.gui.impl.lobby.tooltips.otg_quest_tooltip_view.IEventsCache"
}

**Additional Topics:** Missions and Objectives

### one_time_gift.gui.impl.lobby.tooltips.otg_quest_tooltip_view.IEventsCache.getLockedQuestTypes

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, branch)

**Attributes and Metadata (JSON):**

{
  "owner_class": "one_time_gift.gui.impl.lobby.tooltips.otg_quest_tooltip_view.IEventsCache"
}

**Additional Topics:** Equipment and Consumables, Events and Handlers, Missions and Objectives

### one_time_gift.gui.impl.lobby.tooltips.otg_quest_tooltip_view.IEventsCache.getMotiveQuests

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "one_time_gift.gui.impl.lobby.tooltips.otg_quest_tooltip_view.IEventsCache"
}

**Additional Topics:** Equipment and Consumables, Events and Handlers, Missions and Objectives

### one_time_gift.gui.impl.lobby.tooltips.otg_quest_tooltip_view.IEventsCache.getPersonalMissions

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "one_time_gift.gui.impl.lobby.tooltips.otg_quest_tooltip_view.IEventsCache"
}

**Additional Topics:** Missions and Objectives

### one_time_gift.gui.impl.lobby.tooltips.otg_quest_tooltip_view.IEventsCache.getPremiumQuests

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "one_time_gift.gui.impl.lobby.tooltips.otg_quest_tooltip_view.IEventsCache"
}

**Additional Topics:** Equipment and Consumables, Events and Handlers, Missions and Objectives, Store and Purchases

### one_time_gift.gui.impl.lobby.tooltips.otg_quest_tooltip_view.IEventsCache.getProgressiveReward

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "one_time_gift.gui.impl.lobby.tooltips.otg_quest_tooltip_view.IEventsCache"
}

**Additional Topics:** Equipment and Consumables, Events and Handlers, Missions and Objectives, Progression and Economy

### one_time_gift.gui.impl.lobby.tooltips.otg_quest_tooltip_view.IEventsCache.getQuestByID

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, qID)

**Attributes and Metadata (JSON):**

{
  "owner_class": "one_time_gift.gui.impl.lobby.tooltips.otg_quest_tooltip_view.IEventsCache"
}

**Additional Topics:** Equipment and Consumables, Events and Handlers, Missions and Objectives

### one_time_gift.gui.impl.lobby.tooltips.otg_quest_tooltip_view.IEventsCache.getQuests

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "one_time_gift.gui.impl.lobby.tooltips.otg_quest_tooltip_view.IEventsCache"
}

**Additional Topics:** Equipment and Consumables, Events and Handlers, Missions and Objectives

### one_time_gift.gui.impl.lobby.tooltips.otg_quest_tooltip_view.IEventsCache.getQuestsByIDs

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, qIDs)

**Attributes and Metadata (JSON):**

{
  "owner_class": "one_time_gift.gui.impl.lobby.tooltips.otg_quest_tooltip_view.IEventsCache"
}

**Additional Topics:** Equipment and Consumables, Events and Handlers, Missions and Objectives

### one_time_gift.gui.impl.lobby.tooltips.otg_quest_tooltip_view.IEventsCache.getQuestsByTokenBonus

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, token)

**Attributes and Metadata (JSON):**

{
  "owner_class": "one_time_gift.gui.impl.lobby.tooltips.otg_quest_tooltip_view.IEventsCache"
}

**Additional Topics:** Equipment and Consumables, Events and Handlers, Missions and Objectives

### one_time_gift.gui.impl.lobby.tooltips.otg_quest_tooltip_view.IEventsCache.getQuestsByTokenRequirement

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, token)

**Attributes and Metadata (JSON):**

{
  "owner_class": "one_time_gift.gui.impl.lobby.tooltips.otg_quest_tooltip_view.IEventsCache"
}

**Additional Topics:** Equipment and Consumables, Events and Handlers, Missions and Objectives

### one_time_gift.gui.impl.lobby.tooltips.otg_quest_tooltip_view.IEventsCache.getQuestsDossierBonuses

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "one_time_gift.gui.impl.lobby.tooltips.otg_quest_tooltip_view.IEventsCache"
}

**Additional Topics:** Equipment and Consumables, Events and Handlers, Missions and Objectives

### one_time_gift.gui.impl.lobby.tooltips.otg_quest_tooltip_view.IEventsCache.getRankedQuests

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "one_time_gift.gui.impl.lobby.tooltips.otg_quest_tooltip_view.IEventsCache"
}

**Additional Topics:** Battle Modes and Scenarios, Equipment and Consumables, Events and Handlers, Missions and Objectives

### one_time_gift.gui.impl.lobby.tooltips.otg_quest_tooltip_view.IEventsCache.getRentAction

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, item, rentPackage)

**Attributes and Metadata (JSON):**

{
  "owner_class": "one_time_gift.gui.impl.lobby.tooltips.otg_quest_tooltip_view.IEventsCache"
}

**Additional Topics:** Equipment and Consumables, Events and Handlers, Missions and Objectives

### one_time_gift.gui.impl.lobby.tooltips.otg_quest_tooltip_view.IEventsCache.getSquadBonusLevelDistance

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "one_time_gift.gui.impl.lobby.tooltips.otg_quest_tooltip_view.IEventsCache"
}

**Additional Topics:** Equipment and Consumables, Events and Handlers, Missions and Objectives

### one_time_gift.gui.impl.lobby.tooltips.otg_quest_tooltip_view.IEventsCache.getSquadPenaltyLevelDistance

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "one_time_gift.gui.impl.lobby.tooltips.otg_quest_tooltip_view.IEventsCache"
}

**Additional Topics:** Equipment and Consumables, Events and Handlers, Missions and Objectives

### one_time_gift.gui.impl.lobby.tooltips.otg_quest_tooltip_view.IEventsCache.getSquadXPFactor

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "one_time_gift.gui.impl.lobby.tooltips.otg_quest_tooltip_view.IEventsCache"
}

**Additional Topics:** Equipment and Consumables, Events and Handlers, Missions and Objectives

### one_time_gift.gui.impl.lobby.tooltips.otg_quest_tooltip_view.IEventsCache.getSquadZeroBonuses

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "one_time_gift.gui.impl.lobby.tooltips.otg_quest_tooltip_view.IEventsCache"
}

**Additional Topics:** Equipment and Consumables, Events and Handlers, Missions and Objectives

### one_time_gift.gui.impl.lobby.tooltips.otg_quest_tooltip_view.IEventsCache.getUngroupedBasicQuestByID

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, qID)

**Attributes and Metadata (JSON):**

{
  "owner_class": "one_time_gift.gui.impl.lobby.tooltips.otg_quest_tooltip_view.IEventsCache"
}

**Additional Topics:** Equipment and Consumables, Events and Handlers, Missions and Objectives

### one_time_gift.gui.impl.lobby.tooltips.otg_quest_tooltip_view.IEventsCache.getWeeklyQuests

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "one_time_gift.gui.impl.lobby.tooltips.otg_quest_tooltip_view.IEventsCache"
}

**Additional Topics:** Equipment and Consumables, Events and Handlers, Missions and Objectives

### one_time_gift.gui.impl.lobby.tooltips.otg_quest_tooltip_view.IEventsCache.hasQuestDelayedRewards

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, questID)

**Attributes and Metadata (JSON):**

{
  "owner_class": "one_time_gift.gui.impl.lobby.tooltips.otg_quest_tooltip_view.IEventsCache"
}

**Additional Topics:** Equipment and Consumables, Events and Handlers, Missions and Objectives, Progression and Economy

### one_time_gift.gui.impl.lobby.tooltips.otg_quest_tooltip_view.IEventsCache.init

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "one_time_gift.gui.impl.lobby.tooltips.otg_quest_tooltip_view.IEventsCache"
}

**Additional Topics:** Equipment and Consumables, Events and Handlers, Missions and Objectives

### one_time_gift.gui.impl.lobby.tooltips.otg_quest_tooltip_view.IEventsCache.isBalancedSquadEnabled

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "one_time_gift.gui.impl.lobby.tooltips.otg_quest_tooltip_view.IEventsCache"
}

**Additional Topics:** Equipment and Consumables, Events and Handlers, Missions and Objectives

### one_time_gift.gui.impl.lobby.tooltips.otg_quest_tooltip_view.IEventsCache.isSquadXpFactorsEnabled

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "one_time_gift.gui.impl.lobby.tooltips.otg_quest_tooltip_view.IEventsCache"
}

**Additional Topics:** Equipment and Consumables, Events and Handlers, Missions and Objectives

### one_time_gift.gui.impl.lobby.tooltips.otg_quest_tooltip_view.IEventsCache.isStarted

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "one_time_gift.gui.impl.lobby.tooltips.otg_quest_tooltip_view.IEventsCache"
}

**Additional Topics:** Equipment and Consumables, Events and Handlers, Missions and Objectives

### one_time_gift.gui.impl.lobby.tooltips.otg_quest_tooltip_view.IEventsCache.prefetcher

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "one_time_gift.gui.impl.lobby.tooltips.otg_quest_tooltip_view.IEventsCache"
}

**Additional Topics:** Equipment and Consumables, Events and Handlers, Missions and Objectives

### one_time_gift.gui.impl.lobby.tooltips.otg_quest_tooltip_view.IEventsCache.questsProgress

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "one_time_gift.gui.impl.lobby.tooltips.otg_quest_tooltip_view.IEventsCache"
}

**Additional Topics:** Equipment and Consumables, Events and Handlers, Missions and Objectives

### one_time_gift.gui.impl.lobby.tooltips.otg_quest_tooltip_view.IEventsCache.start

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "one_time_gift.gui.impl.lobby.tooltips.otg_quest_tooltip_view.IEventsCache"
}

**Additional Topics:** Equipment and Consumables, Events and Handlers, Missions and Objectives

### one_time_gift.gui.impl.lobby.tooltips.otg_quest_tooltip_view.IEventsCache.stop

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "one_time_gift.gui.impl.lobby.tooltips.otg_quest_tooltip_view.IEventsCache"
}

**Additional Topics:** Equipment and Consumables, Events and Handlers, Missions and Objectives

### one_time_gift.gui.impl.lobby.tooltips.otg_quest_tooltip_view.IEventsCache.update

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "one_time_gift.gui.impl.lobby.tooltips.otg_quest_tooltip_view.IEventsCache"
}

**Additional Topics:** Equipment and Consumables, Events and Handlers, Missions and Objectives

### one_time_gift.gui.impl.lobby.tooltips.otg_quest_tooltip_view.IEventsCache.waitForSync

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "one_time_gift.gui.impl.lobby.tooltips.otg_quest_tooltip_view.IEventsCache"
}

**Additional Topics:** Client-Server Communication, Equipment and Consumables, Events and Handlers, Missions and Objectives

### one_time_gift.gui.impl.lobby.tooltips.otg_quest_tooltip_view.IItemsCache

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

**Additional Topics:** Equipment and Consumables, Missions and Objectives

### one_time_gift.gui.impl.lobby.tooltips.otg_quest_tooltip_view.IItemsCache.compatVehiclesCache

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "one_time_gift.gui.impl.lobby.tooltips.otg_quest_tooltip_view.IItemsCache"
}

**Additional Topics:** Equipment and Consumables, Missions and Objectives, Vehicles

### one_time_gift.gui.impl.lobby.tooltips.otg_quest_tooltip_view.IItemsCache.fini

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "one_time_gift.gui.impl.lobby.tooltips.otg_quest_tooltip_view.IItemsCache"
}

**Additional Topics:** Equipment and Consumables, Missions and Objectives

### one_time_gift.gui.impl.lobby.tooltips.otg_quest_tooltip_view.IItemsCache.init

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "one_time_gift.gui.impl.lobby.tooltips.otg_quest_tooltip_view.IItemsCache"
}

**Additional Topics:** Equipment and Consumables, Missions and Objectives

### one_time_gift.gui.impl.lobby.tooltips.otg_quest_tooltip_view.IItemsCache.items

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "one_time_gift.gui.impl.lobby.tooltips.otg_quest_tooltip_view.IItemsCache"
}

**Additional Topics:** Equipment and Consumables, Missions and Objectives

### one_time_gift.gui.impl.lobby.tooltips.otg_quest_tooltip_view.IItemsCache.onDisconnected

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "one_time_gift.gui.impl.lobby.tooltips.otg_quest_tooltip_view.IItemsCache"
}

**Additional Topics:** Equipment and Consumables, Missions and Objectives

### one_time_gift.gui.impl.lobby.tooltips.otg_quest_tooltip_view.IItemsCache.update

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "one_time_gift.gui.impl.lobby.tooltips.otg_quest_tooltip_view.IItemsCache"
}

**Additional Topics:** Equipment and Consumables, Missions and Objectives

### one_time_gift.gui.impl.lobby.tooltips.otg_quest_tooltip_view.IItemsCache.waitForSync

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "one_time_gift.gui.impl.lobby.tooltips.otg_quest_tooltip_view.IItemsCache"
}

**Additional Topics:** Client-Server Communication, Equipment and Consumables, Missions and Objectives

### one_time_gift.gui.impl.lobby.tooltips.otg_quest_tooltip_view.OTGQuestTooltipView

- Type: class
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "attribute_count": 13, 
  "attribute_names": [
    "_OTGQuestTooltipView__eventsCache", 
    "_OTGQuestTooltipView__itemsCache", 
    "_abc_cache", 
    "_abc_negative_cache", 
    "_abc_negative_cache_version", 
    "_abc_registry", 
    "_onLoading", 
    "viewModel"
  ], 
  "bases": [
    "gui.impl.pub.view_impl.ViewImpl"
  ]
}

**Additional Topics:** Equipment and Consumables, Missions and Objectives

### one_time_gift.gui.impl.lobby.tooltips.otg_quest_tooltip_view.OTGQuestTooltipView._onLoading

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, requiredToken, *args, **kwargs)

**Attributes and Metadata (JSON):**

{
  "owner_class": "one_time_gift.gui.impl.lobby.tooltips.otg_quest_tooltip_view.OTGQuestTooltipView"
}

**Additional Topics:** Equipment and Consumables, Missions and Objectives

### one_time_gift.gui.impl.lobby.tooltips.otg_quest_tooltip_view.OTGQuestTooltipView.viewModel

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "one_time_gift.gui.impl.lobby.tooltips.otg_quest_tooltip_view.OTGQuestTooltipView"
}

**Additional Topics:** Battle Modes and Scenarios, Equipment and Consumables, Missions and Objectives

### one_time_gift.gui.impl.lobby.tooltips.otg_quest_tooltip_view.OtgQuestTooltipViewModel

- Type: class
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "attribute_count": 7, 
  "attribute_names": [
    "_initialize", 
    "getExpireTime", 
    "setExpireTime"
  ], 
  "bases": [
    "frameworks.wulf.view.view_model.ViewModel"
  ]
}

**Additional Topics:** Battle Modes and Scenarios, Equipment and Consumables, Missions and Objectives

### one_time_gift.gui.impl.lobby.tooltips.otg_quest_tooltip_view.OtgQuestTooltipViewModel._initialize

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "one_time_gift.gui.impl.lobby.tooltips.otg_quest_tooltip_view.OtgQuestTooltipViewModel"
}

**Additional Topics:** Battle Modes and Scenarios, Equipment and Consumables, Missions and Objectives

### one_time_gift.gui.impl.lobby.tooltips.otg_quest_tooltip_view.OtgQuestTooltipViewModel.getExpireTime

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "one_time_gift.gui.impl.lobby.tooltips.otg_quest_tooltip_view.OtgQuestTooltipViewModel"
}

**Additional Topics:** Battle Modes and Scenarios, Equipment and Consumables, Missions and Objectives

### one_time_gift.gui.impl.lobby.tooltips.otg_quest_tooltip_view.OtgQuestTooltipViewModel.setExpireTime

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, value)

**Attributes and Metadata (JSON):**

{
  "owner_class": "one_time_gift.gui.impl.lobby.tooltips.otg_quest_tooltip_view.OtgQuestTooltipViewModel"
}

**Additional Topics:** Battle Modes and Scenarios, Equipment and Consumables, Missions and Objectives

### one_time_gift.gui.impl.lobby.tooltips.otg_quest_tooltip_view.PersonalQuest

- Type: class
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "attribute_count": 28, 
  "attribute_names": [
    "_PersonalQuest__linkedActions", 
    "_abc_cache", 
    "_abc_negative_cache", 
    "_abc_negative_cache_version", 
    "_abc_registry", 
    "_children", 
    "_conditions", 
    "_data", 
    "_groupID", 
    "_id", 
    "_meta", 
    "_parents", 
    "_parentsName", 
    "_progress", 
    "accountReqs", 
    "bonusCond", 
    "expiryTime", 
    "getFinishTime", 
    "getFinishTimeRawInUTC", 
    "getRequiredToken", 
    "postBattleCond", 
    "preBattleCond", 
    "vehicleReqs"
  ], 
  "bases": [
    "gui.server_events.event_items.Quest"
  ]
}

**Additional Topics:** Equipment and Consumables, Missions and Objectives

### one_time_gift.gui.impl.lobby.tooltips.otg_quest_tooltip_view.PersonalQuest.getFinishTime

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "one_time_gift.gui.impl.lobby.tooltips.otg_quest_tooltip_view.PersonalQuest"
}

**Additional Topics:** Equipment and Consumables, Missions and Objectives

### one_time_gift.gui.impl.lobby.tooltips.otg_quest_tooltip_view.PersonalQuest.getFinishTimeRawInUTC

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "one_time_gift.gui.impl.lobby.tooltips.otg_quest_tooltip_view.PersonalQuest"
}

**Additional Topics:** Equipment and Consumables, Missions and Objectives, Timers and Scheduling

### one_time_gift.gui.impl.lobby.tooltips.otg_quest_tooltip_view.PersonalQuest.getRequiredToken

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "one_time_gift.gui.impl.lobby.tooltips.otg_quest_tooltip_view.PersonalQuest"
}

**Additional Topics:** Equipment and Consumables, Missions and Objectives

### one_time_gift.gui.impl.lobby.tooltips.otg_quest_tooltip_view.R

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

**Additional Topics:** XML and Game Configuration, Equipment and Consumables, Missions and Objectives, Resources and Configuration

### one_time_gift.gui.impl.lobby.tooltips.otg_quest_tooltip_view.ViewImpl

- Type: class
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "attribute_count": 23, 
  "attribute_names": [
    "_ViewImpl__createAdvancedTooltipContentWindow", 
    "_ViewImpl__createBackportPopOverContent", 
    "_ViewImpl__createSpecialTooltipContentWindow", 
    "_abc_cache", 
    "_abc_negative_cache", 
    "_abc_negative_cache_version", 
    "_abc_registry", 
    "_finalize", 
    "_getPopOverLayer", 
    "_onLoading", 
    "createContextMenu", 
    "createContextMenuContent", 
    "createPopOver", 
    "createPopOverContent", 
    "createToolTip", 
    "createToolTipContent", 
    "gui", 
    "prepareBackportPopOverArgs", 
    "prepareBackportTooltipArgs"
  ], 
  "bases": [
    "frameworks.wulf.view.view.View", 
    "helpers.events_handler.EventsHandler", 
    "py2to3.patched_typing.Generic"
  ]
}

**Additional Topics:** Equipment and Consumables, Missions and Objectives

### one_time_gift.gui.impl.lobby.tooltips.otg_quest_tooltip_view.ViewImpl._ViewImpl__createAdvancedTooltipContentWindow

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, event, parentWindow)

**Attributes and Metadata (JSON):**

{
  "owner_class": "one_time_gift.gui.impl.lobby.tooltips.otg_quest_tooltip_view.ViewImpl"
}

### one_time_gift.gui.impl.lobby.tooltips.otg_quest_tooltip_view.ViewImpl._ViewImpl__createBackportPopOverContent

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, event)

**Attributes and Metadata (JSON):**

{
  "owner_class": "one_time_gift.gui.impl.lobby.tooltips.otg_quest_tooltip_view.ViewImpl"
}

**Additional Topics:** Equipment and Consumables, Missions and Objectives

### one_time_gift.gui.impl.lobby.tooltips.otg_quest_tooltip_view.ViewImpl._ViewImpl__createSpecialTooltipContentWindow

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, event, parentWindow)

**Attributes and Metadata (JSON):**

{
  "owner_class": "one_time_gift.gui.impl.lobby.tooltips.otg_quest_tooltip_view.ViewImpl"
}

### one_time_gift.gui.impl.lobby.tooltips.otg_quest_tooltip_view.ViewImpl._finalize

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "one_time_gift.gui.impl.lobby.tooltips.otg_quest_tooltip_view.ViewImpl"
}

**Additional Topics:** Equipment and Consumables, Missions and Objectives

### one_time_gift.gui.impl.lobby.tooltips.otg_quest_tooltip_view.ViewImpl._getPopOverLayer

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "one_time_gift.gui.impl.lobby.tooltips.otg_quest_tooltip_view.ViewImpl"
}

**Additional Topics:** Equipment and Consumables, Missions and Objectives

### one_time_gift.gui.impl.lobby.tooltips.otg_quest_tooltip_view.ViewImpl._onLoading

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, *args, **kwargs)

**Attributes and Metadata (JSON):**

{
  "owner_class": "one_time_gift.gui.impl.lobby.tooltips.otg_quest_tooltip_view.ViewImpl"
}

**Additional Topics:** Equipment and Consumables, Missions and Objectives

### one_time_gift.gui.impl.lobby.tooltips.otg_quest_tooltip_view.ViewImpl.createContextMenu

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, event)

**Attributes and Metadata (JSON):**

{
  "owner_class": "one_time_gift.gui.impl.lobby.tooltips.otg_quest_tooltip_view.ViewImpl"
}

**Additional Topics:** Equipment and Consumables, Localization and Text, Missions and Objectives

### one_time_gift.gui.impl.lobby.tooltips.otg_quest_tooltip_view.ViewImpl.createContextMenuContent

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, event)

**Attributes and Metadata (JSON):**

{
  "owner_class": "one_time_gift.gui.impl.lobby.tooltips.otg_quest_tooltip_view.ViewImpl"
}

**Additional Topics:** Equipment and Consumables, Localization and Text, Missions and Objectives

### one_time_gift.gui.impl.lobby.tooltips.otg_quest_tooltip_view.ViewImpl.createPopOver

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, event)

**Attributes and Metadata (JSON):**

{
  "owner_class": "one_time_gift.gui.impl.lobby.tooltips.otg_quest_tooltip_view.ViewImpl"
}

**Additional Topics:** Equipment and Consumables, Missions and Objectives

### one_time_gift.gui.impl.lobby.tooltips.otg_quest_tooltip_view.ViewImpl.createPopOverContent

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, event)

**Attributes and Metadata (JSON):**

{
  "owner_class": "one_time_gift.gui.impl.lobby.tooltips.otg_quest_tooltip_view.ViewImpl"
}

**Additional Topics:** Equipment and Consumables, Missions and Objectives

### one_time_gift.gui.impl.lobby.tooltips.otg_quest_tooltip_view.ViewImpl.createToolTip

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, event)

**Attributes and Metadata (JSON):**

{
  "owner_class": "one_time_gift.gui.impl.lobby.tooltips.otg_quest_tooltip_view.ViewImpl"
}

**Additional Topics:** Equipment and Consumables, Missions and Objectives

### one_time_gift.gui.impl.lobby.tooltips.otg_quest_tooltip_view.ViewImpl.createToolTipContent

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, event, contentID)

**Attributes and Metadata (JSON):**

{
  "owner_class": "one_time_gift.gui.impl.lobby.tooltips.otg_quest_tooltip_view.ViewImpl"
}

**Additional Topics:** Equipment and Consumables, Missions and Objectives

### one_time_gift.gui.impl.lobby.tooltips.otg_quest_tooltip_view.ViewImpl.prepareBackportPopOverArgs

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, args)

**Attributes and Metadata (JSON):**

{
  "owner_class": "one_time_gift.gui.impl.lobby.tooltips.otg_quest_tooltip_view.ViewImpl"
}

**Additional Topics:** Equipment and Consumables, Missions and Objectives

### one_time_gift.gui.impl.lobby.tooltips.otg_quest_tooltip_view.ViewImpl.prepareBackportTooltipArgs

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, args)

**Attributes and Metadata (JSON):**

{
  "owner_class": "one_time_gift.gui.impl.lobby.tooltips.otg_quest_tooltip_view.ViewImpl"
}

**Additional Topics:** Equipment and Consumables, Missions and Objectives

### one_time_gift.gui.impl.lobby.tooltips.otg_quest_tooltip_view.ViewSettings

- Type: class
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "attribute_count": 18, 
  "attribute_names": [
    "_ViewSettings__proxy", 
    "_abc_cache", 
    "_abc_negative_cache", 
    "_abc_negative_cache_version", 
    "_abc_registry", 
    "args", 
    "clear", 
    "flags", 
    "kwargs", 
    "layoutID", 
    "model", 
    "proxy", 
    "sharedLayoutID"
  ], 
  "bases": [
    "py2to3.patched_typing.Generic"
  ]
}

**Additional Topics:** Equipment and Consumables, Missions and Objectives, Resources and Configuration, XML and Game Configuration

### one_time_gift.gui.impl.lobby.tooltips.otg_quest_tooltip_view.ViewSettings.clear

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "one_time_gift.gui.impl.lobby.tooltips.otg_quest_tooltip_view.ViewSettings"
}

**Additional Topics:** Equipment and Consumables, Missions and Objectives, Resources and Configuration, XML and Game Configuration

### one_time_gift.gui.impl.lobby.tooltips.otg_quest_tooltip_view.ViewSettings.flags

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": true, 
  "owner_class": "one_time_gift.gui.impl.lobby.tooltips.otg_quest_tooltip_view.ViewSettings"
}

**Additional Topics:** Equipment and Consumables, Missions and Objectives, Resources and Configuration, XML and Game Configuration

### one_time_gift.gui.impl.lobby.tooltips.otg_quest_tooltip_view.ViewSettings.layoutID

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": true, 
  "owner_class": "one_time_gift.gui.impl.lobby.tooltips.otg_quest_tooltip_view.ViewSettings"
}

**Additional Topics:** Equipment and Consumables, Missions and Objectives, Resources and Configuration, XML and Game Configuration

### one_time_gift.gui.impl.lobby.tooltips.otg_quest_tooltip_view.ViewSettings.model

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": true, 
  "owner_class": "one_time_gift.gui.impl.lobby.tooltips.otg_quest_tooltip_view.ViewSettings"
}

**Additional Topics:** Battle Modes and Scenarios, Equipment and Consumables, Missions and Objectives, Resources and Configuration

### one_time_gift.gui.impl.lobby.tooltips.otg_quest_tooltip_view.ViewSettings.proxy

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "one_time_gift.gui.impl.lobby.tooltips.otg_quest_tooltip_view.ViewSettings"
}

**Additional Topics:** Equipment and Consumables, Missions and Objectives, Resources and Configuration, XML and Game Configuration

### one_time_gift.gui.impl.lobby.tooltips.otg_quest_tooltip_view.ViewSettings.sharedLayoutID

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": true, 
  "owner_class": "one_time_gift.gui.impl.lobby.tooltips.otg_quest_tooltip_view.ViewSettings"
}

**Additional Topics:** Equipment and Consumables, Missions and Objectives, Resources and Configuration, XML and Game Configuration

### one_time_gift.gui.impl.lobby.tooltips.otg_quest_tooltip_view._logger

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
      "type": "logging.RootLogger"
    }, 
    {
      "name": "level", 
      "type": "__builtin__.int"
    }
  ], 
  "class": "BWLogging.BWLogger"
}

**Additional Topics:** Equipment and Consumables, Logging and Diagnostics, Missions and Objectives

### one_time_gift.gui.impl.lobby.tooltips.otg_quest_tooltip_view.first

- Type: function
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "callable": true
}

**Additional Topics:** Equipment and Consumables, Missions and Objectives

## Relationships

- one_time_gift.gui.impl.lobby.tooltips.otg_quest_tooltip_view.IEventsCache - **INHERITS** -> __builtin__.object (Runtime class __bases__)
- one_time_gift.gui.impl.lobby.tooltips.otg_quest_tooltip_view.IEventsCache - **DECLARES_PROPERTY** -> one_time_gift.gui.impl.lobby.tooltips.otg_quest_tooltip_view.IEventsCache.dailyQuests (Runtime property descriptor)
- one_time_gift.gui.impl.lobby.tooltips.otg_quest_tooltip_view.IEventsCache - **DECLARES_METHOD** -> one_time_gift.gui.impl.lobby.tooltips.otg_quest_tooltip_view.IEventsCache.getSquadXPFactor (Runtime class dictionary)
- one_time_gift.gui.impl.lobby.tooltips.otg_quest_tooltip_view.IEventsCache - **DECLARES_METHOD** -> one_time_gift.gui.impl.lobby.tooltips.otg_quest_tooltip_view.IEventsCache.getGroups (Runtime class dictionary)
- one_time_gift.gui.impl.lobby.tooltips.otg_quest_tooltip_view.IEventsCache - **DECLARES_PROPERTY** -> one_time_gift.gui.impl.lobby.tooltips.otg_quest_tooltip_view.IEventsCache.prefetcher (Runtime property descriptor)
- one_time_gift.gui.impl.lobby.tooltips.otg_quest_tooltip_view.IEventsCache - **DECLARES_METHOD** -> one_time_gift.gui.impl.lobby.tooltips.otg_quest_tooltip_view.IEventsCache.fini (Runtime class dictionary)
- one_time_gift.gui.impl.lobby.tooltips.otg_quest_tooltip_view.IEventsCache - **DECLARES_METHOD** -> one_time_gift.gui.impl.lobby.tooltips.otg_quest_tooltip_view.IEventsCache.getAnnouncedActions (Runtime class dictionary)
- one_time_gift.gui.impl.lobby.tooltips.otg_quest_tooltip_view.IEventsCache - **DECLARES_METHOD** -> one_time_gift.gui.impl.lobby.tooltips.otg_quest_tooltip_view.IEventsCache.getActiveQuests (Runtime class dictionary)
- one_time_gift.gui.impl.lobby.tooltips.otg_quest_tooltip_view.IEventsCache - **DECLARES_METHOD** -> one_time_gift.gui.impl.lobby.tooltips.otg_quest_tooltip_view.IEventsCache.getAllQuests (Runtime class dictionary)
- one_time_gift.gui.impl.lobby.tooltips.otg_quest_tooltip_view.IEventsCache - **DECLARES_PROPERTY** -> one_time_gift.gui.impl.lobby.tooltips.otg_quest_tooltip_view.IEventsCache.questsProgress (Runtime property descriptor)
- one_time_gift.gui.impl.lobby.tooltips.otg_quest_tooltip_view.IEventsCache - **DECLARES_METHOD** -> one_time_gift.gui.impl.lobby.tooltips.otg_quest_tooltip_view.IEventsCache.getCompensation (Runtime class dictionary)
- one_time_gift.gui.impl.lobby.tooltips.otg_quest_tooltip_view.IEventsCache - **DECLARES_METHOD** -> one_time_gift.gui.impl.lobby.tooltips.otg_quest_tooltip_view.IEventsCache.getQuestsByIDs (Runtime class dictionary)
- one_time_gift.gui.impl.lobby.tooltips.otg_quest_tooltip_view.IEventsCache - **DECLARES_METHOD** -> one_time_gift.gui.impl.lobby.tooltips.otg_quest_tooltip_view.IEventsCache.getLobbyHeaderTabCounter (Runtime class dictionary)
- one_time_gift.gui.impl.lobby.tooltips.otg_quest_tooltip_view.IEventsCache - **DECLARES_METHOD** -> one_time_gift.gui.impl.lobby.tooltips.otg_quest_tooltip_view.IEventsCache.isBalancedSquadEnabled (Runtime class dictionary)
- one_time_gift.gui.impl.lobby.tooltips.otg_quest_tooltip_view.IEventsCache - **DECLARES_METHOD** -> one_time_gift.gui.impl.lobby.tooltips.otg_quest_tooltip_view.IEventsCache.getBattleQuests (Runtime class dictionary)
- one_time_gift.gui.impl.lobby.tooltips.otg_quest_tooltip_view.IEventsCache - **DECLARES_METHOD** -> one_time_gift.gui.impl.lobby.tooltips.otg_quest_tooltip_view.IEventsCache.getQuestsByTokenRequirement (Runtime class dictionary)
- one_time_gift.gui.impl.lobby.tooltips.otg_quest_tooltip_view.IEventsCache - **DECLARES_PROPERTY** -> one_time_gift.gui.impl.lobby.tooltips.otg_quest_tooltip_view.IEventsCache.isStarted (Runtime property descriptor)
- one_time_gift.gui.impl.lobby.tooltips.otg_quest_tooltip_view.IEventsCache - **DECLARES_METHOD** -> one_time_gift.gui.impl.lobby.tooltips.otg_quest_tooltip_view.IEventsCache.getCurrentEvents (Runtime class dictionary)
- one_time_gift.gui.impl.lobby.tooltips.otg_quest_tooltip_view.IEventsCache - **DECLARES_METHOD** -> one_time_gift.gui.impl.lobby.tooltips.otg_quest_tooltip_view.IEventsCache.start (Runtime class dictionary)
- one_time_gift.gui.impl.lobby.tooltips.otg_quest_tooltip_view.IEventsCache - **DECLARES_METHOD** -> one_time_gift.gui.impl.lobby.tooltips.otg_quest_tooltip_view.IEventsCache.isSquadXpFactorsEnabled (Runtime class dictionary)
- one_time_gift.gui.impl.lobby.tooltips.otg_quest_tooltip_view.IEventsCache - **DECLARES_METHOD** -> one_time_gift.gui.impl.lobby.tooltips.otg_quest_tooltip_view.IEventsCache.getQuests (Runtime class dictionary)
- one_time_gift.gui.impl.lobby.tooltips.otg_quest_tooltip_view.IEventsCache - **DECLARES_METHOD** -> one_time_gift.gui.impl.lobby.tooltips.otg_quest_tooltip_view.IEventsCache.getPremiumQuests (Runtime class dictionary)
- one_time_gift.gui.impl.lobby.tooltips.otg_quest_tooltip_view.IEventsCache - **DECLARES_METHOD** -> one_time_gift.gui.impl.lobby.tooltips.otg_quest_tooltip_view.IEventsCache.getMotiveQuests (Runtime class dictionary)
- one_time_gift.gui.impl.lobby.tooltips.otg_quest_tooltip_view.IEventsCache - **DECLARES_METHOD** -> one_time_gift.gui.impl.lobby.tooltips.otg_quest_tooltip_view.IEventsCache.getDailyQuests (Runtime class dictionary)
- one_time_gift.gui.impl.lobby.tooltips.otg_quest_tooltip_view.IEventsCache - **DECLARES_PROPERTY** -> one_time_gift.gui.impl.lobby.tooltips.otg_quest_tooltip_view.IEventsCache.waitForSync (Runtime property descriptor)
- one_time_gift.gui.impl.lobby.tooltips.otg_quest_tooltip_view.IEventsCache - **DECLARES_METHOD** -> one_time_gift.gui.impl.lobby.tooltips.otg_quest_tooltip_view.IEventsCache.stop (Runtime class dictionary)
- one_time_gift.gui.impl.lobby.tooltips.otg_quest_tooltip_view.IEventsCache - **DECLARES_METHOD** -> one_time_gift.gui.impl.lobby.tooltips.otg_quest_tooltip_view.IEventsCache.getLockedPersonalMissions (Runtime class dictionary)
- one_time_gift.gui.impl.lobby.tooltips.otg_quest_tooltip_view.IEventsCache - **DECLARES_METHOD** -> one_time_gift.gui.impl.lobby.tooltips.otg_quest_tooltip_view.IEventsCache.getUngroupedBasicQuestByID (Runtime class dictionary)
- one_time_gift.gui.impl.lobby.tooltips.otg_quest_tooltip_view.IEventsCache - **DECLARES_METHOD** -> one_time_gift.gui.impl.lobby.tooltips.otg_quest_tooltip_view.IEventsCache.getActionEntities (Runtime class dictionary)
- one_time_gift.gui.impl.lobby.tooltips.otg_quest_tooltip_view.IEventsCache - **DECLARES_METHOD** -> one_time_gift.gui.impl.lobby.tooltips.otg_quest_tooltip_view.IEventsCache.getRankedQuests (Runtime class dictionary)
- one_time_gift.gui.impl.lobby.tooltips.otg_quest_tooltip_view.IEventsCache - **DECLARES_METHOD** -> one_time_gift.gui.impl.lobby.tooltips.otg_quest_tooltip_view.IEventsCache.init (Runtime class dictionary)
- one_time_gift.gui.impl.lobby.tooltips.otg_quest_tooltip_view.IEventsCache - **DECLARES_METHOD** -> one_time_gift.gui.impl.lobby.tooltips.otg_quest_tooltip_view.IEventsCache.getAllEvents (Runtime class dictionary)
- one_time_gift.gui.impl.lobby.tooltips.otg_quest_tooltip_view.IEventsCache - **DECLARES_METHOD** -> one_time_gift.gui.impl.lobby.tooltips.otg_quest_tooltip_view.IEventsCache.getWeeklyQuests (Runtime class dictionary)
- one_time_gift.gui.impl.lobby.tooltips.otg_quest_tooltip_view.IEventsCache - **DECLARES_METHOD** -> one_time_gift.gui.impl.lobby.tooltips.otg_quest_tooltip_view.IEventsCache.clear (Runtime class dictionary)
- one_time_gift.gui.impl.lobby.tooltips.otg_quest_tooltip_view.IEventsCache - **DECLARES_METHOD** -> one_time_gift.gui.impl.lobby.tooltips.otg_quest_tooltip_view.IEventsCache.getHiddenQuests (Runtime class dictionary)
- one_time_gift.gui.impl.lobby.tooltips.otg_quest_tooltip_view.IEventsCache - **DECLARES_METHOD** -> one_time_gift.gui.impl.lobby.tooltips.otg_quest_tooltip_view.IEventsCache.getQuestByID (Runtime class dictionary)
- one_time_gift.gui.impl.lobby.tooltips.otg_quest_tooltip_view.IEventsCache - **DECLARES_METHOD** -> one_time_gift.gui.impl.lobby.tooltips.otg_quest_tooltip_view.IEventsCache.getAffectedAction (Runtime class dictionary)
- one_time_gift.gui.impl.lobby.tooltips.otg_quest_tooltip_view.IEventsCache - **DECLARES_METHOD** -> one_time_gift.gui.impl.lobby.tooltips.otg_quest_tooltip_view.IEventsCache.getSquadBonusLevelDistance (Runtime class dictionary)
- one_time_gift.gui.impl.lobby.tooltips.otg_quest_tooltip_view.IEventsCache - **DECLARES_METHOD** -> one_time_gift.gui.impl.lobby.tooltips.otg_quest_tooltip_view.IEventsCache.getProgressiveReward (Runtime class dictionary)
- one_time_gift.gui.impl.lobby.tooltips.otg_quest_tooltip_view.IEventsCache - **DECLARES_METHOD** -> one_time_gift.gui.impl.lobby.tooltips.otg_quest_tooltip_view.IEventsCache.getRentAction (Runtime class dictionary)
- one_time_gift.gui.impl.lobby.tooltips.otg_quest_tooltip_view.IEventsCache - **DECLARES_METHOD** -> one_time_gift.gui.impl.lobby.tooltips.otg_quest_tooltip_view.IEventsCache.getEvents (Runtime class dictionary)
- one_time_gift.gui.impl.lobby.tooltips.otg_quest_tooltip_view.IEventsCache - **DECLARES_METHOD** -> one_time_gift.gui.impl.lobby.tooltips.otg_quest_tooltip_view.IEventsCache.getEconomicsAction (Runtime class dictionary)
- one_time_gift.gui.impl.lobby.tooltips.otg_quest_tooltip_view.IEventsCache - **DECLARES_METHOD** -> one_time_gift.gui.impl.lobby.tooltips.otg_quest_tooltip_view.IEventsCache.getLockedQuestTypes (Runtime class dictionary)
- one_time_gift.gui.impl.lobby.tooltips.otg_quest_tooltip_view.IEventsCache - **DECLARES_METHOD** -> one_time_gift.gui.impl.lobby.tooltips.otg_quest_tooltip_view.IEventsCache.hasQuestDelayedRewards (Runtime class dictionary)
- one_time_gift.gui.impl.lobby.tooltips.otg_quest_tooltip_view.IEventsCache - **DECLARES_METHOD** -> one_time_gift.gui.impl.lobby.tooltips.otg_quest_tooltip_view.IEventsCache.getActions (Runtime class dictionary)
- one_time_gift.gui.impl.lobby.tooltips.otg_quest_tooltip_view.IEventsCache - **DECLARES_METHOD** -> one_time_gift.gui.impl.lobby.tooltips.otg_quest_tooltip_view.IEventsCache.getSquadZeroBonuses (Runtime class dictionary)
- one_time_gift.gui.impl.lobby.tooltips.otg_quest_tooltip_view.IEventsCache - **DECLARES_METHOD** -> one_time_gift.gui.impl.lobby.tooltips.otg_quest_tooltip_view.IEventsCache.getBalancedSquadBounds (Runtime class dictionary)
- one_time_gift.gui.impl.lobby.tooltips.otg_quest_tooltip_view.IEventsCache - **DECLARES_METHOD** -> one_time_gift.gui.impl.lobby.tooltips.otg_quest_tooltip_view.IEventsCache.update (Runtime class dictionary)
- one_time_gift.gui.impl.lobby.tooltips.otg_quest_tooltip_view.IEventsCache - **DECLARES_METHOD** -> one_time_gift.gui.impl.lobby.tooltips.otg_quest_tooltip_view.IEventsCache.getAdvisableQuests (Runtime class dictionary)
- one_time_gift.gui.impl.lobby.tooltips.otg_quest_tooltip_view.IEventsCache - **DECLARES_METHOD** -> one_time_gift.gui.impl.lobby.tooltips.otg_quest_tooltip_view.IEventsCache.getPersonalMissions (Runtime class dictionary)
- one_time_gift.gui.impl.lobby.tooltips.otg_quest_tooltip_view.IEventsCache - **DECLARES_METHOD** -> one_time_gift.gui.impl.lobby.tooltips.otg_quest_tooltip_view.IEventsCache.getQuestsByTokenBonus (Runtime class dictionary)
- one_time_gift.gui.impl.lobby.tooltips.otg_quest_tooltip_view.IEventsCache - **DECLARES_METHOD** -> one_time_gift.gui.impl.lobby.tooltips.otg_quest_tooltip_view.IEventsCache.getItemAction (Runtime class dictionary)
- one_time_gift.gui.impl.lobby.tooltips.otg_quest_tooltip_view.IEventsCache - **DECLARES_METHOD** -> one_time_gift.gui.impl.lobby.tooltips.otg_quest_tooltip_view.IEventsCache.getBoosterAction (Runtime class dictionary)
- one_time_gift.gui.impl.lobby.tooltips.otg_quest_tooltip_view.IEventsCache - **DECLARES_METHOD** -> one_time_gift.gui.impl.lobby.tooltips.otg_quest_tooltip_view.IEventsCache.getDailyEpicQuest (Runtime class dictionary)
- one_time_gift.gui.impl.lobby.tooltips.otg_quest_tooltip_view.IEventsCache - **DECLARES_METHOD** -> one_time_gift.gui.impl.lobby.tooltips.otg_quest_tooltip_view.IEventsCache.getSquadPenaltyLevelDistance (Runtime class dictionary)
- one_time_gift.gui.impl.lobby.tooltips.otg_quest_tooltip_view.IEventsCache - **DECLARES_METHOD** -> one_time_gift.gui.impl.lobby.tooltips.otg_quest_tooltip_view.IEventsCache.getQuestsDossierBonuses (Runtime class dictionary)
- one_time_gift.gui.impl.lobby.tooltips.otg_quest_tooltip_view.IEventsCache - **DECLARES_METHOD** -> one_time_gift.gui.impl.lobby.tooltips.otg_quest_tooltip_view.IEventsCache.getFutureEvents (Runtime class dictionary)
- one_time_gift.gui.impl.lobby.tooltips.otg_quest_tooltip_view - **IMPORTS** -> logging (Runtime module namespace reference)
- one_time_gift.gui.impl.lobby.tooltips.otg_quest_tooltip_view.OTGQuestTooltipView - **INHERITS** -> gui.impl.pub.view_impl.ViewImpl (Runtime class __bases__)
- one_time_gift.gui.impl.lobby.tooltips.otg_quest_tooltip_view.OTGQuestTooltipView - **DECLARES_PROPERTY** -> one_time_gift.gui.impl.lobby.tooltips.otg_quest_tooltip_view.OTGQuestTooltipView.viewModel (Runtime property descriptor)
- one_time_gift.gui.impl.lobby.tooltips.otg_quest_tooltip_view.OTGQuestTooltipView - **DECLARES_METHOD** -> one_time_gift.gui.impl.lobby.tooltips.otg_quest_tooltip_view.OTGQuestTooltipView._onLoading (Runtime class dictionary)
- one_time_gift.gui.impl.lobby.tooltips.otg_quest_tooltip_view.OtgQuestTooltipViewModel - **INHERITS** -> frameworks.wulf.view.view_model.ViewModel (Runtime class __bases__)
- one_time_gift.gui.impl.lobby.tooltips.otg_quest_tooltip_view.OtgQuestTooltipViewModel - **DECLARES_METHOD** -> one_time_gift.gui.impl.lobby.tooltips.otg_quest_tooltip_view.OtgQuestTooltipViewModel.setExpireTime (Runtime class dictionary)
- one_time_gift.gui.impl.lobby.tooltips.otg_quest_tooltip_view.OtgQuestTooltipViewModel - **DECLARES_METHOD** -> one_time_gift.gui.impl.lobby.tooltips.otg_quest_tooltip_view.OtgQuestTooltipViewModel._initialize (Runtime class dictionary)
- one_time_gift.gui.impl.lobby.tooltips.otg_quest_tooltip_view.OtgQuestTooltipViewModel - **DECLARES_METHOD** -> one_time_gift.gui.impl.lobby.tooltips.otg_quest_tooltip_view.OtgQuestTooltipViewModel.getExpireTime (Runtime class dictionary)
- one_time_gift.gui.impl.lobby.tooltips.otg_quest_tooltip_view - **EXPOSES_RUNTIME_INSTANCE** -> BWLogging.BWLogger (Instance found in module global namespace)
- one_time_gift.gui.impl.lobby.tooltips.otg_quest_tooltip_view - **IMPORTS** -> helpers.dependency (Runtime module namespace reference)
- one_time_gift.gui.impl.lobby.tooltips.otg_quest_tooltip_view.IItemsCache - **INHERITS** -> skeletons.gui.shared.utils.requesters.IRequester (Runtime class __bases__)
- one_time_gift.gui.impl.lobby.tooltips.otg_quest_tooltip_view.IItemsCache - **DECLARES_PROPERTY** -> one_time_gift.gui.impl.lobby.tooltips.otg_quest_tooltip_view.IItemsCache.waitForSync (Runtime property descriptor)
- one_time_gift.gui.impl.lobby.tooltips.otg_quest_tooltip_view.IItemsCache - **DECLARES_PROPERTY** -> one_time_gift.gui.impl.lobby.tooltips.otg_quest_tooltip_view.IItemsCache.items (Runtime property descriptor)
- one_time_gift.gui.impl.lobby.tooltips.otg_quest_tooltip_view.IItemsCache - **DECLARES_PROPERTY** -> one_time_gift.gui.impl.lobby.tooltips.otg_quest_tooltip_view.IItemsCache.compatVehiclesCache (Runtime property descriptor)
- one_time_gift.gui.impl.lobby.tooltips.otg_quest_tooltip_view.IItemsCache - **DECLARES_METHOD** -> one_time_gift.gui.impl.lobby.tooltips.otg_quest_tooltip_view.IItemsCache.update (Runtime class dictionary)
- one_time_gift.gui.impl.lobby.tooltips.otg_quest_tooltip_view.IItemsCache - **DECLARES_METHOD** -> one_time_gift.gui.impl.lobby.tooltips.otg_quest_tooltip_view.IItemsCache.fini (Runtime class dictionary)
- one_time_gift.gui.impl.lobby.tooltips.otg_quest_tooltip_view.IItemsCache - **DECLARES_METHOD** -> one_time_gift.gui.impl.lobby.tooltips.otg_quest_tooltip_view.IItemsCache.init (Runtime class dictionary)
- one_time_gift.gui.impl.lobby.tooltips.otg_quest_tooltip_view.IItemsCache - **DECLARES_METHOD** -> one_time_gift.gui.impl.lobby.tooltips.otg_quest_tooltip_view.IItemsCache.onDisconnected (Runtime class dictionary)
- one_time_gift.gui.impl.lobby.tooltips.otg_quest_tooltip_view - **IMPORTS** -> typing (Runtime module namespace reference)
- one_time_gift.gui.impl.lobby.tooltips.otg_quest_tooltip_view.ViewSettings - **INHERITS** -> py2to3.patched_typing.Generic (Runtime class __bases__)
- one_time_gift.gui.impl.lobby.tooltips.otg_quest_tooltip_view.ViewSettings - **DECLARES_PROPERTY** -> one_time_gift.gui.impl.lobby.tooltips.otg_quest_tooltip_view.ViewSettings.sharedLayoutID (Runtime property descriptor)
- one_time_gift.gui.impl.lobby.tooltips.otg_quest_tooltip_view.ViewSettings - **DECLARES_PROPERTY** -> one_time_gift.gui.impl.lobby.tooltips.otg_quest_tooltip_view.ViewSettings.layoutID (Runtime property descriptor)
- one_time_gift.gui.impl.lobby.tooltips.otg_quest_tooltip_view.ViewSettings - **DECLARES_METHOD** -> one_time_gift.gui.impl.lobby.tooltips.otg_quest_tooltip_view.ViewSettings.clear (Runtime class dictionary)
- one_time_gift.gui.impl.lobby.tooltips.otg_quest_tooltip_view.ViewSettings - **DECLARES_PROPERTY** -> one_time_gift.gui.impl.lobby.tooltips.otg_quest_tooltip_view.ViewSettings.flags (Runtime property descriptor)
- one_time_gift.gui.impl.lobby.tooltips.otg_quest_tooltip_view.ViewSettings - **DECLARES_PROPERTY** -> one_time_gift.gui.impl.lobby.tooltips.otg_quest_tooltip_view.ViewSettings.proxy (Runtime property descriptor)
- one_time_gift.gui.impl.lobby.tooltips.otg_quest_tooltip_view.ViewSettings - **DECLARES_PROPERTY** -> one_time_gift.gui.impl.lobby.tooltips.otg_quest_tooltip_view.ViewSettings.model (Runtime property descriptor)
- one_time_gift.gui.impl.lobby.tooltips.otg_quest_tooltip_view.ViewImpl - **INHERITS** -> frameworks.wulf.view.view.View (Runtime class __bases__)
- one_time_gift.gui.impl.lobby.tooltips.otg_quest_tooltip_view.ViewImpl - **INHERITS** -> helpers.events_handler.EventsHandler (Runtime class __bases__)
- one_time_gift.gui.impl.lobby.tooltips.otg_quest_tooltip_view.ViewImpl - **INHERITS** -> py2to3.patched_typing.Generic (Runtime class __bases__)
- one_time_gift.gui.impl.lobby.tooltips.otg_quest_tooltip_view.ViewImpl - **DECLARES_METHOD** -> one_time_gift.gui.impl.lobby.tooltips.otg_quest_tooltip_view.ViewImpl._finalize (Runtime class dictionary)
- one_time_gift.gui.impl.lobby.tooltips.otg_quest_tooltip_view.ViewImpl - **DECLARES_METHOD** -> one_time_gift.gui.impl.lobby.tooltips.otg_quest_tooltip_view.ViewImpl._ViewImpl__createAdvancedTooltipContentWindow (Runtime class dictionary)
- one_time_gift.gui.impl.lobby.tooltips.otg_quest_tooltip_view.ViewImpl - **DECLARES_METHOD** -> one_time_gift.gui.impl.lobby.tooltips.otg_quest_tooltip_view.ViewImpl.prepareBackportPopOverArgs (Runtime class dictionary)
- one_time_gift.gui.impl.lobby.tooltips.otg_quest_tooltip_view.ViewImpl - **DECLARES_METHOD** -> one_time_gift.gui.impl.lobby.tooltips.otg_quest_tooltip_view.ViewImpl.createPopOver (Runtime class dictionary)
- one_time_gift.gui.impl.lobby.tooltips.otg_quest_tooltip_view.ViewImpl - **DECLARES_METHOD** -> one_time_gift.gui.impl.lobby.tooltips.otg_quest_tooltip_view.ViewImpl._ViewImpl__createSpecialTooltipContentWindow (Runtime class dictionary)
- one_time_gift.gui.impl.lobby.tooltips.otg_quest_tooltip_view.ViewImpl - **DECLARES_METHOD** -> one_time_gift.gui.impl.lobby.tooltips.otg_quest_tooltip_view.ViewImpl.createContextMenu (Runtime class dictionary)
- one_time_gift.gui.impl.lobby.tooltips.otg_quest_tooltip_view.ViewImpl - **DECLARES_METHOD** -> one_time_gift.gui.impl.lobby.tooltips.otg_quest_tooltip_view.ViewImpl.createPopOverContent (Runtime class dictionary)
- one_time_gift.gui.impl.lobby.tooltips.otg_quest_tooltip_view.ViewImpl - **DECLARES_METHOD** -> one_time_gift.gui.impl.lobby.tooltips.otg_quest_tooltip_view.ViewImpl.prepareBackportTooltipArgs (Runtime class dictionary)
- one_time_gift.gui.impl.lobby.tooltips.otg_quest_tooltip_view.ViewImpl - **DECLARES_METHOD** -> one_time_gift.gui.impl.lobby.tooltips.otg_quest_tooltip_view.ViewImpl._onLoading (Runtime class dictionary)
- one_time_gift.gui.impl.lobby.tooltips.otg_quest_tooltip_view.ViewImpl - **DECLARES_METHOD** -> one_time_gift.gui.impl.lobby.tooltips.otg_quest_tooltip_view.ViewImpl.createContextMenuContent (Runtime class dictionary)
- one_time_gift.gui.impl.lobby.tooltips.otg_quest_tooltip_view.ViewImpl - **DECLARES_METHOD** -> one_time_gift.gui.impl.lobby.tooltips.otg_quest_tooltip_view.ViewImpl.createToolTip (Runtime class dictionary)
- one_time_gift.gui.impl.lobby.tooltips.otg_quest_tooltip_view.ViewImpl - **DECLARES_METHOD** -> one_time_gift.gui.impl.lobby.tooltips.otg_quest_tooltip_view.ViewImpl._getPopOverLayer (Runtime class dictionary)
- one_time_gift.gui.impl.lobby.tooltips.otg_quest_tooltip_view.ViewImpl - **DECLARES_METHOD** -> one_time_gift.gui.impl.lobby.tooltips.otg_quest_tooltip_view.ViewImpl.createToolTipContent (Runtime class dictionary)
- one_time_gift.gui.impl.lobby.tooltips.otg_quest_tooltip_view.ViewImpl - **DECLARES_METHOD** -> one_time_gift.gui.impl.lobby.tooltips.otg_quest_tooltip_view.ViewImpl._ViewImpl__createBackportPopOverContent (Runtime class dictionary)
- one_time_gift.gui.impl.lobby.tooltips.otg_quest_tooltip_view.PersonalQuest - **INHERITS** -> gui.server_events.event_items.Quest (Runtime class __bases__)
- one_time_gift.gui.impl.lobby.tooltips.otg_quest_tooltip_view.PersonalQuest - **DECLARES_METHOD** -> one_time_gift.gui.impl.lobby.tooltips.otg_quest_tooltip_view.PersonalQuest.getFinishTimeRawInUTC (Runtime class dictionary)
- one_time_gift.gui.impl.lobby.tooltips.otg_quest_tooltip_view.PersonalQuest - **DECLARES_METHOD** -> one_time_gift.gui.impl.lobby.tooltips.otg_quest_tooltip_view.PersonalQuest.getFinishTime (Runtime class dictionary)
- one_time_gift.gui.impl.lobby.tooltips.otg_quest_tooltip_view.PersonalQuest - **DECLARES_METHOD** -> one_time_gift.gui.impl.lobby.tooltips.otg_quest_tooltip_view.PersonalQuest.getRequiredToken (Runtime class dictionary)