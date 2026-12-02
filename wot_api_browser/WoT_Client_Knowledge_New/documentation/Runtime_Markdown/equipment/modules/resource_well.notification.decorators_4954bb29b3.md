# resource_well.notification.decorators

- **Source:** REPL
- **Source Status:** CONFIRMED
- **Topic:** Equipment and Consumables
- **Identifier:** REPL://module/resource_well.notification.decorators
- **Objects:** 54
- **Updated:** 2026-12-02 11:22:39

## Objects

### resource_well.notification.decorators

- Type: module
- Evidence Levels: CONFIRMED

**Representation:**

resource_well/scripts/client/resource_well/notification/decorators.pyc

**Attributes and Metadata (JSON):**

{
  "attribute_count": 17, 
  "attribute_names": [
    "IResourceWellController", 
    "MessageDecorator", 
    "NOTIFICATION_BUTTON_STATE", 
    "NOTIFICATION_TYPE", 
    "NotificationGuiSettings", 
    "NotificationPriorityLevel", 
    "ResourceWellLockButtonDecorator", 
    "ResourceWellStartDecorator", 
    "absolute_import", 
    "dependency", 
    "g_settings"
  ]
}

**Additional Topics:** Python API and Object Model, Resources and Configuration, Social Features and Communication

### resource_well.notification.decorators.IResourceWellController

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

**Additional Topics:** Entities and Components, Python API and Object Model, Resources and Configuration, Social Features and Communication

### resource_well.notification.decorators.IResourceWellController.config

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "resource_well.notification.decorators.IResourceWellController"
}

**Additional Topics:** Resources and Configuration, Entities and Components, Python API and Object Model, Social Features and Communication

### resource_well.notification.decorators.IResourceWellController.getAvailableRewards

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "resource_well.notification.decorators.IResourceWellController"
}

**Additional Topics:** Entities and Components, Progression and Economy, Python API and Object Model, Resources and Configuration

### resource_well.notification.decorators.IResourceWellController.getBalance

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "resource_well.notification.decorators.IResourceWellController"
}

**Additional Topics:** Entities and Components, Python API and Object Model, Resources and Configuration, Social Features and Communication

### resource_well.notification.decorators.IResourceWellController.getCurrentPoints

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "resource_well.notification.decorators.IResourceWellController"
}

**Additional Topics:** Entities and Components, Python API and Object Model, Resources and Configuration, Social Features and Communication

### resource_well.notification.decorators.IResourceWellController.getCurrentRewardID

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "resource_well.notification.decorators.IResourceWellController"
}

**Additional Topics:** Entities and Components, Progression and Economy, Python API and Object Model, Resources and Configuration

### resource_well.notification.decorators.IResourceWellController.getPurchaseMode

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "resource_well.notification.decorators.IResourceWellController"
}

**Additional Topics:** Battle Modes and Scenarios, Entities and Components, Python API and Object Model, Resources and Configuration

### resource_well.notification.decorators.IResourceWellController.getReceivedRewardIDs

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "resource_well.notification.decorators.IResourceWellController"
}

**Additional Topics:** Entities and Components, Progression and Economy, Python API and Object Model, Resources and Configuration

### resource_well.notification.decorators.IResourceWellController.getRewardLeftCount

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, rewardID)

**Attributes and Metadata (JSON):**

{
  "owner_class": "resource_well.notification.decorators.IResourceWellController"
}

**Additional Topics:** Entities and Components, Progression and Economy, Python API and Object Model, Resources and Configuration

### resource_well.notification.decorators.IResourceWellController.getRewardLimit

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, rewardID)

**Attributes and Metadata (JSON):**

{
  "owner_class": "resource_well.notification.decorators.IResourceWellController"
}

**Additional Topics:** Entities and Components, Progression and Economy, Python API and Object Model, Resources and Configuration

### resource_well.notification.decorators.IResourceWellController.getRewardSequence

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, rewardID)

**Attributes and Metadata (JSON):**

{
  "owner_class": "resource_well.notification.decorators.IResourceWellController"
}

**Additional Topics:** Entities and Components, Progression and Economy, Python API and Object Model, Resources and Configuration

### resource_well.notification.decorators.IResourceWellController.getRewardStyleID

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, rewardID)

