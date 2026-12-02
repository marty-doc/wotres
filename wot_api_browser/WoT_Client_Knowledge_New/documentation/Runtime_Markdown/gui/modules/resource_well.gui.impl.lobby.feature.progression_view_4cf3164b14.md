# resource_well.gui.impl.lobby.feature.progression_view

- **Source:** REPL
- **Source Status:** CONFIRMED
- **Topic:** User Interface
- **Identifier:** REPL://module/resource_well.gui.impl.lobby.feature.progression_view
- **Objects:** 166
- **Updated:** 2026-12-02 11:22:38

## Objects

### resource_well.gui.impl.lobby.feature.progression_view

- Type: module
- Evidence Levels: CONFIRMED

**Representation:**

resource_well/scripts/client/resource_well/gui/impl/lobby/feature/progression_view.pyc

**Attributes and Metadata (JSON):**

{
  "attribute_count": 46, 
  "attribute_names": [
    "IResourceWellController", 
    "PERSONAL_NUMBER_STYLE_TABS", 
    "ProgressTooltip", 
    "ProgressionState", 
    "ProgressionView", 
    "ProgressionViewModel", 
    "ProgressionWindow", 
    "PurchaseMode", 
    "R", 
    "RESOURCE_WELL_SOUND_SPACE", 
    "ResourceWellTakeBackProcessor", 
    "RewardModel", 
    "RewardState", 
    "SerialNumberTooltip", 
    "SimpleNotifier", 
    "TabID", 
    "VEHPREVIEW_CONSTANTS", 
    "ViewFlags", 
    "ViewImpl", 
    "ViewSettings", 
    "WindowFlags", 
    "WindowImpl", 
    "_FULL_PROGRESS", 
    "absolute_import", 
    "adisp_process", 
    "args2params", 
    "dependency", 
    "fillVehicleInfo", 
    "getLobbyStateMachine", 
    "getRewardStyle", 
    "getSerialNumber", 
    "isEventEndingsSoon", 
    "replaceNoneKwargsModel", 
    "round", 
    "showHangar", 
    "showMainWindow", 
    "showResourceWellVehiclePreview", 
    "showResourcesLoadingWindow", 
    "time_utils", 
    "typing"
  ]
}

**Additional Topics:** Equipment and Consumables, Progression and Economy, Resources and Configuration

### resource_well.gui.impl.lobby.feature.progression_view.IResourceWellController

- Type: class
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "attribute_count": 33, 
  "attribute_names": [
    "config", 
    "getAvailableRewards", 
    "getBalance", 
    "getCurrentPoints", 
    "getCurrentRewardID", 
    "getPurchaseMode", 
    "getReceivedRewardIDs", 
    "getRewardLeftCount", 
    "getRewardLimit", 
    "getRewardSequence", 
    "getRewardStyleID", 
    "getRewardVehicle", 
    "isActive", 
    "isEnabled", 
    "isFinished", 
    "isForbiddenAccount", 
    "isNotStarted", 
    "isParentRewardAvailable", 
    "isPaused", 
    "isRewardAvailable", 
    "isRewardCountAvailable", 
    "isRewardReceived", 
    "isRewardVehicle", 
    "isRewardsOver", 
    "isSeasonNumberDefault", 
    "isStarted", 
    "onEventUpdated", 
    "onNumberRequesterUpdated", 
    "onSettingsChanged", 
    "startNumberRequesters", 
    "stopNumberRequesters"
  ], 
  "bases": [
    "skeletons.gui.game_control.IGameController"
  ]
}

**Additional Topics:** Entities and Components, Equipment and Consumables, Progression and Economy, Resources and Configuration

### resource_well.gui.impl.lobby.feature.progression_view.IResourceWellController.config

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "resource_well.gui.impl.lobby.feature.progression_view.IResourceWellController"
}

**Additional Topics:** Resources and Configuration, Entities and Components, Equipment and Consumables, Progression and Economy

### resource_well.gui.impl.lobby.feature.progression_view.IResourceWellController.getAvailableRewards

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "resource_well.gui.impl.lobby.feature.progression_view.IResourceWellController"
}

**Additional Topics:** Progression and Economy, Entities and Components, Equipment and Consumables, Resources and Configuration

### resource_well.gui.impl.lobby.feature.progression_view.IResourceWellController.getBalance

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "resource_well.gui.impl.lobby.feature.progression_view.IResourceWellController"
}

**Additional Topics:** Entities and Components, Equipment and Consumables, Progression and Economy, Resources and Configuration

### resource_well.gui.impl.lobby.feature.progression_view.IResourceWellController.getCurrentPoints

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "resource_well.gui.impl.lobby.feature.progression_view.IResourceWellController"
}

**Additional Topics:** Entities and Components, Equipment and Consumables, Progression and Economy, Resources and Configuration

### resource_well.gui.impl.lobby.feature.progression_view.IResourceWellController.getCurrentRewardID

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "resource_well.gui.impl.lobby.feature.progression_view.IResourceWellController"
}

**Additional Topics:** Progression and Economy, Entities and Components, Equipment and Consumables, Resources and Configuration

### resource_well.gui.impl.lobby.feature.progression_view.IResourceWellController.getPurchaseMode

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "resource_well.gui.impl.lobby.feature.progression_view.IResourceWellController"
}

**Additional Topics:** Battle Modes and Scenarios, Entities and Components, Equipment and Consumables, Progression and Economy

### resource_well.gui.impl.lobby.feature.progression_view.IResourceWellController.getReceivedRewardIDs

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "resource_well.gui.impl.lobby.feature.progression_view.IResourceWellController"
}

**Additional Topics:** Progression and Economy, Entities and Components, Equipment and Consumables, Resources and Configuration

### resource_well.gui.impl.lobby.feature.progression_view.IResourceWellController.getRewardLeftCount

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, rewardID)

**Attributes and Metadata (JSON):**

{
  "owner_class": "resource_well.gui.impl.lobby.feature.progression_view.IResourceWellController"
}

**Additional Topics:** Progression and Economy, Entities and Components, Equipment and Consumables, Resources and Configuration

### resource_well.gui.impl.lobby.feature.progression_view.IResourceWellController.getRewardLimit

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, rewardID)

**Attributes and Metadata (JSON):**

{
  "owner_class": "resource_well.gui.impl.lobby.feature.progression_view.IResourceWellController"
}

**Additional Topics:** Progression and Economy, Entities and Components, Equipment and Consumables, Resources and Configuration

### resource_well.gui.impl.lobby.feature.progression_view.IResourceWellController.getRewardSequence

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, rewardID)

**Attributes and Metadata (JSON):**

{
  "owner_class": "resource_well.gui.impl.lobby.feature.progression_view.IResourceWellController"
}

**Additional Topics:** Progression and Economy, Entities and Components, Equipment and Consumables, Resources and Configuration

### resource_well.gui.impl.lobby.feature.progression_view.IResourceWellController.getRewardStyleID

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, rewardID)

**Attributes and Metadata (JSON):**

{
  "owner_class": "resource_well.gui.impl.lobby.feature.progression_view.IResourceWellController"
}

**Additional Topics:** Progression and Economy, Vehicle Customization, Entities and Components, Equipment and Consumables

### resource_well.gui.impl.lobby.feature.progression_view.IResourceWellController.getRewardVehicle

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, rewardID)

**Attributes and Metadata (JSON):**

{
  "owner_class": "resource_well.gui.impl.lobby.feature.progression_view.IResourceWellController"
}

**Additional Topics:** Progression and Economy, Entities and Components, Equipment and Consumables, Resources and Configuration

### resource_well.gui.impl.lobby.feature.progression_view.IResourceWellController.isActive

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "resource_well.gui.impl.lobby.feature.progression_view.IResourceWellController"
}

**Additional Topics:** Entities and Components, Equipment and Consumables, Progression and Economy, Resources and Configuration

### resource_well.gui.impl.lobby.feature.progression_view.IResourceWellController.isEnabled

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "resource_well.gui.impl.lobby.feature.progression_view.IResourceWellController"
}

**Additional Topics:** Entities and Components, Equipment and Consumables, Progression and Economy, Resources and Configuration

### resource_well.gui.impl.lobby.feature.progression_view.IResourceWellController.isFinished

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "resource_well.gui.impl.lobby.feature.progression_view.IResourceWellController"
}

**Additional Topics:** Entities and Components, Equipment and Consumables, Progression and Economy, Resources and Configuration

### resource_well.gui.impl.lobby.feature.progression_view.IResourceWellController.isForbiddenAccount

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "resource_well.gui.impl.lobby.feature.progression_view.IResourceWellController"
}

**Additional Topics:** Entities and Components, Equipment and Consumables, Progression and Economy, Resources and Configuration

### resource_well.gui.impl.lobby.feature.progression_view.IResourceWellController.isNotStarted

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "resource_well.gui.impl.lobby.feature.progression_view.IResourceWellController"
}

**Additional Topics:** Entities and Components, Equipment and Consumables, Progression and Economy, Resources and Configuration

### resource_well.gui.impl.lobby.feature.progression_view.IResourceWellController.isParentRewardAvailable

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, rewardID)

**Attributes and Metadata (JSON):**

{
  "owner_class": "resource_well.gui.impl.lobby.feature.progression_view.IResourceWellController"
}

**Additional Topics:** Progression and Economy, Entities and Components, Equipment and Consumables, Resources and Configuration

### resource_well.gui.impl.lobby.feature.progression_view.IResourceWellController.isPaused

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "resource_well.gui.impl.lobby.feature.progression_view.IResourceWellController"
}

**Additional Topics:** Entities and Components, Equipment and Consumables, Progression and Economy, Resources and Configuration

### resource_well.gui.impl.lobby.feature.progression_view.IResourceWellController.isRewardAvailable

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, rewardID)

**Attributes and Metadata (JSON):**

{
  "owner_class": "resource_well.gui.impl.lobby.feature.progression_view.IResourceWellController"
}

**Additional Topics:** Progression and Economy, Entities and Components, Equipment and Consumables, Resources and Configuration

### resource_well.gui.impl.lobby.feature.progression_view.IResourceWellController.isRewardCountAvailable

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, rewardID)

**Attributes and Metadata (JSON):**

{
  "owner_class": "resource_well.gui.impl.lobby.feature.progression_view.IResourceWellController"
}

**Additional Topics:** Progression and Economy, Entities and Components, Equipment and Consumables, Resources and Configuration

### resource_well.gui.impl.lobby.feature.progression_view.IResourceWellController.isRewardReceived

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, rewardID)

**Attributes and Metadata (JSON):**

{
  "owner_class": "resource_well.gui.impl.lobby.feature.progression_view.IResourceWellController"
}

**Additional Topics:** Progression and Economy, Entities and Components, Equipment and Consumables, Resources and Configuration

### resource_well.gui.impl.lobby.feature.progression_view.IResourceWellController.isRewardVehicle

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, vehicleCD)

**Attributes and Metadata (JSON):**

{
  "owner_class": "resource_well.gui.impl.lobby.feature.progression_view.IResourceWellController"
}

**Additional Topics:** Progression and Economy, Entities and Components, Equipment and Consumables, Resources and Configuration

### resource_well.gui.impl.lobby.feature.progression_view.IResourceWellController.isRewardsOver

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "resource_well.gui.impl.lobby.feature.progression_view.IResourceWellController"
}

**Additional Topics:** Progression and Economy, Entities and Components, Equipment and Consumables, Resources and Configuration

### resource_well.gui.impl.lobby.feature.progression_view.IResourceWellController.isSeasonNumberDefault

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "resource_well.gui.impl.lobby.feature.progression_view.IResourceWellController"
}

**Additional Topics:** Entities and Components, Equipment and Consumables, Progression and Economy, Resources and Configuration

### resource_well.gui.impl.lobby.feature.progression_view.IResourceWellController.isStarted

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "resource_well.gui.impl.lobby.feature.progression_view.IResourceWellController"
}

**Additional Topics:** Entities and Components, Equipment and Consumables, Progression and Economy, Resources and Configuration

### resource_well.gui.impl.lobby.feature.progression_view.IResourceWellController.startNumberRequesters

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "resource_well.gui.impl.lobby.feature.progression_view.IResourceWellController"
}

