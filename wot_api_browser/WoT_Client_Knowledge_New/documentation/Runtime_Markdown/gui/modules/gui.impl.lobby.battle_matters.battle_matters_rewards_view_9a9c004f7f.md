# gui.impl.lobby.battle_matters.battle_matters_rewards_view

- **Source:** REPL
- **Source Status:** CONFIRMED
- **Topic:** User Interface
- **Identifier:** REPL://module/gui.impl.lobby.battle_matters.battle_matters_rewards_view
- **Objects:** 191
- **Updated:** 2026-12-02 11:10:34

## Objects

### gui.impl.lobby.battle_matters.battle_matters_rewards_view

- Type: module
- Evidence Levels: CONFIRMED

**Representation:**

scripts/client/gui/impl/lobby/battle_matters/battle_matters_rewards_view.pyc

**Attributes and Metadata (JSON):**

{
  "attribute_count": 43, 
  "attribute_names": [
    "BackportTooltipWindow", 
    "BattleMattersRewardsView", 
    "BattleMattersRewardsViewModel", 
    "BattleMattersRewardsViewWindow", 
    "BattleMattersTokenTooltipView", 
    "CommonSoundSpaceSettings", 
    "IBattleMattersController", 
    "LobbyNotificationWindow", 
    "OrderedDict", 
    "R", 
    "RewardType", 
    "SequenceNumber", 
    "State", 
    "TankmenBonus", 
    "VehiclesBonus", 
    "ViewImpl", 
    "ViewSettings", 
    "WindowFlags", 
    "_CLIENT_REWARD_IDX", 
    "_logger", 
    "absolute_import", 
    "battleMattersSortKey", 
    "blueprintsSortKey", 
    "bonusesSortKey", 
    "dependency", 
    "first", 
    "getBattleMattersBonusPacker", 
    "getMergedBonusesFromDicts", 
    "getNonQuestBonuses", 
    "iteritems", 
    "logging", 
    "packMissionsBonusModelAndTooltipData", 
    "selectVehicleInHangar", 
    "showBattleMatters", 
    "showDelayedReward", 
    "showHangar", 
    "typing"
  ]
}

**Additional Topics:** Battle Logic, Equipment and Consumables, Progression and Economy

### gui.impl.lobby.battle_matters.battle_matters_rewards_view.BackportTooltipWindow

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

### gui.impl.lobby.battle_matters.battle_matters_rewards_view.BattleMattersRewardsView

- Type: class
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "attribute_count": 40, 
  "attribute_names": [
    "_BattleMattersRewardsView__battleMattersController", 
    "_BattleMattersRewardsView__cds", 
    "_BattleMattersRewardsView__delayedReward", 
    "_BattleMattersRewardsView__fillIntermediate", 
    "_BattleMattersRewardsView__fillRegular", 
    "_BattleMattersRewardsView__fillVehicles", 
    "_BattleMattersRewardsView__getBackportTooltipData", 
    "_BattleMattersRewardsView__getBonuses", 
    "_BattleMattersRewardsView__getState", 
    "_BattleMattersRewardsView__intermediateQuestID", 
    "_BattleMattersRewardsView__intermediateRewards", 
    "_BattleMattersRewardsView__isPairQuest", 
    "_BattleMattersRewardsView__isWithDelayed", 
    "_BattleMattersRewardsView__processBlueprints", 
    "_BattleMattersRewardsView__processDelayedBonuses", 
    "_BattleMattersRewardsView__processVehicles", 
    "_BattleMattersRewardsView__questOrder", 
    "_BattleMattersRewardsView__regularQuestID", 
    "_BattleMattersRewardsView__regularRewards", 
    "_BattleMattersRewardsView__sequenceNumber", 
    "_BattleMattersRewardsView__tooltipData", 
    "_COMMON_SOUND_SPACE", 
    "_abc_cache", 
    "_abc_negative_cache", 
    "_abc_negative_cache_version", 
    "_abc_registry", 
    "_getEvents", 
    "_onLoading", 
    "createToolTip", 
    "createToolTipContent", 
    "onChooseVehicle", 
    "onClose", 
    "onNextTask", 
    "onShowVehicle", 
    "viewModel"
  ], 
  "bases": [
    "gui.impl.pub.view_impl.ViewImpl"
  ]
}

**Additional Topics:** Battle Logic, Equipment and Consumables, Progression and Economy

### gui.impl.lobby.battle_matters.battle_matters_rewards_view.BattleMattersRewardsView._BattleMattersRewardsView__fillIntermediate

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, model, bonuses, packer)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.battle_matters.battle_matters_rewards_view.BattleMattersRewardsView"
}

**Additional Topics:** Battle Logic, Equipment and Consumables, Progression and Economy

### gui.impl.lobby.battle_matters.battle_matters_rewards_view.BattleMattersRewardsView._BattleMattersRewardsView__fillRegular

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, model, bonuses, packer)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.battle_matters.battle_matters_rewards_view.BattleMattersRewardsView"
}

**Additional Topics:** Battle Logic, Equipment and Consumables, Progression and Economy

### gui.impl.lobby.battle_matters.battle_matters_rewards_view.BattleMattersRewardsView._BattleMattersRewardsView__fillVehicles

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, model, vehicles, packer)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.battle_matters.battle_matters_rewards_view.BattleMattersRewardsView"
}

**Additional Topics:** Battle Logic, Equipment and Consumables, Progression and Economy, Vehicles

### gui.impl.lobby.battle_matters.battle_matters_rewards_view.BattleMattersRewardsView._BattleMattersRewardsView__getBackportTooltipData

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, event)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.battle_matters.battle_matters_rewards_view.BattleMattersRewardsView"
}

**Additional Topics:** Battle Logic, Equipment and Consumables, Progression and Economy

### gui.impl.lobby.battle_matters.battle_matters_rewards_view.BattleMattersRewardsView._BattleMattersRewardsView__getBonuses

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (rewards)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.battle_matters.battle_matters_rewards_view.BattleMattersRewardsView"
}

**Additional Topics:** Battle Logic, Equipment and Consumables, Progression and Economy

### gui.impl.lobby.battle_matters.battle_matters_rewards_view.BattleMattersRewardsView._BattleMattersRewardsView__getState

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.battle_matters.battle_matters_rewards_view.BattleMattersRewardsView"
}

**Additional Topics:** Battle Logic, Equipment and Consumables, Progression and Economy

### gui.impl.lobby.battle_matters.battle_matters_rewards_view.BattleMattersRewardsView._BattleMattersRewardsView__processBlueprints

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, bonuses)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.battle_matters.battle_matters_rewards_view.BattleMattersRewardsView"
}

**Additional Topics:** Battle Logic, Equipment and Consumables, Platform and System Integration, Progression and Economy

### gui.impl.lobby.battle_matters.battle_matters_rewards_view.BattleMattersRewardsView._BattleMattersRewardsView__processDelayedBonuses

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, bonuses)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.battle_matters.battle_matters_rewards_view.BattleMattersRewardsView"
}

**Additional Topics:** Battle Logic, Equipment and Consumables, Platform and System Integration, Progression and Economy

### gui.impl.lobby.battle_matters.battle_matters_rewards_view.BattleMattersRewardsView._BattleMattersRewardsView__processVehicles

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.battle_matters.battle_matters_rewards_view.BattleMattersRewardsView"
}

**Additional Topics:** Battle Logic, Equipment and Consumables, Platform and System Integration, Progression and Economy

### gui.impl.lobby.battle_matters.battle_matters_rewards_view.BattleMattersRewardsView._getEvents

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.battle_matters.battle_matters_rewards_view.BattleMattersRewardsView"
}

**Additional Topics:** Battle Logic, Equipment and Consumables, Events and Handlers, Progression and Economy

### gui.impl.lobby.battle_matters.battle_matters_rewards_view.BattleMattersRewardsView._onLoading

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, *args, **kwargs)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.battle_matters.battle_matters_rewards_view.BattleMattersRewardsView"
}

**Additional Topics:** Battle Logic, Equipment and Consumables, Progression and Economy

### gui.impl.lobby.battle_matters.battle_matters_rewards_view.BattleMattersRewardsView.createToolTip

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, event)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.battle_matters.battle_matters_rewards_view.BattleMattersRewardsView"
}

**Additional Topics:** Battle Logic, Equipment and Consumables, Progression and Economy

### gui.impl.lobby.battle_matters.battle_matters_rewards_view.BattleMattersRewardsView.createToolTipContent

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, event, contentID)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.battle_matters.battle_matters_rewards_view.BattleMattersRewardsView"
}

**Additional Topics:** Battle Logic, Equipment and Consumables, Progression and Economy

### gui.impl.lobby.battle_matters.battle_matters_rewards_view.BattleMattersRewardsView.onChooseVehicle

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.battle_matters.battle_matters_rewards_view.BattleMattersRewardsView"
}

**Additional Topics:** Battle Logic, Equipment and Consumables, Progression and Economy, Vehicles

### gui.impl.lobby.battle_matters.battle_matters_rewards_view.BattleMattersRewardsView.onClose

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.battle_matters.battle_matters_rewards_view.BattleMattersRewardsView"
}

**Additional Topics:** Battle Logic, Equipment and Consumables, Progression and Economy

### gui.impl.lobby.battle_matters.battle_matters_rewards_view.BattleMattersRewardsView.onNextTask

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.battle_matters.battle_matters_rewards_view.BattleMattersRewardsView"
}

**Additional Topics:** Battle Logic, Equipment and Consumables, Progression and Economy

### gui.impl.lobby.battle_matters.battle_matters_rewards_view.BattleMattersRewardsView.onShowVehicle

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.battle_matters.battle_matters_rewards_view.BattleMattersRewardsView"
}

**Additional Topics:** Battle Logic, Equipment and Consumables, Progression and Economy, Vehicles

### gui.impl.lobby.battle_matters.battle_matters_rewards_view.BattleMattersRewardsView.viewModel

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.impl.lobby.battle_matters.battle_matters_rewards_view.BattleMattersRewardsView"
}

**Additional Topics:** Battle Logic, Battle Modes and Scenarios, Equipment and Consumables, Progression and Economy

### gui.impl.lobby.battle_matters.battle_matters_rewards_view.BattleMattersRewardsViewModel

- Type: class
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "attribute_count": 26, 
  "attribute_names": [
    "ARG_REWARD_INDEX", 
    "ARG_REWARD_TYPE", 
    "_initialize", 
    "getIntermediateRewards", 
    "getIntermediateRewardsType", 
    "getQuestNumber", 
    "getRegularRewards", 
    "getRegularRewardsType", 
    "getRewardViewsSequenceNumber", 
    "getState", 
    "getVehicles", 
    "getVehiclesType", 
    "onChooseVehicle", 
    "onClose", 
    "onNextTask", 
    "onShowVehicle", 
    "setIntermediateRewards", 
    "setQuestNumber", 
    "setRegularRewards", 
    "setRewardViewsSequenceNumber", 
    "setState", 
    "setVehicles"
  ], 
  "bases": [
    "frameworks.wulf.view.view_model.ViewModel"
  ]
}

**Additional Topics:** Battle Logic, Battle Modes and Scenarios, Equipment and Consumables, Progression and Economy

### gui.impl.lobby.battle_matters.battle_matters_rewards_view.BattleMattersRewardsViewModel._initialize

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.battle_matters.battle_matters_rewards_view.BattleMattersRewardsViewModel"
}

**Additional Topics:** Battle Logic, Battle Modes and Scenarios, Equipment and Consumables, Progression and Economy

### gui.impl.lobby.battle_matters.battle_matters_rewards_view.BattleMattersRewardsViewModel.getIntermediateRewards

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.battle_matters.battle_matters_rewards_view.BattleMattersRewardsViewModel"
}

**Additional Topics:** Battle Logic, Battle Modes and Scenarios, Equipment and Consumables, Progression and Economy

### gui.impl.lobby.battle_matters.battle_matters_rewards_view.BattleMattersRewardsViewModel.getIntermediateRewardsType

- Type: method
- Evidence Levels: CONFIRMED
- Signature: ()

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.battle_matters.battle_matters_rewards_view.BattleMattersRewardsViewModel"
}

**Additional Topics:** Battle Logic, Battle Modes and Scenarios, Equipment and Consumables, Progression and Economy

### gui.impl.lobby.battle_matters.battle_matters_rewards_view.BattleMattersRewardsViewModel.getQuestNumber

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.battle_matters.battle_matters_rewards_view.BattleMattersRewardsViewModel"
}

**Additional Topics:** Battle Logic, Battle Modes and Scenarios, Equipment and Consumables, Missions and Objectives

### gui.impl.lobby.battle_matters.battle_matters_rewards_view.BattleMattersRewardsViewModel.getRegularRewards

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.battle_matters.battle_matters_rewards_view.BattleMattersRewardsViewModel"
}

**Additional Topics:** Battle Logic, Battle Modes and Scenarios, Equipment and Consumables, Progression and Economy

### gui.impl.lobby.battle_matters.battle_matters_rewards_view.BattleMattersRewardsViewModel.getRegularRewardsType

- Type: method
- Evidence Levels: CONFIRMED
- Signature: ()

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.battle_matters.battle_matters_rewards_view.BattleMattersRewardsViewModel"
}

**Additional Topics:** Battle Logic, Battle Modes and Scenarios, Equipment and Consumables, Progression and Economy

### gui.impl.lobby.battle_matters.battle_matters_rewards_view.BattleMattersRewardsViewModel.getRewardViewsSequenceNumber

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.battle_matters.battle_matters_rewards_view.BattleMattersRewardsViewModel"
}

**Additional Topics:** Battle Logic, Battle Modes and Scenarios, Equipment and Consumables, Progression and Economy

### gui.impl.lobby.battle_matters.battle_matters_rewards_view.BattleMattersRewardsViewModel.getState

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.battle_matters.battle_matters_rewards_view.BattleMattersRewardsViewModel"
}

**Additional Topics:** Battle Logic, Battle Modes and Scenarios, Equipment and Consumables, Progression and Economy