**Attributes and Metadata (JSON):**

{
  "owner_class": "resource_well.notification.decorators.IResourceWellController"
}

**Additional Topics:** Vehicle Customization, Entities and Components, Progression and Economy, Python API and Object Model

### resource_well.notification.decorators.IResourceWellController.getRewardVehicle

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, rewardID)

**Attributes and Metadata (JSON):**

{
  "owner_class": "resource_well.notification.decorators.IResourceWellController"
}

**Additional Topics:** Entities and Components, Progression and Economy, Python API and Object Model, Resources and Configuration

### resource_well.notification.decorators.IResourceWellController.isActive

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "resource_well.notification.decorators.IResourceWellController"
}

**Additional Topics:** Entities and Components, Python API and Object Model, Resources and Configuration, Social Features and Communication

### resource_well.notification.decorators.IResourceWellController.isEnabled

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "resource_well.notification.decorators.IResourceWellController"
}

**Additional Topics:** Entities and Components, Python API and Object Model, Resources and Configuration, Social Features and Communication

### resource_well.notification.decorators.IResourceWellController.isFinished

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "resource_well.notification.decorators.IResourceWellController"
}

**Additional Topics:** Entities and Components, Python API and Object Model, Resources and Configuration, Social Features and Communication

### resource_well.notification.decorators.IResourceWellController.isForbiddenAccount

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "resource_well.notification.decorators.IResourceWellController"
}

**Additional Topics:** Entities and Components, Python API and Object Model, Resources and Configuration, Social Features and Communication

### resource_well.notification.decorators.IResourceWellController.isNotStarted

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "resource_well.notification.decorators.IResourceWellController"
}

**Additional Topics:** Entities and Components, Python API and Object Model, Resources and Configuration, Social Features and Communication

### resource_well.notification.decorators.IResourceWellController.isParentRewardAvailable

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, rewardID)

**Attributes and Metadata (JSON):**

{
  "owner_class": "resource_well.notification.decorators.IResourceWellController"
}

**Additional Topics:** Entities and Components, Progression and Economy, Python API and Object Model, Resources and Configuration

### resource_well.notification.decorators.IResourceWellController.isPaused

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "resource_well.notification.decorators.IResourceWellController"
}

**Additional Topics:** Entities and Components, Python API and Object Model, Resources and Configuration, Social Features and Communication

### resource_well.notification.decorators.IResourceWellController.isRewardAvailable

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, rewardID)

**Attributes and Metadata (JSON):**

{
  "owner_class": "resource_well.notification.decorators.IResourceWellController"
}

**Additional Topics:** Entities and Components, Progression and Economy, Python API and Object Model, Resources and Configuration

### resource_well.notification.decorators.IResourceWellController.isRewardCountAvailable

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, rewardID)

**Attributes and Metadata (JSON):**

{
  "owner_class": "resource_well.notification.decorators.IResourceWellController"
}

**Additional Topics:** Entities and Components, Progression and Economy, Python API and Object Model, Resources and Configuration

### resource_well.notification.decorators.IResourceWellController.isRewardReceived

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, rewardID)

**Attributes and Metadata (JSON):**

{
  "owner_class": "resource_well.notification.decorators.IResourceWellController"
}

**Additional Topics:** Entities and Components, Progression and Economy, Python API and Object Model, Resources and Configuration

### resource_well.notification.decorators.IResourceWellController.isRewardVehicle

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, vehicleCD)

**Attributes and Metadata (JSON):**

{
  "owner_class": "resource_well.notification.decorators.IResourceWellController"
}

**Additional Topics:** Entities and Components, Progression and Economy, Python API and Object Model, Resources and Configuration

### resource_well.notification.decorators.IResourceWellController.isRewardsOver

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "resource_well.notification.decorators.IResourceWellController"
}

**Additional Topics:** Entities and Components, Progression and Economy, Python API and Object Model, Resources and Configuration

### resource_well.notification.decorators.IResourceWellController.isSeasonNumberDefault

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "resource_well.notification.decorators.IResourceWellController"
}

**Additional Topics:** Entities and Components, Python API and Object Model, Resources and Configuration, Social Features and Communication

