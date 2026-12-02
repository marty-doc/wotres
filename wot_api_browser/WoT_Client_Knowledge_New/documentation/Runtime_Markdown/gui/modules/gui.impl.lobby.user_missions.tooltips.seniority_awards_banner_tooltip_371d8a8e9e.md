# gui.impl.lobby.user_missions.tooltips.seniority_awards_banner_tooltip

- **Source:** REPL
- **Source Status:** CONFIRMED
- **Topic:** User Interface
- **Identifier:** REPL://module/gui.impl.lobby.user_missions.tooltips.seniority_awards_banner_tooltip
- **Objects:** 73
- **Updated:** 2026-12-02 11:13:59

## Objects

### gui.impl.lobby.user_missions.tooltips.seniority_awards_banner_tooltip

- Type: module
- Evidence Levels: CONFIRMED

**Representation:**

scripts/client/gui/impl/lobby/user_missions/tooltips/seniority_awards_banner_tooltip.pyc

**Attributes and Metadata (JSON):**

{
  "attribute_count": 15, 
  "attribute_names": [
    "ISeniorityAwardsController", 
    "R", 
    "SeniorityAwardsBannerTooltip", 
    "UmgBannerTooltipModel", 
    "ViewFlags", 
    "ViewImpl", 
    "ViewSettings", 
    "absolute_import", 
    "dependency"
  ]
}

**Additional Topics:** Equipment and Consumables, Missions and Objectives

### gui.impl.lobby.user_missions.tooltips.seniority_awards_banner_tooltip.ISeniorityAwardsController

- Type: class
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "attribute_count": 42, 
  "attribute_names": [
    "claimReward", 
    "claimVehicleRewardTokenPattern", 
    "completedSeniorityAwardsQuests", 
    "config", 
    "getAvailableVehicleSelectionRewards", 
    "getCategoryForQuests", 
    "getSACoin", 
    "getSeniorityLevel", 
    "getTestGroupForQuests", 
    "getVehicleSelectionQuestReward", 
    "getVehicleSelectionRewards", 
    "getVehiclesForSelectionCount", 
    "isAvailable", 
    "isEligibleToReward", 
    "isEntryPointActive", 
    "isEntryPointEnabled", 
    "isNeedToShowNotificationBullet", 
    "isNeedToShowRewardNotification", 
    "isNotificationBlocked", 
    "isNotificationClockOn", 
    "isRewardReceived", 
    "isVehicleSelectionAvailable", 
    "isVehicleSelectionQuestCompleted", 
    "markRewardReceived", 
    "maxCategory", 
    "onBalanceUpdated", 
    "onEntryPointUpdated", 
    "onQuestsReceived", 
    "onUpdated", 
    "onVehicleSelectionChanged", 
    "pendingReminderTimestamp", 
    "rewardCategory", 
    "showRewardHangarNotification", 
    "testGroup", 
    "timeLeft", 
    "vehicleSelectionQuestPattern", 
    "vehicleSelectionQuestPrefix", 
    "vehicleSelectionToken", 
    "yearTier", 
    "yearsInGame"
  ], 
  "bases": [
    "skeletons.gui.game_control.IGameController"
  ]
}

**Additional Topics:** Entities and Components, Equipment and Consumables, Missions and Objectives

### gui.impl.lobby.user_missions.tooltips.seniority_awards_banner_tooltip.ISeniorityAwardsController.claimReward

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.user_missions.tooltips.seniority_awards_banner_tooltip.ISeniorityAwardsController"
}

**Additional Topics:** Entities and Components, Equipment and Consumables, Missions and Objectives, Progression and Economy

### gui.impl.lobby.user_missions.tooltips.seniority_awards_banner_tooltip.ISeniorityAwardsController.claimVehicleRewardTokenPattern

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.impl.lobby.user_missions.tooltips.seniority_awards_banner_tooltip.ISeniorityAwardsController"
}

**Additional Topics:** Entities and Components, Equipment and Consumables, Missions and Objectives, Progression and Economy

### gui.impl.lobby.user_missions.tooltips.seniority_awards_banner_tooltip.ISeniorityAwardsController.completedSeniorityAwardsQuests

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.impl.lobby.user_missions.tooltips.seniority_awards_banner_tooltip.ISeniorityAwardsController"
}

**Additional Topics:** Missions and Objectives, Entities and Components, Equipment and Consumables

### gui.impl.lobby.user_missions.tooltips.seniority_awards_banner_tooltip.ISeniorityAwardsController.config

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.impl.lobby.user_missions.tooltips.seniority_awards_banner_tooltip.ISeniorityAwardsController"
}

**Additional Topics:** Entities and Components, Equipment and Consumables, Missions and Objectives, Resources and Configuration

### gui.impl.lobby.user_missions.tooltips.seniority_awards_banner_tooltip.ISeniorityAwardsController.getAvailableVehicleSelectionRewards

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.user_missions.tooltips.seniority_awards_banner_tooltip.ISeniorityAwardsController"
}

**Additional Topics:** Entities and Components, Equipment and Consumables, Missions and Objectives, Progression and Economy

### gui.impl.lobby.user_missions.tooltips.seniority_awards_banner_tooltip.ISeniorityAwardsController.getCategoryForQuests

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, completedQuests)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.user_missions.tooltips.seniority_awards_banner_tooltip.ISeniorityAwardsController"
}

**Additional Topics:** Missions and Objectives, Entities and Components, Equipment and Consumables

### gui.impl.lobby.user_missions.tooltips.seniority_awards_banner_tooltip.ISeniorityAwardsController.getSACoin

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.user_missions.tooltips.seniority_awards_banner_tooltip.ISeniorityAwardsController"
}

**Additional Topics:** Entities and Components, Equipment and Consumables, Missions and Objectives

### gui.impl.lobby.user_missions.tooltips.seniority_awards_banner_tooltip.ISeniorityAwardsController.getSeniorityLevel

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (completedQuests, regexp)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.user_missions.tooltips.seniority_awards_banner_tooltip.ISeniorityAwardsController"
}

**Additional Topics:** Entities and Components, Equipment and Consumables, Missions and Objectives

### gui.impl.lobby.user_missions.tooltips.seniority_awards_banner_tooltip.ISeniorityAwardsController.getTestGroupForQuests

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, completedQuests)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.user_missions.tooltips.seniority_awards_banner_tooltip.ISeniorityAwardsController"
}