### gui.impl.lobby.battle_matters.battle_matters_rewards_view.BattleMattersRewardsViewModel.getVehicles

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.battle_matters.battle_matters_rewards_view.BattleMattersRewardsViewModel"
}

**Additional Topics:** Battle Logic, Battle Modes and Scenarios, Equipment and Consumables, Progression and Economy

### gui.impl.lobby.battle_matters.battle_matters_rewards_view.BattleMattersRewardsViewModel.getVehiclesType

- Type: method
- Evidence Levels: CONFIRMED
- Signature: ()

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.battle_matters.battle_matters_rewards_view.BattleMattersRewardsViewModel"
}

**Additional Topics:** Battle Logic, Battle Modes and Scenarios, Equipment and Consumables, Progression and Economy

### gui.impl.lobby.battle_matters.battle_matters_rewards_view.BattleMattersRewardsViewModel.setIntermediateRewards

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, value)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.battle_matters.battle_matters_rewards_view.BattleMattersRewardsViewModel"
}

**Additional Topics:** Battle Logic, Battle Modes and Scenarios, Equipment and Consumables, Progression and Economy

### gui.impl.lobby.battle_matters.battle_matters_rewards_view.BattleMattersRewardsViewModel.setQuestNumber

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, value)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.battle_matters.battle_matters_rewards_view.BattleMattersRewardsViewModel"
}

**Additional Topics:** Battle Logic, Battle Modes and Scenarios, Equipment and Consumables, Missions and Objectives

### gui.impl.lobby.battle_matters.battle_matters_rewards_view.BattleMattersRewardsViewModel.setRegularRewards

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, value)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.battle_matters.battle_matters_rewards_view.BattleMattersRewardsViewModel"
}

**Additional Topics:** Battle Logic, Battle Modes and Scenarios, Equipment and Consumables, Progression and Economy

### gui.impl.lobby.battle_matters.battle_matters_rewards_view.BattleMattersRewardsViewModel.setRewardViewsSequenceNumber

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, value)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.battle_matters.battle_matters_rewards_view.BattleMattersRewardsViewModel"
}

**Additional Topics:** Battle Logic, Battle Modes and Scenarios, Equipment and Consumables, Progression and Economy

### gui.impl.lobby.battle_matters.battle_matters_rewards_view.BattleMattersRewardsViewModel.setState

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, value)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.battle_matters.battle_matters_rewards_view.BattleMattersRewardsViewModel"
}

**Additional Topics:** Battle Logic, Battle Modes and Scenarios, Equipment and Consumables, Progression and Economy

### gui.impl.lobby.battle_matters.battle_matters_rewards_view.BattleMattersRewardsViewModel.setVehicles

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, value)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.battle_matters.battle_matters_rewards_view.BattleMattersRewardsViewModel"
}

**Additional Topics:** Battle Logic, Battle Modes and Scenarios, Equipment and Consumables, Progression and Economy

### gui.impl.lobby.battle_matters.battle_matters_rewards_view.BattleMattersRewardsViewWindow

- Type: class
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "attribute_count": 4, 
  "attribute_names": [], 
  "bases": [
    "gui.impl.pub.lobby_window.LobbyNotificationWindow"
  ]
}

### gui.impl.lobby.battle_matters.battle_matters_rewards_view.BattleMattersTokenTooltipView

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

**Additional Topics:** Battle Logic, Equipment and Consumables, Progression and Economy

### gui.impl.lobby.battle_matters.battle_matters_rewards_view.BattleMattersTokenTooltipView._onLoading

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.battle_matters.battle_matters_rewards_view.BattleMattersTokenTooltipView"
}

**Additional Topics:** Battle Logic, Equipment and Consumables, Progression and Economy

### gui.impl.lobby.battle_matters.battle_matters_rewards_view.BattleMattersTokenTooltipView.viewModel

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.impl.lobby.battle_matters.battle_matters_rewards_view.BattleMattersTokenTooltipView"
}

**Additional Topics:** Battle Logic, Battle Modes and Scenarios, Equipment and Consumables, Progression and Economy

### gui.impl.lobby.battle_matters.battle_matters_rewards_view.CommonSoundSpaceSettings

- Type: class
- Evidence Levels: CONFIRMED

**Documentation:**

CommonSoundSpaceSettings(name, entranceStates, exitStates, persistentSounds, stoppableSounds, priorities, autoStart, enterEvent, exitEvent, parentSpace)

**Attributes and Metadata (JSON):**

{
  "attribute_count": 22, 
  "attribute_names": [
    "_asdict", 
    "_fields", 
    "_make", 
    "_replace", 
    "autoStart", 
    "enterEvent", 
    "entranceStates", 
    "exitEvent", 
    "exitStates", 
    "name", 
    "parentSpace", 
    "persistentSounds", 
    "priorities", 
    "stoppableSounds"
  ], 
  "bases": [
    "__builtin__.tuple"
  ]
}

**Additional Topics:** Sound and Audio, Battle Logic, Equipment and Consumables, Events and Handlers

### gui.impl.lobby.battle_matters.battle_matters_rewards_view.CommonSoundSpaceSettings._asdict

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (t)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.battle_matters.battle_matters_rewards_view.CommonSoundSpaceSettings"
}

**Additional Topics:** Sound and Audio, Battle Logic, Equipment and Consumables, Progression and Economy

### gui.impl.lobby.battle_matters.battle_matters_rewards_view.CommonSoundSpaceSettings._make

- Type: method
- Evidence Levels: CONFIRMED

**Documentation:**

Make a new CommonSoundSpaceSettings object from a sequence or iterable

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.battle_matters.battle_matters_rewards_view.CommonSoundSpaceSettings"
}

**Additional Topics:** Sound and Audio, Battle Logic, Equipment and Consumables, Progression and Economy

### gui.impl.lobby.battle_matters.battle_matters_rewards_view.CommonSoundSpaceSettings._replace

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (_self, **kwds)

**Documentation:**

Return a new CommonSoundSpaceSettings object replacing specified fields with new values

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.battle_matters.battle_matters_rewards_view.CommonSoundSpaceSettings"
}

**Additional Topics:** Sound and Audio, Battle Logic, Equipment and Consumables, Progression and Economy

### gui.impl.lobby.battle_matters.battle_matters_rewards_view.CommonSoundSpaceSettings.autoStart

- Type: property
- Evidence Levels: CONFIRMED

**Documentation:**

Alias for field number 6

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.impl.lobby.battle_matters.battle_matters_rewards_view.CommonSoundSpaceSettings"
}

**Additional Topics:** Sound and Audio, Battle Logic, Equipment and Consumables, Progression and Economy

### gui.impl.lobby.battle_matters.battle_matters_rewards_view.CommonSoundSpaceSettings.enterEvent

- Type: property
- Evidence Levels: CONFIRMED

**Documentation:**

Alias for field number 7

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.impl.lobby.battle_matters.battle_matters_rewards_view.CommonSoundSpaceSettings"
}

**Additional Topics:** Sound and Audio, Battle Logic, Equipment and Consumables, Events and Handlers

### gui.impl.lobby.battle_matters.battle_matters_rewards_view.CommonSoundSpaceSettings.entranceStates

- Type: property
- Evidence Levels: CONFIRMED

**Documentation:**

Alias for field number 1

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.impl.lobby.battle_matters.battle_matters_rewards_view.CommonSoundSpaceSettings"
}

**Additional Topics:** Sound and Audio, Battle Logic, Equipment and Consumables, Progression and Economy

### gui.impl.lobby.battle_matters.battle_matters_rewards_view.CommonSoundSpaceSettings.exitEvent

- Type: property
- Evidence Levels: CONFIRMED

**Documentation:**

Alias for field number 8

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.impl.lobby.battle_matters.battle_matters_rewards_view.CommonSoundSpaceSettings"
}

**Additional Topics:** Sound and Audio, Battle Logic, Equipment and Consumables, Events and Handlers

### gui.impl.lobby.battle_matters.battle_matters_rewards_view.CommonSoundSpaceSettings.exitStates

- Type: property
- Evidence Levels: CONFIRMED

**Documentation:**

Alias for field number 2

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.impl.lobby.battle_matters.battle_matters_rewards_view.CommonSoundSpaceSettings"
}

**Additional Topics:** Sound and Audio, Battle Logic, Equipment and Consumables, Progression and Economy

### gui.impl.lobby.battle_matters.battle_matters_rewards_view.CommonSoundSpaceSettings.name

- Type: property
- Evidence Levels: CONFIRMED

**Documentation:**

Alias for field number 0

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.impl.lobby.battle_matters.battle_matters_rewards_view.CommonSoundSpaceSettings"
}

**Additional Topics:** Sound and Audio, Battle Logic, Equipment and Consumables, Progression and Economy

### gui.impl.lobby.battle_matters.battle_matters_rewards_view.CommonSoundSpaceSettings.parentSpace

- Type: property
- Evidence Levels: CONFIRMED

**Documentation:**

Alias for field number 9

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.impl.lobby.battle_matters.battle_matters_rewards_view.CommonSoundSpaceSettings"
}

**Additional Topics:** Sound and Audio, Battle Logic, Equipment and Consumables, Progression and Economy

### gui.impl.lobby.battle_matters.battle_matters_rewards_view.CommonSoundSpaceSettings.persistentSounds

- Type: property
- Evidence Levels: CONFIRMED

**Documentation:**

Alias for field number 3

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.impl.lobby.battle_matters.battle_matters_rewards_view.CommonSoundSpaceSettings"
}

**Additional Topics:** Sound and Audio, Battle Logic, Equipment and Consumables, Progression and Economy

### gui.impl.lobby.battle_matters.battle_matters_rewards_view.CommonSoundSpaceSettings.priorities

- Type: property
- Evidence Levels: CONFIRMED

**Documentation:**

Alias for field number 5

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.impl.lobby.battle_matters.battle_matters_rewards_view.CommonSoundSpaceSettings"
}

**Additional Topics:** Sound and Audio, Battle Logic, Equipment and Consumables, Progression and Economy

### gui.impl.lobby.battle_matters.battle_matters_rewards_view.CommonSoundSpaceSettings.stoppableSounds

- Type: property
- Evidence Levels: CONFIRMED

**Documentation:**

Alias for field number 4

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.impl.lobby.battle_matters.battle_matters_rewards_view.CommonSoundSpaceSettings"
}

**Additional Topics:** Sound and Audio, Battle Logic, Equipment and Consumables, Progression and Economy

### gui.impl.lobby.battle_matters.battle_matters_rewards_view.IBattleMattersController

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

### gui.impl.lobby.battle_matters.battle_matters_rewards_view.IBattleMattersController.fini

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.battle_matters.battle_matters_rewards_view.IBattleMattersController"
}

**Additional Topics:** Battle Logic, Entities and Components, Equipment and Consumables, Progression and Economy

### gui.impl.lobby.battle_matters.battle_matters_rewards_view.IBattleMattersController.getBattleMattersQuests

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.battle_matters.battle_matters_rewards_view.IBattleMattersController"
}

**Additional Topics:** Battle Logic, Entities and Components, Equipment and Consumables, Missions and Objectives

### gui.impl.lobby.battle_matters.battle_matters_rewards_view.IBattleMattersController.getCompensationBattleMattersQuests

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.battle_matters.battle_matters_rewards_view.IBattleMattersController"
}

**Additional Topics:** Battle Logic, Entities and Components, Equipment and Consumables, Missions and Objectives

### gui.impl.lobby.battle_matters.battle_matters_rewards_view.IBattleMattersController.getCompletedBattleMattersQuests

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.battle_matters.battle_matters_rewards_view.IBattleMattersController"
}

**Additional Topics:** Battle Logic, Entities and Components, Equipment and Consumables, Missions and Objectives

### gui.impl.lobby.battle_matters.battle_matters_rewards_view.IBattleMattersController.getCompletedBattleMattersQuestsCount

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.battle_matters.battle_matters_rewards_view.IBattleMattersController"
}

**Additional Topics:** Battle Logic, Entities and Components, Equipment and Consumables, Missions and Objectives

### gui.impl.lobby.battle_matters.battle_matters_rewards_view.IBattleMattersController.getCountBattleMattersQuests

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.battle_matters.battle_matters_rewards_view.IBattleMattersController"
}

**Additional Topics:** Battle Logic, Entities and Components, Equipment and Consumables, Missions and Objectives

### gui.impl.lobby.battle_matters.battle_matters_rewards_view.IBattleMattersController.getCurrentQuest

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.battle_matters.battle_matters_rewards_view.IBattleMattersController"
}

**Additional Topics:** Battle Logic, Entities and Components, Equipment and Consumables, Missions and Objectives

### gui.impl.lobby.battle_matters.battle_matters_rewards_view.IBattleMattersController.getDelayedRewardCurrencyToken

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.battle_matters.battle_matters_rewards_view.IBattleMattersController"
}

**Additional Topics:** Progression and Economy, Battle Logic, Entities and Components, Equipment and Consumables

### gui.impl.lobby.battle_matters.battle_matters_rewards_view.IBattleMattersController.getDelayedRewardToken

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.battle_matters.battle_matters_rewards_view.IBattleMattersController"
}

**Additional Topics:** Battle Logic, Entities and Components, Equipment and Consumables, Progression and Economy

### gui.impl.lobby.battle_matters.battle_matters_rewards_view.IBattleMattersController.getFinalQuest

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.battle_matters.battle_matters_rewards_view.IBattleMattersController"
}

**Additional Topics:** Battle Logic, Entities and Components, Equipment and Consumables, Missions and Objectives

### gui.impl.lobby.battle_matters.battle_matters_rewards_view.IBattleMattersController.getIntermediateQuests

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.battle_matters.battle_matters_rewards_view.IBattleMattersController"
}

**Additional Topics:** Battle Logic, Entities and Components, Equipment and Consumables, Missions and Objectives

### gui.impl.lobby.battle_matters.battle_matters_rewards_view.IBattleMattersController.getNotCompletedBattleMattersQuests

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.battle_matters.battle_matters_rewards_view.IBattleMattersController"
}

**Additional Topics:** Battle Logic, Entities and Components, Equipment and Consumables, Missions and Objectives

