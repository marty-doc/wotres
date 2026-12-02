# one_time_gift.notification.listeners

- **Source:** REPL
- **Source Status:** CONFIRMED
- **Topic:** Equipment and Consumables
- **Identifier:** REPL://module/one_time_gift.notification.listeners
- **Objects:** 84
- **Updated:** 2026-12-02 11:22:16

## Objects

### one_time_gift.notification.listeners

- Type: module
- Evidence Levels: CONFIRMED

**Representation:**

one_time_gift/scripts/client/one_time_gift/notification/listeners.pyc

**Attributes and Metadata (JSON):**

{
  "attribute_count": 22, 
  "attribute_names": [
    "BaseReminderListener", 
    "IItemsCache", 
    "IOneTimeGiftController", 
    "NOTIFICATION_TYPE", 
    "NotificationData", 
    "NotificationPriorityLevel", 
    "OTG_REWARD_AVAILABLE_NOTIFICATION", 
    "RewardAvailableDecorator", 
    "RewardAvailableListener", 
    "SENIORITY_AWARDS_RECEIVED_TOKEN", 
    "absolute_import", 
    "areNotificationsLockedByOTG", 
    "dependency", 
    "getCache", 
    "time_utils", 
    "uuid"
  ]
}

**Additional Topics:** Events and Handlers, Social Features and Communication

### one_time_gift.notification.listeners.BaseReminderListener

- Type: class
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "attribute_count": 11, 
  "attribute_names": [
    "_cmpNotifications", 
    "_createDecorator", 
    "_createNotificationData", 
    "_getNotificationId", 
    "_getNotificationType", 
    "_notify", 
    "_notifyOrRemove", 
    "_removeNotification"
  ], 
  "bases": [
    "notification.listeners._NotificationListener"
  ]
}

**Additional Topics:** Events and Handlers, Social Features and Communication

### one_time_gift.notification.listeners.BaseReminderListener._cmpNotifications

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, new, prev)

**Attributes and Metadata (JSON):**

{
  "owner_class": "one_time_gift.notification.listeners.BaseReminderListener"
}

**Additional Topics:** Events and Handlers, Social Features and Communication

### one_time_gift.notification.listeners.BaseReminderListener._createDecorator

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, data)

**Attributes and Metadata (JSON):**

{
  "owner_class": "one_time_gift.notification.listeners.BaseReminderListener"
}

**Additional Topics:** Events and Handlers, Python API and Object Model, Social Features and Communication

### one_time_gift.notification.listeners.BaseReminderListener._createNotificationData

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, **ctx)

**Attributes and Metadata (JSON):**

{
  "owner_class": "one_time_gift.notification.listeners.BaseReminderListener"
}

**Additional Topics:** Events and Handlers, Social Features and Communication

### one_time_gift.notification.listeners.BaseReminderListener._getNotificationId

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "one_time_gift.notification.listeners.BaseReminderListener"
}

**Additional Topics:** Events and Handlers, Social Features and Communication

### one_time_gift.notification.listeners.BaseReminderListener._getNotificationType

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "one_time_gift.notification.listeners.BaseReminderListener"
}

**Additional Topics:** Events and Handlers, Social Features and Communication

### one_time_gift.notification.listeners.BaseReminderListener._notify

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "one_time_gift.notification.listeners.BaseReminderListener"
}

**Additional Topics:** Events and Handlers, Social Features and Communication

### one_time_gift.notification.listeners.BaseReminderListener._notifyOrRemove

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "one_time_gift.notification.listeners.BaseReminderListener"
}

**Additional Topics:** Events and Handlers, Social Features and Communication

### one_time_gift.notification.listeners.BaseReminderListener._removeNotification

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "one_time_gift.notification.listeners.BaseReminderListener"
}

**Additional Topics:** Events and Handlers, Social Features and Communication

### one_time_gift.notification.listeners.IItemsCache

- Type: class
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "attribute_count": 12, 
  "attribute_names": [
    "compatVehiclesCache", 
    "fini", 
    "init", 
    "items", 
    "onDisconnected", 
    "onPMSyncCompleted", 
    "onSyncCompleted", 
    "onSyncStarted", 
    "update", 
    "waitForSync"
  ], 
  "bases": [
    "skeletons.gui.shared.utils.requesters.IRequester"
  ]
}

**Additional Topics:** Events and Handlers, Social Features and Communication

### one_time_gift.notification.listeners.IItemsCache.compatVehiclesCache

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "one_time_gift.notification.listeners.IItemsCache"
}

**Additional Topics:** Events and Handlers, Social Features and Communication, Vehicles

### one_time_gift.notification.listeners.IItemsCache.fini

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "one_time_gift.notification.listeners.IItemsCache"
}

**Additional Topics:** Events and Handlers, Social Features and Communication

### one_time_gift.notification.listeners.IItemsCache.init

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "one_time_gift.notification.listeners.IItemsCache"
}

**Additional Topics:** Events and Handlers, Social Features and Communication

### one_time_gift.notification.listeners.IItemsCache.items

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "one_time_gift.notification.listeners.IItemsCache"
}

**Additional Topics:** Events and Handlers, Social Features and Communication

### one_time_gift.notification.listeners.IItemsCache.onDisconnected

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "one_time_gift.notification.listeners.IItemsCache"
}

**Additional Topics:** Events and Handlers, Social Features and Communication

