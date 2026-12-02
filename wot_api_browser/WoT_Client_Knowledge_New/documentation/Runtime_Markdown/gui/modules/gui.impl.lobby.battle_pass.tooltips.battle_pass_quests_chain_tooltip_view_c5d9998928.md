# gui.impl.lobby.battle_pass.tooltips.battle_pass_quests_chain_tooltip_view

- **Source:** REPL
- **Source Status:** CONFIRMED
- **Topic:** User Interface
- **Identifier:** REPL://module/gui.impl.lobby.battle_pass.tooltips.battle_pass_quests_chain_tooltip_view
- **Objects:** 121
- **Updated:** 2026-12-02 11:10:46

## Objects

### gui.impl.lobby.battle_pass.tooltips.battle_pass_quests_chain_tooltip_view

- Type: module
- Evidence Levels: CONFIRMED

**Representation:**

scripts/client/gui/impl/lobby/battle_pass/tooltips/battle_pass_quests_chain_tooltip_view.pyc

**Attributes and Metadata (JSON):**

{
  "attribute_count": 17, 
  "attribute_names": [
    "BattlePassQuestsChainTooltipView", 
    "BattlePassQuestsChainTooltipViewModel", 
    "IEventsCache", 
    "KeyValueModel", 
    "R", 
    "UserListModel", 
    "ViewImpl", 
    "ViewSettings", 
    "absolute_import", 
    "dependency", 
    "first"
  ]
}

**Additional Topics:** Battle Logic, Equipment and Consumables, Missions and Objectives

### gui.impl.lobby.battle_pass.tooltips.battle_pass_quests_chain_tooltip_view.BattlePassQuestsChainTooltipView

- Type: class
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "attribute_count": 15, 
  "attribute_names": [
    "_BattlePassQuestsChainTooltipView__eventsCache", 
    "_BattlePassQuestsChainTooltipView__getBonuses", 
    "_BattlePassQuestsChainTooltipView__setRewards", 
    "_BattlePassQuestsChainTooltipView__token", 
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

**Additional Topics:** Battle Logic, Equipment and Consumables, Missions and Objectives

### gui.impl.lobby.battle_pass.tooltips.battle_pass_quests_chain_tooltip_view.BattlePassQuestsChainTooltipView._BattlePassQuestsChainTooltipView__getBonuses

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.battle_pass.tooltips.battle_pass_quests_chain_tooltip_view.BattlePassQuestsChainTooltipView"
}

**Additional Topics:** Battle Logic, Equipment and Consumables, Missions and Objectives

### gui.impl.lobby.battle_pass.tooltips.battle_pass_quests_chain_tooltip_view.BattlePassQuestsChainTooltipView._BattlePassQuestsChainTooltipView__setRewards

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, rewardsVM)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.battle_pass.tooltips.battle_pass_quests_chain_tooltip_view.BattlePassQuestsChainTooltipView"
}

**Additional Topics:** Battle Logic, Equipment and Consumables, Missions and Objectives, Progression and Economy

### gui.impl.lobby.battle_pass.tooltips.battle_pass_quests_chain_tooltip_view.BattlePassQuestsChainTooltipView._onLoading

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, *args, **kwargs)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.battle_pass.tooltips.battle_pass_quests_chain_tooltip_view.BattlePassQuestsChainTooltipView"
}

**Additional Topics:** Battle Logic, Equipment and Consumables, Missions and Objectives

### gui.impl.lobby.battle_pass.tooltips.battle_pass_quests_chain_tooltip_view.BattlePassQuestsChainTooltipView.viewModel

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.impl.lobby.battle_pass.tooltips.battle_pass_quests_chain_tooltip_view.BattlePassQuestsChainTooltipView"
}

**Additional Topics:** Battle Logic, Battle Modes and Scenarios, Equipment and Consumables, Missions and Objectives

### gui.impl.lobby.battle_pass.tooltips.battle_pass_quests_chain_tooltip_view.BattlePassQuestsChainTooltipViewModel

- Type: class
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "attribute_count": 7, 
  "attribute_names": [
    "_initialize", 
    "getRewardsType", 
    "rewards"
  ], 
  "bases": [
    "frameworks.wulf.view.view_model.ViewModel"
  ]
}

**Additional Topics:** Battle Logic, Battle Modes and Scenarios, Equipment and Consumables, Missions and Objectives

### gui.impl.lobby.battle_pass.tooltips.battle_pass_quests_chain_tooltip_view.BattlePassQuestsChainTooltipViewModel._initialize

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.battle_pass.tooltips.battle_pass_quests_chain_tooltip_view.BattlePassQuestsChainTooltipViewModel"
}

**Additional Topics:** Battle Logic, Battle Modes and Scenarios, Equipment and Consumables, Missions and Objectives

### gui.impl.lobby.battle_pass.tooltips.battle_pass_quests_chain_tooltip_view.BattlePassQuestsChainTooltipViewModel.getRewardsType

- Type: method
- Evidence Levels: CONFIRMED
- Signature: ()

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.battle_pass.tooltips.battle_pass_quests_chain_tooltip_view.BattlePassQuestsChainTooltipViewModel"
}

**Additional Topics:** Battle Logic, Battle Modes and Scenarios, Equipment and Consumables, Missions and Objectives

### gui.impl.lobby.battle_pass.tooltips.battle_pass_quests_chain_tooltip_view.BattlePassQuestsChainTooltipViewModel.rewards

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.impl.lobby.battle_pass.tooltips.battle_pass_quests_chain_tooltip_view.BattlePassQuestsChainTooltipViewModel"
}

**Additional Topics:** Battle Logic, Battle Modes and Scenarios, Equipment and Consumables, Missions and Objectives

### gui.impl.lobby.battle_pass.tooltips.battle_pass_quests_chain_tooltip_view.IEventsCache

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

**Additional Topics:** Battle Logic, Equipment and Consumables, Events and Handlers, Missions and Objectives

### gui.impl.lobby.battle_pass.tooltips.battle_pass_quests_chain_tooltip_view.IEventsCache.clear

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.battle_pass.tooltips.battle_pass_quests_chain_tooltip_view.IEventsCache"
}

**Additional Topics:** Battle Logic, Equipment and Consumables, Events and Handlers, Missions and Objectives

### gui.impl.lobby.battle_pass.tooltips.battle_pass_quests_chain_tooltip_view.IEventsCache.dailyQuests

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.impl.lobby.battle_pass.tooltips.battle_pass_quests_chain_tooltip_view.IEventsCache"
}

**Additional Topics:** Battle Logic, Equipment and Consumables, Events and Handlers, Missions and Objectives

### gui.impl.lobby.battle_pass.tooltips.battle_pass_quests_chain_tooltip_view.IEventsCache.fini

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.battle_pass.tooltips.battle_pass_quests_chain_tooltip_view.IEventsCache"
}

**Additional Topics:** Battle Logic, Equipment and Consumables, Events and Handlers, Missions and Objectives

### gui.impl.lobby.battle_pass.tooltips.battle_pass_quests_chain_tooltip_view.IEventsCache.getActionEntities

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.battle_pass.tooltips.battle_pass_quests_chain_tooltip_view.IEventsCache"
}

**Additional Topics:** Battle Logic, Equipment and Consumables, Events and Handlers, Missions and Objectives

### gui.impl.lobby.battle_pass.tooltips.battle_pass_quests_chain_tooltip_view.IEventsCache.getActions

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.battle_pass.tooltips.battle_pass_quests_chain_tooltip_view.IEventsCache"
}

**Additional Topics:** Battle Logic, Equipment and Consumables, Events and Handlers, Missions and Objectives

### gui.impl.lobby.battle_pass.tooltips.battle_pass_quests_chain_tooltip_view.IEventsCache.getActiveQuests

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.battle_pass.tooltips.battle_pass_quests_chain_tooltip_view.IEventsCache"
}

**Additional Topics:** Battle Logic, Equipment and Consumables, Events and Handlers, Missions and Objectives

### gui.impl.lobby.battle_pass.tooltips.battle_pass_quests_chain_tooltip_view.IEventsCache.getAdvisableQuests

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.battle_pass.tooltips.battle_pass_quests_chain_tooltip_view.IEventsCache"
}

**Additional Topics:** Battle Logic, Equipment and Consumables, Events and Handlers, Missions and Objectives

### gui.impl.lobby.battle_pass.tooltips.battle_pass_quests_chain_tooltip_view.IEventsCache.getAffectedAction

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, item)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.battle_pass.tooltips.battle_pass_quests_chain_tooltip_view.IEventsCache"
}

**Additional Topics:** Battle Logic, Equipment and Consumables, Events and Handlers, Missions and Objectives

### gui.impl.lobby.battle_pass.tooltips.battle_pass_quests_chain_tooltip_view.IEventsCache.getAllEvents

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.battle_pass.tooltips.battle_pass_quests_chain_tooltip_view.IEventsCache"
}

**Additional Topics:** Battle Logic, Equipment and Consumables, Events and Handlers, Missions and Objectives

### gui.impl.lobby.battle_pass.tooltips.battle_pass_quests_chain_tooltip_view.IEventsCache.getAllQuests

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.battle_pass.tooltips.battle_pass_quests_chain_tooltip_view.IEventsCache"
}

**Additional Topics:** Battle Logic, Equipment and Consumables, Events and Handlers, Missions and Objectives

### gui.impl.lobby.battle_pass.tooltips.battle_pass_quests_chain_tooltip_view.IEventsCache.getAnnouncedActions

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.battle_pass.tooltips.battle_pass_quests_chain_tooltip_view.IEventsCache"
}

**Additional Topics:** Battle Logic, Equipment and Consumables, Events and Handlers, Missions and Objectives

### gui.impl.lobby.battle_pass.tooltips.battle_pass_quests_chain_tooltip_view.IEventsCache.getBalancedSquadBounds

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.battle_pass.tooltips.battle_pass_quests_chain_tooltip_view.IEventsCache"
}

**Additional Topics:** Battle Logic, Equipment and Consumables, Events and Handlers, Missions and Objectives

### gui.impl.lobby.battle_pass.tooltips.battle_pass_quests_chain_tooltip_view.IEventsCache.getBattleQuests

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.battle_pass.tooltips.battle_pass_quests_chain_tooltip_view.IEventsCache"
}

**Additional Topics:** Battle Logic, Equipment and Consumables, Events and Handlers, Missions and Objectives

