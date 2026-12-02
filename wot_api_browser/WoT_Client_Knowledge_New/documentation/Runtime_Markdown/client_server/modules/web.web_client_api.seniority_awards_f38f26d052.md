# web.web_client_api.seniority_awards

- **Source:** REPL
- **Source Status:** CONFIRMED
- **Topic:** Client-Server Communication
- **Identifier:** REPL://module/web.web_client_api.seniority_awards
- **Objects:** 46
- **Updated:** 2026-12-02 11:23:44

## Objects

### web.web_client_api.seniority_awards

- Type: module
- Evidence Levels: CONFIRMED

**Representation:**

scripts/client/web/web_client_api/seniority_awards/__init__.pyc

**Attributes and Metadata (JSON):**

{
  "attribute_count": 16, 
  "attribute_names": [
    "ISeniorityAwardsController", 
    "OpenSeniorityAwardsWebApi", 
    "SeniorityAwardsWebApi", 
    "W2CSchema", 
    "absolute_import", 
    "dependency", 
    "showSeniorityVehicleSelectionFlow", 
    "w2c", 
    "w2capi"
  ]
}

**Additional Topics:** Equipment and Consumables

### web.web_client_api.seniority_awards.ISeniorityAwardsController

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

### web.web_client_api.seniority_awards.ISeniorityAwardsController.claimReward

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "web.web_client_api.seniority_awards.ISeniorityAwardsController"
}

**Additional Topics:** Entities and Components, Equipment and Consumables, Progression and Economy

### web.web_client_api.seniority_awards.ISeniorityAwardsController.claimVehicleRewardTokenPattern

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "web.web_client_api.seniority_awards.ISeniorityAwardsController"
}

**Additional Topics:** Entities and Components, Equipment and Consumables, Progression and Economy, Vehicles

### web.web_client_api.seniority_awards.ISeniorityAwardsController.completedSeniorityAwardsQuests

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "web.web_client_api.seniority_awards.ISeniorityAwardsController"
}

**Additional Topics:** Entities and Components, Equipment and Consumables, Missions and Objectives

### web.web_client_api.seniority_awards.ISeniorityAwardsController.config

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "web.web_client_api.seniority_awards.ISeniorityAwardsController"
}

**Additional Topics:** Entities and Components, Equipment and Consumables, Resources and Configuration

### web.web_client_api.seniority_awards.ISeniorityAwardsController.getAvailableVehicleSelectionRewards

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "web.web_client_api.seniority_awards.ISeniorityAwardsController"
}

**Additional Topics:** Entities and Components, Equipment and Consumables, Progression and Economy, Vehicles

### web.web_client_api.seniority_awards.ISeniorityAwardsController.getCategoryForQuests

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, completedQuests)

**Attributes and Metadata (JSON):**

{
  "owner_class": "web.web_client_api.seniority_awards.ISeniorityAwardsController"
}

**Additional Topics:** Entities and Components, Equipment and Consumables, Missions and Objectives

### web.web_client_api.seniority_awards.ISeniorityAwardsController.getSACoin

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "web.web_client_api.seniority_awards.ISeniorityAwardsController"
}

**Additional Topics:** Entities and Components, Equipment and Consumables

### web.web_client_api.seniority_awards.ISeniorityAwardsController.getSeniorityLevel

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (completedQuests, regexp)

**Attributes and Metadata (JSON):**

{
  "owner_class": "web.web_client_api.seniority_awards.ISeniorityAwardsController"
}

**Additional Topics:** Entities and Components, Equipment and Consumables

### web.web_client_api.seniority_awards.ISeniorityAwardsController.getTestGroupForQuests

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, completedQuests)

**Attributes and Metadata (JSON):**

{
  "owner_class": "web.web_client_api.seniority_awards.ISeniorityAwardsController"
}

**Additional Topics:** Entities and Components, Equipment and Consumables, Missions and Objectives

