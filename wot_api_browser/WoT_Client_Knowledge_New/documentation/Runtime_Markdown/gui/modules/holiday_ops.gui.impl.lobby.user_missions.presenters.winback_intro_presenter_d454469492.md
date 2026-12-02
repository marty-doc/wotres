# holiday_ops.gui.impl.lobby.user_missions.presenters.winback_intro_presenter

- **Source:** REPL
- **Source Status:** CONFIRMED
- **Topic:** User Interface
- **Identifier:** REPL://module/holiday_ops.gui.impl.lobby.user_missions.presenters.winback_intro_presenter
- **Objects:** 221
- **Updated:** 2026-12-02 11:19:38

## Objects

### holiday_ops.gui.impl.lobby.user_missions.presenters.winback_intro_presenter

- Type: module
- Evidence Levels: CONFIRMED

**Representation:**

holiday_ops/scripts/client/holiday_ops/gui/impl/lobby/user_missions/presenters/winback_intro_presenter.pyc

**Attributes and Metadata (JSON):**

{
  "attribute_count": 18, 
  "attribute_names": [
    "DAILY_QUESTS_CONFIG", 
    "HO_RANDOM_RESOURCE", 
    "IEventsCache", 
    "IHolidayOpsController", 
    "ILobbyContext", 
    "PluginPath", 
    "ViewComponent", 
    "ViewModel", 
    "WinbackIntroPresenter", 
    "absolute_import", 
    "dailyQuestsSortFunc", 
    "dependency"
  ]
}

**Additional Topics:** Equipment and Consumables, Missions and Objectives

### holiday_ops.gui.impl.lobby.user_missions.presenters.winback_intro_presenter.DAILY_QUESTS_CONFIG

- Type: constant
- Evidence Levels: CONFIRMED

**Representation:**

daily_quests_config

**Attributes and Metadata (JSON):**

{
  "value_type": "__builtin__.str"
}

**Additional Topics:** Missions and Objectives, Equipment and Consumables, Resources and Configuration

### holiday_ops.gui.impl.lobby.user_missions.presenters.winback_intro_presenter.HO_RANDOM_RESOURCE

- Type: constant
- Evidence Levels: CONFIRMED

**Representation:**

hoRandomResource

**Attributes and Metadata (JSON):**

{
  "value_type": "__builtin__.str"
}

**Additional Topics:** Equipment and Consumables, Missions and Objectives, Resources and Configuration

### holiday_ops.gui.impl.lobby.user_missions.presenters.winback_intro_presenter.IEventsCache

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

### holiday_ops.gui.impl.lobby.user_missions.presenters.winback_intro_presenter.IEventsCache.clear

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "holiday_ops.gui.impl.lobby.user_missions.presenters.winback_intro_presenter.IEventsCache"
}

**Additional Topics:** Equipment and Consumables, Events and Handlers, Missions and Objectives

### holiday_ops.gui.impl.lobby.user_missions.presenters.winback_intro_presenter.IEventsCache.dailyQuests

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "holiday_ops.gui.impl.lobby.user_missions.presenters.winback_intro_presenter.IEventsCache"
}

**Additional Topics:** Missions and Objectives, Equipment and Consumables, Events and Handlers

### holiday_ops.gui.impl.lobby.user_missions.presenters.winback_intro_presenter.IEventsCache.fini

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "holiday_ops.gui.impl.lobby.user_missions.presenters.winback_intro_presenter.IEventsCache"
}

**Additional Topics:** Equipment and Consumables, Events and Handlers, Missions and Objectives

### holiday_ops.gui.impl.lobby.user_missions.presenters.winback_intro_presenter.IEventsCache.getActionEntities

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "holiday_ops.gui.impl.lobby.user_missions.presenters.winback_intro_presenter.IEventsCache"
}

**Additional Topics:** Equipment and Consumables, Events and Handlers, Missions and Objectives

### holiday_ops.gui.impl.lobby.user_missions.presenters.winback_intro_presenter.IEventsCache.getActions

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "holiday_ops.gui.impl.lobby.user_missions.presenters.winback_intro_presenter.IEventsCache"
}

**Additional Topics:** Equipment and Consumables, Events and Handlers, Missions and Objectives

### holiday_ops.gui.impl.lobby.user_missions.presenters.winback_intro_presenter.IEventsCache.getActiveQuests

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "holiday_ops.gui.impl.lobby.user_missions.presenters.winback_intro_presenter.IEventsCache"
}

**Additional Topics:** Missions and Objectives, Equipment and Consumables, Events and Handlers

### holiday_ops.gui.impl.lobby.user_missions.presenters.winback_intro_presenter.IEventsCache.getAdvisableQuests

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "holiday_ops.gui.impl.lobby.user_missions.presenters.winback_intro_presenter.IEventsCache"
}

**Additional Topics:** Missions and Objectives, Equipment and Consumables, Events and Handlers

### holiday_ops.gui.impl.lobby.user_missions.presenters.winback_intro_presenter.IEventsCache.getAffectedAction

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, item)

**Attributes and Metadata (JSON):**

{
  "owner_class": "holiday_ops.gui.impl.lobby.user_missions.presenters.winback_intro_presenter.IEventsCache"
}

**Additional Topics:** Equipment and Consumables, Events and Handlers, Missions and Objectives

### holiday_ops.gui.impl.lobby.user_missions.presenters.winback_intro_presenter.IEventsCache.getAllEvents

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "holiday_ops.gui.impl.lobby.user_missions.presenters.winback_intro_presenter.IEventsCache"
}

**Additional Topics:** Equipment and Consumables, Events and Handlers, Missions and Objectives

### holiday_ops.gui.impl.lobby.user_missions.presenters.winback_intro_presenter.IEventsCache.getAllQuests

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "holiday_ops.gui.impl.lobby.user_missions.presenters.winback_intro_presenter.IEventsCache"
}

**Additional Topics:** Missions and Objectives, Equipment and Consumables, Events and Handlers

### holiday_ops.gui.impl.lobby.user_missions.presenters.winback_intro_presenter.IEventsCache.getAnnouncedActions

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "holiday_ops.gui.impl.lobby.user_missions.presenters.winback_intro_presenter.IEventsCache"
}

**Additional Topics:** Equipment and Consumables, Events and Handlers, Missions and Objectives

### holiday_ops.gui.impl.lobby.user_missions.presenters.winback_intro_presenter.IEventsCache.getBalancedSquadBounds

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "holiday_ops.gui.impl.lobby.user_missions.presenters.winback_intro_presenter.IEventsCache"
}

**Additional Topics:** Equipment and Consumables, Events and Handlers, Missions and Objectives

### holiday_ops.gui.impl.lobby.user_missions.presenters.winback_intro_presenter.IEventsCache.getBattleQuests

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "holiday_ops.gui.impl.lobby.user_missions.presenters.winback_intro_presenter.IEventsCache"
}

**Additional Topics:** Missions and Objectives, Battle Logic, Equipment and Consumables, Events and Handlers

### holiday_ops.gui.impl.lobby.user_missions.presenters.winback_intro_presenter.IEventsCache.getBoosterAction

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "holiday_ops.gui.impl.lobby.user_missions.presenters.winback_intro_presenter.IEventsCache"
}

**Additional Topics:** Equipment and Consumables, Events and Handlers, Missions and Objectives

### holiday_ops.gui.impl.lobby.user_missions.presenters.winback_intro_presenter.IEventsCache.getCompensation

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, tokenID)

**Attributes and Metadata (JSON):**

{
  "owner_class": "holiday_ops.gui.impl.lobby.user_missions.presenters.winback_intro_presenter.IEventsCache"
}

**Additional Topics:** Equipment and Consumables, Events and Handlers, Missions and Objectives

### holiday_ops.gui.impl.lobby.user_missions.presenters.winback_intro_presenter.IEventsCache.getCurrentEvents

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "holiday_ops.gui.impl.lobby.user_missions.presenters.winback_intro_presenter.IEventsCache"
}

**Additional Topics:** Equipment and Consumables, Events and Handlers, Missions and Objectives

### holiday_ops.gui.impl.lobby.user_missions.presenters.winback_intro_presenter.IEventsCache.getDailyEpicQuest

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "holiday_ops.gui.impl.lobby.user_missions.presenters.winback_intro_presenter.IEventsCache"
}

**Additional Topics:** Missions and Objectives, Equipment and Consumables, Events and Handlers

### holiday_ops.gui.impl.lobby.user_missions.presenters.winback_intro_presenter.IEventsCache.getDailyQuests

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "holiday_ops.gui.impl.lobby.user_missions.presenters.winback_intro_presenter.IEventsCache"
}

**Additional Topics:** Missions and Objectives, Equipment and Consumables, Events and Handlers

### holiday_ops.gui.impl.lobby.user_missions.presenters.winback_intro_presenter.IEventsCache.getEconomicsAction

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, name)

**Attributes and Metadata (JSON):**

{
  "owner_class": "holiday_ops.gui.impl.lobby.user_missions.presenters.winback_intro_presenter.IEventsCache"
}

**Additional Topics:** Equipment and Consumables, Events and Handlers, Missions and Objectives

### holiday_ops.gui.impl.lobby.user_missions.presenters.winback_intro_presenter.IEventsCache.getEvents

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "holiday_ops.gui.impl.lobby.user_missions.presenters.winback_intro_presenter.IEventsCache"
}

**Additional Topics:** Equipment and Consumables, Events and Handlers, Missions and Objectives

### holiday_ops.gui.impl.lobby.user_missions.presenters.winback_intro_presenter.IEventsCache.getFutureEvents

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "holiday_ops.gui.impl.lobby.user_missions.presenters.winback_intro_presenter.IEventsCache"
}

**Additional Topics:** Equipment and Consumables, Events and Handlers, Missions and Objectives

### holiday_ops.gui.impl.lobby.user_missions.presenters.winback_intro_presenter.IEventsCache.getGroups

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "holiday_ops.gui.impl.lobby.user_missions.presenters.winback_intro_presenter.IEventsCache"
}

**Additional Topics:** Equipment and Consumables, Events and Handlers, Missions and Objectives

### holiday_ops.gui.impl.lobby.user_missions.presenters.winback_intro_presenter.IEventsCache.getHiddenQuests

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "holiday_ops.gui.impl.lobby.user_missions.presenters.winback_intro_presenter.IEventsCache"
}

**Additional Topics:** Missions and Objectives, Equipment and Consumables, Events and Handlers

### holiday_ops.gui.impl.lobby.user_missions.presenters.winback_intro_presenter.IEventsCache.getItemAction

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "holiday_ops.gui.impl.lobby.user_missions.presenters.winback_intro_presenter.IEventsCache"
}

**Additional Topics:** Equipment and Consumables, Events and Handlers, Missions and Objectives

### holiday_ops.gui.impl.lobby.user_missions.presenters.winback_intro_presenter.IEventsCache.getLobbyHeaderTabCounter

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "holiday_ops.gui.impl.lobby.user_missions.presenters.winback_intro_presenter.IEventsCache"
}

**Additional Topics:** Statistics and Analytics, Equipment and Consumables, Events and Handlers, Missions and Objectives

### holiday_ops.gui.impl.lobby.user_missions.presenters.winback_intro_presenter.IEventsCache.getLockedPersonalMissions

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "holiday_ops.gui.impl.lobby.user_missions.presenters.winback_intro_presenter.IEventsCache"
}

**Additional Topics:** Missions and Objectives, Equipment and Consumables, Events and Handlers

### holiday_ops.gui.impl.lobby.user_missions.presenters.winback_intro_presenter.IEventsCache.getLockedQuestTypes

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, branch)

**Attributes and Metadata (JSON):**

{
  "owner_class": "holiday_ops.gui.impl.lobby.user_missions.presenters.winback_intro_presenter.IEventsCache"
}

**Additional Topics:** Missions and Objectives, Equipment and Consumables, Events and Handlers

### holiday_ops.gui.impl.lobby.user_missions.presenters.winback_intro_presenter.IEventsCache.getMotiveQuests

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "holiday_ops.gui.impl.lobby.user_missions.presenters.winback_intro_presenter.IEventsCache"
}

**Additional Topics:** Missions and Objectives, Equipment and Consumables, Events and Handlers

### holiday_ops.gui.impl.lobby.user_missions.presenters.winback_intro_presenter.IEventsCache.getPersonalMissions

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "holiday_ops.gui.impl.lobby.user_missions.presenters.winback_intro_presenter.IEventsCache"
}

**Additional Topics:** Missions and Objectives, Equipment and Consumables, Events and Handlers

### holiday_ops.gui.impl.lobby.user_missions.presenters.winback_intro_presenter.IEventsCache.getPremiumQuests

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "holiday_ops.gui.impl.lobby.user_missions.presenters.winback_intro_presenter.IEventsCache"
}

**Additional Topics:** Missions and Objectives, Equipment and Consumables, Events and Handlers, Store and Purchases

### holiday_ops.gui.impl.lobby.user_missions.presenters.winback_intro_presenter.IEventsCache.getProgressiveReward

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "holiday_ops.gui.impl.lobby.user_missions.presenters.winback_intro_presenter.IEventsCache"
}

**Additional Topics:** Equipment and Consumables, Events and Handlers, Missions and Objectives, Progression and Economy

### holiday_ops.gui.impl.lobby.user_missions.presenters.winback_intro_presenter.IEventsCache.getQuestByID

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, qID)

**Attributes and Metadata (JSON):**

{
  "owner_class": "holiday_ops.gui.impl.lobby.user_missions.presenters.winback_intro_presenter.IEventsCache"
}

**Additional Topics:** Missions and Objectives, Equipment and Consumables, Events and Handlers

### holiday_ops.gui.impl.lobby.user_missions.presenters.winback_intro_presenter.IEventsCache.getQuests

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "holiday_ops.gui.impl.lobby.user_missions.presenters.winback_intro_presenter.IEventsCache"
}

**Additional Topics:** Missions and Objectives, Equipment and Consumables, Events and Handlers

### holiday_ops.gui.impl.lobby.user_missions.presenters.winback_intro_presenter.IEventsCache.getQuestsByIDs

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, qIDs)

**Attributes and Metadata (JSON):**

{
  "owner_class": "holiday_ops.gui.impl.lobby.user_missions.presenters.winback_intro_presenter.IEventsCache"
}

**Additional Topics:** Missions and Objectives, Equipment and Consumables, Events and Handlers

### holiday_ops.gui.impl.lobby.user_missions.presenters.winback_intro_presenter.IEventsCache.getQuestsByTokenBonus

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, token)

**Attributes and Metadata (JSON):**

{
  "owner_class": "holiday_ops.gui.impl.lobby.user_missions.presenters.winback_intro_presenter.IEventsCache"
}

**Additional Topics:** Missions and Objectives, Equipment and Consumables, Events and Handlers

### holiday_ops.gui.impl.lobby.user_missions.presenters.winback_intro_presenter.IEventsCache.getQuestsByTokenRequirement

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, token)

**Attributes and Metadata (JSON):**

{
  "owner_class": "holiday_ops.gui.impl.lobby.user_missions.presenters.winback_intro_presenter.IEventsCache"
}

**Additional Topics:** Missions and Objectives, Equipment and Consumables, Events and Handlers

### holiday_ops.gui.impl.lobby.user_missions.presenters.winback_intro_presenter.IEventsCache.getQuestsDossierBonuses

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "holiday_ops.gui.impl.lobby.user_missions.presenters.winback_intro_presenter.IEventsCache"
}

**Additional Topics:** Missions and Objectives, Equipment and Consumables, Events and Handlers

### holiday_ops.gui.impl.lobby.user_missions.presenters.winback_intro_presenter.IEventsCache.getRankedQuests

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "holiday_ops.gui.impl.lobby.user_missions.presenters.winback_intro_presenter.IEventsCache"
}

**Additional Topics:** Missions and Objectives, Battle Modes and Scenarios, Equipment and Consumables, Events and Handlers

### holiday_ops.gui.impl.lobby.user_missions.presenters.winback_intro_presenter.IEventsCache.getRentAction

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, item, rentPackage)

**Attributes and Metadata (JSON):**

{
  "owner_class": "holiday_ops.gui.impl.lobby.user_missions.presenters.winback_intro_presenter.IEventsCache"
}

**Additional Topics:** Equipment and Consumables, Events and Handlers, Missions and Objectives

### holiday_ops.gui.impl.lobby.user_missions.presenters.winback_intro_presenter.IEventsCache.getSquadBonusLevelDistance

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "holiday_ops.gui.impl.lobby.user_missions.presenters.winback_intro_presenter.IEventsCache"
}

**Additional Topics:** Equipment and Consumables, Events and Handlers, Missions and Objectives

### holiday_ops.gui.impl.lobby.user_missions.presenters.winback_intro_presenter.IEventsCache.getSquadPenaltyLevelDistance

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "holiday_ops.gui.impl.lobby.user_missions.presenters.winback_intro_presenter.IEventsCache"
}

**Additional Topics:** Equipment and Consumables, Events and Handlers, Missions and Objectives

### holiday_ops.gui.impl.lobby.user_missions.presenters.winback_intro_presenter.IEventsCache.getSquadXPFactor

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "holiday_ops.gui.impl.lobby.user_missions.presenters.winback_intro_presenter.IEventsCache"
}

**Additional Topics:** Equipment and Consumables, Events and Handlers, Missions and Objectives

### holiday_ops.gui.impl.lobby.user_missions.presenters.winback_intro_presenter.IEventsCache.getSquadZeroBonuses

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "holiday_ops.gui.impl.lobby.user_missions.presenters.winback_intro_presenter.IEventsCache"
}

**Additional Topics:** Equipment and Consumables, Events and Handlers, Missions and Objectives

### holiday_ops.gui.impl.lobby.user_missions.presenters.winback_intro_presenter.IEventsCache.getUngroupedBasicQuestByID

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, qID)

**Attributes and Metadata (JSON):**

{
  "owner_class": "holiday_ops.gui.impl.lobby.user_missions.presenters.winback_intro_presenter.IEventsCache"
}

**Additional Topics:** Missions and Objectives, Equipment and Consumables, Events and Handlers

### holiday_ops.gui.impl.lobby.user_missions.presenters.winback_intro_presenter.IEventsCache.getWeeklyQuests

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "holiday_ops.gui.impl.lobby.user_missions.presenters.winback_intro_presenter.IEventsCache"
}

**Additional Topics:** Missions and Objectives, Equipment and Consumables, Events and Handlers

### holiday_ops.gui.impl.lobby.user_missions.presenters.winback_intro_presenter.IEventsCache.hasQuestDelayedRewards

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, questID)

**Attributes and Metadata (JSON):**

{
  "owner_class": "holiday_ops.gui.impl.lobby.user_missions.presenters.winback_intro_presenter.IEventsCache"
}

**Additional Topics:** Missions and Objectives, Equipment and Consumables, Events and Handlers, Progression and Economy

