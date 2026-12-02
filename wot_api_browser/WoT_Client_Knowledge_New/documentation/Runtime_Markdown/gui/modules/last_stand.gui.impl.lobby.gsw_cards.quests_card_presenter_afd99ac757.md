# last_stand.gui.impl.lobby.gsw_cards.quests_card_presenter

- **Source:** REPL
- **Source Status:** CONFIRMED
- **Topic:** User Interface
- **Identifier:** REPL://module/last_stand.gui.impl.lobby.gsw_cards.quests_card_presenter
- **Objects:** 226
- **Updated:** 2026-12-02 11:20:51

## Objects

### last_stand.gui.impl.lobby.gsw_cards.quests_card_presenter

- Type: module
- Evidence Levels: CONFIRMED

**Representation:**

last_stand/scripts/client/last_stand/gui/impl/lobby/gsw_cards/quests_card_presenter.pyc

**Attributes and Metadata (JSON):**

{
  "attribute_count": 36, 
  "attribute_names": [
    "BackportTooltipWindow", 
    "DailyMissionsSettings", 
    "DailyQuestsTooltip", 
    "IEventsCache", 
    "ILSController", 
    "ILSQuestsUICache", 
    "MISSIONS_ALIASES", 
    "PointsTooltipView", 
    "QuestsCardPresenter", 
    "QuestsViewModel", 
    "R", 
    "SequenceIDGenerator", 
    "ServerEventAbstract", 
    "SimpleNotifier", 
    "UserMissionChildPresenter", 
    "ViewComponent", 
    "_R_BACKPORT_TOOLTIP", 
    "absolute_import", 
    "bonusFrmt", 
    "constants", 
    "createTooltipData", 
    "dependency", 
    "fillRewards", 
    "first", 
    "getQuestFinishTimeLeft", 
    "postbattleFrmt", 
    "replaceNoneKwargsModel", 
    "showRewardPathView", 
    "time_utils", 
    "typing"
  ]
}

**Additional Topics:** Equipment and Consumables, Missions and Objectives

### last_stand.gui.impl.lobby.gsw_cards.quests_card_presenter.BackportTooltipWindow

- Type: class
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "attribute_count": 4, 
  "attribute_names": [], 
  "bases": [
    "gui.impl.pub.window_impl.WindowImpl"
  ]
}

**Additional Topics:** Equipment and Consumables, Missions and Objectives

### last_stand.gui.impl.lobby.gsw_cards.quests_card_presenter.DailyMissionsSettings

- Type: class
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "attribute_count": 10, 
  "attribute_names": [
    "BADGE_MISSION_QUEST", 
    "DAILY_MISSION_QUEST_PREFIX", 
    "DAILY_MISSION_TOKEN_FORMAT", 
    "DAILY_MISSION_TOKEN_PREFIX", 
    "DAILY_MISSION_TOKEN_TTL", 
    "TOKEN_LIMIT"
  ], 
  "bases": [
    "__builtin__.object"
  ]
}

**Additional Topics:** Missions and Objectives, Equipment and Consumables, Resources and Configuration, XML and Game Configuration

### last_stand.gui.impl.lobby.gsw_cards.quests_card_presenter.DailyQuestsTooltip

- Type: class
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "attribute_count": 13, 
  "attribute_names": [
    "_MAX_BONUSES_IN_VIEW", 
    "_abc_cache", 
    "_abc_negative_cache", 
    "_abc_negative_cache_version", 
    "_abc_registry", 
    "_onLoading", 
    "lsCtrl", 
    "viewModel"
  ], 
  "bases": [
    "gui.impl.pub.view_impl.ViewImpl"
  ]
}

**Additional Topics:** Equipment and Consumables, Missions and Objectives

### last_stand.gui.impl.lobby.gsw_cards.quests_card_presenter.DailyQuestsTooltip._onLoading

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, *args, **kwargs)

**Attributes and Metadata (JSON):**

{
  "owner_class": "last_stand.gui.impl.lobby.gsw_cards.quests_card_presenter.DailyQuestsTooltip"
}

**Additional Topics:** Equipment and Consumables, Missions and Objectives

### last_stand.gui.impl.lobby.gsw_cards.quests_card_presenter.DailyQuestsTooltip.viewModel

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "last_stand.gui.impl.lobby.gsw_cards.quests_card_presenter.DailyQuestsTooltip"
}

**Additional Topics:** Battle Modes and Scenarios, Equipment and Consumables, Missions and Objectives

### last_stand.gui.impl.lobby.gsw_cards.quests_card_presenter.IEventsCache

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

### last_stand.gui.impl.lobby.gsw_cards.quests_card_presenter.IEventsCache.clear

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "last_stand.gui.impl.lobby.gsw_cards.quests_card_presenter.IEventsCache"
}

**Additional Topics:** Equipment and Consumables, Events and Handlers, Missions and Objectives

### last_stand.gui.impl.lobby.gsw_cards.quests_card_presenter.IEventsCache.dailyQuests

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "last_stand.gui.impl.lobby.gsw_cards.quests_card_presenter.IEventsCache"
}

**Additional Topics:** Equipment and Consumables, Events and Handlers, Missions and Objectives

### last_stand.gui.impl.lobby.gsw_cards.quests_card_presenter.IEventsCache.fini

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "last_stand.gui.impl.lobby.gsw_cards.quests_card_presenter.IEventsCache"
}

**Additional Topics:** Equipment and Consumables, Events and Handlers, Missions and Objectives

### last_stand.gui.impl.lobby.gsw_cards.quests_card_presenter.IEventsCache.getActionEntities

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "last_stand.gui.impl.lobby.gsw_cards.quests_card_presenter.IEventsCache"
}

**Additional Topics:** Equipment and Consumables, Events and Handlers, Missions and Objectives

### last_stand.gui.impl.lobby.gsw_cards.quests_card_presenter.IEventsCache.getActions

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "last_stand.gui.impl.lobby.gsw_cards.quests_card_presenter.IEventsCache"
}

**Additional Topics:** Equipment and Consumables, Events and Handlers, Missions and Objectives

### last_stand.gui.impl.lobby.gsw_cards.quests_card_presenter.IEventsCache.getActiveQuests

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "last_stand.gui.impl.lobby.gsw_cards.quests_card_presenter.IEventsCache"
}

**Additional Topics:** Equipment and Consumables, Events and Handlers, Missions and Objectives

### last_stand.gui.impl.lobby.gsw_cards.quests_card_presenter.IEventsCache.getAdvisableQuests

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "last_stand.gui.impl.lobby.gsw_cards.quests_card_presenter.IEventsCache"
}

**Additional Topics:** Equipment and Consumables, Events and Handlers, Missions and Objectives

### last_stand.gui.impl.lobby.gsw_cards.quests_card_presenter.IEventsCache.getAffectedAction

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, item)

**Attributes and Metadata (JSON):**

{
  "owner_class": "last_stand.gui.impl.lobby.gsw_cards.quests_card_presenter.IEventsCache"
}

**Additional Topics:** Equipment and Consumables, Events and Handlers, Missions and Objectives

### last_stand.gui.impl.lobby.gsw_cards.quests_card_presenter.IEventsCache.getAllEvents

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "last_stand.gui.impl.lobby.gsw_cards.quests_card_presenter.IEventsCache"
}

**Additional Topics:** Equipment and Consumables, Events and Handlers, Missions and Objectives

### last_stand.gui.impl.lobby.gsw_cards.quests_card_presenter.IEventsCache.getAllQuests

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "last_stand.gui.impl.lobby.gsw_cards.quests_card_presenter.IEventsCache"
}

**Additional Topics:** Equipment and Consumables, Events and Handlers, Missions and Objectives

### last_stand.gui.impl.lobby.gsw_cards.quests_card_presenter.IEventsCache.getAnnouncedActions

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "last_stand.gui.impl.lobby.gsw_cards.quests_card_presenter.IEventsCache"
}

**Additional Topics:** Equipment and Consumables, Events and Handlers, Missions and Objectives

### last_stand.gui.impl.lobby.gsw_cards.quests_card_presenter.IEventsCache.getBalancedSquadBounds

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "last_stand.gui.impl.lobby.gsw_cards.quests_card_presenter.IEventsCache"
}

**Additional Topics:** Equipment and Consumables, Events and Handlers, Missions and Objectives

### last_stand.gui.impl.lobby.gsw_cards.quests_card_presenter.IEventsCache.getBattleQuests

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "last_stand.gui.impl.lobby.gsw_cards.quests_card_presenter.IEventsCache"
}

**Additional Topics:** Battle Logic, Equipment and Consumables, Events and Handlers, Missions and Objectives

### last_stand.gui.impl.lobby.gsw_cards.quests_card_presenter.IEventsCache.getBoosterAction

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "last_stand.gui.impl.lobby.gsw_cards.quests_card_presenter.IEventsCache"
}

**Additional Topics:** Equipment and Consumables, Events and Handlers, Missions and Objectives

### last_stand.gui.impl.lobby.gsw_cards.quests_card_presenter.IEventsCache.getCompensation

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, tokenID)

**Attributes and Metadata (JSON):**

{
  "owner_class": "last_stand.gui.impl.lobby.gsw_cards.quests_card_presenter.IEventsCache"
}

**Additional Topics:** Equipment and Consumables, Events and Handlers, Missions and Objectives

### last_stand.gui.impl.lobby.gsw_cards.quests_card_presenter.IEventsCache.getCurrentEvents

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "last_stand.gui.impl.lobby.gsw_cards.quests_card_presenter.IEventsCache"
}

**Additional Topics:** Equipment and Consumables, Events and Handlers, Missions and Objectives

### last_stand.gui.impl.lobby.gsw_cards.quests_card_presenter.IEventsCache.getDailyEpicQuest

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "last_stand.gui.impl.lobby.gsw_cards.quests_card_presenter.IEventsCache"
}

**Additional Topics:** Equipment and Consumables, Events and Handlers, Missions and Objectives

### last_stand.gui.impl.lobby.gsw_cards.quests_card_presenter.IEventsCache.getDailyQuests

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "last_stand.gui.impl.lobby.gsw_cards.quests_card_presenter.IEventsCache"
}

**Additional Topics:** Equipment and Consumables, Events and Handlers, Missions and Objectives

### last_stand.gui.impl.lobby.gsw_cards.quests_card_presenter.IEventsCache.getEconomicsAction

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, name)

**Attributes and Metadata (JSON):**

{
  "owner_class": "last_stand.gui.impl.lobby.gsw_cards.quests_card_presenter.IEventsCache"
}

**Additional Topics:** Equipment and Consumables, Events and Handlers, Missions and Objectives

### last_stand.gui.impl.lobby.gsw_cards.quests_card_presenter.IEventsCache.getEvents

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "last_stand.gui.impl.lobby.gsw_cards.quests_card_presenter.IEventsCache"
}

**Additional Topics:** Equipment and Consumables, Events and Handlers, Missions and Objectives

### last_stand.gui.impl.lobby.gsw_cards.quests_card_presenter.IEventsCache.getFutureEvents

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "last_stand.gui.impl.lobby.gsw_cards.quests_card_presenter.IEventsCache"
}

**Additional Topics:** Equipment and Consumables, Events and Handlers, Missions and Objectives

### last_stand.gui.impl.lobby.gsw_cards.quests_card_presenter.IEventsCache.getGroups

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "last_stand.gui.impl.lobby.gsw_cards.quests_card_presenter.IEventsCache"
}

**Additional Topics:** Equipment and Consumables, Events and Handlers, Missions and Objectives

### last_stand.gui.impl.lobby.gsw_cards.quests_card_presenter.IEventsCache.getHiddenQuests

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "last_stand.gui.impl.lobby.gsw_cards.quests_card_presenter.IEventsCache"
}

**Additional Topics:** Equipment and Consumables, Events and Handlers, Missions and Objectives

### last_stand.gui.impl.lobby.gsw_cards.quests_card_presenter.IEventsCache.getItemAction

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "last_stand.gui.impl.lobby.gsw_cards.quests_card_presenter.IEventsCache"
}

**Additional Topics:** Equipment and Consumables, Events and Handlers, Missions and Objectives

### last_stand.gui.impl.lobby.gsw_cards.quests_card_presenter.IEventsCache.getLobbyHeaderTabCounter

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "last_stand.gui.impl.lobby.gsw_cards.quests_card_presenter.IEventsCache"
}

**Additional Topics:** Statistics and Analytics, Equipment and Consumables, Events and Handlers, Missions and Objectives

### last_stand.gui.impl.lobby.gsw_cards.quests_card_presenter.IEventsCache.getLockedPersonalMissions

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "last_stand.gui.impl.lobby.gsw_cards.quests_card_presenter.IEventsCache"
}

**Additional Topics:** Missions and Objectives

### last_stand.gui.impl.lobby.gsw_cards.quests_card_presenter.IEventsCache.getLockedQuestTypes

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, branch)

**Attributes and Metadata (JSON):**

{
  "owner_class": "last_stand.gui.impl.lobby.gsw_cards.quests_card_presenter.IEventsCache"
}

**Additional Topics:** Equipment and Consumables, Events and Handlers, Missions and Objectives

### last_stand.gui.impl.lobby.gsw_cards.quests_card_presenter.IEventsCache.getMotiveQuests

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "last_stand.gui.impl.lobby.gsw_cards.quests_card_presenter.IEventsCache"
}

**Additional Topics:** Equipment and Consumables, Events and Handlers, Missions and Objectives

### last_stand.gui.impl.lobby.gsw_cards.quests_card_presenter.IEventsCache.getPersonalMissions

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "last_stand.gui.impl.lobby.gsw_cards.quests_card_presenter.IEventsCache"
}

**Additional Topics:** Missions and Objectives

### last_stand.gui.impl.lobby.gsw_cards.quests_card_presenter.IEventsCache.getPremiumQuests

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "last_stand.gui.impl.lobby.gsw_cards.quests_card_presenter.IEventsCache"
}

**Additional Topics:** Equipment and Consumables, Events and Handlers, Missions and Objectives, Store and Purchases

### last_stand.gui.impl.lobby.gsw_cards.quests_card_presenter.IEventsCache.getProgressiveReward

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "last_stand.gui.impl.lobby.gsw_cards.quests_card_presenter.IEventsCache"
}

**Additional Topics:** Equipment and Consumables, Events and Handlers, Missions and Objectives, Progression and Economy

### last_stand.gui.impl.lobby.gsw_cards.quests_card_presenter.IEventsCache.getQuestByID

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, qID)

**Attributes and Metadata (JSON):**

{
  "owner_class": "last_stand.gui.impl.lobby.gsw_cards.quests_card_presenter.IEventsCache"
}

**Additional Topics:** Equipment and Consumables, Events and Handlers, Missions and Objectives

### last_stand.gui.impl.lobby.gsw_cards.quests_card_presenter.IEventsCache.getQuests

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "last_stand.gui.impl.lobby.gsw_cards.quests_card_presenter.IEventsCache"
}

**Additional Topics:** Equipment and Consumables, Events and Handlers, Missions and Objectives

### last_stand.gui.impl.lobby.gsw_cards.quests_card_presenter.IEventsCache.getQuestsByIDs

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, qIDs)

**Attributes and Metadata (JSON):**

{
  "owner_class": "last_stand.gui.impl.lobby.gsw_cards.quests_card_presenter.IEventsCache"
}

**Additional Topics:** Equipment and Consumables, Events and Handlers, Missions and Objectives

### last_stand.gui.impl.lobby.gsw_cards.quests_card_presenter.IEventsCache.getQuestsByTokenBonus

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, token)

**Attributes and Metadata (JSON):**

{
  "owner_class": "last_stand.gui.impl.lobby.gsw_cards.quests_card_presenter.IEventsCache"
}

**Additional Topics:** Equipment and Consumables, Events and Handlers, Missions and Objectives

### last_stand.gui.impl.lobby.gsw_cards.quests_card_presenter.IEventsCache.getQuestsByTokenRequirement

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, token)

**Attributes and Metadata (JSON):**

{
  "owner_class": "last_stand.gui.impl.lobby.gsw_cards.quests_card_presenter.IEventsCache"
}

**Additional Topics:** Equipment and Consumables, Events and Handlers, Missions and Objectives

### last_stand.gui.impl.lobby.gsw_cards.quests_card_presenter.IEventsCache.getQuestsDossierBonuses

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "last_stand.gui.impl.lobby.gsw_cards.quests_card_presenter.IEventsCache"
}

**Additional Topics:** Equipment and Consumables, Events and Handlers, Missions and Objectives

### last_stand.gui.impl.lobby.gsw_cards.quests_card_presenter.IEventsCache.getRankedQuests

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "last_stand.gui.impl.lobby.gsw_cards.quests_card_presenter.IEventsCache"
}

**Additional Topics:** Battle Modes and Scenarios, Equipment and Consumables, Events and Handlers, Missions and Objectives

### last_stand.gui.impl.lobby.gsw_cards.quests_card_presenter.IEventsCache.getRentAction

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, item, rentPackage)

**Attributes and Metadata (JSON):**

{
  "owner_class": "last_stand.gui.impl.lobby.gsw_cards.quests_card_presenter.IEventsCache"
}

**Additional Topics:** Equipment and Consumables, Events and Handlers, Missions and Objectives

### last_stand.gui.impl.lobby.gsw_cards.quests_card_presenter.IEventsCache.getSquadBonusLevelDistance

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "last_stand.gui.impl.lobby.gsw_cards.quests_card_presenter.IEventsCache"
}

**Additional Topics:** Equipment and Consumables, Events and Handlers, Missions and Objectives

### last_stand.gui.impl.lobby.gsw_cards.quests_card_presenter.IEventsCache.getSquadPenaltyLevelDistance

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "last_stand.gui.impl.lobby.gsw_cards.quests_card_presenter.IEventsCache"
}

**Additional Topics:** Equipment and Consumables, Events and Handlers, Missions and Objectives

