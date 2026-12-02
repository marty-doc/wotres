# gui.impl.lobby.user_missions.hub.tabs.basic.daily_section.presenters.base_block_presenter

- **Source:** REPL
- **Source Status:** CONFIRMED
- **Topic:** User Interface
- **Identifier:** REPL://module/gui.impl.lobby.user_missions.hub.tabs.basic.daily_section.presenters.base_block_presenter
- **Objects:** 141
- **Updated:** 2026-12-02 11:13:53

## Objects

### gui.impl.lobby.user_missions.hub.tabs.basic.daily_section.presenters.base_block_presenter

- Type: module
- Evidence Levels: CONFIRMED

**Representation:**

scripts/client/gui/impl/lobby/user_missions/hub/tabs/basic/daily_section/presenters/base_block_presenter.pyc

**Attributes and Metadata (JSON):**

{
  "attribute_count": 22, 
  "attribute_names": [
    "AdditionalRewardsTooltip", 
    "BackportTooltipWindow", 
    "BaseBlockPresenter", 
    "EVENT_BUS_SCOPE", 
    "ExtendedTextTooltip", 
    "IEventsCache", 
    "IGameSessionController", 
    "R", 
    "TViewModel", 
    "TabId", 
    "TooltipData", 
    "UpdateChildrenMixin", 
    "UserMissionsEvent", 
    "ViewComponent", 
    "absolute_import", 
    "dependency"
  ]
}

**Additional Topics:** Equipment and Consumables, Missions and Objectives, Resources and Configuration, XML and Game Configuration

### gui.impl.lobby.user_missions.hub.tabs.basic.daily_section.presenters.base_block_presenter.AdditionalRewardsTooltip

- Type: class
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "attribute_count": 15, 
  "attribute_names": [
    "_abc_cache", 
    "_abc_negative_cache", 
    "_abc_negative_cache_version", 
    "_abc_registry", 
    "_fillBonusesArray", 
    "_getHeader", 
    "_getHeaderCount", 
    "_getHeaderWithCount", 
    "_onLoading", 
    "viewModel"
  ], 
  "bases": [
    "gui.impl.pub.view_impl.ViewImpl"
  ]
}

**Additional Topics:** Equipment and Consumables, Missions and Objectives, Progression and Economy, Resources and Configuration

### gui.impl.lobby.user_missions.hub.tabs.basic.daily_section.presenters.base_block_presenter.AdditionalRewardsTooltip._fillBonusesArray

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (bonusModels, array)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.user_missions.hub.tabs.basic.daily_section.presenters.base_block_presenter.AdditionalRewardsTooltip"
}

**Additional Topics:** Equipment and Consumables, Missions and Objectives, Progression and Economy, Resources and Configuration

### gui.impl.lobby.user_missions.hub.tabs.basic.daily_section.presenters.base_block_presenter.AdditionalRewardsTooltip._getHeader

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (cls)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.user_missions.hub.tabs.basic.daily_section.presenters.base_block_presenter.AdditionalRewardsTooltip"
}

**Additional Topics:** Equipment and Consumables, Missions and Objectives, Progression and Economy, Resources and Configuration

### gui.impl.lobby.user_missions.hub.tabs.basic.daily_section.presenters.base_block_presenter.AdditionalRewardsTooltip._getHeaderCount

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (cls)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.user_missions.hub.tabs.basic.daily_section.presenters.base_block_presenter.AdditionalRewardsTooltip"
}

**Additional Topics:** Equipment and Consumables, Missions and Objectives, Progression and Economy, Resources and Configuration

### gui.impl.lobby.user_missions.hub.tabs.basic.daily_section.presenters.base_block_presenter.AdditionalRewardsTooltip._getHeaderWithCount

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (cls)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.user_missions.hub.tabs.basic.daily_section.presenters.base_block_presenter.AdditionalRewardsTooltip"
}

**Additional Topics:** Equipment and Consumables, Missions and Objectives, Progression and Economy, Resources and Configuration

### gui.impl.lobby.user_missions.hub.tabs.basic.daily_section.presenters.base_block_presenter.AdditionalRewardsTooltip._onLoading

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.user_missions.hub.tabs.basic.daily_section.presenters.base_block_presenter.AdditionalRewardsTooltip"
}

**Additional Topics:** Equipment and Consumables, Missions and Objectives, Progression and Economy, Resources and Configuration

### gui.impl.lobby.user_missions.hub.tabs.basic.daily_section.presenters.base_block_presenter.AdditionalRewardsTooltip.viewModel

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.impl.lobby.user_missions.hub.tabs.basic.daily_section.presenters.base_block_presenter.AdditionalRewardsTooltip"
}

**Additional Topics:** Battle Modes and Scenarios, Equipment and Consumables, Missions and Objectives, Progression and Economy

### gui.impl.lobby.user_missions.hub.tabs.basic.daily_section.presenters.base_block_presenter.BackportTooltipWindow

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

**Additional Topics:** Equipment and Consumables, Missions and Objectives, Resources and Configuration, XML and Game Configuration

### gui.impl.lobby.user_missions.hub.tabs.basic.daily_section.presenters.base_block_presenter.BaseBlockPresenter

- Type: class
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "attribute_count": 23, 
  "attribute_names": [
    "_BaseBlockPresenter__onTabChange", 
    "_abc_cache", 
    "_abc_negative_cache", 
    "_abc_negative_cache_version", 
    "_abc_registry", 
    "_finalize", 
    "_getCallbacks", 
    "_getEvents", 
    "_getListeners", 
    "_getTooltipData", 
    "_markQuestsAsVisited", 
    "_onLeaveTab", 
    "_onLoaded", 
    "_onSyncCompleted", 
    "createToolTip", 
    "createToolTipContent", 
    "eventsCache", 
    "gameSession", 
    "isInRequiredTab"
  ], 
  "bases": [
    "gui.impl.lobby.user_missions.hub.update_children_mixin.UpdateChildrenMixin", 
    "gui.impl.pub.view_component.ViewComponent"
  ]
}

**Additional Topics:** Equipment and Consumables, Missions and Objectives, Resources and Configuration, XML and Game Configuration

### gui.impl.lobby.user_missions.hub.tabs.basic.daily_section.presenters.base_block_presenter.BaseBlockPresenter._BaseBlockPresenter__onTabChange

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, ume)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.user_missions.hub.tabs.basic.daily_section.presenters.base_block_presenter.BaseBlockPresenter"
}

**Additional Topics:** Equipment and Consumables, Missions and Objectives, Resources and Configuration, XML and Game Configuration

### gui.impl.lobby.user_missions.hub.tabs.basic.daily_section.presenters.base_block_presenter.BaseBlockPresenter._finalize

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.user_missions.hub.tabs.basic.daily_section.presenters.base_block_presenter.BaseBlockPresenter"
}

**Additional Topics:** Equipment and Consumables, Missions and Objectives, Resources and Configuration, XML and Game Configuration

### gui.impl.lobby.user_missions.hub.tabs.basic.daily_section.presenters.base_block_presenter.BaseBlockPresenter._getCallbacks

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.user_missions.hub.tabs.basic.daily_section.presenters.base_block_presenter.BaseBlockPresenter"
}

**Additional Topics:** Client-Server Communication, Equipment and Consumables, Events and Handlers, Missions and Objectives

### gui.impl.lobby.user_missions.hub.tabs.basic.daily_section.presenters.base_block_presenter.BaseBlockPresenter._getEvents

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.user_missions.hub.tabs.basic.daily_section.presenters.base_block_presenter.BaseBlockPresenter"
}

**Additional Topics:** Equipment and Consumables, Events and Handlers, Missions and Objectives, Resources and Configuration

### gui.impl.lobby.user_missions.hub.tabs.basic.daily_section.presenters.base_block_presenter.BaseBlockPresenter._getListeners

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.user_missions.hub.tabs.basic.daily_section.presenters.base_block_presenter.BaseBlockPresenter"
}

**Additional Topics:** Equipment and Consumables, Events and Handlers, Missions and Objectives, Resources and Configuration

### gui.impl.lobby.user_missions.hub.tabs.basic.daily_section.presenters.base_block_presenter.BaseBlockPresenter._getTooltipData

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, event)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.user_missions.hub.tabs.basic.daily_section.presenters.base_block_presenter.BaseBlockPresenter"
}

**Additional Topics:** Equipment and Consumables, Missions and Objectives, Resources and Configuration, XML and Game Configuration

### gui.impl.lobby.user_missions.hub.tabs.basic.daily_section.presenters.base_block_presenter.BaseBlockPresenter._markQuestsAsVisited

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.user_missions.hub.tabs.basic.daily_section.presenters.base_block_presenter.BaseBlockPresenter"
}

**Additional Topics:** Missions and Objectives, Equipment and Consumables, Resources and Configuration, XML and Game Configuration

### gui.impl.lobby.user_missions.hub.tabs.basic.daily_section.presenters.base_block_presenter.BaseBlockPresenter._onLeaveTab

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.user_missions.hub.tabs.basic.daily_section.presenters.base_block_presenter.BaseBlockPresenter"
}

**Additional Topics:** Equipment and Consumables, Missions and Objectives, Resources and Configuration, XML and Game Configuration

### gui.impl.lobby.user_missions.hub.tabs.basic.daily_section.presenters.base_block_presenter.BaseBlockPresenter._onLoaded

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, *_, **__)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.user_missions.hub.tabs.basic.daily_section.presenters.base_block_presenter.BaseBlockPresenter"
}

**Additional Topics:** Equipment and Consumables, Missions and Objectives, Resources and Configuration, XML and Game Configuration

### gui.impl.lobby.user_missions.hub.tabs.basic.daily_section.presenters.base_block_presenter.BaseBlockPresenter._onSyncCompleted

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, *_)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.user_missions.hub.tabs.basic.daily_section.presenters.base_block_presenter.BaseBlockPresenter"
}

**Additional Topics:** Client-Server Communication, Equipment and Consumables, Missions and Objectives, Resources and Configuration

### gui.impl.lobby.user_missions.hub.tabs.basic.daily_section.presenters.base_block_presenter.BaseBlockPresenter.createToolTip

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, event)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.user_missions.hub.tabs.basic.daily_section.presenters.base_block_presenter.BaseBlockPresenter"
}

**Additional Topics:** Equipment and Consumables, Missions and Objectives, Resources and Configuration, XML and Game Configuration

### gui.impl.lobby.user_missions.hub.tabs.basic.daily_section.presenters.base_block_presenter.BaseBlockPresenter.createToolTipContent

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, event, contentID)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.user_missions.hub.tabs.basic.daily_section.presenters.base_block_presenter.BaseBlockPresenter"
}

**Additional Topics:** Equipment and Consumables, Missions and Objectives, Resources and Configuration, XML and Game Configuration

### gui.impl.lobby.user_missions.hub.tabs.basic.daily_section.presenters.base_block_presenter.BaseBlockPresenter.isInRequiredTab

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.impl.lobby.user_missions.hub.tabs.basic.daily_section.presenters.base_block_presenter.BaseBlockPresenter"
}

**Additional Topics:** Equipment and Consumables, Missions and Objectives, Resources and Configuration, XML and Game Configuration

### gui.impl.lobby.user_missions.hub.tabs.basic.daily_section.presenters.base_block_presenter.EVENT_BUS_SCOPE

- Type: class
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "attribute_count": 11, 
  "attribute_names": [
    "ALL", 
    "BATTLE", 
    "DEFAULT", 
    "GLOBAL", 
    "LOBBY", 
    "STATS", 
    "STRONGHOLD"
  ], 
  "bases": [
    "__builtin__.object"
  ]
}

**Additional Topics:** Equipment and Consumables, Events and Handlers, Missions and Objectives, Resources and Configuration

### gui.impl.lobby.user_missions.hub.tabs.basic.daily_section.presenters.base_block_presenter.ExtendedTextTooltip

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

**Additional Topics:** Equipment and Consumables, Localization and Text, Missions and Objectives, Resources and Configuration

### gui.impl.lobby.user_missions.hub.tabs.basic.daily_section.presenters.base_block_presenter.ExtendedTextTooltip._onLoading

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, *args, **kwargs)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.user_missions.hub.tabs.basic.daily_section.presenters.base_block_presenter.ExtendedTextTooltip"
}

**Additional Topics:** Equipment and Consumables, Localization and Text, Missions and Objectives, Resources and Configuration

