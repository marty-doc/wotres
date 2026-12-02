# web.client_web_api.seniority_awards

- **Source:** REPL
- **Source Status:** CONFIRMED
- **Topic:** Client-Server Communication
- **Identifier:** REPL://module/web.client_web_api.seniority_awards
- **Objects:** 50
- **Updated:** 2026-12-02 11:23:40

## Objects

### web.client_web_api.seniority_awards

- Type: module
- Evidence Levels: CONFIRMED

**Representation:**

scripts/client/web/client_web_api/seniority_awards/__init__.pyc

**Attributes and Metadata (JSON):**

{
  "attribute_count": 13, 
  "attribute_names": [
    "C2WHandler", 
    "ISeniorityAwardsController", 
    "SeniorityAwardsEventHandler", 
    "absolute_import", 
    "c2w", 
    "dependency"
  ]
}

**Additional Topics:** Equipment and Consumables

### web.client_web_api.seniority_awards.C2WHandler

- Type: class
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "attribute_count": 12, 
  "attribute_names": [
    "_C2WHandler__cachePrevious", 
    "_C2WHandler__hashedEvent", 
    "_C2WHandler__isDuplicate", 
    "_sendWebEvent", 
    "fini", 
    "init", 
    "preventIdentical"
  ], 
  "bases": [
    "__builtin__.object"
  ]
}

**Additional Topics:** Equipment and Consumables, Events and Handlers

### web.client_web_api.seniority_awards.C2WHandler._C2WHandler__cachePrevious

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, eTime, eType, eData)

**Attributes and Metadata (JSON):**

{
  "owner_class": "web.client_web_api.seniority_awards.C2WHandler"
}

**Additional Topics:** Equipment and Consumables, Events and Handlers

### web.client_web_api.seniority_awards.C2WHandler._C2WHandler__hashedEvent

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (webEvent)

**Attributes and Metadata (JSON):**

{
  "owner_class": "web.client_web_api.seniority_awards.C2WHandler"
}

**Additional Topics:** Events and Handlers, Equipment and Consumables

### web.client_web_api.seniority_awards.C2WHandler._C2WHandler__isDuplicate

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, eTime, eType, eData)

**Attributes and Metadata (JSON):**

{
  "owner_class": "web.client_web_api.seniority_awards.C2WHandler"
}

**Additional Topics:** Equipment and Consumables, Events and Handlers

### web.client_web_api.seniority_awards.C2WHandler._sendWebEvent

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, webEvent)

**Attributes and Metadata (JSON):**

{
  "owner_class": "web.client_web_api.seniority_awards.C2WHandler"
}

**Additional Topics:** Events and Handlers, Equipment and Consumables

### web.client_web_api.seniority_awards.C2WHandler.fini

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "web.client_web_api.seniority_awards.C2WHandler"
}

**Additional Topics:** Equipment and Consumables, Events and Handlers

### web.client_web_api.seniority_awards.C2WHandler.init

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "web.client_web_api.seniority_awards.C2WHandler"
}

**Additional Topics:** Equipment and Consumables, Events and Handlers

### web.client_web_api.seniority_awards.C2WHandler.preventIdentical

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "web.client_web_api.seniority_awards.C2WHandler"
}

**Additional Topics:** Events and Handlers, Equipment and Consumables

### web.client_web_api.seniority_awards.ISeniorityAwardsController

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

**Additional Topics:** Entities and Components, Equipment and Consumables

### web.client_web_api.seniority_awards.ISeniorityAwardsController.claimReward

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "web.client_web_api.seniority_awards.ISeniorityAwardsController"
}

**Additional Topics:** Entities and Components, Equipment and Consumables, Progression and Economy

### web.client_web_api.seniority_awards.ISeniorityAwardsController.claimVehicleRewardTokenPattern

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "web.client_web_api.seniority_awards.ISeniorityAwardsController"
}

**Additional Topics:** Entities and Components, Equipment and Consumables, Progression and Economy, Vehicles

### web.client_web_api.seniority_awards.ISeniorityAwardsController.completedSeniorityAwardsQuests

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "web.client_web_api.seniority_awards.ISeniorityAwardsController"
}

**Additional Topics:** Entities and Components, Equipment and Consumables, Missions and Objectives

