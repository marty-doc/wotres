# gui.impl.lobby.battle_matters.battle_matters_entry_point_view

- **Source:** REPL
- **Source Status:** CONFIRMED
- **Topic:** User Interface
- **Identifier:** REPL://module/gui.impl.lobby.battle_matters.battle_matters_entry_point_view
- **Objects:** 147
- **Updated:** 2026-12-02 11:10:33

## Objects

### gui.impl.lobby.battle_matters.battle_matters_entry_point_view

- Type: module
- Evidence Levels: CONFIRMED

**Representation:**

scripts/client/gui/impl/lobby/battle_matters/battle_matters_entry_point_view.pyc

**Attributes and Metadata (JSON):**

{
  "attribute_count": 20, 
  "attribute_names": [
    "BattleMattersEntryPointView", 
    "BattleMattersEntryPointViewModel", 
    "BattleMattersEntryTooltipView", 
    "IBattleMattersController", 
    "IEventsCache", 
    "R", 
    "State", 
    "ViewFlags", 
    "ViewImpl", 
    "ViewSettings", 
    "absolute_import", 
    "dependency", 
    "showBattleMatters", 
    "typing"
  ]
}

**Additional Topics:** Battle Logic, Equipment and Consumables

### gui.impl.lobby.battle_matters.battle_matters_entry_point_view.BattleMattersEntryPointView

- Type: class
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "attribute_count": 17, 
  "attribute_names": [
    "_BattleMattersEntryPointView__battleMattersController", 
    "_BattleMattersEntryPointView__eventsCache", 
    "_BattleMattersEntryPointView__onClick", 
    "_BattleMattersEntryPointView__update", 
    "_abc_cache", 
    "_abc_negative_cache", 
    "_abc_negative_cache_version", 
    "_abc_registry", 
    "_getEvents", 
    "_onLoading", 
    "createToolTipContent", 
    "viewModel"
  ], 
  "bases": [
    "gui.impl.pub.view_impl.ViewImpl"
  ]
}

**Additional Topics:** Battle Logic, Equipment and Consumables

### gui.impl.lobby.battle_matters.battle_matters_entry_point_view.BattleMattersEntryPointView._BattleMattersEntryPointView__onClick

- Type: method
- Evidence Levels: CONFIRMED
- Signature: ()

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.battle_matters.battle_matters_entry_point_view.BattleMattersEntryPointView"
}

**Additional Topics:** Battle Logic, Equipment and Consumables

### gui.impl.lobby.battle_matters.battle_matters_entry_point_view.BattleMattersEntryPointView._BattleMattersEntryPointView__update

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, *_)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.battle_matters.battle_matters_entry_point_view.BattleMattersEntryPointView"
}

**Additional Topics:** Battle Logic, Equipment and Consumables

### gui.impl.lobby.battle_matters.battle_matters_entry_point_view.BattleMattersEntryPointView._getEvents

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.battle_matters.battle_matters_entry_point_view.BattleMattersEntryPointView"
}

**Additional Topics:** Battle Logic, Equipment and Consumables, Events and Handlers

### gui.impl.lobby.battle_matters.battle_matters_entry_point_view.BattleMattersEntryPointView._onLoading

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.battle_matters.battle_matters_entry_point_view.BattleMattersEntryPointView"
}

**Additional Topics:** Battle Logic, Equipment and Consumables

### gui.impl.lobby.battle_matters.battle_matters_entry_point_view.BattleMattersEntryPointView.createToolTipContent

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, event, contentID)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.battle_matters.battle_matters_entry_point_view.BattleMattersEntryPointView"
}

**Additional Topics:** Battle Logic, Equipment and Consumables

### gui.impl.lobby.battle_matters.battle_matters_entry_point_view.BattleMattersEntryPointView.viewModel

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.impl.lobby.battle_matters.battle_matters_entry_point_view.BattleMattersEntryPointView"
}

**Additional Topics:** Battle Logic, Battle Modes and Scenarios, Equipment and Consumables

### gui.impl.lobby.battle_matters.battle_matters_entry_point_view.BattleMattersEntryPointViewModel

- Type: class
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "attribute_count": 16, 
  "attribute_names": [
    "_initialize", 
    "getCurrentProgress", 
    "getIsCompleted", 
    "getMaxProgress", 
    "getQuestNumber", 
    "getState", 
    "onClick", 
    "setCurrentProgress", 
    "setIsCompleted", 
    "setMaxProgress", 
    "setQuestNumber", 
    "setState"
  ], 
  "bases": [
    "frameworks.wulf.view.view_model.ViewModel"
  ]
}

**Additional Topics:** Battle Logic, Battle Modes and Scenarios, Equipment and Consumables

### gui.impl.lobby.battle_matters.battle_matters_entry_point_view.BattleMattersEntryPointViewModel._initialize

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.battle_matters.battle_matters_entry_point_view.BattleMattersEntryPointViewModel"
}

**Additional Topics:** Battle Logic, Battle Modes and Scenarios, Equipment and Consumables

### gui.impl.lobby.battle_matters.battle_matters_entry_point_view.BattleMattersEntryPointViewModel.getCurrentProgress

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.battle_matters.battle_matters_entry_point_view.BattleMattersEntryPointViewModel"
}

**Additional Topics:** Battle Logic, Battle Modes and Scenarios, Equipment and Consumables

### gui.impl.lobby.battle_matters.battle_matters_entry_point_view.BattleMattersEntryPointViewModel.getIsCompleted

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.battle_matters.battle_matters_entry_point_view.BattleMattersEntryPointViewModel"
}

**Additional Topics:** Battle Logic, Battle Modes and Scenarios, Equipment and Consumables

### gui.impl.lobby.battle_matters.battle_matters_entry_point_view.BattleMattersEntryPointViewModel.getMaxProgress

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.battle_matters.battle_matters_entry_point_view.BattleMattersEntryPointViewModel"
}

**Additional Topics:** Battle Logic, Battle Modes and Scenarios, Equipment and Consumables

### gui.impl.lobby.battle_matters.battle_matters_entry_point_view.BattleMattersEntryPointViewModel.getQuestNumber

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.battle_matters.battle_matters_entry_point_view.BattleMattersEntryPointViewModel"
}

**Additional Topics:** Battle Logic, Battle Modes and Scenarios, Equipment and Consumables, Missions and Objectives

### gui.impl.lobby.battle_matters.battle_matters_entry_point_view.BattleMattersEntryPointViewModel.getState

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.battle_matters.battle_matters_entry_point_view.BattleMattersEntryPointViewModel"
}

**Additional Topics:** Battle Logic, Battle Modes and Scenarios, Equipment and Consumables

### gui.impl.lobby.battle_matters.battle_matters_entry_point_view.BattleMattersEntryPointViewModel.setCurrentProgress

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, value)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.battle_matters.battle_matters_entry_point_view.BattleMattersEntryPointViewModel"
}

**Additional Topics:** Battle Logic, Battle Modes and Scenarios, Equipment and Consumables

### gui.impl.lobby.battle_matters.battle_matters_entry_point_view.BattleMattersEntryPointViewModel.setIsCompleted

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, value)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.battle_matters.battle_matters_entry_point_view.BattleMattersEntryPointViewModel"
}

**Additional Topics:** Battle Logic, Battle Modes and Scenarios, Equipment and Consumables

### gui.impl.lobby.battle_matters.battle_matters_entry_point_view.BattleMattersEntryPointViewModel.setMaxProgress

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, value)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.battle_matters.battle_matters_entry_point_view.BattleMattersEntryPointViewModel"
}

**Additional Topics:** Battle Logic, Battle Modes and Scenarios, Equipment and Consumables

### gui.impl.lobby.battle_matters.battle_matters_entry_point_view.BattleMattersEntryPointViewModel.setQuestNumber

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, value)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.battle_matters.battle_matters_entry_point_view.BattleMattersEntryPointViewModel"
}

**Additional Topics:** Battle Logic, Battle Modes and Scenarios, Equipment and Consumables, Missions and Objectives

### gui.impl.lobby.battle_matters.battle_matters_entry_point_view.BattleMattersEntryPointViewModel.setState

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, value)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.battle_matters.battle_matters_entry_point_view.BattleMattersEntryPointViewModel"
}

**Additional Topics:** Battle Logic, Battle Modes and Scenarios, Equipment and Consumables

### gui.impl.lobby.battle_matters.battle_matters_entry_point_view.BattleMattersEntryTooltipView

- Type: class
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "attribute_count": 14, 
  "attribute_names": [
    "_BattleMattersEntryTooltipView__battleMattersController", 
    "_BattleMattersEntryTooltipView__getBonusBacker", 
    "_BattleMattersEntryTooltipView__itemsCache", 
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

### gui.impl.lobby.battle_matters.battle_matters_entry_point_view.BattleMattersEntryTooltipView._BattleMattersEntryTooltipView__getBonusBacker

- Type: method
- Evidence Levels: CONFIRMED
- Signature: ()

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.battle_matters.battle_matters_entry_point_view.BattleMattersEntryTooltipView"
}

**Additional Topics:** Battle Logic, Equipment and Consumables

### gui.impl.lobby.battle_matters.battle_matters_entry_point_view.BattleMattersEntryTooltipView._onLoading

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, *args, **kwargs)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.battle_matters.battle_matters_entry_point_view.BattleMattersEntryTooltipView"
}

**Additional Topics:** Battle Logic, Equipment and Consumables

### gui.impl.lobby.battle_matters.battle_matters_entry_point_view.BattleMattersEntryTooltipView.viewModel

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.impl.lobby.battle_matters.battle_matters_entry_point_view.BattleMattersEntryTooltipView"
}

**Additional Topics:** Battle Logic, Battle Modes and Scenarios, Equipment and Consumables

### gui.impl.lobby.battle_matters.battle_matters_entry_point_view.IBattleMattersController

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

### gui.impl.lobby.battle_matters.battle_matters_entry_point_view.IBattleMattersController.fini

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.battle_matters.battle_matters_entry_point_view.IBattleMattersController"
}

**Additional Topics:** Battle Logic, Entities and Components, Equipment and Consumables

### gui.impl.lobby.battle_matters.battle_matters_entry_point_view.IBattleMattersController.getBattleMattersQuests

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.battle_matters.battle_matters_entry_point_view.IBattleMattersController"
}

**Additional Topics:** Battle Logic, Entities and Components, Equipment and Consumables, Missions and Objectives

### gui.impl.lobby.battle_matters.battle_matters_entry_point_view.IBattleMattersController.getCompensationBattleMattersQuests

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.battle_matters.battle_matters_entry_point_view.IBattleMattersController"
}

