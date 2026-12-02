# gui.impl.lobby.user_missions.hangar_widget.presenters.quests_presenter

- **Source:** REPL
- **Source Status:** CONFIRMED
- **Topic:** User Interface
- **Identifier:** REPL://module/gui.impl.lobby.user_missions.hangar_widget.presenters.quests_presenter
- **Objects:** 216
- **Updated:** 2026-12-02 11:13:46

## Objects

### gui.impl.lobby.user_missions.hangar_widget.presenters.quests_presenter

- Type: module
- Evidence Levels: CONFIRMED

**Representation:**

scripts/client/gui/impl/lobby/user_missions/hangar_widget/presenters/quests_presenter.pyc

**Attributes and Metadata (JSON):**

{
  "attribute_count": 32, 
  "attribute_names": [
    "AllQuestsDoneTooltip", 
    "Array", 
    "DailyQuestTooltip", 
    "ExtendedTextTooltip", 
    "IEventsCache", 
    "IGlobalListener", 
    "IMissionsService", 
    "MissionController", 
    "MissionItem", 
    "OverlapCtrlMixin", 
    "QuestsListModel", 
    "QuestsPresenter", 
    "R", 
    "TooltipPositionerMixin", 
    "UserMissionChildPresenter", 
    "UserMissionGroups", 
    "ViewComponent", 
    "WeeklyQuestTooltip", 
    "WidgetQuestModel", 
    "absolute_import", 
    "args2params", 
    "dependency", 
    "findFirst", 
    "getCountdown", 
    "packQuestBonusModel", 
    "showDailyQuests"
  ]
}

**Additional Topics:** Missions and Objectives, Equipment and Consumables, Hangar and Garage

### gui.impl.lobby.user_missions.hangar_widget.presenters.quests_presenter.AllQuestsDoneTooltip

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
    "_fillViewModel", 
    "_onLoading", 
    "viewModel"
  ], 
  "bases": [
    "gui.impl.pub.view_impl.ViewImpl"
  ]
}

**Additional Topics:** Missions and Objectives, Equipment and Consumables, Hangar and Garage

### gui.impl.lobby.user_missions.hangar_widget.presenters.quests_presenter.AllQuestsDoneTooltip._fillViewModel

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.user_missions.hangar_widget.presenters.quests_presenter.AllQuestsDoneTooltip"
}

**Additional Topics:** Missions and Objectives

### gui.impl.lobby.user_missions.hangar_widget.presenters.quests_presenter.AllQuestsDoneTooltip._onLoading

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, *args, **kwargs)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.user_missions.hangar_widget.presenters.quests_presenter.AllQuestsDoneTooltip"
}

**Additional Topics:** Missions and Objectives, Equipment and Consumables, Hangar and Garage

### gui.impl.lobby.user_missions.hangar_widget.presenters.quests_presenter.AllQuestsDoneTooltip.viewModel

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.impl.lobby.user_missions.hangar_widget.presenters.quests_presenter.AllQuestsDoneTooltip"
}

**Additional Topics:** Missions and Objectives

### gui.impl.lobby.user_missions.hangar_widget.presenters.quests_presenter.Array

- Type: class
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "attribute_count": 47, 
  "attribute_names": [
    "_abc_cache", 
    "_abc_generic_negative_cache", 
    "_abc_generic_negative_cache_version", 
    "_abc_registry", 
    "_gorg", 
    "addArray", 
    "addBool", 
    "addMap", 
    "addNumber", 
    "addReal", 
    "addResource", 
    "addString", 
    "addViewModel", 
    "clear", 
    "getValue", 
    "invalidate", 
    "remove", 
    "removeValues", 
    "reserve", 
    "setArray", 
    "setBool", 
    "setMap", 
    "setNumber", 
    "setReal", 
    "setResource", 
    "setString", 
    "setViewModel", 
    "slots", 
    "transaction"
  ], 
  "bases": [
    "typing.Iterable"
  ]
}

**Additional Topics:** Missions and Objectives, Equipment and Consumables, Hangar and Garage

### gui.impl.lobby.user_missions.hangar_widget.presenters.quests_presenter.Array._gorg

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.user_missions.hangar_widget.presenters.quests_presenter.Array"
}

**Additional Topics:** Missions and Objectives, Equipment and Consumables, Hangar and Garage

### gui.impl.lobby.user_missions.hangar_widget.presenters.quests_presenter.Array.addArray

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, value)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.user_missions.hangar_widget.presenters.quests_presenter.Array"
}

**Additional Topics:** Missions and Objectives, Equipment and Consumables, Hangar and Garage

### gui.impl.lobby.user_missions.hangar_widget.presenters.quests_presenter.Array.addBool

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, value)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.user_missions.hangar_widget.presenters.quests_presenter.Array"
}

**Additional Topics:** Missions and Objectives, Equipment and Consumables, Hangar and Garage

### gui.impl.lobby.user_missions.hangar_widget.presenters.quests_presenter.Array.addMap

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, value)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.user_missions.hangar_widget.presenters.quests_presenter.Array"
}

**Additional Topics:** Missions and Objectives, Equipment and Consumables, Hangar and Garage

### gui.impl.lobby.user_missions.hangar_widget.presenters.quests_presenter.Array.addNumber

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, value)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.user_missions.hangar_widget.presenters.quests_presenter.Array"
}

**Additional Topics:** Missions and Objectives, Equipment and Consumables, Hangar and Garage

### gui.impl.lobby.user_missions.hangar_widget.presenters.quests_presenter.Array.addReal

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, value)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.user_missions.hangar_widget.presenters.quests_presenter.Array"
}

**Additional Topics:** Missions and Objectives, Equipment and Consumables, Hangar and Garage

### gui.impl.lobby.user_missions.hangar_widget.presenters.quests_presenter.Array.addResource

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, value)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.user_missions.hangar_widget.presenters.quests_presenter.Array"
}

**Additional Topics:** Missions and Objectives, Equipment and Consumables, Hangar and Garage, Resources and Configuration

### gui.impl.lobby.user_missions.hangar_widget.presenters.quests_presenter.Array.addString

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, value)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.user_missions.hangar_widget.presenters.quests_presenter.Array"
}

**Additional Topics:** Missions and Objectives, Equipment and Consumables, Hangar and Garage

### gui.impl.lobby.user_missions.hangar_widget.presenters.quests_presenter.Array.addViewModel

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, value)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.user_missions.hangar_widget.presenters.quests_presenter.Array"
}

**Additional Topics:** Missions and Objectives

### gui.impl.lobby.user_missions.hangar_widget.presenters.quests_presenter.Array.clear

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.user_missions.hangar_widget.presenters.quests_presenter.Array"
}

**Additional Topics:** Missions and Objectives, Equipment and Consumables, Hangar and Garage

### gui.impl.lobby.user_missions.hangar_widget.presenters.quests_presenter.Array.getValue

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, index)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.user_missions.hangar_widget.presenters.quests_presenter.Array"
}

**Additional Topics:** Missions and Objectives, Equipment and Consumables, Hangar and Garage

### gui.impl.lobby.user_missions.hangar_widget.presenters.quests_presenter.Array.invalidate

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.user_missions.hangar_widget.presenters.quests_presenter.Array"
}

**Additional Topics:** Missions and Objectives, Equipment and Consumables, Hangar and Garage, Security and Validation

### gui.impl.lobby.user_missions.hangar_widget.presenters.quests_presenter.Array.remove

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, index)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.user_missions.hangar_widget.presenters.quests_presenter.Array"
}

**Additional Topics:** Missions and Objectives, Equipment and Consumables, Hangar and Garage

### gui.impl.lobby.user_missions.hangar_widget.presenters.quests_presenter.Array.removeValues

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, indexes)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.user_missions.hangar_widget.presenters.quests_presenter.Array"
}

**Additional Topics:** Missions and Objectives, Equipment and Consumables, Hangar and Garage

### gui.impl.lobby.user_missions.hangar_widget.presenters.quests_presenter.Array.reserve

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, capacity)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.user_missions.hangar_widget.presenters.quests_presenter.Array"
}

**Additional Topics:** Missions and Objectives, Equipment and Consumables, Hangar and Garage

### gui.impl.lobby.user_missions.hangar_widget.presenters.quests_presenter.Array.setArray

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, index, value)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.user_missions.hangar_widget.presenters.quests_presenter.Array"
}

**Additional Topics:** Missions and Objectives, Equipment and Consumables, Hangar and Garage

### gui.impl.lobby.user_missions.hangar_widget.presenters.quests_presenter.Array.setBool

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, index, value)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.user_missions.hangar_widget.presenters.quests_presenter.Array"
}

**Additional Topics:** Missions and Objectives, Equipment and Consumables, Hangar and Garage

### gui.impl.lobby.user_missions.hangar_widget.presenters.quests_presenter.Array.setMap

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, index, value)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.user_missions.hangar_widget.presenters.quests_presenter.Array"
}

**Additional Topics:** Missions and Objectives, Equipment and Consumables, Hangar and Garage

### gui.impl.lobby.user_missions.hangar_widget.presenters.quests_presenter.Array.setNumber

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, index, value)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.user_missions.hangar_widget.presenters.quests_presenter.Array"
}

**Additional Topics:** Missions and Objectives, Equipment and Consumables, Hangar and Garage

### gui.impl.lobby.user_missions.hangar_widget.presenters.quests_presenter.Array.setReal

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, index, value)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.user_missions.hangar_widget.presenters.quests_presenter.Array"
}

**Additional Topics:** Missions and Objectives, Equipment and Consumables, Hangar and Garage

### gui.impl.lobby.user_missions.hangar_widget.presenters.quests_presenter.Array.setResource

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, index, value)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.user_missions.hangar_widget.presenters.quests_presenter.Array"
}

**Additional Topics:** Missions and Objectives, Equipment and Consumables, Hangar and Garage, Resources and Configuration

### gui.impl.lobby.user_missions.hangar_widget.presenters.quests_presenter.Array.setString

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, index, value)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.user_missions.hangar_widget.presenters.quests_presenter.Array"
}

**Additional Topics:** Missions and Objectives, Equipment and Consumables, Hangar and Garage

### gui.impl.lobby.user_missions.hangar_widget.presenters.quests_presenter.Array.setViewModel

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, index, value)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.user_missions.hangar_widget.presenters.quests_presenter.Array"
}

**Additional Topics:** Missions and Objectives

### gui.impl.lobby.user_missions.hangar_widget.presenters.quests_presenter.Array.transaction

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (*args, **kwds)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.user_missions.hangar_widget.presenters.quests_presenter.Array"
}

**Additional Topics:** Missions and Objectives, Equipment and Consumables, Hangar and Garage, Store and Purchases

### gui.impl.lobby.user_missions.hangar_widget.presenters.quests_presenter.DailyQuestTooltip

- Type: class
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "attribute_count": 9, 
  "attribute_names": [
    "_abc_cache", 
    "_abc_negative_cache", 
    "_abc_negative_cache_version", 
    "_abc_registry", 
    "_getRewardsSortKey", 
    "_getSettings"
  ], 
  "bases": [
    "gui.impl.lobby.user_missions.tooltips.quest_tooltip.BaseQuestTooltip"
  ]
}

**Additional Topics:** Missions and Objectives, Equipment and Consumables, Hangar and Garage

### gui.impl.lobby.user_missions.hangar_widget.presenters.quests_presenter.DailyQuestTooltip._getRewardsSortKey

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.user_missions.hangar_widget.presenters.quests_presenter.DailyQuestTooltip"
}

**Additional Topics:** Missions and Objectives, Equipment and Consumables, Hangar and Garage, Progression and Economy

### gui.impl.lobby.user_missions.hangar_widget.presenters.quests_presenter.DailyQuestTooltip._getSettings

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.user_missions.hangar_widget.presenters.quests_presenter.DailyQuestTooltip"
}

**Additional Topics:** Missions and Objectives, Equipment and Consumables, Hangar and Garage, Resources and Configuration

### gui.impl.lobby.user_missions.hangar_widget.presenters.quests_presenter.ExtendedTextTooltip

- Type: class
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "attribute_count": 13, 
  "attribute_names": [
    "_ExtendedTextTooltip__stringifyKwargs", 
    "_ExtendedTextTooltip__text", 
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

**Additional Topics:** Missions and Objectives, Equipment and Consumables, Hangar and Garage, Localization and Text

### gui.impl.lobby.user_missions.hangar_widget.presenters.quests_presenter.ExtendedTextTooltip._onLoading

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, *args, **kwargs)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.user_missions.hangar_widget.presenters.quests_presenter.ExtendedTextTooltip"
}

**Additional Topics:** Missions and Objectives, Equipment and Consumables, Hangar and Garage, Localization and Text

### gui.impl.lobby.user_missions.hangar_widget.presenters.quests_presenter.ExtendedTextTooltip.viewModel

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.impl.lobby.user_missions.hangar_widget.presenters.quests_presenter.ExtendedTextTooltip"
}

**Additional Topics:** Missions and Objectives

### gui.impl.lobby.user_missions.hangar_widget.presenters.quests_presenter.IEventsCache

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

**Additional Topics:** Missions and Objectives, Equipment and Consumables, Events and Handlers, Hangar and Garage

### gui.impl.lobby.user_missions.hangar_widget.presenters.quests_presenter.IEventsCache.clear

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.user_missions.hangar_widget.presenters.quests_presenter.IEventsCache"
}

**Additional Topics:** Missions and Objectives, Equipment and Consumables, Events and Handlers, Hangar and Garage

### gui.impl.lobby.user_missions.hangar_widget.presenters.quests_presenter.IEventsCache.dailyQuests

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.impl.lobby.user_missions.hangar_widget.presenters.quests_presenter.IEventsCache"
}

**Additional Topics:** Missions and Objectives, Equipment and Consumables, Events and Handlers, Hangar and Garage

### gui.impl.lobby.user_missions.hangar_widget.presenters.quests_presenter.IEventsCache.fini

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.user_missions.hangar_widget.presenters.quests_presenter.IEventsCache"
}

**Additional Topics:** Missions and Objectives, Equipment and Consumables, Events and Handlers, Hangar and Garage

### gui.impl.lobby.user_missions.hangar_widget.presenters.quests_presenter.IEventsCache.getActionEntities

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.user_missions.hangar_widget.presenters.quests_presenter.IEventsCache"
}

**Additional Topics:** Missions and Objectives, Equipment and Consumables, Events and Handlers, Hangar and Garage

### gui.impl.lobby.user_missions.hangar_widget.presenters.quests_presenter.IEventsCache.getActions

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.user_missions.hangar_widget.presenters.quests_presenter.IEventsCache"
}

**Additional Topics:** Missions and Objectives, Equipment and Consumables, Events and Handlers, Hangar and Garage

### gui.impl.lobby.user_missions.hangar_widget.presenters.quests_presenter.IEventsCache.getActiveQuests

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.user_missions.hangar_widget.presenters.quests_presenter.IEventsCache"
}

**Additional Topics:** Missions and Objectives, Equipment and Consumables, Events and Handlers, Hangar and Garage

### gui.impl.lobby.user_missions.hangar_widget.presenters.quests_presenter.IEventsCache.getAdvisableQuests

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.user_missions.hangar_widget.presenters.quests_presenter.IEventsCache"
}

**Additional Topics:** Missions and Objectives, Equipment and Consumables, Events and Handlers, Hangar and Garage

### gui.impl.lobby.user_missions.hangar_widget.presenters.quests_presenter.IEventsCache.getAffectedAction

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, item)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.user_missions.hangar_widget.presenters.quests_presenter.IEventsCache"
}

**Additional Topics:** Missions and Objectives, Equipment and Consumables, Events and Handlers, Hangar and Garage

### gui.impl.lobby.user_missions.hangar_widget.presenters.quests_presenter.IEventsCache.getAllEvents

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.user_missions.hangar_widget.presenters.quests_presenter.IEventsCache"
}

**Additional Topics:** Missions and Objectives, Equipment and Consumables, Events and Handlers, Hangar and Garage

### gui.impl.lobby.user_missions.hangar_widget.presenters.quests_presenter.IEventsCache.getAllQuests

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.user_missions.hangar_widget.presenters.quests_presenter.IEventsCache"
}

**Additional Topics:** Missions and Objectives, Equipment and Consumables, Events and Handlers, Hangar and Garage

### gui.impl.lobby.user_missions.hangar_widget.presenters.quests_presenter.IEventsCache.getAnnouncedActions

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.user_missions.hangar_widget.presenters.quests_presenter.IEventsCache"
}

