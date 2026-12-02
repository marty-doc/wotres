# gui.impl.lobby.battle_matters.tooltips.battle_matters_token_tooltip_view

- **Source:** REPL
- **Source Status:** CONFIRMED
- **Topic:** User Interface
- **Identifier:** REPL://module/gui.impl.lobby.battle_matters.tooltips.battle_matters_token_tooltip_view
- **Objects:** 77
- **Updated:** 2026-12-02 11:10:36

## Objects

### gui.impl.lobby.battle_matters.tooltips.battle_matters_token_tooltip_view

- Type: module
- Evidence Levels: CONFIRMED

**Representation:**

scripts/client/gui/impl/lobby/battle_matters/tooltips/battle_matters_token_tooltip_view.pyc

**Attributes and Metadata (JSON):**

{
  "attribute_count": 15, 
  "attribute_names": [
    "BattleMattersTokenTooltipView", 
    "BattleMattersTokenTooltipViewModel", 
    "IBattleMattersController", 
    "IItemsCache", 
    "R", 
    "ViewImpl", 
    "ViewSettings", 
    "absolute_import", 
    "dependency"
  ]
}

**Additional Topics:** Battle Logic, Equipment and Consumables

### gui.impl.lobby.battle_matters.tooltips.battle_matters_token_tooltip_view.BattleMattersTokenTooltipView

- Type: class
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "attribute_count": 13, 
  "attribute_names": [
    "_BattleMattersTokenTooltipView__battleMattersController", 
    "_BattleMattersTokenTooltipView__itemsCache", 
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

**Additional Topics:** Battle Logic, Equipment and Consumables

### gui.impl.lobby.battle_matters.tooltips.battle_matters_token_tooltip_view.BattleMattersTokenTooltipView._onLoading

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.battle_matters.tooltips.battle_matters_token_tooltip_view.BattleMattersTokenTooltipView"
}

**Additional Topics:** Battle Logic, Equipment and Consumables

### gui.impl.lobby.battle_matters.tooltips.battle_matters_token_tooltip_view.BattleMattersTokenTooltipView.viewModel

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.impl.lobby.battle_matters.tooltips.battle_matters_token_tooltip_view.BattleMattersTokenTooltipView"
}

**Additional Topics:** Battle Logic, Battle Modes and Scenarios, Equipment and Consumables

### gui.impl.lobby.battle_matters.tooltips.battle_matters_token_tooltip_view.BattleMattersTokenTooltipViewModel

- Type: class
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "attribute_count": 7, 
  "attribute_names": [
    "_initialize", 
    "getEndDate", 
    "setEndDate"
  ], 
  "bases": [
    "frameworks.wulf.view.view_model.ViewModel"
  ]
}

**Additional Topics:** Battle Logic, Battle Modes and Scenarios, Equipment and Consumables

### gui.impl.lobby.battle_matters.tooltips.battle_matters_token_tooltip_view.BattleMattersTokenTooltipViewModel._initialize

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.battle_matters.tooltips.battle_matters_token_tooltip_view.BattleMattersTokenTooltipViewModel"
}

**Additional Topics:** Battle Logic, Battle Modes and Scenarios, Equipment and Consumables

### gui.impl.lobby.battle_matters.tooltips.battle_matters_token_tooltip_view.BattleMattersTokenTooltipViewModel.getEndDate

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.battle_matters.tooltips.battle_matters_token_tooltip_view.BattleMattersTokenTooltipViewModel"
}

**Additional Topics:** Battle Logic, Battle Modes and Scenarios, Equipment and Consumables

### gui.impl.lobby.battle_matters.tooltips.battle_matters_token_tooltip_view.BattleMattersTokenTooltipViewModel.setEndDate

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, value)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.battle_matters.tooltips.battle_matters_token_tooltip_view.BattleMattersTokenTooltipViewModel"
}

**Additional Topics:** Battle Logic, Battle Modes and Scenarios, Equipment and Consumables

### gui.impl.lobby.battle_matters.tooltips.battle_matters_token_tooltip_view.IBattleMattersController

- Type: class
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "attribute_count": 43, 
  "attribute_names": [
    "fini", 
    "getBattleMattersQuests", 
    "getCompensationBattleMattersQuests", 
    "getCompletedBattleMattersQuests", 
    "getCompletedBattleMattersQuestsCount", 
    "getCountBattleMattersQuests", 
    "getCurrentQuest", 
    "getDelayedRewardCurrencyToken", 
    "getDelayedRewardToken", 
    "getFinalQuest", 
    "getIntermediateQuests", 
    "getNotCompletedBattleMattersQuests", 
    "getQuestByIdx", 
    "getQuestProgress", 
    "getQuestsWithDelayedReward", 
    "getRegularBattleMattersQuests", 
    "getSelectedVehicle", 
    "hasAccessToken", 
    "hasDelayedRewards", 
    "hasDelayedRewardsInQuest", 
    "hasLinkedIntermediateQuest", 
    "init", 
    "isActive", 
    "isBattleMattersQuest", 
    "isBattleMattersQuestID", 
    "isCompensationBattleMattersQuest", 
    "isCompensationBattleMattersQuestID", 
    "isEnabled", 
    "isFinalQuest", 
    "isFinished", 
    "isIntermediateBattleMattersQuest", 
    "isIntermediateBattleMattersQuestID", 
    "isPaused", 
    "isRegularBattleMattersQuest", 
    "isRegularBattleMattersQuestID", 
    "onFinish", 
    "onStateChanged", 
    "progressWatcher", 
    "showAwardView"
  ], 
  "bases": [
    "__builtin__.object"
  ]
}

**Additional Topics:** Battle Logic, Entities and Components, Equipment and Consumables

### gui.impl.lobby.battle_matters.tooltips.battle_matters_token_tooltip_view.IBattleMattersController.fini

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.battle_matters.tooltips.battle_matters_token_tooltip_view.IBattleMattersController"
}

**Additional Topics:** Battle Logic, Entities and Components, Equipment and Consumables

### gui.impl.lobby.battle_matters.tooltips.battle_matters_token_tooltip_view.IBattleMattersController.getBattleMattersQuests

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.battle_matters.tooltips.battle_matters_token_tooltip_view.IBattleMattersController"
}

**Additional Topics:** Battle Logic, Entities and Components, Equipment and Consumables, Missions and Objectives