**Additional Topics:** Battle Logic, Entities and Components, Equipment and Consumables, Missions and Objectives

### gui.impl.lobby.battle_matters.battle_matters_entry_point_view.IBattleMattersController.getCompletedBattleMattersQuests

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.battle_matters.battle_matters_entry_point_view.IBattleMattersController"
}

**Additional Topics:** Battle Logic, Entities and Components, Equipment and Consumables, Missions and Objectives

### gui.impl.lobby.battle_matters.battle_matters_entry_point_view.IBattleMattersController.getCompletedBattleMattersQuestsCount

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.battle_matters.battle_matters_entry_point_view.IBattleMattersController"
}

**Additional Topics:** Battle Logic, Entities and Components, Equipment and Consumables, Missions and Objectives

### gui.impl.lobby.battle_matters.battle_matters_entry_point_view.IBattleMattersController.getCountBattleMattersQuests

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.battle_matters.battle_matters_entry_point_view.IBattleMattersController"
}

**Additional Topics:** Battle Logic, Entities and Components, Equipment and Consumables, Missions and Objectives

### gui.impl.lobby.battle_matters.battle_matters_entry_point_view.IBattleMattersController.getCurrentQuest

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.battle_matters.battle_matters_entry_point_view.IBattleMattersController"
}

**Additional Topics:** Battle Logic, Entities and Components, Equipment and Consumables, Missions and Objectives

### gui.impl.lobby.battle_matters.battle_matters_entry_point_view.IBattleMattersController.getDelayedRewardCurrencyToken

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.battle_matters.battle_matters_entry_point_view.IBattleMattersController"
}

**Additional Topics:** Progression and Economy, Battle Logic, Entities and Components, Equipment and Consumables

### gui.impl.lobby.battle_matters.battle_matters_entry_point_view.IBattleMattersController.getDelayedRewardToken

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.battle_matters.battle_matters_entry_point_view.IBattleMattersController"
}

**Additional Topics:** Battle Logic, Entities and Components, Equipment and Consumables, Progression and Economy

### gui.impl.lobby.battle_matters.battle_matters_entry_point_view.IBattleMattersController.getFinalQuest

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.battle_matters.battle_matters_entry_point_view.IBattleMattersController"
}

**Additional Topics:** Battle Logic, Entities and Components, Equipment and Consumables, Missions and Objectives

### gui.impl.lobby.battle_matters.battle_matters_entry_point_view.IBattleMattersController.getIntermediateQuests

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.battle_matters.battle_matters_entry_point_view.IBattleMattersController"
}

**Additional Topics:** Battle Logic, Entities and Components, Equipment and Consumables, Missions and Objectives

### gui.impl.lobby.battle_matters.battle_matters_entry_point_view.IBattleMattersController.getNotCompletedBattleMattersQuests

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.battle_matters.battle_matters_entry_point_view.IBattleMattersController"
}

**Additional Topics:** Battle Logic, Entities and Components, Equipment and Consumables, Missions and Objectives

### gui.impl.lobby.battle_matters.battle_matters_entry_point_view.IBattleMattersController.getQuestByIdx

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, questIdx)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.battle_matters.battle_matters_entry_point_view.IBattleMattersController"
}

**Additional Topics:** Battle Logic, Entities and Components, Equipment and Consumables, Missions and Objectives

### gui.impl.lobby.battle_matters.battle_matters_entry_point_view.IBattleMattersController.getQuestProgress

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, quest)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.battle_matters.battle_matters_entry_point_view.IBattleMattersController"
}

**Additional Topics:** Battle Logic, Entities and Components, Equipment and Consumables, Missions and Objectives

### gui.impl.lobby.battle_matters.battle_matters_entry_point_view.IBattleMattersController.getQuestsWithDelayedReward

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.battle_matters.battle_matters_entry_point_view.IBattleMattersController"
}

**Additional Topics:** Battle Logic, Entities and Components, Equipment and Consumables, Missions and Objectives

### gui.impl.lobby.battle_matters.battle_matters_entry_point_view.IBattleMattersController.getRegularBattleMattersQuests

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.battle_matters.battle_matters_entry_point_view.IBattleMattersController"
}

**Additional Topics:** Battle Logic, Entities and Components, Equipment and Consumables, Missions and Objectives

### gui.impl.lobby.battle_matters.battle_matters_entry_point_view.IBattleMattersController.getSelectedVehicle

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.battle_matters.battle_matters_entry_point_view.IBattleMattersController"
}

**Additional Topics:** Battle Logic, Entities and Components, Equipment and Consumables, Vehicles

### gui.impl.lobby.battle_matters.battle_matters_entry_point_view.IBattleMattersController.hasAccessToken

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.battle_matters.battle_matters_entry_point_view.IBattleMattersController"
}

**Additional Topics:** Battle Logic, Entities and Components, Equipment and Consumables

### gui.impl.lobby.battle_matters.battle_matters_entry_point_view.IBattleMattersController.hasDelayedRewards

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.battle_matters.battle_matters_entry_point_view.IBattleMattersController"
}

**Additional Topics:** Battle Logic, Entities and Components, Equipment and Consumables, Progression and Economy

### gui.impl.lobby.battle_matters.battle_matters_entry_point_view.IBattleMattersController.hasDelayedRewardsInQuest

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, quest)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.battle_matters.battle_matters_entry_point_view.IBattleMattersController"
}

**Additional Topics:** Battle Logic, Entities and Components, Equipment and Consumables, Missions and Objectives

### gui.impl.lobby.battle_matters.battle_matters_entry_point_view.IBattleMattersController.hasLinkedIntermediateQuest

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, quest)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.battle_matters.battle_matters_entry_point_view.IBattleMattersController"
}

**Additional Topics:** Battle Logic, Entities and Components, Equipment and Consumables, Missions and Objectives

### gui.impl.lobby.battle_matters.battle_matters_entry_point_view.IBattleMattersController.init

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.battle_matters.battle_matters_entry_point_view.IBattleMattersController"
}

**Additional Topics:** Battle Logic, Entities and Components, Equipment and Consumables

### gui.impl.lobby.battle_matters.battle_matters_entry_point_view.IBattleMattersController.isActive

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.battle_matters.battle_matters_entry_point_view.IBattleMattersController"
}

**Additional Topics:** Battle Logic, Entities and Components, Equipment and Consumables

### gui.impl.lobby.battle_matters.battle_matters_entry_point_view.IBattleMattersController.isBattleMattersQuest

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (quest)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.battle_matters.battle_matters_entry_point_view.IBattleMattersController"
}

**Additional Topics:** Battle Logic, Entities and Components, Equipment and Consumables, Missions and Objectives

### gui.impl.lobby.battle_matters.battle_matters_entry_point_view.IBattleMattersController.isBattleMattersQuestID

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (questID)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.battle_matters.battle_matters_entry_point_view.IBattleMattersController"
}

**Additional Topics:** Battle Logic, Entities and Components, Equipment and Consumables, Missions and Objectives

### gui.impl.lobby.battle_matters.battle_matters_entry_point_view.IBattleMattersController.isCompensationBattleMattersQuest

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (quest)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.battle_matters.battle_matters_entry_point_view.IBattleMattersController"
}

**Additional Topics:** Battle Logic, Entities and Components, Equipment and Consumables, Missions and Objectives

### gui.impl.lobby.battle_matters.battle_matters_entry_point_view.IBattleMattersController.isCompensationBattleMattersQuestID

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (questID)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.battle_matters.battle_matters_entry_point_view.IBattleMattersController"
}

**Additional Topics:** Battle Logic, Entities and Components, Equipment and Consumables, Missions and Objectives

### gui.impl.lobby.battle_matters.battle_matters_entry_point_view.IBattleMattersController.isEnabled

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.battle_matters.battle_matters_entry_point_view.IBattleMattersController"
}

**Additional Topics:** Battle Logic, Entities and Components, Equipment and Consumables

### gui.impl.lobby.battle_matters.battle_matters_entry_point_view.IBattleMattersController.isFinalQuest

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, quest)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.battle_matters.battle_matters_entry_point_view.IBattleMattersController"
}

**Additional Topics:** Battle Logic, Entities and Components, Equipment and Consumables, Missions and Objectives

### gui.impl.lobby.battle_matters.battle_matters_entry_point_view.IBattleMattersController.isFinished

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.battle_matters.battle_matters_entry_point_view.IBattleMattersController"
}

**Additional Topics:** Battle Logic, Entities and Components, Equipment and Consumables

### gui.impl.lobby.battle_matters.battle_matters_entry_point_view.IBattleMattersController.isIntermediateBattleMattersQuest

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (quest)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.battle_matters.battle_matters_entry_point_view.IBattleMattersController"
}

**Additional Topics:** Battle Logic, Entities and Components, Equipment and Consumables, Missions and Objectives

### gui.impl.lobby.battle_matters.battle_matters_entry_point_view.IBattleMattersController.isIntermediateBattleMattersQuestID

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (questID)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.battle_matters.battle_matters_entry_point_view.IBattleMattersController"
}

**Additional Topics:** Battle Logic, Entities and Components, Equipment and Consumables, Missions and Objectives

### gui.impl.lobby.battle_matters.battle_matters_entry_point_view.IBattleMattersController.isPaused

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.battle_matters.battle_matters_entry_point_view.IBattleMattersController"
}

**Additional Topics:** Battle Logic, Entities and Components, Equipment and Consumables

### gui.impl.lobby.battle_matters.battle_matters_entry_point_view.IBattleMattersController.isRegularBattleMattersQuest

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (quest)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.battle_matters.battle_matters_entry_point_view.IBattleMattersController"
}

**Additional Topics:** Battle Logic, Entities and Components, Equipment and Consumables, Missions and Objectives

### gui.impl.lobby.battle_matters.battle_matters_entry_point_view.IBattleMattersController.isRegularBattleMattersQuestID

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (questID)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.battle_matters.battle_matters_entry_point_view.IBattleMattersController"
}

**Additional Topics:** Battle Logic, Entities and Components, Equipment and Consumables, Missions and Objectives

### gui.impl.lobby.battle_matters.battle_matters_entry_point_view.IBattleMattersController.progressWatcher

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.impl.lobby.battle_matters.battle_matters_entry_point_view.IBattleMattersController"
}

**Additional Topics:** Battle Logic, Entities and Components, Equipment and Consumables

### gui.impl.lobby.battle_matters.battle_matters_entry_point_view.IBattleMattersController.showAwardView

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.battle_matters.battle_matters_entry_point_view.IBattleMattersController"
}

**Additional Topics:** Battle Logic, Entities and Components, Equipment and Consumables

