# comp7.gui.impl.lobby.weekly_quests_widget_presenter

- **Source:** REPL
- **Source Status:** CONFIRMED
- **Topic:** User Interface
- **Identifier:** REPL://module/comp7.gui.impl.lobby.weekly_quests_widget_presenter
- **Objects:** 172
- **Updated:** 2026-12-02 10:58:25

## Objects

### comp7.gui.impl.lobby.weekly_quests_widget_presenter

- Type: module
- Evidence Levels: CONFIRMED

**Representation:**

comp7/scripts/client/comp7/gui/impl/lobby/weekly_quests_widget_presenter.pyc

**Attributes and Metadata (JSON):**

{
  "attribute_count": 33, 
  "attribute_names": [
    "Array", 
    "Comp7OverlapCtrlMixin", 
    "Comp7WeeklyQuestWidgetPacker", 
    "ExtendedTextTooltip", 
    "IComp7WeeklyQuestsController", 
    "IEventsCache", 
    "IGlobalListener", 
    "MetaRootViews", 
    "R", 
    "State", 
    "TooltipPositionerMixin", 
    "ViewComponent", 
    "WeeklyQuestWidgetTooltip", 
    "WeeklyQuestsWidgetModel", 
    "WeeklyQuestsWidgetPresenter", 
    "absolute_import", 
    "dependency", 
    "fillViewModelsArray", 
    "getComp7BonusPacker", 
    "getLastSeenQuestData", 
    "getServerUTCTime", 
    "isWeeklyRewardClaimed", 
    "packQuestBonuses", 
    "setLastSeenQuestData", 
    "showComp7MetaRootTab", 
    "showComp7WeeklyQuestsRewardsSelectionWindow", 
    "typing"
  ]
}

**Additional Topics:** Equipment and Consumables, Missions and Objectives

### comp7.gui.impl.lobby.weekly_quests_widget_presenter.Array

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

**Additional Topics:** Equipment and Consumables, Missions and Objectives

### comp7.gui.impl.lobby.weekly_quests_widget_presenter.Array._gorg

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "comp7.gui.impl.lobby.weekly_quests_widget_presenter.Array"
}

**Additional Topics:** Equipment and Consumables, Missions and Objectives

### comp7.gui.impl.lobby.weekly_quests_widget_presenter.Array.addArray

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, value)

**Attributes and Metadata (JSON):**

{
  "owner_class": "comp7.gui.impl.lobby.weekly_quests_widget_presenter.Array"
}

**Additional Topics:** Equipment and Consumables, Missions and Objectives

### comp7.gui.impl.lobby.weekly_quests_widget_presenter.Array.addBool

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, value)

**Attributes and Metadata (JSON):**

{
  "owner_class": "comp7.gui.impl.lobby.weekly_quests_widget_presenter.Array"
}

**Additional Topics:** Equipment and Consumables, Missions and Objectives

### comp7.gui.impl.lobby.weekly_quests_widget_presenter.Array.addMap

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, value)

**Attributes and Metadata (JSON):**

{
  "owner_class": "comp7.gui.impl.lobby.weekly_quests_widget_presenter.Array"
}

**Additional Topics:** Equipment and Consumables, Missions and Objectives

### comp7.gui.impl.lobby.weekly_quests_widget_presenter.Array.addNumber

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, value)

**Attributes and Metadata (JSON):**

{
  "owner_class": "comp7.gui.impl.lobby.weekly_quests_widget_presenter.Array"
}

**Additional Topics:** Equipment and Consumables, Missions and Objectives

### comp7.gui.impl.lobby.weekly_quests_widget_presenter.Array.addReal

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, value)

**Attributes and Metadata (JSON):**

{
  "owner_class": "comp7.gui.impl.lobby.weekly_quests_widget_presenter.Array"
}

**Additional Topics:** Equipment and Consumables, Missions and Objectives

### comp7.gui.impl.lobby.weekly_quests_widget_presenter.Array.addResource

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, value)

**Attributes and Metadata (JSON):**

{
  "owner_class": "comp7.gui.impl.lobby.weekly_quests_widget_presenter.Array"
}

**Additional Topics:** Equipment and Consumables, Missions and Objectives, Resources and Configuration

### comp7.gui.impl.lobby.weekly_quests_widget_presenter.Array.addString

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, value)

**Attributes and Metadata (JSON):**

{
  "owner_class": "comp7.gui.impl.lobby.weekly_quests_widget_presenter.Array"
}

**Additional Topics:** Equipment and Consumables, Missions and Objectives

### comp7.gui.impl.lobby.weekly_quests_widget_presenter.Array.addViewModel

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, value)

**Attributes and Metadata (JSON):**

{
  "owner_class": "comp7.gui.impl.lobby.weekly_quests_widget_presenter.Array"
}

### comp7.gui.impl.lobby.weekly_quests_widget_presenter.Array.clear

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "comp7.gui.impl.lobby.weekly_quests_widget_presenter.Array"
}

**Additional Topics:** Equipment and Consumables, Missions and Objectives

### comp7.gui.impl.lobby.weekly_quests_widget_presenter.Array.getValue

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, index)

**Attributes and Metadata (JSON):**

{
  "owner_class": "comp7.gui.impl.lobby.weekly_quests_widget_presenter.Array"
}

**Additional Topics:** Equipment and Consumables, Missions and Objectives

### comp7.gui.impl.lobby.weekly_quests_widget_presenter.Array.invalidate

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "comp7.gui.impl.lobby.weekly_quests_widget_presenter.Array"
}

**Additional Topics:** Equipment and Consumables, Missions and Objectives, Security and Validation

### comp7.gui.impl.lobby.weekly_quests_widget_presenter.Array.remove

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, index)

**Attributes and Metadata (JSON):**

{
  "owner_class": "comp7.gui.impl.lobby.weekly_quests_widget_presenter.Array"
}

**Additional Topics:** Equipment and Consumables, Missions and Objectives

### comp7.gui.impl.lobby.weekly_quests_widget_presenter.Array.removeValues

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, indexes)

**Attributes and Metadata (JSON):**

{
  "owner_class": "comp7.gui.impl.lobby.weekly_quests_widget_presenter.Array"
}

**Additional Topics:** Equipment and Consumables, Missions and Objectives

### comp7.gui.impl.lobby.weekly_quests_widget_presenter.Array.reserve

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, capacity)

**Attributes and Metadata (JSON):**

{
  "owner_class": "comp7.gui.impl.lobby.weekly_quests_widget_presenter.Array"
}

**Additional Topics:** Equipment and Consumables, Missions and Objectives

### comp7.gui.impl.lobby.weekly_quests_widget_presenter.Array.setArray

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, index, value)

**Attributes and Metadata (JSON):**

{
  "owner_class": "comp7.gui.impl.lobby.weekly_quests_widget_presenter.Array"
}

**Additional Topics:** Equipment and Consumables, Missions and Objectives

### comp7.gui.impl.lobby.weekly_quests_widget_presenter.Array.setBool

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, index, value)

**Attributes and Metadata (JSON):**

{
  "owner_class": "comp7.gui.impl.lobby.weekly_quests_widget_presenter.Array"
}

**Additional Topics:** Equipment and Consumables, Missions and Objectives

### comp7.gui.impl.lobby.weekly_quests_widget_presenter.Array.setMap

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, index, value)

**Attributes and Metadata (JSON):**

{
  "owner_class": "comp7.gui.impl.lobby.weekly_quests_widget_presenter.Array"
}

**Additional Topics:** Equipment and Consumables, Missions and Objectives

### comp7.gui.impl.lobby.weekly_quests_widget_presenter.Array.setNumber

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, index, value)

**Attributes and Metadata (JSON):**

{
  "owner_class": "comp7.gui.impl.lobby.weekly_quests_widget_presenter.Array"
}

**Additional Topics:** Equipment and Consumables, Missions and Objectives

### comp7.gui.impl.lobby.weekly_quests_widget_presenter.Array.setReal

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, index, value)

**Attributes and Metadata (JSON):**

{
  "owner_class": "comp7.gui.impl.lobby.weekly_quests_widget_presenter.Array"
}

**Additional Topics:** Equipment and Consumables, Missions and Objectives

### comp7.gui.impl.lobby.weekly_quests_widget_presenter.Array.setResource

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, index, value)

**Attributes and Metadata (JSON):**

{
  "owner_class": "comp7.gui.impl.lobby.weekly_quests_widget_presenter.Array"
}

**Additional Topics:** Equipment and Consumables, Missions and Objectives, Resources and Configuration

### comp7.gui.impl.lobby.weekly_quests_widget_presenter.Array.setString

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, index, value)

**Attributes and Metadata (JSON):**

{
  "owner_class": "comp7.gui.impl.lobby.weekly_quests_widget_presenter.Array"
}

**Additional Topics:** Equipment and Consumables, Missions and Objectives

### comp7.gui.impl.lobby.weekly_quests_widget_presenter.Array.setViewModel

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, index, value)

**Attributes and Metadata (JSON):**

{
  "owner_class": "comp7.gui.impl.lobby.weekly_quests_widget_presenter.Array"
}

### comp7.gui.impl.lobby.weekly_quests_widget_presenter.Array.transaction

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (*args, **kwds)

**Attributes and Metadata (JSON):**

{
  "owner_class": "comp7.gui.impl.lobby.weekly_quests_widget_presenter.Array"
}

**Additional Topics:** Equipment and Consumables, Missions and Objectives, Store and Purchases

### comp7.gui.impl.lobby.weekly_quests_widget_presenter.Comp7OverlapCtrlMixin

- Type: class
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "attribute_count": 3, 
  "attribute_names": [
    "_onVisibleRouteChanged"
  ], 
  "bases": [
    "gui.impl.lobby.user_missions.hangar_widget.overlap_ctrl.OverlapCtrlMixin"
  ]
}

**Additional Topics:** Equipment and Consumables, Missions and Objectives

### comp7.gui.impl.lobby.weekly_quests_widget_presenter.Comp7OverlapCtrlMixin._onVisibleRouteChanged

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, routeInfo)

**Attributes and Metadata (JSON):**

{
  "owner_class": "comp7.gui.impl.lobby.weekly_quests_widget_presenter.Comp7OverlapCtrlMixin"
}

**Additional Topics:** Equipment and Consumables, Missions and Objectives

### comp7.gui.impl.lobby.weekly_quests_widget_presenter.Comp7WeeklyQuestWidgetPacker

- Type: class
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "attribute_count": 5, 
  "attribute_names": [
    "pack"
  ], 
  "bases": [
    "comp7.gui.shared.missions.packers.events.Comp7WeeklyQuestPacker"
  ]
}

**Additional Topics:** Equipment and Consumables, Missions and Objectives

### comp7.gui.impl.lobby.weekly_quests_widget_presenter.Comp7WeeklyQuestWidgetPacker.pack

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, quest)

**Attributes and Metadata (JSON):**

{
  "owner_class": "comp7.gui.impl.lobby.weekly_quests_widget_presenter.Comp7WeeklyQuestWidgetPacker"
}

**Additional Topics:** Equipment and Consumables, Missions and Objectives

### comp7.gui.impl.lobby.weekly_quests_widget_presenter.ExtendedTextTooltip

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

**Additional Topics:** Equipment and Consumables, Localization and Text, Missions and Objectives

### comp7.gui.impl.lobby.weekly_quests_widget_presenter.ExtendedTextTooltip._onLoading

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, *args, **kwargs)

**Attributes and Metadata (JSON):**

{
  "owner_class": "comp7.gui.impl.lobby.weekly_quests_widget_presenter.ExtendedTextTooltip"
}

**Additional Topics:** Equipment and Consumables, Localization and Text, Missions and Objectives

### comp7.gui.impl.lobby.weekly_quests_widget_presenter.ExtendedTextTooltip.viewModel

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "comp7.gui.impl.lobby.weekly_quests_widget_presenter.ExtendedTextTooltip"
}

### comp7.gui.impl.lobby.weekly_quests_widget_presenter.IComp7WeeklyQuestsController

- Type: class
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "attribute_count": 4, 
  "attribute_names": [
    "getQuests", 
    "onWeeklyQuestsUpdated"
  ], 
  "bases": [
    "skeletons.gui.game_control.IGameController"
  ]
}

**Additional Topics:** Entities and Components, Equipment and Consumables, Missions and Objectives

### comp7.gui.impl.lobby.weekly_quests_widget_presenter.IComp7WeeklyQuestsController.getQuests

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "comp7.gui.impl.lobby.weekly_quests_widget_presenter.IComp7WeeklyQuestsController"
}

**Additional Topics:** Entities and Components, Equipment and Consumables, Missions and Objectives

### comp7.gui.impl.lobby.weekly_quests_widget_presenter.IEventsCache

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

### comp7.gui.impl.lobby.weekly_quests_widget_presenter.IEventsCache.clear

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "comp7.gui.impl.lobby.weekly_quests_widget_presenter.IEventsCache"
}