### one_time_gift.notification.listeners.IItemsCache.update

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "one_time_gift.notification.listeners.IItemsCache"
}

**Additional Topics:** Events and Handlers, Social Features and Communication

### one_time_gift.notification.listeners.IItemsCache.waitForSync

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "one_time_gift.notification.listeners.IItemsCache"
}

**Additional Topics:** Client-Server Communication, Events and Handlers, Social Features and Communication

### one_time_gift.notification.listeners.IOneTimeGiftController

- Type: class
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "attribute_count": 40, 
  "attribute_names": [
    "canReceiveBaseOTGRewards", 
    "canReceiveWDRRewards", 
    "enterOTGStateMachine", 
    "getAvailabilityError", 
    "getBranchById", 
    "getBranchesSortedForNation", 
    "getConfig", 
    "getEndTime", 
    "getHoStartTime", 
    "getNotificationReminderTimerStart", 
    "getNotificationTriggerStart", 
    "getRemindBattlesAmount", 
    "getStartTime", 
    "getWDRShopCoins", 
    "introShown", 
    "isActive", 
    "isAdditionalRewardReceived", 
    "isBattlesReminderPending", 
    "isBranchListPurchased", 
    "isCollectorsCompensationReceived", 
    "isEnabled", 
    "isEntryPointActive", 
    "isEntryPointEnabled", 
    "isFullListBranchReceived", 
    "isLoginPopupHandled", 
    "isNewbieBranchReceived", 
    "isPlayerNewbie", 
    "isSimplifiedOtg", 
    "isWDRBranchCompensationReceived", 
    "isWDRBranchReceived", 
    "onBattleResultsCountIncrease", 
    "onEntryPointClicked", 
    "onEntryPointUpdated", 
    "onPlayerOTGStatusChanged", 
    "onRewardNotificationUpdate", 
    "onSettingsChanged", 
    "onShowInfoClicked", 
    "onViewError"
  ], 
  "bases": [
    "skeletons.gui.game_control.IGameController"
  ]
}

**Additional Topics:** Entities and Components, Events and Handlers, Social Features and Communication

### one_time_gift.notification.listeners.IOneTimeGiftController.canReceiveBaseOTGRewards

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "one_time_gift.notification.listeners.IOneTimeGiftController"
}

**Additional Topics:** Entities and Components, Events and Handlers, Progression and Economy, Social Features and Communication

### one_time_gift.notification.listeners.IOneTimeGiftController.canReceiveWDRRewards

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "one_time_gift.notification.listeners.IOneTimeGiftController"
}

**Additional Topics:** Entities and Components, Events and Handlers, Progression and Economy, Social Features and Communication

### one_time_gift.notification.listeners.IOneTimeGiftController.enterOTGStateMachine

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "one_time_gift.notification.listeners.IOneTimeGiftController"
}

**Additional Topics:** Entities and Components, Events and Handlers, Social Features and Communication

### one_time_gift.notification.listeners.IOneTimeGiftController.getAvailabilityError

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "one_time_gift.notification.listeners.IOneTimeGiftController"
}

**Additional Topics:** Entities and Components, Events and Handlers, Social Features and Communication

### one_time_gift.notification.listeners.IOneTimeGiftController.getBranchById

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, branchId, fromList)

**Attributes and Metadata (JSON):**

{
  "owner_class": "one_time_gift.notification.listeners.IOneTimeGiftController"
}

**Additional Topics:** Entities and Components, Events and Handlers, Social Features and Communication

### one_time_gift.notification.listeners.IOneTimeGiftController.getBranchesSortedForNation

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, fromList)

**Attributes and Metadata (JSON):**

{
  "owner_class": "one_time_gift.notification.listeners.IOneTimeGiftController"
}

**Additional Topics:** Entities and Components, Events and Handlers, Social Features and Communication

### one_time_gift.notification.listeners.IOneTimeGiftController.getConfig

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "one_time_gift.notification.listeners.IOneTimeGiftController"
}

**Additional Topics:** Entities and Components, Events and Handlers, Resources and Configuration, Social Features and Communication

### one_time_gift.notification.listeners.IOneTimeGiftController.getEndTime

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "one_time_gift.notification.listeners.IOneTimeGiftController"
}

**Additional Topics:** Entities and Components, Events and Handlers, Social Features and Communication

### one_time_gift.notification.listeners.IOneTimeGiftController.getHoStartTime

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "one_time_gift.notification.listeners.IOneTimeGiftController"
}

**Additional Topics:** Entities and Components, Events and Handlers, Social Features and Communication

### one_time_gift.notification.listeners.IOneTimeGiftController.getNotificationReminderTimerStart

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "one_time_gift.notification.listeners.IOneTimeGiftController"
}

**Additional Topics:** Entities and Components, Events and Handlers, Social Features and Communication, Timers and Scheduling

### one_time_gift.notification.listeners.IOneTimeGiftController.getNotificationTriggerStart

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "one_time_gift.notification.listeners.IOneTimeGiftController"
}

**Additional Topics:** Entities and Components, Events and Handlers, Social Features and Communication

### one_time_gift.notification.listeners.IOneTimeGiftController.getRemindBattlesAmount

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "one_time_gift.notification.listeners.IOneTimeGiftController"
}

**Additional Topics:** Battle Logic, Entities and Components, Events and Handlers, Social Features and Communication