### last_stand.gui.impl.lobby.gsw_cards.quests_card_presenter.IEventsCache.getSquadXPFactor

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "last_stand.gui.impl.lobby.gsw_cards.quests_card_presenter.IEventsCache"
}

**Additional Topics:** Equipment and Consumables, Events and Handlers, Missions and Objectives

### last_stand.gui.impl.lobby.gsw_cards.quests_card_presenter.IEventsCache.getSquadZeroBonuses

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "last_stand.gui.impl.lobby.gsw_cards.quests_card_presenter.IEventsCache"
}

**Additional Topics:** Equipment and Consumables, Events and Handlers, Missions and Objectives

### last_stand.gui.impl.lobby.gsw_cards.quests_card_presenter.IEventsCache.getUngroupedBasicQuestByID

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, qID)

**Attributes and Metadata (JSON):**

{
  "owner_class": "last_stand.gui.impl.lobby.gsw_cards.quests_card_presenter.IEventsCache"
}

**Additional Topics:** Equipment and Consumables, Events and Handlers, Missions and Objectives

### last_stand.gui.impl.lobby.gsw_cards.quests_card_presenter.IEventsCache.getWeeklyQuests

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "last_stand.gui.impl.lobby.gsw_cards.quests_card_presenter.IEventsCache"
}

**Additional Topics:** Equipment and Consumables, Events and Handlers, Missions and Objectives

### last_stand.gui.impl.lobby.gsw_cards.quests_card_presenter.IEventsCache.hasQuestDelayedRewards

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, questID)

**Attributes and Metadata (JSON):**

{
  "owner_class": "last_stand.gui.impl.lobby.gsw_cards.quests_card_presenter.IEventsCache"
}

**Additional Topics:** Equipment and Consumables, Events and Handlers, Missions and Objectives, Progression and Economy

### last_stand.gui.impl.lobby.gsw_cards.quests_card_presenter.IEventsCache.init

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "last_stand.gui.impl.lobby.gsw_cards.quests_card_presenter.IEventsCache"
}

**Additional Topics:** Equipment and Consumables, Events and Handlers, Missions and Objectives

### last_stand.gui.impl.lobby.gsw_cards.quests_card_presenter.IEventsCache.isBalancedSquadEnabled

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "last_stand.gui.impl.lobby.gsw_cards.quests_card_presenter.IEventsCache"
}

**Additional Topics:** Equipment and Consumables, Events and Handlers, Missions and Objectives

### last_stand.gui.impl.lobby.gsw_cards.quests_card_presenter.IEventsCache.isSquadXpFactorsEnabled

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "last_stand.gui.impl.lobby.gsw_cards.quests_card_presenter.IEventsCache"
}

**Additional Topics:** Equipment and Consumables, Events and Handlers, Missions and Objectives

### last_stand.gui.impl.lobby.gsw_cards.quests_card_presenter.IEventsCache.isStarted

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "last_stand.gui.impl.lobby.gsw_cards.quests_card_presenter.IEventsCache"
}

**Additional Topics:** Equipment and Consumables, Events and Handlers, Missions and Objectives

### last_stand.gui.impl.lobby.gsw_cards.quests_card_presenter.IEventsCache.prefetcher

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "last_stand.gui.impl.lobby.gsw_cards.quests_card_presenter.IEventsCache"
}

**Additional Topics:** Equipment and Consumables, Events and Handlers, Missions and Objectives

### last_stand.gui.impl.lobby.gsw_cards.quests_card_presenter.IEventsCache.questsProgress

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "last_stand.gui.impl.lobby.gsw_cards.quests_card_presenter.IEventsCache"
}

**Additional Topics:** Equipment and Consumables, Events and Handlers, Missions and Objectives

### last_stand.gui.impl.lobby.gsw_cards.quests_card_presenter.IEventsCache.start

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "last_stand.gui.impl.lobby.gsw_cards.quests_card_presenter.IEventsCache"
}

**Additional Topics:** Equipment and Consumables, Events and Handlers, Missions and Objectives

### last_stand.gui.impl.lobby.gsw_cards.quests_card_presenter.IEventsCache.stop

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "last_stand.gui.impl.lobby.gsw_cards.quests_card_presenter.IEventsCache"
}

**Additional Topics:** Equipment and Consumables, Events and Handlers, Missions and Objectives

### last_stand.gui.impl.lobby.gsw_cards.quests_card_presenter.IEventsCache.update

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "last_stand.gui.impl.lobby.gsw_cards.quests_card_presenter.IEventsCache"
}

**Additional Topics:** Equipment and Consumables, Events and Handlers, Missions and Objectives

### last_stand.gui.impl.lobby.gsw_cards.quests_card_presenter.IEventsCache.waitForSync

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "last_stand.gui.impl.lobby.gsw_cards.quests_card_presenter.IEventsCache"
}

**Additional Topics:** Client-Server Communication, Equipment and Consumables, Events and Handlers, Missions and Objectives

### last_stand.gui.impl.lobby.gsw_cards.quests_card_presenter.ILSController

- Type: class
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "attribute_count": 25, 
  "attribute_names": [
    "getConfig", 
    "getModeSettings", 
    "getSuitableVehicles", 
    "getVehiclesConfig", 
    "getVehiclesCriteria", 
    "isAvailable", 
    "isBattlesEnabled", 
    "isEnabled", 
    "isEventPrb", 
    "isHangar3dPointRewardVisible", 
    "isHangar3dPointVisible", 
    "isInfoPageEnabled", 
    "isIntroVideoEnabled", 
    "isLootBoxEntryPointEnabled", 
    "isMetaInfoEnabled", 
    "isParallaxEnabled", 
    "isPromoScreenEnabled", 
    "lootBoxesEvent", 
    "onEventDisabled", 
    "onSettingsUpdate", 
    "openHangar", 
    "selectBattle", 
    "selectRandomMode"
  ], 
  "bases": [
    "skeletons.gui.game_control.IGameController"
  ]
}

**Additional Topics:** Entities and Components, Equipment and Consumables, Missions and Objectives

### last_stand.gui.impl.lobby.gsw_cards.quests_card_presenter.ILSController.getConfig

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "last_stand.gui.impl.lobby.gsw_cards.quests_card_presenter.ILSController"
}

**Additional Topics:** Entities and Components, Equipment and Consumables, Missions and Objectives, Resources and Configuration

### last_stand.gui.impl.lobby.gsw_cards.quests_card_presenter.ILSController.getModeSettings

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "last_stand.gui.impl.lobby.gsw_cards.quests_card_presenter.ILSController"
}

**Additional Topics:** Battle Modes and Scenarios, Entities and Components, Equipment and Consumables, Missions and Objectives

### last_stand.gui.impl.lobby.gsw_cards.quests_card_presenter.ILSController.getSuitableVehicles

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "last_stand.gui.impl.lobby.gsw_cards.quests_card_presenter.ILSController"
}

**Additional Topics:** Entities and Components, Equipment and Consumables, Missions and Objectives, Vehicles

### last_stand.gui.impl.lobby.gsw_cards.quests_card_presenter.ILSController.getVehiclesConfig

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "last_stand.gui.impl.lobby.gsw_cards.quests_card_presenter.ILSController"
}

**Additional Topics:** Entities and Components, Equipment and Consumables, Missions and Objectives, Resources and Configuration

### last_stand.gui.impl.lobby.gsw_cards.quests_card_presenter.ILSController.getVehiclesCriteria

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "last_stand.gui.impl.lobby.gsw_cards.quests_card_presenter.ILSController"
}

**Additional Topics:** Entities and Components, Equipment and Consumables, Missions and Objectives, Vehicles

### last_stand.gui.impl.lobby.gsw_cards.quests_card_presenter.ILSController.isAvailable

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "last_stand.gui.impl.lobby.gsw_cards.quests_card_presenter.ILSController"
}

**Additional Topics:** Entities and Components, Equipment and Consumables, Missions and Objectives

### last_stand.gui.impl.lobby.gsw_cards.quests_card_presenter.ILSController.isBattlesEnabled

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "last_stand.gui.impl.lobby.gsw_cards.quests_card_presenter.ILSController"
}

**Additional Topics:** Battle Logic, Entities and Components, Equipment and Consumables, Missions and Objectives

### last_stand.gui.impl.lobby.gsw_cards.quests_card_presenter.ILSController.isEnabled

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "last_stand.gui.impl.lobby.gsw_cards.quests_card_presenter.ILSController"
}

**Additional Topics:** Entities and Components, Equipment and Consumables, Missions and Objectives

### last_stand.gui.impl.lobby.gsw_cards.quests_card_presenter.ILSController.isEventPrb

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "last_stand.gui.impl.lobby.gsw_cards.quests_card_presenter.ILSController"
}

**Additional Topics:** Entities and Components, Equipment and Consumables, Events and Handlers, Missions and Objectives

### last_stand.gui.impl.lobby.gsw_cards.quests_card_presenter.ILSController.isHangar3dPointRewardVisible

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "last_stand.gui.impl.lobby.gsw_cards.quests_card_presenter.ILSController"
}

**Additional Topics:** Entities and Components, Equipment and Consumables, Hangar and Garage, Missions and Objectives

### last_stand.gui.impl.lobby.gsw_cards.quests_card_presenter.ILSController.isHangar3dPointVisible

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "last_stand.gui.impl.lobby.gsw_cards.quests_card_presenter.ILSController"
}

**Additional Topics:** Entities and Components, Equipment and Consumables, Hangar and Garage, Missions and Objectives

### last_stand.gui.impl.lobby.gsw_cards.quests_card_presenter.ILSController.isInfoPageEnabled

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "last_stand.gui.impl.lobby.gsw_cards.quests_card_presenter.ILSController"
}

**Additional Topics:** Entities and Components, Equipment and Consumables, Missions and Objectives

### last_stand.gui.impl.lobby.gsw_cards.quests_card_presenter.ILSController.isIntroVideoEnabled

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "last_stand.gui.impl.lobby.gsw_cards.quests_card_presenter.ILSController"
}

**Additional Topics:** Entities and Components, Equipment and Consumables, Missions and Objectives

### last_stand.gui.impl.lobby.gsw_cards.quests_card_presenter.ILSController.isLootBoxEntryPointEnabled

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "last_stand.gui.impl.lobby.gsw_cards.quests_card_presenter.ILSController"
}

**Additional Topics:** Entities and Components, Equipment and Consumables, Missions and Objectives

### last_stand.gui.impl.lobby.gsw_cards.quests_card_presenter.ILSController.isMetaInfoEnabled

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "last_stand.gui.impl.lobby.gsw_cards.quests_card_presenter.ILSController"
}

**Additional Topics:** Entities and Components, Equipment and Consumables, Missions and Objectives

### last_stand.gui.impl.lobby.gsw_cards.quests_card_presenter.ILSController.isParallaxEnabled

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "last_stand.gui.impl.lobby.gsw_cards.quests_card_presenter.ILSController"
}

**Additional Topics:** Entities and Components, Equipment and Consumables, Missions and Objectives

### last_stand.gui.impl.lobby.gsw_cards.quests_card_presenter.ILSController.isPromoScreenEnabled

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "last_stand.gui.impl.lobby.gsw_cards.quests_card_presenter.ILSController"
}

**Additional Topics:** Entities and Components, Equipment and Consumables, Missions and Objectives

### last_stand.gui.impl.lobby.gsw_cards.quests_card_presenter.ILSController.lootBoxesEvent

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "last_stand.gui.impl.lobby.gsw_cards.quests_card_presenter.ILSController"
}

**Additional Topics:** Entities and Components, Equipment and Consumables, Events and Handlers, Missions and Objectives

### last_stand.gui.impl.lobby.gsw_cards.quests_card_presenter.ILSController.openHangar

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "last_stand.gui.impl.lobby.gsw_cards.quests_card_presenter.ILSController"
}

**Additional Topics:** Entities and Components, Equipment and Consumables, Hangar and Garage, Missions and Objectives

### last_stand.gui.impl.lobby.gsw_cards.quests_card_presenter.ILSController.selectBattle

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, *args, **kwargs)

**Attributes and Metadata (JSON):**

{
  "owner_class": "last_stand.gui.impl.lobby.gsw_cards.quests_card_presenter.ILSController"
}

**Additional Topics:** Battle Logic, Entities and Components, Equipment and Consumables, Missions and Objectives

### last_stand.gui.impl.lobby.gsw_cards.quests_card_presenter.ILSController.selectRandomMode

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "last_stand.gui.impl.lobby.gsw_cards.quests_card_presenter.ILSController"
}

**Additional Topics:** Battle Modes and Scenarios, Entities and Components, Equipment and Consumables, Missions and Objectives

### last_stand.gui.impl.lobby.gsw_cards.quests_card_presenter.ILSQuestsUICache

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

**Additional Topics:** Equipment and Consumables, Missions and Objectives

### last_stand.gui.impl.lobby.gsw_cards.quests_card_presenter.ILSQuestsUICache.getQuests

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "last_stand.gui.impl.lobby.gsw_cards.quests_card_presenter.ILSQuestsUICache"
}

**Additional Topics:** Equipment and Consumables, Missions and Objectives

### last_stand.gui.impl.lobby.gsw_cards.quests_card_presenter.MISSIONS_ALIASES

- Type: class
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "attribute_count": 28, 
  "attribute_names": [
    "ACHIEVEMENT", 
    "ACHIEVEMENT_RENDERER", 
    "ALTERNATIVE_CONDITIONS_SEPARATOR", 
    "ANG_GROUP_BIG_LINKAGE", 
    "ANG_GROUP_DETAILED_LINKAGE", 
    "ANG_GROUP_LINKAGE", 
    "BATTLE_CONDITION", 
    "BATTLE_CONDITION_SMALL", 
    "CUMULATIVE", 
    "GROUPBY_LEVEL_RENDERER", 
    "GROUPBY_NATION_RENDERER", 
    "GROUPBY_VEHICLE_RENDERER", 
    "GROUPBY_VEH_TYPE_RENDERER", 
    "MINIMIZED_BATTLE_CONDITION", 
    "MINIMIZED_TOKEN_CONDITION", 
    "MISSION_RENDERER_WIDTH_LARGE", 
    "MISSION_RENDERER_WIDTH_SMALL", 
    "MISSION_RENDERER_WIDTH_SWITCH", 
    "NONE", 
    "OR_CONDITIONS_SEPARATOR", 
    "TOKENS_GROUP_BIG_LINKAGE", 
    "TOKEN_CONDITION", 
    "VEHICLE_ITEM_RENDERER", 
    "VEHICLE_TYPE_RENDERER"
  ], 
  "bases": [
    "__builtin__.object"
  ]
}

**Additional Topics:** Missions and Objectives, Equipment and Consumables

### last_stand.gui.impl.lobby.gsw_cards.quests_card_presenter.PointsTooltipView

- Type: class
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "attribute_count": 15, 
  "attribute_names": [
    "_PointsTooltipView__ctx", 
    "_PointsTooltipView__isPostBattle", 
    "_abc_cache", 
    "_abc_negative_cache", 
    "_abc_negative_cache_version", 
    "_abc_registry", 
    "_onLoading", 
    "lsCtrl", 
    "lsShopCtrl", 
    "viewModel"
  ], 
  "bases": [
    "gui.impl.pub.view_impl.ViewImpl"
  ]
}

**Additional Topics:** Equipment and Consumables, Missions and Objectives

### last_stand.gui.impl.lobby.gsw_cards.quests_card_presenter.PointsTooltipView._onLoading

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, *args, **kwargs)

**Attributes and Metadata (JSON):**

{
  "owner_class": "last_stand.gui.impl.lobby.gsw_cards.quests_card_presenter.PointsTooltipView"
}

**Additional Topics:** Equipment and Consumables, Missions and Objectives

### last_stand.gui.impl.lobby.gsw_cards.quests_card_presenter.PointsTooltipView.viewModel

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "last_stand.gui.impl.lobby.gsw_cards.quests_card_presenter.PointsTooltipView"
}

**Additional Topics:** Battle Modes and Scenarios, Equipment and Consumables, Missions and Objectives

### last_stand.gui.impl.lobby.gsw_cards.quests_card_presenter.QuestsCardPresenter

- Type: class
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "attribute_count": 33, 
  "attribute_names": [
    "_MAX_BONUSES_IN_VIEW", 
    "_QuestsCardPresenter__eventsCache", 
    "_QuestsCardPresenter__fillViewModel", 
    "_QuestsCardPresenter__getActiveQuest", 
    "_QuestsCardPresenter__getFirstBonusConditionCumulativeProgress", 
    "_QuestsCardPresenter__getFirstConditionIcon", 
    "_QuestsCardPresenter__getTimeToStatusChange", 
    "_QuestsCardPresenter__initQuest", 
    "_QuestsCardPresenter__isDailyQuest", 
    "_QuestsCardPresenter__lsCtrl", 
    "_QuestsCardPresenter__onClick", 
    "_QuestsCardPresenter__onMarkAsViewed", 
    "_QuestsCardPresenter__onNotifyStatusChange", 
    "_QuestsCardPresenter__onSyncQuestCompleted", 
    "_QuestsCardPresenter__onTokensUpdated", 
    "_QuestsCardPresenter__questsCache", 
    "_QuestsCardPresenter__setWidgetState", 
    "_abc_cache", 
    "_abc_negative_cache", 
    "_abc_negative_cache_version", 
    "_abc_registry", 
    "_finalize", 
    "_getCallbacks", 
    "_getEvents", 
    "_getFirstConditionKeyName", 
    "_init", 
    "_onLoading", 
    "createToolTip", 
    "createToolTipContent"
  ], 
  "bases": [
    "gui.impl.lobby.user_missions.hangar_widget.presenters.base_child_presenter.UserMissionChildPresenter", 
    "gui.impl.pub.view_component.ViewComponent"
  ]
}

**Additional Topics:** Equipment and Consumables, Missions and Objectives

