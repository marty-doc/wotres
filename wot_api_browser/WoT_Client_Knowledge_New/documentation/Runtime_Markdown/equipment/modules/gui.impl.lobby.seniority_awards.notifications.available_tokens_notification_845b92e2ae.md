# gui.impl.lobby.seniority_awards.notifications.available_tokens_notification

- **Source:** REPL
- **Source Status:** CONFIRMED
- **Topic:** Equipment and Consumables
- **Identifier:** REPL://module/gui.impl.lobby.seniority_awards.notifications.available_tokens_notification
- **Objects:** 69
- **Updated:** 2026-12-02 11:13:13

## Objects

### gui.impl.lobby.seniority_awards.notifications.available_tokens_notification

- Type: module
- Evidence Levels: CONFIRMED

**Representation:**

scripts/client/gui/impl/lobby/seniority_awards/notifications/available_tokens_notification.pyc

**Attributes and Metadata (JSON):**

{
  "attribute_count": 16, 
  "attribute_names": [
    "AvailableTokensModel", 
    "AvailableTokensNotification", 
    "CoinsNotificationLogger", 
    "ISeniorityAwardsController", 
    "NotificationBase", 
    "SeniorityAwardsLogSpaces", 
    "absolute_import", 
    "dependency", 
    "getPlayerSeniorityAwardsUrl", 
    "showShop"
  ]
}

**Additional Topics:** User Interface, Social Features and Communication

### gui.impl.lobby.seniority_awards.notifications.available_tokens_notification.AvailableTokensModel

- Type: class
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "attribute_count": 13, 
  "attribute_names": [
    "_initialize", 
    "getCount", 
    "getIsDisabled", 
    "getTimeLeft", 
    "onClick", 
    "onClose", 
    "setCount", 
    "setIsDisabled", 
    "setTimeLeft"
  ], 
  "bases": [
    "gui.impl.gen.view_models.common.notification_base_model.NotificationBaseModel"
  ]
}

**Additional Topics:** Battle Modes and Scenarios, User Interface, Social Features and Communication

### gui.impl.lobby.seniority_awards.notifications.available_tokens_notification.AvailableTokensModel._initialize

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.seniority_awards.notifications.available_tokens_notification.AvailableTokensModel"
}

**Additional Topics:** Battle Modes and Scenarios, User Interface, Social Features and Communication

### gui.impl.lobby.seniority_awards.notifications.available_tokens_notification.AvailableTokensModel.getCount

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.seniority_awards.notifications.available_tokens_notification.AvailableTokensModel"
}

**Additional Topics:** Battle Modes and Scenarios, User Interface, Social Features and Communication

### gui.impl.lobby.seniority_awards.notifications.available_tokens_notification.AvailableTokensModel.getIsDisabled

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.seniority_awards.notifications.available_tokens_notification.AvailableTokensModel"
}

**Additional Topics:** Battle Modes and Scenarios, User Interface, Social Features and Communication

### gui.impl.lobby.seniority_awards.notifications.available_tokens_notification.AvailableTokensModel.getTimeLeft

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.seniority_awards.notifications.available_tokens_notification.AvailableTokensModel"
}

**Additional Topics:** Battle Modes and Scenarios, User Interface, Social Features and Communication

### gui.impl.lobby.seniority_awards.notifications.available_tokens_notification.AvailableTokensModel.setCount

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, value)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.seniority_awards.notifications.available_tokens_notification.AvailableTokensModel"
}

**Additional Topics:** Battle Modes and Scenarios, User Interface, Social Features and Communication

### gui.impl.lobby.seniority_awards.notifications.available_tokens_notification.AvailableTokensModel.setIsDisabled

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, value)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.seniority_awards.notifications.available_tokens_notification.AvailableTokensModel"
}

**Additional Topics:** Battle Modes and Scenarios, User Interface, Social Features and Communication

### gui.impl.lobby.seniority_awards.notifications.available_tokens_notification.AvailableTokensModel.setTimeLeft

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, value)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.seniority_awards.notifications.available_tokens_notification.AvailableTokensModel"
}

**Additional Topics:** Battle Modes and Scenarios, User Interface, Social Features and Communication

### gui.impl.lobby.seniority_awards.notifications.available_tokens_notification.AvailableTokensNotification

- Type: class
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "attribute_count": 15, 
  "attribute_names": [
    "_AvailableTokensNotification__getTimeLeft", 
    "_AvailableTokensNotification__onClick", 
    "_AvailableTokensNotification__onClose", 
    "_AvailableTokensNotification__seniorityAwardsController", 
    "_abc_cache", 
    "_abc_negative_cache", 
    "_abc_negative_cache_version", 
    "_abc_registry", 
    "_getEvents", 
    "_update", 
    "viewModel"
  ], 
  "bases": [
    "gui.impl.lobby.gf_notifications.notification_base.NotificationBase"
  ]
}

**Additional Topics:** User Interface, Social Features and Communication

### gui.impl.lobby.seniority_awards.notifications.available_tokens_notification.AvailableTokensNotification._AvailableTokensNotification__getTimeLeft

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.seniority_awards.notifications.available_tokens_notification.AvailableTokensNotification"
}

**Additional Topics:** User Interface, Social Features and Communication

### gui.impl.lobby.seniority_awards.notifications.available_tokens_notification.AvailableTokensNotification._AvailableTokensNotification__onClick

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.seniority_awards.notifications.available_tokens_notification.AvailableTokensNotification"
}

**Additional Topics:** User Interface, Social Features and Communication

