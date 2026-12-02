# gui.impl.lobby.seniority_awards.notifications.manual_claim_notification

- **Source:** REPL
- **Source Status:** CONFIRMED
- **Topic:** Equipment and Consumables
- **Identifier:** REPL://module/gui.impl.lobby.seniority_awards.notifications.manual_claim_notification
- **Objects:** 62
- **Updated:** 2026-12-02 11:13:13

## Objects

### gui.impl.lobby.seniority_awards.notifications.manual_claim_notification

- Type: module
- Evidence Levels: CONFIRMED

**Representation:**

scripts/client/gui/impl/lobby/seniority_awards/notifications/manual_claim_notification.pyc

**Attributes and Metadata (JSON):**

{
  "attribute_count": 14, 
  "attribute_names": [
    "ISeniorityAwardsController", 
    "ManualClaimModel", 
    "ManualClaimNotification", 
    "NotificationBase", 
    "RewardNotificationLogger", 
    "SeniorityAwardsLogSpaces", 
    "absolute_import", 
    "dependency"
  ]
}

**Additional Topics:** User Interface, Social Features and Communication

### gui.impl.lobby.seniority_awards.notifications.manual_claim_notification.ISeniorityAwardsController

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

### gui.impl.lobby.seniority_awards.notifications.manual_claim_notification.ISeniorityAwardsController.claimReward

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.seniority_awards.notifications.manual_claim_notification.ISeniorityAwardsController"
}

**Additional Topics:** Entities and Components, User Interface, Progression and Economy, Social Features and Communication

### gui.impl.lobby.seniority_awards.notifications.manual_claim_notification.ISeniorityAwardsController.claimVehicleRewardTokenPattern

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.impl.lobby.seniority_awards.notifications.manual_claim_notification.ISeniorityAwardsController"
}

**Additional Topics:** Entities and Components, User Interface, Progression and Economy, Social Features and Communication

### gui.impl.lobby.seniority_awards.notifications.manual_claim_notification.ISeniorityAwardsController.completedSeniorityAwardsQuests

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.impl.lobby.seniority_awards.notifications.manual_claim_notification.ISeniorityAwardsController"
}

**Additional Topics:** Entities and Components, User Interface, Missions and Objectives, Social Features and Communication

### gui.impl.lobby.seniority_awards.notifications.manual_claim_notification.ISeniorityAwardsController.config

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.impl.lobby.seniority_awards.notifications.manual_claim_notification.ISeniorityAwardsController"
}

**Additional Topics:** Entities and Components, User Interface, Resources and Configuration, Social Features and Communication

### gui.impl.lobby.seniority_awards.notifications.manual_claim_notification.ISeniorityAwardsController.getAvailableVehicleSelectionRewards

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.seniority_awards.notifications.manual_claim_notification.ISeniorityAwardsController"
}

**Additional Topics:** Entities and Components, User Interface, Progression and Economy, Social Features and Communication

### gui.impl.lobby.seniority_awards.notifications.manual_claim_notification.ISeniorityAwardsController.getCategoryForQuests

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, completedQuests)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.seniority_awards.notifications.manual_claim_notification.ISeniorityAwardsController"
}

**Additional Topics:** Entities and Components, User Interface, Missions and Objectives, Social Features and Communication

### gui.impl.lobby.seniority_awards.notifications.manual_claim_notification.ISeniorityAwardsController.getSACoin

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.seniority_awards.notifications.manual_claim_notification.ISeniorityAwardsController"
}

**Additional Topics:** Entities and Components, User Interface, Social Features and Communication

### gui.impl.lobby.seniority_awards.notifications.manual_claim_notification.ISeniorityAwardsController.getSeniorityLevel

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (completedQuests, regexp)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.seniority_awards.notifications.manual_claim_notification.ISeniorityAwardsController"
}

**Additional Topics:** Entities and Components, User Interface, Social Features and Communication

### gui.impl.lobby.seniority_awards.notifications.manual_claim_notification.ISeniorityAwardsController.getTestGroupForQuests

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, completedQuests)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.seniority_awards.notifications.manual_claim_notification.ISeniorityAwardsController"
}

**Additional Topics:** Entities and Components, User Interface, Missions and Objectives, Social Features and Communication

### gui.impl.lobby.seniority_awards.notifications.manual_claim_notification.ISeniorityAwardsController.getVehicleSelectionQuestReward

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, vehicleRewardId)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.seniority_awards.notifications.manual_claim_notification.ISeniorityAwardsController"
}

**Additional Topics:** Entities and Components, User Interface, Missions and Objectives, Progression and Economy

### gui.impl.lobby.seniority_awards.notifications.manual_claim_notification.ISeniorityAwardsController.getVehicleSelectionRewards

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.seniority_awards.notifications.manual_claim_notification.ISeniorityAwardsController"
}