### gui.impl.lobby.user_missions.hub.tabs.basic.daily_section.presenters.base_block_presenter.ExtendedTextTooltip.viewModel

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.impl.lobby.user_missions.hub.tabs.basic.daily_section.presenters.base_block_presenter.ExtendedTextTooltip"
}

**Additional Topics:** Battle Modes and Scenarios, Equipment and Consumables, Localization and Text, Missions and Objectives

### gui.impl.lobby.user_missions.hub.tabs.basic.daily_section.presenters.base_block_presenter.IEventsCache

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

**Additional Topics:** Equipment and Consumables, Events and Handlers, Missions and Objectives, Resources and Configuration

### gui.impl.lobby.user_missions.hub.tabs.basic.daily_section.presenters.base_block_presenter.IEventsCache.clear

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.user_missions.hub.tabs.basic.daily_section.presenters.base_block_presenter.IEventsCache"
}

**Additional Topics:** Equipment and Consumables, Events and Handlers, Missions and Objectives, Resources and Configuration

### gui.impl.lobby.user_missions.hub.tabs.basic.daily_section.presenters.base_block_presenter.IEventsCache.dailyQuests

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.impl.lobby.user_missions.hub.tabs.basic.daily_section.presenters.base_block_presenter.IEventsCache"
}

**Additional Topics:** Missions and Objectives, Equipment and Consumables, Events and Handlers, Resources and Configuration

### gui.impl.lobby.user_missions.hub.tabs.basic.daily_section.presenters.base_block_presenter.IEventsCache.fini

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.user_missions.hub.tabs.basic.daily_section.presenters.base_block_presenter.IEventsCache"
}

**Additional Topics:** Equipment and Consumables, Events and Handlers, Missions and Objectives, Resources and Configuration

### gui.impl.lobby.user_missions.hub.tabs.basic.daily_section.presenters.base_block_presenter.IEventsCache.getActionEntities

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.user_missions.hub.tabs.basic.daily_section.presenters.base_block_presenter.IEventsCache"
}

**Additional Topics:** Equipment and Consumables, Events and Handlers, Missions and Objectives, Resources and Configuration

### gui.impl.lobby.user_missions.hub.tabs.basic.daily_section.presenters.base_block_presenter.IEventsCache.getActions

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.user_missions.hub.tabs.basic.daily_section.presenters.base_block_presenter.IEventsCache"
}

**Additional Topics:** Equipment and Consumables, Events and Handlers, Missions and Objectives, Resources and Configuration

### gui.impl.lobby.user_missions.hub.tabs.basic.daily_section.presenters.base_block_presenter.IEventsCache.getActiveQuests

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.user_missions.hub.tabs.basic.daily_section.presenters.base_block_presenter.IEventsCache"
}

**Additional Topics:** Missions and Objectives, Equipment and Consumables, Events and Handlers, Resources and Configuration

### gui.impl.lobby.user_missions.hub.tabs.basic.daily_section.presenters.base_block_presenter.IEventsCache.getAdvisableQuests

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.user_missions.hub.tabs.basic.daily_section.presenters.base_block_presenter.IEventsCache"
}

**Additional Topics:** Missions and Objectives, Equipment and Consumables, Events and Handlers, Resources and Configuration

### gui.impl.lobby.user_missions.hub.tabs.basic.daily_section.presenters.base_block_presenter.IEventsCache.getAffectedAction

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, item)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.user_missions.hub.tabs.basic.daily_section.presenters.base_block_presenter.IEventsCache"
}

**Additional Topics:** Equipment and Consumables, Events and Handlers, Missions and Objectives, Resources and Configuration

### gui.impl.lobby.user_missions.hub.tabs.basic.daily_section.presenters.base_block_presenter.IEventsCache.getAllEvents

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.user_missions.hub.tabs.basic.daily_section.presenters.base_block_presenter.IEventsCache"
}

**Additional Topics:** Equipment and Consumables, Events and Handlers, Missions and Objectives, Resources and Configuration

### gui.impl.lobby.user_missions.hub.tabs.basic.daily_section.presenters.base_block_presenter.IEventsCache.getAllQuests

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.user_missions.hub.tabs.basic.daily_section.presenters.base_block_presenter.IEventsCache"
}

**Additional Topics:** Missions and Objectives, Equipment and Consumables, Events and Handlers, Resources and Configuration

### gui.impl.lobby.user_missions.hub.tabs.basic.daily_section.presenters.base_block_presenter.IEventsCache.getAnnouncedActions

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.user_missions.hub.tabs.basic.daily_section.presenters.base_block_presenter.IEventsCache"
}

**Additional Topics:** Equipment and Consumables, Events and Handlers, Missions and Objectives, Resources and Configuration

### gui.impl.lobby.user_missions.hub.tabs.basic.daily_section.presenters.base_block_presenter.IEventsCache.getBalancedSquadBounds

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.user_missions.hub.tabs.basic.daily_section.presenters.base_block_presenter.IEventsCache"
}

**Additional Topics:** Equipment and Consumables, Events and Handlers, Missions and Objectives, Resources and Configuration

### gui.impl.lobby.user_missions.hub.tabs.basic.daily_section.presenters.base_block_presenter.IEventsCache.getBattleQuests

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.user_missions.hub.tabs.basic.daily_section.presenters.base_block_presenter.IEventsCache"
}

**Additional Topics:** Missions and Objectives, Battle Logic, Equipment and Consumables, Events and Handlers

### gui.impl.lobby.user_missions.hub.tabs.basic.daily_section.presenters.base_block_presenter.IEventsCache.getBoosterAction

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.user_missions.hub.tabs.basic.daily_section.presenters.base_block_presenter.IEventsCache"
}

**Additional Topics:** Equipment and Consumables, Events and Handlers, Missions and Objectives, Resources and Configuration

### gui.impl.lobby.user_missions.hub.tabs.basic.daily_section.presenters.base_block_presenter.IEventsCache.getCompensation

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, tokenID)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.user_missions.hub.tabs.basic.daily_section.presenters.base_block_presenter.IEventsCache"
}

**Additional Topics:** Equipment and Consumables, Events and Handlers, Missions and Objectives, Resources and Configuration

### gui.impl.lobby.user_missions.hub.tabs.basic.daily_section.presenters.base_block_presenter.IEventsCache.getCurrentEvents

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.user_missions.hub.tabs.basic.daily_section.presenters.base_block_presenter.IEventsCache"
}

**Additional Topics:** Equipment and Consumables, Events and Handlers, Missions and Objectives, Resources and Configuration

### gui.impl.lobby.user_missions.hub.tabs.basic.daily_section.presenters.base_block_presenter.IEventsCache.getDailyEpicQuest

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.user_missions.hub.tabs.basic.daily_section.presenters.base_block_presenter.IEventsCache"
}

**Additional Topics:** Missions and Objectives, Equipment and Consumables, Events and Handlers, Resources and Configuration

### gui.impl.lobby.user_missions.hub.tabs.basic.daily_section.presenters.base_block_presenter.IEventsCache.getDailyQuests

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.user_missions.hub.tabs.basic.daily_section.presenters.base_block_presenter.IEventsCache"
}

**Additional Topics:** Missions and Objectives, Equipment and Consumables, Events and Handlers, Resources and Configuration

### gui.impl.lobby.user_missions.hub.tabs.basic.daily_section.presenters.base_block_presenter.IEventsCache.getEconomicsAction

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, name)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.user_missions.hub.tabs.basic.daily_section.presenters.base_block_presenter.IEventsCache"
}

**Additional Topics:** Equipment and Consumables, Events and Handlers, Missions and Objectives, Resources and Configuration

### gui.impl.lobby.user_missions.hub.tabs.basic.daily_section.presenters.base_block_presenter.IEventsCache.getEvents

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.user_missions.hub.tabs.basic.daily_section.presenters.base_block_presenter.IEventsCache"
}

**Additional Topics:** Equipment and Consumables, Events and Handlers, Missions and Objectives, Resources and Configuration

### gui.impl.lobby.user_missions.hub.tabs.basic.daily_section.presenters.base_block_presenter.IEventsCache.getFutureEvents

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.user_missions.hub.tabs.basic.daily_section.presenters.base_block_presenter.IEventsCache"
}

**Additional Topics:** Equipment and Consumables, Events and Handlers, Missions and Objectives, Resources and Configuration

### gui.impl.lobby.user_missions.hub.tabs.basic.daily_section.presenters.base_block_presenter.IEventsCache.getGroups

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.user_missions.hub.tabs.basic.daily_section.presenters.base_block_presenter.IEventsCache"
}

**Additional Topics:** Equipment and Consumables, Events and Handlers, Missions and Objectives, Resources and Configuration

### gui.impl.lobby.user_missions.hub.tabs.basic.daily_section.presenters.base_block_presenter.IEventsCache.getHiddenQuests

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.user_missions.hub.tabs.basic.daily_section.presenters.base_block_presenter.IEventsCache"
}

**Additional Topics:** Missions and Objectives, Equipment and Consumables, Events and Handlers, Resources and Configuration

### gui.impl.lobby.user_missions.hub.tabs.basic.daily_section.presenters.base_block_presenter.IEventsCache.getItemAction

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.user_missions.hub.tabs.basic.daily_section.presenters.base_block_presenter.IEventsCache"
}

**Additional Topics:** Equipment and Consumables, Events and Handlers, Missions and Objectives, Resources and Configuration

### gui.impl.lobby.user_missions.hub.tabs.basic.daily_section.presenters.base_block_presenter.IEventsCache.getLobbyHeaderTabCounter

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.user_missions.hub.tabs.basic.daily_section.presenters.base_block_presenter.IEventsCache"
}

**Additional Topics:** Statistics and Analytics, Equipment and Consumables, Events and Handlers, Missions and Objectives

### gui.impl.lobby.user_missions.hub.tabs.basic.daily_section.presenters.base_block_presenter.IEventsCache.getLockedPersonalMissions

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.user_missions.hub.tabs.basic.daily_section.presenters.base_block_presenter.IEventsCache"
}

**Additional Topics:** Missions and Objectives, Equipment and Consumables, Events and Handlers, Resources and Configuration

### gui.impl.lobby.user_missions.hub.tabs.basic.daily_section.presenters.base_block_presenter.IEventsCache.getLockedQuestTypes

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, branch)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.user_missions.hub.tabs.basic.daily_section.presenters.base_block_presenter.IEventsCache"
}

**Additional Topics:** Missions and Objectives, Equipment and Consumables, Events and Handlers, Resources and Configuration

### gui.impl.lobby.user_missions.hub.tabs.basic.daily_section.presenters.base_block_presenter.IEventsCache.getMotiveQuests

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.user_missions.hub.tabs.basic.daily_section.presenters.base_block_presenter.IEventsCache"
}

**Additional Topics:** Missions and Objectives, Equipment and Consumables, Events and Handlers, Resources and Configuration

### gui.impl.lobby.user_missions.hub.tabs.basic.daily_section.presenters.base_block_presenter.IEventsCache.getPersonalMissions

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.user_missions.hub.tabs.basic.daily_section.presenters.base_block_presenter.IEventsCache"
}

**Additional Topics:** Missions and Objectives, Equipment and Consumables, Events and Handlers, Resources and Configuration

### gui.impl.lobby.user_missions.hub.tabs.basic.daily_section.presenters.base_block_presenter.IEventsCache.getPremiumQuests

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.user_missions.hub.tabs.basic.daily_section.presenters.base_block_presenter.IEventsCache"
}

**Additional Topics:** Missions and Objectives, Equipment and Consumables, Events and Handlers, Resources and Configuration

### gui.impl.lobby.user_missions.hub.tabs.basic.daily_section.presenters.base_block_presenter.IEventsCache.getProgressiveReward

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.user_missions.hub.tabs.basic.daily_section.presenters.base_block_presenter.IEventsCache"
}

**Additional Topics:** Equipment and Consumables, Events and Handlers, Missions and Objectives, Progression and Economy

### gui.impl.lobby.user_missions.hub.tabs.basic.daily_section.presenters.base_block_presenter.IEventsCache.getQuestByID

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, qID)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.user_missions.hub.tabs.basic.daily_section.presenters.base_block_presenter.IEventsCache"
}

**Additional Topics:** Missions and Objectives, Equipment and Consumables, Events and Handlers, Resources and Configuration

### gui.impl.lobby.user_missions.hub.tabs.basic.daily_section.presenters.base_block_presenter.IEventsCache.getQuests

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.user_missions.hub.tabs.basic.daily_section.presenters.base_block_presenter.IEventsCache"
}

