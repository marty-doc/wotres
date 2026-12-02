# last_stand.gui.impl.lobby.tooltips.booster_tooltip

- **Source:** REPL
- **Source Status:** CONFIRMED
- **Topic:** Equipment and Consumables
- **Identifier:** REPL://module/last_stand.gui.impl.lobby.tooltips.booster_tooltip
- **Objects:** 94
- **Updated:** 2026-12-02 11:21:02

## Objects

### last_stand.gui.impl.lobby.tooltips.booster_tooltip

- Type: module
- Evidence Levels: CONFIRMED

**Representation:**

last_stand/scripts/client/last_stand/gui/impl/lobby/tooltips/booster_tooltip.pyc

**Attributes and Metadata (JSON):**

{
  "attribute_count": 17, 
  "attribute_names": [
    "BoosterTooltipModel", 
    "BoosterTooltipView", 
    "BoostersSettings", 
    "IEventsCache", 
    "R", 
    "ViewImpl", 
    "ViewSettings", 
    "absolute_import", 
    "backport", 
    "dependency", 
    "getBoosterFactorsParam"
  ]
}

**Additional Topics:** User Interface

### last_stand.gui.impl.lobby.tooltips.booster_tooltip.BoosterTooltipModel

- Type: class
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "attribute_count": 11, 
  "attribute_names": [
    "_initialize", 
    "getActivated", 
    "getBody", 
    "getBooster", 
    "setActivated", 
    "setBody", 
    "setBooster"
  ], 
  "bases": [
    "frameworks.wulf.view.view_model.ViewModel"
  ]
}

**Additional Topics:** Battle Modes and Scenarios, User Interface

### last_stand.gui.impl.lobby.tooltips.booster_tooltip.BoosterTooltipModel._initialize

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "last_stand.gui.impl.lobby.tooltips.booster_tooltip.BoosterTooltipModel"
}

**Additional Topics:** Battle Modes and Scenarios, User Interface

### last_stand.gui.impl.lobby.tooltips.booster_tooltip.BoosterTooltipModel.getActivated

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "last_stand.gui.impl.lobby.tooltips.booster_tooltip.BoosterTooltipModel"
}

**Additional Topics:** Battle Modes and Scenarios, User Interface

### last_stand.gui.impl.lobby.tooltips.booster_tooltip.BoosterTooltipModel.getBody

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "last_stand.gui.impl.lobby.tooltips.booster_tooltip.BoosterTooltipModel"
}

**Additional Topics:** Battle Modes and Scenarios, User Interface

### last_stand.gui.impl.lobby.tooltips.booster_tooltip.BoosterTooltipModel.getBooster

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "last_stand.gui.impl.lobby.tooltips.booster_tooltip.BoosterTooltipModel"
}

**Additional Topics:** Battle Modes and Scenarios, User Interface

### last_stand.gui.impl.lobby.tooltips.booster_tooltip.BoosterTooltipModel.setActivated

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, value)

**Attributes and Metadata (JSON):**

{
  "owner_class": "last_stand.gui.impl.lobby.tooltips.booster_tooltip.BoosterTooltipModel"
}

**Additional Topics:** Battle Modes and Scenarios, User Interface

### last_stand.gui.impl.lobby.tooltips.booster_tooltip.BoosterTooltipModel.setBody

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, value)

**Attributes and Metadata (JSON):**

{
  "owner_class": "last_stand.gui.impl.lobby.tooltips.booster_tooltip.BoosterTooltipModel"
}

**Additional Topics:** Battle Modes and Scenarios, User Interface

### last_stand.gui.impl.lobby.tooltips.booster_tooltip.BoosterTooltipModel.setBooster

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, value)

**Attributes and Metadata (JSON):**

{
  "owner_class": "last_stand.gui.impl.lobby.tooltips.booster_tooltip.BoosterTooltipModel"
}

**Additional Topics:** Battle Modes and Scenarios, User Interface

### last_stand.gui.impl.lobby.tooltips.booster_tooltip.BoosterTooltipView

- Type: class
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "attribute_count": 12, 
  "attribute_names": [
    "_abc_cache", 
    "_abc_negative_cache", 
    "_abc_negative_cache_version", 
    "_abc_registry", 
    "_onLoading", 
    "eventsCache", 
    "viewModel"
  ], 
  "bases": [
    "gui.impl.pub.view_impl.ViewImpl"
  ]
}

**Additional Topics:** User Interface

### last_stand.gui.impl.lobby.tooltips.booster_tooltip.BoosterTooltipView._onLoading

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, *args, **kwargs)

**Attributes and Metadata (JSON):**

{
  "owner_class": "last_stand.gui.impl.lobby.tooltips.booster_tooltip.BoosterTooltipView"
}

**Additional Topics:** User Interface

### last_stand.gui.impl.lobby.tooltips.booster_tooltip.BoosterTooltipView.viewModel

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "last_stand.gui.impl.lobby.tooltips.booster_tooltip.BoosterTooltipView"
}

**Additional Topics:** User Interface, Battle Modes and Scenarios

### last_stand.gui.impl.lobby.tooltips.booster_tooltip.BoostersSettings

- Type: class
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "attribute_count": 7, 
  "attribute_names": [
    "BONUS_NAME", 
    "TOKEN_PREFIX", 
    "TOKEN_TTL"
  ], 
  "bases": [
    "__builtin__.object"
  ]
}

**Additional Topics:** User Interface, Resources and Configuration, XML and Game Configuration

### last_stand.gui.impl.lobby.tooltips.booster_tooltip.IEventsCache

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

**Additional Topics:** Events and Handlers, User Interface

### last_stand.gui.impl.lobby.tooltips.booster_tooltip.IEventsCache.clear

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "last_stand.gui.impl.lobby.tooltips.booster_tooltip.IEventsCache"
}

**Additional Topics:** Events and Handlers, User Interface

### last_stand.gui.impl.lobby.tooltips.booster_tooltip.IEventsCache.dailyQuests

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "last_stand.gui.impl.lobby.tooltips.booster_tooltip.IEventsCache"
}

**Additional Topics:** Events and Handlers, User Interface, Missions and Objectives

### last_stand.gui.impl.lobby.tooltips.booster_tooltip.IEventsCache.fini

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "last_stand.gui.impl.lobby.tooltips.booster_tooltip.IEventsCache"
}

**Additional Topics:** Events and Handlers, User Interface

### last_stand.gui.impl.lobby.tooltips.booster_tooltip.IEventsCache.getActionEntities

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "last_stand.gui.impl.lobby.tooltips.booster_tooltip.IEventsCache"
}

**Additional Topics:** Events and Handlers, User Interface