**Additional Topics:** Equipment and Consumables, Events and Handlers, Missions and Objectives

### comp7.gui.impl.lobby.weekly_quests_widget_presenter.IEventsCache.dailyQuests

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "comp7.gui.impl.lobby.weekly_quests_widget_presenter.IEventsCache"
}

**Additional Topics:** Equipment and Consumables, Events and Handlers, Missions and Objectives

### comp7.gui.impl.lobby.weekly_quests_widget_presenter.IEventsCache.fini

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "comp7.gui.impl.lobby.weekly_quests_widget_presenter.IEventsCache"
}

**Additional Topics:** Equipment and Consumables, Events and Handlers, Missions and Objectives

### comp7.gui.impl.lobby.weekly_quests_widget_presenter.IEventsCache.getActionEntities

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "comp7.gui.impl.lobby.weekly_quests_widget_presenter.IEventsCache"
}

**Additional Topics:** Equipment and Consumables, Events and Handlers, Missions and Objectives

### comp7.gui.impl.lobby.weekly_quests_widget_presenter.IEventsCache.getActions

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "comp7.gui.impl.lobby.weekly_quests_widget_presenter.IEventsCache"
}

**Additional Topics:** Equipment and Consumables, Events and Handlers, Missions and Objectives

### comp7.gui.impl.lobby.weekly_quests_widget_presenter.IEventsCache.getActiveQuests

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "comp7.gui.impl.lobby.weekly_quests_widget_presenter.IEventsCache"
}

**Additional Topics:** Equipment and Consumables, Events and Handlers, Missions and Objectives

### comp7.gui.impl.lobby.weekly_quests_widget_presenter.IEventsCache.getAdvisableQuests

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "comp7.gui.impl.lobby.weekly_quests_widget_presenter.IEventsCache"
}

**Additional Topics:** Equipment and Consumables, Events and Handlers, Missions and Objectives

### comp7.gui.impl.lobby.weekly_quests_widget_presenter.IEventsCache.getAffectedAction

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, item)

**Attributes and Metadata (JSON):**

{
  "owner_class": "comp7.gui.impl.lobby.weekly_quests_widget_presenter.IEventsCache"
}

**Additional Topics:** Equipment and Consumables, Events and Handlers, Missions and Objectives

### comp7.gui.impl.lobby.weekly_quests_widget_presenter.IEventsCache.getAllEvents

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "comp7.gui.impl.lobby.weekly_quests_widget_presenter.IEventsCache"
}

**Additional Topics:** Equipment and Consumables, Events and Handlers, Missions and Objectives

### comp7.gui.impl.lobby.weekly_quests_widget_presenter.IEventsCache.getAllQuests

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "comp7.gui.impl.lobby.weekly_quests_widget_presenter.IEventsCache"
}

**Additional Topics:** Equipment and Consumables, Events and Handlers, Missions and Objectives

### comp7.gui.impl.lobby.weekly_quests_widget_presenter.IEventsCache.getAnnouncedActions

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "comp7.gui.impl.lobby.weekly_quests_widget_presenter.IEventsCache"
}

**Additional Topics:** Equipment and Consumables, Events and Handlers, Missions and Objectives

### comp7.gui.impl.lobby.weekly_quests_widget_presenter.IEventsCache.getBalancedSquadBounds

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "comp7.gui.impl.lobby.weekly_quests_widget_presenter.IEventsCache"
}

**Additional Topics:** Equipment and Consumables, Events and Handlers, Missions and Objectives

### comp7.gui.impl.lobby.weekly_quests_widget_presenter.IEventsCache.getBattleQuests

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "comp7.gui.impl.lobby.weekly_quests_widget_presenter.IEventsCache"
}

**Additional Topics:** Battle Logic, Equipment and Consumables, Events and Handlers, Missions and Objectives

### comp7.gui.impl.lobby.weekly_quests_widget_presenter.IEventsCache.getBoosterAction

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "comp7.gui.impl.lobby.weekly_quests_widget_presenter.IEventsCache"
}

**Additional Topics:** Equipment and Consumables, Events and Handlers, Missions and Objectives

### comp7.gui.impl.lobby.weekly_quests_widget_presenter.IEventsCache.getCompensation

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, tokenID)

**Attributes and Metadata (JSON):**

{
  "owner_class": "comp7.gui.impl.lobby.weekly_quests_widget_presenter.IEventsCache"
}

**Additional Topics:** Equipment and Consumables, Events and Handlers, Missions and Objectives

### comp7.gui.impl.lobby.weekly_quests_widget_presenter.IEventsCache.getCurrentEvents

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "comp7.gui.impl.lobby.weekly_quests_widget_presenter.IEventsCache"
}

**Additional Topics:** Equipment and Consumables, Events and Handlers, Missions and Objectives

### comp7.gui.impl.lobby.weekly_quests_widget_presenter.IEventsCache.getDailyEpicQuest

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "comp7.gui.impl.lobby.weekly_quests_widget_presenter.IEventsCache"
}

**Additional Topics:** Equipment and Consumables, Events and Handlers, Missions and Objectives

### comp7.gui.impl.lobby.weekly_quests_widget_presenter.IEventsCache.getDailyQuests

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "comp7.gui.impl.lobby.weekly_quests_widget_presenter.IEventsCache"
}

**Additional Topics:** Equipment and Consumables, Events and Handlers, Missions and Objectives

### comp7.gui.impl.lobby.weekly_quests_widget_presenter.IEventsCache.getEconomicsAction

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, name)

**Attributes and Metadata (JSON):**

{
  "owner_class": "comp7.gui.impl.lobby.weekly_quests_widget_presenter.IEventsCache"
}

**Additional Topics:** Equipment and Consumables, Events and Handlers, Missions and Objectives

### comp7.gui.impl.lobby.weekly_quests_widget_presenter.IEventsCache.getEvents

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "comp7.gui.impl.lobby.weekly_quests_widget_presenter.IEventsCache"
}

**Additional Topics:** Equipment and Consumables, Events and Handlers, Missions and Objectives

### comp7.gui.impl.lobby.weekly_quests_widget_presenter.IEventsCache.getFutureEvents

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "comp7.gui.impl.lobby.weekly_quests_widget_presenter.IEventsCache"
}

**Additional Topics:** Equipment and Consumables, Events and Handlers, Missions and Objectives

### comp7.gui.impl.lobby.weekly_quests_widget_presenter.IEventsCache.getGroups

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "comp7.gui.impl.lobby.weekly_quests_widget_presenter.IEventsCache"
}

**Additional Topics:** Equipment and Consumables, Events and Handlers, Missions and Objectives

### comp7.gui.impl.lobby.weekly_quests_widget_presenter.IEventsCache.getHiddenQuests

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "comp7.gui.impl.lobby.weekly_quests_widget_presenter.IEventsCache"
}

**Additional Topics:** Equipment and Consumables, Events and Handlers, Missions and Objectives

### comp7.gui.impl.lobby.weekly_quests_widget_presenter.IEventsCache.getItemAction

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "comp7.gui.impl.lobby.weekly_quests_widget_presenter.IEventsCache"
}

**Additional Topics:** Equipment and Consumables, Events and Handlers, Missions and Objectives

### comp7.gui.impl.lobby.weekly_quests_widget_presenter.IEventsCache.getLobbyHeaderTabCounter

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "comp7.gui.impl.lobby.weekly_quests_widget_presenter.IEventsCache"
}

**Additional Topics:** Statistics and Analytics, Equipment and Consumables, Events and Handlers, Missions and Objectives

### comp7.gui.impl.lobby.weekly_quests_widget_presenter.IEventsCache.getLockedPersonalMissions

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "comp7.gui.impl.lobby.weekly_quests_widget_presenter.IEventsCache"
}

**Additional Topics:** Missions and Objectives

### comp7.gui.impl.lobby.weekly_quests_widget_presenter.IEventsCache.getLockedQuestTypes

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, branch)

**Attributes and Metadata (JSON):**

{
  "owner_class": "comp7.gui.impl.lobby.weekly_quests_widget_presenter.IEventsCache"
}

**Additional Topics:** Equipment and Consumables, Events and Handlers, Missions and Objectives

### comp7.gui.impl.lobby.weekly_quests_widget_presenter.IEventsCache.getMotiveQuests

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "comp7.gui.impl.lobby.weekly_quests_widget_presenter.IEventsCache"
}

**Additional Topics:** Equipment and Consumables, Events and Handlers, Missions and Objectives

### comp7.gui.impl.lobby.weekly_quests_widget_presenter.IEventsCache.getPersonalMissions

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "comp7.gui.impl.lobby.weekly_quests_widget_presenter.IEventsCache"
}

**Additional Topics:** Missions and Objectives

### comp7.gui.impl.lobby.weekly_quests_widget_presenter.IEventsCache.getPremiumQuests

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "comp7.gui.impl.lobby.weekly_quests_widget_presenter.IEventsCache"
}

**Additional Topics:** Equipment and Consumables, Events and Handlers, Missions and Objectives, Store and Purchases

### comp7.gui.impl.lobby.weekly_quests_widget_presenter.IEventsCache.getProgressiveReward

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "comp7.gui.impl.lobby.weekly_quests_widget_presenter.IEventsCache"
}

**Additional Topics:** Equipment and Consumables, Events and Handlers, Missions and Objectives, Progression and Economy

### comp7.gui.impl.lobby.weekly_quests_widget_presenter.IEventsCache.getQuestByID

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, qID)

**Attributes and Metadata (JSON):**

{
  "owner_class": "comp7.gui.impl.lobby.weekly_quests_widget_presenter.IEventsCache"
}

**Additional Topics:** Equipment and Consumables, Events and Handlers, Missions and Objectives

### comp7.gui.impl.lobby.weekly_quests_widget_presenter.IEventsCache.getQuests

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "comp7.gui.impl.lobby.weekly_quests_widget_presenter.IEventsCache"
}

**Additional Topics:** Equipment and Consumables, Events and Handlers, Missions and Objectives

### comp7.gui.impl.lobby.weekly_quests_widget_presenter.IEventsCache.getQuestsByIDs

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, qIDs)

**Attributes and Metadata (JSON):**

{
  "owner_class": "comp7.gui.impl.lobby.weekly_quests_widget_presenter.IEventsCache"
}

**Additional Topics:** Equipment and Consumables, Events and Handlers, Missions and Objectives

### comp7.gui.impl.lobby.weekly_quests_widget_presenter.IEventsCache.getQuestsByTokenBonus

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, token)

**Attributes and Metadata (JSON):**

{
  "owner_class": "comp7.gui.impl.lobby.weekly_quests_widget_presenter.IEventsCache"
}

**Additional Topics:** Equipment and Consumables, Events and Handlers, Missions and Objectives

### comp7.gui.impl.lobby.weekly_quests_widget_presenter.IEventsCache.getQuestsByTokenRequirement

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, token)

**Attributes and Metadata (JSON):**

{
  "owner_class": "comp7.gui.impl.lobby.weekly_quests_widget_presenter.IEventsCache"
}

**Additional Topics:** Equipment and Consumables, Events and Handlers, Missions and Objectives

### comp7.gui.impl.lobby.weekly_quests_widget_presenter.IEventsCache.getQuestsDossierBonuses

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "comp7.gui.impl.lobby.weekly_quests_widget_presenter.IEventsCache"
}

**Additional Topics:** Equipment and Consumables, Events and Handlers, Missions and Objectives

### comp7.gui.impl.lobby.weekly_quests_widget_presenter.IEventsCache.getRankedQuests

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "comp7.gui.impl.lobby.weekly_quests_widget_presenter.IEventsCache"
}

**Additional Topics:** Battle Modes and Scenarios, Equipment and Consumables, Events and Handlers, Missions and Objectives

### comp7.gui.impl.lobby.weekly_quests_widget_presenter.IEventsCache.getRentAction

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, item, rentPackage)

**Attributes and Metadata (JSON):**

{
  "owner_class": "comp7.gui.impl.lobby.weekly_quests_widget_presenter.IEventsCache"
}

**Additional Topics:** Equipment and Consumables, Events and Handlers, Missions and Objectives

### comp7.gui.impl.lobby.weekly_quests_widget_presenter.IEventsCache.getSquadBonusLevelDistance

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "comp7.gui.impl.lobby.weekly_quests_widget_presenter.IEventsCache"
}

**Additional Topics:** Equipment and Consumables, Events and Handlers, Missions and Objectives

### comp7.gui.impl.lobby.weekly_quests_widget_presenter.IEventsCache.getSquadPenaltyLevelDistance

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "comp7.gui.impl.lobby.weekly_quests_widget_presenter.IEventsCache"
}

**Additional Topics:** Equipment and Consumables, Events and Handlers, Missions and Objectives