**Additional Topics:** Missions and Objectives, Equipment and Consumables, Events and Handlers, Resources and Configuration

### gui.impl.lobby.user_missions.hub.tabs.basic.daily_section.presenters.base_block_presenter.IEventsCache.getQuestsByIDs

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, qIDs)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.user_missions.hub.tabs.basic.daily_section.presenters.base_block_presenter.IEventsCache"
}

**Additional Topics:** Missions and Objectives, Equipment and Consumables, Events and Handlers, Resources and Configuration

### gui.impl.lobby.user_missions.hub.tabs.basic.daily_section.presenters.base_block_presenter.IEventsCache.getQuestsByTokenBonus

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, token)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.user_missions.hub.tabs.basic.daily_section.presenters.base_block_presenter.IEventsCache"
}

**Additional Topics:** Missions and Objectives, Equipment and Consumables, Events and Handlers, Resources and Configuration

### gui.impl.lobby.user_missions.hub.tabs.basic.daily_section.presenters.base_block_presenter.IEventsCache.getQuestsByTokenRequirement

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, token)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.user_missions.hub.tabs.basic.daily_section.presenters.base_block_presenter.IEventsCache"
}

**Additional Topics:** Missions and Objectives, Equipment and Consumables, Events and Handlers, Resources and Configuration

### gui.impl.lobby.user_missions.hub.tabs.basic.daily_section.presenters.base_block_presenter.IEventsCache.getQuestsDossierBonuses

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.user_missions.hub.tabs.basic.daily_section.presenters.base_block_presenter.IEventsCache"
}

**Additional Topics:** Missions and Objectives, Equipment and Consumables, Events and Handlers, Resources and Configuration

### gui.impl.lobby.user_missions.hub.tabs.basic.daily_section.presenters.base_block_presenter.IEventsCache.getRankedQuests

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.user_missions.hub.tabs.basic.daily_section.presenters.base_block_presenter.IEventsCache"
}

**Additional Topics:** Missions and Objectives, Battle Modes and Scenarios, Equipment and Consumables, Events and Handlers

### gui.impl.lobby.user_missions.hub.tabs.basic.daily_section.presenters.base_block_presenter.IEventsCache.getRentAction

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, item, rentPackage)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.user_missions.hub.tabs.basic.daily_section.presenters.base_block_presenter.IEventsCache"
}

**Additional Topics:** Equipment and Consumables, Events and Handlers, Missions and Objectives, Resources and Configuration

### gui.impl.lobby.user_missions.hub.tabs.basic.daily_section.presenters.base_block_presenter.IEventsCache.getSquadBonusLevelDistance

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.user_missions.hub.tabs.basic.daily_section.presenters.base_block_presenter.IEventsCache"
}

**Additional Topics:** Equipment and Consumables, Events and Handlers, Missions and Objectives, Resources and Configuration

### gui.impl.lobby.user_missions.hub.tabs.basic.daily_section.presenters.base_block_presenter.IEventsCache.getSquadPenaltyLevelDistance

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.user_missions.hub.tabs.basic.daily_section.presenters.base_block_presenter.IEventsCache"
}

**Additional Topics:** Equipment and Consumables, Events and Handlers, Missions and Objectives, Resources and Configuration

### gui.impl.lobby.user_missions.hub.tabs.basic.daily_section.presenters.base_block_presenter.IEventsCache.getSquadXPFactor

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.user_missions.hub.tabs.basic.daily_section.presenters.base_block_presenter.IEventsCache"
}

**Additional Topics:** Equipment and Consumables, Events and Handlers, Missions and Objectives, Resources and Configuration

### gui.impl.lobby.user_missions.hub.tabs.basic.daily_section.presenters.base_block_presenter.IEventsCache.getSquadZeroBonuses

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.user_missions.hub.tabs.basic.daily_section.presenters.base_block_presenter.IEventsCache"
}

**Additional Topics:** Equipment and Consumables, Events and Handlers, Missions and Objectives, Resources and Configuration

### gui.impl.lobby.user_missions.hub.tabs.basic.daily_section.presenters.base_block_presenter.IEventsCache.getUngroupedBasicQuestByID

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, qID)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.user_missions.hub.tabs.basic.daily_section.presenters.base_block_presenter.IEventsCache"
}

**Additional Topics:** Missions and Objectives, Equipment and Consumables, Events and Handlers, Resources and Configuration

### gui.impl.lobby.user_missions.hub.tabs.basic.daily_section.presenters.base_block_presenter.IEventsCache.getWeeklyQuests

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.user_missions.hub.tabs.basic.daily_section.presenters.base_block_presenter.IEventsCache"
}

**Additional Topics:** Missions and Objectives, Equipment and Consumables, Events and Handlers, Resources and Configuration

### gui.impl.lobby.user_missions.hub.tabs.basic.daily_section.presenters.base_block_presenter.IEventsCache.hasQuestDelayedRewards

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, questID)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.user_missions.hub.tabs.basic.daily_section.presenters.base_block_presenter.IEventsCache"
}

**Additional Topics:** Missions and Objectives, Equipment and Consumables, Events and Handlers, Progression and Economy

### gui.impl.lobby.user_missions.hub.tabs.basic.daily_section.presenters.base_block_presenter.IEventsCache.init

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.user_missions.hub.tabs.basic.daily_section.presenters.base_block_presenter.IEventsCache"
}

**Additional Topics:** Equipment and Consumables, Events and Handlers, Missions and Objectives, Resources and Configuration

### gui.impl.lobby.user_missions.hub.tabs.basic.daily_section.presenters.base_block_presenter.IEventsCache.isBalancedSquadEnabled

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.user_missions.hub.tabs.basic.daily_section.presenters.base_block_presenter.IEventsCache"
}

**Additional Topics:** Equipment and Consumables, Events and Handlers, Missions and Objectives, Resources and Configuration

### gui.impl.lobby.user_missions.hub.tabs.basic.daily_section.presenters.base_block_presenter.IEventsCache.isSquadXpFactorsEnabled

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.user_missions.hub.tabs.basic.daily_section.presenters.base_block_presenter.IEventsCache"
}

**Additional Topics:** Equipment and Consumables, Events and Handlers, Missions and Objectives, Resources and Configuration

### gui.impl.lobby.user_missions.hub.tabs.basic.daily_section.presenters.base_block_presenter.IEventsCache.isStarted

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.impl.lobby.user_missions.hub.tabs.basic.daily_section.presenters.base_block_presenter.IEventsCache"
}

**Additional Topics:** Equipment and Consumables, Events and Handlers, Missions and Objectives, Resources and Configuration

### gui.impl.lobby.user_missions.hub.tabs.basic.daily_section.presenters.base_block_presenter.IEventsCache.prefetcher

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.impl.lobby.user_missions.hub.tabs.basic.daily_section.presenters.base_block_presenter.IEventsCache"
}

**Additional Topics:** Equipment and Consumables, Events and Handlers, Missions and Objectives, Resources and Configuration

### gui.impl.lobby.user_missions.hub.tabs.basic.daily_section.presenters.base_block_presenter.IEventsCache.questsProgress

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.impl.lobby.user_missions.hub.tabs.basic.daily_section.presenters.base_block_presenter.IEventsCache"
}

**Additional Topics:** Missions and Objectives, Equipment and Consumables, Events and Handlers, Resources and Configuration

### gui.impl.lobby.user_missions.hub.tabs.basic.daily_section.presenters.base_block_presenter.IEventsCache.start

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.user_missions.hub.tabs.basic.daily_section.presenters.base_block_presenter.IEventsCache"
}

**Additional Topics:** Equipment and Consumables, Events and Handlers, Missions and Objectives, Resources and Configuration

### gui.impl.lobby.user_missions.hub.tabs.basic.daily_section.presenters.base_block_presenter.IEventsCache.stop

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.user_missions.hub.tabs.basic.daily_section.presenters.base_block_presenter.IEventsCache"
}

**Additional Topics:** Equipment and Consumables, Events and Handlers, Missions and Objectives, Resources and Configuration

### gui.impl.lobby.user_missions.hub.tabs.basic.daily_section.presenters.base_block_presenter.IEventsCache.update

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.user_missions.hub.tabs.basic.daily_section.presenters.base_block_presenter.IEventsCache"
}

**Additional Topics:** Equipment and Consumables, Events and Handlers, Missions and Objectives, Resources and Configuration

### gui.impl.lobby.user_missions.hub.tabs.basic.daily_section.presenters.base_block_presenter.IEventsCache.waitForSync

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.impl.lobby.user_missions.hub.tabs.basic.daily_section.presenters.base_block_presenter.IEventsCache"
}

**Additional Topics:** Client-Server Communication, Equipment and Consumables, Events and Handlers, Missions and Objectives

### gui.impl.lobby.user_missions.hub.tabs.basic.daily_section.presenters.base_block_presenter.IGameSessionController

- Type: class
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "attribute_count": 27, 
  "attribute_names": [
    "battlesCount", 
    "getCurfewBlockTime", 
    "getDailyPlayTimeLeft", 
    "getKickAtTime", 
    "getParentControlNotificationMeta", 
    "getWeeklyPlayTimeLeft", 
    "incBattlesCounter", 
    "isAdult", 
    "isNonFriendPrivateMessagesForbidden", 
    "isParentControlActive", 
    "isParentControlEnabled", 
    "isPlayTimeBlock", 
    "isPrivateMessagesForbidden", 
    "isSessionStartedThisDay", 
    "lastBanMsg", 
    "onClientNotify", 
    "onNewDayNotify", 
    "onNotifyTimeTillKick", 
    "onParentControlNotify", 
    "onPremiumNotify", 
    "onPremiumTypeChanged", 
    "onTimeTillBan", 
    "privateMessagesRestrictionReason", 
    "sessionDuration", 
    "sessionStartedAt"
  ], 
  "bases": [
    "skeletons.gui.game_control.IGameController"
  ]
}

**Additional Topics:** Entities and Components, Equipment and Consumables, Missions and Objectives, Resources and Configuration

### gui.impl.lobby.user_missions.hub.tabs.basic.daily_section.presenters.base_block_presenter.IGameSessionController.battlesCount

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.impl.lobby.user_missions.hub.tabs.basic.daily_section.presenters.base_block_presenter.IGameSessionController"
}

**Additional Topics:** Battle Logic, Entities and Components, Equipment and Consumables, Missions and Objectives

### gui.impl.lobby.user_missions.hub.tabs.basic.daily_section.presenters.base_block_presenter.IGameSessionController.getCurfewBlockTime

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.user_missions.hub.tabs.basic.daily_section.presenters.base_block_presenter.IGameSessionController"
}

**Additional Topics:** Entities and Components, Equipment and Consumables, Missions and Objectives, Resources and Configuration

### gui.impl.lobby.user_missions.hub.tabs.basic.daily_section.presenters.base_block_presenter.IGameSessionController.getDailyPlayTimeLeft

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.user_missions.hub.tabs.basic.daily_section.presenters.base_block_presenter.IGameSessionController"
}

**Additional Topics:** Entities and Components, Equipment and Consumables, Missions and Objectives, Resources and Configuration

### gui.impl.lobby.user_missions.hub.tabs.basic.daily_section.presenters.base_block_presenter.IGameSessionController.getKickAtTime

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.user_missions.hub.tabs.basic.daily_section.presenters.base_block_presenter.IGameSessionController"
}

**Additional Topics:** Entities and Components, Equipment and Consumables, Missions and Objectives, Resources and Configuration

### gui.impl.lobby.user_missions.hub.tabs.basic.daily_section.presenters.base_block_presenter.IGameSessionController.getParentControlNotificationMeta

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.user_missions.hub.tabs.basic.daily_section.presenters.base_block_presenter.IGameSessionController"
}

**Additional Topics:** Entities and Components, Equipment and Consumables, Missions and Objectives, Resources and Configuration

### gui.impl.lobby.user_missions.hub.tabs.basic.daily_section.presenters.base_block_presenter.IGameSessionController.getWeeklyPlayTimeLeft

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.user_missions.hub.tabs.basic.daily_section.presenters.base_block_presenter.IGameSessionController"
}

**Additional Topics:** Entities and Components, Equipment and Consumables, Missions and Objectives, Resources and Configuration