### holiday_ops.gui.impl.lobby.user_missions.presenters.winback_intro_presenter.IEventsCache.init

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "holiday_ops.gui.impl.lobby.user_missions.presenters.winback_intro_presenter.IEventsCache"
}

**Additional Topics:** Equipment and Consumables, Events and Handlers, Missions and Objectives

### holiday_ops.gui.impl.lobby.user_missions.presenters.winback_intro_presenter.IEventsCache.isBalancedSquadEnabled

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "holiday_ops.gui.impl.lobby.user_missions.presenters.winback_intro_presenter.IEventsCache"
}

**Additional Topics:** Equipment and Consumables, Events and Handlers, Missions and Objectives

### holiday_ops.gui.impl.lobby.user_missions.presenters.winback_intro_presenter.IEventsCache.isSquadXpFactorsEnabled

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "holiday_ops.gui.impl.lobby.user_missions.presenters.winback_intro_presenter.IEventsCache"
}

**Additional Topics:** Equipment and Consumables, Events and Handlers, Missions and Objectives

### holiday_ops.gui.impl.lobby.user_missions.presenters.winback_intro_presenter.IEventsCache.isStarted

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "holiday_ops.gui.impl.lobby.user_missions.presenters.winback_intro_presenter.IEventsCache"
}

**Additional Topics:** Equipment and Consumables, Events and Handlers, Missions and Objectives

### holiday_ops.gui.impl.lobby.user_missions.presenters.winback_intro_presenter.IEventsCache.prefetcher

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "holiday_ops.gui.impl.lobby.user_missions.presenters.winback_intro_presenter.IEventsCache"
}

**Additional Topics:** Equipment and Consumables, Events and Handlers, Missions and Objectives

### holiday_ops.gui.impl.lobby.user_missions.presenters.winback_intro_presenter.IEventsCache.questsProgress

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "holiday_ops.gui.impl.lobby.user_missions.presenters.winback_intro_presenter.IEventsCache"
}

**Additional Topics:** Missions and Objectives, Equipment and Consumables, Events and Handlers

### holiday_ops.gui.impl.lobby.user_missions.presenters.winback_intro_presenter.IEventsCache.start

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "holiday_ops.gui.impl.lobby.user_missions.presenters.winback_intro_presenter.IEventsCache"
}

**Additional Topics:** Equipment and Consumables, Events and Handlers, Missions and Objectives

### holiday_ops.gui.impl.lobby.user_missions.presenters.winback_intro_presenter.IEventsCache.stop

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "holiday_ops.gui.impl.lobby.user_missions.presenters.winback_intro_presenter.IEventsCache"
}

**Additional Topics:** Equipment and Consumables, Events and Handlers, Missions and Objectives

### holiday_ops.gui.impl.lobby.user_missions.presenters.winback_intro_presenter.IEventsCache.update

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "holiday_ops.gui.impl.lobby.user_missions.presenters.winback_intro_presenter.IEventsCache"
}

**Additional Topics:** Equipment and Consumables, Events and Handlers, Missions and Objectives

### holiday_ops.gui.impl.lobby.user_missions.presenters.winback_intro_presenter.IEventsCache.waitForSync

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "holiday_ops.gui.impl.lobby.user_missions.presenters.winback_intro_presenter.IEventsCache"
}

**Additional Topics:** Client-Server Communication, Equipment and Consumables, Events and Handlers, Missions and Objectives

### holiday_ops.gui.impl.lobby.user_missions.presenters.winback_intro_presenter.IHolidayOpsController

- Type: class
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "attribute_count": 69, 
  "attribute_names": [
    "checkForNewToys", 
    "checkForNewToysByType", 
    "checkForNewToysInSlot", 
    "chooseXPBonus", 
    "convertResources", 
    "currencies", 
    "customizationObjects", 
    "getAllCollectedToysId", 
    "getEnvironmentState", 
    "getFirstNonReceivedMarketPlaceCollectionData", 
    "getFriendsResourcesFinishVisited", 
    "getHangToyEffectEnabled", 
    "getHangarEdgeColor", 
    "getHangarNameMask", 
    "getInstalledToyInSlot", 
    "getIsPiggyOpenAnimationTriggered", 
    "getIsResourcesFinishVisited", 
    "getLastViewedTab", 
    "getLevel", 
    "getNumberOfSlotsByType", 
    "getPiggyTokensCount", 
    "getResourceTypeFrom", 
    "getResourceTypeTo", 
    "getSlotDescrs", 
    "getTokenCount", 
    "getToyDescr", 
    "getToysBySlot", 
    "hangToy", 
    "isDogObtainTokenReceived", 
    "isEnabled", 
    "isFinished", 
    "isMaxAtmosphereLevel", 
    "isRestoringSlots", 
    "isSackOwnerTokenReceived", 
    "isSacksMarkerShown", 
    "isSuspended", 
    "isTokenReceived", 
    "onBoughtToy", 
    "onCustomizationObjectLevelUp", 
    "onDataUpdated", 
    "onLevelsUpdated", 
    "onSacksMarkerShow", 
    "onServerSettingsChanged", 
    "onStateChanged", 
    "onStateInitialized", 
    "onUpdateSlots", 
    "onWidgetLevelUpAnimationEnd", 
    "prepareNotifications", 
    "requester", 
    "resourceCollecting", 
    "sacksHelper", 
    "sendSeenToys", 
    "serverSettings", 
    "setCustomizationObjectLevelUp", 
    "setFriendsResourcesFinishVisited", 
    "setHangToyEffectEnabled", 
    "setIsPiggyOpenAnimationTriggered", 
    "setIsResourcesFinishVisited", 
    "setIsSacksMarker", 
    "setLastViewedTab", 
    "setPiggyTokensCount", 
    "setResourceTypeFrom", 
    "setResourceTypeTo", 
    "setSomethingVisited", 
    "setWidgetLevelUpAnimationEnd", 
    "showStateMessage", 
    "surpriseBannerHelper"
  ], 
  "bases": [
    "skeletons.gui.game_control.IFestivityController"
  ]
}

**Additional Topics:** Entities and Components, Equipment and Consumables, Missions and Objectives

### holiday_ops.gui.impl.lobby.user_missions.presenters.winback_intro_presenter.IHolidayOpsController.checkForNewToys

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "holiday_ops.gui.impl.lobby.user_missions.presenters.winback_intro_presenter.IHolidayOpsController"
}

**Additional Topics:** Entities and Components, Equipment and Consumables, Missions and Objectives

### holiday_ops.gui.impl.lobby.user_missions.presenters.winback_intro_presenter.IHolidayOpsController.checkForNewToysByType

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, objectType)

**Attributes and Metadata (JSON):**

{
  "owner_class": "holiday_ops.gui.impl.lobby.user_missions.presenters.winback_intro_presenter.IHolidayOpsController"
}

**Additional Topics:** Entities and Components, Equipment and Consumables, Missions and Objectives

### holiday_ops.gui.impl.lobby.user_missions.presenters.winback_intro_presenter.IHolidayOpsController.checkForNewToysInSlot

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, slot)

**Attributes and Metadata (JSON):**

{
  "owner_class": "holiday_ops.gui.impl.lobby.user_missions.presenters.winback_intro_presenter.IHolidayOpsController"
}

**Additional Topics:** Entities and Components, Equipment and Consumables, Missions and Objectives

### holiday_ops.gui.impl.lobby.user_missions.presenters.winback_intro_presenter.IHolidayOpsController.chooseXPBonus

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, choiceID)

**Attributes and Metadata (JSON):**

{
  "owner_class": "holiday_ops.gui.impl.lobby.user_missions.presenters.winback_intro_presenter.IHolidayOpsController"
}

**Additional Topics:** Entities and Components, Equipment and Consumables, Missions and Objectives

### holiday_ops.gui.impl.lobby.user_missions.presenters.winback_intro_presenter.IHolidayOpsController.convertResources

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "holiday_ops.gui.impl.lobby.user_missions.presenters.winback_intro_presenter.IHolidayOpsController"
}

**Additional Topics:** Resources and Configuration, Entities and Components, Equipment and Consumables, Missions and Objectives

### holiday_ops.gui.impl.lobby.user_missions.presenters.winback_intro_presenter.IHolidayOpsController.currencies

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "holiday_ops.gui.impl.lobby.user_missions.presenters.winback_intro_presenter.IHolidayOpsController"
}

**Additional Topics:** Entities and Components, Equipment and Consumables, Missions and Objectives

### holiday_ops.gui.impl.lobby.user_missions.presenters.winback_intro_presenter.IHolidayOpsController.customizationObjects

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "holiday_ops.gui.impl.lobby.user_missions.presenters.winback_intro_presenter.IHolidayOpsController"
}

**Additional Topics:** Vehicle Customization, Entities and Components, Equipment and Consumables, Hangar and Garage

### holiday_ops.gui.impl.lobby.user_missions.presenters.winback_intro_presenter.IHolidayOpsController.getAllCollectedToysId

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "holiday_ops.gui.impl.lobby.user_missions.presenters.winback_intro_presenter.IHolidayOpsController"
}

**Additional Topics:** Entities and Components, Equipment and Consumables, Missions and Objectives

### holiday_ops.gui.impl.lobby.user_missions.presenters.winback_intro_presenter.IHolidayOpsController.getEnvironmentState

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "holiday_ops.gui.impl.lobby.user_missions.presenters.winback_intro_presenter.IHolidayOpsController"
}

**Additional Topics:** Entities and Components, Equipment and Consumables, Maps and Environment, Missions and Objectives

### holiday_ops.gui.impl.lobby.user_missions.presenters.winback_intro_presenter.IHolidayOpsController.getFirstNonReceivedMarketPlaceCollectionData

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "holiday_ops.gui.impl.lobby.user_missions.presenters.winback_intro_presenter.IHolidayOpsController"
}

**Additional Topics:** Entities and Components, Equipment and Consumables, Missions and Objectives

### holiday_ops.gui.impl.lobby.user_missions.presenters.winback_intro_presenter.IHolidayOpsController.getFriendsResourcesFinishVisited

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, spaId)

**Attributes and Metadata (JSON):**

{
  "owner_class": "holiday_ops.gui.impl.lobby.user_missions.presenters.winback_intro_presenter.IHolidayOpsController"
}

**Additional Topics:** Resources and Configuration, Entities and Components, Equipment and Consumables, Missions and Objectives

### holiday_ops.gui.impl.lobby.user_missions.presenters.winback_intro_presenter.IHolidayOpsController.getHangToyEffectEnabled

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "holiday_ops.gui.impl.lobby.user_missions.presenters.winback_intro_presenter.IHolidayOpsController"
}

**Additional Topics:** Visual Effects, Entities and Components, Equipment and Consumables, Missions and Objectives

### holiday_ops.gui.impl.lobby.user_missions.presenters.winback_intro_presenter.IHolidayOpsController.getHangarEdgeColor

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "holiday_ops.gui.impl.lobby.user_missions.presenters.winback_intro_presenter.IHolidayOpsController"
}

**Additional Topics:** Entities and Components, Equipment and Consumables, Hangar and Garage, Missions and Objectives

### holiday_ops.gui.impl.lobby.user_missions.presenters.winback_intro_presenter.IHolidayOpsController.getHangarNameMask

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "holiday_ops.gui.impl.lobby.user_missions.presenters.winback_intro_presenter.IHolidayOpsController"
}

**Additional Topics:** Entities and Components, Equipment and Consumables, Hangar and Garage, Missions and Objectives

### holiday_ops.gui.impl.lobby.user_missions.presenters.winback_intro_presenter.IHolidayOpsController.getInstalledToyInSlot

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, slotID)

**Attributes and Metadata (JSON):**

{
  "owner_class": "holiday_ops.gui.impl.lobby.user_missions.presenters.winback_intro_presenter.IHolidayOpsController"
}

**Additional Topics:** Entities and Components, Equipment and Consumables, Missions and Objectives

### holiday_ops.gui.impl.lobby.user_missions.presenters.winback_intro_presenter.IHolidayOpsController.getIsPiggyOpenAnimationTriggered

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "holiday_ops.gui.impl.lobby.user_missions.presenters.winback_intro_presenter.IHolidayOpsController"
}

**Additional Topics:** Animation, Entities and Components, Equipment and Consumables, Missions and Objectives

### holiday_ops.gui.impl.lobby.user_missions.presenters.winback_intro_presenter.IHolidayOpsController.getIsResourcesFinishVisited

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "holiday_ops.gui.impl.lobby.user_missions.presenters.winback_intro_presenter.IHolidayOpsController"
}

**Additional Topics:** Resources and Configuration, Entities and Components, Equipment and Consumables, Missions and Objectives

### holiday_ops.gui.impl.lobby.user_missions.presenters.winback_intro_presenter.IHolidayOpsController.getLastViewedTab

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, menuName)

**Attributes and Metadata (JSON):**

{
  "owner_class": "holiday_ops.gui.impl.lobby.user_missions.presenters.winback_intro_presenter.IHolidayOpsController"
}

**Additional Topics:** Entities and Components, Equipment and Consumables, Missions and Objectives

### holiday_ops.gui.impl.lobby.user_missions.presenters.winback_intro_presenter.IHolidayOpsController.getLevel

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, level)

**Attributes and Metadata (JSON):**

{
  "owner_class": "holiday_ops.gui.impl.lobby.user_missions.presenters.winback_intro_presenter.IHolidayOpsController"
}

**Additional Topics:** Entities and Components, Equipment and Consumables, Missions and Objectives

### holiday_ops.gui.impl.lobby.user_missions.presenters.winback_intro_presenter.IHolidayOpsController.getNumberOfSlotsByType

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, slotType)

**Attributes and Metadata (JSON):**

{
  "owner_class": "holiday_ops.gui.impl.lobby.user_missions.presenters.winback_intro_presenter.IHolidayOpsController"
}

**Additional Topics:** Entities and Components, Equipment and Consumables, Missions and Objectives

### holiday_ops.gui.impl.lobby.user_missions.presenters.winback_intro_presenter.IHolidayOpsController.getPiggyTokensCount

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "holiday_ops.gui.impl.lobby.user_missions.presenters.winback_intro_presenter.IHolidayOpsController"
}

**Additional Topics:** Entities and Components, Equipment and Consumables, Missions and Objectives

### holiday_ops.gui.impl.lobby.user_missions.presenters.winback_intro_presenter.IHolidayOpsController.getResourceTypeFrom

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "holiday_ops.gui.impl.lobby.user_missions.presenters.winback_intro_presenter.IHolidayOpsController"
}

**Additional Topics:** Entities and Components, Equipment and Consumables, Missions and Objectives, Resources and Configuration

### holiday_ops.gui.impl.lobby.user_missions.presenters.winback_intro_presenter.IHolidayOpsController.getResourceTypeTo

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "holiday_ops.gui.impl.lobby.user_missions.presenters.winback_intro_presenter.IHolidayOpsController"
}

**Additional Topics:** Entities and Components, Equipment and Consumables, Missions and Objectives, Resources and Configuration

### holiday_ops.gui.impl.lobby.user_missions.presenters.winback_intro_presenter.IHolidayOpsController.getSlotDescrs

- Type: method
- Evidence Levels: CONFIRMED
- Signature: ()

**Attributes and Metadata (JSON):**

{
  "owner_class": "holiday_ops.gui.impl.lobby.user_missions.presenters.winback_intro_presenter.IHolidayOpsController"
}

**Additional Topics:** Entities and Components, Equipment and Consumables, Missions and Objectives

### holiday_ops.gui.impl.lobby.user_missions.presenters.winback_intro_presenter.IHolidayOpsController.getTokenCount

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, token)

**Attributes and Metadata (JSON):**

{
  "owner_class": "holiday_ops.gui.impl.lobby.user_missions.presenters.winback_intro_presenter.IHolidayOpsController"
}

**Additional Topics:** Entities and Components, Equipment and Consumables, Missions and Objectives

### holiday_ops.gui.impl.lobby.user_missions.presenters.winback_intro_presenter.IHolidayOpsController.getToyDescr

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (toyID)

**Attributes and Metadata (JSON):**

{
  "owner_class": "holiday_ops.gui.impl.lobby.user_missions.presenters.winback_intro_presenter.IHolidayOpsController"
}

**Additional Topics:** Entities and Components, Equipment and Consumables, Missions and Objectives

### holiday_ops.gui.impl.lobby.user_missions.presenters.winback_intro_presenter.IHolidayOpsController.getToysBySlot

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, slotID)

**Attributes and Metadata (JSON):**

{
  "owner_class": "holiday_ops.gui.impl.lobby.user_missions.presenters.winback_intro_presenter.IHolidayOpsController"
}

**Additional Topics:** Entities and Components, Equipment and Consumables, Missions and Objectives

### holiday_ops.gui.impl.lobby.user_missions.presenters.winback_intro_presenter.IHolidayOpsController.hangToy

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (*args, **kwargs)

**Attributes and Metadata (JSON):**

{
  "owner_class": "holiday_ops.gui.impl.lobby.user_missions.presenters.winback_intro_presenter.IHolidayOpsController"
}

**Additional Topics:** Entities and Components, Equipment and Consumables, Missions and Objectives

### holiday_ops.gui.impl.lobby.user_missions.presenters.winback_intro_presenter.IHolidayOpsController.isDogObtainTokenReceived

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "holiday_ops.gui.impl.lobby.user_missions.presenters.winback_intro_presenter.IHolidayOpsController"
}

**Additional Topics:** Entities and Components, Equipment and Consumables, Missions and Objectives

### holiday_ops.gui.impl.lobby.user_missions.presenters.winback_intro_presenter.IHolidayOpsController.isEnabled

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "holiday_ops.gui.impl.lobby.user_missions.presenters.winback_intro_presenter.IHolidayOpsController"
}

**Additional Topics:** Entities and Components, Equipment and Consumables, Missions and Objectives

### holiday_ops.gui.impl.lobby.user_missions.presenters.winback_intro_presenter.IHolidayOpsController.isFinished

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "holiday_ops.gui.impl.lobby.user_missions.presenters.winback_intro_presenter.IHolidayOpsController"
}

**Additional Topics:** Entities and Components, Equipment and Consumables, Missions and Objectives

### holiday_ops.gui.impl.lobby.user_missions.presenters.winback_intro_presenter.IHolidayOpsController.isMaxAtmosphereLevel

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "holiday_ops.gui.impl.lobby.user_missions.presenters.winback_intro_presenter.IHolidayOpsController"
}

**Additional Topics:** Entities and Components, Equipment and Consumables, Missions and Objectives

### holiday_ops.gui.impl.lobby.user_missions.presenters.winback_intro_presenter.IHolidayOpsController.isRestoringSlots

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "holiday_ops.gui.impl.lobby.user_missions.presenters.winback_intro_presenter.IHolidayOpsController"
}

**Additional Topics:** Entities and Components, Equipment and Consumables, Missions and Objectives

### holiday_ops.gui.impl.lobby.user_missions.presenters.winback_intro_presenter.IHolidayOpsController.isSackOwnerTokenReceived

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "holiday_ops.gui.impl.lobby.user_missions.presenters.winback_intro_presenter.IHolidayOpsController"
}