### web.client_web_api.seniority_awards.ISeniorityAwardsController.config

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "web.client_web_api.seniority_awards.ISeniorityAwardsController"
}

**Additional Topics:** Entities and Components, Equipment and Consumables, Resources and Configuration

### web.client_web_api.seniority_awards.ISeniorityAwardsController.getAvailableVehicleSelectionRewards

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "web.client_web_api.seniority_awards.ISeniorityAwardsController"
}

**Additional Topics:** Entities and Components, Equipment and Consumables, Progression and Economy, Vehicles

### web.client_web_api.seniority_awards.ISeniorityAwardsController.getCategoryForQuests

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, completedQuests)

**Attributes and Metadata (JSON):**

{
  "owner_class": "web.client_web_api.seniority_awards.ISeniorityAwardsController"
}

**Additional Topics:** Entities and Components, Equipment and Consumables, Missions and Objectives

### web.client_web_api.seniority_awards.ISeniorityAwardsController.getSACoin

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "web.client_web_api.seniority_awards.ISeniorityAwardsController"
}

**Additional Topics:** Entities and Components, Equipment and Consumables

### web.client_web_api.seniority_awards.ISeniorityAwardsController.getSeniorityLevel

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (completedQuests, regexp)

**Attributes and Metadata (JSON):**

{
  "owner_class": "web.client_web_api.seniority_awards.ISeniorityAwardsController"
}

**Additional Topics:** Entities and Components, Equipment and Consumables

### web.client_web_api.seniority_awards.ISeniorityAwardsController.getTestGroupForQuests

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, completedQuests)

**Attributes and Metadata (JSON):**

{
  "owner_class": "web.client_web_api.seniority_awards.ISeniorityAwardsController"
}

**Additional Topics:** Entities and Components, Equipment and Consumables, Missions and Objectives

### web.client_web_api.seniority_awards.ISeniorityAwardsController.getVehicleSelectionQuestReward

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, vehicleRewardId)

**Attributes and Metadata (JSON):**

{
  "owner_class": "web.client_web_api.seniority_awards.ISeniorityAwardsController"
}

**Additional Topics:** Entities and Components, Equipment and Consumables, Missions and Objectives, Progression and Economy

### web.client_web_api.seniority_awards.ISeniorityAwardsController.getVehicleSelectionRewards

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "web.client_web_api.seniority_awards.ISeniorityAwardsController"
}

**Additional Topics:** Entities and Components, Equipment and Consumables, Progression and Economy, Vehicles

### web.client_web_api.seniority_awards.ISeniorityAwardsController.getVehiclesForSelectionCount

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "web.client_web_api.seniority_awards.ISeniorityAwardsController"
}

**Additional Topics:** Entities and Components, Equipment and Consumables, Vehicles

### web.client_web_api.seniority_awards.ISeniorityAwardsController.isAvailable

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "web.client_web_api.seniority_awards.ISeniorityAwardsController"
}

**Additional Topics:** Entities and Components, Equipment and Consumables

### web.client_web_api.seniority_awards.ISeniorityAwardsController.isEligibleToReward

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "web.client_web_api.seniority_awards.ISeniorityAwardsController"
}

**Additional Topics:** Entities and Components, Equipment and Consumables, Progression and Economy

### web.client_web_api.seniority_awards.ISeniorityAwardsController.isEntryPointActive

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "web.client_web_api.seniority_awards.ISeniorityAwardsController"
}

**Additional Topics:** Entities and Components, Equipment and Consumables

### web.client_web_api.seniority_awards.ISeniorityAwardsController.isEntryPointEnabled

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "web.client_web_api.seniority_awards.ISeniorityAwardsController"
}

**Additional Topics:** Entities and Components, Equipment and Consumables

### web.client_web_api.seniority_awards.ISeniorityAwardsController.isNeedToShowNotificationBullet

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "web.client_web_api.seniority_awards.ISeniorityAwardsController"
}

**Additional Topics:** Entities and Components, Equipment and Consumables, Social Features and Communication

### web.client_web_api.seniority_awards.ISeniorityAwardsController.isNeedToShowRewardNotification

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "web.client_web_api.seniority_awards.ISeniorityAwardsController"
}