**Additional Topics:** Client-Server Communication, Entities and Components, Equipment and Consumables, Missions and Objectives

### resource_well.gui.impl.lobby.feature.progression_view.IResourceWellController.stopNumberRequesters

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "resource_well.gui.impl.lobby.feature.progression_view.IResourceWellController"
}

**Additional Topics:** Client-Server Communication, Entities and Components, Equipment and Consumables, Missions and Objectives

### resource_well.gui.impl.lobby.feature.progression_view.ProgressTooltip

- Type: class
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "attribute_count": 11, 
  "attribute_names": [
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

**Additional Topics:** Equipment and Consumables, Progression and Economy, Resources and Configuration

### resource_well.gui.impl.lobby.feature.progression_view.ProgressTooltip._onLoading

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, progress, *args, **kwargs)

**Attributes and Metadata (JSON):**

{
  "owner_class": "resource_well.gui.impl.lobby.feature.progression_view.ProgressTooltip"
}

**Additional Topics:** Equipment and Consumables, Progression and Economy, Resources and Configuration

### resource_well.gui.impl.lobby.feature.progression_view.ProgressTooltip.viewModel

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "resource_well.gui.impl.lobby.feature.progression_view.ProgressTooltip"
}

**Additional Topics:** Battle Modes and Scenarios, Equipment and Consumables, Progression and Economy, Resources and Configuration

### resource_well.gui.impl.lobby.feature.progression_view.ProgressionState

- Type: class
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "attribute_count": 15, 
  "attribute_names": [
    "ACTIVE", 
    "FORBIDDEN", 
    "NOPROGRESS", 
    "NOVEHICLES", 
    "_member_map_", 
    "_member_names_", 
    "_member_type_", 
    "_value2member_map_"
  ], 
  "bases": [
    "enum.Enum"
  ]
}

**Additional Topics:** Equipment and Consumables, Progression and Economy, Resources and Configuration

### resource_well.gui.impl.lobby.feature.progression_view.ProgressionState._member_type_

- Type: method
- Evidence Levels: CONFIRMED

**Documentation:**

The most base type

**Attributes and Metadata (JSON):**

{
  "owner_class": "resource_well.gui.impl.lobby.feature.progression_view.ProgressionState"
}

**Additional Topics:** Equipment and Consumables, Progression and Economy, Resources and Configuration

### resource_well.gui.impl.lobby.feature.progression_view.ProgressionView

- Type: class
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "attribute_count": 38, 
  "attribute_names": [
    "_COMMON_SOUND_SPACE", 
    "_ProgressionView__contributeResources", 
    "_ProgressionView__extractResources", 
    "_ProgressionView__fillEventInfo", 
    "_ProgressionView__fillProgression", 
    "_ProgressionView__fillRewards", 
    "_ProgressionView__fillSelectReward", 
    "_ProgressionView__getCurrentRewardID", 
    "_ProgressionView__getProgressionState", 
    "_ProgressionView__getReminderTimeLeft", 
    "_ProgressionView__getRewardModel", 
    "_ProgressionView__getRewardState", 
    "_ProgressionView__goBack", 
    "_ProgressionView__onEventUpdated", 
    "_ProgressionView__onNumberRequesterUpdated", 
    "_ProgressionView__onResourcesReturn", 
    "_ProgressionView__onSettingsChanged", 
    "_ProgressionView__previewCallback", 
    "_ProgressionView__resourceWell", 
    "_ProgressionView__selectReward", 
    "_ProgressionView__showHangar", 
    "_ProgressionView__showPreview", 
    "_ProgressionView__updateEventTime", 
    "_ProgressionView__updateModel", 
    "_abc_cache", 
    "_abc_negative_cache", 
    "_abc_negative_cache_version", 
    "_abc_registry", 
    "_finalize", 
    "_getEvents", 
    "_onLoading", 
    "createToolTipContent", 
    "viewModel"
  ], 
  "bases": [
    "gui.impl.pub.view_impl.ViewImpl"
  ]
}

**Additional Topics:** Equipment and Consumables, Progression and Economy, Resources and Configuration

### resource_well.gui.impl.lobby.feature.progression_view.ProgressionView._ProgressionView__contributeResources

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (*args)

**Attributes and Metadata (JSON):**

{
  "owner_class": "resource_well.gui.impl.lobby.feature.progression_view.ProgressionView"
}

**Additional Topics:** Resources and Configuration, Equipment and Consumables, Progression and Economy

### resource_well.gui.impl.lobby.feature.progression_view.ProgressionView._ProgressionView__extractResources

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (*args, **kwargs)

**Attributes and Metadata (JSON):**

{
  "owner_class": "resource_well.gui.impl.lobby.feature.progression_view.ProgressionView"
}

**Additional Topics:** Resources and Configuration, Equipment and Consumables, Progression and Economy

### resource_well.gui.impl.lobby.feature.progression_view.ProgressionView._ProgressionView__fillEventInfo

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, *args, **kwargs)

**Attributes and Metadata (JSON):**

{
  "owner_class": "resource_well.gui.impl.lobby.feature.progression_view.ProgressionView"
}

**Additional Topics:** Equipment and Consumables, Events and Handlers, Progression and Economy, Resources and Configuration

### resource_well.gui.impl.lobby.feature.progression_view.ProgressionView._ProgressionView__fillProgression

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, *args, **kwargs)

**Attributes and Metadata (JSON):**

{
  "owner_class": "resource_well.gui.impl.lobby.feature.progression_view.ProgressionView"
}

**Additional Topics:** Equipment and Consumables, Progression and Economy, Resources and Configuration

### resource_well.gui.impl.lobby.feature.progression_view.ProgressionView._ProgressionView__fillRewards

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, rewards)

**Attributes and Metadata (JSON):**

{
  "owner_class": "resource_well.gui.impl.lobby.feature.progression_view.ProgressionView"
}

**Additional Topics:** Progression and Economy, Equipment and Consumables, Resources and Configuration

### resource_well.gui.impl.lobby.feature.progression_view.ProgressionView._ProgressionView__fillSelectReward

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "resource_well.gui.impl.lobby.feature.progression_view.ProgressionView"
}

**Additional Topics:** Progression and Economy, Equipment and Consumables, Resources and Configuration

### resource_well.gui.impl.lobby.feature.progression_view.ProgressionView._ProgressionView__getCurrentRewardID

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "resource_well.gui.impl.lobby.feature.progression_view.ProgressionView"
}

**Additional Topics:** Progression and Economy, Equipment and Consumables, Resources and Configuration

### resource_well.gui.impl.lobby.feature.progression_view.ProgressionView._ProgressionView__getProgressionState

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "resource_well.gui.impl.lobby.feature.progression_view.ProgressionView"
}

**Additional Topics:** Equipment and Consumables, Progression and Economy, Resources and Configuration

### resource_well.gui.impl.lobby.feature.progression_view.ProgressionView._ProgressionView__getReminderTimeLeft

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "resource_well.gui.impl.lobby.feature.progression_view.ProgressionView"
}

**Additional Topics:** Equipment and Consumables, Progression and Economy, Resources and Configuration

### resource_well.gui.impl.lobby.feature.progression_view.ProgressionView._ProgressionView__getRewardModel

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, rewardID, reward)

**Attributes and Metadata (JSON):**

{
  "owner_class": "resource_well.gui.impl.lobby.feature.progression_view.ProgressionView"
}

**Additional Topics:** Progression and Economy, Battle Modes and Scenarios, Equipment and Consumables, Resources and Configuration

### resource_well.gui.impl.lobby.feature.progression_view.ProgressionView._ProgressionView__getRewardState

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, rewardID, rewardVehicle)

**Attributes and Metadata (JSON):**

{
  "owner_class": "resource_well.gui.impl.lobby.feature.progression_view.ProgressionView"
}

**Additional Topics:** Progression and Economy, Equipment and Consumables, Resources and Configuration

### resource_well.gui.impl.lobby.feature.progression_view.ProgressionView._ProgressionView__goBack

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "resource_well.gui.impl.lobby.feature.progression_view.ProgressionView"
}

**Additional Topics:** Equipment and Consumables, Progression and Economy, Resources and Configuration

### resource_well.gui.impl.lobby.feature.progression_view.ProgressionView._ProgressionView__onEventUpdated

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "resource_well.gui.impl.lobby.feature.progression_view.ProgressionView"
}

**Additional Topics:** Equipment and Consumables, Events and Handlers, Progression and Economy, Resources and Configuration

### resource_well.gui.impl.lobby.feature.progression_view.ProgressionView._ProgressionView__onNumberRequesterUpdated

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "resource_well.gui.impl.lobby.feature.progression_view.ProgressionView"
}

**Additional Topics:** Client-Server Communication, Equipment and Consumables, Missions and Objectives, Progression and Economy

### resource_well.gui.impl.lobby.feature.progression_view.ProgressionView._ProgressionView__onResourcesReturn

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (*args)

**Attributes and Metadata (JSON):**

{
  "owner_class": "resource_well.gui.impl.lobby.feature.progression_view.ProgressionView"
}

**Additional Topics:** Resources and Configuration, Equipment and Consumables, Progression and Economy

### resource_well.gui.impl.lobby.feature.progression_view.ProgressionView._ProgressionView__onSettingsChanged

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "resource_well.gui.impl.lobby.feature.progression_view.ProgressionView"
}

**Additional Topics:** Resources and Configuration, Equipment and Consumables, Progression and Economy, XML and Game Configuration

### resource_well.gui.impl.lobby.feature.progression_view.ProgressionView._ProgressionView__previewCallback

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "resource_well.gui.impl.lobby.feature.progression_view.ProgressionView"
}

**Additional Topics:** Client-Server Communication, Equipment and Consumables, Events and Handlers, Progression and Economy

### resource_well.gui.impl.lobby.feature.progression_view.ProgressionView._ProgressionView__selectReward

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (*args)

**Attributes and Metadata (JSON):**

{
  "owner_class": "resource_well.gui.impl.lobby.feature.progression_view.ProgressionView"
}

**Additional Topics:** Progression and Economy, Equipment and Consumables, Resources and Configuration

### resource_well.gui.impl.lobby.feature.progression_view.ProgressionView._ProgressionView__showHangar

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "resource_well.gui.impl.lobby.feature.progression_view.ProgressionView"
}

**Additional Topics:** Equipment and Consumables, Hangar and Garage, Progression and Economy, Resources and Configuration

### resource_well.gui.impl.lobby.feature.progression_view.ProgressionView._ProgressionView__showPreview

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (*args)

**Attributes and Metadata (JSON):**

{
  "owner_class": "resource_well.gui.impl.lobby.feature.progression_view.ProgressionView"
}

**Additional Topics:** Equipment and Consumables, Progression and Economy, Resources and Configuration

### resource_well.gui.impl.lobby.feature.progression_view.ProgressionView._ProgressionView__updateEventTime

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, *args, **kwargs)

**Attributes and Metadata (JSON):**

{
  "owner_class": "resource_well.gui.impl.lobby.feature.progression_view.ProgressionView"
}

**Additional Topics:** Equipment and Consumables, Events and Handlers, Progression and Economy, Resources and Configuration

### resource_well.gui.impl.lobby.feature.progression_view.ProgressionView._ProgressionView__updateModel

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "resource_well.gui.impl.lobby.feature.progression_view.ProgressionView"
}

**Additional Topics:** Battle Modes and Scenarios, Equipment and Consumables, Progression and Economy, Resources and Configuration

### resource_well.gui.impl.lobby.feature.progression_view.ProgressionView._finalize

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "resource_well.gui.impl.lobby.feature.progression_view.ProgressionView"
}

**Additional Topics:** Equipment and Consumables, Progression and Economy, Resources and Configuration

### resource_well.gui.impl.lobby.feature.progression_view.ProgressionView._getEvents

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "resource_well.gui.impl.lobby.feature.progression_view.ProgressionView"
}

**Additional Topics:** Equipment and Consumables, Events and Handlers, Progression and Economy, Resources and Configuration

### resource_well.gui.impl.lobby.feature.progression_view.ProgressionView._onLoading

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, *args, **kwargs)

**Attributes and Metadata (JSON):**

