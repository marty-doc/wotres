# gui.impl.lobby.seniority_awards.seniority_awards_vehicles_view

- **Source:** REPL
- **Source Status:** CONFIRMED
- **Topic:** User Interface
- **Identifier:** REPL://module/gui.impl.lobby.seniority_awards.seniority_awards_vehicles_view
- **Objects:** 350
- **Updated:** 2026-12-02 11:13:15

## Objects

### gui.impl.lobby.seniority_awards.seniority_awards_vehicles_view

- Type: module
- Evidence Levels: CONFIRMED

**Representation:**

scripts/client/gui/impl/lobby/seniority_awards/seniority_awards_vehicles_view.pyc

**Attributes and Metadata (JSON):**

{
  "attribute_count": 66, 
  "attribute_names": [
    "AsyncEvent", 
    "AsyncReturn", 
    "AsyncScope", 
    "BigWorld", 
    "BrokenPromiseError", 
    "IEventsCache", 
    "IItemsCache", 
    "ILobbyContext", 
    "ISeniorityAwardsController", 
    "LobbyNotificationWindow", 
    "R", 
    "ROLE_TYPE", 
    "SELECT_REWARD_TIMEOUT", 
    "SENIORITY_REWARD_SOUND_SPACE", 
    "SeniorityAwardsTooltip", 
    "SeniorityAwardsTooltipConstants", 
    "SeniorityAwardsVehicleModel", 
    "SeniorityAwardsVehiclesViewModel", 
    "SeniorityRewardVehiclesView", 
    "SeniorityRewardVehiclesWindow", 
    "ShopOnOpenState", 
    "TOOLTIPS_CONSTANTS", 
    "TimeoutError", 
    "Vehicle", 
    "VehicleRolesTooltipView", 
    "VehicleSelectionErrorNotificationsLogger", 
    "VehicleSelectionState", 
    "VehiclesForSelectionState", 
    "ViewImpl", 
    "ViewSettings", 
    "ViewState", 
    "Waiting", 
    "WindowLayer", 
    "_SENIORITY_VEHICLES_ORDER", 
    "_logger", 
    "_sortVehiclesDict", 
    "_vehiclesSortOrder", 
    "absolute_import", 
    "backport", 
    "collectSeniorityVehicleViewClass", 
    "createBackportTooltipDecorator", 
    "createTooltipData", 
    "dependency", 
    "event_dispatcher", 
    "fillVehicleModel", 
    "getPlayerSeniorityAwardsUrl", 
    "getRewardCategoryForUI", 
    "getRewardTooltipContent", 
    "getSeniorityAwardsVehicles", 
    "getVehicleCD", 
    "isWelcomeScreenNeeded", 
    "logging", 
    "markWelcomeScreenShown", 
    "removeNationFromTechName", 
    "showShop", 
    "showVehicleSelectionMultipleTokensError", 
    "showVehicleSelectionTimeoutError", 
    "typing", 
    "wg_async", 
    "wg_await"
  ]
}

**Additional Topics:** Equipment and Consumables, Vehicles

### gui.impl.lobby.seniority_awards.seniority_awards_vehicles_view.AsyncEvent

- Type: class
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "attribute_count": 9, 
  "attribute_names": [
    "_cancel", 
    "clear", 
    "destroy", 
    "is_set", 
    "set", 
    "wait"
  ], 
  "bases": [
    "wg_async.AsyncObject"
  ]
}

**Additional Topics:** Client-Server Communication, Equipment and Consumables, Events and Handlers, Vehicles

### gui.impl.lobby.seniority_awards.seniority_awards_vehicles_view.AsyncEvent._cancel

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, promise)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.seniority_awards.seniority_awards_vehicles_view.AsyncEvent"
}

**Additional Topics:** Client-Server Communication, Equipment and Consumables, Events and Handlers, Vehicles

### gui.impl.lobby.seniority_awards.seniority_awards_vehicles_view.AsyncEvent.clear

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.seniority_awards.seniority_awards_vehicles_view.AsyncEvent"
}

**Additional Topics:** Client-Server Communication, Equipment and Consumables, Events and Handlers, Vehicles

### gui.impl.lobby.seniority_awards.seniority_awards_vehicles_view.AsyncEvent.destroy

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.seniority_awards.seniority_awards_vehicles_view.AsyncEvent"
}

**Additional Topics:** Client-Server Communication, Damage and Destruction, Equipment and Consumables, Events and Handlers

### gui.impl.lobby.seniority_awards.seniority_awards_vehicles_view.AsyncEvent.is_set

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.seniority_awards.seniority_awards_vehicles_view.AsyncEvent"
}

**Additional Topics:** Client-Server Communication, Equipment and Consumables, Events and Handlers, Vehicles

### gui.impl.lobby.seniority_awards.seniority_awards_vehicles_view.AsyncEvent.set

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.seniority_awards.seniority_awards_vehicles_view.AsyncEvent"
}

**Additional Topics:** Client-Server Communication, Equipment and Consumables, Events and Handlers, Vehicles

### gui.impl.lobby.seniority_awards.seniority_awards_vehicles_view.AsyncEvent.wait

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.seniority_awards.seniority_awards_vehicles_view.AsyncEvent"
}

**Additional Topics:** Client-Server Communication, Equipment and Consumables, Events and Handlers, Vehicles

### gui.impl.lobby.seniority_awards.seniority_awards_vehicles_view.ISeniorityAwardsController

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

**Additional Topics:** Entities and Components, Equipment and Consumables, Vehicles

### gui.impl.lobby.seniority_awards.seniority_awards_vehicles_view.ISeniorityAwardsController.claimReward

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.seniority_awards.seniority_awards_vehicles_view.ISeniorityAwardsController"
}

**Additional Topics:** Entities and Components, Equipment and Consumables, Progression and Economy, Vehicles

### gui.impl.lobby.seniority_awards.seniority_awards_vehicles_view.ISeniorityAwardsController.claimVehicleRewardTokenPattern

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.impl.lobby.seniority_awards.seniority_awards_vehicles_view.ISeniorityAwardsController"
}

**Additional Topics:** Entities and Components, Equipment and Consumables, Progression and Economy, Vehicles

### gui.impl.lobby.seniority_awards.seniority_awards_vehicles_view.ISeniorityAwardsController.completedSeniorityAwardsQuests

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.impl.lobby.seniority_awards.seniority_awards_vehicles_view.ISeniorityAwardsController"
}

**Additional Topics:** Entities and Components, Equipment and Consumables, Missions and Objectives, Vehicles

### gui.impl.lobby.seniority_awards.seniority_awards_vehicles_view.ISeniorityAwardsController.config

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.impl.lobby.seniority_awards.seniority_awards_vehicles_view.ISeniorityAwardsController"
}

**Additional Topics:** Entities and Components, Equipment and Consumables, Resources and Configuration, Vehicles

### gui.impl.lobby.seniority_awards.seniority_awards_vehicles_view.ISeniorityAwardsController.getAvailableVehicleSelectionRewards

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.seniority_awards.seniority_awards_vehicles_view.ISeniorityAwardsController"
}

**Additional Topics:** Entities and Components, Equipment and Consumables, Progression and Economy, Vehicles

### gui.impl.lobby.seniority_awards.seniority_awards_vehicles_view.ISeniorityAwardsController.getCategoryForQuests

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, completedQuests)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.seniority_awards.seniority_awards_vehicles_view.ISeniorityAwardsController"
}

**Additional Topics:** Entities and Components, Equipment and Consumables, Missions and Objectives, Vehicles

### gui.impl.lobby.seniority_awards.seniority_awards_vehicles_view.ISeniorityAwardsController.getSACoin

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.seniority_awards.seniority_awards_vehicles_view.ISeniorityAwardsController"
}

**Additional Topics:** Entities and Components, Equipment and Consumables, Vehicles

### gui.impl.lobby.seniority_awards.seniority_awards_vehicles_view.ISeniorityAwardsController.getSeniorityLevel

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (completedQuests, regexp)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.seniority_awards.seniority_awards_vehicles_view.ISeniorityAwardsController"
}

**Additional Topics:** Entities and Components, Equipment and Consumables, Vehicles

### gui.impl.lobby.seniority_awards.seniority_awards_vehicles_view.ISeniorityAwardsController.getTestGroupForQuests

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, completedQuests)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.seniority_awards.seniority_awards_vehicles_view.ISeniorityAwardsController"
}

**Additional Topics:** Entities and Components, Equipment and Consumables, Missions and Objectives, Vehicles

### gui.impl.lobby.seniority_awards.seniority_awards_vehicles_view.ISeniorityAwardsController.getVehicleSelectionQuestReward

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, vehicleRewardId)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.seniority_awards.seniority_awards_vehicles_view.ISeniorityAwardsController"
}

**Additional Topics:** Entities and Components, Equipment and Consumables, Missions and Objectives, Progression and Economy

### gui.impl.lobby.seniority_awards.seniority_awards_vehicles_view.ISeniorityAwardsController.getVehicleSelectionRewards

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.seniority_awards.seniority_awards_vehicles_view.ISeniorityAwardsController"
}

**Additional Topics:** Entities and Components, Equipment and Consumables, Progression and Economy, Vehicles

### gui.impl.lobby.seniority_awards.seniority_awards_vehicles_view.ISeniorityAwardsController.getVehiclesForSelectionCount

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.impl.lobby.seniority_awards.seniority_awards_vehicles_view.ISeniorityAwardsController"
}

**Additional Topics:** Entities and Components, Equipment and Consumables, Vehicles

### gui.impl.lobby.seniority_awards.seniority_awards_vehicles_view.ISeniorityAwardsController.isAvailable

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.impl.lobby.seniority_awards.seniority_awards_vehicles_view.ISeniorityAwardsController"
}

**Additional Topics:** Entities and Components, Equipment and Consumables, Vehicles

### gui.impl.lobby.seniority_awards.seniority_awards_vehicles_view.ISeniorityAwardsController.isEligibleToReward

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.impl.lobby.seniority_awards.seniority_awards_vehicles_view.ISeniorityAwardsController"
}

**Additional Topics:** Entities and Components, Equipment and Consumables, Progression and Economy, Vehicles

### gui.impl.lobby.seniority_awards.seniority_awards_vehicles_view.ISeniorityAwardsController.isEntryPointActive

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.impl.lobby.seniority_awards.seniority_awards_vehicles_view.ISeniorityAwardsController"
}

**Additional Topics:** Entities and Components, Equipment and Consumables, Vehicles

### gui.impl.lobby.seniority_awards.seniority_awards_vehicles_view.ISeniorityAwardsController.isEntryPointEnabled

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.impl.lobby.seniority_awards.seniority_awards_vehicles_view.ISeniorityAwardsController"
}

**Additional Topics:** Entities and Components, Equipment and Consumables, Vehicles

### gui.impl.lobby.seniority_awards.seniority_awards_vehicles_view.ISeniorityAwardsController.isNeedToShowNotificationBullet

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.impl.lobby.seniority_awards.seniority_awards_vehicles_view.ISeniorityAwardsController"
}

**Additional Topics:** Entities and Components, Equipment and Consumables, Social Features and Communication, Vehicles

### gui.impl.lobby.seniority_awards.seniority_awards_vehicles_view.ISeniorityAwardsController.isNeedToShowRewardNotification

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.impl.lobby.seniority_awards.seniority_awards_vehicles_view.ISeniorityAwardsController"
}

**Additional Topics:** Entities and Components, Equipment and Consumables, Progression and Economy, Social Features and Communication

### gui.impl.lobby.seniority_awards.seniority_awards_vehicles_view.ISeniorityAwardsController.isNotificationBlocked

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.impl.lobby.seniority_awards.seniority_awards_vehicles_view.ISeniorityAwardsController"
}

**Additional Topics:** Entities and Components, Equipment and Consumables, Social Features and Communication, Vehicles

### gui.impl.lobby.seniority_awards.seniority_awards_vehicles_view.ISeniorityAwardsController.isNotificationClockOn

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.impl.lobby.seniority_awards.seniority_awards_vehicles_view.ISeniorityAwardsController"
}

**Additional Topics:** Entities and Components, Equipment and Consumables, Social Features and Communication, Vehicles

### gui.impl.lobby.seniority_awards.seniority_awards_vehicles_view.ISeniorityAwardsController.isRewardReceived

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.impl.lobby.seniority_awards.seniority_awards_vehicles_view.ISeniorityAwardsController"
}

**Additional Topics:** Entities and Components, Equipment and Consumables, Progression and Economy, Vehicles

### gui.impl.lobby.seniority_awards.seniority_awards_vehicles_view.ISeniorityAwardsController.isVehicleSelectionAvailable

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.impl.lobby.seniority_awards.seniority_awards_vehicles_view.ISeniorityAwardsController"
}

**Additional Topics:** Entities and Components, Equipment and Consumables, Vehicles

### gui.impl.lobby.seniority_awards.seniority_awards_vehicles_view.ISeniorityAwardsController.isVehicleSelectionQuestCompleted

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, vehicleRewardId)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.seniority_awards.seniority_awards_vehicles_view.ISeniorityAwardsController"
}

**Additional Topics:** Entities and Components, Equipment and Consumables, Missions and Objectives, Vehicles

### gui.impl.lobby.seniority_awards.seniority_awards_vehicles_view.ISeniorityAwardsController.markRewardReceived

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.seniority_awards.seniority_awards_vehicles_view.ISeniorityAwardsController"
}

**Additional Topics:** Entities and Components, Equipment and Consumables, Progression and Economy, Vehicles

### gui.impl.lobby.seniority_awards.seniority_awards_vehicles_view.ISeniorityAwardsController.maxCategory

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.impl.lobby.seniority_awards.seniority_awards_vehicles_view.ISeniorityAwardsController"
}

**Additional Topics:** Entities and Components, Equipment and Consumables, Vehicles

### gui.impl.lobby.seniority_awards.seniority_awards_vehicles_view.ISeniorityAwardsController.pendingReminderTimestamp

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.impl.lobby.seniority_awards.seniority_awards_vehicles_view.ISeniorityAwardsController"
}

**Additional Topics:** Entities and Components, Equipment and Consumables, Vehicles

### gui.impl.lobby.seniority_awards.seniority_awards_vehicles_view.ISeniorityAwardsController.rewardCategory

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.impl.lobby.seniority_awards.seniority_awards_vehicles_view.ISeniorityAwardsController"
}

**Additional Topics:** Entities and Components, Equipment and Consumables, Progression and Economy, Vehicles

### gui.impl.lobby.seniority_awards.seniority_awards_vehicles_view.ISeniorityAwardsController.showRewardHangarNotification

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.impl.lobby.seniority_awards.seniority_awards_vehicles_view.ISeniorityAwardsController"
}

**Additional Topics:** Entities and Components, Equipment and Consumables, Hangar and Garage, Progression and Economy

### gui.impl.lobby.seniority_awards.seniority_awards_vehicles_view.ISeniorityAwardsController.testGroup

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.impl.lobby.seniority_awards.seniority_awards_vehicles_view.ISeniorityAwardsController"
}

**Additional Topics:** Entities and Components, Equipment and Consumables, Vehicles

### gui.impl.lobby.seniority_awards.seniority_awards_vehicles_view.ISeniorityAwardsController.timeLeft

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.impl.lobby.seniority_awards.seniority_awards_vehicles_view.ISeniorityAwardsController"
}

**Additional Topics:** Entities and Components, Equipment and Consumables, Vehicles

### gui.impl.lobby.seniority_awards.seniority_awards_vehicles_view.ISeniorityAwardsController.vehicleSelectionQuestPattern

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.impl.lobby.seniority_awards.seniority_awards_vehicles_view.ISeniorityAwardsController"
}

**Additional Topics:** Entities and Components, Equipment and Consumables, Missions and Objectives, Vehicles

### gui.impl.lobby.seniority_awards.seniority_awards_vehicles_view.ISeniorityAwardsController.vehicleSelectionQuestPrefix

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.impl.lobby.seniority_awards.seniority_awards_vehicles_view.ISeniorityAwardsController"
}

**Additional Topics:** Entities and Components, Equipment and Consumables, Missions and Objectives, Vehicles

### gui.impl.lobby.seniority_awards.seniority_awards_vehicles_view.ISeniorityAwardsController.vehicleSelectionToken

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.impl.lobby.seniority_awards.seniority_awards_vehicles_view.ISeniorityAwardsController"
}

**Additional Topics:** Entities and Components, Equipment and Consumables, Vehicles

### gui.impl.lobby.seniority_awards.seniority_awards_vehicles_view.ISeniorityAwardsController.yearTier

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.impl.lobby.seniority_awards.seniority_awards_vehicles_view.ISeniorityAwardsController"
}

**Additional Topics:** Entities and Components, Equipment and Consumables, Vehicles

### gui.impl.lobby.seniority_awards.seniority_awards_vehicles_view.ISeniorityAwardsController.yearsInGame

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.impl.lobby.seniority_awards.seniority_awards_vehicles_view.ISeniorityAwardsController"
}

**Additional Topics:** Entities and Components, Equipment and Consumables, Vehicles

### gui.impl.lobby.seniority_awards.seniority_awards_vehicles_view.SeniorityAwardsVehiclesViewModel

- Type: class
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "attribute_count": 33, 
  "attribute_names": [
    "_initialize", 
    "getAvailableRewardsCount", 
    "getCategory", 
    "getIsInitialFlow", 
    "getIsOtgRewardsAvailable", 
    "getMaxCategory", 
    "getShopOnOpenState", 
    "getShowWelcomeScreen", 
    "getSpecialCurrencyCount", 
    "getVehicles", 
    "getVehiclesType", 
    "getViewState", 
    "getYears", 
    "onClose", 
    "onGoToHangar", 
    "onMoreRewards", 
    "onSelectVehicleReward", 
    "onShopBtnClick", 
    "setAvailableRewardsCount", 
    "setCategory", 
    "setIsInitialFlow", 
    "setIsOtgRewardsAvailable", 
    "setMaxCategory", 
    "setShopOnOpenState", 
    "setShowWelcomeScreen", 
    "setSpecialCurrencyCount", 
    "setVehicles", 
    "setViewState", 
    "setYears"
  ], 
  "bases": [
    "frameworks.wulf.view.view_model.ViewModel"
  ]
}

**Additional Topics:** Battle Modes and Scenarios, Equipment and Consumables, Vehicles

### gui.impl.lobby.seniority_awards.seniority_awards_vehicles_view.SeniorityAwardsVehiclesViewModel._initialize

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.seniority_awards.seniority_awards_vehicles_view.SeniorityAwardsVehiclesViewModel"
}

**Additional Topics:** Battle Modes and Scenarios, Equipment and Consumables, Vehicles

### gui.impl.lobby.seniority_awards.seniority_awards_vehicles_view.SeniorityAwardsVehiclesViewModel.getAvailableRewardsCount

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.seniority_awards.seniority_awards_vehicles_view.SeniorityAwardsVehiclesViewModel"
}

**Additional Topics:** Battle Modes and Scenarios, Equipment and Consumables, Progression and Economy, Vehicles

### gui.impl.lobby.seniority_awards.seniority_awards_vehicles_view.SeniorityAwardsVehiclesViewModel.getCategory

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.seniority_awards.seniority_awards_vehicles_view.SeniorityAwardsVehiclesViewModel"
}

**Additional Topics:** Battle Modes and Scenarios, Equipment and Consumables, Vehicles

### gui.impl.lobby.seniority_awards.seniority_awards_vehicles_view.SeniorityAwardsVehiclesViewModel.getIsInitialFlow

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.seniority_awards.seniority_awards_vehicles_view.SeniorityAwardsVehiclesViewModel"
}

**Additional Topics:** Battle Modes and Scenarios, Equipment and Consumables, Vehicles

### gui.impl.lobby.seniority_awards.seniority_awards_vehicles_view.SeniorityAwardsVehiclesViewModel.getIsOtgRewardsAvailable

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.seniority_awards.seniority_awards_vehicles_view.SeniorityAwardsVehiclesViewModel"
}

**Additional Topics:** Battle Modes and Scenarios, Equipment and Consumables, Progression and Economy, Vehicles

### gui.impl.lobby.seniority_awards.seniority_awards_vehicles_view.SeniorityAwardsVehiclesViewModel.getMaxCategory

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.seniority_awards.seniority_awards_vehicles_view.SeniorityAwardsVehiclesViewModel"
}

**Additional Topics:** Battle Modes and Scenarios, Equipment and Consumables, Vehicles

### gui.impl.lobby.seniority_awards.seniority_awards_vehicles_view.SeniorityAwardsVehiclesViewModel.getShopOnOpenState

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.seniority_awards.seniority_awards_vehicles_view.SeniorityAwardsVehiclesViewModel"
}

**Additional Topics:** Battle Modes and Scenarios, Equipment and Consumables, Store and Purchases, Vehicles

### gui.impl.lobby.seniority_awards.seniority_awards_vehicles_view.SeniorityAwardsVehiclesViewModel.getShowWelcomeScreen

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.seniority_awards.seniority_awards_vehicles_view.SeniorityAwardsVehiclesViewModel"
}

### gui.impl.lobby.seniority_awards.seniority_awards_vehicles_view.SeniorityAwardsVehiclesViewModel.getSpecialCurrencyCount

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.seniority_awards.seniority_awards_vehicles_view.SeniorityAwardsVehiclesViewModel"
}

**Additional Topics:** Battle Modes and Scenarios, Equipment and Consumables, Progression and Economy, Vehicles

### gui.impl.lobby.seniority_awards.seniority_awards_vehicles_view.SeniorityAwardsVehiclesViewModel.getVehicles

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.seniority_awards.seniority_awards_vehicles_view.SeniorityAwardsVehiclesViewModel"
}

**Additional Topics:** Battle Modes and Scenarios, Equipment and Consumables, Vehicles

### gui.impl.lobby.seniority_awards.seniority_awards_vehicles_view.SeniorityAwardsVehiclesViewModel.getVehiclesType

- Type: method
- Evidence Levels: CONFIRMED
- Signature: ()

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.seniority_awards.seniority_awards_vehicles_view.SeniorityAwardsVehiclesViewModel"
}

**Additional Topics:** Battle Modes and Scenarios, Equipment and Consumables, Vehicles

### gui.impl.lobby.seniority_awards.seniority_awards_vehicles_view.SeniorityAwardsVehiclesViewModel.getViewState

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.seniority_awards.seniority_awards_vehicles_view.SeniorityAwardsVehiclesViewModel"
}

**Additional Topics:** Battle Modes and Scenarios, Equipment and Consumables, Vehicles

### gui.impl.lobby.seniority_awards.seniority_awards_vehicles_view.SeniorityAwardsVehiclesViewModel.getYears

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.seniority_awards.seniority_awards_vehicles_view.SeniorityAwardsVehiclesViewModel"
}

**Additional Topics:** Battle Modes and Scenarios, Equipment and Consumables, Vehicles

### gui.impl.lobby.seniority_awards.seniority_awards_vehicles_view.SeniorityAwardsVehiclesViewModel.setAvailableRewardsCount

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, value)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.seniority_awards.seniority_awards_vehicles_view.SeniorityAwardsVehiclesViewModel"
}

**Additional Topics:** Battle Modes and Scenarios, Equipment and Consumables, Progression and Economy, Vehicles

### gui.impl.lobby.seniority_awards.seniority_awards_vehicles_view.SeniorityAwardsVehiclesViewModel.setCategory

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, value)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.seniority_awards.seniority_awards_vehicles_view.SeniorityAwardsVehiclesViewModel"
}

**Additional Topics:** Battle Modes and Scenarios, Equipment and Consumables, Vehicles

### gui.impl.lobby.seniority_awards.seniority_awards_vehicles_view.SeniorityAwardsVehiclesViewModel.setIsInitialFlow

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, value)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.seniority_awards.seniority_awards_vehicles_view.SeniorityAwardsVehiclesViewModel"
}

**Additional Topics:** Battle Modes and Scenarios, Equipment and Consumables, Vehicles

### gui.impl.lobby.seniority_awards.seniority_awards_vehicles_view.SeniorityAwardsVehiclesViewModel.setIsOtgRewardsAvailable

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, value)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.seniority_awards.seniority_awards_vehicles_view.SeniorityAwardsVehiclesViewModel"
}

**Additional Topics:** Battle Modes and Scenarios, Equipment and Consumables, Progression and Economy, Vehicles

### gui.impl.lobby.seniority_awards.seniority_awards_vehicles_view.SeniorityAwardsVehiclesViewModel.setMaxCategory

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, value)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.seniority_awards.seniority_awards_vehicles_view.SeniorityAwardsVehiclesViewModel"
}

**Additional Topics:** Battle Modes and Scenarios, Equipment and Consumables, Vehicles

### gui.impl.lobby.seniority_awards.seniority_awards_vehicles_view.SeniorityAwardsVehiclesViewModel.setShopOnOpenState

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, value)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.seniority_awards.seniority_awards_vehicles_view.SeniorityAwardsVehiclesViewModel"
}

**Additional Topics:** Battle Modes and Scenarios, Equipment and Consumables, Store and Purchases, Vehicles

### gui.impl.lobby.seniority_awards.seniority_awards_vehicles_view.SeniorityAwardsVehiclesViewModel.setShowWelcomeScreen

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, value)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.seniority_awards.seniority_awards_vehicles_view.SeniorityAwardsVehiclesViewModel"
}

### gui.impl.lobby.seniority_awards.seniority_awards_vehicles_view.SeniorityAwardsVehiclesViewModel.setSpecialCurrencyCount

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, value)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.seniority_awards.seniority_awards_vehicles_view.SeniorityAwardsVehiclesViewModel"
}

**Additional Topics:** Battle Modes and Scenarios, Equipment and Consumables, Progression and Economy, Vehicles

### gui.impl.lobby.seniority_awards.seniority_awards_vehicles_view.SeniorityAwardsVehiclesViewModel.setVehicles

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, value)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.seniority_awards.seniority_awards_vehicles_view.SeniorityAwardsVehiclesViewModel"
}

**Additional Topics:** Battle Modes and Scenarios, Equipment and Consumables, Vehicles

### gui.impl.lobby.seniority_awards.seniority_awards_vehicles_view.SeniorityAwardsVehiclesViewModel.setViewState

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, value)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.seniority_awards.seniority_awards_vehicles_view.SeniorityAwardsVehiclesViewModel"
}

**Additional Topics:** Battle Modes and Scenarios, Equipment and Consumables, Vehicles

### gui.impl.lobby.seniority_awards.seniority_awards_vehicles_view.SeniorityAwardsVehiclesViewModel.setYears

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, value)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.seniority_awards.seniority_awards_vehicles_view.SeniorityAwardsVehiclesViewModel"
}

**Additional Topics:** Battle Modes and Scenarios, Equipment and Consumables, Vehicles

### gui.impl.lobby.seniority_awards.seniority_awards_vehicles_view.TimeoutError

- Type: class
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "attribute_count": 2, 
  "attribute_names": [], 
  "bases": [
    "soft_exception.SoftException"
  ]
}

**Additional Topics:** Equipment and Consumables, Timers and Scheduling, Vehicles

### gui.impl.lobby.seniority_awards.seniority_awards_vehicles_view.Vehicle

- Type: class
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "attribute_count": 351, 
  "attribute_names": [
    "CAN_SELL_STATES", 
    "GROUP_STATES", 
    "TRADE_OFF_NOT_READY_STATES", 
    "VEHICLE_STATE", 
    "VEHICLE_STATE_LEVEL", 
    "_Vehicle__calcMinMaxRentDuration", 
    "_Vehicle__calcSellPrice", 
    "_Vehicle__createModules", 
    "_Vehicle__customState", 
    "_Vehicle__customizationService", 
    "_Vehicle__getCrewSkills", 
    "_Vehicle__getCustomOutfitComponent", 
    "_Vehicle__getEmptyOutfitComponent", 
    "_Vehicle__getOutfit", 
    "_Vehicle__getRentableState", 
    "_Vehicle__getStateLevel", 
    "_Vehicle__hasModulesToSelect", 
    "_Vehicle__initAnchors", 
    "_Vehicle__postProgressionCtrl", 
    "_Vehicle__prbDispatcher", 
    "_bonuses", 
    "_buildCrew", 
    "_calcDefaultSellPrice", 
    "_calcSellPrice", 
    "_chassis", 
    "_clanLock", 
    "_compare", 
    "_crew", 
    "_crewIndices", 
    "_dailyXPFactor", 
    "_engine", 
    "_equipment", 
    "_extraSettings", 
    "_fuelTank", 
    "_getDescriptor", 
    "_getShortInfo", 
    "_groupIDs", 
    "_gun", 
    "_hasModulesToSelect", 
    "_hasNationGroup", 
    "_health", 
    "_invData", 
    "_inventoryID", 
    "_isDisabledForBuy", 
    "_isElite", 
    "_isFullyElite", 
    "_isInfiniteRotationGroup", 
    "_isRotationGroupLocked", 
    "_isSelected", 
    "_isUnique", 
    "_lastCrew", 
    "_lock", 
    "_maxRentDuration", 
    "_mayPurchase", 
    "_minRentDuration", 
    "_outfitComponents", 
    "_parseCompDescr", 
    "_parserOptDevs", 
    "_personalDiscountPrice", 
    "_postProgression", 
    "_proxy", 
    "_radio", 
    "_rentPackages", 
    "_rentPackagesInfo", 
    "_repairCost", 
    "_restorePrice", 
    "_rotationBattlesLeft", 
    "_rotationGroupNum", 
    "_searchableUserName", 
    "_settings", 
    "_slotsAnchors", 
    "_slotsAnchorsById", 
    "_sortByType", 
    "_turret", 
    "_unlockedBy", 
    "_wotPlusCtrl", 
    "_xp", 
    "activeInNationGroup", 
    "ammoMaxSize", 
    "ammoMinSize", 
    "battleAbilities", 
    "battleBoosters", 
    "bonuses", 
    "buyPrices", 
    "calcCrewBonuses", 
    "canNotBeSold", 
    "canSell", 
    "canTradeIn", 
    "canTradeOff", 
    "chassis", 
    "checkUndamagedState", 
    "clanLock", 
    "clearCustomState", 
    "clearPostProgression", 
    "compactDescr", 
    "consumables", 
    "copyCrew", 
    "createAppliedOutfits", 
    "crew", 
    "crewIndices", 
    "currentSeasonRent", 
    "dailyXPFactor", 
    "discountPercentage", 
    "engine", 
    "eventsCache", 
    "fuelTank", 
    "fullDescription", 
    "getAllNationGroupVehs", 
    "getAnchorBySlotId", 
    "getAnchors", 
    "getAnyOutfitSeason", 
    "getAutoUnlockedItems", 
    "getAutoUnlockedItemsMap", 
    "getBonusCamo", 
    "getBuiltInEquipmentIDs", 
    "getC11nItemNoveltyCounter", 
    "getC11nItemsNoveltyCounter", 
    "getCrewBySkillLevels", 
    "getCrewWithSkills", 
    "getCrewWithoutAllSkills", 
    "getCrewWithoutSelectedSkills", 
    "getCrystalsEarnedInfo", 
    "getCustomState", 
    "getDisclaimerTag", 
    "getDisclaimerUrl", 
    "getEliteStatusProgress", 
    "getExtraIconInfo", 
    "getGUIEmblemID", 
    "getMechanics", 
    "getNewC11nItems", 
    "getOutfit", 
    "getOutfitComponent", 
    "getPerfectCrew", 
    "getPersonalDiscountPrice", 
    "getRentPackage", 
    "getRentPackageActionPrc", 
    "getRentPackagesInfo", 
    "getShopIcon", 
    "getSimilarCrew", 
    "getState", 
    "getTankmanBySlotIdx", 
    "getTankmanIDBySlotIdx", 
    "getUnlockDescrByIntCD", 
    "getUnlocksDescr", 
    "getUnlocksDescrs", 
    "getVehicleMechanicItems", 
    "groupIDs", 
    "gun", 
    "hasBattleTurrets", 
    "hasBonusCamo", 
    "hasConsumables", 
    "hasCrew", 
    "hasDisclaimer", 
    "hasLimitedRestore", 
    "hasLockMode", 
    "hasModulesToSelect", 
    "hasNationGroup", 
    "hasOptionalDevices", 
    "hasOutfit", 
    "hasOutfitWithItems", 
    "hasRentPackages", 
    "hasRestoreCooldown", 
    "hasShells", 
    "hasStyle", 
    "hasTurrets", 
    "health", 
    "icon", 
    "iconContour", 
    "iconSmall", 
    "iconUnique", 
    "iconUniqueLight", 
    "ignoreRoleIncompatibility", 
    "igrCtrl", 
    "initCrew", 
    "installPostProgression", 
    "installPostProgressionItem", 
    "invID", 
    "isAlive", 
    "isAmmoCanSwitch", 
    "isAmmoEmpty", 
    "isAmmoFull", 
    "isAmmoFullInSetups", 
    "isAmmoNotFullInSetups", 
    "isAutoBattleBoosterEquip", 
    "isAutoEquip", 
    "isAutoEquipFull", 
    "isAutoLoad", 
    "isAutoLoadFull", 
    "isAutoRentStyle", 
    "isAutoRepair", 
    "isAutoReturn", 
    "isAwaitingBattle", 
    "isBroken", 
    "isCollectible", 
    "isCrewFull", 
    "isCrewFullyTrained", 
    "isCrewHidden", 
    "isCrewLocked", 
    "isCustomStateSet", 
    "isCustomizationEnabled", 
    "isDisabled", 
    "isDisabledForBuy", 
    "isDisabledInPremIGR", 
    "isDisabledInRoaming", 
    "isEarnCrystals", 
    "isElite", 
    "isEpicActionVehicle", 
    "isEquipmentLocked", 
    "isEvent", 
    "isExcludedFromSandbox", 
    "isExternalRent", 
    "isFavorite", 
    "isForbiddenToBattle", 
    "isFreeExchange", 
    "isFreeXpReserve", 
    "isFullyElite", 
    "isGroupReady", 
    "isInBattle", 
    "isInPrebattle", 
    "isInUnit", 
    "isInfiniteRotationGroup", 
    "isLocked", 
    "isModeHidden", 
    "isNationChangeAvailable", 
    "isObserver", 
    "isOnlyForBattleRoyaleBattles", 
    "isOnlyForClanWarsBattles", 
    "isOnlyForComp7Battles", 
    "isOnlyForEpicBattles", 
    "isOnlyForEventBattles", 
    "isOnlyForMapsTrainingBattles", 
    "isOptionalDevicesLocked", 
    "isOutfitLocked", 
    "isPostProgressionActive", 
    "isPostProgressionExists", 
    "isPremium", 
    "isPremiumIGR", 
    "isPreviewAllowed", 
    "isProgressionDecalsOnly", 
    "isPurchased", 
    "isReadyToFight", 
    "isReadyToPrebattle", 
    "isReadyToTradeOff", 
    "isRecentlyRestored", 
    "isRentAvailable", 
    "isRentPromotion", 
    "isRentable", 
    "isRented", 
    "isRestoreAvailable", 
    "isRestorePossible", 
    "isRoleSlotActive", 
    "isRoleSlotExists", 
    "isRotationApplied", 
    "isRotationGroupLocked", 
    "isScout", 
    "isSeasonRent", 
    "isSecret", 
    "isSelected", 
    "isSetupSwitchActive", 
    "isSpecial", 
    "isStorageHidden", 
    "isTelecom", 
    "isTelecomDealOver", 
    "isTelecomRent", 
    "isTrackWithinTrack", 
    "isTradeInAvailable", 
    "isTradeOffAvailable", 
    "isUnique", 
    "isUnrecoverable", 
    "isUnsuitableToQueue", 
    "isWheeledTech", 
    "isWotPlus", 
    "isXPToTman", 
    "itemsCache", 
    "lastCrew", 
    "level", 
    "lobbyContext", 
    "lock", 
    "longDescriptionSpecial", 
    "longUserName", 
    "maxRentDuration", 
    "mayPurchase", 
    "mayRent", 
    "mayRestore", 
    "mayRestoreWithExchange", 
    "minRentDuration", 
    "minRentPrice", 
    "miscAttrs", 
    "modelState", 
    "modules", 
    "name", 
    "optDevices", 
    "outfits", 
    "postProgression", 
    "postProgressionAvailability", 
    "radio", 
    "removeOutfitForSeason", 
    "rentCompensation", 
    "rentExpiryState", 
    "rentExpiryTime"
  ], 
  "bases": [
    "gui.shared.gui_items.fitting_item.FittingItem"
  ]
}