**Additional Topics:** Entities and Components, Equipment and Consumables, Missions and Objectives

### holiday_ops.gui.impl.lobby.user_missions.presenters.winback_intro_presenter.IHolidayOpsController.isSacksMarkerShown

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "holiday_ops.gui.impl.lobby.user_missions.presenters.winback_intro_presenter.IHolidayOpsController"
}

**Additional Topics:** Entities and Components, Equipment and Consumables, Battle Interface and HUD, Missions and Objectives

### holiday_ops.gui.impl.lobby.user_missions.presenters.winback_intro_presenter.IHolidayOpsController.isSuspended

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "holiday_ops.gui.impl.lobby.user_missions.presenters.winback_intro_presenter.IHolidayOpsController"
}

**Additional Topics:** Entities and Components, Equipment and Consumables, Missions and Objectives

### holiday_ops.gui.impl.lobby.user_missions.presenters.winback_intro_presenter.IHolidayOpsController.isTokenReceived

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, token)

**Attributes and Metadata (JSON):**

{
  "owner_class": "holiday_ops.gui.impl.lobby.user_missions.presenters.winback_intro_presenter.IHolidayOpsController"
}

**Additional Topics:** Entities and Components, Equipment and Consumables, Missions and Objectives

### holiday_ops.gui.impl.lobby.user_missions.presenters.winback_intro_presenter.IHolidayOpsController.prepareNotifications

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, tokens)

**Attributes and Metadata (JSON):**

{
  "owner_class": "holiday_ops.gui.impl.lobby.user_missions.presenters.winback_intro_presenter.IHolidayOpsController"
}

**Additional Topics:** Entities and Components, Equipment and Consumables, Missions and Objectives, Social Features and Communication

### holiday_ops.gui.impl.lobby.user_missions.presenters.winback_intro_presenter.IHolidayOpsController.requester

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "holiday_ops.gui.impl.lobby.user_missions.presenters.winback_intro_presenter.IHolidayOpsController"
}

**Additional Topics:** Missions and Objectives, Client-Server Communication, Entities and Components, Equipment and Consumables

### holiday_ops.gui.impl.lobby.user_missions.presenters.winback_intro_presenter.IHolidayOpsController.resourceCollecting

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "holiday_ops.gui.impl.lobby.user_missions.presenters.winback_intro_presenter.IHolidayOpsController"
}

**Additional Topics:** Entities and Components, Equipment and Consumables, Missions and Objectives, Resources and Configuration

### holiday_ops.gui.impl.lobby.user_missions.presenters.winback_intro_presenter.IHolidayOpsController.sacksHelper

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "holiday_ops.gui.impl.lobby.user_missions.presenters.winback_intro_presenter.IHolidayOpsController"
}

**Additional Topics:** Entities and Components, Equipment and Consumables, Missions and Objectives

### holiday_ops.gui.impl.lobby.user_missions.presenters.winback_intro_presenter.IHolidayOpsController.sendSeenToys

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, slotID)

**Attributes and Metadata (JSON):**

{
  "owner_class": "holiday_ops.gui.impl.lobby.user_missions.presenters.winback_intro_presenter.IHolidayOpsController"
}

**Additional Topics:** Entities and Components, Equipment and Consumables, Missions and Objectives

### holiday_ops.gui.impl.lobby.user_missions.presenters.winback_intro_presenter.IHolidayOpsController.serverSettings

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "holiday_ops.gui.impl.lobby.user_missions.presenters.winback_intro_presenter.IHolidayOpsController"
}

**Additional Topics:** Client-Server Communication, Entities and Components, Equipment and Consumables, Missions and Objectives

### holiday_ops.gui.impl.lobby.user_missions.presenters.winback_intro_presenter.IHolidayOpsController.setCustomizationObjectLevelUp

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "holiday_ops.gui.impl.lobby.user_missions.presenters.winback_intro_presenter.IHolidayOpsController"
}

**Additional Topics:** Vehicle Customization, Entities and Components, Equipment and Consumables, Hangar and Garage

### holiday_ops.gui.impl.lobby.user_missions.presenters.winback_intro_presenter.IHolidayOpsController.setFriendsResourcesFinishVisited

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, spaId)

**Attributes and Metadata (JSON):**

{
  "owner_class": "holiday_ops.gui.impl.lobby.user_missions.presenters.winback_intro_presenter.IHolidayOpsController"
}

**Additional Topics:** Resources and Configuration, Entities and Components, Equipment and Consumables, Missions and Objectives

### holiday_ops.gui.impl.lobby.user_missions.presenters.winback_intro_presenter.IHolidayOpsController.setHangToyEffectEnabled

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, value)

**Attributes and Metadata (JSON):**

{
  "owner_class": "holiday_ops.gui.impl.lobby.user_missions.presenters.winback_intro_presenter.IHolidayOpsController"
}

**Additional Topics:** Visual Effects, Entities and Components, Equipment and Consumables, Missions and Objectives

### holiday_ops.gui.impl.lobby.user_missions.presenters.winback_intro_presenter.IHolidayOpsController.setIsPiggyOpenAnimationTriggered

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, isTriggered)

**Attributes and Metadata (JSON):**

{
  "owner_class": "holiday_ops.gui.impl.lobby.user_missions.presenters.winback_intro_presenter.IHolidayOpsController"
}

**Additional Topics:** Animation, Entities and Components, Equipment and Consumables, Missions and Objectives

### holiday_ops.gui.impl.lobby.user_missions.presenters.winback_intro_presenter.IHolidayOpsController.setIsResourcesFinishVisited

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, isVisited)

**Attributes and Metadata (JSON):**

{
  "owner_class": "holiday_ops.gui.impl.lobby.user_missions.presenters.winback_intro_presenter.IHolidayOpsController"
}

**Additional Topics:** Resources and Configuration, Entities and Components, Equipment and Consumables, Missions and Objectives

### holiday_ops.gui.impl.lobby.user_missions.presenters.winback_intro_presenter.IHolidayOpsController.setIsSacksMarker

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, state)

**Attributes and Metadata (JSON):**

{
  "owner_class": "holiday_ops.gui.impl.lobby.user_missions.presenters.winback_intro_presenter.IHolidayOpsController"
}

**Additional Topics:** Entities and Components, Equipment and Consumables, Battle Interface and HUD, Missions and Objectives

### holiday_ops.gui.impl.lobby.user_missions.presenters.winback_intro_presenter.IHolidayOpsController.setLastViewedTab

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, menuName, tabName, isReset)

**Attributes and Metadata (JSON):**

{
  "owner_class": "holiday_ops.gui.impl.lobby.user_missions.presenters.winback_intro_presenter.IHolidayOpsController"
}

**Additional Topics:** Entities and Components, Equipment and Consumables, Missions and Objectives

### holiday_ops.gui.impl.lobby.user_missions.presenters.winback_intro_presenter.IHolidayOpsController.setPiggyTokensCount

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, amount)

**Attributes and Metadata (JSON):**

{
  "owner_class": "holiday_ops.gui.impl.lobby.user_missions.presenters.winback_intro_presenter.IHolidayOpsController"
}

**Additional Topics:** Entities and Components, Equipment and Consumables, Missions and Objectives

### holiday_ops.gui.impl.lobby.user_missions.presenters.winback_intro_presenter.IHolidayOpsController.setResourceTypeFrom

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, resource)

**Attributes and Metadata (JSON):**

{
  "owner_class": "holiday_ops.gui.impl.lobby.user_missions.presenters.winback_intro_presenter.IHolidayOpsController"
}

**Additional Topics:** Entities and Components, Equipment and Consumables, Missions and Objectives, Resources and Configuration

### holiday_ops.gui.impl.lobby.user_missions.presenters.winback_intro_presenter.IHolidayOpsController.setResourceTypeTo

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, resource)

**Attributes and Metadata (JSON):**

{
  "owner_class": "holiday_ops.gui.impl.lobby.user_missions.presenters.winback_intro_presenter.IHolidayOpsController"
}

**Additional Topics:** Entities and Components, Equipment and Consumables, Missions and Objectives, Resources and Configuration

### holiday_ops.gui.impl.lobby.user_missions.presenters.winback_intro_presenter.IHolidayOpsController.setSomethingVisited

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "holiday_ops.gui.impl.lobby.user_missions.presenters.winback_intro_presenter.IHolidayOpsController"
}

**Additional Topics:** Entities and Components, Equipment and Consumables, Missions and Objectives

### holiday_ops.gui.impl.lobby.user_missions.presenters.winback_intro_presenter.IHolidayOpsController.setWidgetLevelUpAnimationEnd

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "holiday_ops.gui.impl.lobby.user_missions.presenters.winback_intro_presenter.IHolidayOpsController"
}

**Additional Topics:** Animation, Entities and Components, Equipment and Consumables, Missions and Objectives

### holiday_ops.gui.impl.lobby.user_missions.presenters.winback_intro_presenter.IHolidayOpsController.showStateMessage

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "holiday_ops.gui.impl.lobby.user_missions.presenters.winback_intro_presenter.IHolidayOpsController"
}

**Additional Topics:** Entities and Components, Equipment and Consumables, Missions and Objectives

### holiday_ops.gui.impl.lobby.user_missions.presenters.winback_intro_presenter.IHolidayOpsController.surpriseBannerHelper

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "holiday_ops.gui.impl.lobby.user_missions.presenters.winback_intro_presenter.IHolidayOpsController"
}

**Additional Topics:** Entities and Components, Equipment and Consumables, Missions and Objectives

### holiday_ops.gui.impl.lobby.user_missions.presenters.winback_intro_presenter.ILobbyContext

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

**Additional Topics:** Equipment and Consumables, Localization and Text, Missions and Objectives

### holiday_ops.gui.impl.lobby.user_missions.presenters.winback_intro_presenter.ILobbyContext.addFightButtonConfirmator

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, confirmator)

**Attributes and Metadata (JSON):**

{
  "owner_class": "holiday_ops.gui.impl.lobby.user_missions.presenters.winback_intro_presenter.ILobbyContext"
}

**Additional Topics:** Equipment and Consumables, Localization and Text, Missions and Objectives

### holiday_ops.gui.impl.lobby.user_missions.presenters.winback_intro_presenter.ILobbyContext.addHeaderNavigationConfirmator

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, confirmator)

**Attributes and Metadata (JSON):**

{
  "owner_class": "holiday_ops.gui.impl.lobby.user_missions.presenters.winback_intro_presenter.ILobbyContext"
}

**Additional Topics:** Equipment and Consumables, Localization and Text, Missions and Objectives

### holiday_ops.gui.impl.lobby.user_missions.presenters.winback_intro_presenter.ILobbyContext.addPlatoonCreationConfirmator

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, confirmator)

**Attributes and Metadata (JSON):**

{
  "owner_class": "holiday_ops.gui.impl.lobby.user_missions.presenters.winback_intro_presenter.ILobbyContext"
}

**Additional Topics:** Equipment and Consumables, Localization and Text, Missions and Objectives

### holiday_ops.gui.impl.lobby.user_missions.presenters.winback_intro_presenter.ILobbyContext.clear

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "holiday_ops.gui.impl.lobby.user_missions.presenters.winback_intro_presenter.ILobbyContext"
}

**Additional Topics:** Equipment and Consumables, Localization and Text, Missions and Objectives

### holiday_ops.gui.impl.lobby.user_missions.presenters.winback_intro_presenter.ILobbyContext.collectUiStats

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "holiday_ops.gui.impl.lobby.user_missions.presenters.winback_intro_presenter.ILobbyContext"
}

**Additional Topics:** Equipment and Consumables, Localization and Text, Missions and Objectives

### holiday_ops.gui.impl.lobby.user_missions.presenters.winback_intro_presenter.ILobbyContext.deleteFightButtonConfirmator

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, confirmator)

**Attributes and Metadata (JSON):**

{
  "owner_class": "holiday_ops.gui.impl.lobby.user_missions.presenters.winback_intro_presenter.ILobbyContext"
}

**Additional Topics:** Equipment and Consumables, Localization and Text, Missions and Objectives

### holiday_ops.gui.impl.lobby.user_missions.presenters.winback_intro_presenter.ILobbyContext.deleteHeaderNavigationConfirmator

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, confirmator)

**Attributes and Metadata (JSON):**

{
  "owner_class": "holiday_ops.gui.impl.lobby.user_missions.presenters.winback_intro_presenter.ILobbyContext"
}

**Additional Topics:** Equipment and Consumables, Localization and Text, Missions and Objectives

### holiday_ops.gui.impl.lobby.user_missions.presenters.winback_intro_presenter.ILobbyContext.deletePlatoonCreationConfirmator

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, confirmator)

**Attributes and Metadata (JSON):**

{
  "owner_class": "holiday_ops.gui.impl.lobby.user_missions.presenters.winback_intro_presenter.ILobbyContext"
}

**Additional Topics:** Equipment and Consumables, Localization and Text, Missions and Objectives

### holiday_ops.gui.impl.lobby.user_missions.presenters.winback_intro_presenter.ILobbyContext.getArenaUniqueIDByClientID

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, clientArenaID)

**Attributes and Metadata (JSON):**

{
  "owner_class": "holiday_ops.gui.impl.lobby.user_missions.presenters.winback_intro_presenter.ILobbyContext"
}

**Additional Topics:** Battle Logic, Client-Server Communication, Equipment and Consumables, Localization and Text

### holiday_ops.gui.impl.lobby.user_missions.presenters.winback_intro_presenter.ILobbyContext.getBattlesCount

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "holiday_ops.gui.impl.lobby.user_missions.presenters.winback_intro_presenter.ILobbyContext"
}

**Additional Topics:** Battle Logic, Equipment and Consumables, Localization and Text, Missions and Objectives

### holiday_ops.gui.impl.lobby.user_missions.presenters.winback_intro_presenter.ILobbyContext.getClanAbbrev

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, clanInfo)

**Attributes and Metadata (JSON):**

{
  "owner_class": "holiday_ops.gui.impl.lobby.user_missions.presenters.winback_intro_presenter.ILobbyContext"
}

**Additional Topics:** Clans and Team Play, Equipment and Consumables, Localization and Text, Missions and Objectives

### holiday_ops.gui.impl.lobby.user_missions.presenters.winback_intro_presenter.ILobbyContext.getClientIDByArenaUniqueID

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, arenaUniqueID)

**Attributes and Metadata (JSON):**

{
  "owner_class": "holiday_ops.gui.impl.lobby.user_missions.presenters.winback_intro_presenter.ILobbyContext"
}

**Additional Topics:** Battle Logic, Client-Server Communication, Equipment and Consumables, Localization and Text

### holiday_ops.gui.impl.lobby.user_missions.presenters.winback_intro_presenter.ILobbyContext.getCredentials

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "holiday_ops.gui.impl.lobby.user_missions.presenters.winback_intro_presenter.ILobbyContext"
}

**Additional Topics:** Equipment and Consumables, Localization and Text, Missions and Objectives

### holiday_ops.gui.impl.lobby.user_missions.presenters.winback_intro_presenter.ILobbyContext.getGuiCtx

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "holiday_ops.gui.impl.lobby.user_missions.presenters.winback_intro_presenter.ILobbyContext"
}

**Additional Topics:** Equipment and Consumables, Localization and Text, Missions and Objectives

### holiday_ops.gui.impl.lobby.user_missions.presenters.winback_intro_presenter.ILobbyContext.getPeripheryName

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "holiday_ops.gui.impl.lobby.user_missions.presenters.winback_intro_presenter.ILobbyContext"
}

**Additional Topics:** Equipment and Consumables, Localization and Text, Missions and Objectives

### holiday_ops.gui.impl.lobby.user_missions.presenters.winback_intro_presenter.ILobbyContext.getPlayerFullName

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "holiday_ops.gui.impl.lobby.user_missions.presenters.winback_intro_presenter.ILobbyContext"
}

**Additional Topics:** Equipment and Consumables, Localization and Text, Missions and Objectives

### holiday_ops.gui.impl.lobby.user_missions.presenters.winback_intro_presenter.ILobbyContext.getRegionCode

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, dbID)

**Attributes and Metadata (JSON):**

{
  "owner_class": "holiday_ops.gui.impl.lobby.user_missions.presenters.winback_intro_presenter.ILobbyContext"
}

**Additional Topics:** Equipment and Consumables, Localization and Text, Missions and Objectives

### holiday_ops.gui.impl.lobby.user_missions.presenters.winback_intro_presenter.ILobbyContext.getServerSettings

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "holiday_ops.gui.impl.lobby.user_missions.presenters.winback_intro_presenter.ILobbyContext"
}

**Additional Topics:** Client-Server Communication, Equipment and Consumables, Localization and Text, Missions and Objectives

### holiday_ops.gui.impl.lobby.user_missions.presenters.winback_intro_presenter.ILobbyContext.isAccountComplete

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "holiday_ops.gui.impl.lobby.user_missions.presenters.winback_intro_presenter.ILobbyContext"
}

**Additional Topics:** Equipment and Consumables, Localization and Text, Missions and Objectives

### holiday_ops.gui.impl.lobby.user_missions.presenters.winback_intro_presenter.ILobbyContext.isAnotherPeriphery

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, peripheryID)

**Attributes and Metadata (JSON):**

{
  "owner_class": "holiday_ops.gui.impl.lobby.user_missions.presenters.winback_intro_presenter.ILobbyContext"
}

**Additional Topics:** Equipment and Consumables, Localization and Text, Missions and Objectives

### holiday_ops.gui.impl.lobby.user_missions.presenters.winback_intro_presenter.ILobbyContext.isFightButtonPressPossible

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "holiday_ops.gui.impl.lobby.user_missions.presenters.winback_intro_presenter.ILobbyContext"
}

**Additional Topics:** Equipment and Consumables, Localization and Text, Missions and Objectives

### holiday_ops.gui.impl.lobby.user_missions.presenters.winback_intro_presenter.ILobbyContext.isHeaderNavigationPossible

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "holiday_ops.gui.impl.lobby.user_missions.presenters.winback_intro_presenter.ILobbyContext"
}

**Additional Topics:** Equipment and Consumables, Localization and Text, Missions and Objectives

### holiday_ops.gui.impl.lobby.user_missions.presenters.winback_intro_presenter.ILobbyContext.isPeripheryAvailable

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "holiday_ops.gui.impl.lobby.user_missions.presenters.winback_intro_presenter.ILobbyContext"
}

**Additional Topics:** Equipment and Consumables, Localization and Text, Missions and Objectives

### holiday_ops.gui.impl.lobby.user_missions.presenters.winback_intro_presenter.ILobbyContext.isPlatoonCreationPossible

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "holiday_ops.gui.impl.lobby.user_missions.presenters.winback_intro_presenter.ILobbyContext"
}

**Additional Topics:** Equipment and Consumables, Localization and Text, Missions and Objectives