### web.web_client_api.seniority_awards.ISeniorityAwardsController.getVehicleSelectionQuestReward

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, vehicleRewardId)

**Attributes and Metadata (JSON):**

{
  "owner_class": "web.web_client_api.seniority_awards.ISeniorityAwardsController"
}

**Additional Topics:** Entities and Components, Equipment and Consumables, Missions and Objectives, Progression and Economy

### web.web_client_api.seniority_awards.ISeniorityAwardsController.getVehicleSelectionRewards

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "web.web_client_api.seniority_awards.ISeniorityAwardsController"
}

**Additional Topics:** Entities and Components, Equipment and Consumables, Progression and Economy, Vehicles

### web.web_client_api.seniority_awards.ISeniorityAwardsController.getVehiclesForSelectionCount

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "web.web_client_api.seniority_awards.ISeniorityAwardsController"
}

**Additional Topics:** Entities and Components, Equipment and Consumables, Vehicles

### web.web_client_api.seniority_awards.ISeniorityAwardsController.isAvailable

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "web.web_client_api.seniority_awards.ISeniorityAwardsController"
}

**Additional Topics:** Entities and Components, Equipment and Consumables

### web.web_client_api.seniority_awards.ISeniorityAwardsController.isEligibleToReward

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "web.web_client_api.seniority_awards.ISeniorityAwardsController"
}

**Additional Topics:** Entities and Components, Equipment and Consumables, Progression and Economy

### web.web_client_api.seniority_awards.ISeniorityAwardsController.isEntryPointActive

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "web.web_client_api.seniority_awards.ISeniorityAwardsController"
}

**Additional Topics:** Entities and Components, Equipment and Consumables

### web.web_client_api.seniority_awards.ISeniorityAwardsController.isEntryPointEnabled

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "web.web_client_api.seniority_awards.ISeniorityAwardsController"
}

**Additional Topics:** Entities and Components, Equipment and Consumables

### web.web_client_api.seniority_awards.ISeniorityAwardsController.isNeedToShowNotificationBullet

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "web.web_client_api.seniority_awards.ISeniorityAwardsController"
}

**Additional Topics:** Entities and Components, Equipment and Consumables, Social Features and Communication

### web.web_client_api.seniority_awards.ISeniorityAwardsController.isNeedToShowRewardNotification

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "web.web_client_api.seniority_awards.ISeniorityAwardsController"
}

**Additional Topics:** Entities and Components, Equipment and Consumables, Progression and Economy, Social Features and Communication

### web.web_client_api.seniority_awards.ISeniorityAwardsController.isNotificationBlocked

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "web.web_client_api.seniority_awards.ISeniorityAwardsController"
}

**Additional Topics:** Entities and Components, Equipment and Consumables, Social Features and Communication

### web.web_client_api.seniority_awards.ISeniorityAwardsController.isNotificationClockOn

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "web.web_client_api.seniority_awards.ISeniorityAwardsController"
}

**Additional Topics:** Entities and Components, Equipment and Consumables, Social Features and Communication

### web.web_client_api.seniority_awards.ISeniorityAwardsController.isRewardReceived

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "web.web_client_api.seniority_awards.ISeniorityAwardsController"
}

**Additional Topics:** Entities and Components, Equipment and Consumables, Progression and Economy

### web.web_client_api.seniority_awards.ISeniorityAwardsController.isVehicleSelectionAvailable

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "web.web_client_api.seniority_awards.ISeniorityAwardsController"
}

**Additional Topics:** Entities and Components, Equipment and Consumables, Vehicles

### web.web_client_api.seniority_awards.ISeniorityAwardsController.isVehicleSelectionQuestCompleted

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, vehicleRewardId)

**Attributes and Metadata (JSON):**

{
  "owner_class": "web.web_client_api.seniority_awards.ISeniorityAwardsController"
}

**Additional Topics:** Entities and Components, Equipment and Consumables, Missions and Objectives, Vehicles