### last_stand.gui.impl.lobby.tooltips.booster_tooltip.IEventsCache.getActions

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "last_stand.gui.impl.lobby.tooltips.booster_tooltip.IEventsCache"
}

**Additional Topics:** Events and Handlers, User Interface

### last_stand.gui.impl.lobby.tooltips.booster_tooltip.IEventsCache.getActiveQuests

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "last_stand.gui.impl.lobby.tooltips.booster_tooltip.IEventsCache"
}

**Additional Topics:** Events and Handlers, User Interface, Missions and Objectives

### last_stand.gui.impl.lobby.tooltips.booster_tooltip.IEventsCache.getAdvisableQuests

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "last_stand.gui.impl.lobby.tooltips.booster_tooltip.IEventsCache"
}

**Additional Topics:** Events and Handlers, User Interface, Missions and Objectives

### last_stand.gui.impl.lobby.tooltips.booster_tooltip.IEventsCache.getAffectedAction

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, item)

**Attributes and Metadata (JSON):**

{
  "owner_class": "last_stand.gui.impl.lobby.tooltips.booster_tooltip.IEventsCache"
}

**Additional Topics:** Events and Handlers, User Interface

### last_stand.gui.impl.lobby.tooltips.booster_tooltip.IEventsCache.getAllEvents

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "last_stand.gui.impl.lobby.tooltips.booster_tooltip.IEventsCache"
}

**Additional Topics:** Events and Handlers, User Interface

### last_stand.gui.impl.lobby.tooltips.booster_tooltip.IEventsCache.getAllQuests

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "last_stand.gui.impl.lobby.tooltips.booster_tooltip.IEventsCache"
}

**Additional Topics:** Events and Handlers, User Interface, Missions and Objectives

### last_stand.gui.impl.lobby.tooltips.booster_tooltip.IEventsCache.getAnnouncedActions

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "last_stand.gui.impl.lobby.tooltips.booster_tooltip.IEventsCache"
}

**Additional Topics:** Events and Handlers, User Interface

### last_stand.gui.impl.lobby.tooltips.booster_tooltip.IEventsCache.getBalancedSquadBounds

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "last_stand.gui.impl.lobby.tooltips.booster_tooltip.IEventsCache"
}

**Additional Topics:** Events and Handlers, User Interface

### last_stand.gui.impl.lobby.tooltips.booster_tooltip.IEventsCache.getBattleQuests

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "last_stand.gui.impl.lobby.tooltips.booster_tooltip.IEventsCache"
}

**Additional Topics:** Battle Logic, Events and Handlers, User Interface, Missions and Objectives

### last_stand.gui.impl.lobby.tooltips.booster_tooltip.IEventsCache.getBoosterAction

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "last_stand.gui.impl.lobby.tooltips.booster_tooltip.IEventsCache"
}

**Additional Topics:** Events and Handlers, User Interface

### last_stand.gui.impl.lobby.tooltips.booster_tooltip.IEventsCache.getCompensation

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, tokenID)

**Attributes and Metadata (JSON):**

{
  "owner_class": "last_stand.gui.impl.lobby.tooltips.booster_tooltip.IEventsCache"
}

**Additional Topics:** Events and Handlers, User Interface

### last_stand.gui.impl.lobby.tooltips.booster_tooltip.IEventsCache.getCurrentEvents

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "last_stand.gui.impl.lobby.tooltips.booster_tooltip.IEventsCache"
}

**Additional Topics:** Events and Handlers, User Interface

### last_stand.gui.impl.lobby.tooltips.booster_tooltip.IEventsCache.getDailyEpicQuest

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "last_stand.gui.impl.lobby.tooltips.booster_tooltip.IEventsCache"
}

**Additional Topics:** Events and Handlers, User Interface, Missions and Objectives

### last_stand.gui.impl.lobby.tooltips.booster_tooltip.IEventsCache.getDailyQuests

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "last_stand.gui.impl.lobby.tooltips.booster_tooltip.IEventsCache"
}

**Additional Topics:** Events and Handlers, User Interface, Missions and Objectives

### last_stand.gui.impl.lobby.tooltips.booster_tooltip.IEventsCache.getEconomicsAction

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, name)

**Attributes and Metadata (JSON):**

{
  "owner_class": "last_stand.gui.impl.lobby.tooltips.booster_tooltip.IEventsCache"
}

**Additional Topics:** Events and Handlers, User Interface

### last_stand.gui.impl.lobby.tooltips.booster_tooltip.IEventsCache.getEvents

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "last_stand.gui.impl.lobby.tooltips.booster_tooltip.IEventsCache"
}

**Additional Topics:** Events and Handlers, User Interface

### last_stand.gui.impl.lobby.tooltips.booster_tooltip.IEventsCache.getFutureEvents

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "last_stand.gui.impl.lobby.tooltips.booster_tooltip.IEventsCache"
}

**Additional Topics:** Events and Handlers, User Interface

### last_stand.gui.impl.lobby.tooltips.booster_tooltip.IEventsCache.getGroups

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "last_stand.gui.impl.lobby.tooltips.booster_tooltip.IEventsCache"
}

**Additional Topics:** Events and Handlers, User Interface

### last_stand.gui.impl.lobby.tooltips.booster_tooltip.IEventsCache.getHiddenQuests

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "last_stand.gui.impl.lobby.tooltips.booster_tooltip.IEventsCache"
}

**Additional Topics:** Events and Handlers, User Interface, Missions and Objectives

### last_stand.gui.impl.lobby.tooltips.booster_tooltip.IEventsCache.getItemAction

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "last_stand.gui.impl.lobby.tooltips.booster_tooltip.IEventsCache"
}

**Additional Topics:** Events and Handlers, User Interface

### last_stand.gui.impl.lobby.tooltips.booster_tooltip.IEventsCache.getLobbyHeaderTabCounter

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "last_stand.gui.impl.lobby.tooltips.booster_tooltip.IEventsCache"
}

**Additional Topics:** Statistics and Analytics, Events and Handlers, User Interface

### last_stand.gui.impl.lobby.tooltips.booster_tooltip.IEventsCache.getLockedPersonalMissions

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "last_stand.gui.impl.lobby.tooltips.booster_tooltip.IEventsCache"
}

**Additional Topics:** Missions and Objectives, Events and Handlers, User Interface

### last_stand.gui.impl.lobby.tooltips.booster_tooltip.IEventsCache.getLockedQuestTypes

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, branch)

**Attributes and Metadata (JSON):**

{
  "owner_class": "last_stand.gui.impl.lobby.tooltips.booster_tooltip.IEventsCache"
}

**Additional Topics:** Events and Handlers, User Interface, Missions and Objectives