### holiday_ops.gui.impl.lobby.user_missions.presenters.winback_intro_presenter.ILobbyContext.needLogUXEvents

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "holiday_ops.gui.impl.lobby.user_missions.presenters.winback_intro_presenter.ILobbyContext"
}

**Additional Topics:** Equipment and Consumables, Events and Handlers, Localization and Text, Missions and Objectives

### holiday_ops.gui.impl.lobby.user_missions.presenters.winback_intro_presenter.ILobbyContext.onAccountBecomePlayer

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "holiday_ops.gui.impl.lobby.user_missions.presenters.winback_intro_presenter.ILobbyContext"
}

**Additional Topics:** Equipment and Consumables, Localization and Text, Missions and Objectives

### holiday_ops.gui.impl.lobby.user_missions.presenters.winback_intro_presenter.ILobbyContext.onAccountShowGUI

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, ctx)

**Attributes and Metadata (JSON):**

{
  "owner_class": "holiday_ops.gui.impl.lobby.user_missions.presenters.winback_intro_presenter.ILobbyContext"
}

**Additional Topics:** Equipment and Consumables, Localization and Text, Missions and Objectives

### holiday_ops.gui.impl.lobby.user_missions.presenters.winback_intro_presenter.ILobbyContext.setAccountComplete

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, isComplete)

**Attributes and Metadata (JSON):**

{
  "owner_class": "holiday_ops.gui.impl.lobby.user_missions.presenters.winback_intro_presenter.ILobbyContext"
}

**Additional Topics:** Equipment and Consumables, Localization and Text, Missions and Objectives

### holiday_ops.gui.impl.lobby.user_missions.presenters.winback_intro_presenter.ILobbyContext.setCredentials

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, login, token)

**Attributes and Metadata (JSON):**

{
  "owner_class": "holiday_ops.gui.impl.lobby.user_missions.presenters.winback_intro_presenter.ILobbyContext"
}

**Additional Topics:** Equipment and Consumables, Localization and Text, Missions and Objectives

### holiday_ops.gui.impl.lobby.user_missions.presenters.winback_intro_presenter.ILobbyContext.setServerSettings

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, serverSettings)

**Attributes and Metadata (JSON):**

{
  "owner_class": "holiday_ops.gui.impl.lobby.user_missions.presenters.winback_intro_presenter.ILobbyContext"
}

**Additional Topics:** Client-Server Communication, Equipment and Consumables, Localization and Text, Missions and Objectives

### holiday_ops.gui.impl.lobby.user_missions.presenters.winback_intro_presenter.ILobbyContext.update

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, diff)

**Attributes and Metadata (JSON):**

{
  "owner_class": "holiday_ops.gui.impl.lobby.user_missions.presenters.winback_intro_presenter.ILobbyContext"
}

**Additional Topics:** Equipment and Consumables, Localization and Text, Missions and Objectives

### holiday_ops.gui.impl.lobby.user_missions.presenters.winback_intro_presenter.ILobbyContext.updateBattlesCount

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, battlesCount, epicBattlesCount)

**Attributes and Metadata (JSON):**

{
  "owner_class": "holiday_ops.gui.impl.lobby.user_missions.presenters.winback_intro_presenter.ILobbyContext"
}

**Additional Topics:** Battle Logic, Equipment and Consumables, Localization and Text, Missions and Objectives

### holiday_ops.gui.impl.lobby.user_missions.presenters.winback_intro_presenter.ILobbyContext.updateGuiCtx

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, ctx)

**Attributes and Metadata (JSON):**

{
  "owner_class": "holiday_ops.gui.impl.lobby.user_missions.presenters.winback_intro_presenter.ILobbyContext"
}

**Additional Topics:** Equipment and Consumables, Localization and Text, Missions and Objectives

### holiday_ops.gui.impl.lobby.user_missions.presenters.winback_intro_presenter.PluginPath

- Type: class
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "attribute_count": 15, 
  "attribute_names": [
    "BACKGROUND", 
    "DAILYQUESTS", 
    "INFOPAGE", 
    "LOOTBOXSYSTEM", 
    "_member_map_", 
    "_member_names_", 
    "_member_type_", 
    "_value2member_map_"
  ], 
  "bases": [
    "enum.Enum"
  ]
}

**Additional Topics:** Equipment and Consumables, File System and Packages, Missions and Objectives

### holiday_ops.gui.impl.lobby.user_missions.presenters.winback_intro_presenter.PluginPath._member_type_

- Type: method
- Evidence Levels: CONFIRMED

**Documentation:**

The most base type

**Attributes and Metadata (JSON):**

{
  "owner_class": "holiday_ops.gui.impl.lobby.user_missions.presenters.winback_intro_presenter.PluginPath"
}

**Additional Topics:** Equipment and Consumables, File System and Packages, Missions and Objectives

### holiday_ops.gui.impl.lobby.user_missions.presenters.winback_intro_presenter.ViewComponent

- Type: class
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "attribute_count": 30, 
  "attribute_names": [
    "_ViewComponent__constructChildFromFactory", 
    "_ViewComponent__onChildEnabledChanged", 
    "_abc_cache", 
    "_abc_negative_cache", 
    "_abc_negative_cache_version", 
    "_abc_registry", 
    "_constructChild", 
    "_finalize", 
    "_getChild", 
    "_getChildComponents", 
    "_getRoot", 
    "_initChildren", 
    "_onLoading", 
    "_prepareChild", 
    "_prepareChildren", 
    "_registerChild", 
    "_removeChildren", 
    "_setChild", 
    "_unregisterChild", 
    "dependencies", 
    "dependents", 
    "getChildByPosId", 
    "isEnabled", 
    "prepare", 
    "setEnabled"
  ], 
  "bases": [
    "gui.impl.pub.view_impl.ViewImpl"
  ]
}

### holiday_ops.gui.impl.lobby.user_missions.presenters.winback_intro_presenter.ViewComponent._ViewComponent__constructChildFromFactory

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, resId, *args, **kwargs)

**Attributes and Metadata (JSON):**

{
  "owner_class": "holiday_ops.gui.impl.lobby.user_missions.presenters.winback_intro_presenter.ViewComponent"
}

### holiday_ops.gui.impl.lobby.user_missions.presenters.winback_intro_presenter.ViewComponent._ViewComponent__onChildEnabledChanged

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, uid)

**Attributes and Metadata (JSON):**

{
  "owner_class": "holiday_ops.gui.impl.lobby.user_missions.presenters.winback_intro_presenter.ViewComponent"
}

### holiday_ops.gui.impl.lobby.user_missions.presenters.winback_intro_presenter.ViewComponent._constructChild

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "holiday_ops.gui.impl.lobby.user_missions.presenters.winback_intro_presenter.ViewComponent"
}

### holiday_ops.gui.impl.lobby.user_missions.presenters.winback_intro_presenter.ViewComponent._finalize

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "holiday_ops.gui.impl.lobby.user_missions.presenters.winback_intro_presenter.ViewComponent"
}

### holiday_ops.gui.impl.lobby.user_missions.presenters.winback_intro_presenter.ViewComponent._getChild

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, posId)

**Attributes and Metadata (JSON):**

{
  "owner_class": "holiday_ops.gui.impl.lobby.user_missions.presenters.winback_intro_presenter.ViewComponent"
}

### holiday_ops.gui.impl.lobby.user_missions.presenters.winback_intro_presenter.ViewComponent._getChildComponents

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "holiday_ops.gui.impl.lobby.user_missions.presenters.winback_intro_presenter.ViewComponent"
}

### holiday_ops.gui.impl.lobby.user_missions.presenters.winback_intro_presenter.ViewComponent._getRoot

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "holiday_ops.gui.impl.lobby.user_missions.presenters.winback_intro_presenter.ViewComponent"
}

### holiday_ops.gui.impl.lobby.user_missions.presenters.winback_intro_presenter.ViewComponent._initChildren

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "holiday_ops.gui.impl.lobby.user_missions.presenters.winback_intro_presenter.ViewComponent"
}

### holiday_ops.gui.impl.lobby.user_missions.presenters.winback_intro_presenter.ViewComponent._onLoading

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, *args, **kwargs)

**Attributes and Metadata (JSON):**

{
  "owner_class": "holiday_ops.gui.impl.lobby.user_missions.presenters.winback_intro_presenter.ViewComponent"
}

### holiday_ops.gui.impl.lobby.user_missions.presenters.winback_intro_presenter.ViewComponent._prepareChild

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, uid, child)

**Attributes and Metadata (JSON):**

{
  "owner_class": "holiday_ops.gui.impl.lobby.user_missions.presenters.winback_intro_presenter.ViewComponent"
}

### holiday_ops.gui.impl.lobby.user_missions.presenters.winback_intro_presenter.ViewComponent._prepareChildren

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "holiday_ops.gui.impl.lobby.user_missions.presenters.winback_intro_presenter.ViewComponent"
}

### holiday_ops.gui.impl.lobby.user_missions.presenters.winback_intro_presenter.ViewComponent._registerChild

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, posId, child)

**Attributes and Metadata (JSON):**

{
  "owner_class": "holiday_ops.gui.impl.lobby.user_missions.presenters.winback_intro_presenter.ViewComponent"
}

### holiday_ops.gui.impl.lobby.user_missions.presenters.winback_intro_presenter.ViewComponent._removeChildren

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "holiday_ops.gui.impl.lobby.user_missions.presenters.winback_intro_presenter.ViewComponent"
}

### holiday_ops.gui.impl.lobby.user_missions.presenters.winback_intro_presenter.ViewComponent._setChild

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, posId, child)

**Attributes and Metadata (JSON):**

{
  "owner_class": "holiday_ops.gui.impl.lobby.user_missions.presenters.winback_intro_presenter.ViewComponent"
}

### holiday_ops.gui.impl.lobby.user_missions.presenters.winback_intro_presenter.ViewComponent._unregisterChild

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, uid, destroy)

**Attributes and Metadata (JSON):**

{
  "owner_class": "holiday_ops.gui.impl.lobby.user_missions.presenters.winback_intro_presenter.ViewComponent"
}

### holiday_ops.gui.impl.lobby.user_missions.presenters.winback_intro_presenter.ViewComponent.dependencies

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "holiday_ops.gui.impl.lobby.user_missions.presenters.winback_intro_presenter.ViewComponent"
}

### holiday_ops.gui.impl.lobby.user_missions.presenters.winback_intro_presenter.ViewComponent.dependents

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "holiday_ops.gui.impl.lobby.user_missions.presenters.winback_intro_presenter.ViewComponent"
}

### holiday_ops.gui.impl.lobby.user_missions.presenters.winback_intro_presenter.ViewComponent.getChildByPosId

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, posId)

**Attributes and Metadata (JSON):**

{
  "owner_class": "holiday_ops.gui.impl.lobby.user_missions.presenters.winback_intro_presenter.ViewComponent"
}

### holiday_ops.gui.impl.lobby.user_missions.presenters.winback_intro_presenter.ViewComponent.isEnabled

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "holiday_ops.gui.impl.lobby.user_missions.presenters.winback_intro_presenter.ViewComponent"
}

### holiday_ops.gui.impl.lobby.user_missions.presenters.winback_intro_presenter.ViewComponent.prepare

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "holiday_ops.gui.impl.lobby.user_missions.presenters.winback_intro_presenter.ViewComponent"
}

### holiday_ops.gui.impl.lobby.user_missions.presenters.winback_intro_presenter.ViewComponent.setEnabled

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, value)

**Attributes and Metadata (JSON):**

{
  "owner_class": "holiday_ops.gui.impl.lobby.user_missions.presenters.winback_intro_presenter.ViewComponent"
}

### holiday_ops.gui.impl.lobby.user_missions.presenters.winback_intro_presenter.ViewModel

- Type: class
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "attribute_count": 47, 
  "attribute_names": [
    "_addArrayProperty", 
    "_addBoolProperty", 
    "_addCommand", 
    "_addMapProperty", 
    "_addNumberProperty", 
    "_addProperty", 
    "_addPropertyAsPyObjectEntity", 
    "_addRealProperty", 
    "_addResourceProperty", 
    "_addStringProperty", 
    "_addViewModelProperty", 
    "_addViewProperty", 
    "_getArray", 
    "_getBool", 
    "_getMap", 
    "_getNumber", 
    "_getReal", 
    "_getResource", 
    "_getString", 
    "_getValue", 
    "_getView", 
    "_getViewModel", 
    "_initialize", 
    "_setArray", 
    "_setBool", 
    "_setMap", 
    "_setNumber", 
    "_setReal", 
    "_setResource", 
    "_setString", 
    "_setValue", 
    "_setView", 
    "_setViewModel", 
    "commit", 
    "hold", 
    "proxy", 
    "rollback", 
    "transaction"
  ], 
  "bases": [
    "__builtin__.object"
  ]
}

**Additional Topics:** Battle Modes and Scenarios, Equipment and Consumables, Missions and Objectives

### holiday_ops.gui.impl.lobby.user_missions.presenters.winback_intro_presenter.ViewModel._addArrayProperty

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "holiday_ops.gui.impl.lobby.user_missions.presenters.winback_intro_presenter.ViewModel"
}

**Additional Topics:** Battle Modes and Scenarios, Equipment and Consumables, Missions and Objectives

### holiday_ops.gui.impl.lobby.user_missions.presenters.winback_intro_presenter.ViewModel._addBoolProperty

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "holiday_ops.gui.impl.lobby.user_missions.presenters.winback_intro_presenter.ViewModel"
}

**Additional Topics:** Battle Modes and Scenarios, Equipment and Consumables, Missions and Objectives

### holiday_ops.gui.impl.lobby.user_missions.presenters.winback_intro_presenter.ViewModel._addCommand

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, name)

**Attributes and Metadata (JSON):**

{
  "owner_class": "holiday_ops.gui.impl.lobby.user_missions.presenters.winback_intro_presenter.ViewModel"
}

**Additional Topics:** Battle Modes and Scenarios, Equipment and Consumables, Missions and Objectives

### holiday_ops.gui.impl.lobby.user_missions.presenters.winback_intro_presenter.ViewModel._addMapProperty

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, name, value)

**Attributes and Metadata (JSON):**

{
  "owner_class": "holiday_ops.gui.impl.lobby.user_missions.presenters.winback_intro_presenter.ViewModel"
}

**Additional Topics:** Battle Modes and Scenarios, Equipment and Consumables, Missions and Objectives

### holiday_ops.gui.impl.lobby.user_missions.presenters.winback_intro_presenter.ViewModel._addNumberProperty

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "holiday_ops.gui.impl.lobby.user_missions.presenters.winback_intro_presenter.ViewModel"
}

**Additional Topics:** Battle Modes and Scenarios, Equipment and Consumables, Missions and Objectives

### holiday_ops.gui.impl.lobby.user_missions.presenters.winback_intro_presenter.ViewModel._addProperty

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, name, propertyType, defaultValue)

**Attributes and Metadata (JSON):**

{
  "owner_class": "holiday_ops.gui.impl.lobby.user_missions.presenters.winback_intro_presenter.ViewModel"
}

**Additional Topics:** Battle Modes and Scenarios, Equipment and Consumables, Missions and Objectives

### holiday_ops.gui.impl.lobby.user_missions.presenters.winback_intro_presenter.ViewModel._addPropertyAsPyObjectEntity

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "holiday_ops.gui.impl.lobby.user_missions.presenters.winback_intro_presenter.ViewModel"
}

**Additional Topics:** Battle Modes and Scenarios, BigWorld Engine, Entities and Components, Equipment and Consumables

### holiday_ops.gui.impl.lobby.user_missions.presenters.winback_intro_presenter.ViewModel._addRealProperty

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "holiday_ops.gui.impl.lobby.user_missions.presenters.winback_intro_presenter.ViewModel"
}

**Additional Topics:** Battle Modes and Scenarios, Equipment and Consumables, Missions and Objectives

### holiday_ops.gui.impl.lobby.user_missions.presenters.winback_intro_presenter.ViewModel._addResourceProperty

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, name, defaultValue)

**Attributes and Metadata (JSON):**

{
  "owner_class": "holiday_ops.gui.impl.lobby.user_missions.presenters.winback_intro_presenter.ViewModel"
}

**Additional Topics:** Battle Modes and Scenarios, Equipment and Consumables, Missions and Objectives, Resources and Configuration

### holiday_ops.gui.impl.lobby.user_missions.presenters.winback_intro_presenter.ViewModel._addStringProperty

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "holiday_ops.gui.impl.lobby.user_missions.presenters.winback_intro_presenter.ViewModel"
}

**Additional Topics:** Battle Modes and Scenarios, Equipment and Consumables, Missions and Objectives

### holiday_ops.gui.impl.lobby.user_missions.presenters.winback_intro_presenter.ViewModel._addViewModelProperty

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, name, defaultValue)

**Attributes and Metadata (JSON):**

{
  "owner_class": "holiday_ops.gui.impl.lobby.user_missions.presenters.winback_intro_presenter.ViewModel"
}

**Additional Topics:** Battle Modes and Scenarios, Equipment and Consumables, Missions and Objectives

### holiday_ops.gui.impl.lobby.user_missions.presenters.winback_intro_presenter.ViewModel._addViewProperty

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "holiday_ops.gui.impl.lobby.user_missions.presenters.winback_intro_presenter.ViewModel"
}

**Additional Topics:** Battle Modes and Scenarios, Equipment and Consumables, Missions and Objectives

### holiday_ops.gui.impl.lobby.user_missions.presenters.winback_intro_presenter.ViewModel._getArray

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, index)

**Attributes and Metadata (JSON):**

{
  "owner_class": "holiday_ops.gui.impl.lobby.user_missions.presenters.winback_intro_presenter.ViewModel"
}

**Additional Topics:** Battle Modes and Scenarios, Equipment and Consumables, Missions and Objectives

### holiday_ops.gui.impl.lobby.user_missions.presenters.winback_intro_presenter.ViewModel._getBool

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, index)

**Attributes and Metadata (JSON):**

{
  "owner_class": "holiday_ops.gui.impl.lobby.user_missions.presenters.winback_intro_presenter.ViewModel"
}

**Additional Topics:** Battle Modes and Scenarios, Equipment and Consumables, Missions and Objectives

### holiday_ops.gui.impl.lobby.user_missions.presenters.winback_intro_presenter.ViewModel._getMap

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, index)

**Attributes and Metadata (JSON):**

{
  "owner_class": "holiday_ops.gui.impl.lobby.user_missions.presenters.winback_intro_presenter.ViewModel"
}

**Additional Topics:** Battle Modes and Scenarios, Equipment and Consumables, Missions and Objectives

### holiday_ops.gui.impl.lobby.user_missions.presenters.winback_intro_presenter.ViewModel._getNumber

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, index)

**Attributes and Metadata (JSON):**

{
  "owner_class": "holiday_ops.gui.impl.lobby.user_missions.presenters.winback_intro_presenter.ViewModel"
}

**Additional Topics:** Battle Modes and Scenarios, Equipment and Consumables, Missions and Objectives

### holiday_ops.gui.impl.lobby.user_missions.presenters.winback_intro_presenter.ViewModel._getReal

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, index)