### web.web_client_api.seniority_awards.ISeniorityAwardsController.markRewardReceived

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "web.web_client_api.seniority_awards.ISeniorityAwardsController"
}

**Additional Topics:** Entities and Components, Equipment and Consumables, Progression and Economy

### web.web_client_api.seniority_awards.ISeniorityAwardsController.maxCategory

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "web.web_client_api.seniority_awards.ISeniorityAwardsController"
}

**Additional Topics:** Entities and Components, Equipment and Consumables

### web.web_client_api.seniority_awards.ISeniorityAwardsController.pendingReminderTimestamp

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "web.web_client_api.seniority_awards.ISeniorityAwardsController"
}

**Additional Topics:** Entities and Components, Equipment and Consumables

### web.web_client_api.seniority_awards.ISeniorityAwardsController.rewardCategory

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "web.web_client_api.seniority_awards.ISeniorityAwardsController"
}

**Additional Topics:** Entities and Components, Equipment and Consumables, Progression and Economy

### web.web_client_api.seniority_awards.ISeniorityAwardsController.showRewardHangarNotification

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "web.web_client_api.seniority_awards.ISeniorityAwardsController"
}

**Additional Topics:** Entities and Components, Equipment and Consumables, Hangar and Garage, Progression and Economy

### web.web_client_api.seniority_awards.ISeniorityAwardsController.testGroup

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "web.web_client_api.seniority_awards.ISeniorityAwardsController"
}

**Additional Topics:** Entities and Components, Equipment and Consumables

### web.web_client_api.seniority_awards.ISeniorityAwardsController.timeLeft

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "web.web_client_api.seniority_awards.ISeniorityAwardsController"
}

**Additional Topics:** Entities and Components, Equipment and Consumables

### web.web_client_api.seniority_awards.ISeniorityAwardsController.vehicleSelectionQuestPattern

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "web.web_client_api.seniority_awards.ISeniorityAwardsController"
}

**Additional Topics:** Entities and Components, Equipment and Consumables, Missions and Objectives, Vehicles

### web.web_client_api.seniority_awards.ISeniorityAwardsController.vehicleSelectionQuestPrefix

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "web.web_client_api.seniority_awards.ISeniorityAwardsController"
}

**Additional Topics:** Entities and Components, Equipment and Consumables, Missions and Objectives, Vehicles

### web.web_client_api.seniority_awards.ISeniorityAwardsController.vehicleSelectionToken

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "web.web_client_api.seniority_awards.ISeniorityAwardsController"
}

**Additional Topics:** Entities and Components, Equipment and Consumables, Vehicles

### web.web_client_api.seniority_awards.ISeniorityAwardsController.yearTier

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "web.web_client_api.seniority_awards.ISeniorityAwardsController"
}

**Additional Topics:** Entities and Components, Equipment and Consumables

### web.web_client_api.seniority_awards.ISeniorityAwardsController.yearsInGame

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "web.web_client_api.seniority_awards.ISeniorityAwardsController"
}

**Additional Topics:** Entities and Components, Equipment and Consumables

### web.web_client_api.seniority_awards.OpenSeniorityAwardsWebApi

- Type: class
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "attribute_count": 5, 
  "attribute_names": [
    "showSeniorityVehicleSelectionWindow"
  ], 
  "bases": [
    "__builtin__.object"
  ]
}

**Additional Topics:** Equipment and Consumables

### web.web_client_api.seniority_awards.OpenSeniorityAwardsWebApi.showSeniorityVehicleSelectionWindow

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (*args, **kwargs)

**Attributes and Metadata (JSON):**

{
  "owner_class": "web.web_client_api.seniority_awards.OpenSeniorityAwardsWebApi"
}

**Additional Topics:** Equipment and Consumables, User Interface, Vehicles

### web.web_client_api.seniority_awards.SeniorityAwardsWebApi