### comp7.gui.impl.lobby.weekly_quests_widget_presenter.IEventsCache.getSquadXPFactor

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "comp7.gui.impl.lobby.weekly_quests_widget_presenter.IEventsCache"
}

**Additional Topics:** Equipment and Consumables, Events and Handlers, Missions and Objectives

### comp7.gui.impl.lobby.weekly_quests_widget_presenter.IEventsCache.getSquadZeroBonuses

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "comp7.gui.impl.lobby.weekly_quests_widget_presenter.IEventsCache"
}

**Additional Topics:** Equipment and Consumables, Events and Handlers, Missions and Objectives

### comp7.gui.impl.lobby.weekly_quests_widget_presenter.IEventsCache.getUngroupedBasicQuestByID

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, qID)

**Attributes and Metadata (JSON):**

{
  "owner_class": "comp7.gui.impl.lobby.weekly_quests_widget_presenter.IEventsCache"
}

**Additional Topics:** Equipment and Consumables, Events and Handlers, Missions and Objectives

### comp7.gui.impl.lobby.weekly_quests_widget_presenter.IEventsCache.getWeeklyQuests

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "comp7.gui.impl.lobby.weekly_quests_widget_presenter.IEventsCache"
}

**Additional Topics:** Equipment and Consumables, Events and Handlers, Missions and Objectives

### comp7.gui.impl.lobby.weekly_quests_widget_presenter.IEventsCache.hasQuestDelayedRewards

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, questID)

**Attributes and Metadata (JSON):**

{
  "owner_class": "comp7.gui.impl.lobby.weekly_quests_widget_presenter.IEventsCache"
}

**Additional Topics:** Equipment and Consumables, Events and Handlers, Missions and Objectives, Progression and Economy

### comp7.gui.impl.lobby.weekly_quests_widget_presenter.IEventsCache.init

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "comp7.gui.impl.lobby.weekly_quests_widget_presenter.IEventsCache"
}

**Additional Topics:** Equipment and Consumables, Events and Handlers, Missions and Objectives

### comp7.gui.impl.lobby.weekly_quests_widget_presenter.IEventsCache.isBalancedSquadEnabled

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "comp7.gui.impl.lobby.weekly_quests_widget_presenter.IEventsCache"
}

**Additional Topics:** Equipment and Consumables, Events and Handlers, Missions and Objectives

### comp7.gui.impl.lobby.weekly_quests_widget_presenter.IEventsCache.isSquadXpFactorsEnabled

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "comp7.gui.impl.lobby.weekly_quests_widget_presenter.IEventsCache"
}

**Additional Topics:** Equipment and Consumables, Events and Handlers, Missions and Objectives

### comp7.gui.impl.lobby.weekly_quests_widget_presenter.IEventsCache.isStarted

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "comp7.gui.impl.lobby.weekly_quests_widget_presenter.IEventsCache"
}

**Additional Topics:** Equipment and Consumables, Events and Handlers, Missions and Objectives

### comp7.gui.impl.lobby.weekly_quests_widget_presenter.IEventsCache.prefetcher

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "comp7.gui.impl.lobby.weekly_quests_widget_presenter.IEventsCache"
}

**Additional Topics:** Equipment and Consumables, Events and Handlers, Missions and Objectives

### comp7.gui.impl.lobby.weekly_quests_widget_presenter.IEventsCache.questsProgress

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "comp7.gui.impl.lobby.weekly_quests_widget_presenter.IEventsCache"
}

**Additional Topics:** Equipment and Consumables, Events and Handlers, Missions and Objectives

### comp7.gui.impl.lobby.weekly_quests_widget_presenter.IEventsCache.start

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "comp7.gui.impl.lobby.weekly_quests_widget_presenter.IEventsCache"
}

**Additional Topics:** Equipment and Consumables, Events and Handlers, Missions and Objectives

### comp7.gui.impl.lobby.weekly_quests_widget_presenter.IEventsCache.stop

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "comp7.gui.impl.lobby.weekly_quests_widget_presenter.IEventsCache"
}

**Additional Topics:** Equipment and Consumables, Events and Handlers, Missions and Objectives

### comp7.gui.impl.lobby.weekly_quests_widget_presenter.IEventsCache.update

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "comp7.gui.impl.lobby.weekly_quests_widget_presenter.IEventsCache"
}

**Additional Topics:** Equipment and Consumables, Events and Handlers, Missions and Objectives

### comp7.gui.impl.lobby.weekly_quests_widget_presenter.IEventsCache.waitForSync

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "comp7.gui.impl.lobby.weekly_quests_widget_presenter.IEventsCache"
}

**Additional Topics:** Client-Server Communication, Equipment and Consumables, Events and Handlers, Missions and Objectives

### comp7.gui.impl.lobby.weekly_quests_widget_presenter.IGlobalListener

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

**Additional Topics:** Equipment and Consumables, Events and Handlers, Missions and Objectives

### comp7.gui.impl.lobby.weekly_quests_widget_presenter.IGlobalListener.onPrbEntitySwitched

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "comp7.gui.impl.lobby.weekly_quests_widget_presenter.IGlobalListener"
}

**Additional Topics:** BigWorld Engine, Entities and Components, Equipment and Consumables, Events and Handlers

### comp7.gui.impl.lobby.weekly_quests_widget_presenter.IGlobalListener.onPrbEntitySwitching

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "comp7.gui.impl.lobby.weekly_quests_widget_presenter.IGlobalListener"
}

**Additional Topics:** BigWorld Engine, Entities and Components, Equipment and Consumables, Events and Handlers

### comp7.gui.impl.lobby.weekly_quests_widget_presenter.IGlobalListener.startGlobalListening

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "comp7.gui.impl.lobby.weekly_quests_widget_presenter.IGlobalListener"
}

**Additional Topics:** Equipment and Consumables, Events and Handlers, Missions and Objectives

### comp7.gui.impl.lobby.weekly_quests_widget_presenter.IGlobalListener.stopGlobalListening

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "comp7.gui.impl.lobby.weekly_quests_widget_presenter.IGlobalListener"
}

**Additional Topics:** Equipment and Consumables, Events and Handlers, Missions and Objectives

### comp7.gui.impl.lobby.weekly_quests_widget_presenter.MetaRootViews

- Type: class
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "attribute_count": 25, 
  "attribute_names": [
    "LEADERBOARD", 
    "PROGRESSION", 
    "RANKREWARDS", 
    "SHOP", 
    "WEEKLYQUESTS", 
    "YEARLYREWARDS", 
    "YEARLYSTATISTICS", 
    "_member_map_", 
    "_member_names_", 
    "_member_type_", 
    "_value2member_map_"
  ], 
  "bases": [
    "enum.IntEnum"
  ]
}

### comp7.gui.impl.lobby.weekly_quests_widget_presenter.MetaRootViews._member_type_

- Type: method
- Evidence Levels: CONFIRMED

**Documentation:**

int(x=0) -> int or long
int(x, base=10) -> int or long

Convert a number or string to an integer, or return 0 if no arguments
are given.  If x is floating point, the conversion truncates towards zero.
If x is outside the integer range, the function returns a long instead.

If x is not a number or if base is given, then x must be a string or
Unicode object representing an integer literal in the given base.  The
literal can be preceded by '+' or '-' and be surrounded by whitespace.
The base defaults to 10.  Valid bases are 0 and 2-36.  Base 0 means to
interpret the base from the string as an integer literal.
>>> int('0b100', base=0)
4

**Attributes and Metadata (JSON):**

{
  "owner_class": "comp7.gui.impl.lobby.weekly_quests_widget_presenter.MetaRootViews"
}

### comp7.gui.impl.lobby.weekly_quests_widget_presenter.R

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

### comp7.gui.impl.lobby.weekly_quests_widget_presenter.State

- Type: class
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "attribute_count": 15, 
  "attribute_names": [
    "ACTIVE", 
    "HIDE", 
    "REWARD", 
    "WAITING", 
    "_member_map_", 
    "_member_names_", 
    "_member_type_", 
    "_value2member_map_"
  ], 
  "bases": [
    "enum.Enum"
  ]
}

**Additional Topics:** Equipment and Consumables, Missions and Objectives

### comp7.gui.impl.lobby.weekly_quests_widget_presenter.State._member_type_

- Type: method
- Evidence Levels: CONFIRMED

**Documentation:**

The most base type

**Attributes and Metadata (JSON):**

{
  "owner_class": "comp7.gui.impl.lobby.weekly_quests_widget_presenter.State"
}

**Additional Topics:** Equipment and Consumables, Missions and Objectives

### comp7.gui.impl.lobby.weekly_quests_widget_presenter.TooltipPositionerMixin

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

**Additional Topics:** Equipment and Consumables, Missions and Objectives

### comp7.gui.impl.lobby.weekly_quests_widget_presenter.TooltipPositionerMixin._TooltipPositionerMixin__onWindowPositionChanged

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, uniqueID, *_)

**Attributes and Metadata (JSON):**

{
  "owner_class": "comp7.gui.impl.lobby.weekly_quests_widget_presenter.TooltipPositionerMixin"
}

### comp7.gui.impl.lobby.weekly_quests_widget_presenter.TooltipPositionerMixin.createToolTip

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, event)

**Attributes and Metadata (JSON):**

{
  "owner_class": "comp7.gui.impl.lobby.weekly_quests_widget_presenter.TooltipPositionerMixin"
}

**Additional Topics:** Equipment and Consumables, Missions and Objectives

### comp7.gui.impl.lobby.weekly_quests_widget_presenter.ViewComponent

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

### comp7.gui.impl.lobby.weekly_quests_widget_presenter.ViewComponent._ViewComponent__constructChildFromFactory

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, resId, *args, **kwargs)

**Attributes and Metadata (JSON):**

{
  "owner_class": "comp7.gui.impl.lobby.weekly_quests_widget_presenter.ViewComponent"
}

### comp7.gui.impl.lobby.weekly_quests_widget_presenter.ViewComponent._ViewComponent__onChildEnabledChanged

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, uid)

**Attributes and Metadata (JSON):**

{
  "owner_class": "comp7.gui.impl.lobby.weekly_quests_widget_presenter.ViewComponent"
}

### comp7.gui.impl.lobby.weekly_quests_widget_presenter.ViewComponent._constructChild

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "comp7.gui.impl.lobby.weekly_quests_widget_presenter.ViewComponent"
}

### comp7.gui.impl.lobby.weekly_quests_widget_presenter.ViewComponent._finalize

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "comp7.gui.impl.lobby.weekly_quests_widget_presenter.ViewComponent"
}

### comp7.gui.impl.lobby.weekly_quests_widget_presenter.ViewComponent._getChild

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, posId)

**Attributes and Metadata (JSON):**

{
  "owner_class": "comp7.gui.impl.lobby.weekly_quests_widget_presenter.ViewComponent"
}

### comp7.gui.impl.lobby.weekly_quests_widget_presenter.ViewComponent._getChildComponents

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "comp7.gui.impl.lobby.weekly_quests_widget_presenter.ViewComponent"
}

### comp7.gui.impl.lobby.weekly_quests_widget_presenter.ViewComponent._getRoot

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "comp7.gui.impl.lobby.weekly_quests_widget_presenter.ViewComponent"
}

### comp7.gui.impl.lobby.weekly_quests_widget_presenter.ViewComponent._initChildren

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "comp7.gui.impl.lobby.weekly_quests_widget_presenter.ViewComponent"
}

### comp7.gui.impl.lobby.weekly_quests_widget_presenter.ViewComponent._onLoading

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, *args, **kwargs)

**Attributes and Metadata (JSON):**

{
  "owner_class": "comp7.gui.impl.lobby.weekly_quests_widget_presenter.ViewComponent"
}

### comp7.gui.impl.lobby.weekly_quests_widget_presenter.ViewComponent._prepareChild

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, uid, child)

**Attributes and Metadata (JSON):**

{
  "owner_class": "comp7.gui.impl.lobby.weekly_quests_widget_presenter.ViewComponent"
}

### comp7.gui.impl.lobby.weekly_quests_widget_presenter.ViewComponent._prepareChildren

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "comp7.gui.impl.lobby.weekly_quests_widget_presenter.ViewComponent"
}

### comp7.gui.impl.lobby.weekly_quests_widget_presenter.ViewComponent._registerChild

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, posId, child)

**Attributes and Metadata (JSON):**

{
  "owner_class": "comp7.gui.impl.lobby.weekly_quests_widget_presenter.ViewComponent"
}

### comp7.gui.impl.lobby.weekly_quests_widget_presenter.ViewComponent._removeChildren

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "comp7.gui.impl.lobby.weekly_quests_widget_presenter.ViewComponent"
}

### comp7.gui.impl.lobby.weekly_quests_widget_presenter.ViewComponent._setChild

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, posId, child)

**Attributes and Metadata (JSON):**