### gui.impl.lobby.battle_matters.tooltips.battle_matters_token_tooltip_view.IBattleMattersController.getCompensationBattleMattersQuests

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.battle_matters.tooltips.battle_matters_token_tooltip_view.IBattleMattersController"
}

**Additional Topics:** Battle Logic, Entities and Components, Equipment and Consumables, Missions and Objectives

### gui.impl.lobby.battle_matters.tooltips.battle_matters_token_tooltip_view.IBattleMattersController.getCompletedBattleMattersQuests

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.battle_matters.tooltips.battle_matters_token_tooltip_view.IBattleMattersController"
}

**Additional Topics:** Battle Logic, Entities and Components, Equipment and Consumables, Missions and Objectives

### gui.impl.lobby.battle_matters.tooltips.battle_matters_token_tooltip_view.IBattleMattersController.getCompletedBattleMattersQuestsCount

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.battle_matters.tooltips.battle_matters_token_tooltip_view.IBattleMattersController"
}

**Additional Topics:** Battle Logic, Entities and Components, Equipment and Consumables, Missions and Objectives

### gui.impl.lobby.battle_matters.tooltips.battle_matters_token_tooltip_view.IBattleMattersController.getCountBattleMattersQuests

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.battle_matters.tooltips.battle_matters_token_tooltip_view.IBattleMattersController"
}

**Additional Topics:** Battle Logic, Entities and Components, Equipment and Consumables, Missions and Objectives

### gui.impl.lobby.battle_matters.tooltips.battle_matters_token_tooltip_view.IBattleMattersController.getCurrentQuest

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.battle_matters.tooltips.battle_matters_token_tooltip_view.IBattleMattersController"
}

**Additional Topics:** Battle Logic, Entities and Components, Equipment and Consumables, Missions and Objectives

### gui.impl.lobby.battle_matters.tooltips.battle_matters_token_tooltip_view.IBattleMattersController.getDelayedRewardCurrencyToken

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.battle_matters.tooltips.battle_matters_token_tooltip_view.IBattleMattersController"
}

**Additional Topics:** Progression and Economy, Battle Logic, Entities and Components, Equipment and Consumables

### gui.impl.lobby.battle_matters.tooltips.battle_matters_token_tooltip_view.IBattleMattersController.getDelayedRewardToken

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.battle_matters.tooltips.battle_matters_token_tooltip_view.IBattleMattersController"
}

**Additional Topics:** Battle Logic, Entities and Components, Equipment and Consumables, Progression and Economy

### gui.impl.lobby.battle_matters.tooltips.battle_matters_token_tooltip_view.IBattleMattersController.getFinalQuest

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.battle_matters.tooltips.battle_matters_token_tooltip_view.IBattleMattersController"
}

**Additional Topics:** Battle Logic, Entities and Components, Equipment and Consumables, Missions and Objectives

### gui.impl.lobby.battle_matters.tooltips.battle_matters_token_tooltip_view.IBattleMattersController.getIntermediateQuests

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.battle_matters.tooltips.battle_matters_token_tooltip_view.IBattleMattersController"
}

**Additional Topics:** Battle Logic, Entities and Components, Equipment and Consumables, Missions and Objectives

### gui.impl.lobby.battle_matters.tooltips.battle_matters_token_tooltip_view.IBattleMattersController.getNotCompletedBattleMattersQuests

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.battle_matters.tooltips.battle_matters_token_tooltip_view.IBattleMattersController"
}

**Additional Topics:** Battle Logic, Entities and Components, Equipment and Consumables, Missions and Objectives

### gui.impl.lobby.battle_matters.tooltips.battle_matters_token_tooltip_view.IBattleMattersController.getQuestByIdx

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, questIdx)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.battle_matters.tooltips.battle_matters_token_tooltip_view.IBattleMattersController"
}

**Additional Topics:** Battle Logic, Entities and Components, Equipment and Consumables, Missions and Objectives

### gui.impl.lobby.battle_matters.tooltips.battle_matters_token_tooltip_view.IBattleMattersController.getQuestProgress

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, quest)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.battle_matters.tooltips.battle_matters_token_tooltip_view.IBattleMattersController"
}

**Additional Topics:** Battle Logic, Entities and Components, Equipment and Consumables, Missions and Objectives

### gui.impl.lobby.battle_matters.tooltips.battle_matters_token_tooltip_view.IBattleMattersController.getQuestsWithDelayedReward

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.battle_matters.tooltips.battle_matters_token_tooltip_view.IBattleMattersController"
}

**Additional Topics:** Battle Logic, Entities and Components, Equipment and Consumables, Missions and Objectives

### gui.impl.lobby.battle_matters.tooltips.battle_matters_token_tooltip_view.IBattleMattersController.getRegularBattleMattersQuests

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.battle_matters.tooltips.battle_matters_token_tooltip_view.IBattleMattersController"
}

**Additional Topics:** Battle Logic, Entities and Components, Equipment and Consumables, Missions and Objectives

### gui.impl.lobby.battle_matters.tooltips.battle_matters_token_tooltip_view.IBattleMattersController.getSelectedVehicle

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.battle_matters.tooltips.battle_matters_token_tooltip_view.IBattleMattersController"
}

**Additional Topics:** Battle Logic, Entities and Components, Equipment and Consumables, Vehicles

### gui.impl.lobby.battle_matters.tooltips.battle_matters_token_tooltip_view.IBattleMattersController.hasAccessToken

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.battle_matters.tooltips.battle_matters_token_tooltip_view.IBattleMattersController"
}

**Additional Topics:** Battle Logic, Entities and Components, Equipment and Consumables

### gui.impl.lobby.battle_matters.tooltips.battle_matters_token_tooltip_view.IBattleMattersController.hasDelayedRewards

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.battle_matters.tooltips.battle_matters_token_tooltip_view.IBattleMattersController"
}

**Additional Topics:** Battle Logic, Entities and Components, Equipment and Consumables, Progression and Economy

### gui.impl.lobby.battle_matters.tooltips.battle_matters_token_tooltip_view.IBattleMattersController.hasDelayedRewardsInQuest

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, quest)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.battle_matters.tooltips.battle_matters_token_tooltip_view.IBattleMattersController"
}

**Additional Topics:** Battle Logic, Entities and Components, Equipment and Consumables, Missions and Objectives

### gui.impl.lobby.battle_matters.tooltips.battle_matters_token_tooltip_view.IBattleMattersController.hasLinkedIntermediateQuest

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, quest)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.battle_matters.tooltips.battle_matters_token_tooltip_view.IBattleMattersController"
}