**Additional Topics:** Equipment and Consumables, Vehicles

### gui.impl.lobby.seniority_awards.seniority_awards_vehicles_view.Vehicle.VEHICLE_STATE

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.seniority_awards.seniority_awards_vehicles_view.Vehicle"
}

**Additional Topics:** Equipment and Consumables, Vehicles

### gui.impl.lobby.seniority_awards.seniority_awards_vehicles_view.Vehicle.VEHICLE_STATE_LEVEL

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.seniority_awards.seniority_awards_vehicles_view.Vehicle"
}

**Additional Topics:** Equipment and Consumables, Vehicles

### gui.impl.lobby.seniority_awards.seniority_awards_vehicles_view.Vehicle._Vehicle__calcMinMaxRentDuration

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.seniority_awards.seniority_awards_vehicles_view.Vehicle"
}

**Additional Topics:** Equipment and Consumables, Vehicles

### gui.impl.lobby.seniority_awards.seniority_awards_vehicles_view.Vehicle._Vehicle__calcSellPrice

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, proxy, price)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.seniority_awards.seniority_awards_vehicles_view.Vehicle"
}

**Additional Topics:** Equipment and Consumables, Vehicles

### gui.impl.lobby.seniority_awards.seniority_awards_vehicles_view.Vehicle._Vehicle__createModules

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, vehDescr)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.seniority_awards.seniority_awards_vehicles_view.Vehicle"
}

**Additional Topics:** Equipment and Consumables, Vehicles

### gui.impl.lobby.seniority_awards.seniority_awards_vehicles_view.Vehicle._Vehicle__getCrewSkills

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.seniority_awards.seniority_awards_vehicles_view.Vehicle"
}

**Additional Topics:** Crew and Skills, Equipment and Consumables, Vehicles

### gui.impl.lobby.seniority_awards.seniority_awards_vehicles_view.Vehicle._Vehicle__getCustomOutfitComponent

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, proxy, season)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.seniority_awards.seniority_awards_vehicles_view.Vehicle"
}

### gui.impl.lobby.seniority_awards.seniority_awards_vehicles_view.Vehicle._Vehicle__getEmptyOutfitComponent

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.seniority_awards.seniority_awards_vehicles_view.Vehicle"
}

### gui.impl.lobby.seniority_awards.seniority_awards_vehicles_view.Vehicle._Vehicle__getOutfit

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, component, vehicleCD)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.seniority_awards.seniority_awards_vehicles_view.Vehicle"
}

**Additional Topics:** Equipment and Consumables, Vehicles

### gui.impl.lobby.seniority_awards.seniority_awards_vehicles_view.Vehicle._Vehicle__getRentableState

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, state, isCurrentPlayer)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.seniority_awards.seniority_awards_vehicles_view.Vehicle"
}

**Additional Topics:** Equipment and Consumables, Vehicles

### gui.impl.lobby.seniority_awards.seniority_awards_vehicles_view.Vehicle._Vehicle__hasModulesToSelect

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.seniority_awards.seniority_awards_vehicles_view.Vehicle"
}

**Additional Topics:** Equipment and Consumables, Vehicles

### gui.impl.lobby.seniority_awards.seniority_awards_vehicles_view.Vehicle._Vehicle__initAnchors

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.seniority_awards.seniority_awards_vehicles_view.Vehicle"
}

**Additional Topics:** Equipment and Consumables, Vehicles

### gui.impl.lobby.seniority_awards.seniority_awards_vehicles_view.Vehicle._Vehicle__prbDispatcher

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.impl.lobby.seniority_awards.seniority_awards_vehicles_view.Vehicle"
}

**Additional Topics:** Equipment and Consumables, Vehicles

### gui.impl.lobby.seniority_awards.seniority_awards_vehicles_view.Vehicle._buildCrew

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, crew, proxy, fromBattle)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.seniority_awards.seniority_awards_vehicles_view.Vehicle"
}

**Additional Topics:** Crew and Skills, Equipment and Consumables, Vehicles

### gui.impl.lobby.seniority_awards.seniority_awards_vehicles_view.Vehicle._calcDefaultSellPrice

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, proxy)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.seniority_awards.seniority_awards_vehicles_view.Vehicle"
}

**Additional Topics:** Equipment and Consumables, Vehicles

### gui.impl.lobby.seniority_awards.seniority_awards_vehicles_view.Vehicle._calcSellPrice

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, proxy)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.seniority_awards.seniority_awards_vehicles_view.Vehicle"
}

**Additional Topics:** Equipment and Consumables, Vehicles

### gui.impl.lobby.seniority_awards.seniority_awards_vehicles_view.Vehicle._compare

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, other)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.seniority_awards.seniority_awards_vehicles_view.Vehicle"
}

**Additional Topics:** Equipment and Consumables, Vehicles

### gui.impl.lobby.seniority_awards.seniority_awards_vehicles_view.Vehicle._getDescriptor

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.seniority_awards.seniority_awards_vehicles_view.Vehicle"
}

**Additional Topics:** Equipment and Consumables, Python API and Object Model, Vehicles, XML and Game Configuration

### gui.impl.lobby.seniority_awards.seniority_awards_vehicles_view.Vehicle._getShortInfo

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.seniority_awards.seniority_awards_vehicles_view.Vehicle"
}

**Additional Topics:** Equipment and Consumables, Vehicles

### gui.impl.lobby.seniority_awards.seniority_awards_vehicles_view.Vehicle._mayPurchase

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, price, money)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.seniority_awards.seniority_awards_vehicles_view.Vehicle"
}

**Additional Topics:** Equipment and Consumables, Store and Purchases, Vehicles

### gui.impl.lobby.seniority_awards.seniority_awards_vehicles_view.Vehicle._parseCompDescr

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, compactDescr)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.seniority_awards.seniority_awards_vehicles_view.Vehicle"
}

**Additional Topics:** Equipment and Consumables, Vehicles

### gui.impl.lobby.seniority_awards.seniority_awards_vehicles_view.Vehicle._parserOptDevs

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (cls, layoutList, proxy)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.seniority_awards.seniority_awards_vehicles_view.Vehicle"
}

**Additional Topics:** Equipment and Consumables, Vehicles

### gui.impl.lobby.seniority_awards.seniority_awards_vehicles_view.Vehicle._sortByType

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, other)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.seniority_awards.seniority_awards_vehicles_view.Vehicle"
}

**Additional Topics:** Equipment and Consumables, Vehicles

### gui.impl.lobby.seniority_awards.seniority_awards_vehicles_view.Vehicle.ammoMaxSize

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.impl.lobby.seniority_awards.seniority_awards_vehicles_view.Vehicle"
}

**Additional Topics:** Equipment and Consumables, Vehicles

### gui.impl.lobby.seniority_awards.seniority_awards_vehicles_view.Vehicle.ammoMinSize

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.impl.lobby.seniority_awards.seniority_awards_vehicles_view.Vehicle"
}

**Additional Topics:** Equipment and Consumables, Vehicles

### gui.impl.lobby.seniority_awards.seniority_awards_vehicles_view.Vehicle.battleAbilities

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.impl.lobby.seniority_awards.seniority_awards_vehicles_view.Vehicle"
}

**Additional Topics:** Battle Logic, Equipment and Consumables, Vehicles

### gui.impl.lobby.seniority_awards.seniority_awards_vehicles_view.Vehicle.battleBoosters

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.impl.lobby.seniority_awards.seniority_awards_vehicles_view.Vehicle"
}

**Additional Topics:** Equipment and Consumables

### gui.impl.lobby.seniority_awards.seniority_awards_vehicles_view.Vehicle.bonuses

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.impl.lobby.seniority_awards.seniority_awards_vehicles_view.Vehicle"
}

**Additional Topics:** Equipment and Consumables, Vehicles

### gui.impl.lobby.seniority_awards.seniority_awards_vehicles_view.Vehicle.buyPrices

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.impl.lobby.seniority_awards.seniority_awards_vehicles_view.Vehicle"
}

**Additional Topics:** Equipment and Consumables, Vehicles

### gui.impl.lobby.seniority_awards.seniority_awards_vehicles_view.Vehicle.canNotBeSold

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.impl.lobby.seniority_awards.seniority_awards_vehicles_view.Vehicle"
}

**Additional Topics:** Equipment and Consumables, Vehicles

### gui.impl.lobby.seniority_awards.seniority_awards_vehicles_view.Vehicle.canSell

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.impl.lobby.seniority_awards.seniority_awards_vehicles_view.Vehicle"
}

**Additional Topics:** Equipment and Consumables, Vehicles

### gui.impl.lobby.seniority_awards.seniority_awards_vehicles_view.Vehicle.canTradeIn

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.impl.lobby.seniority_awards.seniority_awards_vehicles_view.Vehicle"
}

**Additional Topics:** Equipment and Consumables, Vehicles

### gui.impl.lobby.seniority_awards.seniority_awards_vehicles_view.Vehicle.canTradeOff

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.impl.lobby.seniority_awards.seniority_awards_vehicles_view.Vehicle"
}

**Additional Topics:** Equipment and Consumables, Vehicles

### gui.impl.lobby.seniority_awards.seniority_awards_vehicles_view.Vehicle.chassis

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": true, 
  "owner_class": "gui.impl.lobby.seniority_awards.seniority_awards_vehicles_view.Vehicle"
}

**Additional Topics:** Equipment and Consumables, Vehicles, Vehicle Physics and Movement

### gui.impl.lobby.seniority_awards.seniority_awards_vehicles_view.Vehicle.checkUndamagedState

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.seniority_awards.seniority_awards_vehicles_view.Vehicle"
}

**Additional Topics:** Damage and Destruction, Equipment and Consumables, Vehicles

### gui.impl.lobby.seniority_awards.seniority_awards_vehicles_view.Vehicle.clanLock

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.impl.lobby.seniority_awards.seniority_awards_vehicles_view.Vehicle"
}

**Additional Topics:** Clans and Team Play, Equipment and Consumables, Vehicles

### gui.impl.lobby.seniority_awards.seniority_awards_vehicles_view.Vehicle.clearCustomState

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.seniority_awards.seniority_awards_vehicles_view.Vehicle"
}

**Additional Topics:** Equipment and Consumables, Vehicles

### gui.impl.lobby.seniority_awards.seniority_awards_vehicles_view.Vehicle.clearPostProgression

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.seniority_awards.seniority_awards_vehicles_view.Vehicle"
}

**Additional Topics:** Equipment and Consumables, Progression and Economy, Vehicles

### gui.impl.lobby.seniority_awards.seniority_awards_vehicles_view.Vehicle.compactDescr

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.impl.lobby.seniority_awards.seniority_awards_vehicles_view.Vehicle"
}

**Additional Topics:** Equipment and Consumables, Vehicles

### gui.impl.lobby.seniority_awards.seniority_awards_vehicles_view.Vehicle.consumables

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.impl.lobby.seniority_awards.seniority_awards_vehicles_view.Vehicle"
}

**Additional Topics:** Equipment and Consumables, Vehicles

### gui.impl.lobby.seniority_awards.seniority_awards_vehicles_view.Vehicle.copyCrew

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, otherVehicle)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.seniority_awards.seniority_awards_vehicles_view.Vehicle"
}

**Additional Topics:** Crew and Skills, Equipment and Consumables, Vehicles

### gui.impl.lobby.seniority_awards.seniority_awards_vehicles_view.Vehicle.createAppliedOutfits

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, proxy)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.seniority_awards.seniority_awards_vehicles_view.Vehicle"
}

**Additional Topics:** Equipment and Consumables, Vehicles

### gui.impl.lobby.seniority_awards.seniority_awards_vehicles_view.Vehicle.crew

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": true, 
  "owner_class": "gui.impl.lobby.seniority_awards.seniority_awards_vehicles_view.Vehicle"
}

**Additional Topics:** Crew and Skills, Equipment and Consumables, Vehicles

### gui.impl.lobby.seniority_awards.seniority_awards_vehicles_view.Vehicle.crewIndices

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.impl.lobby.seniority_awards.seniority_awards_vehicles_view.Vehicle"
}

**Additional Topics:** Crew and Skills, Equipment and Consumables, Vehicles

### gui.impl.lobby.seniority_awards.seniority_awards_vehicles_view.Vehicle.currentSeasonRent

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.impl.lobby.seniority_awards.seniority_awards_vehicles_view.Vehicle"
}

**Additional Topics:** Equipment and Consumables, Vehicles

### gui.impl.lobby.seniority_awards.seniority_awards_vehicles_view.Vehicle.dailyXPFactor

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": true, 
  "owner_class": "gui.impl.lobby.seniority_awards.seniority_awards_vehicles_view.Vehicle"
}

**Additional Topics:** Equipment and Consumables, Vehicles

### gui.impl.lobby.seniority_awards.seniority_awards_vehicles_view.Vehicle.discountPercentage

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.impl.lobby.seniority_awards.seniority_awards_vehicles_view.Vehicle"
}

**Additional Topics:** Equipment and Consumables, Vehicles

### gui.impl.lobby.seniority_awards.seniority_awards_vehicles_view.Vehicle.engine

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": true, 
  "owner_class": "gui.impl.lobby.seniority_awards.seniority_awards_vehicles_view.Vehicle"
}

**Additional Topics:** Equipment and Consumables, Vehicles

### gui.impl.lobby.seniority_awards.seniority_awards_vehicles_view.Vehicle.fuelTank

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": true, 
  "owner_class": "gui.impl.lobby.seniority_awards.seniority_awards_vehicles_view.Vehicle"
}

**Additional Topics:** Vehicles, Equipment and Consumables

### gui.impl.lobby.seniority_awards.seniority_awards_vehicles_view.Vehicle.fullDescription

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.impl.lobby.seniority_awards.seniority_awards_vehicles_view.Vehicle"
}

**Additional Topics:** Equipment and Consumables, Vehicles

### gui.impl.lobby.seniority_awards.seniority_awards_vehicles_view.Vehicle.getAllNationGroupVehs

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, proxy)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.seniority_awards.seniority_awards_vehicles_view.Vehicle"
}

**Additional Topics:** Equipment and Consumables, Vehicles

### gui.impl.lobby.seniority_awards.seniority_awards_vehicles_view.Vehicle.getAnchorBySlotId

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, slotType, areaId, regionIdx)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.seniority_awards.seniority_awards_vehicles_view.Vehicle"
}

**Additional Topics:** Equipment and Consumables, Vehicles

### gui.impl.lobby.seniority_awards.seniority_awards_vehicles_view.Vehicle.getAnchors

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, slotType, areaId)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.seniority_awards.seniority_awards_vehicles_view.Vehicle"
}

**Additional Topics:** Equipment and Consumables, Vehicles

### gui.impl.lobby.seniority_awards.seniority_awards_vehicles_view.Vehicle.getAnyOutfitSeason

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.seniority_awards.seniority_awards_vehicles_view.Vehicle"
}

**Additional Topics:** Equipment and Consumables, Vehicles

### gui.impl.lobby.seniority_awards.seniority_awards_vehicles_view.Vehicle.getAutoUnlockedItems

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.seniority_awards.seniority_awards_vehicles_view.Vehicle"
}

**Additional Topics:** Equipment and Consumables, Vehicles

### gui.impl.lobby.seniority_awards.seniority_awards_vehicles_view.Vehicle.getAutoUnlockedItemsMap

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.seniority_awards.seniority_awards_vehicles_view.Vehicle"
}

**Additional Topics:** Equipment and Consumables, Vehicles

### gui.impl.lobby.seniority_awards.seniority_awards_vehicles_view.Vehicle.getBuiltInEquipmentIDs

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.seniority_awards.seniority_awards_vehicles_view.Vehicle"
}

**Additional Topics:** Equipment and Consumables, Vehicles

### gui.impl.lobby.seniority_awards.seniority_awards_vehicles_view.Vehicle.getC11nItemNoveltyCounter

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, proxy, item)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.seniority_awards.seniority_awards_vehicles_view.Vehicle"
}

**Additional Topics:** Statistics and Analytics, Equipment and Consumables, Vehicles

### gui.impl.lobby.seniority_awards.seniority_awards_vehicles_view.Vehicle.getC11nItemsNoveltyCounter

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.seniority_awards.seniority_awards_vehicles_view.Vehicle"
}

**Additional Topics:** Statistics and Analytics, Equipment and Consumables, Vehicles

### gui.impl.lobby.seniority_awards.seniority_awards_vehicles_view.Vehicle.getCrewWithSkills

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, skillNames)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.seniority_awards.seniority_awards_vehicles_view.Vehicle"
}

**Additional Topics:** Crew and Skills, Equipment and Consumables, Vehicles

### gui.impl.lobby.seniority_awards.seniority_awards_vehicles_view.Vehicle.getCrewWithoutAllSkills

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.seniority_awards.seniority_awards_vehicles_view.Vehicle"
}

**Additional Topics:** Crew and Skills, Equipment and Consumables, Vehicles

### gui.impl.lobby.seniority_awards.seniority_awards_vehicles_view.Vehicle.getCrewWithoutSelectedSkills

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.seniority_awards.seniority_awards_vehicles_view.Vehicle"
}

**Additional Topics:** Crew and Skills, Equipment and Consumables, Vehicles

### gui.impl.lobby.seniority_awards.seniority_awards_vehicles_view.Vehicle.getCrystalsEarnedInfo

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.seniority_awards.seniority_awards_vehicles_view.Vehicle"
}

**Additional Topics:** Equipment and Consumables, Vehicles

### gui.impl.lobby.seniority_awards.seniority_awards_vehicles_view.Vehicle.getCustomState

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.seniority_awards.seniority_awards_vehicles_view.Vehicle"
}

**Additional Topics:** Equipment and Consumables, Vehicles

### gui.impl.lobby.seniority_awards.seniority_awards_vehicles_view.Vehicle.getDisclaimerTag

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.seniority_awards.seniority_awards_vehicles_view.Vehicle"
}

**Additional Topics:** Equipment and Consumables, Vehicles

### gui.impl.lobby.seniority_awards.seniority_awards_vehicles_view.Vehicle.getDisclaimerUrl

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.seniority_awards.seniority_awards_vehicles_view.Vehicle"
}

**Additional Topics:** Equipment and Consumables, Vehicles

### gui.impl.lobby.seniority_awards.seniority_awards_vehicles_view.Vehicle.getEliteStatusProgress

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.seniority_awards.seniority_awards_vehicles_view.Vehicle"
}

**Additional Topics:** Equipment and Consumables, Vehicles

### gui.impl.lobby.seniority_awards.seniority_awards_vehicles_view.Vehicle.getExtraIconInfo

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.seniority_awards.seniority_awards_vehicles_view.Vehicle"
}

**Additional Topics:** Equipment and Consumables, Localization and Text, Vehicles

### gui.impl.lobby.seniority_awards.seniority_awards_vehicles_view.Vehicle.getGUIEmblemID

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.seniority_awards.seniority_awards_vehicles_view.Vehicle"
}

**Additional Topics:** Equipment and Consumables, Vehicles

### gui.impl.lobby.seniority_awards.seniority_awards_vehicles_view.Vehicle.getMechanics

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.seniority_awards.seniority_awards_vehicles_view.Vehicle"
}

**Additional Topics:** Equipment and Consumables, Vehicles

### gui.impl.lobby.seniority_awards.seniority_awards_vehicles_view.Vehicle.getNewC11nItems

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, proxy)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.seniority_awards.seniority_awards_vehicles_view.Vehicle"
}

**Additional Topics:** Equipment and Consumables, Vehicles

### gui.impl.lobby.seniority_awards.seniority_awards_vehicles_view.Vehicle.getOutfitComponent

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, season)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.seniority_awards.seniority_awards_vehicles_view.Vehicle"
}

### gui.impl.lobby.seniority_awards.seniority_awards_vehicles_view.Vehicle.getPerfectCrew

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.seniority_awards.seniority_awards_vehicles_view.Vehicle"
}

**Additional Topics:** Crew and Skills, Equipment and Consumables, Vehicles

### gui.impl.lobby.seniority_awards.seniority_awards_vehicles_view.Vehicle.getPersonalDiscountPrice

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.seniority_awards.seniority_awards_vehicles_view.Vehicle"
}

**Additional Topics:** Equipment and Consumables, Vehicles

### gui.impl.lobby.seniority_awards.seniority_awards_vehicles_view.Vehicle.getRentPackage

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.seniority_awards.seniority_awards_vehicles_view.Vehicle"
}

**Additional Topics:** Equipment and Consumables, File System and Packages, Resources and Configuration, Vehicles

### gui.impl.lobby.seniority_awards.seniority_awards_vehicles_view.Vehicle.getRentPackagesInfo

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.impl.lobby.seniority_awards.seniority_awards_vehicles_view.Vehicle"
}

**Additional Topics:** Equipment and Consumables, File System and Packages, Resources and Configuration, Vehicles

### gui.impl.lobby.seniority_awards.seniority_awards_vehicles_view.Vehicle.getShopIcon

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.seniority_awards.seniority_awards_vehicles_view.Vehicle"
}

**Additional Topics:** Equipment and Consumables, Store and Purchases, Vehicles

### gui.impl.lobby.seniority_awards.seniority_awards_vehicles_view.Vehicle.getSimilarCrew

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.seniority_awards.seniority_awards_vehicles_view.Vehicle"
}

**Additional Topics:** Crew and Skills, Equipment and Consumables, Vehicles

### gui.impl.lobby.seniority_awards.seniority_awards_vehicles_view.Vehicle.getState

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.seniority_awards.seniority_awards_vehicles_view.Vehicle"
}

**Additional Topics:** Equipment and Consumables, Vehicles

### gui.impl.lobby.seniority_awards.seniority_awards_vehicles_view.Vehicle.getTankmanBySlotIdx

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, slotIdx)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.seniority_awards.seniority_awards_vehicles_view.Vehicle"
}

**Additional Topics:** Vehicles, Equipment and Consumables

### gui.impl.lobby.seniority_awards.seniority_awards_vehicles_view.Vehicle.getTankmanIDBySlotIdx

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, slotIdx)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.seniority_awards.seniority_awards_vehicles_view.Vehicle"
}

**Additional Topics:** Vehicles, Equipment and Consumables

### gui.impl.lobby.seniority_awards.seniority_awards_vehicles_view.Vehicle.getUnlockDescrByIntCD

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, intCD)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.seniority_awards.seniority_awards_vehicles_view.Vehicle"
}

**Additional Topics:** Equipment and Consumables, Vehicles

### gui.impl.lobby.seniority_awards.seniority_awards_vehicles_view.Vehicle.getUnlocksDescr

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, unlockIdx)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.seniority_awards.seniority_awards_vehicles_view.Vehicle"
}

**Additional Topics:** Equipment and Consumables, Vehicles

### gui.impl.lobby.seniority_awards.seniority_awards_vehicles_view.Vehicle.getUnlocksDescrs

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.seniority_awards.seniority_awards_vehicles_view.Vehicle"
}

**Additional Topics:** Equipment and Consumables, Vehicles

### gui.impl.lobby.seniority_awards.seniority_awards_vehicles_view.Vehicle.getVehicleMechanicItems

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.seniority_awards.seniority_awards_vehicles_view.Vehicle"
}

**Additional Topics:** Equipment and Consumables, Vehicles

### gui.impl.lobby.seniority_awards.seniority_awards_vehicles_view.Vehicle.groupIDs

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.impl.lobby.seniority_awards.seniority_awards_vehicles_view.Vehicle"
}

**Additional Topics:** Equipment and Consumables, Vehicles

### gui.impl.lobby.seniority_awards.seniority_awards_vehicles_view.Vehicle.gun

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": true, 
  "owner_class": "gui.impl.lobby.seniority_awards.seniority_awards_vehicles_view.Vehicle"
}

**Additional Topics:** Equipment and Consumables, Turrets and Guns, Vehicles

### gui.impl.lobby.seniority_awards.seniority_awards_vehicles_view.Vehicle.hasBattleTurrets

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.impl.lobby.seniority_awards.seniority_awards_vehicles_view.Vehicle"
}

**Additional Topics:** Battle Logic, Equipment and Consumables, Turrets and Guns, Vehicles

### gui.impl.lobby.seniority_awards.seniority_awards_vehicles_view.Vehicle.hasBonusCamo

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.seniority_awards.seniority_awards_vehicles_view.Vehicle"
}

**Additional Topics:** Vehicle Customization, Equipment and Consumables, Vehicles

### gui.impl.lobby.seniority_awards.seniority_awards_vehicles_view.Vehicle.hasConsumables

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.impl.lobby.seniority_awards.seniority_awards_vehicles_view.Vehicle"
}

**Additional Topics:** Equipment and Consumables, Vehicles

### gui.impl.lobby.seniority_awards.seniority_awards_vehicles_view.Vehicle.hasCrew

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.impl.lobby.seniority_awards.seniority_awards_vehicles_view.Vehicle"
}

**Additional Topics:** Crew and Skills, Equipment and Consumables, Vehicles

### gui.impl.lobby.seniority_awards.seniority_awards_vehicles_view.Vehicle.hasDisclaimer

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.seniority_awards.seniority_awards_vehicles_view.Vehicle"
}

**Additional Topics:** Equipment and Consumables, Vehicles

### gui.impl.lobby.seniority_awards.seniority_awards_vehicles_view.Vehicle.hasLimitedRestore

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.seniority_awards.seniority_awards_vehicles_view.Vehicle"
}

**Additional Topics:** Equipment and Consumables, Store and Purchases, Vehicles

### gui.impl.lobby.seniority_awards.seniority_awards_vehicles_view.Vehicle.hasLockMode

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.seniority_awards.seniority_awards_vehicles_view.Vehicle"
}

**Additional Topics:** Battle Modes and Scenarios, Equipment and Consumables, Vehicles

### gui.impl.lobby.seniority_awards.seniority_awards_vehicles_view.Vehicle.hasModulesToSelect

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.impl.lobby.seniority_awards.seniority_awards_vehicles_view.Vehicle"
}

**Additional Topics:** Equipment and Consumables, Vehicles

### gui.impl.lobby.seniority_awards.seniority_awards_vehicles_view.Vehicle.hasNationGroup

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.impl.lobby.seniority_awards.seniority_awards_vehicles_view.Vehicle"
}

**Additional Topics:** Equipment and Consumables, Vehicles

### gui.impl.lobby.seniority_awards.seniority_awards_vehicles_view.Vehicle.hasOptionalDevices

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.impl.lobby.seniority_awards.seniority_awards_vehicles_view.Vehicle"
}

**Additional Topics:** Equipment and Consumables

### gui.impl.lobby.seniority_awards.seniority_awards_vehicles_view.Vehicle.hasOutfit

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, season)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.seniority_awards.seniority_awards_vehicles_view.Vehicle"
}

**Additional Topics:** Equipment and Consumables, Vehicles

### gui.impl.lobby.seniority_awards.seniority_awards_vehicles_view.Vehicle.hasOutfitWithItems

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, season)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.seniority_awards.seniority_awards_vehicles_view.Vehicle"
}

**Additional Topics:** Equipment and Consumables, Vehicles

### gui.impl.lobby.seniority_awards.seniority_awards_vehicles_view.Vehicle.hasRentPackages

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.impl.lobby.seniority_awards.seniority_awards_vehicles_view.Vehicle"
}

**Additional Topics:** Equipment and Consumables, File System and Packages, Resources and Configuration, Vehicles

### gui.impl.lobby.seniority_awards.seniority_awards_vehicles_view.Vehicle.hasRestoreCooldown

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.seniority_awards.seniority_awards_vehicles_view.Vehicle"
}

**Additional Topics:** Equipment and Consumables, Store and Purchases, Vehicles

### gui.impl.lobby.seniority_awards.seniority_awards_vehicles_view.Vehicle.hasShells

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.impl.lobby.seniority_awards.seniority_awards_vehicles_view.Vehicle"
}

**Additional Topics:** Ballistics and Shells, Equipment and Consumables, Vehicles

### gui.impl.lobby.seniority_awards.seniority_awards_vehicles_view.Vehicle.hasStyle

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.seniority_awards.seniority_awards_vehicles_view.Vehicle"
}

**Additional Topics:** Vehicle Customization, Equipment and Consumables, Vehicles

### gui.impl.lobby.seniority_awards.seniority_awards_vehicles_view.Vehicle.hasTurrets

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.impl.lobby.seniority_awards.seniority_awards_vehicles_view.Vehicle"
}

**Additional Topics:** Equipment and Consumables, Turrets and Guns, Vehicles

### gui.impl.lobby.seniority_awards.seniority_awards_vehicles_view.Vehicle.health

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": true, 
  "owner_class": "gui.impl.lobby.seniority_awards.seniority_awards_vehicles_view.Vehicle"
}

**Additional Topics:** Damage and Destruction, Equipment and Consumables, Vehicles

### gui.impl.lobby.seniority_awards.seniority_awards_vehicles_view.Vehicle.iconContour

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.impl.lobby.seniority_awards.seniority_awards_vehicles_view.Vehicle"
}

**Additional Topics:** Equipment and Consumables, Vehicles

### gui.impl.lobby.seniority_awards.seniority_awards_vehicles_view.Vehicle.iconSmall

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.impl.lobby.seniority_awards.seniority_awards_vehicles_view.Vehicle"
}

**Additional Topics:** Equipment and Consumables, Vehicles

### gui.impl.lobby.seniority_awards.seniority_awards_vehicles_view.Vehicle.iconUnique

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.impl.lobby.seniority_awards.seniority_awards_vehicles_view.Vehicle"
}

**Additional Topics:** Equipment and Consumables, Vehicles

### gui.impl.lobby.seniority_awards.seniority_awards_vehicles_view.Vehicle.iconUniqueLight

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.impl.lobby.seniority_awards.seniority_awards_vehicles_view.Vehicle"
}

**Additional Topics:** Equipment and Consumables, Vehicles

### gui.impl.lobby.seniority_awards.seniority_awards_vehicles_view.Vehicle.ignoreRoleIncompatibility

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.impl.lobby.seniority_awards.seniority_awards_vehicles_view.Vehicle"
}