### last_stand.gui.impl.lobby.gsw_cards.quests_card_presenter.QuestsCardPresenter._QuestsCardPresenter__fillViewModel

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, quest)

**Attributes and Metadata (JSON):**

{
  "owner_class": "last_stand.gui.impl.lobby.gsw_cards.quests_card_presenter.QuestsCardPresenter"
}

**Additional Topics:** Battle Modes and Scenarios, Equipment and Consumables, Missions and Objectives

### last_stand.gui.impl.lobby.gsw_cards.quests_card_presenter.QuestsCardPresenter._QuestsCardPresenter__getActiveQuest

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, checker)

**Attributes and Metadata (JSON):**

{
  "owner_class": "last_stand.gui.impl.lobby.gsw_cards.quests_card_presenter.QuestsCardPresenter"
}

**Additional Topics:** Equipment and Consumables, Missions and Objectives

### last_stand.gui.impl.lobby.gsw_cards.quests_card_presenter.QuestsCardPresenter._QuestsCardPresenter__getFirstBonusConditionCumulativeProgress

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, quest)

**Attributes and Metadata (JSON):**

{
  "owner_class": "last_stand.gui.impl.lobby.gsw_cards.quests_card_presenter.QuestsCardPresenter"
}

**Additional Topics:** Equipment and Consumables, Missions and Objectives

### last_stand.gui.impl.lobby.gsw_cards.quests_card_presenter.QuestsCardPresenter._QuestsCardPresenter__getFirstConditionIcon

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, quest, questConditions, formatter)

**Attributes and Metadata (JSON):**

{
  "owner_class": "last_stand.gui.impl.lobby.gsw_cards.quests_card_presenter.QuestsCardPresenter"
}

**Additional Topics:** Equipment and Consumables, Missions and Objectives

### last_stand.gui.impl.lobby.gsw_cards.quests_card_presenter.QuestsCardPresenter._QuestsCardPresenter__getTimeToStatusChange

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "last_stand.gui.impl.lobby.gsw_cards.quests_card_presenter.QuestsCardPresenter"
}

**Additional Topics:** Equipment and Consumables, Missions and Objectives

### last_stand.gui.impl.lobby.gsw_cards.quests_card_presenter.QuestsCardPresenter._QuestsCardPresenter__initQuest

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "last_stand.gui.impl.lobby.gsw_cards.quests_card_presenter.QuestsCardPresenter"
}

**Additional Topics:** Equipment and Consumables, Missions and Objectives

### last_stand.gui.impl.lobby.gsw_cards.quests_card_presenter.QuestsCardPresenter._QuestsCardPresenter__isDailyQuest

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (questID)

**Attributes and Metadata (JSON):**

{
  "owner_class": "last_stand.gui.impl.lobby.gsw_cards.quests_card_presenter.QuestsCardPresenter"
}

**Additional Topics:** Equipment and Consumables, Missions and Objectives

### last_stand.gui.impl.lobby.gsw_cards.quests_card_presenter.QuestsCardPresenter._QuestsCardPresenter__onClick

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "last_stand.gui.impl.lobby.gsw_cards.quests_card_presenter.QuestsCardPresenter"
}

**Additional Topics:** Equipment and Consumables, Missions and Objectives

### last_stand.gui.impl.lobby.gsw_cards.quests_card_presenter.QuestsCardPresenter._QuestsCardPresenter__onMarkAsViewed

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "last_stand.gui.impl.lobby.gsw_cards.quests_card_presenter.QuestsCardPresenter"
}

**Additional Topics:** Equipment and Consumables, Missions and Objectives

### last_stand.gui.impl.lobby.gsw_cards.quests_card_presenter.QuestsCardPresenter._QuestsCardPresenter__onNotifyStatusChange

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "last_stand.gui.impl.lobby.gsw_cards.quests_card_presenter.QuestsCardPresenter"
}

**Additional Topics:** Equipment and Consumables, Events and Handlers, Missions and Objectives

### last_stand.gui.impl.lobby.gsw_cards.quests_card_presenter.QuestsCardPresenter._QuestsCardPresenter__onSyncQuestCompleted

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "last_stand.gui.impl.lobby.gsw_cards.quests_card_presenter.QuestsCardPresenter"
}

**Additional Topics:** Client-Server Communication, Equipment and Consumables, Missions and Objectives

### last_stand.gui.impl.lobby.gsw_cards.quests_card_presenter.QuestsCardPresenter._QuestsCardPresenter__onTokensUpdated

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, diff)

**Attributes and Metadata (JSON):**

{
  "owner_class": "last_stand.gui.impl.lobby.gsw_cards.quests_card_presenter.QuestsCardPresenter"
}

**Additional Topics:** Equipment and Consumables, Missions and Objectives

### last_stand.gui.impl.lobby.gsw_cards.quests_card_presenter.QuestsCardPresenter._QuestsCardPresenter__setWidgetState

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, *args, **kwargs)

**Attributes and Metadata (JSON):**

{
  "owner_class": "last_stand.gui.impl.lobby.gsw_cards.quests_card_presenter.QuestsCardPresenter"
}

**Additional Topics:** Equipment and Consumables, Missions and Objectives

### last_stand.gui.impl.lobby.gsw_cards.quests_card_presenter.QuestsCardPresenter._finalize

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "last_stand.gui.impl.lobby.gsw_cards.quests_card_presenter.QuestsCardPresenter"
}

**Additional Topics:** Equipment and Consumables, Missions and Objectives

### last_stand.gui.impl.lobby.gsw_cards.quests_card_presenter.QuestsCardPresenter._getCallbacks

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "last_stand.gui.impl.lobby.gsw_cards.quests_card_presenter.QuestsCardPresenter"
}

**Additional Topics:** Client-Server Communication, Equipment and Consumables, Events and Handlers, Missions and Objectives

### last_stand.gui.impl.lobby.gsw_cards.quests_card_presenter.QuestsCardPresenter._getEvents

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "last_stand.gui.impl.lobby.gsw_cards.quests_card_presenter.QuestsCardPresenter"
}

**Additional Topics:** Equipment and Consumables, Events and Handlers, Missions and Objectives

### last_stand.gui.impl.lobby.gsw_cards.quests_card_presenter.QuestsCardPresenter._getFirstConditionKeyName

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, questConditions)

**Attributes and Metadata (JSON):**

{
  "owner_class": "last_stand.gui.impl.lobby.gsw_cards.quests_card_presenter.QuestsCardPresenter"
}

**Additional Topics:** Equipment and Consumables, Missions and Objectives

### last_stand.gui.impl.lobby.gsw_cards.quests_card_presenter.QuestsCardPresenter._init

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "last_stand.gui.impl.lobby.gsw_cards.quests_card_presenter.QuestsCardPresenter"
}

**Additional Topics:** Equipment and Consumables, Missions and Objectives

### last_stand.gui.impl.lobby.gsw_cards.quests_card_presenter.QuestsCardPresenter._onLoading

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, *args, **kwargs)

**Attributes and Metadata (JSON):**

{
  "owner_class": "last_stand.gui.impl.lobby.gsw_cards.quests_card_presenter.QuestsCardPresenter"
}

**Additional Topics:** Equipment and Consumables, Missions and Objectives

### last_stand.gui.impl.lobby.gsw_cards.quests_card_presenter.QuestsCardPresenter.createToolTip

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, event)

**Attributes and Metadata (JSON):**

{
  "owner_class": "last_stand.gui.impl.lobby.gsw_cards.quests_card_presenter.QuestsCardPresenter"
}

**Additional Topics:** Equipment and Consumables, Missions and Objectives

### last_stand.gui.impl.lobby.gsw_cards.quests_card_presenter.QuestsCardPresenter.createToolTipContent

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, event, contentID)

**Attributes and Metadata (JSON):**

{
  "owner_class": "last_stand.gui.impl.lobby.gsw_cards.quests_card_presenter.QuestsCardPresenter"
}

**Additional Topics:** Equipment and Consumables, Missions and Objectives

### last_stand.gui.impl.lobby.gsw_cards.quests_card_presenter.QuestsViewModel

- Type: class
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "attribute_count": 34, 
  "attribute_names": [
    "_initialize", 
    "getAllDailyCompleted", 
    "getAnimateCompletion", 
    "getBonuses", 
    "getBonusesType", 
    "getConditionName", 
    "getCurrentProgress", 
    "getDescription", 
    "getEarned", 
    "getId", 
    "getIsCompleted", 
    "getIsHidden", 
    "getMaximumProgress", 
    "getName", 
    "getResetTime", 
    "onClick", 
    "onMarkAsViewed", 
    "setAllDailyCompleted", 
    "setAnimateCompletion", 
    "setBonuses", 
    "setConditionName", 
    "setCurrentProgress", 
    "setDescription", 
    "setEarned", 
    "setId", 
    "setIsCompleted", 
    "setIsHidden", 
    "setMaximumProgress", 
    "setName", 
    "setResetTime"
  ], 
  "bases": [
    "frameworks.wulf.view.view_model.ViewModel"
  ]
}

**Additional Topics:** Battle Modes and Scenarios, Equipment and Consumables, Missions and Objectives

### last_stand.gui.impl.lobby.gsw_cards.quests_card_presenter.QuestsViewModel._initialize

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "last_stand.gui.impl.lobby.gsw_cards.quests_card_presenter.QuestsViewModel"
}

**Additional Topics:** Battle Modes and Scenarios, Equipment and Consumables, Missions and Objectives

### last_stand.gui.impl.lobby.gsw_cards.quests_card_presenter.QuestsViewModel.getAllDailyCompleted

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "last_stand.gui.impl.lobby.gsw_cards.quests_card_presenter.QuestsViewModel"
}

**Additional Topics:** Battle Modes and Scenarios, Equipment and Consumables, Missions and Objectives

### last_stand.gui.impl.lobby.gsw_cards.quests_card_presenter.QuestsViewModel.getAnimateCompletion

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "last_stand.gui.impl.lobby.gsw_cards.quests_card_presenter.QuestsViewModel"
}

**Additional Topics:** Battle Modes and Scenarios, Equipment and Consumables, Missions and Objectives

### last_stand.gui.impl.lobby.gsw_cards.quests_card_presenter.QuestsViewModel.getBonuses

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "last_stand.gui.impl.lobby.gsw_cards.quests_card_presenter.QuestsViewModel"
}

**Additional Topics:** Battle Modes and Scenarios, Equipment and Consumables, Missions and Objectives

### last_stand.gui.impl.lobby.gsw_cards.quests_card_presenter.QuestsViewModel.getBonusesType

- Type: method
- Evidence Levels: CONFIRMED
- Signature: ()

**Attributes and Metadata (JSON):**

{
  "owner_class": "last_stand.gui.impl.lobby.gsw_cards.quests_card_presenter.QuestsViewModel"
}

**Additional Topics:** Battle Modes and Scenarios, Equipment and Consumables, Missions and Objectives

### last_stand.gui.impl.lobby.gsw_cards.quests_card_presenter.QuestsViewModel.getConditionName

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "last_stand.gui.impl.lobby.gsw_cards.quests_card_presenter.QuestsViewModel"
}

**Additional Topics:** Battle Modes and Scenarios, Equipment and Consumables, Missions and Objectives

### last_stand.gui.impl.lobby.gsw_cards.quests_card_presenter.QuestsViewModel.getCurrentProgress

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "last_stand.gui.impl.lobby.gsw_cards.quests_card_presenter.QuestsViewModel"
}

**Additional Topics:** Battle Modes and Scenarios, Equipment and Consumables, Missions and Objectives

### last_stand.gui.impl.lobby.gsw_cards.quests_card_presenter.QuestsViewModel.getDescription

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "last_stand.gui.impl.lobby.gsw_cards.quests_card_presenter.QuestsViewModel"
}

**Additional Topics:** Battle Modes and Scenarios, Equipment and Consumables, Missions and Objectives

### last_stand.gui.impl.lobby.gsw_cards.quests_card_presenter.QuestsViewModel.getEarned

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "last_stand.gui.impl.lobby.gsw_cards.quests_card_presenter.QuestsViewModel"
}

**Additional Topics:** Battle Modes and Scenarios, Equipment and Consumables, Missions and Objectives

### last_stand.gui.impl.lobby.gsw_cards.quests_card_presenter.QuestsViewModel.getId

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "last_stand.gui.impl.lobby.gsw_cards.quests_card_presenter.QuestsViewModel"
}

**Additional Topics:** Battle Modes and Scenarios, Equipment and Consumables, Missions and Objectives

### last_stand.gui.impl.lobby.gsw_cards.quests_card_presenter.QuestsViewModel.getIsCompleted

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "last_stand.gui.impl.lobby.gsw_cards.quests_card_presenter.QuestsViewModel"
}

**Additional Topics:** Battle Modes and Scenarios, Equipment and Consumables, Missions and Objectives

### last_stand.gui.impl.lobby.gsw_cards.quests_card_presenter.QuestsViewModel.getIsHidden

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "last_stand.gui.impl.lobby.gsw_cards.quests_card_presenter.QuestsViewModel"
}

**Additional Topics:** Battle Modes and Scenarios, Equipment and Consumables, Missions and Objectives

### last_stand.gui.impl.lobby.gsw_cards.quests_card_presenter.QuestsViewModel.getMaximumProgress

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "last_stand.gui.impl.lobby.gsw_cards.quests_card_presenter.QuestsViewModel"
}

**Additional Topics:** Battle Modes and Scenarios, Equipment and Consumables, Missions and Objectives

### last_stand.gui.impl.lobby.gsw_cards.quests_card_presenter.QuestsViewModel.getName

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "last_stand.gui.impl.lobby.gsw_cards.quests_card_presenter.QuestsViewModel"
}

**Additional Topics:** Battle Modes and Scenarios, Equipment and Consumables, Missions and Objectives

### last_stand.gui.impl.lobby.gsw_cards.quests_card_presenter.QuestsViewModel.getResetTime

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "last_stand.gui.impl.lobby.gsw_cards.quests_card_presenter.QuestsViewModel"
}

**Additional Topics:** Battle Modes and Scenarios, Equipment and Consumables, Missions and Objectives

### last_stand.gui.impl.lobby.gsw_cards.quests_card_presenter.QuestsViewModel.setAllDailyCompleted

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, value)

**Attributes and Metadata (JSON):**

{
  "owner_class": "last_stand.gui.impl.lobby.gsw_cards.quests_card_presenter.QuestsViewModel"
}

**Additional Topics:** Battle Modes and Scenarios, Equipment and Consumables, Missions and Objectives

### last_stand.gui.impl.lobby.gsw_cards.quests_card_presenter.QuestsViewModel.setAnimateCompletion

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, value)

**Attributes and Metadata (JSON):**

{
  "owner_class": "last_stand.gui.impl.lobby.gsw_cards.quests_card_presenter.QuestsViewModel"
}

**Additional Topics:** Battle Modes and Scenarios, Equipment and Consumables, Missions and Objectives

### last_stand.gui.impl.lobby.gsw_cards.quests_card_presenter.QuestsViewModel.setBonuses

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, value)

**Attributes and Metadata (JSON):**

{
  "owner_class": "last_stand.gui.impl.lobby.gsw_cards.quests_card_presenter.QuestsViewModel"
}

**Additional Topics:** Battle Modes and Scenarios, Equipment and Consumables, Missions and Objectives

### last_stand.gui.impl.lobby.gsw_cards.quests_card_presenter.QuestsViewModel.setConditionName

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, value)

**Attributes and Metadata (JSON):**

{
  "owner_class": "last_stand.gui.impl.lobby.gsw_cards.quests_card_presenter.QuestsViewModel"
}

**Additional Topics:** Battle Modes and Scenarios, Equipment and Consumables, Missions and Objectives

### last_stand.gui.impl.lobby.gsw_cards.quests_card_presenter.QuestsViewModel.setCurrentProgress

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, value)

**Attributes and Metadata (JSON):**

{
  "owner_class": "last_stand.gui.impl.lobby.gsw_cards.quests_card_presenter.QuestsViewModel"
}

**Additional Topics:** Battle Modes and Scenarios, Equipment and Consumables, Missions and Objectives

### last_stand.gui.impl.lobby.gsw_cards.quests_card_presenter.QuestsViewModel.setDescription

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, value)

**Attributes and Metadata (JSON):**

{
  "owner_class": "last_stand.gui.impl.lobby.gsw_cards.quests_card_presenter.QuestsViewModel"
}

**Additional Topics:** Battle Modes and Scenarios, Equipment and Consumables, Missions and Objectives

### last_stand.gui.impl.lobby.gsw_cards.quests_card_presenter.QuestsViewModel.setEarned

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, value)

**Attributes and Metadata (JSON):**

{
  "owner_class": "last_stand.gui.impl.lobby.gsw_cards.quests_card_presenter.QuestsViewModel"
}

**Additional Topics:** Battle Modes and Scenarios, Equipment and Consumables, Missions and Objectives

### last_stand.gui.impl.lobby.gsw_cards.quests_card_presenter.QuestsViewModel.setId

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, value)

**Attributes and Metadata (JSON):**

{
  "owner_class": "last_stand.gui.impl.lobby.gsw_cards.quests_card_presenter.QuestsViewModel"
}

**Additional Topics:** Battle Modes and Scenarios, Equipment and Consumables, Missions and Objectives

### last_stand.gui.impl.lobby.gsw_cards.quests_card_presenter.QuestsViewModel.setIsCompleted

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, value)

**Attributes and Metadata (JSON):**

{
  "owner_class": "last_stand.gui.impl.lobby.gsw_cards.quests_card_presenter.QuestsViewModel"
}

**Additional Topics:** Battle Modes and Scenarios, Equipment and Consumables, Missions and Objectives

### last_stand.gui.impl.lobby.gsw_cards.quests_card_presenter.QuestsViewModel.setIsHidden

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, value)

**Attributes and Metadata (JSON):**

{
  "owner_class": "last_stand.gui.impl.lobby.gsw_cards.quests_card_presenter.QuestsViewModel"
}