**Additional Topics:** Missions and Objectives, Equipment and Consumables, Events and Handlers, Hangar and Garage

### gui.impl.lobby.user_missions.hangar_widget.presenters.quests_presenter.IEventsCache.getBalancedSquadBounds

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.user_missions.hangar_widget.presenters.quests_presenter.IEventsCache"
}

**Additional Topics:** Missions and Objectives, Equipment and Consumables, Events and Handlers, Hangar and Garage

### gui.impl.lobby.user_missions.hangar_widget.presenters.quests_presenter.IEventsCache.getBattleQuests

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.user_missions.hangar_widget.presenters.quests_presenter.IEventsCache"
}

**Additional Topics:** Missions and Objectives, Battle Logic, Equipment and Consumables, Events and Handlers

### gui.impl.lobby.user_missions.hangar_widget.presenters.quests_presenter.IEventsCache.getBoosterAction

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.user_missions.hangar_widget.presenters.quests_presenter.IEventsCache"
}

**Additional Topics:** Equipment and Consumables, Missions and Objectives, Events and Handlers, Hangar and Garage

### gui.impl.lobby.user_missions.hangar_widget.presenters.quests_presenter.IEventsCache.getCompensation

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, tokenID)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.user_missions.hangar_widget.presenters.quests_presenter.IEventsCache"
}

**Additional Topics:** Missions and Objectives, Equipment and Consumables, Events and Handlers, Hangar and Garage

### gui.impl.lobby.user_missions.hangar_widget.presenters.quests_presenter.IEventsCache.getCurrentEvents

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.user_missions.hangar_widget.presenters.quests_presenter.IEventsCache"
}

**Additional Topics:** Missions and Objectives, Equipment and Consumables, Events and Handlers, Hangar and Garage

### gui.impl.lobby.user_missions.hangar_widget.presenters.quests_presenter.IEventsCache.getDailyEpicQuest

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.user_missions.hangar_widget.presenters.quests_presenter.IEventsCache"
}

**Additional Topics:** Missions and Objectives, Equipment and Consumables, Events and Handlers, Hangar and Garage

### gui.impl.lobby.user_missions.hangar_widget.presenters.quests_presenter.IEventsCache.getDailyQuests

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.user_missions.hangar_widget.presenters.quests_presenter.IEventsCache"
}

**Additional Topics:** Missions and Objectives, Equipment and Consumables, Events and Handlers, Hangar and Garage

### gui.impl.lobby.user_missions.hangar_widget.presenters.quests_presenter.IEventsCache.getEconomicsAction

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, name)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.user_missions.hangar_widget.presenters.quests_presenter.IEventsCache"
}

**Additional Topics:** Missions and Objectives, Equipment and Consumables, Events and Handlers, Hangar and Garage

### gui.impl.lobby.user_missions.hangar_widget.presenters.quests_presenter.IEventsCache.getEvents

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.user_missions.hangar_widget.presenters.quests_presenter.IEventsCache"
}

**Additional Topics:** Missions and Objectives, Equipment and Consumables, Events and Handlers, Hangar and Garage

### gui.impl.lobby.user_missions.hangar_widget.presenters.quests_presenter.IEventsCache.getFutureEvents

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.user_missions.hangar_widget.presenters.quests_presenter.IEventsCache"
}

**Additional Topics:** Missions and Objectives, Equipment and Consumables, Events and Handlers, Hangar and Garage

### gui.impl.lobby.user_missions.hangar_widget.presenters.quests_presenter.IEventsCache.getGroups

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.user_missions.hangar_widget.presenters.quests_presenter.IEventsCache"
}

**Additional Topics:** Missions and Objectives, Equipment and Consumables, Events and Handlers, Hangar and Garage

### gui.impl.lobby.user_missions.hangar_widget.presenters.quests_presenter.IEventsCache.getHiddenQuests

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.user_missions.hangar_widget.presenters.quests_presenter.IEventsCache"
}

**Additional Topics:** Missions and Objectives, Equipment and Consumables, Events and Handlers, Hangar and Garage

### gui.impl.lobby.user_missions.hangar_widget.presenters.quests_presenter.IEventsCache.getItemAction

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.user_missions.hangar_widget.presenters.quests_presenter.IEventsCache"
}

**Additional Topics:** Missions and Objectives, Equipment and Consumables, Events and Handlers, Hangar and Garage

### gui.impl.lobby.user_missions.hangar_widget.presenters.quests_presenter.IEventsCache.getLobbyHeaderTabCounter

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.user_missions.hangar_widget.presenters.quests_presenter.IEventsCache"
}

**Additional Topics:** Missions and Objectives, Statistics and Analytics, Equipment and Consumables, Events and Handlers

### gui.impl.lobby.user_missions.hangar_widget.presenters.quests_presenter.IEventsCache.getLockedPersonalMissions

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.user_missions.hangar_widget.presenters.quests_presenter.IEventsCache"
}

**Additional Topics:** Missions and Objectives

### gui.impl.lobby.user_missions.hangar_widget.presenters.quests_presenter.IEventsCache.getLockedQuestTypes

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, branch)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.user_missions.hangar_widget.presenters.quests_presenter.IEventsCache"
}

**Additional Topics:** Missions and Objectives, Equipment and Consumables, Events and Handlers, Hangar and Garage

### gui.impl.lobby.user_missions.hangar_widget.presenters.quests_presenter.IEventsCache.getMotiveQuests

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.user_missions.hangar_widget.presenters.quests_presenter.IEventsCache"
}

**Additional Topics:** Missions and Objectives, Equipment and Consumables, Events and Handlers, Hangar and Garage

### gui.impl.lobby.user_missions.hangar_widget.presenters.quests_presenter.IEventsCache.getPersonalMissions

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.user_missions.hangar_widget.presenters.quests_presenter.IEventsCache"
}

**Additional Topics:** Missions and Objectives

### gui.impl.lobby.user_missions.hangar_widget.presenters.quests_presenter.IEventsCache.getPremiumQuests

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.user_missions.hangar_widget.presenters.quests_presenter.IEventsCache"
}

**Additional Topics:** Missions and Objectives, Equipment and Consumables, Events and Handlers, Hangar and Garage

### gui.impl.lobby.user_missions.hangar_widget.presenters.quests_presenter.IEventsCache.getProgressiveReward

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.user_missions.hangar_widget.presenters.quests_presenter.IEventsCache"
}

**Additional Topics:** Missions and Objectives, Equipment and Consumables, Events and Handlers, Hangar and Garage

### gui.impl.lobby.user_missions.hangar_widget.presenters.quests_presenter.IEventsCache.getQuestByID

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, qID)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.user_missions.hangar_widget.presenters.quests_presenter.IEventsCache"
}

**Additional Topics:** Missions and Objectives, Equipment and Consumables, Events and Handlers, Hangar and Garage

### gui.impl.lobby.user_missions.hangar_widget.presenters.quests_presenter.IEventsCache.getQuests

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.user_missions.hangar_widget.presenters.quests_presenter.IEventsCache"
}

**Additional Topics:** Missions and Objectives, Equipment and Consumables, Events and Handlers, Hangar and Garage

### gui.impl.lobby.user_missions.hangar_widget.presenters.quests_presenter.IEventsCache.getQuestsByIDs

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, qIDs)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.user_missions.hangar_widget.presenters.quests_presenter.IEventsCache"
}

**Additional Topics:** Missions and Objectives, Equipment and Consumables, Events and Handlers, Hangar and Garage

### gui.impl.lobby.user_missions.hangar_widget.presenters.quests_presenter.IEventsCache.getQuestsByTokenBonus

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, token)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.user_missions.hangar_widget.presenters.quests_presenter.IEventsCache"
}

**Additional Topics:** Missions and Objectives, Equipment and Consumables, Events and Handlers, Hangar and Garage

### gui.impl.lobby.user_missions.hangar_widget.presenters.quests_presenter.IEventsCache.getQuestsByTokenRequirement

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, token)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.user_missions.hangar_widget.presenters.quests_presenter.IEventsCache"
}

**Additional Topics:** Missions and Objectives, Equipment and Consumables, Events and Handlers, Hangar and Garage

### gui.impl.lobby.user_missions.hangar_widget.presenters.quests_presenter.IEventsCache.getQuestsDossierBonuses

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.user_missions.hangar_widget.presenters.quests_presenter.IEventsCache"
}

**Additional Topics:** Missions and Objectives, Equipment and Consumables, Events and Handlers, Hangar and Garage

### gui.impl.lobby.user_missions.hangar_widget.presenters.quests_presenter.IEventsCache.getRankedQuests

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.user_missions.hangar_widget.presenters.quests_presenter.IEventsCache"
}

**Additional Topics:** Missions and Objectives, Battle Modes and Scenarios, Equipment and Consumables, Events and Handlers

### gui.impl.lobby.user_missions.hangar_widget.presenters.quests_presenter.IEventsCache.getRentAction

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, item, rentPackage)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.user_missions.hangar_widget.presenters.quests_presenter.IEventsCache"
}

**Additional Topics:** Missions and Objectives, Equipment and Consumables, Events and Handlers, Hangar and Garage

### gui.impl.lobby.user_missions.hangar_widget.presenters.quests_presenter.IEventsCache.getSquadBonusLevelDistance

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.user_missions.hangar_widget.presenters.quests_presenter.IEventsCache"
}

**Additional Topics:** Missions and Objectives, Equipment and Consumables, Events and Handlers, Hangar and Garage

### gui.impl.lobby.user_missions.hangar_widget.presenters.quests_presenter.IEventsCache.getSquadPenaltyLevelDistance

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.user_missions.hangar_widget.presenters.quests_presenter.IEventsCache"
}

**Additional Topics:** Missions and Objectives, Equipment and Consumables, Events and Handlers, Hangar and Garage

### gui.impl.lobby.user_missions.hangar_widget.presenters.quests_presenter.IEventsCache.getSquadXPFactor

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.user_missions.hangar_widget.presenters.quests_presenter.IEventsCache"
}

**Additional Topics:** Missions and Objectives, Equipment and Consumables, Events and Handlers, Hangar and Garage

### gui.impl.lobby.user_missions.hangar_widget.presenters.quests_presenter.IEventsCache.getSquadZeroBonuses

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.user_missions.hangar_widget.presenters.quests_presenter.IEventsCache"
}

**Additional Topics:** Missions and Objectives, Equipment and Consumables, Events and Handlers, Hangar and Garage

### gui.impl.lobby.user_missions.hangar_widget.presenters.quests_presenter.IEventsCache.getUngroupedBasicQuestByID

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, qID)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.user_missions.hangar_widget.presenters.quests_presenter.IEventsCache"
}

**Additional Topics:** Missions and Objectives, Equipment and Consumables, Events and Handlers, Hangar and Garage

### gui.impl.lobby.user_missions.hangar_widget.presenters.quests_presenter.IEventsCache.getWeeklyQuests

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.user_missions.hangar_widget.presenters.quests_presenter.IEventsCache"
}

**Additional Topics:** Missions and Objectives, Equipment and Consumables, Events and Handlers, Hangar and Garage

### gui.impl.lobby.user_missions.hangar_widget.presenters.quests_presenter.IEventsCache.hasQuestDelayedRewards

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, questID)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.user_missions.hangar_widget.presenters.quests_presenter.IEventsCache"
}

**Additional Topics:** Missions and Objectives, Equipment and Consumables, Events and Handlers, Hangar and Garage

### gui.impl.lobby.user_missions.hangar_widget.presenters.quests_presenter.IEventsCache.init

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.user_missions.hangar_widget.presenters.quests_presenter.IEventsCache"
}

**Additional Topics:** Missions and Objectives, Equipment and Consumables, Events and Handlers, Hangar and Garage

### gui.impl.lobby.user_missions.hangar_widget.presenters.quests_presenter.IEventsCache.isBalancedSquadEnabled

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.user_missions.hangar_widget.presenters.quests_presenter.IEventsCache"
}

**Additional Topics:** Missions and Objectives, Equipment and Consumables, Events and Handlers, Hangar and Garage

### gui.impl.lobby.user_missions.hangar_widget.presenters.quests_presenter.IEventsCache.isSquadXpFactorsEnabled

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.user_missions.hangar_widget.presenters.quests_presenter.IEventsCache"
}

**Additional Topics:** Missions and Objectives, Equipment and Consumables, Events and Handlers, Hangar and Garage

### gui.impl.lobby.user_missions.hangar_widget.presenters.quests_presenter.IEventsCache.isStarted

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.impl.lobby.user_missions.hangar_widget.presenters.quests_presenter.IEventsCache"
}

**Additional Topics:** Missions and Objectives, Equipment and Consumables, Events and Handlers, Hangar and Garage

### gui.impl.lobby.user_missions.hangar_widget.presenters.quests_presenter.IEventsCache.prefetcher

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.impl.lobby.user_missions.hangar_widget.presenters.quests_presenter.IEventsCache"
}

**Additional Topics:** Missions and Objectives, Equipment and Consumables, Events and Handlers, Hangar and Garage

### gui.impl.lobby.user_missions.hangar_widget.presenters.quests_presenter.IEventsCache.questsProgress

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.impl.lobby.user_missions.hangar_widget.presenters.quests_presenter.IEventsCache"
}

**Additional Topics:** Missions and Objectives, Equipment and Consumables, Events and Handlers, Hangar and Garage

### gui.impl.lobby.user_missions.hangar_widget.presenters.quests_presenter.IEventsCache.start

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.user_missions.hangar_widget.presenters.quests_presenter.IEventsCache"
}

**Additional Topics:** Missions and Objectives, Equipment and Consumables, Events and Handlers, Hangar and Garage

### gui.impl.lobby.user_missions.hangar_widget.presenters.quests_presenter.IEventsCache.stop

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.user_missions.hangar_widget.presenters.quests_presenter.IEventsCache"
}

**Additional Topics:** Missions and Objectives, Equipment and Consumables, Events and Handlers, Hangar and Garage

### gui.impl.lobby.user_missions.hangar_widget.presenters.quests_presenter.IEventsCache.update

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.user_missions.hangar_widget.presenters.quests_presenter.IEventsCache"
}

**Additional Topics:** Missions and Objectives, Equipment and Consumables, Events and Handlers, Hangar and Garage

### gui.impl.lobby.user_missions.hangar_widget.presenters.quests_presenter.IEventsCache.waitForSync

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.impl.lobby.user_missions.hangar_widget.presenters.quests_presenter.IEventsCache"
}

**Additional Topics:** Missions and Objectives, Client-Server Communication, Equipment and Consumables, Events and Handlers

### gui.impl.lobby.user_missions.hangar_widget.presenters.quests_presenter.IGlobalListener

- Type: class
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "attribute_count": 6, 
  "attribute_names": [
    "onPrbEntitySwitched", 
    "onPrbEntitySwitching", 
    "startGlobalListening", 
    "stopGlobalListening"
  ], 
  "bases": [
    "gui.prb_control.entities.base.legacy.listener.ILegacyListener", 
    "gui.prb_control.entities.base.unit.listener.IUnitListener", 
    "gui.prb_control.entities.base.pre_queue.listener.IPreQueueListener", 
    "gui.prb_control.entities.base.unit.listener.IStrongholdListener", 
    "gui.prb_control.entities.base.listener.IPrbListener"
  ]
}

**Additional Topics:** Missions and Objectives, Equipment and Consumables, Events and Handlers, Hangar and Garage

### gui.impl.lobby.user_missions.hangar_widget.presenters.quests_presenter.IGlobalListener.onPrbEntitySwitched

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.user_missions.hangar_widget.presenters.quests_presenter.IGlobalListener"
}

**Additional Topics:** Missions and Objectives, BigWorld Engine, Entities and Components, Equipment and Consumables

### gui.impl.lobby.user_missions.hangar_widget.presenters.quests_presenter.IGlobalListener.onPrbEntitySwitching

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.user_missions.hangar_widget.presenters.quests_presenter.IGlobalListener"
}

**Additional Topics:** Missions and Objectives, BigWorld Engine, Entities and Components, Equipment and Consumables

### gui.impl.lobby.user_missions.hangar_widget.presenters.quests_presenter.IGlobalListener.startGlobalListening

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.user_missions.hangar_widget.presenters.quests_presenter.IGlobalListener"
}

**Additional Topics:** Missions and Objectives, Equipment and Consumables, Events and Handlers, Hangar and Garage

### gui.impl.lobby.user_missions.hangar_widget.presenters.quests_presenter.IGlobalListener.stopGlobalListening

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.user_missions.hangar_widget.presenters.quests_presenter.IGlobalListener"
}