**Additional Topics:** Battle Logic, Entities and Components, Equipment and Consumables, Missions and Objectives

### gui.impl.lobby.battle_matters.tooltips.battle_matters_token_tooltip_view.IBattleMattersController.init

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.battle_matters.tooltips.battle_matters_token_tooltip_view.IBattleMattersController"
}

**Additional Topics:** Battle Logic, Entities and Components, Equipment and Consumables

### gui.impl.lobby.battle_matters.tooltips.battle_matters_token_tooltip_view.IBattleMattersController.isActive

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.battle_matters.tooltips.battle_matters_token_tooltip_view.IBattleMattersController"
}

**Additional Topics:** Battle Logic, Entities and Components, Equipment and Consumables

### gui.impl.lobby.battle_matters.tooltips.battle_matters_token_tooltip_view.IBattleMattersController.isBattleMattersQuest

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (quest)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.battle_matters.tooltips.battle_matters_token_tooltip_view.IBattleMattersController"
}

**Additional Topics:** Battle Logic, Entities and Components, Equipment and Consumables, Missions and Objectives

### gui.impl.lobby.battle_matters.tooltips.battle_matters_token_tooltip_view.IBattleMattersController.isBattleMattersQuestID

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (questID)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.battle_matters.tooltips.battle_matters_token_tooltip_view.IBattleMattersController"
}

**Additional Topics:** Battle Logic, Entities and Components, Equipment and Consumables, Missions and Objectives

### gui.impl.lobby.battle_matters.tooltips.battle_matters_token_tooltip_view.IBattleMattersController.isCompensationBattleMattersQuest

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (quest)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.battle_matters.tooltips.battle_matters_token_tooltip_view.IBattleMattersController"
}

**Additional Topics:** Battle Logic, Entities and Components, Equipment and Consumables, Missions and Objectives

### gui.impl.lobby.battle_matters.tooltips.battle_matters_token_tooltip_view.IBattleMattersController.isCompensationBattleMattersQuestID

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (questID)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.battle_matters.tooltips.battle_matters_token_tooltip_view.IBattleMattersController"
}

**Additional Topics:** Battle Logic, Entities and Components, Equipment and Consumables, Missions and Objectives

### gui.impl.lobby.battle_matters.tooltips.battle_matters_token_tooltip_view.IBattleMattersController.isEnabled

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.battle_matters.tooltips.battle_matters_token_tooltip_view.IBattleMattersController"
}

**Additional Topics:** Battle Logic, Entities and Components, Equipment and Consumables

### gui.impl.lobby.battle_matters.tooltips.battle_matters_token_tooltip_view.IBattleMattersController.isFinalQuest

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, quest)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.battle_matters.tooltips.battle_matters_token_tooltip_view.IBattleMattersController"
}

**Additional Topics:** Battle Logic, Entities and Components, Equipment and Consumables, Missions and Objectives

### gui.impl.lobby.battle_matters.tooltips.battle_matters_token_tooltip_view.IBattleMattersController.isFinished

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.battle_matters.tooltips.battle_matters_token_tooltip_view.IBattleMattersController"
}

**Additional Topics:** Battle Logic, Entities and Components, Equipment and Consumables

### gui.impl.lobby.battle_matters.tooltips.battle_matters_token_tooltip_view.IBattleMattersController.isIntermediateBattleMattersQuest

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (quest)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.battle_matters.tooltips.battle_matters_token_tooltip_view.IBattleMattersController"
}

**Additional Topics:** Battle Logic, Entities and Components, Equipment and Consumables, Missions and Objectives

### gui.impl.lobby.battle_matters.tooltips.battle_matters_token_tooltip_view.IBattleMattersController.isIntermediateBattleMattersQuestID

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (questID)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.battle_matters.tooltips.battle_matters_token_tooltip_view.IBattleMattersController"
}

**Additional Topics:** Battle Logic, Entities and Components, Equipment and Consumables, Missions and Objectives

### gui.impl.lobby.battle_matters.tooltips.battle_matters_token_tooltip_view.IBattleMattersController.isPaused

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.battle_matters.tooltips.battle_matters_token_tooltip_view.IBattleMattersController"
}

**Additional Topics:** Battle Logic, Entities and Components, Equipment and Consumables

### gui.impl.lobby.battle_matters.tooltips.battle_matters_token_tooltip_view.IBattleMattersController.isRegularBattleMattersQuest

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (quest)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.battle_matters.tooltips.battle_matters_token_tooltip_view.IBattleMattersController"
}

**Additional Topics:** Battle Logic, Entities and Components, Equipment and Consumables, Missions and Objectives

### gui.impl.lobby.battle_matters.tooltips.battle_matters_token_tooltip_view.IBattleMattersController.isRegularBattleMattersQuestID

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (questID)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.battle_matters.tooltips.battle_matters_token_tooltip_view.IBattleMattersController"
}

**Additional Topics:** Battle Logic, Entities and Components, Equipment and Consumables, Missions and Objectives

### gui.impl.lobby.battle_matters.tooltips.battle_matters_token_tooltip_view.IBattleMattersController.progressWatcher

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.impl.lobby.battle_matters.tooltips.battle_matters_token_tooltip_view.IBattleMattersController"
}

**Additional Topics:** Battle Logic, Entities and Components, Equipment and Consumables

### gui.impl.lobby.battle_matters.tooltips.battle_matters_token_tooltip_view.IBattleMattersController.showAwardView

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.battle_matters.tooltips.battle_matters_token_tooltip_view.IBattleMattersController"
}

**Additional Topics:** Battle Logic, Entities and Components, Equipment and Consumables

### gui.impl.lobby.battle_matters.tooltips.battle_matters_token_tooltip_view.IItemsCache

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

**Additional Topics:** Battle Logic, Equipment and Consumables

### gui.impl.lobby.battle_matters.tooltips.battle_matters_token_tooltip_view.IItemsCache.compatVehiclesCache

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.impl.lobby.battle_matters.tooltips.battle_matters_token_tooltip_view.IItemsCache"
}

**Additional Topics:** Battle Logic, Equipment and Consumables, Vehicles

### gui.impl.lobby.battle_matters.tooltips.battle_matters_token_tooltip_view.IItemsCache.fini

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.battle_matters.tooltips.battle_matters_token_tooltip_view.IItemsCache"
}