**Additional Topics:** Battle Modes and Scenarios, Equipment and Consumables, Missions and Objectives

### last_stand.gui.impl.lobby.gsw_cards.quests_card_presenter.QuestsViewModel.setMaximumProgress

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, value)

**Attributes and Metadata (JSON):**

{
  "owner_class": "last_stand.gui.impl.lobby.gsw_cards.quests_card_presenter.QuestsViewModel"
}

**Additional Topics:** Battle Modes and Scenarios, Equipment and Consumables, Missions and Objectives

### last_stand.gui.impl.lobby.gsw_cards.quests_card_presenter.QuestsViewModel.setName

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, value)

**Attributes and Metadata (JSON):**

{
  "owner_class": "last_stand.gui.impl.lobby.gsw_cards.quests_card_presenter.QuestsViewModel"
}

**Additional Topics:** Battle Modes and Scenarios, Equipment and Consumables, Missions and Objectives

### last_stand.gui.impl.lobby.gsw_cards.quests_card_presenter.QuestsViewModel.setResetTime

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, value)

**Attributes and Metadata (JSON):**

{
  "owner_class": "last_stand.gui.impl.lobby.gsw_cards.quests_card_presenter.QuestsViewModel"
}

**Additional Topics:** Battle Modes and Scenarios, Equipment and Consumables, Missions and Objectives

### last_stand.gui.impl.lobby.gsw_cards.quests_card_presenter.R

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

### last_stand.gui.impl.lobby.gsw_cards.quests_card_presenter.SequenceIDGenerator

- Type: class
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "attribute_count": 11, 
  "attribute_names": [
    "clear", 
    "currSequenceID", 
    "max", 
    "next", 
    "nextSequenceID"
  ], 
  "bases": [
    "__builtin__.object"
  ]
}

**Additional Topics:** Equipment and Consumables, Missions and Objectives

### last_stand.gui.impl.lobby.gsw_cards.quests_card_presenter.SequenceIDGenerator.clear

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "last_stand.gui.impl.lobby.gsw_cards.quests_card_presenter.SequenceIDGenerator"
}

**Additional Topics:** Equipment and Consumables, Missions and Objectives

### last_stand.gui.impl.lobby.gsw_cards.quests_card_presenter.SequenceIDGenerator.currSequenceID

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "last_stand.gui.impl.lobby.gsw_cards.quests_card_presenter.SequenceIDGenerator"
}

**Additional Topics:** Equipment and Consumables, Missions and Objectives

### last_stand.gui.impl.lobby.gsw_cards.quests_card_presenter.SequenceIDGenerator.max

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "last_stand.gui.impl.lobby.gsw_cards.quests_card_presenter.SequenceIDGenerator"
}

**Additional Topics:** Equipment and Consumables, Missions and Objectives

### last_stand.gui.impl.lobby.gsw_cards.quests_card_presenter.SequenceIDGenerator.next

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "last_stand.gui.impl.lobby.gsw_cards.quests_card_presenter.SequenceIDGenerator"
}

**Additional Topics:** Equipment and Consumables, Missions and Objectives

### last_stand.gui.impl.lobby.gsw_cards.quests_card_presenter.SequenceIDGenerator.nextSequenceID

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "last_stand.gui.impl.lobby.gsw_cards.quests_card_presenter.SequenceIDGenerator"
}

**Additional Topics:** Equipment and Consumables, Missions and Objectives

### last_stand.gui.impl.lobby.gsw_cards.quests_card_presenter.ServerEventAbstract

- Type: class
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "attribute_count": 57, 
  "attribute_names": [
    "_ServerEventAbstract__isForCurrentPeriphery", 
    "_abc_cache", 
    "_abc_negative_cache", 
    "_abc_negative_cache_version", 
    "_abc_registry", 
    "_checkConditions", 
    "_checkVehicleConditions", 
    "_connectionMgr", 
    "_data", 
    "_getTokenSaleState", 
    "_groupID", 
    "_id", 
    "getActiveTimeIntervals", 
    "getBonuses", 
    "getData", 
    "getDescription", 
    "getFinishTime", 
    "getFinishTimeLeft", 
    "getFinishTimeRaw", 
    "getFinishTimeRawInUTC", 
    "getGroupID", 
    "getID", 
    "getIconID", 
    "getNearestActivityTimeLeft", 
    "getNotificationText", 
    "getParents", 
    "getParentsName", 
    "getPriority", 
    "getStartTime", 
    "getStartTimeLeft", 
    "getStartTimeRaw", 
    "getTimeFromStartTillNow", 
    "getType", 
    "getUserName", 
    "getUserType", 
    "getWeekDays", 
    "hasPremIGRVehBonus", 
    "isAvailable", 
    "isCompleted", 
    "isGuiDisabled", 
    "isHidden", 
    "isIGR", 
    "isOutOfDate", 
    "isRawAvailable", 
    "isShowedPostBattle", 
    "isStarted", 
    "isTokensOnSale", 
    "isTokensOnSaleDynamic", 
    "isValidVehicleCondition", 
    "setGroupID"
  ], 
  "bases": [
    "__builtin__.object"
  ]
}

**Additional Topics:** Client-Server Communication, Equipment and Consumables, Events and Handlers, Missions and Objectives

### last_stand.gui.impl.lobby.gsw_cards.quests_card_presenter.ServerEventAbstract._ServerEventAbstract__isForCurrentPeriphery

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "last_stand.gui.impl.lobby.gsw_cards.quests_card_presenter.ServerEventAbstract"
}

**Additional Topics:** Client-Server Communication, Equipment and Consumables, Events and Handlers, Missions and Objectives

### last_stand.gui.impl.lobby.gsw_cards.quests_card_presenter.ServerEventAbstract._checkConditions

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "last_stand.gui.impl.lobby.gsw_cards.quests_card_presenter.ServerEventAbstract"
}

**Additional Topics:** Client-Server Communication, Equipment and Consumables, Events and Handlers, Missions and Objectives

### last_stand.gui.impl.lobby.gsw_cards.quests_card_presenter.ServerEventAbstract._checkVehicleConditions

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, vehicle)

**Attributes and Metadata (JSON):**

{
  "owner_class": "last_stand.gui.impl.lobby.gsw_cards.quests_card_presenter.ServerEventAbstract"
}

**Additional Topics:** Client-Server Communication, Equipment and Consumables, Events and Handlers, Missions and Objectives

### last_stand.gui.impl.lobby.gsw_cards.quests_card_presenter.ServerEventAbstract._getTokenSaleState

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "last_stand.gui.impl.lobby.gsw_cards.quests_card_presenter.ServerEventAbstract"
}

**Additional Topics:** Client-Server Communication, Equipment and Consumables, Events and Handlers, Missions and Objectives

### last_stand.gui.impl.lobby.gsw_cards.quests_card_presenter.ServerEventAbstract.getActiveTimeIntervals

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "last_stand.gui.impl.lobby.gsw_cards.quests_card_presenter.ServerEventAbstract"
}

**Additional Topics:** Client-Server Communication, Equipment and Consumables, Events and Handlers, Missions and Objectives

### last_stand.gui.impl.lobby.gsw_cards.quests_card_presenter.ServerEventAbstract.getBonuses

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "last_stand.gui.impl.lobby.gsw_cards.quests_card_presenter.ServerEventAbstract"
}

**Additional Topics:** Client-Server Communication, Equipment and Consumables, Events and Handlers, Missions and Objectives

### last_stand.gui.impl.lobby.gsw_cards.quests_card_presenter.ServerEventAbstract.getData

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "last_stand.gui.impl.lobby.gsw_cards.quests_card_presenter.ServerEventAbstract"
}

**Additional Topics:** Client-Server Communication, Equipment and Consumables, Events and Handlers, Missions and Objectives

### last_stand.gui.impl.lobby.gsw_cards.quests_card_presenter.ServerEventAbstract.getDescription

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "last_stand.gui.impl.lobby.gsw_cards.quests_card_presenter.ServerEventAbstract"
}

**Additional Topics:** Client-Server Communication, Equipment and Consumables, Events and Handlers, Missions and Objectives

### last_stand.gui.impl.lobby.gsw_cards.quests_card_presenter.ServerEventAbstract.getFinishTime

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "last_stand.gui.impl.lobby.gsw_cards.quests_card_presenter.ServerEventAbstract"
}

**Additional Topics:** Client-Server Communication, Equipment and Consumables, Events and Handlers, Missions and Objectives

### last_stand.gui.impl.lobby.gsw_cards.quests_card_presenter.ServerEventAbstract.getFinishTimeLeft

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "last_stand.gui.impl.lobby.gsw_cards.quests_card_presenter.ServerEventAbstract"
}

**Additional Topics:** Client-Server Communication, Equipment and Consumables, Events and Handlers, Missions and Objectives

### last_stand.gui.impl.lobby.gsw_cards.quests_card_presenter.ServerEventAbstract.getFinishTimeRaw

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "last_stand.gui.impl.lobby.gsw_cards.quests_card_presenter.ServerEventAbstract"
}

**Additional Topics:** Client-Server Communication, Equipment and Consumables, Events and Handlers, Missions and Objectives

### last_stand.gui.impl.lobby.gsw_cards.quests_card_presenter.ServerEventAbstract.getFinishTimeRawInUTC

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "last_stand.gui.impl.lobby.gsw_cards.quests_card_presenter.ServerEventAbstract"
}

**Additional Topics:** Client-Server Communication, Equipment and Consumables, Events and Handlers, Missions and Objectives

### last_stand.gui.impl.lobby.gsw_cards.quests_card_presenter.ServerEventAbstract.getGroupID

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "last_stand.gui.impl.lobby.gsw_cards.quests_card_presenter.ServerEventAbstract"
}

**Additional Topics:** Client-Server Communication, Equipment and Consumables, Events and Handlers, Missions and Objectives

### last_stand.gui.impl.lobby.gsw_cards.quests_card_presenter.ServerEventAbstract.getID

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "last_stand.gui.impl.lobby.gsw_cards.quests_card_presenter.ServerEventAbstract"
}

**Additional Topics:** Client-Server Communication, Equipment and Consumables, Events and Handlers, Missions and Objectives

### last_stand.gui.impl.lobby.gsw_cards.quests_card_presenter.ServerEventAbstract.getIconID

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "last_stand.gui.impl.lobby.gsw_cards.quests_card_presenter.ServerEventAbstract"
}

**Additional Topics:** Client-Server Communication, Equipment and Consumables, Events and Handlers, Missions and Objectives

### last_stand.gui.impl.lobby.gsw_cards.quests_card_presenter.ServerEventAbstract.getNearestActivityTimeLeft

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "last_stand.gui.impl.lobby.gsw_cards.quests_card_presenter.ServerEventAbstract"
}

**Additional Topics:** Client-Server Communication, Equipment and Consumables, Events and Handlers, Missions and Objectives

### last_stand.gui.impl.lobby.gsw_cards.quests_card_presenter.ServerEventAbstract.getNotificationText

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "last_stand.gui.impl.lobby.gsw_cards.quests_card_presenter.ServerEventAbstract"
}

**Additional Topics:** Client-Server Communication, Equipment and Consumables, Events and Handlers, Localization and Text

### last_stand.gui.impl.lobby.gsw_cards.quests_card_presenter.ServerEventAbstract.getParents

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "last_stand.gui.impl.lobby.gsw_cards.quests_card_presenter.ServerEventAbstract"
}

**Additional Topics:** Client-Server Communication, Equipment and Consumables, Events and Handlers, Missions and Objectives

### last_stand.gui.impl.lobby.gsw_cards.quests_card_presenter.ServerEventAbstract.getParentsName

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "last_stand.gui.impl.lobby.gsw_cards.quests_card_presenter.ServerEventAbstract"
}

**Additional Topics:** Client-Server Communication, Equipment and Consumables, Events and Handlers, Missions and Objectives

### last_stand.gui.impl.lobby.gsw_cards.quests_card_presenter.ServerEventAbstract.getPriority

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "last_stand.gui.impl.lobby.gsw_cards.quests_card_presenter.ServerEventAbstract"
}

**Additional Topics:** Client-Server Communication, Equipment and Consumables, Events and Handlers, Missions and Objectives

### last_stand.gui.impl.lobby.gsw_cards.quests_card_presenter.ServerEventAbstract.getStartTime

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "last_stand.gui.impl.lobby.gsw_cards.quests_card_presenter.ServerEventAbstract"
}

**Additional Topics:** Client-Server Communication, Equipment and Consumables, Events and Handlers, Missions and Objectives

### last_stand.gui.impl.lobby.gsw_cards.quests_card_presenter.ServerEventAbstract.getStartTimeLeft

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "last_stand.gui.impl.lobby.gsw_cards.quests_card_presenter.ServerEventAbstract"
}

**Additional Topics:** Client-Server Communication, Equipment and Consumables, Events and Handlers, Missions and Objectives

### last_stand.gui.impl.lobby.gsw_cards.quests_card_presenter.ServerEventAbstract.getStartTimeRaw

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "last_stand.gui.impl.lobby.gsw_cards.quests_card_presenter.ServerEventAbstract"
}

**Additional Topics:** Client-Server Communication, Equipment and Consumables, Events and Handlers, Missions and Objectives

### last_stand.gui.impl.lobby.gsw_cards.quests_card_presenter.ServerEventAbstract.getTimeFromStartTillNow

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "last_stand.gui.impl.lobby.gsw_cards.quests_card_presenter.ServerEventAbstract"
}

**Additional Topics:** Client-Server Communication, Equipment and Consumables, Events and Handlers, Missions and Objectives

### last_stand.gui.impl.lobby.gsw_cards.quests_card_presenter.ServerEventAbstract.getType

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "last_stand.gui.impl.lobby.gsw_cards.quests_card_presenter.ServerEventAbstract"
}

**Additional Topics:** Client-Server Communication, Equipment and Consumables, Events and Handlers, Missions and Objectives

### last_stand.gui.impl.lobby.gsw_cards.quests_card_presenter.ServerEventAbstract.getUserName

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "last_stand.gui.impl.lobby.gsw_cards.quests_card_presenter.ServerEventAbstract"
}

**Additional Topics:** Client-Server Communication, Equipment and Consumables, Events and Handlers, Missions and Objectives

### last_stand.gui.impl.lobby.gsw_cards.quests_card_presenter.ServerEventAbstract.getUserType

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "last_stand.gui.impl.lobby.gsw_cards.quests_card_presenter.ServerEventAbstract"
}

**Additional Topics:** Client-Server Communication, Equipment and Consumables, Events and Handlers, Missions and Objectives

### last_stand.gui.impl.lobby.gsw_cards.quests_card_presenter.ServerEventAbstract.getWeekDays

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "last_stand.gui.impl.lobby.gsw_cards.quests_card_presenter.ServerEventAbstract"
}

**Additional Topics:** Client-Server Communication, Equipment and Consumables, Events and Handlers, Missions and Objectives

### last_stand.gui.impl.lobby.gsw_cards.quests_card_presenter.ServerEventAbstract.hasPremIGRVehBonus

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "last_stand.gui.impl.lobby.gsw_cards.quests_card_presenter.ServerEventAbstract"
}

**Additional Topics:** Client-Server Communication, Equipment and Consumables, Events and Handlers, Missions and Objectives

### last_stand.gui.impl.lobby.gsw_cards.quests_card_presenter.ServerEventAbstract.isAvailable

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "last_stand.gui.impl.lobby.gsw_cards.quests_card_presenter.ServerEventAbstract"
}

**Additional Topics:** Client-Server Communication, Equipment and Consumables, Events and Handlers, Missions and Objectives

### last_stand.gui.impl.lobby.gsw_cards.quests_card_presenter.ServerEventAbstract.isCompleted

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "last_stand.gui.impl.lobby.gsw_cards.quests_card_presenter.ServerEventAbstract"
}

**Additional Topics:** Client-Server Communication, Equipment and Consumables, Events and Handlers, Missions and Objectives

### last_stand.gui.impl.lobby.gsw_cards.quests_card_presenter.ServerEventAbstract.isGuiDisabled

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "last_stand.gui.impl.lobby.gsw_cards.quests_card_presenter.ServerEventAbstract"
}

**Additional Topics:** Client-Server Communication, Equipment and Consumables, Events and Handlers, Missions and Objectives

### last_stand.gui.impl.lobby.gsw_cards.quests_card_presenter.ServerEventAbstract.isHidden

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "last_stand.gui.impl.lobby.gsw_cards.quests_card_presenter.ServerEventAbstract"
}

**Additional Topics:** Client-Server Communication, Equipment and Consumables, Events and Handlers, Missions and Objectives

### last_stand.gui.impl.lobby.gsw_cards.quests_card_presenter.ServerEventAbstract.isIGR

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "last_stand.gui.impl.lobby.gsw_cards.quests_card_presenter.ServerEventAbstract"
}

**Additional Topics:** Client-Server Communication, Equipment and Consumables, Events and Handlers, Missions and Objectives

### last_stand.gui.impl.lobby.gsw_cards.quests_card_presenter.ServerEventAbstract.isOutOfDate

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "last_stand.gui.impl.lobby.gsw_cards.quests_card_presenter.ServerEventAbstract"
}

**Additional Topics:** Client-Server Communication, Equipment and Consumables, Events and Handlers, Missions and Objectives

### last_stand.gui.impl.lobby.gsw_cards.quests_card_presenter.ServerEventAbstract.isRawAvailable

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "last_stand.gui.impl.lobby.gsw_cards.quests_card_presenter.ServerEventAbstract"
}

**Additional Topics:** Client-Server Communication, Equipment and Consumables, Events and Handlers, Missions and Objectives

### last_stand.gui.impl.lobby.gsw_cards.quests_card_presenter.ServerEventAbstract.isShowedPostBattle

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "last_stand.gui.impl.lobby.gsw_cards.quests_card_presenter.ServerEventAbstract"
}

**Additional Topics:** Battle Logic, Client-Server Communication, Equipment and Consumables, Events and Handlers