### gui.impl.lobby.battle_pass.tooltips.battle_pass_quests_chain_tooltip_view.IEventsCache.getBoosterAction

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.battle_pass.tooltips.battle_pass_quests_chain_tooltip_view.IEventsCache"
}

**Additional Topics:** Equipment and Consumables, Battle Logic, Events and Handlers, Missions and Objectives

### gui.impl.lobby.battle_pass.tooltips.battle_pass_quests_chain_tooltip_view.IEventsCache.getCompensation

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, tokenID)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.battle_pass.tooltips.battle_pass_quests_chain_tooltip_view.IEventsCache"
}

**Additional Topics:** Battle Logic, Equipment and Consumables, Events and Handlers, Missions and Objectives

### gui.impl.lobby.battle_pass.tooltips.battle_pass_quests_chain_tooltip_view.IEventsCache.getCurrentEvents

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.battle_pass.tooltips.battle_pass_quests_chain_tooltip_view.IEventsCache"
}

**Additional Topics:** Battle Logic, Equipment and Consumables, Events and Handlers, Missions and Objectives

### gui.impl.lobby.battle_pass.tooltips.battle_pass_quests_chain_tooltip_view.IEventsCache.getDailyEpicQuest

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.battle_pass.tooltips.battle_pass_quests_chain_tooltip_view.IEventsCache"
}

**Additional Topics:** Battle Logic, Equipment and Consumables, Events and Handlers, Missions and Objectives

### gui.impl.lobby.battle_pass.tooltips.battle_pass_quests_chain_tooltip_view.IEventsCache.getDailyQuests

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.battle_pass.tooltips.battle_pass_quests_chain_tooltip_view.IEventsCache"
}

**Additional Topics:** Battle Logic, Equipment and Consumables, Events and Handlers, Missions and Objectives

### gui.impl.lobby.battle_pass.tooltips.battle_pass_quests_chain_tooltip_view.IEventsCache.getEconomicsAction

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, name)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.battle_pass.tooltips.battle_pass_quests_chain_tooltip_view.IEventsCache"
}

**Additional Topics:** Battle Logic, Equipment and Consumables, Events and Handlers, Missions and Objectives

### gui.impl.lobby.battle_pass.tooltips.battle_pass_quests_chain_tooltip_view.IEventsCache.getEvents

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.battle_pass.tooltips.battle_pass_quests_chain_tooltip_view.IEventsCache"
}

**Additional Topics:** Battle Logic, Equipment and Consumables, Events and Handlers, Missions and Objectives

### gui.impl.lobby.battle_pass.tooltips.battle_pass_quests_chain_tooltip_view.IEventsCache.getFutureEvents

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.battle_pass.tooltips.battle_pass_quests_chain_tooltip_view.IEventsCache"
}

**Additional Topics:** Battle Logic, Equipment and Consumables, Events and Handlers, Missions and Objectives

### gui.impl.lobby.battle_pass.tooltips.battle_pass_quests_chain_tooltip_view.IEventsCache.getGroups

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.battle_pass.tooltips.battle_pass_quests_chain_tooltip_view.IEventsCache"
}

**Additional Topics:** Battle Logic, Equipment and Consumables, Events and Handlers, Missions and Objectives

### gui.impl.lobby.battle_pass.tooltips.battle_pass_quests_chain_tooltip_view.IEventsCache.getHiddenQuests

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.battle_pass.tooltips.battle_pass_quests_chain_tooltip_view.IEventsCache"
}

**Additional Topics:** Battle Logic, Equipment and Consumables, Events and Handlers, Missions and Objectives

### gui.impl.lobby.battle_pass.tooltips.battle_pass_quests_chain_tooltip_view.IEventsCache.getItemAction

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.battle_pass.tooltips.battle_pass_quests_chain_tooltip_view.IEventsCache"
}

**Additional Topics:** Battle Logic, Equipment and Consumables, Events and Handlers, Missions and Objectives

### gui.impl.lobby.battle_pass.tooltips.battle_pass_quests_chain_tooltip_view.IEventsCache.getLobbyHeaderTabCounter

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.battle_pass.tooltips.battle_pass_quests_chain_tooltip_view.IEventsCache"
}

**Additional Topics:** Statistics and Analytics, Battle Logic, Equipment and Consumables, Events and Handlers

### gui.impl.lobby.battle_pass.tooltips.battle_pass_quests_chain_tooltip_view.IEventsCache.getLockedPersonalMissions

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.battle_pass.tooltips.battle_pass_quests_chain_tooltip_view.IEventsCache"
}

**Additional Topics:** Missions and Objectives

### gui.impl.lobby.battle_pass.tooltips.battle_pass_quests_chain_tooltip_view.IEventsCache.getLockedQuestTypes

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, branch)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.battle_pass.tooltips.battle_pass_quests_chain_tooltip_view.IEventsCache"
}

**Additional Topics:** Battle Logic, Equipment and Consumables, Events and Handlers, Missions and Objectives

### gui.impl.lobby.battle_pass.tooltips.battle_pass_quests_chain_tooltip_view.IEventsCache.getMotiveQuests

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.battle_pass.tooltips.battle_pass_quests_chain_tooltip_view.IEventsCache"
}

**Additional Topics:** Battle Logic, Equipment and Consumables, Events and Handlers, Missions and Objectives

### gui.impl.lobby.battle_pass.tooltips.battle_pass_quests_chain_tooltip_view.IEventsCache.getPersonalMissions

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.battle_pass.tooltips.battle_pass_quests_chain_tooltip_view.IEventsCache"
}

**Additional Topics:** Missions and Objectives

### gui.impl.lobby.battle_pass.tooltips.battle_pass_quests_chain_tooltip_view.IEventsCache.getPremiumQuests

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.battle_pass.tooltips.battle_pass_quests_chain_tooltip_view.IEventsCache"
}

**Additional Topics:** Battle Logic, Equipment and Consumables, Events and Handlers, Missions and Objectives

### gui.impl.lobby.battle_pass.tooltips.battle_pass_quests_chain_tooltip_view.IEventsCache.getProgressiveReward

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.battle_pass.tooltips.battle_pass_quests_chain_tooltip_view.IEventsCache"
}

**Additional Topics:** Battle Logic, Equipment and Consumables, Events and Handlers, Missions and Objectives

### gui.impl.lobby.battle_pass.tooltips.battle_pass_quests_chain_tooltip_view.IEventsCache.getQuestByID

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, qID)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.battle_pass.tooltips.battle_pass_quests_chain_tooltip_view.IEventsCache"
}

**Additional Topics:** Battle Logic, Equipment and Consumables, Events and Handlers, Missions and Objectives

### gui.impl.lobby.battle_pass.tooltips.battle_pass_quests_chain_tooltip_view.IEventsCache.getQuests

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.battle_pass.tooltips.battle_pass_quests_chain_tooltip_view.IEventsCache"
}

**Additional Topics:** Battle Logic, Equipment and Consumables, Events and Handlers, Missions and Objectives

### gui.impl.lobby.battle_pass.tooltips.battle_pass_quests_chain_tooltip_view.IEventsCache.getQuestsByIDs

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, qIDs)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.battle_pass.tooltips.battle_pass_quests_chain_tooltip_view.IEventsCache"
}

**Additional Topics:** Battle Logic, Equipment and Consumables, Events and Handlers, Missions and Objectives

### gui.impl.lobby.battle_pass.tooltips.battle_pass_quests_chain_tooltip_view.IEventsCache.getQuestsByTokenBonus

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, token)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.battle_pass.tooltips.battle_pass_quests_chain_tooltip_view.IEventsCache"
}

**Additional Topics:** Battle Logic, Equipment and Consumables, Events and Handlers, Missions and Objectives

### gui.impl.lobby.battle_pass.tooltips.battle_pass_quests_chain_tooltip_view.IEventsCache.getQuestsByTokenRequirement

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, token)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.battle_pass.tooltips.battle_pass_quests_chain_tooltip_view.IEventsCache"
}

**Additional Topics:** Battle Logic, Equipment and Consumables, Events and Handlers, Missions and Objectives

### gui.impl.lobby.battle_pass.tooltips.battle_pass_quests_chain_tooltip_view.IEventsCache.getQuestsDossierBonuses

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.battle_pass.tooltips.battle_pass_quests_chain_tooltip_view.IEventsCache"
}

**Additional Topics:** Battle Logic, Equipment and Consumables, Events and Handlers, Missions and Objectives

### gui.impl.lobby.battle_pass.tooltips.battle_pass_quests_chain_tooltip_view.IEventsCache.getRankedQuests

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.battle_pass.tooltips.battle_pass_quests_chain_tooltip_view.IEventsCache"
}

**Additional Topics:** Battle Logic, Battle Modes and Scenarios, Equipment and Consumables, Events and Handlers

### gui.impl.lobby.battle_pass.tooltips.battle_pass_quests_chain_tooltip_view.IEventsCache.getRentAction

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, item, rentPackage)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.battle_pass.tooltips.battle_pass_quests_chain_tooltip_view.IEventsCache"
}

**Additional Topics:** Battle Logic, Equipment and Consumables, Events and Handlers, Missions and Objectives

### gui.impl.lobby.battle_pass.tooltips.battle_pass_quests_chain_tooltip_view.IEventsCache.getSquadBonusLevelDistance

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.battle_pass.tooltips.battle_pass_quests_chain_tooltip_view.IEventsCache"
}

**Additional Topics:** Battle Logic, Equipment and Consumables, Events and Handlers, Missions and Objectives

### gui.impl.lobby.battle_pass.tooltips.battle_pass_quests_chain_tooltip_view.IEventsCache.getSquadPenaltyLevelDistance

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.battle_pass.tooltips.battle_pass_quests_chain_tooltip_view.IEventsCache"
}

**Additional Topics:** Battle Logic, Equipment and Consumables, Events and Handlers, Missions and Objectives

### gui.impl.lobby.battle_pass.tooltips.battle_pass_quests_chain_tooltip_view.IEventsCache.getSquadXPFactor

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.battle_pass.tooltips.battle_pass_quests_chain_tooltip_view.IEventsCache"
}

**Additional Topics:** Battle Logic, Equipment and Consumables, Events and Handlers, Missions and Objectives

### gui.impl.lobby.battle_pass.tooltips.battle_pass_quests_chain_tooltip_view.IEventsCache.getSquadZeroBonuses

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.battle_pass.tooltips.battle_pass_quests_chain_tooltip_view.IEventsCache"
}