### gui.impl.lobby.user_missions.hub.tabs.basic.daily_section.presenters.base_block_presenter.IGameSessionController.incBattlesCounter

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.user_missions.hub.tabs.basic.daily_section.presenters.base_block_presenter.IGameSessionController"
}

**Additional Topics:** Statistics and Analytics, Battle Logic, Entities and Components, Equipment and Consumables

### gui.impl.lobby.user_missions.hub.tabs.basic.daily_section.presenters.base_block_presenter.IGameSessionController.isAdult

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.impl.lobby.user_missions.hub.tabs.basic.daily_section.presenters.base_block_presenter.IGameSessionController"
}

**Additional Topics:** Entities and Components, Equipment and Consumables, Missions and Objectives, Resources and Configuration

### gui.impl.lobby.user_missions.hub.tabs.basic.daily_section.presenters.base_block_presenter.IGameSessionController.isNonFriendPrivateMessagesForbidden

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.impl.lobby.user_missions.hub.tabs.basic.daily_section.presenters.base_block_presenter.IGameSessionController"
}

**Additional Topics:** Entities and Components, Equipment and Consumables, Missions and Objectives, Resources and Configuration

### gui.impl.lobby.user_missions.hub.tabs.basic.daily_section.presenters.base_block_presenter.IGameSessionController.isParentControlActive

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.impl.lobby.user_missions.hub.tabs.basic.daily_section.presenters.base_block_presenter.IGameSessionController"
}

**Additional Topics:** Entities and Components, Equipment and Consumables, Missions and Objectives, Resources and Configuration

### gui.impl.lobby.user_missions.hub.tabs.basic.daily_section.presenters.base_block_presenter.IGameSessionController.isParentControlEnabled

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.impl.lobby.user_missions.hub.tabs.basic.daily_section.presenters.base_block_presenter.IGameSessionController"
}

**Additional Topics:** Entities and Components, Equipment and Consumables, Missions and Objectives, Resources and Configuration

### gui.impl.lobby.user_missions.hub.tabs.basic.daily_section.presenters.base_block_presenter.IGameSessionController.isPlayTimeBlock

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.impl.lobby.user_missions.hub.tabs.basic.daily_section.presenters.base_block_presenter.IGameSessionController"
}

**Additional Topics:** Entities and Components, Equipment and Consumables, Missions and Objectives, Resources and Configuration

### gui.impl.lobby.user_missions.hub.tabs.basic.daily_section.presenters.base_block_presenter.IGameSessionController.isPrivateMessagesForbidden

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.impl.lobby.user_missions.hub.tabs.basic.daily_section.presenters.base_block_presenter.IGameSessionController"
}

**Additional Topics:** Entities and Components, Equipment and Consumables, Missions and Objectives, Resources and Configuration

### gui.impl.lobby.user_missions.hub.tabs.basic.daily_section.presenters.base_block_presenter.IGameSessionController.isSessionStartedThisDay

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.user_missions.hub.tabs.basic.daily_section.presenters.base_block_presenter.IGameSessionController"
}

**Additional Topics:** Entities and Components, Equipment and Consumables, Missions and Objectives, Resources and Configuration

### gui.impl.lobby.user_missions.hub.tabs.basic.daily_section.presenters.base_block_presenter.IGameSessionController.lastBanMsg

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.impl.lobby.user_missions.hub.tabs.basic.daily_section.presenters.base_block_presenter.IGameSessionController"
}

**Additional Topics:** Entities and Components, Equipment and Consumables, Missions and Objectives, Resources and Configuration

### gui.impl.lobby.user_missions.hub.tabs.basic.daily_section.presenters.base_block_presenter.IGameSessionController.privateMessagesRestrictionReason

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.impl.lobby.user_missions.hub.tabs.basic.daily_section.presenters.base_block_presenter.IGameSessionController"
}

**Additional Topics:** Entities and Components, Equipment and Consumables, Missions and Objectives, Resources and Configuration

### gui.impl.lobby.user_missions.hub.tabs.basic.daily_section.presenters.base_block_presenter.IGameSessionController.sessionDuration

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.impl.lobby.user_missions.hub.tabs.basic.daily_section.presenters.base_block_presenter.IGameSessionController"
}

**Additional Topics:** Entities and Components, Equipment and Consumables, Missions and Objectives, Resources and Configuration

### gui.impl.lobby.user_missions.hub.tabs.basic.daily_section.presenters.base_block_presenter.IGameSessionController.sessionStartedAt

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.impl.lobby.user_missions.hub.tabs.basic.daily_section.presenters.base_block_presenter.IGameSessionController"
}

**Additional Topics:** Entities and Components, Equipment and Consumables, Missions and Objectives, Resources and Configuration

### gui.impl.lobby.user_missions.hub.tabs.basic.daily_section.presenters.base_block_presenter.R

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

**Additional Topics:** XML and Game Configuration, Resources and Configuration

### gui.impl.lobby.user_missions.hub.tabs.basic.daily_section.presenters.base_block_presenter.TViewModel

- Type: function
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "callable": true
}

**Additional Topics:** Battle Modes and Scenarios, Equipment and Consumables, Missions and Objectives, Resources and Configuration

### gui.impl.lobby.user_missions.hub.tabs.basic.daily_section.presenters.base_block_presenter.TabId

- Type: class
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "attribute_count": 8, 
  "attribute_names": [
    "BASIC", 
    "CHALLENGES", 
    "COMMON", 
    "_initialize"
  ], 
  "bases": [
    "frameworks.wulf.view.view_model.ViewModel"
  ]
}

**Additional Topics:** Equipment and Consumables, Missions and Objectives, Resources and Configuration, XML and Game Configuration

### gui.impl.lobby.user_missions.hub.tabs.basic.daily_section.presenters.base_block_presenter.TabId._initialize

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.user_missions.hub.tabs.basic.daily_section.presenters.base_block_presenter.TabId"
}

**Additional Topics:** Equipment and Consumables, Missions and Objectives, Resources and Configuration, XML and Game Configuration

### gui.impl.lobby.user_missions.hub.tabs.basic.daily_section.presenters.base_block_presenter.TooltipData

- Type: class
- Evidence Levels: CONFIRMED

**Documentation:**

TooltipData(tooltip, isSpecial, specialAlias, specialArgs, isWulfTooltip)

**Attributes and Metadata (JSON):**

{
  "attribute_count": 17, 
  "attribute_names": [
    "_asdict", 
    "_fields", 
    "_make", 
    "_replace", 
    "isSpecial", 
    "isWulfTooltip", 
    "specialAlias", 
    "specialArgs", 
    "tooltip"
  ], 
  "bases": [
    "__builtin__.tuple"
  ]
}

**Additional Topics:** Equipment and Consumables, Missions and Objectives, Resources and Configuration, XML and Game Configuration

### gui.impl.lobby.user_missions.hub.tabs.basic.daily_section.presenters.base_block_presenter.TooltipData._asdict

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (t)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.user_missions.hub.tabs.basic.daily_section.presenters.base_block_presenter.TooltipData"
}

**Additional Topics:** Equipment and Consumables, Missions and Objectives, Resources and Configuration, XML and Game Configuration

### gui.impl.lobby.user_missions.hub.tabs.basic.daily_section.presenters.base_block_presenter.TooltipData._make

- Type: method
- Evidence Levels: CONFIRMED

**Documentation:**

Make a new TooltipData object from a sequence or iterable

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.user_missions.hub.tabs.basic.daily_section.presenters.base_block_presenter.TooltipData"
}

**Additional Topics:** Equipment and Consumables, Missions and Objectives, Resources and Configuration, XML and Game Configuration

### gui.impl.lobby.user_missions.hub.tabs.basic.daily_section.presenters.base_block_presenter.TooltipData._replace

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (_self, **kwds)

**Documentation:**

Return a new TooltipData object replacing specified fields with new values

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.user_missions.hub.tabs.basic.daily_section.presenters.base_block_presenter.TooltipData"
}

**Additional Topics:** Equipment and Consumables, Missions and Objectives, Resources and Configuration, XML and Game Configuration

### gui.impl.lobby.user_missions.hub.tabs.basic.daily_section.presenters.base_block_presenter.TooltipData.isSpecial

- Type: property
- Evidence Levels: CONFIRMED

**Documentation:**

Alias for field number 1

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.impl.lobby.user_missions.hub.tabs.basic.daily_section.presenters.base_block_presenter.TooltipData"
}

**Additional Topics:** Equipment and Consumables, Missions and Objectives, Resources and Configuration, XML and Game Configuration

### gui.impl.lobby.user_missions.hub.tabs.basic.daily_section.presenters.base_block_presenter.TooltipData.isWulfTooltip

- Type: property
- Evidence Levels: CONFIRMED

**Documentation:**

Alias for field number 4

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.impl.lobby.user_missions.hub.tabs.basic.daily_section.presenters.base_block_presenter.TooltipData"
}

**Additional Topics:** Equipment and Consumables, Missions and Objectives, Resources and Configuration, XML and Game Configuration

### gui.impl.lobby.user_missions.hub.tabs.basic.daily_section.presenters.base_block_presenter.TooltipData.specialAlias

- Type: property
- Evidence Levels: CONFIRMED

**Documentation:**

Alias for field number 2

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.impl.lobby.user_missions.hub.tabs.basic.daily_section.presenters.base_block_presenter.TooltipData"
}

**Additional Topics:** Equipment and Consumables, Missions and Objectives, Resources and Configuration, XML and Game Configuration

### gui.impl.lobby.user_missions.hub.tabs.basic.daily_section.presenters.base_block_presenter.TooltipData.specialArgs

- Type: property
- Evidence Levels: CONFIRMED

**Documentation:**

Alias for field number 3

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.impl.lobby.user_missions.hub.tabs.basic.daily_section.presenters.base_block_presenter.TooltipData"
}

**Additional Topics:** Equipment and Consumables, Missions and Objectives, Resources and Configuration, XML and Game Configuration

### gui.impl.lobby.user_missions.hub.tabs.basic.daily_section.presenters.base_block_presenter.TooltipData.tooltip

- Type: property
- Evidence Levels: CONFIRMED

**Documentation:**

Alias for field number 0

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.impl.lobby.user_missions.hub.tabs.basic.daily_section.presenters.base_block_presenter.TooltipData"
}

**Additional Topics:** Equipment and Consumables, Missions and Objectives, Resources and Configuration, XML and Game Configuration

### gui.impl.lobby.user_missions.hub.tabs.basic.daily_section.presenters.base_block_presenter.UpdateChildrenMixin

- Type: class
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "attribute_count": 8, 
  "attribute_names": [
    "_abc_cache", 
    "_abc_negative_cache", 
    "_abc_negative_cache_version", 
    "_abc_registry", 
    "update"
  ], 
  "bases": [
    "gui.impl.pub.view_component.ViewComponent"
  ]
}

**Additional Topics:** Equipment and Consumables, Missions and Objectives, Resources and Configuration, XML and Game Configuration

### gui.impl.lobby.user_missions.hub.tabs.basic.daily_section.presenters.base_block_presenter.UpdateChildrenMixin.update

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.user_missions.hub.tabs.basic.daily_section.presenters.base_block_presenter.UpdateChildrenMixin"
}

**Additional Topics:** Equipment and Consumables, Missions and Objectives, Resources and Configuration, XML and Game Configuration

### gui.impl.lobby.user_missions.hub.tabs.basic.daily_section.presenters.base_block_presenter.UserMissionsEvent

- Type: class
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "attribute_count": 6, 
  "attribute_names": [
    "CHANGE_CONTENT_LAYOUT", 
    "CHANGE_TAB", 
    "TRANSITION_TO_MISSION"
  ], 
  "bases": [
    "gui.shared.event_bus.SharedEvent"
  ]
}

**Additional Topics:** Equipment and Consumables, Events and Handlers, Missions and Objectives, Resources and Configuration

### gui.impl.lobby.user_missions.hub.tabs.basic.daily_section.presenters.base_block_presenter.ViewComponent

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

### gui.impl.lobby.user_missions.hub.tabs.basic.daily_section.presenters.base_block_presenter.ViewComponent._ViewComponent__constructChildFromFactory

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, resId, *args, **kwargs)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.user_missions.hub.tabs.basic.daily_section.presenters.base_block_presenter.ViewComponent"
}

### gui.impl.lobby.user_missions.hub.tabs.basic.daily_section.presenters.base_block_presenter.ViewComponent._ViewComponent__onChildEnabledChanged

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, uid)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.user_missions.hub.tabs.basic.daily_section.presenters.base_block_presenter.ViewComponent"
}