### gui.impl.lobby.battle_matters.battle_matters_entry_point_view.IEventsCache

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

**Additional Topics:** Battle Logic, Equipment and Consumables, Events and Handlers

### gui.impl.lobby.battle_matters.battle_matters_entry_point_view.IEventsCache.clear

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.battle_matters.battle_matters_entry_point_view.IEventsCache"
}

**Additional Topics:** Battle Logic, Equipment and Consumables, Events and Handlers

### gui.impl.lobby.battle_matters.battle_matters_entry_point_view.IEventsCache.dailyQuests

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.impl.lobby.battle_matters.battle_matters_entry_point_view.IEventsCache"
}

**Additional Topics:** Battle Logic, Equipment and Consumables, Events and Handlers, Missions and Objectives

### gui.impl.lobby.battle_matters.battle_matters_entry_point_view.IEventsCache.fini

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.battle_matters.battle_matters_entry_point_view.IEventsCache"
}

**Additional Topics:** Battle Logic, Equipment and Consumables, Events and Handlers

### gui.impl.lobby.battle_matters.battle_matters_entry_point_view.IEventsCache.getActionEntities

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.battle_matters.battle_matters_entry_point_view.IEventsCache"
}

**Additional Topics:** Battle Logic, Equipment and Consumables, Events and Handlers

### gui.impl.lobby.battle_matters.battle_matters_entry_point_view.IEventsCache.getActions

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.battle_matters.battle_matters_entry_point_view.IEventsCache"
}

**Additional Topics:** Battle Logic, Equipment and Consumables, Events and Handlers

### gui.impl.lobby.battle_matters.battle_matters_entry_point_view.IEventsCache.getActiveQuests

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.battle_matters.battle_matters_entry_point_view.IEventsCache"
}

**Additional Topics:** Battle Logic, Equipment and Consumables, Events and Handlers, Missions and Objectives

### gui.impl.lobby.battle_matters.battle_matters_entry_point_view.IEventsCache.getAdvisableQuests

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.battle_matters.battle_matters_entry_point_view.IEventsCache"
}

**Additional Topics:** Battle Logic, Equipment and Consumables, Events and Handlers, Missions and Objectives

### gui.impl.lobby.battle_matters.battle_matters_entry_point_view.IEventsCache.getAffectedAction

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, item)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.battle_matters.battle_matters_entry_point_view.IEventsCache"
}

**Additional Topics:** Battle Logic, Equipment and Consumables, Events and Handlers

### gui.impl.lobby.battle_matters.battle_matters_entry_point_view.IEventsCache.getAllEvents

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.battle_matters.battle_matters_entry_point_view.IEventsCache"
}

**Additional Topics:** Battle Logic, Equipment and Consumables, Events and Handlers

### gui.impl.lobby.battle_matters.battle_matters_entry_point_view.IEventsCache.getAllQuests

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.battle_matters.battle_matters_entry_point_view.IEventsCache"
}

**Additional Topics:** Battle Logic, Equipment and Consumables, Events and Handlers, Missions and Objectives

### gui.impl.lobby.battle_matters.battle_matters_entry_point_view.IEventsCache.getAnnouncedActions

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.battle_matters.battle_matters_entry_point_view.IEventsCache"
}

**Additional Topics:** Battle Logic, Equipment and Consumables, Events and Handlers

### gui.impl.lobby.battle_matters.battle_matters_entry_point_view.IEventsCache.getBalancedSquadBounds

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.battle_matters.battle_matters_entry_point_view.IEventsCache"
}

**Additional Topics:** Battle Logic, Equipment and Consumables, Events and Handlers

### gui.impl.lobby.battle_matters.battle_matters_entry_point_view.IEventsCache.getBattleQuests

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.battle_matters.battle_matters_entry_point_view.IEventsCache"
}

**Additional Topics:** Battle Logic, Equipment and Consumables, Events and Handlers, Missions and Objectives

### gui.impl.lobby.battle_matters.battle_matters_entry_point_view.IEventsCache.getBoosterAction

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.battle_matters.battle_matters_entry_point_view.IEventsCache"
}

**Additional Topics:** Equipment and Consumables, Battle Logic, Events and Handlers

### gui.impl.lobby.battle_matters.battle_matters_entry_point_view.IEventsCache.getCompensation

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, tokenID)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.battle_matters.battle_matters_entry_point_view.IEventsCache"
}

**Additional Topics:** Battle Logic, Equipment and Consumables, Events and Handlers

### gui.impl.lobby.battle_matters.battle_matters_entry_point_view.IEventsCache.getCurrentEvents

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.battle_matters.battle_matters_entry_point_view.IEventsCache"
}

**Additional Topics:** Battle Logic, Equipment and Consumables, Events and Handlers

### gui.impl.lobby.battle_matters.battle_matters_entry_point_view.IEventsCache.getDailyEpicQuest

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.battle_matters.battle_matters_entry_point_view.IEventsCache"
}

**Additional Topics:** Battle Logic, Equipment and Consumables, Events and Handlers, Missions and Objectives

### gui.impl.lobby.battle_matters.battle_matters_entry_point_view.IEventsCache.getDailyQuests

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.battle_matters.battle_matters_entry_point_view.IEventsCache"
}

**Additional Topics:** Battle Logic, Equipment and Consumables, Events and Handlers, Missions and Objectives

### gui.impl.lobby.battle_matters.battle_matters_entry_point_view.IEventsCache.getEconomicsAction

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, name)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.battle_matters.battle_matters_entry_point_view.IEventsCache"
}

**Additional Topics:** Battle Logic, Equipment and Consumables, Events and Handlers

### gui.impl.lobby.battle_matters.battle_matters_entry_point_view.IEventsCache.getEvents

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.battle_matters.battle_matters_entry_point_view.IEventsCache"
}

**Additional Topics:** Battle Logic, Equipment and Consumables, Events and Handlers

### gui.impl.lobby.battle_matters.battle_matters_entry_point_view.IEventsCache.getFutureEvents

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.battle_matters.battle_matters_entry_point_view.IEventsCache"
}

**Additional Topics:** Battle Logic, Equipment and Consumables, Events and Handlers

### gui.impl.lobby.battle_matters.battle_matters_entry_point_view.IEventsCache.getGroups

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.battle_matters.battle_matters_entry_point_view.IEventsCache"
}

**Additional Topics:** Battle Logic, Equipment and Consumables, Events and Handlers

### gui.impl.lobby.battle_matters.battle_matters_entry_point_view.IEventsCache.getHiddenQuests

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.battle_matters.battle_matters_entry_point_view.IEventsCache"
}

**Additional Topics:** Battle Logic, Equipment and Consumables, Events and Handlers, Missions and Objectives

### gui.impl.lobby.battle_matters.battle_matters_entry_point_view.IEventsCache.getItemAction

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.battle_matters.battle_matters_entry_point_view.IEventsCache"
}

**Additional Topics:** Battle Logic, Equipment and Consumables, Events and Handlers

### gui.impl.lobby.battle_matters.battle_matters_entry_point_view.IEventsCache.getLobbyHeaderTabCounter

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.battle_matters.battle_matters_entry_point_view.IEventsCache"
}

**Additional Topics:** Statistics and Analytics, Battle Logic, Equipment and Consumables, Events and Handlers

### gui.impl.lobby.battle_matters.battle_matters_entry_point_view.IEventsCache.getLockedPersonalMissions

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.battle_matters.battle_matters_entry_point_view.IEventsCache"
}

**Additional Topics:** Missions and Objectives, Battle Logic, Equipment and Consumables, Events and Handlers

### gui.impl.lobby.battle_matters.battle_matters_entry_point_view.IEventsCache.getLockedQuestTypes

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, branch)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.battle_matters.battle_matters_entry_point_view.IEventsCache"
}

**Additional Topics:** Battle Logic, Equipment and Consumables, Events and Handlers, Missions and Objectives

### gui.impl.lobby.battle_matters.battle_matters_entry_point_view.IEventsCache.getMotiveQuests

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.battle_matters.battle_matters_entry_point_view.IEventsCache"
}

**Additional Topics:** Battle Logic, Equipment and Consumables, Events and Handlers, Missions and Objectives

### gui.impl.lobby.battle_matters.battle_matters_entry_point_view.IEventsCache.getPersonalMissions

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.battle_matters.battle_matters_entry_point_view.IEventsCache"
}

**Additional Topics:** Missions and Objectives, Battle Logic, Equipment and Consumables, Events and Handlers

### gui.impl.lobby.battle_matters.battle_matters_entry_point_view.IEventsCache.getPremiumQuests

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.battle_matters.battle_matters_entry_point_view.IEventsCache"
}

**Additional Topics:** Battle Logic, Equipment and Consumables, Events and Handlers, Missions and Objectives

### gui.impl.lobby.battle_matters.battle_matters_entry_point_view.IEventsCache.getProgressiveReward

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.battle_matters.battle_matters_entry_point_view.IEventsCache"
}

**Additional Topics:** Battle Logic, Equipment and Consumables, Events and Handlers, Progression and Economy

### gui.impl.lobby.battle_matters.battle_matters_entry_point_view.IEventsCache.getQuestByID

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, qID)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.battle_matters.battle_matters_entry_point_view.IEventsCache"
}

**Additional Topics:** Battle Logic, Equipment and Consumables, Events and Handlers, Missions and Objectives

### gui.impl.lobby.battle_matters.battle_matters_entry_point_view.IEventsCache.getQuests

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.battle_matters.battle_matters_entry_point_view.IEventsCache"
}

**Additional Topics:** Battle Logic, Equipment and Consumables, Events and Handlers, Missions and Objectives

### gui.impl.lobby.battle_matters.battle_matters_entry_point_view.IEventsCache.getQuestsByIDs

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, qIDs)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.battle_matters.battle_matters_entry_point_view.IEventsCache"
}

**Additional Topics:** Battle Logic, Equipment and Consumables, Events and Handlers, Missions and Objectives

### gui.impl.lobby.battle_matters.battle_matters_entry_point_view.IEventsCache.getQuestsByTokenBonus

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, token)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.battle_matters.battle_matters_entry_point_view.IEventsCache"
}

**Additional Topics:** Battle Logic, Equipment and Consumables, Events and Handlers, Missions and Objectives

### gui.impl.lobby.battle_matters.battle_matters_entry_point_view.IEventsCache.getQuestsByTokenRequirement

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, token)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.battle_matters.battle_matters_entry_point_view.IEventsCache"
}

**Additional Topics:** Battle Logic, Equipment and Consumables, Events and Handlers, Missions and Objectives