### resource_well.notification.decorators.IResourceWellController.isStarted

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "resource_well.notification.decorators.IResourceWellController"
}

**Additional Topics:** Entities and Components, Python API and Object Model, Resources and Configuration, Social Features and Communication

### resource_well.notification.decorators.IResourceWellController.startNumberRequesters

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "resource_well.notification.decorators.IResourceWellController"
}

**Additional Topics:** Client-Server Communication, Entities and Components, Missions and Objectives, Python API and Object Model

### resource_well.notification.decorators.IResourceWellController.stopNumberRequesters

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "resource_well.notification.decorators.IResourceWellController"
}

**Additional Topics:** Client-Server Communication, Entities and Components, Missions and Objectives, Python API and Object Model

### resource_well.notification.decorators.MessageDecorator

- Type: class
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "attribute_count": 11, 
  "attribute_names": [
    "_make", 
    "getGroup", 
    "getOrder", 
    "getSavedData", 
    "getType", 
    "update"
  ], 
  "bases": [
    "notification.decorators._NotificationDecorator"
  ]
}

**Additional Topics:** Python API and Object Model, Resources and Configuration, Social Features and Communication

### resource_well.notification.decorators.MessageDecorator._make

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "resource_well.notification.decorators.MessageDecorator"
}

**Additional Topics:** Python API and Object Model, Resources and Configuration, Social Features and Communication

### resource_well.notification.decorators.MessageDecorator.getGroup

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "resource_well.notification.decorators.MessageDecorator"
}

**Additional Topics:** Python API and Object Model, Resources and Configuration, Social Features and Communication

### resource_well.notification.decorators.MessageDecorator.getOrder

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "resource_well.notification.decorators.MessageDecorator"
}

**Additional Topics:** Python API and Object Model, Resources and Configuration, Social Features and Communication

### resource_well.notification.decorators.MessageDecorator.getSavedData

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "resource_well.notification.decorators.MessageDecorator"
}

**Additional Topics:** Python API and Object Model, Resources and Configuration, Social Features and Communication

### resource_well.notification.decorators.MessageDecorator.getType

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "resource_well.notification.decorators.MessageDecorator"
}

**Additional Topics:** Python API and Object Model, Resources and Configuration, Social Features and Communication

### resource_well.notification.decorators.MessageDecorator.update

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, entity)

**Attributes and Metadata (JSON):**

{
  "owner_class": "resource_well.notification.decorators.MessageDecorator"
}

**Additional Topics:** Python API and Object Model, Resources and Configuration, Social Features and Communication

### resource_well.notification.decorators.NOTIFICATION_BUTTON_STATE

- Type: class
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "attribute_count": 8, 
  "attribute_names": [
    "DEFAULT", 
    "ENABLED", 
    "HIDDEN", 
    "VISIBLE"
  ], 
  "bases": [
    "__builtin__.object"
  ]
}

**Additional Topics:** Python API and Object Model, Resources and Configuration, Social Features and Communication

### resource_well.notification.decorators.NOTIFICATION_TYPE

- Type: class
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "attribute_count": 48, 
  "attribute_names": [
    "ADVENT_CALENDAR_DOORS_AVAILABLE", 
    "AUCTION_STAGE_FINISH", 
    "AUCTION_STAGE_START", 
    "BATTLE_MATTERS_TASK_REMINDER", 
    "BATTLE_PASS_SWITCH_CHAPTER_REMINDER", 
    "CHALLENGES_REMINDER", 
    "CHALLENGES_START", 
    "CLAN_APP", 
    "CLAN_APPS", 
    "CLAN_APP_ACTION", 
    "CLAN_INVITE", 
    "CLAN_INVITES", 
    "CLAN_INVITE_ACTION", 
    "COLLECTIONS_ENTRY", 
    "COLLECTIONS_RENEW", 
    "COMP7_OFFER_TOKENS", 
    "EMAIL_CONFIRMATION_REMINDER", 
    "EXCHANGE_RATE_GOLD_DISCOUNT", 
    "EXCHANGE_RATE_XP_DISCOUNT", 
    "FREE_XP_VEHICLE_OBTAINED", 
    "FRIENDSHIP_RQ", 
    "HO_FRIEND_RESOURCE_COLLECTING_AVAILABLE", 
    "HO_FRIEND_RESOURCE_REMINDER", 
    "HO_MARKETPLACE_AVAILABLE", 
    "HO_NO_FRIENDS_REMINDER", 
    "HO_RESOURCE_REMINDER", 
    "HO_SACK_OWNER_REMINDER", 
    "INVITE", 
    "MESSAGE", 
    "MISSING_EVENTS", 
    "OPEN_BUNDLE_ENTRY", 
    "OTG_REWARD_AVAILABLE", 
    "PRESTIGE_FIRST_ENTRY", 
    "PROGRESSIVE_REWARD", 
    "RANGE", 
    "RECRUIT_REMINDER", 
    "RESOURCE_WELL_START", 
    "SENIORITY_AWARDS_QUEST", 
    "SENIORITY_AWARDS_TOKENS", 
    "SENIORITY_AWARDS_VEHICLE_SELECTION", 
    "UNDEFINED", 
    "VEH_SKILL_TREE_PERK_AVAILABLE", 
    "WGNC_POP_UP", 
    "WINBACK_SELECTABLE_REWARD_AVAILABLE"
  ], 
  "bases": [
    "__builtin__.object"
  ]
}