**Attributes and Metadata (JSON):**

{
  "owner_class": "holiday_ops.gui.impl.lobby.user_missions.presenters.winback_intro_presenter.ViewModel"
}

**Additional Topics:** Battle Modes and Scenarios, Equipment and Consumables, Missions and Objectives

### holiday_ops.gui.impl.lobby.user_missions.presenters.winback_intro_presenter.ViewModel._getResource

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, index)

**Attributes and Metadata (JSON):**

{
  "owner_class": "holiday_ops.gui.impl.lobby.user_missions.presenters.winback_intro_presenter.ViewModel"
}

**Additional Topics:** Battle Modes and Scenarios, Equipment and Consumables, Missions and Objectives, Resources and Configuration

### holiday_ops.gui.impl.lobby.user_missions.presenters.winback_intro_presenter.ViewModel._getString

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, index)

**Attributes and Metadata (JSON):**

{
  "owner_class": "holiday_ops.gui.impl.lobby.user_missions.presenters.winback_intro_presenter.ViewModel"
}

**Additional Topics:** Battle Modes and Scenarios, Equipment and Consumables, Missions and Objectives

### holiday_ops.gui.impl.lobby.user_missions.presenters.winback_intro_presenter.ViewModel._getValue

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, index, propertyType)

**Attributes and Metadata (JSON):**

{
  "owner_class": "holiday_ops.gui.impl.lobby.user_missions.presenters.winback_intro_presenter.ViewModel"
}

**Additional Topics:** Battle Modes and Scenarios, Equipment and Consumables, Missions and Objectives

### holiday_ops.gui.impl.lobby.user_missions.presenters.winback_intro_presenter.ViewModel._getView

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, index)

**Attributes and Metadata (JSON):**

{
  "owner_class": "holiday_ops.gui.impl.lobby.user_missions.presenters.winback_intro_presenter.ViewModel"
}

**Additional Topics:** Battle Modes and Scenarios, Equipment and Consumables, Missions and Objectives

### holiday_ops.gui.impl.lobby.user_missions.presenters.winback_intro_presenter.ViewModel._getViewModel

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, index)

**Attributes and Metadata (JSON):**

{
  "owner_class": "holiday_ops.gui.impl.lobby.user_missions.presenters.winback_intro_presenter.ViewModel"
}

**Additional Topics:** Battle Modes and Scenarios, Equipment and Consumables, Missions and Objectives

### holiday_ops.gui.impl.lobby.user_missions.presenters.winback_intro_presenter.ViewModel._initialize

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "holiday_ops.gui.impl.lobby.user_missions.presenters.winback_intro_presenter.ViewModel"
}

**Additional Topics:** Battle Modes and Scenarios, Equipment and Consumables, Missions and Objectives

### holiday_ops.gui.impl.lobby.user_missions.presenters.winback_intro_presenter.ViewModel._setArray

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, index, value)

**Attributes and Metadata (JSON):**

{
  "owner_class": "holiday_ops.gui.impl.lobby.user_missions.presenters.winback_intro_presenter.ViewModel"
}

**Additional Topics:** Battle Modes and Scenarios, Equipment and Consumables, Missions and Objectives

### holiday_ops.gui.impl.lobby.user_missions.presenters.winback_intro_presenter.ViewModel._setBool

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, index, value)

**Attributes and Metadata (JSON):**

{
  "owner_class": "holiday_ops.gui.impl.lobby.user_missions.presenters.winback_intro_presenter.ViewModel"
}

**Additional Topics:** Battle Modes and Scenarios, Equipment and Consumables, Missions and Objectives

### holiday_ops.gui.impl.lobby.user_missions.presenters.winback_intro_presenter.ViewModel._setMap

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, index, value)

**Attributes and Metadata (JSON):**

{
  "owner_class": "holiday_ops.gui.impl.lobby.user_missions.presenters.winback_intro_presenter.ViewModel"
}

**Additional Topics:** Battle Modes and Scenarios, Equipment and Consumables, Missions and Objectives

### holiday_ops.gui.impl.lobby.user_missions.presenters.winback_intro_presenter.ViewModel._setNumber

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, index, value)

**Attributes and Metadata (JSON):**

{
  "owner_class": "holiday_ops.gui.impl.lobby.user_missions.presenters.winback_intro_presenter.ViewModel"
}

**Additional Topics:** Battle Modes and Scenarios, Equipment and Consumables, Missions and Objectives

### holiday_ops.gui.impl.lobby.user_missions.presenters.winback_intro_presenter.ViewModel._setReal

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, index, value)

**Attributes and Metadata (JSON):**

{
  "owner_class": "holiday_ops.gui.impl.lobby.user_missions.presenters.winback_intro_presenter.ViewModel"
}

**Additional Topics:** Battle Modes and Scenarios, Equipment and Consumables, Missions and Objectives

### holiday_ops.gui.impl.lobby.user_missions.presenters.winback_intro_presenter.ViewModel._setResource

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, index, value)

**Attributes and Metadata (JSON):**

{
  "owner_class": "holiday_ops.gui.impl.lobby.user_missions.presenters.winback_intro_presenter.ViewModel"
}

**Additional Topics:** Battle Modes and Scenarios, Equipment and Consumables, Missions and Objectives, Resources and Configuration

### holiday_ops.gui.impl.lobby.user_missions.presenters.winback_intro_presenter.ViewModel._setString

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, index, value)

**Attributes and Metadata (JSON):**

{
  "owner_class": "holiday_ops.gui.impl.lobby.user_missions.presenters.winback_intro_presenter.ViewModel"
}

**Additional Topics:** Battle Modes and Scenarios, Equipment and Consumables, Missions and Objectives

### holiday_ops.gui.impl.lobby.user_missions.presenters.winback_intro_presenter.ViewModel._setValue

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, index, propertyType, value)

**Attributes and Metadata (JSON):**

{
  "owner_class": "holiday_ops.gui.impl.lobby.user_missions.presenters.winback_intro_presenter.ViewModel"
}

**Additional Topics:** Battle Modes and Scenarios, Equipment and Consumables, Missions and Objectives

### holiday_ops.gui.impl.lobby.user_missions.presenters.winback_intro_presenter.ViewModel._setView

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, index, pyValue)

**Attributes and Metadata (JSON):**

{
  "owner_class": "holiday_ops.gui.impl.lobby.user_missions.presenters.winback_intro_presenter.ViewModel"
}

**Additional Topics:** Battle Modes and Scenarios, Equipment and Consumables, Missions and Objectives

### holiday_ops.gui.impl.lobby.user_missions.presenters.winback_intro_presenter.ViewModel._setViewModel

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, index, value)

**Attributes and Metadata (JSON):**

{
  "owner_class": "holiday_ops.gui.impl.lobby.user_missions.presenters.winback_intro_presenter.ViewModel"
}

**Additional Topics:** Battle Modes and Scenarios, Equipment and Consumables, Missions and Objectives

### holiday_ops.gui.impl.lobby.user_missions.presenters.winback_intro_presenter.ViewModel.commit

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "holiday_ops.gui.impl.lobby.user_missions.presenters.winback_intro_presenter.ViewModel"
}

**Additional Topics:** Battle Modes and Scenarios, Equipment and Consumables, Missions and Objectives

### holiday_ops.gui.impl.lobby.user_missions.presenters.winback_intro_presenter.ViewModel.hold

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "holiday_ops.gui.impl.lobby.user_missions.presenters.winback_intro_presenter.ViewModel"
}

**Additional Topics:** Battle Modes and Scenarios, Equipment and Consumables, Missions and Objectives

### holiday_ops.gui.impl.lobby.user_missions.presenters.winback_intro_presenter.ViewModel.rollback

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "holiday_ops.gui.impl.lobby.user_missions.presenters.winback_intro_presenter.ViewModel"
}

**Additional Topics:** Battle Modes and Scenarios, Equipment and Consumables, Missions and Objectives

### holiday_ops.gui.impl.lobby.user_missions.presenters.winback_intro_presenter.ViewModel.transaction

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (*args, **kwds)

**Attributes and Metadata (JSON):**

{
  "owner_class": "holiday_ops.gui.impl.lobby.user_missions.presenters.winback_intro_presenter.ViewModel"
}

**Additional Topics:** Battle Modes and Scenarios, Equipment and Consumables, Missions and Objectives, Store and Purchases

### holiday_ops.gui.impl.lobby.user_missions.presenters.winback_intro_presenter.WinbackIntroPresenter

- Type: class
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "attribute_count": 16, 
  "attribute_names": [
    "_WinbackIntroPresenter__eventsCache", 
    "_WinbackIntroPresenter__hoController", 
    "_WinbackIntroPresenter__lobbyContext", 
    "_WinbackIntroPresenter__onDailyQuestsChanged", 
    "_WinbackIntroPresenter__onServerSettingsChanged", 
    "_WinbackIntroPresenter__update", 
    "_abc_cache", 
    "_abc_negative_cache", 
    "_abc_negative_cache_version", 
    "_abc_registry", 
    "_getEvents", 
    "_onLoading"
  ], 
  "bases": [
    "gui.impl.pub.view_component.ViewComponent"
  ]
}

**Additional Topics:** Equipment and Consumables, Missions and Objectives

### holiday_ops.gui.impl.lobby.user_missions.presenters.winback_intro_presenter.WinbackIntroPresenter._WinbackIntroPresenter__onDailyQuestsChanged

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "holiday_ops.gui.impl.lobby.user_missions.presenters.winback_intro_presenter.WinbackIntroPresenter"
}

**Additional Topics:** Missions and Objectives, Equipment and Consumables

### holiday_ops.gui.impl.lobby.user_missions.presenters.winback_intro_presenter.WinbackIntroPresenter._WinbackIntroPresenter__onServerSettingsChanged

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "holiday_ops.gui.impl.lobby.user_missions.presenters.winback_intro_presenter.WinbackIntroPresenter"
}

**Additional Topics:** Client-Server Communication, Equipment and Consumables, Missions and Objectives, Resources and Configuration

### holiday_ops.gui.impl.lobby.user_missions.presenters.winback_intro_presenter.WinbackIntroPresenter._WinbackIntroPresenter__update

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "holiday_ops.gui.impl.lobby.user_missions.presenters.winback_intro_presenter.WinbackIntroPresenter"
}

**Additional Topics:** Equipment and Consumables, Missions and Objectives

### holiday_ops.gui.impl.lobby.user_missions.presenters.winback_intro_presenter.WinbackIntroPresenter._getEvents

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "holiday_ops.gui.impl.lobby.user_missions.presenters.winback_intro_presenter.WinbackIntroPresenter"
}

**Additional Topics:** Equipment and Consumables, Events and Handlers, Missions and Objectives

### holiday_ops.gui.impl.lobby.user_missions.presenters.winback_intro_presenter.WinbackIntroPresenter._onLoading

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, *args, **kwargs)

**Attributes and Metadata (JSON):**

{
  "owner_class": "holiday_ops.gui.impl.lobby.user_missions.presenters.winback_intro_presenter.WinbackIntroPresenter"
}

**Additional Topics:** Equipment and Consumables, Missions and Objectives

### holiday_ops.gui.impl.lobby.user_missions.presenters.winback_intro_presenter.dailyQuestsSortFunc

- Type: function
- Evidence Levels: CONFIRMED
- Signature: (q)

**Attributes and Metadata (JSON):**

{
  "callable": true
}

**Additional Topics:** Missions and Objectives, Equipment and Consumables

## Relationships