### gui.impl.lobby.battle_matters.battle_matters_entry_point_view.IEventsCache.getQuestsDossierBonuses

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.battle_matters.battle_matters_entry_point_view.IEventsCache"
}

**Additional Topics:** Battle Logic, Equipment and Consumables, Events and Handlers, Missions and Objectives

### gui.impl.lobby.battle_matters.battle_matters_entry_point_view.IEventsCache.getRankedQuests

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.battle_matters.battle_matters_entry_point_view.IEventsCache"
}

**Additional Topics:** Battle Logic, Battle Modes and Scenarios, Equipment and Consumables, Events and Handlers

### gui.impl.lobby.battle_matters.battle_matters_entry_point_view.IEventsCache.getRentAction

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, item, rentPackage)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.battle_matters.battle_matters_entry_point_view.IEventsCache"
}

**Additional Topics:** Battle Logic, Equipment and Consumables, Events and Handlers

### gui.impl.lobby.battle_matters.battle_matters_entry_point_view.IEventsCache.getSquadBonusLevelDistance

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.battle_matters.battle_matters_entry_point_view.IEventsCache"
}

**Additional Topics:** Battle Logic, Equipment and Consumables, Events and Handlers

### gui.impl.lobby.battle_matters.battle_matters_entry_point_view.IEventsCache.getSquadPenaltyLevelDistance

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.battle_matters.battle_matters_entry_point_view.IEventsCache"
}

**Additional Topics:** Battle Logic, Equipment and Consumables, Events and Handlers

### gui.impl.lobby.battle_matters.battle_matters_entry_point_view.IEventsCache.getSquadXPFactor

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.battle_matters.battle_matters_entry_point_view.IEventsCache"
}

**Additional Topics:** Battle Logic, Equipment and Consumables, Events and Handlers

### gui.impl.lobby.battle_matters.battle_matters_entry_point_view.IEventsCache.getSquadZeroBonuses

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.battle_matters.battle_matters_entry_point_view.IEventsCache"
}

**Additional Topics:** Battle Logic, Equipment and Consumables, Events and Handlers

### gui.impl.lobby.battle_matters.battle_matters_entry_point_view.IEventsCache.getUngroupedBasicQuestByID

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, qID)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.battle_matters.battle_matters_entry_point_view.IEventsCache"
}

**Additional Topics:** Battle Logic, Equipment and Consumables, Events and Handlers, Missions and Objectives

### gui.impl.lobby.battle_matters.battle_matters_entry_point_view.IEventsCache.getWeeklyQuests

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.battle_matters.battle_matters_entry_point_view.IEventsCache"
}

**Additional Topics:** Battle Logic, Equipment and Consumables, Events and Handlers, Missions and Objectives

### gui.impl.lobby.battle_matters.battle_matters_entry_point_view.IEventsCache.hasQuestDelayedRewards

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, questID)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.battle_matters.battle_matters_entry_point_view.IEventsCache"
}

**Additional Topics:** Battle Logic, Equipment and Consumables, Events and Handlers, Missions and Objectives

### gui.impl.lobby.battle_matters.battle_matters_entry_point_view.IEventsCache.init

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.battle_matters.battle_matters_entry_point_view.IEventsCache"
}

**Additional Topics:** Battle Logic, Equipment and Consumables, Events and Handlers

### gui.impl.lobby.battle_matters.battle_matters_entry_point_view.IEventsCache.isBalancedSquadEnabled

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.battle_matters.battle_matters_entry_point_view.IEventsCache"
}

**Additional Topics:** Battle Logic, Equipment and Consumables, Events and Handlers

### gui.impl.lobby.battle_matters.battle_matters_entry_point_view.IEventsCache.isSquadXpFactorsEnabled

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.battle_matters.battle_matters_entry_point_view.IEventsCache"
}

**Additional Topics:** Battle Logic, Equipment and Consumables, Events and Handlers

### gui.impl.lobby.battle_matters.battle_matters_entry_point_view.IEventsCache.isStarted

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.impl.lobby.battle_matters.battle_matters_entry_point_view.IEventsCache"
}

**Additional Topics:** Battle Logic, Equipment and Consumables, Events and Handlers

### gui.impl.lobby.battle_matters.battle_matters_entry_point_view.IEventsCache.prefetcher

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.impl.lobby.battle_matters.battle_matters_entry_point_view.IEventsCache"
}

**Additional Topics:** Battle Logic, Equipment and Consumables, Events and Handlers

### gui.impl.lobby.battle_matters.battle_matters_entry_point_view.IEventsCache.questsProgress

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.impl.lobby.battle_matters.battle_matters_entry_point_view.IEventsCache"
}

**Additional Topics:** Battle Logic, Equipment and Consumables, Events and Handlers, Missions and Objectives

### gui.impl.lobby.battle_matters.battle_matters_entry_point_view.IEventsCache.start

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.battle_matters.battle_matters_entry_point_view.IEventsCache"
}

**Additional Topics:** Battle Logic, Equipment and Consumables, Events and Handlers

### gui.impl.lobby.battle_matters.battle_matters_entry_point_view.IEventsCache.stop

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.battle_matters.battle_matters_entry_point_view.IEventsCache"
}

**Additional Topics:** Battle Logic, Equipment and Consumables, Events and Handlers

### gui.impl.lobby.battle_matters.battle_matters_entry_point_view.IEventsCache.update

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.battle_matters.battle_matters_entry_point_view.IEventsCache"
}

**Additional Topics:** Battle Logic, Equipment and Consumables, Events and Handlers

### gui.impl.lobby.battle_matters.battle_matters_entry_point_view.IEventsCache.waitForSync

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.impl.lobby.battle_matters.battle_matters_entry_point_view.IEventsCache"
}

**Additional Topics:** Battle Logic, Client-Server Communication, Equipment and Consumables, Events and Handlers

### gui.impl.lobby.battle_matters.battle_matters_entry_point_view.R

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

### gui.impl.lobby.battle_matters.battle_matters_entry_point_view.State

- Type: class
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "attribute_count": 21, 
  "attribute_names": [
    "ERROR", 
    "HASTOKEN", 
    "NORMAL", 
    "_member_map_", 
    "_member_names_", 
    "_member_type_", 
    "_value2member_map_"
  ], 
  "bases": [
    "enum.IntEnum"
  ]
}

**Additional Topics:** Battle Logic, Equipment and Consumables

### gui.impl.lobby.battle_matters.battle_matters_entry_point_view.State._member_type_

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
  "owner_class": "gui.impl.lobby.battle_matters.battle_matters_entry_point_view.State"
}

**Additional Topics:** Battle Logic, Equipment and Consumables, Localization and Text

### gui.impl.lobby.battle_matters.battle_matters_entry_point_view.ViewFlags

- Type: class
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "attribute_count": 11, 
  "attribute_names": [
    "LOBBY_SUB_VIEW", 
    "LOBBY_TOP_SUB_VIEW", 
    "MAIN_VIEW", 
    "OLD_STYLE_VIEW", 
    "POP_OVER_DECORATOR", 
    "VIEW", 
    "VIEW_TYPE_MASK", 
    "WINDOW_DECORATOR", 
    "getViewType"
  ], 
  "bases": [
    "shared_utils.CONST_CONTAINER"
  ]
}

**Additional Topics:** Battle Logic, Equipment and Consumables

### gui.impl.lobby.battle_matters.battle_matters_entry_point_view.ViewFlags.getViewType

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (cls, flags)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.battle_matters.battle_matters_entry_point_view.ViewFlags"
}

**Additional Topics:** Battle Logic, Equipment and Consumables

### gui.impl.lobby.battle_matters.battle_matters_entry_point_view.ViewImpl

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

### gui.impl.lobby.battle_matters.battle_matters_entry_point_view.ViewImpl._ViewImpl__createAdvancedTooltipContentWindow

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, event, parentWindow)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.battle_matters.battle_matters_entry_point_view.ViewImpl"
}

### gui.impl.lobby.battle_matters.battle_matters_entry_point_view.ViewImpl._ViewImpl__createBackportPopOverContent

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, event)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.battle_matters.battle_matters_entry_point_view.ViewImpl"
}

**Additional Topics:** Battle Logic, Equipment and Consumables

### gui.impl.lobby.battle_matters.battle_matters_entry_point_view.ViewImpl._ViewImpl__createSpecialTooltipContentWindow

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, event, parentWindow)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.battle_matters.battle_matters_entry_point_view.ViewImpl"
}

### gui.impl.lobby.battle_matters.battle_matters_entry_point_view.ViewImpl._finalize

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.battle_matters.battle_matters_entry_point_view.ViewImpl"
}

**Additional Topics:** Battle Logic, Equipment and Consumables

### gui.impl.lobby.battle_matters.battle_matters_entry_point_view.ViewImpl._getPopOverLayer

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.battle_matters.battle_matters_entry_point_view.ViewImpl"
}

**Additional Topics:** Battle Logic, Equipment and Consumables

### gui.impl.lobby.battle_matters.battle_matters_entry_point_view.ViewImpl._onLoading

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, *args, **kwargs)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.battle_matters.battle_matters_entry_point_view.ViewImpl"
}

**Additional Topics:** Battle Logic, Equipment and Consumables

### gui.impl.lobby.battle_matters.battle_matters_entry_point_view.ViewImpl.createContextMenu

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, event)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.battle_matters.battle_matters_entry_point_view.ViewImpl"
}

**Additional Topics:** Battle Logic, Equipment and Consumables, Localization and Text

### gui.impl.lobby.battle_matters.battle_matters_entry_point_view.ViewImpl.createContextMenuContent

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, event)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.battle_matters.battle_matters_entry_point_view.ViewImpl"
}

**Additional Topics:** Battle Logic, Equipment and Consumables, Localization and Text

### gui.impl.lobby.battle_matters.battle_matters_entry_point_view.ViewImpl.createPopOver

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, event)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.battle_matters.battle_matters_entry_point_view.ViewImpl"
}

**Additional Topics:** Battle Logic, Equipment and Consumables

### gui.impl.lobby.battle_matters.battle_matters_entry_point_view.ViewImpl.createPopOverContent

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, event)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.battle_matters.battle_matters_entry_point_view.ViewImpl"
}

**Additional Topics:** Battle Logic, Equipment and Consumables

### gui.impl.lobby.battle_matters.battle_matters_entry_point_view.ViewImpl.createToolTip

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, event)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.battle_matters.battle_matters_entry_point_view.ViewImpl"
}

**Additional Topics:** Battle Logic, Equipment and Consumables

