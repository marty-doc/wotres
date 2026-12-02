# gui.impl.lobby.battle_matters.battle_matters_main_reward_view

- **Source:** REPL
- **Source Status:** CONFIRMED
- **Topic:** User Interface
- **Identifier:** REPL://module/gui.impl.lobby.battle_matters.battle_matters_main_reward_view
- **Objects:** 168
- **Updated:** 2026-12-02 11:10:33

## Objects

### gui.impl.lobby.battle_matters.battle_matters_main_reward_view

- Type: module
- Evidence Levels: CONFIRMED

**Representation:**

scripts/client/gui/impl/lobby/battle_matters/battle_matters_main_reward_view.pyc

**Attributes and Metadata (JSON):**

{
  "attribute_count": 28, 
  "attribute_names": [
    "BattleMattersMainRewardView", 
    "BattleMattersMainRewardViewModel", 
    "BattleMattersVehiclesBonusUIPacker", 
    "IBattleMattersController", 
    "IEventsCache", 
    "R", 
    "VehiclesBonus", 
    "ViewFlags", 
    "ViewImpl", 
    "ViewSettings", 
    "_BATTLEMATTERS_VEHICLES_ORDER", 
    "_logger", 
    "_vehiclesSortKey", 
    "absolute_import", 
    "dependency", 
    "findFirst", 
    "logging", 
    "selectVehicleInHangar", 
    "showBattleMatters", 
    "showHangar", 
    "showVehicleHubOverview", 
    "typing"
  ]
}

**Additional Topics:** Battle Logic, Equipment and Consumables, Progression and Economy

### gui.impl.lobby.battle_matters.battle_matters_main_reward_view.BattleMattersMainRewardView

- Type: class
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "attribute_count": 19, 
  "attribute_names": [
    "_BattleMattersMainRewardView__battleMattersController", 
    "_BattleMattersMainRewardView__eventsCache", 
    "_BattleMattersMainRewardView__update", 
    "_abc_cache", 
    "_abc_negative_cache", 
    "_abc_negative_cache_version", 
    "_abc_registry", 
    "_getEvents", 
    "_initialize", 
    "onBack", 
    "onClose", 
    "onPreview", 
    "onStateChanged", 
    "viewModel"
  ], 
  "bases": [
    "gui.impl.pub.view_impl.ViewImpl"
  ]
}

**Additional Topics:** Battle Logic, Equipment and Consumables, Progression and Economy

### gui.impl.lobby.battle_matters.battle_matters_main_reward_view.BattleMattersMainRewardView._BattleMattersMainRewardView__update

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.battle_matters.battle_matters_main_reward_view.BattleMattersMainRewardView"
}

**Additional Topics:** Battle Logic, Equipment and Consumables, Progression and Economy

### gui.impl.lobby.battle_matters.battle_matters_main_reward_view.BattleMattersMainRewardView._getEvents

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.battle_matters.battle_matters_main_reward_view.BattleMattersMainRewardView"
}

**Additional Topics:** Battle Logic, Equipment and Consumables, Events and Handlers, Progression and Economy

### gui.impl.lobby.battle_matters.battle_matters_main_reward_view.BattleMattersMainRewardView._initialize

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, *args, **kwargs)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.battle_matters.battle_matters_main_reward_view.BattleMattersMainRewardView"
}

**Additional Topics:** Battle Logic, Equipment and Consumables, Progression and Economy

### gui.impl.lobby.battle_matters.battle_matters_main_reward_view.BattleMattersMainRewardView.onBack

- Type: method
- Evidence Levels: CONFIRMED
- Signature: ()

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.battle_matters.battle_matters_main_reward_view.BattleMattersMainRewardView"
}

**Additional Topics:** Battle Logic, Equipment and Consumables, Progression and Economy

### gui.impl.lobby.battle_matters.battle_matters_main_reward_view.BattleMattersMainRewardView.onClose

- Type: method
- Evidence Levels: CONFIRMED
- Signature: ()

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.battle_matters.battle_matters_main_reward_view.BattleMattersMainRewardView"
}

**Additional Topics:** Battle Logic, Equipment and Consumables, Progression and Economy

### gui.impl.lobby.battle_matters.battle_matters_main_reward_view.BattleMattersMainRewardView.onPreview

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, vehCDDict)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.battle_matters.battle_matters_main_reward_view.BattleMattersMainRewardView"
}

**Additional Topics:** Battle Logic, Equipment and Consumables, Progression and Economy

### gui.impl.lobby.battle_matters.battle_matters_main_reward_view.BattleMattersMainRewardView.onStateChanged

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.battle_matters.battle_matters_main_reward_view.BattleMattersMainRewardView"
}

**Additional Topics:** Battle Logic, Equipment and Consumables, Progression and Economy

### gui.impl.lobby.battle_matters.battle_matters_main_reward_view.BattleMattersMainRewardView.viewModel

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.impl.lobby.battle_matters.battle_matters_main_reward_view.BattleMattersMainRewardView"
}

**Additional Topics:** Battle Logic, Battle Modes and Scenarios, Equipment and Consumables, Progression and Economy

### gui.impl.lobby.battle_matters.battle_matters_main_reward_view.BattleMattersMainRewardViewModel

- Type: class
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "attribute_count": 12, 
  "attribute_names": [
    "_initialize", 
    "getVehicles", 
    "getVehiclesType", 
    "onBack", 
    "onClose", 
    "onPreview", 
    "onShowView", 
    "setVehicles"
  ], 
  "bases": [
    "frameworks.wulf.view.view_model.ViewModel"
  ]
}

**Additional Topics:** Battle Logic, Battle Modes and Scenarios, Equipment and Consumables, Progression and Economy

### gui.impl.lobby.battle_matters.battle_matters_main_reward_view.BattleMattersMainRewardViewModel._initialize

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.battle_matters.battle_matters_main_reward_view.BattleMattersMainRewardViewModel"
}

**Additional Topics:** Battle Logic, Battle Modes and Scenarios, Equipment and Consumables, Progression and Economy

### gui.impl.lobby.battle_matters.battle_matters_main_reward_view.BattleMattersMainRewardViewModel.getVehicles

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.battle_matters.battle_matters_main_reward_view.BattleMattersMainRewardViewModel"
}

**Additional Topics:** Battle Logic, Battle Modes and Scenarios, Equipment and Consumables, Progression and Economy

### gui.impl.lobby.battle_matters.battle_matters_main_reward_view.BattleMattersMainRewardViewModel.getVehiclesType

- Type: method
- Evidence Levels: CONFIRMED
- Signature: ()

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.battle_matters.battle_matters_main_reward_view.BattleMattersMainRewardViewModel"
}

**Additional Topics:** Battle Logic, Battle Modes and Scenarios, Equipment and Consumables, Progression and Economy

### gui.impl.lobby.battle_matters.battle_matters_main_reward_view.BattleMattersMainRewardViewModel.setVehicles

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, value)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.battle_matters.battle_matters_main_reward_view.BattleMattersMainRewardViewModel"
}

**Additional Topics:** Battle Logic, Battle Modes and Scenarios, Equipment and Consumables, Progression and Economy

### gui.impl.lobby.battle_matters.battle_matters_main_reward_view.BattleMattersVehiclesBonusUIPacker

- Type: class
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "attribute_count": 3, 
  "attribute_names": [
    "_packVehicleBonusModel"
  ], 
  "bases": [
    "gui.shared.missions.packers.bonus.VehiclesBonusUIPacker"
  ]
}

**Additional Topics:** Battle Logic, Equipment and Consumables, Progression and Economy, Vehicles

### gui.impl.lobby.battle_matters.battle_matters_main_reward_view.BattleMattersVehiclesBonusUIPacker._packVehicleBonusModel

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (cls, bonus, vehInfo, isRent, vehicle)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.battle_matters.battle_matters_main_reward_view.BattleMattersVehiclesBonusUIPacker"
}

**Additional Topics:** Battle Logic, Battle Modes and Scenarios, Equipment and Consumables, Progression and Economy

### gui.impl.lobby.battle_matters.battle_matters_main_reward_view.IBattleMattersController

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

**Additional Topics:** Battle Logic, Entities and Components, Equipment and Consumables, Progression and Economy

### gui.impl.lobby.battle_matters.battle_matters_main_reward_view.IBattleMattersController.fini

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.battle_matters.battle_matters_main_reward_view.IBattleMattersController"
}

**Additional Topics:** Battle Logic, Entities and Components, Equipment and Consumables, Progression and Economy

### gui.impl.lobby.battle_matters.battle_matters_main_reward_view.IBattleMattersController.getBattleMattersQuests

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.battle_matters.battle_matters_main_reward_view.IBattleMattersController"
}

**Additional Topics:** Battle Logic, Entities and Components, Equipment and Consumables, Missions and Objectives

### gui.impl.lobby.battle_matters.battle_matters_main_reward_view.IBattleMattersController.getCompensationBattleMattersQuests

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.battle_matters.battle_matters_main_reward_view.IBattleMattersController"
}

**Additional Topics:** Battle Logic, Entities and Components, Equipment and Consumables, Missions and Objectives

### gui.impl.lobby.battle_matters.battle_matters_main_reward_view.IBattleMattersController.getCompletedBattleMattersQuests

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.battle_matters.battle_matters_main_reward_view.IBattleMattersController"
}

**Additional Topics:** Battle Logic, Entities and Components, Equipment and Consumables, Missions and Objectives

### gui.impl.lobby.battle_matters.battle_matters_main_reward_view.IBattleMattersController.getCompletedBattleMattersQuestsCount

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.battle_matters.battle_matters_main_reward_view.IBattleMattersController"
}

**Additional Topics:** Battle Logic, Entities and Components, Equipment and Consumables, Missions and Objectives

### gui.impl.lobby.battle_matters.battle_matters_main_reward_view.IBattleMattersController.getCountBattleMattersQuests

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.battle_matters.battle_matters_main_reward_view.IBattleMattersController"
}

**Additional Topics:** Battle Logic, Entities and Components, Equipment and Consumables, Missions and Objectives

### gui.impl.lobby.battle_matters.battle_matters_main_reward_view.IBattleMattersController.getCurrentQuest

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.battle_matters.battle_matters_main_reward_view.IBattleMattersController"
}

**Additional Topics:** Battle Logic, Entities and Components, Equipment and Consumables, Missions and Objectives

### gui.impl.lobby.battle_matters.battle_matters_main_reward_view.IBattleMattersController.getDelayedRewardCurrencyToken

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.battle_matters.battle_matters_main_reward_view.IBattleMattersController"
}

**Additional Topics:** Progression and Economy, Battle Logic, Entities and Components, Equipment and Consumables

### gui.impl.lobby.battle_matters.battle_matters_main_reward_view.IBattleMattersController.getDelayedRewardToken

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.battle_matters.battle_matters_main_reward_view.IBattleMattersController"
}

**Additional Topics:** Battle Logic, Entities and Components, Equipment and Consumables, Progression and Economy

### gui.impl.lobby.battle_matters.battle_matters_main_reward_view.IBattleMattersController.getFinalQuest

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.battle_matters.battle_matters_main_reward_view.IBattleMattersController"
}

**Additional Topics:** Battle Logic, Entities and Components, Equipment and Consumables, Missions and Objectives

### gui.impl.lobby.battle_matters.battle_matters_main_reward_view.IBattleMattersController.getIntermediateQuests

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.battle_matters.battle_matters_main_reward_view.IBattleMattersController"
}

**Additional Topics:** Battle Logic, Entities and Components, Equipment and Consumables, Missions and Objectives

### gui.impl.lobby.battle_matters.battle_matters_main_reward_view.IBattleMattersController.getNotCompletedBattleMattersQuests

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.battle_matters.battle_matters_main_reward_view.IBattleMattersController"
}

**Additional Topics:** Battle Logic, Entities and Components, Equipment and Consumables, Missions and Objectives

### gui.impl.lobby.battle_matters.battle_matters_main_reward_view.IBattleMattersController.getQuestByIdx

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, questIdx)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.battle_matters.battle_matters_main_reward_view.IBattleMattersController"
}

**Additional Topics:** Battle Logic, Entities and Components, Equipment and Consumables, Missions and Objectives