**Additional Topics:** Entities and Components, User Interface, Progression and Economy, Social Features and Communication

### gui.impl.lobby.seniority_awards.notifications.manual_claim_notification.ISeniorityAwardsController.getVehiclesForSelectionCount

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.impl.lobby.seniority_awards.notifications.manual_claim_notification.ISeniorityAwardsController"
}

**Additional Topics:** Entities and Components, User Interface, Social Features and Communication, Vehicles

### gui.impl.lobby.seniority_awards.notifications.manual_claim_notification.ISeniorityAwardsController.isAvailable

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.impl.lobby.seniority_awards.notifications.manual_claim_notification.ISeniorityAwardsController"
}

**Additional Topics:** Entities and Components, User Interface, Social Features and Communication

### gui.impl.lobby.seniority_awards.notifications.manual_claim_notification.ISeniorityAwardsController.isEligibleToReward

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.impl.lobby.seniority_awards.notifications.manual_claim_notification.ISeniorityAwardsController"
}

**Additional Topics:** Entities and Components, User Interface, Progression and Economy, Social Features and Communication

### gui.impl.lobby.seniority_awards.notifications.manual_claim_notification.ISeniorityAwardsController.isEntryPointActive

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.impl.lobby.seniority_awards.notifications.manual_claim_notification.ISeniorityAwardsController"
}

**Additional Topics:** Entities and Components, User Interface, Social Features and Communication

### gui.impl.lobby.seniority_awards.notifications.manual_claim_notification.ISeniorityAwardsController.isEntryPointEnabled

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.impl.lobby.seniority_awards.notifications.manual_claim_notification.ISeniorityAwardsController"
}

**Additional Topics:** Entities and Components, User Interface, Social Features and Communication

### gui.impl.lobby.seniority_awards.notifications.manual_claim_notification.ISeniorityAwardsController.isNeedToShowNotificationBullet

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.impl.lobby.seniority_awards.notifications.manual_claim_notification.ISeniorityAwardsController"
}

**Additional Topics:** Entities and Components, User Interface, Social Features and Communication

### gui.impl.lobby.seniority_awards.notifications.manual_claim_notification.ISeniorityAwardsController.isNeedToShowRewardNotification

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.impl.lobby.seniority_awards.notifications.manual_claim_notification.ISeniorityAwardsController"
}

**Additional Topics:** Entities and Components, User Interface, Progression and Economy, Social Features and Communication

### gui.impl.lobby.seniority_awards.notifications.manual_claim_notification.ISeniorityAwardsController.isNotificationBlocked

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.impl.lobby.seniority_awards.notifications.manual_claim_notification.ISeniorityAwardsController"
}

**Additional Topics:** Entities and Components, User Interface, Social Features and Communication

### gui.impl.lobby.seniority_awards.notifications.manual_claim_notification.ISeniorityAwardsController.isNotificationClockOn

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.impl.lobby.seniority_awards.notifications.manual_claim_notification.ISeniorityAwardsController"
}

**Additional Topics:** Entities and Components, User Interface, Social Features and Communication

### gui.impl.lobby.seniority_awards.notifications.manual_claim_notification.ISeniorityAwardsController.isRewardReceived

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.impl.lobby.seniority_awards.notifications.manual_claim_notification.ISeniorityAwardsController"
}

**Additional Topics:** Entities and Components, User Interface, Progression and Economy, Social Features and Communication

### gui.impl.lobby.seniority_awards.notifications.manual_claim_notification.ISeniorityAwardsController.isVehicleSelectionAvailable

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.impl.lobby.seniority_awards.notifications.manual_claim_notification.ISeniorityAwardsController"
}

**Additional Topics:** Entities and Components, User Interface, Social Features and Communication, Vehicles

### gui.impl.lobby.seniority_awards.notifications.manual_claim_notification.ISeniorityAwardsController.isVehicleSelectionQuestCompleted

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, vehicleRewardId)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.seniority_awards.notifications.manual_claim_notification.ISeniorityAwardsController"
}

**Additional Topics:** Entities and Components, User Interface, Missions and Objectives, Social Features and Communication

### gui.impl.lobby.seniority_awards.notifications.manual_claim_notification.ISeniorityAwardsController.markRewardReceived

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.seniority_awards.notifications.manual_claim_notification.ISeniorityAwardsController"
}

**Additional Topics:** Entities and Components, User Interface, Progression and Economy, Social Features and Communication

### gui.impl.lobby.seniority_awards.notifications.manual_claim_notification.ISeniorityAwardsController.maxCategory

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.impl.lobby.seniority_awards.notifications.manual_claim_notification.ISeniorityAwardsController"
}

**Additional Topics:** Entities and Components, User Interface, Social Features and Communication