{
  "owner_class": "resource_well.gui.impl.lobby.feature.progression_view.ProgressionView"
}

**Additional Topics:** Equipment and Consumables, Progression and Economy, Resources and Configuration

### resource_well.gui.impl.lobby.feature.progression_view.ProgressionView.createToolTipContent

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, event, contentID)

**Attributes and Metadata (JSON):**

{
  "owner_class": "resource_well.gui.impl.lobby.feature.progression_view.ProgressionView"
}

**Additional Topics:** Equipment and Consumables, Progression and Economy, Resources and Configuration

### resource_well.gui.impl.lobby.feature.progression_view.ProgressionView.viewModel

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "resource_well.gui.impl.lobby.feature.progression_view.ProgressionView"
}

**Additional Topics:** Battle Modes and Scenarios, Equipment and Consumables, Progression and Economy, Resources and Configuration

### resource_well.gui.impl.lobby.feature.progression_view.ProgressionViewModel

- Type: class
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "attribute_count": 31, 
  "attribute_names": [
    "_initialize", 
    "getCurrentRewardId", 
    "getEndDate", 
    "getEventMode", 
    "getIsEventEndingSoon", 
    "getProgression", 
    "getProgressionState", 
    "getRewards", 
    "getRewardsType", 
    "getShowBlur", 
    "getTimeLeft", 
    "onAboutClick", 
    "onClose", 
    "onHangarShow", 
    "onPreview", 
    "onResourcesContribute", 
    "onResourcesReturn", 
    "onRewardSelected", 
    "setCurrentRewardId", 
    "setEndDate", 
    "setEventMode", 
    "setIsEventEndingSoon", 
    "setProgression", 
    "setProgressionState", 
    "setRewards", 
    "setShowBlur", 
    "setTimeLeft"
  ], 
  "bases": [
    "frameworks.wulf.view.view_model.ViewModel"
  ]
}

**Additional Topics:** Battle Modes and Scenarios, Equipment and Consumables, Progression and Economy, Resources and Configuration

### resource_well.gui.impl.lobby.feature.progression_view.ProgressionViewModel._initialize

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "resource_well.gui.impl.lobby.feature.progression_view.ProgressionViewModel"
}

**Additional Topics:** Battle Modes and Scenarios, Equipment and Consumables, Progression and Economy, Resources and Configuration

### resource_well.gui.impl.lobby.feature.progression_view.ProgressionViewModel.getCurrentRewardId

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "resource_well.gui.impl.lobby.feature.progression_view.ProgressionViewModel"
}

**Additional Topics:** Progression and Economy, Battle Modes and Scenarios, Equipment and Consumables, Resources and Configuration

### resource_well.gui.impl.lobby.feature.progression_view.ProgressionViewModel.getEndDate

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "resource_well.gui.impl.lobby.feature.progression_view.ProgressionViewModel"
}

**Additional Topics:** Battle Modes and Scenarios, Equipment and Consumables, Progression and Economy, Resources and Configuration

### resource_well.gui.impl.lobby.feature.progression_view.ProgressionViewModel.getEventMode

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "resource_well.gui.impl.lobby.feature.progression_view.ProgressionViewModel"
}

**Additional Topics:** Battle Modes and Scenarios, Equipment and Consumables, Events and Handlers, Progression and Economy

### resource_well.gui.impl.lobby.feature.progression_view.ProgressionViewModel.getIsEventEndingSoon

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "resource_well.gui.impl.lobby.feature.progression_view.ProgressionViewModel"
}

**Additional Topics:** Battle Modes and Scenarios, Equipment and Consumables, Events and Handlers, Progression and Economy

### resource_well.gui.impl.lobby.feature.progression_view.ProgressionViewModel.getProgression

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "resource_well.gui.impl.lobby.feature.progression_view.ProgressionViewModel"
}

**Additional Topics:** Battle Modes and Scenarios, Equipment and Consumables, Progression and Economy, Resources and Configuration

### resource_well.gui.impl.lobby.feature.progression_view.ProgressionViewModel.getProgressionState

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "resource_well.gui.impl.lobby.feature.progression_view.ProgressionViewModel"
}

**Additional Topics:** Battle Modes and Scenarios, Equipment and Consumables, Progression and Economy, Resources and Configuration

### resource_well.gui.impl.lobby.feature.progression_view.ProgressionViewModel.getRewards

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "resource_well.gui.impl.lobby.feature.progression_view.ProgressionViewModel"
}

**Additional Topics:** Progression and Economy, Battle Modes and Scenarios, Equipment and Consumables, Resources and Configuration

### resource_well.gui.impl.lobby.feature.progression_view.ProgressionViewModel.getRewardsType

- Type: method
- Evidence Levels: CONFIRMED
- Signature: ()

**Attributes and Metadata (JSON):**

{
  "owner_class": "resource_well.gui.impl.lobby.feature.progression_view.ProgressionViewModel"
}

**Additional Topics:** Progression and Economy, Battle Modes and Scenarios, Equipment and Consumables, Resources and Configuration

### resource_well.gui.impl.lobby.feature.progression_view.ProgressionViewModel.getShowBlur

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "resource_well.gui.impl.lobby.feature.progression_view.ProgressionViewModel"
}

**Additional Topics:** Battle Modes and Scenarios, Equipment and Consumables, Progression and Economy, Resources and Configuration

### resource_well.gui.impl.lobby.feature.progression_view.ProgressionViewModel.getTimeLeft

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "resource_well.gui.impl.lobby.feature.progression_view.ProgressionViewModel"
}

**Additional Topics:** Battle Modes and Scenarios, Equipment and Consumables, Progression and Economy, Resources and Configuration

### resource_well.gui.impl.lobby.feature.progression_view.ProgressionViewModel.setCurrentRewardId

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, value)

**Attributes and Metadata (JSON):**

{
  "owner_class": "resource_well.gui.impl.lobby.feature.progression_view.ProgressionViewModel"
}

**Additional Topics:** Progression and Economy, Battle Modes and Scenarios, Equipment and Consumables, Resources and Configuration

### resource_well.gui.impl.lobby.feature.progression_view.ProgressionViewModel.setEndDate

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, value)

**Attributes and Metadata (JSON):**

{
  "owner_class": "resource_well.gui.impl.lobby.feature.progression_view.ProgressionViewModel"
}

**Additional Topics:** Battle Modes and Scenarios, Equipment and Consumables, Progression and Economy, Resources and Configuration

### resource_well.gui.impl.lobby.feature.progression_view.ProgressionViewModel.setEventMode

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, value)

**Attributes and Metadata (JSON):**

{
  "owner_class": "resource_well.gui.impl.lobby.feature.progression_view.ProgressionViewModel"
}

**Additional Topics:** Battle Modes and Scenarios, Equipment and Consumables, Events and Handlers, Progression and Economy

### resource_well.gui.impl.lobby.feature.progression_view.ProgressionViewModel.setIsEventEndingSoon

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, value)

**Attributes and Metadata (JSON):**

{
  "owner_class": "resource_well.gui.impl.lobby.feature.progression_view.ProgressionViewModel"
}

**Additional Topics:** Battle Modes and Scenarios, Equipment and Consumables, Events and Handlers, Progression and Economy

### resource_well.gui.impl.lobby.feature.progression_view.ProgressionViewModel.setProgression

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, value)

**Attributes and Metadata (JSON):**

{
  "owner_class": "resource_well.gui.impl.lobby.feature.progression_view.ProgressionViewModel"
}

**Additional Topics:** Battle Modes and Scenarios, Equipment and Consumables, Progression and Economy, Resources and Configuration

### resource_well.gui.impl.lobby.feature.progression_view.ProgressionViewModel.setProgressionState

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, value)

**Attributes and Metadata (JSON):**

{
  "owner_class": "resource_well.gui.impl.lobby.feature.progression_view.ProgressionViewModel"
}

**Additional Topics:** Battle Modes and Scenarios, Equipment and Consumables, Progression and Economy, Resources and Configuration

### resource_well.gui.impl.lobby.feature.progression_view.ProgressionViewModel.setRewards

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, value)

**Attributes and Metadata (JSON):**

{
  "owner_class": "resource_well.gui.impl.lobby.feature.progression_view.ProgressionViewModel"
}

**Additional Topics:** Progression and Economy, Battle Modes and Scenarios, Equipment and Consumables, Resources and Configuration

### resource_well.gui.impl.lobby.feature.progression_view.ProgressionViewModel.setShowBlur

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, value)

**Attributes and Metadata (JSON):**

{
  "owner_class": "resource_well.gui.impl.lobby.feature.progression_view.ProgressionViewModel"
}

**Additional Topics:** Battle Modes and Scenarios, Equipment and Consumables, Progression and Economy, Resources and Configuration

### resource_well.gui.impl.lobby.feature.progression_view.ProgressionViewModel.setTimeLeft

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, value)

**Attributes and Metadata (JSON):**

{
  "owner_class": "resource_well.gui.impl.lobby.feature.progression_view.ProgressionViewModel"
}

**Additional Topics:** Battle Modes and Scenarios, Equipment and Consumables, Progression and Economy, Resources and Configuration

### resource_well.gui.impl.lobby.feature.progression_view.ProgressionWindow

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

### resource_well.gui.impl.lobby.feature.progression_view.PurchaseMode

- Type: class
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "attribute_count": 14, 
  "attribute_names": [
    "ONE_SERIAL_PRODUCT", 
    "SEQUENTIAL_PRODUCT", 
    "TWO_PARALLEL_PRODUCTS", 
    "_member_map_", 
    "_member_names_", 
    "_member_type_", 
    "_value2member_map_"
  ], 
  "bases": [
    "enum.Enum"
  ]
}

**Additional Topics:** Battle Modes and Scenarios, Equipment and Consumables, Progression and Economy, Resources and Configuration

### resource_well.gui.impl.lobby.feature.progression_view.PurchaseMode._member_type_

- Type: method
- Evidence Levels: CONFIRMED

**Documentation:**

The most base type

**Attributes and Metadata (JSON):**

{
  "owner_class": "resource_well.gui.impl.lobby.feature.progression_view.PurchaseMode"
}

**Additional Topics:** Battle Modes and Scenarios, Equipment and Consumables, Progression and Economy, Resources and Configuration

### resource_well.gui.impl.lobby.feature.progression_view.R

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

**Additional Topics:** XML and Game Configuration, Equipment and Consumables, Progression and Economy, Resources and Configuration

### resource_well.gui.impl.lobby.feature.progression_view.RESOURCE_WELL_SOUND_SPACE

- Type: runtime_instance
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "attribute_count": 10, 
  "attribute_names": [
    {
      "name": "name", 
      "type": "__builtin__.str"
    }, 
    {
      "name": "entranceStates", 
      "type": "__builtin__.dict"
    }, 
    {
      "name": "exitStates", 
      "type": "__builtin__.dict"
    }, 
    {
      "name": "persistentSounds", 
      "type": "__builtin__.tuple"
    }, 
    {
      "name": "stoppableSounds", 
      "type": "__builtin__.tuple"
    }, 
    {
      "name": "priorities", 
      "type": "__builtin__.tuple"
    }, 
    {
      "name": "autoStart", 
      "type": "__builtin__.bool"
    }, 
    {
      "name": "enterEvent", 
      "type": "__builtin__.str"
    }, 
    {
      "name": "exitEvent", 
      "type": "__builtin__.str"
    }, 
    {
      "name": "parentSpace", 
      "type": "__builtin__.NoneType"
    }
  ], 
  "class": "sound_gui_manager.CommonSoundSpaceSettings"
}

**Additional Topics:** Sound and Audio, Equipment and Consumables, Progression and Economy, Resources and Configuration

### resource_well.gui.impl.lobby.feature.progression_view.ResourceWellTakeBackProcessor

- Type: class
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "attribute_count": 7, 
  "attribute_names": [
    "_ResourceWellTakeBackProcessor__resourceWell", 
    "_errorHandler", 
    "_request", 
    "_successHandler"
  ], 
  "bases": [
    "gui.shared.gui_items.processors.Processor"
  ]
}

**Additional Topics:** Equipment and Consumables, Platform and System Integration, Progression and Economy, Resources and Configuration