### gui.impl.lobby.battle_matters.battle_matters_entry_point_view.ViewImpl.createToolTipContent

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, event, contentID)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.battle_matters.battle_matters_entry_point_view.ViewImpl"
}

**Additional Topics:** Battle Logic, Equipment and Consumables

### gui.impl.lobby.battle_matters.battle_matters_entry_point_view.ViewImpl.prepareBackportPopOverArgs

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, args)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.battle_matters.battle_matters_entry_point_view.ViewImpl"
}

**Additional Topics:** Battle Logic, Equipment and Consumables

### gui.impl.lobby.battle_matters.battle_matters_entry_point_view.ViewImpl.prepareBackportTooltipArgs

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, args)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.battle_matters.battle_matters_entry_point_view.ViewImpl"
}

**Additional Topics:** Battle Logic, Equipment and Consumables

### gui.impl.lobby.battle_matters.battle_matters_entry_point_view.ViewSettings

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

### gui.impl.lobby.battle_matters.battle_matters_entry_point_view.ViewSettings.clear

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.battle_matters.battle_matters_entry_point_view.ViewSettings"
}

**Additional Topics:** Battle Logic, Equipment and Consumables, Resources and Configuration, XML and Game Configuration

### gui.impl.lobby.battle_matters.battle_matters_entry_point_view.ViewSettings.flags

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": true, 
  "owner_class": "gui.impl.lobby.battle_matters.battle_matters_entry_point_view.ViewSettings"
}

**Additional Topics:** Battle Logic, Equipment and Consumables, Resources and Configuration, XML and Game Configuration

### gui.impl.lobby.battle_matters.battle_matters_entry_point_view.ViewSettings.layoutID

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": true, 
  "owner_class": "gui.impl.lobby.battle_matters.battle_matters_entry_point_view.ViewSettings"
}

**Additional Topics:** Battle Logic, Equipment and Consumables, Resources and Configuration, XML and Game Configuration

### gui.impl.lobby.battle_matters.battle_matters_entry_point_view.ViewSettings.model

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": true, 
  "owner_class": "gui.impl.lobby.battle_matters.battle_matters_entry_point_view.ViewSettings"
}

**Additional Topics:** Battle Logic, Battle Modes and Scenarios, Equipment and Consumables, Resources and Configuration

### gui.impl.lobby.battle_matters.battle_matters_entry_point_view.ViewSettings.proxy

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.impl.lobby.battle_matters.battle_matters_entry_point_view.ViewSettings"
}

**Additional Topics:** Battle Logic, Equipment and Consumables, Resources and Configuration, XML and Game Configuration

### gui.impl.lobby.battle_matters.battle_matters_entry_point_view.ViewSettings.sharedLayoutID

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": true, 
  "owner_class": "gui.impl.lobby.battle_matters.battle_matters_entry_point_view.ViewSettings"
}

**Additional Topics:** Battle Logic, Equipment and Consumables, Resources and Configuration, XML and Game Configuration

### gui.impl.lobby.battle_matters.battle_matters_entry_point_view.showBattleMatters

- Type: function
- Evidence Levels: CONFIRMED
- Signature: ()

**Attributes and Metadata (JSON):**

{
  "callable": true
}

**Additional Topics:** Battle Logic, Equipment and Consumables

## Relationships