{
  "owner_class": "comp7.gui.impl.lobby.weekly_quests_widget_presenter.ViewComponent"
}

### comp7.gui.impl.lobby.weekly_quests_widget_presenter.ViewComponent._unregisterChild

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, uid, destroy)

**Attributes and Metadata (JSON):**

{
  "owner_class": "comp7.gui.impl.lobby.weekly_quests_widget_presenter.ViewComponent"
}

### comp7.gui.impl.lobby.weekly_quests_widget_presenter.ViewComponent.dependencies

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "comp7.gui.impl.lobby.weekly_quests_widget_presenter.ViewComponent"
}

### comp7.gui.impl.lobby.weekly_quests_widget_presenter.ViewComponent.dependents

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "comp7.gui.impl.lobby.weekly_quests_widget_presenter.ViewComponent"
}

### comp7.gui.impl.lobby.weekly_quests_widget_presenter.ViewComponent.getChildByPosId

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, posId)

**Attributes and Metadata (JSON):**

{
  "owner_class": "comp7.gui.impl.lobby.weekly_quests_widget_presenter.ViewComponent"
}

### comp7.gui.impl.lobby.weekly_quests_widget_presenter.ViewComponent.isEnabled

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "comp7.gui.impl.lobby.weekly_quests_widget_presenter.ViewComponent"
}

### comp7.gui.impl.lobby.weekly_quests_widget_presenter.ViewComponent.prepare

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "comp7.gui.impl.lobby.weekly_quests_widget_presenter.ViewComponent"
}

### comp7.gui.impl.lobby.weekly_quests_widget_presenter.ViewComponent.setEnabled

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, value)

**Attributes and Metadata (JSON):**

{
  "owner_class": "comp7.gui.impl.lobby.weekly_quests_widget_presenter.ViewComponent"
}

### comp7.gui.impl.lobby.weekly_quests_widget_presenter.WeeklyQuestWidgetTooltip

- Type: class
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "attribute_count": 14, 
  "attribute_names": [
    "_WeeklyQuestWidgetTooltip__comp7WeeklyQuestsCtrl", 
    "_WeeklyQuestWidgetTooltip__getQuestsState", 
    "_WeeklyQuestWidgetTooltip__updateModel", 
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

### comp7.gui.impl.lobby.weekly_quests_widget_presenter.WeeklyQuestWidgetTooltip._WeeklyQuestWidgetTooltip__getQuestsState

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "comp7.gui.impl.lobby.weekly_quests_widget_presenter.WeeklyQuestWidgetTooltip"
}

**Additional Topics:** Equipment and Consumables, Missions and Objectives

### comp7.gui.impl.lobby.weekly_quests_widget_presenter.WeeklyQuestWidgetTooltip._WeeklyQuestWidgetTooltip__updateModel

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "comp7.gui.impl.lobby.weekly_quests_widget_presenter.WeeklyQuestWidgetTooltip"
}

**Additional Topics:** Battle Modes and Scenarios, Equipment and Consumables, Missions and Objectives

### comp7.gui.impl.lobby.weekly_quests_widget_presenter.WeeklyQuestWidgetTooltip._onLoading

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "comp7.gui.impl.lobby.weekly_quests_widget_presenter.WeeklyQuestWidgetTooltip"
}

**Additional Topics:** Equipment and Consumables, Missions and Objectives

### comp7.gui.impl.lobby.weekly_quests_widget_presenter.WeeklyQuestWidgetTooltip.viewModel

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "comp7.gui.impl.lobby.weekly_quests_widget_presenter.WeeklyQuestWidgetTooltip"
}

### comp7.gui.impl.lobby.weekly_quests_widget_presenter.WeeklyQuestsWidgetModel

- Type: class
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "attribute_count": 23, 
  "attribute_names": [
    "_initialize", 
    "getLeftToNewQuestsTimestamp", 
    "getQuests", 
    "getQuestsCompleted", 
    "getQuestsType", 
    "getServerTimestamp", 
    "getState", 
    "getTotalQuestsCount", 
    "onGoToRewardsSelection", 
    "onGoToWeeklyQuests", 
    "onMarkAsViewed", 
    "onMissionClick", 
    "onPollServerTime", 
    "setLeftToNewQuestsTimestamp", 
    "setQuests", 
    "setQuestsCompleted", 
    "setServerTimestamp", 
    "setState", 
    "setTotalQuestsCount"
  ], 
  "bases": [
    "frameworks.wulf.view.view_model.ViewModel"
  ]
}

**Additional Topics:** Battle Modes and Scenarios, Equipment and Consumables, Missions and Objectives

### comp7.gui.impl.lobby.weekly_quests_widget_presenter.WeeklyQuestsWidgetModel._initialize

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "comp7.gui.impl.lobby.weekly_quests_widget_presenter.WeeklyQuestsWidgetModel"
}

**Additional Topics:** Battle Modes and Scenarios, Equipment and Consumables, Missions and Objectives

### comp7.gui.impl.lobby.weekly_quests_widget_presenter.WeeklyQuestsWidgetModel.getLeftToNewQuestsTimestamp

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "comp7.gui.impl.lobby.weekly_quests_widget_presenter.WeeklyQuestsWidgetModel"
}

**Additional Topics:** Battle Modes and Scenarios, Equipment and Consumables, Missions and Objectives

### comp7.gui.impl.lobby.weekly_quests_widget_presenter.WeeklyQuestsWidgetModel.getQuests

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "comp7.gui.impl.lobby.weekly_quests_widget_presenter.WeeklyQuestsWidgetModel"
}

**Additional Topics:** Battle Modes and Scenarios, Equipment and Consumables, Missions and Objectives

### comp7.gui.impl.lobby.weekly_quests_widget_presenter.WeeklyQuestsWidgetModel.getQuestsCompleted

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "comp7.gui.impl.lobby.weekly_quests_widget_presenter.WeeklyQuestsWidgetModel"
}

**Additional Topics:** Battle Modes and Scenarios, Equipment and Consumables, Missions and Objectives

### comp7.gui.impl.lobby.weekly_quests_widget_presenter.WeeklyQuestsWidgetModel.getQuestsType

- Type: method
- Evidence Levels: CONFIRMED
- Signature: ()

**Attributes and Metadata (JSON):**

{
  "owner_class": "comp7.gui.impl.lobby.weekly_quests_widget_presenter.WeeklyQuestsWidgetModel"
}

**Additional Topics:** Battle Modes and Scenarios, Equipment and Consumables, Missions and Objectives

### comp7.gui.impl.lobby.weekly_quests_widget_presenter.WeeklyQuestsWidgetModel.getServerTimestamp

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "comp7.gui.impl.lobby.weekly_quests_widget_presenter.WeeklyQuestsWidgetModel"
}

**Additional Topics:** Battle Modes and Scenarios, Client-Server Communication, Equipment and Consumables, Missions and Objectives

### comp7.gui.impl.lobby.weekly_quests_widget_presenter.WeeklyQuestsWidgetModel.getState

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "comp7.gui.impl.lobby.weekly_quests_widget_presenter.WeeklyQuestsWidgetModel"
}

**Additional Topics:** Battle Modes and Scenarios, Equipment and Consumables, Missions and Objectives

### comp7.gui.impl.lobby.weekly_quests_widget_presenter.WeeklyQuestsWidgetModel.getTotalQuestsCount

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "comp7.gui.impl.lobby.weekly_quests_widget_presenter.WeeklyQuestsWidgetModel"
}

**Additional Topics:** Battle Modes and Scenarios, Equipment and Consumables, Missions and Objectives

### comp7.gui.impl.lobby.weekly_quests_widget_presenter.WeeklyQuestsWidgetModel.setLeftToNewQuestsTimestamp

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, value)

**Attributes and Metadata (JSON):**

{
  "owner_class": "comp7.gui.impl.lobby.weekly_quests_widget_presenter.WeeklyQuestsWidgetModel"
}

**Additional Topics:** Battle Modes and Scenarios, Equipment and Consumables, Missions and Objectives

### comp7.gui.impl.lobby.weekly_quests_widget_presenter.WeeklyQuestsWidgetModel.setQuests

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, value)

**Attributes and Metadata (JSON):**

{
  "owner_class": "comp7.gui.impl.lobby.weekly_quests_widget_presenter.WeeklyQuestsWidgetModel"
}

**Additional Topics:** Battle Modes and Scenarios, Equipment and Consumables, Missions and Objectives

### comp7.gui.impl.lobby.weekly_quests_widget_presenter.WeeklyQuestsWidgetModel.setQuestsCompleted

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, value)

**Attributes and Metadata (JSON):**

{
  "owner_class": "comp7.gui.impl.lobby.weekly_quests_widget_presenter.WeeklyQuestsWidgetModel"
}

**Additional Topics:** Battle Modes and Scenarios, Equipment and Consumables, Missions and Objectives

### comp7.gui.impl.lobby.weekly_quests_widget_presenter.WeeklyQuestsWidgetModel.setServerTimestamp

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, value)

**Attributes and Metadata (JSON):**

{
  "owner_class": "comp7.gui.impl.lobby.weekly_quests_widget_presenter.WeeklyQuestsWidgetModel"
}

**Additional Topics:** Battle Modes and Scenarios, Client-Server Communication, Equipment and Consumables, Missions and Objectives

### comp7.gui.impl.lobby.weekly_quests_widget_presenter.WeeklyQuestsWidgetModel.setState

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, value)

**Attributes and Metadata (JSON):**

{
  "owner_class": "comp7.gui.impl.lobby.weekly_quests_widget_presenter.WeeklyQuestsWidgetModel"
}

**Additional Topics:** Battle Modes and Scenarios, Equipment and Consumables, Missions and Objectives

### comp7.gui.impl.lobby.weekly_quests_widget_presenter.WeeklyQuestsWidgetModel.setTotalQuestsCount

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, value)

**Attributes and Metadata (JSON):**

{
  "owner_class": "comp7.gui.impl.lobby.weekly_quests_widget_presenter.WeeklyQuestsWidgetModel"
}

**Additional Topics:** Battle Modes and Scenarios, Equipment and Consumables, Missions and Objectives

### comp7.gui.impl.lobby.weekly_quests_widget_presenter.WeeklyQuestsWidgetPresenter

- Type: class
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "attribute_count": 25, 
  "attribute_names": [
    "_WeeklyQuestsWidgetPresenter__comp7WeeklyQuestsCtrl", 
    "_WeeklyQuestsWidgetPresenter__eventsCache", 
    "_WeeklyQuestsWidgetPresenter__getQuestsState", 
    "_WeeklyQuestsWidgetPresenter__onGoToRewardsSelection", 
    "_WeeklyQuestsWidgetPresenter__onGoToWeeklyQuests", 
    "_WeeklyQuestsWidgetPresenter__onMarkAsViewed", 
    "_WeeklyQuestsWidgetPresenter__onPollServerTime", 
    "_WeeklyQuestsWidgetPresenter__onWeeklyQuestsUpdated", 
    "_WeeklyQuestsWidgetPresenter__setPrevQuestData", 
    "_WeeklyQuestsWidgetPresenter__updateQuestData", 
    "_abc_cache", 
    "_abc_negative_cache", 
    "_abc_negative_cache_version", 
    "_abc_registry", 
    "_finalize", 
    "_getEvents", 
    "_onLoading", 
    "_rawUpdate", 
    "_updateViewModel", 
    "createToolTipContent", 
    "viewModel"
  ], 
  "bases": [
    "gui.impl.lobby.user_missions.hangar_widget.tooltip_positioner.TooltipPositionerMixin", 
    "comp7.gui.impl.lobby.user_missions.hangar_widget.overlap_ctrl.Comp7OverlapCtrlMixin", 
    "gui.impl.pub.view_component.ViewComponent", 
    "gui.prb_control.entities.listener.IGlobalListener"
  ]
}

**Additional Topics:** Equipment and Consumables, Missions and Objectives

### comp7.gui.impl.lobby.weekly_quests_widget_presenter.WeeklyQuestsWidgetPresenter._WeeklyQuestsWidgetPresenter__getQuestsState

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "comp7.gui.impl.lobby.weekly_quests_widget_presenter.WeeklyQuestsWidgetPresenter"
}

**Additional Topics:** Equipment and Consumables, Missions and Objectives

### comp7.gui.impl.lobby.weekly_quests_widget_presenter.WeeklyQuestsWidgetPresenter._WeeklyQuestsWidgetPresenter__onGoToRewardsSelection

- Type: method
- Evidence Levels: CONFIRMED
- Signature: ()

**Attributes and Metadata (JSON):**

{
  "owner_class": "comp7.gui.impl.lobby.weekly_quests_widget_presenter.WeeklyQuestsWidgetPresenter"
}

**Additional Topics:** Equipment and Consumables, Missions and Objectives, Progression and Economy

### comp7.gui.impl.lobby.weekly_quests_widget_presenter.WeeklyQuestsWidgetPresenter._WeeklyQuestsWidgetPresenter__onGoToWeeklyQuests