### gui.impl.lobby.battle_matters.battle_matters_rewards_view.IBattleMattersController.getQuestByIdx

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, questIdx)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.battle_matters.battle_matters_rewards_view.IBattleMattersController"
}

**Additional Topics:** Battle Logic, Entities and Components, Equipment and Consumables, Missions and Objectives

### gui.impl.lobby.battle_matters.battle_matters_rewards_view.IBattleMattersController.getQuestProgress

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, quest)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.battle_matters.battle_matters_rewards_view.IBattleMattersController"
}

**Additional Topics:** Battle Logic, Entities and Components, Equipment and Consumables, Missions and Objectives

### gui.impl.lobby.battle_matters.battle_matters_rewards_view.IBattleMattersController.getQuestsWithDelayedReward

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.battle_matters.battle_matters_rewards_view.IBattleMattersController"
}

**Additional Topics:** Battle Logic, Entities and Components, Equipment and Consumables, Missions and Objectives

### gui.impl.lobby.battle_matters.battle_matters_rewards_view.IBattleMattersController.getRegularBattleMattersQuests

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.battle_matters.battle_matters_rewards_view.IBattleMattersController"
}

**Additional Topics:** Battle Logic, Entities and Components, Equipment and Consumables, Missions and Objectives

### gui.impl.lobby.battle_matters.battle_matters_rewards_view.IBattleMattersController.getSelectedVehicle

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.battle_matters.battle_matters_rewards_view.IBattleMattersController"
}

**Additional Topics:** Battle Logic, Entities and Components, Equipment and Consumables, Progression and Economy

### gui.impl.lobby.battle_matters.battle_matters_rewards_view.IBattleMattersController.hasAccessToken

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.battle_matters.battle_matters_rewards_view.IBattleMattersController"
}

**Additional Topics:** Battle Logic, Entities and Components, Equipment and Consumables, Progression and Economy

### gui.impl.lobby.battle_matters.battle_matters_rewards_view.IBattleMattersController.hasDelayedRewards

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.battle_matters.battle_matters_rewards_view.IBattleMattersController"
}

**Additional Topics:** Battle Logic, Entities and Components, Equipment and Consumables, Progression and Economy

### gui.impl.lobby.battle_matters.battle_matters_rewards_view.IBattleMattersController.hasDelayedRewardsInQuest

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, quest)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.battle_matters.battle_matters_rewards_view.IBattleMattersController"
}

**Additional Topics:** Battle Logic, Entities and Components, Equipment and Consumables, Missions and Objectives

### gui.impl.lobby.battle_matters.battle_matters_rewards_view.IBattleMattersController.hasLinkedIntermediateQuest

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, quest)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.battle_matters.battle_matters_rewards_view.IBattleMattersController"
}

**Additional Topics:** Battle Logic, Entities and Components, Equipment and Consumables, Missions and Objectives

### gui.impl.lobby.battle_matters.battle_matters_rewards_view.IBattleMattersController.init

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.battle_matters.battle_matters_rewards_view.IBattleMattersController"
}

**Additional Topics:** Battle Logic, Entities and Components, Equipment and Consumables, Progression and Economy

### gui.impl.lobby.battle_matters.battle_matters_rewards_view.IBattleMattersController.isActive

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.battle_matters.battle_matters_rewards_view.IBattleMattersController"
}

**Additional Topics:** Battle Logic, Entities and Components, Equipment and Consumables, Progression and Economy

### gui.impl.lobby.battle_matters.battle_matters_rewards_view.IBattleMattersController.isBattleMattersQuest

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (quest)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.battle_matters.battle_matters_rewards_view.IBattleMattersController"
}

**Additional Topics:** Battle Logic, Entities and Components, Equipment and Consumables, Missions and Objectives

### gui.impl.lobby.battle_matters.battle_matters_rewards_view.IBattleMattersController.isBattleMattersQuestID

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (questID)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.battle_matters.battle_matters_rewards_view.IBattleMattersController"
}

**Additional Topics:** Battle Logic, Entities and Components, Equipment and Consumables, Missions and Objectives

### gui.impl.lobby.battle_matters.battle_matters_rewards_view.IBattleMattersController.isCompensationBattleMattersQuest

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (quest)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.battle_matters.battle_matters_rewards_view.IBattleMattersController"
}

**Additional Topics:** Battle Logic, Entities and Components, Equipment and Consumables, Missions and Objectives

### gui.impl.lobby.battle_matters.battle_matters_rewards_view.IBattleMattersController.isCompensationBattleMattersQuestID

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (questID)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.battle_matters.battle_matters_rewards_view.IBattleMattersController"
}

**Additional Topics:** Battle Logic, Entities and Components, Equipment and Consumables, Missions and Objectives

### gui.impl.lobby.battle_matters.battle_matters_rewards_view.IBattleMattersController.isEnabled

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.battle_matters.battle_matters_rewards_view.IBattleMattersController"
}

**Additional Topics:** Battle Logic, Entities and Components, Equipment and Consumables, Progression and Economy

### gui.impl.lobby.battle_matters.battle_matters_rewards_view.IBattleMattersController.isFinalQuest

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, quest)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.battle_matters.battle_matters_rewards_view.IBattleMattersController"
}

**Additional Topics:** Battle Logic, Entities and Components, Equipment and Consumables, Missions and Objectives

### gui.impl.lobby.battle_matters.battle_matters_rewards_view.IBattleMattersController.isFinished

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.battle_matters.battle_matters_rewards_view.IBattleMattersController"
}

**Additional Topics:** Battle Logic, Entities and Components, Equipment and Consumables, Progression and Economy

### gui.impl.lobby.battle_matters.battle_matters_rewards_view.IBattleMattersController.isIntermediateBattleMattersQuest

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (quest)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.battle_matters.battle_matters_rewards_view.IBattleMattersController"
}

**Additional Topics:** Battle Logic, Entities and Components, Equipment and Consumables, Missions and Objectives

### gui.impl.lobby.battle_matters.battle_matters_rewards_view.IBattleMattersController.isIntermediateBattleMattersQuestID

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (questID)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.battle_matters.battle_matters_rewards_view.IBattleMattersController"
}

**Additional Topics:** Battle Logic, Entities and Components, Equipment and Consumables, Missions and Objectives

### gui.impl.lobby.battle_matters.battle_matters_rewards_view.IBattleMattersController.isPaused

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.battle_matters.battle_matters_rewards_view.IBattleMattersController"
}

**Additional Topics:** Battle Logic, Entities and Components, Equipment and Consumables, Progression and Economy

### gui.impl.lobby.battle_matters.battle_matters_rewards_view.IBattleMattersController.isRegularBattleMattersQuest

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (quest)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.battle_matters.battle_matters_rewards_view.IBattleMattersController"
}

**Additional Topics:** Battle Logic, Entities and Components, Equipment and Consumables, Missions and Objectives

### gui.impl.lobby.battle_matters.battle_matters_rewards_view.IBattleMattersController.isRegularBattleMattersQuestID

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (questID)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.battle_matters.battle_matters_rewards_view.IBattleMattersController"
}

**Additional Topics:** Battle Logic, Entities and Components, Equipment and Consumables, Missions and Objectives

### gui.impl.lobby.battle_matters.battle_matters_rewards_view.IBattleMattersController.progressWatcher

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.impl.lobby.battle_matters.battle_matters_rewards_view.IBattleMattersController"
}

**Additional Topics:** Battle Logic, Entities and Components, Equipment and Consumables, Progression and Economy

### gui.impl.lobby.battle_matters.battle_matters_rewards_view.IBattleMattersController.showAwardView

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.battle_matters.battle_matters_rewards_view.IBattleMattersController"
}

**Additional Topics:** Battle Logic, Entities and Components, Equipment and Consumables, Progression and Economy

### gui.impl.lobby.battle_matters.battle_matters_rewards_view.LobbyNotificationWindow

- Type: class
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "attribute_count": 8, 
  "attribute_names": [
    "_LobbyNotificationWindow__appLoader", 
    "_LobbyNotificationWindow__initialParent", 
    "_getParent", 
    "load"
  ], 
  "bases": [
    "gui.impl.pub.lobby_window.LobbyWindow"
  ]
}

### gui.impl.lobby.battle_matters.battle_matters_rewards_view.LobbyNotificationWindow._getParent

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, parent, content)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.battle_matters.battle_matters_rewards_view.LobbyNotificationWindow"
}

### gui.impl.lobby.battle_matters.battle_matters_rewards_view.LobbyNotificationWindow.load

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.battle_matters.battle_matters_rewards_view.LobbyNotificationWindow"
}

### gui.impl.lobby.battle_matters.battle_matters_rewards_view.OrderedDict

- Type: class
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "attribute_count": 33, 
  "attribute_names": [
    "_abc_cache", 
    "_abc_negative_cache", 
    "_abc_negative_cache_version", 
    "_abc_registry", 
    "clear", 
    "copy", 
    "fromkeys", 
    "items", 
    "iteritems", 
    "iterkeys", 
    "itervalues", 
    "keys", 
    "move_to_end", 
    "pop", 
    "popitem", 
    "setdefault", 
    "update", 
    "values"
  ], 
  "bases": [
    "__builtin__.dict", 
    "_abcoll.MutableMapping"
  ]
}

**Additional Topics:** Battle Logic, Equipment and Consumables, Progression and Economy

### gui.impl.lobby.battle_matters.battle_matters_rewards_view.OrderedDict.clear

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.battle_matters.battle_matters_rewards_view.OrderedDict"
}

**Additional Topics:** Battle Logic, Equipment and Consumables, Progression and Economy

### gui.impl.lobby.battle_matters.battle_matters_rewards_view.OrderedDict.copy

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.battle_matters.battle_matters_rewards_view.OrderedDict"
}

**Additional Topics:** Battle Logic, Equipment and Consumables, Progression and Economy

### gui.impl.lobby.battle_matters.battle_matters_rewards_view.OrderedDict.fromkeys

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.battle_matters.battle_matters_rewards_view.OrderedDict"
}

**Additional Topics:** Battle Logic, Equipment and Consumables, Progression and Economy

### gui.impl.lobby.battle_matters.battle_matters_rewards_view.OrderedDict.items

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.battle_matters.battle_matters_rewards_view.OrderedDict"
}

**Additional Topics:** Battle Logic, Equipment and Consumables, Progression and Economy

### gui.impl.lobby.battle_matters.battle_matters_rewards_view.OrderedDict.iteritems

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.battle_matters.battle_matters_rewards_view.OrderedDict"
}

**Additional Topics:** Battle Logic, Equipment and Consumables, Progression and Economy

### gui.impl.lobby.battle_matters.battle_matters_rewards_view.OrderedDict.iterkeys

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.battle_matters.battle_matters_rewards_view.OrderedDict"
}

**Additional Topics:** Battle Logic, Equipment and Consumables, Progression and Economy

### gui.impl.lobby.battle_matters.battle_matters_rewards_view.OrderedDict.itervalues

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.battle_matters.battle_matters_rewards_view.OrderedDict"
}

**Additional Topics:** Battle Logic, Equipment and Consumables, Progression and Economy

### gui.impl.lobby.battle_matters.battle_matters_rewards_view.OrderedDict.keys

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.battle_matters.battle_matters_rewards_view.OrderedDict"
}

**Additional Topics:** Battle Logic, Equipment and Consumables, Progression and Economy

### gui.impl.lobby.battle_matters.battle_matters_rewards_view.OrderedDict.move_to_end

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.battle_matters.battle_matters_rewards_view.OrderedDict"
}

**Additional Topics:** Battle Logic, Equipment and Consumables, Progression and Economy

### gui.impl.lobby.battle_matters.battle_matters_rewards_view.OrderedDict.pop

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.battle_matters.battle_matters_rewards_view.OrderedDict"
}

**Additional Topics:** Battle Logic, Equipment and Consumables, Progression and Economy

### gui.impl.lobby.battle_matters.battle_matters_rewards_view.OrderedDict.popitem

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.battle_matters.battle_matters_rewards_view.OrderedDict"
}

**Additional Topics:** Battle Logic, Equipment and Consumables, Progression and Economy

### gui.impl.lobby.battle_matters.battle_matters_rewards_view.OrderedDict.setdefault

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.battle_matters.battle_matters_rewards_view.OrderedDict"
}

**Additional Topics:** Battle Logic, Equipment and Consumables, Progression and Economy

### gui.impl.lobby.battle_matters.battle_matters_rewards_view.OrderedDict.update

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (*args, **kwds)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.battle_matters.battle_matters_rewards_view.OrderedDict"
}

**Additional Topics:** Battle Logic, Equipment and Consumables, Progression and Economy

### gui.impl.lobby.battle_matters.battle_matters_rewards_view.OrderedDict.values

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.battle_matters.battle_matters_rewards_view.OrderedDict"
}

**Additional Topics:** Battle Logic, Equipment and Consumables, Progression and Economy

### gui.impl.lobby.battle_matters.battle_matters_rewards_view.R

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

### gui.impl.lobby.battle_matters.battle_matters_rewards_view.RewardType

- Type: class
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "attribute_count": 14, 
  "attribute_names": [
    "INTERMEDIATE", 
    "REGULAR", 
    "VEHICLE", 
    "_member_map_", 
    "_member_names_", 
    "_member_type_", 
    "_value2member_map_"
  ], 
  "bases": [
    "enum.Enum"
  ]
}

**Additional Topics:** Battle Logic, Equipment and Consumables, Progression and Economy

### gui.impl.lobby.battle_matters.battle_matters_rewards_view.RewardType._member_type_

- Type: method
- Evidence Levels: CONFIRMED

**Documentation:**

The most base type

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.battle_matters.battle_matters_rewards_view.RewardType"
}

**Additional Topics:** Battle Logic, Equipment and Consumables, Progression and Economy

### gui.impl.lobby.battle_matters.battle_matters_rewards_view.SequenceNumber

- Type: class
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "attribute_count": 15, 
  "attribute_names": [
    "FIRST", 
    "LAST", 
    "MIDDLE", 
    "SINGLE", 
    "_member_map_", 
    "_member_names_", 
    "_member_type_", 
    "_value2member_map_"
  ], 
  "bases": [
    "enum.Enum"
  ]
}