- gui.impl.lobby.battle_matters.battle_matters_entry_point_view.BattleMattersEntryPointViewModel - **INHERITS** -> frameworks.wulf.view.view_model.ViewModel (Runtime class __bases__)
- gui.impl.lobby.battle_matters.battle_matters_entry_point_view.BattleMattersEntryPointViewModel - **DECLARES_METHOD** -> gui.impl.lobby.battle_matters.battle_matters_entry_point_view.BattleMattersEntryPointViewModel.setCurrentProgress (Runtime class dictionary)
- gui.impl.lobby.battle_matters.battle_matters_entry_point_view.BattleMattersEntryPointViewModel - **DECLARES_METHOD** -> gui.impl.lobby.battle_matters.battle_matters_entry_point_view.BattleMattersEntryPointViewModel.getIsCompleted (Runtime class dictionary)
- gui.impl.lobby.battle_matters.battle_matters_entry_point_view.BattleMattersEntryPointViewModel - **DECLARES_METHOD** -> gui.impl.lobby.battle_matters.battle_matters_entry_point_view.BattleMattersEntryPointViewModel.getState (Runtime class dictionary)
- gui.impl.lobby.battle_matters.battle_matters_entry_point_view.BattleMattersEntryPointViewModel - **DECLARES_METHOD** -> gui.impl.lobby.battle_matters.battle_matters_entry_point_view.BattleMattersEntryPointViewModel.setMaxProgress (Runtime class dictionary)
- gui.impl.lobby.battle_matters.battle_matters_entry_point_view.BattleMattersEntryPointViewModel - **DECLARES_METHOD** -> gui.impl.lobby.battle_matters.battle_matters_entry_point_view.BattleMattersEntryPointViewModel.getMaxProgress (Runtime class dictionary)
- gui.impl.lobby.battle_matters.battle_matters_entry_point_view.BattleMattersEntryPointViewModel - **DECLARES_METHOD** -> gui.impl.lobby.battle_matters.battle_matters_entry_point_view.BattleMattersEntryPointViewModel._initialize (Runtime class dictionary)
- gui.impl.lobby.battle_matters.battle_matters_entry_point_view.BattleMattersEntryPointViewModel - **DECLARES_METHOD** -> gui.impl.lobby.battle_matters.battle_matters_entry_point_view.BattleMattersEntryPointViewModel.setState (Runtime class dictionary)
- gui.impl.lobby.battle_matters.battle_matters_entry_point_view.BattleMattersEntryPointViewModel - **DECLARES_METHOD** -> gui.impl.lobby.battle_matters.battle_matters_entry_point_view.BattleMattersEntryPointViewModel.getCurrentProgress (Runtime class dictionary)
- gui.impl.lobby.battle_matters.battle_matters_entry_point_view.BattleMattersEntryPointViewModel - **DECLARES_METHOD** -> gui.impl.lobby.battle_matters.battle_matters_entry_point_view.BattleMattersEntryPointViewModel.getQuestNumber (Runtime class dictionary)
- gui.impl.lobby.battle_matters.battle_matters_entry_point_view.BattleMattersEntryPointViewModel - **DECLARES_METHOD** -> gui.impl.lobby.battle_matters.battle_matters_entry_point_view.BattleMattersEntryPointViewModel.setQuestNumber (Runtime class dictionary)
- gui.impl.lobby.battle_matters.battle_matters_entry_point_view.BattleMattersEntryPointViewModel - **DECLARES_METHOD** -> gui.impl.lobby.battle_matters.battle_matters_entry_point_view.BattleMattersEntryPointViewModel.setIsCompleted (Runtime class dictionary)
- gui.impl.lobby.battle_matters.battle_matters_entry_point_view.ViewFlags - **INHERITS** -> shared_utils.CONST_CONTAINER (Runtime class __bases__)
- gui.impl.lobby.battle_matters.battle_matters_entry_point_view.ViewFlags - **DECLARES_METHOD** -> gui.impl.lobby.battle_matters.battle_matters_entry_point_view.ViewFlags.getViewType (Runtime class dictionary)
- gui.impl.lobby.battle_matters.battle_matters_entry_point_view.IEventsCache - **INHERITS** -> __builtin__.object (Runtime class __bases__)
- gui.impl.lobby.battle_matters.battle_matters_entry_point_view.IEventsCache - **DECLARES_PROPERTY** -> gui.impl.lobby.battle_matters.battle_matters_entry_point_view.IEventsCache.dailyQuests (Runtime property descriptor)
- gui.impl.lobby.battle_matters.battle_matters_entry_point_view.IEventsCache - **DECLARES_METHOD** -> gui.impl.lobby.battle_matters.battle_matters_entry_point_view.IEventsCache.getSquadXPFactor (Runtime class dictionary)
- gui.impl.lobby.battle_matters.battle_matters_entry_point_view.IEventsCache - **DECLARES_METHOD** -> gui.impl.lobby.battle_matters.battle_matters_entry_point_view.IEventsCache.getGroups (Runtime class dictionary)
- gui.impl.lobby.battle_matters.battle_matters_entry_point_view.IEventsCache - **DECLARES_PROPERTY** -> gui.impl.lobby.battle_matters.battle_matters_entry_point_view.IEventsCache.prefetcher (Runtime property descriptor)
- gui.impl.lobby.battle_matters.battle_matters_entry_point_view.IEventsCache - **DECLARES_METHOD** -> gui.impl.lobby.battle_matters.battle_matters_entry_point_view.IEventsCache.fini (Runtime class dictionary)
- gui.impl.lobby.battle_matters.battle_matters_entry_point_view.IEventsCache - **DECLARES_METHOD** -> gui.impl.lobby.battle_matters.battle_matters_entry_point_view.IEventsCache.getAnnouncedActions (Runtime class dictionary)
- gui.impl.lobby.battle_matters.battle_matters_entry_point_view.IEventsCache - **DECLARES_METHOD** -> gui.impl.lobby.battle_matters.battle_matters_entry_point_view.IEventsCache.getActiveQuests (Runtime class dictionary)
- gui.impl.lobby.battle_matters.battle_matters_entry_point_view.IEventsCache - **DECLARES_METHOD** -> gui.impl.lobby.battle_matters.battle_matters_entry_point_view.IEventsCache.getAllQuests (Runtime class dictionary)
- gui.impl.lobby.battle_matters.battle_matters_entry_point_view.IEventsCache - **DECLARES_PROPERTY** -> gui.impl.lobby.battle_matters.battle_matters_entry_point_view.IEventsCache.questsProgress (Runtime property descriptor)
- gui.impl.lobby.battle_matters.battle_matters_entry_point_view.IEventsCache - **DECLARES_METHOD** -> gui.impl.lobby.battle_matters.battle_matters_entry_point_view.IEventsCache.getCompensation (Runtime class dictionary)
- gui.impl.lobby.battle_matters.battle_matters_entry_point_view.IEventsCache - **DECLARES_METHOD** -> gui.impl.lobby.battle_matters.battle_matters_entry_point_view.IEventsCache.getQuestsByIDs (Runtime class dictionary)
- gui.impl.lobby.battle_matters.battle_matters_entry_point_view.IEventsCache - **DECLARES_METHOD** -> gui.impl.lobby.battle_matters.battle_matters_entry_point_view.IEventsCache.getLobbyHeaderTabCounter (Runtime class dictionary)
- gui.impl.lobby.battle_matters.battle_matters_entry_point_view.IEventsCache - **DECLARES_METHOD** -> gui.impl.lobby.battle_matters.battle_matters_entry_point_view.IEventsCache.isBalancedSquadEnabled (Runtime class dictionary)
- gui.impl.lobby.battle_matters.battle_matters_entry_point_view.IEventsCache - **DECLARES_METHOD** -> gui.impl.lobby.battle_matters.battle_matters_entry_point_view.IEventsCache.getBattleQuests (Runtime class dictionary)
- gui.impl.lobby.battle_matters.battle_matters_entry_point_view.IEventsCache - **DECLARES_METHOD** -> gui.impl.lobby.battle_matters.battle_matters_entry_point_view.IEventsCache.getQuestsByTokenRequirement (Runtime class dictionary)
- gui.impl.lobby.battle_matters.battle_matters_entry_point_view.IEventsCache - **DECLARES_PROPERTY** -> gui.impl.lobby.battle_matters.battle_matters_entry_point_view.IEventsCache.isStarted (Runtime property descriptor)
- gui.impl.lobby.battle_matters.battle_matters_entry_point_view.IEventsCache - **DECLARES_METHOD** -> gui.impl.lobby.battle_matters.battle_matters_entry_point_view.IEventsCache.getCurrentEvents (Runtime class dictionary)
- gui.impl.lobby.battle_matters.battle_matters_entry_point_view.IEventsCache - **DECLARES_METHOD** -> gui.impl.lobby.battle_matters.battle_matters_entry_point_view.IEventsCache.start (Runtime class dictionary)
- gui.impl.lobby.battle_matters.battle_matters_entry_point_view.IEventsCache - **DECLARES_METHOD** -> gui.impl.lobby.battle_matters.battle_matters_entry_point_view.IEventsCache.isSquadXpFactorsEnabled (Runtime class dictionary)
- gui.impl.lobby.battle_matters.battle_matters_entry_point_view.IEventsCache - **DECLARES_METHOD** -> gui.impl.lobby.battle_matters.battle_matters_entry_point_view.IEventsCache.getQuests (Runtime class dictionary)
- gui.impl.lobby.battle_matters.battle_matters_entry_point_view.IEventsCache - **DECLARES_METHOD** -> gui.impl.lobby.battle_matters.battle_matters_entry_point_view.IEventsCache.getPremiumQuests (Runtime class dictionary)
- gui.impl.lobby.battle_matters.battle_matters_entry_point_view.IEventsCache - **DECLARES_METHOD** -> gui.impl.lobby.battle_matters.battle_matters_entry_point_view.IEventsCache.getMotiveQuests (Runtime class dictionary)
- gui.impl.lobby.battle_matters.battle_matters_entry_point_view.IEventsCache - **DECLARES_METHOD** -> gui.impl.lobby.battle_matters.battle_matters_entry_point_view.IEventsCache.getDailyQuests (Runtime class dictionary)
- gui.impl.lobby.battle_matters.battle_matters_entry_point_view.IEventsCache - **DECLARES_PROPERTY** -> gui.impl.lobby.battle_matters.battle_matters_entry_point_view.IEventsCache.waitForSync (Runtime property descriptor)
- gui.impl.lobby.battle_matters.battle_matters_entry_point_view.IEventsCache - **DECLARES_METHOD** -> gui.impl.lobby.battle_matters.battle_matters_entry_point_view.IEventsCache.stop (Runtime class dictionary)
- gui.impl.lobby.battle_matters.battle_matters_entry_point_view.IEventsCache - **DECLARES_METHOD** -> gui.impl.lobby.battle_matters.battle_matters_entry_point_view.IEventsCache.getLockedPersonalMissions (Runtime class dictionary)
- gui.impl.lobby.battle_matters.battle_matters_entry_point_view.IEventsCache - **DECLARES_METHOD** -> gui.impl.lobby.battle_matters.battle_matters_entry_point_view.IEventsCache.getUngroupedBasicQuestByID (Runtime class dictionary)
- gui.impl.lobby.battle_matters.battle_matters_entry_point_view.IEventsCache - **DECLARES_METHOD** -> gui.impl.lobby.battle_matters.battle_matters_entry_point_view.IEventsCache.getActionEntities (Runtime class dictionary)
- gui.impl.lobby.battle_matters.battle_matters_entry_point_view.IEventsCache - **DECLARES_METHOD** -> gui.impl.lobby.battle_matters.battle_matters_entry_point_view.IEventsCache.getRankedQuests (Runtime class dictionary)
- gui.impl.lobby.battle_matters.battle_matters_entry_point_view.IEventsCache - **DECLARES_METHOD** -> gui.impl.lobby.battle_matters.battle_matters_entry_point_view.IEventsCache.init (Runtime class dictionary)
- gui.impl.lobby.battle_matters.battle_matters_entry_point_view.IEventsCache - **DECLARES_METHOD** -> gui.impl.lobby.battle_matters.battle_matters_entry_point_view.IEventsCache.getAllEvents (Runtime class dictionary)
- gui.impl.lobby.battle_matters.battle_matters_entry_point_view.IEventsCache - **DECLARES_METHOD** -> gui.impl.lobby.battle_matters.battle_matters_entry_point_view.IEventsCache.getWeeklyQuests (Runtime class dictionary)
- gui.impl.lobby.battle_matters.battle_matters_entry_point_view.IEventsCache - **DECLARES_METHOD** -> gui.impl.lobby.battle_matters.battle_matters_entry_point_view.IEventsCache.clear (Runtime class dictionary)
- gui.impl.lobby.battle_matters.battle_matters_entry_point_view.IEventsCache - **DECLARES_METHOD** -> gui.impl.lobby.battle_matters.battle_matters_entry_point_view.IEventsCache.getHiddenQuests (Runtime class dictionary)
- gui.impl.lobby.battle_matters.battle_matters_entry_point_view.IEventsCache - **DECLARES_METHOD** -> gui.impl.lobby.battle_matters.battle_matters_entry_point_view.IEventsCache.getQuestByID (Runtime class dictionary)
- gui.impl.lobby.battle_matters.battle_matters_entry_point_view.IEventsCache - **DECLARES_METHOD** -> gui.impl.lobby.battle_matters.battle_matters_entry_point_view.IEventsCache.getAffectedAction (Runtime class dictionary)
- gui.impl.lobby.battle_matters.battle_matters_entry_point_view.IEventsCache - **DECLARES_METHOD** -> gui.impl.lobby.battle_matters.battle_matters_entry_point_view.IEventsCache.getSquadBonusLevelDistance (Runtime class dictionary)
- gui.impl.lobby.battle_matters.battle_matters_entry_point_view.IEventsCache - **DECLARES_METHOD** -> gui.impl.lobby.battle_matters.battle_matters_entry_point_view.IEventsCache.getProgressiveReward (Runtime class dictionary)
- gui.impl.lobby.battle_matters.battle_matters_entry_point_view.IEventsCache - **DECLARES_METHOD** -> gui.impl.lobby.battle_matters.battle_matters_entry_point_view.IEventsCache.getRentAction (Runtime class dictionary)
- gui.impl.lobby.battle_matters.battle_matters_entry_point_view.IEventsCache - **DECLARES_METHOD** -> gui.impl.lobby.battle_matters.battle_matters_entry_point_view.IEventsCache.getEvents (Runtime class dictionary)
- gui.impl.lobby.battle_matters.battle_matters_entry_point_view.IEventsCache - **DECLARES_METHOD** -> gui.impl.lobby.battle_matters.battle_matters_entry_point_view.IEventsCache.getEconomicsAction (Runtime class dictionary)
- gui.impl.lobby.battle_matters.battle_matters_entry_point_view.IEventsCache - **DECLARES_METHOD** -> gui.impl.lobby.battle_matters.battle_matters_entry_point_view.IEventsCache.getLockedQuestTypes (Runtime class dictionary)
- gui.impl.lobby.battle_matters.battle_matters_entry_point_view.IEventsCache - **DECLARES_METHOD** -> gui.impl.lobby.battle_matters.battle_matters_entry_point_view.IEventsCache.hasQuestDelayedRewards (Runtime class dictionary)
- gui.impl.lobby.battle_matters.battle_matters_entry_point_view.IEventsCache - **DECLARES_METHOD** -> gui.impl.lobby.battle_matters.battle_matters_entry_point_view.IEventsCache.getActions (Runtime class dictionary)
- gui.impl.lobby.battle_matters.battle_matters_entry_point_view.IEventsCache - **DECLARES_METHOD** -> gui.impl.lobby.battle_matters.battle_matters_entry_point_view.IEventsCache.getSquadZeroBonuses (Runtime class dictionary)
- gui.impl.lobby.battle_matters.battle_matters_entry_point_view.IEventsCache - **DECLARES_METHOD** -> gui.impl.lobby.battle_matters.battle_matters_entry_point_view.IEventsCache.getBalancedSquadBounds (Runtime class dictionary)
- gui.impl.lobby.battle_matters.battle_matters_entry_point_view.IEventsCache - **DECLARES_METHOD** -> gui.impl.lobby.battle_matters.battle_matters_entry_point_view.IEventsCache.update (Runtime class dictionary)
- gui.impl.lobby.battle_matters.battle_matters_entry_point_view.IEventsCache - **DECLARES_METHOD** -> gui.impl.lobby.battle_matters.battle_matters_entry_point_view.IEventsCache.getAdvisableQuests (Runtime class dictionary)
- gui.impl.lobby.battle_matters.battle_matters_entry_point_view.IEventsCache - **DECLARES_METHOD** -> gui.impl.lobby.battle_matters.battle_matters_entry_point_view.IEventsCache.getPersonalMissions (Runtime class dictionary)
- gui.impl.lobby.battle_matters.battle_matters_entry_point_view.IEventsCache - **DECLARES_METHOD** -> gui.impl.lobby.battle_matters.battle_matters_entry_point_view.IEventsCache.getQuestsByTokenBonus (Runtime class dictionary)
- gui.impl.lobby.battle_matters.battle_matters_entry_point_view.IEventsCache - **DECLARES_METHOD** -> gui.impl.lobby.battle_matters.battle_matters_entry_point_view.IEventsCache.getItemAction (Runtime class dictionary)
- gui.impl.lobby.battle_matters.battle_matters_entry_point_view.IEventsCache - **DECLARES_METHOD** -> gui.impl.lobby.battle_matters.battle_matters_entry_point_view.IEventsCache.getBoosterAction (Runtime class dictionary)
- gui.impl.lobby.battle_matters.battle_matters_entry_point_view.IEventsCache - **DECLARES_METHOD** -> gui.impl.lobby.battle_matters.battle_matters_entry_point_view.IEventsCache.getDailyEpicQuest (Runtime class dictionary)
- gui.impl.lobby.battle_matters.battle_matters_entry_point_view.IEventsCache - **DECLARES_METHOD** -> gui.impl.lobby.battle_matters.battle_matters_entry_point_view.IEventsCache.getSquadPenaltyLevelDistance (Runtime class dictionary)
- gui.impl.lobby.battle_matters.battle_matters_entry_point_view.IEventsCache - **DECLARES_METHOD** -> gui.impl.lobby.battle_matters.battle_matters_entry_point_view.IEventsCache.getQuestsDossierBonuses (Runtime class dictionary)
- gui.impl.lobby.battle_matters.battle_matters_entry_point_view.IEventsCache - **DECLARES_METHOD** -> gui.impl.lobby.battle_matters.battle_matters_entry_point_view.IEventsCache.getFutureEvents (Runtime class dictionary)
- gui.impl.lobby.battle_matters.battle_matters_entry_point_view.BattleMattersEntryTooltipView - **INHERITS** -> gui.impl.pub.view_impl.ViewImpl (Runtime class __bases__)
- gui.impl.lobby.battle_matters.battle_matters_entry_point_view.BattleMattersEntryTooltipView - **DECLARES_METHOD** -> gui.impl.lobby.battle_matters.battle_matters_entry_point_view.BattleMattersEntryTooltipView._onLoading (Runtime class dictionary)
- gui.impl.lobby.battle_matters.battle_matters_entry_point_view.BattleMattersEntryTooltipView - **DECLARES_PROPERTY** -> gui.impl.lobby.battle_matters.battle_matters_entry_point_view.BattleMattersEntryTooltipView.viewModel (Runtime property descriptor)
- gui.impl.lobby.battle_matters.battle_matters_entry_point_view.BattleMattersEntryTooltipView - **DECLARES_METHOD** -> gui.impl.lobby.battle_matters.battle_matters_entry_point_view.BattleMattersEntryTooltipView._BattleMattersEntryTooltipView__getBonusBacker (Runtime class dictionary)
- gui.impl.lobby.battle_matters.battle_matters_entry_point_view - **IMPORTS** -> helpers.dependency (Runtime module namespace reference)
- gui.impl.lobby.battle_matters.battle_matters_entry_point_view.State - **INHERITS** -> enum.IntEnum (Runtime class __bases__)
- gui.impl.lobby.battle_matters.battle_matters_entry_point_view.State - **DECLARES_METHOD** -> gui.impl.lobby.battle_matters.battle_matters_entry_point_view.State._member_type_ (Runtime class dictionary)
- gui.impl.lobby.battle_matters.battle_matters_entry_point_view.BattleMattersEntryPointView - **INHERITS** -> gui.impl.pub.view_impl.ViewImpl (Runtime class __bases__)
- gui.impl.lobby.battle_matters.battle_matters_entry_point_view.BattleMattersEntryPointView - **DECLARES_METHOD** -> gui.impl.lobby.battle_matters.battle_matters_entry_point_view.BattleMattersEntryPointView._onLoading (Runtime class dictionary)
- gui.impl.lobby.battle_matters.battle_matters_entry_point_view.BattleMattersEntryPointView - **DECLARES_METHOD** -> gui.impl.lobby.battle_matters.battle_matters_entry_point_view.BattleMattersEntryPointView._BattleMattersEntryPointView__onClick (Runtime class dictionary)
- gui.impl.lobby.battle_matters.battle_matters_entry_point_view.BattleMattersEntryPointView - **DECLARES_METHOD** -> gui.impl.lobby.battle_matters.battle_matters_entry_point_view.BattleMattersEntryPointView.createToolTipContent (Runtime class dictionary)
- gui.impl.lobby.battle_matters.battle_matters_entry_point_view.BattleMattersEntryPointView - **DECLARES_PROPERTY** -> gui.impl.lobby.battle_matters.battle_matters_entry_point_view.BattleMattersEntryPointView.viewModel (Runtime property descriptor)
- gui.impl.lobby.battle_matters.battle_matters_entry_point_view.BattleMattersEntryPointView - **DECLARES_METHOD** -> gui.impl.lobby.battle_matters.battle_matters_entry_point_view.BattleMattersEntryPointView._getEvents (Runtime class dictionary)
- gui.impl.lobby.battle_matters.battle_matters_entry_point_view.BattleMattersEntryPointView - **DECLARES_METHOD** -> gui.impl.lobby.battle_matters.battle_matters_entry_point_view.BattleMattersEntryPointView._BattleMattersEntryPointView__update (Runtime class dictionary)
- gui.impl.lobby.battle_matters.battle_matters_entry_point_view - **IMPORTS** -> typing (Runtime module namespace reference)
- gui.impl.lobby.battle_matters.battle_matters_entry_point_view.ViewSettings - **INHERITS** -> py2to3.patched_typing.Generic (Runtime class __bases__)
- gui.impl.lobby.battle_matters.battle_matters_entry_point_view.ViewSettings - **DECLARES_PROPERTY** -> gui.impl.lobby.battle_matters.battle_matters_entry_point_view.ViewSettings.sharedLayoutID (Runtime property descriptor)
- gui.impl.lobby.battle_matters.battle_matters_entry_point_view.ViewSettings - **DECLARES_PROPERTY** -> gui.impl.lobby.battle_matters.battle_matters_entry_point_view.ViewSettings.layoutID (Runtime property descriptor)
- gui.impl.lobby.battle_matters.battle_matters_entry_point_view.ViewSettings - **DECLARES_METHOD** -> gui.impl.lobby.battle_matters.battle_matters_entry_point_view.ViewSettings.clear (Runtime class dictionary)
- gui.impl.lobby.battle_matters.battle_matters_entry_point_view.ViewSettings - **DECLARES_PROPERTY** -> gui.impl.lobby.battle_matters.battle_matters_entry_point_view.ViewSettings.flags (Runtime property descriptor)
- gui.impl.lobby.battle_matters.battle_matters_entry_point_view.ViewSettings - **DECLARES_PROPERTY** -> gui.impl.lobby.battle_matters.battle_matters_entry_point_view.ViewSettings.proxy (Runtime property descriptor)
- gui.impl.lobby.battle_matters.battle_matters_entry_point_view.ViewSettings - **DECLARES_PROPERTY** -> gui.impl.lobby.battle_matters.battle_matters_entry_point_view.ViewSettings.model (Runtime property descriptor)
- gui.impl.lobby.battle_matters.battle_matters_entry_point_view.ViewImpl - **INHERITS** -> frameworks.wulf.view.view.View (Runtime class __bases__)
- gui.impl.lobby.battle_matters.battle_matters_entry_point_view.ViewImpl - **INHERITS** -> helpers.events_handler.EventsHandler (Runtime class __bases__)
- gui.impl.lobby.battle_matters.battle_matters_entry_point_view.ViewImpl - **INHERITS** -> py2to3.patched_typing.Generic (Runtime class __bases__)
- gui.impl.lobby.battle_matters.battle_matters_entry_point_view.ViewImpl - **DECLARES_METHOD** -> gui.impl.lobby.battle_matters.battle_matters_entry_point_view.ViewImpl._finalize (Runtime class dictionary)
- gui.impl.lobby.battle_matters.battle_matters_entry_point_view.ViewImpl - **DECLARES_METHOD** -> gui.impl.lobby.battle_matters.battle_matters_entry_point_view.ViewImpl._ViewImpl__createAdvancedTooltipContentWindow (Runtime class dictionary)
- gui.impl.lobby.battle_matters.battle_matters_entry_point_view.ViewImpl - **DECLARES_METHOD** -> gui.impl.lobby.battle_matters.battle_matters_entry_point_view.ViewImpl.prepareBackportPopOverArgs (Runtime class dictionary)
- gui.impl.lobby.battle_matters.battle_matters_entry_point_view.ViewImpl - **DECLARES_METHOD** -> gui.impl.lobby.battle_matters.battle_matters_entry_point_view.ViewImpl.createPopOver (Runtime class dictionary)
- gui.impl.lobby.battle_matters.battle_matters_entry_point_view.ViewImpl - **DECLARES_METHOD** -> gui.impl.lobby.battle_matters.battle_matters_entry_point_view.ViewImpl._ViewImpl__createSpecialTooltipContentWindow (Runtime class dictionary)
- gui.impl.lobby.battle_matters.battle_matters_entry_point_view.ViewImpl - **DECLARES_METHOD** -> gui.impl.lobby.battle_matters.battle_matters_entry_point_view.ViewImpl.createContextMenu (Runtime class dictionary)
- gui.impl.lobby.battle_matters.battle_matters_entry_point_view.ViewImpl - **DECLARES_METHOD** -> gui.impl.lobby.battle_matters.battle_matters_entry_point_view.ViewImpl.createPopOverContent (Runtime class dictionary)
- gui.impl.lobby.battle_matters.battle_matters_entry_point_view.ViewImpl - **DECLARES_METHOD** -> gui.impl.lobby.battle_matters.battle_matters_entry_point_view.ViewImpl.prepareBackportTooltipArgs (Runtime class dictionary)
- gui.impl.lobby.battle_matters.battle_matters_entry_point_view.ViewImpl - **DECLARES_METHOD** -> gui.impl.lobby.battle_matters.battle_matters_entry_point_view.ViewImpl._onLoading (Runtime class dictionary)
- gui.impl.lobby.battle_matters.battle_matters_entry_point_view.ViewImpl - **DECLARES_METHOD** -> gui.impl.lobby.battle_matters.battle_matters_entry_point_view.ViewImpl.createContextMenuContent (Runtime class dictionary)
- gui.impl.lobby.battle_matters.battle_matters_entry_point_view.ViewImpl - **DECLARES_METHOD** -> gui.impl.lobby.battle_matters.battle_matters_entry_point_view.ViewImpl.createToolTip (Runtime class dictionary)
- gui.impl.lobby.battle_matters.battle_matters_entry_point_view.ViewImpl - **DECLARES_METHOD** -> gui.impl.lobby.battle_matters.battle_matters_entry_point_view.ViewImpl._getPopOverLayer (Runtime class dictionary)
- gui.impl.lobby.battle_matters.battle_matters_entry_point_view.ViewImpl - **DECLARES_METHOD** -> gui.impl.lobby.battle_matters.battle_matters_entry_point_view.ViewImpl.createToolTipContent (Runtime class dictionary)
- gui.impl.lobby.battle_matters.battle_matters_entry_point_view.ViewImpl - **DECLARES_METHOD** -> gui.impl.lobby.battle_matters.battle_matters_entry_point_view.ViewImpl._ViewImpl__createBackportPopOverContent (Runtime class dictionary)
- gui.impl.lobby.battle_matters.battle_matters_entry_point_view.IBattleMattersController - **INHERITS** -> __builtin__.object (Runtime class __bases__)
- gui.impl.lobby.battle_matters.battle_matters_entry_point_view.IBattleMattersController - **DECLARES_METHOD** -> gui.impl.lobby.battle_matters.battle_matters_entry_point_view.IBattleMattersController.isRegularBattleMattersQuest (Runtime class dictionary)
- gui.impl.lobby.battle_matters.battle_matters_entry_point_view.IBattleMattersController - **DECLARES_METHOD** -> gui.impl.lobby.battle_matters.battle_matters_entry_point_view.IBattleMattersController.getQuestProgress (Runtime class dictionary)
- gui.impl.lobby.battle_matters.battle_matters_entry_point_view.IBattleMattersController - **DECLARES_METHOD** -> gui.impl.lobby.battle_matters.battle_matters_entry_point_view.IBattleMattersController.isRegularBattleMattersQuestID (Runtime class dictionary)
- gui.impl.lobby.battle_matters.battle_matters_entry_point_view.IBattleMattersController - **DECLARES_METHOD** -> gui.impl.lobby.battle_matters.battle_matters_entry_point_view.IBattleMattersController.isIntermediateBattleMattersQuest (Runtime class dictionary)
- gui.impl.lobby.battle_matters.battle_matters_entry_point_view.IBattleMattersController - **DECLARES_METHOD** -> gui.impl.lobby.battle_matters.battle_matters_entry_point_view.IBattleMattersController.fini (Runtime class dictionary)
- gui.impl.lobby.battle_matters.battle_matters_entry_point_view.IBattleMattersController - **DECLARES_METHOD** -> gui.impl.lobby.battle_matters.battle_matters_entry_point_view.IBattleMattersController.hasLinkedIntermediateQuest (Runtime class dictionary)
- gui.impl.lobby.battle_matters.battle_matters_entry_point_view.IBattleMattersController - **DECLARES_METHOD** -> gui.impl.lobby.battle_matters.battle_matters_entry_point_view.IBattleMattersController.isFinalQuest (Runtime class dictionary)
- gui.impl.lobby.battle_matters.battle_matters_entry_point_view.IBattleMattersController - **DECLARES_METHOD** -> gui.impl.lobby.battle_matters.battle_matters_entry_point_view.IBattleMattersController.hasDelayedRewards (Runtime class dictionary)
- gui.impl.lobby.battle_matters.battle_matters_entry_point_view.IBattleMattersController - **DECLARES_METHOD** -> gui.impl.lobby.battle_matters.battle_matters_entry_point_view.IBattleMattersController.getCountBattleMattersQuests (Runtime class dictionary)
- gui.impl.lobby.battle_matters.battle_matters_entry_point_view.IBattleMattersController - **DECLARES_METHOD** -> gui.impl.lobby.battle_matters.battle_matters_entry_point_view.IBattleMattersController.getIntermediateQuests (Runtime class dictionary)
- gui.impl.lobby.battle_matters.battle_matters_entry_point_view.IBattleMattersController - **DECLARES_METHOD** -> gui.impl.lobby.battle_matters.battle_matters_entry_point_view.IBattleMattersController.isEnabled (Runtime class dictionary)
- gui.impl.lobby.battle_matters.battle_matters_entry_point_view.IBattleMattersController - **DECLARES_METHOD** -> gui.impl.lobby.battle_matters.battle_matters_entry_point_view.IBattleMattersController.init (Runtime class dictionary)
- gui.impl.lobby.battle_matters.battle_matters_entry_point_view.IBattleMattersController - **DECLARES_METHOD** -> gui.impl.lobby.battle_matters.battle_matters_entry_point_view.IBattleMattersController.getRegularBattleMattersQuests (Runtime class dictionary)
- gui.impl.lobby.battle_matters.battle_matters_entry_point_view.IBattleMattersController - **DECLARES_METHOD** -> gui.impl.lobby.battle_matters.battle_matters_entry_point_view.IBattleMattersController.getCurrentQuest (Runtime class dictionary)
- gui.impl.lobby.battle_matters.battle_matters_entry_point_view.IBattleMattersController - **DECLARES_METHOD** -> gui.impl.lobby.battle_matters.battle_matters_entry_point_view.IBattleMattersController.getCompensationBattleMattersQuests (Runtime class dictionary)
- gui.impl.lobby.battle_matters.battle_matters_entry_point_view.IBattleMattersController - **DECLARES_METHOD** -> gui.impl.lobby.battle_matters.battle_matters_entry_point_view.IBattleMattersController.isCompensationBattleMattersQuest (Runtime class dictionary)
- gui.impl.lobby.battle_matters.battle_matters_entry_point_view.IBattleMattersController - **DECLARES_METHOD** -> gui.impl.lobby.battle_matters.battle_matters_entry_point_view.IBattleMattersController.getNotCompletedBattleMattersQuests (Runtime class dictionary)
- gui.impl.lobby.battle_matters.battle_matters_entry_point_view.IBattleMattersController - **DECLARES_METHOD** -> gui.impl.lobby.battle_matters.battle_matters_entry_point_view.IBattleMattersController.hasAccessToken (Runtime class dictionary)
- gui.impl.lobby.battle_matters.battle_matters_entry_point_view.IBattleMattersController - **DECLARES_METHOD** -> gui.impl.lobby.battle_matters.battle_matters_entry_point_view.IBattleMattersController.isFinished (Runtime class dictionary)
- gui.impl.lobby.battle_matters.battle_matters_entry_point_view.IBattleMattersController - **DECLARES_METHOD** -> gui.impl.lobby.battle_matters.battle_matters_entry_point_view.IBattleMattersController.getDelayedRewardCurrencyToken (Runtime class dictionary)
- gui.impl.lobby.battle_matters.battle_matters_entry_point_view.IBattleMattersController - **DECLARES_METHOD** -> gui.impl.lobby.battle_matters.battle_matters_entry_point_view.IBattleMattersController.hasDelayedRewardsInQuest (Runtime class dictionary)
- gui.impl.lobby.battle_matters.battle_matters_entry_point_view.IBattleMattersController - **DECLARES_METHOD** -> gui.impl.lobby.battle_matters.battle_matters_entry_point_view.IBattleMattersController.isIntermediateBattleMattersQuestID (Runtime class dictionary)
- gui.impl.lobby.battle_matters.battle_matters_entry_point_view.IBattleMattersController - **DECLARES_METHOD** -> gui.impl.lobby.battle_matters.battle_matters_entry_point_view.IBattleMattersController.getQuestByIdx (Runtime class dictionary)
- gui.impl.lobby.battle_matters.battle_matters_entry_point_view.IBattleMattersController - **DECLARES_METHOD** -> gui.impl.lobby.battle_matters.battle_matters_entry_point_view.IBattleMattersController.getDelayedRewardToken (Runtime class dictionary)
- gui.impl.lobby.battle_matters.battle_matters_entry_point_view.IBattleMattersController - **DECLARES_PROPERTY** -> gui.impl.lobby.battle_matters.battle_matters_entry_point_view.IBattleMattersController.progressWatcher (Runtime property descriptor)
- gui.impl.lobby.battle_matters.battle_matters_entry_point_view.IBattleMattersController - **DECLARES_METHOD** -> gui.impl.lobby.battle_matters.battle_matters_entry_point_view.IBattleMattersController.isBattleMattersQuest (Runtime class dictionary)
- gui.impl.lobby.battle_matters.battle_matters_entry_point_view.IBattleMattersController - **DECLARES_METHOD** -> gui.impl.lobby.battle_matters.battle_matters_entry_point_view.IBattleMattersController.getCompletedBattleMattersQuests (Runtime class dictionary)
- gui.impl.lobby.battle_matters.battle_matters_entry_point_view.IBattleMattersController - **DECLARES_METHOD** -> gui.impl.lobby.battle_matters.battle_matters_entry_point_view.IBattleMattersController.isActive (Runtime class dictionary)
- gui.impl.lobby.battle_matters.battle_matters_entry_point_view.IBattleMattersController - **DECLARES_METHOD** -> gui.impl.lobby.battle_matters.battle_matters_entry_point_view.IBattleMattersController.getBattleMattersQuests (Runtime class dictionary)
- gui.impl.lobby.battle_matters.battle_matters_entry_point_view.IBattleMattersController - **DECLARES_METHOD** -> gui.impl.lobby.battle_matters.battle_matters_entry_point_view.IBattleMattersController.showAwardView (Runtime class dictionary)
- gui.impl.lobby.battle_matters.battle_matters_entry_point_view.IBattleMattersController - **DECLARES_METHOD** -> gui.impl.lobby.battle_matters.battle_matters_entry_point_view.IBattleMattersController.getQuestsWithDelayedReward (Runtime class dictionary)
- gui.impl.lobby.battle_matters.battle_matters_entry_point_view.IBattleMattersController - **DECLARES_METHOD** -> gui.impl.lobby.battle_matters.battle_matters_entry_point_view.IBattleMattersController.getSelectedVehicle (Runtime class dictionary)
- gui.impl.lobby.battle_matters.battle_matters_entry_point_view.IBattleMattersController - **DECLARES_METHOD** -> gui.impl.lobby.battle_matters.battle_matters_entry_point_view.IBattleMattersController.isCompensationBattleMattersQuestID (Runtime class dictionary)
- gui.impl.lobby.battle_matters.battle_matters_entry_point_view.IBattleMattersController - **DECLARES_METHOD** -> gui.impl.lobby.battle_matters.battle_matters_entry_point_view.IBattleMattersController.getCompletedBattleMattersQuestsCount (Runtime class dictionary)
- gui.impl.lobby.battle_matters.battle_matters_entry_point_view.IBattleMattersController - **DECLARES_METHOD** -> gui.impl.lobby.battle_matters.battle_matters_entry_point_view.IBattleMattersController.isPaused (Runtime class dictionary)
- gui.impl.lobby.battle_matters.battle_matters_entry_point_view.IBattleMattersController - **DECLARES_METHOD** -> gui.impl.lobby.battle_matters.battle_matters_entry_point_view.IBattleMattersController.isBattleMattersQuestID (Runtime class dictionary)
- gui.impl.lobby.battle_matters.battle_matters_entry_point_view.IBattleMattersController - **DECLARES_METHOD** -> gui.impl.lobby.battle_matters.battle_matters_entry_point_view.IBattleMattersController.getFinalQuest (Runtime class dictionary)