**Additional Topics:** Missions and Objectives, Equipment and Consumables, Events and Handlers, Hangar and Garage

### gui.impl.lobby.user_missions.hangar_widget.presenters.quests_presenter.IMissionsService

- Type: class
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "attribute_count": 7, 
  "attribute_names": [
    "finalize", 
    "isVisible", 
    "onMissionsChanged", 
    "startListening", 
    "stopListening"
  ], 
  "bases": [
    "gui.prb_control.entities.listener.IGlobalListener"
  ]
}

**Additional Topics:** Missions and Objectives, Equipment and Consumables, Hangar and Garage

### gui.impl.lobby.user_missions.hangar_widget.presenters.quests_presenter.IMissionsService.finalize

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.user_missions.hangar_widget.presenters.quests_presenter.IMissionsService"
}

**Additional Topics:** Missions and Objectives, Equipment and Consumables, Hangar and Garage

### gui.impl.lobby.user_missions.hangar_widget.presenters.quests_presenter.IMissionsService.isVisible

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.user_missions.hangar_widget.presenters.quests_presenter.IMissionsService"
}

**Additional Topics:** Missions and Objectives, Equipment and Consumables, Hangar and Garage

### gui.impl.lobby.user_missions.hangar_widget.presenters.quests_presenter.IMissionsService.startListening

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.user_missions.hangar_widget.presenters.quests_presenter.IMissionsService"
}

**Additional Topics:** Missions and Objectives, Equipment and Consumables, Hangar and Garage

### gui.impl.lobby.user_missions.hangar_widget.presenters.quests_presenter.IMissionsService.stopListening

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.user_missions.hangar_widget.presenters.quests_presenter.IMissionsService"
}

**Additional Topics:** Missions and Objectives, Equipment and Consumables, Hangar and Garage

### gui.impl.lobby.user_missions.hangar_widget.presenters.quests_presenter.MissionController

- Type: class
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "attribute_count": 16, 
  "attribute_names": [
    "_MissionController__onConfigModelUpdated", 
    "_onPremiumTypeChanged", 
    "_onSyncCompleted", 
    "destroy", 
    "eventsCache", 
    "gameSession", 
    "getSortedQuests", 
    "initData", 
    "refresh", 
    "subscribe", 
    "unsubscribe"
  ], 
  "bases": [
    "__builtin__.object"
  ]
}

**Additional Topics:** Missions and Objectives, Entities and Components, Equipment and Consumables, Hangar and Garage

### gui.impl.lobby.user_missions.hangar_widget.presenters.quests_presenter.MissionController._MissionController__onConfigModelUpdated

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, gpKey)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.user_missions.hangar_widget.presenters.quests_presenter.MissionController"
}

**Additional Topics:** Missions and Objectives, Battle Modes and Scenarios, Entities and Components, Equipment and Consumables

### gui.impl.lobby.user_missions.hangar_widget.presenters.quests_presenter.MissionController._onPremiumTypeChanged

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, *args, **kwargs)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.user_missions.hangar_widget.presenters.quests_presenter.MissionController"
}

**Additional Topics:** Missions and Objectives, Entities and Components, Equipment and Consumables, Hangar and Garage

### gui.impl.lobby.user_missions.hangar_widget.presenters.quests_presenter.MissionController._onSyncCompleted

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, *args, **kwargs)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.user_missions.hangar_widget.presenters.quests_presenter.MissionController"
}

**Additional Topics:** Missions and Objectives, Client-Server Communication, Entities and Components, Equipment and Consumables

### gui.impl.lobby.user_missions.hangar_widget.presenters.quests_presenter.MissionController.destroy

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.user_missions.hangar_widget.presenters.quests_presenter.MissionController"
}

**Additional Topics:** Missions and Objectives, Damage and Destruction, Entities and Components, Equipment and Consumables

### gui.impl.lobby.user_missions.hangar_widget.presenters.quests_presenter.MissionController.getSortedQuests

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.user_missions.hangar_widget.presenters.quests_presenter.MissionController"
}

**Additional Topics:** Missions and Objectives, Entities and Components, Equipment and Consumables, Hangar and Garage

### gui.impl.lobby.user_missions.hangar_widget.presenters.quests_presenter.MissionController.initData

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.user_missions.hangar_widget.presenters.quests_presenter.MissionController"
}

**Additional Topics:** Missions and Objectives, Entities and Components, Equipment and Consumables, Hangar and Garage

### gui.impl.lobby.user_missions.hangar_widget.presenters.quests_presenter.MissionController.refresh

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.user_missions.hangar_widget.presenters.quests_presenter.MissionController"
}

**Additional Topics:** Missions and Objectives, Entities and Components, Equipment and Consumables, Hangar and Garage

### gui.impl.lobby.user_missions.hangar_widget.presenters.quests_presenter.MissionController.subscribe

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.user_missions.hangar_widget.presenters.quests_presenter.MissionController"
}

**Additional Topics:** Missions and Objectives, Entities and Components, Equipment and Consumables, Events and Handlers

### gui.impl.lobby.user_missions.hangar_widget.presenters.quests_presenter.MissionController.unsubscribe

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.user_missions.hangar_widget.presenters.quests_presenter.MissionController"
}

**Additional Topics:** Missions and Objectives, Entities and Components, Equipment and Consumables, Events and Handlers

### gui.impl.lobby.user_missions.hangar_widget.presenters.quests_presenter.MissionItem

- Type: class
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "attribute_count": 17, 
  "attribute_names": [
    "_isCompleted", 
    "_rawData", 
    "countdown", 
    "getAnimationId", 
    "getBonusPacker", 
    "getMissionPacker", 
    "getRewardsSortKey", 
    "isCompleted", 
    "itemId", 
    "itemType", 
    "rawData", 
    "secondaryKey", 
    "weight"
  ], 
  "bases": [
    "__builtin__.object"
  ]
}

**Additional Topics:** Missions and Objectives, Equipment and Consumables, Hangar and Garage

### gui.impl.lobby.user_missions.hangar_widget.presenters.quests_presenter.MissionItem.countdown

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.impl.lobby.user_missions.hangar_widget.presenters.quests_presenter.MissionItem"
}

**Additional Topics:** Missions and Objectives, Equipment and Consumables, Hangar and Garage

### gui.impl.lobby.user_missions.hangar_widget.presenters.quests_presenter.MissionItem.getAnimationId

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.user_missions.hangar_widget.presenters.quests_presenter.MissionItem"
}

**Additional Topics:** Missions and Objectives, Animation, Equipment and Consumables, Hangar and Garage

### gui.impl.lobby.user_missions.hangar_widget.presenters.quests_presenter.MissionItem.getBonusPacker

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.user_missions.hangar_widget.presenters.quests_presenter.MissionItem"
}

**Additional Topics:** Missions and Objectives, Equipment and Consumables, Hangar and Garage

### gui.impl.lobby.user_missions.hangar_widget.presenters.quests_presenter.MissionItem.getMissionPacker

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.user_missions.hangar_widget.presenters.quests_presenter.MissionItem"
}

**Additional Topics:** Missions and Objectives, Equipment and Consumables, Hangar and Garage

### gui.impl.lobby.user_missions.hangar_widget.presenters.quests_presenter.MissionItem.getRewardsSortKey

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.user_missions.hangar_widget.presenters.quests_presenter.MissionItem"
}

**Additional Topics:** Missions and Objectives, Equipment and Consumables, Hangar and Garage, Progression and Economy

### gui.impl.lobby.user_missions.hangar_widget.presenters.quests_presenter.MissionItem.isCompleted

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": true, 
  "owner_class": "gui.impl.lobby.user_missions.hangar_widget.presenters.quests_presenter.MissionItem"
}

**Additional Topics:** Missions and Objectives, Equipment and Consumables, Hangar and Garage

### gui.impl.lobby.user_missions.hangar_widget.presenters.quests_presenter.MissionItem.rawData

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": true, 
  "owner_class": "gui.impl.lobby.user_missions.hangar_widget.presenters.quests_presenter.MissionItem"
}

**Additional Topics:** Missions and Objectives, Equipment and Consumables, Hangar and Garage

### gui.impl.lobby.user_missions.hangar_widget.presenters.quests_presenter.OverlapCtrlMixin

- Type: class
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "attribute_count": 28, 
  "attribute_names": [
    "_MIN_WINDOW_HEIGHT", 
    "_MIN_WINDOW_WIDTH", 
    "_OverlapCtrlMixin__ACTIVE_WINDOW_STATUSES", 
    "_OverlapCtrlMixin__RESTRICTED_LAYERS", 
    "_OverlapCtrlMixin__overlayCtrl", 
    "_finalize", 
    "_getEvents", 
    "_hangarSpace", 
    "_onOverlayStateChanged", 
    "_onSpaceCreate", 
    "_onVisibleRouteChanged", 
    "_onWindowStatusChanged", 
    "_rawUpdate", 
    "_updateAll", 
    "_updateViewModelIfNeeded", 
    "_updateWindowOverlapped", 
    "deferUpdate", 
    "hasDeferModelUpdate", 
    "initOverlapCtrl", 
    "isUpdateQueued", 
    "onWidgetUnmounted", 
    "queueUpdate", 
    "readyForAnimations"
  ], 
  "bases": [
    "__builtin__.object"
  ]
}

**Additional Topics:** Missions and Objectives, Equipment and Consumables, Hangar and Garage

### gui.impl.lobby.user_missions.hangar_widget.presenters.quests_presenter.OverlapCtrlMixin._finalize

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.user_missions.hangar_widget.presenters.quests_presenter.OverlapCtrlMixin"
}

**Additional Topics:** Missions and Objectives, Equipment and Consumables, Hangar and Garage

### gui.impl.lobby.user_missions.hangar_widget.presenters.quests_presenter.OverlapCtrlMixin._getEvents

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.user_missions.hangar_widget.presenters.quests_presenter.OverlapCtrlMixin"
}

**Additional Topics:** Missions and Objectives, Equipment and Consumables, Events and Handlers, Hangar and Garage

### gui.impl.lobby.user_missions.hangar_widget.presenters.quests_presenter.OverlapCtrlMixin._onOverlayStateChanged

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.user_missions.hangar_widget.presenters.quests_presenter.OverlapCtrlMixin"
}

**Additional Topics:** Missions and Objectives, Equipment and Consumables, Hangar and Garage

### gui.impl.lobby.user_missions.hangar_widget.presenters.quests_presenter.OverlapCtrlMixin._onSpaceCreate

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.user_missions.hangar_widget.presenters.quests_presenter.OverlapCtrlMixin"
}

**Additional Topics:** Missions and Objectives, Equipment and Consumables, Hangar and Garage

### gui.impl.lobby.user_missions.hangar_widget.presenters.quests_presenter.OverlapCtrlMixin._onVisibleRouteChanged

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, routeInfo)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.user_missions.hangar_widget.presenters.quests_presenter.OverlapCtrlMixin"
}

**Additional Topics:** Missions and Objectives, Equipment and Consumables, Hangar and Garage

### gui.impl.lobby.user_missions.hangar_widget.presenters.quests_presenter.OverlapCtrlMixin._onWindowStatusChanged

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, _, newStatus)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.user_missions.hangar_widget.presenters.quests_presenter.OverlapCtrlMixin"
}

**Additional Topics:** Missions and Objectives

### gui.impl.lobby.user_missions.hangar_widget.presenters.quests_presenter.OverlapCtrlMixin._rawUpdate

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.user_missions.hangar_widget.presenters.quests_presenter.OverlapCtrlMixin"
}

**Additional Topics:** Missions and Objectives, Equipment and Consumables, Hangar and Garage

### gui.impl.lobby.user_missions.hangar_widget.presenters.quests_presenter.OverlapCtrlMixin._updateAll

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.user_missions.hangar_widget.presenters.quests_presenter.OverlapCtrlMixin"
}

**Additional Topics:** Missions and Objectives, Equipment and Consumables, Hangar and Garage

### gui.impl.lobby.user_missions.hangar_widget.presenters.quests_presenter.OverlapCtrlMixin._updateViewModelIfNeeded

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.user_missions.hangar_widget.presenters.quests_presenter.OverlapCtrlMixin"
}

**Additional Topics:** Missions and Objectives

### gui.impl.lobby.user_missions.hangar_widget.presenters.quests_presenter.OverlapCtrlMixin._updateWindowOverlapped

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.user_missions.hangar_widget.presenters.quests_presenter.OverlapCtrlMixin"
}

**Additional Topics:** Missions and Objectives

### gui.impl.lobby.user_missions.hangar_widget.presenters.quests_presenter.OverlapCtrlMixin.deferUpdate

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, updMethod, *args, **kwargs)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.user_missions.hangar_widget.presenters.quests_presenter.OverlapCtrlMixin"
}

**Additional Topics:** Missions and Objectives, Equipment and Consumables, Hangar and Garage

### gui.impl.lobby.user_missions.hangar_widget.presenters.quests_presenter.OverlapCtrlMixin.hasDeferModelUpdate

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.impl.lobby.user_missions.hangar_widget.presenters.quests_presenter.OverlapCtrlMixin"
}

**Additional Topics:** Missions and Objectives, Battle Modes and Scenarios, Equipment and Consumables, Hangar and Garage

### gui.impl.lobby.user_missions.hangar_widget.presenters.quests_presenter.OverlapCtrlMixin.initOverlapCtrl

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.user_missions.hangar_widget.presenters.quests_presenter.OverlapCtrlMixin"
}

**Additional Topics:** Missions and Objectives, Equipment and Consumables, Hangar and Garage

### gui.impl.lobby.user_missions.hangar_widget.presenters.quests_presenter.OverlapCtrlMixin.isUpdateQueued

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.impl.lobby.user_missions.hangar_widget.presenters.quests_presenter.OverlapCtrlMixin"
}

**Additional Topics:** Missions and Objectives, Equipment and Consumables, Hangar and Garage, Matchmaker and Matchmaking

### gui.impl.lobby.user_missions.hangar_widget.presenters.quests_presenter.OverlapCtrlMixin.onWidgetUnmounted

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.user_missions.hangar_widget.presenters.quests_presenter.OverlapCtrlMixin"
}

**Additional Topics:** Missions and Objectives, Equipment and Consumables, Hangar and Garage

### gui.impl.lobby.user_missions.hangar_widget.presenters.quests_presenter.OverlapCtrlMixin.queueUpdate

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.user_missions.hangar_widget.presenters.quests_presenter.OverlapCtrlMixin"
}

**Additional Topics:** Missions and Objectives, Equipment and Consumables, Hangar and Garage, Matchmaker and Matchmaking

### gui.impl.lobby.user_missions.hangar_widget.presenters.quests_presenter.OverlapCtrlMixin.readyForAnimations

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.impl.lobby.user_missions.hangar_widget.presenters.quests_presenter.OverlapCtrlMixin"
}

**Additional Topics:** Missions and Objectives, Animation, Equipment and Consumables, Hangar and Garage

### gui.impl.lobby.user_missions.hangar_widget.presenters.quests_presenter.QuestsListModel

- Type: class
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "attribute_count": 10, 
  "attribute_names": [
    "_initialize", 
    "getQuests", 
    "getQuestsType", 
    "onMarkAsViewed", 
    "onMissionClick", 
    "setQuests"
  ], 
  "bases": [
    "frameworks.wulf.view.view_model.ViewModel"
  ]
}

**Additional Topics:** Missions and Objectives, Battle Modes and Scenarios, Equipment and Consumables, Hangar and Garage

### gui.impl.lobby.user_missions.hangar_widget.presenters.quests_presenter.QuestsListModel._initialize

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.user_missions.hangar_widget.presenters.quests_presenter.QuestsListModel"
}

**Additional Topics:** Missions and Objectives, Battle Modes and Scenarios, Equipment and Consumables, Hangar and Garage

### gui.impl.lobby.user_missions.hangar_widget.presenters.quests_presenter.QuestsListModel.getQuests

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.user_missions.hangar_widget.presenters.quests_presenter.QuestsListModel"
}

**Additional Topics:** Missions and Objectives, Battle Modes and Scenarios, Equipment and Consumables, Hangar and Garage

### gui.impl.lobby.user_missions.hangar_widget.presenters.quests_presenter.QuestsListModel.getQuestsType

- Type: method
- Evidence Levels: CONFIRMED
- Signature: ()

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.user_missions.hangar_widget.presenters.quests_presenter.QuestsListModel"
}

**Additional Topics:** Missions and Objectives, Battle Modes and Scenarios, Equipment and Consumables, Hangar and Garage