### gui.impl.lobby.battle_matters.battle_matters_main_reward_view.IBattleMattersController.getQuestProgress

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, quest)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.battle_matters.battle_matters_main_reward_view.IBattleMattersController"
}

**Additional Topics:** Battle Logic, Entities and Components, Equipment and Consumables, Missions and Objectives

### gui.impl.lobby.battle_matters.battle_matters_main_reward_view.IBattleMattersController.getQuestsWithDelayedReward

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.battle_matters.battle_matters_main_reward_view.IBattleMattersController"
}

**Additional Topics:** Battle Logic, Entities and Components, Equipment and Consumables, Missions and Objectives

### gui.impl.lobby.battle_matters.battle_matters_main_reward_view.IBattleMattersController.getRegularBattleMattersQuests

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.battle_matters.battle_matters_main_reward_view.IBattleMattersController"
}

**Additional Topics:** Battle Logic, Entities and Components, Equipment and Consumables, Missions and Objectives

### gui.impl.lobby.battle_matters.battle_matters_main_reward_view.IBattleMattersController.getSelectedVehicle

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.battle_matters.battle_matters_main_reward_view.IBattleMattersController"
}

**Additional Topics:** Battle Logic, Entities and Components, Equipment and Consumables, Progression and Economy

### gui.impl.lobby.battle_matters.battle_matters_main_reward_view.IBattleMattersController.hasAccessToken

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.battle_matters.battle_matters_main_reward_view.IBattleMattersController"
}

**Additional Topics:** Battle Logic, Entities and Components, Equipment and Consumables, Progression and Economy

### gui.impl.lobby.battle_matters.battle_matters_main_reward_view.IBattleMattersController.hasDelayedRewards

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.battle_matters.battle_matters_main_reward_view.IBattleMattersController"
}

**Additional Topics:** Battle Logic, Entities and Components, Equipment and Consumables, Progression and Economy

### gui.impl.lobby.battle_matters.battle_matters_main_reward_view.IBattleMattersController.hasDelayedRewardsInQuest

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, quest)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.battle_matters.battle_matters_main_reward_view.IBattleMattersController"
}

**Additional Topics:** Battle Logic, Entities and Components, Equipment and Consumables, Missions and Objectives

### gui.impl.lobby.battle_matters.battle_matters_main_reward_view.IBattleMattersController.hasLinkedIntermediateQuest

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, quest)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.battle_matters.battle_matters_main_reward_view.IBattleMattersController"
}

**Additional Topics:** Battle Logic, Entities and Components, Equipment and Consumables, Missions and Objectives

### gui.impl.lobby.battle_matters.battle_matters_main_reward_view.IBattleMattersController.init

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.battle_matters.battle_matters_main_reward_view.IBattleMattersController"
}

**Additional Topics:** Battle Logic, Entities and Components, Equipment and Consumables, Progression and Economy

### gui.impl.lobby.battle_matters.battle_matters_main_reward_view.IBattleMattersController.isActive

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.battle_matters.battle_matters_main_reward_view.IBattleMattersController"
}

**Additional Topics:** Battle Logic, Entities and Components, Equipment and Consumables, Progression and Economy

### gui.impl.lobby.battle_matters.battle_matters_main_reward_view.IBattleMattersController.isBattleMattersQuest

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (quest)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.battle_matters.battle_matters_main_reward_view.IBattleMattersController"
}

**Additional Topics:** Battle Logic, Entities and Components, Equipment and Consumables, Missions and Objectives

### gui.impl.lobby.battle_matters.battle_matters_main_reward_view.IBattleMattersController.isBattleMattersQuestID

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (questID)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.battle_matters.battle_matters_main_reward_view.IBattleMattersController"
}

**Additional Topics:** Battle Logic, Entities and Components, Equipment and Consumables, Missions and Objectives

### gui.impl.lobby.battle_matters.battle_matters_main_reward_view.IBattleMattersController.isCompensationBattleMattersQuest

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (quest)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.battle_matters.battle_matters_main_reward_view.IBattleMattersController"
}

**Additional Topics:** Battle Logic, Entities and Components, Equipment and Consumables, Missions and Objectives

### gui.impl.lobby.battle_matters.battle_matters_main_reward_view.IBattleMattersController.isCompensationBattleMattersQuestID

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (questID)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.battle_matters.battle_matters_main_reward_view.IBattleMattersController"
}

**Additional Topics:** Battle Logic, Entities and Components, Equipment and Consumables, Missions and Objectives

### gui.impl.lobby.battle_matters.battle_matters_main_reward_view.IBattleMattersController.isEnabled

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.battle_matters.battle_matters_main_reward_view.IBattleMattersController"
}

**Additional Topics:** Battle Logic, Entities and Components, Equipment and Consumables, Progression and Economy

### gui.impl.lobby.battle_matters.battle_matters_main_reward_view.IBattleMattersController.isFinalQuest

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, quest)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.battle_matters.battle_matters_main_reward_view.IBattleMattersController"
}

**Additional Topics:** Battle Logic, Entities and Components, Equipment and Consumables, Missions and Objectives

### gui.impl.lobby.battle_matters.battle_matters_main_reward_view.IBattleMattersController.isFinished

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.battle_matters.battle_matters_main_reward_view.IBattleMattersController"
}

**Additional Topics:** Battle Logic, Entities and Components, Equipment and Consumables, Progression and Economy

### gui.impl.lobby.battle_matters.battle_matters_main_reward_view.IBattleMattersController.isIntermediateBattleMattersQuest

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (quest)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.battle_matters.battle_matters_main_reward_view.IBattleMattersController"
}

**Additional Topics:** Battle Logic, Entities and Components, Equipment and Consumables, Missions and Objectives

### gui.impl.lobby.battle_matters.battle_matters_main_reward_view.IBattleMattersController.isIntermediateBattleMattersQuestID

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (questID)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.battle_matters.battle_matters_main_reward_view.IBattleMattersController"
}

**Additional Topics:** Battle Logic, Entities and Components, Equipment and Consumables, Missions and Objectives

### gui.impl.lobby.battle_matters.battle_matters_main_reward_view.IBattleMattersController.isPaused

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.battle_matters.battle_matters_main_reward_view.IBattleMattersController"
}

**Additional Topics:** Battle Logic, Entities and Components, Equipment and Consumables, Progression and Economy

### gui.impl.lobby.battle_matters.battle_matters_main_reward_view.IBattleMattersController.isRegularBattleMattersQuest

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (quest)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.battle_matters.battle_matters_main_reward_view.IBattleMattersController"
}

**Additional Topics:** Battle Logic, Entities and Components, Equipment and Consumables, Missions and Objectives

### gui.impl.lobby.battle_matters.battle_matters_main_reward_view.IBattleMattersController.isRegularBattleMattersQuestID

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (questID)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.battle_matters.battle_matters_main_reward_view.IBattleMattersController"
}

**Additional Topics:** Battle Logic, Entities and Components, Equipment and Consumables, Missions and Objectives

### gui.impl.lobby.battle_matters.battle_matters_main_reward_view.IBattleMattersController.progressWatcher

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.impl.lobby.battle_matters.battle_matters_main_reward_view.IBattleMattersController"
}

**Additional Topics:** Battle Logic, Entities and Components, Equipment and Consumables, Progression and Economy

### gui.impl.lobby.battle_matters.battle_matters_main_reward_view.IBattleMattersController.showAwardView

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.battle_matters.battle_matters_main_reward_view.IBattleMattersController"
}

**Additional Topics:** Battle Logic, Entities and Components, Equipment and Consumables, Progression and Economy

### gui.impl.lobby.battle_matters.battle_matters_main_reward_view.IEventsCache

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

**Additional Topics:** Battle Logic, Equipment and Consumables, Events and Handlers, Progression and Economy

### gui.impl.lobby.battle_matters.battle_matters_main_reward_view.IEventsCache.clear

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.battle_matters.battle_matters_main_reward_view.IEventsCache"
}

**Additional Topics:** Battle Logic, Equipment and Consumables, Events and Handlers, Progression and Economy

### gui.impl.lobby.battle_matters.battle_matters_main_reward_view.IEventsCache.dailyQuests

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.impl.lobby.battle_matters.battle_matters_main_reward_view.IEventsCache"
}

**Additional Topics:** Battle Logic, Equipment and Consumables, Events and Handlers, Missions and Objectives

### gui.impl.lobby.battle_matters.battle_matters_main_reward_view.IEventsCache.fini

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.battle_matters.battle_matters_main_reward_view.IEventsCache"
}

**Additional Topics:** Battle Logic, Equipment and Consumables, Events and Handlers, Progression and Economy

### gui.impl.lobby.battle_matters.battle_matters_main_reward_view.IEventsCache.getActionEntities

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.battle_matters.battle_matters_main_reward_view.IEventsCache"
}

**Additional Topics:** Battle Logic, Equipment and Consumables, Events and Handlers, Progression and Economy

### gui.impl.lobby.battle_matters.battle_matters_main_reward_view.IEventsCache.getActions

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.battle_matters.battle_matters_main_reward_view.IEventsCache"
}

**Additional Topics:** Battle Logic, Equipment and Consumables, Events and Handlers, Progression and Economy

### gui.impl.lobby.battle_matters.battle_matters_main_reward_view.IEventsCache.getActiveQuests

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.battle_matters.battle_matters_main_reward_view.IEventsCache"
}

**Additional Topics:** Battle Logic, Equipment and Consumables, Events and Handlers, Missions and Objectives

### gui.impl.lobby.battle_matters.battle_matters_main_reward_view.IEventsCache.getAdvisableQuests

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.battle_matters.battle_matters_main_reward_view.IEventsCache"
}

**Additional Topics:** Battle Logic, Equipment and Consumables, Events and Handlers, Missions and Objectives

### gui.impl.lobby.battle_matters.battle_matters_main_reward_view.IEventsCache.getAffectedAction

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, item)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.battle_matters.battle_matters_main_reward_view.IEventsCache"
}

**Additional Topics:** Battle Logic, Equipment and Consumables, Events and Handlers, Progression and Economy

### gui.impl.lobby.battle_matters.battle_matters_main_reward_view.IEventsCache.getAllEvents

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.battle_matters.battle_matters_main_reward_view.IEventsCache"
}

**Additional Topics:** Battle Logic, Equipment and Consumables, Events and Handlers, Progression and Economy

### gui.impl.lobby.battle_matters.battle_matters_main_reward_view.IEventsCache.getAllQuests

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.battle_matters.battle_matters_main_reward_view.IEventsCache"
}

**Additional Topics:** Battle Logic, Equipment and Consumables, Events and Handlers, Missions and Objectives

### gui.impl.lobby.battle_matters.battle_matters_main_reward_view.IEventsCache.getAnnouncedActions

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.battle_matters.battle_matters_main_reward_view.IEventsCache"
}

**Additional Topics:** Battle Logic, Equipment and Consumables, Events and Handlers, Progression and Economy

### gui.impl.lobby.battle_matters.battle_matters_main_reward_view.IEventsCache.getBalancedSquadBounds

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.battle_matters.battle_matters_main_reward_view.IEventsCache"
}

**Additional Topics:** Battle Logic, Equipment and Consumables, Events and Handlers, Progression and Economy

### gui.impl.lobby.battle_matters.battle_matters_main_reward_view.IEventsCache.getBattleQuests

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.battle_matters.battle_matters_main_reward_view.IEventsCache"
}

**Additional Topics:** Battle Logic, Equipment and Consumables, Events and Handlers, Missions and Objectives

### gui.impl.lobby.battle_matters.battle_matters_main_reward_view.IEventsCache.getBoosterAction

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.battle_matters.battle_matters_main_reward_view.IEventsCache"
}

**Additional Topics:** Equipment and Consumables, Battle Logic, Events and Handlers, Progression and Economy

### gui.impl.lobby.battle_matters.battle_matters_main_reward_view.IEventsCache.getCompensation

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, tokenID)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.battle_matters.battle_matters_main_reward_view.IEventsCache"
}

**Additional Topics:** Battle Logic, Equipment and Consumables, Events and Handlers, Progression and Economy