### gui.impl.lobby.user_missions.hub.tabs.basic.daily_section.presenters.base_block_presenter.ViewComponent._constructChild

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.user_missions.hub.tabs.basic.daily_section.presenters.base_block_presenter.ViewComponent"
}

### gui.impl.lobby.user_missions.hub.tabs.basic.daily_section.presenters.base_block_presenter.ViewComponent._finalize

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.user_missions.hub.tabs.basic.daily_section.presenters.base_block_presenter.ViewComponent"
}

### gui.impl.lobby.user_missions.hub.tabs.basic.daily_section.presenters.base_block_presenter.ViewComponent._getChild

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, posId)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.user_missions.hub.tabs.basic.daily_section.presenters.base_block_presenter.ViewComponent"
}

### gui.impl.lobby.user_missions.hub.tabs.basic.daily_section.presenters.base_block_presenter.ViewComponent._getChildComponents

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.user_missions.hub.tabs.basic.daily_section.presenters.base_block_presenter.ViewComponent"
}

### gui.impl.lobby.user_missions.hub.tabs.basic.daily_section.presenters.base_block_presenter.ViewComponent._getRoot

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.user_missions.hub.tabs.basic.daily_section.presenters.base_block_presenter.ViewComponent"
}

### gui.impl.lobby.user_missions.hub.tabs.basic.daily_section.presenters.base_block_presenter.ViewComponent._initChildren

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.user_missions.hub.tabs.basic.daily_section.presenters.base_block_presenter.ViewComponent"
}

### gui.impl.lobby.user_missions.hub.tabs.basic.daily_section.presenters.base_block_presenter.ViewComponent._onLoading

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, *args, **kwargs)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.user_missions.hub.tabs.basic.daily_section.presenters.base_block_presenter.ViewComponent"
}

### gui.impl.lobby.user_missions.hub.tabs.basic.daily_section.presenters.base_block_presenter.ViewComponent._prepareChild

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, uid, child)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.user_missions.hub.tabs.basic.daily_section.presenters.base_block_presenter.ViewComponent"
}

### gui.impl.lobby.user_missions.hub.tabs.basic.daily_section.presenters.base_block_presenter.ViewComponent._prepareChildren

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.user_missions.hub.tabs.basic.daily_section.presenters.base_block_presenter.ViewComponent"
}

### gui.impl.lobby.user_missions.hub.tabs.basic.daily_section.presenters.base_block_presenter.ViewComponent._registerChild

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, posId, child)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.user_missions.hub.tabs.basic.daily_section.presenters.base_block_presenter.ViewComponent"
}

### gui.impl.lobby.user_missions.hub.tabs.basic.daily_section.presenters.base_block_presenter.ViewComponent._removeChildren

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.user_missions.hub.tabs.basic.daily_section.presenters.base_block_presenter.ViewComponent"
}

### gui.impl.lobby.user_missions.hub.tabs.basic.daily_section.presenters.base_block_presenter.ViewComponent._setChild

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, posId, child)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.user_missions.hub.tabs.basic.daily_section.presenters.base_block_presenter.ViewComponent"
}

### gui.impl.lobby.user_missions.hub.tabs.basic.daily_section.presenters.base_block_presenter.ViewComponent._unregisterChild

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, uid, destroy)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.user_missions.hub.tabs.basic.daily_section.presenters.base_block_presenter.ViewComponent"
}

### gui.impl.lobby.user_missions.hub.tabs.basic.daily_section.presenters.base_block_presenter.ViewComponent.dependencies

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.impl.lobby.user_missions.hub.tabs.basic.daily_section.presenters.base_block_presenter.ViewComponent"
}

### gui.impl.lobby.user_missions.hub.tabs.basic.daily_section.presenters.base_block_presenter.ViewComponent.dependents

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.impl.lobby.user_missions.hub.tabs.basic.daily_section.presenters.base_block_presenter.ViewComponent"
}

### gui.impl.lobby.user_missions.hub.tabs.basic.daily_section.presenters.base_block_presenter.ViewComponent.getChildByPosId

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, posId)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.user_missions.hub.tabs.basic.daily_section.presenters.base_block_presenter.ViewComponent"
}

### gui.impl.lobby.user_missions.hub.tabs.basic.daily_section.presenters.base_block_presenter.ViewComponent.isEnabled

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.user_missions.hub.tabs.basic.daily_section.presenters.base_block_presenter.ViewComponent"
}

### gui.impl.lobby.user_missions.hub.tabs.basic.daily_section.presenters.base_block_presenter.ViewComponent.prepare

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.user_missions.hub.tabs.basic.daily_section.presenters.base_block_presenter.ViewComponent"
}

### gui.impl.lobby.user_missions.hub.tabs.basic.daily_section.presenters.base_block_presenter.ViewComponent.setEnabled

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, value)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.user_missions.hub.tabs.basic.daily_section.presenters.base_block_presenter.ViewComponent"
}

## Relationships