### gui.impl.lobby.seniority_awards.notifications.available_tokens_notification.AvailableTokensNotification._AvailableTokensNotification__onClose

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.seniority_awards.notifications.available_tokens_notification.AvailableTokensNotification"
}

**Additional Topics:** User Interface, Social Features and Communication

### gui.impl.lobby.seniority_awards.notifications.available_tokens_notification.AvailableTokensNotification._getEvents

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.seniority_awards.notifications.available_tokens_notification.AvailableTokensNotification"
}

**Additional Topics:** Events and Handlers, User Interface, Social Features and Communication

### gui.impl.lobby.seniority_awards.notifications.available_tokens_notification.AvailableTokensNotification._update

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.seniority_awards.notifications.available_tokens_notification.AvailableTokensNotification"
}

**Additional Topics:** User Interface, Social Features and Communication

### gui.impl.lobby.seniority_awards.notifications.available_tokens_notification.AvailableTokensNotification.viewModel

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.impl.lobby.seniority_awards.notifications.available_tokens_notification.AvailableTokensNotification"
}

**Additional Topics:** User Interface, Battle Modes and Scenarios, Social Features and Communication

### gui.impl.lobby.seniority_awards.notifications.available_tokens_notification.CoinsNotificationLogger

- Type: class
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "attribute_count": 5, 
  "attribute_names": [
    "handleClickAction", 
    "handleDisplayedAction"
  ], 
  "bases": [
    "uilogging.seniority_awards.loggers.SeniorityAwardsMetricsLogger"
  ]
}

**Additional Topics:** User Interface, Logging and Diagnostics, Social Features and Communication

### gui.impl.lobby.seniority_awards.notifications.available_tokens_notification.CoinsNotificationLogger.handleClickAction

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (*args, **kwArgs)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.seniority_awards.notifications.available_tokens_notification.CoinsNotificationLogger"
}

**Additional Topics:** User Interface, Logging and Diagnostics, Social Features and Communication

### gui.impl.lobby.seniority_awards.notifications.available_tokens_notification.CoinsNotificationLogger.handleDisplayedAction

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (*args, **kwArgs)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.seniority_awards.notifications.available_tokens_notification.CoinsNotificationLogger"
}

**Additional Topics:** User Interface, Logging and Diagnostics, Social Features and Communication

### gui.impl.lobby.seniority_awards.notifications.available_tokens_notification.ISeniorityAwardsController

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

**Additional Topics:** Entities and Components, User Interface, Social Features and Communication

### gui.impl.lobby.seniority_awards.notifications.available_tokens_notification.ISeniorityAwardsController.claimReward

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.seniority_awards.notifications.available_tokens_notification.ISeniorityAwardsController"
}

**Additional Topics:** Entities and Components, User Interface, Progression and Economy, Social Features and Communication

### gui.impl.lobby.seniority_awards.notifications.available_tokens_notification.ISeniorityAwardsController.claimVehicleRewardTokenPattern

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.impl.lobby.seniority_awards.notifications.available_tokens_notification.ISeniorityAwardsController"
}

**Additional Topics:** Entities and Components, User Interface, Progression and Economy, Social Features and Communication

### gui.impl.lobby.seniority_awards.notifications.available_tokens_notification.ISeniorityAwardsController.completedSeniorityAwardsQuests

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.impl.lobby.seniority_awards.notifications.available_tokens_notification.ISeniorityAwardsController"
}

**Additional Topics:** Entities and Components, User Interface, Missions and Objectives, Social Features and Communication

### gui.impl.lobby.seniority_awards.notifications.available_tokens_notification.ISeniorityAwardsController.config

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.impl.lobby.seniority_awards.notifications.available_tokens_notification.ISeniorityAwardsController"
}

**Additional Topics:** Entities and Components, User Interface, Resources and Configuration, Social Features and Communication

### gui.impl.lobby.seniority_awards.notifications.available_tokens_notification.ISeniorityAwardsController.getAvailableVehicleSelectionRewards

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.seniority_awards.notifications.available_tokens_notification.ISeniorityAwardsController"
}

**Additional Topics:** Entities and Components, User Interface, Progression and Economy, Social Features and Communication

### gui.impl.lobby.seniority_awards.notifications.available_tokens_notification.ISeniorityAwardsController.getCategoryForQuests

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, completedQuests)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.seniority_awards.notifications.available_tokens_notification.ISeniorityAwardsController"
}

**Additional Topics:** Entities and Components, User Interface, Missions and Objectives, Social Features and Communication

### gui.impl.lobby.seniority_awards.notifications.available_tokens_notification.ISeniorityAwardsController.getSACoin

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.seniority_awards.notifications.available_tokens_notification.ISeniorityAwardsController"
}

**Additional Topics:** Entities and Components, User Interface, Social Features and Communication

### gui.impl.lobby.seniority_awards.notifications.available_tokens_notification.ISeniorityAwardsController.getSeniorityLevel

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (completedQuests, regexp)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.seniority_awards.notifications.available_tokens_notification.ISeniorityAwardsController"
}

**Additional Topics:** Entities and Components, User Interface, Social Features and Communication

### gui.impl.lobby.seniority_awards.notifications.available_tokens_notification.ISeniorityAwardsController.getTestGroupForQuests

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, completedQuests)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.seniority_awards.notifications.available_tokens_notification.ISeniorityAwardsController"
}

**Additional Topics:** Entities and Components, User Interface, Missions and Objectives, Social Features and Communication