### last_stand.gui.impl.lobby.tooltips.booster_tooltip.IEventsCache.getMotiveQuests

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "last_stand.gui.impl.lobby.tooltips.booster_tooltip.IEventsCache"
}

**Additional Topics:** Events and Handlers, User Interface, Missions and Objectives

### last_stand.gui.impl.lobby.tooltips.booster_tooltip.IEventsCache.getPersonalMissions

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "last_stand.gui.impl.lobby.tooltips.booster_tooltip.IEventsCache"
}

**Additional Topics:** Missions and Objectives, Events and Handlers, User Interface

### last_stand.gui.impl.lobby.tooltips.booster_tooltip.IEventsCache.getPremiumQuests

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "last_stand.gui.impl.lobby.tooltips.booster_tooltip.IEventsCache"
}

**Additional Topics:** Events and Handlers, User Interface, Missions and Objectives, Store and Purchases

### last_stand.gui.impl.lobby.tooltips.booster_tooltip.IEventsCache.getProgressiveReward

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "last_stand.gui.impl.lobby.tooltips.booster_tooltip.IEventsCache"
}

**Additional Topics:** Events and Handlers, User Interface, Progression and Economy

### last_stand.gui.impl.lobby.tooltips.booster_tooltip.IEventsCache.getQuestByID

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, qID)

**Attributes and Metadata (JSON):**

{
  "owner_class": "last_stand.gui.impl.lobby.tooltips.booster_tooltip.IEventsCache"
}

**Additional Topics:** Events and Handlers, User Interface, Missions and Objectives

### last_stand.gui.impl.lobby.tooltips.booster_tooltip.IEventsCache.getQuests

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "last_stand.gui.impl.lobby.tooltips.booster_tooltip.IEventsCache"
}

**Additional Topics:** Events and Handlers, User Interface, Missions and Objectives

### last_stand.gui.impl.lobby.tooltips.booster_tooltip.IEventsCache.getQuestsByIDs

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, qIDs)

**Attributes and Metadata (JSON):**

{
  "owner_class": "last_stand.gui.impl.lobby.tooltips.booster_tooltip.IEventsCache"
}

**Additional Topics:** Events and Handlers, User Interface, Missions and Objectives

### last_stand.gui.impl.lobby.tooltips.booster_tooltip.IEventsCache.getQuestsByTokenBonus

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, token)

**Attributes and Metadata (JSON):**

{
  "owner_class": "last_stand.gui.impl.lobby.tooltips.booster_tooltip.IEventsCache"
}

**Additional Topics:** Events and Handlers, User Interface, Missions and Objectives

### last_stand.gui.impl.lobby.tooltips.booster_tooltip.IEventsCache.getQuestsByTokenRequirement

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, token)

**Attributes and Metadata (JSON):**

{
  "owner_class": "last_stand.gui.impl.lobby.tooltips.booster_tooltip.IEventsCache"
}

**Additional Topics:** Events and Handlers, User Interface, Missions and Objectives

### last_stand.gui.impl.lobby.tooltips.booster_tooltip.IEventsCache.getQuestsDossierBonuses

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "last_stand.gui.impl.lobby.tooltips.booster_tooltip.IEventsCache"
}

**Additional Topics:** Events and Handlers, User Interface, Missions and Objectives

### last_stand.gui.impl.lobby.tooltips.booster_tooltip.IEventsCache.getRankedQuests

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "last_stand.gui.impl.lobby.tooltips.booster_tooltip.IEventsCache"
}

**Additional Topics:** Battle Modes and Scenarios, Events and Handlers, User Interface, Missions and Objectives

### last_stand.gui.impl.lobby.tooltips.booster_tooltip.IEventsCache.getRentAction

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, item, rentPackage)

**Attributes and Metadata (JSON):**

{
  "owner_class": "last_stand.gui.impl.lobby.tooltips.booster_tooltip.IEventsCache"
}

**Additional Topics:** Events and Handlers, User Interface

### last_stand.gui.impl.lobby.tooltips.booster_tooltip.IEventsCache.getSquadBonusLevelDistance

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "last_stand.gui.impl.lobby.tooltips.booster_tooltip.IEventsCache"
}

**Additional Topics:** Events and Handlers, User Interface

### last_stand.gui.impl.lobby.tooltips.booster_tooltip.IEventsCache.getSquadPenaltyLevelDistance

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "last_stand.gui.impl.lobby.tooltips.booster_tooltip.IEventsCache"
}

**Additional Topics:** Events and Handlers, User Interface

### last_stand.gui.impl.lobby.tooltips.booster_tooltip.IEventsCache.getSquadXPFactor

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "last_stand.gui.impl.lobby.tooltips.booster_tooltip.IEventsCache"
}

**Additional Topics:** Events and Handlers, User Interface

### last_stand.gui.impl.lobby.tooltips.booster_tooltip.IEventsCache.getSquadZeroBonuses

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "last_stand.gui.impl.lobby.tooltips.booster_tooltip.IEventsCache"
}

**Additional Topics:** Events and Handlers, User Interface

### last_stand.gui.impl.lobby.tooltips.booster_tooltip.IEventsCache.getUngroupedBasicQuestByID

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, qID)

**Attributes and Metadata (JSON):**

{
  "owner_class": "last_stand.gui.impl.lobby.tooltips.booster_tooltip.IEventsCache"
}

**Additional Topics:** Events and Handlers, User Interface, Missions and Objectives

### last_stand.gui.impl.lobby.tooltips.booster_tooltip.IEventsCache.getWeeklyQuests

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "last_stand.gui.impl.lobby.tooltips.booster_tooltip.IEventsCache"
}

**Additional Topics:** Events and Handlers, User Interface, Missions and Objectives

### last_stand.gui.impl.lobby.tooltips.booster_tooltip.IEventsCache.hasQuestDelayedRewards

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, questID)

**Attributes and Metadata (JSON):**

{
  "owner_class": "last_stand.gui.impl.lobby.tooltips.booster_tooltip.IEventsCache"
}

**Additional Topics:** Events and Handlers, User Interface, Missions and Objectives, Progression and Economy

### last_stand.gui.impl.lobby.tooltips.booster_tooltip.IEventsCache.init

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "last_stand.gui.impl.lobby.tooltips.booster_tooltip.IEventsCache"
}

**Additional Topics:** Events and Handlers, User Interface

### last_stand.gui.impl.lobby.tooltips.booster_tooltip.IEventsCache.isBalancedSquadEnabled

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "last_stand.gui.impl.lobby.tooltips.booster_tooltip.IEventsCache"
}

**Additional Topics:** Events and Handlers, User Interface