### one_time_gift.notification.listeners.IOneTimeGiftController.getStartTime

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "one_time_gift.notification.listeners.IOneTimeGiftController"
}

**Additional Topics:** Entities and Components, Events and Handlers, Social Features and Communication

### one_time_gift.notification.listeners.IOneTimeGiftController.getWDRShopCoins

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "one_time_gift.notification.listeners.IOneTimeGiftController"
}

**Additional Topics:** Entities and Components, Events and Handlers, Social Features and Communication, Store and Purchases

### one_time_gift.notification.listeners.IOneTimeGiftController.introShown

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": true, 
  "owner_class": "one_time_gift.notification.listeners.IOneTimeGiftController"
}

**Additional Topics:** Entities and Components, Events and Handlers, Social Features and Communication

### one_time_gift.notification.listeners.IOneTimeGiftController.isActive

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "one_time_gift.notification.listeners.IOneTimeGiftController"
}

**Additional Topics:** Entities and Components, Events and Handlers, Social Features and Communication

### one_time_gift.notification.listeners.IOneTimeGiftController.isAdditionalRewardReceived

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "one_time_gift.notification.listeners.IOneTimeGiftController"
}

**Additional Topics:** Entities and Components, Events and Handlers, Progression and Economy, Social Features and Communication

### one_time_gift.notification.listeners.IOneTimeGiftController.isBattlesReminderPending

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": true, 
  "owner_class": "one_time_gift.notification.listeners.IOneTimeGiftController"
}

**Additional Topics:** Battle Logic, Entities and Components, Events and Handlers, Social Features and Communication

### one_time_gift.notification.listeners.IOneTimeGiftController.isBranchListPurchased

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, branchListType)

**Attributes and Metadata (JSON):**

{
  "owner_class": "one_time_gift.notification.listeners.IOneTimeGiftController"
}

**Additional Topics:** Entities and Components, Events and Handlers, Social Features and Communication, Store and Purchases

### one_time_gift.notification.listeners.IOneTimeGiftController.isCollectorsCompensationReceived

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "one_time_gift.notification.listeners.IOneTimeGiftController"
}

**Additional Topics:** Entities and Components, Events and Handlers, Social Features and Communication

### one_time_gift.notification.listeners.IOneTimeGiftController.isEnabled

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "one_time_gift.notification.listeners.IOneTimeGiftController"
}

**Additional Topics:** Entities and Components, Events and Handlers, Social Features and Communication

### one_time_gift.notification.listeners.IOneTimeGiftController.isEntryPointActive

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "one_time_gift.notification.listeners.IOneTimeGiftController"
}

**Additional Topics:** Entities and Components, Events and Handlers, Social Features and Communication

### one_time_gift.notification.listeners.IOneTimeGiftController.isEntryPointEnabled

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "one_time_gift.notification.listeners.IOneTimeGiftController"
}

**Additional Topics:** Entities and Components, Events and Handlers, Social Features and Communication

### one_time_gift.notification.listeners.IOneTimeGiftController.isFullListBranchReceived

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "one_time_gift.notification.listeners.IOneTimeGiftController"
}

**Additional Topics:** Entities and Components, Events and Handlers, Social Features and Communication

### one_time_gift.notification.listeners.IOneTimeGiftController.isLoginPopupHandled

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": true, 
  "owner_class": "one_time_gift.notification.listeners.IOneTimeGiftController"
}

**Additional Topics:** Entities and Components, Events and Handlers, Social Features and Communication

### one_time_gift.notification.listeners.IOneTimeGiftController.isNewbieBranchReceived

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "one_time_gift.notification.listeners.IOneTimeGiftController"
}

**Additional Topics:** Entities and Components, Events and Handlers, Social Features and Communication

### one_time_gift.notification.listeners.IOneTimeGiftController.isPlayerNewbie

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "one_time_gift.notification.listeners.IOneTimeGiftController"
}

**Additional Topics:** Entities and Components, Events and Handlers, Social Features and Communication

### one_time_gift.notification.listeners.IOneTimeGiftController.isSimplifiedOtg

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "one_time_gift.notification.listeners.IOneTimeGiftController"
}

**Additional Topics:** Entities and Components, Events and Handlers, Social Features and Communication

### one_time_gift.notification.listeners.IOneTimeGiftController.isWDRBranchCompensationReceived

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "one_time_gift.notification.listeners.IOneTimeGiftController"
}

**Additional Topics:** Entities and Components, Events and Handlers, Social Features and Communication

### one_time_gift.notification.listeners.IOneTimeGiftController.isWDRBranchReceived

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "one_time_gift.notification.listeners.IOneTimeGiftController"
}

**Additional Topics:** Entities and Components, Events and Handlers, Social Features and Communication

### one_time_gift.notification.listeners.IOneTimeGiftController.onEntryPointClicked

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "one_time_gift.notification.listeners.IOneTimeGiftController"
}

**Additional Topics:** Entities and Components, Events and Handlers, Social Features and Communication

### one_time_gift.notification.listeners.IOneTimeGiftController.onShowInfoClicked

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "one_time_gift.notification.listeners.IOneTimeGiftController"
}

**Additional Topics:** Entities and Components, Events and Handlers, Social Features and Communication

### one_time_gift.notification.listeners.IOneTimeGiftController.onViewError

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "one_time_gift.notification.listeners.IOneTimeGiftController"
}

**Additional Topics:** Entities and Components, Events and Handlers, User Interface, Social Features and Communication