**Additional Topics:** Python API and Object Model, Resources and Configuration, Social Features and Communication

### resource_well.notification.decorators.NotificationGuiSettings

- Type: class
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "attribute_count": 20, 
  "attribute_names": [
    "_NotificationGuiSettings__customEvent", 
    "_NotificationGuiSettings__validate", 
    "auxData", 
    "decorator", 
    "getCustomEvent", 
    "groupID", 
    "isAlert", 
    "isNotify", 
    "lifeTime", 
    "messageSubtype", 
    "messageType", 
    "onlyNCList", 
    "onlyPopUp", 
    "priorityLevel", 
    "setCustomEvent", 
    "showAt"
  ], 
  "bases": [
    "__builtin__.object"
  ]
}

**Additional Topics:** Resources and Configuration, Python API and Object Model, Social Features and Communication, XML and Game Configuration

### resource_well.notification.decorators.NotificationGuiSettings._NotificationGuiSettings__validate

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "resource_well.notification.decorators.NotificationGuiSettings"
}

**Additional Topics:** Resources and Configuration, Python API and Object Model, Security and Validation, Social Features and Communication

### resource_well.notification.decorators.NotificationGuiSettings.getCustomEvent

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "resource_well.notification.decorators.NotificationGuiSettings"
}

**Additional Topics:** Resources and Configuration, Events and Handlers, Python API and Object Model, Social Features and Communication

### resource_well.notification.decorators.NotificationGuiSettings.setCustomEvent

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "resource_well.notification.decorators.NotificationGuiSettings"
}

**Additional Topics:** Resources and Configuration, Events and Handlers, Python API and Object Model, Social Features and Communication

### resource_well.notification.decorators.NotificationPriorityLevel

- Type: class
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "attribute_count": 10, 
  "attribute_names": [
    "HIGH", 
    "LOW", 
    "MEDIUM", 
    "NC_MAPPING", 
    "RANGE", 
    "convertFromNC"
  ], 
  "bases": [
    "__builtin__.object"
  ]
}

**Additional Topics:** Python API and Object Model, Resources and Configuration, Social Features and Communication

### resource_well.notification.decorators.NotificationPriorityLevel.convertFromNC

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (cls, priority)

**Attributes and Metadata (JSON):**

{
  "owner_class": "resource_well.notification.decorators.NotificationPriorityLevel"
}

**Additional Topics:** Python API and Object Model, Resources and Configuration, Social Features and Communication

### resource_well.notification.decorators.ResourceWellLockButtonDecorator

- Type: class
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "attribute_count": 8, 
  "attribute_names": [
    "_ResourceWellLockButtonDecorator__resourceWell", 
    "_ResourceWellLockButtonDecorator__update", 
    "_ResourceWellLockButtonDecorator__updateEntityButtons", 
    "_make", 
    "clear"
  ], 
  "bases": [
    "notification.decorators.MessageDecorator"
  ]
}

**Additional Topics:** Python API and Object Model, Resources and Configuration, Social Features and Communication