### gui.impl.lobby.seniority_awards.notifications.manual_claim_notification.ISeniorityAwardsController.pendingReminderTimestamp

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.impl.lobby.seniority_awards.notifications.manual_claim_notification.ISeniorityAwardsController"
}

**Additional Topics:** Entities and Components, User Interface, Social Features and Communication

### gui.impl.lobby.seniority_awards.notifications.manual_claim_notification.ISeniorityAwardsController.rewardCategory

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.impl.lobby.seniority_awards.notifications.manual_claim_notification.ISeniorityAwardsController"
}

**Additional Topics:** Entities and Components, User Interface, Progression and Economy, Social Features and Communication

### gui.impl.lobby.seniority_awards.notifications.manual_claim_notification.ISeniorityAwardsController.showRewardHangarNotification

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.impl.lobby.seniority_awards.notifications.manual_claim_notification.ISeniorityAwardsController"
}

**Additional Topics:** Entities and Components, User Interface, Hangar and Garage, Progression and Economy

### gui.impl.lobby.seniority_awards.notifications.manual_claim_notification.ISeniorityAwardsController.testGroup

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.impl.lobby.seniority_awards.notifications.manual_claim_notification.ISeniorityAwardsController"
}

**Additional Topics:** Entities and Components, User Interface, Social Features and Communication

### gui.impl.lobby.seniority_awards.notifications.manual_claim_notification.ISeniorityAwardsController.timeLeft

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.impl.lobby.seniority_awards.notifications.manual_claim_notification.ISeniorityAwardsController"
}

**Additional Topics:** Entities and Components, User Interface, Social Features and Communication

### gui.impl.lobby.seniority_awards.notifications.manual_claim_notification.ISeniorityAwardsController.vehicleSelectionQuestPattern

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.impl.lobby.seniority_awards.notifications.manual_claim_notification.ISeniorityAwardsController"
}

**Additional Topics:** Entities and Components, User Interface, Missions and Objectives, Social Features and Communication

### gui.impl.lobby.seniority_awards.notifications.manual_claim_notification.ISeniorityAwardsController.vehicleSelectionQuestPrefix

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.impl.lobby.seniority_awards.notifications.manual_claim_notification.ISeniorityAwardsController"
}

**Additional Topics:** Entities and Components, User Interface, Missions and Objectives, Social Features and Communication

### gui.impl.lobby.seniority_awards.notifications.manual_claim_notification.ISeniorityAwardsController.vehicleSelectionToken

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.impl.lobby.seniority_awards.notifications.manual_claim_notification.ISeniorityAwardsController"
}

**Additional Topics:** Entities and Components, User Interface, Social Features and Communication, Vehicles

### gui.impl.lobby.seniority_awards.notifications.manual_claim_notification.ISeniorityAwardsController.yearTier

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.impl.lobby.seniority_awards.notifications.manual_claim_notification.ISeniorityAwardsController"
}

**Additional Topics:** Entities and Components, User Interface, Social Features and Communication

### gui.impl.lobby.seniority_awards.notifications.manual_claim_notification.ISeniorityAwardsController.yearsInGame

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.impl.lobby.seniority_awards.notifications.manual_claim_notification.ISeniorityAwardsController"
}

**Additional Topics:** Entities and Components, User Interface, Social Features and Communication

### gui.impl.lobby.seniority_awards.notifications.manual_claim_notification.ManualClaimModel

- Type: class
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "attribute_count": 9, 
  "attribute_names": [
    "_initialize", 
    "getIsDisabled", 
    "onClick", 
    "onClose", 
    "setIsDisabled"
  ], 
  "bases": [
    "gui.impl.gen.view_models.common.notification_base_model.NotificationBaseModel"
  ]
}

**Additional Topics:** Battle Modes and Scenarios, User Interface, Social Features and Communication

### gui.impl.lobby.seniority_awards.notifications.manual_claim_notification.ManualClaimModel._initialize

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.seniority_awards.notifications.manual_claim_notification.ManualClaimModel"
}

**Additional Topics:** Battle Modes and Scenarios, User Interface, Social Features and Communication

### gui.impl.lobby.seniority_awards.notifications.manual_claim_notification.ManualClaimModel.getIsDisabled

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.seniority_awards.notifications.manual_claim_notification.ManualClaimModel"
}

**Additional Topics:** Battle Modes and Scenarios, User Interface, Social Features and Communication

### gui.impl.lobby.seniority_awards.notifications.manual_claim_notification.ManualClaimModel.setIsDisabled

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, value)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.seniority_awards.notifications.manual_claim_notification.ManualClaimModel"
}

**Additional Topics:** Battle Modes and Scenarios, User Interface, Social Features and Communication

### gui.impl.lobby.seniority_awards.notifications.manual_claim_notification.ManualClaimNotification