### resource_well.gui.impl.lobby.feature.progression_view.ResourceWellTakeBackProcessor._errorHandler

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "resource_well.gui.impl.lobby.feature.progression_view.ResourceWellTakeBackProcessor"
}

**Additional Topics:** Equipment and Consumables, Events and Handlers, Platform and System Integration, Progression and Economy

### resource_well.gui.impl.lobby.feature.progression_view.ResourceWellTakeBackProcessor._request

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, callback)

**Attributes and Metadata (JSON):**

{
  "owner_class": "resource_well.gui.impl.lobby.feature.progression_view.ResourceWellTakeBackProcessor"
}

**Additional Topics:** Client-Server Communication, Equipment and Consumables, Missions and Objectives, Platform and System Integration

### resource_well.gui.impl.lobby.feature.progression_view.ResourceWellTakeBackProcessor._successHandler

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "resource_well.gui.impl.lobby.feature.progression_view.ResourceWellTakeBackProcessor"
}

**Additional Topics:** Equipment and Consumables, Events and Handlers, Platform and System Integration, Progression and Economy

### resource_well.gui.impl.lobby.feature.progression_view.RewardModel

- Type: class
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "attribute_count": 19, 
  "attribute_names": [
    "_initialize", 
    "getHasStyle", 
    "getPersonalNumber", 
    "getRewardId", 
    "getState", 
    "getVehicleInfoType", 
    "getVehiclesLeftCount", 
    "getVehiclesLimit", 
    "setHasStyle", 
    "setPersonalNumber", 
    "setRewardId", 
    "setState", 
    "setVehiclesLeftCount", 
    "setVehiclesLimit", 
    "vehicleInfo"
  ], 
  "bases": [
    "frameworks.wulf.view.view_model.ViewModel"
  ]
}

**Additional Topics:** Progression and Economy, Battle Modes and Scenarios, Equipment and Consumables, Resources and Configuration

### resource_well.gui.impl.lobby.feature.progression_view.RewardModel._initialize

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "resource_well.gui.impl.lobby.feature.progression_view.RewardModel"
}

**Additional Topics:** Progression and Economy, Battle Modes and Scenarios, Equipment and Consumables, Resources and Configuration

### resource_well.gui.impl.lobby.feature.progression_view.RewardModel.getHasStyle

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "resource_well.gui.impl.lobby.feature.progression_view.RewardModel"
}

**Additional Topics:** Progression and Economy, Battle Modes and Scenarios, Vehicle Customization, Equipment and Consumables

### resource_well.gui.impl.lobby.feature.progression_view.RewardModel.getPersonalNumber

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "resource_well.gui.impl.lobby.feature.progression_view.RewardModel"
}

**Additional Topics:** Progression and Economy, Battle Modes and Scenarios, Equipment and Consumables, Resources and Configuration

### resource_well.gui.impl.lobby.feature.progression_view.RewardModel.getRewardId

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "resource_well.gui.impl.lobby.feature.progression_view.RewardModel"
}

**Additional Topics:** Progression and Economy, Battle Modes and Scenarios, Equipment and Consumables, Resources and Configuration

### resource_well.gui.impl.lobby.feature.progression_view.RewardModel.getState

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "resource_well.gui.impl.lobby.feature.progression_view.RewardModel"
}

**Additional Topics:** Progression and Economy, Battle Modes and Scenarios, Equipment and Consumables, Resources and Configuration

### resource_well.gui.impl.lobby.feature.progression_view.RewardModel.getVehicleInfoType

- Type: method
- Evidence Levels: CONFIRMED
- Signature: ()

**Attributes and Metadata (JSON):**

{
  "owner_class": "resource_well.gui.impl.lobby.feature.progression_view.RewardModel"
}

**Additional Topics:** Progression and Economy, Vehicles, Battle Modes and Scenarios, Equipment and Consumables

### resource_well.gui.impl.lobby.feature.progression_view.RewardModel.getVehiclesLeftCount

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "resource_well.gui.impl.lobby.feature.progression_view.RewardModel"
}

**Additional Topics:** Progression and Economy, Battle Modes and Scenarios, Equipment and Consumables, Resources and Configuration

### resource_well.gui.impl.lobby.feature.progression_view.RewardModel.getVehiclesLimit

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "resource_well.gui.impl.lobby.feature.progression_view.RewardModel"
}

**Additional Topics:** Progression and Economy, Battle Modes and Scenarios, Equipment and Consumables, Resources and Configuration

### resource_well.gui.impl.lobby.feature.progression_view.RewardModel.setHasStyle

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, value)

**Attributes and Metadata (JSON):**

{
  "owner_class": "resource_well.gui.impl.lobby.feature.progression_view.RewardModel"
}

**Additional Topics:** Progression and Economy, Battle Modes and Scenarios, Vehicle Customization, Equipment and Consumables

### resource_well.gui.impl.lobby.feature.progression_view.RewardModel.setPersonalNumber

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, value)

**Attributes and Metadata (JSON):**

{
  "owner_class": "resource_well.gui.impl.lobby.feature.progression_view.RewardModel"
}

**Additional Topics:** Progression and Economy, Battle Modes and Scenarios, Equipment and Consumables, Resources and Configuration

### resource_well.gui.impl.lobby.feature.progression_view.RewardModel.setRewardId

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, value)

**Attributes and Metadata (JSON):**

{
  "owner_class": "resource_well.gui.impl.lobby.feature.progression_view.RewardModel"
}

**Additional Topics:** Progression and Economy, Battle Modes and Scenarios, Equipment and Consumables, Resources and Configuration

### resource_well.gui.impl.lobby.feature.progression_view.RewardModel.setState

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, value)

**Attributes and Metadata (JSON):**

{
  "owner_class": "resource_well.gui.impl.lobby.feature.progression_view.RewardModel"
}

**Additional Topics:** Progression and Economy, Battle Modes and Scenarios, Equipment and Consumables, Resources and Configuration

### resource_well.gui.impl.lobby.feature.progression_view.RewardModel.setVehiclesLeftCount

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, value)

**Attributes and Metadata (JSON):**

{
  "owner_class": "resource_well.gui.impl.lobby.feature.progression_view.RewardModel"
}

**Additional Topics:** Progression and Economy, Battle Modes and Scenarios, Equipment and Consumables, Resources and Configuration

### resource_well.gui.impl.lobby.feature.progression_view.RewardModel.setVehiclesLimit

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, value)

**Attributes and Metadata (JSON):**

{
  "owner_class": "resource_well.gui.impl.lobby.feature.progression_view.RewardModel"
}

**Additional Topics:** Progression and Economy, Battle Modes and Scenarios, Equipment and Consumables, Resources and Configuration

### resource_well.gui.impl.lobby.feature.progression_view.RewardModel.vehicleInfo

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "resource_well.gui.impl.lobby.feature.progression_view.RewardModel"
}

**Additional Topics:** Progression and Economy, Vehicles, Battle Modes and Scenarios, Equipment and Consumables

### resource_well.gui.impl.lobby.feature.progression_view.RewardState

- Type: class
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "attribute_count": 17, 
  "attribute_names": [
    "ACTIVE", 
    "ALREADY_IN_GARAGE", 
    "ALREADY_RECEIVED", 
    "COUNT_NOT_AVAILABLE", 
    "NOT_AVAILABLE", 
    "SOLD_OUT", 
    "_member_map_", 
    "_member_names_", 
    "_member_type_", 
    "_value2member_map_"
  ], 
  "bases": [
    "enum.Enum"
  ]
}

**Additional Topics:** Progression and Economy, Equipment and Consumables, Resources and Configuration

### resource_well.gui.impl.lobby.feature.progression_view.RewardState._member_type_

- Type: method
- Evidence Levels: CONFIRMED

**Documentation:**

The most base type

**Attributes and Metadata (JSON):**

{
  "owner_class": "resource_well.gui.impl.lobby.feature.progression_view.RewardState"
}

**Additional Topics:** Progression and Economy, Equipment and Consumables, Resources and Configuration

### resource_well.gui.impl.lobby.feature.progression_view.SerialNumberTooltip

- Type: class
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "attribute_count": 9, 
  "attribute_names": [
    "_abc_cache", 
    "_abc_negative_cache", 
    "_abc_negative_cache_version", 
    "_abc_registry"
  ], 
  "bases": [
    "gui.impl.pub.view_impl.ViewImpl"
  ]
}

**Additional Topics:** Equipment and Consumables, Progression and Economy, Resources and Configuration

### resource_well.gui.impl.lobby.feature.progression_view.SimpleNotifier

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

**Additional Topics:** Equipment and Consumables, Progression and Economy, Resources and Configuration

### resource_well.gui.impl.lobby.feature.progression_view.SimpleNotifier._getNextNotificationDelta

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, delta)

**Attributes and Metadata (JSON):**

{
  "owner_class": "resource_well.gui.impl.lobby.feature.progression_view.SimpleNotifier"
}

**Additional Topics:** Equipment and Consumables, Progression and Economy, Resources and Configuration, Social Features and Communication

### resource_well.gui.impl.lobby.feature.progression_view.TabID

- Type: class
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "attribute_count": 23, 
  "attribute_names": [
    "BASE_VEHICLE", 
    "NONE", 
    "PERSONAL_NUMBER_VEHICLE", 
    "STYLE", 
    "VEHICLE", 
    "_member_map_", 
    "_member_names_", 
    "_member_type_", 
    "_value2member_map_"
  ], 
  "bases": [
    "enum.IntEnum"
  ]
}

**Additional Topics:** Equipment and Consumables, Progression and Economy, Resources and Configuration

### resource_well.gui.impl.lobby.feature.progression_view.TabID._member_type_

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
  "owner_class": "resource_well.gui.impl.lobby.feature.progression_view.TabID"
}

**Additional Topics:** Equipment and Consumables, Localization and Text, Progression and Economy, Resources and Configuration

### resource_well.gui.impl.lobby.feature.progression_view.VEHPREVIEW_CONSTANTS

- Type: class
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "attribute_count": 40, 
  "attribute_names": [
    "BATTLE_BONUS", 
    "BOTTOM_PANEL_LINKAGE", 
    "BOTTOM_PANEL_OFFER_GIFT_LINKAGE", 
    "BOTTOM_PANEL_OFFER_GIFT_PY_ALIAS", 
    "BOTTOM_PANEL_PY_ALIAS", 
    "BOTTOM_PANEL_SHOWCASE_STYLE_BUYING_LINKAGE", 
    "BOTTOM_PANEL_SHOWCASE_STYLE_BUYING_PY_ALIAS", 
    "BOTTOM_PANEL_STYLE_BUYING_LINKAGE", 
    "BOTTOM_PANEL_STYLE_BUYING_PY_ALIAS", 
    "BOTTOM_PANEL_STYLE_PROGRESSION_LINKAGE", 
    "BOTTOM_PANEL_STYLE_PROGRESSION_PY_ALIAS", 
    "BOTTOM_PANEL_TRADE_IN_LINKAGE", 
    "BOTTOM_PANEL_TRADE_IN_PY_ALIAS", 
    "BOTTOM_PANEL_WELL", 
    "BOTTOM_PANEL_WELL_PY_ALIAS", 
    "BOTTOM_PANEL_WOT_PLUS_LINKAGE", 
    "BROWSE_LINKAGE", 
    "COLLECTIBLE", 
    "COLLECTIBLE_WITHOUT_MODULES", 
    "CREDIT_BONUS", 
    "CREW_BONUS", 
    "CREW_INFO_DATA_CLASS_NAME", 
    "CREW_INFO_LINKAGE", 
    "CREW_TAB_INJECT", 
    "ELITE_FACT_SHEET_DATA_CLASS_NAME", 
    "ELITE_FACT_SHEET_LINKAGE", 
    "FACT_SHEET_DATA_CLASS_NAME", 
    "FACT_SHEET_LINKAGE", 
    "MODULES_LINKAGE", 
    "MODULES_PY_ALIAS", 
    "PARAMETERS_PY_ALIAS", 
    "REGULAR", 
    "REPLACE_BONUS", 
    "TOP_PANEL_TABS_LINKAGE", 
    "TOP_PANEL_TABS_PY_ALIAS", 
    "TRADE_OFF_WIDGET_ALIAS"
  ], 
  "bases": [
    "__builtin__.object"
  ]
}