**Additional Topics:** Battle Logic, Equipment and Consumables, Events and Handlers, Missions and Objectives

### gui.impl.lobby.battle_pass.tooltips.battle_pass_quests_chain_tooltip_view.IEventsCache.getUngroupedBasicQuestByID

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, qID)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.battle_pass.tooltips.battle_pass_quests_chain_tooltip_view.IEventsCache"
}

**Additional Topics:** Battle Logic, Equipment and Consumables, Events and Handlers, Missions and Objectives

### gui.impl.lobby.battle_pass.tooltips.battle_pass_quests_chain_tooltip_view.IEventsCache.getWeeklyQuests

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.battle_pass.tooltips.battle_pass_quests_chain_tooltip_view.IEventsCache"
}

**Additional Topics:** Battle Logic, Equipment and Consumables, Events and Handlers, Missions and Objectives

### gui.impl.lobby.battle_pass.tooltips.battle_pass_quests_chain_tooltip_view.IEventsCache.hasQuestDelayedRewards

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, questID)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.battle_pass.tooltips.battle_pass_quests_chain_tooltip_view.IEventsCache"
}

**Additional Topics:** Battle Logic, Equipment and Consumables, Events and Handlers, Missions and Objectives

### gui.impl.lobby.battle_pass.tooltips.battle_pass_quests_chain_tooltip_view.IEventsCache.init

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.battle_pass.tooltips.battle_pass_quests_chain_tooltip_view.IEventsCache"
}

**Additional Topics:** Battle Logic, Equipment and Consumables, Events and Handlers, Missions and Objectives

### gui.impl.lobby.battle_pass.tooltips.battle_pass_quests_chain_tooltip_view.IEventsCache.isBalancedSquadEnabled

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.battle_pass.tooltips.battle_pass_quests_chain_tooltip_view.IEventsCache"
}

**Additional Topics:** Battle Logic, Equipment and Consumables, Events and Handlers, Missions and Objectives

### gui.impl.lobby.battle_pass.tooltips.battle_pass_quests_chain_tooltip_view.IEventsCache.isSquadXpFactorsEnabled

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.battle_pass.tooltips.battle_pass_quests_chain_tooltip_view.IEventsCache"
}

**Additional Topics:** Battle Logic, Equipment and Consumables, Events and Handlers, Missions and Objectives

### gui.impl.lobby.battle_pass.tooltips.battle_pass_quests_chain_tooltip_view.IEventsCache.isStarted

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.impl.lobby.battle_pass.tooltips.battle_pass_quests_chain_tooltip_view.IEventsCache"
}

**Additional Topics:** Battle Logic, Equipment and Consumables, Events and Handlers, Missions and Objectives

### gui.impl.lobby.battle_pass.tooltips.battle_pass_quests_chain_tooltip_view.IEventsCache.prefetcher

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.impl.lobby.battle_pass.tooltips.battle_pass_quests_chain_tooltip_view.IEventsCache"
}

**Additional Topics:** Battle Logic, Equipment and Consumables, Events and Handlers, Missions and Objectives

### gui.impl.lobby.battle_pass.tooltips.battle_pass_quests_chain_tooltip_view.IEventsCache.questsProgress

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.impl.lobby.battle_pass.tooltips.battle_pass_quests_chain_tooltip_view.IEventsCache"
}

**Additional Topics:** Battle Logic, Equipment and Consumables, Events and Handlers, Missions and Objectives

### gui.impl.lobby.battle_pass.tooltips.battle_pass_quests_chain_tooltip_view.IEventsCache.start

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.battle_pass.tooltips.battle_pass_quests_chain_tooltip_view.IEventsCache"
}

**Additional Topics:** Battle Logic, Equipment and Consumables, Events and Handlers, Missions and Objectives

### gui.impl.lobby.battle_pass.tooltips.battle_pass_quests_chain_tooltip_view.IEventsCache.stop

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.battle_pass.tooltips.battle_pass_quests_chain_tooltip_view.IEventsCache"
}

**Additional Topics:** Battle Logic, Equipment and Consumables, Events and Handlers, Missions and Objectives

### gui.impl.lobby.battle_pass.tooltips.battle_pass_quests_chain_tooltip_view.IEventsCache.update

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.battle_pass.tooltips.battle_pass_quests_chain_tooltip_view.IEventsCache"
}

**Additional Topics:** Battle Logic, Equipment and Consumables, Events and Handlers, Missions and Objectives

### gui.impl.lobby.battle_pass.tooltips.battle_pass_quests_chain_tooltip_view.IEventsCache.waitForSync

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.impl.lobby.battle_pass.tooltips.battle_pass_quests_chain_tooltip_view.IEventsCache"
}

**Additional Topics:** Battle Logic, Client-Server Communication, Equipment and Consumables, Events and Handlers

### gui.impl.lobby.battle_pass.tooltips.battle_pass_quests_chain_tooltip_view.KeyValueModel

- Type: class
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "attribute_count": 9, 
  "attribute_names": [
    "_initialize", 
    "getKey", 
    "getValue", 
    "setKey", 
    "setValue"
  ], 
  "bases": [
    "frameworks.wulf.view.view_model.ViewModel"
  ]
}

**Additional Topics:** Battle Logic, Battle Modes and Scenarios, Equipment and Consumables, Missions and Objectives

### gui.impl.lobby.battle_pass.tooltips.battle_pass_quests_chain_tooltip_view.KeyValueModel._initialize

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.battle_pass.tooltips.battle_pass_quests_chain_tooltip_view.KeyValueModel"
}

**Additional Topics:** Battle Logic, Battle Modes and Scenarios, Equipment and Consumables, Missions and Objectives

### gui.impl.lobby.battle_pass.tooltips.battle_pass_quests_chain_tooltip_view.KeyValueModel.getKey

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.battle_pass.tooltips.battle_pass_quests_chain_tooltip_view.KeyValueModel"
}

**Additional Topics:** Battle Logic, Battle Modes and Scenarios, Equipment and Consumables, Missions and Objectives

### gui.impl.lobby.battle_pass.tooltips.battle_pass_quests_chain_tooltip_view.KeyValueModel.getValue

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.battle_pass.tooltips.battle_pass_quests_chain_tooltip_view.KeyValueModel"
}

**Additional Topics:** Battle Logic, Battle Modes and Scenarios, Equipment and Consumables, Missions and Objectives

### gui.impl.lobby.battle_pass.tooltips.battle_pass_quests_chain_tooltip_view.KeyValueModel.setKey

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, value)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.battle_pass.tooltips.battle_pass_quests_chain_tooltip_view.KeyValueModel"
}

**Additional Topics:** Battle Logic, Battle Modes and Scenarios, Equipment and Consumables, Missions and Objectives

### gui.impl.lobby.battle_pass.tooltips.battle_pass_quests_chain_tooltip_view.KeyValueModel.setValue

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, value)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.battle_pass.tooltips.battle_pass_quests_chain_tooltip_view.KeyValueModel"
}

**Additional Topics:** Battle Logic, Battle Modes and Scenarios, Equipment and Consumables, Missions and Objectives

### gui.impl.lobby.battle_pass.tooltips.battle_pass_quests_chain_tooltip_view.R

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

**Additional Topics:** XML and Game Configuration, Battle Logic, Equipment and Consumables, Missions and Objectives

### gui.impl.lobby.battle_pass.tooltips.battle_pass_quests_chain_tooltip_view.UserListModel

- Type: class
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "attribute_count": 41, 
  "attribute_names": [
    "_UserListModel__onItemClicked", 
    "_UserListModel__onSelectionChanged", 
    "_abc_cache", 
    "_abc_generic_negative_cache", 
    "_abc_generic_negative_cache_version", 
    "_abc_registry", 
    "_gorg", 
    "_initialize", 
    "addArray", 
    "addBool", 
    "addNumber", 
    "addReal", 
    "addSelectedIndex", 
    "addString", 
    "addViewModel", 
    "clearItems", 
    "findIndexes", 
    "findItems", 
    "getItem", 
    "getItemsLength", 
    "getSelectedItem", 
    "getSelectedItems", 
    "invalidate", 
    "onUserItemClicked", 
    "onUserSelectionChanged", 
    "removeItemByIndex", 
    "removeItemByIndexes", 
    "removeSelectedIndexes", 
    "reserve"
  ], 
  "bases": [
    "gui.impl.gen.view_models.ui_kit.list_model.ListModel"
  ]
}

**Additional Topics:** Battle Logic, Battle Modes and Scenarios, Equipment and Consumables, Missions and Objectives

### gui.impl.lobby.battle_pass.tooltips.battle_pass_quests_chain_tooltip_view.UserListModel._UserListModel__onItemClicked

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.battle_pass.tooltips.battle_pass_quests_chain_tooltip_view.UserListModel"
}

**Additional Topics:** Battle Logic, Battle Modes and Scenarios, Equipment and Consumables, Missions and Objectives

### gui.impl.lobby.battle_pass.tooltips.battle_pass_quests_chain_tooltip_view.UserListModel._UserListModel__onSelectionChanged

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.battle_pass.tooltips.battle_pass_quests_chain_tooltip_view.UserListModel"
}

**Additional Topics:** Battle Logic, Battle Modes and Scenarios, Equipment and Consumables, Missions and Objectives

### gui.impl.lobby.battle_pass.tooltips.battle_pass_quests_chain_tooltip_view.UserListModel._gorg

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.battle_pass.tooltips.battle_pass_quests_chain_tooltip_view.UserListModel"
}

**Additional Topics:** Battle Logic, Battle Modes and Scenarios, Equipment and Consumables, Missions and Objectives

### gui.impl.lobby.battle_pass.tooltips.battle_pass_quests_chain_tooltip_view.UserListModel._initialize

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.battle_pass.tooltips.battle_pass_quests_chain_tooltip_view.UserListModel"
}

**Additional Topics:** Battle Logic, Battle Modes and Scenarios, Equipment and Consumables, Missions and Objectives

### gui.impl.lobby.battle_pass.tooltips.battle_pass_quests_chain_tooltip_view.UserListModel.addArray

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.battle_pass.tooltips.battle_pass_quests_chain_tooltip_view.UserListModel"
}

**Additional Topics:** Battle Logic, Battle Modes and Scenarios, Equipment and Consumables, Missions and Objectives