- Type: method
- Evidence Levels: CONFIRMED
- Signature: ()

**Attributes and Metadata (JSON):**

{
  "owner_class": "comp7.gui.impl.lobby.weekly_quests_widget_presenter.WeeklyQuestsWidgetPresenter"
}

**Additional Topics:** Equipment and Consumables, Missions and Objectives

### comp7.gui.impl.lobby.weekly_quests_widget_presenter.WeeklyQuestsWidgetPresenter._WeeklyQuestsWidgetPresenter__onMarkAsViewed

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "comp7.gui.impl.lobby.weekly_quests_widget_presenter.WeeklyQuestsWidgetPresenter"
}

### comp7.gui.impl.lobby.weekly_quests_widget_presenter.WeeklyQuestsWidgetPresenter._WeeklyQuestsWidgetPresenter__onPollServerTime

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "comp7.gui.impl.lobby.weekly_quests_widget_presenter.WeeklyQuestsWidgetPresenter"
}

**Additional Topics:** Client-Server Communication, Equipment and Consumables, Missions and Objectives

### comp7.gui.impl.lobby.weekly_quests_widget_presenter.WeeklyQuestsWidgetPresenter._WeeklyQuestsWidgetPresenter__onWeeklyQuestsUpdated

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, _)

**Attributes and Metadata (JSON):**

{
  "owner_class": "comp7.gui.impl.lobby.weekly_quests_widget_presenter.WeeklyQuestsWidgetPresenter"
}

**Additional Topics:** Equipment and Consumables, Missions and Objectives

### comp7.gui.impl.lobby.weekly_quests_widget_presenter.WeeklyQuestsWidgetPresenter._WeeklyQuestsWidgetPresenter__setPrevQuestData

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (quest)

**Attributes and Metadata (JSON):**

{
  "owner_class": "comp7.gui.impl.lobby.weekly_quests_widget_presenter.WeeklyQuestsWidgetPresenter"
}

**Additional Topics:** Equipment and Consumables, Missions and Objectives

### comp7.gui.impl.lobby.weekly_quests_widget_presenter.WeeklyQuestsWidgetPresenter._WeeklyQuestsWidgetPresenter__updateQuestData

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, quest, questNumber)

**Attributes and Metadata (JSON):**

{
  "owner_class": "comp7.gui.impl.lobby.weekly_quests_widget_presenter.WeeklyQuestsWidgetPresenter"
}

**Additional Topics:** Equipment and Consumables, Missions and Objectives

### comp7.gui.impl.lobby.weekly_quests_widget_presenter.WeeklyQuestsWidgetPresenter._finalize

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "comp7.gui.impl.lobby.weekly_quests_widget_presenter.WeeklyQuestsWidgetPresenter"
}

**Additional Topics:** Equipment and Consumables, Missions and Objectives

### comp7.gui.impl.lobby.weekly_quests_widget_presenter.WeeklyQuestsWidgetPresenter._getEvents

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "comp7.gui.impl.lobby.weekly_quests_widget_presenter.WeeklyQuestsWidgetPresenter"
}

**Additional Topics:** Equipment and Consumables, Events and Handlers, Missions and Objectives

### comp7.gui.impl.lobby.weekly_quests_widget_presenter.WeeklyQuestsWidgetPresenter._onLoading

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, *args, **kwargs)

**Attributes and Metadata (JSON):**

{
  "owner_class": "comp7.gui.impl.lobby.weekly_quests_widget_presenter.WeeklyQuestsWidgetPresenter"
}

**Additional Topics:** Equipment and Consumables, Missions and Objectives

### comp7.gui.impl.lobby.weekly_quests_widget_presenter.WeeklyQuestsWidgetPresenter._rawUpdate

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "comp7.gui.impl.lobby.weekly_quests_widget_presenter.WeeklyQuestsWidgetPresenter"
}

**Additional Topics:** Equipment and Consumables, Missions and Objectives

### comp7.gui.impl.lobby.weekly_quests_widget_presenter.WeeklyQuestsWidgetPresenter._updateViewModel

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "comp7.gui.impl.lobby.weekly_quests_widget_presenter.WeeklyQuestsWidgetPresenter"
}

### comp7.gui.impl.lobby.weekly_quests_widget_presenter.WeeklyQuestsWidgetPresenter.createToolTipContent

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, event, contentID)

**Attributes and Metadata (JSON):**

{
  "owner_class": "comp7.gui.impl.lobby.weekly_quests_widget_presenter.WeeklyQuestsWidgetPresenter"
}

**Additional Topics:** Equipment and Consumables, Missions and Objectives

### comp7.gui.impl.lobby.weekly_quests_widget_presenter.WeeklyQuestsWidgetPresenter.viewModel

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "comp7.gui.impl.lobby.weekly_quests_widget_presenter.WeeklyQuestsWidgetPresenter"
}

### comp7.gui.impl.lobby.weekly_quests_widget_presenter.fillViewModelsArray

- Type: function
- Evidence Levels: CONFIRMED
- Signature: (viewModels, array)

**Attributes and Metadata (JSON):**

{
  "callable": true
}

### comp7.gui.impl.lobby.weekly_quests_widget_presenter.getComp7BonusPacker

- Type: function
- Evidence Levels: CONFIRMED
- Signature: ()

**Attributes and Metadata (JSON):**

{
  "callable": true
}

**Additional Topics:** Equipment and Consumables, Missions and Objectives

### comp7.gui.impl.lobby.weekly_quests_widget_presenter.getLastSeenQuestData

- Type: function
- Evidence Levels: CONFIRMED
- Signature: (questID)

**Attributes and Metadata (JSON):**

{
  "callable": true
}

**Additional Topics:** Equipment and Consumables, Missions and Objectives

### comp7.gui.impl.lobby.weekly_quests_widget_presenter.getServerUTCTime

- Type: function
- Evidence Levels: CONFIRMED
- Signature: ()

**Attributes and Metadata (JSON):**

{
  "callable": true
}

**Additional Topics:** Client-Server Communication, Equipment and Consumables, Missions and Objectives

### comp7.gui.impl.lobby.weekly_quests_widget_presenter.isWeeklyRewardClaimed

- Type: function
- Evidence Levels: CONFIRMED
- Signature: ()

**Attributes and Metadata (JSON):**

{
  "callable": true
}

**Additional Topics:** Equipment and Consumables, Missions and Objectives, Progression and Economy

### comp7.gui.impl.lobby.weekly_quests_widget_presenter.packQuestBonuses

- Type: function
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "callable": true
}

**Additional Topics:** Equipment and Consumables, Missions and Objectives

### comp7.gui.impl.lobby.weekly_quests_widget_presenter.setLastSeenQuestData

- Type: function
- Evidence Levels: CONFIRMED
- Signature: (questID, questData)

**Attributes and Metadata (JSON):**

{
  "callable": true
}

**Additional Topics:** Equipment and Consumables, Missions and Objectives

### comp7.gui.impl.lobby.weekly_quests_widget_presenter.showComp7MetaRootTab

- Type: function
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "callable": true
}

**Additional Topics:** Equipment and Consumables, Missions and Objectives

### comp7.gui.impl.lobby.weekly_quests_widget_presenter.showComp7WeeklyQuestsRewardsSelectionWindow

- Type: function
- Evidence Levels: CONFIRMED
- Signature: (category=)

**Attributes and Metadata (JSON):**

{
  "callable": true
}

## Relationships