**Additional Topics:** Equipment and Consumables, Progression and Economy, Resources and Configuration

### resource_well.gui.impl.lobby.feature.progression_view.ViewFlags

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

**Additional Topics:** Equipment and Consumables, Progression and Economy, Resources and Configuration

### resource_well.gui.impl.lobby.feature.progression_view.ViewFlags.getViewType

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (cls, flags)

**Attributes and Metadata (JSON):**

{
  "owner_class": "resource_well.gui.impl.lobby.feature.progression_view.ViewFlags"
}

**Additional Topics:** Equipment and Consumables, Progression and Economy, Resources and Configuration

### resource_well.gui.impl.lobby.feature.progression_view.ViewImpl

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

**Additional Topics:** Equipment and Consumables, Progression and Economy, Resources and Configuration

### resource_well.gui.impl.lobby.feature.progression_view.ViewImpl._ViewImpl__createAdvancedTooltipContentWindow

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, event, parentWindow)

**Attributes and Metadata (JSON):**

{
  "owner_class": "resource_well.gui.impl.lobby.feature.progression_view.ViewImpl"
}

### resource_well.gui.impl.lobby.feature.progression_view.ViewImpl._ViewImpl__createBackportPopOverContent

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, event)

**Attributes and Metadata (JSON):**

{
  "owner_class": "resource_well.gui.impl.lobby.feature.progression_view.ViewImpl"
}

**Additional Topics:** Equipment and Consumables, Progression and Economy, Resources and Configuration

### resource_well.gui.impl.lobby.feature.progression_view.ViewImpl._ViewImpl__createSpecialTooltipContentWindow

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, event, parentWindow)

**Attributes and Metadata (JSON):**

{
  "owner_class": "resource_well.gui.impl.lobby.feature.progression_view.ViewImpl"
}

### resource_well.gui.impl.lobby.feature.progression_view.ViewImpl._finalize

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "resource_well.gui.impl.lobby.feature.progression_view.ViewImpl"
}

**Additional Topics:** Equipment and Consumables, Progression and Economy, Resources and Configuration

### resource_well.gui.impl.lobby.feature.progression_view.ViewImpl._getPopOverLayer

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "resource_well.gui.impl.lobby.feature.progression_view.ViewImpl"
}

**Additional Topics:** Equipment and Consumables, Progression and Economy, Resources and Configuration

### resource_well.gui.impl.lobby.feature.progression_view.ViewImpl._onLoading

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, *args, **kwargs)

**Attributes and Metadata (JSON):**

{
  "owner_class": "resource_well.gui.impl.lobby.feature.progression_view.ViewImpl"
}

**Additional Topics:** Equipment and Consumables, Progression and Economy, Resources and Configuration

### resource_well.gui.impl.lobby.feature.progression_view.ViewImpl.createContextMenu

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, event)

**Attributes and Metadata (JSON):**

{
  "owner_class": "resource_well.gui.impl.lobby.feature.progression_view.ViewImpl"
}

**Additional Topics:** Equipment and Consumables, Localization and Text, Progression and Economy, Resources and Configuration

### resource_well.gui.impl.lobby.feature.progression_view.ViewImpl.createContextMenuContent

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, event)

**Attributes and Metadata (JSON):**

{
  "owner_class": "resource_well.gui.impl.lobby.feature.progression_view.ViewImpl"
}

**Additional Topics:** Equipment and Consumables, Localization and Text, Progression and Economy, Resources and Configuration

### resource_well.gui.impl.lobby.feature.progression_view.ViewImpl.createPopOver

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, event)

**Attributes and Metadata (JSON):**

{
  "owner_class": "resource_well.gui.impl.lobby.feature.progression_view.ViewImpl"
}

**Additional Topics:** Equipment and Consumables, Progression and Economy, Resources and Configuration

### resource_well.gui.impl.lobby.feature.progression_view.ViewImpl.createPopOverContent

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, event)

**Attributes and Metadata (JSON):**

{
  "owner_class": "resource_well.gui.impl.lobby.feature.progression_view.ViewImpl"
}

**Additional Topics:** Equipment and Consumables, Progression and Economy, Resources and Configuration

### resource_well.gui.impl.lobby.feature.progression_view.ViewImpl.createToolTip

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, event)

**Attributes and Metadata (JSON):**

{
  "owner_class": "resource_well.gui.impl.lobby.feature.progression_view.ViewImpl"
}

**Additional Topics:** Equipment and Consumables, Progression and Economy, Resources and Configuration

### resource_well.gui.impl.lobby.feature.progression_view.ViewImpl.createToolTipContent

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, event, contentID)

**Attributes and Metadata (JSON):**

{
  "owner_class": "resource_well.gui.impl.lobby.feature.progression_view.ViewImpl"
}

**Additional Topics:** Equipment and Consumables, Progression and Economy, Resources and Configuration

### resource_well.gui.impl.lobby.feature.progression_view.ViewImpl.prepareBackportPopOverArgs

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, args)

**Attributes and Metadata (JSON):**

{
  "owner_class": "resource_well.gui.impl.lobby.feature.progression_view.ViewImpl"
}

**Additional Topics:** Equipment and Consumables, Progression and Economy, Resources and Configuration

### resource_well.gui.impl.lobby.feature.progression_view.ViewImpl.prepareBackportTooltipArgs

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, args)

**Attributes and Metadata (JSON):**

{
  "owner_class": "resource_well.gui.impl.lobby.feature.progression_view.ViewImpl"
}

**Additional Topics:** Equipment and Consumables, Progression and Economy, Resources and Configuration

### resource_well.gui.impl.lobby.feature.progression_view.ViewSettings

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

**Additional Topics:** Resources and Configuration, Equipment and Consumables, Progression and Economy, XML and Game Configuration

### resource_well.gui.impl.lobby.feature.progression_view.ViewSettings.clear

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "resource_well.gui.impl.lobby.feature.progression_view.ViewSettings"
}

**Additional Topics:** Resources and Configuration, Equipment and Consumables, Progression and Economy, XML and Game Configuration

### resource_well.gui.impl.lobby.feature.progression_view.ViewSettings.flags

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": true, 
  "owner_class": "resource_well.gui.impl.lobby.feature.progression_view.ViewSettings"
}

**Additional Topics:** Resources and Configuration, Equipment and Consumables, Progression and Economy, XML and Game Configuration

### resource_well.gui.impl.lobby.feature.progression_view.ViewSettings.layoutID

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": true, 
  "owner_class": "resource_well.gui.impl.lobby.feature.progression_view.ViewSettings"
}

**Additional Topics:** Resources and Configuration, Equipment and Consumables, Progression and Economy, XML and Game Configuration

### resource_well.gui.impl.lobby.feature.progression_view.ViewSettings.model

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": true, 
  "owner_class": "resource_well.gui.impl.lobby.feature.progression_view.ViewSettings"
}

**Additional Topics:** Resources and Configuration, Battle Modes and Scenarios, Equipment and Consumables, Progression and Economy

### resource_well.gui.impl.lobby.feature.progression_view.ViewSettings.proxy

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "resource_well.gui.impl.lobby.feature.progression_view.ViewSettings"
}

**Additional Topics:** Resources and Configuration, Equipment and Consumables, Progression and Economy, XML and Game Configuration

### resource_well.gui.impl.lobby.feature.progression_view.ViewSettings.sharedLayoutID

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": true, 
  "owner_class": "resource_well.gui.impl.lobby.feature.progression_view.ViewSettings"
}

**Additional Topics:** Resources and Configuration, Equipment and Consumables, Progression and Economy, XML and Game Configuration

### resource_well.gui.impl.lobby.feature.progression_view.WindowFlags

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

### resource_well.gui.impl.lobby.feature.progression_view.WindowImpl

- Type: class
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "attribute_count": 14, 
  "attribute_names": [
    "_onClosed", 
    "_onDecoratorReady", 
    "_onDecoratorReleased", 
    "_onMinimize", 
    "area", 
    "cascade", 
    "center", 
    "gui", 
    "move", 
    "windowModel"
  ], 
  "bases": [
    "frameworks.wulf.windows_system.window.Window"
  ]
}

### resource_well.gui.impl.lobby.feature.progression_view.WindowImpl._onClosed

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "resource_well.gui.impl.lobby.feature.progression_view.WindowImpl"
}

### resource_well.gui.impl.lobby.feature.progression_view.WindowImpl._onDecoratorReady

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "resource_well.gui.impl.lobby.feature.progression_view.WindowImpl"
}

### resource_well.gui.impl.lobby.feature.progression_view.WindowImpl._onDecoratorReleased

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "resource_well.gui.impl.lobby.feature.progression_view.WindowImpl"
}

### resource_well.gui.impl.lobby.feature.progression_view.WindowImpl._onMinimize

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "resource_well.gui.impl.lobby.feature.progression_view.WindowImpl"
}

### resource_well.gui.impl.lobby.feature.progression_view.WindowImpl.area

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "resource_well.gui.impl.lobby.feature.progression_view.WindowImpl"
}

### resource_well.gui.impl.lobby.feature.progression_view.WindowImpl.cascade

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "resource_well.gui.impl.lobby.feature.progression_view.WindowImpl"
}

### resource_well.gui.impl.lobby.feature.progression_view.WindowImpl.center

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "resource_well.gui.impl.lobby.feature.progression_view.WindowImpl"
}

### resource_well.gui.impl.lobby.feature.progression_view.WindowImpl.move

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "resource_well.gui.impl.lobby.feature.progression_view.WindowImpl"
}

### resource_well.gui.impl.lobby.feature.progression_view.WindowImpl.windowModel

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "resource_well.gui.impl.lobby.feature.progression_view.WindowImpl"
}

### resource_well.gui.impl.lobby.feature.progression_view._FULL_PROGRESS

- Type: constant
- Evidence Levels: CONFIRMED

**Representation:**

100

**Attributes and Metadata (JSON):**

{
  "value_type": "__builtin__.int"
}

**Additional Topics:** Equipment and Consumables, Progression and Economy, Resources and Configuration

### resource_well.gui.impl.lobby.feature.progression_view.adisp_process

- Type: function
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "callable": true
}

**Additional Topics:** Equipment and Consumables, Platform and System Integration, Progression and Economy, Resources and Configuration

### resource_well.gui.impl.lobby.feature.progression_view.args2params

- Type: function
- Evidence Levels: CONFIRMED
- Signature: (*types)

**Attributes and Metadata (JSON):**

{
  "callable": true
}

**Additional Topics:** Equipment and Consumables, Progression and Economy, Resources and Configuration

### resource_well.gui.impl.lobby.feature.progression_view.fillVehicleInfo

- Type: function
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "callable": true
}

**Additional Topics:** Vehicles, Equipment and Consumables, Progression and Economy, Resources and Configuration

### resource_well.gui.impl.lobby.feature.progression_view.getLobbyStateMachine

- Type: function
- Evidence Levels: CONFIRMED
- Signature: ()

**Attributes and Metadata (JSON):**

{
  "callable": true
}

**Additional Topics:** Equipment and Consumables, Progression and Economy, Resources and Configuration

### resource_well.gui.impl.lobby.feature.progression_view.getRewardStyle

- Type: function
- Evidence Levels: CONFIRMED
- Signature: (*args, **kwargs)

**Attributes and Metadata (JSON):**

{
  "callable": true
}

**Additional Topics:** Progression and Economy, Vehicle Customization, Equipment and Consumables, Resources and Configuration

### resource_well.gui.impl.lobby.feature.progression_view.getSerialNumber

- Type: function
- Evidence Levels: CONFIRMED
- Signature: (*args, **kwargs)

**Attributes and Metadata (JSON):**

{
  "callable": true
}

**Additional Topics:** Equipment and Consumables, Progression and Economy, Resources and Configuration

### resource_well.gui.impl.lobby.feature.progression_view.isEventEndingsSoon

- Type: function
- Evidence Levels: CONFIRMED
- Signature: (*args, **kwargs)

**Attributes and Metadata (JSON):**

{
  "callable": true
}

**Additional Topics:** Equipment and Consumables, Events and Handlers, Progression and Economy, Resources and Configuration