### gui.impl.lobby.battle_matters.battle_matters_main_reward_view.IEventsCache.getCurrentEvents

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.battle_matters.battle_matters_main_reward_view.IEventsCache"
}

**Additional Topics:** Battle Logic, Equipment and Consumables, Events and Handlers, Progression and Economy

### gui.impl.lobby.battle_matters.battle_matters_main_reward_view.IEventsCache.getDailyEpicQuest

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.battle_matters.battle_matters_main_reward_view.IEventsCache"
}

**Additional Topics:** Battle Logic, Equipment and Consumables, Events and Handlers, Missions and Objectives

### gui.impl.lobby.battle_matters.battle_matters_main_reward_view.IEventsCache.getDailyQuests

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.battle_matters.battle_matters_main_reward_view.IEventsCache"
}

**Additional Topics:** Battle Logic, Equipment and Consumables, Events and Handlers, Missions and Objectives

### gui.impl.lobby.battle_matters.battle_matters_main_reward_view.IEventsCache.getEconomicsAction

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, name)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.battle_matters.battle_matters_main_reward_view.IEventsCache"
}

**Additional Topics:** Battle Logic, Equipment and Consumables, Events and Handlers, Progression and Economy

### gui.impl.lobby.battle_matters.battle_matters_main_reward_view.IEventsCache.getEvents

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.battle_matters.battle_matters_main_reward_view.IEventsCache"
}

**Additional Topics:** Battle Logic, Equipment and Consumables, Events and Handlers, Progression and Economy

### gui.impl.lobby.battle_matters.battle_matters_main_reward_view.IEventsCache.getFutureEvents

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.battle_matters.battle_matters_main_reward_view.IEventsCache"
}

**Additional Topics:** Battle Logic, Equipment and Consumables, Events and Handlers, Progression and Economy

### gui.impl.lobby.battle_matters.battle_matters_main_reward_view.IEventsCache.getGroups

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.battle_matters.battle_matters_main_reward_view.IEventsCache"
}

**Additional Topics:** Battle Logic, Equipment and Consumables, Events and Handlers, Progression and Economy

### gui.impl.lobby.battle_matters.battle_matters_main_reward_view.IEventsCache.getHiddenQuests

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.battle_matters.battle_matters_main_reward_view.IEventsCache"
}

**Additional Topics:** Battle Logic, Equipment and Consumables, Events and Handlers, Missions and Objectives

### gui.impl.lobby.battle_matters.battle_matters_main_reward_view.IEventsCache.getItemAction

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.battle_matters.battle_matters_main_reward_view.IEventsCache"
}

**Additional Topics:** Battle Logic, Equipment and Consumables, Events and Handlers, Progression and Economy

### gui.impl.lobby.battle_matters.battle_matters_main_reward_view.IEventsCache.getLobbyHeaderTabCounter

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.battle_matters.battle_matters_main_reward_view.IEventsCache"
}

**Additional Topics:** Statistics and Analytics, Battle Logic, Equipment and Consumables, Events and Handlers

### gui.impl.lobby.battle_matters.battle_matters_main_reward_view.IEventsCache.getLockedPersonalMissions

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.battle_matters.battle_matters_main_reward_view.IEventsCache"
}

**Additional Topics:** Missions and Objectives, Battle Logic, Equipment and Consumables, Events and Handlers

### gui.impl.lobby.battle_matters.battle_matters_main_reward_view.IEventsCache.getLockedQuestTypes

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, branch)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.battle_matters.battle_matters_main_reward_view.IEventsCache"
}

**Additional Topics:** Battle Logic, Equipment and Consumables, Events and Handlers, Missions and Objectives

### gui.impl.lobby.battle_matters.battle_matters_main_reward_view.IEventsCache.getMotiveQuests

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.battle_matters.battle_matters_main_reward_view.IEventsCache"
}

**Additional Topics:** Battle Logic, Equipment and Consumables, Events and Handlers, Missions and Objectives

### gui.impl.lobby.battle_matters.battle_matters_main_reward_view.IEventsCache.getPersonalMissions

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.battle_matters.battle_matters_main_reward_view.IEventsCache"
}

**Additional Topics:** Missions and Objectives, Battle Logic, Equipment and Consumables, Events and Handlers

### gui.impl.lobby.battle_matters.battle_matters_main_reward_view.IEventsCache.getPremiumQuests

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.battle_matters.battle_matters_main_reward_view.IEventsCache"
}

**Additional Topics:** Battle Logic, Equipment and Consumables, Events and Handlers, Missions and Objectives

### gui.impl.lobby.battle_matters.battle_matters_main_reward_view.IEventsCache.getProgressiveReward

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.battle_matters.battle_matters_main_reward_view.IEventsCache"
}

**Additional Topics:** Battle Logic, Equipment and Consumables, Events and Handlers, Progression and Economy

### gui.impl.lobby.battle_matters.battle_matters_main_reward_view.IEventsCache.getQuestByID

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, qID)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.battle_matters.battle_matters_main_reward_view.IEventsCache"
}

**Additional Topics:** Battle Logic, Equipment and Consumables, Events and Handlers, Missions and Objectives

### gui.impl.lobby.battle_matters.battle_matters_main_reward_view.IEventsCache.getQuests

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.battle_matters.battle_matters_main_reward_view.IEventsCache"
}

**Additional Topics:** Battle Logic, Equipment and Consumables, Events and Handlers, Missions and Objectives

### gui.impl.lobby.battle_matters.battle_matters_main_reward_view.IEventsCache.getQuestsByIDs

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, qIDs)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.battle_matters.battle_matters_main_reward_view.IEventsCache"
}

**Additional Topics:** Battle Logic, Equipment and Consumables, Events and Handlers, Missions and Objectives

### gui.impl.lobby.battle_matters.battle_matters_main_reward_view.IEventsCache.getQuestsByTokenBonus

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, token)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.battle_matters.battle_matters_main_reward_view.IEventsCache"
}

**Additional Topics:** Battle Logic, Equipment and Consumables, Events and Handlers, Missions and Objectives

### gui.impl.lobby.battle_matters.battle_matters_main_reward_view.IEventsCache.getQuestsByTokenRequirement

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, token)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.battle_matters.battle_matters_main_reward_view.IEventsCache"
}

**Additional Topics:** Battle Logic, Equipment and Consumables, Events and Handlers, Missions and Objectives

### gui.impl.lobby.battle_matters.battle_matters_main_reward_view.IEventsCache.getQuestsDossierBonuses

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.battle_matters.battle_matters_main_reward_view.IEventsCache"
}

**Additional Topics:** Battle Logic, Equipment and Consumables, Events and Handlers, Missions and Objectives

### gui.impl.lobby.battle_matters.battle_matters_main_reward_view.IEventsCache.getRankedQuests

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.battle_matters.battle_matters_main_reward_view.IEventsCache"
}

**Additional Topics:** Battle Logic, Battle Modes and Scenarios, Equipment and Consumables, Events and Handlers

### gui.impl.lobby.battle_matters.battle_matters_main_reward_view.IEventsCache.getRentAction

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, item, rentPackage)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.battle_matters.battle_matters_main_reward_view.IEventsCache"
}

**Additional Topics:** Battle Logic, Equipment and Consumables, Events and Handlers, Progression and Economy

### gui.impl.lobby.battle_matters.battle_matters_main_reward_view.IEventsCache.getSquadBonusLevelDistance

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.battle_matters.battle_matters_main_reward_view.IEventsCache"
}

**Additional Topics:** Battle Logic, Equipment and Consumables, Events and Handlers, Progression and Economy

### gui.impl.lobby.battle_matters.battle_matters_main_reward_view.IEventsCache.getSquadPenaltyLevelDistance

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.battle_matters.battle_matters_main_reward_view.IEventsCache"
}

**Additional Topics:** Battle Logic, Equipment and Consumables, Events and Handlers, Progression and Economy

### gui.impl.lobby.battle_matters.battle_matters_main_reward_view.IEventsCache.getSquadXPFactor

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.battle_matters.battle_matters_main_reward_view.IEventsCache"
}

**Additional Topics:** Battle Logic, Equipment and Consumables, Events and Handlers, Progression and Economy

### gui.impl.lobby.battle_matters.battle_matters_main_reward_view.IEventsCache.getSquadZeroBonuses

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.battle_matters.battle_matters_main_reward_view.IEventsCache"
}

**Additional Topics:** Battle Logic, Equipment and Consumables, Events and Handlers, Progression and Economy

### gui.impl.lobby.battle_matters.battle_matters_main_reward_view.IEventsCache.getUngroupedBasicQuestByID

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, qID)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.battle_matters.battle_matters_main_reward_view.IEventsCache"
}

**Additional Topics:** Battle Logic, Equipment and Consumables, Events and Handlers, Missions and Objectives

### gui.impl.lobby.battle_matters.battle_matters_main_reward_view.IEventsCache.getWeeklyQuests

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.battle_matters.battle_matters_main_reward_view.IEventsCache"
}

**Additional Topics:** Battle Logic, Equipment and Consumables, Events and Handlers, Missions and Objectives

### gui.impl.lobby.battle_matters.battle_matters_main_reward_view.IEventsCache.hasQuestDelayedRewards

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, questID)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.battle_matters.battle_matters_main_reward_view.IEventsCache"
}

**Additional Topics:** Battle Logic, Equipment and Consumables, Events and Handlers, Missions and Objectives

### gui.impl.lobby.battle_matters.battle_matters_main_reward_view.IEventsCache.init

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.battle_matters.battle_matters_main_reward_view.IEventsCache"
}

**Additional Topics:** Battle Logic, Equipment and Consumables, Events and Handlers, Progression and Economy

### gui.impl.lobby.battle_matters.battle_matters_main_reward_view.IEventsCache.isBalancedSquadEnabled

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.battle_matters.battle_matters_main_reward_view.IEventsCache"
}

**Additional Topics:** Battle Logic, Equipment and Consumables, Events and Handlers, Progression and Economy

### gui.impl.lobby.battle_matters.battle_matters_main_reward_view.IEventsCache.isSquadXpFactorsEnabled

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.battle_matters.battle_matters_main_reward_view.IEventsCache"
}

**Additional Topics:** Battle Logic, Equipment and Consumables, Events and Handlers, Progression and Economy

### gui.impl.lobby.battle_matters.battle_matters_main_reward_view.IEventsCache.isStarted

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.impl.lobby.battle_matters.battle_matters_main_reward_view.IEventsCache"
}

**Additional Topics:** Battle Logic, Equipment and Consumables, Events and Handlers, Progression and Economy

### gui.impl.lobby.battle_matters.battle_matters_main_reward_view.IEventsCache.prefetcher

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.impl.lobby.battle_matters.battle_matters_main_reward_view.IEventsCache"
}

**Additional Topics:** Battle Logic, Equipment and Consumables, Events and Handlers, Progression and Economy

### gui.impl.lobby.battle_matters.battle_matters_main_reward_view.IEventsCache.questsProgress

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.impl.lobby.battle_matters.battle_matters_main_reward_view.IEventsCache"
}

**Additional Topics:** Battle Logic, Equipment and Consumables, Events and Handlers, Missions and Objectives

### gui.impl.lobby.battle_matters.battle_matters_main_reward_view.IEventsCache.start

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.battle_matters.battle_matters_main_reward_view.IEventsCache"
}

**Additional Topics:** Battle Logic, Equipment and Consumables, Events and Handlers, Progression and Economy

### gui.impl.lobby.battle_matters.battle_matters_main_reward_view.IEventsCache.stop

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.battle_matters.battle_matters_main_reward_view.IEventsCache"
}

**Additional Topics:** Battle Logic, Equipment and Consumables, Events and Handlers, Progression and Economy

### gui.impl.lobby.battle_matters.battle_matters_main_reward_view.IEventsCache.update

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.battle_matters.battle_matters_main_reward_view.IEventsCache"
}

**Additional Topics:** Battle Logic, Equipment and Consumables, Events and Handlers, Progression and Economy

### gui.impl.lobby.battle_matters.battle_matters_main_reward_view.IEventsCache.waitForSync

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.impl.lobby.battle_matters.battle_matters_main_reward_view.IEventsCache"
}