**Additional Topics:** Missions and Objectives, Entities and Components, Equipment and Consumables

### gui.impl.lobby.user_missions.tooltips.seniority_awards_banner_tooltip.ISeniorityAwardsController.getVehicleSelectionQuestReward

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, vehicleRewardId)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.user_missions.tooltips.seniority_awards_banner_tooltip.ISeniorityAwardsController"
}

**Additional Topics:** Missions and Objectives, Entities and Components, Equipment and Consumables, Progression and Economy

### gui.impl.lobby.user_missions.tooltips.seniority_awards_banner_tooltip.ISeniorityAwardsController.getVehicleSelectionRewards

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.user_missions.tooltips.seniority_awards_banner_tooltip.ISeniorityAwardsController"
}

**Additional Topics:** Entities and Components, Equipment and Consumables, Missions and Objectives, Progression and Economy

### gui.impl.lobby.user_missions.tooltips.seniority_awards_banner_tooltip.ISeniorityAwardsController.getVehiclesForSelectionCount

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.impl.lobby.user_missions.tooltips.seniority_awards_banner_tooltip.ISeniorityAwardsController"
}

**Additional Topics:** Entities and Components, Equipment and Consumables, Missions and Objectives, Vehicles

### gui.impl.lobby.user_missions.tooltips.seniority_awards_banner_tooltip.ISeniorityAwardsController.isAvailable

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.impl.lobby.user_missions.tooltips.seniority_awards_banner_tooltip.ISeniorityAwardsController"
}

**Additional Topics:** Entities and Components, Equipment and Consumables, Missions and Objectives

### gui.impl.lobby.user_missions.tooltips.seniority_awards_banner_tooltip.ISeniorityAwardsController.isEligibleToReward

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.impl.lobby.user_missions.tooltips.seniority_awards_banner_tooltip.ISeniorityAwardsController"
}

**Additional Topics:** Entities and Components, Equipment and Consumables, Missions and Objectives, Progression and Economy

### gui.impl.lobby.user_missions.tooltips.seniority_awards_banner_tooltip.ISeniorityAwardsController.isEntryPointActive

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.impl.lobby.user_missions.tooltips.seniority_awards_banner_tooltip.ISeniorityAwardsController"
}

**Additional Topics:** Entities and Components, Equipment and Consumables, Missions and Objectives

### gui.impl.lobby.user_missions.tooltips.seniority_awards_banner_tooltip.ISeniorityAwardsController.isEntryPointEnabled

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.impl.lobby.user_missions.tooltips.seniority_awards_banner_tooltip.ISeniorityAwardsController"
}

**Additional Topics:** Entities and Components, Equipment and Consumables, Missions and Objectives

### gui.impl.lobby.user_missions.tooltips.seniority_awards_banner_tooltip.ISeniorityAwardsController.isNeedToShowNotificationBullet

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.impl.lobby.user_missions.tooltips.seniority_awards_banner_tooltip.ISeniorityAwardsController"
}

**Additional Topics:** Entities and Components, Equipment and Consumables, Missions and Objectives, Social Features and Communication

### gui.impl.lobby.user_missions.tooltips.seniority_awards_banner_tooltip.ISeniorityAwardsController.isNeedToShowRewardNotification

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.impl.lobby.user_missions.tooltips.seniority_awards_banner_tooltip.ISeniorityAwardsController"
}

**Additional Topics:** Entities and Components, Equipment and Consumables, Missions and Objectives, Progression and Economy

### gui.impl.lobby.user_missions.tooltips.seniority_awards_banner_tooltip.ISeniorityAwardsController.isNotificationBlocked

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.impl.lobby.user_missions.tooltips.seniority_awards_banner_tooltip.ISeniorityAwardsController"
}

**Additional Topics:** Entities and Components, Equipment and Consumables, Missions and Objectives, Social Features and Communication

### gui.impl.lobby.user_missions.tooltips.seniority_awards_banner_tooltip.ISeniorityAwardsController.isNotificationClockOn

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.impl.lobby.user_missions.tooltips.seniority_awards_banner_tooltip.ISeniorityAwardsController"
}

**Additional Topics:** Entities and Components, Equipment and Consumables, Missions and Objectives, Social Features and Communication

### gui.impl.lobby.user_missions.tooltips.seniority_awards_banner_tooltip.ISeniorityAwardsController.isRewardReceived

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.impl.lobby.user_missions.tooltips.seniority_awards_banner_tooltip.ISeniorityAwardsController"
}

**Additional Topics:** Entities and Components, Equipment and Consumables, Missions and Objectives, Progression and Economy

### gui.impl.lobby.user_missions.tooltips.seniority_awards_banner_tooltip.ISeniorityAwardsController.isVehicleSelectionAvailable

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.impl.lobby.user_missions.tooltips.seniority_awards_banner_tooltip.ISeniorityAwardsController"
}

**Additional Topics:** Entities and Components, Equipment and Consumables, Missions and Objectives, Vehicles

### gui.impl.lobby.user_missions.tooltips.seniority_awards_banner_tooltip.ISeniorityAwardsController.isVehicleSelectionQuestCompleted

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, vehicleRewardId)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.user_missions.tooltips.seniority_awards_banner_tooltip.ISeniorityAwardsController"
}

**Additional Topics:** Missions and Objectives, Entities and Components, Equipment and Consumables, Vehicles

### gui.impl.lobby.user_missions.tooltips.seniority_awards_banner_tooltip.ISeniorityAwardsController.markRewardReceived

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.user_missions.tooltips.seniority_awards_banner_tooltip.ISeniorityAwardsController"
}

**Additional Topics:** Entities and Components, Equipment and Consumables, Missions and Objectives, Progression and Economy

### gui.impl.lobby.user_missions.tooltips.seniority_awards_banner_tooltip.ISeniorityAwardsController.maxCategory

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.impl.lobby.user_missions.tooltips.seniority_awards_banner_tooltip.ISeniorityAwardsController"
}

**Additional Topics:** Entities and Components, Equipment and Consumables, Missions and Objectives

### gui.impl.lobby.user_missions.tooltips.seniority_awards_banner_tooltip.ISeniorityAwardsController.pendingReminderTimestamp

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.impl.lobby.user_missions.tooltips.seniority_awards_banner_tooltip.ISeniorityAwardsController"
}