### gui.impl.lobby.seniority_awards.notifications.available_tokens_notification.ISeniorityAwardsController.getVehicleSelectionQuestReward

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, vehicleRewardId)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.seniority_awards.notifications.available_tokens_notification.ISeniorityAwardsController"
}

**Additional Topics:** Entities and Components, User Interface, Missions and Objectives, Progression and Economy

### gui.impl.lobby.seniority_awards.notifications.available_tokens_notification.ISeniorityAwardsController.getVehicleSelectionRewards

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.seniority_awards.notifications.available_tokens_notification.ISeniorityAwardsController"
}

**Additional Topics:** Entities and Components, User Interface, Progression and Economy, Social Features and Communication

### gui.impl.lobby.seniority_awards.notifications.available_tokens_notification.ISeniorityAwardsController.getVehiclesForSelectionCount

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.impl.lobby.seniority_awards.notifications.available_tokens_notification.ISeniorityAwardsController"
}

**Additional Topics:** Entities and Components, User Interface, Social Features and Communication, Vehicles

### gui.impl.lobby.seniority_awards.notifications.available_tokens_notification.ISeniorityAwardsController.isAvailable

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.impl.lobby.seniority_awards.notifications.available_tokens_notification.ISeniorityAwardsController"
}

**Additional Topics:** Entities and Components, User Interface, Social Features and Communication

### gui.impl.lobby.seniority_awards.notifications.available_tokens_notification.ISeniorityAwardsController.isEligibleToReward

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.impl.lobby.seniority_awards.notifications.available_tokens_notification.ISeniorityAwardsController"
}

**Additional Topics:** Entities and Components, User Interface, Progression and Economy, Social Features and Communication

### gui.impl.lobby.seniority_awards.notifications.available_tokens_notification.ISeniorityAwardsController.isEntryPointActive

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.impl.lobby.seniority_awards.notifications.available_tokens_notification.ISeniorityAwardsController"
}

**Additional Topics:** Entities and Components, User Interface, Social Features and Communication

### gui.impl.lobby.seniority_awards.notifications.available_tokens_notification.ISeniorityAwardsController.isEntryPointEnabled

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.impl.lobby.seniority_awards.notifications.available_tokens_notification.ISeniorityAwardsController"
}

**Additional Topics:** Entities and Components, User Interface, Social Features and Communication

### gui.impl.lobby.seniority_awards.notifications.available_tokens_notification.ISeniorityAwardsController.isNeedToShowNotificationBullet

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.impl.lobby.seniority_awards.notifications.available_tokens_notification.ISeniorityAwardsController"
}

**Additional Topics:** Entities and Components, User Interface, Social Features and Communication

### gui.impl.lobby.seniority_awards.notifications.available_tokens_notification.ISeniorityAwardsController.isNeedToShowRewardNotification

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.impl.lobby.seniority_awards.notifications.available_tokens_notification.ISeniorityAwardsController"
}

**Additional Topics:** Entities and Components, User Interface, Progression and Economy, Social Features and Communication

### gui.impl.lobby.seniority_awards.notifications.available_tokens_notification.ISeniorityAwardsController.isNotificationBlocked

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.impl.lobby.seniority_awards.notifications.available_tokens_notification.ISeniorityAwardsController"
}

**Additional Topics:** Entities and Components, User Interface, Social Features and Communication

### gui.impl.lobby.seniority_awards.notifications.available_tokens_notification.ISeniorityAwardsController.isNotificationClockOn

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.impl.lobby.seniority_awards.notifications.available_tokens_notification.ISeniorityAwardsController"
}

**Additional Topics:** Entities and Components, User Interface, Social Features and Communication

### gui.impl.lobby.seniority_awards.notifications.available_tokens_notification.ISeniorityAwardsController.isRewardReceived

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.impl.lobby.seniority_awards.notifications.available_tokens_notification.ISeniorityAwardsController"
}

**Additional Topics:** Entities and Components, User Interface, Progression and Economy, Social Features and Communication

### gui.impl.lobby.seniority_awards.notifications.available_tokens_notification.ISeniorityAwardsController.isVehicleSelectionAvailable

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.impl.lobby.seniority_awards.notifications.available_tokens_notification.ISeniorityAwardsController"
}

**Additional Topics:** Entities and Components, User Interface, Social Features and Communication, Vehicles

### gui.impl.lobby.seniority_awards.notifications.available_tokens_notification.ISeniorityAwardsController.isVehicleSelectionQuestCompleted

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, vehicleRewardId)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.seniority_awards.notifications.available_tokens_notification.ISeniorityAwardsController"
}

**Additional Topics:** Entities and Components, User Interface, Missions and Objectives, Social Features and Communication

### gui.impl.lobby.seniority_awards.notifications.available_tokens_notification.ISeniorityAwardsController.markRewardReceived

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.seniority_awards.notifications.available_tokens_notification.ISeniorityAwardsController"
}

**Additional Topics:** Entities and Components, User Interface, Progression and Economy, Social Features and Communication

### gui.impl.lobby.seniority_awards.notifications.available_tokens_notification.ISeniorityAwardsController.maxCategory

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.impl.lobby.seniority_awards.notifications.available_tokens_notification.ISeniorityAwardsController"
}

**Additional Topics:** Entities and Components, User Interface, Social Features and Communication

### gui.impl.lobby.seniority_awards.notifications.available_tokens_notification.ISeniorityAwardsController.pendingReminderTimestamp

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.impl.lobby.seniority_awards.notifications.available_tokens_notification.ISeniorityAwardsController"
}