### last_stand.gui.impl.lobby.gsw_cards.quests_card_presenter.ServerEventAbstract.isStarted

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "last_stand.gui.impl.lobby.gsw_cards.quests_card_presenter.ServerEventAbstract"
}

**Additional Topics:** Client-Server Communication, Equipment and Consumables, Events and Handlers, Missions and Objectives

### last_stand.gui.impl.lobby.gsw_cards.quests_card_presenter.ServerEventAbstract.isTokensOnSale

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "last_stand.gui.impl.lobby.gsw_cards.quests_card_presenter.ServerEventAbstract"
}

**Additional Topics:** Client-Server Communication, Equipment and Consumables, Events and Handlers, Missions and Objectives

### last_stand.gui.impl.lobby.gsw_cards.quests_card_presenter.ServerEventAbstract.isTokensOnSaleDynamic

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "last_stand.gui.impl.lobby.gsw_cards.quests_card_presenter.ServerEventAbstract"
}

**Additional Topics:** Client-Server Communication, Equipment and Consumables, Events and Handlers, Missions and Objectives

### last_stand.gui.impl.lobby.gsw_cards.quests_card_presenter.ServerEventAbstract.isValidVehicleCondition

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, vehicle)

**Attributes and Metadata (JSON):**

{
  "owner_class": "last_stand.gui.impl.lobby.gsw_cards.quests_card_presenter.ServerEventAbstract"
}

**Additional Topics:** Client-Server Communication, Equipment and Consumables, Events and Handlers, Missions and Objectives

### last_stand.gui.impl.lobby.gsw_cards.quests_card_presenter.ServerEventAbstract.setGroupID

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, groupID)

**Attributes and Metadata (JSON):**

{
  "owner_class": "last_stand.gui.impl.lobby.gsw_cards.quests_card_presenter.ServerEventAbstract"
}

**Additional Topics:** Client-Server Communication, Equipment and Consumables, Events and Handlers, Missions and Objectives

### last_stand.gui.impl.lobby.gsw_cards.quests_card_presenter.SimpleNotifier

- Type: class
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "attribute_count": 3, 
  "attribute_names": [
    "_getNextNotificationDelta"
  ], 
  "bases": [
    "gui.shared.utils.scheduled_notifications._Notifier"
  ]
}

**Additional Topics:** Equipment and Consumables, Missions and Objectives

### last_stand.gui.impl.lobby.gsw_cards.quests_card_presenter.SimpleNotifier._getNextNotificationDelta

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, delta)

**Attributes and Metadata (JSON):**

{
  "owner_class": "last_stand.gui.impl.lobby.gsw_cards.quests_card_presenter.SimpleNotifier"
}

**Additional Topics:** Equipment and Consumables, Missions and Objectives, Social Features and Communication

### last_stand.gui.impl.lobby.gsw_cards.quests_card_presenter.UserMissionChildPresenter

- Type: class
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "attribute_count": 8, 
  "attribute_names": [
    "GROUP", 
    "_notifyVisibilityChanged", 
    "_widgetService", 
    "isVisible"
  ], 
  "bases": [
    "__builtin__.object"
  ]
}

**Additional Topics:** Missions and Objectives, Equipment and Consumables

### last_stand.gui.impl.lobby.gsw_cards.quests_card_presenter.UserMissionChildPresenter._notifyVisibilityChanged

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "last_stand.gui.impl.lobby.gsw_cards.quests_card_presenter.UserMissionChildPresenter"
}

**Additional Topics:** Missions and Objectives, Detection and Visibility, Equipment and Consumables, Events and Handlers

### last_stand.gui.impl.lobby.gsw_cards.quests_card_presenter.UserMissionChildPresenter.isVisible

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "last_stand.gui.impl.lobby.gsw_cards.quests_card_presenter.UserMissionChildPresenter"
}

**Additional Topics:** Missions and Objectives, Equipment and Consumables

### last_stand.gui.impl.lobby.gsw_cards.quests_card_presenter.ViewComponent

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

### last_stand.gui.impl.lobby.gsw_cards.quests_card_presenter.ViewComponent._ViewComponent__constructChildFromFactory

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, resId, *args, **kwargs)

**Attributes and Metadata (JSON):**

{
  "owner_class": "last_stand.gui.impl.lobby.gsw_cards.quests_card_presenter.ViewComponent"
}

### last_stand.gui.impl.lobby.gsw_cards.quests_card_presenter.ViewComponent._ViewComponent__onChildEnabledChanged

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, uid)

**Attributes and Metadata (JSON):**

{
  "owner_class": "last_stand.gui.impl.lobby.gsw_cards.quests_card_presenter.ViewComponent"
}

### last_stand.gui.impl.lobby.gsw_cards.quests_card_presenter.ViewComponent._constructChild

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "last_stand.gui.impl.lobby.gsw_cards.quests_card_presenter.ViewComponent"
}

### last_stand.gui.impl.lobby.gsw_cards.quests_card_presenter.ViewComponent._finalize

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "last_stand.gui.impl.lobby.gsw_cards.quests_card_presenter.ViewComponent"
}

### last_stand.gui.impl.lobby.gsw_cards.quests_card_presenter.ViewComponent._getChild

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, posId)

**Attributes and Metadata (JSON):**

{
  "owner_class": "last_stand.gui.impl.lobby.gsw_cards.quests_card_presenter.ViewComponent"
}

### last_stand.gui.impl.lobby.gsw_cards.quests_card_presenter.ViewComponent._getChildComponents

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "last_stand.gui.impl.lobby.gsw_cards.quests_card_presenter.ViewComponent"
}

### last_stand.gui.impl.lobby.gsw_cards.quests_card_presenter.ViewComponent._getRoot

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "last_stand.gui.impl.lobby.gsw_cards.quests_card_presenter.ViewComponent"
}

### last_stand.gui.impl.lobby.gsw_cards.quests_card_presenter.ViewComponent._initChildren

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "last_stand.gui.impl.lobby.gsw_cards.quests_card_presenter.ViewComponent"
}

### last_stand.gui.impl.lobby.gsw_cards.quests_card_presenter.ViewComponent._onLoading

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, *args, **kwargs)

**Attributes and Metadata (JSON):**

{
  "owner_class": "last_stand.gui.impl.lobby.gsw_cards.quests_card_presenter.ViewComponent"
}

### last_stand.gui.impl.lobby.gsw_cards.quests_card_presenter.ViewComponent._prepareChild

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, uid, child)

**Attributes and Metadata (JSON):**

{
  "owner_class": "last_stand.gui.impl.lobby.gsw_cards.quests_card_presenter.ViewComponent"
}

### last_stand.gui.impl.lobby.gsw_cards.quests_card_presenter.ViewComponent._prepareChildren

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "last_stand.gui.impl.lobby.gsw_cards.quests_card_presenter.ViewComponent"
}

### last_stand.gui.impl.lobby.gsw_cards.quests_card_presenter.ViewComponent._registerChild

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, posId, child)

**Attributes and Metadata (JSON):**

{
  "owner_class": "last_stand.gui.impl.lobby.gsw_cards.quests_card_presenter.ViewComponent"
}

### last_stand.gui.impl.lobby.gsw_cards.quests_card_presenter.ViewComponent._removeChildren

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "last_stand.gui.impl.lobby.gsw_cards.quests_card_presenter.ViewComponent"
}

### last_stand.gui.impl.lobby.gsw_cards.quests_card_presenter.ViewComponent._setChild

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, posId, child)

**Attributes and Metadata (JSON):**

{
  "owner_class": "last_stand.gui.impl.lobby.gsw_cards.quests_card_presenter.ViewComponent"
}

### last_stand.gui.impl.lobby.gsw_cards.quests_card_presenter.ViewComponent._unregisterChild

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, uid, destroy)

**Attributes and Metadata (JSON):**

{
  "owner_class": "last_stand.gui.impl.lobby.gsw_cards.quests_card_presenter.ViewComponent"
}

### last_stand.gui.impl.lobby.gsw_cards.quests_card_presenter.ViewComponent.dependencies

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "last_stand.gui.impl.lobby.gsw_cards.quests_card_presenter.ViewComponent"
}

### last_stand.gui.impl.lobby.gsw_cards.quests_card_presenter.ViewComponent.dependents

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "last_stand.gui.impl.lobby.gsw_cards.quests_card_presenter.ViewComponent"
}

### last_stand.gui.impl.lobby.gsw_cards.quests_card_presenter.ViewComponent.getChildByPosId

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, posId)

**Attributes and Metadata (JSON):**

{
  "owner_class": "last_stand.gui.impl.lobby.gsw_cards.quests_card_presenter.ViewComponent"
}

### last_stand.gui.impl.lobby.gsw_cards.quests_card_presenter.ViewComponent.isEnabled

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "last_stand.gui.impl.lobby.gsw_cards.quests_card_presenter.ViewComponent"
}

### last_stand.gui.impl.lobby.gsw_cards.quests_card_presenter.ViewComponent.prepare

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "last_stand.gui.impl.lobby.gsw_cards.quests_card_presenter.ViewComponent"
}

### last_stand.gui.impl.lobby.gsw_cards.quests_card_presenter.ViewComponent.setEnabled

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, value)

**Attributes and Metadata (JSON):**

{
  "owner_class": "last_stand.gui.impl.lobby.gsw_cards.quests_card_presenter.ViewComponent"
}

### last_stand.gui.impl.lobby.gsw_cards.quests_card_presenter._R_BACKPORT_TOOLTIP

- Type: constant
- Evidence Levels: CONFIRMED

**Representation:**

61986

**Attributes and Metadata (JSON):**

{
  "value_type": "__builtin__.int"
}

**Additional Topics:** Equipment and Consumables, Missions and Objectives

### last_stand.gui.impl.lobby.gsw_cards.quests_card_presenter.createTooltipData

- Type: function
- Evidence Levels: CONFIRMED
- Signature: (tooltip=, isSpecial=False, specialAlias=, specialArgs=, isWulfTooltip=False)

**Attributes and Metadata (JSON):**

{
  "callable": true
}

**Additional Topics:** Equipment and Consumables, Missions and Objectives

### last_stand.gui.impl.lobby.gsw_cards.quests_card_presenter.fillRewards

- Type: function
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "callable": true
}

**Additional Topics:** Equipment and Consumables, Missions and Objectives, Progression and Economy

### last_stand.gui.impl.lobby.gsw_cards.quests_card_presenter.first

- Type: function
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "callable": true
}

**Additional Topics:** Equipment and Consumables, Missions and Objectives

### last_stand.gui.impl.lobby.gsw_cards.quests_card_presenter.getQuestFinishTimeLeft

- Type: function
- Evidence Levels: CONFIRMED
- Signature: (quest)

**Attributes and Metadata (JSON):**

{
  "callable": true
}

**Additional Topics:** Equipment and Consumables, Missions and Objectives

### last_stand.gui.impl.lobby.gsw_cards.quests_card_presenter.replaceNoneKwargsModel

- Type: function
- Evidence Levels: CONFIRMED
- Signature: (func)

**Attributes and Metadata (JSON):**

{
  "callable": true
}

**Additional Topics:** Battle Modes and Scenarios, Equipment and Consumables, Missions and Objectives

### last_stand.gui.impl.lobby.gsw_cards.quests_card_presenter.showRewardPathView

- Type: function
- Evidence Levels: CONFIRMED
- Signature: (openFromQuestCard=False)

**Attributes and Metadata (JSON):**

{
  "callable": true
}

**Additional Topics:** Equipment and Consumables, File System and Packages, Missions and Objectives, Progression and Economy

## Relationships