**Additional Topics:** Battle Logic, Equipment and Consumables, Progression and Economy

### gui.impl.lobby.battle_matters.battle_matters_rewards_view.SequenceNumber._member_type_

- Type: method
- Evidence Levels: CONFIRMED

**Documentation:**

The most base type

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.battle_matters.battle_matters_rewards_view.SequenceNumber"
}

**Additional Topics:** Battle Logic, Equipment and Consumables, Progression and Economy

### gui.impl.lobby.battle_matters.battle_matters_rewards_view.State

- Type: class
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "attribute_count": 23, 
  "attribute_names": [
    "FINAL", 
    "INTERMEDIATE", 
    "REGULAR", 
    "TOKEN", 
    "TOKENVEHICLE", 
    "_member_map_", 
    "_member_names_", 
    "_member_type_", 
    "_value2member_map_"
  ], 
  "bases": [
    "enum.IntEnum"
  ]
}

**Additional Topics:** Battle Logic, Equipment and Consumables, Progression and Economy

### gui.impl.lobby.battle_matters.battle_matters_rewards_view.State._member_type_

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
  "owner_class": "gui.impl.lobby.battle_matters.battle_matters_rewards_view.State"
}

**Additional Topics:** Battle Logic, Equipment and Consumables, Localization and Text, Progression and Economy

### gui.impl.lobby.battle_matters.battle_matters_rewards_view.TankmenBonus

- Type: class
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "attribute_count": 11, 
  "attribute_names": [
    "_TankmanInfoRecord", 
    "_makeTmanInfoByDescr", 
    "formatValue", 
    "getCount", 
    "getIcon", 
    "getTankmenData", 
    "getTankmenDataForCrew", 
    "getTankmenGroups", 
    "getTooltipIcon"
  ], 
  "bases": [
    "gui.server_events.bonuses.SimpleBonus"
  ]
}

**Additional Topics:** Battle Logic, Equipment and Consumables, Progression and Economy, Vehicles

### gui.impl.lobby.battle_matters.battle_matters_rewards_view.TankmenBonus._TankmanInfoRecord

- Type: method
- Evidence Levels: CONFIRMED

**Documentation:**

_TankmanInfoRecord(nationID, role, vehicleTypeID, firstNameID, fnGroupID, lastNameID, lnGroupID, iconID, iGroupID, isPremium, freeXP, skills, isFemale, freeSkills)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.battle_matters.battle_matters_rewards_view.TankmenBonus"
}

**Additional Topics:** Vehicles, Battle Logic, Crew and Skills, Equipment and Consumables

### gui.impl.lobby.battle_matters.battle_matters_rewards_view.TankmenBonus._makeTmanInfoByDescr

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (cls, td)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.battle_matters.battle_matters_rewards_view.TankmenBonus"
}

**Additional Topics:** Battle Logic, Equipment and Consumables, Progression and Economy, Vehicles

### gui.impl.lobby.battle_matters.battle_matters_rewards_view.TankmenBonus.formatValue

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.battle_matters.battle_matters_rewards_view.TankmenBonus"
}

**Additional Topics:** Battle Logic, Equipment and Consumables, Progression and Economy, Vehicles

### gui.impl.lobby.battle_matters.battle_matters_rewards_view.TankmenBonus.getCount

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.battle_matters.battle_matters_rewards_view.TankmenBonus"
}

**Additional Topics:** Battle Logic, Equipment and Consumables, Progression and Economy, Vehicles

### gui.impl.lobby.battle_matters.battle_matters_rewards_view.TankmenBonus.getIcon

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.battle_matters.battle_matters_rewards_view.TankmenBonus"
}

**Additional Topics:** Battle Logic, Equipment and Consumables, Progression and Economy, Vehicles

### gui.impl.lobby.battle_matters.battle_matters_rewards_view.TankmenBonus.getTankmenData

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.battle_matters.battle_matters_rewards_view.TankmenBonus"
}

**Additional Topics:** Battle Logic, Equipment and Consumables, Progression and Economy, Vehicles

### gui.impl.lobby.battle_matters.battle_matters_rewards_view.TankmenBonus.getTankmenDataForCrew

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (cls, vehCD, roleLevel)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.battle_matters.battle_matters_rewards_view.TankmenBonus"
}

**Additional Topics:** Battle Logic, Crew and Skills, Equipment and Consumables, Progression and Economy

### gui.impl.lobby.battle_matters.battle_matters_rewards_view.TankmenBonus.getTankmenGroups

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.battle_matters.battle_matters_rewards_view.TankmenBonus"
}

**Additional Topics:** Battle Logic, Equipment and Consumables, Progression and Economy, Vehicles

### gui.impl.lobby.battle_matters.battle_matters_rewards_view.TankmenBonus.getTooltipIcon

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.battle_matters.battle_matters_rewards_view.TankmenBonus"
}

**Additional Topics:** Battle Logic, Equipment and Consumables, Progression and Economy, Vehicles

### gui.impl.lobby.battle_matters.battle_matters_rewards_view.VehiclesBonus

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

### gui.impl.lobby.battle_matters.battle_matters_rewards_view.VehiclesBonus._VehiclesBonus__getCommonAwardsVOs

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.battle_matters.battle_matters_rewards_view.VehiclesBonus"
}

**Additional Topics:** Battle Logic, Equipment and Consumables, Progression and Economy, Vehicles

### gui.impl.lobby.battle_matters.battle_matters_rewards_view.VehiclesBonus._VehiclesBonus__getVehicleVO

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, vehicle, vehicleInfo, iconGetter)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.battle_matters.battle_matters_rewards_view.VehiclesBonus"
}

**Additional Topics:** Battle Logic, Equipment and Consumables, Progression and Economy, Vehicles

### gui.impl.lobby.battle_matters.battle_matters_rewards_view.VehiclesBonus._getWrappedBonusList

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.battle_matters.battle_matters_rewards_view.VehiclesBonus"
}

**Additional Topics:** Battle Logic, Equipment and Consumables, Progression and Economy, Vehicles

### gui.impl.lobby.battle_matters.battle_matters_rewards_view.VehiclesBonus.checkIsCompensatedVehicle

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, vehicle)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.battle_matters.battle_matters_rewards_view.VehiclesBonus"
}

**Additional Topics:** Battle Logic, Equipment and Consumables, Progression and Economy, Vehicles

### gui.impl.lobby.battle_matters.battle_matters_rewards_view.VehiclesBonus.compensation

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, vehicle, bonus)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.battle_matters.battle_matters_rewards_view.VehiclesBonus"
}

**Additional Topics:** Battle Logic, Equipment and Consumables, Progression and Economy, Vehicles

### gui.impl.lobby.battle_matters.battle_matters_rewards_view.VehiclesBonus.format

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.battle_matters.battle_matters_rewards_view.VehiclesBonus"
}

**Additional Topics:** Battle Logic, Equipment and Consumables, Progression and Economy, Vehicles

### gui.impl.lobby.battle_matters.battle_matters_rewards_view.VehiclesBonus.formatValue

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.battle_matters.battle_matters_rewards_view.VehiclesBonus"
}

**Additional Topics:** Battle Logic, Equipment and Consumables, Progression and Economy, Vehicles

### gui.impl.lobby.battle_matters.battle_matters_rewards_view.VehiclesBonus.formattedList

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.battle_matters.battle_matters_rewards_view.VehiclesBonus"
}

**Additional Topics:** Battle Logic, Equipment and Consumables, Progression and Economy, Vehicles

### gui.impl.lobby.battle_matters.battle_matters_rewards_view.VehiclesBonus.getIcon

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.battle_matters.battle_matters_rewards_view.VehiclesBonus"
}

**Additional Topics:** Battle Logic, Equipment and Consumables, Progression and Economy, Vehicles

### gui.impl.lobby.battle_matters.battle_matters_rewards_view.VehiclesBonus.getIconLabel

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.battle_matters.battle_matters_rewards_view.VehiclesBonus"
}

**Additional Topics:** Battle Logic, Equipment and Consumables, Progression and Economy, Vehicles

### gui.impl.lobby.battle_matters.battle_matters_rewards_view.VehiclesBonus.getRentBattles

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (vehInfo)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.battle_matters.battle_matters_rewards_view.VehiclesBonus"
}

**Additional Topics:** Battle Logic, Equipment and Consumables, Progression and Economy, Vehicles

### gui.impl.lobby.battle_matters.battle_matters_rewards_view.VehiclesBonus.getRentCycle

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (vehInfo)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.battle_matters.battle_matters_rewards_view.VehiclesBonus"
}

**Additional Topics:** Battle Logic, Equipment and Consumables, Progression and Economy, Vehicles

### gui.impl.lobby.battle_matters.battle_matters_rewards_view.VehiclesBonus.getRentDays

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (vehInfo)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.battle_matters.battle_matters_rewards_view.VehiclesBonus"
}

**Additional Topics:** Battle Logic, Equipment and Consumables, Progression and Economy, Vehicles

### gui.impl.lobby.battle_matters.battle_matters_rewards_view.VehiclesBonus.getRentInfo

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, vehInfo)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.battle_matters.battle_matters_rewards_view.VehiclesBonus"
}

**Additional Topics:** Battle Logic, Equipment and Consumables, Progression and Economy, Vehicles

### gui.impl.lobby.battle_matters.battle_matters_rewards_view.VehiclesBonus.getRentSeason

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (vehInfo)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.battle_matters.battle_matters_rewards_view.VehiclesBonus"
}

**Additional Topics:** Battle Logic, Equipment and Consumables, Progression and Economy, Vehicles

### gui.impl.lobby.battle_matters.battle_matters_rewards_view.VehiclesBonus.getRentWins

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (vehInfo)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.battle_matters.battle_matters_rewards_view.VehiclesBonus"
}

**Additional Topics:** Battle Logic, Equipment and Consumables, Progression and Economy, Vehicles

### gui.impl.lobby.battle_matters.battle_matters_rewards_view.VehiclesBonus.getTmanRoleLevel

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (cls, vehInfo)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.battle_matters.battle_matters_rewards_view.VehiclesBonus"
}

**Additional Topics:** Battle Logic, Equipment and Consumables, Progression and Economy, Vehicles

### gui.impl.lobby.battle_matters.battle_matters_rewards_view.VehiclesBonus.getTooltipIcon

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.battle_matters.battle_matters_rewards_view.VehiclesBonus"
}

**Additional Topics:** Battle Logic, Equipment and Consumables, Progression and Economy, Vehicles

### gui.impl.lobby.battle_matters.battle_matters_rewards_view.VehiclesBonus.getVehicles

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.battle_matters.battle_matters_rewards_view.VehiclesBonus"
}

**Additional Topics:** Battle Logic, Equipment and Consumables, Progression and Economy, Vehicles

### gui.impl.lobby.battle_matters.battle_matters_rewards_view.VehiclesBonus.getVehiclesCrewBonuses

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.battle_matters.battle_matters_rewards_view.VehiclesBonus"
}

**Additional Topics:** Battle Logic, Crew and Skills, Equipment and Consumables, Progression and Economy

### gui.impl.lobby.battle_matters.battle_matters_rewards_view.VehiclesBonus.isNonZeroCompensation

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (cls, vehInfo)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.battle_matters.battle_matters_rewards_view.VehiclesBonus"
}

**Additional Topics:** Battle Logic, Equipment and Consumables, Progression and Economy, Vehicles

### gui.impl.lobby.battle_matters.battle_matters_rewards_view.VehiclesBonus.isRentVehicle

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, vehInfo)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.battle_matters.battle_matters_rewards_view.VehiclesBonus"
}

**Additional Topics:** Battle Logic, Equipment and Consumables, Progression and Economy, Vehicles

### gui.impl.lobby.battle_matters.battle_matters_rewards_view.VehiclesBonus.wrapToItemsPack

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.battle_matters.battle_matters_rewards_view.VehiclesBonus"
}

**Additional Topics:** Battle Logic, Equipment and Consumables, Progression and Economy, Vehicles

### gui.impl.lobby.battle_matters.battle_matters_rewards_view.ViewImpl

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

### gui.impl.lobby.battle_matters.battle_matters_rewards_view.ViewImpl._ViewImpl__createAdvancedTooltipContentWindow

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, event, parentWindow)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.battle_matters.battle_matters_rewards_view.ViewImpl"
}

### gui.impl.lobby.battle_matters.battle_matters_rewards_view.ViewImpl._ViewImpl__createBackportPopOverContent

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, event)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.battle_matters.battle_matters_rewards_view.ViewImpl"
}

**Additional Topics:** Battle Logic, Equipment and Consumables, Progression and Economy

### gui.impl.lobby.battle_matters.battle_matters_rewards_view.ViewImpl._ViewImpl__createSpecialTooltipContentWindow

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, event, parentWindow)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.battle_matters.battle_matters_rewards_view.ViewImpl"
}

### gui.impl.lobby.battle_matters.battle_matters_rewards_view.ViewImpl._finalize

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.battle_matters.battle_matters_rewards_view.ViewImpl"
}

**Additional Topics:** Battle Logic, Equipment and Consumables, Progression and Economy

### gui.impl.lobby.battle_matters.battle_matters_rewards_view.ViewImpl._getPopOverLayer

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.battle_matters.battle_matters_rewards_view.ViewImpl"
}

**Additional Topics:** Battle Logic, Equipment and Consumables, Progression and Economy

### gui.impl.lobby.battle_matters.battle_matters_rewards_view.ViewImpl._onLoading

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, *args, **kwargs)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.battle_matters.battle_matters_rewards_view.ViewImpl"
}

**Additional Topics:** Battle Logic, Equipment and Consumables, Progression and Economy

### gui.impl.lobby.battle_matters.battle_matters_rewards_view.ViewImpl.createContextMenu

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, event)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.battle_matters.battle_matters_rewards_view.ViewImpl"
}

**Additional Topics:** Battle Logic, Equipment and Consumables, Localization and Text, Progression and Economy