- gui.impl.lobby.user_missions.hub.tabs.basic.daily_section.presenters.base_block_presenter.BackportTooltipWindow - **INHERITS** -> gui.impl.pub.window_impl.WindowImpl (Runtime class __bases__)
- gui.impl.lobby.user_missions.hub.tabs.basic.daily_section.presenters.base_block_presenter.IEventsCache - **INHERITS** -> __builtin__.object (Runtime class __bases__)
- gui.impl.lobby.user_missions.hub.tabs.basic.daily_section.presenters.base_block_presenter.IEventsCache - **DECLARES_PROPERTY** -> gui.impl.lobby.user_missions.hub.tabs.basic.daily_section.presenters.base_block_presenter.IEventsCache.dailyQuests (Runtime property descriptor)
- gui.impl.lobby.user_missions.hub.tabs.basic.daily_section.presenters.base_block_presenter.IEventsCache - **DECLARES_METHOD** -> gui.impl.lobby.user_missions.hub.tabs.basic.daily_section.presenters.base_block_presenter.IEventsCache.getSquadXPFactor (Runtime class dictionary)
- gui.impl.lobby.user_missions.hub.tabs.basic.daily_section.presenters.base_block_presenter.IEventsCache - **DECLARES_METHOD** -> gui.impl.lobby.user_missions.hub.tabs.basic.daily_section.presenters.base_block_presenter.IEventsCache.getGroups (Runtime class dictionary)
- gui.impl.lobby.user_missions.hub.tabs.basic.daily_section.presenters.base_block_presenter.IEventsCache - **DECLARES_PROPERTY** -> gui.impl.lobby.user_missions.hub.tabs.basic.daily_section.presenters.base_block_presenter.IEventsCache.prefetcher (Runtime property descriptor)
- gui.impl.lobby.user_missions.hub.tabs.basic.daily_section.presenters.base_block_presenter.IEventsCache - **DECLARES_METHOD** -> gui.impl.lobby.user_missions.hub.tabs.basic.daily_section.presenters.base_block_presenter.IEventsCache.fini (Runtime class dictionary)
- gui.impl.lobby.user_missions.hub.tabs.basic.daily_section.presenters.base_block_presenter.IEventsCache - **DECLARES_METHOD** -> gui.impl.lobby.user_missions.hub.tabs.basic.daily_section.presenters.base_block_presenter.IEventsCache.getAnnouncedActions (Runtime class dictionary)
- gui.impl.lobby.user_missions.hub.tabs.basic.daily_section.presenters.base_block_presenter.IEventsCache - **DECLARES_METHOD** -> gui.impl.lobby.user_missions.hub.tabs.basic.daily_section.presenters.base_block_presenter.IEventsCache.getActiveQuests (Runtime class dictionary)
- gui.impl.lobby.user_missions.hub.tabs.basic.daily_section.presenters.base_block_presenter.IEventsCache - **DECLARES_METHOD** -> gui.impl.lobby.user_missions.hub.tabs.basic.daily_section.presenters.base_block_presenter.IEventsCache.getAllQuests (Runtime class dictionary)
- gui.impl.lobby.user_missions.hub.tabs.basic.daily_section.presenters.base_block_presenter.IEventsCache - **DECLARES_PROPERTY** -> gui.impl.lobby.user_missions.hub.tabs.basic.daily_section.presenters.base_block_presenter.IEventsCache.questsProgress (Runtime property descriptor)
- gui.impl.lobby.user_missions.hub.tabs.basic.daily_section.presenters.base_block_presenter.IEventsCache - **DECLARES_METHOD** -> gui.impl.lobby.user_missions.hub.tabs.basic.daily_section.presenters.base_block_presenter.IEventsCache.getCompensation (Runtime class dictionary)
- gui.impl.lobby.user_missions.hub.tabs.basic.daily_section.presenters.base_block_presenter.IEventsCache - **DECLARES_METHOD** -> gui.impl.lobby.user_missions.hub.tabs.basic.daily_section.presenters.base_block_presenter.IEventsCache.getQuestsByIDs (Runtime class dictionary)
- gui.impl.lobby.user_missions.hub.tabs.basic.daily_section.presenters.base_block_presenter.IEventsCache - **DECLARES_METHOD** -> gui.impl.lobby.user_missions.hub.tabs.basic.daily_section.presenters.base_block_presenter.IEventsCache.getLobbyHeaderTabCounter (Runtime class dictionary)
- gui.impl.lobby.user_missions.hub.tabs.basic.daily_section.presenters.base_block_presenter.IEventsCache - **DECLARES_METHOD** -> gui.impl.lobby.user_missions.hub.tabs.basic.daily_section.presenters.base_block_presenter.IEventsCache.isBalancedSquadEnabled (Runtime class dictionary)
- gui.impl.lobby.user_missions.hub.tabs.basic.daily_section.presenters.base_block_presenter.IEventsCache - **DECLARES_METHOD** -> gui.impl.lobby.user_missions.hub.tabs.basic.daily_section.presenters.base_block_presenter.IEventsCache.getBattleQuests (Runtime class dictionary)
- gui.impl.lobby.user_missions.hub.tabs.basic.daily_section.presenters.base_block_presenter.IEventsCache - **DECLARES_METHOD** -> gui.impl.lobby.user_missions.hub.tabs.basic.daily_section.presenters.base_block_presenter.IEventsCache.getQuestsByTokenRequirement (Runtime class dictionary)
- gui.impl.lobby.user_missions.hub.tabs.basic.daily_section.presenters.base_block_presenter.IEventsCache - **DECLARES_PROPERTY** -> gui.impl.lobby.user_missions.hub.tabs.basic.daily_section.presenters.base_block_presenter.IEventsCache.isStarted (Runtime property descriptor)
- gui.impl.lobby.user_missions.hub.tabs.basic.daily_section.presenters.base_block_presenter.IEventsCache - **DECLARES_METHOD** -> gui.impl.lobby.user_missions.hub.tabs.basic.daily_section.presenters.base_block_presenter.IEventsCache.getCurrentEvents (Runtime class dictionary)
- gui.impl.lobby.user_missions.hub.tabs.basic.daily_section.presenters.base_block_presenter.IEventsCache - **DECLARES_METHOD** -> gui.impl.lobby.user_missions.hub.tabs.basic.daily_section.presenters.base_block_presenter.IEventsCache.start (Runtime class dictionary)
- gui.impl.lobby.user_missions.hub.tabs.basic.daily_section.presenters.base_block_presenter.IEventsCache - **DECLARES_METHOD** -> gui.impl.lobby.user_missions.hub.tabs.basic.daily_section.presenters.base_block_presenter.IEventsCache.isSquadXpFactorsEnabled (Runtime class dictionary)
- gui.impl.lobby.user_missions.hub.tabs.basic.daily_section.presenters.base_block_presenter.IEventsCache - **DECLARES_METHOD** -> gui.impl.lobby.user_missions.hub.tabs.basic.daily_section.presenters.base_block_presenter.IEventsCache.getQuests (Runtime class dictionary)
- gui.impl.lobby.user_missions.hub.tabs.basic.daily_section.presenters.base_block_presenter.IEventsCache - **DECLARES_METHOD** -> gui.impl.lobby.user_missions.hub.tabs.basic.daily_section.presenters.base_block_presenter.IEventsCache.getPremiumQuests (Runtime class dictionary)
- gui.impl.lobby.user_missions.hub.tabs.basic.daily_section.presenters.base_block_presenter.IEventsCache - **DECLARES_METHOD** -> gui.impl.lobby.user_missions.hub.tabs.basic.daily_section.presenters.base_block_presenter.IEventsCache.getMotiveQuests (Runtime class dictionary)
- gui.impl.lobby.user_missions.hub.tabs.basic.daily_section.presenters.base_block_presenter.IEventsCache - **DECLARES_METHOD** -> gui.impl.lobby.user_missions.hub.tabs.basic.daily_section.presenters.base_block_presenter.IEventsCache.getDailyQuests (Runtime class dictionary)
- gui.impl.lobby.user_missions.hub.tabs.basic.daily_section.presenters.base_block_presenter.IEventsCache - **DECLARES_PROPERTY** -> gui.impl.lobby.user_missions.hub.tabs.basic.daily_section.presenters.base_block_presenter.IEventsCache.waitForSync (Runtime property descriptor)
- gui.impl.lobby.user_missions.hub.tabs.basic.daily_section.presenters.base_block_presenter.IEventsCache - **DECLARES_METHOD** -> gui.impl.lobby.user_missions.hub.tabs.basic.daily_section.presenters.base_block_presenter.IEventsCache.stop (Runtime class dictionary)
- gui.impl.lobby.user_missions.hub.tabs.basic.daily_section.presenters.base_block_presenter.IEventsCache - **DECLARES_METHOD** -> gui.impl.lobby.user_missions.hub.tabs.basic.daily_section.presenters.base_block_presenter.IEventsCache.getLockedPersonalMissions (Runtime class dictionary)
- gui.impl.lobby.user_missions.hub.tabs.basic.daily_section.presenters.base_block_presenter.IEventsCache - **DECLARES_METHOD** -> gui.impl.lobby.user_missions.hub.tabs.basic.daily_section.presenters.base_block_presenter.IEventsCache.getUngroupedBasicQuestByID (Runtime class dictionary)
- gui.impl.lobby.user_missions.hub.tabs.basic.daily_section.presenters.base_block_presenter.IEventsCache - **DECLARES_METHOD** -> gui.impl.lobby.user_missions.hub.tabs.basic.daily_section.presenters.base_block_presenter.IEventsCache.getActionEntities (Runtime class dictionary)
- gui.impl.lobby.user_missions.hub.tabs.basic.daily_section.presenters.base_block_presenter.IEventsCache - **DECLARES_METHOD** -> gui.impl.lobby.user_missions.hub.tabs.basic.daily_section.presenters.base_block_presenter.IEventsCache.getRankedQuests (Runtime class dictionary)
- gui.impl.lobby.user_missions.hub.tabs.basic.daily_section.presenters.base_block_presenter.IEventsCache - **DECLARES_METHOD** -> gui.impl.lobby.user_missions.hub.tabs.basic.daily_section.presenters.base_block_presenter.IEventsCache.init (Runtime class dictionary)
- gui.impl.lobby.user_missions.hub.tabs.basic.daily_section.presenters.base_block_presenter.IEventsCache - **DECLARES_METHOD** -> gui.impl.lobby.user_missions.hub.tabs.basic.daily_section.presenters.base_block_presenter.IEventsCache.getAllEvents (Runtime class dictionary)
- gui.impl.lobby.user_missions.hub.tabs.basic.daily_section.presenters.base_block_presenter.IEventsCache - **DECLARES_METHOD** -> gui.impl.lobby.user_missions.hub.tabs.basic.daily_section.presenters.base_block_presenter.IEventsCache.getWeeklyQuests (Runtime class dictionary)
- gui.impl.lobby.user_missions.hub.tabs.basic.daily_section.presenters.base_block_presenter.IEventsCache - **DECLARES_METHOD** -> gui.impl.lobby.user_missions.hub.tabs.basic.daily_section.presenters.base_block_presenter.IEventsCache.clear (Runtime class dictionary)
- gui.impl.lobby.user_missions.hub.tabs.basic.daily_section.presenters.base_block_presenter.IEventsCache - **DECLARES_METHOD** -> gui.impl.lobby.user_missions.hub.tabs.basic.daily_section.presenters.base_block_presenter.IEventsCache.getHiddenQuests (Runtime class dictionary)
- gui.impl.lobby.user_missions.hub.tabs.basic.daily_section.presenters.base_block_presenter.IEventsCache - **DECLARES_METHOD** -> gui.impl.lobby.user_missions.hub.tabs.basic.daily_section.presenters.base_block_presenter.IEventsCache.getQuestByID (Runtime class dictionary)
- gui.impl.lobby.user_missions.hub.tabs.basic.daily_section.presenters.base_block_presenter.IEventsCache - **DECLARES_METHOD** -> gui.impl.lobby.user_missions.hub.tabs.basic.daily_section.presenters.base_block_presenter.IEventsCache.getAffectedAction (Runtime class dictionary)
- gui.impl.lobby.user_missions.hub.tabs.basic.daily_section.presenters.base_block_presenter.IEventsCache - **DECLARES_METHOD** -> gui.impl.lobby.user_missions.hub.tabs.basic.daily_section.presenters.base_block_presenter.IEventsCache.getSquadBonusLevelDistance (Runtime class dictionary)
- gui.impl.lobby.user_missions.hub.tabs.basic.daily_section.presenters.base_block_presenter.IEventsCache - **DECLARES_METHOD** -> gui.impl.lobby.user_missions.hub.tabs.basic.daily_section.presenters.base_block_presenter.IEventsCache.getProgressiveReward (Runtime class dictionary)
- gui.impl.lobby.user_missions.hub.tabs.basic.daily_section.presenters.base_block_presenter.IEventsCache - **DECLARES_METHOD** -> gui.impl.lobby.user_missions.hub.tabs.basic.daily_section.presenters.base_block_presenter.IEventsCache.getRentAction (Runtime class dictionary)
- gui.impl.lobby.user_missions.hub.tabs.basic.daily_section.presenters.base_block_presenter.IEventsCache - **DECLARES_METHOD** -> gui.impl.lobby.user_missions.hub.tabs.basic.daily_section.presenters.base_block_presenter.IEventsCache.getEvents (Runtime class dictionary)
- gui.impl.lobby.user_missions.hub.tabs.basic.daily_section.presenters.base_block_presenter.IEventsCache - **DECLARES_METHOD** -> gui.impl.lobby.user_missions.hub.tabs.basic.daily_section.presenters.base_block_presenter.IEventsCache.getEconomicsAction (Runtime class dictionary)
- gui.impl.lobby.user_missions.hub.tabs.basic.daily_section.presenters.base_block_presenter.IEventsCache - **DECLARES_METHOD** -> gui.impl.lobby.user_missions.hub.tabs.basic.daily_section.presenters.base_block_presenter.IEventsCache.getLockedQuestTypes (Runtime class dictionary)
- gui.impl.lobby.user_missions.hub.tabs.basic.daily_section.presenters.base_block_presenter.IEventsCache - **DECLARES_METHOD** -> gui.impl.lobby.user_missions.hub.tabs.basic.daily_section.presenters.base_block_presenter.IEventsCache.hasQuestDelayedRewards (Runtime class dictionary)
- gui.impl.lobby.user_missions.hub.tabs.basic.daily_section.presenters.base_block_presenter.IEventsCache - **DECLARES_METHOD** -> gui.impl.lobby.user_missions.hub.tabs.basic.daily_section.presenters.base_block_presenter.IEventsCache.getActions (Runtime class dictionary)
- gui.impl.lobby.user_missions.hub.tabs.basic.daily_section.presenters.base_block_presenter.IEventsCache - **DECLARES_METHOD** -> gui.impl.lobby.user_missions.hub.tabs.basic.daily_section.presenters.base_block_presenter.IEventsCache.getSquadZeroBonuses (Runtime class dictionary)
- gui.impl.lobby.user_missions.hub.tabs.basic.daily_section.presenters.base_block_presenter.IEventsCache - **DECLARES_METHOD** -> gui.impl.lobby.user_missions.hub.tabs.basic.daily_section.presenters.base_block_presenter.IEventsCache.getBalancedSquadBounds (Runtime class dictionary)
- gui.impl.lobby.user_missions.hub.tabs.basic.daily_section.presenters.base_block_presenter.IEventsCache - **DECLARES_METHOD** -> gui.impl.lobby.user_missions.hub.tabs.basic.daily_section.presenters.base_block_presenter.IEventsCache.update (Runtime class dictionary)
- gui.impl.lobby.user_missions.hub.tabs.basic.daily_section.presenters.base_block_presenter.IEventsCache - **DECLARES_METHOD** -> gui.impl.lobby.user_missions.hub.tabs.basic.daily_section.presenters.base_block_presenter.IEventsCache.getAdvisableQuests (Runtime class dictionary)
- gui.impl.lobby.user_missions.hub.tabs.basic.daily_section.presenters.base_block_presenter.IEventsCache - **DECLARES_METHOD** -> gui.impl.lobby.user_missions.hub.tabs.basic.daily_section.presenters.base_block_presenter.IEventsCache.getPersonalMissions (Runtime class dictionary)
- gui.impl.lobby.user_missions.hub.tabs.basic.daily_section.presenters.base_block_presenter.IEventsCache - **DECLARES_METHOD** -> gui.impl.lobby.user_missions.hub.tabs.basic.daily_section.presenters.base_block_presenter.IEventsCache.getQuestsByTokenBonus (Runtime class dictionary)
- gui.impl.lobby.user_missions.hub.tabs.basic.daily_section.presenters.base_block_presenter.IEventsCache - **DECLARES_METHOD** -> gui.impl.lobby.user_missions.hub.tabs.basic.daily_section.presenters.base_block_presenter.IEventsCache.getItemAction (Runtime class dictionary)
- gui.impl.lobby.user_missions.hub.tabs.basic.daily_section.presenters.base_block_presenter.IEventsCache - **DECLARES_METHOD** -> gui.impl.lobby.user_missions.hub.tabs.basic.daily_section.presenters.base_block_presenter.IEventsCache.getBoosterAction (Runtime class dictionary)
- gui.impl.lobby.user_missions.hub.tabs.basic.daily_section.presenters.base_block_presenter.IEventsCache - **DECLARES_METHOD** -> gui.impl.lobby.user_missions.hub.tabs.basic.daily_section.presenters.base_block_presenter.IEventsCache.getDailyEpicQuest (Runtime class dictionary)
- gui.impl.lobby.user_missions.hub.tabs.basic.daily_section.presenters.base_block_presenter.IEventsCache - **DECLARES_METHOD** -> gui.impl.lobby.user_missions.hub.tabs.basic.daily_section.presenters.base_block_presenter.IEventsCache.getSquadPenaltyLevelDistance (Runtime class dictionary)
- gui.impl.lobby.user_missions.hub.tabs.basic.daily_section.presenters.base_block_presenter.IEventsCache - **DECLARES_METHOD** -> gui.impl.lobby.user_missions.hub.tabs.basic.daily_section.presenters.base_block_presenter.IEventsCache.getQuestsDossierBonuses (Runtime class dictionary)
- gui.impl.lobby.user_missions.hub.tabs.basic.daily_section.presenters.base_block_presenter.IEventsCache - **DECLARES_METHOD** -> gui.impl.lobby.user_missions.hub.tabs.basic.daily_section.presenters.base_block_presenter.IEventsCache.getFutureEvents (Runtime class dictionary)
- gui.impl.lobby.user_missions.hub.tabs.basic.daily_section.presenters.base_block_presenter.TabId - **INHERITS** -> frameworks.wulf.view.view_model.ViewModel (Runtime class __bases__)
- gui.impl.lobby.user_missions.hub.tabs.basic.daily_section.presenters.base_block_presenter.TabId - **DECLARES_METHOD** -> gui.impl.lobby.user_missions.hub.tabs.basic.daily_section.presenters.base_block_presenter.TabId._initialize (Runtime class dictionary)
- gui.impl.lobby.user_missions.hub.tabs.basic.daily_section.presenters.base_block_presenter.UserMissionsEvent - **INHERITS** -> gui.shared.event_bus.SharedEvent (Runtime class __bases__)
- gui.impl.lobby.user_missions.hub.tabs.basic.daily_section.presenters.base_block_presenter.TooltipData - **INHERITS** -> __builtin__.tuple (Runtime class __bases__)
- gui.impl.lobby.user_missions.hub.tabs.basic.daily_section.presenters.base_block_presenter.TooltipData - **DECLARES_METHOD** -> gui.impl.lobby.user_missions.hub.tabs.basic.daily_section.presenters.base_block_presenter.TooltipData._make (Runtime class dictionary)
- gui.impl.lobby.user_missions.hub.tabs.basic.daily_section.presenters.base_block_presenter.TooltipData - **DECLARES_PROPERTY** -> gui.impl.lobby.user_missions.hub.tabs.basic.daily_section.presenters.base_block_presenter.TooltipData.specialArgs (Runtime property descriptor)
- gui.impl.lobby.user_missions.hub.tabs.basic.daily_section.presenters.base_block_presenter.TooltipData - **DECLARES_METHOD** -> gui.impl.lobby.user_missions.hub.tabs.basic.daily_section.presenters.base_block_presenter.TooltipData._asdict (Runtime class dictionary)
- gui.impl.lobby.user_missions.hub.tabs.basic.daily_section.presenters.base_block_presenter.TooltipData - **DECLARES_PROPERTY** -> gui.impl.lobby.user_missions.hub.tabs.basic.daily_section.presenters.base_block_presenter.TooltipData.isSpecial (Runtime property descriptor)
- gui.impl.lobby.user_missions.hub.tabs.basic.daily_section.presenters.base_block_presenter.TooltipData - **DECLARES_METHOD** -> gui.impl.lobby.user_missions.hub.tabs.basic.daily_section.presenters.base_block_presenter.TooltipData._replace (Runtime class dictionary)
- gui.impl.lobby.user_missions.hub.tabs.basic.daily_section.presenters.base_block_presenter.TooltipData - **DECLARES_PROPERTY** -> gui.impl.lobby.user_missions.hub.tabs.basic.daily_section.presenters.base_block_presenter.TooltipData.isWulfTooltip (Runtime property descriptor)
- gui.impl.lobby.user_missions.hub.tabs.basic.daily_section.presenters.base_block_presenter.TooltipData - **DECLARES_PROPERTY** -> gui.impl.lobby.user_missions.hub.tabs.basic.daily_section.presenters.base_block_presenter.TooltipData.specialAlias (Runtime property descriptor)
- gui.impl.lobby.user_missions.hub.tabs.basic.daily_section.presenters.base_block_presenter.TooltipData - **DECLARES_PROPERTY** -> gui.impl.lobby.user_missions.hub.tabs.basic.daily_section.presenters.base_block_presenter.TooltipData.tooltip (Runtime property descriptor)
- gui.impl.lobby.user_missions.hub.tabs.basic.daily_section.presenters.base_block_presenter.IGameSessionController - **INHERITS** -> skeletons.gui.game_control.IGameController (Runtime class __bases__)
- gui.impl.lobby.user_missions.hub.tabs.basic.daily_section.presenters.base_block_presenter.IGameSessionController - **DECLARES_PROPERTY** -> gui.impl.lobby.user_missions.hub.tabs.basic.daily_section.presenters.base_block_presenter.IGameSessionController.sessionDuration (Runtime property descriptor)
- gui.impl.lobby.user_missions.hub.tabs.basic.daily_section.presenters.base_block_presenter.IGameSessionController - **DECLARES_METHOD** -> gui.impl.lobby.user_missions.hub.tabs.basic.daily_section.presenters.base_block_presenter.IGameSessionController.incBattlesCounter (Runtime class dictionary)
- gui.impl.lobby.user_missions.hub.tabs.basic.daily_section.presenters.base_block_presenter.IGameSessionController - **DECLARES_PROPERTY** -> gui.impl.lobby.user_missions.hub.tabs.basic.daily_section.presenters.base_block_presenter.IGameSessionController.isPrivateMessagesForbidden (Runtime property descriptor)
- gui.impl.lobby.user_missions.hub.tabs.basic.daily_section.presenters.base_block_presenter.IGameSessionController - **DECLARES_PROPERTY** -> gui.impl.lobby.user_missions.hub.tabs.basic.daily_section.presenters.base_block_presenter.IGameSessionController.privateMessagesRestrictionReason (Runtime property descriptor)
- gui.impl.lobby.user_missions.hub.tabs.basic.daily_section.presenters.base_block_presenter.IGameSessionController - **DECLARES_PROPERTY** -> gui.impl.lobby.user_missions.hub.tabs.basic.daily_section.presenters.base_block_presenter.IGameSessionController.isPlayTimeBlock (Runtime property descriptor)
- gui.impl.lobby.user_missions.hub.tabs.basic.daily_section.presenters.base_block_presenter.IGameSessionController - **DECLARES_METHOD** -> gui.impl.lobby.user_missions.hub.tabs.basic.daily_section.presenters.base_block_presenter.IGameSessionController.getParentControlNotificationMeta (Runtime class dictionary)
- gui.impl.lobby.user_missions.hub.tabs.basic.daily_section.presenters.base_block_presenter.IGameSessionController - **DECLARES_METHOD** -> gui.impl.lobby.user_missions.hub.tabs.basic.daily_section.presenters.base_block_presenter.IGameSessionController.getKickAtTime (Runtime class dictionary)
- gui.impl.lobby.user_missions.hub.tabs.basic.daily_section.presenters.base_block_presenter.IGameSessionController - **DECLARES_METHOD** -> gui.impl.lobby.user_missions.hub.tabs.basic.daily_section.presenters.base_block_presenter.IGameSessionController.getWeeklyPlayTimeLeft (Runtime class dictionary)
- gui.impl.lobby.user_missions.hub.tabs.basic.daily_section.presenters.base_block_presenter.IGameSessionController - **DECLARES_METHOD** -> gui.impl.lobby.user_missions.hub.tabs.basic.daily_section.presenters.base_block_presenter.IGameSessionController.isSessionStartedThisDay (Runtime class dictionary)
- gui.impl.lobby.user_missions.hub.tabs.basic.daily_section.presenters.base_block_presenter.IGameSessionController - **DECLARES_PROPERTY** -> gui.impl.lobby.user_missions.hub.tabs.basic.daily_section.presenters.base_block_presenter.IGameSessionController.isParentControlActive (Runtime property descriptor)
- gui.impl.lobby.user_missions.hub.tabs.basic.daily_section.presenters.base_block_presenter.IGameSessionController - **DECLARES_METHOD** -> gui.impl.lobby.user_missions.hub.tabs.basic.daily_section.presenters.base_block_presenter.IGameSessionController.getCurfewBlockTime (Runtime class dictionary)
- gui.impl.lobby.user_missions.hub.tabs.basic.daily_section.presenters.base_block_presenter.IGameSessionController - **DECLARES_PROPERTY** -> gui.impl.lobby.user_missions.hub.tabs.basic.daily_section.presenters.base_block_presenter.IGameSessionController.battlesCount (Runtime property descriptor)
- gui.impl.lobby.user_missions.hub.tabs.basic.daily_section.presenters.base_block_presenter.IGameSessionController - **DECLARES_PROPERTY** -> gui.impl.lobby.user_missions.hub.tabs.basic.daily_section.presenters.base_block_presenter.IGameSessionController.isNonFriendPrivateMessagesForbidden (Runtime property descriptor)
- gui.impl.lobby.user_missions.hub.tabs.basic.daily_section.presenters.base_block_presenter.IGameSessionController - **DECLARES_PROPERTY** -> gui.impl.lobby.user_missions.hub.tabs.basic.daily_section.presenters.base_block_presenter.IGameSessionController.sessionStartedAt (Runtime property descriptor)
- gui.impl.lobby.user_missions.hub.tabs.basic.daily_section.presenters.base_block_presenter.IGameSessionController - **DECLARES_PROPERTY** -> gui.impl.lobby.user_missions.hub.tabs.basic.daily_section.presenters.base_block_presenter.IGameSessionController.lastBanMsg (Runtime property descriptor)
- gui.impl.lobby.user_missions.hub.tabs.basic.daily_section.presenters.base_block_presenter.IGameSessionController - **DECLARES_METHOD** -> gui.impl.lobby.user_missions.hub.tabs.basic.daily_section.presenters.base_block_presenter.IGameSessionController.getDailyPlayTimeLeft (Runtime class dictionary)
- gui.impl.lobby.user_missions.hub.tabs.basic.daily_section.presenters.base_block_presenter.IGameSessionController - **DECLARES_PROPERTY** -> gui.impl.lobby.user_missions.hub.tabs.basic.daily_section.presenters.base_block_presenter.IGameSessionController.isParentControlEnabled (Runtime property descriptor)
- gui.impl.lobby.user_missions.hub.tabs.basic.daily_section.presenters.base_block_presenter.IGameSessionController - **DECLARES_PROPERTY** -> gui.impl.lobby.user_missions.hub.tabs.basic.daily_section.presenters.base_block_presenter.IGameSessionController.isAdult (Runtime property descriptor)
- gui.impl.lobby.user_missions.hub.tabs.basic.daily_section.presenters.base_block_presenter.EVENT_BUS_SCOPE - **INHERITS** -> __builtin__.object (Runtime class __bases__)
- gui.impl.lobby.user_missions.hub.tabs.basic.daily_section.presenters.base_block_presenter.AdditionalRewardsTooltip - **INHERITS** -> gui.impl.pub.view_impl.ViewImpl (Runtime class __bases__)
- gui.impl.lobby.user_missions.hub.tabs.basic.daily_section.presenters.base_block_presenter.AdditionalRewardsTooltip - **DECLARES_METHOD** -> gui.impl.lobby.user_missions.hub.tabs.basic.daily_section.presenters.base_block_presenter.AdditionalRewardsTooltip._getHeaderWithCount (Runtime class dictionary)
- gui.impl.lobby.user_missions.hub.tabs.basic.daily_section.presenters.base_block_presenter.AdditionalRewardsTooltip - **DECLARES_METHOD** -> gui.impl.lobby.user_missions.hub.tabs.basic.daily_section.presenters.base_block_presenter.AdditionalRewardsTooltip._onLoading (Runtime class dictionary)
- gui.impl.lobby.user_missions.hub.tabs.basic.daily_section.presenters.base_block_presenter.AdditionalRewardsTooltip - **DECLARES_METHOD** -> gui.impl.lobby.user_missions.hub.tabs.basic.daily_section.presenters.base_block_presenter.AdditionalRewardsTooltip._getHeaderCount (Runtime class dictionary)
- gui.impl.lobby.user_missions.hub.tabs.basic.daily_section.presenters.base_block_presenter.AdditionalRewardsTooltip - **DECLARES_PROPERTY** -> gui.impl.lobby.user_missions.hub.tabs.basic.daily_section.presenters.base_block_presenter.AdditionalRewardsTooltip.viewModel (Runtime property descriptor)
- gui.impl.lobby.user_missions.hub.tabs.basic.daily_section.presenters.base_block_presenter.AdditionalRewardsTooltip - **DECLARES_METHOD** -> gui.impl.lobby.user_missions.hub.tabs.basic.daily_section.presenters.base_block_presenter.AdditionalRewardsTooltip._getHeader (Runtime class dictionary)
- gui.impl.lobby.user_missions.hub.tabs.basic.daily_section.presenters.base_block_presenter.AdditionalRewardsTooltip - **DECLARES_METHOD** -> gui.impl.lobby.user_missions.hub.tabs.basic.daily_section.presenters.base_block_presenter.AdditionalRewardsTooltip._fillBonusesArray (Runtime class dictionary)
- gui.impl.lobby.user_missions.hub.tabs.basic.daily_section.presenters.base_block_presenter.ExtendedTextTooltip - **INHERITS** -> gui.impl.pub.view_impl.ViewImpl (Runtime class __bases__)
- gui.impl.lobby.user_missions.hub.tabs.basic.daily_section.presenters.base_block_presenter.ExtendedTextTooltip - **DECLARES_PROPERTY** -> gui.impl.lobby.user_missions.hub.tabs.basic.daily_section.presenters.base_block_presenter.ExtendedTextTooltip.viewModel (Runtime property descriptor)
- gui.impl.lobby.user_missions.hub.tabs.basic.daily_section.presenters.base_block_presenter.ExtendedTextTooltip - **DECLARES_METHOD** -> gui.impl.lobby.user_missions.hub.tabs.basic.daily_section.presenters.base_block_presenter.ExtendedTextTooltip._onLoading (Runtime class dictionary)
- gui.impl.lobby.user_missions.hub.tabs.basic.daily_section.presenters.base_block_presenter - **IMPORTS** -> helpers.dependency (Runtime module namespace reference)
- gui.impl.lobby.user_missions.hub.tabs.basic.daily_section.presenters.base_block_presenter.ViewComponent - **INHERITS** -> gui.impl.pub.view_impl.ViewImpl (Runtime class __bases__)
- gui.impl.lobby.user_missions.hub.tabs.basic.daily_section.presenters.base_block_presenter.ViewComponent - **DECLARES_METHOD** -> gui.impl.lobby.user_missions.hub.tabs.basic.daily_section.presenters.base_block_presenter.ViewComponent.setEnabled (Runtime class dictionary)
- gui.impl.lobby.user_missions.hub.tabs.basic.daily_section.presenters.base_block_presenter.ViewComponent - **DECLARES_METHOD** -> gui.impl.lobby.user_missions.hub.tabs.basic.daily_section.presenters.base_block_presenter.ViewComponent._ViewComponent__constructChildFromFactory (Runtime class dictionary)
- gui.impl.lobby.user_missions.hub.tabs.basic.daily_section.presenters.base_block_presenter.ViewComponent - **DECLARES_METHOD** -> gui.impl.lobby.user_missions.hub.tabs.basic.daily_section.presenters.base_block_presenter.ViewComponent._finalize (Runtime class dictionary)
- gui.impl.lobby.user_missions.hub.tabs.basic.daily_section.presenters.base_block_presenter.ViewComponent - **DECLARES_METHOD** -> gui.impl.lobby.user_missions.hub.tabs.basic.daily_section.presenters.base_block_presenter.ViewComponent._initChildren (Runtime class dictionary)
- gui.impl.lobby.user_missions.hub.tabs.basic.daily_section.presenters.base_block_presenter.ViewComponent - **DECLARES_METHOD** -> gui.impl.lobby.user_missions.hub.tabs.basic.daily_section.presenters.base_block_presenter.ViewComponent._prepareChild (Runtime class dictionary)
- gui.impl.lobby.user_missions.hub.tabs.basic.daily_section.presenters.base_block_presenter.ViewComponent - **DECLARES_PROPERTY** -> gui.impl.lobby.user_missions.hub.tabs.basic.daily_section.presenters.base_block_presenter.ViewComponent.dependencies (Runtime property descriptor)
- gui.impl.lobby.user_missions.hub.tabs.basic.daily_section.presenters.base_block_presenter.ViewComponent - **DECLARES_METHOD** -> gui.impl.lobby.user_missions.hub.tabs.basic.daily_section.presenters.base_block_presenter.ViewComponent.getChildByPosId (Runtime class dictionary)
- gui.impl.lobby.user_missions.hub.tabs.basic.daily_section.presenters.base_block_presenter.ViewComponent - **DECLARES_METHOD** -> gui.impl.lobby.user_missions.hub.tabs.basic.daily_section.presenters.base_block_presenter.ViewComponent._setChild (Runtime class dictionary)
- gui.impl.lobby.user_missions.hub.tabs.basic.daily_section.presenters.base_block_presenter.ViewComponent - **DECLARES_METHOD** -> gui.impl.lobby.user_missions.hub.tabs.basic.daily_section.presenters.base_block_presenter.ViewComponent._registerChild (Runtime class dictionary)
- gui.impl.lobby.user_missions.hub.tabs.basic.daily_section.presenters.base_block_presenter.ViewComponent - **DECLARES_METHOD** -> gui.impl.lobby.user_missions.hub.tabs.basic.daily_section.presenters.base_block_presenter.ViewComponent._constructChild (Runtime class dictionary)
- gui.impl.lobby.user_missions.hub.tabs.basic.daily_section.presenters.base_block_presenter.ViewComponent - **DECLARES_METHOD** -> gui.impl.lobby.user_missions.hub.tabs.basic.daily_section.presenters.base_block_presenter.ViewComponent.prepare (Runtime class dictionary)
- gui.impl.lobby.user_missions.hub.tabs.basic.daily_section.presenters.base_block_presenter.ViewComponent - **DECLARES_METHOD** -> gui.impl.lobby.user_missions.hub.tabs.basic.daily_section.presenters.base_block_presenter.ViewComponent._onLoading (Runtime class dictionary)
- gui.impl.lobby.user_missions.hub.tabs.basic.daily_section.presenters.base_block_presenter.ViewComponent - **DECLARES_METHOD** -> gui.impl.lobby.user_missions.hub.tabs.basic.daily_section.presenters.base_block_presenter.ViewComponent._prepareChildren (Runtime class dictionary)
- gui.impl.lobby.user_missions.hub.tabs.basic.daily_section.presenters.base_block_presenter.ViewComponent - **DECLARES_METHOD** -> gui.impl.lobby.user_missions.hub.tabs.basic.daily_section.presenters.base_block_presenter.ViewComponent._removeChildren (Runtime class dictionary)
- gui.impl.lobby.user_missions.hub.tabs.basic.daily_section.presenters.base_block_presenter.ViewComponent - **DECLARES_METHOD** -> gui.impl.lobby.user_missions.hub.tabs.basic.daily_section.presenters.base_block_presenter.ViewComponent._getChildComponents (Runtime class dictionary)
- gui.impl.lobby.user_missions.hub.tabs.basic.daily_section.presenters.base_block_presenter.ViewComponent - **DECLARES_METHOD** -> gui.impl.lobby.user_missions.hub.tabs.basic.daily_section.presenters.base_block_presenter.ViewComponent._unregisterChild (Runtime class dictionary)
- gui.impl.lobby.user_missions.hub.tabs.basic.daily_section.presenters.base_block_presenter.ViewComponent - **DECLARES_METHOD** -> gui.impl.lobby.user_missions.hub.tabs.basic.daily_section.presenters.base_block_presenter.ViewComponent._getRoot (Runtime class dictionary)
- gui.impl.lobby.user_missions.hub.tabs.basic.daily_section.presenters.base_block_presenter.ViewComponent - **DECLARES_PROPERTY** -> gui.impl.lobby.user_missions.hub.tabs.basic.daily_section.presenters.base_block_presenter.ViewComponent.dependents (Runtime property descriptor)
- gui.impl.lobby.user_missions.hub.tabs.basic.daily_section.presenters.base_block_presenter.ViewComponent - **DECLARES_METHOD** -> gui.impl.lobby.user_missions.hub.tabs.basic.daily_section.presenters.base_block_presenter.ViewComponent._getChild (Runtime class dictionary)
- gui.impl.lobby.user_missions.hub.tabs.basic.daily_section.presenters.base_block_presenter.ViewComponent - **DECLARES_METHOD** -> gui.impl.lobby.user_missions.hub.tabs.basic.daily_section.presenters.base_block_presenter.ViewComponent.isEnabled (Runtime class dictionary)
- gui.impl.lobby.user_missions.hub.tabs.basic.daily_section.presenters.base_block_presenter.ViewComponent - **DECLARES_METHOD** -> gui.impl.lobby.user_missions.hub.tabs.basic.daily_section.presenters.base_block_presenter.ViewComponent._ViewComponent__onChildEnabledChanged (Runtime class dictionary)
- gui.impl.lobby.user_missions.hub.tabs.basic.daily_section.presenters.base_block_presenter.BaseBlockPresenter - **INHERITS** -> gui.impl.lobby.user_missions.hub.update_children_mixin.UpdateChildrenMixin (Runtime class __bases__)
- gui.impl.lobby.user_missions.hub.tabs.basic.daily_section.presenters.base_block_presenter.BaseBlockPresenter - **INHERITS** -> gui.impl.pub.view_component.ViewComponent (Runtime class __bases__)
- gui.impl.lobby.user_missions.hub.tabs.basic.daily_section.presenters.base_block_presenter.BaseBlockPresenter - **DECLARES_METHOD** -> gui.impl.lobby.user_missions.hub.tabs.basic.daily_section.presenters.base_block_presenter.BaseBlockPresenter._getListeners (Runtime class dictionary)
- gui.impl.lobby.user_missions.hub.tabs.basic.daily_section.presenters.base_block_presenter.BaseBlockPresenter - **DECLARES_METHOD** -> gui.impl.lobby.user_missions.hub.tabs.basic.daily_section.presenters.base_block_presenter.BaseBlockPresenter._onSyncCompleted (Runtime class dictionary)
- gui.impl.lobby.user_missions.hub.tabs.basic.daily_section.presenters.base_block_presenter.BaseBlockPresenter - **DECLARES_METHOD** -> gui.impl.lobby.user_missions.hub.tabs.basic.daily_section.presenters.base_block_presenter.BaseBlockPresenter._getCallbacks (Runtime class dictionary)
- gui.impl.lobby.user_missions.hub.tabs.basic.daily_section.presenters.base_block_presenter.BaseBlockPresenter - **DECLARES_PROPERTY** -> gui.impl.lobby.user_missions.hub.tabs.basic.daily_section.presenters.base_block_presenter.BaseBlockPresenter.isInRequiredTab (Runtime property descriptor)
- gui.impl.lobby.user_missions.hub.tabs.basic.daily_section.presenters.base_block_presenter.BaseBlockPresenter - **DECLARES_METHOD** -> gui.impl.lobby.user_missions.hub.tabs.basic.daily_section.presenters.base_block_presenter.BaseBlockPresenter._BaseBlockPresenter__onTabChange (Runtime class dictionary)
- gui.impl.lobby.user_missions.hub.tabs.basic.daily_section.presenters.base_block_presenter.BaseBlockPresenter - **DECLARES_METHOD** -> gui.impl.lobby.user_missions.hub.tabs.basic.daily_section.presenters.base_block_presenter.BaseBlockPresenter._finalize (Runtime class dictionary)
- gui.impl.lobby.user_missions.hub.tabs.basic.daily_section.presenters.base_block_presenter.BaseBlockPresenter - **DECLARES_METHOD** -> gui.impl.lobby.user_missions.hub.tabs.basic.daily_section.presenters.base_block_presenter.BaseBlockPresenter._getEvents (Runtime class dictionary)
- gui.impl.lobby.user_missions.hub.tabs.basic.daily_section.presenters.base_block_presenter.BaseBlockPresenter - **DECLARES_METHOD** -> gui.impl.lobby.user_missions.hub.tabs.basic.daily_section.presenters.base_block_presenter.BaseBlockPresenter._onLeaveTab (Runtime class dictionary)
- gui.impl.lobby.user_missions.hub.tabs.basic.daily_section.presenters.base_block_presenter.BaseBlockPresenter - **DECLARES_METHOD** -> gui.impl.lobby.user_missions.hub.tabs.basic.daily_section.presenters.base_block_presenter.BaseBlockPresenter._getTooltipData (Runtime class dictionary)
- gui.impl.lobby.user_missions.hub.tabs.basic.daily_section.presenters.base_block_presenter.BaseBlockPresenter - **DECLARES_METHOD** -> gui.impl.lobby.user_missions.hub.tabs.basic.daily_section.presenters.base_block_presenter.BaseBlockPresenter.createToolTip (Runtime class dictionary)
- gui.impl.lobby.user_missions.hub.tabs.basic.daily_section.presenters.base_block_presenter.BaseBlockPresenter - **DECLARES_METHOD** -> gui.impl.lobby.user_missions.hub.tabs.basic.daily_section.presenters.base_block_presenter.BaseBlockPresenter.createToolTipContent (Runtime class dictionary)
- gui.impl.lobby.user_missions.hub.tabs.basic.daily_section.presenters.base_block_presenter.BaseBlockPresenter - **DECLARES_METHOD** -> gui.impl.lobby.user_missions.hub.tabs.basic.daily_section.presenters.base_block_presenter.BaseBlockPresenter._markQuestsAsVisited (Runtime class dictionary)
- gui.impl.lobby.user_missions.hub.tabs.basic.daily_section.presenters.base_block_presenter.BaseBlockPresenter - **DECLARES_METHOD** -> gui.impl.lobby.user_missions.hub.tabs.basic.daily_section.presenters.base_block_presenter.BaseBlockPresenter._onLoaded (Runtime class dictionary)
- gui.impl.lobby.user_missions.hub.tabs.basic.daily_section.presenters.base_block_presenter.UpdateChildrenMixin - **INHERITS** -> gui.impl.pub.view_component.ViewComponent (Runtime class __bases__)
- gui.impl.lobby.user_missions.hub.tabs.basic.daily_section.presenters.base_block_presenter.UpdateChildrenMixin - **DECLARES_METHOD** -> gui.impl.lobby.user_missions.hub.tabs.basic.daily_section.presenters.base_block_presenter.UpdateChildrenMixin.update (Runtime class dictionary)