### resource_well.notification.decorators.ResourceWellLockButtonDecorator._ResourceWellLockButtonDecorator__update

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, *_)

**Attributes and Metadata (JSON):**

{
  "owner_class": "resource_well.notification.decorators.ResourceWellLockButtonDecorator"
}

**Additional Topics:** Python API and Object Model, Resources and Configuration, Social Features and Communication

### resource_well.notification.decorators.ResourceWellLockButtonDecorator._ResourceWellLockButtonDecorator__updateEntityButtons

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "resource_well.notification.decorators.ResourceWellLockButtonDecorator"
}

**Additional Topics:** BigWorld Engine, Entities and Components, Python API and Object Model, Resources and Configuration

### resource_well.notification.decorators.ResourceWellLockButtonDecorator._make

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "resource_well.notification.decorators.ResourceWellLockButtonDecorator"
}

**Additional Topics:** Python API and Object Model, Resources and Configuration, Social Features and Communication

### resource_well.notification.decorators.ResourceWellLockButtonDecorator.clear

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "resource_well.notification.decorators.ResourceWellLockButtonDecorator"
}

**Additional Topics:** Python API and Object Model, Resources and Configuration, Social Features and Communication

### resource_well.notification.decorators.ResourceWellStartDecorator

- Type: class
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "attribute_count": 6, 
  "attribute_names": [
    "_ResourceWellStartDecorator__makeEntity", 
    "_ResourceWellStartDecorator__makeSettings", 
    "getType"
  ], 
  "bases": [
    "resource_well.notification.decorators.ResourceWellLockButtonDecorator"
  ]
}

**Additional Topics:** Python API and Object Model, Resources and Configuration, Social Features and Communication

### resource_well.notification.decorators.ResourceWellStartDecorator._ResourceWellStartDecorator__makeEntity

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, message)

**Attributes and Metadata (JSON):**

{
  "owner_class": "resource_well.notification.decorators.ResourceWellStartDecorator"
}

**Additional Topics:** BigWorld Engine, Entities and Components, Python API and Object Model, Resources and Configuration

### resource_well.notification.decorators.ResourceWellStartDecorator._ResourceWellStartDecorator__makeSettings

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "resource_well.notification.decorators.ResourceWellStartDecorator"
}

**Additional Topics:** Resources and Configuration, Python API and Object Model, Social Features and Communication, XML and Game Configuration

### resource_well.notification.decorators.ResourceWellStartDecorator.getType

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "resource_well.notification.decorators.ResourceWellStartDecorator"
}

**Additional Topics:** Python API and Object Model, Resources and Configuration, Social Features and Communication

## Relationships