### gui.impl.lobby.user_missions.hangar_widget.presenters.quests_presenter.QuestsListModel.setQuests

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, value)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.user_missions.hangar_widget.presenters.quests_presenter.QuestsListModel"
}

**Additional Topics:** Missions and Objectives, Battle Modes and Scenarios, Equipment and Consumables, Hangar and Garage

### gui.impl.lobby.user_missions.hangar_widget.presenters.quests_presenter.QuestsPresenter

- Type: class
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "attribute_count": 30, 
  "attribute_names": [
    "GROUP", 
    "_QuestsPresenter__onMarkAsViewed", 
    "_QuestsPresenter__onMissionClick", 
    "_abc_cache", 
    "_abc_negative_cache", 
    "_abc_negative_cache_version", 
    "_abc_registry", 
    "_finalize", 
    "_getEvents", 
    "_getModel", 
    "_getQuestFromEvent", 
    "_onChanged", 
    "_onLoading", 
    "_onMissionsChanged", 
    "_packBonuses", 
    "_rawUpdate", 
    "_subscribe", 
    "_unsubscribe", 
    "_updateCurrentMissionCountDown", 
    "_updateViewModel", 
    "createToolTipContent", 
    "eventsCache", 
    "isVisible", 
    "missionsService", 
    "onPrbEntitySwitched", 
    "viewModel"
  ], 
  "bases": [
    "gui.impl.lobby.user_missions.hangar_widget.presenters.base_child_presenter.UserMissionChildPresenter", 
    "gui.impl.lobby.user_missions.hangar_widget.tooltip_positioner.TooltipPositionerMixin", 
    "gui.impl.lobby.user_missions.hangar_widget.overlap_ctrl.OverlapCtrlMixin", 
    "gui.impl.pub.view_component.ViewComponent", 
    "gui.prb_control.entities.listener.IGlobalListener"
  ]
}

**Additional Topics:** Missions and Objectives, Equipment and Consumables, Hangar and Garage

### gui.impl.lobby.user_missions.hangar_widget.presenters.quests_presenter.QuestsPresenter._QuestsPresenter__onMarkAsViewed

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.user_missions.hangar_widget.presenters.quests_presenter.QuestsPresenter"
}

**Additional Topics:** Missions and Objectives

### gui.impl.lobby.user_missions.hangar_widget.presenters.quests_presenter.QuestsPresenter._QuestsPresenter__onMissionClick

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (*args)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.user_missions.hangar_widget.presenters.quests_presenter.QuestsPresenter"
}

**Additional Topics:** Missions and Objectives, Equipment and Consumables, Hangar and Garage

### gui.impl.lobby.user_missions.hangar_widget.presenters.quests_presenter.QuestsPresenter._finalize

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.user_missions.hangar_widget.presenters.quests_presenter.QuestsPresenter"
}

**Additional Topics:** Missions and Objectives, Equipment and Consumables, Hangar and Garage

### gui.impl.lobby.user_missions.hangar_widget.presenters.quests_presenter.QuestsPresenter._getEvents

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.user_missions.hangar_widget.presenters.quests_presenter.QuestsPresenter"
}

**Additional Topics:** Missions and Objectives, Equipment and Consumables, Events and Handlers, Hangar and Garage

### gui.impl.lobby.user_missions.hangar_widget.presenters.quests_presenter.QuestsPresenter._getModel

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, data)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.user_missions.hangar_widget.presenters.quests_presenter.QuestsPresenter"
}

**Additional Topics:** Missions and Objectives, Battle Modes and Scenarios, Equipment and Consumables, Hangar and Garage

### gui.impl.lobby.user_missions.hangar_widget.presenters.quests_presenter.QuestsPresenter._getQuestFromEvent

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, event)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.user_missions.hangar_widget.presenters.quests_presenter.QuestsPresenter"
}

**Additional Topics:** Missions and Objectives, Equipment and Consumables, Events and Handlers, Hangar and Garage

### gui.impl.lobby.user_missions.hangar_widget.presenters.quests_presenter.QuestsPresenter._onChanged

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.user_missions.hangar_widget.presenters.quests_presenter.QuestsPresenter"
}

**Additional Topics:** Missions and Objectives, Equipment and Consumables, Hangar and Garage

### gui.impl.lobby.user_missions.hangar_widget.presenters.quests_presenter.QuestsPresenter._onLoading

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, *args, **kwargs)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.user_missions.hangar_widget.presenters.quests_presenter.QuestsPresenter"
}

**Additional Topics:** Missions and Objectives, Equipment and Consumables, Hangar and Garage

### gui.impl.lobby.user_missions.hangar_widget.presenters.quests_presenter.QuestsPresenter._onMissionsChanged

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.user_missions.hangar_widget.presenters.quests_presenter.QuestsPresenter"
}

**Additional Topics:** Missions and Objectives, Equipment and Consumables, Hangar and Garage

### gui.impl.lobby.user_missions.hangar_widget.presenters.quests_presenter.QuestsPresenter._packBonuses

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, model, data, bonusPacker, sortKey)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.user_missions.hangar_widget.presenters.quests_presenter.QuestsPresenter"
}

**Additional Topics:** Missions and Objectives, Equipment and Consumables, Hangar and Garage

### gui.impl.lobby.user_missions.hangar_widget.presenters.quests_presenter.QuestsPresenter._rawUpdate

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.user_missions.hangar_widget.presenters.quests_presenter.QuestsPresenter"
}

**Additional Topics:** Missions and Objectives, Equipment and Consumables, Hangar and Garage

### gui.impl.lobby.user_missions.hangar_widget.presenters.quests_presenter.QuestsPresenter._subscribe

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.user_missions.hangar_widget.presenters.quests_presenter.QuestsPresenter"
}

**Additional Topics:** Missions and Objectives, Equipment and Consumables, Events and Handlers, Hangar and Garage

### gui.impl.lobby.user_missions.hangar_widget.presenters.quests_presenter.QuestsPresenter._unsubscribe

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.user_missions.hangar_widget.presenters.quests_presenter.QuestsPresenter"
}

**Additional Topics:** Missions and Objectives, Equipment and Consumables, Events and Handlers, Hangar and Garage

### gui.impl.lobby.user_missions.hangar_widget.presenters.quests_presenter.QuestsPresenter._updateCurrentMissionCountDown

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, missionItem)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.user_missions.hangar_widget.presenters.quests_presenter.QuestsPresenter"
}

**Additional Topics:** Missions and Objectives, Equipment and Consumables, Hangar and Garage

### gui.impl.lobby.user_missions.hangar_widget.presenters.quests_presenter.QuestsPresenter._updateViewModel

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.user_missions.hangar_widget.presenters.quests_presenter.QuestsPresenter"
}

**Additional Topics:** Missions and Objectives

### gui.impl.lobby.user_missions.hangar_widget.presenters.quests_presenter.QuestsPresenter.createToolTipContent

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, event, contentID)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.user_missions.hangar_widget.presenters.quests_presenter.QuestsPresenter"
}

**Additional Topics:** Missions and Objectives, Equipment and Consumables, Hangar and Garage

### gui.impl.lobby.user_missions.hangar_widget.presenters.quests_presenter.QuestsPresenter.isVisible

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.user_missions.hangar_widget.presenters.quests_presenter.QuestsPresenter"
}

**Additional Topics:** Missions and Objectives, Equipment and Consumables, Hangar and Garage

### gui.impl.lobby.user_missions.hangar_widget.presenters.quests_presenter.QuestsPresenter.onPrbEntitySwitched

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.user_missions.hangar_widget.presenters.quests_presenter.QuestsPresenter"
}

**Additional Topics:** Missions and Objectives, BigWorld Engine, Entities and Components, Equipment and Consumables

### gui.impl.lobby.user_missions.hangar_widget.presenters.quests_presenter.QuestsPresenter.viewModel

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.impl.lobby.user_missions.hangar_widget.presenters.quests_presenter.QuestsPresenter"
}

**Additional Topics:** Missions and Objectives

### gui.impl.lobby.user_missions.hangar_widget.presenters.quests_presenter.R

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

**Additional Topics:** Missions and Objectives, XML and Game Configuration, Equipment and Consumables, Hangar and Garage

### gui.impl.lobby.user_missions.hangar_widget.presenters.quests_presenter.TooltipPositionerMixin

- Type: class
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "attribute_count": 6, 
  "attribute_names": [
    "_TooltipPositionerMixin__onWindowPositionChanged", 
    "createToolTip"
  ], 
  "bases": [
    "__builtin__.object"
  ]
}

**Additional Topics:** Missions and Objectives, Equipment and Consumables, Hangar and Garage

### gui.impl.lobby.user_missions.hangar_widget.presenters.quests_presenter.TooltipPositionerMixin._TooltipPositionerMixin__onWindowPositionChanged

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, uniqueID, *_)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.user_missions.hangar_widget.presenters.quests_presenter.TooltipPositionerMixin"
}

**Additional Topics:** Missions and Objectives

### gui.impl.lobby.user_missions.hangar_widget.presenters.quests_presenter.TooltipPositionerMixin.createToolTip

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, event)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.user_missions.hangar_widget.presenters.quests_presenter.TooltipPositionerMixin"
}

**Additional Topics:** Missions and Objectives, Equipment and Consumables, Hangar and Garage

### gui.impl.lobby.user_missions.hangar_widget.presenters.quests_presenter.UserMissionChildPresenter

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

**Additional Topics:** Missions and Objectives, Equipment and Consumables, Hangar and Garage

### gui.impl.lobby.user_missions.hangar_widget.presenters.quests_presenter.UserMissionChildPresenter._notifyVisibilityChanged

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.user_missions.hangar_widget.presenters.quests_presenter.UserMissionChildPresenter"
}

**Additional Topics:** Missions and Objectives, Detection and Visibility, Equipment and Consumables, Events and Handlers

### gui.impl.lobby.user_missions.hangar_widget.presenters.quests_presenter.UserMissionChildPresenter.isVisible

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.user_missions.hangar_widget.presenters.quests_presenter.UserMissionChildPresenter"
}

**Additional Topics:** Missions and Objectives, Equipment and Consumables, Hangar and Garage

### gui.impl.lobby.user_missions.hangar_widget.presenters.quests_presenter.UserMissionGroups

- Type: class
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "attribute_count": 8, 
  "attribute_names": [
    "BATTLE_PASS", 
    "EVENTS", 
    "MISSIONS", 
    "PERSONAL_MISSIONS"
  ], 
  "bases": [
    "__builtin__.object"
  ]
}

**Additional Topics:** Missions and Objectives, Equipment and Consumables, Hangar and Garage

### gui.impl.lobby.user_missions.hangar_widget.presenters.quests_presenter.ViewComponent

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

### gui.impl.lobby.user_missions.hangar_widget.presenters.quests_presenter.ViewComponent._ViewComponent__constructChildFromFactory

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, resId, *args, **kwargs)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.user_missions.hangar_widget.presenters.quests_presenter.ViewComponent"
}

### gui.impl.lobby.user_missions.hangar_widget.presenters.quests_presenter.ViewComponent._ViewComponent__onChildEnabledChanged

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, uid)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.user_missions.hangar_widget.presenters.quests_presenter.ViewComponent"
}

### gui.impl.lobby.user_missions.hangar_widget.presenters.quests_presenter.ViewComponent._constructChild

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.user_missions.hangar_widget.presenters.quests_presenter.ViewComponent"
}

### gui.impl.lobby.user_missions.hangar_widget.presenters.quests_presenter.ViewComponent._finalize

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.user_missions.hangar_widget.presenters.quests_presenter.ViewComponent"
}

### gui.impl.lobby.user_missions.hangar_widget.presenters.quests_presenter.ViewComponent._getChild

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, posId)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.user_missions.hangar_widget.presenters.quests_presenter.ViewComponent"
}

### gui.impl.lobby.user_missions.hangar_widget.presenters.quests_presenter.ViewComponent._getChildComponents

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.user_missions.hangar_widget.presenters.quests_presenter.ViewComponent"
}

### gui.impl.lobby.user_missions.hangar_widget.presenters.quests_presenter.ViewComponent._getRoot

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.user_missions.hangar_widget.presenters.quests_presenter.ViewComponent"
}

### gui.impl.lobby.user_missions.hangar_widget.presenters.quests_presenter.ViewComponent._initChildren

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.user_missions.hangar_widget.presenters.quests_presenter.ViewComponent"
}

### gui.impl.lobby.user_missions.hangar_widget.presenters.quests_presenter.ViewComponent._onLoading

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, *args, **kwargs)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.user_missions.hangar_widget.presenters.quests_presenter.ViewComponent"
}

### gui.impl.lobby.user_missions.hangar_widget.presenters.quests_presenter.ViewComponent._prepareChild

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, uid, child)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.user_missions.hangar_widget.presenters.quests_presenter.ViewComponent"
}

### gui.impl.lobby.user_missions.hangar_widget.presenters.quests_presenter.ViewComponent._prepareChildren

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.user_missions.hangar_widget.presenters.quests_presenter.ViewComponent"
}

### gui.impl.lobby.user_missions.hangar_widget.presenters.quests_presenter.ViewComponent._registerChild

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, posId, child)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.user_missions.hangar_widget.presenters.quests_presenter.ViewComponent"
}

### gui.impl.lobby.user_missions.hangar_widget.presenters.quests_presenter.ViewComponent._removeChildren

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.user_missions.hangar_widget.presenters.quests_presenter.ViewComponent"
}

### gui.impl.lobby.user_missions.hangar_widget.presenters.quests_presenter.ViewComponent._setChild

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, posId, child)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.user_missions.hangar_widget.presenters.quests_presenter.ViewComponent"
}

### gui.impl.lobby.user_missions.hangar_widget.presenters.quests_presenter.ViewComponent._unregisterChild

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, uid, destroy)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.user_missions.hangar_widget.presenters.quests_presenter.ViewComponent"
}

### gui.impl.lobby.user_missions.hangar_widget.presenters.quests_presenter.ViewComponent.dependencies

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.impl.lobby.user_missions.hangar_widget.presenters.quests_presenter.ViewComponent"
}

### gui.impl.lobby.user_missions.hangar_widget.presenters.quests_presenter.ViewComponent.dependents

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.impl.lobby.user_missions.hangar_widget.presenters.quests_presenter.ViewComponent"
}

### gui.impl.lobby.user_missions.hangar_widget.presenters.quests_presenter.ViewComponent.getChildByPosId

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, posId)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.user_missions.hangar_widget.presenters.quests_presenter.ViewComponent"
}

### gui.impl.lobby.user_missions.hangar_widget.presenters.quests_presenter.ViewComponent.isEnabled

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.user_missions.hangar_widget.presenters.quests_presenter.ViewComponent"
}

### gui.impl.lobby.user_missions.hangar_widget.presenters.quests_presenter.ViewComponent.prepare

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.user_missions.hangar_widget.presenters.quests_presenter.ViewComponent"
}

### gui.impl.lobby.user_missions.hangar_widget.presenters.quests_presenter.ViewComponent.setEnabled

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, value)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.user_missions.hangar_widget.presenters.quests_presenter.ViewComponent"
}

### gui.impl.lobby.user_missions.hangar_widget.presenters.quests_presenter.WeeklyQuestTooltip

- Type: class
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "attribute_count": 9, 
  "attribute_names": [
    "_abc_cache", 
    "_abc_negative_cache", 
    "_abc_negative_cache_version", 
    "_abc_registry", 
    "_getRewardsSortKey", 
    "_getSettings"
  ], 
  "bases": [
    "gui.impl.lobby.user_missions.tooltips.quest_tooltip.BaseQuestTooltip"
  ]
}

**Additional Topics:** Missions and Objectives, Equipment and Consumables, Hangar and Garage

### gui.impl.lobby.user_missions.hangar_widget.presenters.quests_presenter.WeeklyQuestTooltip._getRewardsSortKey

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.user_missions.hangar_widget.presenters.quests_presenter.WeeklyQuestTooltip"
}

**Additional Topics:** Missions and Objectives, Equipment and Consumables, Hangar and Garage, Progression and Economy

### gui.impl.lobby.user_missions.hangar_widget.presenters.quests_presenter.WeeklyQuestTooltip._getSettings

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.user_missions.hangar_widget.presenters.quests_presenter.WeeklyQuestTooltip"
}

**Additional Topics:** Missions and Objectives, Equipment and Consumables, Hangar and Garage, Resources and Configuration

### gui.impl.lobby.user_missions.hangar_widget.presenters.quests_presenter.WidgetQuestModel