### resource_well.gui.impl.lobby.feature.progression_view.replaceNoneKwargsModel

- Type: function
- Evidence Levels: CONFIRMED
- Signature: (func)

**Attributes and Metadata (JSON):**

{
  "callable": true
}

**Additional Topics:** Battle Modes and Scenarios, Equipment and Consumables, Progression and Economy, Resources and Configuration

### resource_well.gui.impl.lobby.feature.progression_view.round

- Type: function
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "callable": true
}

**Additional Topics:** Equipment and Consumables, Progression and Economy, Resources and Configuration

### resource_well.gui.impl.lobby.feature.progression_view.showHangar

- Type: function
- Evidence Levels: CONFIRMED
- Signature: ()

**Attributes and Metadata (JSON):**

{
  "callable": true
}

**Additional Topics:** Equipment and Consumables, Hangar and Garage, Progression and Economy, Resources and Configuration

### resource_well.gui.impl.lobby.feature.progression_view.showMainWindow

- Type: function
- Evidence Levels: CONFIRMED
- Signature: (*args, **kwargs)

**Attributes and Metadata (JSON):**

{
  "callable": true
}

### resource_well.gui.impl.lobby.feature.progression_view.showResourceWellVehiclePreview

- Type: function
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "callable": true
}

**Additional Topics:** Equipment and Consumables, Hangar and Garage, Progression and Economy, Resources and Configuration

### resource_well.gui.impl.lobby.feature.progression_view.showResourcesLoadingWindow

- Type: function
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "callable": true
}

**Additional Topics:** Resources and Configuration

## Relationships