**Additional Topics:** Battle Logic, Client-Server Communication, Equipment and Consumables, Events and Handlers

### gui.impl.lobby.battle_matters.battle_matters_main_reward_view.R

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

**Additional Topics:** XML and Game Configuration, Battle Logic, Equipment and Consumables, Progression and Economy

### gui.impl.lobby.battle_matters.battle_matters_main_reward_view.VehiclesBonus

- Type: class
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "attribute_count": 27, 
  "attribute_names": [
    "VEHICLES_BONUS", 
    "_VehiclesBonus__getCommonAwardsVOs", 
    "_VehiclesBonus__getVehicleVO", 
    "_getWrappedBonusList", 
    "checkIsCompensatedVehicle", 
    "compensation", 
    "format", 
    "formatValue", 
    "formattedList", 
    "getIcon", 
    "getIconLabel", 
    "getRentBattles", 
    "getRentCycle", 
    "getRentDays", 
    "getRentInfo", 
    "getRentSeason", 
    "getRentWins", 
    "getTmanRoleLevel", 
    "getTooltipIcon", 
    "getVehicles", 
    "getVehiclesCrewBonuses", 
    "isNonZeroCompensation", 
    "isRentVehicle", 
    "wrapToItemsPack"
  ], 
  "bases": [
    "gui.server_events.bonuses.SimpleBonus"
  ]
}

**Additional Topics:** Battle Logic, Equipment and Consumables, Progression and Economy, Vehicles

### gui.impl.lobby.battle_matters.battle_matters_main_reward_view.VehiclesBonus._VehiclesBonus__getCommonAwardsVOs

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.battle_matters.battle_matters_main_reward_view.VehiclesBonus"
}

**Additional Topics:** Battle Logic, Equipment and Consumables, Progression and Economy, Vehicles

### gui.impl.lobby.battle_matters.battle_matters_main_reward_view.VehiclesBonus._VehiclesBonus__getVehicleVO

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, vehicle, vehicleInfo, iconGetter)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.battle_matters.battle_matters_main_reward_view.VehiclesBonus"
}

**Additional Topics:** Battle Logic, Equipment and Consumables, Progression and Economy, Vehicles

### gui.impl.lobby.battle_matters.battle_matters_main_reward_view.VehiclesBonus._getWrappedBonusList

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.battle_matters.battle_matters_main_reward_view.VehiclesBonus"
}

**Additional Topics:** Battle Logic, Equipment and Consumables, Progression and Economy, Vehicles

### gui.impl.lobby.battle_matters.battle_matters_main_reward_view.VehiclesBonus.checkIsCompensatedVehicle

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, vehicle)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.battle_matters.battle_matters_main_reward_view.VehiclesBonus"
}

**Additional Topics:** Battle Logic, Equipment and Consumables, Progression and Economy, Vehicles

### gui.impl.lobby.battle_matters.battle_matters_main_reward_view.VehiclesBonus.compensation

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, vehicle, bonus)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.battle_matters.battle_matters_main_reward_view.VehiclesBonus"
}

**Additional Topics:** Battle Logic, Equipment and Consumables, Progression and Economy, Vehicles

### gui.impl.lobby.battle_matters.battle_matters_main_reward_view.VehiclesBonus.format

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.battle_matters.battle_matters_main_reward_view.VehiclesBonus"
}

**Additional Topics:** Battle Logic, Equipment and Consumables, Progression and Economy, Vehicles

### gui.impl.lobby.battle_matters.battle_matters_main_reward_view.VehiclesBonus.formatValue

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.battle_matters.battle_matters_main_reward_view.VehiclesBonus"
}

**Additional Topics:** Battle Logic, Equipment and Consumables, Progression and Economy, Vehicles

### gui.impl.lobby.battle_matters.battle_matters_main_reward_view.VehiclesBonus.formattedList

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.battle_matters.battle_matters_main_reward_view.VehiclesBonus"
}

**Additional Topics:** Battle Logic, Equipment and Consumables, Progression and Economy, Vehicles

### gui.impl.lobby.battle_matters.battle_matters_main_reward_view.VehiclesBonus.getIcon

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.battle_matters.battle_matters_main_reward_view.VehiclesBonus"
}

**Additional Topics:** Battle Logic, Equipment and Consumables, Progression and Economy, Vehicles

### gui.impl.lobby.battle_matters.battle_matters_main_reward_view.VehiclesBonus.getIconLabel

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.battle_matters.battle_matters_main_reward_view.VehiclesBonus"
}

**Additional Topics:** Battle Logic, Equipment and Consumables, Progression and Economy, Vehicles

### gui.impl.lobby.battle_matters.battle_matters_main_reward_view.VehiclesBonus.getRentBattles

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (vehInfo)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.battle_matters.battle_matters_main_reward_view.VehiclesBonus"
}

**Additional Topics:** Battle Logic, Equipment and Consumables, Progression and Economy, Vehicles

### gui.impl.lobby.battle_matters.battle_matters_main_reward_view.VehiclesBonus.getRentCycle

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (vehInfo)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.battle_matters.battle_matters_main_reward_view.VehiclesBonus"
}

**Additional Topics:** Battle Logic, Equipment and Consumables, Progression and Economy, Vehicles

### gui.impl.lobby.battle_matters.battle_matters_main_reward_view.VehiclesBonus.getRentDays

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (vehInfo)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.battle_matters.battle_matters_main_reward_view.VehiclesBonus"
}

**Additional Topics:** Battle Logic, Equipment and Consumables, Progression and Economy, Vehicles

### gui.impl.lobby.battle_matters.battle_matters_main_reward_view.VehiclesBonus.getRentInfo

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, vehInfo)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.battle_matters.battle_matters_main_reward_view.VehiclesBonus"
}

**Additional Topics:** Battle Logic, Equipment and Consumables, Progression and Economy, Vehicles

### gui.impl.lobby.battle_matters.battle_matters_main_reward_view.VehiclesBonus.getRentSeason

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (vehInfo)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.battle_matters.battle_matters_main_reward_view.VehiclesBonus"
}

**Additional Topics:** Battle Logic, Equipment and Consumables, Progression and Economy, Vehicles

### gui.impl.lobby.battle_matters.battle_matters_main_reward_view.VehiclesBonus.getRentWins

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (vehInfo)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.battle_matters.battle_matters_main_reward_view.VehiclesBonus"
}

**Additional Topics:** Battle Logic, Equipment and Consumables, Progression and Economy, Vehicles

### gui.impl.lobby.battle_matters.battle_matters_main_reward_view.VehiclesBonus.getTmanRoleLevel

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (cls, vehInfo)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.battle_matters.battle_matters_main_reward_view.VehiclesBonus"
}

**Additional Topics:** Battle Logic, Equipment and Consumables, Progression and Economy, Vehicles

### gui.impl.lobby.battle_matters.battle_matters_main_reward_view.VehiclesBonus.getTooltipIcon

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.battle_matters.battle_matters_main_reward_view.VehiclesBonus"
}

**Additional Topics:** Battle Logic, Equipment and Consumables, Progression and Economy, Vehicles

### gui.impl.lobby.battle_matters.battle_matters_main_reward_view.VehiclesBonus.getVehicles

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.battle_matters.battle_matters_main_reward_view.VehiclesBonus"
}

**Additional Topics:** Battle Logic, Equipment and Consumables, Progression and Economy, Vehicles

### gui.impl.lobby.battle_matters.battle_matters_main_reward_view.VehiclesBonus.getVehiclesCrewBonuses

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.battle_matters.battle_matters_main_reward_view.VehiclesBonus"
}

**Additional Topics:** Battle Logic, Crew and Skills, Equipment and Consumables, Progression and Economy

### gui.impl.lobby.battle_matters.battle_matters_main_reward_view.VehiclesBonus.isNonZeroCompensation

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (cls, vehInfo)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.battle_matters.battle_matters_main_reward_view.VehiclesBonus"
}

**Additional Topics:** Battle Logic, Equipment and Consumables, Progression and Economy, Vehicles

### gui.impl.lobby.battle_matters.battle_matters_main_reward_view.VehiclesBonus.isRentVehicle

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, vehInfo)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.battle_matters.battle_matters_main_reward_view.VehiclesBonus"
}

**Additional Topics:** Battle Logic, Equipment and Consumables, Progression and Economy, Vehicles

### gui.impl.lobby.battle_matters.battle_matters_main_reward_view.VehiclesBonus.wrapToItemsPack

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.battle_matters.battle_matters_main_reward_view.VehiclesBonus"
}

**Additional Topics:** Battle Logic, Equipment and Consumables, Progression and Economy, Vehicles

### gui.impl.lobby.battle_matters.battle_matters_main_reward_view.ViewFlags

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

**Additional Topics:** Battle Logic, Equipment and Consumables, Progression and Economy

### gui.impl.lobby.battle_matters.battle_matters_main_reward_view.ViewFlags.getViewType

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (cls, flags)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.battle_matters.battle_matters_main_reward_view.ViewFlags"
}

**Additional Topics:** Battle Logic, Equipment and Consumables, Progression and Economy

### gui.impl.lobby.battle_matters.battle_matters_main_reward_view.ViewImpl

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

**Additional Topics:** Battle Logic, Equipment and Consumables, Progression and Economy

### gui.impl.lobby.battle_matters.battle_matters_main_reward_view.ViewImpl._ViewImpl__createAdvancedTooltipContentWindow

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, event, parentWindow)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.battle_matters.battle_matters_main_reward_view.ViewImpl"
}

### gui.impl.lobby.battle_matters.battle_matters_main_reward_view.ViewImpl._ViewImpl__createBackportPopOverContent

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, event)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.battle_matters.battle_matters_main_reward_view.ViewImpl"
}

**Additional Topics:** Battle Logic, Equipment and Consumables, Progression and Economy

### gui.impl.lobby.battle_matters.battle_matters_main_reward_view.ViewImpl._ViewImpl__createSpecialTooltipContentWindow

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, event, parentWindow)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.battle_matters.battle_matters_main_reward_view.ViewImpl"
}

### gui.impl.lobby.battle_matters.battle_matters_main_reward_view.ViewImpl._finalize

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.battle_matters.battle_matters_main_reward_view.ViewImpl"
}

**Additional Topics:** Battle Logic, Equipment and Consumables, Progression and Economy

### gui.impl.lobby.battle_matters.battle_matters_main_reward_view.ViewImpl._getPopOverLayer

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.battle_matters.battle_matters_main_reward_view.ViewImpl"
}

**Additional Topics:** Battle Logic, Equipment and Consumables, Progression and Economy

### gui.impl.lobby.battle_matters.battle_matters_main_reward_view.ViewImpl._onLoading

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, *args, **kwargs)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.battle_matters.battle_matters_main_reward_view.ViewImpl"
}

**Additional Topics:** Battle Logic, Equipment and Consumables, Progression and Economy

### gui.impl.lobby.battle_matters.battle_matters_main_reward_view.ViewImpl.createContextMenu

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, event)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.battle_matters.battle_matters_main_reward_view.ViewImpl"
}

**Additional Topics:** Battle Logic, Equipment and Consumables, Localization and Text, Progression and Economy

### gui.impl.lobby.battle_matters.battle_matters_main_reward_view.ViewImpl.createContextMenuContent

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, event)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.battle_matters.battle_matters_main_reward_view.ViewImpl"
}

**Additional Topics:** Battle Logic, Equipment and Consumables, Localization and Text, Progression and Economy

### gui.impl.lobby.battle_matters.battle_matters_main_reward_view.ViewImpl.createPopOver

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, event)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.battle_matters.battle_matters_main_reward_view.ViewImpl"
}

**Additional Topics:** Battle Logic, Equipment and Consumables, Progression and Economy

### gui.impl.lobby.battle_matters.battle_matters_main_reward_view.ViewImpl.createPopOverContent

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, event)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.battle_matters.battle_matters_main_reward_view.ViewImpl"
}

**Additional Topics:** Battle Logic, Equipment and Consumables, Progression and Economy

### gui.impl.lobby.battle_matters.battle_matters_main_reward_view.ViewImpl.createToolTip

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, event)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.battle_matters.battle_matters_main_reward_view.ViewImpl"
}