### gui.impl.lobby.battle_matters.battle_matters_rewards_view.ViewImpl.createContextMenuContent

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, event)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.battle_matters.battle_matters_rewards_view.ViewImpl"
}

**Additional Topics:** Battle Logic, Equipment and Consumables, Localization and Text, Progression and Economy

### gui.impl.lobby.battle_matters.battle_matters_rewards_view.ViewImpl.createPopOver

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, event)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.battle_matters.battle_matters_rewards_view.ViewImpl"
}

**Additional Topics:** Battle Logic, Equipment and Consumables, Progression and Economy

### gui.impl.lobby.battle_matters.battle_matters_rewards_view.ViewImpl.createPopOverContent

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, event)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.battle_matters.battle_matters_rewards_view.ViewImpl"
}

**Additional Topics:** Battle Logic, Equipment and Consumables, Progression and Economy

### gui.impl.lobby.battle_matters.battle_matters_rewards_view.ViewImpl.createToolTip

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, event)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.battle_matters.battle_matters_rewards_view.ViewImpl"
}

**Additional Topics:** Battle Logic, Equipment and Consumables, Progression and Economy

### gui.impl.lobby.battle_matters.battle_matters_rewards_view.ViewImpl.createToolTipContent

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, event, contentID)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.battle_matters.battle_matters_rewards_view.ViewImpl"
}

**Additional Topics:** Battle Logic, Equipment and Consumables, Progression and Economy

### gui.impl.lobby.battle_matters.battle_matters_rewards_view.ViewImpl.prepareBackportPopOverArgs

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, args)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.battle_matters.battle_matters_rewards_view.ViewImpl"
}

**Additional Topics:** Battle Logic, Equipment and Consumables, Progression and Economy

### gui.impl.lobby.battle_matters.battle_matters_rewards_view.ViewImpl.prepareBackportTooltipArgs

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, args)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.battle_matters.battle_matters_rewards_view.ViewImpl"
}

**Additional Topics:** Battle Logic, Equipment and Consumables, Progression and Economy

### gui.impl.lobby.battle_matters.battle_matters_rewards_view.ViewSettings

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

### gui.impl.lobby.battle_matters.battle_matters_rewards_view.ViewSettings.clear

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.battle_matters.battle_matters_rewards_view.ViewSettings"
}

**Additional Topics:** Battle Logic, Equipment and Consumables, Progression and Economy, Resources and Configuration

### gui.impl.lobby.battle_matters.battle_matters_rewards_view.ViewSettings.flags

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": true, 
  "owner_class": "gui.impl.lobby.battle_matters.battle_matters_rewards_view.ViewSettings"
}

**Additional Topics:** Battle Logic, Equipment and Consumables, Progression and Economy, Resources and Configuration

### gui.impl.lobby.battle_matters.battle_matters_rewards_view.ViewSettings.layoutID

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": true, 
  "owner_class": "gui.impl.lobby.battle_matters.battle_matters_rewards_view.ViewSettings"
}

**Additional Topics:** Battle Logic, Equipment and Consumables, Progression and Economy, Resources and Configuration

### gui.impl.lobby.battle_matters.battle_matters_rewards_view.ViewSettings.model

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": true, 
  "owner_class": "gui.impl.lobby.battle_matters.battle_matters_rewards_view.ViewSettings"
}

**Additional Topics:** Battle Logic, Battle Modes and Scenarios, Equipment and Consumables, Progression and Economy

### gui.impl.lobby.battle_matters.battle_matters_rewards_view.ViewSettings.proxy

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.impl.lobby.battle_matters.battle_matters_rewards_view.ViewSettings"
}

**Additional Topics:** Battle Logic, Equipment and Consumables, Progression and Economy, Resources and Configuration

### gui.impl.lobby.battle_matters.battle_matters_rewards_view.ViewSettings.sharedLayoutID

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": true, 
  "owner_class": "gui.impl.lobby.battle_matters.battle_matters_rewards_view.ViewSettings"
}

**Additional Topics:** Battle Logic, Equipment and Consumables, Progression and Economy, Resources and Configuration

### gui.impl.lobby.battle_matters.battle_matters_rewards_view.WindowFlags

- Type: class
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "attribute_count": 22, 
  "attribute_names": [
    "APP_MODAL", 
    "CONTEXT_MENU", 
    "DIALOG", 
    "DROP_DOWN", 
    "GLOBAL_WINDOW", 
    "MAIN_WINDOW", 
    "POP_OVER", 
    "SERVICE_WINDOW", 
    "SURFACE", 
    "TOOLTIP", 
    "UNDEFINED", 
    "WAITING", 
    "WINDOW", 
    "WINDOW_FULLSCREEN", 
    "WINDOW_MAXIMIZED", 
    "WINDOW_MINIMIZED", 
    "WINDOW_MODAL", 
    "WINDOW_MODALITY_MASK", 
    "WINDOW_STATE_MASK", 
    "WINDOW_TYPE_MASK"
  ], 
  "bases": [
    "shared_utils.CONST_CONTAINER"
  ]
}

### gui.impl.lobby.battle_matters.battle_matters_rewards_view._CLIENT_REWARD_IDX

- Type: constant
- Evidence Levels: CONFIRMED

**Representation:**

-1

**Attributes and Metadata (JSON):**

{
  "value_type": "__builtin__.int"
}

**Additional Topics:** Battle Logic, Client-Server Communication, Equipment and Consumables, Progression and Economy

### gui.impl.lobby.battle_matters.battle_matters_rewards_view._logger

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

### gui.impl.lobby.battle_matters.battle_matters_rewards_view.battleMattersSortKey

- Type: function
- Evidence Levels: CONFIRMED
- Signature: (rewardType)

**Attributes and Metadata (JSON):**

{
  "callable": true
}

**Additional Topics:** Battle Logic, Equipment and Consumables, Progression and Economy

### gui.impl.lobby.battle_matters.battle_matters_rewards_view.blueprintsSortKey

- Type: function
- Evidence Levels: CONFIRMED
- Signature: (bonus)

**Attributes and Metadata (JSON):**

{
  "callable": true
}

**Additional Topics:** Battle Logic, Equipment and Consumables, Progression and Economy

### gui.impl.lobby.battle_matters.battle_matters_rewards_view.bonusesSortKey

- Type: function
- Evidence Levels: CONFIRMED
- Signature: (bonus)

**Attributes and Metadata (JSON):**

{
  "callable": true
}

**Additional Topics:** Battle Logic, Equipment and Consumables, Progression and Economy

### gui.impl.lobby.battle_matters.battle_matters_rewards_view.first

- Type: function
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "callable": true
}

**Additional Topics:** Battle Logic, Equipment and Consumables, Progression and Economy

### gui.impl.lobby.battle_matters.battle_matters_rewards_view.getBattleMattersBonusPacker

- Type: function
- Evidence Levels: CONFIRMED
- Signature: ()

**Attributes and Metadata (JSON):**

{
  "callable": true
}

**Additional Topics:** Battle Logic, Equipment and Consumables, Progression and Economy

### gui.impl.lobby.battle_matters.battle_matters_rewards_view.getMergedBonusesFromDicts

- Type: function
- Evidence Levels: CONFIRMED
- Signature: (bonusesList)

**Attributes and Metadata (JSON):**

{
  "callable": true
}

**Additional Topics:** Battle Logic, Equipment and Consumables, Progression and Economy

### gui.impl.lobby.battle_matters.battle_matters_rewards_view.getNonQuestBonuses

- Type: function
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "callable": true
}

**Additional Topics:** Battle Logic, Equipment and Consumables, Missions and Objectives, Progression and Economy

### gui.impl.lobby.battle_matters.battle_matters_rewards_view.iteritems

- Type: function
- Evidence Levels: CONFIRMED
- Signature: (obj, **kwargs)

**Attributes and Metadata (JSON):**

{
  "callable": true
}

**Additional Topics:** Battle Logic, Equipment and Consumables, Progression and Economy

### gui.impl.lobby.battle_matters.battle_matters_rewards_view.packMissionsBonusModelAndTooltipData

- Type: function
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "callable": true
}

**Additional Topics:** Battle Logic, Battle Modes and Scenarios, Equipment and Consumables, Missions and Objectives

### gui.impl.lobby.battle_matters.battle_matters_rewards_view.selectVehicleInHangar

- Type: function
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "callable": true
}

**Additional Topics:** Battle Logic, Equipment and Consumables, Hangar and Garage, Progression and Economy

### gui.impl.lobby.battle_matters.battle_matters_rewards_view.showBattleMatters

- Type: function
- Evidence Levels: CONFIRMED
- Signature: ()

**Attributes and Metadata (JSON):**

{
  "callable": true
}

**Additional Topics:** Battle Logic, Equipment and Consumables, Progression and Economy

### gui.impl.lobby.battle_matters.battle_matters_rewards_view.showDelayedReward

- Type: function
- Evidence Levels: CONFIRMED
- Signature: ()

**Attributes and Metadata (JSON):**

{
  "callable": true
}

**Additional Topics:** Battle Logic, Equipment and Consumables, Progression and Economy, Timers and Scheduling

### gui.impl.lobby.battle_matters.battle_matters_rewards_view.showHangar

- Type: function
- Evidence Levels: CONFIRMED
- Signature: ()

**Attributes and Metadata (JSON):**

{
  "callable": true
}

**Additional Topics:** Battle Logic, Equipment and Consumables, Hangar and Garage, Progression and Economy

## Relationships