**Additional Topics:** Entities and Components, User Interface, Social Features and Communication

### gui.impl.lobby.seniority_awards.notifications.available_tokens_notification.ISeniorityAwardsController.rewardCategory

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.impl.lobby.seniority_awards.notifications.available_tokens_notification.ISeniorityAwardsController"
}

**Additional Topics:** Entities and Components, User Interface, Progression and Economy, Social Features and Communication

### gui.impl.lobby.seniority_awards.notifications.available_tokens_notification.ISeniorityAwardsController.showRewardHangarNotification

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.impl.lobby.seniority_awards.notifications.available_tokens_notification.ISeniorityAwardsController"
}

**Additional Topics:** Entities and Components, User Interface, Hangar and Garage, Progression and Economy

### gui.impl.lobby.seniority_awards.notifications.available_tokens_notification.ISeniorityAwardsController.testGroup

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.impl.lobby.seniority_awards.notifications.available_tokens_notification.ISeniorityAwardsController"
}

**Additional Topics:** Entities and Components, User Interface, Social Features and Communication

### gui.impl.lobby.seniority_awards.notifications.available_tokens_notification.ISeniorityAwardsController.timeLeft

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.impl.lobby.seniority_awards.notifications.available_tokens_notification.ISeniorityAwardsController"
}

**Additional Topics:** Entities and Components, User Interface, Social Features and Communication

### gui.impl.lobby.seniority_awards.notifications.available_tokens_notification.ISeniorityAwardsController.vehicleSelectionQuestPattern

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.impl.lobby.seniority_awards.notifications.available_tokens_notification.ISeniorityAwardsController"
}

**Additional Topics:** Entities and Components, User Interface, Missions and Objectives, Social Features and Communication

### gui.impl.lobby.seniority_awards.notifications.available_tokens_notification.ISeniorityAwardsController.vehicleSelectionQuestPrefix

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.impl.lobby.seniority_awards.notifications.available_tokens_notification.ISeniorityAwardsController"
}

**Additional Topics:** Entities and Components, User Interface, Missions and Objectives, Social Features and Communication

### gui.impl.lobby.seniority_awards.notifications.available_tokens_notification.ISeniorityAwardsController.vehicleSelectionToken

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.impl.lobby.seniority_awards.notifications.available_tokens_notification.ISeniorityAwardsController"
}

**Additional Topics:** Entities and Components, User Interface, Social Features and Communication, Vehicles

### gui.impl.lobby.seniority_awards.notifications.available_tokens_notification.ISeniorityAwardsController.yearTier

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.impl.lobby.seniority_awards.notifications.available_tokens_notification.ISeniorityAwardsController"
}

**Additional Topics:** Entities and Components, User Interface, Social Features and Communication

### gui.impl.lobby.seniority_awards.notifications.available_tokens_notification.ISeniorityAwardsController.yearsInGame

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.impl.lobby.seniority_awards.notifications.available_tokens_notification.ISeniorityAwardsController"
}

**Additional Topics:** Entities and Components, User Interface, Social Features and Communication

### gui.impl.lobby.seniority_awards.notifications.available_tokens_notification.NotificationBase

- Type: class
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "attribute_count": 21, 
  "attribute_names": [
    "_NotificationBase__updatePrebattleControls", 
    "_abc_cache", 
    "_abc_negative_cache", 
    "_abc_negative_cache_version", 
    "_abc_registry", 
    "_canNavigate", 
    "_closeNotificationCenter", 
    "_finalize", 
    "_getEvents", 
    "_getPayload", 
    "_isPopUp", 
    "_linkageData", 
    "_onLoading", 
    "_update", 
    "linkageData"
  ], 
  "bases": [
    "gui.impl.pub.view_impl.ViewImpl", 
    "gui.prb_control.entities.base.listener.IPrbListener"
  ]
}

**Additional Topics:** User Interface, Social Features and Communication

### gui.impl.lobby.seniority_awards.notifications.available_tokens_notification.NotificationBase._NotificationBase__updatePrebattleControls

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, *_)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.seniority_awards.notifications.available_tokens_notification.NotificationBase"
}

**Additional Topics:** Battle Logic, User Interface, Social Features and Communication

### gui.impl.lobby.seniority_awards.notifications.available_tokens_notification.NotificationBase._canNavigate

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.seniority_awards.notifications.available_tokens_notification.NotificationBase"
}

**Additional Topics:** User Interface, Social Features and Communication

### gui.impl.lobby.seniority_awards.notifications.available_tokens_notification.NotificationBase._closeNotificationCenter

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.seniority_awards.notifications.available_tokens_notification.NotificationBase"
}

**Additional Topics:** User Interface, Social Features and Communication

### gui.impl.lobby.seniority_awards.notifications.available_tokens_notification.NotificationBase._finalize

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.seniority_awards.notifications.available_tokens_notification.NotificationBase"
}

**Additional Topics:** User Interface, Social Features and Communication

### gui.impl.lobby.seniority_awards.notifications.available_tokens_notification.NotificationBase._getEvents

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.seniority_awards.notifications.available_tokens_notification.NotificationBase"
}

**Additional Topics:** Events and Handlers, User Interface, Social Features and Communication

### gui.impl.lobby.seniority_awards.notifications.available_tokens_notification.NotificationBase._getPayload

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.seniority_awards.notifications.available_tokens_notification.NotificationBase"
}

**Additional Topics:** User Interface, Social Features and Communication