**Additional Topics:** Entities and Components, Equipment and Consumables, Progression and Economy, Social Features and Communication

### web.client_web_api.seniority_awards.ISeniorityAwardsController.isNotificationBlocked

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "web.client_web_api.seniority_awards.ISeniorityAwardsController"
}

**Additional Topics:** Entities and Components, Equipment and Consumables, Social Features and Communication

### web.client_web_api.seniority_awards.ISeniorityAwardsController.isNotificationClockOn

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "web.client_web_api.seniority_awards.ISeniorityAwardsController"
}

**Additional Topics:** Entities and Components, Equipment and Consumables, Social Features and Communication

### web.client_web_api.seniority_awards.ISeniorityAwardsController.isRewardReceived

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "web.client_web_api.seniority_awards.ISeniorityAwardsController"
}

**Additional Topics:** Entities and Components, Equipment and Consumables, Progression and Economy

### web.client_web_api.seniority_awards.ISeniorityAwardsController.isVehicleSelectionAvailable

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "web.client_web_api.seniority_awards.ISeniorityAwardsController"
}

**Additional Topics:** Entities and Components, Equipment and Consumables, Vehicles

### web.client_web_api.seniority_awards.ISeniorityAwardsController.isVehicleSelectionQuestCompleted

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, vehicleRewardId)

**Attributes and Metadata (JSON):**

{
  "owner_class": "web.client_web_api.seniority_awards.ISeniorityAwardsController"
}

**Additional Topics:** Entities and Components, Equipment and Consumables, Missions and Objectives, Vehicles

### web.client_web_api.seniority_awards.ISeniorityAwardsController.markRewardReceived

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "web.client_web_api.seniority_awards.ISeniorityAwardsController"
}

**Additional Topics:** Entities and Components, Equipment and Consumables, Progression and Economy

### web.client_web_api.seniority_awards.ISeniorityAwardsController.maxCategory

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "web.client_web_api.seniority_awards.ISeniorityAwardsController"
}

**Additional Topics:** Entities and Components, Equipment and Consumables

### web.client_web_api.seniority_awards.ISeniorityAwardsController.pendingReminderTimestamp

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "web.client_web_api.seniority_awards.ISeniorityAwardsController"
}

**Additional Topics:** Entities and Components, Equipment and Consumables

### web.client_web_api.seniority_awards.ISeniorityAwardsController.rewardCategory

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "web.client_web_api.seniority_awards.ISeniorityAwardsController"
}

**Additional Topics:** Entities and Components, Equipment and Consumables, Progression and Economy

### web.client_web_api.seniority_awards.ISeniorityAwardsController.showRewardHangarNotification

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "web.client_web_api.seniority_awards.ISeniorityAwardsController"
}

**Additional Topics:** Entities and Components, Equipment and Consumables, Hangar and Garage, Progression and Economy

### web.client_web_api.seniority_awards.ISeniorityAwardsController.testGroup

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "web.client_web_api.seniority_awards.ISeniorityAwardsController"
}

**Additional Topics:** Entities and Components, Equipment and Consumables

### web.client_web_api.seniority_awards.ISeniorityAwardsController.timeLeft

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "web.client_web_api.seniority_awards.ISeniorityAwardsController"
}

**Additional Topics:** Entities and Components, Equipment and Consumables

### web.client_web_api.seniority_awards.ISeniorityAwardsController.vehicleSelectionQuestPattern

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "web.client_web_api.seniority_awards.ISeniorityAwardsController"
}

**Additional Topics:** Entities and Components, Equipment and Consumables, Missions and Objectives, Vehicles

### web.client_web_api.seniority_awards.ISeniorityAwardsController.vehicleSelectionQuestPrefix

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "web.client_web_api.seniority_awards.ISeniorityAwardsController"
}

**Additional Topics:** Entities and Components, Equipment and Consumables, Missions and Objectives, Vehicles

### web.client_web_api.seniority_awards.ISeniorityAwardsController.vehicleSelectionToken

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "web.client_web_api.seniority_awards.ISeniorityAwardsController"
}

**Additional Topics:** Entities and Components, Equipment and Consumables, Vehicles

### web.client_web_api.seniority_awards.ISeniorityAwardsController.yearTier

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "web.client_web_api.seniority_awards.ISeniorityAwardsController"
}