### gui.impl.lobby.battle_pass.tooltips.battle_pass_quests_chain_tooltip_view.UserListModel.addBool

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.battle_pass.tooltips.battle_pass_quests_chain_tooltip_view.UserListModel"
}

**Additional Topics:** Battle Logic, Battle Modes and Scenarios, Equipment and Consumables, Missions and Objectives

### gui.impl.lobby.battle_pass.tooltips.battle_pass_quests_chain_tooltip_view.UserListModel.addNumber

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.battle_pass.tooltips.battle_pass_quests_chain_tooltip_view.UserListModel"
}

**Additional Topics:** Battle Logic, Battle Modes and Scenarios, Equipment and Consumables, Missions and Objectives

### gui.impl.lobby.battle_pass.tooltips.battle_pass_quests_chain_tooltip_view.UserListModel.addReal

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.battle_pass.tooltips.battle_pass_quests_chain_tooltip_view.UserListModel"
}

**Additional Topics:** Battle Logic, Battle Modes and Scenarios, Equipment and Consumables, Missions and Objectives

### gui.impl.lobby.battle_pass.tooltips.battle_pass_quests_chain_tooltip_view.UserListModel.addSelectedIndex

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, index)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.battle_pass.tooltips.battle_pass_quests_chain_tooltip_view.UserListModel"
}

**Additional Topics:** Battle Logic, Battle Modes and Scenarios, Equipment and Consumables, Missions and Objectives

### gui.impl.lobby.battle_pass.tooltips.battle_pass_quests_chain_tooltip_view.UserListModel.addString

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.battle_pass.tooltips.battle_pass_quests_chain_tooltip_view.UserListModel"
}

**Additional Topics:** Battle Logic, Battle Modes and Scenarios, Equipment and Consumables, Missions and Objectives

### gui.impl.lobby.battle_pass.tooltips.battle_pass_quests_chain_tooltip_view.UserListModel.addViewModel

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.battle_pass.tooltips.battle_pass_quests_chain_tooltip_view.UserListModel"
}

**Additional Topics:** Battle Logic, Battle Modes and Scenarios, Equipment and Consumables, Missions and Objectives

### gui.impl.lobby.battle_pass.tooltips.battle_pass_quests_chain_tooltip_view.UserListModel.clearItems

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.battle_pass.tooltips.battle_pass_quests_chain_tooltip_view.UserListModel"
}

**Additional Topics:** Battle Logic, Battle Modes and Scenarios, Equipment and Consumables, Missions and Objectives

### gui.impl.lobby.battle_pass.tooltips.battle_pass_quests_chain_tooltip_view.UserListModel.findIndexes

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, predicate)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.battle_pass.tooltips.battle_pass_quests_chain_tooltip_view.UserListModel"
}

**Additional Topics:** Battle Logic, Battle Modes and Scenarios, Equipment and Consumables, Missions and Objectives

### gui.impl.lobby.battle_pass.tooltips.battle_pass_quests_chain_tooltip_view.UserListModel.findItems

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, predicate)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.battle_pass.tooltips.battle_pass_quests_chain_tooltip_view.UserListModel"
}

**Additional Topics:** Battle Logic, Battle Modes and Scenarios, Equipment and Consumables, Missions and Objectives

### gui.impl.lobby.battle_pass.tooltips.battle_pass_quests_chain_tooltip_view.UserListModel.getItem

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, index)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.battle_pass.tooltips.battle_pass_quests_chain_tooltip_view.UserListModel"
}

**Additional Topics:** Battle Logic, Battle Modes and Scenarios, Equipment and Consumables, Missions and Objectives

### gui.impl.lobby.battle_pass.tooltips.battle_pass_quests_chain_tooltip_view.UserListModel.getItemsLength

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.battle_pass.tooltips.battle_pass_quests_chain_tooltip_view.UserListModel"
}

**Additional Topics:** Battle Logic, Battle Modes and Scenarios, Equipment and Consumables, Missions and Objectives

### gui.impl.lobby.battle_pass.tooltips.battle_pass_quests_chain_tooltip_view.UserListModel.getSelectedItem

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.battle_pass.tooltips.battle_pass_quests_chain_tooltip_view.UserListModel"
}

**Additional Topics:** Battle Logic, Battle Modes and Scenarios, Equipment and Consumables, Missions and Objectives

### gui.impl.lobby.battle_pass.tooltips.battle_pass_quests_chain_tooltip_view.UserListModel.getSelectedItems

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.battle_pass.tooltips.battle_pass_quests_chain_tooltip_view.UserListModel"
}

**Additional Topics:** Battle Logic, Battle Modes and Scenarios, Equipment and Consumables, Missions and Objectives

### gui.impl.lobby.battle_pass.tooltips.battle_pass_quests_chain_tooltip_view.UserListModel.invalidate

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.battle_pass.tooltips.battle_pass_quests_chain_tooltip_view.UserListModel"
}

**Additional Topics:** Battle Logic, Battle Modes and Scenarios, Equipment and Consumables, Missions and Objectives

### gui.impl.lobby.battle_pass.tooltips.battle_pass_quests_chain_tooltip_view.UserListModel.removeItemByIndex

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, index)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.battle_pass.tooltips.battle_pass_quests_chain_tooltip_view.UserListModel"
}

**Additional Topics:** Battle Logic, Battle Modes and Scenarios, Equipment and Consumables, Missions and Objectives

### gui.impl.lobby.battle_pass.tooltips.battle_pass_quests_chain_tooltip_view.UserListModel.removeItemByIndexes

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, indexes)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.battle_pass.tooltips.battle_pass_quests_chain_tooltip_view.UserListModel"
}

**Additional Topics:** Battle Logic, Battle Modes and Scenarios, Equipment and Consumables, Missions and Objectives

### gui.impl.lobby.battle_pass.tooltips.battle_pass_quests_chain_tooltip_view.UserListModel.removeSelectedIndexes

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.battle_pass.tooltips.battle_pass_quests_chain_tooltip_view.UserListModel"
}

**Additional Topics:** Battle Logic, Battle Modes and Scenarios, Equipment and Consumables, Missions and Objectives

### gui.impl.lobby.battle_pass.tooltips.battle_pass_quests_chain_tooltip_view.UserListModel.reserve

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, capacity)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.battle_pass.tooltips.battle_pass_quests_chain_tooltip_view.UserListModel"
}

**Additional Topics:** Battle Logic, Battle Modes and Scenarios, Equipment and Consumables, Missions and Objectives

### gui.impl.lobby.battle_pass.tooltips.battle_pass_quests_chain_tooltip_view.ViewImpl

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

**Additional Topics:** Battle Logic, Equipment and Consumables, Missions and Objectives

### gui.impl.lobby.battle_pass.tooltips.battle_pass_quests_chain_tooltip_view.ViewImpl._ViewImpl__createAdvancedTooltipContentWindow

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, event, parentWindow)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.battle_pass.tooltips.battle_pass_quests_chain_tooltip_view.ViewImpl"
}

### gui.impl.lobby.battle_pass.tooltips.battle_pass_quests_chain_tooltip_view.ViewImpl._ViewImpl__createBackportPopOverContent

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, event)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.battle_pass.tooltips.battle_pass_quests_chain_tooltip_view.ViewImpl"
}

**Additional Topics:** Battle Logic, Equipment and Consumables, Missions and Objectives

### gui.impl.lobby.battle_pass.tooltips.battle_pass_quests_chain_tooltip_view.ViewImpl._ViewImpl__createSpecialTooltipContentWindow

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, event, parentWindow)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.battle_pass.tooltips.battle_pass_quests_chain_tooltip_view.ViewImpl"
}

### gui.impl.lobby.battle_pass.tooltips.battle_pass_quests_chain_tooltip_view.ViewImpl._finalize

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.battle_pass.tooltips.battle_pass_quests_chain_tooltip_view.ViewImpl"
}

**Additional Topics:** Battle Logic, Equipment and Consumables, Missions and Objectives

### gui.impl.lobby.battle_pass.tooltips.battle_pass_quests_chain_tooltip_view.ViewImpl._getPopOverLayer

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.battle_pass.tooltips.battle_pass_quests_chain_tooltip_view.ViewImpl"
}

**Additional Topics:** Battle Logic, Equipment and Consumables, Missions and Objectives

### gui.impl.lobby.battle_pass.tooltips.battle_pass_quests_chain_tooltip_view.ViewImpl._onLoading

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, *args, **kwargs)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.battle_pass.tooltips.battle_pass_quests_chain_tooltip_view.ViewImpl"
}

**Additional Topics:** Battle Logic, Equipment and Consumables, Missions and Objectives

### gui.impl.lobby.battle_pass.tooltips.battle_pass_quests_chain_tooltip_view.ViewImpl.createContextMenu

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, event)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.battle_pass.tooltips.battle_pass_quests_chain_tooltip_view.ViewImpl"
}

**Additional Topics:** Battle Logic, Equipment and Consumables, Localization and Text, Missions and Objectives

### gui.impl.lobby.battle_pass.tooltips.battle_pass_quests_chain_tooltip_view.ViewImpl.createContextMenuContent

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, event)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.battle_pass.tooltips.battle_pass_quests_chain_tooltip_view.ViewImpl"
}

**Additional Topics:** Battle Logic, Equipment and Consumables, Localization and Text, Missions and Objectives

### gui.impl.lobby.battle_pass.tooltips.battle_pass_quests_chain_tooltip_view.ViewImpl.createPopOver

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, event)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.battle_pass.tooltips.battle_pass_quests_chain_tooltip_view.ViewImpl"
}

**Additional Topics:** Battle Logic, Equipment and Consumables, Missions and Objectives

### gui.impl.lobby.battle_pass.tooltips.battle_pass_quests_chain_tooltip_view.ViewImpl.createPopOverContent

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, event)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.battle_pass.tooltips.battle_pass_quests_chain_tooltip_view.ViewImpl"
}

**Additional Topics:** Battle Logic, Equipment and Consumables, Missions and Objectives

### gui.impl.lobby.battle_pass.tooltips.battle_pass_quests_chain_tooltip_view.ViewImpl.createToolTip

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, event)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.battle_pass.tooltips.battle_pass_quests_chain_tooltip_view.ViewImpl"
}

**Additional Topics:** Battle Logic, Equipment and Consumables, Missions and Objectives