### one_time_gift.notification.listeners.NOTIFICATION_TYPE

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

**Additional Topics:** Events and Handlers, Social Features and Communication

### one_time_gift.notification.listeners.NotificationData

- Type: class
- Evidence Levels: CONFIRMED

**Documentation:**

NotificationData(entityID, savedData, priorityLevel, entity)

**Attributes and Metadata (JSON):**

{
  "attribute_count": 16, 
  "attribute_names": [
    "_asdict", 
    "_fields", 
    "_make", 
    "_replace", 
    "entity", 
    "entityID", 
    "priorityLevel", 
    "savedData"
  ], 
  "bases": [
    "__builtin__.tuple"
  ]
}

**Additional Topics:** BigWorld Engine, Entities and Components, Events and Handlers, Social Features and Communication

### one_time_gift.notification.listeners.NotificationData._asdict

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (t)

**Attributes and Metadata (JSON):**

{
  "owner_class": "one_time_gift.notification.listeners.NotificationData"
}

**Additional Topics:** Events and Handlers, Social Features and Communication

### one_time_gift.notification.listeners.NotificationData._make

- Type: method
- Evidence Levels: CONFIRMED

**Documentation:**

Make a new NotificationData object from a sequence or iterable

**Attributes and Metadata (JSON):**

{
  "owner_class": "one_time_gift.notification.listeners.NotificationData"
}

**Additional Topics:** Events and Handlers, Social Features and Communication

### one_time_gift.notification.listeners.NotificationData._replace

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (_self, **kwds)

**Documentation:**

Return a new NotificationData object replacing specified fields with new values

**Attributes and Metadata (JSON):**

{
  "owner_class": "one_time_gift.notification.listeners.NotificationData"
}

**Additional Topics:** Events and Handlers, Social Features and Communication

### one_time_gift.notification.listeners.NotificationData.entity

- Type: property
- Evidence Levels: CONFIRMED

**Documentation:**

Alias for field number 3

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "one_time_gift.notification.listeners.NotificationData"
}

**Additional Topics:** BigWorld Engine, Entities and Components, Events and Handlers, Social Features and Communication

### one_time_gift.notification.listeners.NotificationData.entityID

- Type: property
- Evidence Levels: CONFIRMED

**Documentation:**

Alias for field number 0

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "one_time_gift.notification.listeners.NotificationData"
}

**Additional Topics:** BigWorld Engine, Entities and Components, Events and Handlers, Social Features and Communication

### one_time_gift.notification.listeners.NotificationData.priorityLevel

- Type: property
- Evidence Levels: CONFIRMED

**Documentation:**

Alias for field number 2

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "one_time_gift.notification.listeners.NotificationData"
}

**Additional Topics:** Events and Handlers, Social Features and Communication

### one_time_gift.notification.listeners.NotificationData.savedData

- Type: property
- Evidence Levels: CONFIRMED

**Documentation:**

Alias for field number 1

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "one_time_gift.notification.listeners.NotificationData"
}

**Additional Topics:** Events and Handlers, Social Features and Communication

### one_time_gift.notification.listeners.NotificationPriorityLevel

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

**Additional Topics:** Events and Handlers, Social Features and Communication

### one_time_gift.notification.listeners.NotificationPriorityLevel.convertFromNC

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (cls, priority)

**Attributes and Metadata (JSON):**

{
  "owner_class": "one_time_gift.notification.listeners.NotificationPriorityLevel"
}

**Additional Topics:** Events and Handlers, Social Features and Communication

### one_time_gift.notification.listeners.OTG_REWARD_AVAILABLE_NOTIFICATION

- Type: constant
- Evidence Levels: CONFIRMED

**Representation:**

OTGRewardAvailableNotification

**Attributes and Metadata (JSON):**

{
  "value_type": "__builtin__.str"
}

**Additional Topics:** Events and Handlers, Progression and Economy, Social Features and Communication

### one_time_gift.notification.listeners.RewardAvailableDecorator

- Type: class
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "attribute_count": 8, 
  "attribute_names": [
    "_LIFETIME_IN_MS", 
    "getGroup", 
    "getSavedData", 
    "getType", 
    "isPinned"
  ], 
  "bases": [
    "notification.decorators.MessageDecorator"
  ]
}

**Additional Topics:** Events and Handlers, Progression and Economy, Python API and Object Model, Social Features and Communication

### one_time_gift.notification.listeners.RewardAvailableDecorator.getGroup

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "one_time_gift.notification.listeners.RewardAvailableDecorator"
}

**Additional Topics:** Events and Handlers, Progression and Economy, Python API and Object Model, Social Features and Communication

### one_time_gift.notification.listeners.RewardAvailableDecorator.getSavedData

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "one_time_gift.notification.listeners.RewardAvailableDecorator"
}

**Additional Topics:** Events and Handlers, Progression and Economy, Python API and Object Model, Social Features and Communication

### one_time_gift.notification.listeners.RewardAvailableDecorator.getType

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "one_time_gift.notification.listeners.RewardAvailableDecorator"
}

**Additional Topics:** Events and Handlers, Progression and Economy, Python API and Object Model, Social Features and Communication

### one_time_gift.notification.listeners.RewardAvailableDecorator.isPinned

- Type: method
- Evidence Levels: CONFIRMED
- Signature: ()

**Attributes and Metadata (JSON):**