**Additional Topics:** Battle Logic, Equipment and Consumables

### gui.impl.lobby.battle_matters.tooltips.battle_matters_token_tooltip_view.IItemsCache.init

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.battle_matters.tooltips.battle_matters_token_tooltip_view.IItemsCache"
}

**Additional Topics:** Battle Logic, Equipment and Consumables

### gui.impl.lobby.battle_matters.tooltips.battle_matters_token_tooltip_view.IItemsCache.items

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.impl.lobby.battle_matters.tooltips.battle_matters_token_tooltip_view.IItemsCache"
}

**Additional Topics:** Battle Logic, Equipment and Consumables

### gui.impl.lobby.battle_matters.tooltips.battle_matters_token_tooltip_view.IItemsCache.onDisconnected

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.battle_matters.tooltips.battle_matters_token_tooltip_view.IItemsCache"
}

**Additional Topics:** Battle Logic, Equipment and Consumables

### gui.impl.lobby.battle_matters.tooltips.battle_matters_token_tooltip_view.IItemsCache.update

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.battle_matters.tooltips.battle_matters_token_tooltip_view.IItemsCache"
}

**Additional Topics:** Battle Logic, Equipment and Consumables

### gui.impl.lobby.battle_matters.tooltips.battle_matters_token_tooltip_view.IItemsCache.waitForSync

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.impl.lobby.battle_matters.tooltips.battle_matters_token_tooltip_view.IItemsCache"
}

**Additional Topics:** Battle Logic, Client-Server Communication, Equipment and Consumables

### gui.impl.lobby.battle_matters.tooltips.battle_matters_token_tooltip_view.R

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

**Additional Topics:** XML and Game Configuration, Battle Logic, Equipment and Consumables, Resources and Configuration

### gui.impl.lobby.battle_matters.tooltips.battle_matters_token_tooltip_view.ViewImpl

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

**Additional Topics:** Battle Logic, Equipment and Consumables

### gui.impl.lobby.battle_matters.tooltips.battle_matters_token_tooltip_view.ViewImpl._ViewImpl__createAdvancedTooltipContentWindow

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, event, parentWindow)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.battle_matters.tooltips.battle_matters_token_tooltip_view.ViewImpl"
}

### gui.impl.lobby.battle_matters.tooltips.battle_matters_token_tooltip_view.ViewImpl._ViewImpl__createBackportPopOverContent

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, event)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.battle_matters.tooltips.battle_matters_token_tooltip_view.ViewImpl"
}

**Additional Topics:** Battle Logic, Equipment and Consumables

### gui.impl.lobby.battle_matters.tooltips.battle_matters_token_tooltip_view.ViewImpl._ViewImpl__createSpecialTooltipContentWindow

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, event, parentWindow)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.battle_matters.tooltips.battle_matters_token_tooltip_view.ViewImpl"
}

### gui.impl.lobby.battle_matters.tooltips.battle_matters_token_tooltip_view.ViewImpl._finalize

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.battle_matters.tooltips.battle_matters_token_tooltip_view.ViewImpl"
}

**Additional Topics:** Battle Logic, Equipment and Consumables

### gui.impl.lobby.battle_matters.tooltips.battle_matters_token_tooltip_view.ViewImpl._getPopOverLayer

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.battle_matters.tooltips.battle_matters_token_tooltip_view.ViewImpl"
}

**Additional Topics:** Battle Logic, Equipment and Consumables

### gui.impl.lobby.battle_matters.tooltips.battle_matters_token_tooltip_view.ViewImpl._onLoading

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, *args, **kwargs)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.battle_matters.tooltips.battle_matters_token_tooltip_view.ViewImpl"
}

**Additional Topics:** Battle Logic, Equipment and Consumables

### gui.impl.lobby.battle_matters.tooltips.battle_matters_token_tooltip_view.ViewImpl.createContextMenu

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, event)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.battle_matters.tooltips.battle_matters_token_tooltip_view.ViewImpl"
}

**Additional Topics:** Battle Logic, Equipment and Consumables, Localization and Text

### gui.impl.lobby.battle_matters.tooltips.battle_matters_token_tooltip_view.ViewImpl.createContextMenuContent

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, event)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.battle_matters.tooltips.battle_matters_token_tooltip_view.ViewImpl"
}

**Additional Topics:** Battle Logic, Equipment and Consumables, Localization and Text

### gui.impl.lobby.battle_matters.tooltips.battle_matters_token_tooltip_view.ViewImpl.createPopOver

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, event)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.battle_matters.tooltips.battle_matters_token_tooltip_view.ViewImpl"
}

**Additional Topics:** Battle Logic, Equipment and Consumables

### gui.impl.lobby.battle_matters.tooltips.battle_matters_token_tooltip_view.ViewImpl.createPopOverContent

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, event)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.battle_matters.tooltips.battle_matters_token_tooltip_view.ViewImpl"
}

**Additional Topics:** Battle Logic, Equipment and Consumables

### gui.impl.lobby.battle_matters.tooltips.battle_matters_token_tooltip_view.ViewImpl.createToolTip

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, event)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.battle_matters.tooltips.battle_matters_token_tooltip_view.ViewImpl"
}

**Additional Topics:** Battle Logic, Equipment and Consumables

### gui.impl.lobby.battle_matters.tooltips.battle_matters_token_tooltip_view.ViewImpl.createToolTipContent

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, event, contentID)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.battle_matters.tooltips.battle_matters_token_tooltip_view.ViewImpl"
}

**Additional Topics:** Battle Logic, Equipment and Consumables

### gui.impl.lobby.battle_matters.tooltips.battle_matters_token_tooltip_view.ViewImpl.prepareBackportPopOverArgs

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, args)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.battle_matters.tooltips.battle_matters_token_tooltip_view.ViewImpl"
}

**Additional Topics:** Battle Logic, Equipment and Consumables

### gui.impl.lobby.battle_matters.tooltips.battle_matters_token_tooltip_view.ViewImpl.prepareBackportTooltipArgs

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, args)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.battle_matters.tooltips.battle_matters_token_tooltip_view.ViewImpl"
}

**Additional Topics:** Battle Logic, Equipment and Consumables

### gui.impl.lobby.battle_matters.tooltips.battle_matters_token_tooltip_view.ViewSettings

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

**Additional Topics:** Battle Logic, Equipment and Consumables, Resources and Configuration, XML and Game Configuration