**Additional Topics:** Entities and Components, Equipment and Consumables, Missions and Objectives

### gui.impl.lobby.user_missions.tooltips.seniority_awards_banner_tooltip.ISeniorityAwardsController.rewardCategory

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.impl.lobby.user_missions.tooltips.seniority_awards_banner_tooltip.ISeniorityAwardsController"
}

**Additional Topics:** Entities and Components, Equipment and Consumables, Missions and Objectives, Progression and Economy

### gui.impl.lobby.user_missions.tooltips.seniority_awards_banner_tooltip.ISeniorityAwardsController.showRewardHangarNotification

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.impl.lobby.user_missions.tooltips.seniority_awards_banner_tooltip.ISeniorityAwardsController"
}

**Additional Topics:** Entities and Components, Equipment and Consumables, Hangar and Garage, Missions and Objectives

### gui.impl.lobby.user_missions.tooltips.seniority_awards_banner_tooltip.ISeniorityAwardsController.testGroup

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.impl.lobby.user_missions.tooltips.seniority_awards_banner_tooltip.ISeniorityAwardsController"
}

**Additional Topics:** Entities and Components, Equipment and Consumables, Missions and Objectives

### gui.impl.lobby.user_missions.tooltips.seniority_awards_banner_tooltip.ISeniorityAwardsController.timeLeft

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.impl.lobby.user_missions.tooltips.seniority_awards_banner_tooltip.ISeniorityAwardsController"
}

**Additional Topics:** Entities and Components, Equipment and Consumables, Missions and Objectives

### gui.impl.lobby.user_missions.tooltips.seniority_awards_banner_tooltip.ISeniorityAwardsController.vehicleSelectionQuestPattern

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.impl.lobby.user_missions.tooltips.seniority_awards_banner_tooltip.ISeniorityAwardsController"
}

**Additional Topics:** Missions and Objectives, Entities and Components, Equipment and Consumables, Vehicles

### gui.impl.lobby.user_missions.tooltips.seniority_awards_banner_tooltip.ISeniorityAwardsController.vehicleSelectionQuestPrefix

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.impl.lobby.user_missions.tooltips.seniority_awards_banner_tooltip.ISeniorityAwardsController"
}

**Additional Topics:** Missions and Objectives, Entities and Components, Equipment and Consumables, Vehicles

### gui.impl.lobby.user_missions.tooltips.seniority_awards_banner_tooltip.ISeniorityAwardsController.vehicleSelectionToken

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.impl.lobby.user_missions.tooltips.seniority_awards_banner_tooltip.ISeniorityAwardsController"
}

**Additional Topics:** Entities and Components, Equipment and Consumables, Missions and Objectives, Vehicles

### gui.impl.lobby.user_missions.tooltips.seniority_awards_banner_tooltip.ISeniorityAwardsController.yearTier

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.impl.lobby.user_missions.tooltips.seniority_awards_banner_tooltip.ISeniorityAwardsController"
}

**Additional Topics:** Entities and Components, Equipment and Consumables, Missions and Objectives

### gui.impl.lobby.user_missions.tooltips.seniority_awards_banner_tooltip.ISeniorityAwardsController.yearsInGame

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.impl.lobby.user_missions.tooltips.seniority_awards_banner_tooltip.ISeniorityAwardsController"
}

**Additional Topics:** Entities and Components, Equipment and Consumables, Missions and Objectives

### gui.impl.lobby.user_missions.tooltips.seniority_awards_banner_tooltip.R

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

### gui.impl.lobby.user_missions.tooltips.seniority_awards_banner_tooltip.SeniorityAwardsBannerTooltip

- Type: class
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "attribute_count": 16, 
  "attribute_names": [
    "_SeniorityAwardsBannerTooltip__seniorityCtrl", 
    "_abc_cache", 
    "_abc_negative_cache", 
    "_abc_negative_cache_version", 
    "_abc_registry", 
    "_getEvents", 
    "_getModel", 
    "_getView", 
    "_onLoading", 
    "_update", 
    "viewModel"
  ], 
  "bases": [
    "gui.impl.pub.view_impl.ViewImpl"
  ]
}

**Additional Topics:** Equipment and Consumables, Missions and Objectives

### gui.impl.lobby.user_missions.tooltips.seniority_awards_banner_tooltip.SeniorityAwardsBannerTooltip._getEvents

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.user_missions.tooltips.seniority_awards_banner_tooltip.SeniorityAwardsBannerTooltip"
}

**Additional Topics:** Equipment and Consumables, Events and Handlers, Missions and Objectives

### gui.impl.lobby.user_missions.tooltips.seniority_awards_banner_tooltip.SeniorityAwardsBannerTooltip._getModel

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.user_missions.tooltips.seniority_awards_banner_tooltip.SeniorityAwardsBannerTooltip"
}

**Additional Topics:** Battle Modes and Scenarios, Equipment and Consumables, Missions and Objectives

### gui.impl.lobby.user_missions.tooltips.seniority_awards_banner_tooltip.SeniorityAwardsBannerTooltip._getView

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.user_missions.tooltips.seniority_awards_banner_tooltip.SeniorityAwardsBannerTooltip"
}

**Additional Topics:** Equipment and Consumables, Missions and Objectives

### gui.impl.lobby.user_missions.tooltips.seniority_awards_banner_tooltip.SeniorityAwardsBannerTooltip._onLoading

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, *args, **kwargs)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.user_missions.tooltips.seniority_awards_banner_tooltip.SeniorityAwardsBannerTooltip"
}

**Additional Topics:** Equipment and Consumables, Missions and Objectives

### gui.impl.lobby.user_missions.tooltips.seniority_awards_banner_tooltip.SeniorityAwardsBannerTooltip._update

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, *_)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.user_missions.tooltips.seniority_awards_banner_tooltip.SeniorityAwardsBannerTooltip"
}

**Additional Topics:** Equipment and Consumables, Missions and Objectives

### gui.impl.lobby.user_missions.tooltips.seniority_awards_banner_tooltip.SeniorityAwardsBannerTooltip.viewModel

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.impl.lobby.user_missions.tooltips.seniority_awards_banner_tooltip.SeniorityAwardsBannerTooltip"
}