### gui.impl.lobby.battle_pass.tooltips.battle_pass_quests_chain_tooltip_view.ViewImpl.createToolTipContent

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, event, contentID)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.battle_pass.tooltips.battle_pass_quests_chain_tooltip_view.ViewImpl"
}

**Additional Topics:** Battle Logic, Equipment and Consumables, Missions and Objectives

### gui.impl.lobby.battle_pass.tooltips.battle_pass_quests_chain_tooltip_view.ViewImpl.prepareBackportPopOverArgs

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, args)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.battle_pass.tooltips.battle_pass_quests_chain_tooltip_view.ViewImpl"
}

**Additional Topics:** Battle Logic, Equipment and Consumables, Missions and Objectives

### gui.impl.lobby.battle_pass.tooltips.battle_pass_quests_chain_tooltip_view.ViewImpl.prepareBackportTooltipArgs

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, args)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.battle_pass.tooltips.battle_pass_quests_chain_tooltip_view.ViewImpl"
}

**Additional Topics:** Battle Logic, Equipment and Consumables, Missions and Objectives

### gui.impl.lobby.battle_pass.tooltips.battle_pass_quests_chain_tooltip_view.ViewSettings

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

**Additional Topics:** Battle Logic, Equipment and Consumables, Missions and Objectives, Resources and Configuration

### gui.impl.lobby.battle_pass.tooltips.battle_pass_quests_chain_tooltip_view.ViewSettings.clear

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.battle_pass.tooltips.battle_pass_quests_chain_tooltip_view.ViewSettings"
}

**Additional Topics:** Battle Logic, Equipment and Consumables, Missions and Objectives, Resources and Configuration

### gui.impl.lobby.battle_pass.tooltips.battle_pass_quests_chain_tooltip_view.ViewSettings.flags

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": true, 
  "owner_class": "gui.impl.lobby.battle_pass.tooltips.battle_pass_quests_chain_tooltip_view.ViewSettings"
}

**Additional Topics:** Battle Logic, Equipment and Consumables, Missions and Objectives, Resources and Configuration

### gui.impl.lobby.battle_pass.tooltips.battle_pass_quests_chain_tooltip_view.ViewSettings.layoutID

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": true, 
  "owner_class": "gui.impl.lobby.battle_pass.tooltips.battle_pass_quests_chain_tooltip_view.ViewSettings"
}

**Additional Topics:** Battle Logic, Equipment and Consumables, Missions and Objectives, Resources and Configuration

### gui.impl.lobby.battle_pass.tooltips.battle_pass_quests_chain_tooltip_view.ViewSettings.model

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": true, 
  "owner_class": "gui.impl.lobby.battle_pass.tooltips.battle_pass_quests_chain_tooltip_view.ViewSettings"
}

**Additional Topics:** Battle Logic, Battle Modes and Scenarios, Equipment and Consumables, Missions and Objectives

### gui.impl.lobby.battle_pass.tooltips.battle_pass_quests_chain_tooltip_view.ViewSettings.proxy

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.impl.lobby.battle_pass.tooltips.battle_pass_quests_chain_tooltip_view.ViewSettings"
}

**Additional Topics:** Battle Logic, Equipment and Consumables, Missions and Objectives, Resources and Configuration

### gui.impl.lobby.battle_pass.tooltips.battle_pass_quests_chain_tooltip_view.ViewSettings.sharedLayoutID

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": true, 
  "owner_class": "gui.impl.lobby.battle_pass.tooltips.battle_pass_quests_chain_tooltip_view.ViewSettings"
}

**Additional Topics:** Battle Logic, Equipment and Consumables, Missions and Objectives, Resources and Configuration

### gui.impl.lobby.battle_pass.tooltips.battle_pass_quests_chain_tooltip_view.first

- Type: function
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "callable": true
}

**Additional Topics:** Battle Logic, Equipment and Consumables, Missions and Objectives

## Relationships