### gui.impl.lobby.battle_matters.tooltips.battle_matters_token_tooltip_view.ViewSettings.clear

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.battle_matters.tooltips.battle_matters_token_tooltip_view.ViewSettings"
}

**Additional Topics:** Battle Logic, Equipment and Consumables, Resources and Configuration, XML and Game Configuration

### gui.impl.lobby.battle_matters.tooltips.battle_matters_token_tooltip_view.ViewSettings.flags

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": true, 
  "owner_class": "gui.impl.lobby.battle_matters.tooltips.battle_matters_token_tooltip_view.ViewSettings"
}

**Additional Topics:** Battle Logic, Equipment and Consumables, Resources and Configuration, XML and Game Configuration

### gui.impl.lobby.battle_matters.tooltips.battle_matters_token_tooltip_view.ViewSettings.layoutID

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": true, 
  "owner_class": "gui.impl.lobby.battle_matters.tooltips.battle_matters_token_tooltip_view.ViewSettings"
}

**Additional Topics:** Battle Logic, Equipment and Consumables, Resources and Configuration, XML and Game Configuration

### gui.impl.lobby.battle_matters.tooltips.battle_matters_token_tooltip_view.ViewSettings.model

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": true, 
  "owner_class": "gui.impl.lobby.battle_matters.tooltips.battle_matters_token_tooltip_view.ViewSettings"
}

**Additional Topics:** Battle Logic, Battle Modes and Scenarios, Equipment and Consumables, Resources and Configuration

### gui.impl.lobby.battle_matters.tooltips.battle_matters_token_tooltip_view.ViewSettings.proxy

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.impl.lobby.battle_matters.tooltips.battle_matters_token_tooltip_view.ViewSettings"
}

**Additional Topics:** Battle Logic, Equipment and Consumables, Resources and Configuration, XML and Game Configuration

### gui.impl.lobby.battle_matters.tooltips.battle_matters_token_tooltip_view.ViewSettings.sharedLayoutID

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": true, 
  "owner_class": "gui.impl.lobby.battle_matters.tooltips.battle_matters_token_tooltip_view.ViewSettings"
}

**Additional Topics:** Battle Logic, Equipment and Consumables, Resources and Configuration, XML and Game Configuration

## Relationships