- Type: class
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "attribute_count": 14, 
  "attribute_names": [
    "_ManualClaimNotification__onClick", 
    "_ManualClaimNotification__onClose", 
    "_ManualClaimNotification__seniorityAwardsController", 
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

### gui.impl.lobby.seniority_awards.notifications.manual_claim_notification.ManualClaimNotification._ManualClaimNotification__onClick

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.seniority_awards.notifications.manual_claim_notification.ManualClaimNotification"
}

**Additional Topics:** User Interface, Social Features and Communication

### gui.impl.lobby.seniority_awards.notifications.manual_claim_notification.ManualClaimNotification._ManualClaimNotification__onClose

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.seniority_awards.notifications.manual_claim_notification.ManualClaimNotification"
}

**Additional Topics:** User Interface, Social Features and Communication

### gui.impl.lobby.seniority_awards.notifications.manual_claim_notification.ManualClaimNotification._getEvents

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.seniority_awards.notifications.manual_claim_notification.ManualClaimNotification"
}

**Additional Topics:** Events and Handlers, User Interface, Social Features and Communication

### gui.impl.lobby.seniority_awards.notifications.manual_claim_notification.ManualClaimNotification._update

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.seniority_awards.notifications.manual_claim_notification.ManualClaimNotification"
}

**Additional Topics:** User Interface, Social Features and Communication

### gui.impl.lobby.seniority_awards.notifications.manual_claim_notification.ManualClaimNotification.viewModel

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.impl.lobby.seniority_awards.notifications.manual_claim_notification.ManualClaimNotification"
}

**Additional Topics:** User Interface, Battle Modes and Scenarios, Social Features and Communication

### gui.impl.lobby.seniority_awards.notifications.manual_claim_notification.NotificationBase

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

### gui.impl.lobby.seniority_awards.notifications.manual_claim_notification.NotificationBase._NotificationBase__updatePrebattleControls

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, *_)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.seniority_awards.notifications.manual_claim_notification.NotificationBase"
}

**Additional Topics:** Battle Logic, User Interface, Social Features and Communication

### gui.impl.lobby.seniority_awards.notifications.manual_claim_notification.NotificationBase._canNavigate

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.seniority_awards.notifications.manual_claim_notification.NotificationBase"
}

**Additional Topics:** User Interface, Social Features and Communication

### gui.impl.lobby.seniority_awards.notifications.manual_claim_notification.NotificationBase._closeNotificationCenter

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.seniority_awards.notifications.manual_claim_notification.NotificationBase"
}

**Additional Topics:** User Interface, Social Features and Communication

### gui.impl.lobby.seniority_awards.notifications.manual_claim_notification.NotificationBase._finalize

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.seniority_awards.notifications.manual_claim_notification.NotificationBase"
}

**Additional Topics:** User Interface, Social Features and Communication

### gui.impl.lobby.seniority_awards.notifications.manual_claim_notification.NotificationBase._getEvents

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.seniority_awards.notifications.manual_claim_notification.NotificationBase"
}

**Additional Topics:** Events and Handlers, User Interface, Social Features and Communication

### gui.impl.lobby.seniority_awards.notifications.manual_claim_notification.NotificationBase._getPayload

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.seniority_awards.notifications.manual_claim_notification.NotificationBase"
}

**Additional Topics:** User Interface, Social Features and Communication

### gui.impl.lobby.seniority_awards.notifications.manual_claim_notification.NotificationBase._onLoading

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, *args, **kwargs)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.seniority_awards.notifications.manual_claim_notification.NotificationBase"
}

**Additional Topics:** User Interface, Social Features and Communication

### gui.impl.lobby.seniority_awards.notifications.manual_claim_notification.NotificationBase._update

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.seniority_awards.notifications.manual_claim_notification.NotificationBase"
}

**Additional Topics:** User Interface, Social Features and Communication

### gui.impl.lobby.seniority_awards.notifications.manual_claim_notification.NotificationBase.linkageData

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.impl.lobby.seniority_awards.notifications.manual_claim_notification.NotificationBase"
}

**Additional Topics:** User Interface, Social Features and Communication

### gui.impl.lobby.seniority_awards.notifications.manual_claim_notification.RewardNotificationLogger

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

**Additional Topics:** User Interface, Logging and Diagnostics, Progression and Economy, Social Features and Communication

### gui.impl.lobby.seniority_awards.notifications.manual_claim_notification.RewardNotificationLogger.handleClickAction

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (*args, **kwArgs)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.seniority_awards.notifications.manual_claim_notification.RewardNotificationLogger"
}

**Additional Topics:** User Interface, Logging and Diagnostics, Progression and Economy, Social Features and Communication