- resource_well.notification.decorators.ResourceWellLockButtonDecorator - **INHERITS** -> notification.decorators.MessageDecorator (Runtime class __bases__)
- resource_well.notification.decorators.ResourceWellLockButtonDecorator - **DECLARES_METHOD** -> resource_well.notification.decorators.ResourceWellLockButtonDecorator._make (Runtime class dictionary)
- resource_well.notification.decorators.ResourceWellLockButtonDecorator - **DECLARES_METHOD** -> resource_well.notification.decorators.ResourceWellLockButtonDecorator._ResourceWellLockButtonDecorator__updateEntityButtons (Runtime class dictionary)
- resource_well.notification.decorators.ResourceWellLockButtonDecorator - **DECLARES_METHOD** -> resource_well.notification.decorators.ResourceWellLockButtonDecorator._ResourceWellLockButtonDecorator__update (Runtime class dictionary)
- resource_well.notification.decorators.ResourceWellLockButtonDecorator - **DECLARES_METHOD** -> resource_well.notification.decorators.ResourceWellLockButtonDecorator.clear (Runtime class dictionary)
- resource_well.notification.decorators.ResourceWellStartDecorator - **INHERITS** -> resource_well.notification.decorators.ResourceWellLockButtonDecorator (Runtime class __bases__)
- resource_well.notification.decorators.ResourceWellStartDecorator - **DECLARES_METHOD** -> resource_well.notification.decorators.ResourceWellStartDecorator._ResourceWellStartDecorator__makeEntity (Runtime class dictionary)
- resource_well.notification.decorators.ResourceWellStartDecorator - **DECLARES_METHOD** -> resource_well.notification.decorators.ResourceWellStartDecorator._ResourceWellStartDecorator__makeSettings (Runtime class dictionary)
- resource_well.notification.decorators.ResourceWellStartDecorator - **DECLARES_METHOD** -> resource_well.notification.decorators.ResourceWellStartDecorator.getType (Runtime class dictionary)
- resource_well.notification.decorators - **IMPORTS** -> helpers.dependency (Runtime module namespace reference)
- resource_well.notification.decorators.NotificationGuiSettings - **INHERITS** -> __builtin__.object (Runtime class __bases__)
- resource_well.notification.decorators.NotificationGuiSettings - **DECLARES_METHOD** -> resource_well.notification.decorators.NotificationGuiSettings.setCustomEvent (Runtime class dictionary)
- resource_well.notification.decorators.NotificationGuiSettings - **DECLARES_METHOD** -> resource_well.notification.decorators.NotificationGuiSettings.getCustomEvent (Runtime class dictionary)
- resource_well.notification.decorators.NotificationGuiSettings - **DECLARES_METHOD** -> resource_well.notification.decorators.NotificationGuiSettings._NotificationGuiSettings__validate (Runtime class dictionary)
- resource_well.notification.decorators.NotificationPriorityLevel - **INHERITS** -> __builtin__.object (Runtime class __bases__)
- resource_well.notification.decorators.NotificationPriorityLevel - **DECLARES_METHOD** -> resource_well.notification.decorators.NotificationPriorityLevel.convertFromNC (Runtime class dictionary)
- resource_well.notification.decorators.IResourceWellController - **INHERITS** -> skeletons.gui.game_control.IGameController (Runtime class __bases__)
- resource_well.notification.decorators.IResourceWellController - **DECLARES_METHOD** -> resource_well.notification.decorators.IResourceWellController.getRewardStyleID (Runtime class dictionary)
- resource_well.notification.decorators.IResourceWellController - **DECLARES_METHOD** -> resource_well.notification.decorators.IResourceWellController.isNotStarted (Runtime class dictionary)
- resource_well.notification.decorators.IResourceWellController - **DECLARES_METHOD** -> resource_well.notification.decorators.IResourceWellController.startNumberRequesters (Runtime class dictionary)
- resource_well.notification.decorators.IResourceWellController - **DECLARES_METHOD** -> resource_well.notification.decorators.IResourceWellController.getPurchaseMode (Runtime class dictionary)
- resource_well.notification.decorators.IResourceWellController - **DECLARES_METHOD** -> resource_well.notification.decorators.IResourceWellController.getRewardLeftCount (Runtime class dictionary)
- resource_well.notification.decorators.IResourceWellController - **DECLARES_METHOD** -> resource_well.notification.decorators.IResourceWellController.getRewardVehicle (Runtime class dictionary)
- resource_well.notification.decorators.IResourceWellController - **DECLARES_METHOD** -> resource_well.notification.decorators.IResourceWellController.getCurrentPoints (Runtime class dictionary)
- resource_well.notification.decorators.IResourceWellController - **DECLARES_METHOD** -> resource_well.notification.decorators.IResourceWellController.isEnabled (Runtime class dictionary)
- resource_well.notification.decorators.IResourceWellController - **DECLARES_METHOD** -> resource_well.notification.decorators.IResourceWellController.isStarted (Runtime class dictionary)
- resource_well.notification.decorators.IResourceWellController - **DECLARES_METHOD** -> resource_well.notification.decorators.IResourceWellController.getAvailableRewards (Runtime class dictionary)
- resource_well.notification.decorators.IResourceWellController - **DECLARES_METHOD** -> resource_well.notification.decorators.IResourceWellController.isRewardAvailable (Runtime class dictionary)
- resource_well.notification.decorators.IResourceWellController - **DECLARES_PROPERTY** -> resource_well.notification.decorators.IResourceWellController.config (Runtime property descriptor)
- resource_well.notification.decorators.IResourceWellController - **DECLARES_METHOD** -> resource_well.notification.decorators.IResourceWellController.stopNumberRequesters (Runtime class dictionary)
- resource_well.notification.decorators.IResourceWellController - **DECLARES_METHOD** -> resource_well.notification.decorators.IResourceWellController.isFinished (Runtime class dictionary)
- resource_well.notification.decorators.IResourceWellController - **DECLARES_METHOD** -> resource_well.notification.decorators.IResourceWellController.getRewardLimit (Runtime class dictionary)
- resource_well.notification.decorators.IResourceWellController - **DECLARES_METHOD** -> resource_well.notification.decorators.IResourceWellController.isParentRewardAvailable (Runtime class dictionary)
- resource_well.notification.decorators.IResourceWellController - **DECLARES_METHOD** -> resource_well.notification.decorators.IResourceWellController.isRewardsOver (Runtime class dictionary)
- resource_well.notification.decorators.IResourceWellController - **DECLARES_METHOD** -> resource_well.notification.decorators.IResourceWellController.isForbiddenAccount (Runtime class dictionary)
- resource_well.notification.decorators.IResourceWellController - **DECLARES_METHOD** -> resource_well.notification.decorators.IResourceWellController.getBalance (Runtime class dictionary)
- resource_well.notification.decorators.IResourceWellController - **DECLARES_METHOD** -> resource_well.notification.decorators.IResourceWellController.isRewardVehicle (Runtime class dictionary)
- resource_well.notification.decorators.IResourceWellController - **DECLARES_METHOD** -> resource_well.notification.decorators.IResourceWellController.isActive (Runtime class dictionary)
- resource_well.notification.decorators.IResourceWellController - **DECLARES_METHOD** -> resource_well.notification.decorators.IResourceWellController.getRewardSequence (Runtime class dictionary)
- resource_well.notification.decorators.IResourceWellController - **DECLARES_METHOD** -> resource_well.notification.decorators.IResourceWellController.getReceivedRewardIDs (Runtime class dictionary)
- resource_well.notification.decorators.IResourceWellController - **DECLARES_METHOD** -> resource_well.notification.decorators.IResourceWellController.getCurrentRewardID (Runtime class dictionary)
- resource_well.notification.decorators.IResourceWellController - **DECLARES_METHOD** -> resource_well.notification.decorators.IResourceWellController.isRewardReceived (Runtime class dictionary)
- resource_well.notification.decorators.IResourceWellController - **DECLARES_METHOD** -> resource_well.notification.decorators.IResourceWellController.isPaused (Runtime class dictionary)
- resource_well.notification.decorators.IResourceWellController - **DECLARES_METHOD** -> resource_well.notification.decorators.IResourceWellController.isRewardCountAvailable (Runtime class dictionary)
- resource_well.notification.decorators.IResourceWellController - **DECLARES_METHOD** -> resource_well.notification.decorators.IResourceWellController.isSeasonNumberDefault (Runtime class dictionary)
- resource_well.notification.decorators.MessageDecorator - **INHERITS** -> notification.decorators._NotificationDecorator (Runtime class __bases__)
- resource_well.notification.decorators.MessageDecorator - **DECLARES_METHOD** -> resource_well.notification.decorators.MessageDecorator._make (Runtime class dictionary)
- resource_well.notification.decorators.MessageDecorator - **DECLARES_METHOD** -> resource_well.notification.decorators.MessageDecorator.getSavedData (Runtime class dictionary)
- resource_well.notification.decorators.MessageDecorator - **DECLARES_METHOD** -> resource_well.notification.decorators.MessageDecorator.getType (Runtime class dictionary)
- resource_well.notification.decorators.MessageDecorator - **DECLARES_METHOD** -> resource_well.notification.decorators.MessageDecorator.update (Runtime class dictionary)
- resource_well.notification.decorators.MessageDecorator - **DECLARES_METHOD** -> resource_well.notification.decorators.MessageDecorator.getOrder (Runtime class dictionary)
- resource_well.notification.decorators.MessageDecorator - **DECLARES_METHOD** -> resource_well.notification.decorators.MessageDecorator.getGroup (Runtime class dictionary)
- resource_well.notification.decorators.NOTIFICATION_TYPE - **INHERITS** -> __builtin__.object (Runtime class __bases__)
- resource_well.notification.decorators.NOTIFICATION_BUTTON_STATE - **INHERITS** -> __builtin__.object (Runtime class __bases__)