**Additional Topics:** Battle Logic, Equipment and Consumables, Progression and Economy

### gui.impl.lobby.battle_matters.battle_matters_main_reward_view.ViewImpl.createToolTipContent

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, event, contentID)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.battle_matters.battle_matters_main_reward_view.ViewImpl"
}

**Additional Topics:** Battle Logic, Equipment and Consumables, Progression and Economy

### gui.impl.lobby.battle_matters.battle_matters_main_reward_view.ViewImpl.prepareBackportPopOverArgs

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, args)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.battle_matters.battle_matters_main_reward_view.ViewImpl"
}

**Additional Topics:** Battle Logic, Equipment and Consumables, Progression and Economy

### gui.impl.lobby.battle_matters.battle_matters_main_reward_view.ViewImpl.prepareBackportTooltipArgs

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, args)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.battle_matters.battle_matters_main_reward_view.ViewImpl"
}

**Additional Topics:** Battle Logic, Equipment and Consumables, Progression and Economy

### gui.impl.lobby.battle_matters.battle_matters_main_reward_view.ViewSettings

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

**Additional Topics:** Battle Logic, Equipment and Consumables, Progression and Economy, Resources and Configuration

### gui.impl.lobby.battle_matters.battle_matters_main_reward_view.ViewSettings.clear

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.battle_matters.battle_matters_main_reward_view.ViewSettings"
}

**Additional Topics:** Battle Logic, Equipment and Consumables, Progression and Economy, Resources and Configuration

### gui.impl.lobby.battle_matters.battle_matters_main_reward_view.ViewSettings.flags

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": true, 
  "owner_class": "gui.impl.lobby.battle_matters.battle_matters_main_reward_view.ViewSettings"
}

**Additional Topics:** Battle Logic, Equipment and Consumables, Progression and Economy, Resources and Configuration

### gui.impl.lobby.battle_matters.battle_matters_main_reward_view.ViewSettings.layoutID

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": true, 
  "owner_class": "gui.impl.lobby.battle_matters.battle_matters_main_reward_view.ViewSettings"
}

**Additional Topics:** Battle Logic, Equipment and Consumables, Progression and Economy, Resources and Configuration

### gui.impl.lobby.battle_matters.battle_matters_main_reward_view.ViewSettings.model

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": true, 
  "owner_class": "gui.impl.lobby.battle_matters.battle_matters_main_reward_view.ViewSettings"
}

**Additional Topics:** Battle Logic, Battle Modes and Scenarios, Equipment and Consumables, Progression and Economy

### gui.impl.lobby.battle_matters.battle_matters_main_reward_view.ViewSettings.proxy

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.impl.lobby.battle_matters.battle_matters_main_reward_view.ViewSettings"
}

**Additional Topics:** Battle Logic, Equipment and Consumables, Progression and Economy, Resources and Configuration

### gui.impl.lobby.battle_matters.battle_matters_main_reward_view.ViewSettings.sharedLayoutID

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": true, 
  "owner_class": "gui.impl.lobby.battle_matters.battle_matters_main_reward_view.ViewSettings"
}

**Additional Topics:** Battle Logic, Equipment and Consumables, Progression and Economy, Resources and Configuration

### gui.impl.lobby.battle_matters.battle_matters_main_reward_view._logger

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
      "type": "BWLogging.BWLogger"
    }, 
    {
      "name": "level", 
      "type": "__builtin__.int"
    }
  ], 
  "class": "BWLogging.BWLogger"
}

**Additional Topics:** Battle Logic, Equipment and Consumables, Logging and Diagnostics, Progression and Economy

### gui.impl.lobby.battle_matters.battle_matters_main_reward_view._vehiclesSortKey

- Type: function
- Evidence Levels: CONFIRMED
- Signature: (model)

**Attributes and Metadata (JSON):**

{
  "callable": true
}

**Additional Topics:** Battle Logic, Equipment and Consumables, Progression and Economy, Vehicles

### gui.impl.lobby.battle_matters.battle_matters_main_reward_view.findFirst

- Type: function
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "callable": true
}

**Additional Topics:** Battle Logic, Equipment and Consumables, Progression and Economy

### gui.impl.lobby.battle_matters.battle_matters_main_reward_view.selectVehicleInHangar

- Type: function
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "callable": true
}

**Additional Topics:** Battle Logic, Equipment and Consumables, Hangar and Garage, Progression and Economy

### gui.impl.lobby.battle_matters.battle_matters_main_reward_view.showBattleMatters

- Type: function
- Evidence Levels: CONFIRMED
- Signature: ()

**Attributes and Metadata (JSON):**

{
  "callable": true
}

**Additional Topics:** Battle Logic, Equipment and Consumables, Progression and Economy

### gui.impl.lobby.battle_matters.battle_matters_main_reward_view.showHangar

- Type: function
- Evidence Levels: CONFIRMED
- Signature: ()

**Attributes and Metadata (JSON):**

{
  "callable": true
}

**Additional Topics:** Battle Logic, Equipment and Consumables, Hangar and Garage, Progression and Economy

### gui.impl.lobby.battle_matters.battle_matters_main_reward_view.showVehicleHubOverview

- Type: function
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "callable": true
}

**Additional Topics:** Battle Logic, Equipment and Consumables, Progression and Economy, Vehicles

## Relationships