{
  "owner_class": "one_time_gift.notification.listeners.RewardAvailableDecorator"
}

**Additional Topics:** Events and Handlers, Progression and Economy, Python API and Object Model, Social Features and Communication

### one_time_gift.notification.listeners.RewardAvailableListener

- Type: class
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "attribute_count": 17, 
  "attribute_names": [
    "_RewardAvailableListener__ENTITY_ID", 
    "_RewardAvailableListener__hasNotification", 
    "_RewardAvailableListener__isLoginPopup", 
    "_RewardAvailableListener__isLoginPopupBlocked", 
    "_RewardAvailableListener__isPopUpNotification", 
    "_RewardAvailableListener__isSeniorityAwardsStageCompleted", 
    "_RewardAvailableListener__itemsCache", 
    "_RewardAvailableListener__notifyAsPopup", 
    "_RewardAvailableListener__oneTimeGiftController", 
    "_RewardAvailableListener__tryNotify", 
    "_createDecorator", 
    "_createNotificationData", 
    "start", 
    "stop"
  ], 
  "bases": [
    "notification.listeners.BaseReminderListener"
  ]
}

**Additional Topics:** Events and Handlers, Progression and Economy, Social Features and Communication

### one_time_gift.notification.listeners.RewardAvailableListener._RewardAvailableListener__hasNotification

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "one_time_gift.notification.listeners.RewardAvailableListener"
}

**Additional Topics:** Events and Handlers, Progression and Economy, Social Features and Communication

### one_time_gift.notification.listeners.RewardAvailableListener._RewardAvailableListener__isLoginPopup

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "one_time_gift.notification.listeners.RewardAvailableListener"
}

**Additional Topics:** Events and Handlers, Progression and Economy, Social Features and Communication

### one_time_gift.notification.listeners.RewardAvailableListener._RewardAvailableListener__isLoginPopupBlocked

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "one_time_gift.notification.listeners.RewardAvailableListener"
}

**Additional Topics:** Events and Handlers, Progression and Economy, Social Features and Communication

### one_time_gift.notification.listeners.RewardAvailableListener._RewardAvailableListener__isPopUpNotification

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "one_time_gift.notification.listeners.RewardAvailableListener"
}

**Additional Topics:** Events and Handlers, Progression and Economy, Social Features and Communication

### one_time_gift.notification.listeners.RewardAvailableListener._RewardAvailableListener__isSeniorityAwardsStageCompleted

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "one_time_gift.notification.listeners.RewardAvailableListener"
}

**Additional Topics:** Events and Handlers, Progression and Economy, Social Features and Communication

### one_time_gift.notification.listeners.RewardAvailableListener._RewardAvailableListener__notifyAsPopup

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "one_time_gift.notification.listeners.RewardAvailableListener"
}

**Additional Topics:** Events and Handlers, Progression and Economy, Social Features and Communication

### one_time_gift.notification.listeners.RewardAvailableListener._RewardAvailableListener__tryNotify

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, *_, **__)

**Attributes and Metadata (JSON):**

{
  "owner_class": "one_time_gift.notification.listeners.RewardAvailableListener"
}

**Additional Topics:** Events and Handlers, Progression and Economy, Social Features and Communication

### one_time_gift.notification.listeners.RewardAvailableListener._createDecorator

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, data)

**Attributes and Metadata (JSON):**

{
  "owner_class": "one_time_gift.notification.listeners.RewardAvailableListener"
}

**Additional Topics:** Events and Handlers, Progression and Economy, Python API and Object Model, Social Features and Communication

### one_time_gift.notification.listeners.RewardAvailableListener._createNotificationData

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "one_time_gift.notification.listeners.RewardAvailableListener"
}

**Additional Topics:** Events and Handlers, Progression and Economy, Social Features and Communication

### one_time_gift.notification.listeners.RewardAvailableListener.start

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, model)

**Attributes and Metadata (JSON):**

{
  "owner_class": "one_time_gift.notification.listeners.RewardAvailableListener"
}

**Additional Topics:** Events and Handlers, Progression and Economy, Social Features and Communication

### one_time_gift.notification.listeners.RewardAvailableListener.stop

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "one_time_gift.notification.listeners.RewardAvailableListener"
}

**Additional Topics:** Events and Handlers, Progression and Economy, Social Features and Communication

### one_time_gift.notification.listeners.SENIORITY_AWARDS_RECEIVED_TOKEN

- Type: constant
- Evidence Levels: CONFIRMED

**Representation:**

SeniorityAwards2026

**Attributes and Metadata (JSON):**

{
  "value_type": "__builtin__.str"
}

**Additional Topics:** Events and Handlers, Social Features and Communication

### one_time_gift.notification.listeners.areNotificationsLockedByOTG

- Type: function
- Evidence Levels: CONFIRMED
- Signature: (*args, **kwargs)

**Attributes and Metadata (JSON):**

{
  "callable": true
}

**Additional Topics:** Events and Handlers, Social Features and Communication

### one_time_gift.notification.listeners.getCache

- Type: function
- Evidence Levels: CONFIRMED
- Signature: ()

**Attributes and Metadata (JSON):**

{
  "callable": true
}

**Additional Topics:** Events and Handlers, Social Features and Communication

## Relationships