**Additional Topics:** Equipment and Consumables, Vehicles

### gui.impl.lobby.seniority_awards.seniority_awards_vehicles_view.Vehicle.initCrew

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.seniority_awards.seniority_awards_vehicles_view.Vehicle"
}

**Additional Topics:** Crew and Skills, Equipment and Consumables, Vehicles

### gui.impl.lobby.seniority_awards.seniority_awards_vehicles_view.Vehicle.installPostProgressionItem

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, postProgressionItem)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.seniority_awards.seniority_awards_vehicles_view.Vehicle"
}

**Additional Topics:** Equipment and Consumables, Progression and Economy, Vehicles

### gui.impl.lobby.seniority_awards.seniority_awards_vehicles_view.Vehicle.invID

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.impl.lobby.seniority_awards.seniority_awards_vehicles_view.Vehicle"
}

**Additional Topics:** Equipment and Consumables, Vehicles

### gui.impl.lobby.seniority_awards.seniority_awards_vehicles_view.Vehicle.isAlive

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.impl.lobby.seniority_awards.seniority_awards_vehicles_view.Vehicle"
}

**Additional Topics:** Equipment and Consumables, Vehicles

### gui.impl.lobby.seniority_awards.seniority_awards_vehicles_view.Vehicle.isAmmoCanSwitch

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.impl.lobby.seniority_awards.seniority_awards_vehicles_view.Vehicle"
}

**Additional Topics:** Equipment and Consumables, Vehicles

### gui.impl.lobby.seniority_awards.seniority_awards_vehicles_view.Vehicle.isAmmoEmpty

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.impl.lobby.seniority_awards.seniority_awards_vehicles_view.Vehicle"
}

**Additional Topics:** Equipment and Consumables, Vehicles

### gui.impl.lobby.seniority_awards.seniority_awards_vehicles_view.Vehicle.isAmmoFull

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.impl.lobby.seniority_awards.seniority_awards_vehicles_view.Vehicle"
}

**Additional Topics:** Equipment and Consumables, Vehicles

### gui.impl.lobby.seniority_awards.seniority_awards_vehicles_view.Vehicle.isAmmoFullInSetups

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.seniority_awards.seniority_awards_vehicles_view.Vehicle"
}

**Additional Topics:** Equipment and Consumables, Vehicles

### gui.impl.lobby.seniority_awards.seniority_awards_vehicles_view.Vehicle.isAmmoNotFullInSetups

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.impl.lobby.seniority_awards.seniority_awards_vehicles_view.Vehicle"
}

**Additional Topics:** Equipment and Consumables, Vehicles

### gui.impl.lobby.seniority_awards.seniority_awards_vehicles_view.Vehicle.isAutoBattleBoosterEquip

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.seniority_awards.seniority_awards_vehicles_view.Vehicle"
}

**Additional Topics:** Equipment and Consumables

### gui.impl.lobby.seniority_awards.seniority_awards_vehicles_view.Vehicle.isAutoEquip

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.impl.lobby.seniority_awards.seniority_awards_vehicles_view.Vehicle"
}

**Additional Topics:** Equipment and Consumables, Vehicles

### gui.impl.lobby.seniority_awards.seniority_awards_vehicles_view.Vehicle.isAutoEquipFull

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.seniority_awards.seniority_awards_vehicles_view.Vehicle"
}

**Additional Topics:** Equipment and Consumables, Vehicles

### gui.impl.lobby.seniority_awards.seniority_awards_vehicles_view.Vehicle.isAutoLoad

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.impl.lobby.seniority_awards.seniority_awards_vehicles_view.Vehicle"
}

**Additional Topics:** Equipment and Consumables, Vehicles

### gui.impl.lobby.seniority_awards.seniority_awards_vehicles_view.Vehicle.isAutoLoadFull

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.seniority_awards.seniority_awards_vehicles_view.Vehicle"
}

**Additional Topics:** Equipment and Consumables, Vehicles

### gui.impl.lobby.seniority_awards.seniority_awards_vehicles_view.Vehicle.isAutoRentStyle

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.impl.lobby.seniority_awards.seniority_awards_vehicles_view.Vehicle"
}

**Additional Topics:** Vehicle Customization, Equipment and Consumables, Vehicles

### gui.impl.lobby.seniority_awards.seniority_awards_vehicles_view.Vehicle.isAutoRepair

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.impl.lobby.seniority_awards.seniority_awards_vehicles_view.Vehicle"
}

**Additional Topics:** Equipment and Consumables, Vehicles

### gui.impl.lobby.seniority_awards.seniority_awards_vehicles_view.Vehicle.isAutoReturn

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.impl.lobby.seniority_awards.seniority_awards_vehicles_view.Vehicle"
}

**Additional Topics:** Equipment and Consumables, Vehicles

### gui.impl.lobby.seniority_awards.seniority_awards_vehicles_view.Vehicle.isAwaitingBattle

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.impl.lobby.seniority_awards.seniority_awards_vehicles_view.Vehicle"
}

**Additional Topics:** Battle Logic, Equipment and Consumables, Vehicles

### gui.impl.lobby.seniority_awards.seniority_awards_vehicles_view.Vehicle.isBroken

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.impl.lobby.seniority_awards.seniority_awards_vehicles_view.Vehicle"
}

**Additional Topics:** Equipment and Consumables, Vehicles

### gui.impl.lobby.seniority_awards.seniority_awards_vehicles_view.Vehicle.isCollectible

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.impl.lobby.seniority_awards.seniority_awards_vehicles_view.Vehicle"
}

**Additional Topics:** Equipment and Consumables, Vehicles

### gui.impl.lobby.seniority_awards.seniority_awards_vehicles_view.Vehicle.isCrewFull

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.impl.lobby.seniority_awards.seniority_awards_vehicles_view.Vehicle"
}

**Additional Topics:** Crew and Skills, Equipment and Consumables, Vehicles

### gui.impl.lobby.seniority_awards.seniority_awards_vehicles_view.Vehicle.isCrewFullyTrained

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.impl.lobby.seniority_awards.seniority_awards_vehicles_view.Vehicle"
}

**Additional Topics:** Crew and Skills, Equipment and Consumables, Vehicles

### gui.impl.lobby.seniority_awards.seniority_awards_vehicles_view.Vehicle.isCrewHidden

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.impl.lobby.seniority_awards.seniority_awards_vehicles_view.Vehicle"
}

**Additional Topics:** Crew and Skills, Equipment and Consumables, Vehicles

### gui.impl.lobby.seniority_awards.seniority_awards_vehicles_view.Vehicle.isCrewLocked

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.impl.lobby.seniority_awards.seniority_awards_vehicles_view.Vehicle"
}

**Additional Topics:** Crew and Skills, Equipment and Consumables, Vehicles

### gui.impl.lobby.seniority_awards.seniority_awards_vehicles_view.Vehicle.isCustomStateSet

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.seniority_awards.seniority_awards_vehicles_view.Vehicle"
}

**Additional Topics:** Equipment and Consumables, Vehicles

### gui.impl.lobby.seniority_awards.seniority_awards_vehicles_view.Vehicle.isCustomizationEnabled

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.seniority_awards.seniority_awards_vehicles_view.Vehicle"
}

**Additional Topics:** Vehicle Customization, Equipment and Consumables, Hangar and Garage, Vehicles

### gui.impl.lobby.seniority_awards.seniority_awards_vehicles_view.Vehicle.isDisabled

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.impl.lobby.seniority_awards.seniority_awards_vehicles_view.Vehicle"
}

**Additional Topics:** Equipment and Consumables, Vehicles

### gui.impl.lobby.seniority_awards.seniority_awards_vehicles_view.Vehicle.isDisabledForBuy

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.impl.lobby.seniority_awards.seniority_awards_vehicles_view.Vehicle"
}

**Additional Topics:** Equipment and Consumables, Vehicles

### gui.impl.lobby.seniority_awards.seniority_awards_vehicles_view.Vehicle.isEarnCrystals

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.impl.lobby.seniority_awards.seniority_awards_vehicles_view.Vehicle"
}

**Additional Topics:** Equipment and Consumables, Vehicles

### gui.impl.lobby.seniority_awards.seniority_awards_vehicles_view.Vehicle.isElite

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.impl.lobby.seniority_awards.seniority_awards_vehicles_view.Vehicle"
}

**Additional Topics:** Equipment and Consumables, Vehicles

### gui.impl.lobby.seniority_awards.seniority_awards_vehicles_view.Vehicle.isEpicActionVehicle

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.impl.lobby.seniority_awards.seniority_awards_vehicles_view.Vehicle"
}

**Additional Topics:** Equipment and Consumables, Vehicles

### gui.impl.lobby.seniority_awards.seniority_awards_vehicles_view.Vehicle.isEquipmentLocked

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.impl.lobby.seniority_awards.seniority_awards_vehicles_view.Vehicle"
}

**Additional Topics:** Equipment and Consumables, Vehicles

### gui.impl.lobby.seniority_awards.seniority_awards_vehicles_view.Vehicle.isEvent

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.impl.lobby.seniority_awards.seniority_awards_vehicles_view.Vehicle"
}

**Additional Topics:** Equipment and Consumables, Events and Handlers, Vehicles

### gui.impl.lobby.seniority_awards.seniority_awards_vehicles_view.Vehicle.isExcludedFromSandbox

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.impl.lobby.seniority_awards.seniority_awards_vehicles_view.Vehicle"
}

**Additional Topics:** Equipment and Consumables, Vehicles

### gui.impl.lobby.seniority_awards.seniority_awards_vehicles_view.Vehicle.isExternalRent

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.impl.lobby.seniority_awards.seniority_awards_vehicles_view.Vehicle"
}

**Additional Topics:** Equipment and Consumables, Vehicles

### gui.impl.lobby.seniority_awards.seniority_awards_vehicles_view.Vehicle.isFavorite

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.impl.lobby.seniority_awards.seniority_awards_vehicles_view.Vehicle"
}

**Additional Topics:** Equipment and Consumables, Vehicles

### gui.impl.lobby.seniority_awards.seniority_awards_vehicles_view.Vehicle.isForbiddenToBattle

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.seniority_awards.seniority_awards_vehicles_view.Vehicle"
}

**Additional Topics:** Battle Logic, Equipment and Consumables, Vehicles

### gui.impl.lobby.seniority_awards.seniority_awards_vehicles_view.Vehicle.isFreeExchange

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.impl.lobby.seniority_awards.seniority_awards_vehicles_view.Vehicle"
}

**Additional Topics:** Equipment and Consumables, Vehicles

### gui.impl.lobby.seniority_awards.seniority_awards_vehicles_view.Vehicle.isFreeXpReserve

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.impl.lobby.seniority_awards.seniority_awards_vehicles_view.Vehicle"
}

**Additional Topics:** Equipment and Consumables, Vehicles

### gui.impl.lobby.seniority_awards.seniority_awards_vehicles_view.Vehicle.isFullyElite

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.impl.lobby.seniority_awards.seniority_awards_vehicles_view.Vehicle"
}

**Additional Topics:** Equipment and Consumables, Vehicles

### gui.impl.lobby.seniority_awards.seniority_awards_vehicles_view.Vehicle.isGroupReady

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.seniority_awards.seniority_awards_vehicles_view.Vehicle"
}

**Additional Topics:** Equipment and Consumables, Vehicles

### gui.impl.lobby.seniority_awards.seniority_awards_vehicles_view.Vehicle.isInBattle

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.impl.lobby.seniority_awards.seniority_awards_vehicles_view.Vehicle"
}

**Additional Topics:** Battle Logic, Equipment and Consumables, Vehicles

### gui.impl.lobby.seniority_awards.seniority_awards_vehicles_view.Vehicle.isInPrebattle

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.impl.lobby.seniority_awards.seniority_awards_vehicles_view.Vehicle"
}

**Additional Topics:** Battle Logic, Equipment and Consumables, Vehicles

### gui.impl.lobby.seniority_awards.seniority_awards_vehicles_view.Vehicle.isInUnit

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.impl.lobby.seniority_awards.seniority_awards_vehicles_view.Vehicle"
}

**Additional Topics:** Equipment and Consumables, Vehicles

### gui.impl.lobby.seniority_awards.seniority_awards_vehicles_view.Vehicle.isInfiniteRotationGroup

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.impl.lobby.seniority_awards.seniority_awards_vehicles_view.Vehicle"
}

**Additional Topics:** Equipment and Consumables, Vehicles

### gui.impl.lobby.seniority_awards.seniority_awards_vehicles_view.Vehicle.isLocked

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.impl.lobby.seniority_awards.seniority_awards_vehicles_view.Vehicle"
}

**Additional Topics:** Equipment and Consumables, Vehicles

### gui.impl.lobby.seniority_awards.seniority_awards_vehicles_view.Vehicle.isNationChangeAvailable

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.impl.lobby.seniority_awards.seniority_awards_vehicles_view.Vehicle"
}

**Additional Topics:** Equipment and Consumables, Vehicles

### gui.impl.lobby.seniority_awards.seniority_awards_vehicles_view.Vehicle.isObserver

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.impl.lobby.seniority_awards.seniority_awards_vehicles_view.Vehicle"
}

**Additional Topics:** Client-Server Communication, Equipment and Consumables, Events and Handlers, Vehicles

### gui.impl.lobby.seniority_awards.seniority_awards_vehicles_view.Vehicle.isOnlyForBattleRoyaleBattles

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.impl.lobby.seniority_awards.seniority_awards_vehicles_view.Vehicle"
}

**Additional Topics:** Battle Logic, Equipment and Consumables, Vehicles

### gui.impl.lobby.seniority_awards.seniority_awards_vehicles_view.Vehicle.isOnlyForClanWarsBattles

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.impl.lobby.seniority_awards.seniority_awards_vehicles_view.Vehicle"
}

**Additional Topics:** Battle Logic, Clans and Team Play, Equipment and Consumables, Vehicles

### gui.impl.lobby.seniority_awards.seniority_awards_vehicles_view.Vehicle.isOnlyForEpicBattles

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.impl.lobby.seniority_awards.seniority_awards_vehicles_view.Vehicle"
}

**Additional Topics:** Battle Logic, Equipment and Consumables, Vehicles

### gui.impl.lobby.seniority_awards.seniority_awards_vehicles_view.Vehicle.isOnlyForMapsTrainingBattles

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.impl.lobby.seniority_awards.seniority_awards_vehicles_view.Vehicle"
}

**Additional Topics:** Battle Logic, Battle Modes and Scenarios, Equipment and Consumables, Vehicles

### gui.impl.lobby.seniority_awards.seniority_awards_vehicles_view.Vehicle.isOptionalDevicesLocked

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.impl.lobby.seniority_awards.seniority_awards_vehicles_view.Vehicle"
}

**Additional Topics:** Equipment and Consumables

### gui.impl.lobby.seniority_awards.seniority_awards_vehicles_view.Vehicle.isOutfitLocked

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.impl.lobby.seniority_awards.seniority_awards_vehicles_view.Vehicle"
}

**Additional Topics:** Equipment and Consumables, Vehicles

### gui.impl.lobby.seniority_awards.seniority_awards_vehicles_view.Vehicle.isPostProgressionActive

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.impl.lobby.seniority_awards.seniority_awards_vehicles_view.Vehicle"
}

**Additional Topics:** Equipment and Consumables, Progression and Economy, Vehicles

### gui.impl.lobby.seniority_awards.seniority_awards_vehicles_view.Vehicle.isPostProgressionExists

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.impl.lobby.seniority_awards.seniority_awards_vehicles_view.Vehicle"
}

**Additional Topics:** Equipment and Consumables, Progression and Economy, Vehicles

### gui.impl.lobby.seniority_awards.seniority_awards_vehicles_view.Vehicle.isPremium

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.impl.lobby.seniority_awards.seniority_awards_vehicles_view.Vehicle"
}

**Additional Topics:** Equipment and Consumables, Store and Purchases, Vehicles

### gui.impl.lobby.seniority_awards.seniority_awards_vehicles_view.Vehicle.isPremiumIGR

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.impl.lobby.seniority_awards.seniority_awards_vehicles_view.Vehicle"
}

**Additional Topics:** Equipment and Consumables, Store and Purchases, Vehicles

### gui.impl.lobby.seniority_awards.seniority_awards_vehicles_view.Vehicle.isPreviewAllowed

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.seniority_awards.seniority_awards_vehicles_view.Vehicle"
}

**Additional Topics:** Equipment and Consumables, Vehicles

### gui.impl.lobby.seniority_awards.seniority_awards_vehicles_view.Vehicle.isProgressionDecalsOnly

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.impl.lobby.seniority_awards.seniority_awards_vehicles_view.Vehicle"
}

**Additional Topics:** Vehicle Customization, Equipment and Consumables, Progression and Economy, Vehicles

### gui.impl.lobby.seniority_awards.seniority_awards_vehicles_view.Vehicle.isPurchased

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.impl.lobby.seniority_awards.seniority_awards_vehicles_view.Vehicle"
}

**Additional Topics:** Equipment and Consumables, Store and Purchases, Vehicles

### gui.impl.lobby.seniority_awards.seniority_awards_vehicles_view.Vehicle.isReadyToFight

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.impl.lobby.seniority_awards.seniority_awards_vehicles_view.Vehicle"
}

**Additional Topics:** Equipment and Consumables, Vehicles

### gui.impl.lobby.seniority_awards.seniority_awards_vehicles_view.Vehicle.isReadyToPrebattle

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.seniority_awards.seniority_awards_vehicles_view.Vehicle"
}

**Additional Topics:** Battle Logic, Equipment and Consumables, Vehicles

### gui.impl.lobby.seniority_awards.seniority_awards_vehicles_view.Vehicle.isReadyToTradeOff

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.impl.lobby.seniority_awards.seniority_awards_vehicles_view.Vehicle"
}

**Additional Topics:** Equipment and Consumables, Vehicles

### gui.impl.lobby.seniority_awards.seniority_awards_vehicles_view.Vehicle.isRecentlyRestored

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.seniority_awards.seniority_awards_vehicles_view.Vehicle"
}

**Additional Topics:** Equipment and Consumables, Store and Purchases, Vehicles

### gui.impl.lobby.seniority_awards.seniority_awards_vehicles_view.Vehicle.isRentAvailable

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.impl.lobby.seniority_awards.seniority_awards_vehicles_view.Vehicle"
}

**Additional Topics:** Equipment and Consumables, Vehicles

### gui.impl.lobby.seniority_awards.seniority_awards_vehicles_view.Vehicle.isRentPromotion

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.impl.lobby.seniority_awards.seniority_awards_vehicles_view.Vehicle"
}

**Additional Topics:** Animation, Equipment and Consumables, Vehicles

### gui.impl.lobby.seniority_awards.seniority_awards_vehicles_view.Vehicle.isRentable

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.impl.lobby.seniority_awards.seniority_awards_vehicles_view.Vehicle"
}

**Additional Topics:** Equipment and Consumables, Vehicles

### gui.impl.lobby.seniority_awards.seniority_awards_vehicles_view.Vehicle.isRented

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.impl.lobby.seniority_awards.seniority_awards_vehicles_view.Vehicle"
}

**Additional Topics:** Equipment and Consumables, Vehicles

### gui.impl.lobby.seniority_awards.seniority_awards_vehicles_view.Vehicle.isRestoreAvailable

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.seniority_awards.seniority_awards_vehicles_view.Vehicle"
}

**Additional Topics:** Equipment and Consumables, Store and Purchases, Vehicles

### gui.impl.lobby.seniority_awards.seniority_awards_vehicles_view.Vehicle.isRestorePossible

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.seniority_awards.seniority_awards_vehicles_view.Vehicle"
}

**Additional Topics:** Equipment and Consumables, Store and Purchases, Vehicles

### gui.impl.lobby.seniority_awards.seniority_awards_vehicles_view.Vehicle.isRoleSlotExists

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.seniority_awards.seniority_awards_vehicles_view.Vehicle"
}

**Additional Topics:** Equipment and Consumables, Vehicles

### gui.impl.lobby.seniority_awards.seniority_awards_vehicles_view.Vehicle.isRotationGroupLocked

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.impl.lobby.seniority_awards.seniority_awards_vehicles_view.Vehicle"
}

**Additional Topics:** Equipment and Consumables, Vehicles

### gui.impl.lobby.seniority_awards.seniority_awards_vehicles_view.Vehicle.isScout

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.impl.lobby.seniority_awards.seniority_awards_vehicles_view.Vehicle"
}

**Additional Topics:** Equipment and Consumables, Vehicles

### gui.impl.lobby.seniority_awards.seniority_awards_vehicles_view.Vehicle.isSeasonRent

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.impl.lobby.seniority_awards.seniority_awards_vehicles_view.Vehicle"
}

**Additional Topics:** Equipment and Consumables, Vehicles

### gui.impl.lobby.seniority_awards.seniority_awards_vehicles_view.Vehicle.isSecret

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.impl.lobby.seniority_awards.seniority_awards_vehicles_view.Vehicle"
}

**Additional Topics:** Equipment and Consumables, Vehicles

### gui.impl.lobby.seniority_awards.seniority_awards_vehicles_view.Vehicle.isSelected

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.impl.lobby.seniority_awards.seniority_awards_vehicles_view.Vehicle"
}

**Additional Topics:** Equipment and Consumables, Vehicles

### gui.impl.lobby.seniority_awards.seniority_awards_vehicles_view.Vehicle.isSetupSwitchActive

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, groupID)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.seniority_awards.seniority_awards_vehicles_view.Vehicle"
}

**Additional Topics:** Equipment and Consumables, Vehicles

### gui.impl.lobby.seniority_awards.seniority_awards_vehicles_view.Vehicle.isSpecial

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.impl.lobby.seniority_awards.seniority_awards_vehicles_view.Vehicle"
}

**Additional Topics:** Equipment and Consumables, Vehicles

### gui.impl.lobby.seniority_awards.seniority_awards_vehicles_view.Vehicle.isStorageHidden

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.impl.lobby.seniority_awards.seniority_awards_vehicles_view.Vehicle"
}

**Additional Topics:** Equipment and Consumables, Vehicles

### gui.impl.lobby.seniority_awards.seniority_awards_vehicles_view.Vehicle.isTelecom

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.impl.lobby.seniority_awards.seniority_awards_vehicles_view.Vehicle"
}

**Additional Topics:** Equipment and Consumables, Vehicles

### gui.impl.lobby.seniority_awards.seniority_awards_vehicles_view.Vehicle.isTelecomDealOver

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.impl.lobby.seniority_awards.seniority_awards_vehicles_view.Vehicle"
}

**Additional Topics:** Equipment and Consumables, Vehicles

### gui.impl.lobby.seniority_awards.seniority_awards_vehicles_view.Vehicle.isTelecomRent

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.impl.lobby.seniority_awards.seniority_awards_vehicles_view.Vehicle"
}

**Additional Topics:** Equipment and Consumables, Vehicles

### gui.impl.lobby.seniority_awards.seniority_awards_vehicles_view.Vehicle.isTradeInAvailable

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.impl.lobby.seniority_awards.seniority_awards_vehicles_view.Vehicle"
}

**Additional Topics:** Equipment and Consumables, Vehicles

### gui.impl.lobby.seniority_awards.seniority_awards_vehicles_view.Vehicle.isTradeOffAvailable

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.impl.lobby.seniority_awards.seniority_awards_vehicles_view.Vehicle"
}

**Additional Topics:** Equipment and Consumables, Vehicles

### gui.impl.lobby.seniority_awards.seniority_awards_vehicles_view.Vehicle.isUnique

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.impl.lobby.seniority_awards.seniority_awards_vehicles_view.Vehicle"
}

**Additional Topics:** Equipment and Consumables, Vehicles

### gui.impl.lobby.seniority_awards.seniority_awards_vehicles_view.Vehicle.isUnrecoverable

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.impl.lobby.seniority_awards.seniority_awards_vehicles_view.Vehicle"
}

**Additional Topics:** Equipment and Consumables, Vehicles

### gui.impl.lobby.seniority_awards.seniority_awards_vehicles_view.Vehicle.isUnsuitableToQueue

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.impl.lobby.seniority_awards.seniority_awards_vehicles_view.Vehicle"
}

**Additional Topics:** Equipment and Consumables, Matchmaker and Matchmaking, Vehicles

### gui.impl.lobby.seniority_awards.seniority_awards_vehicles_view.Vehicle.isWheeledTech

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.impl.lobby.seniority_awards.seniority_awards_vehicles_view.Vehicle"
}

**Additional Topics:** Equipment and Consumables, Vehicles

### gui.impl.lobby.seniority_awards.seniority_awards_vehicles_view.Vehicle.isWotPlus

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.impl.lobby.seniority_awards.seniority_awards_vehicles_view.Vehicle"
}

**Additional Topics:** Equipment and Consumables, Vehicles

### gui.impl.lobby.seniority_awards.seniority_awards_vehicles_view.Vehicle.isXPToTman

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.impl.lobby.seniority_awards.seniority_awards_vehicles_view.Vehicle"
}

**Additional Topics:** Equipment and Consumables, Vehicles

### gui.impl.lobby.seniority_awards.seniority_awards_vehicles_view.Vehicle.lastCrew

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.impl.lobby.seniority_awards.seniority_awards_vehicles_view.Vehicle"
}

**Additional Topics:** Crew and Skills, Equipment and Consumables, Vehicles

### gui.impl.lobby.seniority_awards.seniority_awards_vehicles_view.Vehicle.level

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.impl.lobby.seniority_awards.seniority_awards_vehicles_view.Vehicle"
}

**Additional Topics:** Equipment and Consumables, Vehicles

### gui.impl.lobby.seniority_awards.seniority_awards_vehicles_view.Vehicle.lock

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.impl.lobby.seniority_awards.seniority_awards_vehicles_view.Vehicle"
}

**Additional Topics:** Equipment and Consumables, Vehicles

### gui.impl.lobby.seniority_awards.seniority_awards_vehicles_view.Vehicle.longDescriptionSpecial

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.impl.lobby.seniority_awards.seniority_awards_vehicles_view.Vehicle"
}

**Additional Topics:** Equipment and Consumables, Vehicles

### gui.impl.lobby.seniority_awards.seniority_awards_vehicles_view.Vehicle.longUserName

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.impl.lobby.seniority_awards.seniority_awards_vehicles_view.Vehicle"
}

**Additional Topics:** Equipment and Consumables, Vehicles

### gui.impl.lobby.seniority_awards.seniority_awards_vehicles_view.Vehicle.maxRentDuration

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.impl.lobby.seniority_awards.seniority_awards_vehicles_view.Vehicle"
}

**Additional Topics:** Equipment and Consumables, Vehicles

### gui.impl.lobby.seniority_awards.seniority_awards_vehicles_view.Vehicle.mayPurchase

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, money)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.seniority_awards.seniority_awards_vehicles_view.Vehicle"
}

**Additional Topics:** Equipment and Consumables, Store and Purchases, Vehicles

### gui.impl.lobby.seniority_awards.seniority_awards_vehicles_view.Vehicle.mayRent

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, money)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.seniority_awards.seniority_awards_vehicles_view.Vehicle"
}

**Additional Topics:** Equipment and Consumables, Vehicles

### gui.impl.lobby.seniority_awards.seniority_awards_vehicles_view.Vehicle.mayRestore

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, money)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.seniority_awards.seniority_awards_vehicles_view.Vehicle"
}

**Additional Topics:** Equipment and Consumables, Store and Purchases, Vehicles

### gui.impl.lobby.seniority_awards.seniority_awards_vehicles_view.Vehicle.mayRestoreWithExchange

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, money, exchangeRate)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.seniority_awards.seniority_awards_vehicles_view.Vehicle"
}

**Additional Topics:** Equipment and Consumables, Store and Purchases, Vehicles

### gui.impl.lobby.seniority_awards.seniority_awards_vehicles_view.Vehicle.minRentDuration

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.impl.lobby.seniority_awards.seniority_awards_vehicles_view.Vehicle"
}

**Additional Topics:** Equipment and Consumables, Vehicles

### gui.impl.lobby.seniority_awards.seniority_awards_vehicles_view.Vehicle.miscAttrs

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.impl.lobby.seniority_awards.seniority_awards_vehicles_view.Vehicle"
}

**Additional Topics:** Equipment and Consumables, Vehicles

### gui.impl.lobby.seniority_awards.seniority_awards_vehicles_view.Vehicle.modules

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.impl.lobby.seniority_awards.seniority_awards_vehicles_view.Vehicle"
}

**Additional Topics:** Equipment and Consumables, Vehicles

### gui.impl.lobby.seniority_awards.seniority_awards_vehicles_view.Vehicle.name

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.impl.lobby.seniority_awards.seniority_awards_vehicles_view.Vehicle"
}

**Additional Topics:** Equipment and Consumables, Vehicles

### gui.impl.lobby.seniority_awards.seniority_awards_vehicles_view.Vehicle.optDevices

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.impl.lobby.seniority_awards.seniority_awards_vehicles_view.Vehicle"
}

**Additional Topics:** Equipment and Consumables, Vehicles

### gui.impl.lobby.seniority_awards.seniority_awards_vehicles_view.Vehicle.outfits

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.impl.lobby.seniority_awards.seniority_awards_vehicles_view.Vehicle"
}

**Additional Topics:** Equipment and Consumables, Vehicles

### gui.impl.lobby.seniority_awards.seniority_awards_vehicles_view.Vehicle.postProgression

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.impl.lobby.seniority_awards.seniority_awards_vehicles_view.Vehicle"
}

**Additional Topics:** Equipment and Consumables, Progression and Economy, Vehicles

### gui.impl.lobby.seniority_awards.seniority_awards_vehicles_view.Vehicle.postProgressionAvailability

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.seniority_awards.seniority_awards_vehicles_view.Vehicle"
}

**Additional Topics:** Equipment and Consumables, Progression and Economy, Vehicles

### gui.impl.lobby.seniority_awards.seniority_awards_vehicles_view.Vehicle.radio

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": true, 
  "owner_class": "gui.impl.lobby.seniority_awards.seniority_awards_vehicles_view.Vehicle"
}

**Additional Topics:** Equipment and Consumables, Vehicles

### gui.impl.lobby.seniority_awards.seniority_awards_vehicles_view.Vehicle.removeOutfitForSeason

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, season)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.seniority_awards.seniority_awards_vehicles_view.Vehicle"
}

**Additional Topics:** Equipment and Consumables, Vehicles

### gui.impl.lobby.seniority_awards.seniority_awards_vehicles_view.Vehicle.rentCompensation

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.impl.lobby.seniority_awards.seniority_awards_vehicles_view.Vehicle"
}

**Additional Topics:** Equipment and Consumables, Vehicles

### gui.impl.lobby.seniority_awards.seniority_awards_vehicles_view.Vehicle.rentExpiryTime

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.impl.lobby.seniority_awards.seniority_awards_vehicles_view.Vehicle"
}

**Additional Topics:** Equipment and Consumables, Vehicles

### gui.impl.lobby.seniority_awards.seniority_awards_vehicles_view.Vehicle.rentLeftBattles

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.impl.lobby.seniority_awards.seniority_awards_vehicles_view.Vehicle"
}

**Additional Topics:** Battle Logic, Equipment and Consumables, Vehicles

### gui.impl.lobby.seniority_awards.seniority_awards_vehicles_view.Vehicle.rentLeftTime

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.impl.lobby.seniority_awards.seniority_awards_vehicles_view.Vehicle"
}

**Additional Topics:** Equipment and Consumables, Vehicles

### gui.impl.lobby.seniority_awards.seniority_awards_vehicles_view.Vehicle.rentLeftWins

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.impl.lobby.seniority_awards.seniority_awards_vehicles_view.Vehicle"
}

**Additional Topics:** Equipment and Consumables, Vehicles

### gui.impl.lobby.seniority_awards.seniority_awards_vehicles_view.Vehicle.rentPackages

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.impl.lobby.seniority_awards.seniority_awards_vehicles_view.Vehicle"
}

**Additional Topics:** Equipment and Consumables, File System and Packages, Resources and Configuration, Vehicles

### gui.impl.lobby.seniority_awards.seniority_awards_vehicles_view.Vehicle.rentalIsActive

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.impl.lobby.seniority_awards.seniority_awards_vehicles_view.Vehicle"
}

**Additional Topics:** Equipment and Consumables, Vehicles

### gui.impl.lobby.seniority_awards.seniority_awards_vehicles_view.Vehicle.rentalIsOver

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.impl.lobby.seniority_awards.seniority_awards_vehicles_view.Vehicle"
}

**Additional Topics:** Equipment and Consumables, Vehicles

### gui.impl.lobby.seniority_awards.seniority_awards_vehicles_view.Vehicle.repairCost

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": true, 
  "owner_class": "gui.impl.lobby.seniority_awards.seniority_awards_vehicles_view.Vehicle"
}

**Additional Topics:** Equipment and Consumables, Vehicles

### gui.impl.lobby.seniority_awards.seniority_awards_vehicles_view.Vehicle.restorePrice

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.impl.lobby.seniority_awards.seniority_awards_vehicles_view.Vehicle"
}

**Additional Topics:** Equipment and Consumables, Store and Purchases, Vehicles

### gui.impl.lobby.seniority_awards.seniority_awards_vehicles_view.Vehicle.roleActions

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.impl.lobby.seniority_awards.seniority_awards_vehicles_view.Vehicle"
}