- resource_well.gui.impl.lobby.feature.progression_view.PurchaseMode - **INHERITS** -> enum.Enum (Runtime class __bases__)
- resource_well.gui.impl.lobby.feature.progression_view.PurchaseMode - **DECLARES_METHOD** -> resource_well.gui.impl.lobby.feature.progression_view.PurchaseMode._member_type_ (Runtime class dictionary)
- resource_well.gui.impl.lobby.feature.progression_view.ViewFlags - **INHERITS** -> shared_utils.CONST_CONTAINER (Runtime class __bases__)
- resource_well.gui.impl.lobby.feature.progression_view.ViewFlags - **DECLARES_METHOD** -> resource_well.gui.impl.lobby.feature.progression_view.ViewFlags.getViewType (Runtime class dictionary)
- resource_well.gui.impl.lobby.feature.progression_view.TabID - **INHERITS** -> enum.IntEnum (Runtime class __bases__)
- resource_well.gui.impl.lobby.feature.progression_view.TabID - **DECLARES_METHOD** -> resource_well.gui.impl.lobby.feature.progression_view.TabID._member_type_ (Runtime class dictionary)
- resource_well.gui.impl.lobby.feature.progression_view.ProgressionWindow - **INHERITS** -> gui.impl.pub.window_impl.WindowImpl (Runtime class __bases__)
- resource_well.gui.impl.lobby.feature.progression_view.SerialNumberTooltip - **INHERITS** -> gui.impl.pub.view_impl.ViewImpl (Runtime class __bases__)
- resource_well.gui.impl.lobby.feature.progression_view.SimpleNotifier - **INHERITS** -> gui.shared.utils.scheduled_notifications._Notifier (Runtime class __bases__)
- resource_well.gui.impl.lobby.feature.progression_view.SimpleNotifier - **DECLARES_METHOD** -> resource_well.gui.impl.lobby.feature.progression_view.SimpleNotifier._getNextNotificationDelta (Runtime class dictionary)
- resource_well.gui.impl.lobby.feature.progression_view.RewardModel - **INHERITS** -> frameworks.wulf.view.view_model.ViewModel (Runtime class __bases__)
- resource_well.gui.impl.lobby.feature.progression_view.RewardModel - **DECLARES_METHOD** -> resource_well.gui.impl.lobby.feature.progression_view.RewardModel.getHasStyle (Runtime class dictionary)
- resource_well.gui.impl.lobby.feature.progression_view.RewardModel - **DECLARES_METHOD** -> resource_well.gui.impl.lobby.feature.progression_view.RewardModel.getVehicleInfoType (Runtime class dictionary)
- resource_well.gui.impl.lobby.feature.progression_view.RewardModel - **DECLARES_METHOD** -> resource_well.gui.impl.lobby.feature.progression_view.RewardModel.getState (Runtime class dictionary)
- resource_well.gui.impl.lobby.feature.progression_view.RewardModel - **DECLARES_METHOD** -> resource_well.gui.impl.lobby.feature.progression_view.RewardModel.getRewardId (Runtime class dictionary)
- resource_well.gui.impl.lobby.feature.progression_view.RewardModel - **DECLARES_METHOD** -> resource_well.gui.impl.lobby.feature.progression_view.RewardModel.getVehiclesLimit (Runtime class dictionary)
- resource_well.gui.impl.lobby.feature.progression_view.RewardModel - **DECLARES_METHOD** -> resource_well.gui.impl.lobby.feature.progression_view.RewardModel.setState (Runtime class dictionary)
- resource_well.gui.impl.lobby.feature.progression_view.RewardModel - **DECLARES_METHOD** -> resource_well.gui.impl.lobby.feature.progression_view.RewardModel.getVehiclesLeftCount (Runtime class dictionary)
- resource_well.gui.impl.lobby.feature.progression_view.RewardModel - **DECLARES_METHOD** -> resource_well.gui.impl.lobby.feature.progression_view.RewardModel.setHasStyle (Runtime class dictionary)
- resource_well.gui.impl.lobby.feature.progression_view.RewardModel - **DECLARES_METHOD** -> resource_well.gui.impl.lobby.feature.progression_view.RewardModel._initialize (Runtime class dictionary)
- resource_well.gui.impl.lobby.feature.progression_view.RewardModel - **DECLARES_METHOD** -> resource_well.gui.impl.lobby.feature.progression_view.RewardModel.setVehiclesLeftCount (Runtime class dictionary)
- resource_well.gui.impl.lobby.feature.progression_view.RewardModel - **DECLARES_METHOD** -> resource_well.gui.impl.lobby.feature.progression_view.RewardModel.setRewardId (Runtime class dictionary)
- resource_well.gui.impl.lobby.feature.progression_view.RewardModel - **DECLARES_METHOD** -> resource_well.gui.impl.lobby.feature.progression_view.RewardModel.setVehiclesLimit (Runtime class dictionary)
- resource_well.gui.impl.lobby.feature.progression_view.RewardModel - **DECLARES_METHOD** -> resource_well.gui.impl.lobby.feature.progression_view.RewardModel.setPersonalNumber (Runtime class dictionary)
- resource_well.gui.impl.lobby.feature.progression_view.RewardModel - **DECLARES_METHOD** -> resource_well.gui.impl.lobby.feature.progression_view.RewardModel.getPersonalNumber (Runtime class dictionary)
- resource_well.gui.impl.lobby.feature.progression_view.RewardModel - **DECLARES_PROPERTY** -> resource_well.gui.impl.lobby.feature.progression_view.RewardModel.vehicleInfo (Runtime property descriptor)
- resource_well.gui.impl.lobby.feature.progression_view.ProgressionState - **INHERITS** -> enum.Enum (Runtime class __bases__)
- resource_well.gui.impl.lobby.feature.progression_view.ProgressionState - **DECLARES_METHOD** -> resource_well.gui.impl.lobby.feature.progression_view.ProgressionState._member_type_ (Runtime class dictionary)
- resource_well.gui.impl.lobby.feature.progression_view.WindowFlags - **INHERITS** -> shared_utils.CONST_CONTAINER (Runtime class __bases__)
- resource_well.gui.impl.lobby.feature.progression_view - **IMPORTS** -> helpers.time_utils (Runtime module namespace reference)
- resource_well.gui.impl.lobby.feature.progression_view.WindowImpl - **INHERITS** -> frameworks.wulf.windows_system.window.Window (Runtime class __bases__)
- resource_well.gui.impl.lobby.feature.progression_view.WindowImpl - **DECLARES_METHOD** -> resource_well.gui.impl.lobby.feature.progression_view.WindowImpl._onClosed (Runtime class dictionary)
- resource_well.gui.impl.lobby.feature.progression_view.WindowImpl - **DECLARES_METHOD** -> resource_well.gui.impl.lobby.feature.progression_view.WindowImpl._onMinimize (Runtime class dictionary)
- resource_well.gui.impl.lobby.feature.progression_view.WindowImpl - **DECLARES_METHOD** -> resource_well.gui.impl.lobby.feature.progression_view.WindowImpl.center (Runtime class dictionary)
- resource_well.gui.impl.lobby.feature.progression_view.WindowImpl - **DECLARES_PROPERTY** -> resource_well.gui.impl.lobby.feature.progression_view.WindowImpl.area (Runtime property descriptor)
- resource_well.gui.impl.lobby.feature.progression_view.WindowImpl - **DECLARES_METHOD** -> resource_well.gui.impl.lobby.feature.progression_view.WindowImpl.move (Runtime class dictionary)
- resource_well.gui.impl.lobby.feature.progression_view.WindowImpl - **DECLARES_METHOD** -> resource_well.gui.impl.lobby.feature.progression_view.WindowImpl.cascade (Runtime class dictionary)
- resource_well.gui.impl.lobby.feature.progression_view.WindowImpl - **DECLARES_METHOD** -> resource_well.gui.impl.lobby.feature.progression_view.WindowImpl._onDecoratorReleased (Runtime class dictionary)
- resource_well.gui.impl.lobby.feature.progression_view.WindowImpl - **DECLARES_PROPERTY** -> resource_well.gui.impl.lobby.feature.progression_view.WindowImpl.windowModel (Runtime property descriptor)
- resource_well.gui.impl.lobby.feature.progression_view.WindowImpl - **DECLARES_METHOD** -> resource_well.gui.impl.lobby.feature.progression_view.WindowImpl._onDecoratorReady (Runtime class dictionary)
- resource_well.gui.impl.lobby.feature.progression_view.IResourceWellController - **INHERITS** -> skeletons.gui.game_control.IGameController (Runtime class __bases__)
- resource_well.gui.impl.lobby.feature.progression_view.IResourceWellController - **DECLARES_METHOD** -> resource_well.gui.impl.lobby.feature.progression_view.IResourceWellController.getRewardStyleID (Runtime class dictionary)
- resource_well.gui.impl.lobby.feature.progression_view.IResourceWellController - **DECLARES_METHOD** -> resource_well.gui.impl.lobby.feature.progression_view.IResourceWellController.isNotStarted (Runtime class dictionary)
- resource_well.gui.impl.lobby.feature.progression_view.IResourceWellController - **DECLARES_METHOD** -> resource_well.gui.impl.lobby.feature.progression_view.IResourceWellController.startNumberRequesters (Runtime class dictionary)
- resource_well.gui.impl.lobby.feature.progression_view.IResourceWellController - **DECLARES_METHOD** -> resource_well.gui.impl.lobby.feature.progression_view.IResourceWellController.getPurchaseMode (Runtime class dictionary)
- resource_well.gui.impl.lobby.feature.progression_view.IResourceWellController - **DECLARES_METHOD** -> resource_well.gui.impl.lobby.feature.progression_view.IResourceWellController.getRewardLeftCount (Runtime class dictionary)
- resource_well.gui.impl.lobby.feature.progression_view.IResourceWellController - **DECLARES_METHOD** -> resource_well.gui.impl.lobby.feature.progression_view.IResourceWellController.getRewardVehicle (Runtime class dictionary)
- resource_well.gui.impl.lobby.feature.progression_view.IResourceWellController - **DECLARES_METHOD** -> resource_well.gui.impl.lobby.feature.progression_view.IResourceWellController.getCurrentPoints (Runtime class dictionary)
- resource_well.gui.impl.lobby.feature.progression_view.IResourceWellController - **DECLARES_METHOD** -> resource_well.gui.impl.lobby.feature.progression_view.IResourceWellController.isEnabled (Runtime class dictionary)
- resource_well.gui.impl.lobby.feature.progression_view.IResourceWellController - **DECLARES_METHOD** -> resource_well.gui.impl.lobby.feature.progression_view.IResourceWellController.isStarted (Runtime class dictionary)
- resource_well.gui.impl.lobby.feature.progression_view.IResourceWellController - **DECLARES_METHOD** -> resource_well.gui.impl.lobby.feature.progression_view.IResourceWellController.getAvailableRewards (Runtime class dictionary)
- resource_well.gui.impl.lobby.feature.progression_view.IResourceWellController - **DECLARES_METHOD** -> resource_well.gui.impl.lobby.feature.progression_view.IResourceWellController.isRewardAvailable (Runtime class dictionary)
- resource_well.gui.impl.lobby.feature.progression_view.IResourceWellController - **DECLARES_PROPERTY** -> resource_well.gui.impl.lobby.feature.progression_view.IResourceWellController.config (Runtime property descriptor)
- resource_well.gui.impl.lobby.feature.progression_view.IResourceWellController - **DECLARES_METHOD** -> resource_well.gui.impl.lobby.feature.progression_view.IResourceWellController.stopNumberRequesters (Runtime class dictionary)
- resource_well.gui.impl.lobby.feature.progression_view.IResourceWellController - **DECLARES_METHOD** -> resource_well.gui.impl.lobby.feature.progression_view.IResourceWellController.isFinished (Runtime class dictionary)
- resource_well.gui.impl.lobby.feature.progression_view.IResourceWellController - **DECLARES_METHOD** -> resource_well.gui.impl.lobby.feature.progression_view.IResourceWellController.getRewardLimit (Runtime class dictionary)
- resource_well.gui.impl.lobby.feature.progression_view.IResourceWellController - **DECLARES_METHOD** -> resource_well.gui.impl.lobby.feature.progression_view.IResourceWellController.isParentRewardAvailable (Runtime class dictionary)
- resource_well.gui.impl.lobby.feature.progression_view.IResourceWellController - **DECLARES_METHOD** -> resource_well.gui.impl.lobby.feature.progression_view.IResourceWellController.isRewardsOver (Runtime class dictionary)
- resource_well.gui.impl.lobby.feature.progression_view.IResourceWellController - **DECLARES_METHOD** -> resource_well.gui.impl.lobby.feature.progression_view.IResourceWellController.isForbiddenAccount (Runtime class dictionary)
- resource_well.gui.impl.lobby.feature.progression_view.IResourceWellController - **DECLARES_METHOD** -> resource_well.gui.impl.lobby.feature.progression_view.IResourceWellController.getBalance (Runtime class dictionary)
- resource_well.gui.impl.lobby.feature.progression_view.IResourceWellController - **DECLARES_METHOD** -> resource_well.gui.impl.lobby.feature.progression_view.IResourceWellController.isRewardVehicle (Runtime class dictionary)
- resource_well.gui.impl.lobby.feature.progression_view.IResourceWellController - **DECLARES_METHOD** -> resource_well.gui.impl.lobby.feature.progression_view.IResourceWellController.isActive (Runtime class dictionary)
- resource_well.gui.impl.lobby.feature.progression_view.IResourceWellController - **DECLARES_METHOD** -> resource_well.gui.impl.lobby.feature.progression_view.IResourceWellController.getRewardSequence (Runtime class dictionary)
- resource_well.gui.impl.lobby.feature.progression_view.IResourceWellController - **DECLARES_METHOD** -> resource_well.gui.impl.lobby.feature.progression_view.IResourceWellController.getReceivedRewardIDs (Runtime class dictionary)
- resource_well.gui.impl.lobby.feature.progression_view.IResourceWellController - **DECLARES_METHOD** -> resource_well.gui.impl.lobby.feature.progression_view.IResourceWellController.getCurrentRewardID (Runtime class dictionary)
- resource_well.gui.impl.lobby.feature.progression_view.IResourceWellController - **DECLARES_METHOD** -> resource_well.gui.impl.lobby.feature.progression_view.IResourceWellController.isRewardReceived (Runtime class dictionary)
- resource_well.gui.impl.lobby.feature.progression_view.IResourceWellController - **DECLARES_METHOD** -> resource_well.gui.impl.lobby.feature.progression_view.IResourceWellController.isPaused (Runtime class dictionary)
- resource_well.gui.impl.lobby.feature.progression_view.IResourceWellController - **DECLARES_METHOD** -> resource_well.gui.impl.lobby.feature.progression_view.IResourceWellController.isRewardCountAvailable (Runtime class dictionary)
- resource_well.gui.impl.lobby.feature.progression_view.IResourceWellController - **DECLARES_METHOD** -> resource_well.gui.impl.lobby.feature.progression_view.IResourceWellController.isSeasonNumberDefault (Runtime class dictionary)
- resource_well.gui.impl.lobby.feature.progression_view - **EXPOSES_RUNTIME_INSTANCE** -> sound_gui_manager.CommonSoundSpaceSettings (Instance found in module global namespace)
- resource_well.gui.impl.lobby.feature.progression_view.VEHPREVIEW_CONSTANTS - **INHERITS** -> __builtin__.object (Runtime class __bases__)
- resource_well.gui.impl.lobby.feature.progression_view.RewardState - **INHERITS** -> enum.Enum (Runtime class __bases__)
- resource_well.gui.impl.lobby.feature.progression_view.RewardState - **DECLARES_METHOD** -> resource_well.gui.impl.lobby.feature.progression_view.RewardState._member_type_ (Runtime class dictionary)
- resource_well.gui.impl.lobby.feature.progression_view.ProgressionView - **INHERITS** -> gui.impl.pub.view_impl.ViewImpl (Runtime class __bases__)
- resource_well.gui.impl.lobby.feature.progression_view.ProgressionView - **DECLARES_METHOD** -> resource_well.gui.impl.lobby.feature.progression_view.ProgressionView._ProgressionView__getReminderTimeLeft (Runtime class dictionary)
- resource_well.gui.impl.lobby.feature.progression_view.ProgressionView - **DECLARES_METHOD** -> resource_well.gui.impl.lobby.feature.progression_view.ProgressionView._ProgressionView__fillEventInfo (Runtime class dictionary)
- resource_well.gui.impl.lobby.feature.progression_view.ProgressionView - **DECLARES_PROPERTY** -> resource_well.gui.impl.lobby.feature.progression_view.ProgressionView.viewModel (Runtime property descriptor)
- resource_well.gui.impl.lobby.feature.progression_view.ProgressionView - **DECLARES_METHOD** -> resource_well.gui.impl.lobby.feature.progression_view.ProgressionView._finalize (Runtime class dictionary)
- resource_well.gui.impl.lobby.feature.progression_view.ProgressionView - **DECLARES_METHOD** -> resource_well.gui.impl.lobby.feature.progression_view.ProgressionView._ProgressionView__fillRewards (Runtime class dictionary)
- resource_well.gui.impl.lobby.feature.progression_view.ProgressionView - **DECLARES_METHOD** -> resource_well.gui.impl.lobby.feature.progression_view.ProgressionView._ProgressionView__onResourcesReturn (Runtime class dictionary)
- resource_well.gui.impl.lobby.feature.progression_view.ProgressionView - **DECLARES_METHOD** -> resource_well.gui.impl.lobby.feature.progression_view.ProgressionView._ProgressionView__getRewardState (Runtime class dictionary)
- resource_well.gui.impl.lobby.feature.progression_view.ProgressionView - **DECLARES_METHOD** -> resource_well.gui.impl.lobby.feature.progression_view.ProgressionView._ProgressionView__onEventUpdated (Runtime class dictionary)
- resource_well.gui.impl.lobby.feature.progression_view.ProgressionView - **DECLARES_METHOD** -> resource_well.gui.impl.lobby.feature.progression_view.ProgressionView._ProgressionView__goBack (Runtime class dictionary)
- resource_well.gui.impl.lobby.feature.progression_view.ProgressionView - **DECLARES_METHOD** -> resource_well.gui.impl.lobby.feature.progression_view.ProgressionView._ProgressionView__showHangar (Runtime class dictionary)
- resource_well.gui.impl.lobby.feature.progression_view.ProgressionView - **DECLARES_METHOD** -> resource_well.gui.impl.lobby.feature.progression_view.ProgressionView._ProgressionView__getCurrentRewardID (Runtime class dictionary)
- resource_well.gui.impl.lobby.feature.progression_view.ProgressionView - **DECLARES_METHOD** -> resource_well.gui.impl.lobby.feature.progression_view.ProgressionView._ProgressionView__fillProgression (Runtime class dictionary)
- resource_well.gui.impl.lobby.feature.progression_view.ProgressionView - **DECLARES_METHOD** -> resource_well.gui.impl.lobby.feature.progression_view.ProgressionView._getEvents (Runtime class dictionary)
- resource_well.gui.impl.lobby.feature.progression_view.ProgressionView - **DECLARES_METHOD** -> resource_well.gui.impl.lobby.feature.progression_view.ProgressionView._ProgressionView__updateEventTime (Runtime class dictionary)
- resource_well.gui.impl.lobby.feature.progression_view.ProgressionView - **DECLARES_METHOD** -> resource_well.gui.impl.lobby.feature.progression_view.ProgressionView._ProgressionView__onSettingsChanged (Runtime class dictionary)
- resource_well.gui.impl.lobby.feature.progression_view.ProgressionView - **DECLARES_METHOD** -> resource_well.gui.impl.lobby.feature.progression_view.ProgressionView._ProgressionView__getProgressionState (Runtime class dictionary)
- resource_well.gui.impl.lobby.feature.progression_view.ProgressionView - **DECLARES_METHOD** -> resource_well.gui.impl.lobby.feature.progression_view.ProgressionView._ProgressionView__onNumberRequesterUpdated (Runtime class dictionary)
- resource_well.gui.impl.lobby.feature.progression_view.ProgressionView - **DECLARES_METHOD** -> resource_well.gui.impl.lobby.feature.progression_view.ProgressionView._onLoading (Runtime class dictionary)
- resource_well.gui.impl.lobby.feature.progression_view.ProgressionView - **DECLARES_METHOD** -> resource_well.gui.impl.lobby.feature.progression_view.ProgressionView._ProgressionView__fillSelectReward (Runtime class dictionary)
- resource_well.gui.impl.lobby.feature.progression_view.ProgressionView - **DECLARES_METHOD** -> resource_well.gui.impl.lobby.feature.progression_view.ProgressionView._ProgressionView__contributeResources (Runtime class dictionary)
- resource_well.gui.impl.lobby.feature.progression_view.ProgressionView - **DECLARES_METHOD** -> resource_well.gui.impl.lobby.feature.progression_view.ProgressionView.createToolTipContent (Runtime class dictionary)
- resource_well.gui.impl.lobby.feature.progression_view.ProgressionView - **DECLARES_METHOD** -> resource_well.gui.impl.lobby.feature.progression_view.ProgressionView._ProgressionView__getRewardModel (Runtime class dictionary)
- resource_well.gui.impl.lobby.feature.progression_view.ProgressionView - **DECLARES_METHOD** -> resource_well.gui.impl.lobby.feature.progression_view.ProgressionView._ProgressionView__updateModel (Runtime class dictionary)
- resource_well.gui.impl.lobby.feature.progression_view.ProgressionView - **DECLARES_METHOD** -> resource_well.gui.impl.lobby.feature.progression_view.ProgressionView._ProgressionView__selectReward (Runtime class dictionary)
- resource_well.gui.impl.lobby.feature.progression_view.ProgressionView - **DECLARES_METHOD** -> resource_well.gui.impl.lobby.feature.progression_view.ProgressionView._ProgressionView__showPreview (Runtime class dictionary)
- resource_well.gui.impl.lobby.feature.progression_view.ProgressionView - **DECLARES_METHOD** -> resource_well.gui.impl.lobby.feature.progression_view.ProgressionView._ProgressionView__extractResources (Runtime class dictionary)
- resource_well.gui.impl.lobby.feature.progression_view.ProgressionView - **DECLARES_METHOD** -> resource_well.gui.impl.lobby.feature.progression_view.ProgressionView._ProgressionView__previewCallback (Runtime class dictionary)
- resource_well.gui.impl.lobby.feature.progression_view.ResourceWellTakeBackProcessor - **INHERITS** -> gui.shared.gui_items.processors.Processor (Runtime class __bases__)
- resource_well.gui.impl.lobby.feature.progression_view.ResourceWellTakeBackProcessor - **DECLARES_METHOD** -> resource_well.gui.impl.lobby.feature.progression_view.ResourceWellTakeBackProcessor._successHandler (Runtime class dictionary)
- resource_well.gui.impl.lobby.feature.progression_view.ResourceWellTakeBackProcessor - **DECLARES_METHOD** -> resource_well.gui.impl.lobby.feature.progression_view.ResourceWellTakeBackProcessor._request (Runtime class dictionary)
- resource_well.gui.impl.lobby.feature.progression_view.ResourceWellTakeBackProcessor - **DECLARES_METHOD** -> resource_well.gui.impl.lobby.feature.progression_view.ResourceWellTakeBackProcessor._errorHandler (Runtime class dictionary)
- resource_well.gui.impl.lobby.feature.progression_view.ProgressTooltip - **INHERITS** -> gui.impl.pub.view_impl.ViewImpl (Runtime class __bases__)
- resource_well.gui.impl.lobby.feature.progression_view.ProgressTooltip - **DECLARES_METHOD** -> resource_well.gui.impl.lobby.feature.progression_view.ProgressTooltip._onLoading (Runtime class dictionary)
- resource_well.gui.impl.lobby.feature.progression_view.ProgressTooltip - **DECLARES_PROPERTY** -> resource_well.gui.impl.lobby.feature.progression_view.ProgressTooltip.viewModel (Runtime property descriptor)
- resource_well.gui.impl.lobby.feature.progression_view - **IMPORTS** -> helpers.dependency (Runtime module namespace reference)
- resource_well.gui.impl.lobby.feature.progression_view - **IMPORTS** -> typing (Runtime module namespace reference)
- resource_well.gui.impl.lobby.feature.progression_view.ViewSettings - **INHERITS** -> py2to3.patched_typing.Generic (Runtime class __bases__)
- resource_well.gui.impl.lobby.feature.progression_view.ViewSettings - **DECLARES_PROPERTY** -> resource_well.gui.impl.lobby.feature.progression_view.ViewSettings.sharedLayoutID (Runtime property descriptor)
- resource_well.gui.impl.lobby.feature.progression_view.ViewSettings - **DECLARES_PROPERTY** -> resource_well.gui.impl.lobby.feature.progression_view.ViewSettings.layoutID (Runtime property descriptor)
- resource_well.gui.impl.lobby.feature.progression_view.ViewSettings - **DECLARES_METHOD** -> resource_well.gui.impl.lobby.feature.progression_view.ViewSettings.clear (Runtime class dictionary)
- resource_well.gui.impl.lobby.feature.progression_view.ViewSettings - **DECLARES_PROPERTY** -> resource_well.gui.impl.lobby.feature.progression_view.ViewSettings.flags (Runtime property descriptor)
- resource_well.gui.impl.lobby.feature.progression_view.ViewSettings - **DECLARES_PROPERTY** -> resource_well.gui.impl.lobby.feature.progression_view.ViewSettings.proxy (Runtime property descriptor)
- resource_well.gui.impl.lobby.feature.progression_view.ViewSettings - **DECLARES_PROPERTY** -> resource_well.gui.impl.lobby.feature.progression_view.ViewSettings.model (Runtime property descriptor)
- resource_well.gui.impl.lobby.feature.progression_view.ViewImpl - **INHERITS** -> frameworks.wulf.view.view.View (Runtime class __bases__)
- resource_well.gui.impl.lobby.feature.progression_view.ViewImpl - **INHERITS** -> helpers.events_handler.EventsHandler (Runtime class __bases__)
- resource_well.gui.impl.lobby.feature.progression_view.ViewImpl - **INHERITS** -> py2to3.patched_typing.Generic (Runtime class __bases__)
- resource_well.gui.impl.lobby.feature.progression_view.ViewImpl - **DECLARES_METHOD** -> resource_well.gui.impl.lobby.feature.progression_view.ViewImpl._finalize (Runtime class dictionary)
- resource_well.gui.impl.lobby.feature.progression_view.ViewImpl - **DECLARES_METHOD** -> resource_well.gui.impl.lobby.feature.progression_view.ViewImpl._ViewImpl__createAdvancedTooltipContentWindow (Runtime class dictionary)
- resource_well.gui.impl.lobby.feature.progression_view.ViewImpl - **DECLARES_METHOD** -> resource_well.gui.impl.lobby.feature.progression_view.ViewImpl.prepareBackportPopOverArgs (Runtime class dictionary)
- resource_well.gui.impl.lobby.feature.progression_view.ViewImpl - **DECLARES_METHOD** -> resource_well.gui.impl.lobby.feature.progression_view.ViewImpl.createPopOver (Runtime class dictionary)
- resource_well.gui.impl.lobby.feature.progression_view.ViewImpl - **DECLARES_METHOD** -> resource_well.gui.impl.lobby.feature.progression_view.ViewImpl._ViewImpl__createSpecialTooltipContentWindow (Runtime class dictionary)
- resource_well.gui.impl.lobby.feature.progression_view.ViewImpl - **DECLARES_METHOD** -> resource_well.gui.impl.lobby.feature.progression_view.ViewImpl.createContextMenu (Runtime class dictionary)
- resource_well.gui.impl.lobby.feature.progression_view.ViewImpl - **DECLARES_METHOD** -> resource_well.gui.impl.lobby.feature.progression_view.ViewImpl.createPopOverContent (Runtime class dictionary)
- resource_well.gui.impl.lobby.feature.progression_view.ViewImpl - **DECLARES_METHOD** -> resource_well.gui.impl.lobby.feature.progression_view.ViewImpl.prepareBackportTooltipArgs (Runtime class dictionary)
- resource_well.gui.impl.lobby.feature.progression_view.ViewImpl - **DECLARES_METHOD** -> resource_well.gui.impl.lobby.feature.progression_view.ViewImpl._onLoading (Runtime class dictionary)
- resource_well.gui.impl.lobby.feature.progression_view.ViewImpl - **DECLARES_METHOD** -> resource_well.gui.impl.lobby.feature.progression_view.ViewImpl.createContextMenuContent (Runtime class dictionary)
- resource_well.gui.impl.lobby.feature.progression_view.ViewImpl - **DECLARES_METHOD** -> resource_well.gui.impl.lobby.feature.progression_view.ViewImpl.createToolTip (Runtime class dictionary)
- resource_well.gui.impl.lobby.feature.progression_view.ViewImpl - **DECLARES_METHOD** -> resource_well.gui.impl.lobby.feature.progression_view.ViewImpl._getPopOverLayer (Runtime class dictionary)
- resource_well.gui.impl.lobby.feature.progression_view.ViewImpl - **DECLARES_METHOD** -> resource_well.gui.impl.lobby.feature.progression_view.ViewImpl.createToolTipContent (Runtime class dictionary)
- resource_well.gui.impl.lobby.feature.progression_view.ViewImpl - **DECLARES_METHOD** -> resource_well.gui.impl.lobby.feature.progression_view.ViewImpl._ViewImpl__createBackportPopOverContent (Runtime class dictionary)
- resource_well.gui.impl.lobby.feature.progression_view.ProgressionViewModel - **INHERITS** -> frameworks.wulf.view.view_model.ViewModel (Runtime class __bases__)
- resource_well.gui.impl.lobby.feature.progression_view.ProgressionViewModel - **DECLARES_METHOD** -> resource_well.gui.impl.lobby.feature.progression_view.ProgressionViewModel.getEventMode (Runtime class dictionary)
- resource_well.gui.impl.lobby.feature.progression_view.ProgressionViewModel - **DECLARES_METHOD** -> resource_well.gui.impl.lobby.feature.progression_view.ProgressionViewModel.setProgression (Runtime class dictionary)
- resource_well.gui.impl.lobby.feature.progression_view.ProgressionViewModel - **DECLARES_METHOD** -> resource_well.gui.impl.lobby.feature.progression_view.ProgressionViewModel.getEndDate (Runtime class dictionary)
- resource_well.gui.impl.lobby.feature.progression_view.ProgressionViewModel - **DECLARES_METHOD** -> resource_well.gui.impl.lobby.feature.progression_view.ProgressionViewModel.setProgressionState (Runtime class dictionary)
- resource_well.gui.impl.lobby.feature.progression_view.ProgressionViewModel - **DECLARES_METHOD** -> resource_well.gui.impl.lobby.feature.progression_view.ProgressionViewModel.getIsEventEndingSoon (Runtime class dictionary)
- resource_well.gui.impl.lobby.feature.progression_view.ProgressionViewModel - **DECLARES_METHOD** -> resource_well.gui.impl.lobby.feature.progression_view.ProgressionViewModel.getCurrentRewardId (Runtime class dictionary)
- resource_well.gui.impl.lobby.feature.progression_view.ProgressionViewModel - **DECLARES_METHOD** -> resource_well.gui.impl.lobby.feature.progression_view.ProgressionViewModel.setCurrentRewardId (Runtime class dictionary)
- resource_well.gui.impl.lobby.feature.progression_view.ProgressionViewModel - **DECLARES_METHOD** -> resource_well.gui.impl.lobby.feature.progression_view.ProgressionViewModel.setEventMode (Runtime class dictionary)
- resource_well.gui.impl.lobby.feature.progression_view.ProgressionViewModel - **DECLARES_METHOD** -> resource_well.gui.impl.lobby.feature.progression_view.ProgressionViewModel.getRewards (Runtime class dictionary)
- resource_well.gui.impl.lobby.feature.progression_view.ProgressionViewModel - **DECLARES_METHOD** -> resource_well.gui.impl.lobby.feature.progression_view.ProgressionViewModel.getTimeLeft (Runtime class dictionary)
- resource_well.gui.impl.lobby.feature.progression_view.ProgressionViewModel - **DECLARES_METHOD** -> resource_well.gui.impl.lobby.feature.progression_view.ProgressionViewModel.setIsEventEndingSoon (Runtime class dictionary)
- resource_well.gui.impl.lobby.feature.progression_view.ProgressionViewModel - **DECLARES_METHOD** -> resource_well.gui.impl.lobby.feature.progression_view.ProgressionViewModel.setTimeLeft (Runtime class dictionary)
- resource_well.gui.impl.lobby.feature.progression_view.ProgressionViewModel - **DECLARES_METHOD** -> resource_well.gui.impl.lobby.feature.progression_view.ProgressionViewModel.getProgressionState (Runtime class dictionary)
- resource_well.gui.impl.lobby.feature.progression_view.ProgressionViewModel - **DECLARES_METHOD** -> resource_well.gui.impl.lobby.feature.progression_view.ProgressionViewModel.setEndDate (Runtime class dictionary)
- resource_well.gui.impl.lobby.feature.progression_view.ProgressionViewModel - **DECLARES_METHOD** -> resource_well.gui.impl.lobby.feature.progression_view.ProgressionViewModel._initialize (Runtime class dictionary)
- resource_well.gui.impl.lobby.feature.progression_view.ProgressionViewModel - **DECLARES_METHOD** -> resource_well.gui.impl.lobby.feature.progression_view.ProgressionViewModel.setRewards (Runtime class dictionary)
- resource_well.gui.impl.lobby.feature.progression_view.ProgressionViewModel - **DECLARES_METHOD** -> resource_well.gui.impl.lobby.feature.progression_view.ProgressionViewModel.setShowBlur (Runtime class dictionary)
- resource_well.gui.impl.lobby.feature.progression_view.ProgressionViewModel - **DECLARES_METHOD** -> resource_well.gui.impl.lobby.feature.progression_view.ProgressionViewModel.getShowBlur (Runtime class dictionary)
- resource_well.gui.impl.lobby.feature.progression_view.ProgressionViewModel - **DECLARES_METHOD** -> resource_well.gui.impl.lobby.feature.progression_view.ProgressionViewModel.getProgression (Runtime class dictionary)
- resource_well.gui.impl.lobby.feature.progression_view.ProgressionViewModel - **DECLARES_METHOD** -> resource_well.gui.impl.lobby.feature.progression_view.ProgressionViewModel.getRewardsType (Runtime class dictionary)