### last_stand.gui.impl.lobby.tooltips.booster_tooltip.IEventsCache.isSquadXpFactorsEnabled

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "last_stand.gui.impl.lobby.tooltips.booster_tooltip.IEventsCache"
}

**Additional Topics:** Events and Handlers, User Interface

### last_stand.gui.impl.lobby.tooltips.booster_tooltip.IEventsCache.isStarted

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "last_stand.gui.impl.lobby.tooltips.booster_tooltip.IEventsCache"
}

**Additional Topics:** Events and Handlers, User Interface

### last_stand.gui.impl.lobby.tooltips.booster_tooltip.IEventsCache.prefetcher

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "last_stand.gui.impl.lobby.tooltips.booster_tooltip.IEventsCache"
}

**Additional Topics:** Events and Handlers, User Interface

### last_stand.gui.impl.lobby.tooltips.booster_tooltip.IEventsCache.questsProgress

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "last_stand.gui.impl.lobby.tooltips.booster_tooltip.IEventsCache"
}

**Additional Topics:** Events and Handlers, User Interface, Missions and Objectives

### last_stand.gui.impl.lobby.tooltips.booster_tooltip.IEventsCache.start

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "last_stand.gui.impl.lobby.tooltips.booster_tooltip.IEventsCache"
}

**Additional Topics:** Events and Handlers, User Interface

### last_stand.gui.impl.lobby.tooltips.booster_tooltip.IEventsCache.stop

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "last_stand.gui.impl.lobby.tooltips.booster_tooltip.IEventsCache"
}

**Additional Topics:** Events and Handlers, User Interface

### last_stand.gui.impl.lobby.tooltips.booster_tooltip.IEventsCache.update

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "last_stand.gui.impl.lobby.tooltips.booster_tooltip.IEventsCache"
}

**Additional Topics:** Events and Handlers, User Interface

### last_stand.gui.impl.lobby.tooltips.booster_tooltip.IEventsCache.waitForSync

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "last_stand.gui.impl.lobby.tooltips.booster_tooltip.IEventsCache"
}

**Additional Topics:** Client-Server Communication, Events and Handlers, User Interface

### last_stand.gui.impl.lobby.tooltips.booster_tooltip.R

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

**Additional Topics:** XML and Game Configuration, User Interface, Resources and Configuration

### last_stand.gui.impl.lobby.tooltips.booster_tooltip.ViewImpl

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

**Additional Topics:** User Interface

### last_stand.gui.impl.lobby.tooltips.booster_tooltip.ViewImpl._ViewImpl__createAdvancedTooltipContentWindow

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, event, parentWindow)

**Attributes and Metadata (JSON):**

{
  "owner_class": "last_stand.gui.impl.lobby.tooltips.booster_tooltip.ViewImpl"
}

**Additional Topics:** User Interface

### last_stand.gui.impl.lobby.tooltips.booster_tooltip.ViewImpl._ViewImpl__createBackportPopOverContent

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, event)

**Attributes and Metadata (JSON):**

{
  "owner_class": "last_stand.gui.impl.lobby.tooltips.booster_tooltip.ViewImpl"
}

**Additional Topics:** User Interface

### last_stand.gui.impl.lobby.tooltips.booster_tooltip.ViewImpl._ViewImpl__createSpecialTooltipContentWindow

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, event, parentWindow)

**Attributes and Metadata (JSON):**

{
  "owner_class": "last_stand.gui.impl.lobby.tooltips.booster_tooltip.ViewImpl"
}

**Additional Topics:** User Interface

### last_stand.gui.impl.lobby.tooltips.booster_tooltip.ViewImpl._finalize

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "last_stand.gui.impl.lobby.tooltips.booster_tooltip.ViewImpl"
}

**Additional Topics:** User Interface

### last_stand.gui.impl.lobby.tooltips.booster_tooltip.ViewImpl._getPopOverLayer

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "last_stand.gui.impl.lobby.tooltips.booster_tooltip.ViewImpl"
}

**Additional Topics:** User Interface

### last_stand.gui.impl.lobby.tooltips.booster_tooltip.ViewImpl._onLoading

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, *args, **kwargs)

**Attributes and Metadata (JSON):**

{
  "owner_class": "last_stand.gui.impl.lobby.tooltips.booster_tooltip.ViewImpl"
}

**Additional Topics:** User Interface

### last_stand.gui.impl.lobby.tooltips.booster_tooltip.ViewImpl.createContextMenu

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, event)

**Attributes and Metadata (JSON):**

{
  "owner_class": "last_stand.gui.impl.lobby.tooltips.booster_tooltip.ViewImpl"
}

**Additional Topics:** User Interface, Localization and Text

### last_stand.gui.impl.lobby.tooltips.booster_tooltip.ViewImpl.createContextMenuContent

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, event)

**Attributes and Metadata (JSON):**

{
  "owner_class": "last_stand.gui.impl.lobby.tooltips.booster_tooltip.ViewImpl"
}

**Additional Topics:** User Interface, Localization and Text

### last_stand.gui.impl.lobby.tooltips.booster_tooltip.ViewImpl.createPopOver

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, event)

**Attributes and Metadata (JSON):**

{
  "owner_class": "last_stand.gui.impl.lobby.tooltips.booster_tooltip.ViewImpl"
}

**Additional Topics:** User Interface

### last_stand.gui.impl.lobby.tooltips.booster_tooltip.ViewImpl.createPopOverContent

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, event)

**Attributes and Metadata (JSON):**

{
  "owner_class": "last_stand.gui.impl.lobby.tooltips.booster_tooltip.ViewImpl"
}

**Additional Topics:** User Interface

### last_stand.gui.impl.lobby.tooltips.booster_tooltip.ViewImpl.createToolTip

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, event)

**Attributes and Metadata (JSON):**

{
  "owner_class": "last_stand.gui.impl.lobby.tooltips.booster_tooltip.ViewImpl"
}

**Additional Topics:** User Interface

### last_stand.gui.impl.lobby.tooltips.booster_tooltip.ViewImpl.createToolTipContent

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, event, contentID)

**Attributes and Metadata (JSON):**

{
  "owner_class": "last_stand.gui.impl.lobby.tooltips.booster_tooltip.ViewImpl"
}

**Additional Topics:** User Interface

### last_stand.gui.impl.lobby.tooltips.booster_tooltip.ViewImpl.prepareBackportPopOverArgs

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, args)

**Attributes and Metadata (JSON):**

{
  "owner_class": "last_stand.gui.impl.lobby.tooltips.booster_tooltip.ViewImpl"
}

**Additional Topics:** User Interface

### last_stand.gui.impl.lobby.tooltips.booster_tooltip.ViewImpl.prepareBackportTooltipArgs

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, args)