**Additional Topics:** Entities and Components, Equipment and Consumables

### web.client_web_api.seniority_awards.ISeniorityAwardsController.yearsInGame

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "web.client_web_api.seniority_awards.ISeniorityAwardsController"
}

**Additional Topics:** Entities and Components, Equipment and Consumables

### web.client_web_api.seniority_awards.SeniorityAwardsEventHandler

- Type: class
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "attribute_count": 6, 
  "attribute_names": [
    "_SeniorityAwardsEventHandler__seniorityAwardsCtrl", 
    "_SeniorityAwardsEventHandler__seniorityAwardsVehicleSelectionUpdated", 
    "fini", 
    "init"
  ], 
  "bases": [
    "web.client_web_api.api.C2WHandler"
  ]
}

**Additional Topics:** Events and Handlers, Equipment and Consumables

### web.client_web_api.seniority_awards.SeniorityAwardsEventHandler._SeniorityAwardsEventHandler__seniorityAwardsVehicleSelectionUpdated

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, *args, **kwargs)

**Attributes and Metadata (JSON):**

{
  "owner_class": "web.client_web_api.seniority_awards.SeniorityAwardsEventHandler"
}

**Additional Topics:** Events and Handlers, Equipment and Consumables, Vehicles

### web.client_web_api.seniority_awards.SeniorityAwardsEventHandler.fini

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "web.client_web_api.seniority_awards.SeniorityAwardsEventHandler"
}

**Additional Topics:** Events and Handlers, Equipment and Consumables

### web.client_web_api.seniority_awards.SeniorityAwardsEventHandler.init

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "web.client_web_api.seniority_awards.SeniorityAwardsEventHandler"
}

**Additional Topics:** Events and Handlers, Equipment and Consumables

### web.client_web_api.seniority_awards.c2w

- Type: function
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "callable": true
}

**Additional Topics:** Equipment and Consumables

## Relationships