- gui.impl.lobby.battle_matters.tooltips.battle_matters_token_tooltip_view.BattleMattersTokenTooltipViewModel - **INHERITS** -> frameworks.wulf.view.view_model.ViewModel (Runtime class __bases__)
- gui.impl.lobby.battle_matters.tooltips.battle_matters_token_tooltip_view.BattleMattersTokenTooltipViewModel - **DECLARES_METHOD** -> gui.impl.lobby.battle_matters.tooltips.battle_matters_token_tooltip_view.BattleMattersTokenTooltipViewModel.getEndDate (Runtime class dictionary)
- gui.impl.lobby.battle_matters.tooltips.battle_matters_token_tooltip_view.BattleMattersTokenTooltipViewModel - **DECLARES_METHOD** -> gui.impl.lobby.battle_matters.tooltips.battle_matters_token_tooltip_view.BattleMattersTokenTooltipViewModel.setEndDate (Runtime class dictionary)
- gui.impl.lobby.battle_matters.tooltips.battle_matters_token_tooltip_view.BattleMattersTokenTooltipViewModel - **DECLARES_METHOD** -> gui.impl.lobby.battle_matters.tooltips.battle_matters_token_tooltip_view.BattleMattersTokenTooltipViewModel._initialize (Runtime class dictionary)
- gui.impl.lobby.battle_matters.tooltips.battle_matters_token_tooltip_view.BattleMattersTokenTooltipView - **INHERITS** -> gui.impl.pub.view_impl.ViewImpl (Runtime class __bases__)
- gui.impl.lobby.battle_matters.tooltips.battle_matters_token_tooltip_view.BattleMattersTokenTooltipView - **DECLARES_PROPERTY** -> gui.impl.lobby.battle_matters.tooltips.battle_matters_token_tooltip_view.BattleMattersTokenTooltipView.viewModel (Runtime property descriptor)
- gui.impl.lobby.battle_matters.tooltips.battle_matters_token_tooltip_view.BattleMattersTokenTooltipView - **DECLARES_METHOD** -> gui.impl.lobby.battle_matters.tooltips.battle_matters_token_tooltip_view.BattleMattersTokenTooltipView._onLoading (Runtime class dictionary)
- gui.impl.lobby.battle_matters.tooltips.battle_matters_token_tooltip_view - **IMPORTS** -> helpers.dependency (Runtime module namespace reference)
- gui.impl.lobby.battle_matters.tooltips.battle_matters_token_tooltip_view.IItemsCache - **INHERITS** -> skeletons.gui.shared.utils.requesters.IRequester (Runtime class __bases__)
- gui.impl.lobby.battle_matters.tooltips.battle_matters_token_tooltip_view.IItemsCache - **DECLARES_PROPERTY** -> gui.impl.lobby.battle_matters.tooltips.battle_matters_token_tooltip_view.IItemsCache.waitForSync (Runtime property descriptor)
- gui.impl.lobby.battle_matters.tooltips.battle_matters_token_tooltip_view.IItemsCache - **DECLARES_PROPERTY** -> gui.impl.lobby.battle_matters.tooltips.battle_matters_token_tooltip_view.IItemsCache.items (Runtime property descriptor)
- gui.impl.lobby.battle_matters.tooltips.battle_matters_token_tooltip_view.IItemsCache - **DECLARES_PROPERTY** -> gui.impl.lobby.battle_matters.tooltips.battle_matters_token_tooltip_view.IItemsCache.compatVehiclesCache (Runtime property descriptor)
- gui.impl.lobby.battle_matters.tooltips.battle_matters_token_tooltip_view.IItemsCache - **DECLARES_METHOD** -> gui.impl.lobby.battle_matters.tooltips.battle_matters_token_tooltip_view.IItemsCache.update (Runtime class dictionary)
- gui.impl.lobby.battle_matters.tooltips.battle_matters_token_tooltip_view.IItemsCache - **DECLARES_METHOD** -> gui.impl.lobby.battle_matters.tooltips.battle_matters_token_tooltip_view.IItemsCache.fini (Runtime class dictionary)
- gui.impl.lobby.battle_matters.tooltips.battle_matters_token_tooltip_view.IItemsCache - **DECLARES_METHOD** -> gui.impl.lobby.battle_matters.tooltips.battle_matters_token_tooltip_view.IItemsCache.init (Runtime class dictionary)
- gui.impl.lobby.battle_matters.tooltips.battle_matters_token_tooltip_view.IItemsCache - **DECLARES_METHOD** -> gui.impl.lobby.battle_matters.tooltips.battle_matters_token_tooltip_view.IItemsCache.onDisconnected (Runtime class dictionary)
- gui.impl.lobby.battle_matters.tooltips.battle_matters_token_tooltip_view.ViewSettings - **INHERITS** -> py2to3.patched_typing.Generic (Runtime class __bases__)
- gui.impl.lobby.battle_matters.tooltips.battle_matters_token_tooltip_view.ViewSettings - **DECLARES_PROPERTY** -> gui.impl.lobby.battle_matters.tooltips.battle_matters_token_tooltip_view.ViewSettings.sharedLayoutID (Runtime property descriptor)
- gui.impl.lobby.battle_matters.tooltips.battle_matters_token_tooltip_view.ViewSettings - **DECLARES_PROPERTY** -> gui.impl.lobby.battle_matters.tooltips.battle_matters_token_tooltip_view.ViewSettings.layoutID (Runtime property descriptor)
- gui.impl.lobby.battle_matters.tooltips.battle_matters_token_tooltip_view.ViewSettings - **DECLARES_METHOD** -> gui.impl.lobby.battle_matters.tooltips.battle_matters_token_tooltip_view.ViewSettings.clear (Runtime class dictionary)
- gui.impl.lobby.battle_matters.tooltips.battle_matters_token_tooltip_view.ViewSettings - **DECLARES_PROPERTY** -> gui.impl.lobby.battle_matters.tooltips.battle_matters_token_tooltip_view.ViewSettings.flags (Runtime property descriptor)
- gui.impl.lobby.battle_matters.tooltips.battle_matters_token_tooltip_view.ViewSettings - **DECLARES_PROPERTY** -> gui.impl.lobby.battle_matters.tooltips.battle_matters_token_tooltip_view.ViewSettings.proxy (Runtime property descriptor)
- gui.impl.lobby.battle_matters.tooltips.battle_matters_token_tooltip_view.ViewSettings - **DECLARES_PROPERTY** -> gui.impl.lobby.battle_matters.tooltips.battle_matters_token_tooltip_view.ViewSettings.model (Runtime property descriptor)
- gui.impl.lobby.battle_matters.tooltips.battle_matters_token_tooltip_view.ViewImpl - **INHERITS** -> frameworks.wulf.view.view.View (Runtime class __bases__)
- gui.impl.lobby.battle_matters.tooltips.battle_matters_token_tooltip_view.ViewImpl - **INHERITS** -> helpers.events_handler.EventsHandler (Runtime class __bases__)
- gui.impl.lobby.battle_matters.tooltips.battle_matters_token_tooltip_view.ViewImpl - **INHERITS** -> py2to3.patched_typing.Generic (Runtime class __bases__)
- gui.impl.lobby.battle_matters.tooltips.battle_matters_token_tooltip_view.ViewImpl - **DECLARES_METHOD** -> gui.impl.lobby.battle_matters.tooltips.battle_matters_token_tooltip_view.ViewImpl._finalize (Runtime class dictionary)
- gui.impl.lobby.battle_matters.tooltips.battle_matters_token_tooltip_view.ViewImpl - **DECLARES_METHOD** -> gui.impl.lobby.battle_matters.tooltips.battle_matters_token_tooltip_view.ViewImpl._ViewImpl__createAdvancedTooltipContentWindow (Runtime class dictionary)
- gui.impl.lobby.battle_matters.tooltips.battle_matters_token_tooltip_view.ViewImpl - **DECLARES_METHOD** -> gui.impl.lobby.battle_matters.tooltips.battle_matters_token_tooltip_view.ViewImpl.prepareBackportPopOverArgs (Runtime class dictionary)
- gui.impl.lobby.battle_matters.tooltips.battle_matters_token_tooltip_view.ViewImpl - **DECLARES_METHOD** -> gui.impl.lobby.battle_matters.tooltips.battle_matters_token_tooltip_view.ViewImpl.createPopOver (Runtime class dictionary)
- gui.impl.lobby.battle_matters.tooltips.battle_matters_token_tooltip_view.ViewImpl - **DECLARES_METHOD** -> gui.impl.lobby.battle_matters.tooltips.battle_matters_token_tooltip_view.ViewImpl._ViewImpl__createSpecialTooltipContentWindow (Runtime class dictionary)
- gui.impl.lobby.battle_matters.tooltips.battle_matters_token_tooltip_view.ViewImpl - **DECLARES_METHOD** -> gui.impl.lobby.battle_matters.tooltips.battle_matters_token_tooltip_view.ViewImpl.createContextMenu (Runtime class dictionary)
- gui.impl.lobby.battle_matters.tooltips.battle_matters_token_tooltip_view.ViewImpl - **DECLARES_METHOD** -> gui.impl.lobby.battle_matters.tooltips.battle_matters_token_tooltip_view.ViewImpl.createPopOverContent (Runtime class dictionary)
- gui.impl.lobby.battle_matters.tooltips.battle_matters_token_tooltip_view.ViewImpl - **DECLARES_METHOD** -> gui.impl.lobby.battle_matters.tooltips.battle_matters_token_tooltip_view.ViewImpl.prepareBackportTooltipArgs (Runtime class dictionary)
- gui.impl.lobby.battle_matters.tooltips.battle_matters_token_tooltip_view.ViewImpl - **DECLARES_METHOD** -> gui.impl.lobby.battle_matters.tooltips.battle_matters_token_tooltip_view.ViewImpl._onLoading (Runtime class dictionary)
- gui.impl.lobby.battle_matters.tooltips.battle_matters_token_tooltip_view.ViewImpl - **DECLARES_METHOD** -> gui.impl.lobby.battle_matters.tooltips.battle_matters_token_tooltip_view.ViewImpl.createContextMenuContent (Runtime class dictionary)
- gui.impl.lobby.battle_matters.tooltips.battle_matters_token_tooltip_view.ViewImpl - **DECLARES_METHOD** -> gui.impl.lobby.battle_matters.tooltips.battle_matters_token_tooltip_view.ViewImpl.createToolTip (Runtime class dictionary)
- gui.impl.lobby.battle_matters.tooltips.battle_matters_token_tooltip_view.ViewImpl - **DECLARES_METHOD** -> gui.impl.lobby.battle_matters.tooltips.battle_matters_token_tooltip_view.ViewImpl._getPopOverLayer (Runtime class dictionary)
- gui.impl.lobby.battle_matters.tooltips.battle_matters_token_tooltip_view.ViewImpl - **DECLARES_METHOD** -> gui.impl.lobby.battle_matters.tooltips.battle_matters_token_tooltip_view.ViewImpl.createToolTipContent (Runtime class dictionary)
- gui.impl.lobby.battle_matters.tooltips.battle_matters_token_tooltip_view.ViewImpl - **DECLARES_METHOD** -> gui.impl.lobby.battle_matters.tooltips.battle_matters_token_tooltip_view.ViewImpl._ViewImpl__createBackportPopOverContent (Runtime class dictionary)
- gui.impl.lobby.battle_matters.tooltips.battle_matters_token_tooltip_view.IBattleMattersController - **INHERITS** -> __builtin__.object (Runtime class __bases__)
- gui.impl.lobby.battle_matters.tooltips.battle_matters_token_tooltip_view.IBattleMattersController - **DECLARES_METHOD** -> gui.impl.lobby.battle_matters.tooltips.battle_matters_token_tooltip_view.IBattleMattersController.isRegularBattleMattersQuest (Runtime class dictionary)
- gui.impl.lobby.battle_matters.tooltips.battle_matters_token_tooltip_view.IBattleMattersController - **DECLARES_METHOD** -> gui.impl.lobby.battle_matters.tooltips.battle_matters_token_tooltip_view.IBattleMattersController.getQuestProgress (Runtime class dictionary)
- gui.impl.lobby.battle_matters.tooltips.battle_matters_token_tooltip_view.IBattleMattersController - **DECLARES_METHOD** -> gui.impl.lobby.battle_matters.tooltips.battle_matters_token_tooltip_view.IBattleMattersController.isRegularBattleMattersQuestID (Runtime class dictionary)
- gui.impl.lobby.battle_matters.tooltips.battle_matters_token_tooltip_view.IBattleMattersController - **DECLARES_METHOD** -> gui.impl.lobby.battle_matters.tooltips.battle_matters_token_tooltip_view.IBattleMattersController.isIntermediateBattleMattersQuest (Runtime class dictionary)
- gui.impl.lobby.battle_matters.tooltips.battle_matters_token_tooltip_view.IBattleMattersController - **DECLARES_METHOD** -> gui.impl.lobby.battle_matters.tooltips.battle_matters_token_tooltip_view.IBattleMattersController.fini (Runtime class dictionary)
- gui.impl.lobby.battle_matters.tooltips.battle_matters_token_tooltip_view.IBattleMattersController - **DECLARES_METHOD** -> gui.impl.lobby.battle_matters.tooltips.battle_matters_token_tooltip_view.IBattleMattersController.hasLinkedIntermediateQuest (Runtime class dictionary)
- gui.impl.lobby.battle_matters.tooltips.battle_matters_token_tooltip_view.IBattleMattersController - **DECLARES_METHOD** -> gui.impl.lobby.battle_matters.tooltips.battle_matters_token_tooltip_view.IBattleMattersController.isFinalQuest (Runtime class dictionary)
- gui.impl.lobby.battle_matters.tooltips.battle_matters_token_tooltip_view.IBattleMattersController - **DECLARES_METHOD** -> gui.impl.lobby.battle_matters.tooltips.battle_matters_token_tooltip_view.IBattleMattersController.hasDelayedRewards (Runtime class dictionary)
- gui.impl.lobby.battle_matters.tooltips.battle_matters_token_tooltip_view.IBattleMattersController - **DECLARES_METHOD** -> gui.impl.lobby.battle_matters.tooltips.battle_matters_token_tooltip_view.IBattleMattersController.getCountBattleMattersQuests (Runtime class dictionary)
- gui.impl.lobby.battle_matters.tooltips.battle_matters_token_tooltip_view.IBattleMattersController - **DECLARES_METHOD** -> gui.impl.lobby.battle_matters.tooltips.battle_matters_token_tooltip_view.IBattleMattersController.getIntermediateQuests (Runtime class dictionary)
- gui.impl.lobby.battle_matters.tooltips.battle_matters_token_tooltip_view.IBattleMattersController - **DECLARES_METHOD** -> gui.impl.lobby.battle_matters.tooltips.battle_matters_token_tooltip_view.IBattleMattersController.isEnabled (Runtime class dictionary)
- gui.impl.lobby.battle_matters.tooltips.battle_matters_token_tooltip_view.IBattleMattersController - **DECLARES_METHOD** -> gui.impl.lobby.battle_matters.tooltips.battle_matters_token_tooltip_view.IBattleMattersController.init (Runtime class dictionary)
- gui.impl.lobby.battle_matters.tooltips.battle_matters_token_tooltip_view.IBattleMattersController - **DECLARES_METHOD** -> gui.impl.lobby.battle_matters.tooltips.battle_matters_token_tooltip_view.IBattleMattersController.getRegularBattleMattersQuests (Runtime class dictionary)
- gui.impl.lobby.battle_matters.tooltips.battle_matters_token_tooltip_view.IBattleMattersController - **DECLARES_METHOD** -> gui.impl.lobby.battle_matters.tooltips.battle_matters_token_tooltip_view.IBattleMattersController.getCurrentQuest (Runtime class dictionary)
- gui.impl.lobby.battle_matters.tooltips.battle_matters_token_tooltip_view.IBattleMattersController - **DECLARES_METHOD** -> gui.impl.lobby.battle_matters.tooltips.battle_matters_token_tooltip_view.IBattleMattersController.getCompensationBattleMattersQuests (Runtime class dictionary)
- gui.impl.lobby.battle_matters.tooltips.battle_matters_token_tooltip_view.IBattleMattersController - **DECLARES_METHOD** -> gui.impl.lobby.battle_matters.tooltips.battle_matters_token_tooltip_view.IBattleMattersController.isCompensationBattleMattersQuest (Runtime class dictionary)
- gui.impl.lobby.battle_matters.tooltips.battle_matters_token_tooltip_view.IBattleMattersController - **DECLARES_METHOD** -> gui.impl.lobby.battle_matters.tooltips.battle_matters_token_tooltip_view.IBattleMattersController.getNotCompletedBattleMattersQuests (Runtime class dictionary)
- gui.impl.lobby.battle_matters.tooltips.battle_matters_token_tooltip_view.IBattleMattersController - **DECLARES_METHOD** -> gui.impl.lobby.battle_matters.tooltips.battle_matters_token_tooltip_view.IBattleMattersController.hasAccessToken (Runtime class dictionary)
- gui.impl.lobby.battle_matters.tooltips.battle_matters_token_tooltip_view.IBattleMattersController - **DECLARES_METHOD** -> gui.impl.lobby.battle_matters.tooltips.battle_matters_token_tooltip_view.IBattleMattersController.isFinished (Runtime class dictionary)
- gui.impl.lobby.battle_matters.tooltips.battle_matters_token_tooltip_view.IBattleMattersController - **DECLARES_METHOD** -> gui.impl.lobby.battle_matters.tooltips.battle_matters_token_tooltip_view.IBattleMattersController.getDelayedRewardCurrencyToken (Runtime class dictionary)
- gui.impl.lobby.battle_matters.tooltips.battle_matters_token_tooltip_view.IBattleMattersController - **DECLARES_METHOD** -> gui.impl.lobby.battle_matters.tooltips.battle_matters_token_tooltip_view.IBattleMattersController.hasDelayedRewardsInQuest (Runtime class dictionary)
- gui.impl.lobby.battle_matters.tooltips.battle_matters_token_tooltip_view.IBattleMattersController - **DECLARES_METHOD** -> gui.impl.lobby.battle_matters.tooltips.battle_matters_token_tooltip_view.IBattleMattersController.isIntermediateBattleMattersQuestID (Runtime class dictionary)
- gui.impl.lobby.battle_matters.tooltips.battle_matters_token_tooltip_view.IBattleMattersController - **DECLARES_METHOD** -> gui.impl.lobby.battle_matters.tooltips.battle_matters_token_tooltip_view.IBattleMattersController.getQuestByIdx (Runtime class dictionary)
- gui.impl.lobby.battle_matters.tooltips.battle_matters_token_tooltip_view.IBattleMattersController - **DECLARES_METHOD** -> gui.impl.lobby.battle_matters.tooltips.battle_matters_token_tooltip_view.IBattleMattersController.getDelayedRewardToken (Runtime class dictionary)
- gui.impl.lobby.battle_matters.tooltips.battle_matters_token_tooltip_view.IBattleMattersController - **DECLARES_PROPERTY** -> gui.impl.lobby.battle_matters.tooltips.battle_matters_token_tooltip_view.IBattleMattersController.progressWatcher (Runtime property descriptor)
- gui.impl.lobby.battle_matters.tooltips.battle_matters_token_tooltip_view.IBattleMattersController - **DECLARES_METHOD** -> gui.impl.lobby.battle_matters.tooltips.battle_matters_token_tooltip_view.IBattleMattersController.isBattleMattersQuest (Runtime class dictionary)
- gui.impl.lobby.battle_matters.tooltips.battle_matters_token_tooltip_view.IBattleMattersController - **DECLARES_METHOD** -> gui.impl.lobby.battle_matters.tooltips.battle_matters_token_tooltip_view.IBattleMattersController.getCompletedBattleMattersQuests (Runtime class dictionary)
- gui.impl.lobby.battle_matters.tooltips.battle_matters_token_tooltip_view.IBattleMattersController - **DECLARES_METHOD** -> gui.impl.lobby.battle_matters.tooltips.battle_matters_token_tooltip_view.IBattleMattersController.isActive (Runtime class dictionary)
- gui.impl.lobby.battle_matters.tooltips.battle_matters_token_tooltip_view.IBattleMattersController - **DECLARES_METHOD** -> gui.impl.lobby.battle_matters.tooltips.battle_matters_token_tooltip_view.IBattleMattersController.getBattleMattersQuests (Runtime class dictionary)
- gui.impl.lobby.battle_matters.tooltips.battle_matters_token_tooltip_view.IBattleMattersController - **DECLARES_METHOD** -> gui.impl.lobby.battle_matters.tooltips.battle_matters_token_tooltip_view.IBattleMattersController.showAwardView (Runtime class dictionary)
- gui.impl.lobby.battle_matters.tooltips.battle_matters_token_tooltip_view.IBattleMattersController - **DECLARES_METHOD** -> gui.impl.lobby.battle_matters.tooltips.battle_matters_token_tooltip_view.IBattleMattersController.getQuestsWithDelayedReward (Runtime class dictionary)
- gui.impl.lobby.battle_matters.tooltips.battle_matters_token_tooltip_view.IBattleMattersController - **DECLARES_METHOD** -> gui.impl.lobby.battle_matters.tooltips.battle_matters_token_tooltip_view.IBattleMattersController.getSelectedVehicle (Runtime class dictionary)
- gui.impl.lobby.battle_matters.tooltips.battle_matters_token_tooltip_view.IBattleMattersController - **DECLARES_METHOD** -> gui.impl.lobby.battle_matters.tooltips.battle_matters_token_tooltip_view.IBattleMattersController.isCompensationBattleMattersQuestID (Runtime class dictionary)
- gui.impl.lobby.battle_matters.tooltips.battle_matters_token_tooltip_view.IBattleMattersController - **DECLARES_METHOD** -> gui.impl.lobby.battle_matters.tooltips.battle_matters_token_tooltip_view.IBattleMattersController.getCompletedBattleMattersQuestsCount (Runtime class dictionary)
- gui.impl.lobby.battle_matters.tooltips.battle_matters_token_tooltip_view.IBattleMattersController - **DECLARES_METHOD** -> gui.impl.lobby.battle_matters.tooltips.battle_matters_token_tooltip_view.IBattleMattersController.isPaused (Runtime class dictionary)
- gui.impl.lobby.battle_matters.tooltips.battle_matters_token_tooltip_view.IBattleMattersController - **DECLARES_METHOD** -> gui.impl.lobby.battle_matters.tooltips.battle_matters_token_tooltip_view.IBattleMattersController.isBattleMattersQuestID (Runtime class dictionary)
- gui.impl.lobby.battle_matters.tooltips.battle_matters_token_tooltip_view.IBattleMattersController - **DECLARES_METHOD** -> gui.impl.lobby.battle_matters.tooltips.battle_matters_token_tooltip_view.IBattleMattersController.getFinalQuest (Runtime class dictionary)