- holiday_ops.gui.impl.lobby.user_missions.presenters.winback_intro_presenter.IEventsCache - **INHERITS** -> __builtin__.object (Runtime class __bases__)
- holiday_ops.gui.impl.lobby.user_missions.presenters.winback_intro_presenter.IEventsCache - **DECLARES_PROPERTY** -> holiday_ops.gui.impl.lobby.user_missions.presenters.winback_intro_presenter.IEventsCache.dailyQuests (Runtime property descriptor)
- holiday_ops.gui.impl.lobby.user_missions.presenters.winback_intro_presenter.IEventsCache - **DECLARES_METHOD** -> holiday_ops.gui.impl.lobby.user_missions.presenters.winback_intro_presenter.IEventsCache.getSquadXPFactor (Runtime class dictionary)
- holiday_ops.gui.impl.lobby.user_missions.presenters.winback_intro_presenter.IEventsCache - **DECLARES_METHOD** -> holiday_ops.gui.impl.lobby.user_missions.presenters.winback_intro_presenter.IEventsCache.getGroups (Runtime class dictionary)
- holiday_ops.gui.impl.lobby.user_missions.presenters.winback_intro_presenter.IEventsCache - **DECLARES_PROPERTY** -> holiday_ops.gui.impl.lobby.user_missions.presenters.winback_intro_presenter.IEventsCache.prefetcher (Runtime property descriptor)
- holiday_ops.gui.impl.lobby.user_missions.presenters.winback_intro_presenter.IEventsCache - **DECLARES_METHOD** -> holiday_ops.gui.impl.lobby.user_missions.presenters.winback_intro_presenter.IEventsCache.fini (Runtime class dictionary)
- holiday_ops.gui.impl.lobby.user_missions.presenters.winback_intro_presenter.IEventsCache - **DECLARES_METHOD** -> holiday_ops.gui.impl.lobby.user_missions.presenters.winback_intro_presenter.IEventsCache.getAnnouncedActions (Runtime class dictionary)
- holiday_ops.gui.impl.lobby.user_missions.presenters.winback_intro_presenter.IEventsCache - **DECLARES_METHOD** -> holiday_ops.gui.impl.lobby.user_missions.presenters.winback_intro_presenter.IEventsCache.getActiveQuests (Runtime class dictionary)
- holiday_ops.gui.impl.lobby.user_missions.presenters.winback_intro_presenter.IEventsCache - **DECLARES_METHOD** -> holiday_ops.gui.impl.lobby.user_missions.presenters.winback_intro_presenter.IEventsCache.getAllQuests (Runtime class dictionary)
- holiday_ops.gui.impl.lobby.user_missions.presenters.winback_intro_presenter.IEventsCache - **DECLARES_PROPERTY** -> holiday_ops.gui.impl.lobby.user_missions.presenters.winback_intro_presenter.IEventsCache.questsProgress (Runtime property descriptor)
- holiday_ops.gui.impl.lobby.user_missions.presenters.winback_intro_presenter.IEventsCache - **DECLARES_METHOD** -> holiday_ops.gui.impl.lobby.user_missions.presenters.winback_intro_presenter.IEventsCache.getCompensation (Runtime class dictionary)
- holiday_ops.gui.impl.lobby.user_missions.presenters.winback_intro_presenter.IEventsCache - **DECLARES_METHOD** -> holiday_ops.gui.impl.lobby.user_missions.presenters.winback_intro_presenter.IEventsCache.getQuestsByIDs (Runtime class dictionary)
- holiday_ops.gui.impl.lobby.user_missions.presenters.winback_intro_presenter.IEventsCache - **DECLARES_METHOD** -> holiday_ops.gui.impl.lobby.user_missions.presenters.winback_intro_presenter.IEventsCache.getLobbyHeaderTabCounter (Runtime class dictionary)
- holiday_ops.gui.impl.lobby.user_missions.presenters.winback_intro_presenter.IEventsCache - **DECLARES_METHOD** -> holiday_ops.gui.impl.lobby.user_missions.presenters.winback_intro_presenter.IEventsCache.isBalancedSquadEnabled (Runtime class dictionary)
- holiday_ops.gui.impl.lobby.user_missions.presenters.winback_intro_presenter.IEventsCache - **DECLARES_METHOD** -> holiday_ops.gui.impl.lobby.user_missions.presenters.winback_intro_presenter.IEventsCache.getBattleQuests (Runtime class dictionary)
- holiday_ops.gui.impl.lobby.user_missions.presenters.winback_intro_presenter.IEventsCache - **DECLARES_METHOD** -> holiday_ops.gui.impl.lobby.user_missions.presenters.winback_intro_presenter.IEventsCache.getQuestsByTokenRequirement (Runtime class dictionary)
- holiday_ops.gui.impl.lobby.user_missions.presenters.winback_intro_presenter.IEventsCache - **DECLARES_PROPERTY** -> holiday_ops.gui.impl.lobby.user_missions.presenters.winback_intro_presenter.IEventsCache.isStarted (Runtime property descriptor)
- holiday_ops.gui.impl.lobby.user_missions.presenters.winback_intro_presenter.IEventsCache - **DECLARES_METHOD** -> holiday_ops.gui.impl.lobby.user_missions.presenters.winback_intro_presenter.IEventsCache.getCurrentEvents (Runtime class dictionary)
- holiday_ops.gui.impl.lobby.user_missions.presenters.winback_intro_presenter.IEventsCache - **DECLARES_METHOD** -> holiday_ops.gui.impl.lobby.user_missions.presenters.winback_intro_presenter.IEventsCache.start (Runtime class dictionary)
- holiday_ops.gui.impl.lobby.user_missions.presenters.winback_intro_presenter.IEventsCache - **DECLARES_METHOD** -> holiday_ops.gui.impl.lobby.user_missions.presenters.winback_intro_presenter.IEventsCache.isSquadXpFactorsEnabled (Runtime class dictionary)
- holiday_ops.gui.impl.lobby.user_missions.presenters.winback_intro_presenter.IEventsCache - **DECLARES_METHOD** -> holiday_ops.gui.impl.lobby.user_missions.presenters.winback_intro_presenter.IEventsCache.getQuests (Runtime class dictionary)
- holiday_ops.gui.impl.lobby.user_missions.presenters.winback_intro_presenter.IEventsCache - **DECLARES_METHOD** -> holiday_ops.gui.impl.lobby.user_missions.presenters.winback_intro_presenter.IEventsCache.getPremiumQuests (Runtime class dictionary)
- holiday_ops.gui.impl.lobby.user_missions.presenters.winback_intro_presenter.IEventsCache - **DECLARES_METHOD** -> holiday_ops.gui.impl.lobby.user_missions.presenters.winback_intro_presenter.IEventsCache.getMotiveQuests (Runtime class dictionary)
- holiday_ops.gui.impl.lobby.user_missions.presenters.winback_intro_presenter.IEventsCache - **DECLARES_METHOD** -> holiday_ops.gui.impl.lobby.user_missions.presenters.winback_intro_presenter.IEventsCache.getDailyQuests (Runtime class dictionary)
- holiday_ops.gui.impl.lobby.user_missions.presenters.winback_intro_presenter.IEventsCache - **DECLARES_PROPERTY** -> holiday_ops.gui.impl.lobby.user_missions.presenters.winback_intro_presenter.IEventsCache.waitForSync (Runtime property descriptor)
- holiday_ops.gui.impl.lobby.user_missions.presenters.winback_intro_presenter.IEventsCache - **DECLARES_METHOD** -> holiday_ops.gui.impl.lobby.user_missions.presenters.winback_intro_presenter.IEventsCache.stop (Runtime class dictionary)
- holiday_ops.gui.impl.lobby.user_missions.presenters.winback_intro_presenter.IEventsCache - **DECLARES_METHOD** -> holiday_ops.gui.impl.lobby.user_missions.presenters.winback_intro_presenter.IEventsCache.getLockedPersonalMissions (Runtime class dictionary)
- holiday_ops.gui.impl.lobby.user_missions.presenters.winback_intro_presenter.IEventsCache - **DECLARES_METHOD** -> holiday_ops.gui.impl.lobby.user_missions.presenters.winback_intro_presenter.IEventsCache.getUngroupedBasicQuestByID (Runtime class dictionary)
- holiday_ops.gui.impl.lobby.user_missions.presenters.winback_intro_presenter.IEventsCache - **DECLARES_METHOD** -> holiday_ops.gui.impl.lobby.user_missions.presenters.winback_intro_presenter.IEventsCache.getActionEntities (Runtime class dictionary)
- holiday_ops.gui.impl.lobby.user_missions.presenters.winback_intro_presenter.IEventsCache - **DECLARES_METHOD** -> holiday_ops.gui.impl.lobby.user_missions.presenters.winback_intro_presenter.IEventsCache.getRankedQuests (Runtime class dictionary)
- holiday_ops.gui.impl.lobby.user_missions.presenters.winback_intro_presenter.IEventsCache - **DECLARES_METHOD** -> holiday_ops.gui.impl.lobby.user_missions.presenters.winback_intro_presenter.IEventsCache.init (Runtime class dictionary)
- holiday_ops.gui.impl.lobby.user_missions.presenters.winback_intro_presenter.IEventsCache - **DECLARES_METHOD** -> holiday_ops.gui.impl.lobby.user_missions.presenters.winback_intro_presenter.IEventsCache.getAllEvents (Runtime class dictionary)
- holiday_ops.gui.impl.lobby.user_missions.presenters.winback_intro_presenter.IEventsCache - **DECLARES_METHOD** -> holiday_ops.gui.impl.lobby.user_missions.presenters.winback_intro_presenter.IEventsCache.getWeeklyQuests (Runtime class dictionary)
- holiday_ops.gui.impl.lobby.user_missions.presenters.winback_intro_presenter.IEventsCache - **DECLARES_METHOD** -> holiday_ops.gui.impl.lobby.user_missions.presenters.winback_intro_presenter.IEventsCache.clear (Runtime class dictionary)
- holiday_ops.gui.impl.lobby.user_missions.presenters.winback_intro_presenter.IEventsCache - **DECLARES_METHOD** -> holiday_ops.gui.impl.lobby.user_missions.presenters.winback_intro_presenter.IEventsCache.getHiddenQuests (Runtime class dictionary)
- holiday_ops.gui.impl.lobby.user_missions.presenters.winback_intro_presenter.IEventsCache - **DECLARES_METHOD** -> holiday_ops.gui.impl.lobby.user_missions.presenters.winback_intro_presenter.IEventsCache.getQuestByID (Runtime class dictionary)
- holiday_ops.gui.impl.lobby.user_missions.presenters.winback_intro_presenter.IEventsCache - **DECLARES_METHOD** -> holiday_ops.gui.impl.lobby.user_missions.presenters.winback_intro_presenter.IEventsCache.getAffectedAction (Runtime class dictionary)
- holiday_ops.gui.impl.lobby.user_missions.presenters.winback_intro_presenter.IEventsCache - **DECLARES_METHOD** -> holiday_ops.gui.impl.lobby.user_missions.presenters.winback_intro_presenter.IEventsCache.getSquadBonusLevelDistance (Runtime class dictionary)
- holiday_ops.gui.impl.lobby.user_missions.presenters.winback_intro_presenter.IEventsCache - **DECLARES_METHOD** -> holiday_ops.gui.impl.lobby.user_missions.presenters.winback_intro_presenter.IEventsCache.getProgressiveReward (Runtime class dictionary)
- holiday_ops.gui.impl.lobby.user_missions.presenters.winback_intro_presenter.IEventsCache - **DECLARES_METHOD** -> holiday_ops.gui.impl.lobby.user_missions.presenters.winback_intro_presenter.IEventsCache.getRentAction (Runtime class dictionary)
- holiday_ops.gui.impl.lobby.user_missions.presenters.winback_intro_presenter.IEventsCache - **DECLARES_METHOD** -> holiday_ops.gui.impl.lobby.user_missions.presenters.winback_intro_presenter.IEventsCache.getEvents (Runtime class dictionary)
- holiday_ops.gui.impl.lobby.user_missions.presenters.winback_intro_presenter.IEventsCache - **DECLARES_METHOD** -> holiday_ops.gui.impl.lobby.user_missions.presenters.winback_intro_presenter.IEventsCache.getEconomicsAction (Runtime class dictionary)
- holiday_ops.gui.impl.lobby.user_missions.presenters.winback_intro_presenter.IEventsCache - **DECLARES_METHOD** -> holiday_ops.gui.impl.lobby.user_missions.presenters.winback_intro_presenter.IEventsCache.getLockedQuestTypes (Runtime class dictionary)
- holiday_ops.gui.impl.lobby.user_missions.presenters.winback_intro_presenter.IEventsCache - **DECLARES_METHOD** -> holiday_ops.gui.impl.lobby.user_missions.presenters.winback_intro_presenter.IEventsCache.hasQuestDelayedRewards (Runtime class dictionary)
- holiday_ops.gui.impl.lobby.user_missions.presenters.winback_intro_presenter.IEventsCache - **DECLARES_METHOD** -> holiday_ops.gui.impl.lobby.user_missions.presenters.winback_intro_presenter.IEventsCache.getActions (Runtime class dictionary)
- holiday_ops.gui.impl.lobby.user_missions.presenters.winback_intro_presenter.IEventsCache - **DECLARES_METHOD** -> holiday_ops.gui.impl.lobby.user_missions.presenters.winback_intro_presenter.IEventsCache.getSquadZeroBonuses (Runtime class dictionary)
- holiday_ops.gui.impl.lobby.user_missions.presenters.winback_intro_presenter.IEventsCache - **DECLARES_METHOD** -> holiday_ops.gui.impl.lobby.user_missions.presenters.winback_intro_presenter.IEventsCache.getBalancedSquadBounds (Runtime class dictionary)
- holiday_ops.gui.impl.lobby.user_missions.presenters.winback_intro_presenter.IEventsCache - **DECLARES_METHOD** -> holiday_ops.gui.impl.lobby.user_missions.presenters.winback_intro_presenter.IEventsCache.update (Runtime class dictionary)
- holiday_ops.gui.impl.lobby.user_missions.presenters.winback_intro_presenter.IEventsCache - **DECLARES_METHOD** -> holiday_ops.gui.impl.lobby.user_missions.presenters.winback_intro_presenter.IEventsCache.getAdvisableQuests (Runtime class dictionary)
- holiday_ops.gui.impl.lobby.user_missions.presenters.winback_intro_presenter.IEventsCache - **DECLARES_METHOD** -> holiday_ops.gui.impl.lobby.user_missions.presenters.winback_intro_presenter.IEventsCache.getPersonalMissions (Runtime class dictionary)
- holiday_ops.gui.impl.lobby.user_missions.presenters.winback_intro_presenter.IEventsCache - **DECLARES_METHOD** -> holiday_ops.gui.impl.lobby.user_missions.presenters.winback_intro_presenter.IEventsCache.getQuestsByTokenBonus (Runtime class dictionary)
- holiday_ops.gui.impl.lobby.user_missions.presenters.winback_intro_presenter.IEventsCache - **DECLARES_METHOD** -> holiday_ops.gui.impl.lobby.user_missions.presenters.winback_intro_presenter.IEventsCache.getItemAction (Runtime class dictionary)
- holiday_ops.gui.impl.lobby.user_missions.presenters.winback_intro_presenter.IEventsCache - **DECLARES_METHOD** -> holiday_ops.gui.impl.lobby.user_missions.presenters.winback_intro_presenter.IEventsCache.getBoosterAction (Runtime class dictionary)
- holiday_ops.gui.impl.lobby.user_missions.presenters.winback_intro_presenter.IEventsCache - **DECLARES_METHOD** -> holiday_ops.gui.impl.lobby.user_missions.presenters.winback_intro_presenter.IEventsCache.getDailyEpicQuest (Runtime class dictionary)
- holiday_ops.gui.impl.lobby.user_missions.presenters.winback_intro_presenter.IEventsCache - **DECLARES_METHOD** -> holiday_ops.gui.impl.lobby.user_missions.presenters.winback_intro_presenter.IEventsCache.getSquadPenaltyLevelDistance (Runtime class dictionary)
- holiday_ops.gui.impl.lobby.user_missions.presenters.winback_intro_presenter.IEventsCache - **DECLARES_METHOD** -> holiday_ops.gui.impl.lobby.user_missions.presenters.winback_intro_presenter.IEventsCache.getQuestsDossierBonuses (Runtime class dictionary)
- holiday_ops.gui.impl.lobby.user_missions.presenters.winback_intro_presenter.IEventsCache - **DECLARES_METHOD** -> holiday_ops.gui.impl.lobby.user_missions.presenters.winback_intro_presenter.IEventsCache.getFutureEvents (Runtime class dictionary)
- holiday_ops.gui.impl.lobby.user_missions.presenters.winback_intro_presenter.ViewModel - **INHERITS** -> __builtin__.object (Runtime class __bases__)
- holiday_ops.gui.impl.lobby.user_missions.presenters.winback_intro_presenter.ViewModel - **DECLARES_METHOD** -> holiday_ops.gui.impl.lobby.user_missions.presenters.winback_intro_presenter.ViewModel._setReal (Runtime class dictionary)
- holiday_ops.gui.impl.lobby.user_missions.presenters.winback_intro_presenter.ViewModel - **DECLARES_METHOD** -> holiday_ops.gui.impl.lobby.user_missions.presenters.winback_intro_presenter.ViewModel._getBool (Runtime class dictionary)
- holiday_ops.gui.impl.lobby.user_missions.presenters.winback_intro_presenter.ViewModel - **DECLARES_METHOD** -> holiday_ops.gui.impl.lobby.user_missions.presenters.winback_intro_presenter.ViewModel._getMap (Runtime class dictionary)
- holiday_ops.gui.impl.lobby.user_missions.presenters.winback_intro_presenter.ViewModel - **DECLARES_METHOD** -> holiday_ops.gui.impl.lobby.user_missions.presenters.winback_intro_presenter.ViewModel._getValue (Runtime class dictionary)
- holiday_ops.gui.impl.lobby.user_missions.presenters.winback_intro_presenter.ViewModel - **DECLARES_METHOD** -> holiday_ops.gui.impl.lobby.user_missions.presenters.winback_intro_presenter.ViewModel._addResourceProperty (Runtime class dictionary)
- holiday_ops.gui.impl.lobby.user_missions.presenters.winback_intro_presenter.ViewModel - **DECLARES_METHOD** -> holiday_ops.gui.impl.lobby.user_missions.presenters.winback_intro_presenter.ViewModel._addCommand (Runtime class dictionary)
- holiday_ops.gui.impl.lobby.user_missions.presenters.winback_intro_presenter.ViewModel - **DECLARES_METHOD** -> holiday_ops.gui.impl.lobby.user_missions.presenters.winback_intro_presenter.ViewModel._getViewModel (Runtime class dictionary)
- holiday_ops.gui.impl.lobby.user_missions.presenters.winback_intro_presenter.ViewModel - **DECLARES_METHOD** -> holiday_ops.gui.impl.lobby.user_missions.presenters.winback_intro_presenter.ViewModel._addStringProperty (Runtime class dictionary)
- holiday_ops.gui.impl.lobby.user_missions.presenters.winback_intro_presenter.ViewModel - **DECLARES_METHOD** -> holiday_ops.gui.impl.lobby.user_missions.presenters.winback_intro_presenter.ViewModel._setArray (Runtime class dictionary)
- holiday_ops.gui.impl.lobby.user_missions.presenters.winback_intro_presenter.ViewModel - **DECLARES_METHOD** -> holiday_ops.gui.impl.lobby.user_missions.presenters.winback_intro_presenter.ViewModel._setResource (Runtime class dictionary)
- holiday_ops.gui.impl.lobby.user_missions.presenters.winback_intro_presenter.ViewModel - **DECLARES_METHOD** -> holiday_ops.gui.impl.lobby.user_missions.presenters.winback_intro_presenter.ViewModel._getArray (Runtime class dictionary)
- holiday_ops.gui.impl.lobby.user_missions.presenters.winback_intro_presenter.ViewModel - **DECLARES_METHOD** -> holiday_ops.gui.impl.lobby.user_missions.presenters.winback_intro_presenter.ViewModel._getNumber (Runtime class dictionary)
- holiday_ops.gui.impl.lobby.user_missions.presenters.winback_intro_presenter.ViewModel - **DECLARES_METHOD** -> holiday_ops.gui.impl.lobby.user_missions.presenters.winback_intro_presenter.ViewModel._addMapProperty (Runtime class dictionary)
- holiday_ops.gui.impl.lobby.user_missions.presenters.winback_intro_presenter.ViewModel - **DECLARES_METHOD** -> holiday_ops.gui.impl.lobby.user_missions.presenters.winback_intro_presenter.ViewModel._addProperty (Runtime class dictionary)
- holiday_ops.gui.impl.lobby.user_missions.presenters.winback_intro_presenter.ViewModel - **DECLARES_METHOD** -> holiday_ops.gui.impl.lobby.user_missions.presenters.winback_intro_presenter.ViewModel._setNumber (Runtime class dictionary)
- holiday_ops.gui.impl.lobby.user_missions.presenters.winback_intro_presenter.ViewModel - **DECLARES_METHOD** -> holiday_ops.gui.impl.lobby.user_missions.presenters.winback_intro_presenter.ViewModel._setView (Runtime class dictionary)
- holiday_ops.gui.impl.lobby.user_missions.presenters.winback_intro_presenter.ViewModel - **DECLARES_METHOD** -> holiday_ops.gui.impl.lobby.user_missions.presenters.winback_intro_presenter.ViewModel.rollback (Runtime class dictionary)
- holiday_ops.gui.impl.lobby.user_missions.presenters.winback_intro_presenter.ViewModel - **DECLARES_METHOD** -> holiday_ops.gui.impl.lobby.user_missions.presenters.winback_intro_presenter.ViewModel._addArrayProperty (Runtime class dictionary)
- holiday_ops.gui.impl.lobby.user_missions.presenters.winback_intro_presenter.ViewModel - **DECLARES_METHOD** -> holiday_ops.gui.impl.lobby.user_missions.presenters.winback_intro_presenter.ViewModel._getView (Runtime class dictionary)
- holiday_ops.gui.impl.lobby.user_missions.presenters.winback_intro_presenter.ViewModel - **DECLARES_METHOD** -> holiday_ops.gui.impl.lobby.user_missions.presenters.winback_intro_presenter.ViewModel._addRealProperty (Runtime class dictionary)
- holiday_ops.gui.impl.lobby.user_missions.presenters.winback_intro_presenter.ViewModel - **DECLARES_METHOD** -> holiday_ops.gui.impl.lobby.user_missions.presenters.winback_intro_presenter.ViewModel._addNumberProperty (Runtime class dictionary)
- holiday_ops.gui.impl.lobby.user_missions.presenters.winback_intro_presenter.ViewModel - **DECLARES_METHOD** -> holiday_ops.gui.impl.lobby.user_missions.presenters.winback_intro_presenter.ViewModel._setMap (Runtime class dictionary)
- holiday_ops.gui.impl.lobby.user_missions.presenters.winback_intro_presenter.ViewModel - **DECLARES_METHOD** -> holiday_ops.gui.impl.lobby.user_missions.presenters.winback_intro_presenter.ViewModel._setString (Runtime class dictionary)
- holiday_ops.gui.impl.lobby.user_missions.presenters.winback_intro_presenter.ViewModel - **DECLARES_METHOD** -> holiday_ops.gui.impl.lobby.user_missions.presenters.winback_intro_presenter.ViewModel._getResource (Runtime class dictionary)
- holiday_ops.gui.impl.lobby.user_missions.presenters.winback_intro_presenter.ViewModel - **DECLARES_METHOD** -> holiday_ops.gui.impl.lobby.user_missions.presenters.winback_intro_presenter.ViewModel._addPropertyAsPyObjectEntity (Runtime class dictionary)
- holiday_ops.gui.impl.lobby.user_missions.presenters.winback_intro_presenter.ViewModel - **DECLARES_METHOD** -> holiday_ops.gui.impl.lobby.user_missions.presenters.winback_intro_presenter.ViewModel._getString (Runtime class dictionary)
- holiday_ops.gui.impl.lobby.user_missions.presenters.winback_intro_presenter.ViewModel - **DECLARES_METHOD** -> holiday_ops.gui.impl.lobby.user_missions.presenters.winback_intro_presenter.ViewModel.hold (Runtime class dictionary)
- holiday_ops.gui.impl.lobby.user_missions.presenters.winback_intro_presenter.ViewModel - **DECLARES_METHOD** -> holiday_ops.gui.impl.lobby.user_missions.presenters.winback_intro_presenter.ViewModel._setBool (Runtime class dictionary)
- holiday_ops.gui.impl.lobby.user_missions.presenters.winback_intro_presenter.ViewModel - **DECLARES_METHOD** -> holiday_ops.gui.impl.lobby.user_missions.presenters.winback_intro_presenter.ViewModel._addViewModelProperty (Runtime class dictionary)
- holiday_ops.gui.impl.lobby.user_missions.presenters.winback_intro_presenter.ViewModel - **DECLARES_METHOD** -> holiday_ops.gui.impl.lobby.user_missions.presenters.winback_intro_presenter.ViewModel.transaction (Runtime class dictionary)
- holiday_ops.gui.impl.lobby.user_missions.presenters.winback_intro_presenter.ViewModel - **DECLARES_METHOD** -> holiday_ops.gui.impl.lobby.user_missions.presenters.winback_intro_presenter.ViewModel._setViewModel (Runtime class dictionary)
- holiday_ops.gui.impl.lobby.user_missions.presenters.winback_intro_presenter.ViewModel - **DECLARES_METHOD** -> holiday_ops.gui.impl.lobby.user_missions.presenters.winback_intro_presenter.ViewModel._setValue (Runtime class dictionary)
- holiday_ops.gui.impl.lobby.user_missions.presenters.winback_intro_presenter.ViewModel - **DECLARES_METHOD** -> holiday_ops.gui.impl.lobby.user_missions.presenters.winback_intro_presenter.ViewModel._initialize (Runtime class dictionary)
- holiday_ops.gui.impl.lobby.user_missions.presenters.winback_intro_presenter.ViewModel - **DECLARES_METHOD** -> holiday_ops.gui.impl.lobby.user_missions.presenters.winback_intro_presenter.ViewModel._getReal (Runtime class dictionary)
- holiday_ops.gui.impl.lobby.user_missions.presenters.winback_intro_presenter.ViewModel - **DECLARES_METHOD** -> holiday_ops.gui.impl.lobby.user_missions.presenters.winback_intro_presenter.ViewModel._addBoolProperty (Runtime class dictionary)
- holiday_ops.gui.impl.lobby.user_missions.presenters.winback_intro_presenter.ViewModel - **DECLARES_METHOD** -> holiday_ops.gui.impl.lobby.user_missions.presenters.winback_intro_presenter.ViewModel._addViewProperty (Runtime class dictionary)
- holiday_ops.gui.impl.lobby.user_missions.presenters.winback_intro_presenter.ViewModel - **DECLARES_METHOD** -> holiday_ops.gui.impl.lobby.user_missions.presenters.winback_intro_presenter.ViewModel.commit (Runtime class dictionary)
- holiday_ops.gui.impl.lobby.user_missions.presenters.winback_intro_presenter.IHolidayOpsController - **INHERITS** -> skeletons.gui.game_control.IFestivityController (Runtime class __bases__)
- holiday_ops.gui.impl.lobby.user_missions.presenters.winback_intro_presenter.IHolidayOpsController - **DECLARES_METHOD** -> holiday_ops.gui.impl.lobby.user_missions.presenters.winback_intro_presenter.IHolidayOpsController.setLastViewedTab (Runtime class dictionary)
- holiday_ops.gui.impl.lobby.user_missions.presenters.winback_intro_presenter.IHolidayOpsController - **DECLARES_METHOD** -> holiday_ops.gui.impl.lobby.user_missions.presenters.winback_intro_presenter.IHolidayOpsController.setWidgetLevelUpAnimationEnd (Runtime class dictionary)
- holiday_ops.gui.impl.lobby.user_missions.presenters.winback_intro_presenter.IHolidayOpsController - **DECLARES_PROPERTY** -> holiday_ops.gui.impl.lobby.user_missions.presenters.winback_intro_presenter.IHolidayOpsController.customizationObjects (Runtime property descriptor)
- holiday_ops.gui.impl.lobby.user_missions.presenters.winback_intro_presenter.IHolidayOpsController - **DECLARES_METHOD** -> holiday_ops.gui.impl.lobby.user_missions.presenters.winback_intro_presenter.IHolidayOpsController.isSacksMarkerShown (Runtime class dictionary)
- holiday_ops.gui.impl.lobby.user_missions.presenters.winback_intro_presenter.IHolidayOpsController - **DECLARES_METHOD** -> holiday_ops.gui.impl.lobby.user_missions.presenters.winback_intro_presenter.IHolidayOpsController.sendSeenToys (Runtime class dictionary)
- holiday_ops.gui.impl.lobby.user_missions.presenters.winback_intro_presenter.IHolidayOpsController - **DECLARES_METHOD** -> holiday_ops.gui.impl.lobby.user_missions.presenters.winback_intro_presenter.IHolidayOpsController.isEnabled (Runtime class dictionary)
- holiday_ops.gui.impl.lobby.user_missions.presenters.winback_intro_presenter.IHolidayOpsController - **DECLARES_METHOD** -> holiday_ops.gui.impl.lobby.user_missions.presenters.winback_intro_presenter.IHolidayOpsController.isSuspended (Runtime class dictionary)
- holiday_ops.gui.impl.lobby.user_missions.presenters.winback_intro_presenter.IHolidayOpsController - **DECLARES_METHOD** -> holiday_ops.gui.impl.lobby.user_missions.presenters.winback_intro_presenter.IHolidayOpsController.setCustomizationObjectLevelUp (Runtime class dictionary)
- holiday_ops.gui.impl.lobby.user_missions.presenters.winback_intro_presenter.IHolidayOpsController - **DECLARES_METHOD** -> holiday_ops.gui.impl.lobby.user_missions.presenters.winback_intro_presenter.IHolidayOpsController.getSlotDescrs (Runtime class dictionary)
- holiday_ops.gui.impl.lobby.user_missions.presenters.winback_intro_presenter.IHolidayOpsController - **DECLARES_METHOD** -> holiday_ops.gui.impl.lobby.user_missions.presenters.winback_intro_presenter.IHolidayOpsController.getHangToyEffectEnabled (Runtime class dictionary)
- holiday_ops.gui.impl.lobby.user_missions.presenters.winback_intro_presenter.IHolidayOpsController - **DECLARES_PROPERTY** -> holiday_ops.gui.impl.lobby.user_missions.presenters.winback_intro_presenter.IHolidayOpsController.resourceCollecting (Runtime property descriptor)
- holiday_ops.gui.impl.lobby.user_missions.presenters.winback_intro_presenter.IHolidayOpsController - **DECLARES_METHOD** -> holiday_ops.gui.impl.lobby.user_missions.presenters.winback_intro_presenter.IHolidayOpsController.setPiggyTokensCount (Runtime class dictionary)
- holiday_ops.gui.impl.lobby.user_missions.presenters.winback_intro_presenter.IHolidayOpsController - **DECLARES_METHOD** -> holiday_ops.gui.impl.lobby.user_missions.presenters.winback_intro_presenter.IHolidayOpsController.isRestoringSlots (Runtime class dictionary)
- holiday_ops.gui.impl.lobby.user_missions.presenters.winback_intro_presenter.IHolidayOpsController - **DECLARES_METHOD** -> holiday_ops.gui.impl.lobby.user_missions.presenters.winback_intro_presenter.IHolidayOpsController.showStateMessage (Runtime class dictionary)
- holiday_ops.gui.impl.lobby.user_missions.presenters.winback_intro_presenter.IHolidayOpsController - **DECLARES_METHOD** -> holiday_ops.gui.impl.lobby.user_missions.presenters.winback_intro_presenter.IHolidayOpsController.getFirstNonReceivedMarketPlaceCollectionData (Runtime class dictionary)
- holiday_ops.gui.impl.lobby.user_missions.presenters.winback_intro_presenter.IHolidayOpsController - **DECLARES_METHOD** -> holiday_ops.gui.impl.lobby.user_missions.presenters.winback_intro_presenter.IHolidayOpsController.getHangarEdgeColor (Runtime class dictionary)
- holiday_ops.gui.impl.lobby.user_missions.presenters.winback_intro_presenter.IHolidayOpsController - **DECLARES_PROPERTY** -> holiday_ops.gui.impl.lobby.user_missions.presenters.winback_intro_presenter.IHolidayOpsController.sacksHelper (Runtime property descriptor)
- holiday_ops.gui.impl.lobby.user_missions.presenters.winback_intro_presenter.IHolidayOpsController - **DECLARES_METHOD** -> holiday_ops.gui.impl.lobby.user_missions.presenters.winback_intro_presenter.IHolidayOpsController.setFriendsResourcesFinishVisited (Runtime class dictionary)
- holiday_ops.gui.impl.lobby.user_missions.presenters.winback_intro_presenter.IHolidayOpsController - **DECLARES_METHOD** -> holiday_ops.gui.impl.lobby.user_missions.presenters.winback_intro_presenter.IHolidayOpsController.checkForNewToys (Runtime class dictionary)
- holiday_ops.gui.impl.lobby.user_missions.presenters.winback_intro_presenter.IHolidayOpsController - **DECLARES_METHOD** -> holiday_ops.gui.impl.lobby.user_missions.presenters.winback_intro_presenter.IHolidayOpsController.getAllCollectedToysId (Runtime class dictionary)
- holiday_ops.gui.impl.lobby.user_missions.presenters.winback_intro_presenter.IHolidayOpsController - **DECLARES_METHOD** -> holiday_ops.gui.impl.lobby.user_missions.presenters.winback_intro_presenter.IHolidayOpsController.getToyDescr (Runtime class dictionary)
- holiday_ops.gui.impl.lobby.user_missions.presenters.winback_intro_presenter.IHolidayOpsController - **DECLARES_METHOD** -> holiday_ops.gui.impl.lobby.user_missions.presenters.winback_intro_presenter.IHolidayOpsController.getNumberOfSlotsByType (Runtime class dictionary)
- holiday_ops.gui.impl.lobby.user_missions.presenters.winback_intro_presenter.IHolidayOpsController - **DECLARES_METHOD** -> holiday_ops.gui.impl.lobby.user_missions.presenters.winback_intro_presenter.IHolidayOpsController.setIsPiggyOpenAnimationTriggered (Runtime class dictionary)
- holiday_ops.gui.impl.lobby.user_missions.presenters.winback_intro_presenter.IHolidayOpsController - **DECLARES_METHOD** -> holiday_ops.gui.impl.lobby.user_missions.presenters.winback_intro_presenter.IHolidayOpsController.setResourceTypeFrom (Runtime class dictionary)
- holiday_ops.gui.impl.lobby.user_missions.presenters.winback_intro_presenter.IHolidayOpsController - **DECLARES_METHOD** -> holiday_ops.gui.impl.lobby.user_missions.presenters.winback_intro_presenter.IHolidayOpsController.setIsResourcesFinishVisited (Runtime class dictionary)
- holiday_ops.gui.impl.lobby.user_missions.presenters.winback_intro_presenter.IHolidayOpsController - **DECLARES_METHOD** -> holiday_ops.gui.impl.lobby.user_missions.presenters.winback_intro_presenter.IHolidayOpsController.chooseXPBonus (Runtime class dictionary)
- holiday_ops.gui.impl.lobby.user_missions.presenters.winback_intro_presenter.IHolidayOpsController - **DECLARES_METHOD** -> holiday_ops.gui.impl.lobby.user_missions.presenters.winback_intro_presenter.IHolidayOpsController.getInstalledToyInSlot (Runtime class dictionary)
- holiday_ops.gui.impl.lobby.user_missions.presenters.winback_intro_presenter.IHolidayOpsController - **DECLARES_METHOD** -> holiday_ops.gui.impl.lobby.user_missions.presenters.winback_intro_presenter.IHolidayOpsController.getResourceTypeFrom (Runtime class dictionary)
- holiday_ops.gui.impl.lobby.user_missions.presenters.winback_intro_presenter.IHolidayOpsController - **DECLARES_METHOD** -> holiday_ops.gui.impl.lobby.user_missions.presenters.winback_intro_presenter.IHolidayOpsController.setSomethingVisited (Runtime class dictionary)
- holiday_ops.gui.impl.lobby.user_missions.presenters.winback_intro_presenter.IHolidayOpsController - **DECLARES_METHOD** -> holiday_ops.gui.impl.lobby.user_missions.presenters.winback_intro_presenter.IHolidayOpsController.isMaxAtmosphereLevel (Runtime class dictionary)
- holiday_ops.gui.impl.lobby.user_missions.presenters.winback_intro_presenter.IHolidayOpsController - **DECLARES_METHOD** -> holiday_ops.gui.impl.lobby.user_missions.presenters.winback_intro_presenter.IHolidayOpsController.getTokenCount (Runtime class dictionary)
- holiday_ops.gui.impl.lobby.user_missions.presenters.winback_intro_presenter.IHolidayOpsController - **DECLARES_METHOD** -> holiday_ops.gui.impl.lobby.user_missions.presenters.winback_intro_presenter.IHolidayOpsController.setHangToyEffectEnabled (Runtime class dictionary)
- holiday_ops.gui.impl.lobby.user_missions.presenters.winback_intro_presenter.IHolidayOpsController - **DECLARES_METHOD** -> holiday_ops.gui.impl.lobby.user_missions.presenters.winback_intro_presenter.IHolidayOpsController.getEnvironmentState (Runtime class dictionary)
- holiday_ops.gui.impl.lobby.user_missions.presenters.winback_intro_presenter.IHolidayOpsController - **DECLARES_METHOD** -> holiday_ops.gui.impl.lobby.user_missions.presenters.winback_intro_presenter.IHolidayOpsController.getResourceTypeTo (Runtime class dictionary)
- holiday_ops.gui.impl.lobby.user_missions.presenters.winback_intro_presenter.IHolidayOpsController - **DECLARES_PROPERTY** -> holiday_ops.gui.impl.lobby.user_missions.presenters.winback_intro_presenter.IHolidayOpsController.surpriseBannerHelper (Runtime property descriptor)
- holiday_ops.gui.impl.lobby.user_missions.presenters.winback_intro_presenter.IHolidayOpsController - **DECLARES_PROPERTY** -> holiday_ops.gui.impl.lobby.user_missions.presenters.winback_intro_presenter.IHolidayOpsController.serverSettings (Runtime property descriptor)
- holiday_ops.gui.impl.lobby.user_missions.presenters.winback_intro_presenter.IHolidayOpsController - **DECLARES_METHOD** -> holiday_ops.gui.impl.lobby.user_missions.presenters.winback_intro_presenter.IHolidayOpsController.getHangarNameMask (Runtime class dictionary)
- holiday_ops.gui.impl.lobby.user_missions.presenters.winback_intro_presenter.IHolidayOpsController - **DECLARES_METHOD** -> holiday_ops.gui.impl.lobby.user_missions.presenters.winback_intro_presenter.IHolidayOpsController.getLevel (Runtime class dictionary)
- holiday_ops.gui.impl.lobby.user_missions.presenters.winback_intro_presenter.IHolidayOpsController - **DECLARES_METHOD** -> holiday_ops.gui.impl.lobby.user_missions.presenters.winback_intro_presenter.IHolidayOpsController.setIsSacksMarker (Runtime class dictionary)
- holiday_ops.gui.impl.lobby.user_missions.presenters.winback_intro_presenter.IHolidayOpsController - **DECLARES_METHOD** -> holiday_ops.gui.impl.lobby.user_missions.presenters.winback_intro_presenter.IHolidayOpsController.isFinished (Runtime class dictionary)
- holiday_ops.gui.impl.lobby.user_missions.presenters.winback_intro_presenter.IHolidayOpsController - **DECLARES_METHOD** -> holiday_ops.gui.impl.lobby.user_missions.presenters.winback_intro_presenter.IHolidayOpsController.getIsResourcesFinishVisited (Runtime class dictionary)
- holiday_ops.gui.impl.lobby.user_missions.presenters.winback_intro_presenter.IHolidayOpsController - **DECLARES_PROPERTY** -> holiday_ops.gui.impl.lobby.user_missions.presenters.winback_intro_presenter.IHolidayOpsController.currencies (Runtime property descriptor)
- holiday_ops.gui.impl.lobby.user_missions.presenters.winback_intro_presenter.IHolidayOpsController - **DECLARES_METHOD** -> holiday_ops.gui.impl.lobby.user_missions.presenters.winback_intro_presenter.IHolidayOpsController.getToysBySlot (Runtime class dictionary)
- holiday_ops.gui.impl.lobby.user_missions.presenters.winback_intro_presenter.IHolidayOpsController - **DECLARES_METHOD** -> holiday_ops.gui.impl.lobby.user_missions.presenters.winback_intro_presenter.IHolidayOpsController.isSackOwnerTokenReceived (Runtime class dictionary)
- holiday_ops.gui.impl.lobby.user_missions.presenters.winback_intro_presenter.IHolidayOpsController - **DECLARES_METHOD** -> holiday_ops.gui.impl.lobby.user_missions.presenters.winback_intro_presenter.IHolidayOpsController.checkForNewToysByType (Runtime class dictionary)
- holiday_ops.gui.impl.lobby.user_missions.presenters.winback_intro_presenter.IHolidayOpsController - **DECLARES_METHOD** -> holiday_ops.gui.impl.lobby.user_missions.presenters.winback_intro_presenter.IHolidayOpsController.prepareNotifications (Runtime class dictionary)
- holiday_ops.gui.impl.lobby.user_missions.presenters.winback_intro_presenter.IHolidayOpsController - **DECLARES_METHOD** -> holiday_ops.gui.impl.lobby.user_missions.presenters.winback_intro_presenter.IHolidayOpsController.isTokenReceived (Runtime class dictionary)
- holiday_ops.gui.impl.lobby.user_missions.presenters.winback_intro_presenter.IHolidayOpsController - **DECLARES_METHOD** -> holiday_ops.gui.impl.lobby.user_missions.presenters.winback_intro_presenter.IHolidayOpsController.isDogObtainTokenReceived (Runtime class dictionary)
- holiday_ops.gui.impl.lobby.user_missions.presenters.winback_intro_presenter.IHolidayOpsController - **DECLARES_PROPERTY** -> holiday_ops.gui.impl.lobby.user_missions.presenters.winback_intro_presenter.IHolidayOpsController.requester (Runtime property descriptor)
- holiday_ops.gui.impl.lobby.user_missions.presenters.winback_intro_presenter.IHolidayOpsController - **DECLARES_METHOD** -> holiday_ops.gui.impl.lobby.user_missions.presenters.winback_intro_presenter.IHolidayOpsController.convertResources (Runtime class dictionary)
- holiday_ops.gui.impl.lobby.user_missions.presenters.winback_intro_presenter.IHolidayOpsController - **DECLARES_METHOD** -> holiday_ops.gui.impl.lobby.user_missions.presenters.winback_intro_presenter.IHolidayOpsController.getLastViewedTab (Runtime class dictionary)
- holiday_ops.gui.impl.lobby.user_missions.presenters.winback_intro_presenter.IHolidayOpsController - **DECLARES_METHOD** -> holiday_ops.gui.impl.lobby.user_missions.presenters.winback_intro_presenter.IHolidayOpsController.hangToy (Runtime class dictionary)
- holiday_ops.gui.impl.lobby.user_missions.presenters.winback_intro_presenter.IHolidayOpsController - **DECLARES_METHOD** -> holiday_ops.gui.impl.lobby.user_missions.presenters.winback_intro_presenter.IHolidayOpsController.getPiggyTokensCount (Runtime class dictionary)
- holiday_ops.gui.impl.lobby.user_missions.presenters.winback_intro_presenter.IHolidayOpsController - **DECLARES_METHOD** -> holiday_ops.gui.impl.lobby.user_missions.presenters.winback_intro_presenter.IHolidayOpsController.getFriendsResourcesFinishVisited (Runtime class dictionary)
- holiday_ops.gui.impl.lobby.user_missions.presenters.winback_intro_presenter.IHolidayOpsController - **DECLARES_METHOD** -> holiday_ops.gui.impl.lobby.user_missions.presenters.winback_intro_presenter.IHolidayOpsController.getIsPiggyOpenAnimationTriggered (Runtime class dictionary)
- holiday_ops.gui.impl.lobby.user_missions.presenters.winback_intro_presenter.IHolidayOpsController - **DECLARES_METHOD** -> holiday_ops.gui.impl.lobby.user_missions.presenters.winback_intro_presenter.IHolidayOpsController.setResourceTypeTo (Runtime class dictionary)
- holiday_ops.gui.impl.lobby.user_missions.presenters.winback_intro_presenter.IHolidayOpsController - **DECLARES_METHOD** -> holiday_ops.gui.impl.lobby.user_missions.presenters.winback_intro_presenter.IHolidayOpsController.checkForNewToysInSlot (Runtime class dictionary)
- holiday_ops.gui.impl.lobby.user_missions.presenters.winback_intro_presenter.WinbackIntroPresenter - **INHERITS** -> gui.impl.pub.view_component.ViewComponent (Runtime class __bases__)
- holiday_ops.gui.impl.lobby.user_missions.presenters.winback_intro_presenter.WinbackIntroPresenter - **DECLARES_METHOD** -> holiday_ops.gui.impl.lobby.user_missions.presenters.winback_intro_presenter.WinbackIntroPresenter._WinbackIntroPresenter__onDailyQuestsChanged (Runtime class dictionary)
- holiday_ops.gui.impl.lobby.user_missions.presenters.winback_intro_presenter.WinbackIntroPresenter - **DECLARES_METHOD** -> holiday_ops.gui.impl.lobby.user_missions.presenters.winback_intro_presenter.WinbackIntroPresenter._onLoading (Runtime class dictionary)
- holiday_ops.gui.impl.lobby.user_missions.presenters.winback_intro_presenter.WinbackIntroPresenter - **DECLARES_METHOD** -> holiday_ops.gui.impl.lobby.user_missions.presenters.winback_intro_presenter.WinbackIntroPresenter._WinbackIntroPresenter__update (Runtime class dictionary)
- holiday_ops.gui.impl.lobby.user_missions.presenters.winback_intro_presenter.WinbackIntroPresenter - **DECLARES_METHOD** -> holiday_ops.gui.impl.lobby.user_missions.presenters.winback_intro_presenter.WinbackIntroPresenter._WinbackIntroPresenter__onServerSettingsChanged (Runtime class dictionary)
- holiday_ops.gui.impl.lobby.user_missions.presenters.winback_intro_presenter.WinbackIntroPresenter - **DECLARES_METHOD** -> holiday_ops.gui.impl.lobby.user_missions.presenters.winback_intro_presenter.WinbackIntroPresenter._getEvents (Runtime class dictionary)
- holiday_ops.gui.impl.lobby.user_missions.presenters.winback_intro_presenter - **IMPORTS** -> helpers.dependency (Runtime module namespace reference)
- holiday_ops.gui.impl.lobby.user_missions.presenters.winback_intro_presenter.ILobbyContext - **INHERITS** -> __builtin__.object (Runtime class __bases__)
- holiday_ops.gui.impl.lobby.user_missions.presenters.winback_intro_presenter.ILobbyContext - **DECLARES_METHOD** -> holiday_ops.gui.impl.lobby.user_missions.presenters.winback_intro_presenter.ILobbyContext.getCredentials (Runtime class dictionary)
- holiday_ops.gui.impl.lobby.user_missions.presenters.winback_intro_presenter.ILobbyContext - **DECLARES_METHOD** -> holiday_ops.gui.impl.lobby.user_missions.presenters.winback_intro_presenter.ILobbyContext.updateGuiCtx (Runtime class dictionary)
- holiday_ops.gui.impl.lobby.user_missions.presenters.winback_intro_presenter.ILobbyContext - **DECLARES_METHOD** -> holiday_ops.gui.impl.lobby.user_missions.presenters.winback_intro_presenter.ILobbyContext.getPlayerFullName (Runtime class dictionary)
- holiday_ops.gui.impl.lobby.user_missions.presenters.winback_intro_presenter.ILobbyContext - **DECLARES_METHOD** -> holiday_ops.gui.impl.lobby.user_missions.presenters.winback_intro_presenter.ILobbyContext.addHeaderNavigationConfirmator (Runtime class dictionary)
- holiday_ops.gui.impl.lobby.user_missions.presenters.winback_intro_presenter.ILobbyContext - **DECLARES_METHOD** -> holiday_ops.gui.impl.lobby.user_missions.presenters.winback_intro_presenter.ILobbyContext.getRegionCode (Runtime class dictionary)
- holiday_ops.gui.impl.lobby.user_missions.presenters.winback_intro_presenter.ILobbyContext - **DECLARES_METHOD** -> holiday_ops.gui.impl.lobby.user_missions.presenters.winback_intro_presenter.ILobbyContext.getServerSettings (Runtime class dictionary)
- holiday_ops.gui.impl.lobby.user_missions.presenters.winback_intro_presenter.ILobbyContext - **DECLARES_PROPERTY** -> holiday_ops.gui.impl.lobby.user_missions.presenters.winback_intro_presenter.ILobbyContext.needLogUXEvents (Runtime property descriptor)
- holiday_ops.gui.impl.lobby.user_missions.presenters.winback_intro_presenter.ILobbyContext - **DECLARES_METHOD** -> holiday_ops.gui.impl.lobby.user_missions.presenters.winback_intro_presenter.ILobbyContext.getClientIDByArenaUniqueID (Runtime class dictionary)
- holiday_ops.gui.impl.lobby.user_missions.presenters.winback_intro_presenter.ILobbyContext - **DECLARES_METHOD** -> holiday_ops.gui.impl.lobby.user_missions.presenters.winback_intro_presenter.ILobbyContext.addPlatoonCreationConfirmator (Runtime class dictionary)
- holiday_ops.gui.impl.lobby.user_missions.presenters.winback_intro_presenter.ILobbyContext - **DECLARES_METHOD** -> holiday_ops.gui.impl.lobby.user_missions.presenters.winback_intro_presenter.ILobbyContext.onAccountBecomePlayer (Runtime class dictionary)
- holiday_ops.gui.impl.lobby.user_missions.presenters.winback_intro_presenter.ILobbyContext - **DECLARES_METHOD** -> holiday_ops.gui.impl.lobby.user_missions.presenters.winback_intro_presenter.ILobbyContext.deletePlatoonCreationConfirmator (Runtime class dictionary)
- holiday_ops.gui.impl.lobby.user_missions.presenters.winback_intro_presenter.ILobbyContext - **DECLARES_METHOD** -> holiday_ops.gui.impl.lobby.user_missions.presenters.winback_intro_presenter.ILobbyContext.deleteFightButtonConfirmator (Runtime class dictionary)
- holiday_ops.gui.impl.lobby.user_missions.presenters.winback_intro_presenter.ILobbyContext - **DECLARES_METHOD** -> holiday_ops.gui.impl.lobby.user_missions.presenters.winback_intro_presenter.ILobbyContext.isPeripheryAvailable (Runtime class dictionary)
- holiday_ops.gui.impl.lobby.user_missions.presenters.winback_intro_presenter.ILobbyContext - **DECLARES_METHOD** -> holiday_ops.gui.impl.lobby.user_missions.presenters.winback_intro_presenter.ILobbyContext.isAnotherPeriphery (Runtime class dictionary)
- holiday_ops.gui.impl.lobby.user_missions.presenters.winback_intro_presenter.ILobbyContext - **DECLARES_METHOD** -> holiday_ops.gui.impl.lobby.user_missions.presenters.winback_intro_presenter.ILobbyContext.onAccountShowGUI (Runtime class dictionary)
- holiday_ops.gui.impl.lobby.user_missions.presenters.winback_intro_presenter.ILobbyContext - **DECLARES_METHOD** -> holiday_ops.gui.impl.lobby.user_missions.presenters.winback_intro_presenter.ILobbyContext.isAccountComplete (Runtime class dictionary)
- holiday_ops.gui.impl.lobby.user_missions.presenters.winback_intro_presenter.ILobbyContext - **DECLARES_METHOD** -> holiday_ops.gui.impl.lobby.user_missions.presenters.winback_intro_presenter.ILobbyContext.addFightButtonConfirmator (Runtime class dictionary)
- holiday_ops.gui.impl.lobby.user_missions.presenters.winback_intro_presenter.ILobbyContext - **DECLARES_METHOD** -> holiday_ops.gui.impl.lobby.user_missions.presenters.winback_intro_presenter.ILobbyContext.getPeripheryName (Runtime class dictionary)
- holiday_ops.gui.impl.lobby.user_missions.presenters.winback_intro_presenter.ILobbyContext - **DECLARES_METHOD** -> holiday_ops.gui.impl.lobby.user_missions.presenters.winback_intro_presenter.ILobbyContext.setCredentials (Runtime class dictionary)
- holiday_ops.gui.impl.lobby.user_missions.presenters.winback_intro_presenter.ILobbyContext - **DECLARES_METHOD** -> holiday_ops.gui.impl.lobby.user_missions.presenters.winback_intro_presenter.ILobbyContext.isPlatoonCreationPossible (Runtime class dictionary)
- holiday_ops.gui.impl.lobby.user_missions.presenters.winback_intro_presenter.ILobbyContext - **DECLARES_METHOD** -> holiday_ops.gui.impl.lobby.user_missions.presenters.winback_intro_presenter.ILobbyContext.update (Runtime class dictionary)
- holiday_ops.gui.impl.lobby.user_missions.presenters.winback_intro_presenter.ILobbyContext - **DECLARES_METHOD** -> holiday_ops.gui.impl.lobby.user_missions.presenters.winback_intro_presenter.ILobbyContext.getClanAbbrev (Runtime class dictionary)
- holiday_ops.gui.impl.lobby.user_missions.presenters.winback_intro_presenter.ILobbyContext - **DECLARES_METHOD** -> holiday_ops.gui.impl.lobby.user_missions.presenters.winback_intro_presenter.ILobbyContext.isHeaderNavigationPossible (Runtime class dictionary)
- holiday_ops.gui.impl.lobby.user_missions.presenters.winback_intro_presenter.ILobbyContext - **DECLARES_METHOD** -> holiday_ops.gui.impl.lobby.user_missions.presenters.winback_intro_presenter.ILobbyContext.setServerSettings (Runtime class dictionary)
- holiday_ops.gui.impl.lobby.user_missions.presenters.winback_intro_presenter.ILobbyContext - **DECLARES_METHOD** -> holiday_ops.gui.impl.lobby.user_missions.presenters.winback_intro_presenter.ILobbyContext.setAccountComplete (Runtime class dictionary)
- holiday_ops.gui.impl.lobby.user_missions.presenters.winback_intro_presenter.ILobbyContext - **DECLARES_METHOD** -> holiday_ops.gui.impl.lobby.user_missions.presenters.winback_intro_presenter.ILobbyContext.updateBattlesCount (Runtime class dictionary)
- holiday_ops.gui.impl.lobby.user_missions.presenters.winback_intro_presenter.ILobbyContext - **DECLARES_METHOD** -> holiday_ops.gui.impl.lobby.user_missions.presenters.winback_intro_presenter.ILobbyContext.getBattlesCount (Runtime class dictionary)
- holiday_ops.gui.impl.lobby.user_missions.presenters.winback_intro_presenter.ILobbyContext - **DECLARES_METHOD** -> holiday_ops.gui.impl.lobby.user_missions.presenters.winback_intro_presenter.ILobbyContext.getArenaUniqueIDByClientID (Runtime class dictionary)
- holiday_ops.gui.impl.lobby.user_missions.presenters.winback_intro_presenter.ILobbyContext - **DECLARES_METHOD** -> holiday_ops.gui.impl.lobby.user_missions.presenters.winback_intro_presenter.ILobbyContext.clear (Runtime class dictionary)
- holiday_ops.gui.impl.lobby.user_missions.presenters.winback_intro_presenter.ILobbyContext - **DECLARES_METHOD** -> holiday_ops.gui.impl.lobby.user_missions.presenters.winback_intro_presenter.ILobbyContext.getGuiCtx (Runtime class dictionary)
- holiday_ops.gui.impl.lobby.user_missions.presenters.winback_intro_presenter.ILobbyContext - **DECLARES_METHOD** -> holiday_ops.gui.impl.lobby.user_missions.presenters.winback_intro_presenter.ILobbyContext.isFightButtonPressPossible (Runtime class dictionary)
- holiday_ops.gui.impl.lobby.user_missions.presenters.winback_intro_presenter.ILobbyContext - **DECLARES_PROPERTY** -> holiday_ops.gui.impl.lobby.user_missions.presenters.winback_intro_presenter.ILobbyContext.collectUiStats (Runtime property descriptor)
- holiday_ops.gui.impl.lobby.user_missions.presenters.winback_intro_presenter.ILobbyContext - **DECLARES_METHOD** -> holiday_ops.gui.impl.lobby.user_missions.presenters.winback_intro_presenter.ILobbyContext.deleteHeaderNavigationConfirmator (Runtime class dictionary)
- holiday_ops.gui.impl.lobby.user_missions.presenters.winback_intro_presenter.PluginPath - **INHERITS** -> enum.Enum (Runtime class __bases__)
- holiday_ops.gui.impl.lobby.user_missions.presenters.winback_intro_presenter.PluginPath - **DECLARES_METHOD** -> holiday_ops.gui.impl.lobby.user_missions.presenters.winback_intro_presenter.PluginPath._member_type_ (Runtime class dictionary)
- holiday_ops.gui.impl.lobby.user_missions.presenters.winback_intro_presenter.ViewComponent - **INHERITS** -> gui.impl.pub.view_impl.ViewImpl (Runtime class __bases__)
- holiday_ops.gui.impl.lobby.user_missions.presenters.winback_intro_presenter.ViewComponent - **DECLARES_METHOD** -> holiday_ops.gui.impl.lobby.user_missions.presenters.winback_intro_presenter.ViewComponent.setEnabled (Runtime class dictionary)
- holiday_ops.gui.impl.lobby.user_missions.presenters.winback_intro_presenter.ViewComponent - **DECLARES_METHOD** -> holiday_ops.gui.impl.lobby.user_missions.presenters.winback_intro_presenter.ViewComponent._ViewComponent__constructChildFromFactory (Runtime class dictionary)
- holiday_ops.gui.impl.lobby.user_missions.presenters.winback_intro_presenter.ViewComponent - **DECLARES_METHOD** -> holiday_ops.gui.impl.lobby.user_missions.presenters.winback_intro_presenter.ViewComponent._finalize (Runtime class dictionary)
- holiday_ops.gui.impl.lobby.user_missions.presenters.winback_intro_presenter.ViewComponent - **DECLARES_METHOD** -> holiday_ops.gui.impl.lobby.user_missions.presenters.winback_intro_presenter.ViewComponent._initChildren (Runtime class dictionary)
- holiday_ops.gui.impl.lobby.user_missions.presenters.winback_intro_presenter.ViewComponent - **DECLARES_METHOD** -> holiday_ops.gui.impl.lobby.user_missions.presenters.winback_intro_presenter.ViewComponent._prepareChild (Runtime class dictionary)
- holiday_ops.gui.impl.lobby.user_missions.presenters.winback_intro_presenter.ViewComponent - **DECLARES_PROPERTY** -> holiday_ops.gui.impl.lobby.user_missions.presenters.winback_intro_presenter.ViewComponent.dependencies (Runtime property descriptor)
- holiday_ops.gui.impl.lobby.user_missions.presenters.winback_intro_presenter.ViewComponent - **DECLARES_METHOD** -> holiday_ops.gui.impl.lobby.user_missions.presenters.winback_intro_presenter.ViewComponent.getChildByPosId (Runtime class dictionary)
- holiday_ops.gui.impl.lobby.user_missions.presenters.winback_intro_presenter.ViewComponent - **DECLARES_METHOD** -> holiday_ops.gui.impl.lobby.user_missions.presenters.winback_intro_presenter.ViewComponent._setChild (Runtime class dictionary)
- holiday_ops.gui.impl.lobby.user_missions.presenters.winback_intro_presenter.ViewComponent - **DECLARES_METHOD** -> holiday_ops.gui.impl.lobby.user_missions.presenters.winback_intro_presenter.ViewComponent._registerChild (Runtime class dictionary)
- holiday_ops.gui.impl.lobby.user_missions.presenters.winback_intro_presenter.ViewComponent - **DECLARES_METHOD** -> holiday_ops.gui.impl.lobby.user_missions.presenters.winback_intro_presenter.ViewComponent._constructChild (Runtime class dictionary)
- holiday_ops.gui.impl.lobby.user_missions.presenters.winback_intro_presenter.ViewComponent - **DECLARES_METHOD** -> holiday_ops.gui.impl.lobby.user_missions.presenters.winback_intro_presenter.ViewComponent.prepare (Runtime class dictionary)
- holiday_ops.gui.impl.lobby.user_missions.presenters.winback_intro_presenter.ViewComponent - **DECLARES_METHOD** -> holiday_ops.gui.impl.lobby.user_missions.presenters.winback_intro_presenter.ViewComponent._onLoading (Runtime class dictionary)
- holiday_ops.gui.impl.lobby.user_missions.presenters.winback_intro_presenter.ViewComponent - **DECLARES_METHOD** -> holiday_ops.gui.impl.lobby.user_missions.presenters.winback_intro_presenter.ViewComponent._prepareChildren (Runtime class dictionary)
- holiday_ops.gui.impl.lobby.user_missions.presenters.winback_intro_presenter.ViewComponent - **DECLARES_METHOD** -> holiday_ops.gui.impl.lobby.user_missions.presenters.winback_intro_presenter.ViewComponent._removeChildren (Runtime class dictionary)
- holiday_ops.gui.impl.lobby.user_missions.presenters.winback_intro_presenter.ViewComponent - **DECLARES_METHOD** -> holiday_ops.gui.impl.lobby.user_missions.presenters.winback_intro_presenter.ViewComponent._getChildComponents (Runtime class dictionary)
- holiday_ops.gui.impl.lobby.user_missions.presenters.winback_intro_presenter.ViewComponent - **DECLARES_METHOD** -> holiday_ops.gui.impl.lobby.user_missions.presenters.winback_intro_presenter.ViewComponent._unregisterChild (Runtime class dictionary)
- holiday_ops.gui.impl.lobby.user_missions.presenters.winback_intro_presenter.ViewComponent - **DECLARES_METHOD** -> holiday_ops.gui.impl.lobby.user_missions.presenters.winback_intro_presenter.ViewComponent._getRoot (Runtime class dictionary)
- holiday_ops.gui.impl.lobby.user_missions.presenters.winback_intro_presenter.ViewComponent - **DECLARES_PROPERTY** -> holiday_ops.gui.impl.lobby.user_missions.presenters.winback_intro_presenter.ViewComponent.dependents (Runtime property descriptor)
- holiday_ops.gui.impl.lobby.user_missions.presenters.winback_intro_presenter.ViewComponent - **DECLARES_METHOD** -> holiday_ops.gui.impl.lobby.user_missions.presenters.winback_intro_presenter.ViewComponent._getChild (Runtime class dictionary)
- holiday_ops.gui.impl.lobby.user_missions.presenters.winback_intro_presenter.ViewComponent - **DECLARES_METHOD** -> holiday_ops.gui.impl.lobby.user_missions.presenters.winback_intro_presenter.ViewComponent.isEnabled (Runtime class dictionary)
- holiday_ops.gui.impl.lobby.user_missions.presenters.winback_intro_presenter.ViewComponent - **DECLARES_METHOD** -> holiday_ops.gui.impl.lobby.user_missions.presenters.winback_intro_presenter.ViewComponent._ViewComponent__onChildEnabledChanged (Runtime class dictionary)