- gui.impl.lobby.battle_pass.tooltips.battle_pass_quests_chain_tooltip_view.IEventsCache - **INHERITS** -> __builtin__.object (Runtime class __bases__)
- gui.impl.lobby.battle_pass.tooltips.battle_pass_quests_chain_tooltip_view.IEventsCache - **DECLARES_PROPERTY** -> gui.impl.lobby.battle_pass.tooltips.battle_pass_quests_chain_tooltip_view.IEventsCache.dailyQuests (Runtime property descriptor)
- gui.impl.lobby.battle_pass.tooltips.battle_pass_quests_chain_tooltip_view.IEventsCache - **DECLARES_METHOD** -> gui.impl.lobby.battle_pass.tooltips.battle_pass_quests_chain_tooltip_view.IEventsCache.getSquadXPFactor (Runtime class dictionary)
- gui.impl.lobby.battle_pass.tooltips.battle_pass_quests_chain_tooltip_view.IEventsCache - **DECLARES_METHOD** -> gui.impl.lobby.battle_pass.tooltips.battle_pass_quests_chain_tooltip_view.IEventsCache.getGroups (Runtime class dictionary)
- gui.impl.lobby.battle_pass.tooltips.battle_pass_quests_chain_tooltip_view.IEventsCache - **DECLARES_PROPERTY** -> gui.impl.lobby.battle_pass.tooltips.battle_pass_quests_chain_tooltip_view.IEventsCache.prefetcher (Runtime property descriptor)
- gui.impl.lobby.battle_pass.tooltips.battle_pass_quests_chain_tooltip_view.IEventsCache - **DECLARES_METHOD** -> gui.impl.lobby.battle_pass.tooltips.battle_pass_quests_chain_tooltip_view.IEventsCache.fini (Runtime class dictionary)
- gui.impl.lobby.battle_pass.tooltips.battle_pass_quests_chain_tooltip_view.IEventsCache - **DECLARES_METHOD** -> gui.impl.lobby.battle_pass.tooltips.battle_pass_quests_chain_tooltip_view.IEventsCache.getAnnouncedActions (Runtime class dictionary)
- gui.impl.lobby.battle_pass.tooltips.battle_pass_quests_chain_tooltip_view.IEventsCache - **DECLARES_METHOD** -> gui.impl.lobby.battle_pass.tooltips.battle_pass_quests_chain_tooltip_view.IEventsCache.getActiveQuests (Runtime class dictionary)
- gui.impl.lobby.battle_pass.tooltips.battle_pass_quests_chain_tooltip_view.IEventsCache - **DECLARES_METHOD** -> gui.impl.lobby.battle_pass.tooltips.battle_pass_quests_chain_tooltip_view.IEventsCache.getAllQuests (Runtime class dictionary)
- gui.impl.lobby.battle_pass.tooltips.battle_pass_quests_chain_tooltip_view.IEventsCache - **DECLARES_PROPERTY** -> gui.impl.lobby.battle_pass.tooltips.battle_pass_quests_chain_tooltip_view.IEventsCache.questsProgress (Runtime property descriptor)
- gui.impl.lobby.battle_pass.tooltips.battle_pass_quests_chain_tooltip_view.IEventsCache - **DECLARES_METHOD** -> gui.impl.lobby.battle_pass.tooltips.battle_pass_quests_chain_tooltip_view.IEventsCache.getCompensation (Runtime class dictionary)
- gui.impl.lobby.battle_pass.tooltips.battle_pass_quests_chain_tooltip_view.IEventsCache - **DECLARES_METHOD** -> gui.impl.lobby.battle_pass.tooltips.battle_pass_quests_chain_tooltip_view.IEventsCache.getQuestsByIDs (Runtime class dictionary)
- gui.impl.lobby.battle_pass.tooltips.battle_pass_quests_chain_tooltip_view.IEventsCache - **DECLARES_METHOD** -> gui.impl.lobby.battle_pass.tooltips.battle_pass_quests_chain_tooltip_view.IEventsCache.getLobbyHeaderTabCounter (Runtime class dictionary)
- gui.impl.lobby.battle_pass.tooltips.battle_pass_quests_chain_tooltip_view.IEventsCache - **DECLARES_METHOD** -> gui.impl.lobby.battle_pass.tooltips.battle_pass_quests_chain_tooltip_view.IEventsCache.isBalancedSquadEnabled (Runtime class dictionary)
- gui.impl.lobby.battle_pass.tooltips.battle_pass_quests_chain_tooltip_view.IEventsCache - **DECLARES_METHOD** -> gui.impl.lobby.battle_pass.tooltips.battle_pass_quests_chain_tooltip_view.IEventsCache.getBattleQuests (Runtime class dictionary)
- gui.impl.lobby.battle_pass.tooltips.battle_pass_quests_chain_tooltip_view.IEventsCache - **DECLARES_METHOD** -> gui.impl.lobby.battle_pass.tooltips.battle_pass_quests_chain_tooltip_view.IEventsCache.getQuestsByTokenRequirement (Runtime class dictionary)
- gui.impl.lobby.battle_pass.tooltips.battle_pass_quests_chain_tooltip_view.IEventsCache - **DECLARES_PROPERTY** -> gui.impl.lobby.battle_pass.tooltips.battle_pass_quests_chain_tooltip_view.IEventsCache.isStarted (Runtime property descriptor)
- gui.impl.lobby.battle_pass.tooltips.battle_pass_quests_chain_tooltip_view.IEventsCache - **DECLARES_METHOD** -> gui.impl.lobby.battle_pass.tooltips.battle_pass_quests_chain_tooltip_view.IEventsCache.getCurrentEvents (Runtime class dictionary)
- gui.impl.lobby.battle_pass.tooltips.battle_pass_quests_chain_tooltip_view.IEventsCache - **DECLARES_METHOD** -> gui.impl.lobby.battle_pass.tooltips.battle_pass_quests_chain_tooltip_view.IEventsCache.start (Runtime class dictionary)
- gui.impl.lobby.battle_pass.tooltips.battle_pass_quests_chain_tooltip_view.IEventsCache - **DECLARES_METHOD** -> gui.impl.lobby.battle_pass.tooltips.battle_pass_quests_chain_tooltip_view.IEventsCache.isSquadXpFactorsEnabled (Runtime class dictionary)
- gui.impl.lobby.battle_pass.tooltips.battle_pass_quests_chain_tooltip_view.IEventsCache - **DECLARES_METHOD** -> gui.impl.lobby.battle_pass.tooltips.battle_pass_quests_chain_tooltip_view.IEventsCache.getQuests (Runtime class dictionary)
- gui.impl.lobby.battle_pass.tooltips.battle_pass_quests_chain_tooltip_view.IEventsCache - **DECLARES_METHOD** -> gui.impl.lobby.battle_pass.tooltips.battle_pass_quests_chain_tooltip_view.IEventsCache.getPremiumQuests (Runtime class dictionary)
- gui.impl.lobby.battle_pass.tooltips.battle_pass_quests_chain_tooltip_view.IEventsCache - **DECLARES_METHOD** -> gui.impl.lobby.battle_pass.tooltips.battle_pass_quests_chain_tooltip_view.IEventsCache.getMotiveQuests (Runtime class dictionary)
- gui.impl.lobby.battle_pass.tooltips.battle_pass_quests_chain_tooltip_view.IEventsCache - **DECLARES_METHOD** -> gui.impl.lobby.battle_pass.tooltips.battle_pass_quests_chain_tooltip_view.IEventsCache.getDailyQuests (Runtime class dictionary)
- gui.impl.lobby.battle_pass.tooltips.battle_pass_quests_chain_tooltip_view.IEventsCache - **DECLARES_PROPERTY** -> gui.impl.lobby.battle_pass.tooltips.battle_pass_quests_chain_tooltip_view.IEventsCache.waitForSync (Runtime property descriptor)
- gui.impl.lobby.battle_pass.tooltips.battle_pass_quests_chain_tooltip_view.IEventsCache - **DECLARES_METHOD** -> gui.impl.lobby.battle_pass.tooltips.battle_pass_quests_chain_tooltip_view.IEventsCache.stop (Runtime class dictionary)
- gui.impl.lobby.battle_pass.tooltips.battle_pass_quests_chain_tooltip_view.IEventsCache - **DECLARES_METHOD** -> gui.impl.lobby.battle_pass.tooltips.battle_pass_quests_chain_tooltip_view.IEventsCache.getLockedPersonalMissions (Runtime class dictionary)
- gui.impl.lobby.battle_pass.tooltips.battle_pass_quests_chain_tooltip_view.IEventsCache - **DECLARES_METHOD** -> gui.impl.lobby.battle_pass.tooltips.battle_pass_quests_chain_tooltip_view.IEventsCache.getUngroupedBasicQuestByID (Runtime class dictionary)
- gui.impl.lobby.battle_pass.tooltips.battle_pass_quests_chain_tooltip_view.IEventsCache - **DECLARES_METHOD** -> gui.impl.lobby.battle_pass.tooltips.battle_pass_quests_chain_tooltip_view.IEventsCache.getActionEntities (Runtime class dictionary)
- gui.impl.lobby.battle_pass.tooltips.battle_pass_quests_chain_tooltip_view.IEventsCache - **DECLARES_METHOD** -> gui.impl.lobby.battle_pass.tooltips.battle_pass_quests_chain_tooltip_view.IEventsCache.getRankedQuests (Runtime class dictionary)
- gui.impl.lobby.battle_pass.tooltips.battle_pass_quests_chain_tooltip_view.IEventsCache - **DECLARES_METHOD** -> gui.impl.lobby.battle_pass.tooltips.battle_pass_quests_chain_tooltip_view.IEventsCache.init (Runtime class dictionary)
- gui.impl.lobby.battle_pass.tooltips.battle_pass_quests_chain_tooltip_view.IEventsCache - **DECLARES_METHOD** -> gui.impl.lobby.battle_pass.tooltips.battle_pass_quests_chain_tooltip_view.IEventsCache.getAllEvents (Runtime class dictionary)
- gui.impl.lobby.battle_pass.tooltips.battle_pass_quests_chain_tooltip_view.IEventsCache - **DECLARES_METHOD** -> gui.impl.lobby.battle_pass.tooltips.battle_pass_quests_chain_tooltip_view.IEventsCache.getWeeklyQuests (Runtime class dictionary)
- gui.impl.lobby.battle_pass.tooltips.battle_pass_quests_chain_tooltip_view.IEventsCache - **DECLARES_METHOD** -> gui.impl.lobby.battle_pass.tooltips.battle_pass_quests_chain_tooltip_view.IEventsCache.clear (Runtime class dictionary)
- gui.impl.lobby.battle_pass.tooltips.battle_pass_quests_chain_tooltip_view.IEventsCache - **DECLARES_METHOD** -> gui.impl.lobby.battle_pass.tooltips.battle_pass_quests_chain_tooltip_view.IEventsCache.getHiddenQuests (Runtime class dictionary)
- gui.impl.lobby.battle_pass.tooltips.battle_pass_quests_chain_tooltip_view.IEventsCache - **DECLARES_METHOD** -> gui.impl.lobby.battle_pass.tooltips.battle_pass_quests_chain_tooltip_view.IEventsCache.getQuestByID (Runtime class dictionary)
- gui.impl.lobby.battle_pass.tooltips.battle_pass_quests_chain_tooltip_view.IEventsCache - **DECLARES_METHOD** -> gui.impl.lobby.battle_pass.tooltips.battle_pass_quests_chain_tooltip_view.IEventsCache.getAffectedAction (Runtime class dictionary)
- gui.impl.lobby.battle_pass.tooltips.battle_pass_quests_chain_tooltip_view.IEventsCache - **DECLARES_METHOD** -> gui.impl.lobby.battle_pass.tooltips.battle_pass_quests_chain_tooltip_view.IEventsCache.getSquadBonusLevelDistance (Runtime class dictionary)
- gui.impl.lobby.battle_pass.tooltips.battle_pass_quests_chain_tooltip_view.IEventsCache - **DECLARES_METHOD** -> gui.impl.lobby.battle_pass.tooltips.battle_pass_quests_chain_tooltip_view.IEventsCache.getProgressiveReward (Runtime class dictionary)
- gui.impl.lobby.battle_pass.tooltips.battle_pass_quests_chain_tooltip_view.IEventsCache - **DECLARES_METHOD** -> gui.impl.lobby.battle_pass.tooltips.battle_pass_quests_chain_tooltip_view.IEventsCache.getRentAction (Runtime class dictionary)
- gui.impl.lobby.battle_pass.tooltips.battle_pass_quests_chain_tooltip_view.IEventsCache - **DECLARES_METHOD** -> gui.impl.lobby.battle_pass.tooltips.battle_pass_quests_chain_tooltip_view.IEventsCache.getEvents (Runtime class dictionary)
- gui.impl.lobby.battle_pass.tooltips.battle_pass_quests_chain_tooltip_view.IEventsCache - **DECLARES_METHOD** -> gui.impl.lobby.battle_pass.tooltips.battle_pass_quests_chain_tooltip_view.IEventsCache.getEconomicsAction (Runtime class dictionary)
- gui.impl.lobby.battle_pass.tooltips.battle_pass_quests_chain_tooltip_view.IEventsCache - **DECLARES_METHOD** -> gui.impl.lobby.battle_pass.tooltips.battle_pass_quests_chain_tooltip_view.IEventsCache.getLockedQuestTypes (Runtime class dictionary)
- gui.impl.lobby.battle_pass.tooltips.battle_pass_quests_chain_tooltip_view.IEventsCache - **DECLARES_METHOD** -> gui.impl.lobby.battle_pass.tooltips.battle_pass_quests_chain_tooltip_view.IEventsCache.hasQuestDelayedRewards (Runtime class dictionary)
- gui.impl.lobby.battle_pass.tooltips.battle_pass_quests_chain_tooltip_view.IEventsCache - **DECLARES_METHOD** -> gui.impl.lobby.battle_pass.tooltips.battle_pass_quests_chain_tooltip_view.IEventsCache.getActions (Runtime class dictionary)
- gui.impl.lobby.battle_pass.tooltips.battle_pass_quests_chain_tooltip_view.IEventsCache - **DECLARES_METHOD** -> gui.impl.lobby.battle_pass.tooltips.battle_pass_quests_chain_tooltip_view.IEventsCache.getSquadZeroBonuses (Runtime class dictionary)
- gui.impl.lobby.battle_pass.tooltips.battle_pass_quests_chain_tooltip_view.IEventsCache - **DECLARES_METHOD** -> gui.impl.lobby.battle_pass.tooltips.battle_pass_quests_chain_tooltip_view.IEventsCache.getBalancedSquadBounds (Runtime class dictionary)
- gui.impl.lobby.battle_pass.tooltips.battle_pass_quests_chain_tooltip_view.IEventsCache - **DECLARES_METHOD** -> gui.impl.lobby.battle_pass.tooltips.battle_pass_quests_chain_tooltip_view.IEventsCache.update (Runtime class dictionary)
- gui.impl.lobby.battle_pass.tooltips.battle_pass_quests_chain_tooltip_view.IEventsCache - **DECLARES_METHOD** -> gui.impl.lobby.battle_pass.tooltips.battle_pass_quests_chain_tooltip_view.IEventsCache.getAdvisableQuests (Runtime class dictionary)
- gui.impl.lobby.battle_pass.tooltips.battle_pass_quests_chain_tooltip_view.IEventsCache - **DECLARES_METHOD** -> gui.impl.lobby.battle_pass.tooltips.battle_pass_quests_chain_tooltip_view.IEventsCache.getPersonalMissions (Runtime class dictionary)
- gui.impl.lobby.battle_pass.tooltips.battle_pass_quests_chain_tooltip_view.IEventsCache - **DECLARES_METHOD** -> gui.impl.lobby.battle_pass.tooltips.battle_pass_quests_chain_tooltip_view.IEventsCache.getQuestsByTokenBonus (Runtime class dictionary)
- gui.impl.lobby.battle_pass.tooltips.battle_pass_quests_chain_tooltip_view.IEventsCache - **DECLARES_METHOD** -> gui.impl.lobby.battle_pass.tooltips.battle_pass_quests_chain_tooltip_view.IEventsCache.getItemAction (Runtime class dictionary)
- gui.impl.lobby.battle_pass.tooltips.battle_pass_quests_chain_tooltip_view.IEventsCache - **DECLARES_METHOD** -> gui.impl.lobby.battle_pass.tooltips.battle_pass_quests_chain_tooltip_view.IEventsCache.getBoosterAction (Runtime class dictionary)
- gui.impl.lobby.battle_pass.tooltips.battle_pass_quests_chain_tooltip_view.IEventsCache - **DECLARES_METHOD** -> gui.impl.lobby.battle_pass.tooltips.battle_pass_quests_chain_tooltip_view.IEventsCache.getDailyEpicQuest (Runtime class dictionary)
- gui.impl.lobby.battle_pass.tooltips.battle_pass_quests_chain_tooltip_view.IEventsCache - **DECLARES_METHOD** -> gui.impl.lobby.battle_pass.tooltips.battle_pass_quests_chain_tooltip_view.IEventsCache.getSquadPenaltyLevelDistance (Runtime class dictionary)
- gui.impl.lobby.battle_pass.tooltips.battle_pass_quests_chain_tooltip_view.IEventsCache - **DECLARES_METHOD** -> gui.impl.lobby.battle_pass.tooltips.battle_pass_quests_chain_tooltip_view.IEventsCache.getQuestsDossierBonuses (Runtime class dictionary)
- gui.impl.lobby.battle_pass.tooltips.battle_pass_quests_chain_tooltip_view.IEventsCache - **DECLARES_METHOD** -> gui.impl.lobby.battle_pass.tooltips.battle_pass_quests_chain_tooltip_view.IEventsCache.getFutureEvents (Runtime class dictionary)
- gui.impl.lobby.battle_pass.tooltips.battle_pass_quests_chain_tooltip_view.BattlePassQuestsChainTooltipView - **INHERITS** -> gui.impl.pub.view_impl.ViewImpl (Runtime class __bases__)
- gui.impl.lobby.battle_pass.tooltips.battle_pass_quests_chain_tooltip_view.BattlePassQuestsChainTooltipView - **DECLARES_PROPERTY** -> gui.impl.lobby.battle_pass.tooltips.battle_pass_quests_chain_tooltip_view.BattlePassQuestsChainTooltipView.viewModel (Runtime property descriptor)
- gui.impl.lobby.battle_pass.tooltips.battle_pass_quests_chain_tooltip_view.BattlePassQuestsChainTooltipView - **DECLARES_METHOD** -> gui.impl.lobby.battle_pass.tooltips.battle_pass_quests_chain_tooltip_view.BattlePassQuestsChainTooltipView._onLoading (Runtime class dictionary)
- gui.impl.lobby.battle_pass.tooltips.battle_pass_quests_chain_tooltip_view.BattlePassQuestsChainTooltipView - **DECLARES_METHOD** -> gui.impl.lobby.battle_pass.tooltips.battle_pass_quests_chain_tooltip_view.BattlePassQuestsChainTooltipView._BattlePassQuestsChainTooltipView__getBonuses (Runtime class dictionary)
- gui.impl.lobby.battle_pass.tooltips.battle_pass_quests_chain_tooltip_view.BattlePassQuestsChainTooltipView - **DECLARES_METHOD** -> gui.impl.lobby.battle_pass.tooltips.battle_pass_quests_chain_tooltip_view.BattlePassQuestsChainTooltipView._BattlePassQuestsChainTooltipView__setRewards (Runtime class dictionary)
- gui.impl.lobby.battle_pass.tooltips.battle_pass_quests_chain_tooltip_view - **IMPORTS** -> helpers.dependency (Runtime module namespace reference)
- gui.impl.lobby.battle_pass.tooltips.battle_pass_quests_chain_tooltip_view.UserListModel - **INHERITS** -> gui.impl.gen.view_models.ui_kit.list_model.ListModel (Runtime class __bases__)
- gui.impl.lobby.battle_pass.tooltips.battle_pass_quests_chain_tooltip_view.UserListModel - **DECLARES_METHOD** -> gui.impl.lobby.battle_pass.tooltips.battle_pass_quests_chain_tooltip_view.UserListModel.invalidate (Runtime class dictionary)
- gui.impl.lobby.battle_pass.tooltips.battle_pass_quests_chain_tooltip_view.UserListModel - **DECLARES_METHOD** -> gui.impl.lobby.battle_pass.tooltips.battle_pass_quests_chain_tooltip_view.UserListModel.reserve (Runtime class dictionary)
- gui.impl.lobby.battle_pass.tooltips.battle_pass_quests_chain_tooltip_view.UserListModel - **DECLARES_METHOD** -> gui.impl.lobby.battle_pass.tooltips.battle_pass_quests_chain_tooltip_view.UserListModel.addSelectedIndex (Runtime class dictionary)
- gui.impl.lobby.battle_pass.tooltips.battle_pass_quests_chain_tooltip_view.UserListModel - **DECLARES_METHOD** -> gui.impl.lobby.battle_pass.tooltips.battle_pass_quests_chain_tooltip_view.UserListModel.findIndexes (Runtime class dictionary)
- gui.impl.lobby.battle_pass.tooltips.battle_pass_quests_chain_tooltip_view.UserListModel - **DECLARES_METHOD** -> gui.impl.lobby.battle_pass.tooltips.battle_pass_quests_chain_tooltip_view.UserListModel.getSelectedItems (Runtime class dictionary)
- gui.impl.lobby.battle_pass.tooltips.battle_pass_quests_chain_tooltip_view.UserListModel - **DECLARES_METHOD** -> gui.impl.lobby.battle_pass.tooltips.battle_pass_quests_chain_tooltip_view.UserListModel.getItem (Runtime class dictionary)
- gui.impl.lobby.battle_pass.tooltips.battle_pass_quests_chain_tooltip_view.UserListModel - **DECLARES_METHOD** -> gui.impl.lobby.battle_pass.tooltips.battle_pass_quests_chain_tooltip_view.UserListModel._UserListModel__onItemClicked (Runtime class dictionary)
- gui.impl.lobby.battle_pass.tooltips.battle_pass_quests_chain_tooltip_view.UserListModel - **DECLARES_METHOD** -> gui.impl.lobby.battle_pass.tooltips.battle_pass_quests_chain_tooltip_view.UserListModel.getItemsLength (Runtime class dictionary)
- gui.impl.lobby.battle_pass.tooltips.battle_pass_quests_chain_tooltip_view.UserListModel - **DECLARES_METHOD** -> gui.impl.lobby.battle_pass.tooltips.battle_pass_quests_chain_tooltip_view.UserListModel.getSelectedItem (Runtime class dictionary)
- gui.impl.lobby.battle_pass.tooltips.battle_pass_quests_chain_tooltip_view.UserListModel - **DECLARES_METHOD** -> gui.impl.lobby.battle_pass.tooltips.battle_pass_quests_chain_tooltip_view.UserListModel.removeSelectedIndexes (Runtime class dictionary)
- gui.impl.lobby.battle_pass.tooltips.battle_pass_quests_chain_tooltip_view.UserListModel - **DECLARES_METHOD** -> gui.impl.lobby.battle_pass.tooltips.battle_pass_quests_chain_tooltip_view.UserListModel._UserListModel__onSelectionChanged (Runtime class dictionary)
- gui.impl.lobby.battle_pass.tooltips.battle_pass_quests_chain_tooltip_view.UserListModel - **DECLARES_METHOD** -> gui.impl.lobby.battle_pass.tooltips.battle_pass_quests_chain_tooltip_view.UserListModel.removeItemByIndex (Runtime class dictionary)
- gui.impl.lobby.battle_pass.tooltips.battle_pass_quests_chain_tooltip_view.UserListModel - **DECLARES_METHOD** -> gui.impl.lobby.battle_pass.tooltips.battle_pass_quests_chain_tooltip_view.UserListModel.findItems (Runtime class dictionary)
- gui.impl.lobby.battle_pass.tooltips.battle_pass_quests_chain_tooltip_view.UserListModel - **DECLARES_METHOD** -> gui.impl.lobby.battle_pass.tooltips.battle_pass_quests_chain_tooltip_view.UserListModel.clearItems (Runtime class dictionary)
- gui.impl.lobby.battle_pass.tooltips.battle_pass_quests_chain_tooltip_view.UserListModel - **DECLARES_METHOD** -> gui.impl.lobby.battle_pass.tooltips.battle_pass_quests_chain_tooltip_view.UserListModel._initialize (Runtime class dictionary)
- gui.impl.lobby.battle_pass.tooltips.battle_pass_quests_chain_tooltip_view.UserListModel - **DECLARES_METHOD** -> gui.impl.lobby.battle_pass.tooltips.battle_pass_quests_chain_tooltip_view.UserListModel.addReal (Runtime class dictionary)
- gui.impl.lobby.battle_pass.tooltips.battle_pass_quests_chain_tooltip_view.UserListModel - **DECLARES_METHOD** -> gui.impl.lobby.battle_pass.tooltips.battle_pass_quests_chain_tooltip_view.UserListModel.addArray (Runtime class dictionary)
- gui.impl.lobby.battle_pass.tooltips.battle_pass_quests_chain_tooltip_view.UserListModel - **DECLARES_METHOD** -> gui.impl.lobby.battle_pass.tooltips.battle_pass_quests_chain_tooltip_view.UserListModel.addViewModel (Runtime class dictionary)
- gui.impl.lobby.battle_pass.tooltips.battle_pass_quests_chain_tooltip_view.UserListModel - **DECLARES_METHOD** -> gui.impl.lobby.battle_pass.tooltips.battle_pass_quests_chain_tooltip_view.UserListModel._gorg (Runtime class dictionary)
- gui.impl.lobby.battle_pass.tooltips.battle_pass_quests_chain_tooltip_view.UserListModel - **DECLARES_METHOD** -> gui.impl.lobby.battle_pass.tooltips.battle_pass_quests_chain_tooltip_view.UserListModel.removeItemByIndexes (Runtime class dictionary)
- gui.impl.lobby.battle_pass.tooltips.battle_pass_quests_chain_tooltip_view.UserListModel - **DECLARES_METHOD** -> gui.impl.lobby.battle_pass.tooltips.battle_pass_quests_chain_tooltip_view.UserListModel.addNumber (Runtime class dictionary)
- gui.impl.lobby.battle_pass.tooltips.battle_pass_quests_chain_tooltip_view.UserListModel - **DECLARES_METHOD** -> gui.impl.lobby.battle_pass.tooltips.battle_pass_quests_chain_tooltip_view.UserListModel.addString (Runtime class dictionary)
- gui.impl.lobby.battle_pass.tooltips.battle_pass_quests_chain_tooltip_view.UserListModel - **DECLARES_METHOD** -> gui.impl.lobby.battle_pass.tooltips.battle_pass_quests_chain_tooltip_view.UserListModel.addBool (Runtime class dictionary)
- gui.impl.lobby.battle_pass.tooltips.battle_pass_quests_chain_tooltip_view.KeyValueModel - **INHERITS** -> frameworks.wulf.view.view_model.ViewModel (Runtime class __bases__)
- gui.impl.lobby.battle_pass.tooltips.battle_pass_quests_chain_tooltip_view.KeyValueModel - **DECLARES_METHOD** -> gui.impl.lobby.battle_pass.tooltips.battle_pass_quests_chain_tooltip_view.KeyValueModel.setValue (Runtime class dictionary)
- gui.impl.lobby.battle_pass.tooltips.battle_pass_quests_chain_tooltip_view.KeyValueModel - **DECLARES_METHOD** -> gui.impl.lobby.battle_pass.tooltips.battle_pass_quests_chain_tooltip_view.KeyValueModel._initialize (Runtime class dictionary)
- gui.impl.lobby.battle_pass.tooltips.battle_pass_quests_chain_tooltip_view.KeyValueModel - **DECLARES_METHOD** -> gui.impl.lobby.battle_pass.tooltips.battle_pass_quests_chain_tooltip_view.KeyValueModel.getKey (Runtime class dictionary)
- gui.impl.lobby.battle_pass.tooltips.battle_pass_quests_chain_tooltip_view.KeyValueModel - **DECLARES_METHOD** -> gui.impl.lobby.battle_pass.tooltips.battle_pass_quests_chain_tooltip_view.KeyValueModel.setKey (Runtime class dictionary)
- gui.impl.lobby.battle_pass.tooltips.battle_pass_quests_chain_tooltip_view.KeyValueModel - **DECLARES_METHOD** -> gui.impl.lobby.battle_pass.tooltips.battle_pass_quests_chain_tooltip_view.KeyValueModel.getValue (Runtime class dictionary)
- gui.impl.lobby.battle_pass.tooltips.battle_pass_quests_chain_tooltip_view.ViewSettings - **INHERITS** -> py2to3.patched_typing.Generic (Runtime class __bases__)
- gui.impl.lobby.battle_pass.tooltips.battle_pass_quests_chain_tooltip_view.ViewSettings - **DECLARES_PROPERTY** -> gui.impl.lobby.battle_pass.tooltips.battle_pass_quests_chain_tooltip_view.ViewSettings.sharedLayoutID (Runtime property descriptor)
- gui.impl.lobby.battle_pass.tooltips.battle_pass_quests_chain_tooltip_view.ViewSettings - **DECLARES_PROPERTY** -> gui.impl.lobby.battle_pass.tooltips.battle_pass_quests_chain_tooltip_view.ViewSettings.layoutID (Runtime property descriptor)
- gui.impl.lobby.battle_pass.tooltips.battle_pass_quests_chain_tooltip_view.ViewSettings - **DECLARES_METHOD** -> gui.impl.lobby.battle_pass.tooltips.battle_pass_quests_chain_tooltip_view.ViewSettings.clear (Runtime class dictionary)
- gui.impl.lobby.battle_pass.tooltips.battle_pass_quests_chain_tooltip_view.ViewSettings - **DECLARES_PROPERTY** -> gui.impl.lobby.battle_pass.tooltips.battle_pass_quests_chain_tooltip_view.ViewSettings.flags (Runtime property descriptor)
- gui.impl.lobby.battle_pass.tooltips.battle_pass_quests_chain_tooltip_view.ViewSettings - **DECLARES_PROPERTY** -> gui.impl.lobby.battle_pass.tooltips.battle_pass_quests_chain_tooltip_view.ViewSettings.proxy (Runtime property descriptor)
- gui.impl.lobby.battle_pass.tooltips.battle_pass_quests_chain_tooltip_view.ViewSettings - **DECLARES_PROPERTY** -> gui.impl.lobby.battle_pass.tooltips.battle_pass_quests_chain_tooltip_view.ViewSettings.model (Runtime property descriptor)
- gui.impl.lobby.battle_pass.tooltips.battle_pass_quests_chain_tooltip_view.ViewImpl - **INHERITS** -> frameworks.wulf.view.view.View (Runtime class __bases__)
- gui.impl.lobby.battle_pass.tooltips.battle_pass_quests_chain_tooltip_view.ViewImpl - **INHERITS** -> helpers.events_handler.EventsHandler (Runtime class __bases__)
- gui.impl.lobby.battle_pass.tooltips.battle_pass_quests_chain_tooltip_view.ViewImpl - **INHERITS** -> py2to3.patched_typing.Generic (Runtime class __bases__)
- gui.impl.lobby.battle_pass.tooltips.battle_pass_quests_chain_tooltip_view.ViewImpl - **DECLARES_METHOD** -> gui.impl.lobby.battle_pass.tooltips.battle_pass_quests_chain_tooltip_view.ViewImpl._finalize (Runtime class dictionary)
- gui.impl.lobby.battle_pass.tooltips.battle_pass_quests_chain_tooltip_view.ViewImpl - **DECLARES_METHOD** -> gui.impl.lobby.battle_pass.tooltips.battle_pass_quests_chain_tooltip_view.ViewImpl._ViewImpl__createAdvancedTooltipContentWindow (Runtime class dictionary)
- gui.impl.lobby.battle_pass.tooltips.battle_pass_quests_chain_tooltip_view.ViewImpl - **DECLARES_METHOD** -> gui.impl.lobby.battle_pass.tooltips.battle_pass_quests_chain_tooltip_view.ViewImpl.prepareBackportPopOverArgs (Runtime class dictionary)
- gui.impl.lobby.battle_pass.tooltips.battle_pass_quests_chain_tooltip_view.ViewImpl - **DECLARES_METHOD** -> gui.impl.lobby.battle_pass.tooltips.battle_pass_quests_chain_tooltip_view.ViewImpl.createPopOver (Runtime class dictionary)
- gui.impl.lobby.battle_pass.tooltips.battle_pass_quests_chain_tooltip_view.ViewImpl - **DECLARES_METHOD** -> gui.impl.lobby.battle_pass.tooltips.battle_pass_quests_chain_tooltip_view.ViewImpl._ViewImpl__createSpecialTooltipContentWindow (Runtime class dictionary)
- gui.impl.lobby.battle_pass.tooltips.battle_pass_quests_chain_tooltip_view.ViewImpl - **DECLARES_METHOD** -> gui.impl.lobby.battle_pass.tooltips.battle_pass_quests_chain_tooltip_view.ViewImpl.createContextMenu (Runtime class dictionary)
- gui.impl.lobby.battle_pass.tooltips.battle_pass_quests_chain_tooltip_view.ViewImpl - **DECLARES_METHOD** -> gui.impl.lobby.battle_pass.tooltips.battle_pass_quests_chain_tooltip_view.ViewImpl.createPopOverContent (Runtime class dictionary)
- gui.impl.lobby.battle_pass.tooltips.battle_pass_quests_chain_tooltip_view.ViewImpl - **DECLARES_METHOD** -> gui.impl.lobby.battle_pass.tooltips.battle_pass_quests_chain_tooltip_view.ViewImpl.prepareBackportTooltipArgs (Runtime class dictionary)
- gui.impl.lobby.battle_pass.tooltips.battle_pass_quests_chain_tooltip_view.ViewImpl - **DECLARES_METHOD** -> gui.impl.lobby.battle_pass.tooltips.battle_pass_quests_chain_tooltip_view.ViewImpl._onLoading (Runtime class dictionary)
- gui.impl.lobby.battle_pass.tooltips.battle_pass_quests_chain_tooltip_view.ViewImpl - **DECLARES_METHOD** -> gui.impl.lobby.battle_pass.tooltips.battle_pass_quests_chain_tooltip_view.ViewImpl.createContextMenuContent (Runtime class dictionary)
- gui.impl.lobby.battle_pass.tooltips.battle_pass_quests_chain_tooltip_view.ViewImpl - **DECLARES_METHOD** -> gui.impl.lobby.battle_pass.tooltips.battle_pass_quests_chain_tooltip_view.ViewImpl.createToolTip (Runtime class dictionary)
- gui.impl.lobby.battle_pass.tooltips.battle_pass_quests_chain_tooltip_view.ViewImpl - **DECLARES_METHOD** -> gui.impl.lobby.battle_pass.tooltips.battle_pass_quests_chain_tooltip_view.ViewImpl._getPopOverLayer (Runtime class dictionary)
- gui.impl.lobby.battle_pass.tooltips.battle_pass_quests_chain_tooltip_view.ViewImpl - **DECLARES_METHOD** -> gui.impl.lobby.battle_pass.tooltips.battle_pass_quests_chain_tooltip_view.ViewImpl.createToolTipContent (Runtime class dictionary)
- gui.impl.lobby.battle_pass.tooltips.battle_pass_quests_chain_tooltip_view.ViewImpl - **DECLARES_METHOD** -> gui.impl.lobby.battle_pass.tooltips.battle_pass_quests_chain_tooltip_view.ViewImpl._ViewImpl__createBackportPopOverContent (Runtime class dictionary)
- gui.impl.lobby.battle_pass.tooltips.battle_pass_quests_chain_tooltip_view.BattlePassQuestsChainTooltipViewModel - **INHERITS** -> frameworks.wulf.view.view_model.ViewModel (Runtime class __bases__)
- gui.impl.lobby.battle_pass.tooltips.battle_pass_quests_chain_tooltip_view.BattlePassQuestsChainTooltipViewModel - **DECLARES_PROPERTY** -> gui.impl.lobby.battle_pass.tooltips.battle_pass_quests_chain_tooltip_view.BattlePassQuestsChainTooltipViewModel.rewards (Runtime property descriptor)
- gui.impl.lobby.battle_pass.tooltips.battle_pass_quests_chain_tooltip_view.BattlePassQuestsChainTooltipViewModel - **DECLARES_METHOD** -> gui.impl.lobby.battle_pass.tooltips.battle_pass_quests_chain_tooltip_view.BattlePassQuestsChainTooltipViewModel._initialize (Runtime class dictionary)
- gui.impl.lobby.battle_pass.tooltips.battle_pass_quests_chain_tooltip_view.BattlePassQuestsChainTooltipViewModel - **DECLARES_METHOD** -> gui.impl.lobby.battle_pass.tooltips.battle_pass_quests_chain_tooltip_view.BattlePassQuestsChainTooltipViewModel.getRewardsType (Runtime class dictionary)