- Type: class
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "attribute_count": 17, 
  "attribute_names": [
    "_initialize", 
    "getBonuses", 
    "getBonusesType", 
    "getCommonConditionId", 
    "getCountdown", 
    "getMissionType", 
    "getSpecialConditionIds", 
    "getSpecialConditionIdsType", 
    "setBonuses", 
    "setCommonConditionId", 
    "setCountdown", 
    "setMissionType", 
    "setSpecialConditionIds"
  ], 
  "bases": [
    "gui.impl.gen.view_models.views.lobby.user_missions.common.base_quest_model.BaseQuestModel"
  ]
}

**Additional Topics:** Missions and Objectives, Battle Modes and Scenarios, Equipment and Consumables, Hangar and Garage

### gui.impl.lobby.user_missions.hangar_widget.presenters.quests_presenter.WidgetQuestModel._initialize

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.user_missions.hangar_widget.presenters.quests_presenter.WidgetQuestModel"
}

**Additional Topics:** Missions and Objectives, Battle Modes and Scenarios, Equipment and Consumables, Hangar and Garage

### gui.impl.lobby.user_missions.hangar_widget.presenters.quests_presenter.WidgetQuestModel.getBonuses

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.user_missions.hangar_widget.presenters.quests_presenter.WidgetQuestModel"
}

**Additional Topics:** Missions and Objectives, Battle Modes and Scenarios, Equipment and Consumables, Hangar and Garage

### gui.impl.lobby.user_missions.hangar_widget.presenters.quests_presenter.WidgetQuestModel.getBonusesType

- Type: method
- Evidence Levels: CONFIRMED
- Signature: ()

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.user_missions.hangar_widget.presenters.quests_presenter.WidgetQuestModel"
}

**Additional Topics:** Missions and Objectives, Battle Modes and Scenarios, Equipment and Consumables, Hangar and Garage

### gui.impl.lobby.user_missions.hangar_widget.presenters.quests_presenter.WidgetQuestModel.getCommonConditionId

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.user_missions.hangar_widget.presenters.quests_presenter.WidgetQuestModel"
}

**Additional Topics:** Missions and Objectives, Battle Modes and Scenarios, Equipment and Consumables, Hangar and Garage

### gui.impl.lobby.user_missions.hangar_widget.presenters.quests_presenter.WidgetQuestModel.getCountdown

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.user_missions.hangar_widget.presenters.quests_presenter.WidgetQuestModel"
}

**Additional Topics:** Missions and Objectives, Battle Modes and Scenarios, Equipment and Consumables, Hangar and Garage

### gui.impl.lobby.user_missions.hangar_widget.presenters.quests_presenter.WidgetQuestModel.getMissionType

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.user_missions.hangar_widget.presenters.quests_presenter.WidgetQuestModel"
}

**Additional Topics:** Missions and Objectives, Battle Modes and Scenarios, Equipment and Consumables, Hangar and Garage

### gui.impl.lobby.user_missions.hangar_widget.presenters.quests_presenter.WidgetQuestModel.getSpecialConditionIds

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.user_missions.hangar_widget.presenters.quests_presenter.WidgetQuestModel"
}

**Additional Topics:** Missions and Objectives, Battle Modes and Scenarios, Equipment and Consumables, Hangar and Garage

### gui.impl.lobby.user_missions.hangar_widget.presenters.quests_presenter.WidgetQuestModel.getSpecialConditionIdsType

- Type: method
- Evidence Levels: CONFIRMED
- Signature: ()

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.user_missions.hangar_widget.presenters.quests_presenter.WidgetQuestModel"
}

**Additional Topics:** Missions and Objectives, Battle Modes and Scenarios, Equipment and Consumables, Hangar and Garage

### gui.impl.lobby.user_missions.hangar_widget.presenters.quests_presenter.WidgetQuestModel.setBonuses

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, value)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.user_missions.hangar_widget.presenters.quests_presenter.WidgetQuestModel"
}

**Additional Topics:** Missions and Objectives, Battle Modes and Scenarios, Equipment and Consumables, Hangar and Garage

### gui.impl.lobby.user_missions.hangar_widget.presenters.quests_presenter.WidgetQuestModel.setCommonConditionId

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, value)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.user_missions.hangar_widget.presenters.quests_presenter.WidgetQuestModel"
}

**Additional Topics:** Missions and Objectives, Battle Modes and Scenarios, Equipment and Consumables, Hangar and Garage

### gui.impl.lobby.user_missions.hangar_widget.presenters.quests_presenter.WidgetQuestModel.setCountdown

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, value)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.user_missions.hangar_widget.presenters.quests_presenter.WidgetQuestModel"
}

**Additional Topics:** Missions and Objectives, Battle Modes and Scenarios, Equipment and Consumables, Hangar and Garage

### gui.impl.lobby.user_missions.hangar_widget.presenters.quests_presenter.WidgetQuestModel.setMissionType

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, value)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.user_missions.hangar_widget.presenters.quests_presenter.WidgetQuestModel"
}

**Additional Topics:** Missions and Objectives, Battle Modes and Scenarios, Equipment and Consumables, Hangar and Garage

### gui.impl.lobby.user_missions.hangar_widget.presenters.quests_presenter.WidgetQuestModel.setSpecialConditionIds

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, value)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.user_missions.hangar_widget.presenters.quests_presenter.WidgetQuestModel"
}

**Additional Topics:** Missions and Objectives, Battle Modes and Scenarios, Equipment and Consumables, Hangar and Garage

### gui.impl.lobby.user_missions.hangar_widget.presenters.quests_presenter.args2params

- Type: function
- Evidence Levels: CONFIRMED
- Signature: (*types)

**Attributes and Metadata (JSON):**

{
  "callable": true
}

**Additional Topics:** Missions and Objectives, Equipment and Consumables, Hangar and Garage

### gui.impl.lobby.user_missions.hangar_widget.presenters.quests_presenter.findFirst

- Type: function
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "callable": true
}

**Additional Topics:** Missions and Objectives, Equipment and Consumables, Hangar and Garage

### gui.impl.lobby.user_missions.hangar_widget.presenters.quests_presenter.getCountdown

- Type: function
- Evidence Levels: CONFIRMED
- Signature: (missionItem)

**Attributes and Metadata (JSON):**

{
  "callable": true
}

**Additional Topics:** Missions and Objectives, Equipment and Consumables, Hangar and Garage

### gui.impl.lobby.user_missions.hangar_widget.presenters.quests_presenter.packQuestBonusModel

- Type: function
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "callable": true
}

**Additional Topics:** Missions and Objectives, Battle Modes and Scenarios, Equipment and Consumables, Hangar and Garage

### gui.impl.lobby.user_missions.hangar_widget.presenters.quests_presenter.showDailyQuests

- Type: function
- Evidence Levels: CONFIRMED
- Signature: (subTab=, questId=)

**Attributes and Metadata (JSON):**

{
  "callable": true
}

**Additional Topics:** Missions and Objectives, Equipment and Consumables, Hangar and Garage

## Relationships