- web.client_web_api.seniority_awards.ISeniorityAwardsController - **INHERITS** -> skeletons.gui.game_control.IGameController (Runtime class __bases__)
- web.client_web_api.seniority_awards.ISeniorityAwardsController - **DECLARES_PROPERTY** -> web.client_web_api.seniority_awards.ISeniorityAwardsController.testGroup (Runtime property descriptor)
- web.client_web_api.seniority_awards.ISeniorityAwardsController - **DECLARES_PROPERTY** -> web.client_web_api.seniority_awards.ISeniorityAwardsController.isNotificationBlocked (Runtime property descriptor)
- web.client_web_api.seniority_awards.ISeniorityAwardsController - **DECLARES_METHOD** -> web.client_web_api.seniority_awards.ISeniorityAwardsController.claimReward (Runtime class dictionary)
- web.client_web_api.seniority_awards.ISeniorityAwardsController - **DECLARES_PROPERTY** -> web.client_web_api.seniority_awards.ISeniorityAwardsController.isEntryPointActive (Runtime property descriptor)
- web.client_web_api.seniority_awards.ISeniorityAwardsController - **DECLARES_METHOD** -> web.client_web_api.seniority_awards.ISeniorityAwardsController.getVehicleSelectionQuestReward (Runtime class dictionary)
- web.client_web_api.seniority_awards.ISeniorityAwardsController - **DECLARES_PROPERTY** -> web.client_web_api.seniority_awards.ISeniorityAwardsController.completedSeniorityAwardsQuests (Runtime property descriptor)
- web.client_web_api.seniority_awards.ISeniorityAwardsController - **DECLARES_PROPERTY** -> web.client_web_api.seniority_awards.ISeniorityAwardsController.claimVehicleRewardTokenPattern (Runtime property descriptor)
- web.client_web_api.seniority_awards.ISeniorityAwardsController - **DECLARES_PROPERTY** -> web.client_web_api.seniority_awards.ISeniorityAwardsController.yearsInGame (Runtime property descriptor)
- web.client_web_api.seniority_awards.ISeniorityAwardsController - **DECLARES_PROPERTY** -> web.client_web_api.seniority_awards.ISeniorityAwardsController.isEligibleToReward (Runtime property descriptor)
- web.client_web_api.seniority_awards.ISeniorityAwardsController - **DECLARES_PROPERTY** -> web.client_web_api.seniority_awards.ISeniorityAwardsController.pendingReminderTimestamp (Runtime property descriptor)
- web.client_web_api.seniority_awards.ISeniorityAwardsController - **DECLARES_PROPERTY** -> web.client_web_api.seniority_awards.ISeniorityAwardsController.vehicleSelectionQuestPrefix (Runtime property descriptor)
- web.client_web_api.seniority_awards.ISeniorityAwardsController - **DECLARES_PROPERTY** -> web.client_web_api.seniority_awards.ISeniorityAwardsController.vehicleSelectionQuestPattern (Runtime property descriptor)
- web.client_web_api.seniority_awards.ISeniorityAwardsController - **DECLARES_PROPERTY** -> web.client_web_api.seniority_awards.ISeniorityAwardsController.config (Runtime property descriptor)
- web.client_web_api.seniority_awards.ISeniorityAwardsController - **DECLARES_METHOD** -> web.client_web_api.seniority_awards.ISeniorityAwardsController.markRewardReceived (Runtime class dictionary)
- web.client_web_api.seniority_awards.ISeniorityAwardsController - **DECLARES_PROPERTY** -> web.client_web_api.seniority_awards.ISeniorityAwardsController.isNeedToShowRewardNotification (Runtime property descriptor)
- web.client_web_api.seniority_awards.ISeniorityAwardsController - **DECLARES_METHOD** -> web.client_web_api.seniority_awards.ISeniorityAwardsController.isVehicleSelectionQuestCompleted (Runtime class dictionary)
- web.client_web_api.seniority_awards.ISeniorityAwardsController - **DECLARES_PROPERTY** -> web.client_web_api.seniority_awards.ISeniorityAwardsController.timeLeft (Runtime property descriptor)
- web.client_web_api.seniority_awards.ISeniorityAwardsController - **DECLARES_PROPERTY** -> web.client_web_api.seniority_awards.ISeniorityAwardsController.isEntryPointEnabled (Runtime property descriptor)
- web.client_web_api.seniority_awards.ISeniorityAwardsController - **DECLARES_METHOD** -> web.client_web_api.seniority_awards.ISeniorityAwardsController.getAvailableVehicleSelectionRewards (Runtime class dictionary)
- web.client_web_api.seniority_awards.ISeniorityAwardsController - **DECLARES_METHOD** -> web.client_web_api.seniority_awards.ISeniorityAwardsController.getTestGroupForQuests (Runtime class dictionary)
- web.client_web_api.seniority_awards.ISeniorityAwardsController - **DECLARES_METHOD** -> web.client_web_api.seniority_awards.ISeniorityAwardsController.getSeniorityLevel (Runtime class dictionary)
- web.client_web_api.seniority_awards.ISeniorityAwardsController - **DECLARES_PROPERTY** -> web.client_web_api.seniority_awards.ISeniorityAwardsController.getVehiclesForSelectionCount (Runtime property descriptor)
- web.client_web_api.seniority_awards.ISeniorityAwardsController - **DECLARES_PROPERTY** -> web.client_web_api.seniority_awards.ISeniorityAwardsController.rewardCategory (Runtime property descriptor)
- web.client_web_api.seniority_awards.ISeniorityAwardsController - **DECLARES_PROPERTY** -> web.client_web_api.seniority_awards.ISeniorityAwardsController.maxCategory (Runtime property descriptor)
- web.client_web_api.seniority_awards.ISeniorityAwardsController - **DECLARES_PROPERTY** -> web.client_web_api.seniority_awards.ISeniorityAwardsController.isNotificationClockOn (Runtime property descriptor)
- web.client_web_api.seniority_awards.ISeniorityAwardsController - **DECLARES_METHOD** -> web.client_web_api.seniority_awards.ISeniorityAwardsController.getCategoryForQuests (Runtime class dictionary)
- web.client_web_api.seniority_awards.ISeniorityAwardsController - **DECLARES_METHOD** -> web.client_web_api.seniority_awards.ISeniorityAwardsController.getSACoin (Runtime class dictionary)
- web.client_web_api.seniority_awards.ISeniorityAwardsController - **DECLARES_PROPERTY** -> web.client_web_api.seniority_awards.ISeniorityAwardsController.isVehicleSelectionAvailable (Runtime property descriptor)
- web.client_web_api.seniority_awards.ISeniorityAwardsController - **DECLARES_PROPERTY** -> web.client_web_api.seniority_awards.ISeniorityAwardsController.vehicleSelectionToken (Runtime property descriptor)
- web.client_web_api.seniority_awards.ISeniorityAwardsController - **DECLARES_PROPERTY** -> web.client_web_api.seniority_awards.ISeniorityAwardsController.isNeedToShowNotificationBullet (Runtime property descriptor)
- web.client_web_api.seniority_awards.ISeniorityAwardsController - **DECLARES_PROPERTY** -> web.client_web_api.seniority_awards.ISeniorityAwardsController.isRewardReceived (Runtime property descriptor)
- web.client_web_api.seniority_awards.ISeniorityAwardsController - **DECLARES_PROPERTY** -> web.client_web_api.seniority_awards.ISeniorityAwardsController.showRewardHangarNotification (Runtime property descriptor)
- web.client_web_api.seniority_awards.ISeniorityAwardsController - **DECLARES_PROPERTY** -> web.client_web_api.seniority_awards.ISeniorityAwardsController.yearTier (Runtime property descriptor)
- web.client_web_api.seniority_awards.ISeniorityAwardsController - **DECLARES_PROPERTY** -> web.client_web_api.seniority_awards.ISeniorityAwardsController.isAvailable (Runtime property descriptor)
- web.client_web_api.seniority_awards.ISeniorityAwardsController - **DECLARES_METHOD** -> web.client_web_api.seniority_awards.ISeniorityAwardsController.getVehicleSelectionRewards (Runtime class dictionary)
- web.client_web_api.seniority_awards - **IMPORTS** -> helpers.dependency (Runtime module namespace reference)
- web.client_web_api.seniority_awards.C2WHandler - **INHERITS** -> __builtin__.object (Runtime class __bases__)
- web.client_web_api.seniority_awards.C2WHandler - **DECLARES_PROPERTY** -> web.client_web_api.seniority_awards.C2WHandler.preventIdentical (Runtime property descriptor)
- web.client_web_api.seniority_awards.C2WHandler - **DECLARES_METHOD** -> web.client_web_api.seniority_awards.C2WHandler._C2WHandler__isDuplicate (Runtime class dictionary)
- web.client_web_api.seniority_awards.C2WHandler - **DECLARES_METHOD** -> web.client_web_api.seniority_awards.C2WHandler._C2WHandler__cachePrevious (Runtime class dictionary)
- web.client_web_api.seniority_awards.C2WHandler - **DECLARES_METHOD** -> web.client_web_api.seniority_awards.C2WHandler.fini (Runtime class dictionary)
- web.client_web_api.seniority_awards.C2WHandler - **DECLARES_METHOD** -> web.client_web_api.seniority_awards.C2WHandler.init (Runtime class dictionary)
- web.client_web_api.seniority_awards.C2WHandler - **DECLARES_METHOD** -> web.client_web_api.seniority_awards.C2WHandler._C2WHandler__hashedEvent (Runtime class dictionary)
- web.client_web_api.seniority_awards.C2WHandler - **DECLARES_METHOD** -> web.client_web_api.seniority_awards.C2WHandler._sendWebEvent (Runtime class dictionary)
- web.client_web_api.seniority_awards.SeniorityAwardsEventHandler - **INHERITS** -> web.client_web_api.api.C2WHandler (Runtime class __bases__)
- web.client_web_api.seniority_awards.SeniorityAwardsEventHandler - **DECLARES_METHOD** -> web.client_web_api.seniority_awards.SeniorityAwardsEventHandler.fini (Runtime class dictionary)
- web.client_web_api.seniority_awards.SeniorityAwardsEventHandler - **DECLARES_METHOD** -> web.client_web_api.seniority_awards.SeniorityAwardsEventHandler.init (Runtime class dictionary)
- web.client_web_api.seniority_awards.SeniorityAwardsEventHandler - **DECLARES_METHOD** -> web.client_web_api.seniority_awards.SeniorityAwardsEventHandler._SeniorityAwardsEventHandler__seniorityAwardsVehicleSelectionUpdated (Runtime class dictionary)