- gui.impl.lobby.battle_matters.battle_matters_main_reward_view.ViewFlags - **INHERITS** -> shared_utils.CONST_CONTAINER (Runtime class __bases__)
- gui.impl.lobby.battle_matters.battle_matters_main_reward_view.ViewFlags - **DECLARES_METHOD** -> gui.impl.lobby.battle_matters.battle_matters_main_reward_view.ViewFlags.getViewType (Runtime class dictionary)
- gui.impl.lobby.battle_matters.battle_matters_main_reward_view.BattleMattersVehiclesBonusUIPacker - **INHERITS** -> gui.shared.missions.packers.bonus.VehiclesBonusUIPacker (Runtime class __bases__)
- gui.impl.lobby.battle_matters.battle_matters_main_reward_view.BattleMattersVehiclesBonusUIPacker - **DECLARES_METHOD** -> gui.impl.lobby.battle_matters.battle_matters_main_reward_view.BattleMattersVehiclesBonusUIPacker._packVehicleBonusModel (Runtime class dictionary)
- gui.impl.lobby.battle_matters.battle_matters_main_reward_view - **EXPOSES_RUNTIME_INSTANCE** -> BWLogging.BWLogger (Instance found in module global namespace)
- gui.impl.lobby.battle_matters.battle_matters_main_reward_view.VehiclesBonus - **INHERITS** -> gui.server_events.bonuses.SimpleBonus (Runtime class __bases__)
- gui.impl.lobby.battle_matters.battle_matters_main_reward_view.VehiclesBonus - **DECLARES_METHOD** -> gui.impl.lobby.battle_matters.battle_matters_main_reward_view.VehiclesBonus.formattedList (Runtime class dictionary)
- gui.impl.lobby.battle_matters.battle_matters_main_reward_view.VehiclesBonus - **DECLARES_METHOD** -> gui.impl.lobby.battle_matters.battle_matters_main_reward_view.VehiclesBonus.formatValue (Runtime class dictionary)
- gui.impl.lobby.battle_matters.battle_matters_main_reward_view.VehiclesBonus - **DECLARES_METHOD** -> gui.impl.lobby.battle_matters.battle_matters_main_reward_view.VehiclesBonus.checkIsCompensatedVehicle (Runtime class dictionary)
- gui.impl.lobby.battle_matters.battle_matters_main_reward_view.VehiclesBonus - **DECLARES_METHOD** -> gui.impl.lobby.battle_matters.battle_matters_main_reward_view.VehiclesBonus.getIconLabel (Runtime class dictionary)
- gui.impl.lobby.battle_matters.battle_matters_main_reward_view.VehiclesBonus - **DECLARES_METHOD** -> gui.impl.lobby.battle_matters.battle_matters_main_reward_view.VehiclesBonus.getRentCycle (Runtime class dictionary)
- gui.impl.lobby.battle_matters.battle_matters_main_reward_view.VehiclesBonus - **DECLARES_METHOD** -> gui.impl.lobby.battle_matters.battle_matters_main_reward_view.VehiclesBonus.isNonZeroCompensation (Runtime class dictionary)
- gui.impl.lobby.battle_matters.battle_matters_main_reward_view.VehiclesBonus - **DECLARES_METHOD** -> gui.impl.lobby.battle_matters.battle_matters_main_reward_view.VehiclesBonus.getRentWins (Runtime class dictionary)
- gui.impl.lobby.battle_matters.battle_matters_main_reward_view.VehiclesBonus - **DECLARES_METHOD** -> gui.impl.lobby.battle_matters.battle_matters_main_reward_view.VehiclesBonus._VehiclesBonus__getCommonAwardsVOs (Runtime class dictionary)
- gui.impl.lobby.battle_matters.battle_matters_main_reward_view.VehiclesBonus - **DECLARES_METHOD** -> gui.impl.lobby.battle_matters.battle_matters_main_reward_view.VehiclesBonus._VehiclesBonus__getVehicleVO (Runtime class dictionary)
- gui.impl.lobby.battle_matters.battle_matters_main_reward_view.VehiclesBonus - **DECLARES_METHOD** -> gui.impl.lobby.battle_matters.battle_matters_main_reward_view.VehiclesBonus.getVehiclesCrewBonuses (Runtime class dictionary)
- gui.impl.lobby.battle_matters.battle_matters_main_reward_view.VehiclesBonus - **DECLARES_METHOD** -> gui.impl.lobby.battle_matters.battle_matters_main_reward_view.VehiclesBonus.isRentVehicle (Runtime class dictionary)
- gui.impl.lobby.battle_matters.battle_matters_main_reward_view.VehiclesBonus - **DECLARES_METHOD** -> gui.impl.lobby.battle_matters.battle_matters_main_reward_view.VehiclesBonus.getRentSeason (Runtime class dictionary)
- gui.impl.lobby.battle_matters.battle_matters_main_reward_view.VehiclesBonus - **DECLARES_METHOD** -> gui.impl.lobby.battle_matters.battle_matters_main_reward_view.VehiclesBonus.getIcon (Runtime class dictionary)
- gui.impl.lobby.battle_matters.battle_matters_main_reward_view.VehiclesBonus - **DECLARES_METHOD** -> gui.impl.lobby.battle_matters.battle_matters_main_reward_view.VehiclesBonus.format (Runtime class dictionary)
- gui.impl.lobby.battle_matters.battle_matters_main_reward_view.VehiclesBonus - **DECLARES_METHOD** -> gui.impl.lobby.battle_matters.battle_matters_main_reward_view.VehiclesBonus.getVehicles (Runtime class dictionary)
- gui.impl.lobby.battle_matters.battle_matters_main_reward_view.VehiclesBonus - **DECLARES_METHOD** -> gui.impl.lobby.battle_matters.battle_matters_main_reward_view.VehiclesBonus._getWrappedBonusList (Runtime class dictionary)
- gui.impl.lobby.battle_matters.battle_matters_main_reward_view.VehiclesBonus - **DECLARES_METHOD** -> gui.impl.lobby.battle_matters.battle_matters_main_reward_view.VehiclesBonus.compensation (Runtime class dictionary)
- gui.impl.lobby.battle_matters.battle_matters_main_reward_view.VehiclesBonus - **DECLARES_METHOD** -> gui.impl.lobby.battle_matters.battle_matters_main_reward_view.VehiclesBonus.getRentDays (Runtime class dictionary)
- gui.impl.lobby.battle_matters.battle_matters_main_reward_view.VehiclesBonus - **DECLARES_METHOD** -> gui.impl.lobby.battle_matters.battle_matters_main_reward_view.VehiclesBonus.wrapToItemsPack (Runtime class dictionary)
- gui.impl.lobby.battle_matters.battle_matters_main_reward_view.VehiclesBonus - **DECLARES_METHOD** -> gui.impl.lobby.battle_matters.battle_matters_main_reward_view.VehiclesBonus.getRentBattles (Runtime class dictionary)
- gui.impl.lobby.battle_matters.battle_matters_main_reward_view.VehiclesBonus - **DECLARES_METHOD** -> gui.impl.lobby.battle_matters.battle_matters_main_reward_view.VehiclesBonus.getRentInfo (Runtime class dictionary)
- gui.impl.lobby.battle_matters.battle_matters_main_reward_view.VehiclesBonus - **DECLARES_METHOD** -> gui.impl.lobby.battle_matters.battle_matters_main_reward_view.VehiclesBonus.getTooltipIcon (Runtime class dictionary)
- gui.impl.lobby.battle_matters.battle_matters_main_reward_view.VehiclesBonus - **DECLARES_METHOD** -> gui.impl.lobby.battle_matters.battle_matters_main_reward_view.VehiclesBonus.getTmanRoleLevel (Runtime class dictionary)
- gui.impl.lobby.battle_matters.battle_matters_main_reward_view.BattleMattersMainRewardView - **INHERITS** -> gui.impl.pub.view_impl.ViewImpl (Runtime class __bases__)
- gui.impl.lobby.battle_matters.battle_matters_main_reward_view.BattleMattersMainRewardView - **DECLARES_METHOD** -> gui.impl.lobby.battle_matters.battle_matters_main_reward_view.BattleMattersMainRewardView.onStateChanged (Runtime class dictionary)
- gui.impl.lobby.battle_matters.battle_matters_main_reward_view.BattleMattersMainRewardView - **DECLARES_METHOD** -> gui.impl.lobby.battle_matters.battle_matters_main_reward_view.BattleMattersMainRewardView.onPreview (Runtime class dictionary)
- gui.impl.lobby.battle_matters.battle_matters_main_reward_view.BattleMattersMainRewardView - **DECLARES_METHOD** -> gui.impl.lobby.battle_matters.battle_matters_main_reward_view.BattleMattersMainRewardView.onClose (Runtime class dictionary)
- gui.impl.lobby.battle_matters.battle_matters_main_reward_view.BattleMattersMainRewardView - **DECLARES_PROPERTY** -> gui.impl.lobby.battle_matters.battle_matters_main_reward_view.BattleMattersMainRewardView.viewModel (Runtime property descriptor)
- gui.impl.lobby.battle_matters.battle_matters_main_reward_view.BattleMattersMainRewardView - **DECLARES_METHOD** -> gui.impl.lobby.battle_matters.battle_matters_main_reward_view.BattleMattersMainRewardView._BattleMattersMainRewardView__update (Runtime class dictionary)
- gui.impl.lobby.battle_matters.battle_matters_main_reward_view.BattleMattersMainRewardView - **DECLARES_METHOD** -> gui.impl.lobby.battle_matters.battle_matters_main_reward_view.BattleMattersMainRewardView._getEvents (Runtime class dictionary)
- gui.impl.lobby.battle_matters.battle_matters_main_reward_view.BattleMattersMainRewardView - **DECLARES_METHOD** -> gui.impl.lobby.battle_matters.battle_matters_main_reward_view.BattleMattersMainRewardView.onBack (Runtime class dictionary)
- gui.impl.lobby.battle_matters.battle_matters_main_reward_view.BattleMattersMainRewardView - **DECLARES_METHOD** -> gui.impl.lobby.battle_matters.battle_matters_main_reward_view.BattleMattersMainRewardView._initialize (Runtime class dictionary)
- gui.impl.lobby.battle_matters.battle_matters_main_reward_view.BattleMattersMainRewardViewModel - **INHERITS** -> frameworks.wulf.view.view_model.ViewModel (Runtime class __bases__)
- gui.impl.lobby.battle_matters.battle_matters_main_reward_view.BattleMattersMainRewardViewModel - **DECLARES_METHOD** -> gui.impl.lobby.battle_matters.battle_matters_main_reward_view.BattleMattersMainRewardViewModel.getVehiclesType (Runtime class dictionary)
- gui.impl.lobby.battle_matters.battle_matters_main_reward_view.BattleMattersMainRewardViewModel - **DECLARES_METHOD** -> gui.impl.lobby.battle_matters.battle_matters_main_reward_view.BattleMattersMainRewardViewModel.setVehicles (Runtime class dictionary)
- gui.impl.lobby.battle_matters.battle_matters_main_reward_view.BattleMattersMainRewardViewModel - **DECLARES_METHOD** -> gui.impl.lobby.battle_matters.battle_matters_main_reward_view.BattleMattersMainRewardViewModel._initialize (Runtime class dictionary)
- gui.impl.lobby.battle_matters.battle_matters_main_reward_view.BattleMattersMainRewardViewModel - **DECLARES_METHOD** -> gui.impl.lobby.battle_matters.battle_matters_main_reward_view.BattleMattersMainRewardViewModel.getVehicles (Runtime class dictionary)
- gui.impl.lobby.battle_matters.battle_matters_main_reward_view.IBattleMattersController - **INHERITS** -> __builtin__.object (Runtime class __bases__)
- gui.impl.lobby.battle_matters.battle_matters_main_reward_view.IBattleMattersController - **DECLARES_METHOD** -> gui.impl.lobby.battle_matters.battle_matters_main_reward_view.IBattleMattersController.isRegularBattleMattersQuest (Runtime class dictionary)
- gui.impl.lobby.battle_matters.battle_matters_main_reward_view.IBattleMattersController - **DECLARES_METHOD** -> gui.impl.lobby.battle_matters.battle_matters_main_reward_view.IBattleMattersController.getQuestProgress (Runtime class dictionary)
- gui.impl.lobby.battle_matters.battle_matters_main_reward_view.IBattleMattersController - **DECLARES_METHOD** -> gui.impl.lobby.battle_matters.battle_matters_main_reward_view.IBattleMattersController.isRegularBattleMattersQuestID (Runtime class dictionary)
- gui.impl.lobby.battle_matters.battle_matters_main_reward_view.IBattleMattersController - **DECLARES_METHOD** -> gui.impl.lobby.battle_matters.battle_matters_main_reward_view.IBattleMattersController.isIntermediateBattleMattersQuest (Runtime class dictionary)
- gui.impl.lobby.battle_matters.battle_matters_main_reward_view.IBattleMattersController - **DECLARES_METHOD** -> gui.impl.lobby.battle_matters.battle_matters_main_reward_view.IBattleMattersController.fini (Runtime class dictionary)
- gui.impl.lobby.battle_matters.battle_matters_main_reward_view.IBattleMattersController - **DECLARES_METHOD** -> gui.impl.lobby.battle_matters.battle_matters_main_reward_view.IBattleMattersController.hasLinkedIntermediateQuest (Runtime class dictionary)
- gui.impl.lobby.battle_matters.battle_matters_main_reward_view.IBattleMattersController - **DECLARES_METHOD** -> gui.impl.lobby.battle_matters.battle_matters_main_reward_view.IBattleMattersController.isFinalQuest (Runtime class dictionary)
- gui.impl.lobby.battle_matters.battle_matters_main_reward_view.IBattleMattersController - **DECLARES_METHOD** -> gui.impl.lobby.battle_matters.battle_matters_main_reward_view.IBattleMattersController.hasDelayedRewards (Runtime class dictionary)
- gui.impl.lobby.battle_matters.battle_matters_main_reward_view.IBattleMattersController - **DECLARES_METHOD** -> gui.impl.lobby.battle_matters.battle_matters_main_reward_view.IBattleMattersController.getCountBattleMattersQuests (Runtime class dictionary)
- gui.impl.lobby.battle_matters.battle_matters_main_reward_view.IBattleMattersController - **DECLARES_METHOD** -> gui.impl.lobby.battle_matters.battle_matters_main_reward_view.IBattleMattersController.getIntermediateQuests (Runtime class dictionary)
- gui.impl.lobby.battle_matters.battle_matters_main_reward_view.IBattleMattersController - **DECLARES_METHOD** -> gui.impl.lobby.battle_matters.battle_matters_main_reward_view.IBattleMattersController.isEnabled (Runtime class dictionary)
- gui.impl.lobby.battle_matters.battle_matters_main_reward_view.IBattleMattersController - **DECLARES_METHOD** -> gui.impl.lobby.battle_matters.battle_matters_main_reward_view.IBattleMattersController.init (Runtime class dictionary)
- gui.impl.lobby.battle_matters.battle_matters_main_reward_view.IBattleMattersController - **DECLARES_METHOD** -> gui.impl.lobby.battle_matters.battle_matters_main_reward_view.IBattleMattersController.getRegularBattleMattersQuests (Runtime class dictionary)
- gui.impl.lobby.battle_matters.battle_matters_main_reward_view.IBattleMattersController - **DECLARES_METHOD** -> gui.impl.lobby.battle_matters.battle_matters_main_reward_view.IBattleMattersController.getCurrentQuest (Runtime class dictionary)
- gui.impl.lobby.battle_matters.battle_matters_main_reward_view.IBattleMattersController - **DECLARES_METHOD** -> gui.impl.lobby.battle_matters.battle_matters_main_reward_view.IBattleMattersController.getCompensationBattleMattersQuests (Runtime class dictionary)
- gui.impl.lobby.battle_matters.battle_matters_main_reward_view.IBattleMattersController - **DECLARES_METHOD** -> gui.impl.lobby.battle_matters.battle_matters_main_reward_view.IBattleMattersController.isCompensationBattleMattersQuest (Runtime class dictionary)
- gui.impl.lobby.battle_matters.battle_matters_main_reward_view.IBattleMattersController - **DECLARES_METHOD** -> gui.impl.lobby.battle_matters.battle_matters_main_reward_view.IBattleMattersController.getNotCompletedBattleMattersQuests (Runtime class dictionary)
- gui.impl.lobby.battle_matters.battle_matters_main_reward_view.IBattleMattersController - **DECLARES_METHOD** -> gui.impl.lobby.battle_matters.battle_matters_main_reward_view.IBattleMattersController.hasAccessToken (Runtime class dictionary)
- gui.impl.lobby.battle_matters.battle_matters_main_reward_view.IBattleMattersController - **DECLARES_METHOD** -> gui.impl.lobby.battle_matters.battle_matters_main_reward_view.IBattleMattersController.isFinished (Runtime class dictionary)
- gui.impl.lobby.battle_matters.battle_matters_main_reward_view.IBattleMattersController - **DECLARES_METHOD** -> gui.impl.lobby.battle_matters.battle_matters_main_reward_view.IBattleMattersController.getDelayedRewardCurrencyToken (Runtime class dictionary)
- gui.impl.lobby.battle_matters.battle_matters_main_reward_view.IBattleMattersController - **DECLARES_METHOD** -> gui.impl.lobby.battle_matters.battle_matters_main_reward_view.IBattleMattersController.hasDelayedRewardsInQuest (Runtime class dictionary)
- gui.impl.lobby.battle_matters.battle_matters_main_reward_view.IBattleMattersController - **DECLARES_METHOD** -> gui.impl.lobby.battle_matters.battle_matters_main_reward_view.IBattleMattersController.isIntermediateBattleMattersQuestID (Runtime class dictionary)
- gui.impl.lobby.battle_matters.battle_matters_main_reward_view.IBattleMattersController - **DECLARES_METHOD** -> gui.impl.lobby.battle_matters.battle_matters_main_reward_view.IBattleMattersController.getQuestByIdx (Runtime class dictionary)
- gui.impl.lobby.battle_matters.battle_matters_main_reward_view.IBattleMattersController - **DECLARES_METHOD** -> gui.impl.lobby.battle_matters.battle_matters_main_reward_view.IBattleMattersController.getDelayedRewardToken (Runtime class dictionary)
- gui.impl.lobby.battle_matters.battle_matters_main_reward_view.IBattleMattersController - **DECLARES_PROPERTY** -> gui.impl.lobby.battle_matters.battle_matters_main_reward_view.IBattleMattersController.progressWatcher (Runtime property descriptor)
- gui.impl.lobby.battle_matters.battle_matters_main_reward_view.IBattleMattersController - **DECLARES_METHOD** -> gui.impl.lobby.battle_matters.battle_matters_main_reward_view.IBattleMattersController.isBattleMattersQuest (Runtime class dictionary)
- gui.impl.lobby.battle_matters.battle_matters_main_reward_view.IBattleMattersController - **DECLARES_METHOD** -> gui.impl.lobby.battle_matters.battle_matters_main_reward_view.IBattleMattersController.getCompletedBattleMattersQuests (Runtime class dictionary)
- gui.impl.lobby.battle_matters.battle_matters_main_reward_view.IBattleMattersController - **DECLARES_METHOD** -> gui.impl.lobby.battle_matters.battle_matters_main_reward_view.IBattleMattersController.isActive (Runtime class dictionary)
- gui.impl.lobby.battle_matters.battle_matters_main_reward_view.IBattleMattersController - **DECLARES_METHOD** -> gui.impl.lobby.battle_matters.battle_matters_main_reward_view.IBattleMattersController.getBattleMattersQuests (Runtime class dictionary)
- gui.impl.lobby.battle_matters.battle_matters_main_reward_view.IBattleMattersController - **DECLARES_METHOD** -> gui.impl.lobby.battle_matters.battle_matters_main_reward_view.IBattleMattersController.showAwardView (Runtime class dictionary)
- gui.impl.lobby.battle_matters.battle_matters_main_reward_view.IBattleMattersController - **DECLARES_METHOD** -> gui.impl.lobby.battle_matters.battle_matters_main_reward_view.IBattleMattersController.getQuestsWithDelayedReward (Runtime class dictionary)
- gui.impl.lobby.battle_matters.battle_matters_main_reward_view.IBattleMattersController - **DECLARES_METHOD** -> gui.impl.lobby.battle_matters.battle_matters_main_reward_view.IBattleMattersController.getSelectedVehicle (Runtime class dictionary)
- gui.impl.lobby.battle_matters.battle_matters_main_reward_view.IBattleMattersController - **DECLARES_METHOD** -> gui.impl.lobby.battle_matters.battle_matters_main_reward_view.IBattleMattersController.isCompensationBattleMattersQuestID (Runtime class dictionary)
- gui.impl.lobby.battle_matters.battle_matters_main_reward_view.IBattleMattersController - **DECLARES_METHOD** -> gui.impl.lobby.battle_matters.battle_matters_main_reward_view.IBattleMattersController.getCompletedBattleMattersQuestsCount (Runtime class dictionary)
- gui.impl.lobby.battle_matters.battle_matters_main_reward_view.IBattleMattersController - **DECLARES_METHOD** -> gui.impl.lobby.battle_matters.battle_matters_main_reward_view.IBattleMattersController.isPaused (Runtime class dictionary)
- gui.impl.lobby.battle_matters.battle_matters_main_reward_view.IBattleMattersController - **DECLARES_METHOD** -> gui.impl.lobby.battle_matters.battle_matters_main_reward_view.IBattleMattersController.isBattleMattersQuestID (Runtime class dictionary)
- gui.impl.lobby.battle_matters.battle_matters_main_reward_view.IBattleMattersController - **DECLARES_METHOD** -> gui.impl.lobby.battle_matters.battle_matters_main_reward_view.IBattleMattersController.getFinalQuest (Runtime class dictionary)
- gui.impl.lobby.battle_matters.battle_matters_main_reward_view - **IMPORTS** -> logging (Runtime module namespace reference)
- gui.impl.lobby.battle_matters.battle_matters_main_reward_view.IEventsCache - **INHERITS** -> __builtin__.object (Runtime class __bases__)
- gui.impl.lobby.battle_matters.battle_matters_main_reward_view.IEventsCache - **DECLARES_PROPERTY** -> gui.impl.lobby.battle_matters.battle_matters_main_reward_view.IEventsCache.dailyQuests (Runtime property descriptor)
- gui.impl.lobby.battle_matters.battle_matters_main_reward_view.IEventsCache - **DECLARES_METHOD** -> gui.impl.lobby.battle_matters.battle_matters_main_reward_view.IEventsCache.getSquadXPFactor (Runtime class dictionary)
- gui.impl.lobby.battle_matters.battle_matters_main_reward_view.IEventsCache - **DECLARES_METHOD** -> gui.impl.lobby.battle_matters.battle_matters_main_reward_view.IEventsCache.getGroups (Runtime class dictionary)
- gui.impl.lobby.battle_matters.battle_matters_main_reward_view.IEventsCache - **DECLARES_PROPERTY** -> gui.impl.lobby.battle_matters.battle_matters_main_reward_view.IEventsCache.prefetcher (Runtime property descriptor)
- gui.impl.lobby.battle_matters.battle_matters_main_reward_view.IEventsCache - **DECLARES_METHOD** -> gui.impl.lobby.battle_matters.battle_matters_main_reward_view.IEventsCache.fini (Runtime class dictionary)
- gui.impl.lobby.battle_matters.battle_matters_main_reward_view.IEventsCache - **DECLARES_METHOD** -> gui.impl.lobby.battle_matters.battle_matters_main_reward_view.IEventsCache.getAnnouncedActions (Runtime class dictionary)
- gui.impl.lobby.battle_matters.battle_matters_main_reward_view.IEventsCache - **DECLARES_METHOD** -> gui.impl.lobby.battle_matters.battle_matters_main_reward_view.IEventsCache.getActiveQuests (Runtime class dictionary)
- gui.impl.lobby.battle_matters.battle_matters_main_reward_view.IEventsCache - **DECLARES_METHOD** -> gui.impl.lobby.battle_matters.battle_matters_main_reward_view.IEventsCache.getAllQuests (Runtime class dictionary)
- gui.impl.lobby.battle_matters.battle_matters_main_reward_view.IEventsCache - **DECLARES_PROPERTY** -> gui.impl.lobby.battle_matters.battle_matters_main_reward_view.IEventsCache.questsProgress (Runtime property descriptor)
- gui.impl.lobby.battle_matters.battle_matters_main_reward_view.IEventsCache - **DECLARES_METHOD** -> gui.impl.lobby.battle_matters.battle_matters_main_reward_view.IEventsCache.getCompensation (Runtime class dictionary)
- gui.impl.lobby.battle_matters.battle_matters_main_reward_view.IEventsCache - **DECLARES_METHOD** -> gui.impl.lobby.battle_matters.battle_matters_main_reward_view.IEventsCache.getQuestsByIDs (Runtime class dictionary)
- gui.impl.lobby.battle_matters.battle_matters_main_reward_view.IEventsCache - **DECLARES_METHOD** -> gui.impl.lobby.battle_matters.battle_matters_main_reward_view.IEventsCache.getLobbyHeaderTabCounter (Runtime class dictionary)
- gui.impl.lobby.battle_matters.battle_matters_main_reward_view.IEventsCache - **DECLARES_METHOD** -> gui.impl.lobby.battle_matters.battle_matters_main_reward_view.IEventsCache.isBalancedSquadEnabled (Runtime class dictionary)
- gui.impl.lobby.battle_matters.battle_matters_main_reward_view.IEventsCache - **DECLARES_METHOD** -> gui.impl.lobby.battle_matters.battle_matters_main_reward_view.IEventsCache.getBattleQuests (Runtime class dictionary)
- gui.impl.lobby.battle_matters.battle_matters_main_reward_view.IEventsCache - **DECLARES_METHOD** -> gui.impl.lobby.battle_matters.battle_matters_main_reward_view.IEventsCache.getQuestsByTokenRequirement (Runtime class dictionary)
- gui.impl.lobby.battle_matters.battle_matters_main_reward_view.IEventsCache - **DECLARES_PROPERTY** -> gui.impl.lobby.battle_matters.battle_matters_main_reward_view.IEventsCache.isStarted (Runtime property descriptor)
- gui.impl.lobby.battle_matters.battle_matters_main_reward_view.IEventsCache - **DECLARES_METHOD** -> gui.impl.lobby.battle_matters.battle_matters_main_reward_view.IEventsCache.getCurrentEvents (Runtime class dictionary)
- gui.impl.lobby.battle_matters.battle_matters_main_reward_view.IEventsCache - **DECLARES_METHOD** -> gui.impl.lobby.battle_matters.battle_matters_main_reward_view.IEventsCache.start (Runtime class dictionary)
- gui.impl.lobby.battle_matters.battle_matters_main_reward_view.IEventsCache - **DECLARES_METHOD** -> gui.impl.lobby.battle_matters.battle_matters_main_reward_view.IEventsCache.isSquadXpFactorsEnabled (Runtime class dictionary)
- gui.impl.lobby.battle_matters.battle_matters_main_reward_view.IEventsCache - **DECLARES_METHOD** -> gui.impl.lobby.battle_matters.battle_matters_main_reward_view.IEventsCache.getQuests (Runtime class dictionary)
- gui.impl.lobby.battle_matters.battle_matters_main_reward_view.IEventsCache - **DECLARES_METHOD** -> gui.impl.lobby.battle_matters.battle_matters_main_reward_view.IEventsCache.getPremiumQuests (Runtime class dictionary)
- gui.impl.lobby.battle_matters.battle_matters_main_reward_view.IEventsCache - **DECLARES_METHOD** -> gui.impl.lobby.battle_matters.battle_matters_main_reward_view.IEventsCache.getMotiveQuests (Runtime class dictionary)
- gui.impl.lobby.battle_matters.battle_matters_main_reward_view.IEventsCache - **DECLARES_METHOD** -> gui.impl.lobby.battle_matters.battle_matters_main_reward_view.IEventsCache.getDailyQuests (Runtime class dictionary)
- gui.impl.lobby.battle_matters.battle_matters_main_reward_view.IEventsCache - **DECLARES_PROPERTY** -> gui.impl.lobby.battle_matters.battle_matters_main_reward_view.IEventsCache.waitForSync (Runtime property descriptor)
- gui.impl.lobby.battle_matters.battle_matters_main_reward_view.IEventsCache - **DECLARES_METHOD** -> gui.impl.lobby.battle_matters.battle_matters_main_reward_view.IEventsCache.stop (Runtime class dictionary)
- gui.impl.lobby.battle_matters.battle_matters_main_reward_view.IEventsCache - **DECLARES_METHOD** -> gui.impl.lobby.battle_matters.battle_matters_main_reward_view.IEventsCache.getLockedPersonalMissions (Runtime class dictionary)
- gui.impl.lobby.battle_matters.battle_matters_main_reward_view.IEventsCache - **DECLARES_METHOD** -> gui.impl.lobby.battle_matters.battle_matters_main_reward_view.IEventsCache.getUngroupedBasicQuestByID (Runtime class dictionary)
- gui.impl.lobby.battle_matters.battle_matters_main_reward_view.IEventsCache - **DECLARES_METHOD** -> gui.impl.lobby.battle_matters.battle_matters_main_reward_view.IEventsCache.getActionEntities (Runtime class dictionary)
- gui.impl.lobby.battle_matters.battle_matters_main_reward_view.IEventsCache - **DECLARES_METHOD** -> gui.impl.lobby.battle_matters.battle_matters_main_reward_view.IEventsCache.getRankedQuests (Runtime class dictionary)
- gui.impl.lobby.battle_matters.battle_matters_main_reward_view.IEventsCache - **DECLARES_METHOD** -> gui.impl.lobby.battle_matters.battle_matters_main_reward_view.IEventsCache.init (Runtime class dictionary)
- gui.impl.lobby.battle_matters.battle_matters_main_reward_view.IEventsCache - **DECLARES_METHOD** -> gui.impl.lobby.battle_matters.battle_matters_main_reward_view.IEventsCache.getAllEvents (Runtime class dictionary)
- gui.impl.lobby.battle_matters.battle_matters_main_reward_view.IEventsCache - **DECLARES_METHOD** -> gui.impl.lobby.battle_matters.battle_matters_main_reward_view.IEventsCache.getWeeklyQuests (Runtime class dictionary)
- gui.impl.lobby.battle_matters.battle_matters_main_reward_view.IEventsCache - **DECLARES_METHOD** -> gui.impl.lobby.battle_matters.battle_matters_main_reward_view.IEventsCache.clear (Runtime class dictionary)
- gui.impl.lobby.battle_matters.battle_matters_main_reward_view.IEventsCache - **DECLARES_METHOD** -> gui.impl.lobby.battle_matters.battle_matters_main_reward_view.IEventsCache.getHiddenQuests (Runtime class dictionary)
- gui.impl.lobby.battle_matters.battle_matters_main_reward_view.IEventsCache - **DECLARES_METHOD** -> gui.impl.lobby.battle_matters.battle_matters_main_reward_view.IEventsCache.getQuestByID (Runtime class dictionary)
- gui.impl.lobby.battle_matters.battle_matters_main_reward_view.IEventsCache - **DECLARES_METHOD** -> gui.impl.lobby.battle_matters.battle_matters_main_reward_view.IEventsCache.getAffectedAction (Runtime class dictionary)
- gui.impl.lobby.battle_matters.battle_matters_main_reward_view.IEventsCache - **DECLARES_METHOD** -> gui.impl.lobby.battle_matters.battle_matters_main_reward_view.IEventsCache.getSquadBonusLevelDistance (Runtime class dictionary)
- gui.impl.lobby.battle_matters.battle_matters_main_reward_view.IEventsCache - **DECLARES_METHOD** -> gui.impl.lobby.battle_matters.battle_matters_main_reward_view.IEventsCache.getProgressiveReward (Runtime class dictionary)
- gui.impl.lobby.battle_matters.battle_matters_main_reward_view.IEventsCache - **DECLARES_METHOD** -> gui.impl.lobby.battle_matters.battle_matters_main_reward_view.IEventsCache.getRentAction (Runtime class dictionary)
- gui.impl.lobby.battle_matters.battle_matters_main_reward_view.IEventsCache - **DECLARES_METHOD** -> gui.impl.lobby.battle_matters.battle_matters_main_reward_view.IEventsCache.getEvents (Runtime class dictionary)
- gui.impl.lobby.battle_matters.battle_matters_main_reward_view.IEventsCache - **DECLARES_METHOD** -> gui.impl.lobby.battle_matters.battle_matters_main_reward_view.IEventsCache.getEconomicsAction (Runtime class dictionary)
- gui.impl.lobby.battle_matters.battle_matters_main_reward_view.IEventsCache - **DECLARES_METHOD** -> gui.impl.lobby.battle_matters.battle_matters_main_reward_view.IEventsCache.getLockedQuestTypes (Runtime class dictionary)
- gui.impl.lobby.battle_matters.battle_matters_main_reward_view.IEventsCache - **DECLARES_METHOD** -> gui.impl.lobby.battle_matters.battle_matters_main_reward_view.IEventsCache.hasQuestDelayedRewards (Runtime class dictionary)
- gui.impl.lobby.battle_matters.battle_matters_main_reward_view.IEventsCache - **DECLARES_METHOD** -> gui.impl.lobby.battle_matters.battle_matters_main_reward_view.IEventsCache.getActions (Runtime class dictionary)
- gui.impl.lobby.battle_matters.battle_matters_main_reward_view.IEventsCache - **DECLARES_METHOD** -> gui.impl.lobby.battle_matters.battle_matters_main_reward_view.IEventsCache.getSquadZeroBonuses (Runtime class dictionary)
- gui.impl.lobby.battle_matters.battle_matters_main_reward_view.IEventsCache - **DECLARES_METHOD** -> gui.impl.lobby.battle_matters.battle_matters_main_reward_view.IEventsCache.getBalancedSquadBounds (Runtime class dictionary)
- gui.impl.lobby.battle_matters.battle_matters_main_reward_view.IEventsCache - **DECLARES_METHOD** -> gui.impl.lobby.battle_matters.battle_matters_main_reward_view.IEventsCache.update (Runtime class dictionary)
- gui.impl.lobby.battle_matters.battle_matters_main_reward_view.IEventsCache - **DECLARES_METHOD** -> gui.impl.lobby.battle_matters.battle_matters_main_reward_view.IEventsCache.getAdvisableQuests (Runtime class dictionary)
- gui.impl.lobby.battle_matters.battle_matters_main_reward_view.IEventsCache - **DECLARES_METHOD** -> gui.impl.lobby.battle_matters.battle_matters_main_reward_view.IEventsCache.getPersonalMissions (Runtime class dictionary)
- gui.impl.lobby.battle_matters.battle_matters_main_reward_view.IEventsCache - **DECLARES_METHOD** -> gui.impl.lobby.battle_matters.battle_matters_main_reward_view.IEventsCache.getQuestsByTokenBonus (Runtime class dictionary)
- gui.impl.lobby.battle_matters.battle_matters_main_reward_view.IEventsCache - **DECLARES_METHOD** -> gui.impl.lobby.battle_matters.battle_matters_main_reward_view.IEventsCache.getItemAction (Runtime class dictionary)
- gui.impl.lobby.battle_matters.battle_matters_main_reward_view.IEventsCache - **DECLARES_METHOD** -> gui.impl.lobby.battle_matters.battle_matters_main_reward_view.IEventsCache.getBoosterAction (Runtime class dictionary)
- gui.impl.lobby.battle_matters.battle_matters_main_reward_view.IEventsCache - **DECLARES_METHOD** -> gui.impl.lobby.battle_matters.battle_matters_main_reward_view.IEventsCache.getDailyEpicQuest (Runtime class dictionary)
- gui.impl.lobby.battle_matters.battle_matters_main_reward_view.IEventsCache - **DECLARES_METHOD** -> gui.impl.lobby.battle_matters.battle_matters_main_reward_view.IEventsCache.getSquadPenaltyLevelDistance (Runtime class dictionary)
- gui.impl.lobby.battle_matters.battle_matters_main_reward_view.IEventsCache - **DECLARES_METHOD** -> gui.impl.lobby.battle_matters.battle_matters_main_reward_view.IEventsCache.getQuestsDossierBonuses (Runtime class dictionary)
- gui.impl.lobby.battle_matters.battle_matters_main_reward_view.IEventsCache - **DECLARES_METHOD** -> gui.impl.lobby.battle_matters.battle_matters_main_reward_view.IEventsCache.getFutureEvents (Runtime class dictionary)
- gui.impl.lobby.battle_matters.battle_matters_main_reward_view - **IMPORTS** -> helpers.dependency (Runtime module namespace reference)
- gui.impl.lobby.battle_matters.battle_matters_main_reward_view - **IMPORTS** -> typing (Runtime module namespace reference)
- gui.impl.lobby.battle_matters.battle_matters_main_reward_view.ViewSettings - **INHERITS** -> py2to3.patched_typing.Generic (Runtime class __bases__)
- gui.impl.lobby.battle_matters.battle_matters_main_reward_view.ViewSettings - **DECLARES_PROPERTY** -> gui.impl.lobby.battle_matters.battle_matters_main_reward_view.ViewSettings.sharedLayoutID (Runtime property descriptor)
- gui.impl.lobby.battle_matters.battle_matters_main_reward_view.ViewSettings - **DECLARES_PROPERTY** -> gui.impl.lobby.battle_matters.battle_matters_main_reward_view.ViewSettings.layoutID (Runtime property descriptor)
- gui.impl.lobby.battle_matters.battle_matters_main_reward_view.ViewSettings - **DECLARES_METHOD** -> gui.impl.lobby.battle_matters.battle_matters_main_reward_view.ViewSettings.clear (Runtime class dictionary)
- gui.impl.lobby.battle_matters.battle_matters_main_reward_view.ViewSettings - **DECLARES_PROPERTY** -> gui.impl.lobby.battle_matters.battle_matters_main_reward_view.ViewSettings.flags (Runtime property descriptor)
- gui.impl.lobby.battle_matters.battle_matters_main_reward_view.ViewSettings - **DECLARES_PROPERTY** -> gui.impl.lobby.battle_matters.battle_matters_main_reward_view.ViewSettings.proxy (Runtime property descriptor)
- gui.impl.lobby.battle_matters.battle_matters_main_reward_view.ViewSettings - **DECLARES_PROPERTY** -> gui.impl.lobby.battle_matters.battle_matters_main_reward_view.ViewSettings.model (Runtime property descriptor)
- gui.impl.lobby.battle_matters.battle_matters_main_reward_view.ViewImpl - **INHERITS** -> frameworks.wulf.view.view.View (Runtime class __bases__)
- gui.impl.lobby.battle_matters.battle_matters_main_reward_view.ViewImpl - **INHERITS** -> helpers.events_handler.EventsHandler (Runtime class __bases__)
- gui.impl.lobby.battle_matters.battle_matters_main_reward_view.ViewImpl - **INHERITS** -> py2to3.patched_typing.Generic (Runtime class __bases__)
- gui.impl.lobby.battle_matters.battle_matters_main_reward_view.ViewImpl - **DECLARES_METHOD** -> gui.impl.lobby.battle_matters.battle_matters_main_reward_view.ViewImpl._finalize (Runtime class dictionary)
- gui.impl.lobby.battle_matters.battle_matters_main_reward_view.ViewImpl - **DECLARES_METHOD** -> gui.impl.lobby.battle_matters.battle_matters_main_reward_view.ViewImpl._ViewImpl__createAdvancedTooltipContentWindow (Runtime class dictionary)
- gui.impl.lobby.battle_matters.battle_matters_main_reward_view.ViewImpl - **DECLARES_METHOD** -> gui.impl.lobby.battle_matters.battle_matters_main_reward_view.ViewImpl.prepareBackportPopOverArgs (Runtime class dictionary)
- gui.impl.lobby.battle_matters.battle_matters_main_reward_view.ViewImpl - **DECLARES_METHOD** -> gui.impl.lobby.battle_matters.battle_matters_main_reward_view.ViewImpl.createPopOver (Runtime class dictionary)
- gui.impl.lobby.battle_matters.battle_matters_main_reward_view.ViewImpl - **DECLARES_METHOD** -> gui.impl.lobby.battle_matters.battle_matters_main_reward_view.ViewImpl._ViewImpl__createSpecialTooltipContentWindow (Runtime class dictionary)
- gui.impl.lobby.battle_matters.battle_matters_main_reward_view.ViewImpl - **DECLARES_METHOD** -> gui.impl.lobby.battle_matters.battle_matters_main_reward_view.ViewImpl.createContextMenu (Runtime class dictionary)
- gui.impl.lobby.battle_matters.battle_matters_main_reward_view.ViewImpl - **DECLARES_METHOD** -> gui.impl.lobby.battle_matters.battle_matters_main_reward_view.ViewImpl.createPopOverContent (Runtime class dictionary)
- gui.impl.lobby.battle_matters.battle_matters_main_reward_view.ViewImpl - **DECLARES_METHOD** -> gui.impl.lobby.battle_matters.battle_matters_main_reward_view.ViewImpl.prepareBackportTooltipArgs (Runtime class dictionary)
- gui.impl.lobby.battle_matters.battle_matters_main_reward_view.ViewImpl - **DECLARES_METHOD** -> gui.impl.lobby.battle_matters.battle_matters_main_reward_view.ViewImpl._onLoading (Runtime class dictionary)
- gui.impl.lobby.battle_matters.battle_matters_main_reward_view.ViewImpl - **DECLARES_METHOD** -> gui.impl.lobby.battle_matters.battle_matters_main_reward_view.ViewImpl.createContextMenuContent (Runtime class dictionary)
- gui.impl.lobby.battle_matters.battle_matters_main_reward_view.ViewImpl - **DECLARES_METHOD** -> gui.impl.lobby.battle_matters.battle_matters_main_reward_view.ViewImpl.createToolTip (Runtime class dictionary)
- gui.impl.lobby.battle_matters.battle_matters_main_reward_view.ViewImpl - **DECLARES_METHOD** -> gui.impl.lobby.battle_matters.battle_matters_main_reward_view.ViewImpl._getPopOverLayer (Runtime class dictionary)
- gui.impl.lobby.battle_matters.battle_matters_main_reward_view.ViewImpl - **DECLARES_METHOD** -> gui.impl.lobby.battle_matters.battle_matters_main_reward_view.ViewImpl.createToolTipContent (Runtime class dictionary)
- gui.impl.lobby.battle_matters.battle_matters_main_reward_view.ViewImpl - **DECLARES_METHOD** -> gui.impl.lobby.battle_matters.battle_matters_main_reward_view.ViewImpl._ViewImpl__createBackportPopOverContent (Runtime class dictionary)