- gui.impl.lobby.user_missions.hangar_widget.presenters.quests_presenter.OverlapCtrlMixin - **INHERITS** -> __builtin__.object (Runtime class __bases__)
- gui.impl.lobby.user_missions.hangar_widget.presenters.quests_presenter.OverlapCtrlMixin - **DECLARES_PROPERTY** -> gui.impl.lobby.user_missions.hangar_widget.presenters.quests_presenter.OverlapCtrlMixin.readyForAnimations (Runtime property descriptor)
- gui.impl.lobby.user_missions.hangar_widget.presenters.quests_presenter.OverlapCtrlMixin - **DECLARES_METHOD** -> gui.impl.lobby.user_missions.hangar_widget.presenters.quests_presenter.OverlapCtrlMixin.onWidgetUnmounted (Runtime class dictionary)
- gui.impl.lobby.user_missions.hangar_widget.presenters.quests_presenter.OverlapCtrlMixin - **DECLARES_METHOD** -> gui.impl.lobby.user_missions.hangar_widget.presenters.quests_presenter.OverlapCtrlMixin._finalize (Runtime class dictionary)
- gui.impl.lobby.user_missions.hangar_widget.presenters.quests_presenter.OverlapCtrlMixin - **DECLARES_METHOD** -> gui.impl.lobby.user_missions.hangar_widget.presenters.quests_presenter.OverlapCtrlMixin._updateAll (Runtime class dictionary)
- gui.impl.lobby.user_missions.hangar_widget.presenters.quests_presenter.OverlapCtrlMixin - **DECLARES_METHOD** -> gui.impl.lobby.user_missions.hangar_widget.presenters.quests_presenter.OverlapCtrlMixin._onVisibleRouteChanged (Runtime class dictionary)
- gui.impl.lobby.user_missions.hangar_widget.presenters.quests_presenter.OverlapCtrlMixin - **DECLARES_METHOD** -> gui.impl.lobby.user_missions.hangar_widget.presenters.quests_presenter.OverlapCtrlMixin._updateWindowOverlapped (Runtime class dictionary)
- gui.impl.lobby.user_missions.hangar_widget.presenters.quests_presenter.OverlapCtrlMixin - **DECLARES_METHOD** -> gui.impl.lobby.user_missions.hangar_widget.presenters.quests_presenter.OverlapCtrlMixin._onSpaceCreate (Runtime class dictionary)
- gui.impl.lobby.user_missions.hangar_widget.presenters.quests_presenter.OverlapCtrlMixin - **DECLARES_METHOD** -> gui.impl.lobby.user_missions.hangar_widget.presenters.quests_presenter.OverlapCtrlMixin._getEvents (Runtime class dictionary)
- gui.impl.lobby.user_missions.hangar_widget.presenters.quests_presenter.OverlapCtrlMixin - **DECLARES_METHOD** -> gui.impl.lobby.user_missions.hangar_widget.presenters.quests_presenter.OverlapCtrlMixin.initOverlapCtrl (Runtime class dictionary)
- gui.impl.lobby.user_missions.hangar_widget.presenters.quests_presenter.OverlapCtrlMixin - **DECLARES_METHOD** -> gui.impl.lobby.user_missions.hangar_widget.presenters.quests_presenter.OverlapCtrlMixin.deferUpdate (Runtime class dictionary)
- gui.impl.lobby.user_missions.hangar_widget.presenters.quests_presenter.OverlapCtrlMixin - **DECLARES_METHOD** -> gui.impl.lobby.user_missions.hangar_widget.presenters.quests_presenter.OverlapCtrlMixin._updateViewModelIfNeeded (Runtime class dictionary)
- gui.impl.lobby.user_missions.hangar_widget.presenters.quests_presenter.OverlapCtrlMixin - **DECLARES_METHOD** -> gui.impl.lobby.user_missions.hangar_widget.presenters.quests_presenter.OverlapCtrlMixin._rawUpdate (Runtime class dictionary)
- gui.impl.lobby.user_missions.hangar_widget.presenters.quests_presenter.OverlapCtrlMixin - **DECLARES_METHOD** -> gui.impl.lobby.user_missions.hangar_widget.presenters.quests_presenter.OverlapCtrlMixin.queueUpdate (Runtime class dictionary)
- gui.impl.lobby.user_missions.hangar_widget.presenters.quests_presenter.OverlapCtrlMixin - **DECLARES_PROPERTY** -> gui.impl.lobby.user_missions.hangar_widget.presenters.quests_presenter.OverlapCtrlMixin.hasDeferModelUpdate (Runtime property descriptor)
- gui.impl.lobby.user_missions.hangar_widget.presenters.quests_presenter.OverlapCtrlMixin - **DECLARES_METHOD** -> gui.impl.lobby.user_missions.hangar_widget.presenters.quests_presenter.OverlapCtrlMixin._onOverlayStateChanged (Runtime class dictionary)
- gui.impl.lobby.user_missions.hangar_widget.presenters.quests_presenter.OverlapCtrlMixin - **DECLARES_METHOD** -> gui.impl.lobby.user_missions.hangar_widget.presenters.quests_presenter.OverlapCtrlMixin._onWindowStatusChanged (Runtime class dictionary)
- gui.impl.lobby.user_missions.hangar_widget.presenters.quests_presenter.OverlapCtrlMixin - **DECLARES_PROPERTY** -> gui.impl.lobby.user_missions.hangar_widget.presenters.quests_presenter.OverlapCtrlMixin.isUpdateQueued (Runtime property descriptor)
- gui.impl.lobby.user_missions.hangar_widget.presenters.quests_presenter.TooltipPositionerMixin - **INHERITS** -> __builtin__.object (Runtime class __bases__)
- gui.impl.lobby.user_missions.hangar_widget.presenters.quests_presenter.TooltipPositionerMixin - **DECLARES_METHOD** -> gui.impl.lobby.user_missions.hangar_widget.presenters.quests_presenter.TooltipPositionerMixin.createToolTip (Runtime class dictionary)
- gui.impl.lobby.user_missions.hangar_widget.presenters.quests_presenter.TooltipPositionerMixin - **DECLARES_METHOD** -> gui.impl.lobby.user_missions.hangar_widget.presenters.quests_presenter.TooltipPositionerMixin._TooltipPositionerMixin__onWindowPositionChanged (Runtime class dictionary)
- gui.impl.lobby.user_missions.hangar_widget.presenters.quests_presenter.QuestsListModel - **INHERITS** -> frameworks.wulf.view.view_model.ViewModel (Runtime class __bases__)
- gui.impl.lobby.user_missions.hangar_widget.presenters.quests_presenter.QuestsListModel - **DECLARES_METHOD** -> gui.impl.lobby.user_missions.hangar_widget.presenters.quests_presenter.QuestsListModel.setQuests (Runtime class dictionary)
- gui.impl.lobby.user_missions.hangar_widget.presenters.quests_presenter.QuestsListModel - **DECLARES_METHOD** -> gui.impl.lobby.user_missions.hangar_widget.presenters.quests_presenter.QuestsListModel.getQuests (Runtime class dictionary)
- gui.impl.lobby.user_missions.hangar_widget.presenters.quests_presenter.QuestsListModel - **DECLARES_METHOD** -> gui.impl.lobby.user_missions.hangar_widget.presenters.quests_presenter.QuestsListModel.getQuestsType (Runtime class dictionary)
- gui.impl.lobby.user_missions.hangar_widget.presenters.quests_presenter.QuestsListModel - **DECLARES_METHOD** -> gui.impl.lobby.user_missions.hangar_widget.presenters.quests_presenter.QuestsListModel._initialize (Runtime class dictionary)
- gui.impl.lobby.user_missions.hangar_widget.presenters.quests_presenter.AllQuestsDoneTooltip - **INHERITS** -> gui.impl.pub.view_impl.ViewImpl (Runtime class __bases__)
- gui.impl.lobby.user_missions.hangar_widget.presenters.quests_presenter.AllQuestsDoneTooltip - **DECLARES_METHOD** -> gui.impl.lobby.user_missions.hangar_widget.presenters.quests_presenter.AllQuestsDoneTooltip._onLoading (Runtime class dictionary)
- gui.impl.lobby.user_missions.hangar_widget.presenters.quests_presenter.AllQuestsDoneTooltip - **DECLARES_PROPERTY** -> gui.impl.lobby.user_missions.hangar_widget.presenters.quests_presenter.AllQuestsDoneTooltip.viewModel (Runtime property descriptor)
- gui.impl.lobby.user_missions.hangar_widget.presenters.quests_presenter.AllQuestsDoneTooltip - **DECLARES_METHOD** -> gui.impl.lobby.user_missions.hangar_widget.presenters.quests_presenter.AllQuestsDoneTooltip._fillViewModel (Runtime class dictionary)
- gui.impl.lobby.user_missions.hangar_widget.presenters.quests_presenter.DailyQuestTooltip - **INHERITS** -> gui.impl.lobby.user_missions.tooltips.quest_tooltip.BaseQuestTooltip (Runtime class __bases__)
- gui.impl.lobby.user_missions.hangar_widget.presenters.quests_presenter.DailyQuestTooltip - **DECLARES_METHOD** -> gui.impl.lobby.user_missions.hangar_widget.presenters.quests_presenter.DailyQuestTooltip._getSettings (Runtime class dictionary)
- gui.impl.lobby.user_missions.hangar_widget.presenters.quests_presenter.DailyQuestTooltip - **DECLARES_METHOD** -> gui.impl.lobby.user_missions.hangar_widget.presenters.quests_presenter.DailyQuestTooltip._getRewardsSortKey (Runtime class dictionary)
- gui.impl.lobby.user_missions.hangar_widget.presenters.quests_presenter.UserMissionChildPresenter - **INHERITS** -> __builtin__.object (Runtime class __bases__)
- gui.impl.lobby.user_missions.hangar_widget.presenters.quests_presenter.UserMissionChildPresenter - **DECLARES_METHOD** -> gui.impl.lobby.user_missions.hangar_widget.presenters.quests_presenter.UserMissionChildPresenter.isVisible (Runtime class dictionary)
- gui.impl.lobby.user_missions.hangar_widget.presenters.quests_presenter.UserMissionChildPresenter - **DECLARES_METHOD** -> gui.impl.lobby.user_missions.hangar_widget.presenters.quests_presenter.UserMissionChildPresenter._notifyVisibilityChanged (Runtime class dictionary)
- gui.impl.lobby.user_missions.hangar_widget.presenters.quests_presenter.IGlobalListener - **INHERITS** -> gui.prb_control.entities.base.legacy.listener.ILegacyListener (Runtime class __bases__)
- gui.impl.lobby.user_missions.hangar_widget.presenters.quests_presenter.IGlobalListener - **INHERITS** -> gui.prb_control.entities.base.unit.listener.IUnitListener (Runtime class __bases__)
- gui.impl.lobby.user_missions.hangar_widget.presenters.quests_presenter.IGlobalListener - **INHERITS** -> gui.prb_control.entities.base.pre_queue.listener.IPreQueueListener (Runtime class __bases__)
- gui.impl.lobby.user_missions.hangar_widget.presenters.quests_presenter.IGlobalListener - **INHERITS** -> gui.prb_control.entities.base.unit.listener.IStrongholdListener (Runtime class __bases__)
- gui.impl.lobby.user_missions.hangar_widget.presenters.quests_presenter.IGlobalListener - **INHERITS** -> gui.prb_control.entities.base.listener.IPrbListener (Runtime class __bases__)
- gui.impl.lobby.user_missions.hangar_widget.presenters.quests_presenter.IGlobalListener - **DECLARES_METHOD** -> gui.impl.lobby.user_missions.hangar_widget.presenters.quests_presenter.IGlobalListener.startGlobalListening (Runtime class dictionary)
- gui.impl.lobby.user_missions.hangar_widget.presenters.quests_presenter.IGlobalListener - **DECLARES_METHOD** -> gui.impl.lobby.user_missions.hangar_widget.presenters.quests_presenter.IGlobalListener.stopGlobalListening (Runtime class dictionary)
- gui.impl.lobby.user_missions.hangar_widget.presenters.quests_presenter.IGlobalListener - **DECLARES_METHOD** -> gui.impl.lobby.user_missions.hangar_widget.presenters.quests_presenter.IGlobalListener.onPrbEntitySwitched (Runtime class dictionary)
- gui.impl.lobby.user_missions.hangar_widget.presenters.quests_presenter.IGlobalListener - **DECLARES_METHOD** -> gui.impl.lobby.user_missions.hangar_widget.presenters.quests_presenter.IGlobalListener.onPrbEntitySwitching (Runtime class dictionary)
- gui.impl.lobby.user_missions.hangar_widget.presenters.quests_presenter.ViewComponent - **INHERITS** -> gui.impl.pub.view_impl.ViewImpl (Runtime class __bases__)
- gui.impl.lobby.user_missions.hangar_widget.presenters.quests_presenter.ViewComponent - **DECLARES_METHOD** -> gui.impl.lobby.user_missions.hangar_widget.presenters.quests_presenter.ViewComponent.setEnabled (Runtime class dictionary)
- gui.impl.lobby.user_missions.hangar_widget.presenters.quests_presenter.ViewComponent - **DECLARES_METHOD** -> gui.impl.lobby.user_missions.hangar_widget.presenters.quests_presenter.ViewComponent._ViewComponent__constructChildFromFactory (Runtime class dictionary)
- gui.impl.lobby.user_missions.hangar_widget.presenters.quests_presenter.ViewComponent - **DECLARES_METHOD** -> gui.impl.lobby.user_missions.hangar_widget.presenters.quests_presenter.ViewComponent._finalize (Runtime class dictionary)
- gui.impl.lobby.user_missions.hangar_widget.presenters.quests_presenter.ViewComponent - **DECLARES_METHOD** -> gui.impl.lobby.user_missions.hangar_widget.presenters.quests_presenter.ViewComponent._initChildren (Runtime class dictionary)
- gui.impl.lobby.user_missions.hangar_widget.presenters.quests_presenter.ViewComponent - **DECLARES_METHOD** -> gui.impl.lobby.user_missions.hangar_widget.presenters.quests_presenter.ViewComponent._prepareChild (Runtime class dictionary)
- gui.impl.lobby.user_missions.hangar_widget.presenters.quests_presenter.ViewComponent - **DECLARES_PROPERTY** -> gui.impl.lobby.user_missions.hangar_widget.presenters.quests_presenter.ViewComponent.dependencies (Runtime property descriptor)
- gui.impl.lobby.user_missions.hangar_widget.presenters.quests_presenter.ViewComponent - **DECLARES_METHOD** -> gui.impl.lobby.user_missions.hangar_widget.presenters.quests_presenter.ViewComponent.getChildByPosId (Runtime class dictionary)
- gui.impl.lobby.user_missions.hangar_widget.presenters.quests_presenter.ViewComponent - **DECLARES_METHOD** -> gui.impl.lobby.user_missions.hangar_widget.presenters.quests_presenter.ViewComponent._setChild (Runtime class dictionary)
- gui.impl.lobby.user_missions.hangar_widget.presenters.quests_presenter.ViewComponent - **DECLARES_METHOD** -> gui.impl.lobby.user_missions.hangar_widget.presenters.quests_presenter.ViewComponent._registerChild (Runtime class dictionary)
- gui.impl.lobby.user_missions.hangar_widget.presenters.quests_presenter.ViewComponent - **DECLARES_METHOD** -> gui.impl.lobby.user_missions.hangar_widget.presenters.quests_presenter.ViewComponent._constructChild (Runtime class dictionary)
- gui.impl.lobby.user_missions.hangar_widget.presenters.quests_presenter.ViewComponent - **DECLARES_METHOD** -> gui.impl.lobby.user_missions.hangar_widget.presenters.quests_presenter.ViewComponent.prepare (Runtime class dictionary)
- gui.impl.lobby.user_missions.hangar_widget.presenters.quests_presenter.ViewComponent - **DECLARES_METHOD** -> gui.impl.lobby.user_missions.hangar_widget.presenters.quests_presenter.ViewComponent._onLoading (Runtime class dictionary)
- gui.impl.lobby.user_missions.hangar_widget.presenters.quests_presenter.ViewComponent - **DECLARES_METHOD** -> gui.impl.lobby.user_missions.hangar_widget.presenters.quests_presenter.ViewComponent._prepareChildren (Runtime class dictionary)
- gui.impl.lobby.user_missions.hangar_widget.presenters.quests_presenter.ViewComponent - **DECLARES_METHOD** -> gui.impl.lobby.user_missions.hangar_widget.presenters.quests_presenter.ViewComponent._removeChildren (Runtime class dictionary)
- gui.impl.lobby.user_missions.hangar_widget.presenters.quests_presenter.ViewComponent - **DECLARES_METHOD** -> gui.impl.lobby.user_missions.hangar_widget.presenters.quests_presenter.ViewComponent._getChildComponents (Runtime class dictionary)
- gui.impl.lobby.user_missions.hangar_widget.presenters.quests_presenter.ViewComponent - **DECLARES_METHOD** -> gui.impl.lobby.user_missions.hangar_widget.presenters.quests_presenter.ViewComponent._unregisterChild (Runtime class dictionary)
- gui.impl.lobby.user_missions.hangar_widget.presenters.quests_presenter.ViewComponent - **DECLARES_METHOD** -> gui.impl.lobby.user_missions.hangar_widget.presenters.quests_presenter.ViewComponent._getRoot (Runtime class dictionary)
- gui.impl.lobby.user_missions.hangar_widget.presenters.quests_presenter.ViewComponent - **DECLARES_PROPERTY** -> gui.impl.lobby.user_missions.hangar_widget.presenters.quests_presenter.ViewComponent.dependents (Runtime property descriptor)
- gui.impl.lobby.user_missions.hangar_widget.presenters.quests_presenter.ViewComponent - **DECLARES_METHOD** -> gui.impl.lobby.user_missions.hangar_widget.presenters.quests_presenter.ViewComponent._getChild (Runtime class dictionary)
- gui.impl.lobby.user_missions.hangar_widget.presenters.quests_presenter.ViewComponent - **DECLARES_METHOD** -> gui.impl.lobby.user_missions.hangar_widget.presenters.quests_presenter.ViewComponent.isEnabled (Runtime class dictionary)
- gui.impl.lobby.user_missions.hangar_widget.presenters.quests_presenter.ViewComponent - **DECLARES_METHOD** -> gui.impl.lobby.user_missions.hangar_widget.presenters.quests_presenter.ViewComponent._ViewComponent__onChildEnabledChanged (Runtime class dictionary)
- gui.impl.lobby.user_missions.hangar_widget.presenters.quests_presenter.MissionController - **INHERITS** -> __builtin__.object (Runtime class __bases__)
- gui.impl.lobby.user_missions.hangar_widget.presenters.quests_presenter.MissionController - **DECLARES_METHOD** -> gui.impl.lobby.user_missions.hangar_widget.presenters.quests_presenter.MissionController._onSyncCompleted (Runtime class dictionary)
- gui.impl.lobby.user_missions.hangar_widget.presenters.quests_presenter.MissionController - **DECLARES_METHOD** -> gui.impl.lobby.user_missions.hangar_widget.presenters.quests_presenter.MissionController._onPremiumTypeChanged (Runtime class dictionary)
- gui.impl.lobby.user_missions.hangar_widget.presenters.quests_presenter.MissionController - **DECLARES_METHOD** -> gui.impl.lobby.user_missions.hangar_widget.presenters.quests_presenter.MissionController.getSortedQuests (Runtime class dictionary)
- gui.impl.lobby.user_missions.hangar_widget.presenters.quests_presenter.MissionController - **DECLARES_METHOD** -> gui.impl.lobby.user_missions.hangar_widget.presenters.quests_presenter.MissionController.refresh (Runtime class dictionary)
- gui.impl.lobby.user_missions.hangar_widget.presenters.quests_presenter.MissionController - **DECLARES_METHOD** -> gui.impl.lobby.user_missions.hangar_widget.presenters.quests_presenter.MissionController.subscribe (Runtime class dictionary)
- gui.impl.lobby.user_missions.hangar_widget.presenters.quests_presenter.MissionController - **DECLARES_METHOD** -> gui.impl.lobby.user_missions.hangar_widget.presenters.quests_presenter.MissionController.unsubscribe (Runtime class dictionary)
- gui.impl.lobby.user_missions.hangar_widget.presenters.quests_presenter.MissionController - **DECLARES_METHOD** -> gui.impl.lobby.user_missions.hangar_widget.presenters.quests_presenter.MissionController.initData (Runtime class dictionary)
- gui.impl.lobby.user_missions.hangar_widget.presenters.quests_presenter.MissionController - **DECLARES_METHOD** -> gui.impl.lobby.user_missions.hangar_widget.presenters.quests_presenter.MissionController.destroy (Runtime class dictionary)
- gui.impl.lobby.user_missions.hangar_widget.presenters.quests_presenter.MissionController - **DECLARES_METHOD** -> gui.impl.lobby.user_missions.hangar_widget.presenters.quests_presenter.MissionController._MissionController__onConfigModelUpdated (Runtime class dictionary)
- gui.impl.lobby.user_missions.hangar_widget.presenters.quests_presenter.WeeklyQuestTooltip - **INHERITS** -> gui.impl.lobby.user_missions.tooltips.quest_tooltip.BaseQuestTooltip (Runtime class __bases__)
- gui.impl.lobby.user_missions.hangar_widget.presenters.quests_presenter.WeeklyQuestTooltip - **DECLARES_METHOD** -> gui.impl.lobby.user_missions.hangar_widget.presenters.quests_presenter.WeeklyQuestTooltip._getSettings (Runtime class dictionary)
- gui.impl.lobby.user_missions.hangar_widget.presenters.quests_presenter.WeeklyQuestTooltip - **DECLARES_METHOD** -> gui.impl.lobby.user_missions.hangar_widget.presenters.quests_presenter.WeeklyQuestTooltip._getRewardsSortKey (Runtime class dictionary)
- gui.impl.lobby.user_missions.hangar_widget.presenters.quests_presenter.QuestsPresenter - **INHERITS** -> gui.impl.lobby.user_missions.hangar_widget.presenters.base_child_presenter.UserMissionChildPresenter (Runtime class __bases__)
- gui.impl.lobby.user_missions.hangar_widget.presenters.quests_presenter.QuestsPresenter - **INHERITS** -> gui.impl.lobby.user_missions.hangar_widget.tooltip_positioner.TooltipPositionerMixin (Runtime class __bases__)
- gui.impl.lobby.user_missions.hangar_widget.presenters.quests_presenter.QuestsPresenter - **INHERITS** -> gui.impl.lobby.user_missions.hangar_widget.overlap_ctrl.OverlapCtrlMixin (Runtime class __bases__)
- gui.impl.lobby.user_missions.hangar_widget.presenters.quests_presenter.QuestsPresenter - **INHERITS** -> gui.impl.pub.view_component.ViewComponent (Runtime class __bases__)
- gui.impl.lobby.user_missions.hangar_widget.presenters.quests_presenter.QuestsPresenter - **INHERITS** -> gui.prb_control.entities.listener.IGlobalListener (Runtime class __bases__)
- gui.impl.lobby.user_missions.hangar_widget.presenters.quests_presenter.QuestsPresenter - **DECLARES_METHOD** -> gui.impl.lobby.user_missions.hangar_widget.presenters.quests_presenter.QuestsPresenter._updateCurrentMissionCountDown (Runtime class dictionary)
- gui.impl.lobby.user_missions.hangar_widget.presenters.quests_presenter.QuestsPresenter - **DECLARES_METHOD** -> gui.impl.lobby.user_missions.hangar_widget.presenters.quests_presenter.QuestsPresenter._getQuestFromEvent (Runtime class dictionary)
- gui.impl.lobby.user_missions.hangar_widget.presenters.quests_presenter.QuestsPresenter - **DECLARES_PROPERTY** -> gui.impl.lobby.user_missions.hangar_widget.presenters.quests_presenter.QuestsPresenter.viewModel (Runtime property descriptor)
- gui.impl.lobby.user_missions.hangar_widget.presenters.quests_presenter.QuestsPresenter - **DECLARES_METHOD** -> gui.impl.lobby.user_missions.hangar_widget.presenters.quests_presenter.QuestsPresenter._rawUpdate (Runtime class dictionary)
- gui.impl.lobby.user_missions.hangar_widget.presenters.quests_presenter.QuestsPresenter - **DECLARES_METHOD** -> gui.impl.lobby.user_missions.hangar_widget.presenters.quests_presenter.QuestsPresenter._packBonuses (Runtime class dictionary)
- gui.impl.lobby.user_missions.hangar_widget.presenters.quests_presenter.QuestsPresenter - **DECLARES_METHOD** -> gui.impl.lobby.user_missions.hangar_widget.presenters.quests_presenter.QuestsPresenter._getEvents (Runtime class dictionary)
- gui.impl.lobby.user_missions.hangar_widget.presenters.quests_presenter.QuestsPresenter - **DECLARES_METHOD** -> gui.impl.lobby.user_missions.hangar_widget.presenters.quests_presenter.QuestsPresenter._finalize (Runtime class dictionary)
- gui.impl.lobby.user_missions.hangar_widget.presenters.quests_presenter.QuestsPresenter - **DECLARES_METHOD** -> gui.impl.lobby.user_missions.hangar_widget.presenters.quests_presenter.QuestsPresenter._QuestsPresenter__onMarkAsViewed (Runtime class dictionary)
- gui.impl.lobby.user_missions.hangar_widget.presenters.quests_presenter.QuestsPresenter - **DECLARES_METHOD** -> gui.impl.lobby.user_missions.hangar_widget.presenters.quests_presenter.QuestsPresenter._unsubscribe (Runtime class dictionary)
- gui.impl.lobby.user_missions.hangar_widget.presenters.quests_presenter.QuestsPresenter - **DECLARES_METHOD** -> gui.impl.lobby.user_missions.hangar_widget.presenters.quests_presenter.QuestsPresenter._onLoading (Runtime class dictionary)
- gui.impl.lobby.user_missions.hangar_widget.presenters.quests_presenter.QuestsPresenter - **DECLARES_METHOD** -> gui.impl.lobby.user_missions.hangar_widget.presenters.quests_presenter.QuestsPresenter.createToolTipContent (Runtime class dictionary)
- gui.impl.lobby.user_missions.hangar_widget.presenters.quests_presenter.QuestsPresenter - **DECLARES_METHOD** -> gui.impl.lobby.user_missions.hangar_widget.presenters.quests_presenter.QuestsPresenter._onMissionsChanged (Runtime class dictionary)
- gui.impl.lobby.user_missions.hangar_widget.presenters.quests_presenter.QuestsPresenter - **DECLARES_METHOD** -> gui.impl.lobby.user_missions.hangar_widget.presenters.quests_presenter.QuestsPresenter._subscribe (Runtime class dictionary)
- gui.impl.lobby.user_missions.hangar_widget.presenters.quests_presenter.QuestsPresenter - **DECLARES_METHOD** -> gui.impl.lobby.user_missions.hangar_widget.presenters.quests_presenter.QuestsPresenter._onChanged (Runtime class dictionary)
- gui.impl.lobby.user_missions.hangar_widget.presenters.quests_presenter.QuestsPresenter - **DECLARES_METHOD** -> gui.impl.lobby.user_missions.hangar_widget.presenters.quests_presenter.QuestsPresenter.isVisible (Runtime class dictionary)
- gui.impl.lobby.user_missions.hangar_widget.presenters.quests_presenter.QuestsPresenter - **DECLARES_METHOD** -> gui.impl.lobby.user_missions.hangar_widget.presenters.quests_presenter.QuestsPresenter.onPrbEntitySwitched (Runtime class dictionary)
- gui.impl.lobby.user_missions.hangar_widget.presenters.quests_presenter.QuestsPresenter - **DECLARES_METHOD** -> gui.impl.lobby.user_missions.hangar_widget.presenters.quests_presenter.QuestsPresenter._getModel (Runtime class dictionary)
- gui.impl.lobby.user_missions.hangar_widget.presenters.quests_presenter.QuestsPresenter - **DECLARES_METHOD** -> gui.impl.lobby.user_missions.hangar_widget.presenters.quests_presenter.QuestsPresenter._updateViewModel (Runtime class dictionary)
- gui.impl.lobby.user_missions.hangar_widget.presenters.quests_presenter.QuestsPresenter - **DECLARES_METHOD** -> gui.impl.lobby.user_missions.hangar_widget.presenters.quests_presenter.QuestsPresenter._QuestsPresenter__onMissionClick (Runtime class dictionary)
- gui.impl.lobby.user_missions.hangar_widget.presenters.quests_presenter.MissionItem - **INHERITS** -> __builtin__.object (Runtime class __bases__)
- gui.impl.lobby.user_missions.hangar_widget.presenters.quests_presenter.MissionItem - **DECLARES_PROPERTY** -> gui.impl.lobby.user_missions.hangar_widget.presenters.quests_presenter.MissionItem.isCompleted (Runtime property descriptor)
- gui.impl.lobby.user_missions.hangar_widget.presenters.quests_presenter.MissionItem - **DECLARES_METHOD** -> gui.impl.lobby.user_missions.hangar_widget.presenters.quests_presenter.MissionItem.getMissionPacker (Runtime class dictionary)
- gui.impl.lobby.user_missions.hangar_widget.presenters.quests_presenter.MissionItem - **DECLARES_METHOD** -> gui.impl.lobby.user_missions.hangar_widget.presenters.quests_presenter.MissionItem.getAnimationId (Runtime class dictionary)
- gui.impl.lobby.user_missions.hangar_widget.presenters.quests_presenter.MissionItem - **DECLARES_PROPERTY** -> gui.impl.lobby.user_missions.hangar_widget.presenters.quests_presenter.MissionItem.countdown (Runtime property descriptor)
- gui.impl.lobby.user_missions.hangar_widget.presenters.quests_presenter.MissionItem - **DECLARES_PROPERTY** -> gui.impl.lobby.user_missions.hangar_widget.presenters.quests_presenter.MissionItem.rawData (Runtime property descriptor)
- gui.impl.lobby.user_missions.hangar_widget.presenters.quests_presenter.MissionItem - **DECLARES_METHOD** -> gui.impl.lobby.user_missions.hangar_widget.presenters.quests_presenter.MissionItem.getRewardsSortKey (Runtime class dictionary)
- gui.impl.lobby.user_missions.hangar_widget.presenters.quests_presenter.MissionItem - **DECLARES_METHOD** -> gui.impl.lobby.user_missions.hangar_widget.presenters.quests_presenter.MissionItem.getBonusPacker (Runtime class dictionary)
- gui.impl.lobby.user_missions.hangar_widget.presenters.quests_presenter - **IMPORTS** -> helpers.dependency (Runtime module namespace reference)
- gui.impl.lobby.user_missions.hangar_widget.presenters.quests_presenter.IEventsCache - **INHERITS** -> __builtin__.object (Runtime class __bases__)
- gui.impl.lobby.user_missions.hangar_widget.presenters.quests_presenter.IEventsCache - **DECLARES_PROPERTY** -> gui.impl.lobby.user_missions.hangar_widget.presenters.quests_presenter.IEventsCache.dailyQuests (Runtime property descriptor)
- gui.impl.lobby.user_missions.hangar_widget.presenters.quests_presenter.IEventsCache - **DECLARES_METHOD** -> gui.impl.lobby.user_missions.hangar_widget.presenters.quests_presenter.IEventsCache.getSquadXPFactor (Runtime class dictionary)
- gui.impl.lobby.user_missions.hangar_widget.presenters.quests_presenter.IEventsCache - **DECLARES_METHOD** -> gui.impl.lobby.user_missions.hangar_widget.presenters.quests_presenter.IEventsCache.getGroups (Runtime class dictionary)
- gui.impl.lobby.user_missions.hangar_widget.presenters.quests_presenter.IEventsCache - **DECLARES_PROPERTY** -> gui.impl.lobby.user_missions.hangar_widget.presenters.quests_presenter.IEventsCache.prefetcher (Runtime property descriptor)
- gui.impl.lobby.user_missions.hangar_widget.presenters.quests_presenter.IEventsCache - **DECLARES_METHOD** -> gui.impl.lobby.user_missions.hangar_widget.presenters.quests_presenter.IEventsCache.fini (Runtime class dictionary)
- gui.impl.lobby.user_missions.hangar_widget.presenters.quests_presenter.IEventsCache - **DECLARES_METHOD** -> gui.impl.lobby.user_missions.hangar_widget.presenters.quests_presenter.IEventsCache.getAnnouncedActions (Runtime class dictionary)
- gui.impl.lobby.user_missions.hangar_widget.presenters.quests_presenter.IEventsCache - **DECLARES_METHOD** -> gui.impl.lobby.user_missions.hangar_widget.presenters.quests_presenter.IEventsCache.getActiveQuests (Runtime class dictionary)
- gui.impl.lobby.user_missions.hangar_widget.presenters.quests_presenter.IEventsCache - **DECLARES_METHOD** -> gui.impl.lobby.user_missions.hangar_widget.presenters.quests_presenter.IEventsCache.getAllQuests (Runtime class dictionary)
- gui.impl.lobby.user_missions.hangar_widget.presenters.quests_presenter.IEventsCache - **DECLARES_PROPERTY** -> gui.impl.lobby.user_missions.hangar_widget.presenters.quests_presenter.IEventsCache.questsProgress (Runtime property descriptor)
- gui.impl.lobby.user_missions.hangar_widget.presenters.quests_presenter.IEventsCache - **DECLARES_METHOD** -> gui.impl.lobby.user_missions.hangar_widget.presenters.quests_presenter.IEventsCache.getCompensation (Runtime class dictionary)
- gui.impl.lobby.user_missions.hangar_widget.presenters.quests_presenter.IEventsCache - **DECLARES_METHOD** -> gui.impl.lobby.user_missions.hangar_widget.presenters.quests_presenter.IEventsCache.getQuestsByIDs (Runtime class dictionary)
- gui.impl.lobby.user_missions.hangar_widget.presenters.quests_presenter.IEventsCache - **DECLARES_METHOD** -> gui.impl.lobby.user_missions.hangar_widget.presenters.quests_presenter.IEventsCache.getLobbyHeaderTabCounter (Runtime class dictionary)
- gui.impl.lobby.user_missions.hangar_widget.presenters.quests_presenter.IEventsCache - **DECLARES_METHOD** -> gui.impl.lobby.user_missions.hangar_widget.presenters.quests_presenter.IEventsCache.isBalancedSquadEnabled (Runtime class dictionary)
- gui.impl.lobby.user_missions.hangar_widget.presenters.quests_presenter.IEventsCache - **DECLARES_METHOD** -> gui.impl.lobby.user_missions.hangar_widget.presenters.quests_presenter.IEventsCache.getBattleQuests (Runtime class dictionary)
- gui.impl.lobby.user_missions.hangar_widget.presenters.quests_presenter.IEventsCache - **DECLARES_METHOD** -> gui.impl.lobby.user_missions.hangar_widget.presenters.quests_presenter.IEventsCache.getQuestsByTokenRequirement (Runtime class dictionary)
- gui.impl.lobby.user_missions.hangar_widget.presenters.quests_presenter.IEventsCache - **DECLARES_PROPERTY** -> gui.impl.lobby.user_missions.hangar_widget.presenters.quests_presenter.IEventsCache.isStarted (Runtime property descriptor)
- gui.impl.lobby.user_missions.hangar_widget.presenters.quests_presenter.IEventsCache - **DECLARES_METHOD** -> gui.impl.lobby.user_missions.hangar_widget.presenters.quests_presenter.IEventsCache.getCurrentEvents (Runtime class dictionary)
- gui.impl.lobby.user_missions.hangar_widget.presenters.quests_presenter.IEventsCache - **DECLARES_METHOD** -> gui.impl.lobby.user_missions.hangar_widget.presenters.quests_presenter.IEventsCache.start (Runtime class dictionary)
- gui.impl.lobby.user_missions.hangar_widget.presenters.quests_presenter.IEventsCache - **DECLARES_METHOD** -> gui.impl.lobby.user_missions.hangar_widget.presenters.quests_presenter.IEventsCache.isSquadXpFactorsEnabled (Runtime class dictionary)
- gui.impl.lobby.user_missions.hangar_widget.presenters.quests_presenter.IEventsCache - **DECLARES_METHOD** -> gui.impl.lobby.user_missions.hangar_widget.presenters.quests_presenter.IEventsCache.getQuests (Runtime class dictionary)
- gui.impl.lobby.user_missions.hangar_widget.presenters.quests_presenter.IEventsCache - **DECLARES_METHOD** -> gui.impl.lobby.user_missions.hangar_widget.presenters.quests_presenter.IEventsCache.getPremiumQuests (Runtime class dictionary)
- gui.impl.lobby.user_missions.hangar_widget.presenters.quests_presenter.IEventsCache - **DECLARES_METHOD** -> gui.impl.lobby.user_missions.hangar_widget.presenters.quests_presenter.IEventsCache.getMotiveQuests (Runtime class dictionary)
- gui.impl.lobby.user_missions.hangar_widget.presenters.quests_presenter.IEventsCache - **DECLARES_METHOD** -> gui.impl.lobby.user_missions.hangar_widget.presenters.quests_presenter.IEventsCache.getDailyQuests (Runtime class dictionary)
- gui.impl.lobby.user_missions.hangar_widget.presenters.quests_presenter.IEventsCache - **DECLARES_PROPERTY** -> gui.impl.lobby.user_missions.hangar_widget.presenters.quests_presenter.IEventsCache.waitForSync (Runtime property descriptor)
- gui.impl.lobby.user_missions.hangar_widget.presenters.quests_presenter.IEventsCache - **DECLARES_METHOD** -> gui.impl.lobby.user_missions.hangar_widget.presenters.quests_presenter.IEventsCache.stop (Runtime class dictionary)
- gui.impl.lobby.user_missions.hangar_widget.presenters.quests_presenter.IEventsCache - **DECLARES_METHOD** -> gui.impl.lobby.user_missions.hangar_widget.presenters.quests_presenter.IEventsCache.getLockedPersonalMissions (Runtime class dictionary)
- gui.impl.lobby.user_missions.hangar_widget.presenters.quests_presenter.IEventsCache - **DECLARES_METHOD** -> gui.impl.lobby.user_missions.hangar_widget.presenters.quests_presenter.IEventsCache.getUngroupedBasicQuestByID (Runtime class dictionary)
- gui.impl.lobby.user_missions.hangar_widget.presenters.quests_presenter.IEventsCache - **DECLARES_METHOD** -> gui.impl.lobby.user_missions.hangar_widget.presenters.quests_presenter.IEventsCache.getActionEntities (Runtime class dictionary)
- gui.impl.lobby.user_missions.hangar_widget.presenters.quests_presenter.IEventsCache - **DECLARES_METHOD** -> gui.impl.lobby.user_missions.hangar_widget.presenters.quests_presenter.IEventsCache.getRankedQuests (Runtime class dictionary)
- gui.impl.lobby.user_missions.hangar_widget.presenters.quests_presenter.IEventsCache - **DECLARES_METHOD** -> gui.impl.lobby.user_missions.hangar_widget.presenters.quests_presenter.IEventsCache.init (Runtime class dictionary)
- gui.impl.lobby.user_missions.hangar_widget.presenters.quests_presenter.IEventsCache - **DECLARES_METHOD** -> gui.impl.lobby.user_missions.hangar_widget.presenters.quests_presenter.IEventsCache.getAllEvents (Runtime class dictionary)
- gui.impl.lobby.user_missions.hangar_widget.presenters.quests_presenter.IEventsCache - **DECLARES_METHOD** -> gui.impl.lobby.user_missions.hangar_widget.presenters.quests_presenter.IEventsCache.getWeeklyQuests (Runtime class dictionary)
- gui.impl.lobby.user_missions.hangar_widget.presenters.quests_presenter.IEventsCache - **DECLARES_METHOD** -> gui.impl.lobby.user_missions.hangar_widget.presenters.quests_presenter.IEventsCache.clear (Runtime class dictionary)
- gui.impl.lobby.user_missions.hangar_widget.presenters.quests_presenter.IEventsCache - **DECLARES_METHOD** -> gui.impl.lobby.user_missions.hangar_widget.presenters.quests_presenter.IEventsCache.getHiddenQuests (Runtime class dictionary)
- gui.impl.lobby.user_missions.hangar_widget.presenters.quests_presenter.IEventsCache - **DECLARES_METHOD** -> gui.impl.lobby.user_missions.hangar_widget.presenters.quests_presenter.IEventsCache.getQuestByID (Runtime class dictionary)
- gui.impl.lobby.user_missions.hangar_widget.presenters.quests_presenter.IEventsCache - **DECLARES_METHOD** -> gui.impl.lobby.user_missions.hangar_widget.presenters.quests_presenter.IEventsCache.getAffectedAction (Runtime class dictionary)
- gui.impl.lobby.user_missions.hangar_widget.presenters.quests_presenter.IEventsCache - **DECLARES_METHOD** -> gui.impl.lobby.user_missions.hangar_widget.presenters.quests_presenter.IEventsCache.getSquadBonusLevelDistance (Runtime class dictionary)
- gui.impl.lobby.user_missions.hangar_widget.presenters.quests_presenter.IEventsCache - **DECLARES_METHOD** -> gui.impl.lobby.user_missions.hangar_widget.presenters.quests_presenter.IEventsCache.getProgressiveReward (Runtime class dictionary)
- gui.impl.lobby.user_missions.hangar_widget.presenters.quests_presenter.IEventsCache - **DECLARES_METHOD** -> gui.impl.lobby.user_missions.hangar_widget.presenters.quests_presenter.IEventsCache.getRentAction (Runtime class dictionary)
- gui.impl.lobby.user_missions.hangar_widget.presenters.quests_presenter.IEventsCache - **DECLARES_METHOD** -> gui.impl.lobby.user_missions.hangar_widget.presenters.quests_presenter.IEventsCache.getEvents (Runtime class dictionary)
- gui.impl.lobby.user_missions.hangar_widget.presenters.quests_presenter.IEventsCache - **DECLARES_METHOD** -> gui.impl.lobby.user_missions.hangar_widget.presenters.quests_presenter.IEventsCache.getEconomicsAction (Runtime class dictionary)
- gui.impl.lobby.user_missions.hangar_widget.presenters.quests_presenter.IEventsCache - **DECLARES_METHOD** -> gui.impl.lobby.user_missions.hangar_widget.presenters.quests_presenter.IEventsCache.getLockedQuestTypes (Runtime class dictionary)
- gui.impl.lobby.user_missions.hangar_widget.presenters.quests_presenter.IEventsCache - **DECLARES_METHOD** -> gui.impl.lobby.user_missions.hangar_widget.presenters.quests_presenter.IEventsCache.hasQuestDelayedRewards (Runtime class dictionary)
- gui.impl.lobby.user_missions.hangar_widget.presenters.quests_presenter.IEventsCache - **DECLARES_METHOD** -> gui.impl.lobby.user_missions.hangar_widget.presenters.quests_presenter.IEventsCache.getActions (Runtime class dictionary)
- gui.impl.lobby.user_missions.hangar_widget.presenters.quests_presenter.IEventsCache - **DECLARES_METHOD** -> gui.impl.lobby.user_missions.hangar_widget.presenters.quests_presenter.IEventsCache.getSquadZeroBonuses (Runtime class dictionary)
- gui.impl.lobby.user_missions.hangar_widget.presenters.quests_presenter.IEventsCache - **DECLARES_METHOD** -> gui.impl.lobby.user_missions.hangar_widget.presenters.quests_presenter.IEventsCache.getBalancedSquadBounds (Runtime class dictionary)
- gui.impl.lobby.user_missions.hangar_widget.presenters.quests_presenter.IEventsCache - **DECLARES_METHOD** -> gui.impl.lobby.user_missions.hangar_widget.presenters.quests_presenter.IEventsCache.update (Runtime class dictionary)
- gui.impl.lobby.user_missions.hangar_widget.presenters.quests_presenter.IEventsCache - **DECLARES_METHOD** -> gui.impl.lobby.user_missions.hangar_widget.presenters.quests_presenter.IEventsCache.getAdvisableQuests (Runtime class dictionary)
- gui.impl.lobby.user_missions.hangar_widget.presenters.quests_presenter.IEventsCache - **DECLARES_METHOD** -> gui.impl.lobby.user_missions.hangar_widget.presenters.quests_presenter.IEventsCache.getPersonalMissions (Runtime class dictionary)
- gui.impl.lobby.user_missions.hangar_widget.presenters.quests_presenter.IEventsCache - **DECLARES_METHOD** -> gui.impl.lobby.user_missions.hangar_widget.presenters.quests_presenter.IEventsCache.getQuestsByTokenBonus (Runtime class dictionary)
- gui.impl.lobby.user_missions.hangar_widget.presenters.quests_presenter.IEventsCache - **DECLARES_METHOD** -> gui.impl.lobby.user_missions.hangar_widget.presenters.quests_presenter.IEventsCache.getItemAction (Runtime class dictionary)
- gui.impl.lobby.user_missions.hangar_widget.presenters.quests_presenter.IEventsCache - **DECLARES_METHOD** -> gui.impl.lobby.user_missions.hangar_widget.presenters.quests_presenter.IEventsCache.getBoosterAction (Runtime class dictionary)
- gui.impl.lobby.user_missions.hangar_widget.presenters.quests_presenter.IEventsCache - **DECLARES_METHOD** -> gui.impl.lobby.user_missions.hangar_widget.presenters.quests_presenter.IEventsCache.getDailyEpicQuest (Runtime class dictionary)
- gui.impl.lobby.user_missions.hangar_widget.presenters.quests_presenter.IEventsCache - **DECLARES_METHOD** -> gui.impl.lobby.user_missions.hangar_widget.presenters.quests_presenter.IEventsCache.getSquadPenaltyLevelDistance (Runtime class dictionary)
- gui.impl.lobby.user_missions.hangar_widget.presenters.quests_presenter.IEventsCache - **DECLARES_METHOD** -> gui.impl.lobby.user_missions.hangar_widget.presenters.quests_presenter.IEventsCache.getQuestsDossierBonuses (Runtime class dictionary)
- gui.impl.lobby.user_missions.hangar_widget.presenters.quests_presenter.IEventsCache - **DECLARES_METHOD** -> gui.impl.lobby.user_missions.hangar_widget.presenters.quests_presenter.IEventsCache.getFutureEvents (Runtime class dictionary)
- gui.impl.lobby.user_missions.hangar_widget.presenters.quests_presenter.WidgetQuestModel - **INHERITS** -> gui.impl.gen.view_models.views.lobby.user_missions.common.base_quest_model.BaseQuestModel (Runtime class __bases__)
- gui.impl.lobby.user_missions.hangar_widget.presenters.quests_presenter.WidgetQuestModel - **DECLARES_METHOD** -> gui.impl.lobby.user_missions.hangar_widget.presenters.quests_presenter.WidgetQuestModel.setMissionType (Runtime class dictionary)
- gui.impl.lobby.user_missions.hangar_widget.presenters.quests_presenter.WidgetQuestModel - **DECLARES_METHOD** -> gui.impl.lobby.user_missions.hangar_widget.presenters.quests_presenter.WidgetQuestModel.getSpecialConditionIdsType (Runtime class dictionary)
- gui.impl.lobby.user_missions.hangar_widget.presenters.quests_presenter.WidgetQuestModel - **DECLARES_METHOD** -> gui.impl.lobby.user_missions.hangar_widget.presenters.quests_presenter.WidgetQuestModel.getCommonConditionId (Runtime class dictionary)
- gui.impl.lobby.user_missions.hangar_widget.presenters.quests_presenter.WidgetQuestModel - **DECLARES_METHOD** -> gui.impl.lobby.user_missions.hangar_widget.presenters.quests_presenter.WidgetQuestModel.setSpecialConditionIds (Runtime class dictionary)
- gui.impl.lobby.user_missions.hangar_widget.presenters.quests_presenter.WidgetQuestModel - **DECLARES_METHOD** -> gui.impl.lobby.user_missions.hangar_widget.presenters.quests_presenter.WidgetQuestModel.setCountdown (Runtime class dictionary)
- gui.impl.lobby.user_missions.hangar_widget.presenters.quests_presenter.WidgetQuestModel - **DECLARES_METHOD** -> gui.impl.lobby.user_missions.hangar_widget.presenters.quests_presenter.WidgetQuestModel.getBonusesType (Runtime class dictionary)
- gui.impl.lobby.user_missions.hangar_widget.presenters.quests_presenter.WidgetQuestModel - **DECLARES_METHOD** -> gui.impl.lobby.user_missions.hangar_widget.presenters.quests_presenter.WidgetQuestModel.getBonuses (Runtime class dictionary)
- gui.impl.lobby.user_missions.hangar_widget.presenters.quests_presenter.WidgetQuestModel - **DECLARES_METHOD** -> gui.impl.lobby.user_missions.hangar_widget.presenters.quests_presenter.WidgetQuestModel.setBonuses (Runtime class dictionary)
- gui.impl.lobby.user_missions.hangar_widget.presenters.quests_presenter.WidgetQuestModel - **DECLARES_METHOD** -> gui.impl.lobby.user_missions.hangar_widget.presenters.quests_presenter.WidgetQuestModel.getMissionType (Runtime class dictionary)
- gui.impl.lobby.user_missions.hangar_widget.presenters.quests_presenter.WidgetQuestModel - **DECLARES_METHOD** -> gui.impl.lobby.user_missions.hangar_widget.presenters.quests_presenter.WidgetQuestModel.setCommonConditionId (Runtime class dictionary)
- gui.impl.lobby.user_missions.hangar_widget.presenters.quests_presenter.WidgetQuestModel - **DECLARES_METHOD** -> gui.impl.lobby.user_missions.hangar_widget.presenters.quests_presenter.WidgetQuestModel._initialize (Runtime class dictionary)
- gui.impl.lobby.user_missions.hangar_widget.presenters.quests_presenter.WidgetQuestModel - **DECLARES_METHOD** -> gui.impl.lobby.user_missions.hangar_widget.presenters.quests_presenter.WidgetQuestModel.getSpecialConditionIds (Runtime class dictionary)
- gui.impl.lobby.user_missions.hangar_widget.presenters.quests_presenter.WidgetQuestModel - **DECLARES_METHOD** -> gui.impl.lobby.user_missions.hangar_widget.presenters.quests_presenter.WidgetQuestModel.getCountdown (Runtime class dictionary)
- gui.impl.lobby.user_missions.hangar_widget.presenters.quests_presenter.ExtendedTextTooltip - **INHERITS** -> gui.impl.pub.view_impl.ViewImpl (Runtime class __bases__)
- gui.impl.lobby.user_missions.hangar_widget.presenters.quests_presenter.ExtendedTextTooltip - **DECLARES_PROPERTY** -> gui.impl.lobby.user_missions.hangar_widget.presenters.quests_presenter.ExtendedTextTooltip.viewModel (Runtime property descriptor)
- gui.impl.lobby.user_missions.hangar_widget.presenters.quests_presenter.ExtendedTextTooltip - **DECLARES_METHOD** -> gui.impl.lobby.user_missions.hangar_widget.presenters.quests_presenter.ExtendedTextTooltip._onLoading (Runtime class dictionary)
- gui.impl.lobby.user_missions.hangar_widget.presenters.quests_presenter.UserMissionGroups - **INHERITS** -> __builtin__.object (Runtime class __bases__)
- gui.impl.lobby.user_missions.hangar_widget.presenters.quests_presenter.IMissionsService - **INHERITS** -> gui.prb_control.entities.listener.IGlobalListener (Runtime class __bases__)
- gui.impl.lobby.user_missions.hangar_widget.presenters.quests_presenter.IMissionsService - **DECLARES_METHOD** -> gui.impl.lobby.user_missions.hangar_widget.presenters.quests_presenter.IMissionsService.startListening (Runtime class dictionary)
- gui.impl.lobby.user_missions.hangar_widget.presenters.quests_presenter.IMissionsService - **DECLARES_METHOD** -> gui.impl.lobby.user_missions.hangar_widget.presenters.quests_presenter.IMissionsService.finalize (Runtime class dictionary)
- gui.impl.lobby.user_missions.hangar_widget.presenters.quests_presenter.IMissionsService - **DECLARES_METHOD** -> gui.impl.lobby.user_missions.hangar_widget.presenters.quests_presenter.IMissionsService.isVisible (Runtime class dictionary)
- gui.impl.lobby.user_missions.hangar_widget.presenters.quests_presenter.IMissionsService - **DECLARES_METHOD** -> gui.impl.lobby.user_missions.hangar_widget.presenters.quests_presenter.IMissionsService.stopListening (Runtime class dictionary)
- gui.impl.lobby.user_missions.hangar_widget.presenters.quests_presenter.Array - **INHERITS** -> typing.Iterable (Runtime class __bases__)
- gui.impl.lobby.user_missions.hangar_widget.presenters.quests_presenter.Array - **DECLARES_METHOD** -> gui.impl.lobby.user_missions.hangar_widget.presenters.quests_presenter.Array.invalidate (Runtime class dictionary)
- gui.impl.lobby.user_missions.hangar_widget.presenters.quests_presenter.Array - **DECLARES_METHOD** -> gui.impl.lobby.user_missions.hangar_widget.presenters.quests_presenter.Array.addMap (Runtime class dictionary)
- gui.impl.lobby.user_missions.hangar_widget.presenters.quests_presenter.Array - **DECLARES_METHOD** -> gui.impl.lobby.user_missions.hangar_widget.presenters.quests_presenter.Array.addReal (Runtime class dictionary)
- gui.impl.lobby.user_missions.hangar_widget.presenters.quests_presenter.Array - **DECLARES_METHOD** -> gui.impl.lobby.user_missions.hangar_widget.presenters.quests_presenter.Array.addResource (Runtime class dictionary)
- gui.impl.lobby.user_missions.hangar_widget.presenters.quests_presenter.Array - **DECLARES_METHOD** -> gui.impl.lobby.user_missions.hangar_widget.presenters.quests_presenter.Array.setBool (Runtime class dictionary)
- gui.impl.lobby.user_missions.hangar_widget.presenters.quests_presenter.Array - **DECLARES_METHOD** -> gui.impl.lobby.user_missions.hangar_widget.presenters.quests_presenter.Array.addBool (Runtime class dictionary)
- gui.impl.lobby.user_missions.hangar_widget.presenters.quests_presenter.Array - **DECLARES_METHOD** -> gui.impl.lobby.user_missions.hangar_widget.presenters.quests_presenter.Array.addViewModel (Runtime class dictionary)
- gui.impl.lobby.user_missions.hangar_widget.presenters.quests_presenter.Array - **DECLARES_METHOD** -> gui.impl.lobby.user_missions.hangar_widget.presenters.quests_presenter.Array.addArray (Runtime class dictionary)
- gui.impl.lobby.user_missions.hangar_widget.presenters.quests_presenter.Array - **DECLARES_METHOD** -> gui.impl.lobby.user_missions.hangar_widget.presenters.quests_presenter.Array.setReal (Runtime class dictionary)
- gui.impl.lobby.user_missions.hangar_widget.presenters.quests_presenter.Array - **DECLARES_METHOD** -> gui.impl.lobby.user_missions.hangar_widget.presenters.quests_presenter.Array.setMap (Runtime class dictionary)
- gui.impl.lobby.user_missions.hangar_widget.presenters.quests_presenter.Array - **DECLARES_METHOD** -> gui.impl.lobby.user_missions.hangar_widget.presenters.quests_presenter.Array.setString (Runtime class dictionary)
- gui.impl.lobby.user_missions.hangar_widget.presenters.quests_presenter.Array - **DECLARES_METHOD** -> gui.impl.lobby.user_missions.hangar_widget.presenters.quests_presenter.Array.setViewModel (Runtime class dictionary)
- gui.impl.lobby.user_missions.hangar_widget.presenters.quests_presenter.Array - **DECLARES_METHOD** -> gui.impl.lobby.user_missions.hangar_widget.presenters.quests_presenter.Array.addString (Runtime class dictionary)
- gui.impl.lobby.user_missions.hangar_widget.presenters.quests_presenter.Array - **DECLARES_METHOD** -> gui.impl.lobby.user_missions.hangar_widget.presenters.quests_presenter.Array.addNumber (Runtime class dictionary)
- gui.impl.lobby.user_missions.hangar_widget.presenters.quests_presenter.Array - **DECLARES_METHOD** -> gui.impl.lobby.user_missions.hangar_widget.presenters.quests_presenter.Array.setResource (Runtime class dictionary)
- gui.impl.lobby.user_missions.hangar_widget.presenters.quests_presenter.Array - **DECLARES_METHOD** -> gui.impl.lobby.user_missions.hangar_widget.presenters.quests_presenter.Array.setNumber (Runtime class dictionary)
- gui.impl.lobby.user_missions.hangar_widget.presenters.quests_presenter.Array - **DECLARES_METHOD** -> gui.impl.lobby.user_missions.hangar_widget.presenters.quests_presenter.Array.transaction (Runtime class dictionary)
- gui.impl.lobby.user_missions.hangar_widget.presenters.quests_presenter.Array - **DECLARES_METHOD** -> gui.impl.lobby.user_missions.hangar_widget.presenters.quests_presenter.Array.removeValues (Runtime class dictionary)
- gui.impl.lobby.user_missions.hangar_widget.presenters.quests_presenter.Array - **DECLARES_METHOD** -> gui.impl.lobby.user_missions.hangar_widget.presenters.quests_presenter.Array.clear (Runtime class dictionary)
- gui.impl.lobby.user_missions.hangar_widget.presenters.quests_presenter.Array - **DECLARES_METHOD** -> gui.impl.lobby.user_missions.hangar_widget.presenters.quests_presenter.Array.remove (Runtime class dictionary)
- gui.impl.lobby.user_missions.hangar_widget.presenters.quests_presenter.Array - **DECLARES_METHOD** -> gui.impl.lobby.user_missions.hangar_widget.presenters.quests_presenter.Array.getValue (Runtime class dictionary)
- gui.impl.lobby.user_missions.hangar_widget.presenters.quests_presenter.Array - **DECLARES_METHOD** -> gui.impl.lobby.user_missions.hangar_widget.presenters.quests_presenter.Array._gorg (Runtime class dictionary)
- gui.impl.lobby.user_missions.hangar_widget.presenters.quests_presenter.Array - **DECLARES_METHOD** -> gui.impl.lobby.user_missions.hangar_widget.presenters.quests_presenter.Array.setArray (Runtime class dictionary)
- gui.impl.lobby.user_missions.hangar_widget.presenters.quests_presenter.Array - **DECLARES_METHOD** -> gui.impl.lobby.user_missions.hangar_widget.presenters.quests_presenter.Array.reserve (Runtime class dictionary)