- last_stand.gui.impl.lobby.gsw_cards.quests_card_presenter.BackportTooltipWindow - **INHERITS** -> gui.impl.pub.window_impl.WindowImpl (Runtime class __bases__)
- last_stand.gui.impl.lobby.gsw_cards.quests_card_presenter.SimpleNotifier - **INHERITS** -> gui.shared.utils.scheduled_notifications._Notifier (Runtime class __bases__)
- last_stand.gui.impl.lobby.gsw_cards.quests_card_presenter.SimpleNotifier - **DECLARES_METHOD** -> last_stand.gui.impl.lobby.gsw_cards.quests_card_presenter.SimpleNotifier._getNextNotificationDelta (Runtime class dictionary)
- last_stand.gui.impl.lobby.gsw_cards.quests_card_presenter - **IMPORTS** -> gui.server_events.cond_formatters.postbattle (Runtime module namespace reference)
- last_stand.gui.impl.lobby.gsw_cards.quests_card_presenter - **IMPORTS** -> helpers.time_utils (Runtime module namespace reference)
- last_stand.gui.impl.lobby.gsw_cards.quests_card_presenter.MISSIONS_ALIASES - **INHERITS** -> __builtin__.object (Runtime class __bases__)
- last_stand.gui.impl.lobby.gsw_cards.quests_card_presenter.SequenceIDGenerator - **INHERITS** -> __builtin__.object (Runtime class __bases__)
- last_stand.gui.impl.lobby.gsw_cards.quests_card_presenter.SequenceIDGenerator - **DECLARES_PROPERTY** -> last_stand.gui.impl.lobby.gsw_cards.quests_card_presenter.SequenceIDGenerator.currSequenceID (Runtime property descriptor)
- last_stand.gui.impl.lobby.gsw_cards.quests_card_presenter.SequenceIDGenerator - **DECLARES_METHOD** -> last_stand.gui.impl.lobby.gsw_cards.quests_card_presenter.SequenceIDGenerator.max (Runtime class dictionary)
- last_stand.gui.impl.lobby.gsw_cards.quests_card_presenter.SequenceIDGenerator - **DECLARES_METHOD** -> last_stand.gui.impl.lobby.gsw_cards.quests_card_presenter.SequenceIDGenerator.clear (Runtime class dictionary)
- last_stand.gui.impl.lobby.gsw_cards.quests_card_presenter.SequenceIDGenerator - **DECLARES_METHOD** -> last_stand.gui.impl.lobby.gsw_cards.quests_card_presenter.SequenceIDGenerator.next (Runtime class dictionary)
- last_stand.gui.impl.lobby.gsw_cards.quests_card_presenter.SequenceIDGenerator - **DECLARES_PROPERTY** -> last_stand.gui.impl.lobby.gsw_cards.quests_card_presenter.SequenceIDGenerator.nextSequenceID (Runtime property descriptor)
- last_stand.gui.impl.lobby.gsw_cards.quests_card_presenter.DailyQuestsTooltip - **INHERITS** -> gui.impl.pub.view_impl.ViewImpl (Runtime class __bases__)
- last_stand.gui.impl.lobby.gsw_cards.quests_card_presenter.DailyQuestsTooltip - **DECLARES_PROPERTY** -> last_stand.gui.impl.lobby.gsw_cards.quests_card_presenter.DailyQuestsTooltip.viewModel (Runtime property descriptor)
- last_stand.gui.impl.lobby.gsw_cards.quests_card_presenter.DailyQuestsTooltip - **DECLARES_METHOD** -> last_stand.gui.impl.lobby.gsw_cards.quests_card_presenter.DailyQuestsTooltip._onLoading (Runtime class dictionary)
- last_stand.gui.impl.lobby.gsw_cards.quests_card_presenter.UserMissionChildPresenter - **INHERITS** -> __builtin__.object (Runtime class __bases__)
- last_stand.gui.impl.lobby.gsw_cards.quests_card_presenter.UserMissionChildPresenter - **DECLARES_METHOD** -> last_stand.gui.impl.lobby.gsw_cards.quests_card_presenter.UserMissionChildPresenter.isVisible (Runtime class dictionary)
- last_stand.gui.impl.lobby.gsw_cards.quests_card_presenter.UserMissionChildPresenter - **DECLARES_METHOD** -> last_stand.gui.impl.lobby.gsw_cards.quests_card_presenter.UserMissionChildPresenter._notifyVisibilityChanged (Runtime class dictionary)
- last_stand.gui.impl.lobby.gsw_cards.quests_card_presenter.ViewComponent - **INHERITS** -> gui.impl.pub.view_impl.ViewImpl (Runtime class __bases__)
- last_stand.gui.impl.lobby.gsw_cards.quests_card_presenter.ViewComponent - **DECLARES_METHOD** -> last_stand.gui.impl.lobby.gsw_cards.quests_card_presenter.ViewComponent.setEnabled (Runtime class dictionary)
- last_stand.gui.impl.lobby.gsw_cards.quests_card_presenter.ViewComponent - **DECLARES_METHOD** -> last_stand.gui.impl.lobby.gsw_cards.quests_card_presenter.ViewComponent._ViewComponent__constructChildFromFactory (Runtime class dictionary)
- last_stand.gui.impl.lobby.gsw_cards.quests_card_presenter.ViewComponent - **DECLARES_METHOD** -> last_stand.gui.impl.lobby.gsw_cards.quests_card_presenter.ViewComponent._finalize (Runtime class dictionary)
- last_stand.gui.impl.lobby.gsw_cards.quests_card_presenter.ViewComponent - **DECLARES_METHOD** -> last_stand.gui.impl.lobby.gsw_cards.quests_card_presenter.ViewComponent._initChildren (Runtime class dictionary)
- last_stand.gui.impl.lobby.gsw_cards.quests_card_presenter.ViewComponent - **DECLARES_METHOD** -> last_stand.gui.impl.lobby.gsw_cards.quests_card_presenter.ViewComponent._prepareChild (Runtime class dictionary)
- last_stand.gui.impl.lobby.gsw_cards.quests_card_presenter.ViewComponent - **DECLARES_PROPERTY** -> last_stand.gui.impl.lobby.gsw_cards.quests_card_presenter.ViewComponent.dependencies (Runtime property descriptor)
- last_stand.gui.impl.lobby.gsw_cards.quests_card_presenter.ViewComponent - **DECLARES_METHOD** -> last_stand.gui.impl.lobby.gsw_cards.quests_card_presenter.ViewComponent.getChildByPosId (Runtime class dictionary)
- last_stand.gui.impl.lobby.gsw_cards.quests_card_presenter.ViewComponent - **DECLARES_METHOD** -> last_stand.gui.impl.lobby.gsw_cards.quests_card_presenter.ViewComponent._setChild (Runtime class dictionary)
- last_stand.gui.impl.lobby.gsw_cards.quests_card_presenter.ViewComponent - **DECLARES_METHOD** -> last_stand.gui.impl.lobby.gsw_cards.quests_card_presenter.ViewComponent._registerChild (Runtime class dictionary)
- last_stand.gui.impl.lobby.gsw_cards.quests_card_presenter.ViewComponent - **DECLARES_METHOD** -> last_stand.gui.impl.lobby.gsw_cards.quests_card_presenter.ViewComponent._constructChild (Runtime class dictionary)
- last_stand.gui.impl.lobby.gsw_cards.quests_card_presenter.ViewComponent - **DECLARES_METHOD** -> last_stand.gui.impl.lobby.gsw_cards.quests_card_presenter.ViewComponent.prepare (Runtime class dictionary)
- last_stand.gui.impl.lobby.gsw_cards.quests_card_presenter.ViewComponent - **DECLARES_METHOD** -> last_stand.gui.impl.lobby.gsw_cards.quests_card_presenter.ViewComponent._onLoading (Runtime class dictionary)
- last_stand.gui.impl.lobby.gsw_cards.quests_card_presenter.ViewComponent - **DECLARES_METHOD** -> last_stand.gui.impl.lobby.gsw_cards.quests_card_presenter.ViewComponent._prepareChildren (Runtime class dictionary)
- last_stand.gui.impl.lobby.gsw_cards.quests_card_presenter.ViewComponent - **DECLARES_METHOD** -> last_stand.gui.impl.lobby.gsw_cards.quests_card_presenter.ViewComponent._removeChildren (Runtime class dictionary)
- last_stand.gui.impl.lobby.gsw_cards.quests_card_presenter.ViewComponent - **DECLARES_METHOD** -> last_stand.gui.impl.lobby.gsw_cards.quests_card_presenter.ViewComponent._getChildComponents (Runtime class dictionary)
- last_stand.gui.impl.lobby.gsw_cards.quests_card_presenter.ViewComponent - **DECLARES_METHOD** -> last_stand.gui.impl.lobby.gsw_cards.quests_card_presenter.ViewComponent._unregisterChild (Runtime class dictionary)
- last_stand.gui.impl.lobby.gsw_cards.quests_card_presenter.ViewComponent - **DECLARES_METHOD** -> last_stand.gui.impl.lobby.gsw_cards.quests_card_presenter.ViewComponent._getRoot (Runtime class dictionary)
- last_stand.gui.impl.lobby.gsw_cards.quests_card_presenter.ViewComponent - **DECLARES_PROPERTY** -> last_stand.gui.impl.lobby.gsw_cards.quests_card_presenter.ViewComponent.dependents (Runtime property descriptor)
- last_stand.gui.impl.lobby.gsw_cards.quests_card_presenter.ViewComponent - **DECLARES_METHOD** -> last_stand.gui.impl.lobby.gsw_cards.quests_card_presenter.ViewComponent._getChild (Runtime class dictionary)
- last_stand.gui.impl.lobby.gsw_cards.quests_card_presenter.ViewComponent - **DECLARES_METHOD** -> last_stand.gui.impl.lobby.gsw_cards.quests_card_presenter.ViewComponent.isEnabled (Runtime class dictionary)
- last_stand.gui.impl.lobby.gsw_cards.quests_card_presenter.ViewComponent - **DECLARES_METHOD** -> last_stand.gui.impl.lobby.gsw_cards.quests_card_presenter.ViewComponent._ViewComponent__onChildEnabledChanged (Runtime class dictionary)
- last_stand.gui.impl.lobby.gsw_cards.quests_card_presenter.QuestsCardPresenter - **INHERITS** -> gui.impl.lobby.user_missions.hangar_widget.presenters.base_child_presenter.UserMissionChildPresenter (Runtime class __bases__)
- last_stand.gui.impl.lobby.gsw_cards.quests_card_presenter.QuestsCardPresenter - **INHERITS** -> gui.impl.pub.view_component.ViewComponent (Runtime class __bases__)
- last_stand.gui.impl.lobby.gsw_cards.quests_card_presenter.QuestsCardPresenter - **DECLARES_METHOD** -> last_stand.gui.impl.lobby.gsw_cards.quests_card_presenter.QuestsCardPresenter._finalize (Runtime class dictionary)
- last_stand.gui.impl.lobby.gsw_cards.quests_card_presenter.QuestsCardPresenter - **DECLARES_METHOD** -> last_stand.gui.impl.lobby.gsw_cards.quests_card_presenter.QuestsCardPresenter._getCallbacks (Runtime class dictionary)
- last_stand.gui.impl.lobby.gsw_cards.quests_card_presenter.QuestsCardPresenter - **DECLARES_METHOD** -> last_stand.gui.impl.lobby.gsw_cards.quests_card_presenter.QuestsCardPresenter._init (Runtime class dictionary)
- last_stand.gui.impl.lobby.gsw_cards.quests_card_presenter.QuestsCardPresenter - **DECLARES_METHOD** -> last_stand.gui.impl.lobby.gsw_cards.quests_card_presenter.QuestsCardPresenter._QuestsCardPresenter__getTimeToStatusChange (Runtime class dictionary)
- last_stand.gui.impl.lobby.gsw_cards.quests_card_presenter.QuestsCardPresenter - **DECLARES_METHOD** -> last_stand.gui.impl.lobby.gsw_cards.quests_card_presenter.QuestsCardPresenter._getEvents (Runtime class dictionary)
- last_stand.gui.impl.lobby.gsw_cards.quests_card_presenter.QuestsCardPresenter - **DECLARES_METHOD** -> last_stand.gui.impl.lobby.gsw_cards.quests_card_presenter.QuestsCardPresenter._QuestsCardPresenter__initQuest (Runtime class dictionary)
- last_stand.gui.impl.lobby.gsw_cards.quests_card_presenter.QuestsCardPresenter - **DECLARES_METHOD** -> last_stand.gui.impl.lobby.gsw_cards.quests_card_presenter.QuestsCardPresenter._QuestsCardPresenter__onClick (Runtime class dictionary)
- last_stand.gui.impl.lobby.gsw_cards.quests_card_presenter.QuestsCardPresenter - **DECLARES_METHOD** -> last_stand.gui.impl.lobby.gsw_cards.quests_card_presenter.QuestsCardPresenter._QuestsCardPresenter__setWidgetState (Runtime class dictionary)
- last_stand.gui.impl.lobby.gsw_cards.quests_card_presenter.QuestsCardPresenter - **DECLARES_METHOD** -> last_stand.gui.impl.lobby.gsw_cards.quests_card_presenter.QuestsCardPresenter._QuestsCardPresenter__fillViewModel (Runtime class dictionary)
- last_stand.gui.impl.lobby.gsw_cards.quests_card_presenter.QuestsCardPresenter - **DECLARES_METHOD** -> last_stand.gui.impl.lobby.gsw_cards.quests_card_presenter.QuestsCardPresenter._QuestsCardPresenter__onSyncQuestCompleted (Runtime class dictionary)
- last_stand.gui.impl.lobby.gsw_cards.quests_card_presenter.QuestsCardPresenter - **DECLARES_METHOD** -> last_stand.gui.impl.lobby.gsw_cards.quests_card_presenter.QuestsCardPresenter._QuestsCardPresenter__getFirstConditionIcon (Runtime class dictionary)
- last_stand.gui.impl.lobby.gsw_cards.quests_card_presenter.QuestsCardPresenter - **DECLARES_METHOD** -> last_stand.gui.impl.lobby.gsw_cards.quests_card_presenter.QuestsCardPresenter._QuestsCardPresenter__onTokensUpdated (Runtime class dictionary)
- last_stand.gui.impl.lobby.gsw_cards.quests_card_presenter.QuestsCardPresenter - **DECLARES_METHOD** -> last_stand.gui.impl.lobby.gsw_cards.quests_card_presenter.QuestsCardPresenter._QuestsCardPresenter__onNotifyStatusChange (Runtime class dictionary)
- last_stand.gui.impl.lobby.gsw_cards.quests_card_presenter.QuestsCardPresenter - **DECLARES_METHOD** -> last_stand.gui.impl.lobby.gsw_cards.quests_card_presenter.QuestsCardPresenter._QuestsCardPresenter__isDailyQuest (Runtime class dictionary)
- last_stand.gui.impl.lobby.gsw_cards.quests_card_presenter.QuestsCardPresenter - **DECLARES_METHOD** -> last_stand.gui.impl.lobby.gsw_cards.quests_card_presenter.QuestsCardPresenter.createToolTip (Runtime class dictionary)
- last_stand.gui.impl.lobby.gsw_cards.quests_card_presenter.QuestsCardPresenter - **DECLARES_METHOD** -> last_stand.gui.impl.lobby.gsw_cards.quests_card_presenter.QuestsCardPresenter._getFirstConditionKeyName (Runtime class dictionary)
- last_stand.gui.impl.lobby.gsw_cards.quests_card_presenter.QuestsCardPresenter - **DECLARES_METHOD** -> last_stand.gui.impl.lobby.gsw_cards.quests_card_presenter.QuestsCardPresenter.createToolTipContent (Runtime class dictionary)
- last_stand.gui.impl.lobby.gsw_cards.quests_card_presenter.QuestsCardPresenter - **DECLARES_METHOD** -> last_stand.gui.impl.lobby.gsw_cards.quests_card_presenter.QuestsCardPresenter._QuestsCardPresenter__getFirstBonusConditionCumulativeProgress (Runtime class dictionary)
- last_stand.gui.impl.lobby.gsw_cards.quests_card_presenter.QuestsCardPresenter - **DECLARES_METHOD** -> last_stand.gui.impl.lobby.gsw_cards.quests_card_presenter.QuestsCardPresenter._QuestsCardPresenter__getActiveQuest (Runtime class dictionary)
- last_stand.gui.impl.lobby.gsw_cards.quests_card_presenter.QuestsCardPresenter - **DECLARES_METHOD** -> last_stand.gui.impl.lobby.gsw_cards.quests_card_presenter.QuestsCardPresenter._QuestsCardPresenter__onMarkAsViewed (Runtime class dictionary)
- last_stand.gui.impl.lobby.gsw_cards.quests_card_presenter.QuestsCardPresenter - **DECLARES_METHOD** -> last_stand.gui.impl.lobby.gsw_cards.quests_card_presenter.QuestsCardPresenter._onLoading (Runtime class dictionary)
- last_stand.gui.impl.lobby.gsw_cards.quests_card_presenter - **IMPORTS** -> constants (Runtime module namespace reference)
- last_stand.gui.impl.lobby.gsw_cards.quests_card_presenter.PointsTooltipView - **INHERITS** -> gui.impl.pub.view_impl.ViewImpl (Runtime class __bases__)
- last_stand.gui.impl.lobby.gsw_cards.quests_card_presenter.PointsTooltipView - **DECLARES_PROPERTY** -> last_stand.gui.impl.lobby.gsw_cards.quests_card_presenter.PointsTooltipView.viewModel (Runtime property descriptor)
- last_stand.gui.impl.lobby.gsw_cards.quests_card_presenter.PointsTooltipView - **DECLARES_METHOD** -> last_stand.gui.impl.lobby.gsw_cards.quests_card_presenter.PointsTooltipView._onLoading (Runtime class dictionary)
- last_stand.gui.impl.lobby.gsw_cards.quests_card_presenter - **IMPORTS** -> gui.server_events.cond_formatters.bonus (Runtime module namespace reference)
- last_stand.gui.impl.lobby.gsw_cards.quests_card_presenter.IEventsCache - **INHERITS** -> __builtin__.object (Runtime class __bases__)
- last_stand.gui.impl.lobby.gsw_cards.quests_card_presenter.IEventsCache - **DECLARES_PROPERTY** -> last_stand.gui.impl.lobby.gsw_cards.quests_card_presenter.IEventsCache.dailyQuests (Runtime property descriptor)
- last_stand.gui.impl.lobby.gsw_cards.quests_card_presenter.IEventsCache - **DECLARES_METHOD** -> last_stand.gui.impl.lobby.gsw_cards.quests_card_presenter.IEventsCache.getSquadXPFactor (Runtime class dictionary)
- last_stand.gui.impl.lobby.gsw_cards.quests_card_presenter.IEventsCache - **DECLARES_METHOD** -> last_stand.gui.impl.lobby.gsw_cards.quests_card_presenter.IEventsCache.getGroups (Runtime class dictionary)
- last_stand.gui.impl.lobby.gsw_cards.quests_card_presenter.IEventsCache - **DECLARES_PROPERTY** -> last_stand.gui.impl.lobby.gsw_cards.quests_card_presenter.IEventsCache.prefetcher (Runtime property descriptor)
- last_stand.gui.impl.lobby.gsw_cards.quests_card_presenter.IEventsCache - **DECLARES_METHOD** -> last_stand.gui.impl.lobby.gsw_cards.quests_card_presenter.IEventsCache.fini (Runtime class dictionary)
- last_stand.gui.impl.lobby.gsw_cards.quests_card_presenter.IEventsCache - **DECLARES_METHOD** -> last_stand.gui.impl.lobby.gsw_cards.quests_card_presenter.IEventsCache.getAnnouncedActions (Runtime class dictionary)
- last_stand.gui.impl.lobby.gsw_cards.quests_card_presenter.IEventsCache - **DECLARES_METHOD** -> last_stand.gui.impl.lobby.gsw_cards.quests_card_presenter.IEventsCache.getActiveQuests (Runtime class dictionary)
- last_stand.gui.impl.lobby.gsw_cards.quests_card_presenter.IEventsCache - **DECLARES_METHOD** -> last_stand.gui.impl.lobby.gsw_cards.quests_card_presenter.IEventsCache.getAllQuests (Runtime class dictionary)
- last_stand.gui.impl.lobby.gsw_cards.quests_card_presenter.IEventsCache - **DECLARES_PROPERTY** -> last_stand.gui.impl.lobby.gsw_cards.quests_card_presenter.IEventsCache.questsProgress (Runtime property descriptor)
- last_stand.gui.impl.lobby.gsw_cards.quests_card_presenter.IEventsCache - **DECLARES_METHOD** -> last_stand.gui.impl.lobby.gsw_cards.quests_card_presenter.IEventsCache.getCompensation (Runtime class dictionary)
- last_stand.gui.impl.lobby.gsw_cards.quests_card_presenter.IEventsCache - **DECLARES_METHOD** -> last_stand.gui.impl.lobby.gsw_cards.quests_card_presenter.IEventsCache.getQuestsByIDs (Runtime class dictionary)
- last_stand.gui.impl.lobby.gsw_cards.quests_card_presenter.IEventsCache - **DECLARES_METHOD** -> last_stand.gui.impl.lobby.gsw_cards.quests_card_presenter.IEventsCache.getLobbyHeaderTabCounter (Runtime class dictionary)
- last_stand.gui.impl.lobby.gsw_cards.quests_card_presenter.IEventsCache - **DECLARES_METHOD** -> last_stand.gui.impl.lobby.gsw_cards.quests_card_presenter.IEventsCache.isBalancedSquadEnabled (Runtime class dictionary)
- last_stand.gui.impl.lobby.gsw_cards.quests_card_presenter.IEventsCache - **DECLARES_METHOD** -> last_stand.gui.impl.lobby.gsw_cards.quests_card_presenter.IEventsCache.getBattleQuests (Runtime class dictionary)
- last_stand.gui.impl.lobby.gsw_cards.quests_card_presenter.IEventsCache - **DECLARES_METHOD** -> last_stand.gui.impl.lobby.gsw_cards.quests_card_presenter.IEventsCache.getQuestsByTokenRequirement (Runtime class dictionary)
- last_stand.gui.impl.lobby.gsw_cards.quests_card_presenter.IEventsCache - **DECLARES_PROPERTY** -> last_stand.gui.impl.lobby.gsw_cards.quests_card_presenter.IEventsCache.isStarted (Runtime property descriptor)
- last_stand.gui.impl.lobby.gsw_cards.quests_card_presenter.IEventsCache - **DECLARES_METHOD** -> last_stand.gui.impl.lobby.gsw_cards.quests_card_presenter.IEventsCache.getCurrentEvents (Runtime class dictionary)
- last_stand.gui.impl.lobby.gsw_cards.quests_card_presenter.IEventsCache - **DECLARES_METHOD** -> last_stand.gui.impl.lobby.gsw_cards.quests_card_presenter.IEventsCache.start (Runtime class dictionary)
- last_stand.gui.impl.lobby.gsw_cards.quests_card_presenter.IEventsCache - **DECLARES_METHOD** -> last_stand.gui.impl.lobby.gsw_cards.quests_card_presenter.IEventsCache.isSquadXpFactorsEnabled (Runtime class dictionary)
- last_stand.gui.impl.lobby.gsw_cards.quests_card_presenter.IEventsCache - **DECLARES_METHOD** -> last_stand.gui.impl.lobby.gsw_cards.quests_card_presenter.IEventsCache.getQuests (Runtime class dictionary)
- last_stand.gui.impl.lobby.gsw_cards.quests_card_presenter.IEventsCache - **DECLARES_METHOD** -> last_stand.gui.impl.lobby.gsw_cards.quests_card_presenter.IEventsCache.getPremiumQuests (Runtime class dictionary)
- last_stand.gui.impl.lobby.gsw_cards.quests_card_presenter.IEventsCache - **DECLARES_METHOD** -> last_stand.gui.impl.lobby.gsw_cards.quests_card_presenter.IEventsCache.getMotiveQuests (Runtime class dictionary)
- last_stand.gui.impl.lobby.gsw_cards.quests_card_presenter.IEventsCache - **DECLARES_METHOD** -> last_stand.gui.impl.lobby.gsw_cards.quests_card_presenter.IEventsCache.getDailyQuests (Runtime class dictionary)
- last_stand.gui.impl.lobby.gsw_cards.quests_card_presenter.IEventsCache - **DECLARES_PROPERTY** -> last_stand.gui.impl.lobby.gsw_cards.quests_card_presenter.IEventsCache.waitForSync (Runtime property descriptor)
- last_stand.gui.impl.lobby.gsw_cards.quests_card_presenter.IEventsCache - **DECLARES_METHOD** -> last_stand.gui.impl.lobby.gsw_cards.quests_card_presenter.IEventsCache.stop (Runtime class dictionary)
- last_stand.gui.impl.lobby.gsw_cards.quests_card_presenter.IEventsCache - **DECLARES_METHOD** -> last_stand.gui.impl.lobby.gsw_cards.quests_card_presenter.IEventsCache.getLockedPersonalMissions (Runtime class dictionary)
- last_stand.gui.impl.lobby.gsw_cards.quests_card_presenter.IEventsCache - **DECLARES_METHOD** -> last_stand.gui.impl.lobby.gsw_cards.quests_card_presenter.IEventsCache.getUngroupedBasicQuestByID (Runtime class dictionary)
- last_stand.gui.impl.lobby.gsw_cards.quests_card_presenter.IEventsCache - **DECLARES_METHOD** -> last_stand.gui.impl.lobby.gsw_cards.quests_card_presenter.IEventsCache.getActionEntities (Runtime class dictionary)
- last_stand.gui.impl.lobby.gsw_cards.quests_card_presenter.IEventsCache - **DECLARES_METHOD** -> last_stand.gui.impl.lobby.gsw_cards.quests_card_presenter.IEventsCache.getRankedQuests (Runtime class dictionary)
- last_stand.gui.impl.lobby.gsw_cards.quests_card_presenter.IEventsCache - **DECLARES_METHOD** -> last_stand.gui.impl.lobby.gsw_cards.quests_card_presenter.IEventsCache.init (Runtime class dictionary)
- last_stand.gui.impl.lobby.gsw_cards.quests_card_presenter.IEventsCache - **DECLARES_METHOD** -> last_stand.gui.impl.lobby.gsw_cards.quests_card_presenter.IEventsCache.getAllEvents (Runtime class dictionary)
- last_stand.gui.impl.lobby.gsw_cards.quests_card_presenter.IEventsCache - **DECLARES_METHOD** -> last_stand.gui.impl.lobby.gsw_cards.quests_card_presenter.IEventsCache.getWeeklyQuests (Runtime class dictionary)
- last_stand.gui.impl.lobby.gsw_cards.quests_card_presenter.IEventsCache - **DECLARES_METHOD** -> last_stand.gui.impl.lobby.gsw_cards.quests_card_presenter.IEventsCache.clear (Runtime class dictionary)
- last_stand.gui.impl.lobby.gsw_cards.quests_card_presenter.IEventsCache - **DECLARES_METHOD** -> last_stand.gui.impl.lobby.gsw_cards.quests_card_presenter.IEventsCache.getHiddenQuests (Runtime class dictionary)
- last_stand.gui.impl.lobby.gsw_cards.quests_card_presenter.IEventsCache - **DECLARES_METHOD** -> last_stand.gui.impl.lobby.gsw_cards.quests_card_presenter.IEventsCache.getQuestByID (Runtime class dictionary)
- last_stand.gui.impl.lobby.gsw_cards.quests_card_presenter.IEventsCache - **DECLARES_METHOD** -> last_stand.gui.impl.lobby.gsw_cards.quests_card_presenter.IEventsCache.getAffectedAction (Runtime class dictionary)
- last_stand.gui.impl.lobby.gsw_cards.quests_card_presenter.IEventsCache - **DECLARES_METHOD** -> last_stand.gui.impl.lobby.gsw_cards.quests_card_presenter.IEventsCache.getSquadBonusLevelDistance (Runtime class dictionary)
- last_stand.gui.impl.lobby.gsw_cards.quests_card_presenter.IEventsCache - **DECLARES_METHOD** -> last_stand.gui.impl.lobby.gsw_cards.quests_card_presenter.IEventsCache.getProgressiveReward (Runtime class dictionary)
- last_stand.gui.impl.lobby.gsw_cards.quests_card_presenter.IEventsCache - **DECLARES_METHOD** -> last_stand.gui.impl.lobby.gsw_cards.quests_card_presenter.IEventsCache.getRentAction (Runtime class dictionary)
- last_stand.gui.impl.lobby.gsw_cards.quests_card_presenter.IEventsCache - **DECLARES_METHOD** -> last_stand.gui.impl.lobby.gsw_cards.quests_card_presenter.IEventsCache.getEvents (Runtime class dictionary)
- last_stand.gui.impl.lobby.gsw_cards.quests_card_presenter.IEventsCache - **DECLARES_METHOD** -> last_stand.gui.impl.lobby.gsw_cards.quests_card_presenter.IEventsCache.getEconomicsAction (Runtime class dictionary)
- last_stand.gui.impl.lobby.gsw_cards.quests_card_presenter.IEventsCache - **DECLARES_METHOD** -> last_stand.gui.impl.lobby.gsw_cards.quests_card_presenter.IEventsCache.getLockedQuestTypes (Runtime class dictionary)
- last_stand.gui.impl.lobby.gsw_cards.quests_card_presenter.IEventsCache - **DECLARES_METHOD** -> last_stand.gui.impl.lobby.gsw_cards.quests_card_presenter.IEventsCache.hasQuestDelayedRewards (Runtime class dictionary)
- last_stand.gui.impl.lobby.gsw_cards.quests_card_presenter.IEventsCache - **DECLARES_METHOD** -> last_stand.gui.impl.lobby.gsw_cards.quests_card_presenter.IEventsCache.getActions (Runtime class dictionary)
- last_stand.gui.impl.lobby.gsw_cards.quests_card_presenter.IEventsCache - **DECLARES_METHOD** -> last_stand.gui.impl.lobby.gsw_cards.quests_card_presenter.IEventsCache.getSquadZeroBonuses (Runtime class dictionary)
- last_stand.gui.impl.lobby.gsw_cards.quests_card_presenter.IEventsCache - **DECLARES_METHOD** -> last_stand.gui.impl.lobby.gsw_cards.quests_card_presenter.IEventsCache.getBalancedSquadBounds (Runtime class dictionary)
- last_stand.gui.impl.lobby.gsw_cards.quests_card_presenter.IEventsCache - **DECLARES_METHOD** -> last_stand.gui.impl.lobby.gsw_cards.quests_card_presenter.IEventsCache.update (Runtime class dictionary)
- last_stand.gui.impl.lobby.gsw_cards.quests_card_presenter.IEventsCache - **DECLARES_METHOD** -> last_stand.gui.impl.lobby.gsw_cards.quests_card_presenter.IEventsCache.getAdvisableQuests (Runtime class dictionary)
- last_stand.gui.impl.lobby.gsw_cards.quests_card_presenter.IEventsCache - **DECLARES_METHOD** -> last_stand.gui.impl.lobby.gsw_cards.quests_card_presenter.IEventsCache.getPersonalMissions (Runtime class dictionary)
- last_stand.gui.impl.lobby.gsw_cards.quests_card_presenter.IEventsCache - **DECLARES_METHOD** -> last_stand.gui.impl.lobby.gsw_cards.quests_card_presenter.IEventsCache.getQuestsByTokenBonus (Runtime class dictionary)
- last_stand.gui.impl.lobby.gsw_cards.quests_card_presenter.IEventsCache - **DECLARES_METHOD** -> last_stand.gui.impl.lobby.gsw_cards.quests_card_presenter.IEventsCache.getItemAction (Runtime class dictionary)
- last_stand.gui.impl.lobby.gsw_cards.quests_card_presenter.IEventsCache - **DECLARES_METHOD** -> last_stand.gui.impl.lobby.gsw_cards.quests_card_presenter.IEventsCache.getBoosterAction (Runtime class dictionary)
- last_stand.gui.impl.lobby.gsw_cards.quests_card_presenter.IEventsCache - **DECLARES_METHOD** -> last_stand.gui.impl.lobby.gsw_cards.quests_card_presenter.IEventsCache.getDailyEpicQuest (Runtime class dictionary)
- last_stand.gui.impl.lobby.gsw_cards.quests_card_presenter.IEventsCache - **DECLARES_METHOD** -> last_stand.gui.impl.lobby.gsw_cards.quests_card_presenter.IEventsCache.getSquadPenaltyLevelDistance (Runtime class dictionary)
- last_stand.gui.impl.lobby.gsw_cards.quests_card_presenter.IEventsCache - **DECLARES_METHOD** -> last_stand.gui.impl.lobby.gsw_cards.quests_card_presenter.IEventsCache.getQuestsDossierBonuses (Runtime class dictionary)
- last_stand.gui.impl.lobby.gsw_cards.quests_card_presenter.IEventsCache - **DECLARES_METHOD** -> last_stand.gui.impl.lobby.gsw_cards.quests_card_presenter.IEventsCache.getFutureEvents (Runtime class dictionary)
- last_stand.gui.impl.lobby.gsw_cards.quests_card_presenter.DailyMissionsSettings - **INHERITS** -> __builtin__.object (Runtime class __bases__)
- last_stand.gui.impl.lobby.gsw_cards.quests_card_presenter.ServerEventAbstract - **INHERITS** -> __builtin__.object (Runtime class __bases__)
- last_stand.gui.impl.lobby.gsw_cards.quests_card_presenter.ServerEventAbstract - **DECLARES_METHOD** -> last_stand.gui.impl.lobby.gsw_cards.quests_card_presenter.ServerEventAbstract.isOutOfDate (Runtime class dictionary)
- last_stand.gui.impl.lobby.gsw_cards.quests_card_presenter.ServerEventAbstract - **DECLARES_METHOD** -> last_stand.gui.impl.lobby.gsw_cards.quests_card_presenter.ServerEventAbstract.getIconID (Runtime class dictionary)
- last_stand.gui.impl.lobby.gsw_cards.quests_card_presenter.ServerEventAbstract - **DECLARES_METHOD** -> last_stand.gui.impl.lobby.gsw_cards.quests_card_presenter.ServerEventAbstract.getPriority (Runtime class dictionary)
- last_stand.gui.impl.lobby.gsw_cards.quests_card_presenter.ServerEventAbstract - **DECLARES_METHOD** -> last_stand.gui.impl.lobby.gsw_cards.quests_card_presenter.ServerEventAbstract.isIGR (Runtime class dictionary)
- last_stand.gui.impl.lobby.gsw_cards.quests_card_presenter.ServerEventAbstract - **DECLARES_METHOD** -> last_stand.gui.impl.lobby.gsw_cards.quests_card_presenter.ServerEventAbstract.getParentsName (Runtime class dictionary)
- last_stand.gui.impl.lobby.gsw_cards.quests_card_presenter.ServerEventAbstract - **DECLARES_METHOD** -> last_stand.gui.impl.lobby.gsw_cards.quests_card_presenter.ServerEventAbstract._getTokenSaleState (Runtime class dictionary)
- last_stand.gui.impl.lobby.gsw_cards.quests_card_presenter.ServerEventAbstract - **DECLARES_METHOD** -> last_stand.gui.impl.lobby.gsw_cards.quests_card_presenter.ServerEventAbstract.getID (Runtime class dictionary)
- last_stand.gui.impl.lobby.gsw_cards.quests_card_presenter.ServerEventAbstract - **DECLARES_METHOD** -> last_stand.gui.impl.lobby.gsw_cards.quests_card_presenter.ServerEventAbstract.getNotificationText (Runtime class dictionary)
- last_stand.gui.impl.lobby.gsw_cards.quests_card_presenter.ServerEventAbstract - **DECLARES_METHOD** -> last_stand.gui.impl.lobby.gsw_cards.quests_card_presenter.ServerEventAbstract.isStarted (Runtime class dictionary)
- last_stand.gui.impl.lobby.gsw_cards.quests_card_presenter.ServerEventAbstract - **DECLARES_METHOD** -> last_stand.gui.impl.lobby.gsw_cards.quests_card_presenter.ServerEventAbstract.getTimeFromStartTillNow (Runtime class dictionary)
- last_stand.gui.impl.lobby.gsw_cards.quests_card_presenter.ServerEventAbstract - **DECLARES_METHOD** -> last_stand.gui.impl.lobby.gsw_cards.quests_card_presenter.ServerEventAbstract.getStartTimeRaw (Runtime class dictionary)
- last_stand.gui.impl.lobby.gsw_cards.quests_card_presenter.ServerEventAbstract - **DECLARES_METHOD** -> last_stand.gui.impl.lobby.gsw_cards.quests_card_presenter.ServerEventAbstract.isRawAvailable (Runtime class dictionary)
- last_stand.gui.impl.lobby.gsw_cards.quests_card_presenter.ServerEventAbstract - **DECLARES_METHOD** -> last_stand.gui.impl.lobby.gsw_cards.quests_card_presenter.ServerEventAbstract.getStartTime (Runtime class dictionary)
- last_stand.gui.impl.lobby.gsw_cards.quests_card_presenter.ServerEventAbstract - **DECLARES_METHOD** -> last_stand.gui.impl.lobby.gsw_cards.quests_card_presenter.ServerEventAbstract.getFinishTimeRawInUTC (Runtime class dictionary)
- last_stand.gui.impl.lobby.gsw_cards.quests_card_presenter.ServerEventAbstract - **DECLARES_METHOD** -> last_stand.gui.impl.lobby.gsw_cards.quests_card_presenter.ServerEventAbstract._ServerEventAbstract__isForCurrentPeriphery (Runtime class dictionary)
- last_stand.gui.impl.lobby.gsw_cards.quests_card_presenter.ServerEventAbstract - **DECLARES_METHOD** -> last_stand.gui.impl.lobby.gsw_cards.quests_card_presenter.ServerEventAbstract.isValidVehicleCondition (Runtime class dictionary)
- last_stand.gui.impl.lobby.gsw_cards.quests_card_presenter.ServerEventAbstract - **DECLARES_METHOD** -> last_stand.gui.impl.lobby.gsw_cards.quests_card_presenter.ServerEventAbstract.isShowedPostBattle (Runtime class dictionary)
- last_stand.gui.impl.lobby.gsw_cards.quests_card_presenter.ServerEventAbstract - **DECLARES_METHOD** -> last_stand.gui.impl.lobby.gsw_cards.quests_card_presenter.ServerEventAbstract.hasPremIGRVehBonus (Runtime class dictionary)
- last_stand.gui.impl.lobby.gsw_cards.quests_card_presenter.ServerEventAbstract - **DECLARES_METHOD** -> last_stand.gui.impl.lobby.gsw_cards.quests_card_presenter.ServerEventAbstract._checkVehicleConditions (Runtime class dictionary)
- last_stand.gui.impl.lobby.gsw_cards.quests_card_presenter.ServerEventAbstract - **DECLARES_METHOD** -> last_stand.gui.impl.lobby.gsw_cards.quests_card_presenter.ServerEventAbstract._checkConditions (Runtime class dictionary)
- last_stand.gui.impl.lobby.gsw_cards.quests_card_presenter.ServerEventAbstract - **DECLARES_METHOD** -> last_stand.gui.impl.lobby.gsw_cards.quests_card_presenter.ServerEventAbstract.getStartTimeLeft (Runtime class dictionary)
- last_stand.gui.impl.lobby.gsw_cards.quests_card_presenter.ServerEventAbstract - **DECLARES_METHOD** -> last_stand.gui.impl.lobby.gsw_cards.quests_card_presenter.ServerEventAbstract.getParents (Runtime class dictionary)
- last_stand.gui.impl.lobby.gsw_cards.quests_card_presenter.ServerEventAbstract - **DECLARES_METHOD** -> last_stand.gui.impl.lobby.gsw_cards.quests_card_presenter.ServerEventAbstract.isCompleted (Runtime class dictionary)
- last_stand.gui.impl.lobby.gsw_cards.quests_card_presenter.ServerEventAbstract - **DECLARES_METHOD** -> last_stand.gui.impl.lobby.gsw_cards.quests_card_presenter.ServerEventAbstract.getWeekDays (Runtime class dictionary)
- last_stand.gui.impl.lobby.gsw_cards.quests_card_presenter.ServerEventAbstract - **DECLARES_METHOD** -> last_stand.gui.impl.lobby.gsw_cards.quests_card_presenter.ServerEventAbstract.getActiveTimeIntervals (Runtime class dictionary)
- last_stand.gui.impl.lobby.gsw_cards.quests_card_presenter.ServerEventAbstract - **DECLARES_METHOD** -> last_stand.gui.impl.lobby.gsw_cards.quests_card_presenter.ServerEventAbstract.getDescription (Runtime class dictionary)
- last_stand.gui.impl.lobby.gsw_cards.quests_card_presenter.ServerEventAbstract - **DECLARES_METHOD** -> last_stand.gui.impl.lobby.gsw_cards.quests_card_presenter.ServerEventAbstract.getType (Runtime class dictionary)
- last_stand.gui.impl.lobby.gsw_cards.quests_card_presenter.ServerEventAbstract - **DECLARES_METHOD** -> last_stand.gui.impl.lobby.gsw_cards.quests_card_presenter.ServerEventAbstract.isGuiDisabled (Runtime class dictionary)
- last_stand.gui.impl.lobby.gsw_cards.quests_card_presenter.ServerEventAbstract - **DECLARES_METHOD** -> last_stand.gui.impl.lobby.gsw_cards.quests_card_presenter.ServerEventAbstract.setGroupID (Runtime class dictionary)
- last_stand.gui.impl.lobby.gsw_cards.quests_card_presenter.ServerEventAbstract - **DECLARES_METHOD** -> last_stand.gui.impl.lobby.gsw_cards.quests_card_presenter.ServerEventAbstract.getFinishTimeLeft (Runtime class dictionary)
- last_stand.gui.impl.lobby.gsw_cards.quests_card_presenter.ServerEventAbstract - **DECLARES_METHOD** -> last_stand.gui.impl.lobby.gsw_cards.quests_card_presenter.ServerEventAbstract.isTokensOnSale (Runtime class dictionary)
- last_stand.gui.impl.lobby.gsw_cards.quests_card_presenter.ServerEventAbstract - **DECLARES_METHOD** -> last_stand.gui.impl.lobby.gsw_cards.quests_card_presenter.ServerEventAbstract.getBonuses (Runtime class dictionary)
- last_stand.gui.impl.lobby.gsw_cards.quests_card_presenter.ServerEventAbstract - **DECLARES_METHOD** -> last_stand.gui.impl.lobby.gsw_cards.quests_card_presenter.ServerEventAbstract.getUserName (Runtime class dictionary)
- last_stand.gui.impl.lobby.gsw_cards.quests_card_presenter.ServerEventAbstract - **DECLARES_METHOD** -> last_stand.gui.impl.lobby.gsw_cards.quests_card_presenter.ServerEventAbstract.getData (Runtime class dictionary)
- last_stand.gui.impl.lobby.gsw_cards.quests_card_presenter.ServerEventAbstract - **DECLARES_METHOD** -> last_stand.gui.impl.lobby.gsw_cards.quests_card_presenter.ServerEventAbstract.getFinishTimeRaw (Runtime class dictionary)
- last_stand.gui.impl.lobby.gsw_cards.quests_card_presenter.ServerEventAbstract - **DECLARES_METHOD** -> last_stand.gui.impl.lobby.gsw_cards.quests_card_presenter.ServerEventAbstract.getUserType (Runtime class dictionary)
- last_stand.gui.impl.lobby.gsw_cards.quests_card_presenter.ServerEventAbstract - **DECLARES_METHOD** -> last_stand.gui.impl.lobby.gsw_cards.quests_card_presenter.ServerEventAbstract.isTokensOnSaleDynamic (Runtime class dictionary)
- last_stand.gui.impl.lobby.gsw_cards.quests_card_presenter.ServerEventAbstract - **DECLARES_METHOD** -> last_stand.gui.impl.lobby.gsw_cards.quests_card_presenter.ServerEventAbstract.isHidden (Runtime class dictionary)
- last_stand.gui.impl.lobby.gsw_cards.quests_card_presenter.ServerEventAbstract - **DECLARES_METHOD** -> last_stand.gui.impl.lobby.gsw_cards.quests_card_presenter.ServerEventAbstract.getFinishTime (Runtime class dictionary)
- last_stand.gui.impl.lobby.gsw_cards.quests_card_presenter.ServerEventAbstract - **DECLARES_METHOD** -> last_stand.gui.impl.lobby.gsw_cards.quests_card_presenter.ServerEventAbstract.getGroupID (Runtime class dictionary)
- last_stand.gui.impl.lobby.gsw_cards.quests_card_presenter.ServerEventAbstract - **DECLARES_METHOD** -> last_stand.gui.impl.lobby.gsw_cards.quests_card_presenter.ServerEventAbstract.getNearestActivityTimeLeft (Runtime class dictionary)
- last_stand.gui.impl.lobby.gsw_cards.quests_card_presenter.ServerEventAbstract - **DECLARES_METHOD** -> last_stand.gui.impl.lobby.gsw_cards.quests_card_presenter.ServerEventAbstract.isAvailable (Runtime class dictionary)
- last_stand.gui.impl.lobby.gsw_cards.quests_card_presenter - **IMPORTS** -> helpers.dependency (Runtime module namespace reference)
- last_stand.gui.impl.lobby.gsw_cards.quests_card_presenter.ILSController - **INHERITS** -> skeletons.gui.game_control.IGameController (Runtime class __bases__)
- last_stand.gui.impl.lobby.gsw_cards.quests_card_presenter.ILSController - **DECLARES_METHOD** -> last_stand.gui.impl.lobby.gsw_cards.quests_card_presenter.ILSController.isInfoPageEnabled (Runtime class dictionary)
- last_stand.gui.impl.lobby.gsw_cards.quests_card_presenter.ILSController - **DECLARES_PROPERTY** -> last_stand.gui.impl.lobby.gsw_cards.quests_card_presenter.ILSController.lootBoxesEvent (Runtime property descriptor)
- last_stand.gui.impl.lobby.gsw_cards.quests_card_presenter.ILSController - **DECLARES_METHOD** -> last_stand.gui.impl.lobby.gsw_cards.quests_card_presenter.ILSController.selectBattle (Runtime class dictionary)
- last_stand.gui.impl.lobby.gsw_cards.quests_card_presenter.ILSController - **DECLARES_METHOD** -> last_stand.gui.impl.lobby.gsw_cards.quests_card_presenter.ILSController.isIntroVideoEnabled (Runtime class dictionary)
- last_stand.gui.impl.lobby.gsw_cards.quests_card_presenter.ILSController - **DECLARES_METHOD** -> last_stand.gui.impl.lobby.gsw_cards.quests_card_presenter.ILSController.isLootBoxEntryPointEnabled (Runtime class dictionary)
- last_stand.gui.impl.lobby.gsw_cards.quests_card_presenter.ILSController - **DECLARES_METHOD** -> last_stand.gui.impl.lobby.gsw_cards.quests_card_presenter.ILSController.isBattlesEnabled (Runtime class dictionary)
- last_stand.gui.impl.lobby.gsw_cards.quests_card_presenter.ILSController - **DECLARES_METHOD** -> last_stand.gui.impl.lobby.gsw_cards.quests_card_presenter.ILSController.openHangar (Runtime class dictionary)
- last_stand.gui.impl.lobby.gsw_cards.quests_card_presenter.ILSController - **DECLARES_METHOD** -> last_stand.gui.impl.lobby.gsw_cards.quests_card_presenter.ILSController.isPromoScreenEnabled (Runtime class dictionary)
- last_stand.gui.impl.lobby.gsw_cards.quests_card_presenter.ILSController - **DECLARES_METHOD** -> last_stand.gui.impl.lobby.gsw_cards.quests_card_presenter.ILSController.isHangar3dPointVisible (Runtime class dictionary)
- last_stand.gui.impl.lobby.gsw_cards.quests_card_presenter.ILSController - **DECLARES_METHOD** -> last_stand.gui.impl.lobby.gsw_cards.quests_card_presenter.ILSController.getVehiclesCriteria (Runtime class dictionary)
- last_stand.gui.impl.lobby.gsw_cards.quests_card_presenter.ILSController - **DECLARES_METHOD** -> last_stand.gui.impl.lobby.gsw_cards.quests_card_presenter.ILSController.isEnabled (Runtime class dictionary)
- last_stand.gui.impl.lobby.gsw_cards.quests_card_presenter.ILSController - **DECLARES_METHOD** -> last_stand.gui.impl.lobby.gsw_cards.quests_card_presenter.ILSController.getVehiclesConfig (Runtime class dictionary)
- last_stand.gui.impl.lobby.gsw_cards.quests_card_presenter.ILSController - **DECLARES_METHOD** -> last_stand.gui.impl.lobby.gsw_cards.quests_card_presenter.ILSController.isParallaxEnabled (Runtime class dictionary)
- last_stand.gui.impl.lobby.gsw_cards.quests_card_presenter.ILSController - **DECLARES_METHOD** -> last_stand.gui.impl.lobby.gsw_cards.quests_card_presenter.ILSController.isEventPrb (Runtime class dictionary)
- last_stand.gui.impl.lobby.gsw_cards.quests_card_presenter.ILSController - **DECLARES_METHOD** -> last_stand.gui.impl.lobby.gsw_cards.quests_card_presenter.ILSController.getSuitableVehicles (Runtime class dictionary)
- last_stand.gui.impl.lobby.gsw_cards.quests_card_presenter.ILSController - **DECLARES_METHOD** -> last_stand.gui.impl.lobby.gsw_cards.quests_card_presenter.ILSController.isMetaInfoEnabled (Runtime class dictionary)
- last_stand.gui.impl.lobby.gsw_cards.quests_card_presenter.ILSController - **DECLARES_METHOD** -> last_stand.gui.impl.lobby.gsw_cards.quests_card_presenter.ILSController.getConfig (Runtime class dictionary)
- last_stand.gui.impl.lobby.gsw_cards.quests_card_presenter.ILSController - **DECLARES_METHOD** -> last_stand.gui.impl.lobby.gsw_cards.quests_card_presenter.ILSController.selectRandomMode (Runtime class dictionary)
- last_stand.gui.impl.lobby.gsw_cards.quests_card_presenter.ILSController - **DECLARES_METHOD** -> last_stand.gui.impl.lobby.gsw_cards.quests_card_presenter.ILSController.getModeSettings (Runtime class dictionary)
- last_stand.gui.impl.lobby.gsw_cards.quests_card_presenter.ILSController - **DECLARES_METHOD** -> last_stand.gui.impl.lobby.gsw_cards.quests_card_presenter.ILSController.isAvailable (Runtime class dictionary)
- last_stand.gui.impl.lobby.gsw_cards.quests_card_presenter.ILSController - **DECLARES_METHOD** -> last_stand.gui.impl.lobby.gsw_cards.quests_card_presenter.ILSController.isHangar3dPointRewardVisible (Runtime class dictionary)
- last_stand.gui.impl.lobby.gsw_cards.quests_card_presenter.ILSQuestsUICache - **INHERITS** -> skeletons.gui.game_control.IGameController (Runtime class __bases__)
- last_stand.gui.impl.lobby.gsw_cards.quests_card_presenter.ILSQuestsUICache - **DECLARES_METHOD** -> last_stand.gui.impl.lobby.gsw_cards.quests_card_presenter.ILSQuestsUICache.getQuests (Runtime class dictionary)
- last_stand.gui.impl.lobby.gsw_cards.quests_card_presenter - **IMPORTS** -> typing (Runtime module namespace reference)
- last_stand.gui.impl.lobby.gsw_cards.quests_card_presenter.QuestsViewModel - **INHERITS** -> frameworks.wulf.view.view_model.ViewModel (Runtime class __bases__)
- last_stand.gui.impl.lobby.gsw_cards.quests_card_presenter.QuestsViewModel - **DECLARES_METHOD** -> last_stand.gui.impl.lobby.gsw_cards.quests_card_presenter.QuestsViewModel.setDescription (Runtime class dictionary)
- last_stand.gui.impl.lobby.gsw_cards.quests_card_presenter.QuestsViewModel - **DECLARES_METHOD** -> last_stand.gui.impl.lobby.gsw_cards.quests_card_presenter.QuestsViewModel.getAllDailyCompleted (Runtime class dictionary)
- last_stand.gui.impl.lobby.gsw_cards.quests_card_presenter.QuestsViewModel - **DECLARES_METHOD** -> last_stand.gui.impl.lobby.gsw_cards.quests_card_presenter.QuestsViewModel.setName (Runtime class dictionary)
- last_stand.gui.impl.lobby.gsw_cards.quests_card_presenter.QuestsViewModel - **DECLARES_METHOD** -> last_stand.gui.impl.lobby.gsw_cards.quests_card_presenter.QuestsViewModel.setEarned (Runtime class dictionary)
- last_stand.gui.impl.lobby.gsw_cards.quests_card_presenter.QuestsViewModel - **DECLARES_METHOD** -> last_stand.gui.impl.lobby.gsw_cards.quests_card_presenter.QuestsViewModel.getDescription (Runtime class dictionary)
- last_stand.gui.impl.lobby.gsw_cards.quests_card_presenter.QuestsViewModel - **DECLARES_METHOD** -> last_stand.gui.impl.lobby.gsw_cards.quests_card_presenter.QuestsViewModel.setAllDailyCompleted (Runtime class dictionary)
- last_stand.gui.impl.lobby.gsw_cards.quests_card_presenter.QuestsViewModel - **DECLARES_METHOD** -> last_stand.gui.impl.lobby.gsw_cards.quests_card_presenter.QuestsViewModel.getEarned (Runtime class dictionary)
- last_stand.gui.impl.lobby.gsw_cards.quests_card_presenter.QuestsViewModel - **DECLARES_METHOD** -> last_stand.gui.impl.lobby.gsw_cards.quests_card_presenter.QuestsViewModel.setConditionName (Runtime class dictionary)
- last_stand.gui.impl.lobby.gsw_cards.quests_card_presenter.QuestsViewModel - **DECLARES_METHOD** -> last_stand.gui.impl.lobby.gsw_cards.quests_card_presenter.QuestsViewModel.getIsHidden (Runtime class dictionary)
- last_stand.gui.impl.lobby.gsw_cards.quests_card_presenter.QuestsViewModel - **DECLARES_METHOD** -> last_stand.gui.impl.lobby.gsw_cards.quests_card_presenter.QuestsViewModel.getBonusesType (Runtime class dictionary)
- last_stand.gui.impl.lobby.gsw_cards.quests_card_presenter.QuestsViewModel - **DECLARES_METHOD** -> last_stand.gui.impl.lobby.gsw_cards.quests_card_presenter.QuestsViewModel.getBonuses (Runtime class dictionary)
- last_stand.gui.impl.lobby.gsw_cards.quests_card_presenter.QuestsViewModel - **DECLARES_METHOD** -> last_stand.gui.impl.lobby.gsw_cards.quests_card_presenter.QuestsViewModel.getResetTime (Runtime class dictionary)
- last_stand.gui.impl.lobby.gsw_cards.quests_card_presenter.QuestsViewModel - **DECLARES_METHOD** -> last_stand.gui.impl.lobby.gsw_cards.quests_card_presenter.QuestsViewModel.setIsHidden (Runtime class dictionary)
- last_stand.gui.impl.lobby.gsw_cards.quests_card_presenter.QuestsViewModel - **DECLARES_METHOD** -> last_stand.gui.impl.lobby.gsw_cards.quests_card_presenter.QuestsViewModel.setCurrentProgress (Runtime class dictionary)
- last_stand.gui.impl.lobby.gsw_cards.quests_card_presenter.QuestsViewModel - **DECLARES_METHOD** -> last_stand.gui.impl.lobby.gsw_cards.quests_card_presenter.QuestsViewModel.getIsCompleted (Runtime class dictionary)
- last_stand.gui.impl.lobby.gsw_cards.quests_card_presenter.QuestsViewModel - **DECLARES_METHOD** -> last_stand.gui.impl.lobby.gsw_cards.quests_card_presenter.QuestsViewModel.getConditionName (Runtime class dictionary)
- last_stand.gui.impl.lobby.gsw_cards.quests_card_presenter.QuestsViewModel - **DECLARES_METHOD** -> last_stand.gui.impl.lobby.gsw_cards.quests_card_presenter.QuestsViewModel.setResetTime (Runtime class dictionary)
- last_stand.gui.impl.lobby.gsw_cards.quests_card_presenter.QuestsViewModel - **DECLARES_METHOD** -> last_stand.gui.impl.lobby.gsw_cards.quests_card_presenter.QuestsViewModel._initialize (Runtime class dictionary)
- last_stand.gui.impl.lobby.gsw_cards.quests_card_presenter.QuestsViewModel - **DECLARES_METHOD** -> last_stand.gui.impl.lobby.gsw_cards.quests_card_presenter.QuestsViewModel.getId (Runtime class dictionary)
- last_stand.gui.impl.lobby.gsw_cards.quests_card_presenter.QuestsViewModel - **DECLARES_METHOD** -> last_stand.gui.impl.lobby.gsw_cards.quests_card_presenter.QuestsViewModel.getMaximumProgress (Runtime class dictionary)
- last_stand.gui.impl.lobby.gsw_cards.quests_card_presenter.QuestsViewModel - **DECLARES_METHOD** -> last_stand.gui.impl.lobby.gsw_cards.quests_card_presenter.QuestsViewModel.getAnimateCompletion (Runtime class dictionary)
- last_stand.gui.impl.lobby.gsw_cards.quests_card_presenter.QuestsViewModel - **DECLARES_METHOD** -> last_stand.gui.impl.lobby.gsw_cards.quests_card_presenter.QuestsViewModel.getCurrentProgress (Runtime class dictionary)
- last_stand.gui.impl.lobby.gsw_cards.quests_card_presenter.QuestsViewModel - **DECLARES_METHOD** -> last_stand.gui.impl.lobby.gsw_cards.quests_card_presenter.QuestsViewModel.setAnimateCompletion (Runtime class dictionary)
- last_stand.gui.impl.lobby.gsw_cards.quests_card_presenter.QuestsViewModel - **DECLARES_METHOD** -> last_stand.gui.impl.lobby.gsw_cards.quests_card_presenter.QuestsViewModel.setMaximumProgress (Runtime class dictionary)
- last_stand.gui.impl.lobby.gsw_cards.quests_card_presenter.QuestsViewModel - **DECLARES_METHOD** -> last_stand.gui.impl.lobby.gsw_cards.quests_card_presenter.QuestsViewModel.setId (Runtime class dictionary)
- last_stand.gui.impl.lobby.gsw_cards.quests_card_presenter.QuestsViewModel - **DECLARES_METHOD** -> last_stand.gui.impl.lobby.gsw_cards.quests_card_presenter.QuestsViewModel.setBonuses (Runtime class dictionary)
- last_stand.gui.impl.lobby.gsw_cards.quests_card_presenter.QuestsViewModel - **DECLARES_METHOD** -> last_stand.gui.impl.lobby.gsw_cards.quests_card_presenter.QuestsViewModel.getName (Runtime class dictionary)
- last_stand.gui.impl.lobby.gsw_cards.quests_card_presenter.QuestsViewModel - **DECLARES_METHOD** -> last_stand.gui.impl.lobby.gsw_cards.quests_card_presenter.QuestsViewModel.setIsCompleted (Runtime class dictionary)