**Additional Topics:** Battle Modes and Scenarios, Equipment and Consumables, Missions and Objectives

### gui.impl.lobby.user_missions.tooltips.seniority_awards_banner_tooltip.UmgBannerTooltipModel

- Type: class
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "attribute_count": 7, 
  "attribute_names": [
    "_initialize", 
    "getIsActive", 
    "setIsActive"
  ], 
  "bases": [
    "frameworks.wulf.view.view_model.ViewModel"
  ]
}

**Additional Topics:** Battle Modes and Scenarios, Equipment and Consumables, Missions and Objectives

### gui.impl.lobby.user_missions.tooltips.seniority_awards_banner_tooltip.UmgBannerTooltipModel._initialize

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.user_missions.tooltips.seniority_awards_banner_tooltip.UmgBannerTooltipModel"
}

**Additional Topics:** Battle Modes and Scenarios, Equipment and Consumables, Missions and Objectives

### gui.impl.lobby.user_missions.tooltips.seniority_awards_banner_tooltip.UmgBannerTooltipModel.getIsActive

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.user_missions.tooltips.seniority_awards_banner_tooltip.UmgBannerTooltipModel"
}

**Additional Topics:** Battle Modes and Scenarios, Equipment and Consumables, Missions and Objectives

### gui.impl.lobby.user_missions.tooltips.seniority_awards_banner_tooltip.UmgBannerTooltipModel.setIsActive

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, value)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.user_missions.tooltips.seniority_awards_banner_tooltip.UmgBannerTooltipModel"
}

**Additional Topics:** Battle Modes and Scenarios, Equipment and Consumables, Missions and Objectives

### gui.impl.lobby.user_missions.tooltips.seniority_awards_banner_tooltip.ViewFlags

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

**Additional Topics:** Equipment and Consumables, Missions and Objectives

### gui.impl.lobby.user_missions.tooltips.seniority_awards_banner_tooltip.ViewFlags.getViewType

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (cls, flags)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.user_missions.tooltips.seniority_awards_banner_tooltip.ViewFlags"
}

**Additional Topics:** Equipment and Consumables, Missions and Objectives

### gui.impl.lobby.user_missions.tooltips.seniority_awards_banner_tooltip.ViewImpl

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

**Additional Topics:** Equipment and Consumables, Missions and Objectives

### gui.impl.lobby.user_missions.tooltips.seniority_awards_banner_tooltip.ViewImpl._ViewImpl__createAdvancedTooltipContentWindow

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, event, parentWindow)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.user_missions.tooltips.seniority_awards_banner_tooltip.ViewImpl"
}

### gui.impl.lobby.user_missions.tooltips.seniority_awards_banner_tooltip.ViewImpl._ViewImpl__createBackportPopOverContent

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, event)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.user_missions.tooltips.seniority_awards_banner_tooltip.ViewImpl"
}

**Additional Topics:** Equipment and Consumables, Missions and Objectives

### gui.impl.lobby.user_missions.tooltips.seniority_awards_banner_tooltip.ViewImpl._ViewImpl__createSpecialTooltipContentWindow

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, event, parentWindow)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.user_missions.tooltips.seniority_awards_banner_tooltip.ViewImpl"
}

### gui.impl.lobby.user_missions.tooltips.seniority_awards_banner_tooltip.ViewImpl._finalize

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.user_missions.tooltips.seniority_awards_banner_tooltip.ViewImpl"
}

**Additional Topics:** Equipment and Consumables, Missions and Objectives

### gui.impl.lobby.user_missions.tooltips.seniority_awards_banner_tooltip.ViewImpl._getPopOverLayer

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.user_missions.tooltips.seniority_awards_banner_tooltip.ViewImpl"
}

**Additional Topics:** Equipment and Consumables, Missions and Objectives

### gui.impl.lobby.user_missions.tooltips.seniority_awards_banner_tooltip.ViewImpl._onLoading

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, *args, **kwargs)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.user_missions.tooltips.seniority_awards_banner_tooltip.ViewImpl"
}

**Additional Topics:** Equipment and Consumables, Missions and Objectives

### gui.impl.lobby.user_missions.tooltips.seniority_awards_banner_tooltip.ViewImpl.createContextMenu

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, event)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.user_missions.tooltips.seniority_awards_banner_tooltip.ViewImpl"
}

**Additional Topics:** Equipment and Consumables, Localization and Text, Missions and Objectives

### gui.impl.lobby.user_missions.tooltips.seniority_awards_banner_tooltip.ViewImpl.createContextMenuContent

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, event)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.user_missions.tooltips.seniority_awards_banner_tooltip.ViewImpl"
}

**Additional Topics:** Equipment and Consumables, Localization and Text, Missions and Objectives

### gui.impl.lobby.user_missions.tooltips.seniority_awards_banner_tooltip.ViewImpl.createPopOver

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, event)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.user_missions.tooltips.seniority_awards_banner_tooltip.ViewImpl"
}

**Additional Topics:** Equipment and Consumables, Missions and Objectives

### gui.impl.lobby.user_missions.tooltips.seniority_awards_banner_tooltip.ViewImpl.createPopOverContent

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, event)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.user_missions.tooltips.seniority_awards_banner_tooltip.ViewImpl"
}

**Additional Topics:** Equipment and Consumables, Missions and Objectives

### gui.impl.lobby.user_missions.tooltips.seniority_awards_banner_tooltip.ViewImpl.createToolTip

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, event)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.user_missions.tooltips.seniority_awards_banner_tooltip.ViewImpl"
}

**Additional Topics:** Equipment and Consumables, Missions and Objectives

### gui.impl.lobby.user_missions.tooltips.seniority_awards_banner_tooltip.ViewImpl.createToolTipContent

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, event, contentID)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.user_missions.tooltips.seniority_awards_banner_tooltip.ViewImpl"
}

**Additional Topics:** Equipment and Consumables, Missions and Objectives

### gui.impl.lobby.user_missions.tooltips.seniority_awards_banner_tooltip.ViewImpl.prepareBackportPopOverArgs

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, args)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.user_missions.tooltips.seniority_awards_banner_tooltip.ViewImpl"
}

**Additional Topics:** Equipment and Consumables, Missions and Objectives

### gui.impl.lobby.user_missions.tooltips.seniority_awards_banner_tooltip.ViewImpl.prepareBackportTooltipArgs

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, args)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.user_missions.tooltips.seniority_awards_banner_tooltip.ViewImpl"
}