- Type: class
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "attribute_count": 8, 
  "attribute_names": [
    "_SeniorityAwardsWebApi__seniorityAwardsCtrl", 
    "getHandlers", 
    "isVehicleSelectionAvailable", 
    "w2c_name"
  ], 
  "bases": [
    "__builtin__.object"
  ]
}

**Additional Topics:** Equipment and Consumables

### web.web_client_api.seniority_awards.SeniorityAwardsWebApi.getHandlers

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (api)

**Attributes and Metadata (JSON):**

{
  "owner_class": "web.web_client_api.seniority_awards.SeniorityAwardsWebApi"
}

**Additional Topics:** Equipment and Consumables, Events and Handlers

### web.web_client_api.seniority_awards.SeniorityAwardsWebApi.isVehicleSelectionAvailable

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (*args, **kwargs)

**Attributes and Metadata (JSON):**

{
  "owner_class": "web.web_client_api.seniority_awards.SeniorityAwardsWebApi"
}

**Additional Topics:** Equipment and Consumables, Vehicles

### web.web_client_api.seniority_awards.W2CSchema

- Type: class
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "attribute_count": 6, 
  "attribute_names": [
    "_W2CSchemaMeta__methods", 
    "_W2CSchemaMeta__schema"
  ], 
  "bases": [
    "web.web_client_api.Schema"
  ]
}

**Additional Topics:** Equipment and Consumables

### web.web_client_api.seniority_awards.showSeniorityVehicleSelectionFlow

- Type: function
- Evidence Levels: CONFIRMED
- Signature: (*args, **kwargs)

**Attributes and Metadata (JSON):**

{
  "callable": true
}

**Additional Topics:** Equipment and Consumables, Vehicles

### web.web_client_api.seniority_awards.w2c

- Type: function
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "callable": true
}

**Additional Topics:** Equipment and Consumables

### web.web_client_api.seniority_awards.w2capi

- Type: function
- Evidence Levels: CONFIRMED
- Signature: (name=, key=, finiHandlerName=)

**Attributes and Metadata (JSON):**

{
  "callable": true
}

**Additional Topics:** Equipment and Consumables

## Relationships