**Additional Topics:** Equipment and Consumables, Vehicles

### gui.impl.lobby.seniority_awards.seniority_awards_vehicles_view.Vehicle.roleActionsLabels

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.impl.lobby.seniority_awards.seniority_awards_vehicles_view.Vehicle"
}

**Additional Topics:** Equipment and Consumables, Vehicles

### gui.impl.lobby.seniority_awards.seniority_awards_vehicles_view.Vehicle.roleLabel

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.impl.lobby.seniority_awards.seniority_awards_vehicles_view.Vehicle"
}

**Additional Topics:** Equipment and Consumables, Vehicles

### gui.impl.lobby.seniority_awards.seniority_awards_vehicles_view.Vehicle.rotationBattlesLeft

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.impl.lobby.seniority_awards.seniority_awards_vehicles_view.Vehicle"
}

**Additional Topics:** Battle Logic, Equipment and Consumables, Vehicles

### gui.impl.lobby.seniority_awards.seniority_awards_vehicles_view.Vehicle.rotationGroupIdx

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.impl.lobby.seniority_awards.seniority_awards_vehicles_view.Vehicle"
}

**Additional Topics:** Equipment and Consumables, Vehicles

### gui.impl.lobby.seniority_awards.seniority_awards_vehicles_view.Vehicle.rotationGroupNum

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.impl.lobby.seniority_awards.seniority_awards_vehicles_view.Vehicle"
}

**Additional Topics:** Equipment and Consumables, Vehicles

### gui.impl.lobby.seniority_awards.seniority_awards_vehicles_view.Vehicle.searchableShortUserName

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.impl.lobby.seniority_awards.seniority_awards_vehicles_view.Vehicle"
}

**Additional Topics:** Equipment and Consumables, Vehicles

### gui.impl.lobby.seniority_awards.seniority_awards_vehicles_view.Vehicle.searchableUserName

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.impl.lobby.seniority_awards.seniority_awards_vehicles_view.Vehicle"
}

**Additional Topics:** Equipment and Consumables, Vehicles

### gui.impl.lobby.seniority_awards.seniority_awards_vehicles_view.Vehicle.setCustomOutfit

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, season, outfit)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.seniority_awards.seniority_awards_vehicles_view.Vehicle"
}

**Additional Topics:** Equipment and Consumables, Vehicles

### gui.impl.lobby.seniority_awards.seniority_awards_vehicles_view.Vehicle.setCustomState

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, state)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.seniority_awards.seniority_awards_vehicles_view.Vehicle"
}

**Additional Topics:** Equipment and Consumables, Vehicles

### gui.impl.lobby.seniority_awards.seniority_awards_vehicles_view.Vehicle.setOutfits

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, fromVehicle)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.seniority_awards.seniority_awards_vehicles_view.Vehicle"
}

**Additional Topics:** Equipment and Consumables, Vehicles

### gui.impl.lobby.seniority_awards.seniority_awards_vehicles_view.Vehicle.settings

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": true, 
  "owner_class": "gui.impl.lobby.seniority_awards.seniority_awards_vehicles_view.Vehicle"
}

**Additional Topics:** Equipment and Consumables, Resources and Configuration, Vehicles, XML and Game Configuration

### gui.impl.lobby.seniority_awards.seniority_awards_vehicles_view.Vehicle.setupLayouts

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.impl.lobby.seniority_awards.seniority_awards_vehicles_view.Vehicle"
}

**Additional Topics:** Equipment and Consumables, Vehicles

### gui.impl.lobby.seniority_awards.seniority_awards_vehicles_view.Vehicle.shells

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.impl.lobby.seniority_awards.seniority_awards_vehicles_view.Vehicle"
}

**Additional Topics:** Ballistics and Shells, Equipment and Consumables, Vehicles

### gui.impl.lobby.seniority_awards.seniority_awards_vehicles_view.Vehicle.shortDescriptionSpecial

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.impl.lobby.seniority_awards.seniority_awards_vehicles_view.Vehicle"
}

**Additional Topics:** Equipment and Consumables, Vehicles

### gui.impl.lobby.seniority_awards.seniority_awards_vehicles_view.Vehicle.tags

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.impl.lobby.seniority_awards.seniority_awards_vehicles_view.Vehicle"
}

**Additional Topics:** Equipment and Consumables, Vehicles

### gui.impl.lobby.seniority_awards.seniority_awards_vehicles_view.Vehicle.tradeInBuyPrice

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.impl.lobby.seniority_awards.seniority_awards_vehicles_view.Vehicle"
}

**Additional Topics:** Equipment and Consumables, Vehicles

### gui.impl.lobby.seniority_awards.seniority_awards_vehicles_view.Vehicle.tradeOffPrice

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.impl.lobby.seniority_awards.seniority_awards_vehicles_view.Vehicle"
}

**Additional Topics:** Equipment and Consumables, Vehicles

### gui.impl.lobby.seniority_awards.seniority_awards_vehicles_view.Vehicle.tradeOffPriceFactor

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.impl.lobby.seniority_awards.seniority_awards_vehicles_view.Vehicle"
}

**Additional Topics:** Equipment and Consumables, Vehicles

### gui.impl.lobby.seniority_awards.seniority_awards_vehicles_view.Vehicle.turret

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": true, 
  "owner_class": "gui.impl.lobby.seniority_awards.seniority_awards_vehicles_view.Vehicle"
}

**Additional Topics:** Equipment and Consumables, Turrets and Guns, Vehicles

### gui.impl.lobby.seniority_awards.seniority_awards_vehicles_view.Vehicle.type

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.impl.lobby.seniority_awards.seniority_awards_vehicles_view.Vehicle"
}

**Additional Topics:** Equipment and Consumables, Vehicles

### gui.impl.lobby.seniority_awards.seniority_awards_vehicles_view.Vehicle.typeBigIconResource

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.impl.lobby.seniority_awards.seniority_awards_vehicles_view.Vehicle"
}

**Additional Topics:** Equipment and Consumables, Resources and Configuration, Vehicles

### gui.impl.lobby.seniority_awards.seniority_awards_vehicles_view.Vehicle.typeDescr

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.impl.lobby.seniority_awards.seniority_awards_vehicles_view.Vehicle"
}

**Additional Topics:** Equipment and Consumables, Vehicles

### gui.impl.lobby.seniority_awards.seniority_awards_vehicles_view.Vehicle.typeOfLockingArena

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.impl.lobby.seniority_awards.seniority_awards_vehicles_view.Vehicle"
}

**Additional Topics:** Battle Logic, Equipment and Consumables, Vehicles

### gui.impl.lobby.seniority_awards.seniority_awards_vehicles_view.Vehicle.typeUserName

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.impl.lobby.seniority_awards.seniority_awards_vehicles_view.Vehicle"
}

**Additional Topics:** Equipment and Consumables, Vehicles

### gui.impl.lobby.seniority_awards.seniority_awards_vehicles_view.Vehicle.unlockedBy

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.impl.lobby.seniority_awards.seniority_awards_vehicles_view.Vehicle"
}

**Additional Topics:** Equipment and Consumables, Vehicles

### gui.impl.lobby.seniority_awards.seniority_awards_vehicles_view.Vehicle.xp

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.impl.lobby.seniority_awards.seniority_awards_vehicles_view.Vehicle"
}

**Additional Topics:** Equipment and Consumables, Vehicles

### gui.impl.lobby.seniority_awards.seniority_awards_vehicles_view.VehiclesForSelectionState

- Type: class
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "attribute_count": 13, 
  "attribute_names": [
    "STATE_CHANGED", 
    "VEHICLES_CHANGED", 
    "_member_map_", 
    "_member_names_", 
    "_member_type_", 
    "_value2member_map_"
  ], 
  "bases": [
    "enum.Enum"
  ]
}

**Additional Topics:** Equipment and Consumables, Vehicles

### gui.impl.lobby.seniority_awards.seniority_awards_vehicles_view.VehiclesForSelectionState._member_type_

- Type: method
- Evidence Levels: CONFIRMED

**Documentation:**

The most base type

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.seniority_awards.seniority_awards_vehicles_view.VehiclesForSelectionState"
}

**Additional Topics:** Equipment and Consumables, Vehicles

### gui.impl.lobby.seniority_awards.seniority_awards_vehicles_view.Waiting

- Type: class
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "attribute_count": 21, 
  "attribute_names": [
    "_Waiting__appLoader", 
    "_Waiting__getWaiting", 
    "cancelCallback", 
    "close", 
    "getSuspendedWaiting", 
    "getWaiting", 
    "getWaitingView", 
    "hide", 
    "isOpened", 
    "isResumeLocked", 
    "isSuspended", 
    "isVisible", 
    "resume", 
    "rollback", 
    "show", 
    "snapshort", 
    "suspend"
  ], 
  "bases": [
    "__builtin__.object"
  ]
}

**Additional Topics:** Equipment and Consumables, Vehicles

### gui.impl.lobby.seniority_awards.seniority_awards_vehicles_view.Waiting._Waiting__getWaiting

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (cls)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.seniority_awards.seniority_awards_vehicles_view.Waiting"
}

**Additional Topics:** Equipment and Consumables, Vehicles

### gui.impl.lobby.seniority_awards.seniority_awards_vehicles_view.Waiting.cancelCallback

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (cls)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.seniority_awards.seniority_awards_vehicles_view.Waiting"
}

**Additional Topics:** Client-Server Communication, Equipment and Consumables, Events and Handlers, Vehicles

### gui.impl.lobby.seniority_awards.seniority_awards_vehicles_view.Waiting.close

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (cls)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.seniority_awards.seniority_awards_vehicles_view.Waiting"
}

**Additional Topics:** Equipment and Consumables, Vehicles

### gui.impl.lobby.seniority_awards.seniority_awards_vehicles_view.Waiting.getSuspendedWaiting

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (cls, msg)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.seniority_awards.seniority_awards_vehicles_view.Waiting"
}

**Additional Topics:** Equipment and Consumables, Vehicles

### gui.impl.lobby.seniority_awards.seniority_awards_vehicles_view.Waiting.getWaiting

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (cls, msg)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.seniority_awards.seniority_awards_vehicles_view.Waiting"
}

**Additional Topics:** Equipment and Consumables, Vehicles

### gui.impl.lobby.seniority_awards.seniority_awards_vehicles_view.Waiting.getWaitingView

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (cls, overlapsUI)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.seniority_awards.seniority_awards_vehicles_view.Waiting"
}

**Additional Topics:** Equipment and Consumables, Vehicles

### gui.impl.lobby.seniority_awards.seniority_awards_vehicles_view.Waiting.hide

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (cls, message)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.seniority_awards.seniority_awards_vehicles_view.Waiting"
}

**Additional Topics:** Equipment and Consumables, Vehicles

### gui.impl.lobby.seniority_awards.seniority_awards_vehicles_view.Waiting.isOpened

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (cls, msg)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.seniority_awards.seniority_awards_vehicles_view.Waiting"
}

**Additional Topics:** Equipment and Consumables, Vehicles

### gui.impl.lobby.seniority_awards.seniority_awards_vehicles_view.Waiting.isResumeLocked

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (cls)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.seniority_awards.seniority_awards_vehicles_view.Waiting"
}

**Additional Topics:** Equipment and Consumables, Vehicles

### gui.impl.lobby.seniority_awards.seniority_awards_vehicles_view.Waiting.isSuspended

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (cls)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.seniority_awards.seniority_awards_vehicles_view.Waiting"
}

**Additional Topics:** Equipment and Consumables, Vehicles

### gui.impl.lobby.seniority_awards.seniority_awards_vehicles_view.Waiting.isVisible

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (cls)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.seniority_awards.seniority_awards_vehicles_view.Waiting"
}

**Additional Topics:** Equipment and Consumables, Vehicles

### gui.impl.lobby.seniority_awards.seniority_awards_vehicles_view.Waiting.resume

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.seniority_awards.seniority_awards_vehicles_view.Waiting"
}

**Additional Topics:** Equipment and Consumables, Vehicles

### gui.impl.lobby.seniority_awards.seniority_awards_vehicles_view.Waiting.rollback

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (cls)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.seniority_awards.seniority_awards_vehicles_view.Waiting"
}

**Additional Topics:** Equipment and Consumables, Vehicles

### gui.impl.lobby.seniority_awards.seniority_awards_vehicles_view.Waiting.show

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.seniority_awards.seniority_awards_vehicles_view.Waiting"
}

**Additional Topics:** Equipment and Consumables, Vehicles

### gui.impl.lobby.seniority_awards.seniority_awards_vehicles_view.Waiting.snapshort

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (cls)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.seniority_awards.seniority_awards_vehicles_view.Waiting"
}

**Additional Topics:** Equipment and Consumables, Vehicles

### gui.impl.lobby.seniority_awards.seniority_awards_vehicles_view.Waiting.suspend

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.seniority_awards.seniority_awards_vehicles_view.Waiting"
}

**Additional Topics:** Equipment and Consumables, Vehicles

### gui.impl.lobby.seniority_awards.seniority_awards_vehicles_view.getRewardTooltipContent

- Type: function
- Evidence Levels: CONFIRMED
- Signature: (*args, **kwargs)

**Attributes and Metadata (JSON):**

{
  "callable": true
}

**Additional Topics:** Equipment and Consumables, Progression and Economy, Vehicles

### gui.impl.lobby.seniority_awards.seniority_awards_vehicles_view.getSeniorityAwardsVehicles

- Type: function
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "callable": true
}

**Additional Topics:** Equipment and Consumables, Vehicles

## Relationships