- gui.impl.lobby.battle_matters.battle_matters_rewards_view.BackportTooltipWindow - **INHERITS** -> gui.impl.pub.window_impl.WindowImpl (Runtime class __bases__)
- gui.impl.lobby.battle_matters.battle_matters_rewards_view.BattleMattersRewardsViewModel - **INHERITS** -> frameworks.wulf.view.view_model.ViewModel (Runtime class __bases__)
- gui.impl.lobby.battle_matters.battle_matters_rewards_view.BattleMattersRewardsViewModel - **DECLARES_METHOD** -> gui.impl.lobby.battle_matters.battle_matters_rewards_view.BattleMattersRewardsViewModel.getState (Runtime class dictionary)
- gui.impl.lobby.battle_matters.battle_matters_rewards_view.BattleMattersRewardsViewModel - **DECLARES_METHOD** -> gui.impl.lobby.battle_matters.battle_matters_rewards_view.BattleMattersRewardsViewModel.getRegularRewards (Runtime class dictionary)
- gui.impl.lobby.battle_matters.battle_matters_rewards_view.BattleMattersRewardsViewModel - **DECLARES_METHOD** -> gui.impl.lobby.battle_matters.battle_matters_rewards_view.BattleMattersRewardsViewModel.setVehicles (Runtime class dictionary)
- gui.impl.lobby.battle_matters.battle_matters_rewards_view.BattleMattersRewardsViewModel - **DECLARES_METHOD** -> gui.impl.lobby.battle_matters.battle_matters_rewards_view.BattleMattersRewardsViewModel.getIntermediateRewardsType (Runtime class dictionary)
- gui.impl.lobby.battle_matters.battle_matters_rewards_view.BattleMattersRewardsViewModel - **DECLARES_METHOD** -> gui.impl.lobby.battle_matters.battle_matters_rewards_view.BattleMattersRewardsViewModel.getVehiclesType (Runtime class dictionary)
- gui.impl.lobby.battle_matters.battle_matters_rewards_view.BattleMattersRewardsViewModel - **DECLARES_METHOD** -> gui.impl.lobby.battle_matters.battle_matters_rewards_view.BattleMattersRewardsViewModel.getQuestNumber (Runtime class dictionary)
- gui.impl.lobby.battle_matters.battle_matters_rewards_view.BattleMattersRewardsViewModel - **DECLARES_METHOD** -> gui.impl.lobby.battle_matters.battle_matters_rewards_view.BattleMattersRewardsViewModel.setState (Runtime class dictionary)
- gui.impl.lobby.battle_matters.battle_matters_rewards_view.BattleMattersRewardsViewModel - **DECLARES_METHOD** -> gui.impl.lobby.battle_matters.battle_matters_rewards_view.BattleMattersRewardsViewModel.getIntermediateRewards (Runtime class dictionary)
- gui.impl.lobby.battle_matters.battle_matters_rewards_view.BattleMattersRewardsViewModel - **DECLARES_METHOD** -> gui.impl.lobby.battle_matters.battle_matters_rewards_view.BattleMattersRewardsViewModel.setRewardViewsSequenceNumber (Runtime class dictionary)
- gui.impl.lobby.battle_matters.battle_matters_rewards_view.BattleMattersRewardsViewModel - **DECLARES_METHOD** -> gui.impl.lobby.battle_matters.battle_matters_rewards_view.BattleMattersRewardsViewModel._initialize (Runtime class dictionary)
- gui.impl.lobby.battle_matters.battle_matters_rewards_view.BattleMattersRewardsViewModel - **DECLARES_METHOD** -> gui.impl.lobby.battle_matters.battle_matters_rewards_view.BattleMattersRewardsViewModel.getVehicles (Runtime class dictionary)
- gui.impl.lobby.battle_matters.battle_matters_rewards_view.BattleMattersRewardsViewModel - **DECLARES_METHOD** -> gui.impl.lobby.battle_matters.battle_matters_rewards_view.BattleMattersRewardsViewModel.setIntermediateRewards (Runtime class dictionary)
- gui.impl.lobby.battle_matters.battle_matters_rewards_view.BattleMattersRewardsViewModel - **DECLARES_METHOD** -> gui.impl.lobby.battle_matters.battle_matters_rewards_view.BattleMattersRewardsViewModel.getRewardViewsSequenceNumber (Runtime class dictionary)
- gui.impl.lobby.battle_matters.battle_matters_rewards_view.BattleMattersRewardsViewModel - **DECLARES_METHOD** -> gui.impl.lobby.battle_matters.battle_matters_rewards_view.BattleMattersRewardsViewModel.setRegularRewards (Runtime class dictionary)
- gui.impl.lobby.battle_matters.battle_matters_rewards_view.BattleMattersRewardsViewModel - **DECLARES_METHOD** -> gui.impl.lobby.battle_matters.battle_matters_rewards_view.BattleMattersRewardsViewModel.getRegularRewardsType (Runtime class dictionary)
- gui.impl.lobby.battle_matters.battle_matters_rewards_view.BattleMattersRewardsViewModel - **DECLARES_METHOD** -> gui.impl.lobby.battle_matters.battle_matters_rewards_view.BattleMattersRewardsViewModel.setQuestNumber (Runtime class dictionary)
- gui.impl.lobby.battle_matters.battle_matters_rewards_view.OrderedDict - **INHERITS** -> __builtin__.dict (Runtime class __bases__)
- gui.impl.lobby.battle_matters.battle_matters_rewards_view.OrderedDict - **INHERITS** -> _abcoll.MutableMapping (Runtime class __bases__)
- gui.impl.lobby.battle_matters.battle_matters_rewards_view.OrderedDict - **DECLARES_METHOD** -> gui.impl.lobby.battle_matters.battle_matters_rewards_view.OrderedDict.keys (Runtime class dictionary)
- gui.impl.lobby.battle_matters.battle_matters_rewards_view.OrderedDict - **DECLARES_METHOD** -> gui.impl.lobby.battle_matters.battle_matters_rewards_view.OrderedDict.iteritems (Runtime class dictionary)
- gui.impl.lobby.battle_matters.battle_matters_rewards_view.OrderedDict - **DECLARES_METHOD** -> gui.impl.lobby.battle_matters.battle_matters_rewards_view.OrderedDict.update (Runtime class dictionary)
- gui.impl.lobby.battle_matters.battle_matters_rewards_view.OrderedDict - **DECLARES_METHOD** -> gui.impl.lobby.battle_matters.battle_matters_rewards_view.OrderedDict.pop (Runtime class dictionary)
- gui.impl.lobby.battle_matters.battle_matters_rewards_view.OrderedDict - **DECLARES_METHOD** -> gui.impl.lobby.battle_matters.battle_matters_rewards_view.OrderedDict.move_to_end (Runtime class dictionary)
- gui.impl.lobby.battle_matters.battle_matters_rewards_view.OrderedDict - **DECLARES_METHOD** -> gui.impl.lobby.battle_matters.battle_matters_rewards_view.OrderedDict.popitem (Runtime class dictionary)
- gui.impl.lobby.battle_matters.battle_matters_rewards_view.OrderedDict - **DECLARES_METHOD** -> gui.impl.lobby.battle_matters.battle_matters_rewards_view.OrderedDict.copy (Runtime class dictionary)
- gui.impl.lobby.battle_matters.battle_matters_rewards_view.OrderedDict - **DECLARES_METHOD** -> gui.impl.lobby.battle_matters.battle_matters_rewards_view.OrderedDict.iterkeys (Runtime class dictionary)
- gui.impl.lobby.battle_matters.battle_matters_rewards_view.OrderedDict - **DECLARES_METHOD** -> gui.impl.lobby.battle_matters.battle_matters_rewards_view.OrderedDict.fromkeys (Runtime class dictionary)
- gui.impl.lobby.battle_matters.battle_matters_rewards_view.OrderedDict - **DECLARES_METHOD** -> gui.impl.lobby.battle_matters.battle_matters_rewards_view.OrderedDict.setdefault (Runtime class dictionary)
- gui.impl.lobby.battle_matters.battle_matters_rewards_view.OrderedDict - **DECLARES_METHOD** -> gui.impl.lobby.battle_matters.battle_matters_rewards_view.OrderedDict.items (Runtime class dictionary)
- gui.impl.lobby.battle_matters.battle_matters_rewards_view.OrderedDict - **DECLARES_METHOD** -> gui.impl.lobby.battle_matters.battle_matters_rewards_view.OrderedDict.clear (Runtime class dictionary)
- gui.impl.lobby.battle_matters.battle_matters_rewards_view.OrderedDict - **DECLARES_METHOD** -> gui.impl.lobby.battle_matters.battle_matters_rewards_view.OrderedDict.values (Runtime class dictionary)
- gui.impl.lobby.battle_matters.battle_matters_rewards_view.OrderedDict - **DECLARES_METHOD** -> gui.impl.lobby.battle_matters.battle_matters_rewards_view.OrderedDict.itervalues (Runtime class dictionary)
- gui.impl.lobby.battle_matters.battle_matters_rewards_view.BattleMattersTokenTooltipView - **INHERITS** -> gui.impl.pub.view_impl.ViewImpl (Runtime class __bases__)
- gui.impl.lobby.battle_matters.battle_matters_rewards_view.BattleMattersTokenTooltipView - **DECLARES_PROPERTY** -> gui.impl.lobby.battle_matters.battle_matters_rewards_view.BattleMattersTokenTooltipView.viewModel (Runtime property descriptor)
- gui.impl.lobby.battle_matters.battle_matters_rewards_view.BattleMattersTokenTooltipView - **DECLARES_METHOD** -> gui.impl.lobby.battle_matters.battle_matters_rewards_view.BattleMattersTokenTooltipView._onLoading (Runtime class dictionary)
- gui.impl.lobby.battle_matters.battle_matters_rewards_view - **EXPOSES_RUNTIME_INSTANCE** -> BWLogging.BWLogger (Instance found in module global namespace)
- gui.impl.lobby.battle_matters.battle_matters_rewards_view.TankmenBonus - **INHERITS** -> gui.server_events.bonuses.SimpleBonus (Runtime class __bases__)
- gui.impl.lobby.battle_matters.battle_matters_rewards_view.TankmenBonus - **DECLARES_METHOD** -> gui.impl.lobby.battle_matters.battle_matters_rewards_view.TankmenBonus.getIcon (Runtime class dictionary)
- gui.impl.lobby.battle_matters.battle_matters_rewards_view.TankmenBonus - **DECLARES_METHOD** -> gui.impl.lobby.battle_matters.battle_matters_rewards_view.TankmenBonus.getTankmenData (Runtime class dictionary)
- gui.impl.lobby.battle_matters.battle_matters_rewards_view.TankmenBonus - **DECLARES_METHOD** -> gui.impl.lobby.battle_matters.battle_matters_rewards_view.TankmenBonus.formatValue (Runtime class dictionary)
- gui.impl.lobby.battle_matters.battle_matters_rewards_view.TankmenBonus - **DECLARES_METHOD** -> gui.impl.lobby.battle_matters.battle_matters_rewards_view.TankmenBonus._makeTmanInfoByDescr (Runtime class dictionary)
- gui.impl.lobby.battle_matters.battle_matters_rewards_view.TankmenBonus - **DECLARES_METHOD** -> gui.impl.lobby.battle_matters.battle_matters_rewards_view.TankmenBonus._TankmanInfoRecord (Runtime class dictionary)
- gui.impl.lobby.battle_matters.battle_matters_rewards_view.TankmenBonus - **DECLARES_METHOD** -> gui.impl.lobby.battle_matters.battle_matters_rewards_view.TankmenBonus.getTankmenGroups (Runtime class dictionary)
- gui.impl.lobby.battle_matters.battle_matters_rewards_view.TankmenBonus - **DECLARES_METHOD** -> gui.impl.lobby.battle_matters.battle_matters_rewards_view.TankmenBonus.getCount (Runtime class dictionary)
- gui.impl.lobby.battle_matters.battle_matters_rewards_view.TankmenBonus - **DECLARES_METHOD** -> gui.impl.lobby.battle_matters.battle_matters_rewards_view.TankmenBonus.getTankmenDataForCrew (Runtime class dictionary)
- gui.impl.lobby.battle_matters.battle_matters_rewards_view.TankmenBonus - **DECLARES_METHOD** -> gui.impl.lobby.battle_matters.battle_matters_rewards_view.TankmenBonus.getTooltipIcon (Runtime class dictionary)
- gui.impl.lobby.battle_matters.battle_matters_rewards_view - **IMPORTS** -> typing (Runtime module namespace reference)
- gui.impl.lobby.battle_matters.battle_matters_rewards_view.WindowFlags - **INHERITS** -> shared_utils.CONST_CONTAINER (Runtime class __bases__)
- gui.impl.lobby.battle_matters.battle_matters_rewards_view.RewardType - **INHERITS** -> enum.Enum (Runtime class __bases__)
- gui.impl.lobby.battle_matters.battle_matters_rewards_view.RewardType - **DECLARES_METHOD** -> gui.impl.lobby.battle_matters.battle_matters_rewards_view.RewardType._member_type_ (Runtime class dictionary)
- gui.impl.lobby.battle_matters.battle_matters_rewards_view.State - **INHERITS** -> enum.IntEnum (Runtime class __bases__)
- gui.impl.lobby.battle_matters.battle_matters_rewards_view.State - **DECLARES_METHOD** -> gui.impl.lobby.battle_matters.battle_matters_rewards_view.State._member_type_ (Runtime class dictionary)
- gui.impl.lobby.battle_matters.battle_matters_rewards_view.CommonSoundSpaceSettings - **INHERITS** -> __builtin__.tuple (Runtime class __bases__)
- gui.impl.lobby.battle_matters.battle_matters_rewards_view.CommonSoundSpaceSettings - **DECLARES_PROPERTY** -> gui.impl.lobby.battle_matters.battle_matters_rewards_view.CommonSoundSpaceSettings.exitEvent (Runtime property descriptor)
- gui.impl.lobby.battle_matters.battle_matters_rewards_view.CommonSoundSpaceSettings - **DECLARES_METHOD** -> gui.impl.lobby.battle_matters.battle_matters_rewards_view.CommonSoundSpaceSettings._make (Runtime class dictionary)
- gui.impl.lobby.battle_matters.battle_matters_rewards_view.CommonSoundSpaceSettings - **DECLARES_PROPERTY** -> gui.impl.lobby.battle_matters.battle_matters_rewards_view.CommonSoundSpaceSettings.parentSpace (Runtime property descriptor)
- gui.impl.lobby.battle_matters.battle_matters_rewards_view.CommonSoundSpaceSettings - **DECLARES_PROPERTY** -> gui.impl.lobby.battle_matters.battle_matters_rewards_view.CommonSoundSpaceSettings.entranceStates (Runtime property descriptor)
- gui.impl.lobby.battle_matters.battle_matters_rewards_view.CommonSoundSpaceSettings - **DECLARES_METHOD** -> gui.impl.lobby.battle_matters.battle_matters_rewards_view.CommonSoundSpaceSettings._replace (Runtime class dictionary)
- gui.impl.lobby.battle_matters.battle_matters_rewards_view.CommonSoundSpaceSettings - **DECLARES_PROPERTY** -> gui.impl.lobby.battle_matters.battle_matters_rewards_view.CommonSoundSpaceSettings.stoppableSounds (Runtime property descriptor)
- gui.impl.lobby.battle_matters.battle_matters_rewards_view.CommonSoundSpaceSettings - **DECLARES_METHOD** -> gui.impl.lobby.battle_matters.battle_matters_rewards_view.CommonSoundSpaceSettings._asdict (Runtime class dictionary)
- gui.impl.lobby.battle_matters.battle_matters_rewards_view.CommonSoundSpaceSettings - **DECLARES_PROPERTY** -> gui.impl.lobby.battle_matters.battle_matters_rewards_view.CommonSoundSpaceSettings.autoStart (Runtime property descriptor)
- gui.impl.lobby.battle_matters.battle_matters_rewards_view.CommonSoundSpaceSettings - **DECLARES_PROPERTY** -> gui.impl.lobby.battle_matters.battle_matters_rewards_view.CommonSoundSpaceSettings.persistentSounds (Runtime property descriptor)
- gui.impl.lobby.battle_matters.battle_matters_rewards_view.CommonSoundSpaceSettings - **DECLARES_PROPERTY** -> gui.impl.lobby.battle_matters.battle_matters_rewards_view.CommonSoundSpaceSettings.enterEvent (Runtime property descriptor)
- gui.impl.lobby.battle_matters.battle_matters_rewards_view.CommonSoundSpaceSettings - **DECLARES_PROPERTY** -> gui.impl.lobby.battle_matters.battle_matters_rewards_view.CommonSoundSpaceSettings.name (Runtime property descriptor)
- gui.impl.lobby.battle_matters.battle_matters_rewards_view.CommonSoundSpaceSettings - **DECLARES_PROPERTY** -> gui.impl.lobby.battle_matters.battle_matters_rewards_view.CommonSoundSpaceSettings.exitStates (Runtime property descriptor)
- gui.impl.lobby.battle_matters.battle_matters_rewards_view.CommonSoundSpaceSettings - **DECLARES_PROPERTY** -> gui.impl.lobby.battle_matters.battle_matters_rewards_view.CommonSoundSpaceSettings.priorities (Runtime property descriptor)
- gui.impl.lobby.battle_matters.battle_matters_rewards_view.IBattleMattersController - **INHERITS** -> __builtin__.object (Runtime class __bases__)
- gui.impl.lobby.battle_matters.battle_matters_rewards_view.IBattleMattersController - **DECLARES_METHOD** -> gui.impl.lobby.battle_matters.battle_matters_rewards_view.IBattleMattersController.isRegularBattleMattersQuest (Runtime class dictionary)
- gui.impl.lobby.battle_matters.battle_matters_rewards_view.IBattleMattersController - **DECLARES_METHOD** -> gui.impl.lobby.battle_matters.battle_matters_rewards_view.IBattleMattersController.getQuestProgress (Runtime class dictionary)
- gui.impl.lobby.battle_matters.battle_matters_rewards_view.IBattleMattersController - **DECLARES_METHOD** -> gui.impl.lobby.battle_matters.battle_matters_rewards_view.IBattleMattersController.isRegularBattleMattersQuestID (Runtime class dictionary)
- gui.impl.lobby.battle_matters.battle_matters_rewards_view.IBattleMattersController - **DECLARES_METHOD** -> gui.impl.lobby.battle_matters.battle_matters_rewards_view.IBattleMattersController.isIntermediateBattleMattersQuest (Runtime class dictionary)
- gui.impl.lobby.battle_matters.battle_matters_rewards_view.IBattleMattersController - **DECLARES_METHOD** -> gui.impl.lobby.battle_matters.battle_matters_rewards_view.IBattleMattersController.fini (Runtime class dictionary)
- gui.impl.lobby.battle_matters.battle_matters_rewards_view.IBattleMattersController - **DECLARES_METHOD** -> gui.impl.lobby.battle_matters.battle_matters_rewards_view.IBattleMattersController.hasLinkedIntermediateQuest (Runtime class dictionary)
- gui.impl.lobby.battle_matters.battle_matters_rewards_view.IBattleMattersController - **DECLARES_METHOD** -> gui.impl.lobby.battle_matters.battle_matters_rewards_view.IBattleMattersController.isFinalQuest (Runtime class dictionary)
- gui.impl.lobby.battle_matters.battle_matters_rewards_view.IBattleMattersController - **DECLARES_METHOD** -> gui.impl.lobby.battle_matters.battle_matters_rewards_view.IBattleMattersController.hasDelayedRewards (Runtime class dictionary)
- gui.impl.lobby.battle_matters.battle_matters_rewards_view.IBattleMattersController - **DECLARES_METHOD** -> gui.impl.lobby.battle_matters.battle_matters_rewards_view.IBattleMattersController.getCountBattleMattersQuests (Runtime class dictionary)
- gui.impl.lobby.battle_matters.battle_matters_rewards_view.IBattleMattersController - **DECLARES_METHOD** -> gui.impl.lobby.battle_matters.battle_matters_rewards_view.IBattleMattersController.getIntermediateQuests (Runtime class dictionary)
- gui.impl.lobby.battle_matters.battle_matters_rewards_view.IBattleMattersController - **DECLARES_METHOD** -> gui.impl.lobby.battle_matters.battle_matters_rewards_view.IBattleMattersController.isEnabled (Runtime class dictionary)
- gui.impl.lobby.battle_matters.battle_matters_rewards_view.IBattleMattersController - **DECLARES_METHOD** -> gui.impl.lobby.battle_matters.battle_matters_rewards_view.IBattleMattersController.init (Runtime class dictionary)
- gui.impl.lobby.battle_matters.battle_matters_rewards_view.IBattleMattersController - **DECLARES_METHOD** -> gui.impl.lobby.battle_matters.battle_matters_rewards_view.IBattleMattersController.getRegularBattleMattersQuests (Runtime class dictionary)
- gui.impl.lobby.battle_matters.battle_matters_rewards_view.IBattleMattersController - **DECLARES_METHOD** -> gui.impl.lobby.battle_matters.battle_matters_rewards_view.IBattleMattersController.getCurrentQuest (Runtime class dictionary)
- gui.impl.lobby.battle_matters.battle_matters_rewards_view.IBattleMattersController - **DECLARES_METHOD** -> gui.impl.lobby.battle_matters.battle_matters_rewards_view.IBattleMattersController.getCompensationBattleMattersQuests (Runtime class dictionary)
- gui.impl.lobby.battle_matters.battle_matters_rewards_view.IBattleMattersController - **DECLARES_METHOD** -> gui.impl.lobby.battle_matters.battle_matters_rewards_view.IBattleMattersController.isCompensationBattleMattersQuest (Runtime class dictionary)
- gui.impl.lobby.battle_matters.battle_matters_rewards_view.IBattleMattersController - **DECLARES_METHOD** -> gui.impl.lobby.battle_matters.battle_matters_rewards_view.IBattleMattersController.getNotCompletedBattleMattersQuests (Runtime class dictionary)
- gui.impl.lobby.battle_matters.battle_matters_rewards_view.IBattleMattersController - **DECLARES_METHOD** -> gui.impl.lobby.battle_matters.battle_matters_rewards_view.IBattleMattersController.hasAccessToken (Runtime class dictionary)
- gui.impl.lobby.battle_matters.battle_matters_rewards_view.IBattleMattersController - **DECLARES_METHOD** -> gui.impl.lobby.battle_matters.battle_matters_rewards_view.IBattleMattersController.isFinished (Runtime class dictionary)
- gui.impl.lobby.battle_matters.battle_matters_rewards_view.IBattleMattersController - **DECLARES_METHOD** -> gui.impl.lobby.battle_matters.battle_matters_rewards_view.IBattleMattersController.getDelayedRewardCurrencyToken (Runtime class dictionary)
- gui.impl.lobby.battle_matters.battle_matters_rewards_view.IBattleMattersController - **DECLARES_METHOD** -> gui.impl.lobby.battle_matters.battle_matters_rewards_view.IBattleMattersController.hasDelayedRewardsInQuest (Runtime class dictionary)
- gui.impl.lobby.battle_matters.battle_matters_rewards_view.IBattleMattersController - **DECLARES_METHOD** -> gui.impl.lobby.battle_matters.battle_matters_rewards_view.IBattleMattersController.isIntermediateBattleMattersQuestID (Runtime class dictionary)
- gui.impl.lobby.battle_matters.battle_matters_rewards_view.IBattleMattersController - **DECLARES_METHOD** -> gui.impl.lobby.battle_matters.battle_matters_rewards_view.IBattleMattersController.getQuestByIdx (Runtime class dictionary)
- gui.impl.lobby.battle_matters.battle_matters_rewards_view.IBattleMattersController - **DECLARES_METHOD** -> gui.impl.lobby.battle_matters.battle_matters_rewards_view.IBattleMattersController.getDelayedRewardToken (Runtime class dictionary)
- gui.impl.lobby.battle_matters.battle_matters_rewards_view.IBattleMattersController - **DECLARES_PROPERTY** -> gui.impl.lobby.battle_matters.battle_matters_rewards_view.IBattleMattersController.progressWatcher (Runtime property descriptor)
- gui.impl.lobby.battle_matters.battle_matters_rewards_view.IBattleMattersController - **DECLARES_METHOD** -> gui.impl.lobby.battle_matters.battle_matters_rewards_view.IBattleMattersController.isBattleMattersQuest (Runtime class dictionary)
- gui.impl.lobby.battle_matters.battle_matters_rewards_view.IBattleMattersController - **DECLARES_METHOD** -> gui.impl.lobby.battle_matters.battle_matters_rewards_view.IBattleMattersController.getCompletedBattleMattersQuests (Runtime class dictionary)
- gui.impl.lobby.battle_matters.battle_matters_rewards_view.IBattleMattersController - **DECLARES_METHOD** -> gui.impl.lobby.battle_matters.battle_matters_rewards_view.IBattleMattersController.isActive (Runtime class dictionary)
- gui.impl.lobby.battle_matters.battle_matters_rewards_view.IBattleMattersController - **DECLARES_METHOD** -> gui.impl.lobby.battle_matters.battle_matters_rewards_view.IBattleMattersController.getBattleMattersQuests (Runtime class dictionary)
- gui.impl.lobby.battle_matters.battle_matters_rewards_view.IBattleMattersController - **DECLARES_METHOD** -> gui.impl.lobby.battle_matters.battle_matters_rewards_view.IBattleMattersController.showAwardView (Runtime class dictionary)
- gui.impl.lobby.battle_matters.battle_matters_rewards_view.IBattleMattersController - **DECLARES_METHOD** -> gui.impl.lobby.battle_matters.battle_matters_rewards_view.IBattleMattersController.getQuestsWithDelayedReward (Runtime class dictionary)
- gui.impl.lobby.battle_matters.battle_matters_rewards_view.IBattleMattersController - **DECLARES_METHOD** -> gui.impl.lobby.battle_matters.battle_matters_rewards_view.IBattleMattersController.getSelectedVehicle (Runtime class dictionary)
- gui.impl.lobby.battle_matters.battle_matters_rewards_view.IBattleMattersController - **DECLARES_METHOD** -> gui.impl.lobby.battle_matters.battle_matters_rewards_view.IBattleMattersController.isCompensationBattleMattersQuestID (Runtime class dictionary)
- gui.impl.lobby.battle_matters.battle_matters_rewards_view.IBattleMattersController - **DECLARES_METHOD** -> gui.impl.lobby.battle_matters.battle_matters_rewards_view.IBattleMattersController.getCompletedBattleMattersQuestsCount (Runtime class dictionary)
- gui.impl.lobby.battle_matters.battle_matters_rewards_view.IBattleMattersController - **DECLARES_METHOD** -> gui.impl.lobby.battle_matters.battle_matters_rewards_view.IBattleMattersController.isPaused (Runtime class dictionary)
- gui.impl.lobby.battle_matters.battle_matters_rewards_view.IBattleMattersController - **DECLARES_METHOD** -> gui.impl.lobby.battle_matters.battle_matters_rewards_view.IBattleMattersController.isBattleMattersQuestID (Runtime class dictionary)
- gui.impl.lobby.battle_matters.battle_matters_rewards_view.IBattleMattersController - **DECLARES_METHOD** -> gui.impl.lobby.battle_matters.battle_matters_rewards_view.IBattleMattersController.getFinalQuest (Runtime class dictionary)
- gui.impl.lobby.battle_matters.battle_matters_rewards_view.VehiclesBonus - **INHERITS** -> gui.server_events.bonuses.SimpleBonus (Runtime class __bases__)
- gui.impl.lobby.battle_matters.battle_matters_rewards_view.VehiclesBonus - **DECLARES_METHOD** -> gui.impl.lobby.battle_matters.battle_matters_rewards_view.VehiclesBonus.formattedList (Runtime class dictionary)
- gui.impl.lobby.battle_matters.battle_matters_rewards_view.VehiclesBonus - **DECLARES_METHOD** -> gui.impl.lobby.battle_matters.battle_matters_rewards_view.VehiclesBonus.formatValue (Runtime class dictionary)
- gui.impl.lobby.battle_matters.battle_matters_rewards_view.VehiclesBonus - **DECLARES_METHOD** -> gui.impl.lobby.battle_matters.battle_matters_rewards_view.VehiclesBonus.checkIsCompensatedVehicle (Runtime class dictionary)
- gui.impl.lobby.battle_matters.battle_matters_rewards_view.VehiclesBonus - **DECLARES_METHOD** -> gui.impl.lobby.battle_matters.battle_matters_rewards_view.VehiclesBonus.getIconLabel (Runtime class dictionary)
- gui.impl.lobby.battle_matters.battle_matters_rewards_view.VehiclesBonus - **DECLARES_METHOD** -> gui.impl.lobby.battle_matters.battle_matters_rewards_view.VehiclesBonus.getRentCycle (Runtime class dictionary)
- gui.impl.lobby.battle_matters.battle_matters_rewards_view.VehiclesBonus - **DECLARES_METHOD** -> gui.impl.lobby.battle_matters.battle_matters_rewards_view.VehiclesBonus.isNonZeroCompensation (Runtime class dictionary)
- gui.impl.lobby.battle_matters.battle_matters_rewards_view.VehiclesBonus - **DECLARES_METHOD** -> gui.impl.lobby.battle_matters.battle_matters_rewards_view.VehiclesBonus.getRentWins (Runtime class dictionary)
- gui.impl.lobby.battle_matters.battle_matters_rewards_view.VehiclesBonus - **DECLARES_METHOD** -> gui.impl.lobby.battle_matters.battle_matters_rewards_view.VehiclesBonus._VehiclesBonus__getCommonAwardsVOs (Runtime class dictionary)
- gui.impl.lobby.battle_matters.battle_matters_rewards_view.VehiclesBonus - **DECLARES_METHOD** -> gui.impl.lobby.battle_matters.battle_matters_rewards_view.VehiclesBonus._VehiclesBonus__getVehicleVO (Runtime class dictionary)
- gui.impl.lobby.battle_matters.battle_matters_rewards_view.VehiclesBonus - **DECLARES_METHOD** -> gui.impl.lobby.battle_matters.battle_matters_rewards_view.VehiclesBonus.getVehiclesCrewBonuses (Runtime class dictionary)
- gui.impl.lobby.battle_matters.battle_matters_rewards_view.VehiclesBonus - **DECLARES_METHOD** -> gui.impl.lobby.battle_matters.battle_matters_rewards_view.VehiclesBonus.isRentVehicle (Runtime class dictionary)
- gui.impl.lobby.battle_matters.battle_matters_rewards_view.VehiclesBonus - **DECLARES_METHOD** -> gui.impl.lobby.battle_matters.battle_matters_rewards_view.VehiclesBonus.getRentSeason (Runtime class dictionary)
- gui.impl.lobby.battle_matters.battle_matters_rewards_view.VehiclesBonus - **DECLARES_METHOD** -> gui.impl.lobby.battle_matters.battle_matters_rewards_view.VehiclesBonus.getIcon (Runtime class dictionary)
- gui.impl.lobby.battle_matters.battle_matters_rewards_view.VehiclesBonus - **DECLARES_METHOD** -> gui.impl.lobby.battle_matters.battle_matters_rewards_view.VehiclesBonus.format (Runtime class dictionary)
- gui.impl.lobby.battle_matters.battle_matters_rewards_view.VehiclesBonus - **DECLARES_METHOD** -> gui.impl.lobby.battle_matters.battle_matters_rewards_view.VehiclesBonus.getVehicles (Runtime class dictionary)
- gui.impl.lobby.battle_matters.battle_matters_rewards_view.VehiclesBonus - **DECLARES_METHOD** -> gui.impl.lobby.battle_matters.battle_matters_rewards_view.VehiclesBonus._getWrappedBonusList (Runtime class dictionary)
- gui.impl.lobby.battle_matters.battle_matters_rewards_view.VehiclesBonus - **DECLARES_METHOD** -> gui.impl.lobby.battle_matters.battle_matters_rewards_view.VehiclesBonus.compensation (Runtime class dictionary)
- gui.impl.lobby.battle_matters.battle_matters_rewards_view.VehiclesBonus - **DECLARES_METHOD** -> gui.impl.lobby.battle_matters.battle_matters_rewards_view.VehiclesBonus.getRentDays (Runtime class dictionary)
- gui.impl.lobby.battle_matters.battle_matters_rewards_view.VehiclesBonus - **DECLARES_METHOD** -> gui.impl.lobby.battle_matters.battle_matters_rewards_view.VehiclesBonus.wrapToItemsPack (Runtime class dictionary)
- gui.impl.lobby.battle_matters.battle_matters_rewards_view.VehiclesBonus - **DECLARES_METHOD** -> gui.impl.lobby.battle_matters.battle_matters_rewards_view.VehiclesBonus.getRentBattles (Runtime class dictionary)
- gui.impl.lobby.battle_matters.battle_matters_rewards_view.VehiclesBonus - **DECLARES_METHOD** -> gui.impl.lobby.battle_matters.battle_matters_rewards_view.VehiclesBonus.getRentInfo (Runtime class dictionary)
- gui.impl.lobby.battle_matters.battle_matters_rewards_view.VehiclesBonus - **DECLARES_METHOD** -> gui.impl.lobby.battle_matters.battle_matters_rewards_view.VehiclesBonus.getTooltipIcon (Runtime class dictionary)
- gui.impl.lobby.battle_matters.battle_matters_rewards_view.VehiclesBonus - **DECLARES_METHOD** -> gui.impl.lobby.battle_matters.battle_matters_rewards_view.VehiclesBonus.getTmanRoleLevel (Runtime class dictionary)
- gui.impl.lobby.battle_matters.battle_matters_rewards_view - **IMPORTS** -> logging (Runtime module namespace reference)
- gui.impl.lobby.battle_matters.battle_matters_rewards_view.SequenceNumber - **INHERITS** -> enum.Enum (Runtime class __bases__)
- gui.impl.lobby.battle_matters.battle_matters_rewards_view.SequenceNumber - **DECLARES_METHOD** -> gui.impl.lobby.battle_matters.battle_matters_rewards_view.SequenceNumber._member_type_ (Runtime class dictionary)
- gui.impl.lobby.battle_matters.battle_matters_rewards_view.LobbyNotificationWindow - **INHERITS** -> gui.impl.pub.lobby_window.LobbyWindow (Runtime class __bases__)
- gui.impl.lobby.battle_matters.battle_matters_rewards_view.LobbyNotificationWindow - **DECLARES_METHOD** -> gui.impl.lobby.battle_matters.battle_matters_rewards_view.LobbyNotificationWindow.load (Runtime class dictionary)
- gui.impl.lobby.battle_matters.battle_matters_rewards_view.LobbyNotificationWindow - **DECLARES_METHOD** -> gui.impl.lobby.battle_matters.battle_matters_rewards_view.LobbyNotificationWindow._getParent (Runtime class dictionary)
- gui.impl.lobby.battle_matters.battle_matters_rewards_view - **IMPORTS** -> helpers.dependency (Runtime module namespace reference)
- gui.impl.lobby.battle_matters.battle_matters_rewards_view.BattleMattersRewardsView - **INHERITS** -> gui.impl.pub.view_impl.ViewImpl (Runtime class __bases__)
- gui.impl.lobby.battle_matters.battle_matters_rewards_view.BattleMattersRewardsView - **DECLARES_METHOD** -> gui.impl.lobby.battle_matters.battle_matters_rewards_view.BattleMattersRewardsView._BattleMattersRewardsView__fillRegular (Runtime class dictionary)
- gui.impl.lobby.battle_matters.battle_matters_rewards_view.BattleMattersRewardsView - **DECLARES_METHOD** -> gui.impl.lobby.battle_matters.battle_matters_rewards_view.BattleMattersRewardsView._BattleMattersRewardsView__fillIntermediate (Runtime class dictionary)
- gui.impl.lobby.battle_matters.battle_matters_rewards_view.BattleMattersRewardsView - **DECLARES_METHOD** -> gui.impl.lobby.battle_matters.battle_matters_rewards_view.BattleMattersRewardsView.onClose (Runtime class dictionary)
- gui.impl.lobby.battle_matters.battle_matters_rewards_view.BattleMattersRewardsView - **DECLARES_PROPERTY** -> gui.impl.lobby.battle_matters.battle_matters_rewards_view.BattleMattersRewardsView.viewModel (Runtime property descriptor)
- gui.impl.lobby.battle_matters.battle_matters_rewards_view.BattleMattersRewardsView - **DECLARES_METHOD** -> gui.impl.lobby.battle_matters.battle_matters_rewards_view.BattleMattersRewardsView._BattleMattersRewardsView__fillVehicles (Runtime class dictionary)
- gui.impl.lobby.battle_matters.battle_matters_rewards_view.BattleMattersRewardsView - **DECLARES_METHOD** -> gui.impl.lobby.battle_matters.battle_matters_rewards_view.BattleMattersRewardsView.onChooseVehicle (Runtime class dictionary)
- gui.impl.lobby.battle_matters.battle_matters_rewards_view.BattleMattersRewardsView - **DECLARES_METHOD** -> gui.impl.lobby.battle_matters.battle_matters_rewards_view.BattleMattersRewardsView._BattleMattersRewardsView__processBlueprints (Runtime class dictionary)
- gui.impl.lobby.battle_matters.battle_matters_rewards_view.BattleMattersRewardsView - **DECLARES_METHOD** -> gui.impl.lobby.battle_matters.battle_matters_rewards_view.BattleMattersRewardsView._BattleMattersRewardsView__getBackportTooltipData (Runtime class dictionary)
- gui.impl.lobby.battle_matters.battle_matters_rewards_view.BattleMattersRewardsView - **DECLARES_METHOD** -> gui.impl.lobby.battle_matters.battle_matters_rewards_view.BattleMattersRewardsView._BattleMattersRewardsView__getBonuses (Runtime class dictionary)
- gui.impl.lobby.battle_matters.battle_matters_rewards_view.BattleMattersRewardsView - **DECLARES_METHOD** -> gui.impl.lobby.battle_matters.battle_matters_rewards_view.BattleMattersRewardsView.onShowVehicle (Runtime class dictionary)
- gui.impl.lobby.battle_matters.battle_matters_rewards_view.BattleMattersRewardsView - **DECLARES_METHOD** -> gui.impl.lobby.battle_matters.battle_matters_rewards_view.BattleMattersRewardsView.onNextTask (Runtime class dictionary)
- gui.impl.lobby.battle_matters.battle_matters_rewards_view.BattleMattersRewardsView - **DECLARES_METHOD** -> gui.impl.lobby.battle_matters.battle_matters_rewards_view.BattleMattersRewardsView._BattleMattersRewardsView__processDelayedBonuses (Runtime class dictionary)
- gui.impl.lobby.battle_matters.battle_matters_rewards_view.BattleMattersRewardsView - **DECLARES_METHOD** -> gui.impl.lobby.battle_matters.battle_matters_rewards_view.BattleMattersRewardsView._onLoading (Runtime class dictionary)
- gui.impl.lobby.battle_matters.battle_matters_rewards_view.BattleMattersRewardsView - **DECLARES_METHOD** -> gui.impl.lobby.battle_matters.battle_matters_rewards_view.BattleMattersRewardsView.createToolTip (Runtime class dictionary)
- gui.impl.lobby.battle_matters.battle_matters_rewards_view.BattleMattersRewardsView - **DECLARES_METHOD** -> gui.impl.lobby.battle_matters.battle_matters_rewards_view.BattleMattersRewardsView._BattleMattersRewardsView__processVehicles (Runtime class dictionary)
- gui.impl.lobby.battle_matters.battle_matters_rewards_view.BattleMattersRewardsView - **DECLARES_METHOD** -> gui.impl.lobby.battle_matters.battle_matters_rewards_view.BattleMattersRewardsView._BattleMattersRewardsView__getState (Runtime class dictionary)
- gui.impl.lobby.battle_matters.battle_matters_rewards_view.BattleMattersRewardsView - **DECLARES_METHOD** -> gui.impl.lobby.battle_matters.battle_matters_rewards_view.BattleMattersRewardsView._getEvents (Runtime class dictionary)
- gui.impl.lobby.battle_matters.battle_matters_rewards_view.BattleMattersRewardsView - **DECLARES_METHOD** -> gui.impl.lobby.battle_matters.battle_matters_rewards_view.BattleMattersRewardsView.createToolTipContent (Runtime class dictionary)
- gui.impl.lobby.battle_matters.battle_matters_rewards_view.ViewSettings - **INHERITS** -> py2to3.patched_typing.Generic (Runtime class __bases__)
- gui.impl.lobby.battle_matters.battle_matters_rewards_view.ViewSettings - **DECLARES_PROPERTY** -> gui.impl.lobby.battle_matters.battle_matters_rewards_view.ViewSettings.sharedLayoutID (Runtime property descriptor)
- gui.impl.lobby.battle_matters.battle_matters_rewards_view.ViewSettings - **DECLARES_PROPERTY** -> gui.impl.lobby.battle_matters.battle_matters_rewards_view.ViewSettings.layoutID (Runtime property descriptor)
- gui.impl.lobby.battle_matters.battle_matters_rewards_view.ViewSettings - **DECLARES_METHOD** -> gui.impl.lobby.battle_matters.battle_matters_rewards_view.ViewSettings.clear (Runtime class dictionary)
- gui.impl.lobby.battle_matters.battle_matters_rewards_view.ViewSettings - **DECLARES_PROPERTY** -> gui.impl.lobby.battle_matters.battle_matters_rewards_view.ViewSettings.flags (Runtime property descriptor)
- gui.impl.lobby.battle_matters.battle_matters_rewards_view.ViewSettings - **DECLARES_PROPERTY** -> gui.impl.lobby.battle_matters.battle_matters_rewards_view.ViewSettings.proxy (Runtime property descriptor)
- gui.impl.lobby.battle_matters.battle_matters_rewards_view.ViewSettings - **DECLARES_PROPERTY** -> gui.impl.lobby.battle_matters.battle_matters_rewards_view.ViewSettings.model (Runtime property descriptor)
- gui.impl.lobby.battle_matters.battle_matters_rewards_view.ViewImpl - **INHERITS** -> frameworks.wulf.view.view.View (Runtime class __bases__)
- gui.impl.lobby.battle_matters.battle_matters_rewards_view.ViewImpl - **INHERITS** -> helpers.events_handler.EventsHandler (Runtime class __bases__)
- gui.impl.lobby.battle_matters.battle_matters_rewards_view.ViewImpl - **INHERITS** -> py2to3.patched_typing.Generic (Runtime class __bases__)
- gui.impl.lobby.battle_matters.battle_matters_rewards_view.ViewImpl - **DECLARES_METHOD** -> gui.impl.lobby.battle_matters.battle_matters_rewards_view.ViewImpl._finalize (Runtime class dictionary)
- gui.impl.lobby.battle_matters.battle_matters_rewards_view.ViewImpl - **DECLARES_METHOD** -> gui.impl.lobby.battle_matters.battle_matters_rewards_view.ViewImpl._ViewImpl__createAdvancedTooltipContentWindow (Runtime class dictionary)
- gui.impl.lobby.battle_matters.battle_matters_rewards_view.ViewImpl - **DECLARES_METHOD** -> gui.impl.lobby.battle_matters.battle_matters_rewards_view.ViewImpl.prepareBackportPopOverArgs (Runtime class dictionary)
- gui.impl.lobby.battle_matters.battle_matters_rewards_view.ViewImpl - **DECLARES_METHOD** -> gui.impl.lobby.battle_matters.battle_matters_rewards_view.ViewImpl.createPopOver (Runtime class dictionary)
- gui.impl.lobby.battle_matters.battle_matters_rewards_view.ViewImpl - **DECLARES_METHOD** -> gui.impl.lobby.battle_matters.battle_matters_rewards_view.ViewImpl._ViewImpl__createSpecialTooltipContentWindow (Runtime class dictionary)
- gui.impl.lobby.battle_matters.battle_matters_rewards_view.ViewImpl - **DECLARES_METHOD** -> gui.impl.lobby.battle_matters.battle_matters_rewards_view.ViewImpl.createContextMenu (Runtime class dictionary)
- gui.impl.lobby.battle_matters.battle_matters_rewards_view.ViewImpl - **DECLARES_METHOD** -> gui.impl.lobby.battle_matters.battle_matters_rewards_view.ViewImpl.createPopOverContent (Runtime class dictionary)
- gui.impl.lobby.battle_matters.battle_matters_rewards_view.ViewImpl - **DECLARES_METHOD** -> gui.impl.lobby.battle_matters.battle_matters_rewards_view.ViewImpl.prepareBackportTooltipArgs (Runtime class dictionary)
- gui.impl.lobby.battle_matters.battle_matters_rewards_view.ViewImpl - **DECLARES_METHOD** -> gui.impl.lobby.battle_matters.battle_matters_rewards_view.ViewImpl._onLoading (Runtime class dictionary)
- gui.impl.lobby.battle_matters.battle_matters_rewards_view.ViewImpl - **DECLARES_METHOD** -> gui.impl.lobby.battle_matters.battle_matters_rewards_view.ViewImpl.createContextMenuContent (Runtime class dictionary)
- gui.impl.lobby.battle_matters.battle_matters_rewards_view.ViewImpl - **DECLARES_METHOD** -> gui.impl.lobby.battle_matters.battle_matters_rewards_view.ViewImpl.createToolTip (Runtime class dictionary)
- gui.impl.lobby.battle_matters.battle_matters_rewards_view.ViewImpl - **DECLARES_METHOD** -> gui.impl.lobby.battle_matters.battle_matters_rewards_view.ViewImpl._getPopOverLayer (Runtime class dictionary)
- gui.impl.lobby.battle_matters.battle_matters_rewards_view.ViewImpl - **DECLARES_METHOD** -> gui.impl.lobby.battle_matters.battle_matters_rewards_view.ViewImpl.createToolTipContent (Runtime class dictionary)
- gui.impl.lobby.battle_matters.battle_matters_rewards_view.ViewImpl - **DECLARES_METHOD** -> gui.impl.lobby.battle_matters.battle_matters_rewards_view.ViewImpl._ViewImpl__createBackportPopOverContent (Runtime class dictionary)
- gui.impl.lobby.battle_matters.battle_matters_rewards_view.BattleMattersRewardsViewWindow - **INHERITS** -> gui.impl.pub.lobby_window.LobbyNotificationWindow (Runtime class __bases__)