- web.web_client_api.seniority_awards.OpenSeniorityAwardsWebApi - **INHERITS** -> __builtin__.object (Runtime class __bases__)
- web.web_client_api.seniority_awards.OpenSeniorityAwardsWebApi - **DECLARES_METHOD** -> web.web_client_api.seniority_awards.OpenSeniorityAwardsWebApi.showSeniorityVehicleSelectionWindow (Runtime class dictionary)
- web.web_client_api.seniority_awards.ISeniorityAwardsController - **INHERITS** -> skeletons.gui.game_control.IGameController (Runtime class __bases__)
- web.web_client_api.seniority_awards.ISeniorityAwardsController - **DECLARES_PROPERTY** -> web.web_client_api.seniority_awards.ISeniorityAwardsController.testGroup (Runtime property descriptor)
- web.web_client_api.seniority_awards.ISeniorityAwardsController - **DECLARES_PROPERTY** -> web.web_client_api.seniority_awards.ISeniorityAwardsController.isNotificationBlocked (Runtime property descriptor)
- web.web_client_api.seniority_awards.ISeniorityAwardsController - **DECLARES_METHOD** -> web.web_client_api.seniority_awards.ISeniorityAwardsController.claimReward (Runtime class dictionary)
- web.web_client_api.seniority_awards.ISeniorityAwardsController - **DECLARES_PROPERTY** -> web.web_client_api.seniority_awards.ISeniorityAwardsController.isEntryPointActive (Runtime property descriptor)
- web.web_client_api.seniority_awards.ISeniorityAwardsController - **DECLARES_METHOD** -> web.web_client_api.seniority_awards.ISeniorityAwardsController.getVehicleSelectionQuestReward (Runtime class dictionary)
- web.web_client_api.seniority_awards.ISeniorityAwardsController - **DECLARES_PROPERTY** -> web.web_client_api.seniority_awards.ISeniorityAwardsController.completedSeniorityAwardsQuests (Runtime property descriptor)
- web.web_client_api.seniority_awards.ISeniorityAwardsController - **DECLARES_PROPERTY** -> web.web_client_api.seniority_awards.ISeniorityAwardsController.claimVehicleRewardTokenPattern (Runtime property descriptor)
- web.web_client_api.seniority_awards.ISeniorityAwardsController - **DECLARES_PROPERTY** -> web.web_client_api.seniority_awards.ISeniorityAwardsController.yearsInGame (Runtime property descriptor)
- web.web_client_api.seniority_awards.ISeniorityAwardsController - **DECLARES_PROPERTY** -> web.web_client_api.seniority_awards.ISeniorityAwardsController.isEligibleToReward (Runtime property descriptor)
- web.web_client_api.seniority_awards.ISeniorityAwardsController - **DECLARES_PROPERTY** -> web.web_client_api.seniority_awards.ISeniorityAwardsController.pendingReminderTimestamp (Runtime property descriptor)
- web.web_client_api.seniority_awards.ISeniorityAwardsController - **DECLARES_PROPERTY** -> web.web_client_api.seniority_awards.ISeniorityAwardsController.vehicleSelectionQuestPrefix (Runtime property descriptor)
- web.web_client_api.seniority_awards.ISeniorityAwardsController - **DECLARES_PROPERTY** -> web.web_client_api.seniority_awards.ISeniorityAwardsController.vehicleSelectionQuestPattern (Runtime property descriptor)
- web.web_client_api.seniority_awards.ISeniorityAwardsController - **DECLARES_PROPERTY** -> web.web_client_api.seniority_awards.ISeniorityAwardsController.config (Runtime property descriptor)
- web.web_client_api.seniority_awards.ISeniorityAwardsController - **DECLARES_METHOD** -> web.web_client_api.seniority_awards.ISeniorityAwardsController.markRewardReceived (Runtime class dictionary)
- web.web_client_api.seniority_awards.ISeniorityAwardsController - **DECLARES_PROPERTY** -> web.web_client_api.seniority_awards.ISeniorityAwardsController.isNeedToShowRewardNotification (Runtime property descriptor)
- web.web_client_api.seniority_awards.ISeniorityAwardsController - **DECLARES_METHOD** -> web.web_client_api.seniority_awards.ISeniorityAwardsController.isVehicleSelectionQuestCompleted (Runtime class dictionary)
- web.web_client_api.seniority_awards.ISeniorityAwardsController - **DECLARES_PROPERTY** -> web.web_client_api.seniority_awards.ISeniorityAwardsController.timeLeft (Runtime property descriptor)
- web.web_client_api.seniority_awards.ISeniorityAwardsController - **DECLARES_PROPERTY** -> web.web_client_api.seniority_awards.ISeniorityAwardsController.isEntryPointEnabled (Runtime property descriptor)
- web.web_client_api.seniority_awards.ISeniorityAwardsController - **DECLARES_METHOD** -> web.web_client_api.seniority_awards.ISeniorityAwardsController.getAvailableVehicleSelectionRewards (Runtime class dictionary)
- web.web_client_api.seniority_awards.ISeniorityAwardsController - **DECLARES_METHOD** -> web.web_client_api.seniority_awards.ISeniorityAwardsController.getTestGroupForQuests (Runtime class dictionary)
- web.web_client_api.seniority_awards.ISeniorityAwardsController - **DECLARES_METHOD** -> web.web_client_api.seniority_awards.ISeniorityAwardsController.getSeniorityLevel (Runtime class dictionary)
- web.web_client_api.seniority_awards.ISeniorityAwardsController - **DECLARES_PROPERTY** -> web.web_client_api.seniority_awards.ISeniorityAwardsController.getVehiclesForSelectionCount (Runtime property descriptor)
- web.web_client_api.seniority_awards.ISeniorityAwardsController - **DECLARES_PROPERTY** -> web.web_client_api.seniority_awards.ISeniorityAwardsController.rewardCategory (Runtime property descriptor)
- web.web_client_api.seniority_awards.ISeniorityAwardsController - **DECLARES_PROPERTY** -> web.web_client_api.seniority_awards.ISeniorityAwardsController.maxCategory (Runtime property descriptor)
- web.web_client_api.seniority_awards.ISeniorityAwardsController - **DECLARES_PROPERTY** -> web.web_client_api.seniority_awards.ISeniorityAwardsController.isNotificationClockOn (Runtime property descriptor)
- web.web_client_api.seniority_awards.ISeniorityAwardsController - **DECLARES_METHOD** -> web.web_client_api.seniority_awards.ISeniorityAwardsController.getCategoryForQuests (Runtime class dictionary)
- web.web_client_api.seniority_awards.ISeniorityAwardsController - **DECLARES_METHOD** -> web.web_client_api.seniority_awards.ISeniorityAwardsController.getSACoin (Runtime class dictionary)
- web.web_client_api.seniority_awards.ISeniorityAwardsController - **DECLARES_PROPERTY** -> web.web_client_api.seniority_awards.ISeniorityAwardsController.isVehicleSelectionAvailable (Runtime property descriptor)
- web.web_client_api.seniority_awards.ISeniorityAwardsController - **DECLARES_PROPERTY** -> web.web_client_api.seniority_awards.ISeniorityAwardsController.vehicleSelectionToken (Runtime property descriptor)
- web.web_client_api.seniority_awards.ISeniorityAwardsController - **DECLARES_PROPERTY** -> web.web_client_api.seniority_awards.ISeniorityAwardsController.isNeedToShowNotificationBullet (Runtime property descriptor)
- web.web_client_api.seniority_awards.ISeniorityAwardsController - **DECLARES_PROPERTY** -> web.web_client_api.seniority_awards.ISeniorityAwardsController.isRewardReceived (Runtime property descriptor)
- web.web_client_api.seniority_awards.ISeniorityAwardsController - **DECLARES_PROPERTY** -> web.web_client_api.seniority_awards.ISeniorityAwardsController.showRewardHangarNotification (Runtime property descriptor)
- web.web_client_api.seniority_awards.ISeniorityAwardsController - **DECLARES_PROPERTY** -> web.web_client_api.seniority_awards.ISeniorityAwardsController.yearTier (Runtime property descriptor)
- web.web_client_api.seniority_awards.ISeniorityAwardsController - **DECLARES_PROPERTY** -> web.web_client_api.seniority_awards.ISeniorityAwardsController.isAvailable (Runtime property descriptor)
- web.web_client_api.seniority_awards.ISeniorityAwardsController - **DECLARES_METHOD** -> web.web_client_api.seniority_awards.ISeniorityAwardsController.getVehicleSelectionRewards (Runtime class dictionary)
- web.web_client_api.seniority_awards.W2CSchema - **INHERITS** -> web.web_client_api.Schema (Runtime class __bases__)
- web.web_client_api.seniority_awards - **IMPORTS** -> helpers.dependency (Runtime module namespace reference)
- web.web_client_api.seniority_awards.SeniorityAwardsWebApi - **INHERITS** -> __builtin__.object (Runtime class __bases__)
- web.web_client_api.seniority_awards.SeniorityAwardsWebApi - **DECLARES_METHOD** -> web.web_client_api.seniority_awards.SeniorityAwardsWebApi.getHandlers (Runtime class dictionary)
- web.web_client_api.seniority_awards.SeniorityAwardsWebApi - **DECLARES_METHOD** -> web.web_client_api.seniority_awards.SeniorityAwardsWebApi.isVehicleSelectionAvailable (Runtime class dictionary)