**Additional Topics:** Equipment and Consumables, Missions and Objectives

### gui.impl.lobby.user_missions.tooltips.seniority_awards_banner_tooltip.ViewSettings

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

**Additional Topics:** Equipment and Consumables, Missions and Objectives, Resources and Configuration, XML and Game Configuration

### gui.impl.lobby.user_missions.tooltips.seniority_awards_banner_tooltip.ViewSettings.clear

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.user_missions.tooltips.seniority_awards_banner_tooltip.ViewSettings"
}

**Additional Topics:** Equipment and Consumables, Missions and Objectives, Resources and Configuration, XML and Game Configuration

### gui.impl.lobby.user_missions.tooltips.seniority_awards_banner_tooltip.ViewSettings.flags

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": true, 
  "owner_class": "gui.impl.lobby.user_missions.tooltips.seniority_awards_banner_tooltip.ViewSettings"
}

**Additional Topics:** Equipment and Consumables, Missions and Objectives, Resources and Configuration, XML and Game Configuration

### gui.impl.lobby.user_missions.tooltips.seniority_awards_banner_tooltip.ViewSettings.layoutID

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": true, 
  "owner_class": "gui.impl.lobby.user_missions.tooltips.seniority_awards_banner_tooltip.ViewSettings"
}

**Additional Topics:** Equipment and Consumables, Missions and Objectives, Resources and Configuration, XML and Game Configuration

### gui.impl.lobby.user_missions.tooltips.seniority_awards_banner_tooltip.ViewSettings.model

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": true, 
  "owner_class": "gui.impl.lobby.user_missions.tooltips.seniority_awards_banner_tooltip.ViewSettings"
}

**Additional Topics:** Battle Modes and Scenarios, Equipment and Consumables, Missions and Objectives, Resources and Configuration

### gui.impl.lobby.user_missions.tooltips.seniority_awards_banner_tooltip.ViewSettings.proxy

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.impl.lobby.user_missions.tooltips.seniority_awards_banner_tooltip.ViewSettings"
}

**Additional Topics:** Equipment and Consumables, Missions and Objectives, Resources and Configuration, XML and Game Configuration

### gui.impl.lobby.user_missions.tooltips.seniority_awards_banner_tooltip.ViewSettings.sharedLayoutID

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": true, 
  "owner_class": "gui.impl.lobby.user_missions.tooltips.seniority_awards_banner_tooltip.ViewSettings"
}

**Additional Topics:** Equipment and Consumables, Missions and Objectives, Resources and Configuration, XML and Game Configuration

## Relationships