### gui.impl.lobby.seniority_awards.notifications.available_tokens_notification.NotificationBase._onLoading

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, *args, **kwargs)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.seniority_awards.notifications.available_tokens_notification.NotificationBase"
}

**Additional Topics:** User Interface, Social Features and Communication

### gui.impl.lobby.seniority_awards.notifications.available_tokens_notification.NotificationBase._update

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.seniority_awards.notifications.available_tokens_notification.NotificationBase"
}

**Additional Topics:** User Interface, Social Features and Communication

### gui.impl.lobby.seniority_awards.notifications.available_tokens_notification.NotificationBase.linkageData

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.impl.lobby.seniority_awards.notifications.available_tokens_notification.NotificationBase"
}

**Additional Topics:** User Interface, Social Features and Communication

### gui.impl.lobby.seniority_awards.notifications.available_tokens_notification.SeniorityAwardsLogSpaces

- Type: class
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "attribute_count": 14, 
  "attribute_names": [
    "HANGAR", 
    "NOTIFICATION_CENTER", 
    "_member_map_", 
    "_member_names_", 
    "_member_type_", 
    "_value2member_map_"
  ], 
  "bases": [
    "__builtin__.str", 
    "enum.Enum"
  ]
}

**Additional Topics:** User Interface, Social Features and Communication

### gui.impl.lobby.seniority_awards.notifications.available_tokens_notification.SeniorityAwardsLogSpaces._member_type_

- Type: method
- Evidence Levels: CONFIRMED

**Documentation:**

str(object='') -> string

Return a nice string representation of the object.
If the argument is a string, the return value is the same object.

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.seniority_awards.notifications.available_tokens_notification.SeniorityAwardsLogSpaces"
}

**Additional Topics:** User Interface, Social Features and Communication

### gui.impl.lobby.seniority_awards.notifications.available_tokens_notification.getPlayerSeniorityAwardsUrl

- Type: function
- Evidence Levels: CONFIRMED
- Signature: ()

**Attributes and Metadata (JSON):**

{
  "callable": true
}

**Additional Topics:** User Interface, Social Features and Communication

### gui.impl.lobby.seniority_awards.notifications.available_tokens_notification.showShop

- Type: function
- Evidence Levels: CONFIRMED
- Signature: (*args, **kwargs)

**Attributes and Metadata (JSON):**

{
  "callable": true
}

**Additional Topics:** User Interface, Social Features and Communication, Store and Purchases

## Relationships