**Attributes and Metadata (JSON):**

{
  "owner_class": "last_stand.gui.impl.lobby.tooltips.booster_tooltip.ViewImpl"
}

**Additional Topics:** User Interface

### last_stand.gui.impl.lobby.tooltips.booster_tooltip.ViewSettings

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

**Additional Topics:** User Interface, Resources and Configuration, XML and Game Configuration

### last_stand.gui.impl.lobby.tooltips.booster_tooltip.ViewSettings.clear

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "last_stand.gui.impl.lobby.tooltips.booster_tooltip.ViewSettings"
}

**Additional Topics:** User Interface, Resources and Configuration, XML and Game Configuration

### last_stand.gui.impl.lobby.tooltips.booster_tooltip.ViewSettings.flags

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": true, 
  "owner_class": "last_stand.gui.impl.lobby.tooltips.booster_tooltip.ViewSettings"
}

**Additional Topics:** User Interface, Resources and Configuration, XML and Game Configuration

### last_stand.gui.impl.lobby.tooltips.booster_tooltip.ViewSettings.layoutID

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": true, 
  "owner_class": "last_stand.gui.impl.lobby.tooltips.booster_tooltip.ViewSettings"
}

**Additional Topics:** User Interface, Resources and Configuration, XML and Game Configuration

### last_stand.gui.impl.lobby.tooltips.booster_tooltip.ViewSettings.model

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": true, 
  "owner_class": "last_stand.gui.impl.lobby.tooltips.booster_tooltip.ViewSettings"
}

**Additional Topics:** User Interface, Battle Modes and Scenarios, Resources and Configuration, XML and Game Configuration

### last_stand.gui.impl.lobby.tooltips.booster_tooltip.ViewSettings.proxy

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "last_stand.gui.impl.lobby.tooltips.booster_tooltip.ViewSettings"
}

**Additional Topics:** User Interface, Resources and Configuration, XML and Game Configuration

### last_stand.gui.impl.lobby.tooltips.booster_tooltip.ViewSettings.sharedLayoutID

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": true, 
  "owner_class": "last_stand.gui.impl.lobby.tooltips.booster_tooltip.ViewSettings"
}

**Additional Topics:** User Interface, Resources and Configuration, XML and Game Configuration

### last_stand.gui.impl.lobby.tooltips.booster_tooltip.getBoosterFactorsParam

- Type: function
- Evidence Levels: CONFIRMED
- Signature: (*args, **kwargs)

**Attributes and Metadata (JSON):**

{
  "callable": true
}

**Additional Topics:** User Interface

## Relationships