- gui.impl.lobby.user_missions.tooltips.seniority_awards_banner_tooltip.ViewFlags - **INHERITS** -> shared_utils.CONST_CONTAINER (Runtime class __bases__)
- gui.impl.lobby.user_missions.tooltips.seniority_awards_banner_tooltip.ViewFlags - **DECLARES_METHOD** -> gui.impl.lobby.user_missions.tooltips.seniority_awards_banner_tooltip.ViewFlags.getViewType (Runtime class dictionary)
- gui.impl.lobby.user_missions.tooltips.seniority_awards_banner_tooltip.ISeniorityAwardsController - **INHERITS** -> skeletons.gui.game_control.IGameController (Runtime class __bases__)
- gui.impl.lobby.user_missions.tooltips.seniority_awards_banner_tooltip.ISeniorityAwardsController - **DECLARES_PROPERTY** -> gui.impl.lobby.user_missions.tooltips.seniority_awards_banner_tooltip.ISeniorityAwardsController.testGroup (Runtime property descriptor)
- gui.impl.lobby.user_missions.tooltips.seniority_awards_banner_tooltip.ISeniorityAwardsController - **DECLARES_PROPERTY** -> gui.impl.lobby.user_missions.tooltips.seniority_awards_banner_tooltip.ISeniorityAwardsController.isNotificationBlocked (Runtime property descriptor)
- gui.impl.lobby.user_missions.tooltips.seniority_awards_banner_tooltip.ISeniorityAwardsController - **DECLARES_METHOD** -> gui.impl.lobby.user_missions.tooltips.seniority_awards_banner_tooltip.ISeniorityAwardsController.claimReward (Runtime class dictionary)
- gui.impl.lobby.user_missions.tooltips.seniority_awards_banner_tooltip.ISeniorityAwardsController - **DECLARES_PROPERTY** -> gui.impl.lobby.user_missions.tooltips.seniority_awards_banner_tooltip.ISeniorityAwardsController.isEntryPointActive (Runtime property descriptor)
- gui.impl.lobby.user_missions.tooltips.seniority_awards_banner_tooltip.ISeniorityAwardsController - **DECLARES_METHOD** -> gui.impl.lobby.user_missions.tooltips.seniority_awards_banner_tooltip.ISeniorityAwardsController.getVehicleSelectionQuestReward (Runtime class dictionary)
- gui.impl.lobby.user_missions.tooltips.seniority_awards_banner_tooltip.ISeniorityAwardsController - **DECLARES_PROPERTY** -> gui.impl.lobby.user_missions.tooltips.seniority_awards_banner_tooltip.ISeniorityAwardsController.completedSeniorityAwardsQuests (Runtime property descriptor)
- gui.impl.lobby.user_missions.tooltips.seniority_awards_banner_tooltip.ISeniorityAwardsController - **DECLARES_PROPERTY** -> gui.impl.lobby.user_missions.tooltips.seniority_awards_banner_tooltip.ISeniorityAwardsController.claimVehicleRewardTokenPattern (Runtime property descriptor)
- gui.impl.lobby.user_missions.tooltips.seniority_awards_banner_tooltip.ISeniorityAwardsController - **DECLARES_PROPERTY** -> gui.impl.lobby.user_missions.tooltips.seniority_awards_banner_tooltip.ISeniorityAwardsController.yearsInGame (Runtime property descriptor)
- gui.impl.lobby.user_missions.tooltips.seniority_awards_banner_tooltip.ISeniorityAwardsController - **DECLARES_PROPERTY** -> gui.impl.lobby.user_missions.tooltips.seniority_awards_banner_tooltip.ISeniorityAwardsController.isEligibleToReward (Runtime property descriptor)
- gui.impl.lobby.user_missions.tooltips.seniority_awards_banner_tooltip.ISeniorityAwardsController - **DECLARES_PROPERTY** -> gui.impl.lobby.user_missions.tooltips.seniority_awards_banner_tooltip.ISeniorityAwardsController.pendingReminderTimestamp (Runtime property descriptor)
- gui.impl.lobby.user_missions.tooltips.seniority_awards_banner_tooltip.ISeniorityAwardsController - **DECLARES_PROPERTY** -> gui.impl.lobby.user_missions.tooltips.seniority_awards_banner_tooltip.ISeniorityAwardsController.vehicleSelectionQuestPrefix (Runtime property descriptor)
- gui.impl.lobby.user_missions.tooltips.seniority_awards_banner_tooltip.ISeniorityAwardsController - **DECLARES_PROPERTY** -> gui.impl.lobby.user_missions.tooltips.seniority_awards_banner_tooltip.ISeniorityAwardsController.vehicleSelectionQuestPattern (Runtime property descriptor)
- gui.impl.lobby.user_missions.tooltips.seniority_awards_banner_tooltip.ISeniorityAwardsController - **DECLARES_PROPERTY** -> gui.impl.lobby.user_missions.tooltips.seniority_awards_banner_tooltip.ISeniorityAwardsController.config (Runtime property descriptor)
- gui.impl.lobby.user_missions.tooltips.seniority_awards_banner_tooltip.ISeniorityAwardsController - **DECLARES_METHOD** -> gui.impl.lobby.user_missions.tooltips.seniority_awards_banner_tooltip.ISeniorityAwardsController.markRewardReceived (Runtime class dictionary)
- gui.impl.lobby.user_missions.tooltips.seniority_awards_banner_tooltip.ISeniorityAwardsController - **DECLARES_PROPERTY** -> gui.impl.lobby.user_missions.tooltips.seniority_awards_banner_tooltip.ISeniorityAwardsController.isNeedToShowRewardNotification (Runtime property descriptor)
- gui.impl.lobby.user_missions.tooltips.seniority_awards_banner_tooltip.ISeniorityAwardsController - **DECLARES_METHOD** -> gui.impl.lobby.user_missions.tooltips.seniority_awards_banner_tooltip.ISeniorityAwardsController.isVehicleSelectionQuestCompleted (Runtime class dictionary)
- gui.impl.lobby.user_missions.tooltips.seniority_awards_banner_tooltip.ISeniorityAwardsController - **DECLARES_PROPERTY** -> gui.impl.lobby.user_missions.tooltips.seniority_awards_banner_tooltip.ISeniorityAwardsController.timeLeft (Runtime property descriptor)
- gui.impl.lobby.user_missions.tooltips.seniority_awards_banner_tooltip.ISeniorityAwardsController - **DECLARES_PROPERTY** -> gui.impl.lobby.user_missions.tooltips.seniority_awards_banner_tooltip.ISeniorityAwardsController.isEntryPointEnabled (Runtime property descriptor)
- gui.impl.lobby.user_missions.tooltips.seniority_awards_banner_tooltip.ISeniorityAwardsController - **DECLARES_METHOD** -> gui.impl.lobby.user_missions.tooltips.seniority_awards_banner_tooltip.ISeniorityAwardsController.getAvailableVehicleSelectionRewards (Runtime class dictionary)
- gui.impl.lobby.user_missions.tooltips.seniority_awards_banner_tooltip.ISeniorityAwardsController - **DECLARES_METHOD** -> gui.impl.lobby.user_missions.tooltips.seniority_awards_banner_tooltip.ISeniorityAwardsController.getTestGroupForQuests (Runtime class dictionary)
- gui.impl.lobby.user_missions.tooltips.seniority_awards_banner_tooltip.ISeniorityAwardsController - **DECLARES_METHOD** -> gui.impl.lobby.user_missions.tooltips.seniority_awards_banner_tooltip.ISeniorityAwardsController.getSeniorityLevel (Runtime class dictionary)
- gui.impl.lobby.user_missions.tooltips.seniority_awards_banner_tooltip.ISeniorityAwardsController - **DECLARES_PROPERTY** -> gui.impl.lobby.user_missions.tooltips.seniority_awards_banner_tooltip.ISeniorityAwardsController.getVehiclesForSelectionCount (Runtime property descriptor)
- gui.impl.lobby.user_missions.tooltips.seniority_awards_banner_tooltip.ISeniorityAwardsController - **DECLARES_PROPERTY** -> gui.impl.lobby.user_missions.tooltips.seniority_awards_banner_tooltip.ISeniorityAwardsController.rewardCategory (Runtime property descriptor)
- gui.impl.lobby.user_missions.tooltips.seniority_awards_banner_tooltip.ISeniorityAwardsController - **DECLARES_PROPERTY** -> gui.impl.lobby.user_missions.tooltips.seniority_awards_banner_tooltip.ISeniorityAwardsController.maxCategory (Runtime property descriptor)
- gui.impl.lobby.user_missions.tooltips.seniority_awards_banner_tooltip.ISeniorityAwardsController - **DECLARES_PROPERTY** -> gui.impl.lobby.user_missions.tooltips.seniority_awards_banner_tooltip.ISeniorityAwardsController.isNotificationClockOn (Runtime property descriptor)
- gui.impl.lobby.user_missions.tooltips.seniority_awards_banner_tooltip.ISeniorityAwardsController - **DECLARES_METHOD** -> gui.impl.lobby.user_missions.tooltips.seniority_awards_banner_tooltip.ISeniorityAwardsController.getCategoryForQuests (Runtime class dictionary)
- gui.impl.lobby.user_missions.tooltips.seniority_awards_banner_tooltip.ISeniorityAwardsController - **DECLARES_METHOD** -> gui.impl.lobby.user_missions.tooltips.seniority_awards_banner_tooltip.ISeniorityAwardsController.getSACoin (Runtime class dictionary)
- gui.impl.lobby.user_missions.tooltips.seniority_awards_banner_tooltip.ISeniorityAwardsController - **DECLARES_PROPERTY** -> gui.impl.lobby.user_missions.tooltips.seniority_awards_banner_tooltip.ISeniorityAwardsController.isVehicleSelectionAvailable (Runtime property descriptor)
- gui.impl.lobby.user_missions.tooltips.seniority_awards_banner_tooltip.ISeniorityAwardsController - **DECLARES_PROPERTY** -> gui.impl.lobby.user_missions.tooltips.seniority_awards_banner_tooltip.ISeniorityAwardsController.vehicleSelectionToken (Runtime property descriptor)
- gui.impl.lobby.user_missions.tooltips.seniority_awards_banner_tooltip.ISeniorityAwardsController - **DECLARES_PROPERTY** -> gui.impl.lobby.user_missions.tooltips.seniority_awards_banner_tooltip.ISeniorityAwardsController.isNeedToShowNotificationBullet (Runtime property descriptor)
- gui.impl.lobby.user_missions.tooltips.seniority_awards_banner_tooltip.ISeniorityAwardsController - **DECLARES_PROPERTY** -> gui.impl.lobby.user_missions.tooltips.seniority_awards_banner_tooltip.ISeniorityAwardsController.isRewardReceived (Runtime property descriptor)
- gui.impl.lobby.user_missions.tooltips.seniority_awards_banner_tooltip.ISeniorityAwardsController - **DECLARES_PROPERTY** -> gui.impl.lobby.user_missions.tooltips.seniority_awards_banner_tooltip.ISeniorityAwardsController.showRewardHangarNotification (Runtime property descriptor)
- gui.impl.lobby.user_missions.tooltips.seniority_awards_banner_tooltip.ISeniorityAwardsController - **DECLARES_PROPERTY** -> gui.impl.lobby.user_missions.tooltips.seniority_awards_banner_tooltip.ISeniorityAwardsController.yearTier (Runtime property descriptor)
- gui.impl.lobby.user_missions.tooltips.seniority_awards_banner_tooltip.ISeniorityAwardsController - **DECLARES_PROPERTY** -> gui.impl.lobby.user_missions.tooltips.seniority_awards_banner_tooltip.ISeniorityAwardsController.isAvailable (Runtime property descriptor)
- gui.impl.lobby.user_missions.tooltips.seniority_awards_banner_tooltip.ISeniorityAwardsController - **DECLARES_METHOD** -> gui.impl.lobby.user_missions.tooltips.seniority_awards_banner_tooltip.ISeniorityAwardsController.getVehicleSelectionRewards (Runtime class dictionary)
- gui.impl.lobby.user_missions.tooltips.seniority_awards_banner_tooltip.SeniorityAwardsBannerTooltip - **INHERITS** -> gui.impl.pub.view_impl.ViewImpl (Runtime class __bases__)
- gui.impl.lobby.user_missions.tooltips.seniority_awards_banner_tooltip.SeniorityAwardsBannerTooltip - **DECLARES_METHOD** -> gui.impl.lobby.user_missions.tooltips.seniority_awards_banner_tooltip.SeniorityAwardsBannerTooltip._update (Runtime class dictionary)
- gui.impl.lobby.user_missions.tooltips.seniority_awards_banner_tooltip.SeniorityAwardsBannerTooltip - **DECLARES_METHOD** -> gui.impl.lobby.user_missions.tooltips.seniority_awards_banner_tooltip.SeniorityAwardsBannerTooltip._getView (Runtime class dictionary)
- gui.impl.lobby.user_missions.tooltips.seniority_awards_banner_tooltip.SeniorityAwardsBannerTooltip - **DECLARES_METHOD** -> gui.impl.lobby.user_missions.tooltips.seniority_awards_banner_tooltip.SeniorityAwardsBannerTooltip._onLoading (Runtime class dictionary)
- gui.impl.lobby.user_missions.tooltips.seniority_awards_banner_tooltip.SeniorityAwardsBannerTooltip - **DECLARES_PROPERTY** -> gui.impl.lobby.user_missions.tooltips.seniority_awards_banner_tooltip.SeniorityAwardsBannerTooltip.viewModel (Runtime property descriptor)
- gui.impl.lobby.user_missions.tooltips.seniority_awards_banner_tooltip.SeniorityAwardsBannerTooltip - **DECLARES_METHOD** -> gui.impl.lobby.user_missions.tooltips.seniority_awards_banner_tooltip.SeniorityAwardsBannerTooltip._getEvents (Runtime class dictionary)
- gui.impl.lobby.user_missions.tooltips.seniority_awards_banner_tooltip.SeniorityAwardsBannerTooltip - **DECLARES_METHOD** -> gui.impl.lobby.user_missions.tooltips.seniority_awards_banner_tooltip.SeniorityAwardsBannerTooltip._getModel (Runtime class dictionary)
- gui.impl.lobby.user_missions.tooltips.seniority_awards_banner_tooltip - **IMPORTS** -> helpers.dependency (Runtime module namespace reference)
- gui.impl.lobby.user_missions.tooltips.seniority_awards_banner_tooltip.ViewSettings - **INHERITS** -> py2to3.patched_typing.Generic (Runtime class __bases__)
- gui.impl.lobby.user_missions.tooltips.seniority_awards_banner_tooltip.ViewSettings - **DECLARES_PROPERTY** -> gui.impl.lobby.user_missions.tooltips.seniority_awards_banner_tooltip.ViewSettings.sharedLayoutID (Runtime property descriptor)
- gui.impl.lobby.user_missions.tooltips.seniority_awards_banner_tooltip.ViewSettings - **DECLARES_PROPERTY** -> gui.impl.lobby.user_missions.tooltips.seniority_awards_banner_tooltip.ViewSettings.layoutID (Runtime property descriptor)
- gui.impl.lobby.user_missions.tooltips.seniority_awards_banner_tooltip.ViewSettings - **DECLARES_METHOD** -> gui.impl.lobby.user_missions.tooltips.seniority_awards_banner_tooltip.ViewSettings.clear (Runtime class dictionary)
- gui.impl.lobby.user_missions.tooltips.seniority_awards_banner_tooltip.ViewSettings - **DECLARES_PROPERTY** -> gui.impl.lobby.user_missions.tooltips.seniority_awards_banner_tooltip.ViewSettings.flags (Runtime property descriptor)
- gui.impl.lobby.user_missions.tooltips.seniority_awards_banner_tooltip.ViewSettings - **DECLARES_PROPERTY** -> gui.impl.lobby.user_missions.tooltips.seniority_awards_banner_tooltip.ViewSettings.proxy (Runtime property descriptor)
- gui.impl.lobby.user_missions.tooltips.seniority_awards_banner_tooltip.ViewSettings - **DECLARES_PROPERTY** -> gui.impl.lobby.user_missions.tooltips.seniority_awards_banner_tooltip.ViewSettings.model (Runtime property descriptor)
- gui.impl.lobby.user_missions.tooltips.seniority_awards_banner_tooltip.ViewImpl - **INHERITS** -> frameworks.wulf.view.view.View (Runtime class __bases__)
- gui.impl.lobby.user_missions.tooltips.seniority_awards_banner_tooltip.ViewImpl - **INHERITS** -> helpers.events_handler.EventsHandler (Runtime class __bases__)
- gui.impl.lobby.user_missions.tooltips.seniority_awards_banner_tooltip.ViewImpl - **INHERITS** -> py2to3.patched_typing.Generic (Runtime class __bases__)
- gui.impl.lobby.user_missions.tooltips.seniority_awards_banner_tooltip.ViewImpl - **DECLARES_METHOD** -> gui.impl.lobby.user_missions.tooltips.seniority_awards_banner_tooltip.ViewImpl._finalize (Runtime class dictionary)
- gui.impl.lobby.user_missions.tooltips.seniority_awards_banner_tooltip.ViewImpl - **DECLARES_METHOD** -> gui.impl.lobby.user_missions.tooltips.seniority_awards_banner_tooltip.ViewImpl._ViewImpl__createAdvancedTooltipContentWindow (Runtime class dictionary)
- gui.impl.lobby.user_missions.tooltips.seniority_awards_banner_tooltip.ViewImpl - **DECLARES_METHOD** -> gui.impl.lobby.user_missions.tooltips.seniority_awards_banner_tooltip.ViewImpl.prepareBackportPopOverArgs (Runtime class dictionary)
- gui.impl.lobby.user_missions.tooltips.seniority_awards_banner_tooltip.ViewImpl - **DECLARES_METHOD** -> gui.impl.lobby.user_missions.tooltips.seniority_awards_banner_tooltip.ViewImpl.createPopOver (Runtime class dictionary)
- gui.impl.lobby.user_missions.tooltips.seniority_awards_banner_tooltip.ViewImpl - **DECLARES_METHOD** -> gui.impl.lobby.user_missions.tooltips.seniority_awards_banner_tooltip.ViewImpl._ViewImpl__createSpecialTooltipContentWindow (Runtime class dictionary)
- gui.impl.lobby.user_missions.tooltips.seniority_awards_banner_tooltip.ViewImpl - **DECLARES_METHOD** -> gui.impl.lobby.user_missions.tooltips.seniority_awards_banner_tooltip.ViewImpl.createContextMenu (Runtime class dictionary)
- gui.impl.lobby.user_missions.tooltips.seniority_awards_banner_tooltip.ViewImpl - **DECLARES_METHOD** -> gui.impl.lobby.user_missions.tooltips.seniority_awards_banner_tooltip.ViewImpl.createPopOverContent (Runtime class dictionary)
- gui.impl.lobby.user_missions.tooltips.seniority_awards_banner_tooltip.ViewImpl - **DECLARES_METHOD** -> gui.impl.lobby.user_missions.tooltips.seniority_awards_banner_tooltip.ViewImpl.prepareBackportTooltipArgs (Runtime class dictionary)
- gui.impl.lobby.user_missions.tooltips.seniority_awards_banner_tooltip.ViewImpl - **DECLARES_METHOD** -> gui.impl.lobby.user_missions.tooltips.seniority_awards_banner_tooltip.ViewImpl._onLoading (Runtime class dictionary)
- gui.impl.lobby.user_missions.tooltips.seniority_awards_banner_tooltip.ViewImpl - **DECLARES_METHOD** -> gui.impl.lobby.user_missions.tooltips.seniority_awards_banner_tooltip.ViewImpl.createContextMenuContent (Runtime class dictionary)
- gui.impl.lobby.user_missions.tooltips.seniority_awards_banner_tooltip.ViewImpl - **DECLARES_METHOD** -> gui.impl.lobby.user_missions.tooltips.seniority_awards_banner_tooltip.ViewImpl.createToolTip (Runtime class dictionary)
- gui.impl.lobby.user_missions.tooltips.seniority_awards_banner_tooltip.ViewImpl - **DECLARES_METHOD** -> gui.impl.lobby.user_missions.tooltips.seniority_awards_banner_tooltip.ViewImpl._getPopOverLayer (Runtime class dictionary)
- gui.impl.lobby.user_missions.tooltips.seniority_awards_banner_tooltip.ViewImpl - **DECLARES_METHOD** -> gui.impl.lobby.user_missions.tooltips.seniority_awards_banner_tooltip.ViewImpl.createToolTipContent (Runtime class dictionary)
- gui.impl.lobby.user_missions.tooltips.seniority_awards_banner_tooltip.ViewImpl - **DECLARES_METHOD** -> gui.impl.lobby.user_missions.tooltips.seniority_awards_banner_tooltip.ViewImpl._ViewImpl__createBackportPopOverContent (Runtime class dictionary)
- gui.impl.lobby.user_missions.tooltips.seniority_awards_banner_tooltip.UmgBannerTooltipModel - **INHERITS** -> frameworks.wulf.view.view_model.ViewModel (Runtime class __bases__)
- gui.impl.lobby.user_missions.tooltips.seniority_awards_banner_tooltip.UmgBannerTooltipModel - **DECLARES_METHOD** -> gui.impl.lobby.user_missions.tooltips.seniority_awards_banner_tooltip.UmgBannerTooltipModel.getIsActive (Runtime class dictionary)
- gui.impl.lobby.user_missions.tooltips.seniority_awards_banner_tooltip.UmgBannerTooltipModel - **DECLARES_METHOD** -> gui.impl.lobby.user_missions.tooltips.seniority_awards_banner_tooltip.UmgBannerTooltipModel._initialize (Runtime class dictionary)
- gui.impl.lobby.user_missions.tooltips.seniority_awards_banner_tooltip.UmgBannerTooltipModel - **DECLARES_METHOD** -> gui.impl.lobby.user_missions.tooltips.seniority_awards_banner_tooltip.UmgBannerTooltipModel.setIsActive (Runtime class dictionary)