- gui.impl.lobby.seniority_awards.notifications.available_tokens_notification.ISeniorityAwardsController - **INHERITS** -> skeletons.gui.game_control.IGameController (Runtime class __bases__)
- gui.impl.lobby.seniority_awards.notifications.available_tokens_notification.ISeniorityAwardsController - **DECLARES_PROPERTY** -> gui.impl.lobby.seniority_awards.notifications.available_tokens_notification.ISeniorityAwardsController.testGroup (Runtime property descriptor)
- gui.impl.lobby.seniority_awards.notifications.available_tokens_notification.ISeniorityAwardsController - **DECLARES_PROPERTY** -> gui.impl.lobby.seniority_awards.notifications.available_tokens_notification.ISeniorityAwardsController.isNotificationBlocked (Runtime property descriptor)
- gui.impl.lobby.seniority_awards.notifications.available_tokens_notification.ISeniorityAwardsController - **DECLARES_METHOD** -> gui.impl.lobby.seniority_awards.notifications.available_tokens_notification.ISeniorityAwardsController.claimReward (Runtime class dictionary)
- gui.impl.lobby.seniority_awards.notifications.available_tokens_notification.ISeniorityAwardsController - **DECLARES_PROPERTY** -> gui.impl.lobby.seniority_awards.notifications.available_tokens_notification.ISeniorityAwardsController.isEntryPointActive (Runtime property descriptor)
- gui.impl.lobby.seniority_awards.notifications.available_tokens_notification.ISeniorityAwardsController - **DECLARES_METHOD** -> gui.impl.lobby.seniority_awards.notifications.available_tokens_notification.ISeniorityAwardsController.getVehicleSelectionQuestReward (Runtime class dictionary)
- gui.impl.lobby.seniority_awards.notifications.available_tokens_notification.ISeniorityAwardsController - **DECLARES_PROPERTY** -> gui.impl.lobby.seniority_awards.notifications.available_tokens_notification.ISeniorityAwardsController.completedSeniorityAwardsQuests (Runtime property descriptor)
- gui.impl.lobby.seniority_awards.notifications.available_tokens_notification.ISeniorityAwardsController - **DECLARES_PROPERTY** -> gui.impl.lobby.seniority_awards.notifications.available_tokens_notification.ISeniorityAwardsController.claimVehicleRewardTokenPattern (Runtime property descriptor)
- gui.impl.lobby.seniority_awards.notifications.available_tokens_notification.ISeniorityAwardsController - **DECLARES_PROPERTY** -> gui.impl.lobby.seniority_awards.notifications.available_tokens_notification.ISeniorityAwardsController.yearsInGame (Runtime property descriptor)
- gui.impl.lobby.seniority_awards.notifications.available_tokens_notification.ISeniorityAwardsController - **DECLARES_PROPERTY** -> gui.impl.lobby.seniority_awards.notifications.available_tokens_notification.ISeniorityAwardsController.isEligibleToReward (Runtime property descriptor)
- gui.impl.lobby.seniority_awards.notifications.available_tokens_notification.ISeniorityAwardsController - **DECLARES_PROPERTY** -> gui.impl.lobby.seniority_awards.notifications.available_tokens_notification.ISeniorityAwardsController.pendingReminderTimestamp (Runtime property descriptor)
- gui.impl.lobby.seniority_awards.notifications.available_tokens_notification.ISeniorityAwardsController - **DECLARES_PROPERTY** -> gui.impl.lobby.seniority_awards.notifications.available_tokens_notification.ISeniorityAwardsController.vehicleSelectionQuestPrefix (Runtime property descriptor)
- gui.impl.lobby.seniority_awards.notifications.available_tokens_notification.ISeniorityAwardsController - **DECLARES_PROPERTY** -> gui.impl.lobby.seniority_awards.notifications.available_tokens_notification.ISeniorityAwardsController.vehicleSelectionQuestPattern (Runtime property descriptor)
- gui.impl.lobby.seniority_awards.notifications.available_tokens_notification.ISeniorityAwardsController - **DECLARES_PROPERTY** -> gui.impl.lobby.seniority_awards.notifications.available_tokens_notification.ISeniorityAwardsController.config (Runtime property descriptor)
- gui.impl.lobby.seniority_awards.notifications.available_tokens_notification.ISeniorityAwardsController - **DECLARES_METHOD** -> gui.impl.lobby.seniority_awards.notifications.available_tokens_notification.ISeniorityAwardsController.markRewardReceived (Runtime class dictionary)
- gui.impl.lobby.seniority_awards.notifications.available_tokens_notification.ISeniorityAwardsController - **DECLARES_PROPERTY** -> gui.impl.lobby.seniority_awards.notifications.available_tokens_notification.ISeniorityAwardsController.isNeedToShowRewardNotification (Runtime property descriptor)
- gui.impl.lobby.seniority_awards.notifications.available_tokens_notification.ISeniorityAwardsController - **DECLARES_METHOD** -> gui.impl.lobby.seniority_awards.notifications.available_tokens_notification.ISeniorityAwardsController.isVehicleSelectionQuestCompleted (Runtime class dictionary)
- gui.impl.lobby.seniority_awards.notifications.available_tokens_notification.ISeniorityAwardsController - **DECLARES_PROPERTY** -> gui.impl.lobby.seniority_awards.notifications.available_tokens_notification.ISeniorityAwardsController.timeLeft (Runtime property descriptor)
- gui.impl.lobby.seniority_awards.notifications.available_tokens_notification.ISeniorityAwardsController - **DECLARES_PROPERTY** -> gui.impl.lobby.seniority_awards.notifications.available_tokens_notification.ISeniorityAwardsController.isEntryPointEnabled (Runtime property descriptor)
- gui.impl.lobby.seniority_awards.notifications.available_tokens_notification.ISeniorityAwardsController - **DECLARES_METHOD** -> gui.impl.lobby.seniority_awards.notifications.available_tokens_notification.ISeniorityAwardsController.getAvailableVehicleSelectionRewards (Runtime class dictionary)
- gui.impl.lobby.seniority_awards.notifications.available_tokens_notification.ISeniorityAwardsController - **DECLARES_METHOD** -> gui.impl.lobby.seniority_awards.notifications.available_tokens_notification.ISeniorityAwardsController.getTestGroupForQuests (Runtime class dictionary)
- gui.impl.lobby.seniority_awards.notifications.available_tokens_notification.ISeniorityAwardsController - **DECLARES_METHOD** -> gui.impl.lobby.seniority_awards.notifications.available_tokens_notification.ISeniorityAwardsController.getSeniorityLevel (Runtime class dictionary)
- gui.impl.lobby.seniority_awards.notifications.available_tokens_notification.ISeniorityAwardsController - **DECLARES_PROPERTY** -> gui.impl.lobby.seniority_awards.notifications.available_tokens_notification.ISeniorityAwardsController.getVehiclesForSelectionCount (Runtime property descriptor)
- gui.impl.lobby.seniority_awards.notifications.available_tokens_notification.ISeniorityAwardsController - **DECLARES_PROPERTY** -> gui.impl.lobby.seniority_awards.notifications.available_tokens_notification.ISeniorityAwardsController.rewardCategory (Runtime property descriptor)
- gui.impl.lobby.seniority_awards.notifications.available_tokens_notification.ISeniorityAwardsController - **DECLARES_PROPERTY** -> gui.impl.lobby.seniority_awards.notifications.available_tokens_notification.ISeniorityAwardsController.maxCategory (Runtime property descriptor)
- gui.impl.lobby.seniority_awards.notifications.available_tokens_notification.ISeniorityAwardsController - **DECLARES_PROPERTY** -> gui.impl.lobby.seniority_awards.notifications.available_tokens_notification.ISeniorityAwardsController.isNotificationClockOn (Runtime property descriptor)
- gui.impl.lobby.seniority_awards.notifications.available_tokens_notification.ISeniorityAwardsController - **DECLARES_METHOD** -> gui.impl.lobby.seniority_awards.notifications.available_tokens_notification.ISeniorityAwardsController.getCategoryForQuests (Runtime class dictionary)
- gui.impl.lobby.seniority_awards.notifications.available_tokens_notification.ISeniorityAwardsController - **DECLARES_METHOD** -> gui.impl.lobby.seniority_awards.notifications.available_tokens_notification.ISeniorityAwardsController.getSACoin (Runtime class dictionary)
- gui.impl.lobby.seniority_awards.notifications.available_tokens_notification.ISeniorityAwardsController - **DECLARES_PROPERTY** -> gui.impl.lobby.seniority_awards.notifications.available_tokens_notification.ISeniorityAwardsController.isVehicleSelectionAvailable (Runtime property descriptor)
- gui.impl.lobby.seniority_awards.notifications.available_tokens_notification.ISeniorityAwardsController - **DECLARES_PROPERTY** -> gui.impl.lobby.seniority_awards.notifications.available_tokens_notification.ISeniorityAwardsController.vehicleSelectionToken (Runtime property descriptor)
- gui.impl.lobby.seniority_awards.notifications.available_tokens_notification.ISeniorityAwardsController - **DECLARES_PROPERTY** -> gui.impl.lobby.seniority_awards.notifications.available_tokens_notification.ISeniorityAwardsController.isNeedToShowNotificationBullet (Runtime property descriptor)
- gui.impl.lobby.seniority_awards.notifications.available_tokens_notification.ISeniorityAwardsController - **DECLARES_PROPERTY** -> gui.impl.lobby.seniority_awards.notifications.available_tokens_notification.ISeniorityAwardsController.isRewardReceived (Runtime property descriptor)
- gui.impl.lobby.seniority_awards.notifications.available_tokens_notification.ISeniorityAwardsController - **DECLARES_PROPERTY** -> gui.impl.lobby.seniority_awards.notifications.available_tokens_notification.ISeniorityAwardsController.showRewardHangarNotification (Runtime property descriptor)
- gui.impl.lobby.seniority_awards.notifications.available_tokens_notification.ISeniorityAwardsController - **DECLARES_PROPERTY** -> gui.impl.lobby.seniority_awards.notifications.available_tokens_notification.ISeniorityAwardsController.yearTier (Runtime property descriptor)
- gui.impl.lobby.seniority_awards.notifications.available_tokens_notification.ISeniorityAwardsController - **DECLARES_PROPERTY** -> gui.impl.lobby.seniority_awards.notifications.available_tokens_notification.ISeniorityAwardsController.isAvailable (Runtime property descriptor)
- gui.impl.lobby.seniority_awards.notifications.available_tokens_notification.ISeniorityAwardsController - **DECLARES_METHOD** -> gui.impl.lobby.seniority_awards.notifications.available_tokens_notification.ISeniorityAwardsController.getVehicleSelectionRewards (Runtime class dictionary)
- gui.impl.lobby.seniority_awards.notifications.available_tokens_notification.AvailableTokensNotification - **INHERITS** -> gui.impl.lobby.gf_notifications.notification_base.NotificationBase (Runtime class __bases__)
- gui.impl.lobby.seniority_awards.notifications.available_tokens_notification.AvailableTokensNotification - **DECLARES_METHOD** -> gui.impl.lobby.seniority_awards.notifications.available_tokens_notification.AvailableTokensNotification._update (Runtime class dictionary)
- gui.impl.lobby.seniority_awards.notifications.available_tokens_notification.AvailableTokensNotification - **DECLARES_METHOD** -> gui.impl.lobby.seniority_awards.notifications.available_tokens_notification.AvailableTokensNotification._AvailableTokensNotification__onClose (Runtime class dictionary)
- gui.impl.lobby.seniority_awards.notifications.available_tokens_notification.AvailableTokensNotification - **DECLARES_PROPERTY** -> gui.impl.lobby.seniority_awards.notifications.available_tokens_notification.AvailableTokensNotification.viewModel (Runtime property descriptor)
- gui.impl.lobby.seniority_awards.notifications.available_tokens_notification.AvailableTokensNotification - **DECLARES_METHOD** -> gui.impl.lobby.seniority_awards.notifications.available_tokens_notification.AvailableTokensNotification._AvailableTokensNotification__getTimeLeft (Runtime class dictionary)
- gui.impl.lobby.seniority_awards.notifications.available_tokens_notification.AvailableTokensNotification - **DECLARES_METHOD** -> gui.impl.lobby.seniority_awards.notifications.available_tokens_notification.AvailableTokensNotification._getEvents (Runtime class dictionary)
- gui.impl.lobby.seniority_awards.notifications.available_tokens_notification.AvailableTokensNotification - **DECLARES_METHOD** -> gui.impl.lobby.seniority_awards.notifications.available_tokens_notification.AvailableTokensNotification._AvailableTokensNotification__onClick (Runtime class dictionary)
- gui.impl.lobby.seniority_awards.notifications.available_tokens_notification.AvailableTokensModel - **INHERITS** -> gui.impl.gen.view_models.common.notification_base_model.NotificationBaseModel (Runtime class __bases__)
- gui.impl.lobby.seniority_awards.notifications.available_tokens_notification.AvailableTokensModel - **DECLARES_METHOD** -> gui.impl.lobby.seniority_awards.notifications.available_tokens_notification.AvailableTokensModel.getTimeLeft (Runtime class dictionary)
- gui.impl.lobby.seniority_awards.notifications.available_tokens_notification.AvailableTokensModel - **DECLARES_METHOD** -> gui.impl.lobby.seniority_awards.notifications.available_tokens_notification.AvailableTokensModel.setTimeLeft (Runtime class dictionary)
- gui.impl.lobby.seniority_awards.notifications.available_tokens_notification.AvailableTokensModel - **DECLARES_METHOD** -> gui.impl.lobby.seniority_awards.notifications.available_tokens_notification.AvailableTokensModel._initialize (Runtime class dictionary)
- gui.impl.lobby.seniority_awards.notifications.available_tokens_notification.AvailableTokensModel - **DECLARES_METHOD** -> gui.impl.lobby.seniority_awards.notifications.available_tokens_notification.AvailableTokensModel.setCount (Runtime class dictionary)
- gui.impl.lobby.seniority_awards.notifications.available_tokens_notification.AvailableTokensModel - **DECLARES_METHOD** -> gui.impl.lobby.seniority_awards.notifications.available_tokens_notification.AvailableTokensModel.setIsDisabled (Runtime class dictionary)
- gui.impl.lobby.seniority_awards.notifications.available_tokens_notification.AvailableTokensModel - **DECLARES_METHOD** -> gui.impl.lobby.seniority_awards.notifications.available_tokens_notification.AvailableTokensModel.getCount (Runtime class dictionary)
- gui.impl.lobby.seniority_awards.notifications.available_tokens_notification.AvailableTokensModel - **DECLARES_METHOD** -> gui.impl.lobby.seniority_awards.notifications.available_tokens_notification.AvailableTokensModel.getIsDisabled (Runtime class dictionary)
- gui.impl.lobby.seniority_awards.notifications.available_tokens_notification.SeniorityAwardsLogSpaces - **INHERITS** -> __builtin__.str (Runtime class __bases__)
- gui.impl.lobby.seniority_awards.notifications.available_tokens_notification.SeniorityAwardsLogSpaces - **INHERITS** -> enum.Enum (Runtime class __bases__)
- gui.impl.lobby.seniority_awards.notifications.available_tokens_notification.SeniorityAwardsLogSpaces - **DECLARES_METHOD** -> gui.impl.lobby.seniority_awards.notifications.available_tokens_notification.SeniorityAwardsLogSpaces._member_type_ (Runtime class dictionary)
- gui.impl.lobby.seniority_awards.notifications.available_tokens_notification - **IMPORTS** -> helpers.dependency (Runtime module namespace reference)
- gui.impl.lobby.seniority_awards.notifications.available_tokens_notification.NotificationBase - **INHERITS** -> gui.impl.pub.view_impl.ViewImpl (Runtime class __bases__)
- gui.impl.lobby.seniority_awards.notifications.available_tokens_notification.NotificationBase - **INHERITS** -> gui.prb_control.entities.base.listener.IPrbListener (Runtime class __bases__)
- gui.impl.lobby.seniority_awards.notifications.available_tokens_notification.NotificationBase - **DECLARES_METHOD** -> gui.impl.lobby.seniority_awards.notifications.available_tokens_notification.NotificationBase._update (Runtime class dictionary)
- gui.impl.lobby.seniority_awards.notifications.available_tokens_notification.NotificationBase - **DECLARES_METHOD** -> gui.impl.lobby.seniority_awards.notifications.available_tokens_notification.NotificationBase._finalize (Runtime class dictionary)
- gui.impl.lobby.seniority_awards.notifications.available_tokens_notification.NotificationBase - **DECLARES_METHOD** -> gui.impl.lobby.seniority_awards.notifications.available_tokens_notification.NotificationBase._onLoading (Runtime class dictionary)
- gui.impl.lobby.seniority_awards.notifications.available_tokens_notification.NotificationBase - **DECLARES_METHOD** -> gui.impl.lobby.seniority_awards.notifications.available_tokens_notification.NotificationBase._canNavigate (Runtime class dictionary)
- gui.impl.lobby.seniority_awards.notifications.available_tokens_notification.NotificationBase - **DECLARES_METHOD** -> gui.impl.lobby.seniority_awards.notifications.available_tokens_notification.NotificationBase._closeNotificationCenter (Runtime class dictionary)
- gui.impl.lobby.seniority_awards.notifications.available_tokens_notification.NotificationBase - **DECLARES_METHOD** -> gui.impl.lobby.seniority_awards.notifications.available_tokens_notification.NotificationBase._getEvents (Runtime class dictionary)
- gui.impl.lobby.seniority_awards.notifications.available_tokens_notification.NotificationBase - **DECLARES_PROPERTY** -> gui.impl.lobby.seniority_awards.notifications.available_tokens_notification.NotificationBase.linkageData (Runtime property descriptor)
- gui.impl.lobby.seniority_awards.notifications.available_tokens_notification.NotificationBase - **DECLARES_METHOD** -> gui.impl.lobby.seniority_awards.notifications.available_tokens_notification.NotificationBase._getPayload (Runtime class dictionary)
- gui.impl.lobby.seniority_awards.notifications.available_tokens_notification.NotificationBase - **DECLARES_METHOD** -> gui.impl.lobby.seniority_awards.notifications.available_tokens_notification.NotificationBase._NotificationBase__updatePrebattleControls (Runtime class dictionary)
- gui.impl.lobby.seniority_awards.notifications.available_tokens_notification.CoinsNotificationLogger - **INHERITS** -> uilogging.seniority_awards.loggers.SeniorityAwardsMetricsLogger (Runtime class __bases__)
- gui.impl.lobby.seniority_awards.notifications.available_tokens_notification.CoinsNotificationLogger - **DECLARES_METHOD** -> gui.impl.lobby.seniority_awards.notifications.available_tokens_notification.CoinsNotificationLogger.handleDisplayedAction (Runtime class dictionary)
- gui.impl.lobby.seniority_awards.notifications.available_tokens_notification.CoinsNotificationLogger - **DECLARES_METHOD** -> gui.impl.lobby.seniority_awards.notifications.available_tokens_notification.CoinsNotificationLogger.handleClickAction (Runtime class dictionary)