- last_stand.gui.impl.lobby.tooltips.booster_tooltip.BoosterTooltipView - **INHERITS** -> gui.impl.pub.view_impl.ViewImpl (Runtime class __bases__)
- last_stand.gui.impl.lobby.tooltips.booster_tooltip.BoosterTooltipView - **DECLARES_METHOD** -> last_stand.gui.impl.lobby.tooltips.booster_tooltip.BoosterTooltipView._onLoading (Runtime class dictionary)
- last_stand.gui.impl.lobby.tooltips.booster_tooltip.BoosterTooltipView - **DECLARES_PROPERTY** -> last_stand.gui.impl.lobby.tooltips.booster_tooltip.BoosterTooltipView.viewModel (Runtime property descriptor)
- last_stand.gui.impl.lobby.tooltips.booster_tooltip.IEventsCache - **INHERITS** -> __builtin__.object (Runtime class __bases__)
- last_stand.gui.impl.lobby.tooltips.booster_tooltip.IEventsCache - **DECLARES_PROPERTY** -> last_stand.gui.impl.lobby.tooltips.booster_tooltip.IEventsCache.dailyQuests (Runtime property descriptor)
- last_stand.gui.impl.lobby.tooltips.booster_tooltip.IEventsCache - **DECLARES_METHOD** -> last_stand.gui.impl.lobby.tooltips.booster_tooltip.IEventsCache.getSquadXPFactor (Runtime class dictionary)
- last_stand.gui.impl.lobby.tooltips.booster_tooltip.IEventsCache - **DECLARES_METHOD** -> last_stand.gui.impl.lobby.tooltips.booster_tooltip.IEventsCache.getGroups (Runtime class dictionary)
- last_stand.gui.impl.lobby.tooltips.booster_tooltip.IEventsCache - **DECLARES_PROPERTY** -> last_stand.gui.impl.lobby.tooltips.booster_tooltip.IEventsCache.prefetcher (Runtime property descriptor)
- last_stand.gui.impl.lobby.tooltips.booster_tooltip.IEventsCache - **DECLARES_METHOD** -> last_stand.gui.impl.lobby.tooltips.booster_tooltip.IEventsCache.fini (Runtime class dictionary)
- last_stand.gui.impl.lobby.tooltips.booster_tooltip.IEventsCache - **DECLARES_METHOD** -> last_stand.gui.impl.lobby.tooltips.booster_tooltip.IEventsCache.getAnnouncedActions (Runtime class dictionary)
- last_stand.gui.impl.lobby.tooltips.booster_tooltip.IEventsCache - **DECLARES_METHOD** -> last_stand.gui.impl.lobby.tooltips.booster_tooltip.IEventsCache.getActiveQuests (Runtime class dictionary)
- last_stand.gui.impl.lobby.tooltips.booster_tooltip.IEventsCache - **DECLARES_METHOD** -> last_stand.gui.impl.lobby.tooltips.booster_tooltip.IEventsCache.getAllQuests (Runtime class dictionary)
- last_stand.gui.impl.lobby.tooltips.booster_tooltip.IEventsCache - **DECLARES_PROPERTY** -> last_stand.gui.impl.lobby.tooltips.booster_tooltip.IEventsCache.questsProgress (Runtime property descriptor)
- last_stand.gui.impl.lobby.tooltips.booster_tooltip.IEventsCache - **DECLARES_METHOD** -> last_stand.gui.impl.lobby.tooltips.booster_tooltip.IEventsCache.getCompensation (Runtime class dictionary)
- last_stand.gui.impl.lobby.tooltips.booster_tooltip.IEventsCache - **DECLARES_METHOD** -> last_stand.gui.impl.lobby.tooltips.booster_tooltip.IEventsCache.getQuestsByIDs (Runtime class dictionary)
- last_stand.gui.impl.lobby.tooltips.booster_tooltip.IEventsCache - **DECLARES_METHOD** -> last_stand.gui.impl.lobby.tooltips.booster_tooltip.IEventsCache.getLobbyHeaderTabCounter (Runtime class dictionary)
- last_stand.gui.impl.lobby.tooltips.booster_tooltip.IEventsCache - **DECLARES_METHOD** -> last_stand.gui.impl.lobby.tooltips.booster_tooltip.IEventsCache.isBalancedSquadEnabled (Runtime class dictionary)
- last_stand.gui.impl.lobby.tooltips.booster_tooltip.IEventsCache - **DECLARES_METHOD** -> last_stand.gui.impl.lobby.tooltips.booster_tooltip.IEventsCache.getBattleQuests (Runtime class dictionary)
- last_stand.gui.impl.lobby.tooltips.booster_tooltip.IEventsCache - **DECLARES_METHOD** -> last_stand.gui.impl.lobby.tooltips.booster_tooltip.IEventsCache.getQuestsByTokenRequirement (Runtime class dictionary)
- last_stand.gui.impl.lobby.tooltips.booster_tooltip.IEventsCache - **DECLARES_PROPERTY** -> last_stand.gui.impl.lobby.tooltips.booster_tooltip.IEventsCache.isStarted (Runtime property descriptor)
- last_stand.gui.impl.lobby.tooltips.booster_tooltip.IEventsCache - **DECLARES_METHOD** -> last_stand.gui.impl.lobby.tooltips.booster_tooltip.IEventsCache.getCurrentEvents (Runtime class dictionary)
- last_stand.gui.impl.lobby.tooltips.booster_tooltip.IEventsCache - **DECLARES_METHOD** -> last_stand.gui.impl.lobby.tooltips.booster_tooltip.IEventsCache.start (Runtime class dictionary)
- last_stand.gui.impl.lobby.tooltips.booster_tooltip.IEventsCache - **DECLARES_METHOD** -> last_stand.gui.impl.lobby.tooltips.booster_tooltip.IEventsCache.isSquadXpFactorsEnabled (Runtime class dictionary)
- last_stand.gui.impl.lobby.tooltips.booster_tooltip.IEventsCache - **DECLARES_METHOD** -> last_stand.gui.impl.lobby.tooltips.booster_tooltip.IEventsCache.getQuests (Runtime class dictionary)
- last_stand.gui.impl.lobby.tooltips.booster_tooltip.IEventsCache - **DECLARES_METHOD** -> last_stand.gui.impl.lobby.tooltips.booster_tooltip.IEventsCache.getPremiumQuests (Runtime class dictionary)
- last_stand.gui.impl.lobby.tooltips.booster_tooltip.IEventsCache - **DECLARES_METHOD** -> last_stand.gui.impl.lobby.tooltips.booster_tooltip.IEventsCache.getMotiveQuests (Runtime class dictionary)
- last_stand.gui.impl.lobby.tooltips.booster_tooltip.IEventsCache - **DECLARES_METHOD** -> last_stand.gui.impl.lobby.tooltips.booster_tooltip.IEventsCache.getDailyQuests (Runtime class dictionary)
- last_stand.gui.impl.lobby.tooltips.booster_tooltip.IEventsCache - **DECLARES_PROPERTY** -> last_stand.gui.impl.lobby.tooltips.booster_tooltip.IEventsCache.waitForSync (Runtime property descriptor)
- last_stand.gui.impl.lobby.tooltips.booster_tooltip.IEventsCache - **DECLARES_METHOD** -> last_stand.gui.impl.lobby.tooltips.booster_tooltip.IEventsCache.stop (Runtime class dictionary)
- last_stand.gui.impl.lobby.tooltips.booster_tooltip.IEventsCache - **DECLARES_METHOD** -> last_stand.gui.impl.lobby.tooltips.booster_tooltip.IEventsCache.getLockedPersonalMissions (Runtime class dictionary)
- last_stand.gui.impl.lobby.tooltips.booster_tooltip.IEventsCache - **DECLARES_METHOD** -> last_stand.gui.impl.lobby.tooltips.booster_tooltip.IEventsCache.getUngroupedBasicQuestByID (Runtime class dictionary)
- last_stand.gui.impl.lobby.tooltips.booster_tooltip.IEventsCache - **DECLARES_METHOD** -> last_stand.gui.impl.lobby.tooltips.booster_tooltip.IEventsCache.getActionEntities (Runtime class dictionary)
- last_stand.gui.impl.lobby.tooltips.booster_tooltip.IEventsCache - **DECLARES_METHOD** -> last_stand.gui.impl.lobby.tooltips.booster_tooltip.IEventsCache.getRankedQuests (Runtime class dictionary)
- last_stand.gui.impl.lobby.tooltips.booster_tooltip.IEventsCache - **DECLARES_METHOD** -> last_stand.gui.impl.lobby.tooltips.booster_tooltip.IEventsCache.init (Runtime class dictionary)
- last_stand.gui.impl.lobby.tooltips.booster_tooltip.IEventsCache - **DECLARES_METHOD** -> last_stand.gui.impl.lobby.tooltips.booster_tooltip.IEventsCache.getAllEvents (Runtime class dictionary)
- last_stand.gui.impl.lobby.tooltips.booster_tooltip.IEventsCache - **DECLARES_METHOD** -> last_stand.gui.impl.lobby.tooltips.booster_tooltip.IEventsCache.getWeeklyQuests (Runtime class dictionary)
- last_stand.gui.impl.lobby.tooltips.booster_tooltip.IEventsCache - **DECLARES_METHOD** -> last_stand.gui.impl.lobby.tooltips.booster_tooltip.IEventsCache.clear (Runtime class dictionary)
- last_stand.gui.impl.lobby.tooltips.booster_tooltip.IEventsCache - **DECLARES_METHOD** -> last_stand.gui.impl.lobby.tooltips.booster_tooltip.IEventsCache.getHiddenQuests (Runtime class dictionary)
- last_stand.gui.impl.lobby.tooltips.booster_tooltip.IEventsCache - **DECLARES_METHOD** -> last_stand.gui.impl.lobby.tooltips.booster_tooltip.IEventsCache.getQuestByID (Runtime class dictionary)
- last_stand.gui.impl.lobby.tooltips.booster_tooltip.IEventsCache - **DECLARES_METHOD** -> last_stand.gui.impl.lobby.tooltips.booster_tooltip.IEventsCache.getAffectedAction (Runtime class dictionary)
- last_stand.gui.impl.lobby.tooltips.booster_tooltip.IEventsCache - **DECLARES_METHOD** -> last_stand.gui.impl.lobby.tooltips.booster_tooltip.IEventsCache.getSquadBonusLevelDistance (Runtime class dictionary)
- last_stand.gui.impl.lobby.tooltips.booster_tooltip.IEventsCache - **DECLARES_METHOD** -> last_stand.gui.impl.lobby.tooltips.booster_tooltip.IEventsCache.getProgressiveReward (Runtime class dictionary)
- last_stand.gui.impl.lobby.tooltips.booster_tooltip.IEventsCache - **DECLARES_METHOD** -> last_stand.gui.impl.lobby.tooltips.booster_tooltip.IEventsCache.getRentAction (Runtime class dictionary)
- last_stand.gui.impl.lobby.tooltips.booster_tooltip.IEventsCache - **DECLARES_METHOD** -> last_stand.gui.impl.lobby.tooltips.booster_tooltip.IEventsCache.getEvents (Runtime class dictionary)
- last_stand.gui.impl.lobby.tooltips.booster_tooltip.IEventsCache - **DECLARES_METHOD** -> last_stand.gui.impl.lobby.tooltips.booster_tooltip.IEventsCache.getEconomicsAction (Runtime class dictionary)
- last_stand.gui.impl.lobby.tooltips.booster_tooltip.IEventsCache - **DECLARES_METHOD** -> last_stand.gui.impl.lobby.tooltips.booster_tooltip.IEventsCache.getLockedQuestTypes (Runtime class dictionary)
- last_stand.gui.impl.lobby.tooltips.booster_tooltip.IEventsCache - **DECLARES_METHOD** -> last_stand.gui.impl.lobby.tooltips.booster_tooltip.IEventsCache.hasQuestDelayedRewards (Runtime class dictionary)
- last_stand.gui.impl.lobby.tooltips.booster_tooltip.IEventsCache - **DECLARES_METHOD** -> last_stand.gui.impl.lobby.tooltips.booster_tooltip.IEventsCache.getActions (Runtime class dictionary)
- last_stand.gui.impl.lobby.tooltips.booster_tooltip.IEventsCache - **DECLARES_METHOD** -> last_stand.gui.impl.lobby.tooltips.booster_tooltip.IEventsCache.getSquadZeroBonuses (Runtime class dictionary)
- last_stand.gui.impl.lobby.tooltips.booster_tooltip.IEventsCache - **DECLARES_METHOD** -> last_stand.gui.impl.lobby.tooltips.booster_tooltip.IEventsCache.getBalancedSquadBounds (Runtime class dictionary)
- last_stand.gui.impl.lobby.tooltips.booster_tooltip.IEventsCache - **DECLARES_METHOD** -> last_stand.gui.impl.lobby.tooltips.booster_tooltip.IEventsCache.update (Runtime class dictionary)
- last_stand.gui.impl.lobby.tooltips.booster_tooltip.IEventsCache - **DECLARES_METHOD** -> last_stand.gui.impl.lobby.tooltips.booster_tooltip.IEventsCache.getAdvisableQuests (Runtime class dictionary)
- last_stand.gui.impl.lobby.tooltips.booster_tooltip.IEventsCache - **DECLARES_METHOD** -> last_stand.gui.impl.lobby.tooltips.booster_tooltip.IEventsCache.getPersonalMissions (Runtime class dictionary)
- last_stand.gui.impl.lobby.tooltips.booster_tooltip.IEventsCache - **DECLARES_METHOD** -> last_stand.gui.impl.lobby.tooltips.booster_tooltip.IEventsCache.getQuestsByTokenBonus (Runtime class dictionary)
- last_stand.gui.impl.lobby.tooltips.booster_tooltip.IEventsCache - **DECLARES_METHOD** -> last_stand.gui.impl.lobby.tooltips.booster_tooltip.IEventsCache.getItemAction (Runtime class dictionary)
- last_stand.gui.impl.lobby.tooltips.booster_tooltip.IEventsCache - **DECLARES_METHOD** -> last_stand.gui.impl.lobby.tooltips.booster_tooltip.IEventsCache.getBoosterAction (Runtime class dictionary)
- last_stand.gui.impl.lobby.tooltips.booster_tooltip.IEventsCache - **DECLARES_METHOD** -> last_stand.gui.impl.lobby.tooltips.booster_tooltip.IEventsCache.getDailyEpicQuest (Runtime class dictionary)
- last_stand.gui.impl.lobby.tooltips.booster_tooltip.IEventsCache - **DECLARES_METHOD** -> last_stand.gui.impl.lobby.tooltips.booster_tooltip.IEventsCache.getSquadPenaltyLevelDistance (Runtime class dictionary)
- last_stand.gui.impl.lobby.tooltips.booster_tooltip.IEventsCache - **DECLARES_METHOD** -> last_stand.gui.impl.lobby.tooltips.booster_tooltip.IEventsCache.getQuestsDossierBonuses (Runtime class dictionary)
- last_stand.gui.impl.lobby.tooltips.booster_tooltip.IEventsCache - **DECLARES_METHOD** -> last_stand.gui.impl.lobby.tooltips.booster_tooltip.IEventsCache.getFutureEvents (Runtime class dictionary)
- last_stand.gui.impl.lobby.tooltips.booster_tooltip.BoosterTooltipModel - **INHERITS** -> frameworks.wulf.view.view_model.ViewModel (Runtime class __bases__)
- last_stand.gui.impl.lobby.tooltips.booster_tooltip.BoosterTooltipModel - **DECLARES_METHOD** -> last_stand.gui.impl.lobby.tooltips.booster_tooltip.BoosterTooltipModel.setBody (Runtime class dictionary)
- last_stand.gui.impl.lobby.tooltips.booster_tooltip.BoosterTooltipModel - **DECLARES_METHOD** -> last_stand.gui.impl.lobby.tooltips.booster_tooltip.BoosterTooltipModel.getActivated (Runtime class dictionary)
- last_stand.gui.impl.lobby.tooltips.booster_tooltip.BoosterTooltipModel - **DECLARES_METHOD** -> last_stand.gui.impl.lobby.tooltips.booster_tooltip.BoosterTooltipModel.setActivated (Runtime class dictionary)
- last_stand.gui.impl.lobby.tooltips.booster_tooltip.BoosterTooltipModel - **DECLARES_METHOD** -> last_stand.gui.impl.lobby.tooltips.booster_tooltip.BoosterTooltipModel._initialize (Runtime class dictionary)
- last_stand.gui.impl.lobby.tooltips.booster_tooltip.BoosterTooltipModel - **DECLARES_METHOD** -> last_stand.gui.impl.lobby.tooltips.booster_tooltip.BoosterTooltipModel.setBooster (Runtime class dictionary)
- last_stand.gui.impl.lobby.tooltips.booster_tooltip.BoosterTooltipModel - **DECLARES_METHOD** -> last_stand.gui.impl.lobby.tooltips.booster_tooltip.BoosterTooltipModel.getBooster (Runtime class dictionary)
- last_stand.gui.impl.lobby.tooltips.booster_tooltip.BoosterTooltipModel - **DECLARES_METHOD** -> last_stand.gui.impl.lobby.tooltips.booster_tooltip.BoosterTooltipModel.getBody (Runtime class dictionary)
- last_stand.gui.impl.lobby.tooltips.booster_tooltip.BoostersSettings - **INHERITS** -> __builtin__.object (Runtime class __bases__)
- last_stand.gui.impl.lobby.tooltips.booster_tooltip - **IMPORTS** -> helpers.dependency (Runtime module namespace reference)
- last_stand.gui.impl.lobby.tooltips.booster_tooltip - **IMPORTS** -> gui.impl.backport (Runtime module namespace reference)
- last_stand.gui.impl.lobby.tooltips.booster_tooltip.ViewImpl - **INHERITS** -> frameworks.wulf.view.view.View (Runtime class __bases__)
- last_stand.gui.impl.lobby.tooltips.booster_tooltip.ViewImpl - **INHERITS** -> helpers.events_handler.EventsHandler (Runtime class __bases__)
- last_stand.gui.impl.lobby.tooltips.booster_tooltip.ViewImpl - **INHERITS** -> py2to3.patched_typing.Generic (Runtime class __bases__)
- last_stand.gui.impl.lobby.tooltips.booster_tooltip.ViewImpl - **DECLARES_METHOD** -> last_stand.gui.impl.lobby.tooltips.booster_tooltip.ViewImpl._finalize (Runtime class dictionary)
- last_stand.gui.impl.lobby.tooltips.booster_tooltip.ViewImpl - **DECLARES_METHOD** -> last_stand.gui.impl.lobby.tooltips.booster_tooltip.ViewImpl._ViewImpl__createAdvancedTooltipContentWindow (Runtime class dictionary)
- last_stand.gui.impl.lobby.tooltips.booster_tooltip.ViewImpl - **DECLARES_METHOD** -> last_stand.gui.impl.lobby.tooltips.booster_tooltip.ViewImpl.prepareBackportPopOverArgs (Runtime class dictionary)
- last_stand.gui.impl.lobby.tooltips.booster_tooltip.ViewImpl - **DECLARES_METHOD** -> last_stand.gui.impl.lobby.tooltips.booster_tooltip.ViewImpl.createPopOver (Runtime class dictionary)
- last_stand.gui.impl.lobby.tooltips.booster_tooltip.ViewImpl - **DECLARES_METHOD** -> last_stand.gui.impl.lobby.tooltips.booster_tooltip.ViewImpl._ViewImpl__createSpecialTooltipContentWindow (Runtime class dictionary)
- last_stand.gui.impl.lobby.tooltips.booster_tooltip.ViewImpl - **DECLARES_METHOD** -> last_stand.gui.impl.lobby.tooltips.booster_tooltip.ViewImpl.createContextMenu (Runtime class dictionary)
- last_stand.gui.impl.lobby.tooltips.booster_tooltip.ViewImpl - **DECLARES_METHOD** -> last_stand.gui.impl.lobby.tooltips.booster_tooltip.ViewImpl.createPopOverContent (Runtime class dictionary)
- last_stand.gui.impl.lobby.tooltips.booster_tooltip.ViewImpl - **DECLARES_METHOD** -> last_stand.gui.impl.lobby.tooltips.booster_tooltip.ViewImpl.prepareBackportTooltipArgs (Runtime class dictionary)
- last_stand.gui.impl.lobby.tooltips.booster_tooltip.ViewImpl - **DECLARES_METHOD** -> last_stand.gui.impl.lobby.tooltips.booster_tooltip.ViewImpl._onLoading (Runtime class dictionary)
- last_stand.gui.impl.lobby.tooltips.booster_tooltip.ViewImpl - **DECLARES_METHOD** -> last_stand.gui.impl.lobby.tooltips.booster_tooltip.ViewImpl.createContextMenuContent (Runtime class dictionary)
- last_stand.gui.impl.lobby.tooltips.booster_tooltip.ViewImpl - **DECLARES_METHOD** -> last_stand.gui.impl.lobby.tooltips.booster_tooltip.ViewImpl.createToolTip (Runtime class dictionary)
- last_stand.gui.impl.lobby.tooltips.booster_tooltip.ViewImpl - **DECLARES_METHOD** -> last_stand.gui.impl.lobby.tooltips.booster_tooltip.ViewImpl._getPopOverLayer (Runtime class dictionary)
- last_stand.gui.impl.lobby.tooltips.booster_tooltip.ViewImpl - **DECLARES_METHOD** -> last_stand.gui.impl.lobby.tooltips.booster_tooltip.ViewImpl.createToolTipContent (Runtime class dictionary)
- last_stand.gui.impl.lobby.tooltips.booster_tooltip.ViewImpl - **DECLARES_METHOD** -> last_stand.gui.impl.lobby.tooltips.booster_tooltip.ViewImpl._ViewImpl__createBackportPopOverContent (Runtime class dictionary)
- last_stand.gui.impl.lobby.tooltips.booster_tooltip.ViewSettings - **INHERITS** -> py2to3.patched_typing.Generic (Runtime class __bases__)
- last_stand.gui.impl.lobby.tooltips.booster_tooltip.ViewSettings - **DECLARES_PROPERTY** -> last_stand.gui.impl.lobby.tooltips.booster_tooltip.ViewSettings.sharedLayoutID (Runtime property descriptor)
- last_stand.gui.impl.lobby.tooltips.booster_tooltip.ViewSettings - **DECLARES_PROPERTY** -> last_stand.gui.impl.lobby.tooltips.booster_tooltip.ViewSettings.layoutID (Runtime property descriptor)
- last_stand.gui.impl.lobby.tooltips.booster_tooltip.ViewSettings - **DECLARES_METHOD** -> last_stand.gui.impl.lobby.tooltips.booster_tooltip.ViewSettings.clear (Runtime class dictionary)
- last_stand.gui.impl.lobby.tooltips.booster_tooltip.ViewSettings - **DECLARES_PROPERTY** -> last_stand.gui.impl.lobby.tooltips.booster_tooltip.ViewSettings.flags (Runtime property descriptor)
- last_stand.gui.impl.lobby.tooltips.booster_tooltip.ViewSettings - **DECLARES_PROPERTY** -> last_stand.gui.impl.lobby.tooltips.booster_tooltip.ViewSettings.proxy (Runtime property descriptor)
- last_stand.gui.impl.lobby.tooltips.booster_tooltip.ViewSettings - **DECLARES_PROPERTY** -> last_stand.gui.impl.lobby.tooltips.booster_tooltip.ViewSettings.model (Runtime property descriptor)