- gui.impl.lobby.seniority_awards.seniority_awards_vehicles_view.AsyncEvent - **INHERITS** -> wg_async.AsyncObject (Runtime class __bases__)
- gui.impl.lobby.seniority_awards.seniority_awards_vehicles_view.AsyncEvent - **DECLARES_METHOD** -> gui.impl.lobby.seniority_awards.seniority_awards_vehicles_view.AsyncEvent.set (Runtime class dictionary)
- gui.impl.lobby.seniority_awards.seniority_awards_vehicles_view.AsyncEvent - **DECLARES_METHOD** -> gui.impl.lobby.seniority_awards.seniority_awards_vehicles_view.AsyncEvent.clear (Runtime class dictionary)
- gui.impl.lobby.seniority_awards.seniority_awards_vehicles_view.AsyncEvent - **DECLARES_METHOD** -> gui.impl.lobby.seniority_awards.seniority_awards_vehicles_view.AsyncEvent._cancel (Runtime class dictionary)
- gui.impl.lobby.seniority_awards.seniority_awards_vehicles_view.AsyncEvent - **DECLARES_METHOD** -> gui.impl.lobby.seniority_awards.seniority_awards_vehicles_view.AsyncEvent.is_set (Runtime class dictionary)
- gui.impl.lobby.seniority_awards.seniority_awards_vehicles_view.AsyncEvent - **DECLARES_METHOD** -> gui.impl.lobby.seniority_awards.seniority_awards_vehicles_view.AsyncEvent.destroy (Runtime class dictionary)
- gui.impl.lobby.seniority_awards.seniority_awards_vehicles_view.AsyncEvent - **DECLARES_METHOD** -> gui.impl.lobby.seniority_awards.seniority_awards_vehicles_view.AsyncEvent.wait (Runtime class dictionary)
- gui.impl.lobby.seniority_awards.seniority_awards_vehicles_view.ISeniorityAwardsController - **INHERITS** -> skeletons.gui.game_control.IGameController (Runtime class __bases__)
- gui.impl.lobby.seniority_awards.seniority_awards_vehicles_view.ISeniorityAwardsController - **DECLARES_PROPERTY** -> gui.impl.lobby.seniority_awards.seniority_awards_vehicles_view.ISeniorityAwardsController.testGroup (Runtime property descriptor)
- gui.impl.lobby.seniority_awards.seniority_awards_vehicles_view.ISeniorityAwardsController - **DECLARES_PROPERTY** -> gui.impl.lobby.seniority_awards.seniority_awards_vehicles_view.ISeniorityAwardsController.isNotificationBlocked (Runtime property descriptor)
- gui.impl.lobby.seniority_awards.seniority_awards_vehicles_view.ISeniorityAwardsController - **DECLARES_METHOD** -> gui.impl.lobby.seniority_awards.seniority_awards_vehicles_view.ISeniorityAwardsController.claimReward (Runtime class dictionary)
- gui.impl.lobby.seniority_awards.seniority_awards_vehicles_view.ISeniorityAwardsController - **DECLARES_PROPERTY** -> gui.impl.lobby.seniority_awards.seniority_awards_vehicles_view.ISeniorityAwardsController.isEntryPointActive (Runtime property descriptor)
- gui.impl.lobby.seniority_awards.seniority_awards_vehicles_view.ISeniorityAwardsController - **DECLARES_METHOD** -> gui.impl.lobby.seniority_awards.seniority_awards_vehicles_view.ISeniorityAwardsController.getVehicleSelectionQuestReward (Runtime class dictionary)
- gui.impl.lobby.seniority_awards.seniority_awards_vehicles_view.ISeniorityAwardsController - **DECLARES_PROPERTY** -> gui.impl.lobby.seniority_awards.seniority_awards_vehicles_view.ISeniorityAwardsController.completedSeniorityAwardsQuests (Runtime property descriptor)
- gui.impl.lobby.seniority_awards.seniority_awards_vehicles_view.ISeniorityAwardsController - **DECLARES_PROPERTY** -> gui.impl.lobby.seniority_awards.seniority_awards_vehicles_view.ISeniorityAwardsController.claimVehicleRewardTokenPattern (Runtime property descriptor)
- gui.impl.lobby.seniority_awards.seniority_awards_vehicles_view.ISeniorityAwardsController - **DECLARES_PROPERTY** -> gui.impl.lobby.seniority_awards.seniority_awards_vehicles_view.ISeniorityAwardsController.yearsInGame (Runtime property descriptor)
- gui.impl.lobby.seniority_awards.seniority_awards_vehicles_view.ISeniorityAwardsController - **DECLARES_PROPERTY** -> gui.impl.lobby.seniority_awards.seniority_awards_vehicles_view.ISeniorityAwardsController.isEligibleToReward (Runtime property descriptor)
- gui.impl.lobby.seniority_awards.seniority_awards_vehicles_view.ISeniorityAwardsController - **DECLARES_PROPERTY** -> gui.impl.lobby.seniority_awards.seniority_awards_vehicles_view.ISeniorityAwardsController.pendingReminderTimestamp (Runtime property descriptor)
- gui.impl.lobby.seniority_awards.seniority_awards_vehicles_view.ISeniorityAwardsController - **DECLARES_PROPERTY** -> gui.impl.lobby.seniority_awards.seniority_awards_vehicles_view.ISeniorityAwardsController.vehicleSelectionQuestPrefix (Runtime property descriptor)
- gui.impl.lobby.seniority_awards.seniority_awards_vehicles_view.ISeniorityAwardsController - **DECLARES_PROPERTY** -> gui.impl.lobby.seniority_awards.seniority_awards_vehicles_view.ISeniorityAwardsController.vehicleSelectionQuestPattern (Runtime property descriptor)
- gui.impl.lobby.seniority_awards.seniority_awards_vehicles_view.ISeniorityAwardsController - **DECLARES_PROPERTY** -> gui.impl.lobby.seniority_awards.seniority_awards_vehicles_view.ISeniorityAwardsController.config (Runtime property descriptor)
- gui.impl.lobby.seniority_awards.seniority_awards_vehicles_view.ISeniorityAwardsController - **DECLARES_METHOD** -> gui.impl.lobby.seniority_awards.seniority_awards_vehicles_view.ISeniorityAwardsController.markRewardReceived (Runtime class dictionary)
- gui.impl.lobby.seniority_awards.seniority_awards_vehicles_view.ISeniorityAwardsController - **DECLARES_PROPERTY** -> gui.impl.lobby.seniority_awards.seniority_awards_vehicles_view.ISeniorityAwardsController.isNeedToShowRewardNotification (Runtime property descriptor)
- gui.impl.lobby.seniority_awards.seniority_awards_vehicles_view.ISeniorityAwardsController - **DECLARES_METHOD** -> gui.impl.lobby.seniority_awards.seniority_awards_vehicles_view.ISeniorityAwardsController.isVehicleSelectionQuestCompleted (Runtime class dictionary)
- gui.impl.lobby.seniority_awards.seniority_awards_vehicles_view.ISeniorityAwardsController - **DECLARES_PROPERTY** -> gui.impl.lobby.seniority_awards.seniority_awards_vehicles_view.ISeniorityAwardsController.timeLeft (Runtime property descriptor)
- gui.impl.lobby.seniority_awards.seniority_awards_vehicles_view.ISeniorityAwardsController - **DECLARES_PROPERTY** -> gui.impl.lobby.seniority_awards.seniority_awards_vehicles_view.ISeniorityAwardsController.isEntryPointEnabled (Runtime property descriptor)
- gui.impl.lobby.seniority_awards.seniority_awards_vehicles_view.ISeniorityAwardsController - **DECLARES_METHOD** -> gui.impl.lobby.seniority_awards.seniority_awards_vehicles_view.ISeniorityAwardsController.getAvailableVehicleSelectionRewards (Runtime class dictionary)
- gui.impl.lobby.seniority_awards.seniority_awards_vehicles_view.ISeniorityAwardsController - **DECLARES_METHOD** -> gui.impl.lobby.seniority_awards.seniority_awards_vehicles_view.ISeniorityAwardsController.getTestGroupForQuests (Runtime class dictionary)
- gui.impl.lobby.seniority_awards.seniority_awards_vehicles_view.ISeniorityAwardsController - **DECLARES_METHOD** -> gui.impl.lobby.seniority_awards.seniority_awards_vehicles_view.ISeniorityAwardsController.getSeniorityLevel (Runtime class dictionary)
- gui.impl.lobby.seniority_awards.seniority_awards_vehicles_view.ISeniorityAwardsController - **DECLARES_PROPERTY** -> gui.impl.lobby.seniority_awards.seniority_awards_vehicles_view.ISeniorityAwardsController.getVehiclesForSelectionCount (Runtime property descriptor)
- gui.impl.lobby.seniority_awards.seniority_awards_vehicles_view.ISeniorityAwardsController - **DECLARES_PROPERTY** -> gui.impl.lobby.seniority_awards.seniority_awards_vehicles_view.ISeniorityAwardsController.rewardCategory (Runtime property descriptor)
- gui.impl.lobby.seniority_awards.seniority_awards_vehicles_view.ISeniorityAwardsController - **DECLARES_PROPERTY** -> gui.impl.lobby.seniority_awards.seniority_awards_vehicles_view.ISeniorityAwardsController.maxCategory (Runtime property descriptor)
- gui.impl.lobby.seniority_awards.seniority_awards_vehicles_view.ISeniorityAwardsController - **DECLARES_PROPERTY** -> gui.impl.lobby.seniority_awards.seniority_awards_vehicles_view.ISeniorityAwardsController.isNotificationClockOn (Runtime property descriptor)
- gui.impl.lobby.seniority_awards.seniority_awards_vehicles_view.ISeniorityAwardsController - **DECLARES_METHOD** -> gui.impl.lobby.seniority_awards.seniority_awards_vehicles_view.ISeniorityAwardsController.getCategoryForQuests (Runtime class dictionary)
- gui.impl.lobby.seniority_awards.seniority_awards_vehicles_view.ISeniorityAwardsController - **DECLARES_METHOD** -> gui.impl.lobby.seniority_awards.seniority_awards_vehicles_view.ISeniorityAwardsController.getSACoin (Runtime class dictionary)
- gui.impl.lobby.seniority_awards.seniority_awards_vehicles_view.ISeniorityAwardsController - **DECLARES_PROPERTY** -> gui.impl.lobby.seniority_awards.seniority_awards_vehicles_view.ISeniorityAwardsController.isVehicleSelectionAvailable (Runtime property descriptor)
- gui.impl.lobby.seniority_awards.seniority_awards_vehicles_view.ISeniorityAwardsController - **DECLARES_PROPERTY** -> gui.impl.lobby.seniority_awards.seniority_awards_vehicles_view.ISeniorityAwardsController.vehicleSelectionToken (Runtime property descriptor)
- gui.impl.lobby.seniority_awards.seniority_awards_vehicles_view.ISeniorityAwardsController - **DECLARES_PROPERTY** -> gui.impl.lobby.seniority_awards.seniority_awards_vehicles_view.ISeniorityAwardsController.isNeedToShowNotificationBullet (Runtime property descriptor)
- gui.impl.lobby.seniority_awards.seniority_awards_vehicles_view.ISeniorityAwardsController - **DECLARES_PROPERTY** -> gui.impl.lobby.seniority_awards.seniority_awards_vehicles_view.ISeniorityAwardsController.isRewardReceived (Runtime property descriptor)
- gui.impl.lobby.seniority_awards.seniority_awards_vehicles_view.ISeniorityAwardsController - **DECLARES_PROPERTY** -> gui.impl.lobby.seniority_awards.seniority_awards_vehicles_view.ISeniorityAwardsController.showRewardHangarNotification (Runtime property descriptor)
- gui.impl.lobby.seniority_awards.seniority_awards_vehicles_view.ISeniorityAwardsController - **DECLARES_PROPERTY** -> gui.impl.lobby.seniority_awards.seniority_awards_vehicles_view.ISeniorityAwardsController.yearTier (Runtime property descriptor)
- gui.impl.lobby.seniority_awards.seniority_awards_vehicles_view.ISeniorityAwardsController - **DECLARES_PROPERTY** -> gui.impl.lobby.seniority_awards.seniority_awards_vehicles_view.ISeniorityAwardsController.isAvailable (Runtime property descriptor)
- gui.impl.lobby.seniority_awards.seniority_awards_vehicles_view.ISeniorityAwardsController - **DECLARES_METHOD** -> gui.impl.lobby.seniority_awards.seniority_awards_vehicles_view.ISeniorityAwardsController.getVehicleSelectionRewards (Runtime class dictionary)
- gui.impl.lobby.seniority_awards.seniority_awards_vehicles_view.VehiclesForSelectionState - **INHERITS** -> enum.Enum (Runtime class __bases__)
- gui.impl.lobby.seniority_awards.seniority_awards_vehicles_view.VehiclesForSelectionState - **DECLARES_METHOD** -> gui.impl.lobby.seniority_awards.seniority_awards_vehicles_view.VehiclesForSelectionState._member_type_ (Runtime class dictionary)
- gui.impl.lobby.seniority_awards.seniority_awards_vehicles_view.SeniorityAwardsVehiclesViewModel - **INHERITS** -> frameworks.wulf.view.view_model.ViewModel (Runtime class __bases__)
- gui.impl.lobby.seniority_awards.seniority_awards_vehicles_view.SeniorityAwardsVehiclesViewModel - **DECLARES_METHOD** -> gui.impl.lobby.seniority_awards.seniority_awards_vehicles_view.SeniorityAwardsVehiclesViewModel.getShowWelcomeScreen (Runtime class dictionary)
- gui.impl.lobby.seniority_awards.seniority_awards_vehicles_view.SeniorityAwardsVehiclesViewModel - **DECLARES_METHOD** -> gui.impl.lobby.seniority_awards.seniority_awards_vehicles_view.SeniorityAwardsVehiclesViewModel.setCategory (Runtime class dictionary)
- gui.impl.lobby.seniority_awards.seniority_awards_vehicles_view.SeniorityAwardsVehiclesViewModel - **DECLARES_METHOD** -> gui.impl.lobby.seniority_awards.seniority_awards_vehicles_view.SeniorityAwardsVehiclesViewModel.getYears (Runtime class dictionary)
- gui.impl.lobby.seniority_awards.seniority_awards_vehicles_view.SeniorityAwardsVehiclesViewModel - **DECLARES_METHOD** -> gui.impl.lobby.seniority_awards.seniority_awards_vehicles_view.SeniorityAwardsVehiclesViewModel.setVehicles (Runtime class dictionary)
- gui.impl.lobby.seniority_awards.seniority_awards_vehicles_view.SeniorityAwardsVehiclesViewModel - **DECLARES_METHOD** -> gui.impl.lobby.seniority_awards.seniority_awards_vehicles_view.SeniorityAwardsVehiclesViewModel.setSpecialCurrencyCount (Runtime class dictionary)
- gui.impl.lobby.seniority_awards.seniority_awards_vehicles_view.SeniorityAwardsVehiclesViewModel - **DECLARES_METHOD** -> gui.impl.lobby.seniority_awards.seniority_awards_vehicles_view.SeniorityAwardsVehiclesViewModel.setShopOnOpenState (Runtime class dictionary)
- gui.impl.lobby.seniority_awards.seniority_awards_vehicles_view.SeniorityAwardsVehiclesViewModel - **DECLARES_METHOD** -> gui.impl.lobby.seniority_awards.seniority_awards_vehicles_view.SeniorityAwardsVehiclesViewModel.getViewState (Runtime class dictionary)
- gui.impl.lobby.seniority_awards.seniority_awards_vehicles_view.SeniorityAwardsVehiclesViewModel - **DECLARES_METHOD** -> gui.impl.lobby.seniority_awards.seniority_awards_vehicles_view.SeniorityAwardsVehiclesViewModel.getIsInitialFlow (Runtime class dictionary)
- gui.impl.lobby.seniority_awards.seniority_awards_vehicles_view.SeniorityAwardsVehiclesViewModel - **DECLARES_METHOD** -> gui.impl.lobby.seniority_awards.seniority_awards_vehicles_view.SeniorityAwardsVehiclesViewModel.getIsOtgRewardsAvailable (Runtime class dictionary)
- gui.impl.lobby.seniority_awards.seniority_awards_vehicles_view.SeniorityAwardsVehiclesViewModel - **DECLARES_METHOD** -> gui.impl.lobby.seniority_awards.seniority_awards_vehicles_view.SeniorityAwardsVehiclesViewModel.setIsOtgRewardsAvailable (Runtime class dictionary)
- gui.impl.lobby.seniority_awards.seniority_awards_vehicles_view.SeniorityAwardsVehiclesViewModel - **DECLARES_METHOD** -> gui.impl.lobby.seniority_awards.seniority_awards_vehicles_view.SeniorityAwardsVehiclesViewModel.setViewState (Runtime class dictionary)
- gui.impl.lobby.seniority_awards.seniority_awards_vehicles_view.SeniorityAwardsVehiclesViewModel - **DECLARES_METHOD** -> gui.impl.lobby.seniority_awards.seniority_awards_vehicles_view.SeniorityAwardsVehiclesViewModel.setAvailableRewardsCount (Runtime class dictionary)
- gui.impl.lobby.seniority_awards.seniority_awards_vehicles_view.SeniorityAwardsVehiclesViewModel - **DECLARES_METHOD** -> gui.impl.lobby.seniority_awards.seniority_awards_vehicles_view.SeniorityAwardsVehiclesViewModel.getAvailableRewardsCount (Runtime class dictionary)
- gui.impl.lobby.seniority_awards.seniority_awards_vehicles_view.SeniorityAwardsVehiclesViewModel - **DECLARES_METHOD** -> gui.impl.lobby.seniority_awards.seniority_awards_vehicles_view.SeniorityAwardsVehiclesViewModel.getVehiclesType (Runtime class dictionary)
- gui.impl.lobby.seniority_awards.seniority_awards_vehicles_view.SeniorityAwardsVehiclesViewModel - **DECLARES_METHOD** -> gui.impl.lobby.seniority_awards.seniority_awards_vehicles_view.SeniorityAwardsVehiclesViewModel.setYears (Runtime class dictionary)
- gui.impl.lobby.seniority_awards.seniority_awards_vehicles_view.SeniorityAwardsVehiclesViewModel - **DECLARES_METHOD** -> gui.impl.lobby.seniority_awards.seniority_awards_vehicles_view.SeniorityAwardsVehiclesViewModel.setShowWelcomeScreen (Runtime class dictionary)
- gui.impl.lobby.seniority_awards.seniority_awards_vehicles_view.SeniorityAwardsVehiclesViewModel - **DECLARES_METHOD** -> gui.impl.lobby.seniority_awards.seniority_awards_vehicles_view.SeniorityAwardsVehiclesViewModel.getCategory (Runtime class dictionary)
- gui.impl.lobby.seniority_awards.seniority_awards_vehicles_view.SeniorityAwardsVehiclesViewModel - **DECLARES_METHOD** -> gui.impl.lobby.seniority_awards.seniority_awards_vehicles_view.SeniorityAwardsVehiclesViewModel.getMaxCategory (Runtime class dictionary)
- gui.impl.lobby.seniority_awards.seniority_awards_vehicles_view.SeniorityAwardsVehiclesViewModel - **DECLARES_METHOD** -> gui.impl.lobby.seniority_awards.seniority_awards_vehicles_view.SeniorityAwardsVehiclesViewModel.setIsInitialFlow (Runtime class dictionary)
- gui.impl.lobby.seniority_awards.seniority_awards_vehicles_view.SeniorityAwardsVehiclesViewModel - **DECLARES_METHOD** -> gui.impl.lobby.seniority_awards.seniority_awards_vehicles_view.SeniorityAwardsVehiclesViewModel._initialize (Runtime class dictionary)
- gui.impl.lobby.seniority_awards.seniority_awards_vehicles_view.SeniorityAwardsVehiclesViewModel - **DECLARES_METHOD** -> gui.impl.lobby.seniority_awards.seniority_awards_vehicles_view.SeniorityAwardsVehiclesViewModel.getVehicles (Runtime class dictionary)
- gui.impl.lobby.seniority_awards.seniority_awards_vehicles_view.SeniorityAwardsVehiclesViewModel - **DECLARES_METHOD** -> gui.impl.lobby.seniority_awards.seniority_awards_vehicles_view.SeniorityAwardsVehiclesViewModel.getSpecialCurrencyCount (Runtime class dictionary)
- gui.impl.lobby.seniority_awards.seniority_awards_vehicles_view.SeniorityAwardsVehiclesViewModel - **DECLARES_METHOD** -> gui.impl.lobby.seniority_awards.seniority_awards_vehicles_view.SeniorityAwardsVehiclesViewModel.getShopOnOpenState (Runtime class dictionary)
- gui.impl.lobby.seniority_awards.seniority_awards_vehicles_view.SeniorityAwardsVehiclesViewModel - **DECLARES_METHOD** -> gui.impl.lobby.seniority_awards.seniority_awards_vehicles_view.SeniorityAwardsVehiclesViewModel.setMaxCategory (Runtime class dictionary)
- gui.impl.lobby.seniority_awards.seniority_awards_vehicles_view - **IMPORTS** -> gui.shared.event_dispatcher (Runtime module namespace reference)
- gui.impl.lobby.seniority_awards.seniority_awards_vehicles_view.Waiting - **INHERITS** -> __builtin__.object (Runtime class __bases__)
- gui.impl.lobby.seniority_awards.seniority_awards_vehicles_view.Waiting - **DECLARES_METHOD** -> gui.impl.lobby.seniority_awards.seniority_awards_vehicles_view.Waiting.cancelCallback (Runtime class dictionary)
- gui.impl.lobby.seniority_awards.seniority_awards_vehicles_view.Waiting - **DECLARES_METHOD** -> gui.impl.lobby.seniority_awards.seniority_awards_vehicles_view.Waiting.isOpened (Runtime class dictionary)
- gui.impl.lobby.seniority_awards.seniority_awards_vehicles_view.Waiting - **DECLARES_METHOD** -> gui.impl.lobby.seniority_awards.seniority_awards_vehicles_view.Waiting.rollback (Runtime class dictionary)
- gui.impl.lobby.seniority_awards.seniority_awards_vehicles_view.Waiting - **DECLARES_METHOD** -> gui.impl.lobby.seniority_awards.seniority_awards_vehicles_view.Waiting.show (Runtime class dictionary)
- gui.impl.lobby.seniority_awards.seniority_awards_vehicles_view.Waiting - **DECLARES_METHOD** -> gui.impl.lobby.seniority_awards.seniority_awards_vehicles_view.Waiting.isResumeLocked (Runtime class dictionary)
- gui.impl.lobby.seniority_awards.seniority_awards_vehicles_view.Waiting - **DECLARES_METHOD** -> gui.impl.lobby.seniority_awards.seniority_awards_vehicles_view.Waiting.snapshort (Runtime class dictionary)
- gui.impl.lobby.seniority_awards.seniority_awards_vehicles_view.Waiting - **DECLARES_METHOD** -> gui.impl.lobby.seniority_awards.seniority_awards_vehicles_view.Waiting.close (Runtime class dictionary)
- gui.impl.lobby.seniority_awards.seniority_awards_vehicles_view.Waiting - **DECLARES_METHOD** -> gui.impl.lobby.seniority_awards.seniority_awards_vehicles_view.Waiting.hide (Runtime class dictionary)
- gui.impl.lobby.seniority_awards.seniority_awards_vehicles_view.Waiting - **DECLARES_METHOD** -> gui.impl.lobby.seniority_awards.seniority_awards_vehicles_view.Waiting.getSuspendedWaiting (Runtime class dictionary)
- gui.impl.lobby.seniority_awards.seniority_awards_vehicles_view.Waiting - **DECLARES_METHOD** -> gui.impl.lobby.seniority_awards.seniority_awards_vehicles_view.Waiting.resume (Runtime class dictionary)
- gui.impl.lobby.seniority_awards.seniority_awards_vehicles_view.Waiting - **DECLARES_METHOD** -> gui.impl.lobby.seniority_awards.seniority_awards_vehicles_view.Waiting.isSuspended (Runtime class dictionary)
- gui.impl.lobby.seniority_awards.seniority_awards_vehicles_view.Waiting - **DECLARES_METHOD** -> gui.impl.lobby.seniority_awards.seniority_awards_vehicles_view.Waiting.isVisible (Runtime class dictionary)
- gui.impl.lobby.seniority_awards.seniority_awards_vehicles_view.Waiting - **DECLARES_METHOD** -> gui.impl.lobby.seniority_awards.seniority_awards_vehicles_view.Waiting.suspend (Runtime class dictionary)
- gui.impl.lobby.seniority_awards.seniority_awards_vehicles_view.Waiting - **DECLARES_METHOD** -> gui.impl.lobby.seniority_awards.seniority_awards_vehicles_view.Waiting.getWaiting (Runtime class dictionary)
- gui.impl.lobby.seniority_awards.seniority_awards_vehicles_view.Waiting - **DECLARES_METHOD** -> gui.impl.lobby.seniority_awards.seniority_awards_vehicles_view.Waiting.getWaitingView (Runtime class dictionary)
- gui.impl.lobby.seniority_awards.seniority_awards_vehicles_view.Waiting - **DECLARES_METHOD** -> gui.impl.lobby.seniority_awards.seniority_awards_vehicles_view.Waiting._Waiting__getWaiting (Runtime class dictionary)
- gui.impl.lobby.seniority_awards.seniority_awards_vehicles_view - **IMPORTS** -> gui.impl.backport (Runtime module namespace reference)
- gui.impl.lobby.seniority_awards.seniority_awards_vehicles_view.TimeoutError - **INHERITS** -> soft_exception.SoftException (Runtime class __bases__)
- gui.impl.lobby.seniority_awards.seniority_awards_vehicles_view.Vehicle - **INHERITS** -> gui.shared.gui_items.fitting_item.FittingItem (Runtime class __bases__)
- gui.impl.lobby.seniority_awards.seniority_awards_vehicles_view.Vehicle - **DECLARES_PROPERTY** -> gui.impl.lobby.seniority_awards.seniority_awards_vehicles_view.Vehicle.typeDescr (Runtime property descriptor)
- gui.impl.lobby.seniority_awards.seniority_awards_vehicles_view.Vehicle - **DECLARES_PROPERTY** -> gui.impl.lobby.seniority_awards.seniority_awards_vehicles_view.Vehicle.isAutoReturn (Runtime property descriptor)
- gui.impl.lobby.seniority_awards.seniority_awards_vehicles_view.Vehicle - **DECLARES_PROPERTY** -> gui.impl.lobby.seniority_awards.seniority_awards_vehicles_view.Vehicle.ignoreRoleIncompatibility (Runtime property descriptor)
- gui.impl.lobby.seniority_awards.seniority_awards_vehicles_view.Vehicle - **DECLARES_PROPERTY** -> gui.impl.lobby.seniority_awards.seniority_awards_vehicles_view.Vehicle.hasTurrets (Runtime property descriptor)
- gui.impl.lobby.seniority_awards.seniority_awards_vehicles_view.Vehicle - **DECLARES_METHOD** -> gui.impl.lobby.seniority_awards.seniority_awards_vehicles_view.Vehicle._calcSellPrice (Runtime class dictionary)
- gui.impl.lobby.seniority_awards.seniority_awards_vehicles_view.Vehicle - **DECLARES_PROPERTY** -> gui.impl.lobby.seniority_awards.seniority_awards_vehicles_view.Vehicle.roleLabel (Runtime property descriptor)
- gui.impl.lobby.seniority_awards.seniority_awards_vehicles_view.Vehicle - **DECLARES_PROPERTY** -> gui.impl.lobby.seniority_awards.seniority_awards_vehicles_view.Vehicle.radio (Runtime property descriptor)
- gui.impl.lobby.seniority_awards.seniority_awards_vehicles_view.Vehicle - **DECLARES_PROPERTY** -> gui.impl.lobby.seniority_awards.seniority_awards_vehicles_view.Vehicle.isRentPromotion (Runtime property descriptor)
- gui.impl.lobby.seniority_awards.seniority_awards_vehicles_view.Vehicle - **DECLARES_PROPERTY** -> gui.impl.lobby.seniority_awards.seniority_awards_vehicles_view.Vehicle.lastCrew (Runtime property descriptor)
- gui.impl.lobby.seniority_awards.seniority_awards_vehicles_view.Vehicle - **DECLARES_PROPERTY** -> gui.impl.lobby.seniority_awards.seniority_awards_vehicles_view.Vehicle.tradeOffPriceFactor (Runtime property descriptor)
- gui.impl.lobby.seniority_awards.seniority_awards_vehicles_view.Vehicle - **DECLARES_METHOD** -> gui.impl.lobby.seniority_awards.seniority_awards_vehicles_view.Vehicle._getShortInfo (Runtime class dictionary)
- gui.impl.lobby.seniority_awards.seniority_awards_vehicles_view.Vehicle - **DECLARES_METHOD** -> gui.impl.lobby.seniority_awards.seniority_awards_vehicles_view.Vehicle.isGroupReady (Runtime class dictionary)
- gui.impl.lobby.seniority_awards.seniority_awards_vehicles_view.Vehicle - **DECLARES_METHOD** -> gui.impl.lobby.seniority_awards.seniority_awards_vehicles_view.Vehicle._Vehicle__calcMinMaxRentDuration (Runtime class dictionary)
- gui.impl.lobby.seniority_awards.seniority_awards_vehicles_view.Vehicle - **DECLARES_PROPERTY** -> gui.impl.lobby.seniority_awards.seniority_awards_vehicles_view.Vehicle.isLocked (Runtime property descriptor)
- gui.impl.lobby.seniority_awards.seniority_awards_vehicles_view.Vehicle - **DECLARES_PROPERTY** -> gui.impl.lobby.seniority_awards.seniority_awards_vehicles_view.Vehicle.isReadyToTradeOff (Runtime property descriptor)
- gui.impl.lobby.seniority_awards.seniority_awards_vehicles_view.Vehicle - **DECLARES_PROPERTY** -> gui.impl.lobby.seniority_awards.seniority_awards_vehicles_view.Vehicle.longDescriptionSpecial (Runtime property descriptor)
- gui.impl.lobby.seniority_awards.seniority_awards_vehicles_view.Vehicle - **DECLARES_METHOD** -> gui.impl.lobby.seniority_awards.seniority_awards_vehicles_view.Vehicle.getExtraIconInfo (Runtime class dictionary)
- gui.impl.lobby.seniority_awards.seniority_awards_vehicles_view.Vehicle - **DECLARES_PROPERTY** -> gui.impl.lobby.seniority_awards.seniority_awards_vehicles_view.Vehicle.roleActions (Runtime property descriptor)
- gui.impl.lobby.seniority_awards.seniority_awards_vehicles_view.Vehicle - **DECLARES_PROPERTY** -> gui.impl.lobby.seniority_awards.seniority_awards_vehicles_view.Vehicle.isOnlyForEpicBattles (Runtime property descriptor)
- gui.impl.lobby.seniority_awards.seniority_awards_vehicles_view.Vehicle - **DECLARES_METHOD** -> gui.impl.lobby.seniority_awards.seniority_awards_vehicles_view.Vehicle.getBuiltInEquipmentIDs (Runtime class dictionary)
- gui.impl.lobby.seniority_awards.seniority_awards_vehicles_view.Vehicle - **DECLARES_PROPERTY** -> gui.impl.lobby.seniority_awards.seniority_awards_vehicles_view.Vehicle.consumables (Runtime property descriptor)
- gui.impl.lobby.seniority_awards.seniority_awards_vehicles_view.Vehicle - **DECLARES_PROPERTY** -> gui.impl.lobby.seniority_awards.seniority_awards_vehicles_view.Vehicle.rentalIsActive (Runtime property descriptor)
- gui.impl.lobby.seniority_awards.seniority_awards_vehicles_view.Vehicle - **DECLARES_PROPERTY** -> gui.impl.lobby.seniority_awards.seniority_awards_vehicles_view.Vehicle.searchableShortUserName (Runtime property descriptor)
- gui.impl.lobby.seniority_awards.seniority_awards_vehicles_view.Vehicle - **DECLARES_PROPERTY** -> gui.impl.lobby.seniority_awards.seniority_awards_vehicles_view.Vehicle.settings (Runtime property descriptor)
- gui.impl.lobby.seniority_awards.seniority_awards_vehicles_view.Vehicle - **DECLARES_PROPERTY** -> gui.impl.lobby.seniority_awards.seniority_awards_vehicles_view.Vehicle.gun (Runtime property descriptor)
- gui.impl.lobby.seniority_awards.seniority_awards_vehicles_view.Vehicle - **DECLARES_METHOD** -> gui.impl.lobby.seniority_awards.seniority_awards_vehicles_view.Vehicle.initCrew (Runtime class dictionary)
- gui.impl.lobby.seniority_awards.seniority_awards_vehicles_view.Vehicle - **DECLARES_METHOD** -> gui.impl.lobby.seniority_awards.seniority_awards_vehicles_view.Vehicle.isRestoreAvailable (Runtime class dictionary)
- gui.impl.lobby.seniority_awards.seniority_awards_vehicles_view.Vehicle - **DECLARES_METHOD** -> gui.impl.lobby.seniority_awards.seniority_awards_vehicles_view.Vehicle.VEHICLE_STATE (Runtime class dictionary)
- gui.impl.lobby.seniority_awards.seniority_awards_vehicles_view.Vehicle - **DECLARES_METHOD** -> gui.impl.lobby.seniority_awards.seniority_awards_vehicles_view.Vehicle.getAutoUnlockedItemsMap (Runtime class dictionary)
- gui.impl.lobby.seniority_awards.seniority_awards_vehicles_view.Vehicle - **DECLARES_METHOD** -> gui.impl.lobby.seniority_awards.seniority_awards_vehicles_view.Vehicle.getAnchors (Runtime class dictionary)
- gui.impl.lobby.seniority_awards.seniority_awards_vehicles_view.Vehicle - **DECLARES_METHOD** -> gui.impl.lobby.seniority_awards.seniority_awards_vehicles_view.Vehicle._Vehicle__createModules (Runtime class dictionary)
- gui.impl.lobby.seniority_awards.seniority_awards_vehicles_view.Vehicle - **DECLARES_PROPERTY** -> gui.impl.lobby.seniority_awards.seniority_awards_vehicles_view.Vehicle.clanLock (Runtime property descriptor)
- gui.impl.lobby.seniority_awards.seniority_awards_vehicles_view.Vehicle - **DECLARES_PROPERTY** -> gui.impl.lobby.seniority_awards.seniority_awards_vehicles_view.Vehicle.optDevices (Runtime property descriptor)
- gui.impl.lobby.seniority_awards.seniority_awards_vehicles_view.Vehicle - **DECLARES_PROPERTY** -> gui.impl.lobby.seniority_awards.seniority_awards_vehicles_view.Vehicle.postProgression (Runtime property descriptor)
- gui.impl.lobby.seniority_awards.seniority_awards_vehicles_view.Vehicle - **DECLARES_METHOD** -> gui.impl.lobby.seniority_awards.seniority_awards_vehicles_view.Vehicle.getDisclaimerUrl (Runtime class dictionary)
- gui.impl.lobby.seniority_awards.seniority_awards_vehicles_view.Vehicle - **DECLARES_METHOD** -> gui.impl.lobby.seniority_awards.seniority_awards_vehicles_view.Vehicle.installPostProgressionItem (Runtime class dictionary)
- gui.impl.lobby.seniority_awards.seniority_awards_vehicles_view.Vehicle - **DECLARES_PROPERTY** -> gui.impl.lobby.seniority_awards.seniority_awards_vehicles_view.Vehicle.isPostProgressionExists (Runtime property descriptor)
- gui.impl.lobby.seniority_awards.seniority_awards_vehicles_view.Vehicle - **DECLARES_PROPERTY** -> gui.impl.lobby.seniority_awards.seniority_awards_vehicles_view.Vehicle.isWheeledTech (Runtime property descriptor)
- gui.impl.lobby.seniority_awards.seniority_awards_vehicles_view.Vehicle - **DECLARES_METHOD** -> gui.impl.lobby.seniority_awards.seniority_awards_vehicles_view.Vehicle._Vehicle__initAnchors (Runtime class dictionary)
- gui.impl.lobby.seniority_awards.seniority_awards_vehicles_view.Vehicle - **DECLARES_METHOD** -> gui.impl.lobby.seniority_awards.seniority_awards_vehicles_view.Vehicle._Vehicle__getEmptyOutfitComponent (Runtime class dictionary)
- gui.impl.lobby.seniority_awards.seniority_awards_vehicles_view.Vehicle - **DECLARES_PROPERTY** -> gui.impl.lobby.seniority_awards.seniority_awards_vehicles_view.Vehicle.tags (Runtime property descriptor)
- gui.impl.lobby.seniority_awards.seniority_awards_vehicles_view.Vehicle - **DECLARES_METHOD** -> gui.impl.lobby.seniority_awards.seniority_awards_vehicles_view.Vehicle._buildCrew (Runtime class dictionary)
- gui.impl.lobby.seniority_awards.seniority_awards_vehicles_view.Vehicle - **DECLARES_PROPERTY** -> gui.impl.lobby.seniority_awards.seniority_awards_vehicles_view.Vehicle.searchableUserName (Runtime property descriptor)
- gui.impl.lobby.seniority_awards.seniority_awards_vehicles_view.Vehicle - **DECLARES_PROPERTY** -> gui.impl.lobby.seniority_awards.seniority_awards_vehicles_view.Vehicle.isSelected (Runtime property descriptor)
- gui.impl.lobby.seniority_awards.seniority_awards_vehicles_view.Vehicle - **DECLARES_PROPERTY** -> gui.impl.lobby.seniority_awards.seniority_awards_vehicles_view.Vehicle.isPostProgressionActive (Runtime property descriptor)
- gui.impl.lobby.seniority_awards.seniority_awards_vehicles_view.Vehicle - **DECLARES_METHOD** -> gui.impl.lobby.seniority_awards.seniority_awards_vehicles_view.Vehicle.mayRent (Runtime class dictionary)
- gui.impl.lobby.seniority_awards.seniority_awards_vehicles_view.Vehicle - **DECLARES_METHOD** -> gui.impl.lobby.seniority_awards.seniority_awards_vehicles_view.Vehicle.getNewC11nItems (Runtime class dictionary)
- gui.impl.lobby.seniority_awards.seniority_awards_vehicles_view.Vehicle - **DECLARES_PROPERTY** -> gui.impl.lobby.seniority_awards.seniority_awards_vehicles_view.Vehicle.hasNationGroup (Runtime property descriptor)
- gui.impl.lobby.seniority_awards.seniority_awards_vehicles_view.Vehicle - **DECLARES_PROPERTY** -> gui.impl.lobby.seniority_awards.seniority_awards_vehicles_view.Vehicle.miscAttrs (Runtime property descriptor)
- gui.impl.lobby.seniority_awards.seniority_awards_vehicles_view.Vehicle - **DECLARES_METHOD** -> gui.impl.lobby.seniority_awards.seniority_awards_vehicles_view.Vehicle.setOutfits (Runtime class dictionary)
- gui.impl.lobby.seniority_awards.seniority_awards_vehicles_view.Vehicle - **DECLARES_PROPERTY** -> gui.impl.lobby.seniority_awards.seniority_awards_vehicles_view.Vehicle.isEvent (Runtime property descriptor)
- gui.impl.lobby.seniority_awards.seniority_awards_vehicles_view.Vehicle - **DECLARES_PROPERTY** -> gui.impl.lobby.seniority_awards.seniority_awards_vehicles_view.Vehicle.isOnlyForBattleRoyaleBattles (Runtime property descriptor)
- gui.impl.lobby.seniority_awards.seniority_awards_vehicles_view.Vehicle - **DECLARES_METHOD** -> gui.impl.lobby.seniority_awards.seniority_awards_vehicles_view.Vehicle.getOutfitComponent (Runtime class dictionary)
- gui.impl.lobby.seniority_awards.seniority_awards_vehicles_view.Vehicle - **DECLARES_PROPERTY** -> gui.impl.lobby.seniority_awards.seniority_awards_vehicles_view.Vehicle.isPurchased (Runtime property descriptor)
- gui.impl.lobby.seniority_awards.seniority_awards_vehicles_view.Vehicle - **DECLARES_METHOD** -> gui.impl.lobby.seniority_awards.seniority_awards_vehicles_view.Vehicle.hasOutfitWithItems (Runtime class dictionary)
- gui.impl.lobby.seniority_awards.seniority_awards_vehicles_view.Vehicle - **DECLARES_PROPERTY** -> gui.impl.lobby.seniority_awards.seniority_awards_vehicles_view.Vehicle.isAutoRepair (Runtime property descriptor)
- gui.impl.lobby.seniority_awards.seniority_awards_vehicles_view.Vehicle - **DECLARES_PROPERTY** -> gui.impl.lobby.seniority_awards.seniority_awards_vehicles_view.Vehicle.chassis (Runtime property descriptor)
- gui.impl.lobby.seniority_awards.seniority_awards_vehicles_view.Vehicle - **DECLARES_METHOD** -> gui.impl.lobby.seniority_awards.seniority_awards_vehicles_view.Vehicle.isAutoLoadFull (Runtime class dictionary)
- gui.impl.lobby.seniority_awards.seniority_awards_vehicles_view.Vehicle - **DECLARES_PROPERTY** -> gui.impl.lobby.seniority_awards.seniority_awards_vehicles_view.Vehicle.typeBigIconResource (Runtime property descriptor)
- gui.impl.lobby.seniority_awards.seniority_awards_vehicles_view.Vehicle - **DECLARES_PROPERTY** -> gui.impl.lobby.seniority_awards.seniority_awards_vehicles_view.Vehicle.bonuses (Runtime property descriptor)
- gui.impl.lobby.seniority_awards.seniority_awards_vehicles_view.Vehicle - **DECLARES_METHOD** -> gui.impl.lobby.seniority_awards.seniority_awards_vehicles_view.Vehicle.getC11nItemsNoveltyCounter (Runtime class dictionary)
- gui.impl.lobby.seniority_awards.seniority_awards_vehicles_view.Vehicle - **DECLARES_METHOD** -> gui.impl.lobby.seniority_awards.seniority_awards_vehicles_view.Vehicle._compare (Runtime class dictionary)
- gui.impl.lobby.seniority_awards.seniority_awards_vehicles_view.Vehicle - **DECLARES_PROPERTY** -> gui.impl.lobby.seniority_awards.seniority_awards_vehicles_view.Vehicle.isTelecomRent (Runtime property descriptor)
- gui.impl.lobby.seniority_awards.seniority_awards_vehicles_view.Vehicle - **DECLARES_PROPERTY** -> gui.impl.lobby.seniority_awards.seniority_awards_vehicles_view.Vehicle.buyPrices (Runtime property descriptor)
- gui.impl.lobby.seniority_awards.seniority_awards_vehicles_view.Vehicle - **DECLARES_PROPERTY** -> gui.impl.lobby.seniority_awards.seniority_awards_vehicles_view.Vehicle.isTradeOffAvailable (Runtime property descriptor)
- gui.impl.lobby.seniority_awards.seniority_awards_vehicles_view.Vehicle - **DECLARES_PROPERTY** -> gui.impl.lobby.seniority_awards.seniority_awards_vehicles_view.Vehicle.isStorageHidden (Runtime property descriptor)
- gui.impl.lobby.seniority_awards.seniority_awards_vehicles_view.Vehicle - **DECLARES_PROPERTY** -> gui.impl.lobby.seniority_awards.seniority_awards_vehicles_view.Vehicle.canSell (Runtime property descriptor)
- gui.impl.lobby.seniority_awards.seniority_awards_vehicles_view.Vehicle - **DECLARES_PROPERTY** -> gui.impl.lobby.seniority_awards.seniority_awards_vehicles_view.Vehicle.tradeOffPrice (Runtime property descriptor)
- gui.impl.lobby.seniority_awards.seniority_awards_vehicles_view.Vehicle - **DECLARES_PROPERTY** -> gui.impl.lobby.seniority_awards.seniority_awards_vehicles_view.Vehicle.isWotPlus (Runtime property descriptor)
- gui.impl.lobby.seniority_awards.seniority_awards_vehicles_view.Vehicle - **DECLARES_METHOD** -> gui.impl.lobby.seniority_awards.seniority_awards_vehicles_view.Vehicle.checkUndamagedState (Runtime class dictionary)
- gui.impl.lobby.seniority_awards.seniority_awards_vehicles_view.Vehicle - **DECLARES_PROPERTY** -> gui.impl.lobby.seniority_awards.seniority_awards_vehicles_view.Vehicle.turret (Runtime property descriptor)
- gui.impl.lobby.seniority_awards.seniority_awards_vehicles_view.Vehicle - **DECLARES_PROPERTY** -> gui.impl.lobby.seniority_awards.seniority_awards_vehicles_view.Vehicle.isInBattle (Runtime property descriptor)
- gui.impl.lobby.seniority_awards.seniority_awards_vehicles_view.Vehicle - **DECLARES_METHOD** -> gui.impl.lobby.seniority_awards.seniority_awards_vehicles_view.Vehicle.getGUIEmblemID (Runtime class dictionary)
- gui.impl.lobby.seniority_awards.seniority_awards_vehicles_view.Vehicle - **DECLARES_PROPERTY** -> gui.impl.lobby.seniority_awards.seniority_awards_vehicles_view.Vehicle.isEpicActionVehicle (Runtime property descriptor)
- gui.impl.lobby.seniority_awards.seniority_awards_vehicles_view.Vehicle - **DECLARES_PROPERTY** -> gui.impl.lobby.seniority_awards.seniority_awards_vehicles_view.Vehicle.lock (Runtime property descriptor)
- gui.impl.lobby.seniority_awards.seniority_awards_vehicles_view.Vehicle - **DECLARES_PROPERTY** -> gui.impl.lobby.seniority_awards.seniority_awards_vehicles_view.Vehicle.shortDescriptionSpecial (Runtime property descriptor)
- gui.impl.lobby.seniority_awards.seniority_awards_vehicles_view.Vehicle - **DECLARES_PROPERTY** -> gui.impl.lobby.seniority_awards.seniority_awards_vehicles_view.Vehicle.isCollectible (Runtime property descriptor)
- gui.impl.lobby.seniority_awards.seniority_awards_vehicles_view.Vehicle - **DECLARES_PROPERTY** -> gui.impl.lobby.seniority_awards.seniority_awards_vehicles_view.Vehicle.type (Runtime property descriptor)
- gui.impl.lobby.seniority_awards.seniority_awards_vehicles_view.Vehicle - **DECLARES_PROPERTY** -> gui.impl.lobby.seniority_awards.seniority_awards_vehicles_view.Vehicle.engine (Runtime property descriptor)
- gui.impl.lobby.seniority_awards.seniority_awards_vehicles_view.Vehicle - **DECLARES_PROPERTY** -> gui.impl.lobby.seniority_awards.seniority_awards_vehicles_view.Vehicle.rotationGroupIdx (Runtime property descriptor)
- gui.impl.lobby.seniority_awards.seniority_awards_vehicles_view.Vehicle - **DECLARES_PROPERTY** -> gui.impl.lobby.seniority_awards.seniority_awards_vehicles_view.Vehicle.isInUnit (Runtime property descriptor)
- gui.impl.lobby.seniority_awards.seniority_awards_vehicles_view.Vehicle - **DECLARES_METHOD** -> gui.impl.lobby.seniority_awards.seniority_awards_vehicles_view.Vehicle.getPersonalDiscountPrice (Runtime class dictionary)
- gui.impl.lobby.seniority_awards.seniority_awards_vehicles_view.Vehicle - **DECLARES_PROPERTY** -> gui.impl.lobby.seniority_awards.seniority_awards_vehicles_view.Vehicle.iconContour (Runtime property descriptor)
- gui.impl.lobby.seniority_awards.seniority_awards_vehicles_view.Vehicle - **DECLARES_METHOD** -> gui.impl.lobby.seniority_awards.seniority_awards_vehicles_view.Vehicle.getPerfectCrew (Runtime class dictionary)
- gui.impl.lobby.seniority_awards.seniority_awards_vehicles_view.Vehicle - **DECLARES_PROPERTY** -> gui.impl.lobby.seniority_awards.seniority_awards_vehicles_view.Vehicle.battleBoosters (Runtime property descriptor)
- gui.impl.lobby.seniority_awards.seniority_awards_vehicles_view.Vehicle - **DECLARES_METHOD** -> gui.impl.lobby.seniority_awards.seniority_awards_vehicles_view.Vehicle._Vehicle__calcSellPrice (Runtime class dictionary)
- gui.impl.lobby.seniority_awards.seniority_awards_vehicles_view.Vehicle - **DECLARES_PROPERTY** -> gui.impl.lobby.seniority_awards.seniority_awards_vehicles_view.Vehicle.repairCost (Runtime property descriptor)
- gui.impl.lobby.seniority_awards.seniority_awards_vehicles_view.Vehicle - **DECLARES_PROPERTY** -> gui.impl.lobby.seniority_awards.seniority_awards_vehicles_view.Vehicle.canNotBeSold (Runtime property descriptor)
- gui.impl.lobby.seniority_awards.seniority_awards_vehicles_view.Vehicle - **DECLARES_PROPERTY** -> gui.impl.lobby.seniority_awards.seniority_awards_vehicles_view.Vehicle.isOnlyForClanWarsBattles (Runtime property descriptor)
- gui.impl.lobby.seniority_awards.seniority_awards_vehicles_view.Vehicle - **DECLARES_PROPERTY** -> gui.impl.lobby.seniority_awards.seniority_awards_vehicles_view.Vehicle.setupLayouts (Runtime property descriptor)
- gui.impl.lobby.seniority_awards.seniority_awards_vehicles_view.Vehicle - **DECLARES_PROPERTY** -> gui.impl.lobby.seniority_awards.seniority_awards_vehicles_view.Vehicle.isRotationGroupLocked (Runtime property descriptor)
- gui.impl.lobby.seniority_awards.seniority_awards_vehicles_view.Vehicle - **DECLARES_METHOD** -> gui.impl.lobby.seniority_awards.seniority_awards_vehicles_view.Vehicle.getMechanics (Runtime class dictionary)
- gui.impl.lobby.seniority_awards.seniority_awards_vehicles_view.Vehicle - **DECLARES_PROPERTY** -> gui.impl.lobby.seniority_awards.seniority_awards_vehicles_view.Vehicle.isSeasonRent (Runtime property descriptor)
- gui.impl.lobby.seniority_awards.seniority_awards_vehicles_view.Vehicle - **DECLARES_PROPERTY** -> gui.impl.lobby.seniority_awards.seniority_awards_vehicles_view.Vehicle.discountPercentage (Runtime property descriptor)
- gui.impl.lobby.seniority_awards.seniority_awards_vehicles_view.Vehicle - **DECLARES_PROPERTY** -> gui.impl.lobby.seniority_awards.seniority_awards_vehicles_view.Vehicle.isEarnCrystals (Runtime property descriptor)
- gui.impl.lobby.seniority_awards.seniority_awards_vehicles_view.Vehicle - **DECLARES_METHOD** -> gui.impl.lobby.seniority_awards.seniority_awards_vehicles_view.Vehicle.getCrewWithoutAllSkills (Runtime class dictionary)
- gui.impl.lobby.seniority_awards.seniority_awards_vehicles_view.Vehicle - **DECLARES_PROPERTY** -> gui.impl.lobby.seniority_awards.seniority_awards_vehicles_view.Vehicle.isNationChangeAvailable (Runtime property descriptor)
- gui.impl.lobby.seniority_awards.seniority_awards_vehicles_view.Vehicle - **DECLARES_PROPERTY** -> gui.impl.lobby.seniority_awards.seniority_awards_vehicles_view.Vehicle.hasConsumables (Runtime property descriptor)
- gui.impl.lobby.seniority_awards.seniority_awards_vehicles_view.Vehicle - **DECLARES_PROPERTY** -> gui.impl.lobby.seniority_awards.seniority_awards_vehicles_view.Vehicle.isAwaitingBattle (Runtime property descriptor)
- gui.impl.lobby.seniority_awards.seniority_awards_vehicles_view.Vehicle - **DECLARES_METHOD** -> gui.impl.lobby.seniority_awards.seniority_awards_vehicles_view.Vehicle._parserOptDevs (Runtime class dictionary)
- gui.impl.lobby.seniority_awards.seniority_awards_vehicles_view.Vehicle - **DECLARES_METHOD** -> gui.impl.lobby.seniority_awards.seniority_awards_vehicles_view.Vehicle.isCustomizationEnabled (Runtime class dictionary)
- gui.impl.lobby.seniority_awards.seniority_awards_vehicles_view.Vehicle - **DECLARES_PROPERTY** -> gui.impl.lobby.seniority_awards.seniority_awards_vehicles_view.Vehicle.roleActionsLabels (Runtime property descriptor)
- gui.impl.lobby.seniority_awards.seniority_awards_vehicles_view.Vehicle - **DECLARES_PROPERTY** -> gui.impl.lobby.seniority_awards.seniority_awards_vehicles_view.Vehicle.isReadyToFight (Runtime property descriptor)
- gui.impl.lobby.seniority_awards.seniority_awards_vehicles_view.Vehicle - **DECLARES_PROPERTY** -> gui.impl.lobby.seniority_awards.seniority_awards_vehicles_view.Vehicle.isScout (Runtime property descriptor)
- gui.impl.lobby.seniority_awards.seniority_awards_vehicles_view.Vehicle - **DECLARES_METHOD** -> gui.impl.lobby.seniority_awards.seniority_awards_vehicles_view.Vehicle.isRoleSlotExists (Runtime class dictionary)
- gui.impl.lobby.seniority_awards.seniority_awards_vehicles_view.Vehicle - **DECLARES_PROPERTY** -> gui.impl.lobby.seniority_awards.seniority_awards_vehicles_view.Vehicle.restorePrice (Runtime property descriptor)
- gui.impl.lobby.seniority_awards.seniority_awards_vehicles_view.Vehicle - **DECLARES_METHOD** -> gui.impl.lobby.seniority_awards.seniority_awards_vehicles_view.Vehicle.getEliteStatusProgress (Runtime class dictionary)
- gui.impl.lobby.seniority_awards.seniority_awards_vehicles_view.Vehicle - **DECLARES_METHOD** -> gui.impl.lobby.seniority_awards.seniority_awards_vehicles_view.Vehicle.getSimilarCrew (Runtime class dictionary)
- gui.impl.lobby.seniority_awards.seniority_awards_vehicles_view.Vehicle - **DECLARES_PROPERTY** -> gui.impl.lobby.seniority_awards.seniority_awards_vehicles_view.Vehicle.isFreeXpReserve (Runtime property descriptor)
- gui.impl.lobby.seniority_awards.seniority_awards_vehicles_view.Vehicle - **DECLARES_PROPERTY** -> gui.impl.lobby.seniority_awards.seniority_awards_vehicles_view.Vehicle._Vehicle__prbDispatcher (Runtime property descriptor)
- gui.impl.lobby.seniority_awards.seniority_awards_vehicles_view.Vehicle - **DECLARES_METHOD** -> gui.impl.lobby.seniority_awards.seniority_awards_vehicles_view.Vehicle.hasBonusCamo (Runtime class dictionary)
- gui.impl.lobby.seniority_awards.seniority_awards_vehicles_view.Vehicle - **DECLARES_PROPERTY** -> gui.impl.lobby.seniority_awards.seniority_awards_vehicles_view.Vehicle.typeOfLockingArena (Runtime property descriptor)
- gui.impl.lobby.seniority_awards.seniority_awards_vehicles_view.Vehicle - **DECLARES_METHOD** -> gui.impl.lobby.seniority_awards.seniority_awards_vehicles_view.Vehicle.getAutoUnlockedItems (Runtime class dictionary)
- gui.impl.lobby.seniority_awards.seniority_awards_vehicles_view.Vehicle - **DECLARES_PROPERTY** -> gui.impl.lobby.seniority_awards.seniority_awards_vehicles_view.Vehicle.rotationGroupNum (Runtime property descriptor)
- gui.impl.lobby.seniority_awards.seniority_awards_vehicles_view.Vehicle - **DECLARES_PROPERTY** -> gui.impl.lobby.seniority_awards.seniority_awards_vehicles_view.Vehicle.isCrewLocked (Runtime property descriptor)
- gui.impl.lobby.seniority_awards.seniority_awards_vehicles_view.Vehicle - **DECLARES_PROPERTY** -> gui.impl.lobby.seniority_awards.seniority_awards_vehicles_view.Vehicle.longUserName (Runtime property descriptor)
- gui.impl.lobby.seniority_awards.seniority_awards_vehicles_view.Vehicle - **DECLARES_PROPERTY** -> gui.impl.lobby.seniority_awards.seniority_awards_vehicles_view.Vehicle.isXPToTman (Runtime property descriptor)
- gui.impl.lobby.seniority_awards.seniority_awards_vehicles_view.Vehicle - **DECLARES_METHOD** -> gui.impl.lobby.seniority_awards.seniority_awards_vehicles_view.Vehicle.setCustomState (Runtime class dictionary)
- gui.impl.lobby.seniority_awards.seniority_awards_vehicles_view.Vehicle - **DECLARES_METHOD** -> gui.impl.lobby.seniority_awards.seniority_awards_vehicles_view.Vehicle.isAutoEquipFull (Runtime class dictionary)
- gui.impl.lobby.seniority_awards.seniority_awards_vehicles_view.Vehicle - **DECLARES_METHOD** -> gui.impl.lobby.seniority_awards.seniority_awards_vehicles_view.Vehicle.getVehicleMechanicItems (Runtime class dictionary)
- gui.impl.lobby.seniority_awards.seniority_awards_vehicles_view.Vehicle - **DECLARES_PROPERTY** -> gui.impl.lobby.seniority_awards.seniority_awards_vehicles_view.Vehicle.isAmmoEmpty (Runtime property descriptor)
- gui.impl.lobby.seniority_awards.seniority_awards_vehicles_view.Vehicle - **DECLARES_METHOD** -> gui.impl.lobby.seniority_awards.seniority_awards_vehicles_view.Vehicle.removeOutfitForSeason (Runtime class dictionary)
- gui.impl.lobby.seniority_awards.seniority_awards_vehicles_view.Vehicle - **DECLARES_METHOD** -> gui.impl.lobby.seniority_awards.seniority_awards_vehicles_view.Vehicle.hasStyle (Runtime class dictionary)
- gui.impl.lobby.seniority_awards.seniority_awards_vehicles_view.Vehicle - **DECLARES_METHOD** -> gui.impl.lobby.seniority_awards.seniority_awards_vehicles_view.Vehicle.hasRestoreCooldown (Runtime class dictionary)
- gui.impl.lobby.seniority_awards.seniority_awards_vehicles_view.Vehicle - **DECLARES_PROPERTY** -> gui.impl.lobby.seniority_awards.seniority_awards_vehicles_view.Vehicle.typeUserName (Runtime property descriptor)
- gui.impl.lobby.seniority_awards.seniority_awards_vehicles_view.Vehicle - **DECLARES_PROPERTY** -> gui.impl.lobby.seniority_awards.seniority_awards_vehicles_view.Vehicle.hasBattleTurrets (Runtime property descriptor)
- gui.impl.lobby.seniority_awards.seniority_awards_vehicles_view.Vehicle - **DECLARES_PROPERTY** -> gui.impl.lobby.seniority_awards.seniority_awards_vehicles_view.Vehicle.currentSeasonRent (Runtime property descriptor)
- gui.impl.lobby.seniority_awards.seniority_awards_vehicles_view.Vehicle - **DECLARES_METHOD** -> gui.impl.lobby.seniority_awards.seniority_awards_vehicles_view.Vehicle.getAllNationGroupVehs (Runtime class dictionary)
- gui.impl.lobby.seniority_awards.seniority_awards_vehicles_view.Vehicle - **DECLARES_METHOD** -> gui.impl.lobby.seniority_awards.seniority_awards_vehicles_view.Vehicle.clearCustomState (Runtime class dictionary)
- gui.impl.lobby.seniority_awards.seniority_awards_vehicles_view.Vehicle - **DECLARES_METHOD** -> gui.impl.lobby.seniority_awards.seniority_awards_vehicles_view.Vehicle._Vehicle__getOutfit (Runtime class dictionary)
- gui.impl.lobby.seniority_awards.seniority_awards_vehicles_view.Vehicle - **DECLARES_PROPERTY** -> gui.impl.lobby.seniority_awards.seniority_awards_vehicles_view.Vehicle.rentLeftTime (Runtime property descriptor)
- gui.impl.lobby.seniority_awards.seniority_awards_vehicles_view.Vehicle - **DECLARES_METHOD** -> gui.impl.lobby.seniority_awards.seniority_awards_vehicles_view.Vehicle.mayPurchase (Runtime class dictionary)
- gui.impl.lobby.seniority_awards.seniority_awards_vehicles_view.Vehicle - **DECLARES_METHOD** -> gui.impl.lobby.seniority_awards.seniority_awards_vehicles_view.Vehicle.hasOutfit (Runtime class dictionary)
- gui.impl.lobby.seniority_awards.seniority_awards_vehicles_view.Vehicle - **DECLARES_PROPERTY** -> gui.impl.lobby.seniority_awards.seniority_awards_vehicles_view.Vehicle.getRentPackagesInfo (Runtime property descriptor)
- gui.impl.lobby.seniority_awards.seniority_awards_vehicles_view.Vehicle - **DECLARES_PROPERTY** -> gui.impl.lobby.seniority_awards.seniority_awards_vehicles_view.Vehicle.isFavorite (Runtime property descriptor)
- gui.impl.lobby.seniority_awards.seniority_awards_vehicles_view.Vehicle - **DECLARES_METHOD** -> gui.impl.lobby.seniority_awards.seniority_awards_vehicles_view.Vehicle.getCrewWithoutSelectedSkills (Runtime class dictionary)
- gui.impl.lobby.seniority_awards.seniority_awards_vehicles_view.Vehicle - **DECLARES_PROPERTY** -> gui.impl.lobby.seniority_awards.seniority_awards_vehicles_view.Vehicle.isInfiniteRotationGroup (Runtime property descriptor)
- gui.impl.lobby.seniority_awards.seniority_awards_vehicles_view.Vehicle - **DECLARES_PROPERTY** -> gui.impl.lobby.seniority_awards.seniority_awards_vehicles_view.Vehicle.iconSmall (Runtime property descriptor)
- gui.impl.lobby.seniority_awards.seniority_awards_vehicles_view.Vehicle - **DECLARES_METHOD** -> gui.impl.lobby.seniority_awards.seniority_awards_vehicles_view.Vehicle.VEHICLE_STATE_LEVEL (Runtime class dictionary)
- gui.impl.lobby.seniority_awards.seniority_awards_vehicles_view.Vehicle - **DECLARES_METHOD** -> gui.impl.lobby.seniority_awards.seniority_awards_vehicles_view.Vehicle.hasLockMode (Runtime class dictionary)
- gui.impl.lobby.seniority_awards.seniority_awards_vehicles_view.Vehicle - **DECLARES_PROPERTY** -> gui.impl.lobby.seniority_awards.seniority_awards_vehicles_view.Vehicle.isObserver (Runtime property descriptor)
- gui.impl.lobby.seniority_awards.seniority_awards_vehicles_view.Vehicle - **DECLARES_METHOD** -> gui.impl.lobby.seniority_awards.seniority_awards_vehicles_view.Vehicle.isRecentlyRestored (Runtime class dictionary)
- gui.impl.lobby.seniority_awards.seniority_awards_vehicles_view.Vehicle - **DECLARES_PROPERTY** -> gui.impl.lobby.seniority_awards.seniority_awards_vehicles_view.Vehicle.hasRentPackages (Runtime property descriptor)
- gui.impl.lobby.seniority_awards.seniority_awards_vehicles_view.Vehicle - **DECLARES_METHOD** -> gui.impl.lobby.seniority_awards.seniority_awards_vehicles_view.Vehicle.getTankmanIDBySlotIdx (Runtime class dictionary)
- gui.impl.lobby.seniority_awards.seniority_awards_vehicles_view.Vehicle - **DECLARES_PROPERTY** -> gui.impl.lobby.seniority_awards.seniority_awards_vehicles_view.Vehicle.rotationBattlesLeft (Runtime property descriptor)
- gui.impl.lobby.seniority_awards.seniority_awards_vehicles_view.Vehicle - **DECLARES_PROPERTY** -> gui.impl.lobby.seniority_awards.seniority_awards_vehicles_view.Vehicle.unlockedBy (Runtime property descriptor)
- gui.impl.lobby.seniority_awards.seniority_awards_vehicles_view.Vehicle - **DECLARES_PROPERTY** -> gui.impl.lobby.seniority_awards.seniority_awards_vehicles_view.Vehicle.canTradeIn (Runtime property descriptor)
- gui.impl.lobby.seniority_awards.seniority_awards_vehicles_view.Vehicle - **DECLARES_PROPERTY** -> gui.impl.lobby.seniority_awards.seniority_awards_vehicles_view.Vehicle.isExternalRent (Runtime property descriptor)
- gui.impl.lobby.seniority_awards.seniority_awards_vehicles_view.Vehicle - **DECLARES_PROPERTY** -> gui.impl.lobby.seniority_awards.seniority_awards_vehicles_view.Vehicle.isBroken (Runtime property descriptor)
- gui.impl.lobby.seniority_awards.seniority_awards_vehicles_view.Vehicle - **DECLARES_PROPERTY** -> gui.impl.lobby.seniority_awards.seniority_awards_vehicles_view.Vehicle.maxRentDuration (Runtime property descriptor)
- gui.impl.lobby.seniority_awards.seniority_awards_vehicles_view.Vehicle - **DECLARES_PROPERTY** -> gui.impl.lobby.seniority_awards.seniority_awards_vehicles_view.Vehicle.crew (Runtime property descriptor)
- gui.impl.lobby.seniority_awards.seniority_awards_vehicles_view.Vehicle - **DECLARES_METHOD** -> gui.impl.lobby.seniority_awards.seniority_awards_vehicles_view.Vehicle.isAmmoFullInSetups (Runtime class dictionary)
- gui.impl.lobby.seniority_awards.seniority_awards_vehicles_view.Vehicle - **DECLARES_PROPERTY** -> gui.impl.lobby.seniority_awards.seniority_awards_vehicles_view.Vehicle.isRented (Runtime property descriptor)
- gui.impl.lobby.seniority_awards.seniority_awards_vehicles_view.Vehicle - **DECLARES_METHOD** -> gui.impl.lobby.seniority_awards.seniority_awards_vehicles_view.Vehicle.getAnchorBySlotId (Runtime class dictionary)
- gui.impl.lobby.seniority_awards.seniority_awards_vehicles_view.Vehicle - **DECLARES_PROPERTY** -> gui.impl.lobby.seniority_awards.seniority_awards_vehicles_view.Vehicle.isAutoEquip (Runtime property descriptor)
- gui.impl.lobby.seniority_awards.seniority_awards_vehicles_view.Vehicle - **DECLARES_PROPERTY** -> gui.impl.lobby.seniority_awards.seniority_awards_vehicles_view.Vehicle.isSecret (Runtime property descriptor)
- gui.impl.lobby.seniority_awards.seniority_awards_vehicles_view.Vehicle - **DECLARES_PROPERTY** -> gui.impl.lobby.seniority_awards.seniority_awards_vehicles_view.Vehicle.ammoMinSize (Runtime property descriptor)
- gui.impl.lobby.seniority_awards.seniority_awards_vehicles_view.Vehicle - **DECLARES_PROPERTY** -> gui.impl.lobby.seniority_awards.seniority_awards_vehicles_view.Vehicle.isCrewFullyTrained (Runtime property descriptor)
- gui.impl.lobby.seniority_awards.seniority_awards_vehicles_view.Vehicle - **DECLARES_METHOD** -> gui.impl.lobby.seniority_awards.seniority_awards_vehicles_view.Vehicle.isForbiddenToBattle (Runtime class dictionary)
- gui.impl.lobby.seniority_awards.seniority_awards_vehicles_view.Vehicle - **DECLARES_PROPERTY** -> gui.impl.lobby.seniority_awards.seniority_awards_vehicles_view.Vehicle.isCrewHidden (Runtime property descriptor)
- gui.impl.lobby.seniority_awards.seniority_awards_vehicles_view.Vehicle - **DECLARES_METHOD** -> gui.impl.lobby.seniority_awards.seniority_awards_vehicles_view.Vehicle.isRestorePossible (Runtime class dictionary)
- gui.impl.lobby.seniority_awards.seniority_awards_vehicles_view.Vehicle - **DECLARES_PROPERTY** -> gui.impl.lobby.seniority_awards.seniority_awards_vehicles_view.Vehicle.iconUniqueLight (Runtime property descriptor)
- gui.impl.lobby.seniority_awards.seniority_awards_vehicles_view.Vehicle - **DECLARES_METHOD** -> gui.impl.lobby.seniority_awards.seniority_awards_vehicles_view.Vehicle.postProgressionAvailability (Runtime class dictionary)
- gui.impl.lobby.seniority_awards.seniority_awards_vehicles_view.Vehicle - **DECLARES_PROPERTY** -> gui.impl.lobby.seniority_awards.seniority_awards_vehicles_view.Vehicle.dailyXPFactor (Runtime property descriptor)
- gui.impl.lobby.seniority_awards.seniority_awards_vehicles_view.Vehicle - **DECLARES_PROPERTY** -> gui.impl.lobby.seniority_awards.seniority_awards_vehicles_view.Vehicle.isAmmoNotFullInSetups (Runtime property descriptor)
- gui.impl.lobby.seniority_awards.seniority_awards_vehicles_view.Vehicle - **DECLARES_PROPERTY** -> gui.impl.lobby.seniority_awards.seniority_awards_vehicles_view.Vehicle.rentCompensation (Runtime property descriptor)
- gui.impl.lobby.seniority_awards.seniority_awards_vehicles_view.Vehicle - **DECLARES_PROPERTY** -> gui.impl.lobby.seniority_awards.seniority_awards_vehicles_view.Vehicle.isOnlyForMapsTrainingBattles (Runtime property descriptor)
- gui.impl.lobby.seniority_awards.seniority_awards_vehicles_view.Vehicle - **DECLARES_PROPERTY** -> gui.impl.lobby.seniority_awards.seniority_awards_vehicles_view.Vehicle.isExcludedFromSandbox (Runtime property descriptor)
- gui.impl.lobby.seniority_awards.seniority_awards_vehicles_view.Vehicle - **DECLARES_METHOD** -> gui.impl.lobby.seniority_awards.seniority_awards_vehicles_view.Vehicle.getUnlocksDescr (Runtime class dictionary)
- gui.impl.lobby.seniority_awards.seniority_awards_vehicles_view.Vehicle - **DECLARES_PROPERTY** -> gui.impl.lobby.seniority_awards.seniority_awards_vehicles_view.Vehicle.isPremiumIGR (Runtime property descriptor)
- gui.impl.lobby.seniority_awards.seniority_awards_vehicles_view.Vehicle - **DECLARES_PROPERTY** -> gui.impl.lobby.seniority_awards.seniority_awards_vehicles_view.Vehicle.name (Runtime property descriptor)
- gui.impl.lobby.seniority_awards.seniority_awards_vehicles_view.Vehicle - **DECLARES_PROPERTY** -> gui.impl.lobby.seniority_awards.seniority_awards_vehicles_view.Vehicle.isTelecomDealOver (Runtime property descriptor)
- gui.impl.lobby.seniority_awards.seniority_awards_vehicles_view.Vehicle - **DECLARES_METHOD** -> gui.impl.lobby.seniority_awards.seniority_awards_vehicles_view.Vehicle.isReadyToPrebattle (Runtime class dictionary)
- gui.impl.lobby.seniority_awards.seniority_awards_vehicles_view.Vehicle - **DECLARES_PROPERTY** -> gui.impl.lobby.seniority_awards.seniority_awards_vehicles_view.Vehicle.level (Runtime property descriptor)
- gui.impl.lobby.seniority_awards.seniority_awards_vehicles_view.Vehicle - **DECLARES_PROPERTY** -> gui.impl.lobby.seniority_awards.seniority_awards_vehicles_view.Vehicle.canTradeOff (Runtime property descriptor)
- gui.impl.lobby.seniority_awards.seniority_awards_vehicles_view.Vehicle - **DECLARES_PROPERTY** -> gui.impl.lobby.seniority_awards.seniority_awards_vehicles_view.Vehicle.hasOptionalDevices (Runtime property descriptor)
- gui.impl.lobby.seniority_awards.seniority_awards_vehicles_view.Vehicle - **DECLARES_METHOD** -> gui.impl.lobby.seniority_awards.seniority_awards_vehicles_view.Vehicle.getRentPackage (Runtime class dictionary)
- gui.impl.lobby.seniority_awards.seniority_awards_vehicles_view.Vehicle - **DECLARES_METHOD** -> gui.impl.lobby.seniority_awards.seniority_awards_vehicles_view.Vehicle.getCrystalsEarnedInfo (Runtime class dictionary)
- gui.impl.lobby.seniority_awards.seniority_awards_vehicles_view.Vehicle - **DECLARES_METHOD** -> gui.impl.lobby.seniority_awards.seniority_awards_vehicles_view.Vehicle.isPreviewAllowed (Runtime class dictionary)
- gui.impl.lobby.seniority_awards.seniority_awards_vehicles_view.Vehicle - **DECLARES_PROPERTY** -> gui.impl.lobby.seniority_awards.seniority_awards_vehicles_view.Vehicle.isAutoRentStyle (Runtime property descriptor)
- gui.impl.lobby.seniority_awards.seniority_awards_vehicles_view.Vehicle - **DECLARES_PROPERTY** -> gui.impl.lobby.seniority_awards.seniority_awards_vehicles_view.Vehicle.isPremium (Runtime property descriptor)
- gui.impl.lobby.seniority_awards.seniority_awards_vehicles_view.Vehicle - **DECLARES_METHOD** -> gui.impl.lobby.seniority_awards.seniority_awards_vehicles_view.Vehicle.hasLimitedRestore (Runtime class dictionary)
- gui.impl.lobby.seniority_awards.seniority_awards_vehicles_view.Vehicle - **DECLARES_PROPERTY** -> gui.impl.lobby.seniority_awards.seniority_awards_vehicles_view.Vehicle.isFreeExchange (Runtime property descriptor)
- gui.impl.lobby.seniority_awards.seniority_awards_vehicles_view.Vehicle - **DECLARES_PROPERTY** -> gui.impl.lobby.seniority_awards.seniority_awards_vehicles_view.Vehicle.groupIDs (Runtime property descriptor)
- gui.impl.lobby.seniority_awards.seniority_awards_vehicles_view.Vehicle - **DECLARES_PROPERTY** -> gui.impl.lobby.seniority_awards.seniority_awards_vehicles_view.Vehicle.isTelecom (Runtime property descriptor)
- gui.impl.lobby.seniority_awards.seniority_awards_vehicles_view.Vehicle - **DECLARES_PROPERTY** -> gui.impl.lobby.seniority_awards.seniority_awards_vehicles_view.Vehicle.tradeInBuyPrice (Runtime property descriptor)
- gui.impl.lobby.seniority_awards.seniority_awards_vehicles_view.Vehicle - **DECLARES_PROPERTY** -> gui.impl.lobby.seniority_awards.seniority_awards_vehicles_view.Vehicle.rentExpiryTime (Runtime property descriptor)
- gui.impl.lobby.seniority_awards.seniority_awards_vehicles_view.Vehicle - **DECLARES_METHOD** -> gui.impl.lobby.seniority_awards.seniority_awards_vehicles_view.Vehicle.getUnlocksDescrs (Runtime class dictionary)
- gui.impl.lobby.seniority_awards.seniority_awards_vehicles_view.Vehicle - **DECLARES_PROPERTY** -> gui.impl.lobby.seniority_awards.seniority_awards_vehicles_view.Vehicle.rentLeftBattles (Runtime property descriptor)
- gui.impl.lobby.seniority_awards.seniority_awards_vehicles_view.Vehicle - **DECLARES_PROPERTY** -> gui.impl.lobby.seniority_awards.seniority_awards_vehicles_view.Vehicle.isUnique (Runtime property descriptor)
- gui.impl.lobby.seniority_awards.seniority_awards_vehicles_view.Vehicle - **DECLARES_PROPERTY** -> gui.impl.lobby.seniority_awards.seniority_awards_vehicles_view.Vehicle.isTradeInAvailable (Runtime property descriptor)
- gui.impl.lobby.seniority_awards.seniority_awards_vehicles_view.Vehicle - **DECLARES_PROPERTY** -> gui.impl.lobby.seniority_awards.seniority_awards_vehicles_view.Vehicle.hasModulesToSelect (Runtime property descriptor)
- gui.impl.lobby.seniority_awards.seniority_awards_vehicles_view.Vehicle - **DECLARES_PROPERTY** -> gui.impl.lobby.seniority_awards.seniority_awards_vehicles_view.Vehicle.health (Runtime property descriptor)
- gui.impl.lobby.seniority_awards.seniority_awards_vehicles_view.Vehicle - **DECLARES_METHOD** -> gui.impl.lobby.seniority_awards.seniority_awards_vehicles_view.Vehicle.isSetupSwitchActive (Runtime class dictionary)
- gui.impl.lobby.seniority_awards.seniority_awards_vehicles_view.Vehicle - **DECLARES_METHOD** -> gui.impl.lobby.seniority_awards.seniority_awards_vehicles_view.Vehicle.setCustomOutfit (Runtime class dictionary)
- gui.impl.lobby.seniority_awards.seniority_awards_vehicles_view.Vehicle - **DECLARES_PROPERTY** -> gui.impl.lobby.seniority_awards.seniority_awards_vehicles_view.Vehicle.invID (Runtime property descriptor)
- gui.impl.lobby.seniority_awards.seniority_awards_vehicles_view.Vehicle - **DECLARES_PROPERTY** -> gui.impl.lobby.seniority_awards.seniority_awards_vehicles_view.Vehicle.rentalIsOver (Runtime property descriptor)
- gui.impl.lobby.seniority_awards.seniority_awards_vehicles_view.Vehicle - **DECLARES_METHOD** -> gui.impl.lobby.seniority_awards.seniority_awards_vehicles_view.Vehicle._calcDefaultSellPrice (Runtime class dictionary)
- gui.impl.lobby.seniority_awards.seniority_awards_vehicles_view.Vehicle - **DECLARES_PROPERTY** -> gui.impl.lobby.seniority_awards.seniority_awards_vehicles_view.Vehicle.ammoMaxSize (Runtime property descriptor)
- gui.impl.lobby.seniority_awards.seniority_awards_vehicles_view.Vehicle - **DECLARES_PROPERTY** -> gui.impl.lobby.seniority_awards.seniority_awards_vehicles_view.Vehicle.rentLeftWins (Runtime property descriptor)
- gui.impl.lobby.seniority_awards.seniority_awards_vehicles_view.Vehicle - **DECLARES_METHOD** -> gui.impl.lobby.seniority_awards.seniority_awards_vehicles_view.Vehicle._Vehicle__getCustomOutfitComponent (Runtime class dictionary)
- gui.impl.lobby.seniority_awards.seniority_awards_vehicles_view.Vehicle - **DECLARES_PROPERTY** -> gui.impl.lobby.seniority_awards.seniority_awards_vehicles_view.Vehicle.isRentable (Runtime property descriptor)
- gui.impl.lobby.seniority_awards.seniority_awards_vehicles_view.Vehicle - **DECLARES_METHOD** -> gui.impl.lobby.seniority_awards.seniority_awards_vehicles_view.Vehicle.getTankmanBySlotIdx (Runtime class dictionary)
- gui.impl.lobby.seniority_awards.seniority_awards_vehicles_view.Vehicle - **DECLARES_PROPERTY** -> gui.impl.lobby.seniority_awards.seniority_awards_vehicles_view.Vehicle.hasShells (Runtime property descriptor)
- gui.impl.lobby.seniority_awards.seniority_awards_vehicles_view.Vehicle - **DECLARES_METHOD** -> gui.impl.lobby.seniority_awards.seniority_awards_vehicles_view.Vehicle._getDescriptor (Runtime class dictionary)
- gui.impl.lobby.seniority_awards.seniority_awards_vehicles_view.Vehicle - **DECLARES_METHOD** -> gui.impl.lobby.seniority_awards.seniority_awards_vehicles_view.Vehicle.createAppliedOutfits (Runtime class dictionary)
- gui.impl.lobby.seniority_awards.seniority_awards_vehicles_view.Vehicle - **DECLARES_METHOD** -> gui.impl.lobby.seniority_awards.seniority_awards_vehicles_view.Vehicle.getUnlockDescrByIntCD (Runtime class dictionary)
- gui.impl.lobby.seniority_awards.seniority_awards_vehicles_view.Vehicle - **DECLARES_PROPERTY** -> gui.impl.lobby.seniority_awards.seniority_awards_vehicles_view.Vehicle.isFullyElite (Runtime property descriptor)
- gui.impl.lobby.seniority_awards.seniority_awards_vehicles_view.Vehicle - **DECLARES_PROPERTY** -> gui.impl.lobby.seniority_awards.seniority_awards_vehicles_view.Vehicle.modules (Runtime property descriptor)
- gui.impl.lobby.seniority_awards.seniority_awards_vehicles_view.Vehicle - **DECLARES_PROPERTY** -> gui.impl.lobby.seniority_awards.seniority_awards_vehicles_view.Vehicle.outfits (Runtime property descriptor)
- gui.impl.lobby.seniority_awards.seniority_awards_vehicles_view.Vehicle - **DECLARES_METHOD** -> gui.impl.lobby.seniority_awards.seniority_awards_vehicles_view.Vehicle.getCrewWithSkills (Runtime class dictionary)
- gui.impl.lobby.seniority_awards.seniority_awards_vehicles_view.Vehicle - **DECLARES_METHOD** -> gui.impl.lobby.seniority_awards.seniority_awards_vehicles_view.Vehicle.mayRestoreWithExchange (Runtime class dictionary)
- gui.impl.lobby.seniority_awards.seniority_awards_vehicles_view.Vehicle - **DECLARES_PROPERTY** -> gui.impl.lobby.seniority_awards.seniority_awards_vehicles_view.Vehicle.isDisabledForBuy (Runtime property descriptor)
- gui.impl.lobby.seniority_awards.seniority_awards_vehicles_view.Vehicle - **DECLARES_PROPERTY** -> gui.impl.lobby.seniority_awards.seniority_awards_vehicles_view.Vehicle.isUnsuitableToQueue (Runtime property descriptor)
- gui.impl.lobby.seniority_awards.seniority_awards_vehicles_view.Vehicle - **DECLARES_PROPERTY** -> gui.impl.lobby.seniority_awards.seniority_awards_vehicles_view.Vehicle.isAmmoCanSwitch (Runtime property descriptor)
- gui.impl.lobby.seniority_awards.seniority_awards_vehicles_view.Vehicle - **DECLARES_METHOD** -> gui.impl.lobby.seniority_awards.seniority_awards_vehicles_view.Vehicle._Vehicle__getRentableState (Runtime class dictionary)
- gui.impl.lobby.seniority_awards.seniority_awards_vehicles_view.Vehicle - **DECLARES_PROPERTY** -> gui.impl.lobby.seniority_awards.seniority_awards_vehicles_view.Vehicle.iconUnique (Runtime property descriptor)
- gui.impl.lobby.seniority_awards.seniority_awards_vehicles_view.Vehicle - **DECLARES_PROPERTY** -> gui.impl.lobby.seniority_awards.seniority_awards_vehicles_view.Vehicle.minRentDuration (Runtime property descriptor)
- gui.impl.lobby.seniority_awards.seniority_awards_vehicles_view.Vehicle - **DECLARES_PROPERTY** -> gui.impl.lobby.seniority_awards.seniority_awards_vehicles_view.Vehicle.isAmmoFull (Runtime property descriptor)
- gui.impl.lobby.seniority_awards.seniority_awards_vehicles_view.Vehicle - **DECLARES_METHOD** -> gui.impl.lobby.seniority_awards.seniority_awards_vehicles_view.Vehicle.getShopIcon (Runtime class dictionary)
- gui.impl.lobby.seniority_awards.seniority_awards_vehicles_view.Vehicle - **DECLARES_PROPERTY** -> gui.impl.lobby.seniority_awards.seniority_awards_vehicles_view.Vehicle.isAutoLoad (Runtime property descriptor)
- gui.impl.lobby.seniority_awards.seniority_awards_vehicles_view.Vehicle - **DECLARES_PROPERTY** -> gui.impl.lobby.seniority_awards.seniority_awards_vehicles_view.Vehicle.xp (Runtime property descriptor)
- gui.impl.lobby.seniority_awards.seniority_awards_vehicles_view.Vehicle - **DECLARES_METHOD** -> gui.impl.lobby.seniority_awards.seniority_awards_vehicles_view.Vehicle.getAnyOutfitSeason (Runtime class dictionary)
- gui.impl.lobby.seniority_awards.seniority_awards_vehicles_view.Vehicle - **DECLARES_METHOD** -> gui.impl.lobby.seniority_awards.seniority_awards_vehicles_view.Vehicle.hasDisclaimer (Runtime class dictionary)
- gui.impl.lobby.seniority_awards.seniority_awards_vehicles_view.Vehicle - **DECLARES_PROPERTY** -> gui.impl.lobby.seniority_awards.seniority_awards_vehicles_view.Vehicle.isInPrebattle (Runtime property descriptor)
- gui.impl.lobby.seniority_awards.seniority_awards_vehicles_view.Vehicle - **DECLARES_METHOD** -> gui.impl.lobby.seniority_awards.seniority_awards_vehicles_view.Vehicle.isCustomStateSet (Runtime class dictionary)
- gui.impl.lobby.seniority_awards.seniority_awards_vehicles_view.Vehicle - **DECLARES_METHOD** -> gui.impl.lobby.seniority_awards.seniority_awards_vehicles_view.Vehicle.clearPostProgression (Runtime class dictionary)
- gui.impl.lobby.seniority_awards.seniority_awards_vehicles_view.Vehicle - **DECLARES_PROPERTY** -> gui.impl.lobby.seniority_awards.seniority_awards_vehicles_view.Vehicle.shells (Runtime property descriptor)
- gui.impl.lobby.seniority_awards.seniority_awards_vehicles_view.Vehicle - **DECLARES_PROPERTY** -> gui.impl.lobby.seniority_awards.seniority_awards_vehicles_view.Vehicle.isDisabled (Runtime property descriptor)
- gui.impl.lobby.seniority_awards.seniority_awards_vehicles_view.Vehicle - **DECLARES_METHOD** -> gui.impl.lobby.seniority_awards.seniority_awards_vehicles_view.Vehicle.mayRestore (Runtime class dictionary)
- gui.impl.lobby.seniority_awards.seniority_awards_vehicles_view.Vehicle - **DECLARES_PROPERTY** -> gui.impl.lobby.seniority_awards.seniority_awards_vehicles_view.Vehicle.isRentAvailable (Runtime property descriptor)
- gui.impl.lobby.seniority_awards.seniority_awards_vehicles_view.Vehicle - **DECLARES_PROPERTY** -> gui.impl.lobby.seniority_awards.seniority_awards_vehicles_view.Vehicle.isCrewFull (Runtime property descriptor)
- gui.impl.lobby.seniority_awards.seniority_awards_vehicles_view.Vehicle - **DECLARES_METHOD** -> gui.impl.lobby.seniority_awards.seniority_awards_vehicles_view.Vehicle._mayPurchase (Runtime class dictionary)
- gui.impl.lobby.seniority_awards.seniority_awards_vehicles_view.Vehicle - **DECLARES_METHOD** -> gui.impl.lobby.seniority_awards.seniority_awards_vehicles_view.Vehicle.getState (Runtime class dictionary)
- gui.impl.lobby.seniority_awards.seniority_awards_vehicles_view.Vehicle - **DECLARES_PROPERTY** -> gui.impl.lobby.seniority_awards.seniority_awards_vehicles_view.Vehicle.isAlive (Runtime property descriptor)
- gui.impl.lobby.seniority_awards.seniority_awards_vehicles_view.Vehicle - **DECLARES_METHOD** -> gui.impl.lobby.seniority_awards.seniority_awards_vehicles_view.Vehicle._parseCompDescr (Runtime class dictionary)
- gui.impl.lobby.seniority_awards.seniority_awards_vehicles_view.Vehicle - **DECLARES_PROPERTY** -> gui.impl.lobby.seniority_awards.seniority_awards_vehicles_view.Vehicle.compactDescr (Runtime property descriptor)
- gui.impl.lobby.seniority_awards.seniority_awards_vehicles_view.Vehicle - **DECLARES_PROPERTY** -> gui.impl.lobby.seniority_awards.seniority_awards_vehicles_view.Vehicle.battleAbilities (Runtime property descriptor)
- gui.impl.lobby.seniority_awards.seniority_awards_vehicles_view.Vehicle - **DECLARES_PROPERTY** -> gui.impl.lobby.seniority_awards.seniority_awards_vehicles_view.Vehicle.isElite (Runtime property descriptor)
- gui.impl.lobby.seniority_awards.seniority_awards_vehicles_view.Vehicle - **DECLARES_PROPERTY** -> gui.impl.lobby.seniority_awards.seniority_awards_vehicles_view.Vehicle.isSpecial (Runtime property descriptor)
- gui.impl.lobby.seniority_awards.seniority_awards_vehicles_view.Vehicle - **DECLARES_PROPERTY** -> gui.impl.lobby.seniority_awards.seniority_awards_vehicles_view.Vehicle.isUnrecoverable (Runtime property descriptor)
- gui.impl.lobby.seniority_awards.seniority_awards_vehicles_view.Vehicle - **DECLARES_METHOD** -> gui.impl.lobby.seniority_awards.seniority_awards_vehicles_view.Vehicle.isAutoBattleBoosterEquip (Runtime class dictionary)
- gui.impl.lobby.seniority_awards.seniority_awards_vehicles_view.Vehicle - **DECLARES_PROPERTY** -> gui.impl.lobby.seniority_awards.seniority_awards_vehicles_view.Vehicle.isOutfitLocked (Runtime property descriptor)
- gui.impl.lobby.seniority_awards.seniority_awards_vehicles_view.Vehicle - **DECLARES_METHOD** -> gui.impl.lobby.seniority_awards.seniority_awards_vehicles_view.Vehicle._Vehicle__getCrewSkills (Runtime class dictionary)
- gui.impl.lobby.seniority_awards.seniority_awards_vehicles_view.Vehicle - **DECLARES_PROPERTY** -> gui.impl.lobby.seniority_awards.seniority_awards_vehicles_view.Vehicle.fuelTank (Runtime property descriptor)
- gui.impl.lobby.seniority_awards.seniority_awards_vehicles_view.Vehicle - **DECLARES_METHOD** -> gui.impl.lobby.seniority_awards.seniority_awards_vehicles_view.Vehicle._Vehicle__hasModulesToSelect (Runtime class dictionary)
- gui.impl.lobby.seniority_awards.seniority_awards_vehicles_view.Vehicle - **DECLARES_PROPERTY** -> gui.impl.lobby.seniority_awards.seniority_awards_vehicles_view.Vehicle.fullDescription (Runtime property descriptor)
- gui.impl.lobby.seniority_awards.seniority_awards_vehicles_view.Vehicle - **DECLARES_PROPERTY** -> gui.impl.lobby.seniority_awards.seniority_awards_vehicles_view.Vehicle.rentPackages (Runtime property descriptor)
- gui.impl.lobby.seniority_awards.seniority_awards_vehicles_view.Vehicle - **DECLARES_METHOD** -> gui.impl.lobby.seniority_awards.seniority_awards_vehicles_view.Vehicle.copyCrew (Runtime class dictionary)
- gui.impl.lobby.seniority_awards.seniority_awards_vehicles_view.Vehicle - **DECLARES_METHOD** -> gui.impl.lobby.seniority_awards.seniority_awards_vehicles_view.Vehicle.getDisclaimerTag (Runtime class dictionary)
- gui.impl.lobby.seniority_awards.seniority_awards_vehicles_view.Vehicle - **DECLARES_METHOD** -> gui.impl.lobby.seniority_awards.seniority_awards_vehicles_view.Vehicle.getC11nItemNoveltyCounter (Runtime class dictionary)
- gui.impl.lobby.seniority_awards.seniority_awards_vehicles_view.Vehicle - **DECLARES_PROPERTY** -> gui.impl.lobby.seniority_awards.seniority_awards_vehicles_view.Vehicle.crewIndices (Runtime property descriptor)
- gui.impl.lobby.seniority_awards.seniority_awards_vehicles_view.Vehicle - **DECLARES_METHOD** -> gui.impl.lobby.seniority_awards.seniority_awards_vehicles_view.Vehicle._sortByType (Runtime class dictionary)
- gui.impl.lobby.seniority_awards.seniority_awards_vehicles_view.Vehicle - **DECLARES_PROPERTY** -> gui.impl.lobby.seniority_awards.seniority_awards_vehicles_view.Vehicle.hasCrew (Runtime property descriptor)
- gui.impl.lobby.seniority_awards.seniority_awards_vehicles_view.Vehicle - **DECLARES_PROPERTY** -> gui.impl.lobby.seniority_awards.seniority_awards_vehicles_view.Vehicle.isOptionalDevicesLocked (Runtime property descriptor)
- gui.impl.lobby.seniority_awards.seniority_awards_vehicles_view.Vehicle - **DECLARES_PROPERTY** -> gui.impl.lobby.seniority_awards.seniority_awards_vehicles_view.Vehicle.isProgressionDecalsOnly (Runtime property descriptor)
- gui.impl.lobby.seniority_awards.seniority_awards_vehicles_view.Vehicle - **DECLARES_PROPERTY** -> gui.impl.lobby.seniority_awards.seniority_awards_vehicles_view.Vehicle.isEquipmentLocked (Runtime property descriptor)
- gui.impl.lobby.seniority_awards.seniority_awards_vehicles_view.Vehicle - **DECLARES_METHOD** -> gui.impl.lobby.seniority_awards.seniority_awards_vehicles_view.Vehicle.getCustomState (Runtime class dictionary)
- gui.impl.lobby.seniority_awards.seniority_awards_vehicles_view.Vehicle - **DECLARES_METHOD** -> gui.impl.lobby.seniority_awards.seniority_awards_vehicles_view.Vehicle.calcCrewBonuses (Runtime class dictionary)
- gui.impl.lobby.seniority_awards.seniority_awards_vehicles_view.Vehicle - **DECLARES_PROPERTY** -> gui.impl.lobby.seniority_awards.seniority_awards_vehicles_view.Vehicle.isDisabledInPremIGR (Runtime property descriptor)
- gui.impl.lobby.seniority_awards.seniority_awards_vehicles_view.Vehicle - **DECLARES_PROPERTY** -> gui.impl.lobby.seniority_awards.seniority_awards_vehicles_view.Vehicle.isOnlyForComp7Battles (Runtime property descriptor)
- gui.impl.lobby.seniority_awards.seniority_awards_vehicles_view.Vehicle - **DECLARES_PROPERTY** -> gui.impl.lobby.seniority_awards.seniority_awards_vehicles_view.Vehicle.isTrackWithinTrack (Runtime property descriptor)
- gui.impl.lobby.seniority_awards.seniority_awards_vehicles_view.Vehicle - **DECLARES_PROPERTY** -> gui.impl.lobby.seniority_awards.seniority_awards_vehicles_view.Vehicle.activeInNationGroup (Runtime property descriptor)
- gui.impl.lobby.seniority_awards.seniority_awards_vehicles_view.Vehicle - **DECLARES_PROPERTY** -> gui.impl.lobby.seniority_awards.seniority_awards_vehicles_view.Vehicle.modelState (Runtime property descriptor)
- gui.impl.lobby.seniority_awards.seniority_awards_vehicles_view.Vehicle - **DECLARES_PROPERTY** -> gui.impl.lobby.seniority_awards.seniority_awards_vehicles_view.Vehicle.role (Runtime property descriptor)
- gui.impl.lobby.seniority_awards.seniority_awards_vehicles_view.Vehicle - **DECLARES_PROPERTY** -> gui.impl.lobby.seniority_awards.seniority_awards_vehicles_view.Vehicle.isModeHidden (Runtime property descriptor)
- gui.impl.lobby.seniority_awards.seniority_awards_vehicles_view.Vehicle - **DECLARES_PROPERTY** -> gui.impl.lobby.seniority_awards.seniority_awards_vehicles_view.Vehicle.minRentPrice (Runtime property descriptor)
- gui.impl.lobby.seniority_awards.seniority_awards_vehicles_view.Vehicle - **DECLARES_METHOD** -> gui.impl.lobby.seniority_awards.seniority_awards_vehicles_view.Vehicle.getCrewBySkillLevels (Runtime class dictionary)
- gui.impl.lobby.seniority_awards.seniority_awards_vehicles_view.Vehicle - **DECLARES_PROPERTY** -> gui.impl.lobby.seniority_awards.seniority_awards_vehicles_view.Vehicle.isDisabledInRoaming (Runtime property descriptor)
- gui.impl.lobby.seniority_awards.seniority_awards_vehicles_view.Vehicle - **DECLARES_METHOD** -> gui.impl.lobby.seniority_awards.seniority_awards_vehicles_view.Vehicle.getRentPackageActionPrc (Runtime class dictionary)
- gui.impl.lobby.seniority_awards.seniority_awards_vehicles_view.Vehicle - **DECLARES_PROPERTY** -> gui.impl.lobby.seniority_awards.seniority_awards_vehicles_view.Vehicle.isRoleSlotActive (Runtime property descriptor)
- gui.impl.lobby.seniority_awards.seniority_awards_vehicles_view.Vehicle - **DECLARES_METHOD** -> gui.impl.lobby.seniority_awards.seniority_awards_vehicles_view.Vehicle._Vehicle__getStateLevel (Runtime class dictionary)
- gui.impl.lobby.seniority_awards.seniority_awards_vehicles_view.Vehicle - **DECLARES_PROPERTY** -> gui.impl.lobby.seniority_awards.seniority_awards_vehicles_view.Vehicle.icon (Runtime property descriptor)
- gui.impl.lobby.seniority_awards.seniority_awards_vehicles_view.Vehicle - **DECLARES_PROPERTY** -> gui.impl.lobby.seniority_awards.seniority_awards_vehicles_view.Vehicle.userName (Runtime property descriptor)
- gui.impl.lobby.seniority_awards.seniority_awards_vehicles_view.Vehicle - **DECLARES_PROPERTY** -> gui.impl.lobby.seniority_awards.seniority_awards_vehicles_view.Vehicle.isOnlyForEventBattles (Runtime property descriptor)
- gui.impl.lobby.seniority_awards.seniority_awards_vehicles_view.Vehicle - **DECLARES_METHOD** -> gui.impl.lobby.seniority_awards.seniority_awards_vehicles_view.Vehicle.getOutfit (Runtime class dictionary)
- gui.impl.lobby.seniority_awards.seniority_awards_vehicles_view.Vehicle - **DECLARES_METHOD** -> gui.impl.lobby.seniority_awards.seniority_awards_vehicles_view.Vehicle.installPostProgression (Runtime class dictionary)
- gui.impl.lobby.seniority_awards.seniority_awards_vehicles_view.Vehicle - **DECLARES_PROPERTY** -> gui.impl.lobby.seniority_awards.seniority_awards_vehicles_view.Vehicle.shortUserName (Runtime property descriptor)
- gui.impl.lobby.seniority_awards.seniority_awards_vehicles_view.Vehicle - **DECLARES_PROPERTY** -> gui.impl.lobby.seniority_awards.seniority_awards_vehicles_view.Vehicle.rentExpiryState (Runtime property descriptor)
- gui.impl.lobby.seniority_awards.seniority_awards_vehicles_view.Vehicle - **DECLARES_METHOD** -> gui.impl.lobby.seniority_awards.seniority_awards_vehicles_view.Vehicle.getBonusCamo (Runtime class dictionary)
- gui.impl.lobby.seniority_awards.seniority_awards_vehicles_view.Vehicle - **DECLARES_METHOD** -> gui.impl.lobby.seniority_awards.seniority_awards_vehicles_view.Vehicle.isRotationApplied (Runtime class dictionary)
- gui.impl.lobby.seniority_awards.seniority_awards_vehicles_view.VehicleRolesTooltipView - **INHERITS** -> gui.impl.pub.view_impl.ViewImpl (Runtime class __bases__)
- gui.impl.lobby.seniority_awards.seniority_awards_vehicles_view.VehicleRolesTooltipView - **INHERITS** -> gui.prb_control.entities.base.listener.IPrbListener (Runtime class __bases__)
- gui.impl.lobby.seniority_awards.seniority_awards_vehicles_view.VehicleRolesTooltipView - **DECLARES_METHOD** -> gui.impl.lobby.seniority_awards.seniority_awards_vehicles_view.VehicleRolesTooltipView._onLoading (Runtime class dictionary)
- gui.impl.lobby.seniority_awards.seniority_awards_vehicles_view.TOOLTIPS_CONSTANTS - **INHERITS** -> __builtin__.object (Runtime class __bases__)
- gui.impl.lobby.seniority_awards.seniority_awards_vehicles_view.ViewState - **INHERITS** -> enum.Enum (Runtime class __bases__)
- gui.impl.lobby.seniority_awards.seniority_awards_vehicles_view.ViewState - **DECLARES_METHOD** -> gui.impl.lobby.seniority_awards.seniority_awards_vehicles_view.ViewState._member_type_ (Runtime class dictionary)
- gui.impl.lobby.seniority_awards.seniority_awards_vehicles_view.VehicleSelectionErrorNotificationsLogger - **INHERITS** -> uilogging.base.logger.MetricsLogger (Runtime class __bases__)
- gui.impl.lobby.seniority_awards.seniority_awards_vehicles_view.VehicleSelectionErrorNotificationsLogger - **DECLARES_METHOD** -> gui.impl.lobby.seniority_awards.seniority_awards_vehicles_view.VehicleSelectionErrorNotificationsLogger.handleTimeoutError (Runtime class dictionary)
- gui.impl.lobby.seniority_awards.seniority_awards_vehicles_view.VehicleSelectionErrorNotificationsLogger - **DECLARES_METHOD** -> gui.impl.lobby.seniority_awards.seniority_awards_vehicles_view.VehicleSelectionErrorNotificationsLogger.handleMultipleTokensError (Runtime class dictionary)
- gui.impl.lobby.seniority_awards.seniority_awards_vehicles_view.SeniorityAwardsVehicleModel - **INHERITS** -> gui.impl.gen.view_models.views.lobby.common.vehicle_model.VehicleModel (Runtime class __bases__)
- gui.impl.lobby.seniority_awards.seniority_awards_vehicles_view.SeniorityAwardsVehicleModel - **DECLARES_METHOD** -> gui.impl.lobby.seniority_awards.seniority_awards_vehicles_view.SeniorityAwardsVehicleModel.setDescription (Runtime class dictionary)
- gui.impl.lobby.seniority_awards.seniority_awards_vehicles_view.SeniorityAwardsVehicleModel - **DECLARES_METHOD** -> gui.impl.lobby.seniority_awards.seniority_awards_vehicles_view.SeniorityAwardsVehicleModel.setVehicleId (Runtime class dictionary)
- gui.impl.lobby.seniority_awards.seniority_awards_vehicles_view.SeniorityAwardsVehicleModel - **DECLARES_METHOD** -> gui.impl.lobby.seniority_awards.seniority_awards_vehicles_view.SeniorityAwardsVehicleModel._initialize (Runtime class dictionary)
- gui.impl.lobby.seniority_awards.seniority_awards_vehicles_view.SeniorityAwardsVehicleModel - **DECLARES_METHOD** -> gui.impl.lobby.seniority_awards.seniority_awards_vehicles_view.SeniorityAwardsVehicleModel.getDescription (Runtime class dictionary)
- gui.impl.lobby.seniority_awards.seniority_awards_vehicles_view.SeniorityAwardsVehicleModel - **DECLARES_METHOD** -> gui.impl.lobby.seniority_awards.seniority_awards_vehicles_view.SeniorityAwardsVehicleModel.getVehicleId (Runtime class dictionary)
- gui.impl.lobby.seniority_awards.seniority_awards_vehicles_view.IEventsCache - **INHERITS** -> __builtin__.object (Runtime class __bases__)
- gui.impl.lobby.seniority_awards.seniority_awards_vehicles_view.IEventsCache - **DECLARES_PROPERTY** -> gui.impl.lobby.seniority_awards.seniority_awards_vehicles_view.IEventsCache.dailyQuests (Runtime property descriptor)
- gui.impl.lobby.seniority_awards.seniority_awards_vehicles_view.IEventsCache - **DECLARES_METHOD** -> gui.impl.lobby.seniority_awards.seniority_awards_vehicles_view.IEventsCache.getSquadXPFactor (Runtime class dictionary)
- gui.impl.lobby.seniority_awards.seniority_awards_vehicles_view.IEventsCache - **DECLARES_METHOD** -> gui.impl.lobby.seniority_awards.seniority_awards_vehicles_view.IEventsCache.getGroups (Runtime class dictionary)
- gui.impl.lobby.seniority_awards.seniority_awards_vehicles_view.IEventsCache - **DECLARES_PROPERTY** -> gui.impl.lobby.seniority_awards.seniority_awards_vehicles_view.IEventsCache.prefetcher (Runtime property descriptor)
- gui.impl.lobby.seniority_awards.seniority_awards_vehicles_view.IEventsCache - **DECLARES_METHOD** -> gui.impl.lobby.seniority_awards.seniority_awards_vehicles_view.IEventsCache.fini (Runtime class dictionary)
- gui.impl.lobby.seniority_awards.seniority_awards_vehicles_view.IEventsCache - **DECLARES_METHOD** -> gui.impl.lobby.seniority_awards.seniority_awards_vehicles_view.IEventsCache.getAnnouncedActions (Runtime class dictionary)
- gui.impl.lobby.seniority_awards.seniority_awards_vehicles_view.IEventsCache - **DECLARES_METHOD** -> gui.impl.lobby.seniority_awards.seniority_awards_vehicles_view.IEventsCache.getActiveQuests (Runtime class dictionary)
- gui.impl.lobby.seniority_awards.seniority_awards_vehicles_view.IEventsCache - **DECLARES_METHOD** -> gui.impl.lobby.seniority_awards.seniority_awards_vehicles_view.IEventsCache.getAllQuests (Runtime class dictionary)
- gui.impl.lobby.seniority_awards.seniority_awards_vehicles_view.IEventsCache - **DECLARES_PROPERTY** -> gui.impl.lobby.seniority_awards.seniority_awards_vehicles_view.IEventsCache.questsProgress (Runtime property descriptor)
- gui.impl.lobby.seniority_awards.seniority_awards_vehicles_view.IEventsCache - **DECLARES_METHOD** -> gui.impl.lobby.seniority_awards.seniority_awards_vehicles_view.IEventsCache.getCompensation (Runtime class dictionary)
- gui.impl.lobby.seniority_awards.seniority_awards_vehicles_view.IEventsCache - **DECLARES_METHOD** -> gui.impl.lobby.seniority_awards.seniority_awards_vehicles_view.IEventsCache.getQuestsByIDs (Runtime class dictionary)
- gui.impl.lobby.seniority_awards.seniority_awards_vehicles_view.IEventsCache - **DECLARES_METHOD** -> gui.impl.lobby.seniority_awards.seniority_awards_vehicles_view.IEventsCache.getLobbyHeaderTabCounter (Runtime class dictionary)
- gui.impl.lobby.seniority_awards.seniority_awards_vehicles_view.IEventsCache - **DECLARES_METHOD** -> gui.impl.lobby.seniority_awards.seniority_awards_vehicles_view.IEventsCache.isBalancedSquadEnabled (Runtime class dictionary)
- gui.impl.lobby.seniority_awards.seniority_awards_vehicles_view.IEventsCache - **DECLARES_METHOD** -> gui.impl.lobby.seniority_awards.seniority_awards_vehicles_view.IEventsCache.getBattleQuests (Runtime class dictionary)
- gui.impl.lobby.seniority_awards.seniority_awards_vehicles_view.IEventsCache - **DECLARES_METHOD** -> gui.impl.lobby.seniority_awards.seniority_awards_vehicles_view.IEventsCache.getQuestsByTokenRequirement (Runtime class dictionary)
- gui.impl.lobby.seniority_awards.seniority_awards_vehicles_view.IEventsCache - **DECLARES_PROPERTY** -> gui.impl.lobby.seniority_awards.seniority_awards_vehicles_view.IEventsCache.isStarted (Runtime property descriptor)
- gui.impl.lobby.seniority_awards.seniority_awards_vehicles_view.IEventsCache - **DECLARES_METHOD** -> gui.impl.lobby.seniority_awards.seniority_awards_vehicles_view.IEventsCache.getCurrentEvents (Runtime class dictionary)
- gui.impl.lobby.seniority_awards.seniority_awards_vehicles_view.IEventsCache - **DECLARES_METHOD** -> gui.impl.lobby.seniority_awards.seniority_awards_vehicles_view.IEventsCache.start (Runtime class dictionary)
- gui.impl.lobby.seniority_awards.seniority_awards_vehicles_view.IEventsCache - **DECLARES_METHOD** -> gui.impl.lobby.seniority_awards.seniority_awards_vehicles_view.IEventsCache.isSquadXpFactorsEnabled (Runtime class dictionary)
- gui.impl.lobby.seniority_awards.seniority_awards_vehicles_view.IEventsCache - **DECLARES_METHOD** -> gui.impl.lobby.seniority_awards.seniority_awards_vehicles_view.IEventsCache.getQuests (Runtime class dictionary)
- gui.impl.lobby.seniority_awards.seniority_awards_vehicles_view.IEventsCache - **DECLARES_METHOD** -> gui.impl.lobby.seniority_awards.seniority_awards_vehicles_view.IEventsCache.getPremiumQuests (Runtime class dictionary)
- gui.impl.lobby.seniority_awards.seniority_awards_vehicles_view.IEventsCache - **DECLARES_METHOD** -> gui.impl.lobby.seniority_awards.seniority_awards_vehicles_view.IEventsCache.getMotiveQuests (Runtime class dictionary)
- gui.impl.lobby.seniority_awards.seniority_awards_vehicles_view.IEventsCache - **DECLARES_METHOD** -> gui.impl.lobby.seniority_awards.seniority_awards_vehicles_view.IEventsCache.getDailyQuests (Runtime class dictionary)
- gui.impl.lobby.seniority_awards.seniority_awards_vehicles_view.IEventsCache - **DECLARES_PROPERTY** -> gui.impl.lobby.seniority_awards.seniority_awards_vehicles_view.IEventsCache.waitForSync (Runtime property descriptor)
- gui.impl.lobby.seniority_awards.seniority_awards_vehicles_view.IEventsCache - **DECLARES_METHOD** -> gui.impl.lobby.seniority_awards.seniority_awards_vehicles_view.IEventsCache.stop (Runtime class dictionary)
- gui.impl.lobby.seniority_awards.seniority_awards_vehicles_view.IEventsCache - **DECLARES_METHOD** -> gui.impl.lobby.seniority_awards.seniority_awards_vehicles_view.IEventsCache.getLockedPersonalMissions (Runtime class dictionary)
- gui.impl.lobby.seniority_awards.seniority_awards_vehicles_view.IEventsCache - **DECLARES_METHOD** -> gui.impl.lobby.seniority_awards.seniority_awards_vehicles_view.IEventsCache.getUngroupedBasicQuestByID (Runtime class dictionary)
- gui.impl.lobby.seniority_awards.seniority_awards_vehicles_view.IEventsCache - **DECLARES_METHOD** -> gui.impl.lobby.seniority_awards.seniority_awards_vehicles_view.IEventsCache.getActionEntities (Runtime class dictionary)
- gui.impl.lobby.seniority_awards.seniority_awards_vehicles_view.IEventsCache - **DECLARES_METHOD** -> gui.impl.lobby.seniority_awards.seniority_awards_vehicles_view.IEventsCache.getRankedQuests (Runtime class dictionary)
- gui.impl.lobby.seniority_awards.seniority_awards_vehicles_view.IEventsCache - **DECLARES_METHOD** -> gui.impl.lobby.seniority_awards.seniority_awards_vehicles_view.IEventsCache.init (Runtime class dictionary)
- gui.impl.lobby.seniority_awards.seniority_awards_vehicles_view.IEventsCache - **DECLARES_METHOD** -> gui.impl.lobby.seniority_awards.seniority_awards_vehicles_view.IEventsCache.getAllEvents (Runtime class dictionary)
- gui.impl.lobby.seniority_awards.seniority_awards_vehicles_view.IEventsCache - **DECLARES_METHOD** -> gui.impl.lobby.seniority_awards.seniority_awards_vehicles_view.IEventsCache.getWeeklyQuests (Runtime class dictionary)
- gui.impl.lobby.seniority_awards.seniority_awards_vehicles_view.IEventsCache - **DECLARES_METHOD** -> gui.impl.lobby.seniority_awards.seniority_awards_vehicles_view.IEventsCache.clear (Runtime class dictionary)
- gui.impl.lobby.seniority_awards.seniority_awards_vehicles_view.IEventsCache - **DECLARES_METHOD** -> gui.impl.lobby.seniority_awards.seniority_awards_vehicles_view.IEventsCache.getHiddenQuests (Runtime class dictionary)
- gui.impl.lobby.seniority_awards.seniority_awards_vehicles_view.IEventsCache - **DECLARES_METHOD** -> gui.impl.lobby.seniority_awards.seniority_awards_vehicles_view.IEventsCache.getQuestByID (Runtime class dictionary)
- gui.impl.lobby.seniority_awards.seniority_awards_vehicles_view.IEventsCache - **DECLARES_METHOD** -> gui.impl.lobby.seniority_awards.seniority_awards_vehicles_view.IEventsCache.getAffectedAction (Runtime class dictionary)
- gui.impl.lobby.seniority_awards.seniority_awards_vehicles_view.IEventsCache - **DECLARES_METHOD** -> gui.impl.lobby.seniority_awards.seniority_awards_vehicles_view.IEventsCache.getSquadBonusLevelDistance (Runtime class dictionary)
- gui.impl.lobby.seniority_awards.seniority_awards_vehicles_view.IEventsCache - **DECLARES_METHOD** -> gui.impl.lobby.seniority_awards.seniority_awards_vehicles_view.IEventsCache.getProgressiveReward (Runtime class dictionary)
- gui.impl.lobby.seniority_awards.seniority_awards_vehicles_view.IEventsCache - **DECLARES_METHOD** -> gui.impl.lobby.seniority_awards.seniority_awards_vehicles_view.IEventsCache.getRentAction (Runtime class dictionary)
- gui.impl.lobby.seniority_awards.seniority_awards_vehicles_view.IEventsCache - **DECLARES_METHOD** -> gui.impl.lobby.seniority_awards.seniority_awards_vehicles_view.IEventsCache.getEvents (Runtime class dictionary)
- gui.impl.lobby.seniority_awards.seniority_awards_vehicles_view.IEventsCache - **DECLARES_METHOD** -> gui.impl.lobby.seniority_awards.seniority_awards_vehicles_view.IEventsCache.getEconomicsAction (Runtime class dictionary)
- gui.impl.lobby.seniority_awards.seniority_awards_vehicles_view.IEventsCache - **DECLARES_METHOD** -> gui.impl.lobby.seniority_awards.seniority_awards_vehicles_view.IEventsCache.getLockedQuestTypes (Runtime class dictionary)
- gui.impl.lobby.seniority_awards.seniority_awards_vehicles_view.IEventsCache - **DECLARES_METHOD** -> gui.impl.lobby.seniority_awards.seniority_awards_vehicles_view.IEventsCache.hasQuestDelayedRewards (Runtime class dictionary)
- gui.impl.lobby.seniority_awards.seniority_awards_vehicles_view.IEventsCache - **DECLARES_METHOD** -> gui.impl.lobby.seniority_awards.seniority_awards_vehicles_view.IEventsCache.getActions (Runtime class dictionary)
- gui.impl.lobby.seniority_awards.seniority_awards_vehicles_view.IEventsCache - **DECLARES_METHOD** -> gui.impl.lobby.seniority_awards.seniority_awards_vehicles_view.IEventsCache.getSquadZeroBonuses (Runtime class dictionary)
- gui.impl.lobby.seniority_awards.seniority_awards_vehicles_view.IEventsCache - **DECLARES_METHOD** -> gui.impl.lobby.seniority_awards.seniority_awards_vehicles_view.IEventsCache.getBalancedSquadBounds (Runtime class dictionary)
- gui.impl.lobby.seniority_awards.seniority_awards_vehicles_view.IEventsCache - **DECLARES_METHOD** -> gui.impl.lobby.seniority_awards.seniority_awards_vehicles_view.IEventsCache.update (Runtime class dictionary)
- gui.impl.lobby.seniority_awards.seniority_awards_vehicles_view.IEventsCache - **DECLARES_METHOD** -> gui.impl.lobby.seniority_awards.seniority_awards_vehicles_view.IEventsCache.getAdvisableQuests (Runtime class dictionary)
- gui.impl.lobby.seniority_awards.seniority_awards_vehicles_view.IEventsCache - **DECLARES_METHOD** -> gui.impl.lobby.seniority_awards.seniority_awards_vehicles_view.IEventsCache.getPersonalMissions (Runtime class dictionary)
- gui.impl.lobby.seniority_awards.seniority_awards_vehicles_view.IEventsCache - **DECLARES_METHOD** -> gui.impl.lobby.seniority_awards.seniority_awards_vehicles_view.IEventsCache.getQuestsByTokenBonus (Runtime class dictionary)
- gui.impl.lobby.seniority_awards.seniority_awards_vehicles_view.IEventsCache - **DECLARES_METHOD** -> gui.impl.lobby.seniority_awards.seniority_awards_vehicles_view.IEventsCache.getItemAction (Runtime class dictionary)
- gui.impl.lobby.seniority_awards.seniority_awards_vehicles_view.IEventsCache - **DECLARES_METHOD** -> gui.impl.lobby.seniority_awards.seniority_awards_vehicles_view.IEventsCache.getBoosterAction (Runtime class dictionary)
- gui.impl.lobby.seniority_awards.seniority_awards_vehicles_view.IEventsCache - **DECLARES_METHOD** -> gui.impl.lobby.seniority_awards.seniority_awards_vehicles_view.IEventsCache.getDailyEpicQuest (Runtime class dictionary)
- gui.impl.lobby.seniority_awards.seniority_awards_vehicles_view.IEventsCache - **DECLARES_METHOD** -> gui.impl.lobby.seniority_awards.seniority_awards_vehicles_view.IEventsCache.getSquadPenaltyLevelDistance (Runtime class dictionary)
- gui.impl.lobby.seniority_awards.seniority_awards_vehicles_view.IEventsCache - **DECLARES_METHOD** -> gui.impl.lobby.seniority_awards.seniority_awards_vehicles_view.IEventsCache.getQuestsDossierBonuses (Runtime class dictionary)
- gui.impl.lobby.seniority_awards.seniority_awards_vehicles_view.IEventsCache - **DECLARES_METHOD** -> gui.impl.lobby.seniority_awards.seniority_awards_vehicles_view.IEventsCache.getFutureEvents (Runtime class dictionary)
- gui.impl.lobby.seniority_awards.seniority_awards_vehicles_view.ViewSettings - **INHERITS** -> py2to3.patched_typing.Generic (Runtime class __bases__)
- gui.impl.lobby.seniority_awards.seniority_awards_vehicles_view.ViewSettings - **DECLARES_PROPERTY** -> gui.impl.lobby.seniority_awards.seniority_awards_vehicles_view.ViewSettings.sharedLayoutID (Runtime property descriptor)
- gui.impl.lobby.seniority_awards.seniority_awards_vehicles_view.ViewSettings - **DECLARES_PROPERTY** -> gui.impl.lobby.seniority_awards.seniority_awards_vehicles_view.ViewSettings.layoutID (Runtime property descriptor)
- gui.impl.lobby.seniority_awards.seniority_awards_vehicles_view.ViewSettings - **DECLARES_METHOD** -> gui.impl.lobby.seniority_awards.seniority_awards_vehicles_view.ViewSettings.clear (Runtime class dictionary)
- gui.impl.lobby.seniority_awards.seniority_awards_vehicles_view.ViewSettings - **DECLARES_PROPERTY** -> gui.impl.lobby.seniority_awards.seniority_awards_vehicles_view.ViewSettings.flags (Runtime property descriptor)
- gui.impl.lobby.seniority_awards.seniority_awards_vehicles_view.ViewSettings - **DECLARES_PROPERTY** -> gui.impl.lobby.seniority_awards.seniority_awards_vehicles_view.ViewSettings.proxy (Runtime property descriptor)
- gui.impl.lobby.seniority_awards.seniority_awards_vehicles_view.ViewSettings - **DECLARES_PROPERTY** -> gui.impl.lobby.seniority_awards.seniority_awards_vehicles_view.ViewSettings.model (Runtime property descriptor)
- gui.impl.lobby.seniority_awards.seniority_awards_vehicles_view - **EXPOSES_RUNTIME_INSTANCE** -> BWLogging.BWLogger (Instance found in module global namespace)
- gui.impl.lobby.seniority_awards.seniority_awards_vehicles_view - **IMPORTS** -> typing (Runtime module namespace reference)
- gui.impl.lobby.seniority_awards.seniority_awards_vehicles_view.ViewImpl - **INHERITS** -> frameworks.wulf.view.view.View (Runtime class __bases__)
- gui.impl.lobby.seniority_awards.seniority_awards_vehicles_view.ViewImpl - **INHERITS** -> helpers.events_handler.EventsHandler (Runtime class __bases__)
- gui.impl.lobby.seniority_awards.seniority_awards_vehicles_view.ViewImpl - **INHERITS** -> py2to3.patched_typing.Generic (Runtime class __bases__)
- gui.impl.lobby.seniority_awards.seniority_awards_vehicles_view.ViewImpl - **DECLARES_METHOD** -> gui.impl.lobby.seniority_awards.seniority_awards_vehicles_view.ViewImpl._finalize (Runtime class dictionary)
- gui.impl.lobby.seniority_awards.seniority_awards_vehicles_view.ViewImpl - **DECLARES_METHOD** -> gui.impl.lobby.seniority_awards.seniority_awards_vehicles_view.ViewImpl._ViewImpl__createAdvancedTooltipContentWindow (Runtime class dictionary)
- gui.impl.lobby.seniority_awards.seniority_awards_vehicles_view.ViewImpl - **DECLARES_METHOD** -> gui.impl.lobby.seniority_awards.seniority_awards_vehicles_view.ViewImpl.prepareBackportPopOverArgs (Runtime class dictionary)
- gui.impl.lobby.seniority_awards.seniority_awards_vehicles_view.ViewImpl - **DECLARES_METHOD** -> gui.impl.lobby.seniority_awards.seniority_awards_vehicles_view.ViewImpl.createPopOver (Runtime class dictionary)
- gui.impl.lobby.seniority_awards.seniority_awards_vehicles_view.ViewImpl - **DECLARES_METHOD** -> gui.impl.lobby.seniority_awards.seniority_awards_vehicles_view.ViewImpl._ViewImpl__createSpecialTooltipContentWindow (Runtime class dictionary)
- gui.impl.lobby.seniority_awards.seniority_awards_vehicles_view.ViewImpl - **DECLARES_METHOD** -> gui.impl.lobby.seniority_awards.seniority_awards_vehicles_view.ViewImpl.createContextMenu (Runtime class dictionary)
- gui.impl.lobby.seniority_awards.seniority_awards_vehicles_view.ViewImpl - **DECLARES_METHOD** -> gui.impl.lobby.seniority_awards.seniority_awards_vehicles_view.ViewImpl.createPopOverContent (Runtime class dictionary)
- gui.impl.lobby.seniority_awards.seniority_awards_vehicles_view.ViewImpl - **DECLARES_METHOD** -> gui.impl.lobby.seniority_awards.seniority_awards_vehicles_view.ViewImpl.prepareBackportTooltipArgs (Runtime class dictionary)
- gui.impl.lobby.seniority_awards.seniority_awards_vehicles_view.ViewImpl - **DECLARES_METHOD** -> gui.impl.lobby.seniority_awards.seniority_awards_vehicles_view.ViewImpl._onLoading (Runtime class dictionary)
- gui.impl.lobby.seniority_awards.seniority_awards_vehicles_view.ViewImpl - **DECLARES_METHOD** -> gui.impl.lobby.seniority_awards.seniority_awards_vehicles_view.ViewImpl.createContextMenuContent (Runtime class dictionary)
- gui.impl.lobby.seniority_awards.seniority_awards_vehicles_view.ViewImpl - **DECLARES_METHOD** -> gui.impl.lobby.seniority_awards.seniority_awards_vehicles_view.ViewImpl.createToolTip (Runtime class dictionary)
- gui.impl.lobby.seniority_awards.seniority_awards_vehicles_view.ViewImpl - **DECLARES_METHOD** -> gui.impl.lobby.seniority_awards.seniority_awards_vehicles_view.ViewImpl._getPopOverLayer (Runtime class dictionary)
- gui.impl.lobby.seniority_awards.seniority_awards_vehicles_view.ViewImpl - **DECLARES_METHOD** -> gui.impl.lobby.seniority_awards.seniority_awards_vehicles_view.ViewImpl.createToolTipContent (Runtime class dictionary)
- gui.impl.lobby.seniority_awards.seniority_awards_vehicles_view.ViewImpl - **DECLARES_METHOD** -> gui.impl.lobby.seniority_awards.seniority_awards_vehicles_view.ViewImpl._ViewImpl__createBackportPopOverContent (Runtime class dictionary)
- gui.impl.lobby.seniority_awards.seniority_awards_vehicles_view - **EXPOSES_RUNTIME_INSTANCE** -> sound_gui_manager.CommonSoundSpaceSettings (Instance found in module global namespace)
- gui.impl.lobby.seniority_awards.seniority_awards_vehicles_view - **IMPORTS** -> BigWorld (Runtime module namespace reference)
- gui.impl.lobby.seniority_awards.seniority_awards_vehicles_view.SeniorityRewardVehiclesWindow - **INHERITS** -> gui.impl.pub.lobby_window.LobbyNotificationWindow (Runtime class __bases__)
- gui.impl.lobby.seniority_awards.seniority_awards_vehicles_view.SeniorityAwardsTooltipConstants - **INHERITS** -> frameworks.wulf.view.view_model.ViewModel (Runtime class __bases__)
- gui.impl.lobby.seniority_awards.seniority_awards_vehicles_view.SeniorityAwardsTooltipConstants - **DECLARES_METHOD** -> gui.impl.lobby.seniority_awards.seniority_awards_vehicles_view.SeniorityAwardsTooltipConstants._initialize (Runtime class dictionary)
- gui.impl.lobby.seniority_awards.seniority_awards_vehicles_view.AsyncReturn - **INHERITS** -> exceptions.StopIteration (Runtime class __bases__)
- gui.impl.lobby.seniority_awards.seniority_awards_vehicles_view.ShopOnOpenState - **INHERITS** -> enum.Enum (Runtime class __bases__)
- gui.impl.lobby.seniority_awards.seniority_awards_vehicles_view.ShopOnOpenState - **DECLARES_METHOD** -> gui.impl.lobby.seniority_awards.seniority_awards_vehicles_view.ShopOnOpenState._member_type_ (Runtime class dictionary)
- gui.impl.lobby.seniority_awards.seniority_awards_vehicles_view.IItemsCache - **INHERITS** -> skeletons.gui.shared.utils.requesters.IRequester (Runtime class __bases__)
- gui.impl.lobby.seniority_awards.seniority_awards_vehicles_view.IItemsCache - **DECLARES_PROPERTY** -> gui.impl.lobby.seniority_awards.seniority_awards_vehicles_view.IItemsCache.waitForSync (Runtime property descriptor)
- gui.impl.lobby.seniority_awards.seniority_awards_vehicles_view.IItemsCache - **DECLARES_PROPERTY** -> gui.impl.lobby.seniority_awards.seniority_awards_vehicles_view.IItemsCache.items (Runtime property descriptor)
- gui.impl.lobby.seniority_awards.seniority_awards_vehicles_view.IItemsCache - **DECLARES_PROPERTY** -> gui.impl.lobby.seniority_awards.seniority_awards_vehicles_view.IItemsCache.compatVehiclesCache (Runtime property descriptor)
- gui.impl.lobby.seniority_awards.seniority_awards_vehicles_view.IItemsCache - **DECLARES_METHOD** -> gui.impl.lobby.seniority_awards.seniority_awards_vehicles_view.IItemsCache.update (Runtime class dictionary)
- gui.impl.lobby.seniority_awards.seniority_awards_vehicles_view.IItemsCache - **DECLARES_METHOD** -> gui.impl.lobby.seniority_awards.seniority_awards_vehicles_view.IItemsCache.fini (Runtime class dictionary)
- gui.impl.lobby.seniority_awards.seniority_awards_vehicles_view.IItemsCache - **DECLARES_METHOD** -> gui.impl.lobby.seniority_awards.seniority_awards_vehicles_view.IItemsCache.init (Runtime class dictionary)
- gui.impl.lobby.seniority_awards.seniority_awards_vehicles_view.IItemsCache - **DECLARES_METHOD** -> gui.impl.lobby.seniority_awards.seniority_awards_vehicles_view.IItemsCache.onDisconnected (Runtime class dictionary)
- gui.impl.lobby.seniority_awards.seniority_awards_vehicles_view.ILobbyContext - **INHERITS** -> __builtin__.object (Runtime class __bases__)
- gui.impl.lobby.seniority_awards.seniority_awards_vehicles_view.ILobbyContext - **DECLARES_METHOD** -> gui.impl.lobby.seniority_awards.seniority_awards_vehicles_view.ILobbyContext.getCredentials (Runtime class dictionary)
- gui.impl.lobby.seniority_awards.seniority_awards_vehicles_view.ILobbyContext - **DECLARES_METHOD** -> gui.impl.lobby.seniority_awards.seniority_awards_vehicles_view.ILobbyContext.updateGuiCtx (Runtime class dictionary)
- gui.impl.lobby.seniority_awards.seniority_awards_vehicles_view.ILobbyContext - **DECLARES_METHOD** -> gui.impl.lobby.seniority_awards.seniority_awards_vehicles_view.ILobbyContext.getPlayerFullName (Runtime class dictionary)
- gui.impl.lobby.seniority_awards.seniority_awards_vehicles_view.ILobbyContext - **DECLARES_METHOD** -> gui.impl.lobby.seniority_awards.seniority_awards_vehicles_view.ILobbyContext.addHeaderNavigationConfirmator (Runtime class dictionary)
- gui.impl.lobby.seniority_awards.seniority_awards_vehicles_view.ILobbyContext - **DECLARES_METHOD** -> gui.impl.lobby.seniority_awards.seniority_awards_vehicles_view.ILobbyContext.getRegionCode (Runtime class dictionary)
- gui.impl.lobby.seniority_awards.seniority_awards_vehicles_view.ILobbyContext - **DECLARES_METHOD** -> gui.impl.lobby.seniority_awards.seniority_awards_vehicles_view.ILobbyContext.getServerSettings (Runtime class dictionary)
- gui.impl.lobby.seniority_awards.seniority_awards_vehicles_view.ILobbyContext - **DECLARES_PROPERTY** -> gui.impl.lobby.seniority_awards.seniority_awards_vehicles_view.ILobbyContext.needLogUXEvents (Runtime property descriptor)
- gui.impl.lobby.seniority_awards.seniority_awards_vehicles_view.ILobbyContext - **DECLARES_METHOD** -> gui.impl.lobby.seniority_awards.seniority_awards_vehicles_view.ILobbyContext.getClientIDByArenaUniqueID (Runtime class dictionary)
- gui.impl.lobby.seniority_awards.seniority_awards_vehicles_view.ILobbyContext - **DECLARES_METHOD** -> gui.impl.lobby.seniority_awards.seniority_awards_vehicles_view.ILobbyContext.addPlatoonCreationConfirmator (Runtime class dictionary)
- gui.impl.lobby.seniority_awards.seniority_awards_vehicles_view.ILobbyContext - **DECLARES_METHOD** -> gui.impl.lobby.seniority_awards.seniority_awards_vehicles_view.ILobbyContext.onAccountBecomePlayer (Runtime class dictionary)
- gui.impl.lobby.seniority_awards.seniority_awards_vehicles_view.ILobbyContext - **DECLARES_METHOD** -> gui.impl.lobby.seniority_awards.seniority_awards_vehicles_view.ILobbyContext.deletePlatoonCreationConfirmator (Runtime class dictionary)
- gui.impl.lobby.seniority_awards.seniority_awards_vehicles_view.ILobbyContext - **DECLARES_METHOD** -> gui.impl.lobby.seniority_awards.seniority_awards_vehicles_view.ILobbyContext.deleteFightButtonConfirmator (Runtime class dictionary)
- gui.impl.lobby.seniority_awards.seniority_awards_vehicles_view.ILobbyContext - **DECLARES_METHOD** -> gui.impl.lobby.seniority_awards.seniority_awards_vehicles_view.ILobbyContext.isPeripheryAvailable (Runtime class dictionary)
- gui.impl.lobby.seniority_awards.seniority_awards_vehicles_view.ILobbyContext - **DECLARES_METHOD** -> gui.impl.lobby.seniority_awards.seniority_awards_vehicles_view.ILobbyContext.isAnotherPeriphery (Runtime class dictionary)
- gui.impl.lobby.seniority_awards.seniority_awards_vehicles_view.ILobbyContext - **DECLARES_METHOD** -> gui.impl.lobby.seniority_awards.seniority_awards_vehicles_view.ILobbyContext.onAccountShowGUI (Runtime class dictionary)
- gui.impl.lobby.seniority_awards.seniority_awards_vehicles_view.ILobbyContext - **DECLARES_METHOD** -> gui.impl.lobby.seniority_awards.seniority_awards_vehicles_view.ILobbyContext.isAccountComplete (Runtime class dictionary)
- gui.impl.lobby.seniority_awards.seniority_awards_vehicles_view.ILobbyContext - **DECLARES_METHOD** -> gui.impl.lobby.seniority_awards.seniority_awards_vehicles_view.ILobbyContext.addFightButtonConfirmator (Runtime class dictionary)
- gui.impl.lobby.seniority_awards.seniority_awards_vehicles_view.ILobbyContext - **DECLARES_METHOD** -> gui.impl.lobby.seniority_awards.seniority_awards_vehicles_view.ILobbyContext.getPeripheryName (Runtime class dictionary)
- gui.impl.lobby.seniority_awards.seniority_awards_vehicles_view.ILobbyContext - **DECLARES_METHOD** -> gui.impl.lobby.seniority_awards.seniority_awards_vehicles_view.ILobbyContext.setCredentials (Runtime class dictionary)
- gui.impl.lobby.seniority_awards.seniority_awards_vehicles_view.ILobbyContext - **DECLARES_METHOD** -> gui.impl.lobby.seniority_awards.seniority_awards_vehicles_view.ILobbyContext.isPlatoonCreationPossible (Runtime class dictionary)
- gui.impl.lobby.seniority_awards.seniority_awards_vehicles_view.ILobbyContext - **DECLARES_METHOD** -> gui.impl.lobby.seniority_awards.seniority_awards_vehicles_view.ILobbyContext.update (Runtime class dictionary)
- gui.impl.lobby.seniority_awards.seniority_awards_vehicles_view.ILobbyContext - **DECLARES_METHOD** -> gui.impl.lobby.seniority_awards.seniority_awards_vehicles_view.ILobbyContext.getClanAbbrev (Runtime class dictionary)
- gui.impl.lobby.seniority_awards.seniority_awards_vehicles_view.ILobbyContext - **DECLARES_METHOD** -> gui.impl.lobby.seniority_awards.seniority_awards_vehicles_view.ILobbyContext.isHeaderNavigationPossible (Runtime class dictionary)
- gui.impl.lobby.seniority_awards.seniority_awards_vehicles_view.ILobbyContext - **DECLARES_METHOD** -> gui.impl.lobby.seniority_awards.seniority_awards_vehicles_view.ILobbyContext.setServerSettings (Runtime class dictionary)
- gui.impl.lobby.seniority_awards.seniority_awards_vehicles_view.ILobbyContext - **DECLARES_METHOD** -> gui.impl.lobby.seniority_awards.seniority_awards_vehicles_view.ILobbyContext.setAccountComplete (Runtime class dictionary)
- gui.impl.lobby.seniority_awards.seniority_awards_vehicles_view.ILobbyContext - **DECLARES_METHOD** -> gui.impl.lobby.seniority_awards.seniority_awards_vehicles_view.ILobbyContext.updateBattlesCount (Runtime class dictionary)
- gui.impl.lobby.seniority_awards.seniority_awards_vehicles_view.ILobbyContext - **DECLARES_METHOD** -> gui.impl.lobby.seniority_awards.seniority_awards_vehicles_view.ILobbyContext.getBattlesCount (Runtime class dictionary)
- gui.impl.lobby.seniority_awards.seniority_awards_vehicles_view.ILobbyContext - **DECLARES_METHOD** -> gui.impl.lobby.seniority_awards.seniority_awards_vehicles_view.ILobbyContext.getArenaUniqueIDByClientID (Runtime class dictionary)
- gui.impl.lobby.seniority_awards.seniority_awards_vehicles_view.ILobbyContext - **DECLARES_METHOD** -> gui.impl.lobby.seniority_awards.seniority_awards_vehicles_view.ILobbyContext.clear (Runtime class dictionary)
- gui.impl.lobby.seniority_awards.seniority_awards_vehicles_view.ILobbyContext - **DECLARES_METHOD** -> gui.impl.lobby.seniority_awards.seniority_awards_vehicles_view.ILobbyContext.getGuiCtx (Runtime class dictionary)
- gui.impl.lobby.seniority_awards.seniority_awards_vehicles_view.ILobbyContext - **DECLARES_METHOD** -> gui.impl.lobby.seniority_awards.seniority_awards_vehicles_view.ILobbyContext.isFightButtonPressPossible (Runtime class dictionary)
- gui.impl.lobby.seniority_awards.seniority_awards_vehicles_view.ILobbyContext - **DECLARES_PROPERTY** -> gui.impl.lobby.seniority_awards.seniority_awards_vehicles_view.ILobbyContext.collectUiStats (Runtime property descriptor)
- gui.impl.lobby.seniority_awards.seniority_awards_vehicles_view.ILobbyContext - **DECLARES_METHOD** -> gui.impl.lobby.seniority_awards.seniority_awards_vehicles_view.ILobbyContext.deleteHeaderNavigationConfirmator (Runtime class dictionary)
- gui.impl.lobby.seniority_awards.seniority_awards_vehicles_view.SeniorityAwardsTooltip - **INHERITS** -> gui.impl.pub.view_impl.ViewImpl (Runtime class __bases__)
- gui.impl.lobby.seniority_awards.seniority_awards_vehicles_view.SeniorityAwardsTooltip - **DECLARES_METHOD** -> gui.impl.lobby.seniority_awards.seniority_awards_vehicles_view.SeniorityAwardsTooltip._onLoading (Runtime class dictionary)
- gui.impl.lobby.seniority_awards.seniority_awards_vehicles_view.SeniorityAwardsTooltip - **DECLARES_PROPERTY** -> gui.impl.lobby.seniority_awards.seniority_awards_vehicles_view.SeniorityAwardsTooltip.viewModel (Runtime property descriptor)
- gui.impl.lobby.seniority_awards.seniority_awards_vehicles_view - **IMPORTS** -> logging (Runtime module namespace reference)
- gui.impl.lobby.seniority_awards.seniority_awards_vehicles_view.WindowLayer - **INHERITS** -> shared_utils.CONST_CONTAINER (Runtime class __bases__)
- gui.impl.lobby.seniority_awards.seniority_awards_vehicles_view.LobbyNotificationWindow - **INHERITS** -> gui.impl.pub.lobby_window.LobbyWindow (Runtime class __bases__)
- gui.impl.lobby.seniority_awards.seniority_awards_vehicles_view.LobbyNotificationWindow - **DECLARES_METHOD** -> gui.impl.lobby.seniority_awards.seniority_awards_vehicles_view.LobbyNotificationWindow.load (Runtime class dictionary)
- gui.impl.lobby.seniority_awards.seniority_awards_vehicles_view.LobbyNotificationWindow - **DECLARES_METHOD** -> gui.impl.lobby.seniority_awards.seniority_awards_vehicles_view.LobbyNotificationWindow._getParent (Runtime class dictionary)
- gui.impl.lobby.seniority_awards.seniority_awards_vehicles_view.BrokenPromiseError - **INHERITS** -> soft_exception.SoftException (Runtime class __bases__)
- gui.impl.lobby.seniority_awards.seniority_awards_vehicles_view - **IMPORTS** -> helpers.dependency (Runtime module namespace reference)
- gui.impl.lobby.seniority_awards.seniority_awards_vehicles_view.VehicleSelectionState - **INHERITS** -> enum.Enum (Runtime class __bases__)
- gui.impl.lobby.seniority_awards.seniority_awards_vehicles_view.VehicleSelectionState - **DECLARES_METHOD** -> gui.impl.lobby.seniority_awards.seniority_awards_vehicles_view.VehicleSelectionState._member_type_ (Runtime class dictionary)
- gui.impl.lobby.seniority_awards.seniority_awards_vehicles_view.SeniorityRewardVehiclesView - **INHERITS** -> gui.impl.pub.view_impl.ViewImpl (Runtime class __bases__)
- gui.impl.lobby.seniority_awards.seniority_awards_vehicles_view.SeniorityRewardVehiclesView - **DECLARES_METHOD** -> gui.impl.lobby.seniority_awards.seniority_awards_vehicles_view.SeniorityRewardVehiclesView.getTooltipData (Runtime class dictionary)
- gui.impl.lobby.seniority_awards.seniority_awards_vehicles_view.SeniorityRewardVehiclesView - **DECLARES_METHOD** -> gui.impl.lobby.seniority_awards.seniority_awards_vehicles_view.SeniorityRewardVehiclesView._SeniorityRewardVehiclesView__onQuestsReceived (Runtime class dictionary)
- gui.impl.lobby.seniority_awards.seniority_awards_vehicles_view.SeniorityRewardVehiclesView - **DECLARES_METHOD** -> gui.impl.lobby.seniority_awards.seniority_awards_vehicles_view.SeniorityRewardVehiclesView._SeniorityRewardVehiclesView__handleOnSelectVehicleReward (Runtime class dictionary)
- gui.impl.lobby.seniority_awards.seniority_awards_vehicles_view.SeniorityRewardVehiclesView - **DECLARES_METHOD** -> gui.impl.lobby.seniority_awards.seniority_awards_vehicles_view.SeniorityRewardVehiclesView._SeniorityRewardVehiclesView__handleOnMoreRewards (Runtime class dictionary)
- gui.impl.lobby.seniority_awards.seniority_awards_vehicles_view.SeniorityRewardVehiclesView - **DECLARES_METHOD** -> gui.impl.lobby.seniority_awards.seniority_awards_vehicles_view.SeniorityRewardVehiclesView._SeniorityRewardVehiclesView__getShopOnOpenState (Runtime class dictionary)
- gui.impl.lobby.seniority_awards.seniority_awards_vehicles_view.SeniorityRewardVehiclesView - **DECLARES_METHOD** -> gui.impl.lobby.seniority_awards.seniority_awards_vehicles_view.SeniorityRewardVehiclesView.createToolTip (Runtime class dictionary)
- gui.impl.lobby.seniority_awards.seniority_awards_vehicles_view.SeniorityRewardVehiclesView - **DECLARES_METHOD** -> gui.impl.lobby.seniority_awards.seniority_awards_vehicles_view.SeniorityRewardVehiclesView.createToolTipContent (Runtime class dictionary)
- gui.impl.lobby.seniority_awards.seniority_awards_vehicles_view.SeniorityRewardVehiclesView - **DECLARES_METHOD** -> gui.impl.lobby.seniority_awards.seniority_awards_vehicles_view.SeniorityRewardVehiclesView._SeniorityRewardVehiclesView__setCurrency (Runtime class dictionary)
- gui.impl.lobby.seniority_awards.seniority_awards_vehicles_view.SeniorityRewardVehiclesView - **DECLARES_METHOD** -> gui.impl.lobby.seniority_awards.seniority_awards_vehicles_view.SeniorityRewardVehiclesView._SeniorityRewardVehiclesView__hideWaiting (Runtime class dictionary)
- gui.impl.lobby.seniority_awards.seniority_awards_vehicles_view.SeniorityRewardVehiclesView - **DECLARES_PROPERTY** -> gui.impl.lobby.seniority_awards.seniority_awards_vehicles_view.SeniorityRewardVehiclesView.viewModel (Runtime property descriptor)
- gui.impl.lobby.seniority_awards.seniority_awards_vehicles_view.SeniorityRewardVehiclesView - **DECLARES_METHOD** -> gui.impl.lobby.seniority_awards.seniority_awards_vehicles_view.SeniorityRewardVehiclesView._finalize (Runtime class dictionary)
- gui.impl.lobby.seniority_awards.seniority_awards_vehicles_view.SeniorityRewardVehiclesView - **DECLARES_METHOD** -> gui.impl.lobby.seniority_awards.seniority_awards_vehicles_view.SeniorityRewardVehiclesView._SeniorityRewardVehiclesView__updateModelAfterSelection (Runtime class dictionary)
- gui.impl.lobby.seniority_awards.seniority_awards_vehicles_view.SeniorityRewardVehiclesView - **DECLARES_METHOD** -> gui.impl.lobby.seniority_awards.seniority_awards_vehicles_view.SeniorityRewardVehiclesView._SeniorityRewardVehiclesView__updateVehicles (Runtime class dictionary)
- gui.impl.lobby.seniority_awards.seniority_awards_vehicles_view.SeniorityRewardVehiclesView - **DECLARES_METHOD** -> gui.impl.lobby.seniority_awards.seniority_awards_vehicles_view.SeniorityRewardVehiclesView._SeniorityRewardVehiclesView__selectVehicleReward (Runtime class dictionary)
- gui.impl.lobby.seniority_awards.seniority_awards_vehicles_view.SeniorityRewardVehiclesView - **DECLARES_METHOD** -> gui.impl.lobby.seniority_awards.seniority_awards_vehicles_view.SeniorityRewardVehiclesView._getIsOtgRewardsAvailable (Runtime class dictionary)
- gui.impl.lobby.seniority_awards.seniority_awards_vehicles_view.SeniorityRewardVehiclesView - **DECLARES_METHOD** -> gui.impl.lobby.seniority_awards.seniority_awards_vehicles_view.SeniorityRewardVehiclesView._SeniorityRewardVehiclesView__handleShowHangar (Runtime class dictionary)
- gui.impl.lobby.seniority_awards.seniority_awards_vehicles_view.SeniorityRewardVehiclesView - **DECLARES_METHOD** -> gui.impl.lobby.seniority_awards.seniority_awards_vehicles_view.SeniorityRewardVehiclesView._getEvents (Runtime class dictionary)
- gui.impl.lobby.seniority_awards.seniority_awards_vehicles_view.SeniorityRewardVehiclesView - **DECLARES_METHOD** -> gui.impl.lobby.seniority_awards.seniority_awards_vehicles_view.SeniorityRewardVehiclesView._SeniorityRewardVehiclesView__onVehicleSelectionChanged (Runtime class dictionary)
- gui.impl.lobby.seniority_awards.seniority_awards_vehicles_view.SeniorityRewardVehiclesView - **DECLARES_METHOD** -> gui.impl.lobby.seniority_awards.seniority_awards_vehicles_view.SeniorityRewardVehiclesView._SeniorityRewardVehiclesView__setRewards (Runtime class dictionary)
- gui.impl.lobby.seniority_awards.seniority_awards_vehicles_view.SeniorityRewardVehiclesView - **DECLARES_METHOD** -> gui.impl.lobby.seniority_awards.seniority_awards_vehicles_view.SeniorityRewardVehiclesView._SeniorityRewardVehiclesView__setAvailableVehicles (Runtime class dictionary)
- gui.impl.lobby.seniority_awards.seniority_awards_vehicles_view.SeniorityRewardVehiclesView - **DECLARES_METHOD** -> gui.impl.lobby.seniority_awards.seniority_awards_vehicles_view.SeniorityRewardVehiclesView._SeniorityRewardVehiclesView__showWaiting (Runtime class dictionary)
- gui.impl.lobby.seniority_awards.seniority_awards_vehicles_view.SeniorityRewardVehiclesView - **DECLARES_METHOD** -> gui.impl.lobby.seniority_awards.seniority_awards_vehicles_view.SeniorityRewardVehiclesView._onLoading (Runtime class dictionary)
- gui.impl.lobby.seniority_awards.seniority_awards_vehicles_view.SeniorityRewardVehiclesView - **DECLARES_METHOD** -> gui.impl.lobby.seniority_awards.seniority_awards_vehicles_view.SeniorityRewardVehiclesView._getIsInitialFlow (Runtime class dictionary)
- gui.impl.lobby.seniority_awards.seniority_awards_vehicles_view.SeniorityRewardVehiclesView - **DECLARES_METHOD** -> gui.impl.lobby.seniority_awards.seniority_awards_vehicles_view.SeniorityRewardVehiclesView._SeniorityRewardVehiclesView__onSettingsChange (Runtime class dictionary)
- gui.impl.lobby.seniority_awards.seniority_awards_vehicles_view.SeniorityRewardVehiclesView - **DECLARES_METHOD** -> gui.impl.lobby.seniority_awards.seniority_awards_vehicles_view.SeniorityRewardVehiclesView._SeniorityRewardVehiclesView__onVehicleForSelectionChanged (Runtime class dictionary)
- gui.impl.lobby.seniority_awards.seniority_awards_vehicles_view.SeniorityRewardVehiclesView - **DECLARES_PROPERTY** -> gui.impl.lobby.seniority_awards.seniority_awards_vehicles_view.SeniorityRewardVehiclesView._SeniorityRewardVehiclesView__needBlockShopTransition (Runtime property descriptor)
- gui.impl.lobby.seniority_awards.seniority_awards_vehicles_view.SeniorityRewardVehiclesView - **DECLARES_METHOD** -> gui.impl.lobby.seniority_awards.seniority_awards_vehicles_view.SeniorityRewardVehiclesView._SeniorityRewardVehiclesView__handleOnClose (Runtime class dictionary)
- gui.impl.lobby.seniority_awards.seniority_awards_vehicles_view.SeniorityRewardVehiclesView - **DECLARES_METHOD** -> gui.impl.lobby.seniority_awards.seniority_awards_vehicles_view.SeniorityRewardVehiclesView._SeniorityRewardVehiclesView__getBackportTooltipData (Runtime class dictionary)
- gui.impl.lobby.seniority_awards.seniority_awards_vehicles_view.SeniorityRewardVehiclesView - **DECLARES_METHOD** -> gui.impl.lobby.seniority_awards.seniority_awards_vehicles_view.SeniorityRewardVehiclesView._SeniorityRewardVehiclesView__onShopBtnClick (Runtime class dictionary)
- gui.impl.lobby.seniority_awards.seniority_awards_vehicles_view.AsyncScope - **INHERITS** -> __builtin__.object (Runtime class __bases__)
- gui.impl.lobby.seniority_awards.seniority_awards_vehicles_view.AsyncScope - **DECLARES_METHOD** -> gui.impl.lobby.seniority_awards.seniority_awards_vehicles_view.AsyncScope.destroy (Runtime class dictionary)
- gui.impl.lobby.seniority_awards.seniority_awards_vehicles_view.AsyncScope - **DECLARES_METHOD** -> gui.impl.lobby.seniority_awards.seniority_awards_vehicles_view.AsyncScope.registerObject (Runtime class dictionary)