- comp7.gui.impl.lobby.weekly_quests_widget_presenter.TooltipPositionerMixin - **INHERITS** -> __builtin__.object (Runtime class __bases__)
- comp7.gui.impl.lobby.weekly_quests_widget_presenter.TooltipPositionerMixin - **DECLARES_METHOD** -> comp7.gui.impl.lobby.weekly_quests_widget_presenter.TooltipPositionerMixin.createToolTip (Runtime class dictionary)
- comp7.gui.impl.lobby.weekly_quests_widget_presenter.TooltipPositionerMixin - **DECLARES_METHOD** -> comp7.gui.impl.lobby.weekly_quests_widget_presenter.TooltipPositionerMixin._TooltipPositionerMixin__onWindowPositionChanged (Runtime class dictionary)
- comp7.gui.impl.lobby.weekly_quests_widget_presenter.IGlobalListener - **INHERITS** -> gui.prb_control.entities.base.legacy.listener.ILegacyListener (Runtime class __bases__)
- comp7.gui.impl.lobby.weekly_quests_widget_presenter.IGlobalListener - **INHERITS** -> gui.prb_control.entities.base.unit.listener.IUnitListener (Runtime class __bases__)
- comp7.gui.impl.lobby.weekly_quests_widget_presenter.IGlobalListener - **INHERITS** -> gui.prb_control.entities.base.pre_queue.listener.IPreQueueListener (Runtime class __bases__)
- comp7.gui.impl.lobby.weekly_quests_widget_presenter.IGlobalListener - **INHERITS** -> gui.prb_control.entities.base.unit.listener.IStrongholdListener (Runtime class __bases__)
- comp7.gui.impl.lobby.weekly_quests_widget_presenter.IGlobalListener - **INHERITS** -> gui.prb_control.entities.base.listener.IPrbListener (Runtime class __bases__)
- comp7.gui.impl.lobby.weekly_quests_widget_presenter.IGlobalListener - **DECLARES_METHOD** -> comp7.gui.impl.lobby.weekly_quests_widget_presenter.IGlobalListener.startGlobalListening (Runtime class dictionary)
- comp7.gui.impl.lobby.weekly_quests_widget_presenter.IGlobalListener - **DECLARES_METHOD** -> comp7.gui.impl.lobby.weekly_quests_widget_presenter.IGlobalListener.stopGlobalListening (Runtime class dictionary)
- comp7.gui.impl.lobby.weekly_quests_widget_presenter.IGlobalListener - **DECLARES_METHOD** -> comp7.gui.impl.lobby.weekly_quests_widget_presenter.IGlobalListener.onPrbEntitySwitched (Runtime class dictionary)
- comp7.gui.impl.lobby.weekly_quests_widget_presenter.IGlobalListener - **DECLARES_METHOD** -> comp7.gui.impl.lobby.weekly_quests_widget_presenter.IGlobalListener.onPrbEntitySwitching (Runtime class dictionary)
- comp7.gui.impl.lobby.weekly_quests_widget_presenter.State - **INHERITS** -> enum.Enum (Runtime class __bases__)
- comp7.gui.impl.lobby.weekly_quests_widget_presenter.State - **DECLARES_METHOD** -> comp7.gui.impl.lobby.weekly_quests_widget_presenter.State._member_type_ (Runtime class dictionary)
- comp7.gui.impl.lobby.weekly_quests_widget_presenter.Comp7WeeklyQuestWidgetPacker - **INHERITS** -> comp7.gui.shared.missions.packers.events.Comp7WeeklyQuestPacker (Runtime class __bases__)
- comp7.gui.impl.lobby.weekly_quests_widget_presenter.Comp7WeeklyQuestWidgetPacker - **DECLARES_METHOD** -> comp7.gui.impl.lobby.weekly_quests_widget_presenter.Comp7WeeklyQuestWidgetPacker.pack (Runtime class dictionary)
- comp7.gui.impl.lobby.weekly_quests_widget_presenter.ViewComponent - **INHERITS** -> gui.impl.pub.view_impl.ViewImpl (Runtime class __bases__)
- comp7.gui.impl.lobby.weekly_quests_widget_presenter.ViewComponent - **DECLARES_METHOD** -> comp7.gui.impl.lobby.weekly_quests_widget_presenter.ViewComponent.setEnabled (Runtime class dictionary)
- comp7.gui.impl.lobby.weekly_quests_widget_presenter.ViewComponent - **DECLARES_METHOD** -> comp7.gui.impl.lobby.weekly_quests_widget_presenter.ViewComponent._ViewComponent__constructChildFromFactory (Runtime class dictionary)
- comp7.gui.impl.lobby.weekly_quests_widget_presenter.ViewComponent - **DECLARES_METHOD** -> comp7.gui.impl.lobby.weekly_quests_widget_presenter.ViewComponent._finalize (Runtime class dictionary)
- comp7.gui.impl.lobby.weekly_quests_widget_presenter.ViewComponent - **DECLARES_METHOD** -> comp7.gui.impl.lobby.weekly_quests_widget_presenter.ViewComponent._initChildren (Runtime class dictionary)
- comp7.gui.impl.lobby.weekly_quests_widget_presenter.ViewComponent - **DECLARES_METHOD** -> comp7.gui.impl.lobby.weekly_quests_widget_presenter.ViewComponent._prepareChild (Runtime class dictionary)
- comp7.gui.impl.lobby.weekly_quests_widget_presenter.ViewComponent - **DECLARES_PROPERTY** -> comp7.gui.impl.lobby.weekly_quests_widget_presenter.ViewComponent.dependencies (Runtime property descriptor)
- comp7.gui.impl.lobby.weekly_quests_widget_presenter.ViewComponent - **DECLARES_METHOD** -> comp7.gui.impl.lobby.weekly_quests_widget_presenter.ViewComponent.getChildByPosId (Runtime class dictionary)
- comp7.gui.impl.lobby.weekly_quests_widget_presenter.ViewComponent - **DECLARES_METHOD** -> comp7.gui.impl.lobby.weekly_quests_widget_presenter.ViewComponent._setChild (Runtime class dictionary)
- comp7.gui.impl.lobby.weekly_quests_widget_presenter.ViewComponent - **DECLARES_METHOD** -> comp7.gui.impl.lobby.weekly_quests_widget_presenter.ViewComponent._registerChild (Runtime class dictionary)
- comp7.gui.impl.lobby.weekly_quests_widget_presenter.ViewComponent - **DECLARES_METHOD** -> comp7.gui.impl.lobby.weekly_quests_widget_presenter.ViewComponent._constructChild (Runtime class dictionary)
- comp7.gui.impl.lobby.weekly_quests_widget_presenter.ViewComponent - **DECLARES_METHOD** -> comp7.gui.impl.lobby.weekly_quests_widget_presenter.ViewComponent.prepare (Runtime class dictionary)
- comp7.gui.impl.lobby.weekly_quests_widget_presenter.ViewComponent - **DECLARES_METHOD** -> comp7.gui.impl.lobby.weekly_quests_widget_presenter.ViewComponent._onLoading (Runtime class dictionary)
- comp7.gui.impl.lobby.weekly_quests_widget_presenter.ViewComponent - **DECLARES_METHOD** -> comp7.gui.impl.lobby.weekly_quests_widget_presenter.ViewComponent._prepareChildren (Runtime class dictionary)
- comp7.gui.impl.lobby.weekly_quests_widget_presenter.ViewComponent - **DECLARES_METHOD** -> comp7.gui.impl.lobby.weekly_quests_widget_presenter.ViewComponent._removeChildren (Runtime class dictionary)
- comp7.gui.impl.lobby.weekly_quests_widget_presenter.ViewComponent - **DECLARES_METHOD** -> comp7.gui.impl.lobby.weekly_quests_widget_presenter.ViewComponent._getChildComponents (Runtime class dictionary)
- comp7.gui.impl.lobby.weekly_quests_widget_presenter.ViewComponent - **DECLARES_METHOD** -> comp7.gui.impl.lobby.weekly_quests_widget_presenter.ViewComponent._unregisterChild (Runtime class dictionary)
- comp7.gui.impl.lobby.weekly_quests_widget_presenter.ViewComponent - **DECLARES_METHOD** -> comp7.gui.impl.lobby.weekly_quests_widget_presenter.ViewComponent._getRoot (Runtime class dictionary)
- comp7.gui.impl.lobby.weekly_quests_widget_presenter.ViewComponent - **DECLARES_PROPERTY** -> comp7.gui.impl.lobby.weekly_quests_widget_presenter.ViewComponent.dependents (Runtime property descriptor)
- comp7.gui.impl.lobby.weekly_quests_widget_presenter.ViewComponent - **DECLARES_METHOD** -> comp7.gui.impl.lobby.weekly_quests_widget_presenter.ViewComponent._getChild (Runtime class dictionary)
- comp7.gui.impl.lobby.weekly_quests_widget_presenter.ViewComponent - **DECLARES_METHOD** -> comp7.gui.impl.lobby.weekly_quests_widget_presenter.ViewComponent.isEnabled (Runtime class dictionary)
- comp7.gui.impl.lobby.weekly_quests_widget_presenter.ViewComponent - **DECLARES_METHOD** -> comp7.gui.impl.lobby.weekly_quests_widget_presenter.ViewComponent._ViewComponent__onChildEnabledChanged (Runtime class dictionary)
- comp7.gui.impl.lobby.weekly_quests_widget_presenter.WeeklyQuestsWidgetPresenter - **INHERITS** -> gui.impl.lobby.user_missions.hangar_widget.tooltip_positioner.TooltipPositionerMixin (Runtime class __bases__)
- comp7.gui.impl.lobby.weekly_quests_widget_presenter.WeeklyQuestsWidgetPresenter - **INHERITS** -> comp7.gui.impl.lobby.user_missions.hangar_widget.overlap_ctrl.Comp7OverlapCtrlMixin (Runtime class __bases__)
- comp7.gui.impl.lobby.weekly_quests_widget_presenter.WeeklyQuestsWidgetPresenter - **INHERITS** -> gui.impl.pub.view_component.ViewComponent (Runtime class __bases__)
- comp7.gui.impl.lobby.weekly_quests_widget_presenter.WeeklyQuestsWidgetPresenter - **INHERITS** -> gui.prb_control.entities.listener.IGlobalListener (Runtime class __bases__)
- comp7.gui.impl.lobby.weekly_quests_widget_presenter.WeeklyQuestsWidgetPresenter - **DECLARES_METHOD** -> comp7.gui.impl.lobby.weekly_quests_widget_presenter.WeeklyQuestsWidgetPresenter._WeeklyQuestsWidgetPresenter__onGoToRewardsSelection (Runtime class dictionary)
- comp7.gui.impl.lobby.weekly_quests_widget_presenter.WeeklyQuestsWidgetPresenter - **DECLARES_METHOD** -> comp7.gui.impl.lobby.weekly_quests_widget_presenter.WeeklyQuestsWidgetPresenter._finalize (Runtime class dictionary)
- comp7.gui.impl.lobby.weekly_quests_widget_presenter.WeeklyQuestsWidgetPresenter - **DECLARES_METHOD** -> comp7.gui.impl.lobby.weekly_quests_widget_presenter.WeeklyQuestsWidgetPresenter._WeeklyQuestsWidgetPresenter__onMarkAsViewed (Runtime class dictionary)
- comp7.gui.impl.lobby.weekly_quests_widget_presenter.WeeklyQuestsWidgetPresenter - **DECLARES_METHOD** -> comp7.gui.impl.lobby.weekly_quests_widget_presenter.WeeklyQuestsWidgetPresenter._rawUpdate (Runtime class dictionary)
- comp7.gui.impl.lobby.weekly_quests_widget_presenter.WeeklyQuestsWidgetPresenter - **DECLARES_METHOD** -> comp7.gui.impl.lobby.weekly_quests_widget_presenter.WeeklyQuestsWidgetPresenter._WeeklyQuestsWidgetPresenter__setPrevQuestData (Runtime class dictionary)
- comp7.gui.impl.lobby.weekly_quests_widget_presenter.WeeklyQuestsWidgetPresenter - **DECLARES_METHOD** -> comp7.gui.impl.lobby.weekly_quests_widget_presenter.WeeklyQuestsWidgetPresenter._getEvents (Runtime class dictionary)
- comp7.gui.impl.lobby.weekly_quests_widget_presenter.WeeklyQuestsWidgetPresenter - **DECLARES_METHOD** -> comp7.gui.impl.lobby.weekly_quests_widget_presenter.WeeklyQuestsWidgetPresenter._WeeklyQuestsWidgetPresenter__updateQuestData (Runtime class dictionary)
- comp7.gui.impl.lobby.weekly_quests_widget_presenter.WeeklyQuestsWidgetPresenter - **DECLARES_METHOD** -> comp7.gui.impl.lobby.weekly_quests_widget_presenter.WeeklyQuestsWidgetPresenter._onLoading (Runtime class dictionary)
- comp7.gui.impl.lobby.weekly_quests_widget_presenter.WeeklyQuestsWidgetPresenter - **DECLARES_METHOD** -> comp7.gui.impl.lobby.weekly_quests_widget_presenter.WeeklyQuestsWidgetPresenter._WeeklyQuestsWidgetPresenter__onPollServerTime (Runtime class dictionary)
- comp7.gui.impl.lobby.weekly_quests_widget_presenter.WeeklyQuestsWidgetPresenter - **DECLARES_METHOD** -> comp7.gui.impl.lobby.weekly_quests_widget_presenter.WeeklyQuestsWidgetPresenter.createToolTipContent (Runtime class dictionary)
- comp7.gui.impl.lobby.weekly_quests_widget_presenter.WeeklyQuestsWidgetPresenter - **DECLARES_PROPERTY** -> comp7.gui.impl.lobby.weekly_quests_widget_presenter.WeeklyQuestsWidgetPresenter.viewModel (Runtime property descriptor)
- comp7.gui.impl.lobby.weekly_quests_widget_presenter.WeeklyQuestsWidgetPresenter - **DECLARES_METHOD** -> comp7.gui.impl.lobby.weekly_quests_widget_presenter.WeeklyQuestsWidgetPresenter._WeeklyQuestsWidgetPresenter__onWeeklyQuestsUpdated (Runtime class dictionary)
- comp7.gui.impl.lobby.weekly_quests_widget_presenter.WeeklyQuestsWidgetPresenter - **DECLARES_METHOD** -> comp7.gui.impl.lobby.weekly_quests_widget_presenter.WeeklyQuestsWidgetPresenter._WeeklyQuestsWidgetPresenter__getQuestsState (Runtime class dictionary)
- comp7.gui.impl.lobby.weekly_quests_widget_presenter.WeeklyQuestsWidgetPresenter - **DECLARES_METHOD** -> comp7.gui.impl.lobby.weekly_quests_widget_presenter.WeeklyQuestsWidgetPresenter._WeeklyQuestsWidgetPresenter__onGoToWeeklyQuests (Runtime class dictionary)
- comp7.gui.impl.lobby.weekly_quests_widget_presenter.WeeklyQuestsWidgetPresenter - **DECLARES_METHOD** -> comp7.gui.impl.lobby.weekly_quests_widget_presenter.WeeklyQuestsWidgetPresenter._updateViewModel (Runtime class dictionary)
- comp7.gui.impl.lobby.weekly_quests_widget_presenter.Comp7OverlapCtrlMixin - **INHERITS** -> gui.impl.lobby.user_missions.hangar_widget.overlap_ctrl.OverlapCtrlMixin (Runtime class __bases__)
- comp7.gui.impl.lobby.weekly_quests_widget_presenter.Comp7OverlapCtrlMixin - **DECLARES_METHOD** -> comp7.gui.impl.lobby.weekly_quests_widget_presenter.Comp7OverlapCtrlMixin._onVisibleRouteChanged (Runtime class dictionary)
- comp7.gui.impl.lobby.weekly_quests_widget_presenter.IComp7WeeklyQuestsController - **INHERITS** -> skeletons.gui.game_control.IGameController (Runtime class __bases__)
- comp7.gui.impl.lobby.weekly_quests_widget_presenter.IComp7WeeklyQuestsController - **DECLARES_METHOD** -> comp7.gui.impl.lobby.weekly_quests_widget_presenter.IComp7WeeklyQuestsController.getQuests (Runtime class dictionary)
- comp7.gui.impl.lobby.weekly_quests_widget_presenter.WeeklyQuestWidgetTooltip - **INHERITS** -> gui.impl.pub.view_impl.ViewImpl (Runtime class __bases__)
- comp7.gui.impl.lobby.weekly_quests_widget_presenter.WeeklyQuestWidgetTooltip - **DECLARES_PROPERTY** -> comp7.gui.impl.lobby.weekly_quests_widget_presenter.WeeklyQuestWidgetTooltip.viewModel (Runtime property descriptor)
- comp7.gui.impl.lobby.weekly_quests_widget_presenter.WeeklyQuestWidgetTooltip - **DECLARES_METHOD** -> comp7.gui.impl.lobby.weekly_quests_widget_presenter.WeeklyQuestWidgetTooltip._onLoading (Runtime class dictionary)
- comp7.gui.impl.lobby.weekly_quests_widget_presenter.WeeklyQuestWidgetTooltip - **DECLARES_METHOD** -> comp7.gui.impl.lobby.weekly_quests_widget_presenter.WeeklyQuestWidgetTooltip._WeeklyQuestWidgetTooltip__updateModel (Runtime class dictionary)
- comp7.gui.impl.lobby.weekly_quests_widget_presenter.WeeklyQuestWidgetTooltip - **DECLARES_METHOD** -> comp7.gui.impl.lobby.weekly_quests_widget_presenter.WeeklyQuestWidgetTooltip._WeeklyQuestWidgetTooltip__getQuestsState (Runtime class dictionary)
- comp7.gui.impl.lobby.weekly_quests_widget_presenter.IEventsCache - **INHERITS** -> __builtin__.object (Runtime class __bases__)
- comp7.gui.impl.lobby.weekly_quests_widget_presenter.IEventsCache - **DECLARES_PROPERTY** -> comp7.gui.impl.lobby.weekly_quests_widget_presenter.IEventsCache.dailyQuests (Runtime property descriptor)
- comp7.gui.impl.lobby.weekly_quests_widget_presenter.IEventsCache - **DECLARES_METHOD** -> comp7.gui.impl.lobby.weekly_quests_widget_presenter.IEventsCache.getSquadXPFactor (Runtime class dictionary)
- comp7.gui.impl.lobby.weekly_quests_widget_presenter.IEventsCache - **DECLARES_METHOD** -> comp7.gui.impl.lobby.weekly_quests_widget_presenter.IEventsCache.getGroups (Runtime class dictionary)
- comp7.gui.impl.lobby.weekly_quests_widget_presenter.IEventsCache - **DECLARES_PROPERTY** -> comp7.gui.impl.lobby.weekly_quests_widget_presenter.IEventsCache.prefetcher (Runtime property descriptor)
- comp7.gui.impl.lobby.weekly_quests_widget_presenter.IEventsCache - **DECLARES_METHOD** -> comp7.gui.impl.lobby.weekly_quests_widget_presenter.IEventsCache.fini (Runtime class dictionary)
- comp7.gui.impl.lobby.weekly_quests_widget_presenter.IEventsCache - **DECLARES_METHOD** -> comp7.gui.impl.lobby.weekly_quests_widget_presenter.IEventsCache.getAnnouncedActions (Runtime class dictionary)
- comp7.gui.impl.lobby.weekly_quests_widget_presenter.IEventsCache - **DECLARES_METHOD** -> comp7.gui.impl.lobby.weekly_quests_widget_presenter.IEventsCache.getActiveQuests (Runtime class dictionary)
- comp7.gui.impl.lobby.weekly_quests_widget_presenter.IEventsCache - **DECLARES_METHOD** -> comp7.gui.impl.lobby.weekly_quests_widget_presenter.IEventsCache.getAllQuests (Runtime class dictionary)
- comp7.gui.impl.lobby.weekly_quests_widget_presenter.IEventsCache - **DECLARES_PROPERTY** -> comp7.gui.impl.lobby.weekly_quests_widget_presenter.IEventsCache.questsProgress (Runtime property descriptor)
- comp7.gui.impl.lobby.weekly_quests_widget_presenter.IEventsCache - **DECLARES_METHOD** -> comp7.gui.impl.lobby.weekly_quests_widget_presenter.IEventsCache.getCompensation (Runtime class dictionary)
- comp7.gui.impl.lobby.weekly_quests_widget_presenter.IEventsCache - **DECLARES_METHOD** -> comp7.gui.impl.lobby.weekly_quests_widget_presenter.IEventsCache.getQuestsByIDs (Runtime class dictionary)
- comp7.gui.impl.lobby.weekly_quests_widget_presenter.IEventsCache - **DECLARES_METHOD** -> comp7.gui.impl.lobby.weekly_quests_widget_presenter.IEventsCache.getLobbyHeaderTabCounter (Runtime class dictionary)
- comp7.gui.impl.lobby.weekly_quests_widget_presenter.IEventsCache - **DECLARES_METHOD** -> comp7.gui.impl.lobby.weekly_quests_widget_presenter.IEventsCache.isBalancedSquadEnabled (Runtime class dictionary)
- comp7.gui.impl.lobby.weekly_quests_widget_presenter.IEventsCache - **DECLARES_METHOD** -> comp7.gui.impl.lobby.weekly_quests_widget_presenter.IEventsCache.getBattleQuests (Runtime class dictionary)
- comp7.gui.impl.lobby.weekly_quests_widget_presenter.IEventsCache - **DECLARES_METHOD** -> comp7.gui.impl.lobby.weekly_quests_widget_presenter.IEventsCache.getQuestsByTokenRequirement (Runtime class dictionary)
- comp7.gui.impl.lobby.weekly_quests_widget_presenter.IEventsCache - **DECLARES_PROPERTY** -> comp7.gui.impl.lobby.weekly_quests_widget_presenter.IEventsCache.isStarted (Runtime property descriptor)
- comp7.gui.impl.lobby.weekly_quests_widget_presenter.IEventsCache - **DECLARES_METHOD** -> comp7.gui.impl.lobby.weekly_quests_widget_presenter.IEventsCache.getCurrentEvents (Runtime class dictionary)
- comp7.gui.impl.lobby.weekly_quests_widget_presenter.IEventsCache - **DECLARES_METHOD** -> comp7.gui.impl.lobby.weekly_quests_widget_presenter.IEventsCache.start (Runtime class dictionary)
- comp7.gui.impl.lobby.weekly_quests_widget_presenter.IEventsCache - **DECLARES_METHOD** -> comp7.gui.impl.lobby.weekly_quests_widget_presenter.IEventsCache.isSquadXpFactorsEnabled (Runtime class dictionary)
- comp7.gui.impl.lobby.weekly_quests_widget_presenter.IEventsCache - **DECLARES_METHOD** -> comp7.gui.impl.lobby.weekly_quests_widget_presenter.IEventsCache.getQuests (Runtime class dictionary)
- comp7.gui.impl.lobby.weekly_quests_widget_presenter.IEventsCache - **DECLARES_METHOD** -> comp7.gui.impl.lobby.weekly_quests_widget_presenter.IEventsCache.getPremiumQuests (Runtime class dictionary)
- comp7.gui.impl.lobby.weekly_quests_widget_presenter.IEventsCache - **DECLARES_METHOD** -> comp7.gui.impl.lobby.weekly_quests_widget_presenter.IEventsCache.getMotiveQuests (Runtime class dictionary)
- comp7.gui.impl.lobby.weekly_quests_widget_presenter.IEventsCache - **DECLARES_METHOD** -> comp7.gui.impl.lobby.weekly_quests_widget_presenter.IEventsCache.getDailyQuests (Runtime class dictionary)
- comp7.gui.impl.lobby.weekly_quests_widget_presenter.IEventsCache - **DECLARES_PROPERTY** -> comp7.gui.impl.lobby.weekly_quests_widget_presenter.IEventsCache.waitForSync (Runtime property descriptor)
- comp7.gui.impl.lobby.weekly_quests_widget_presenter.IEventsCache - **DECLARES_METHOD** -> comp7.gui.impl.lobby.weekly_quests_widget_presenter.IEventsCache.stop (Runtime class dictionary)
- comp7.gui.impl.lobby.weekly_quests_widget_presenter.IEventsCache - **DECLARES_METHOD** -> comp7.gui.impl.lobby.weekly_quests_widget_presenter.IEventsCache.getLockedPersonalMissions (Runtime class dictionary)
- comp7.gui.impl.lobby.weekly_quests_widget_presenter.IEventsCache - **DECLARES_METHOD** -> comp7.gui.impl.lobby.weekly_quests_widget_presenter.IEventsCache.getUngroupedBasicQuestByID (Runtime class dictionary)
- comp7.gui.impl.lobby.weekly_quests_widget_presenter.IEventsCache - **DECLARES_METHOD** -> comp7.gui.impl.lobby.weekly_quests_widget_presenter.IEventsCache.getActionEntities (Runtime class dictionary)
- comp7.gui.impl.lobby.weekly_quests_widget_presenter.IEventsCache - **DECLARES_METHOD** -> comp7.gui.impl.lobby.weekly_quests_widget_presenter.IEventsCache.getRankedQuests (Runtime class dictionary)
- comp7.gui.impl.lobby.weekly_quests_widget_presenter.IEventsCache - **DECLARES_METHOD** -> comp7.gui.impl.lobby.weekly_quests_widget_presenter.IEventsCache.init (Runtime class dictionary)
- comp7.gui.impl.lobby.weekly_quests_widget_presenter.IEventsCache - **DECLARES_METHOD** -> comp7.gui.impl.lobby.weekly_quests_widget_presenter.IEventsCache.getAllEvents (Runtime class dictionary)
- comp7.gui.impl.lobby.weekly_quests_widget_presenter.IEventsCache - **DECLARES_METHOD** -> comp7.gui.impl.lobby.weekly_quests_widget_presenter.IEventsCache.getWeeklyQuests (Runtime class dictionary)
- comp7.gui.impl.lobby.weekly_quests_widget_presenter.IEventsCache - **DECLARES_METHOD** -> comp7.gui.impl.lobby.weekly_quests_widget_presenter.IEventsCache.clear (Runtime class dictionary)
- comp7.gui.impl.lobby.weekly_quests_widget_presenter.IEventsCache - **DECLARES_METHOD** -> comp7.gui.impl.lobby.weekly_quests_widget_presenter.IEventsCache.getHiddenQuests (Runtime class dictionary)
- comp7.gui.impl.lobby.weekly_quests_widget_presenter.IEventsCache - **DECLARES_METHOD** -> comp7.gui.impl.lobby.weekly_quests_widget_presenter.IEventsCache.getQuestByID (Runtime class dictionary)
- comp7.gui.impl.lobby.weekly_quests_widget_presenter.IEventsCache - **DECLARES_METHOD** -> comp7.gui.impl.lobby.weekly_quests_widget_presenter.IEventsCache.getAffectedAction (Runtime class dictionary)
- comp7.gui.impl.lobby.weekly_quests_widget_presenter.IEventsCache - **DECLARES_METHOD** -> comp7.gui.impl.lobby.weekly_quests_widget_presenter.IEventsCache.getSquadBonusLevelDistance (Runtime class dictionary)
- comp7.gui.impl.lobby.weekly_quests_widget_presenter.IEventsCache - **DECLARES_METHOD** -> comp7.gui.impl.lobby.weekly_quests_widget_presenter.IEventsCache.getProgressiveReward (Runtime class dictionary)
- comp7.gui.impl.lobby.weekly_quests_widget_presenter.IEventsCache - **DECLARES_METHOD** -> comp7.gui.impl.lobby.weekly_quests_widget_presenter.IEventsCache.getRentAction (Runtime class dictionary)
- comp7.gui.impl.lobby.weekly_quests_widget_presenter.IEventsCache - **DECLARES_METHOD** -> comp7.gui.impl.lobby.weekly_quests_widget_presenter.IEventsCache.getEvents (Runtime class dictionary)
- comp7.gui.impl.lobby.weekly_quests_widget_presenter.IEventsCache - **DECLARES_METHOD** -> comp7.gui.impl.lobby.weekly_quests_widget_presenter.IEventsCache.getEconomicsAction (Runtime class dictionary)
- comp7.gui.impl.lobby.weekly_quests_widget_presenter.IEventsCache - **DECLARES_METHOD** -> comp7.gui.impl.lobby.weekly_quests_widget_presenter.IEventsCache.getLockedQuestTypes (Runtime class dictionary)
- comp7.gui.impl.lobby.weekly_quests_widget_presenter.IEventsCache - **DECLARES_METHOD** -> comp7.gui.impl.lobby.weekly_quests_widget_presenter.IEventsCache.hasQuestDelayedRewards (Runtime class dictionary)
- comp7.gui.impl.lobby.weekly_quests_widget_presenter.IEventsCache - **DECLARES_METHOD** -> comp7.gui.impl.lobby.weekly_quests_widget_presenter.IEventsCache.getActions (Runtime class dictionary)
- comp7.gui.impl.lobby.weekly_quests_widget_presenter.IEventsCache - **DECLARES_METHOD** -> comp7.gui.impl.lobby.weekly_quests_widget_presenter.IEventsCache.getSquadZeroBonuses (Runtime class dictionary)
- comp7.gui.impl.lobby.weekly_quests_widget_presenter.IEventsCache - **DECLARES_METHOD** -> comp7.gui.impl.lobby.weekly_quests_widget_presenter.IEventsCache.getBalancedSquadBounds (Runtime class dictionary)
- comp7.gui.impl.lobby.weekly_quests_widget_presenter.IEventsCache - **DECLARES_METHOD** -> comp7.gui.impl.lobby.weekly_quests_widget_presenter.IEventsCache.update (Runtime class dictionary)
- comp7.gui.impl.lobby.weekly_quests_widget_presenter.IEventsCache - **DECLARES_METHOD** -> comp7.gui.impl.lobby.weekly_quests_widget_presenter.IEventsCache.getAdvisableQuests (Runtime class dictionary)
- comp7.gui.impl.lobby.weekly_quests_widget_presenter.IEventsCache - **DECLARES_METHOD** -> comp7.gui.impl.lobby.weekly_quests_widget_presenter.IEventsCache.getPersonalMissions (Runtime class dictionary)
- comp7.gui.impl.lobby.weekly_quests_widget_presenter.IEventsCache - **DECLARES_METHOD** -> comp7.gui.impl.lobby.weekly_quests_widget_presenter.IEventsCache.getQuestsByTokenBonus (Runtime class dictionary)
- comp7.gui.impl.lobby.weekly_quests_widget_presenter.IEventsCache - **DECLARES_METHOD** -> comp7.gui.impl.lobby.weekly_quests_widget_presenter.IEventsCache.getItemAction (Runtime class dictionary)
- comp7.gui.impl.lobby.weekly_quests_widget_presenter.IEventsCache - **DECLARES_METHOD** -> comp7.gui.impl.lobby.weekly_quests_widget_presenter.IEventsCache.getBoosterAction (Runtime class dictionary)
- comp7.gui.impl.lobby.weekly_quests_widget_presenter.IEventsCache - **DECLARES_METHOD** -> comp7.gui.impl.lobby.weekly_quests_widget_presenter.IEventsCache.getDailyEpicQuest (Runtime class dictionary)
- comp7.gui.impl.lobby.weekly_quests_widget_presenter.IEventsCache - **DECLARES_METHOD** -> comp7.gui.impl.lobby.weekly_quests_widget_presenter.IEventsCache.getSquadPenaltyLevelDistance (Runtime class dictionary)
- comp7.gui.impl.lobby.weekly_quests_widget_presenter.IEventsCache - **DECLARES_METHOD** -> comp7.gui.impl.lobby.weekly_quests_widget_presenter.IEventsCache.getQuestsDossierBonuses (Runtime class dictionary)
- comp7.gui.impl.lobby.weekly_quests_widget_presenter.IEventsCache - **DECLARES_METHOD** -> comp7.gui.impl.lobby.weekly_quests_widget_presenter.IEventsCache.getFutureEvents (Runtime class dictionary)
- comp7.gui.impl.lobby.weekly_quests_widget_presenter.WeeklyQuestsWidgetModel - **INHERITS** -> frameworks.wulf.view.view_model.ViewModel (Runtime class __bases__)
- comp7.gui.impl.lobby.weekly_quests_widget_presenter.WeeklyQuestsWidgetModel - **DECLARES_METHOD** -> comp7.gui.impl.lobby.weekly_quests_widget_presenter.WeeklyQuestsWidgetModel.getState (Runtime class dictionary)
- comp7.gui.impl.lobby.weekly_quests_widget_presenter.WeeklyQuestsWidgetModel - **DECLARES_METHOD** -> comp7.gui.impl.lobby.weekly_quests_widget_presenter.WeeklyQuestsWidgetModel.getLeftToNewQuestsTimestamp (Runtime class dictionary)
- comp7.gui.impl.lobby.weekly_quests_widget_presenter.WeeklyQuestsWidgetModel - **DECLARES_METHOD** -> comp7.gui.impl.lobby.weekly_quests_widget_presenter.WeeklyQuestsWidgetModel.getTotalQuestsCount (Runtime class dictionary)
- comp7.gui.impl.lobby.weekly_quests_widget_presenter.WeeklyQuestsWidgetModel - **DECLARES_METHOD** -> comp7.gui.impl.lobby.weekly_quests_widget_presenter.WeeklyQuestsWidgetModel.setTotalQuestsCount (Runtime class dictionary)
- comp7.gui.impl.lobby.weekly_quests_widget_presenter.WeeklyQuestsWidgetModel - **DECLARES_METHOD** -> comp7.gui.impl.lobby.weekly_quests_widget_presenter.WeeklyQuestsWidgetModel.getQuestsCompleted (Runtime class dictionary)
- comp7.gui.impl.lobby.weekly_quests_widget_presenter.WeeklyQuestsWidgetModel - **DECLARES_METHOD** -> comp7.gui.impl.lobby.weekly_quests_widget_presenter.WeeklyQuestsWidgetModel.setQuestsCompleted (Runtime class dictionary)
- comp7.gui.impl.lobby.weekly_quests_widget_presenter.WeeklyQuestsWidgetModel - **DECLARES_METHOD** -> comp7.gui.impl.lobby.weekly_quests_widget_presenter.WeeklyQuestsWidgetModel.setQuests (Runtime class dictionary)
- comp7.gui.impl.lobby.weekly_quests_widget_presenter.WeeklyQuestsWidgetModel - **DECLARES_METHOD** -> comp7.gui.impl.lobby.weekly_quests_widget_presenter.WeeklyQuestsWidgetModel.getServerTimestamp (Runtime class dictionary)
- comp7.gui.impl.lobby.weekly_quests_widget_presenter.WeeklyQuestsWidgetModel - **DECLARES_METHOD** -> comp7.gui.impl.lobby.weekly_quests_widget_presenter.WeeklyQuestsWidgetModel.setState (Runtime class dictionary)
- comp7.gui.impl.lobby.weekly_quests_widget_presenter.WeeklyQuestsWidgetModel - **DECLARES_METHOD** -> comp7.gui.impl.lobby.weekly_quests_widget_presenter.WeeklyQuestsWidgetModel.setServerTimestamp (Runtime class dictionary)
- comp7.gui.impl.lobby.weekly_quests_widget_presenter.WeeklyQuestsWidgetModel - **DECLARES_METHOD** -> comp7.gui.impl.lobby.weekly_quests_widget_presenter.WeeklyQuestsWidgetModel.getQuestsType (Runtime class dictionary)
- comp7.gui.impl.lobby.weekly_quests_widget_presenter.WeeklyQuestsWidgetModel - **DECLARES_METHOD** -> comp7.gui.impl.lobby.weekly_quests_widget_presenter.WeeklyQuestsWidgetModel._initialize (Runtime class dictionary)
- comp7.gui.impl.lobby.weekly_quests_widget_presenter.WeeklyQuestsWidgetModel - **DECLARES_METHOD** -> comp7.gui.impl.lobby.weekly_quests_widget_presenter.WeeklyQuestsWidgetModel.getQuests (Runtime class dictionary)
- comp7.gui.impl.lobby.weekly_quests_widget_presenter.WeeklyQuestsWidgetModel - **DECLARES_METHOD** -> comp7.gui.impl.lobby.weekly_quests_widget_presenter.WeeklyQuestsWidgetModel.setLeftToNewQuestsTimestamp (Runtime class dictionary)
- comp7.gui.impl.lobby.weekly_quests_widget_presenter.ExtendedTextTooltip - **INHERITS** -> gui.impl.pub.view_impl.ViewImpl (Runtime class __bases__)
- comp7.gui.impl.lobby.weekly_quests_widget_presenter.ExtendedTextTooltip - **DECLARES_PROPERTY** -> comp7.gui.impl.lobby.weekly_quests_widget_presenter.ExtendedTextTooltip.viewModel (Runtime property descriptor)
- comp7.gui.impl.lobby.weekly_quests_widget_presenter.ExtendedTextTooltip - **DECLARES_METHOD** -> comp7.gui.impl.lobby.weekly_quests_widget_presenter.ExtendedTextTooltip._onLoading (Runtime class dictionary)
- comp7.gui.impl.lobby.weekly_quests_widget_presenter - **IMPORTS** -> helpers.dependency (Runtime module namespace reference)
- comp7.gui.impl.lobby.weekly_quests_widget_presenter.MetaRootViews - **INHERITS** -> enum.IntEnum (Runtime class __bases__)
- comp7.gui.impl.lobby.weekly_quests_widget_presenter.MetaRootViews - **DECLARES_METHOD** -> comp7.gui.impl.lobby.weekly_quests_widget_presenter.MetaRootViews._member_type_ (Runtime class dictionary)
- comp7.gui.impl.lobby.weekly_quests_widget_presenter - **IMPORTS** -> typing (Runtime module namespace reference)
- comp7.gui.impl.lobby.weekly_quests_widget_presenter.Array - **INHERITS** -> typing.Iterable (Runtime class __bases__)
- comp7.gui.impl.lobby.weekly_quests_widget_presenter.Array - **DECLARES_METHOD** -> comp7.gui.impl.lobby.weekly_quests_widget_presenter.Array.invalidate (Runtime class dictionary)
- comp7.gui.impl.lobby.weekly_quests_widget_presenter.Array - **DECLARES_METHOD** -> comp7.gui.impl.lobby.weekly_quests_widget_presenter.Array.addMap (Runtime class dictionary)
- comp7.gui.impl.lobby.weekly_quests_widget_presenter.Array - **DECLARES_METHOD** -> comp7.gui.impl.lobby.weekly_quests_widget_presenter.Array.addReal (Runtime class dictionary)
- comp7.gui.impl.lobby.weekly_quests_widget_presenter.Array - **DECLARES_METHOD** -> comp7.gui.impl.lobby.weekly_quests_widget_presenter.Array.addResource (Runtime class dictionary)
- comp7.gui.impl.lobby.weekly_quests_widget_presenter.Array - **DECLARES_METHOD** -> comp7.gui.impl.lobby.weekly_quests_widget_presenter.Array.setBool (Runtime class dictionary)
- comp7.gui.impl.lobby.weekly_quests_widget_presenter.Array - **DECLARES_METHOD** -> comp7.gui.impl.lobby.weekly_quests_widget_presenter.Array.addBool (Runtime class dictionary)
- comp7.gui.impl.lobby.weekly_quests_widget_presenter.Array - **DECLARES_METHOD** -> comp7.gui.impl.lobby.weekly_quests_widget_presenter.Array.addViewModel (Runtime class dictionary)
- comp7.gui.impl.lobby.weekly_quests_widget_presenter.Array - **DECLARES_METHOD** -> comp7.gui.impl.lobby.weekly_quests_widget_presenter.Array.addArray (Runtime class dictionary)
- comp7.gui.impl.lobby.weekly_quests_widget_presenter.Array - **DECLARES_METHOD** -> comp7.gui.impl.lobby.weekly_quests_widget_presenter.Array.setReal (Runtime class dictionary)
- comp7.gui.impl.lobby.weekly_quests_widget_presenter.Array - **DECLARES_METHOD** -> comp7.gui.impl.lobby.weekly_quests_widget_presenter.Array.setMap (Runtime class dictionary)
- comp7.gui.impl.lobby.weekly_quests_widget_presenter.Array - **DECLARES_METHOD** -> comp7.gui.impl.lobby.weekly_quests_widget_presenter.Array.setString (Runtime class dictionary)
- comp7.gui.impl.lobby.weekly_quests_widget_presenter.Array - **DECLARES_METHOD** -> comp7.gui.impl.lobby.weekly_quests_widget_presenter.Array.setViewModel (Runtime class dictionary)
- comp7.gui.impl.lobby.weekly_quests_widget_presenter.Array - **DECLARES_METHOD** -> comp7.gui.impl.lobby.weekly_quests_widget_presenter.Array.addString (Runtime class dictionary)
- comp7.gui.impl.lobby.weekly_quests_widget_presenter.Array - **DECLARES_METHOD** -> comp7.gui.impl.lobby.weekly_quests_widget_presenter.Array.addNumber (Runtime class dictionary)
- comp7.gui.impl.lobby.weekly_quests_widget_presenter.Array - **DECLARES_METHOD** -> comp7.gui.impl.lobby.weekly_quests_widget_presenter.Array.setResource (Runtime class dictionary)
- comp7.gui.impl.lobby.weekly_quests_widget_presenter.Array - **DECLARES_METHOD** -> comp7.gui.impl.lobby.weekly_quests_widget_presenter.Array.setNumber (Runtime class dictionary)
- comp7.gui.impl.lobby.weekly_quests_widget_presenter.Array - **DECLARES_METHOD** -> comp7.gui.impl.lobby.weekly_quests_widget_presenter.Array.transaction (Runtime class dictionary)
- comp7.gui.impl.lobby.weekly_quests_widget_presenter.Array - **DECLARES_METHOD** -> comp7.gui.impl.lobby.weekly_quests_widget_presenter.Array.removeValues (Runtime class dictionary)
- comp7.gui.impl.lobby.weekly_quests_widget_presenter.Array - **DECLARES_METHOD** -> comp7.gui.impl.lobby.weekly_quests_widget_presenter.Array.clear (Runtime class dictionary)
- comp7.gui.impl.lobby.weekly_quests_widget_presenter.Array - **DECLARES_METHOD** -> comp7.gui.impl.lobby.weekly_quests_widget_presenter.Array.remove (Runtime class dictionary)
- comp7.gui.impl.lobby.weekly_quests_widget_presenter.Array - **DECLARES_METHOD** -> comp7.gui.impl.lobby.weekly_quests_widget_presenter.Array.getValue (Runtime class dictionary)
- comp7.gui.impl.lobby.weekly_quests_widget_presenter.Array - **DECLARES_METHOD** -> comp7.gui.impl.lobby.weekly_quests_widget_presenter.Array._gorg (Runtime class dictionary)
- comp7.gui.impl.lobby.weekly_quests_widget_presenter.Array - **DECLARES_METHOD** -> comp7.gui.impl.lobby.weekly_quests_widget_presenter.Array.setArray (Runtime class dictionary)
- comp7.gui.impl.lobby.weekly_quests_widget_presenter.Array - **DECLARES_METHOD** -> comp7.gui.impl.lobby.weekly_quests_widget_presenter.Array.reserve (Runtime class dictionary)