- one_time_gift.notification.listeners.IOneTimeGiftController - **INHERITS** -> skeletons.gui.game_control.IGameController (Runtime class __bases__)
- one_time_gift.notification.listeners.IOneTimeGiftController - **DECLARES_PROPERTY** -> one_time_gift.notification.listeners.IOneTimeGiftController.isBattlesReminderPending (Runtime property descriptor)
- one_time_gift.notification.listeners.IOneTimeGiftController - **DECLARES_PROPERTY** -> one_time_gift.notification.listeners.IOneTimeGiftController.introShown (Runtime property descriptor)
- one_time_gift.notification.listeners.IOneTimeGiftController - **DECLARES_METHOD** -> one_time_gift.notification.listeners.IOneTimeGiftController.enterOTGStateMachine (Runtime class dictionary)
- one_time_gift.notification.listeners.IOneTimeGiftController - **DECLARES_METHOD** -> one_time_gift.notification.listeners.IOneTimeGiftController.onShowInfoClicked (Runtime class dictionary)
- one_time_gift.notification.listeners.IOneTimeGiftController - **DECLARES_METHOD** -> one_time_gift.notification.listeners.IOneTimeGiftController.isBranchListPurchased (Runtime class dictionary)
- one_time_gift.notification.listeners.IOneTimeGiftController - **DECLARES_METHOD** -> one_time_gift.notification.listeners.IOneTimeGiftController.getNotificationReminderTimerStart (Runtime class dictionary)
- one_time_gift.notification.listeners.IOneTimeGiftController - **DECLARES_PROPERTY** -> one_time_gift.notification.listeners.IOneTimeGiftController.isEntryPointActive (Runtime property descriptor)
- one_time_gift.notification.listeners.IOneTimeGiftController - **DECLARES_METHOD** -> one_time_gift.notification.listeners.IOneTimeGiftController.getEndTime (Runtime class dictionary)
- one_time_gift.notification.listeners.IOneTimeGiftController - **DECLARES_METHOD** -> one_time_gift.notification.listeners.IOneTimeGiftController.isNewbieBranchReceived (Runtime class dictionary)
- one_time_gift.notification.listeners.IOneTimeGiftController - **DECLARES_METHOD** -> one_time_gift.notification.listeners.IOneTimeGiftController.getStartTime (Runtime class dictionary)
- one_time_gift.notification.listeners.IOneTimeGiftController - **DECLARES_METHOD** -> one_time_gift.notification.listeners.IOneTimeGiftController.getNotificationTriggerStart (Runtime class dictionary)
- one_time_gift.notification.listeners.IOneTimeGiftController - **DECLARES_METHOD** -> one_time_gift.notification.listeners.IOneTimeGiftController.isEnabled (Runtime class dictionary)
- one_time_gift.notification.listeners.IOneTimeGiftController - **DECLARES_METHOD** -> one_time_gift.notification.listeners.IOneTimeGiftController.getBranchesSortedForNation (Runtime class dictionary)
- one_time_gift.notification.listeners.IOneTimeGiftController - **DECLARES_METHOD** -> one_time_gift.notification.listeners.IOneTimeGiftController.onViewError (Runtime class dictionary)
- one_time_gift.notification.listeners.IOneTimeGiftController - **DECLARES_PROPERTY** -> one_time_gift.notification.listeners.IOneTimeGiftController.canReceiveWDRRewards (Runtime property descriptor)
- one_time_gift.notification.listeners.IOneTimeGiftController - **DECLARES_PROPERTY** -> one_time_gift.notification.listeners.IOneTimeGiftController.isLoginPopupHandled (Runtime property descriptor)
- one_time_gift.notification.listeners.IOneTimeGiftController - **DECLARES_METHOD** -> one_time_gift.notification.listeners.IOneTimeGiftController.isWDRBranchCompensationReceived (Runtime class dictionary)
- one_time_gift.notification.listeners.IOneTimeGiftController - **DECLARES_METHOD** -> one_time_gift.notification.listeners.IOneTimeGiftController.getRemindBattlesAmount (Runtime class dictionary)
- one_time_gift.notification.listeners.IOneTimeGiftController - **DECLARES_METHOD** -> one_time_gift.notification.listeners.IOneTimeGiftController.getHoStartTime (Runtime class dictionary)
- one_time_gift.notification.listeners.IOneTimeGiftController - **DECLARES_METHOD** -> one_time_gift.notification.listeners.IOneTimeGiftController.isAdditionalRewardReceived (Runtime class dictionary)
- one_time_gift.notification.listeners.IOneTimeGiftController - **DECLARES_METHOD** -> one_time_gift.notification.listeners.IOneTimeGiftController.getWDRShopCoins (Runtime class dictionary)
- one_time_gift.notification.listeners.IOneTimeGiftController - **DECLARES_METHOD** -> one_time_gift.notification.listeners.IOneTimeGiftController.isWDRBranchReceived (Runtime class dictionary)
- one_time_gift.notification.listeners.IOneTimeGiftController - **DECLARES_METHOD** -> one_time_gift.notification.listeners.IOneTimeGiftController.isFullListBranchReceived (Runtime class dictionary)
- one_time_gift.notification.listeners.IOneTimeGiftController - **DECLARES_METHOD** -> one_time_gift.notification.listeners.IOneTimeGiftController.isActive (Runtime class dictionary)
- one_time_gift.notification.listeners.IOneTimeGiftController - **DECLARES_METHOD** -> one_time_gift.notification.listeners.IOneTimeGiftController.getBranchById (Runtime class dictionary)
- one_time_gift.notification.listeners.IOneTimeGiftController - **DECLARES_PROPERTY** -> one_time_gift.notification.listeners.IOneTimeGiftController.canReceiveBaseOTGRewards (Runtime property descriptor)
- one_time_gift.notification.listeners.IOneTimeGiftController - **DECLARES_METHOD** -> one_time_gift.notification.listeners.IOneTimeGiftController.isSimplifiedOtg (Runtime class dictionary)
- one_time_gift.notification.listeners.IOneTimeGiftController - **DECLARES_METHOD** -> one_time_gift.notification.listeners.IOneTimeGiftController.onEntryPointClicked (Runtime class dictionary)
- one_time_gift.notification.listeners.IOneTimeGiftController - **DECLARES_METHOD** -> one_time_gift.notification.listeners.IOneTimeGiftController.isCollectorsCompensationReceived (Runtime class dictionary)
- one_time_gift.notification.listeners.IOneTimeGiftController - **DECLARES_METHOD** -> one_time_gift.notification.listeners.IOneTimeGiftController.getAvailabilityError (Runtime class dictionary)
- one_time_gift.notification.listeners.IOneTimeGiftController - **DECLARES_METHOD** -> one_time_gift.notification.listeners.IOneTimeGiftController.isPlayerNewbie (Runtime class dictionary)
- one_time_gift.notification.listeners.IOneTimeGiftController - **DECLARES_PROPERTY** -> one_time_gift.notification.listeners.IOneTimeGiftController.isEntryPointEnabled (Runtime property descriptor)
- one_time_gift.notification.listeners.IOneTimeGiftController - **DECLARES_METHOD** -> one_time_gift.notification.listeners.IOneTimeGiftController.getConfig (Runtime class dictionary)
- one_time_gift.notification.listeners.RewardAvailableDecorator - **INHERITS** -> notification.decorators.MessageDecorator (Runtime class __bases__)
- one_time_gift.notification.listeners.RewardAvailableDecorator - **DECLARES_METHOD** -> one_time_gift.notification.listeners.RewardAvailableDecorator.isPinned (Runtime class dictionary)
- one_time_gift.notification.listeners.RewardAvailableDecorator - **DECLARES_METHOD** -> one_time_gift.notification.listeners.RewardAvailableDecorator.getSavedData (Runtime class dictionary)
- one_time_gift.notification.listeners.RewardAvailableDecorator - **DECLARES_METHOD** -> one_time_gift.notification.listeners.RewardAvailableDecorator.getType (Runtime class dictionary)
- one_time_gift.notification.listeners.RewardAvailableDecorator - **DECLARES_METHOD** -> one_time_gift.notification.listeners.RewardAvailableDecorator.getGroup (Runtime class dictionary)
- one_time_gift.notification.listeners - **IMPORTS** -> uuid (Runtime module namespace reference)
- one_time_gift.notification.listeners.BaseReminderListener - **INHERITS** -> notification.listeners._NotificationListener (Runtime class __bases__)
- one_time_gift.notification.listeners.BaseReminderListener - **DECLARES_METHOD** -> one_time_gift.notification.listeners.BaseReminderListener._removeNotification (Runtime class dictionary)
- one_time_gift.notification.listeners.BaseReminderListener - **DECLARES_METHOD** -> one_time_gift.notification.listeners.BaseReminderListener._getNotificationType (Runtime class dictionary)
- one_time_gift.notification.listeners.BaseReminderListener - **DECLARES_METHOD** -> one_time_gift.notification.listeners.BaseReminderListener._createDecorator (Runtime class dictionary)
- one_time_gift.notification.listeners.BaseReminderListener - **DECLARES_METHOD** -> one_time_gift.notification.listeners.BaseReminderListener._notify (Runtime class dictionary)
- one_time_gift.notification.listeners.BaseReminderListener - **DECLARES_METHOD** -> one_time_gift.notification.listeners.BaseReminderListener._cmpNotifications (Runtime class dictionary)
- one_time_gift.notification.listeners.BaseReminderListener - **DECLARES_METHOD** -> one_time_gift.notification.listeners.BaseReminderListener._createNotificationData (Runtime class dictionary)
- one_time_gift.notification.listeners.BaseReminderListener - **DECLARES_METHOD** -> one_time_gift.notification.listeners.BaseReminderListener._notifyOrRemove (Runtime class dictionary)
- one_time_gift.notification.listeners.BaseReminderListener - **DECLARES_METHOD** -> one_time_gift.notification.listeners.BaseReminderListener._getNotificationId (Runtime class dictionary)
- one_time_gift.notification.listeners.RewardAvailableListener - **INHERITS** -> notification.listeners.BaseReminderListener (Runtime class __bases__)
- one_time_gift.notification.listeners.RewardAvailableListener - **DECLARES_METHOD** -> one_time_gift.notification.listeners.RewardAvailableListener._RewardAvailableListener__notifyAsPopup (Runtime class dictionary)
- one_time_gift.notification.listeners.RewardAvailableListener - **DECLARES_METHOD** -> one_time_gift.notification.listeners.RewardAvailableListener._createDecorator (Runtime class dictionary)
- one_time_gift.notification.listeners.RewardAvailableListener - **DECLARES_METHOD** -> one_time_gift.notification.listeners.RewardAvailableListener.stop (Runtime class dictionary)
- one_time_gift.notification.listeners.RewardAvailableListener - **DECLARES_METHOD** -> one_time_gift.notification.listeners.RewardAvailableListener._RewardAvailableListener__isPopUpNotification (Runtime class dictionary)
- one_time_gift.notification.listeners.RewardAvailableListener - **DECLARES_METHOD** -> one_time_gift.notification.listeners.RewardAvailableListener._RewardAvailableListener__isSeniorityAwardsStageCompleted (Runtime class dictionary)
- one_time_gift.notification.listeners.RewardAvailableListener - **DECLARES_METHOD** -> one_time_gift.notification.listeners.RewardAvailableListener._RewardAvailableListener__hasNotification (Runtime class dictionary)
- one_time_gift.notification.listeners.RewardAvailableListener - **DECLARES_METHOD** -> one_time_gift.notification.listeners.RewardAvailableListener._RewardAvailableListener__isLoginPopupBlocked (Runtime class dictionary)
- one_time_gift.notification.listeners.RewardAvailableListener - **DECLARES_METHOD** -> one_time_gift.notification.listeners.RewardAvailableListener.start (Runtime class dictionary)
- one_time_gift.notification.listeners.RewardAvailableListener - **DECLARES_METHOD** -> one_time_gift.notification.listeners.RewardAvailableListener._RewardAvailableListener__isLoginPopup (Runtime class dictionary)
- one_time_gift.notification.listeners.RewardAvailableListener - **DECLARES_METHOD** -> one_time_gift.notification.listeners.RewardAvailableListener._createNotificationData (Runtime class dictionary)
- one_time_gift.notification.listeners.RewardAvailableListener - **DECLARES_METHOD** -> one_time_gift.notification.listeners.RewardAvailableListener._RewardAvailableListener__tryNotify (Runtime class dictionary)
- one_time_gift.notification.listeners.NotificationData - **INHERITS** -> __builtin__.tuple (Runtime class __bases__)
- one_time_gift.notification.listeners.NotificationData - **DECLARES_PROPERTY** -> one_time_gift.notification.listeners.NotificationData.priorityLevel (Runtime property descriptor)
- one_time_gift.notification.listeners.NotificationData - **DECLARES_METHOD** -> one_time_gift.notification.listeners.NotificationData._make (Runtime class dictionary)
- one_time_gift.notification.listeners.NotificationData - **DECLARES_PROPERTY** -> one_time_gift.notification.listeners.NotificationData.entity (Runtime property descriptor)
- one_time_gift.notification.listeners.NotificationData - **DECLARES_METHOD** -> one_time_gift.notification.listeners.NotificationData._replace (Runtime class dictionary)
- one_time_gift.notification.listeners.NotificationData - **DECLARES_METHOD** -> one_time_gift.notification.listeners.NotificationData._asdict (Runtime class dictionary)
- one_time_gift.notification.listeners.NotificationData - **DECLARES_PROPERTY** -> one_time_gift.notification.listeners.NotificationData.savedData (Runtime property descriptor)
- one_time_gift.notification.listeners.NotificationData - **DECLARES_PROPERTY** -> one_time_gift.notification.listeners.NotificationData.entityID (Runtime property descriptor)
- one_time_gift.notification.listeners - **IMPORTS** -> helpers.time_utils (Runtime module namespace reference)
- one_time_gift.notification.listeners - **IMPORTS** -> helpers.dependency (Runtime module namespace reference)
- one_time_gift.notification.listeners.NotificationPriorityLevel - **INHERITS** -> __builtin__.object (Runtime class __bases__)
- one_time_gift.notification.listeners.NotificationPriorityLevel - **DECLARES_METHOD** -> one_time_gift.notification.listeners.NotificationPriorityLevel.convertFromNC (Runtime class dictionary)
- one_time_gift.notification.listeners.NOTIFICATION_TYPE - **INHERITS** -> __builtin__.object (Runtime class __bases__)
- one_time_gift.notification.listeners.IItemsCache - **INHERITS** -> skeletons.gui.shared.utils.requesters.IRequester (Runtime class __bases__)
- one_time_gift.notification.listeners.IItemsCache - **DECLARES_PROPERTY** -> one_time_gift.notification.listeners.IItemsCache.waitForSync (Runtime property descriptor)
- one_time_gift.notification.listeners.IItemsCache - **DECLARES_PROPERTY** -> one_time_gift.notification.listeners.IItemsCache.items (Runtime property descriptor)
- one_time_gift.notification.listeners.IItemsCache - **DECLARES_PROPERTY** -> one_time_gift.notification.listeners.IItemsCache.compatVehiclesCache (Runtime property descriptor)
- one_time_gift.notification.listeners.IItemsCache - **DECLARES_METHOD** -> one_time_gift.notification.listeners.IItemsCache.update (Runtime class dictionary)
- one_time_gift.notification.listeners.IItemsCache - **DECLARES_METHOD** -> one_time_gift.notification.listeners.IItemsCache.fini (Runtime class dictionary)
- one_time_gift.notification.listeners.IItemsCache - **DECLARES_METHOD** -> one_time_gift.notification.listeners.IItemsCache.init (Runtime class dictionary)
- one_time_gift.notification.listeners.IItemsCache - **DECLARES_METHOD** -> one_time_gift.notification.listeners.IItemsCache.onDisconnected (Runtime class dictionary)