### gui.impl.lobby.seniority_awards.notifications.manual_claim_notification.RewardNotificationLogger.handleDisplayedAction

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (*args, **kwArgs)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.seniority_awards.notifications.manual_claim_notification.RewardNotificationLogger"
}

**Additional Topics:** User Interface, Logging and Diagnostics, Progression and Economy, Social Features and Communication

### gui.impl.lobby.seniority_awards.notifications.manual_claim_notification.SeniorityAwardsLogSpaces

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

### gui.impl.lobby.seniority_awards.notifications.manual_claim_notification.SeniorityAwardsLogSpaces._member_type_

- Type: method
- Evidence Levels: CONFIRMED

**Documentation:**

str(object='') -> string

Return a nice string representation of the object.
If the argument is a string, the return value is the same object.

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.seniority_awards.notifications.manual_claim_notification.SeniorityAwardsLogSpaces"
}

**Additional Topics:** User Interface, Social Features and Communication

## Relationships

- gui.impl.lobby.seniority_awards.notifications.manual_claim_notification.ISeniorityAwardsController - **INHERITS** -> skeletons.gui.game_control.IGameController (Runtime class __bases__)
- gui.impl.lobby.seniority_awards.notifications.manual_claim_notification.ISeniorityAwardsController - **DECLARES_PROPERTY** -> gui.impl.lobby.seniority_awards.notifications.manual_claim_notification.ISeniorityAwardsController.testGroup (Runtime property descriptor)
- gui.impl.lobby.seniority_awards.notifications.manual_claim_notification.ISeniorityAwardsController - **DECLARES_PROPERTY** -> gui.impl.lobby.seniority_awards.notifications.manual_claim_notification.ISeniorityAwardsController.isNotificationBlocked (Runtime property descriptor)
- gui.impl.lobby.seniority_awards.notifications.manual_claim_notification.ISeniorityAwardsController - **DECLARES_METHOD** -> gui.impl.lobby.seniority_awards.notifications.manual_claim_notification.ISeniorityAwardsController.claimReward (Runtime class dictionary)
- gui.impl.lobby.seniority_awards.notifications.manual_claim_notification.ISeniorityAwardsController - **DECLARES_PROPERTY** -> gui.impl.lobby.seniority_awards.notifications.manual_claim_notification.ISeniorityAwardsController.isEntryPointActive (Runtime property descriptor)
- gui.impl.lobby.seniority_awards.notifications.manual_claim_notification.ISeniorityAwardsController - **DECLARES_METHOD** -> gui.impl.lobby.seniority_awards.notifications.manual_claim_notification.ISeniorityAwardsController.getVehicleSelectionQuestReward (Runtime class dictionary)
- gui.impl.lobby.seniority_awards.notifications.manual_claim_notification.ISeniorityAwardsController - **DECLARES_PROPERTY** -> gui.impl.lobby.seniority_awards.notifications.manual_claim_notification.ISeniorityAwardsController.completedSeniorityAwardsQuests (Runtime property descriptor)
- gui.impl.lobby.seniority_awards.notifications.manual_claim_notification.ISeniorityAwardsController - **DECLARES_PROPERTY** -> gui.impl.lobby.seniority_awards.notifications.manual_claim_notification.ISeniorityAwardsController.claimVehicleRewardTokenPattern (Runtime property descriptor)
- gui.impl.lobby.seniority_awards.notifications.manual_claim_notification.ISeniorityAwardsController - **DECLARES_PROPERTY** -> gui.impl.lobby.seniority_awards.notifications.manual_claim_notification.ISeniorityAwardsController.yearsInGame (Runtime property descriptor)
- gui.impl.lobby.seniority_awards.notifications.manual_claim_notification.ISeniorityAwardsController - **DECLARES_PROPERTY** -> gui.impl.lobby.seniority_awards.notifications.manual_claim_notification.ISeniorityAwardsController.isEligibleToReward (Runtime property descriptor)
- gui.impl.lobby.seniority_awards.notifications.manual_claim_notification.ISeniorityAwardsController - **DECLARES_PROPERTY** -> gui.impl.lobby.seniority_awards.notifications.manual_claim_notification.ISeniorityAwardsController.pendingReminderTimestamp (Runtime property descriptor)
- gui.impl.lobby.seniority_awards.notifications.manual_claim_notification.ISeniorityAwardsController - **DECLARES_PROPERTY** -> gui.impl.lobby.seniority_awards.notifications.manual_claim_notification.ISeniorityAwardsController.vehicleSelectionQuestPrefix (Runtime property descriptor)
- gui.impl.lobby.seniority_awards.notifications.manual_claim_notification.ISeniorityAwardsController - **DECLARES_PROPERTY** -> gui.impl.lobby.seniority_awards.notifications.manual_claim_notification.ISeniorityAwardsController.vehicleSelectionQuestPattern (Runtime property descriptor)
- gui.impl.lobby.seniority_awards.notifications.manual_claim_notification.ISeniorityAwardsController - **DECLARES_PROPERTY** -> gui.impl.lobby.seniority_awards.notifications.manual_claim_notification.ISeniorityAwardsController.config (Runtime property descriptor)
- gui.impl.lobby.seniority_awards.notifications.manual_claim_notification.ISeniorityAwardsController - **DECLARES_METHOD** -> gui.impl.lobby.seniority_awards.notifications.manual_claim_notification.ISeniorityAwardsController.markRewardReceived (Runtime class dictionary)
- gui.impl.lobby.seniority_awards.notifications.manual_claim_notification.ISeniorityAwardsController - **DECLARES_PROPERTY** -> gui.impl.lobby.seniority_awards.notifications.manual_claim_notification.ISeniorityAwardsController.isNeedToShowRewardNotification (Runtime property descriptor)
- gui.impl.lobby.seniority_awards.notifications.manual_claim_notification.ISeniorityAwardsController - **DECLARES_METHOD** -> gui.impl.lobby.seniority_awards.notifications.manual_claim_notification.ISeniorityAwardsController.isVehicleSelectionQuestCompleted (Runtime class dictionary)
- gui.impl.lobby.seniority_awards.notifications.manual_claim_notification.ISeniorityAwardsController - **DECLARES_PROPERTY** -> gui.impl.lobby.seniority_awards.notifications.manual_claim_notification.ISeniorityAwardsController.timeLeft (Runtime property descriptor)
- gui.impl.lobby.seniority_awards.notifications.manual_claim_notification.ISeniorityAwardsController - **DECLARES_PROPERTY** -> gui.impl.lobby.seniority_awards.notifications.manual_claim_notification.ISeniorityAwardsController.isEntryPointEnabled (Runtime property descriptor)
- gui.impl.lobby.seniority_awards.notifications.manual_claim_notification.ISeniorityAwardsController - **DECLARES_METHOD** -> gui.impl.lobby.seniority_awards.notifications.manual_claim_notification.ISeniorityAwardsController.getAvailableVehicleSelectionRewards (Runtime class dictionary)
- gui.impl.lobby.seniority_awards.notifications.manual_claim_notification.ISeniorityAwardsController - **DECLARES_METHOD** -> gui.impl.lobby.seniority_awards.notifications.manual_claim_notification.ISeniorityAwardsController.getTestGroupForQuests (Runtime class dictionary)
- gui.impl.lobby.seniority_awards.notifications.manual_claim_notification.ISeniorityAwardsController - **DECLARES_METHOD** -> gui.impl.lobby.seniority_awards.notifications.manual_claim_notification.ISeniorityAwardsController.getSeniorityLevel (Runtime class dictionary)
- gui.impl.lobby.seniority_awards.notifications.manual_claim_notification.ISeniorityAwardsController - **DECLARES_PROPERTY** -> gui.impl.lobby.seniority_awards.notifications.manual_claim_notification.ISeniorityAwardsController.getVehiclesForSelectionCount (Runtime property descriptor)
- gui.impl.lobby.seniority_awards.notifications.manual_claim_notification.ISeniorityAwardsController - **DECLARES_PROPERTY** -> gui.impl.lobby.seniority_awards.notifications.manual_claim_notification.ISeniorityAwardsController.rewardCategory (Runtime property descriptor)
- gui.impl.lobby.seniority_awards.notifications.manual_claim_notification.ISeniorityAwardsController - **DECLARES_PROPERTY** -> gui.impl.lobby.seniority_awards.notifications.manual_claim_notification.ISeniorityAwardsController.maxCategory (Runtime property descriptor)
- gui.impl.lobby.seniority_awards.notifications.manual_claim_notification.ISeniorityAwardsController - **DECLARES_PROPERTY** -> gui.impl.lobby.seniority_awards.notifications.manual_claim_notification.ISeniorityAwardsController.isNotificationClockOn (Runtime property descriptor)
- gui.impl.lobby.seniority_awards.notifications.manual_claim_notification.ISeniorityAwardsController - **DECLARES_METHOD** -> gui.impl.lobby.seniority_awards.notifications.manual_claim_notification.ISeniorityAwardsController.getCategoryForQuests (Runtime class dictionary)
- gui.impl.lobby.seniority_awards.notifications.manual_claim_notification.ISeniorityAwardsController - **DECLARES_METHOD** -> gui.impl.lobby.seniority_awards.notifications.manual_claim_notification.ISeniorityAwardsController.getSACoin (Runtime class dictionary)
- gui.impl.lobby.seniority_awards.notifications.manual_claim_notification.ISeniorityAwardsController - **DECLARES_PROPERTY** -> gui.impl.lobby.seniority_awards.notifications.manual_claim_notification.ISeniorityAwardsController.isVehicleSelectionAvailable (Runtime property descriptor)
- gui.impl.lobby.seniority_awards.notifications.manual_claim_notification.ISeniorityAwardsController - **DECLARES_PROPERTY** -> gui.impl.lobby.seniority_awards.notifications.manual_claim_notification.ISeniorityAwardsController.vehicleSelectionToken (Runtime property descriptor)
- gui.impl.lobby.seniority_awards.notifications.manual_claim_notification.ISeniorityAwardsController - **DECLARES_PROPERTY** -> gui.impl.lobby.seniority_awards.notifications.manual_claim_notification.ISeniorityAwardsController.isNeedToShowNotificationBullet (Runtime property descriptor)
- gui.impl.lobby.seniority_awards.notifications.manual_claim_notification.ISeniorityAwardsController - **DECLARES_PROPERTY** -> gui.impl.lobby.seniority_awards.notifications.manual_claim_notification.ISeniorityAwardsController.isRewardReceived (Runtime property descriptor)
- gui.impl.lobby.seniority_awards.notifications.manual_claim_notification.ISeniorityAwardsController - **DECLARES_PROPERTY** -> gui.impl.lobby.seniority_awards.notifications.manual_claim_notification.ISeniorityAwardsController.showRewardHangarNotification (Runtime property descriptor)
- gui.impl.lobby.seniority_awards.notifications.manual_claim_notification.ISeniorityAwardsController - **DECLARES_PROPERTY** -> gui.impl.lobby.seniority_awards.notifications.manual_claim_notification.ISeniorityAwardsController.yearTier (Runtime property descriptor)
- gui.impl.lobby.seniority_awards.notifications.manual_claim_notification.ISeniorityAwardsController - **DECLARES_PROPERTY** -> gui.impl.lobby.seniority_awards.notifications.manual_claim_notification.ISeniorityAwardsController.isAvailable (Runtime property descriptor)
- gui.impl.lobby.seniority_awards.notifications.manual_claim_notification.ISeniorityAwardsController - **DECLARES_METHOD** -> gui.impl.lobby.seniority_awards.notifications.manual_claim_notification.ISeniorityAwardsController.getVehicleSelectionRewards (Runtime class dictionary)
- gui.impl.lobby.seniority_awards.notifications.manual_claim_notification.ManualClaimModel - **INHERITS** -> gui.impl.gen.view_models.common.notification_base_model.NotificationBaseModel (Runtime class __bases__)
- gui.impl.lobby.seniority_awards.notifications.manual_claim_notification.ManualClaimModel - **DECLARES_METHOD** -> gui.impl.lobby.seniority_awards.notifications.manual_claim_notification.ManualClaimModel.getIsDisabled (Runtime class dictionary)
- gui.impl.lobby.seniority_awards.notifications.manual_claim_notification.ManualClaimModel - **DECLARES_METHOD** -> gui.impl.lobby.seniority_awards.notifications.manual_claim_notification.ManualClaimModel._initialize (Runtime class dictionary)
- gui.impl.lobby.seniority_awards.notifications.manual_claim_notification.ManualClaimModel - **DECLARES_METHOD** -> gui.impl.lobby.seniority_awards.notifications.manual_claim_notification.ManualClaimModel.setIsDisabled (Runtime class dictionary)
- gui.impl.lobby.seniority_awards.notifications.manual_claim_notification.RewardNotificationLogger - **INHERITS** -> uilogging.seniority_awards.loggers.SeniorityAwardsMetricsLogger (Runtime class __bases__)
- gui.impl.lobby.seniority_awards.notifications.manual_claim_notification.RewardNotificationLogger - **DECLARES_METHOD** -> gui.impl.lobby.seniority_awards.notifications.manual_claim_notification.RewardNotificationLogger.handleDisplayedAction (Runtime class dictionary)
- gui.impl.lobby.seniority_awards.notifications.manual_claim_notification.RewardNotificationLogger - **DECLARES_METHOD** -> gui.impl.lobby.seniority_awards.notifications.manual_claim_notification.RewardNotificationLogger.handleClickAction (Runtime class dictionary)
- gui.impl.lobby.seniority_awards.notifications.manual_claim_notification - **IMPORTS** -> helpers.dependency (Runtime module namespace reference)
- gui.impl.lobby.seniority_awards.notifications.manual_claim_notification.NotificationBase - **INHERITS** -> gui.impl.pub.view_impl.ViewImpl (Runtime class __bases__)
- gui.impl.lobby.seniority_awards.notifications.manual_claim_notification.NotificationBase - **INHERITS** -> gui.prb_control.entities.base.listener.IPrbListener (Runtime class __bases__)
- gui.impl.lobby.seniority_awards.notifications.manual_claim_notification.NotificationBase - **DECLARES_METHOD** -> gui.impl.lobby.seniority_awards.notifications.manual_claim_notification.NotificationBase._update (Runtime class dictionary)
- gui.impl.lobby.seniority_awards.notifications.manual_claim_notification.NotificationBase - **DECLARES_METHOD** -> gui.impl.lobby.seniority_awards.notifications.manual_claim_notification.NotificationBase._finalize (Runtime class dictionary)
- gui.impl.lobby.seniority_awards.notifications.manual_claim_notification.NotificationBase - **DECLARES_METHOD** -> gui.impl.lobby.seniority_awards.notifications.manual_claim_notification.NotificationBase._onLoading (Runtime class dictionary)
- gui.impl.lobby.seniority_awards.notifications.manual_claim_notification.NotificationBase - **DECLARES_METHOD** -> gui.impl.lobby.seniority_awards.notifications.manual_claim_notification.NotificationBase._canNavigate (Runtime class dictionary)
- gui.impl.lobby.seniority_awards.notifications.manual_claim_notification.NotificationBase - **DECLARES_METHOD** -> gui.impl.lobby.seniority_awards.notifications.manual_claim_notification.NotificationBase._closeNotificationCenter (Runtime class dictionary)
- gui.impl.lobby.seniority_awards.notifications.manual_claim_notification.NotificationBase - **DECLARES_METHOD** -> gui.impl.lobby.seniority_awards.notifications.manual_claim_notification.NotificationBase._getEvents (Runtime class dictionary)
- gui.impl.lobby.seniority_awards.notifications.manual_claim_notification.NotificationBase - **DECLARES_PROPERTY** -> gui.impl.lobby.seniority_awards.notifications.manual_claim_notification.NotificationBase.linkageData (Runtime property descriptor)
- gui.impl.lobby.seniority_awards.notifications.manual_claim_notification.NotificationBase - **DECLARES_METHOD** -> gui.impl.lobby.seniority_awards.notifications.manual_claim_notification.NotificationBase._getPayload (Runtime class dictionary)
- gui.impl.lobby.seniority_awards.notifications.manual_claim_notification.NotificationBase - **DECLARES_METHOD** -> gui.impl.lobby.seniority_awards.notifications.manual_claim_notification.NotificationBase._NotificationBase__updatePrebattleControls (Runtime class dictionary)
- gui.impl.lobby.seniority_awards.notifications.manual_claim_notification.SeniorityAwardsLogSpaces - **INHERITS** -> __builtin__.str (Runtime class __bases__)
- gui.impl.lobby.seniority_awards.notifications.manual_claim_notification.SeniorityAwardsLogSpaces - **INHERITS** -> enum.Enum (Runtime class __bases__)
- gui.impl.lobby.seniority_awards.notifications.manual_claim_notification.SeniorityAwardsLogSpaces - **DECLARES_METHOD** -> gui.impl.lobby.seniority_awards.notifications.manual_claim_notification.SeniorityAwardsLogSpaces._member_type_ (Runtime class dictionary)
- gui.impl.lobby.seniority_awards.notifications.manual_claim_notification.ManualClaimNotification - **INHERITS** -> gui.impl.lobby.gf_notifications.notification_base.NotificationBase (Runtime class __bases__)
- gui.impl.lobby.seniority_awards.notifications.manual_claim_notification.ManualClaimNotification - **DECLARES_METHOD** -> gui.impl.lobby.seniority_awards.notifications.manual_claim_notification.ManualClaimNotification._update (Runtime class dictionary)
- gui.impl.lobby.seniority_awards.notifications.manual_claim_notification.ManualClaimNotification - **DECLARES_PROPERTY** -> gui.impl.lobby.seniority_awards.notifications.manual_claim_notification.ManualClaimNotification.viewModel (Runtime property descriptor)
- gui.impl.lobby.seniority_awards.notifications.manual_claim_notification.ManualClaimNotification - **DECLARES_METHOD** -> gui.impl.lobby.seniority_awards.notifications.manual_claim_notification.ManualClaimNotification._ManualClaimNotification__onClose (Runtime class dictionary)
- gui.impl.lobby.seniority_awards.notifications.manual_claim_notification.ManualClaimNotification - **DECLARES_METHOD** -> gui.impl.lobby.seniority_awards.notifications.manual_claim_notification.ManualClaimNotification._getEvents (Runtime class dictionary)
- gui.impl.lobby.seniority_awards.notifications.manual_claim_notification.ManualClaimNotification - **DECLARES_METHOD** -> gui.impl.lobby.seniority_awards.notifications.manual_claim_notification.ManualClaimNotification._ManualClaimNotification__onClick (Runtime class dictionary)