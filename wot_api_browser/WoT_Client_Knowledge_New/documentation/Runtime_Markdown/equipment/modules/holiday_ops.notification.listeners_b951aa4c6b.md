# holiday_ops.notification.listeners

- **Source:** REPL
- **Source Status:** CONFIRMED
- **Topic:** Equipment and Consumables
- **Identifier:** REPL://module/holiday_ops.notification.listeners
- **Objects:** 310
- **Updated:** 2026-12-02 11:19:51

## Objects

### holiday_ops.notification.listeners

- Type: module
- Evidence Levels: CONFIRMED

**Representation:**

holiday_ops/scripts/client/holiday_ops/notification/listeners.pyc

**Attributes and Metadata (JSON):**

{
  "attribute_count": 55, 
  "attribute_names": [
    "BaseReminderListener", 
    "BestFriendFields", 
    "BestFriendStatus", 
    "EVENT_BUS_SCOPE", 
    "EVENT_STATE", 
    "HOFriendResourceReminderDecorator", 
    "HOFriendResourceReminderListener", 
    "HOMarketplaceAvailableDecorator", 
    "HOMarketplaceAvailableListener", 
    "HONoFriendResourceReminderListener", 
    "HONoFriendsReminderDecorator", 
    "HOResourceReminderDecorator", 
    "HOResourceReminderListener", 
    "HOSackOwnerReminderDecorator", 
    "HOSackOwnerReminderListener", 
    "HOWidgetTopMenu", 
    "HolidayOps", 
    "HolidayOpsObserver", 
    "IEventsCache", 
    "IFriendServiceController", 
    "IHolidayOpsController", 
    "IItemsCache", 
    "ILobbyContext", 
    "ISettingsCore", 
    "LootBoxConfigListener", 
    "MARKETPLACE_UNLOCK", 
    "NOTIFICATION_TYPE", 
    "NewYearLootBoxes", 
    "NotificationPriorityLevel", 
    "R", 
    "SackOwnerEvent", 
    "SystemMessages", 
    "_NotificationListener", 
    "absolute_import", 
    "adisp_process", 
    "backport", 
    "dependency", 
    "g_clientUpdateManager", 
    "g_eventBus", 
    "getAvgResourcesByCollecting", 
    "getHOResourceCollectingConfig", 
    "getHolidayOpsSetting", 
    "getLobbyStateMachine", 
    "isCollectingAvailable", 
    "isExtraCollectingAvailable", 
    "isSackOwnerPageVisited", 
    "reminderType", 
    "setHolidayOpsSetting", 
    "time_utils"
  ]
}

**Additional Topics:** Events and Handlers, Social Features and Communication

### holiday_ops.notification.listeners.BaseReminderListener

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

### holiday_ops.notification.listeners.BaseReminderListener._cmpNotifications

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, new, prev)

**Attributes and Metadata (JSON):**

{
  "owner_class": "holiday_ops.notification.listeners.BaseReminderListener"
}

**Additional Topics:** Events and Handlers, Social Features and Communication

### holiday_ops.notification.listeners.BaseReminderListener._createDecorator

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, data)

**Attributes and Metadata (JSON):**

{
  "owner_class": "holiday_ops.notification.listeners.BaseReminderListener"
}

**Additional Topics:** Events and Handlers, Python API and Object Model, Social Features and Communication

### holiday_ops.notification.listeners.BaseReminderListener._createNotificationData

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, **ctx)

**Attributes and Metadata (JSON):**

{
  "owner_class": "holiday_ops.notification.listeners.BaseReminderListener"
}

**Additional Topics:** Events and Handlers, Social Features and Communication

### holiday_ops.notification.listeners.BaseReminderListener._getNotificationId

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "holiday_ops.notification.listeners.BaseReminderListener"
}

**Additional Topics:** Events and Handlers, Social Features and Communication

### holiday_ops.notification.listeners.BaseReminderListener._getNotificationType

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "holiday_ops.notification.listeners.BaseReminderListener"
}

**Additional Topics:** Events and Handlers, Social Features and Communication

### holiday_ops.notification.listeners.BaseReminderListener._notify

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "holiday_ops.notification.listeners.BaseReminderListener"
}

**Additional Topics:** Events and Handlers, Social Features and Communication

### holiday_ops.notification.listeners.BaseReminderListener._notifyOrRemove

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "holiday_ops.notification.listeners.BaseReminderListener"
}

**Additional Topics:** Events and Handlers, Social Features and Communication

### holiday_ops.notification.listeners.BaseReminderListener._removeNotification

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "holiday_ops.notification.listeners.BaseReminderListener"
}

**Additional Topics:** Events and Handlers, Social Features and Communication

### holiday_ops.notification.listeners.BestFriendFields

- Type: class
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "attribute_count": 8, 
  "attribute_names": [
    "friendID", 
    "friendName", 
    "isExtra", 
    "resourceCount", 
    "state", 
    "viewType"
  ], 
  "bases": [
    "shared_utils.CONST_CONTAINER"
  ]
}

**Additional Topics:** Social Features and Communication, Events and Handlers

### holiday_ops.notification.listeners.BestFriendStatus

- Type: class
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "attribute_count": 6, 
  "attribute_names": [
    "allCollected", 
    "error", 
    "friend", 
    "noFriends"
  ], 
  "bases": [
    "shared_utils.CONST_CONTAINER"
  ]
}

**Additional Topics:** Social Features and Communication, Events and Handlers

### holiday_ops.notification.listeners.EVENT_BUS_SCOPE

- Type: class
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "attribute_count": 11, 
  "attribute_names": [
    "ALL", 
    "BATTLE", 
    "DEFAULT", 
    "GLOBAL", 
    "LOBBY", 
    "STATS", 
    "STRONGHOLD"
  ], 
  "bases": [
    "__builtin__.object"
  ]
}

**Additional Topics:** Events and Handlers, Social Features and Communication

### holiday_ops.notification.listeners.EVENT_STATE

- Type: class
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "attribute_count": 10, 
  "attribute_names": [
    "ALL", 
    "ENABLED", 
    "FINISHED", 
    "IN_PROGRESS", 
    "NOT_STARTED", 
    "SUSPENDED"
  ], 
  "bases": [
    "__builtin__.object"
  ]
}

**Additional Topics:** Events and Handlers, Social Features and Communication

### holiday_ops.notification.listeners.HOFriendResourceReminderDecorator

- Type: class
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "attribute_count": 7, 
  "attribute_names": [
    "_HOFriendResourceReminderDecorator__makeEntity", 
    "_HOFriendResourceReminderDecorator__makeSettings", 
    "getGroup", 
    "getType"
  ], 
  "bases": [
    "holiday_ops.notification.decorators.HOMessageButtonDecorator"
  ]
}

**Additional Topics:** Social Features and Communication, Events and Handlers, Python API and Object Model, Resources and Configuration

### holiday_ops.notification.listeners.HOFriendResourceReminderDecorator._HOFriendResourceReminderDecorator__makeEntity

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, data)

**Attributes and Metadata (JSON):**

{
  "owner_class": "holiday_ops.notification.listeners.HOFriendResourceReminderDecorator"
}

**Additional Topics:** Social Features and Communication, BigWorld Engine, Entities and Components, Events and Handlers

### holiday_ops.notification.listeners.HOFriendResourceReminderDecorator._HOFriendResourceReminderDecorator__makeSettings

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "holiday_ops.notification.listeners.HOFriendResourceReminderDecorator"
}

**Additional Topics:** Resources and Configuration, Social Features and Communication, Events and Handlers, Python API and Object Model

### holiday_ops.notification.listeners.HOFriendResourceReminderDecorator.getGroup

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "holiday_ops.notification.listeners.HOFriendResourceReminderDecorator"
}

**Additional Topics:** Social Features and Communication, Events and Handlers, Python API and Object Model, Resources and Configuration

### holiday_ops.notification.listeners.HOFriendResourceReminderDecorator.getType

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "holiday_ops.notification.listeners.HOFriendResourceReminderDecorator"
}

**Additional Topics:** Social Features and Communication, Events and Handlers, Python API and Object Model, Resources and Configuration

### holiday_ops.notification.listeners.HOFriendResourceReminderListener

- Type: class
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "attribute_count": 14, 
  "attribute_names": [
    "MSG_ID", 
    "_HOFriendResourceReminderListener__friendController", 
    "_HOFriendResourceReminderListener__friendStateChanged", 
    "_HOFriendResourceReminderListener__hoController", 
    "_HOFriendResourceReminderListener__settingsCore", 
    "_HOFriendResourceReminderListener__tryNotify", 
    "_createDecorator", 
    "_createNotificationData", 
    "createCtx", 
    "start", 
    "stop"
  ], 
  "bases": [
    "notification.listeners.BaseReminderListener"
  ]
}

**Additional Topics:** Social Features and Communication, Events and Handlers, Resources and Configuration

### holiday_ops.notification.listeners.HOFriendResourceReminderListener._HOFriendResourceReminderListener__friendStateChanged

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, isDefaultState)

**Attributes and Metadata (JSON):**

{
  "owner_class": "holiday_ops.notification.listeners.HOFriendResourceReminderListener"
}

**Additional Topics:** Social Features and Communication, Events and Handlers, Resources and Configuration

### holiday_ops.notification.listeners.HOFriendResourceReminderListener._HOFriendResourceReminderListener__tryNotify

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (*args, **kwargs)

**Attributes and Metadata (JSON):**

{
  "owner_class": "holiday_ops.notification.listeners.HOFriendResourceReminderListener"
}

**Additional Topics:** Events and Handlers, Social Features and Communication, Resources and Configuration

### holiday_ops.notification.listeners.HOFriendResourceReminderListener._createDecorator

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, data)

**Attributes and Metadata (JSON):**

{
  "owner_class": "holiday_ops.notification.listeners.HOFriendResourceReminderListener"
}

**Additional Topics:** Social Features and Communication, Events and Handlers, Python API and Object Model, Resources and Configuration

### holiday_ops.notification.listeners.HOFriendResourceReminderListener._createNotificationData

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, **ctx)

**Attributes and Metadata (JSON):**

{
  "owner_class": "holiday_ops.notification.listeners.HOFriendResourceReminderListener"
}

**Additional Topics:** Social Features and Communication, Events and Handlers, Resources and Configuration

### holiday_ops.notification.listeners.HOFriendResourceReminderListener.createCtx

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (res)

**Attributes and Metadata (JSON):**

{
  "owner_class": "holiday_ops.notification.listeners.HOFriendResourceReminderListener"
}

**Additional Topics:** Social Features and Communication, Events and Handlers, Resources and Configuration

### holiday_ops.notification.listeners.HOFriendResourceReminderListener.start

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, model)

**Attributes and Metadata (JSON):**

{
  "owner_class": "holiday_ops.notification.listeners.HOFriendResourceReminderListener"
}

**Additional Topics:** Social Features and Communication, Events and Handlers, Resources and Configuration

### holiday_ops.notification.listeners.HOFriendResourceReminderListener.stop

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "holiday_ops.notification.listeners.HOFriendResourceReminderListener"
}

**Additional Topics:** Social Features and Communication, Events and Handlers, Resources and Configuration

### holiday_ops.notification.listeners.HOMarketplaceAvailableDecorator

- Type: class
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "attribute_count": 7, 
  "attribute_names": [
    "_HOMarketplaceAvailableDecorator__makeEntity", 
    "_HOMarketplaceAvailableDecorator__makeSettings", 
    "getGroup", 
    "getType"
  ], 
  "bases": [
    "holiday_ops.notification.decorators.HOMessageButtonDecorator"
  ]
}

**Additional Topics:** Events and Handlers, Python API and Object Model, Social Features and Communication

### holiday_ops.notification.listeners.HOMarketplaceAvailableDecorator._HOMarketplaceAvailableDecorator__makeEntity

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "holiday_ops.notification.listeners.HOMarketplaceAvailableDecorator"
}

**Additional Topics:** BigWorld Engine, Entities and Components, Events and Handlers, Python API and Object Model

### holiday_ops.notification.listeners.HOMarketplaceAvailableDecorator._HOMarketplaceAvailableDecorator__makeSettings

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "holiday_ops.notification.listeners.HOMarketplaceAvailableDecorator"
}

**Additional Topics:** Events and Handlers, Python API and Object Model, Resources and Configuration, Social Features and Communication

### holiday_ops.notification.listeners.HOMarketplaceAvailableDecorator.getGroup

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "holiday_ops.notification.listeners.HOMarketplaceAvailableDecorator"
}

**Additional Topics:** Events and Handlers, Python API and Object Model, Social Features and Communication

### holiday_ops.notification.listeners.HOMarketplaceAvailableDecorator.getType

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "holiday_ops.notification.listeners.HOMarketplaceAvailableDecorator"
}

**Additional Topics:** Events and Handlers, Python API and Object Model, Social Features and Communication

### holiday_ops.notification.listeners.HOMarketplaceAvailableListener

- Type: class
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "attribute_count": 11, 
  "attribute_names": [
    "MSG_ID", 
    "_HOMarketplaceAvailableListener__hoController", 
    "_HOMarketplaceAvailableListener__isMarketplaceAvailable", 
    "_HOMarketplaceAvailableListener__onTokensUpdated", 
    "_HOMarketplaceAvailableListener__tryNotify", 
    "_createDecorator", 
    "start", 
    "stop"
  ], 
  "bases": [
    "notification.listeners.BaseReminderListener"
  ]
}

**Additional Topics:** Events and Handlers, Social Features and Communication

### holiday_ops.notification.listeners.HOMarketplaceAvailableListener._HOMarketplaceAvailableListener__isMarketplaceAvailable

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "holiday_ops.notification.listeners.HOMarketplaceAvailableListener"
}

**Additional Topics:** Events and Handlers, Social Features and Communication

### holiday_ops.notification.listeners.HOMarketplaceAvailableListener._HOMarketplaceAvailableListener__onTokensUpdated

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, diff)

**Attributes and Metadata (JSON):**

{
  "owner_class": "holiday_ops.notification.listeners.HOMarketplaceAvailableListener"
}

**Additional Topics:** Events and Handlers, Social Features and Communication

### holiday_ops.notification.listeners.HOMarketplaceAvailableListener._HOMarketplaceAvailableListener__tryNotify

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, *_)

**Attributes and Metadata (JSON):**

{
  "owner_class": "holiday_ops.notification.listeners.HOMarketplaceAvailableListener"
}

**Additional Topics:** Events and Handlers, Social Features and Communication

### holiday_ops.notification.listeners.HOMarketplaceAvailableListener._createDecorator

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, data)

**Attributes and Metadata (JSON):**

{
  "owner_class": "holiday_ops.notification.listeners.HOMarketplaceAvailableListener"
}

**Additional Topics:** Events and Handlers, Python API and Object Model, Social Features and Communication

### holiday_ops.notification.listeners.HOMarketplaceAvailableListener.start

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, model)

**Attributes and Metadata (JSON):**

{
  "owner_class": "holiday_ops.notification.listeners.HOMarketplaceAvailableListener"
}

**Additional Topics:** Events and Handlers, Social Features and Communication

### holiday_ops.notification.listeners.HOMarketplaceAvailableListener.stop

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "holiday_ops.notification.listeners.HOMarketplaceAvailableListener"
}

**Additional Topics:** Events and Handlers, Social Features and Communication

### holiday_ops.notification.listeners.HONoFriendResourceReminderListener

- Type: class
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "attribute_count": 14, 
  "attribute_names": [
    "MSG_ID", 
    "_HONoFriendResourceReminderListener__friendController", 
    "_HONoFriendResourceReminderListener__hoController", 
    "_HONoFriendResourceReminderListener__onSwitchView", 
    "_HONoFriendResourceReminderListener__settingsCore", 
    "_HONoFriendResourceReminderListener__tryNotify", 
    "_createDecorator", 
    "_createNotificationData", 
    "createCtx", 
    "start", 
    "stop"
  ], 
  "bases": [
    "notification.listeners.BaseReminderListener"
  ]
}

**Additional Topics:** Social Features and Communication, Events and Handlers, Resources and Configuration

### holiday_ops.notification.listeners.HONoFriendResourceReminderListener._HONoFriendResourceReminderListener__onSwitchView

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, menuName)

**Attributes and Metadata (JSON):**

{
  "owner_class": "holiday_ops.notification.listeners.HONoFriendResourceReminderListener"
}

**Additional Topics:** Social Features and Communication, Events and Handlers, User Interface, Resources and Configuration

### holiday_ops.notification.listeners.HONoFriendResourceReminderListener._HONoFriendResourceReminderListener__tryNotify

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (*args, **kwargs)

**Attributes and Metadata (JSON):**

{
  "owner_class": "holiday_ops.notification.listeners.HONoFriendResourceReminderListener"
}

**Additional Topics:** Events and Handlers, Social Features and Communication, Resources and Configuration

### holiday_ops.notification.listeners.HONoFriendResourceReminderListener._createDecorator

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, data)

**Attributes and Metadata (JSON):**

{
  "owner_class": "holiday_ops.notification.listeners.HONoFriendResourceReminderListener"
}

**Additional Topics:** Social Features and Communication, Events and Handlers, Python API and Object Model, Resources and Configuration

### holiday_ops.notification.listeners.HONoFriendResourceReminderListener._createNotificationData

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, **ctx)

**Attributes and Metadata (JSON):**

{
  "owner_class": "holiday_ops.notification.listeners.HONoFriendResourceReminderListener"
}

**Additional Topics:** Social Features and Communication, Events and Handlers, Resources and Configuration

### holiday_ops.notification.listeners.HONoFriendResourceReminderListener.createCtx

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "holiday_ops.notification.listeners.HONoFriendResourceReminderListener"
}

**Additional Topics:** Social Features and Communication, Events and Handlers, Resources and Configuration

### holiday_ops.notification.listeners.HONoFriendResourceReminderListener.start

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, model)

**Attributes and Metadata (JSON):**

{
  "owner_class": "holiday_ops.notification.listeners.HONoFriendResourceReminderListener"
}

**Additional Topics:** Social Features and Communication, Events and Handlers, Resources and Configuration

### holiday_ops.notification.listeners.HONoFriendResourceReminderListener.stop

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "holiday_ops.notification.listeners.HONoFriendResourceReminderListener"
}

**Additional Topics:** Social Features and Communication, Events and Handlers, Resources and Configuration

### holiday_ops.notification.listeners.HONoFriendsReminderDecorator

- Type: class
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "attribute_count": 7, 
  "attribute_names": [
    "_HONoFriendsReminderDecorator__makeEntity", 
    "_HONoFriendsReminderDecorator__makeSettings", 
    "getGroup", 
    "getType"
  ], 
  "bases": [
    "holiday_ops.notification.decorators.HOMessageButtonDecorator"
  ]
}

**Additional Topics:** Social Features and Communication, Events and Handlers, Python API and Object Model

### holiday_ops.notification.listeners.HONoFriendsReminderDecorator._HONoFriendsReminderDecorator__makeEntity

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, data)

**Attributes and Metadata (JSON):**

{
  "owner_class": "holiday_ops.notification.listeners.HONoFriendsReminderDecorator"
}

**Additional Topics:** Social Features and Communication, BigWorld Engine, Entities and Components, Events and Handlers

### holiday_ops.notification.listeners.HONoFriendsReminderDecorator._HONoFriendsReminderDecorator__makeSettings

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "holiday_ops.notification.listeners.HONoFriendsReminderDecorator"
}

**Additional Topics:** Social Features and Communication, Events and Handlers, Python API and Object Model, Resources and Configuration

### holiday_ops.notification.listeners.HONoFriendsReminderDecorator.getGroup

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "holiday_ops.notification.listeners.HONoFriendsReminderDecorator"
}

**Additional Topics:** Social Features and Communication, Events and Handlers, Python API and Object Model

### holiday_ops.notification.listeners.HONoFriendsReminderDecorator.getType

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "holiday_ops.notification.listeners.HONoFriendsReminderDecorator"
}

**Additional Topics:** Social Features and Communication, Events and Handlers, Python API and Object Model

### holiday_ops.notification.listeners.HOResourceReminderDecorator

- Type: class
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "attribute_count": 7, 
  "attribute_names": [
    "_HOResourceReminderDecorator__makeEntity", 
    "_HOResourceReminderDecorator__makeSettings", 
    "getGroup", 
    "getType"
  ], 
  "bases": [
    "holiday_ops.notification.decorators.HOMessageButtonDecorator"
  ]
}

**Additional Topics:** Events and Handlers, Python API and Object Model, Resources and Configuration, Social Features and Communication

### holiday_ops.notification.listeners.HOResourceReminderDecorator._HOResourceReminderDecorator__makeEntity

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "holiday_ops.notification.listeners.HOResourceReminderDecorator"
}

**Additional Topics:** BigWorld Engine, Entities and Components, Events and Handlers, Python API and Object Model

### holiday_ops.notification.listeners.HOResourceReminderDecorator._HOResourceReminderDecorator__makeSettings

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "holiday_ops.notification.listeners.HOResourceReminderDecorator"
}

**Additional Topics:** Resources and Configuration, Events and Handlers, Python API and Object Model, Social Features and Communication

### holiday_ops.notification.listeners.HOResourceReminderDecorator.getGroup

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "holiday_ops.notification.listeners.HOResourceReminderDecorator"
}

**Additional Topics:** Events and Handlers, Python API and Object Model, Resources and Configuration, Social Features and Communication

### holiday_ops.notification.listeners.HOResourceReminderDecorator.getType

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "holiday_ops.notification.listeners.HOResourceReminderDecorator"
}

**Additional Topics:** Events and Handlers, Python API and Object Model, Resources and Configuration, Social Features and Communication

### holiday_ops.notification.listeners.HOResourceReminderListener

- Type: class
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "attribute_count": 13, 
  "attribute_names": [
    "MSG_ID", 
    "_HOResourceReminderListener__friendController", 
    "_HOResourceReminderListener__hoController", 
    "_HOResourceReminderListener__settingsCore", 
    "_HOResourceReminderListener__tryNotify", 
    "_createDecorator", 
    "_createNotificationData", 
    "createCtx", 
    "start", 
    "stop"
  ], 
  "bases": [
    "notification.listeners.BaseReminderListener"
  ]
}

**Additional Topics:** Events and Handlers, Resources and Configuration, Social Features and Communication

### holiday_ops.notification.listeners.HOResourceReminderListener._HOResourceReminderListener__tryNotify

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "holiday_ops.notification.listeners.HOResourceReminderListener"
}

**Additional Topics:** Events and Handlers, Resources and Configuration, Social Features and Communication

### holiday_ops.notification.listeners.HOResourceReminderListener._createDecorator

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, data)

**Attributes and Metadata (JSON):**

{
  "owner_class": "holiday_ops.notification.listeners.HOResourceReminderListener"
}

**Additional Topics:** Events and Handlers, Python API and Object Model, Resources and Configuration, Social Features and Communication

### holiday_ops.notification.listeners.HOResourceReminderListener._createNotificationData

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, **ctx)

**Attributes and Metadata (JSON):**

{
  "owner_class": "holiday_ops.notification.listeners.HOResourceReminderListener"
}

**Additional Topics:** Events and Handlers, Resources and Configuration, Social Features and Communication

### holiday_ops.notification.listeners.HOResourceReminderListener.createCtx

- Type: method
- Evidence Levels: CONFIRMED
- Signature: ()

**Attributes and Metadata (JSON):**

{
  "owner_class": "holiday_ops.notification.listeners.HOResourceReminderListener"
}

**Additional Topics:** Events and Handlers, Resources and Configuration, Social Features and Communication

### holiday_ops.notification.listeners.HOResourceReminderListener.start

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, model)

**Attributes and Metadata (JSON):**

{
  "owner_class": "holiday_ops.notification.listeners.HOResourceReminderListener"
}

**Additional Topics:** Events and Handlers, Resources and Configuration, Social Features and Communication

### holiday_ops.notification.listeners.HOResourceReminderListener.stop

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "holiday_ops.notification.listeners.HOResourceReminderListener"
}

**Additional Topics:** Events and Handlers, Resources and Configuration, Social Features and Communication

### holiday_ops.notification.listeners.HOSackOwnerReminderDecorator

- Type: class
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "attribute_count": 7, 
  "attribute_names": [
    "_HOSackOwnerReminderDecorator__makeEntity", 
    "_HOSackOwnerReminderDecorator__makeSettings", 
    "getGroup", 
    "getType"
  ], 
  "bases": [
    "holiday_ops.notification.decorators.HOMessageButtonDecorator"
  ]
}

**Additional Topics:** Events and Handlers, Python API and Object Model, Social Features and Communication

### holiday_ops.notification.listeners.HOSackOwnerReminderDecorator._HOSackOwnerReminderDecorator__makeEntity

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "holiday_ops.notification.listeners.HOSackOwnerReminderDecorator"
}

**Additional Topics:** BigWorld Engine, Entities and Components, Events and Handlers, Python API and Object Model

### holiday_ops.notification.listeners.HOSackOwnerReminderDecorator._HOSackOwnerReminderDecorator__makeSettings

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "holiday_ops.notification.listeners.HOSackOwnerReminderDecorator"
}

**Additional Topics:** Events and Handlers, Python API and Object Model, Resources and Configuration, Social Features and Communication

### holiday_ops.notification.listeners.HOSackOwnerReminderDecorator.getGroup

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "holiday_ops.notification.listeners.HOSackOwnerReminderDecorator"
}

**Additional Topics:** Events and Handlers, Python API and Object Model, Social Features and Communication

### holiday_ops.notification.listeners.HOSackOwnerReminderDecorator.getType

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "holiday_ops.notification.listeners.HOSackOwnerReminderDecorator"
}

**Additional Topics:** Events and Handlers, Python API and Object Model, Social Features and Communication

### holiday_ops.notification.listeners.HOSackOwnerReminderListener

- Type: class
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "attribute_count": 11, 
  "attribute_names": [
    "MSG_ID", 
    "_HOSackOwnerReminderListener__eventsCache", 
    "_HOSackOwnerReminderListener__hoController", 
    "_HOSackOwnerReminderListener__isSackOwnerAvailable", 
    "_HOSackOwnerReminderListener__tryNotify", 
    "_createDecorator", 
    "start", 
    "stop"
  ], 
  "bases": [
    "notification.listeners.BaseReminderListener"
  ]
}

**Additional Topics:** Events and Handlers, Social Features and Communication

### holiday_ops.notification.listeners.HOSackOwnerReminderListener._HOSackOwnerReminderListener__isSackOwnerAvailable

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "holiday_ops.notification.listeners.HOSackOwnerReminderListener"
}

**Additional Topics:** Events and Handlers, Social Features and Communication

### holiday_ops.notification.listeners.HOSackOwnerReminderListener._HOSackOwnerReminderListener__tryNotify

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, *_)

**Attributes and Metadata (JSON):**

{
  "owner_class": "holiday_ops.notification.listeners.HOSackOwnerReminderListener"
}

**Additional Topics:** Events and Handlers, Social Features and Communication

### holiday_ops.notification.listeners.HOSackOwnerReminderListener._createDecorator

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, data)

**Attributes and Metadata (JSON):**

{
  "owner_class": "holiday_ops.notification.listeners.HOSackOwnerReminderListener"
}

**Additional Topics:** Events and Handlers, Python API and Object Model, Social Features and Communication

### holiday_ops.notification.listeners.HOSackOwnerReminderListener.start

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, model)

**Attributes and Metadata (JSON):**

{
  "owner_class": "holiday_ops.notification.listeners.HOSackOwnerReminderListener"
}

**Additional Topics:** Events and Handlers, Social Features and Communication

### holiday_ops.notification.listeners.HOSackOwnerReminderListener.stop

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "holiday_ops.notification.listeners.HOSackOwnerReminderListener"
}

**Additional Topics:** Events and Handlers, Social Features and Communication

### holiday_ops.notification.listeners.HOWidgetTopMenu

- Type: class
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "attribute_count": 14, 
  "attribute_names": [
    "ALL_FRIEND_HANGAR", 
    "ALL_PLAYER_HANGAR", 
    "CHALLENGE", 
    "FRIENDS", 
    "FRIEND_CHALLENGE", 
    "FRIEND_GLADE", 
    "GIFT_MACHINE", 
    "GLADE", 
    "MARKETPLACE", 
    "REWARDS"
  ], 
  "bases": [
    "__builtin__.object"
  ]
}

**Additional Topics:** Events and Handlers, User Interface, Social Features and Communication

### holiday_ops.notification.listeners.HolidayOps

- Type: class
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "attribute_count": 31, 
  "attribute_names": [
    "HO_BANNER_FIRST_APPEARANCE_TIMESTAMP", 
    "HO_CELEBRITY_ADV_QUESTS_VISITED_MASK", 
    "HO_CELEBRITY_DAY_QUESTS_COMPLETED_MASK", 
    "HO_CELEBRITY_DAY_QUESTS_VISITED_MASK", 
    "HO_CHALLENGE_LAST_QUEST_COMPLETION_COUNT", 
    "HO_DAILY_QUESTS_VISITED", 
    "HO_FRIENDS_BANNER_SHOWN", 
    "HO_GIFT_MACHINE_BUY_TOKEN_VISITED", 
    "HO_GIFT_MACHINE_HINT_VISIBLE", 
    "HO_GUEST_ACTIVITY_SHOWN", 
    "HO_IS_HEADQUARTER_VISITED", 
    "HO_LAST_SEEN_COLLECTING_NOTIFY_TIME", 
    "HO_LAST_SEEN_FRIENDS_NOTIFY_TIME", 
    "HO_LAST_SEEN_NO_FRIENDS_NOTIFY_TIME", 
    "HO_MARKET_PLACE_PAGE_VISITED", 
    "HO_MAX_LEVEL_MESSAGE_CLOSE", 
    "HO_NO_FRIENDS_PAGE_RESET_TIME", 
    "HO_RESOURCE_COLLECTING_AVAILABLE", 
    "HO_RESOURCE_FRIENDS_COLLECTING_AVAILABLE", 
    "HO_REWARD_KIT_OPEN", 
    "HO_SACK_INFO_LAST_SELECTED", 
    "HO_SACK_INFO_VISITED", 
    "HO_SACK_OWNER_PAGE_VISITED", 
    "HO_SOMETHING_VISITED_TIMESTAMP", 
    "IS_MARKETPLACE_TUTORIAL_VISITED", 
    "MARKETPLACE_BANNER_VISIBLE", 
    "SETTINGS"
  ], 
  "bases": [
    "__builtin__.object"
  ]
}

**Additional Topics:** Events and Handlers, Social Features and Communication

### holiday_ops.notification.listeners.HolidayOpsObserver

- Type: class
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "attribute_count": 9, 
  "attribute_names": [
    "clear", 
    "isObservingState", 
    "onEnterState", 
    "onExitState"
  ], 
  "bases": [
    "frameworks_common.state_machine.observers.BaseStateObserver"
  ]
}

**Additional Topics:** Events and Handlers, Client-Server Communication, Social Features and Communication

### holiday_ops.notification.listeners.HolidayOpsObserver.clear

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "holiday_ops.notification.listeners.HolidayOpsObserver"
}

**Additional Topics:** Events and Handlers, Client-Server Communication, Social Features and Communication

### holiday_ops.notification.listeners.HolidayOpsObserver.isObservingState

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, state)

**Attributes and Metadata (JSON):**

{
  "owner_class": "holiday_ops.notification.listeners.HolidayOpsObserver"
}

**Additional Topics:** Events and Handlers, Client-Server Communication, Social Features and Communication

### holiday_ops.notification.listeners.HolidayOpsObserver.onEnterState

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, state, event)

**Attributes and Metadata (JSON):**

{
  "owner_class": "holiday_ops.notification.listeners.HolidayOpsObserver"
}

**Additional Topics:** Events and Handlers, Client-Server Communication, Social Features and Communication

### holiday_ops.notification.listeners.HolidayOpsObserver.onExitState

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, state, event)

**Attributes and Metadata (JSON):**

{
  "owner_class": "holiday_ops.notification.listeners.HolidayOpsObserver"
}

**Additional Topics:** Events and Handlers, Client-Server Communication, Social Features and Communication

### holiday_ops.notification.listeners.IEventsCache

- Type: class
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "attribute_count": 67, 
  "attribute_names": [
    "clear", 
    "dailyQuests", 
    "fini", 
    "getActionEntities", 
    "getActions", 
    "getActiveQuests", 
    "getAdvisableQuests", 
    "getAffectedAction", 
    "getAllEvents", 
    "getAllQuests", 
    "getAnnouncedActions", 
    "getBalancedSquadBounds", 
    "getBattleQuests", 
    "getBoosterAction", 
    "getCompensation", 
    "getCurrentEvents", 
    "getDailyEpicQuest", 
    "getDailyQuests", 
    "getEconomicsAction", 
    "getEvents", 
    "getFutureEvents", 
    "getGroups", 
    "getHiddenQuests", 
    "getItemAction", 
    "getLobbyHeaderTabCounter", 
    "getLockedPersonalMissions", 
    "getLockedQuestTypes", 
    "getMotiveQuests", 
    "getPersonalMissions", 
    "getPremiumQuests", 
    "getProgressiveReward", 
    "getQuestByID", 
    "getQuests", 
    "getQuestsByIDs", 
    "getQuestsByTokenBonus", 
    "getQuestsByTokenRequirement", 
    "getQuestsDossierBonuses", 
    "getRankedQuests", 
    "getRentAction", 
    "getSquadBonusLevelDistance", 
    "getSquadPenaltyLevelDistance", 
    "getSquadXPFactor", 
    "getSquadZeroBonuses", 
    "getUngroupedBasicQuestByID", 
    "getWeeklyQuests", 
    "hasQuestDelayedRewards", 
    "init", 
    "isBalancedSquadEnabled", 
    "isSquadXpFactorsEnabled", 
    "isStarted", 
    "onEventsVisited", 
    "onPMSyncCompleted", 
    "onPersonalQuestsVisited", 
    "onProfileVisited", 
    "onProgressUpdated", 
    "onSyncCompleted", 
    "onSyncStarted", 
    "prefetcher", 
    "questsProgress", 
    "start", 
    "stop", 
    "update", 
    "waitForSync"
  ], 
  "bases": [
    "__builtin__.object"
  ]
}

**Additional Topics:** Events and Handlers, Social Features and Communication

### holiday_ops.notification.listeners.IEventsCache.clear

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "holiday_ops.notification.listeners.IEventsCache"
}

**Additional Topics:** Events and Handlers, Social Features and Communication

### holiday_ops.notification.listeners.IEventsCache.dailyQuests

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "holiday_ops.notification.listeners.IEventsCache"
}

**Additional Topics:** Events and Handlers, Missions and Objectives, Social Features and Communication

### holiday_ops.notification.listeners.IEventsCache.fini

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "holiday_ops.notification.listeners.IEventsCache"
}

**Additional Topics:** Events and Handlers, Social Features and Communication

### holiday_ops.notification.listeners.IEventsCache.getActionEntities

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "holiday_ops.notification.listeners.IEventsCache"
}

**Additional Topics:** Events and Handlers, Social Features and Communication

### holiday_ops.notification.listeners.IEventsCache.getActions

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "holiday_ops.notification.listeners.IEventsCache"
}

**Additional Topics:** Events and Handlers, Social Features and Communication

### holiday_ops.notification.listeners.IEventsCache.getActiveQuests

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "holiday_ops.notification.listeners.IEventsCache"
}

**Additional Topics:** Events and Handlers, Missions and Objectives, Social Features and Communication

### holiday_ops.notification.listeners.IEventsCache.getAdvisableQuests

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "holiday_ops.notification.listeners.IEventsCache"
}

**Additional Topics:** Events and Handlers, Missions and Objectives, Social Features and Communication

### holiday_ops.notification.listeners.IEventsCache.getAffectedAction

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, item)

**Attributes and Metadata (JSON):**

{
  "owner_class": "holiday_ops.notification.listeners.IEventsCache"
}

**Additional Topics:** Events and Handlers, Social Features and Communication

### holiday_ops.notification.listeners.IEventsCache.getAllEvents

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "holiday_ops.notification.listeners.IEventsCache"
}

**Additional Topics:** Events and Handlers, Social Features and Communication

### holiday_ops.notification.listeners.IEventsCache.getAllQuests

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "holiday_ops.notification.listeners.IEventsCache"
}

**Additional Topics:** Events and Handlers, Missions and Objectives, Social Features and Communication

### holiday_ops.notification.listeners.IEventsCache.getAnnouncedActions

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "holiday_ops.notification.listeners.IEventsCache"
}

**Additional Topics:** Events and Handlers, Social Features and Communication

### holiday_ops.notification.listeners.IEventsCache.getBalancedSquadBounds

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "holiday_ops.notification.listeners.IEventsCache"
}

**Additional Topics:** Events and Handlers, Social Features and Communication

### holiday_ops.notification.listeners.IEventsCache.getBattleQuests

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "holiday_ops.notification.listeners.IEventsCache"
}

**Additional Topics:** Events and Handlers, Battle Logic, Missions and Objectives, Social Features and Communication

### holiday_ops.notification.listeners.IEventsCache.getBoosterAction

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "holiday_ops.notification.listeners.IEventsCache"
}

**Additional Topics:** Events and Handlers, Social Features and Communication

### holiday_ops.notification.listeners.IEventsCache.getCompensation

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, tokenID)

**Attributes and Metadata (JSON):**

{
  "owner_class": "holiday_ops.notification.listeners.IEventsCache"
}

**Additional Topics:** Events and Handlers, Social Features and Communication

### holiday_ops.notification.listeners.IEventsCache.getCurrentEvents

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "holiday_ops.notification.listeners.IEventsCache"
}

**Additional Topics:** Events and Handlers, Social Features and Communication

### holiday_ops.notification.listeners.IEventsCache.getDailyEpicQuest

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "holiday_ops.notification.listeners.IEventsCache"
}

**Additional Topics:** Events and Handlers, Missions and Objectives, Social Features and Communication

### holiday_ops.notification.listeners.IEventsCache.getDailyQuests

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "holiday_ops.notification.listeners.IEventsCache"
}

**Additional Topics:** Events and Handlers, Missions and Objectives, Social Features and Communication

### holiday_ops.notification.listeners.IEventsCache.getEconomicsAction

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, name)

**Attributes and Metadata (JSON):**

{
  "owner_class": "holiday_ops.notification.listeners.IEventsCache"
}

**Additional Topics:** Events and Handlers, Social Features and Communication

### holiday_ops.notification.listeners.IEventsCache.getEvents

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "holiday_ops.notification.listeners.IEventsCache"
}

**Additional Topics:** Events and Handlers, Social Features and Communication

### holiday_ops.notification.listeners.IEventsCache.getFutureEvents

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "holiday_ops.notification.listeners.IEventsCache"
}

**Additional Topics:** Events and Handlers, Social Features and Communication

### holiday_ops.notification.listeners.IEventsCache.getGroups

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "holiday_ops.notification.listeners.IEventsCache"
}

**Additional Topics:** Events and Handlers, Social Features and Communication

### holiday_ops.notification.listeners.IEventsCache.getHiddenQuests

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "holiday_ops.notification.listeners.IEventsCache"
}

**Additional Topics:** Events and Handlers, Missions and Objectives, Social Features and Communication

### holiday_ops.notification.listeners.IEventsCache.getItemAction

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "holiday_ops.notification.listeners.IEventsCache"
}

**Additional Topics:** Events and Handlers, Social Features and Communication

### holiday_ops.notification.listeners.IEventsCache.getLobbyHeaderTabCounter

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "holiday_ops.notification.listeners.IEventsCache"
}

**Additional Topics:** Events and Handlers, Statistics and Analytics, Social Features and Communication

### holiday_ops.notification.listeners.IEventsCache.getLockedPersonalMissions

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "holiday_ops.notification.listeners.IEventsCache"
}

**Additional Topics:** Events and Handlers, Missions and Objectives, Social Features and Communication

### holiday_ops.notification.listeners.IEventsCache.getLockedQuestTypes

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, branch)

**Attributes and Metadata (JSON):**

{
  "owner_class": "holiday_ops.notification.listeners.IEventsCache"
}

**Additional Topics:** Events and Handlers, Missions and Objectives, Social Features and Communication

### holiday_ops.notification.listeners.IEventsCache.getMotiveQuests

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "holiday_ops.notification.listeners.IEventsCache"
}

**Additional Topics:** Events and Handlers, Missions and Objectives, Social Features and Communication

### holiday_ops.notification.listeners.IEventsCache.getPersonalMissions

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "holiday_ops.notification.listeners.IEventsCache"
}

**Additional Topics:** Events and Handlers, Missions and Objectives, Social Features and Communication

### holiday_ops.notification.listeners.IEventsCache.getPremiumQuests

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "holiday_ops.notification.listeners.IEventsCache"
}

**Additional Topics:** Events and Handlers, Missions and Objectives, Social Features and Communication, Store and Purchases

### holiday_ops.notification.listeners.IEventsCache.getProgressiveReward

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "holiday_ops.notification.listeners.IEventsCache"
}

**Additional Topics:** Events and Handlers, Progression and Economy, Social Features and Communication

### holiday_ops.notification.listeners.IEventsCache.getQuestByID

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, qID)

**Attributes and Metadata (JSON):**

{
  "owner_class": "holiday_ops.notification.listeners.IEventsCache"
}

**Additional Topics:** Events and Handlers, Missions and Objectives, Social Features and Communication

### holiday_ops.notification.listeners.IEventsCache.getQuests

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "holiday_ops.notification.listeners.IEventsCache"
}

**Additional Topics:** Events and Handlers, Missions and Objectives, Social Features and Communication

### holiday_ops.notification.listeners.IEventsCache.getQuestsByIDs

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, qIDs)

**Attributes and Metadata (JSON):**

{
  "owner_class": "holiday_ops.notification.listeners.IEventsCache"
}

**Additional Topics:** Events and Handlers, Missions and Objectives, Social Features and Communication

### holiday_ops.notification.listeners.IEventsCache.getQuestsByTokenBonus

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, token)

**Attributes and Metadata (JSON):**

{
  "owner_class": "holiday_ops.notification.listeners.IEventsCache"
}

**Additional Topics:** Events and Handlers, Missions and Objectives, Social Features and Communication

### holiday_ops.notification.listeners.IEventsCache.getQuestsByTokenRequirement

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, token)

**Attributes and Metadata (JSON):**

{
  "owner_class": "holiday_ops.notification.listeners.IEventsCache"
}

**Additional Topics:** Events and Handlers, Missions and Objectives, Social Features and Communication

### holiday_ops.notification.listeners.IEventsCache.getQuestsDossierBonuses

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "holiday_ops.notification.listeners.IEventsCache"
}

**Additional Topics:** Events and Handlers, Missions and Objectives, Social Features and Communication

### holiday_ops.notification.listeners.IEventsCache.getRankedQuests

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "holiday_ops.notification.listeners.IEventsCache"
}

**Additional Topics:** Events and Handlers, Battle Modes and Scenarios, Missions and Objectives, Social Features and Communication

### holiday_ops.notification.listeners.IEventsCache.getRentAction

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, item, rentPackage)

**Attributes and Metadata (JSON):**

{
  "owner_class": "holiday_ops.notification.listeners.IEventsCache"
}

**Additional Topics:** Events and Handlers, Social Features and Communication

### holiday_ops.notification.listeners.IEventsCache.getSquadBonusLevelDistance

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "holiday_ops.notification.listeners.IEventsCache"
}

**Additional Topics:** Events and Handlers, Social Features and Communication

### holiday_ops.notification.listeners.IEventsCache.getSquadPenaltyLevelDistance

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "holiday_ops.notification.listeners.IEventsCache"
}

**Additional Topics:** Events and Handlers, Social Features and Communication

### holiday_ops.notification.listeners.IEventsCache.getSquadXPFactor

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "holiday_ops.notification.listeners.IEventsCache"
}

**Additional Topics:** Events and Handlers, Social Features and Communication

### holiday_ops.notification.listeners.IEventsCache.getSquadZeroBonuses

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "holiday_ops.notification.listeners.IEventsCache"
}

**Additional Topics:** Events and Handlers, Social Features and Communication

### holiday_ops.notification.listeners.IEventsCache.getUngroupedBasicQuestByID

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, qID)

**Attributes and Metadata (JSON):**

{
  "owner_class": "holiday_ops.notification.listeners.IEventsCache"
}

**Additional Topics:** Events and Handlers, Missions and Objectives, Social Features and Communication

### holiday_ops.notification.listeners.IEventsCache.getWeeklyQuests

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "holiday_ops.notification.listeners.IEventsCache"
}

**Additional Topics:** Events and Handlers, Missions and Objectives, Social Features and Communication

### holiday_ops.notification.listeners.IEventsCache.hasQuestDelayedRewards

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, questID)

**Attributes and Metadata (JSON):**

{
  "owner_class": "holiday_ops.notification.listeners.IEventsCache"
}

**Additional Topics:** Events and Handlers, Missions and Objectives, Progression and Economy, Social Features and Communication

### holiday_ops.notification.listeners.IEventsCache.init

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "holiday_ops.notification.listeners.IEventsCache"
}

**Additional Topics:** Events and Handlers, Social Features and Communication

### holiday_ops.notification.listeners.IEventsCache.isBalancedSquadEnabled

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "holiday_ops.notification.listeners.IEventsCache"
}

**Additional Topics:** Events and Handlers, Social Features and Communication

### holiday_ops.notification.listeners.IEventsCache.isSquadXpFactorsEnabled

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "holiday_ops.notification.listeners.IEventsCache"
}

**Additional Topics:** Events and Handlers, Social Features and Communication

### holiday_ops.notification.listeners.IEventsCache.isStarted

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "holiday_ops.notification.listeners.IEventsCache"
}

**Additional Topics:** Events and Handlers, Social Features and Communication

### holiday_ops.notification.listeners.IEventsCache.prefetcher

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "holiday_ops.notification.listeners.IEventsCache"
}

**Additional Topics:** Events and Handlers, Social Features and Communication

### holiday_ops.notification.listeners.IEventsCache.questsProgress

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "holiday_ops.notification.listeners.IEventsCache"
}

**Additional Topics:** Events and Handlers, Missions and Objectives, Social Features and Communication

### holiday_ops.notification.listeners.IEventsCache.start

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "holiday_ops.notification.listeners.IEventsCache"
}

**Additional Topics:** Events and Handlers, Social Features and Communication

### holiday_ops.notification.listeners.IEventsCache.stop

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "holiday_ops.notification.listeners.IEventsCache"
}

**Additional Topics:** Events and Handlers, Social Features and Communication

### holiday_ops.notification.listeners.IEventsCache.update

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "holiday_ops.notification.listeners.IEventsCache"
}

**Additional Topics:** Events and Handlers, Social Features and Communication

### holiday_ops.notification.listeners.IEventsCache.waitForSync

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "holiday_ops.notification.listeners.IEventsCache"
}

**Additional Topics:** Events and Handlers, Client-Server Communication, Social Features and Communication

### holiday_ops.notification.listeners.IFriendServiceController

- Type: class
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "attribute_count": 27, 
  "attribute_names": [
    "addBestFriend", 
    "bestFriendList", 
    "collectFriendResources", 
    "deleteBestFriend", 
    "enterFriendHangar", 
    "friendHangarSpaId", 
    "friendList", 
    "getBestFriendsResourceData", 
    "getFriendCollectingCooldownTime", 
    "getFriendName", 
    "getFriendState", 
    "getFriendTokens", 
    "hasBeenUpdatedOnce", 
    "isFriendOnline", 
    "isInFriendHangar", 
    "isServiceEnabled", 
    "leaveFriendHangar", 
    "maxBestFriendsCount", 
    "onBestFriendsUpdated", 
    "onFriendHangarEnter", 
    "onFriendHangarExit", 
    "onFriendServiceStateChanged", 
    "onSwitchFriendCollectingState", 
    "preLeaveFriendHangar", 
    "updateFriendList"
  ], 
  "bases": [
    "skeletons.gui.game_control.IGameController"
  ]
}

**Additional Topics:** Social Features and Communication, Entities and Components, Events and Handlers

### holiday_ops.notification.listeners.IFriendServiceController.addBestFriend

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, spaId)

**Attributes and Metadata (JSON):**

{
  "owner_class": "holiday_ops.notification.listeners.IFriendServiceController"
}

**Additional Topics:** Social Features and Communication, Entities and Components, Events and Handlers

### holiday_ops.notification.listeners.IFriendServiceController.bestFriendList

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "holiday_ops.notification.listeners.IFriendServiceController"
}

**Additional Topics:** Social Features and Communication, Entities and Components, Events and Handlers

### holiday_ops.notification.listeners.IFriendServiceController.collectFriendResources

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "holiday_ops.notification.listeners.IFriendServiceController"
}

**Additional Topics:** Resources and Configuration, Social Features and Communication, Entities and Components, Events and Handlers

### holiday_ops.notification.listeners.IFriendServiceController.deleteBestFriend

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, spaId)

**Attributes and Metadata (JSON):**

{
  "owner_class": "holiday_ops.notification.listeners.IFriendServiceController"
}

**Additional Topics:** Social Features and Communication, Entities and Components, Events and Handlers

### holiday_ops.notification.listeners.IFriendServiceController.enterFriendHangar

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (*args, **kwargs)

**Attributes and Metadata (JSON):**

{
  "owner_class": "holiday_ops.notification.listeners.IFriendServiceController"
}

**Additional Topics:** Social Features and Communication, Entities and Components, Events and Handlers, Hangar and Garage

### holiday_ops.notification.listeners.IFriendServiceController.friendHangarSpaId

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "holiday_ops.notification.listeners.IFriendServiceController"
}

**Additional Topics:** Social Features and Communication, Entities and Components, Events and Handlers, Hangar and Garage

### holiday_ops.notification.listeners.IFriendServiceController.friendList

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "holiday_ops.notification.listeners.IFriendServiceController"
}

**Additional Topics:** Social Features and Communication, Entities and Components, Events and Handlers

### holiday_ops.notification.listeners.IFriendServiceController.getBestFriendsResourceData

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "holiday_ops.notification.listeners.IFriendServiceController"
}

**Additional Topics:** Social Features and Communication, Entities and Components, Events and Handlers, Resources and Configuration

### holiday_ops.notification.listeners.IFriendServiceController.getFriendCollectingCooldownTime

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "holiday_ops.notification.listeners.IFriendServiceController"
}

**Additional Topics:** Social Features and Communication, Entities and Components, Events and Handlers

### holiday_ops.notification.listeners.IFriendServiceController.getFriendName

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, spaId)

**Attributes and Metadata (JSON):**

{
  "owner_class": "holiday_ops.notification.listeners.IFriendServiceController"
}

**Additional Topics:** Social Features and Communication, Entities and Components, Events and Handlers

### holiday_ops.notification.listeners.IFriendServiceController.getFriendState

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "holiday_ops.notification.listeners.IFriendServiceController"
}

**Additional Topics:** Social Features and Communication, Entities and Components, Events and Handlers

### holiday_ops.notification.listeners.IFriendServiceController.getFriendTokens

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "holiday_ops.notification.listeners.IFriendServiceController"
}

**Additional Topics:** Social Features and Communication, Entities and Components, Events and Handlers

### holiday_ops.notification.listeners.IFriendServiceController.hasBeenUpdatedOnce

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "holiday_ops.notification.listeners.IFriendServiceController"
}

**Additional Topics:** Social Features and Communication, Entities and Components, Events and Handlers

### holiday_ops.notification.listeners.IFriendServiceController.isFriendOnline

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, spaId)

**Attributes and Metadata (JSON):**

{
  "owner_class": "holiday_ops.notification.listeners.IFriendServiceController"
}

**Additional Topics:** Social Features and Communication, Entities and Components, Events and Handlers

### holiday_ops.notification.listeners.IFriendServiceController.isInFriendHangar

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "holiday_ops.notification.listeners.IFriendServiceController"
}

**Additional Topics:** Social Features and Communication, Entities and Components, Events and Handlers, Hangar and Garage

### holiday_ops.notification.listeners.IFriendServiceController.isServiceEnabled

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "holiday_ops.notification.listeners.IFriendServiceController"
}

**Additional Topics:** Social Features and Communication, Entities and Components, Events and Handlers

### holiday_ops.notification.listeners.IFriendServiceController.leaveFriendHangar

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "holiday_ops.notification.listeners.IFriendServiceController"
}

**Additional Topics:** Social Features and Communication, Entities and Components, Events and Handlers, Hangar and Garage

### holiday_ops.notification.listeners.IFriendServiceController.maxBestFriendsCount

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "holiday_ops.notification.listeners.IFriendServiceController"
}

**Additional Topics:** Social Features and Communication, Entities and Components, Events and Handlers

### holiday_ops.notification.listeners.IFriendServiceController.preLeaveFriendHangar

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "holiday_ops.notification.listeners.IFriendServiceController"
}

**Additional Topics:** Social Features and Communication, Entities and Components, Events and Handlers, Hangar and Garage

### holiday_ops.notification.listeners.IFriendServiceController.updateFriendList

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (*args, **kwargs)

**Attributes and Metadata (JSON):**

{
  "owner_class": "holiday_ops.notification.listeners.IFriendServiceController"
}

**Additional Topics:** Social Features and Communication, Entities and Components, Events and Handlers

### holiday_ops.notification.listeners.IHolidayOpsController

- Type: class
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "attribute_count": 69, 
  "attribute_names": [
    "checkForNewToys", 
    "checkForNewToysByType", 
    "checkForNewToysInSlot", 
    "chooseXPBonus", 
    "convertResources", 
    "currencies", 
    "customizationObjects", 
    "getAllCollectedToysId", 
    "getEnvironmentState", 
    "getFirstNonReceivedMarketPlaceCollectionData", 
    "getFriendsResourcesFinishVisited", 
    "getHangToyEffectEnabled", 
    "getHangarEdgeColor", 
    "getHangarNameMask", 
    "getInstalledToyInSlot", 
    "getIsPiggyOpenAnimationTriggered", 
    "getIsResourcesFinishVisited", 
    "getLastViewedTab", 
    "getLevel", 
    "getNumberOfSlotsByType", 
    "getPiggyTokensCount", 
    "getResourceTypeFrom", 
    "getResourceTypeTo", 
    "getSlotDescrs", 
    "getTokenCount", 
    "getToyDescr", 
    "getToysBySlot", 
    "hangToy", 
    "isDogObtainTokenReceived", 
    "isEnabled", 
    "isFinished", 
    "isMaxAtmosphereLevel", 
    "isRestoringSlots", 
    "isSackOwnerTokenReceived", 
    "isSacksMarkerShown", 
    "isSuspended", 
    "isTokenReceived", 
    "onBoughtToy", 
    "onCustomizationObjectLevelUp", 
    "onDataUpdated", 
    "onLevelsUpdated", 
    "onSacksMarkerShow", 
    "onServerSettingsChanged", 
    "onStateChanged", 
    "onStateInitialized", 
    "onUpdateSlots", 
    "onWidgetLevelUpAnimationEnd", 
    "prepareNotifications", 
    "requester", 
    "resourceCollecting", 
    "sacksHelper", 
    "sendSeenToys", 
    "serverSettings", 
    "setCustomizationObjectLevelUp", 
    "setFriendsResourcesFinishVisited", 
    "setHangToyEffectEnabled", 
    "setIsPiggyOpenAnimationTriggered", 
    "setIsResourcesFinishVisited", 
    "setIsSacksMarker", 
    "setLastViewedTab", 
    "setPiggyTokensCount", 
    "setResourceTypeFrom", 
    "setResourceTypeTo", 
    "setSomethingVisited", 
    "setWidgetLevelUpAnimationEnd", 
    "showStateMessage", 
    "surpriseBannerHelper"
  ], 
  "bases": [
    "skeletons.gui.game_control.IFestivityController"
  ]
}

**Additional Topics:** Entities and Components, Events and Handlers, Social Features and Communication

### holiday_ops.notification.listeners.IHolidayOpsController.checkForNewToys

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "holiday_ops.notification.listeners.IHolidayOpsController"
}

**Additional Topics:** Entities and Components, Events and Handlers, Social Features and Communication

### holiday_ops.notification.listeners.IHolidayOpsController.checkForNewToysByType

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, objectType)

**Attributes and Metadata (JSON):**

{
  "owner_class": "holiday_ops.notification.listeners.IHolidayOpsController"
}

**Additional Topics:** Entities and Components, Events and Handlers, Social Features and Communication

### holiday_ops.notification.listeners.IHolidayOpsController.checkForNewToysInSlot

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, slot)

**Attributes and Metadata (JSON):**

{
  "owner_class": "holiday_ops.notification.listeners.IHolidayOpsController"
}

**Additional Topics:** Entities and Components, Events and Handlers, Social Features and Communication

### holiday_ops.notification.listeners.IHolidayOpsController.chooseXPBonus

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, choiceID)

**Attributes and Metadata (JSON):**

{
  "owner_class": "holiday_ops.notification.listeners.IHolidayOpsController"
}

**Additional Topics:** Entities and Components, Events and Handlers, Social Features and Communication

### holiday_ops.notification.listeners.IHolidayOpsController.convertResources

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "holiday_ops.notification.listeners.IHolidayOpsController"
}

**Additional Topics:** Resources and Configuration, Entities and Components, Events and Handlers, Social Features and Communication

### holiday_ops.notification.listeners.IHolidayOpsController.currencies

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "holiday_ops.notification.listeners.IHolidayOpsController"
}

**Additional Topics:** Entities and Components, Events and Handlers, Social Features and Communication

### holiday_ops.notification.listeners.IHolidayOpsController.customizationObjects

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "holiday_ops.notification.listeners.IHolidayOpsController"
}

**Additional Topics:** Vehicle Customization, Entities and Components, Events and Handlers, Hangar and Garage

### holiday_ops.notification.listeners.IHolidayOpsController.getAllCollectedToysId

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "holiday_ops.notification.listeners.IHolidayOpsController"
}

**Additional Topics:** Entities and Components, Events and Handlers, Social Features and Communication

### holiday_ops.notification.listeners.IHolidayOpsController.getEnvironmentState

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "holiday_ops.notification.listeners.IHolidayOpsController"
}

**Additional Topics:** Entities and Components, Events and Handlers, Maps and Environment, Social Features and Communication

### holiday_ops.notification.listeners.IHolidayOpsController.getFirstNonReceivedMarketPlaceCollectionData

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "holiday_ops.notification.listeners.IHolidayOpsController"
}

**Additional Topics:** Entities and Components, Events and Handlers, Social Features and Communication

### holiday_ops.notification.listeners.IHolidayOpsController.getFriendsResourcesFinishVisited

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, spaId)

**Attributes and Metadata (JSON):**

{
  "owner_class": "holiday_ops.notification.listeners.IHolidayOpsController"
}

**Additional Topics:** Resources and Configuration, Social Features and Communication, Entities and Components, Events and Handlers

### holiday_ops.notification.listeners.IHolidayOpsController.getHangToyEffectEnabled

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "holiday_ops.notification.listeners.IHolidayOpsController"
}

**Additional Topics:** Visual Effects, Entities and Components, Events and Handlers, Social Features and Communication

### holiday_ops.notification.listeners.IHolidayOpsController.getHangarEdgeColor

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "holiday_ops.notification.listeners.IHolidayOpsController"
}

**Additional Topics:** Entities and Components, Events and Handlers, Hangar and Garage, Social Features and Communication

### holiday_ops.notification.listeners.IHolidayOpsController.getHangarNameMask

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "holiday_ops.notification.listeners.IHolidayOpsController"
}

**Additional Topics:** Entities and Components, Events and Handlers, Hangar and Garage, Social Features and Communication

### holiday_ops.notification.listeners.IHolidayOpsController.getInstalledToyInSlot

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, slotID)

**Attributes and Metadata (JSON):**

{
  "owner_class": "holiday_ops.notification.listeners.IHolidayOpsController"
}

**Additional Topics:** Entities and Components, Events and Handlers, Social Features and Communication

### holiday_ops.notification.listeners.IHolidayOpsController.getIsPiggyOpenAnimationTriggered

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "holiday_ops.notification.listeners.IHolidayOpsController"
}

**Additional Topics:** Animation, Entities and Components, Events and Handlers, Social Features and Communication

### holiday_ops.notification.listeners.IHolidayOpsController.getIsResourcesFinishVisited

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "holiday_ops.notification.listeners.IHolidayOpsController"
}

**Additional Topics:** Resources and Configuration, Entities and Components, Events and Handlers, Social Features and Communication

### holiday_ops.notification.listeners.IHolidayOpsController.getLastViewedTab

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, menuName)

**Attributes and Metadata (JSON):**

{
  "owner_class": "holiday_ops.notification.listeners.IHolidayOpsController"
}

**Additional Topics:** Entities and Components, Events and Handlers, User Interface, Social Features and Communication

### holiday_ops.notification.listeners.IHolidayOpsController.getLevel

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, level)

**Attributes and Metadata (JSON):**

{
  "owner_class": "holiday_ops.notification.listeners.IHolidayOpsController"
}

**Additional Topics:** Entities and Components, Events and Handlers, Social Features and Communication

### holiday_ops.notification.listeners.IHolidayOpsController.getNumberOfSlotsByType

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, slotType)

**Attributes and Metadata (JSON):**

{
  "owner_class": "holiday_ops.notification.listeners.IHolidayOpsController"
}

**Additional Topics:** Entities and Components, Events and Handlers, Social Features and Communication

### holiday_ops.notification.listeners.IHolidayOpsController.getPiggyTokensCount

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "holiday_ops.notification.listeners.IHolidayOpsController"
}

**Additional Topics:** Entities and Components, Events and Handlers, Social Features and Communication

### holiday_ops.notification.listeners.IHolidayOpsController.getResourceTypeFrom

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "holiday_ops.notification.listeners.IHolidayOpsController"
}

**Additional Topics:** Entities and Components, Events and Handlers, Resources and Configuration, Social Features and Communication

### holiday_ops.notification.listeners.IHolidayOpsController.getResourceTypeTo

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "holiday_ops.notification.listeners.IHolidayOpsController"
}

**Additional Topics:** Entities and Components, Events and Handlers, Resources and Configuration, Social Features and Communication

### holiday_ops.notification.listeners.IHolidayOpsController.getSlotDescrs

- Type: method
- Evidence Levels: CONFIRMED
- Signature: ()

**Attributes and Metadata (JSON):**

{
  "owner_class": "holiday_ops.notification.listeners.IHolidayOpsController"
}

**Additional Topics:** Entities and Components, Events and Handlers, Social Features and Communication

### holiday_ops.notification.listeners.IHolidayOpsController.getTokenCount

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, token)

**Attributes and Metadata (JSON):**

{
  "owner_class": "holiday_ops.notification.listeners.IHolidayOpsController"
}

**Additional Topics:** Entities and Components, Events and Handlers, Social Features and Communication

### holiday_ops.notification.listeners.IHolidayOpsController.getToyDescr

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (toyID)

**Attributes and Metadata (JSON):**

{
  "owner_class": "holiday_ops.notification.listeners.IHolidayOpsController"
}

**Additional Topics:** Entities and Components, Events and Handlers, Social Features and Communication

### holiday_ops.notification.listeners.IHolidayOpsController.getToysBySlot

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, slotID)

**Attributes and Metadata (JSON):**

{
  "owner_class": "holiday_ops.notification.listeners.IHolidayOpsController"
}

**Additional Topics:** Entities and Components, Events and Handlers, Social Features and Communication

### holiday_ops.notification.listeners.IHolidayOpsController.hangToy

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (*args, **kwargs)

**Attributes and Metadata (JSON):**

{
  "owner_class": "holiday_ops.notification.listeners.IHolidayOpsController"
}

**Additional Topics:** Entities and Components, Events and Handlers, Social Features and Communication

### holiday_ops.notification.listeners.IHolidayOpsController.isDogObtainTokenReceived

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "holiday_ops.notification.listeners.IHolidayOpsController"
}

**Additional Topics:** Entities and Components, Events and Handlers, Social Features and Communication

### holiday_ops.notification.listeners.IHolidayOpsController.isEnabled

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "holiday_ops.notification.listeners.IHolidayOpsController"
}

**Additional Topics:** Entities and Components, Events and Handlers, Social Features and Communication

### holiday_ops.notification.listeners.IHolidayOpsController.isFinished

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "holiday_ops.notification.listeners.IHolidayOpsController"
}

**Additional Topics:** Entities and Components, Events and Handlers, Social Features and Communication

### holiday_ops.notification.listeners.IHolidayOpsController.isMaxAtmosphereLevel

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "holiday_ops.notification.listeners.IHolidayOpsController"
}

**Additional Topics:** Entities and Components, Events and Handlers, Social Features and Communication

### holiday_ops.notification.listeners.IHolidayOpsController.isRestoringSlots

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "holiday_ops.notification.listeners.IHolidayOpsController"
}

**Additional Topics:** Entities and Components, Events and Handlers, Social Features and Communication

### holiday_ops.notification.listeners.IHolidayOpsController.isSackOwnerTokenReceived

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "holiday_ops.notification.listeners.IHolidayOpsController"
}

**Additional Topics:** Entities and Components, Events and Handlers, Social Features and Communication

### holiday_ops.notification.listeners.IHolidayOpsController.isSacksMarkerShown

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "holiday_ops.notification.listeners.IHolidayOpsController"
}

**Additional Topics:** Entities and Components, Events and Handlers, Battle Interface and HUD, Social Features and Communication

### holiday_ops.notification.listeners.IHolidayOpsController.isSuspended

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "holiday_ops.notification.listeners.IHolidayOpsController"
}

**Additional Topics:** Entities and Components, Events and Handlers, Social Features and Communication

### holiday_ops.notification.listeners.IHolidayOpsController.isTokenReceived

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, token)

**Attributes and Metadata (JSON):**

{
  "owner_class": "holiday_ops.notification.listeners.IHolidayOpsController"
}

**Additional Topics:** Entities and Components, Events and Handlers, Social Features and Communication

### holiday_ops.notification.listeners.IHolidayOpsController.prepareNotifications

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, tokens)

**Attributes and Metadata (JSON):**

{
  "owner_class": "holiday_ops.notification.listeners.IHolidayOpsController"
}

**Additional Topics:** Entities and Components, Events and Handlers, Social Features and Communication

### holiday_ops.notification.listeners.IHolidayOpsController.requester

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "holiday_ops.notification.listeners.IHolidayOpsController"
}

**Additional Topics:** Client-Server Communication, Entities and Components, Events and Handlers, Missions and Objectives

### holiday_ops.notification.listeners.IHolidayOpsController.resourceCollecting

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "holiday_ops.notification.listeners.IHolidayOpsController"
}

**Additional Topics:** Entities and Components, Events and Handlers, Resources and Configuration, Social Features and Communication

### holiday_ops.notification.listeners.IHolidayOpsController.sacksHelper

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "holiday_ops.notification.listeners.IHolidayOpsController"
}

**Additional Topics:** Entities and Components, Events and Handlers, Social Features and Communication

### holiday_ops.notification.listeners.IHolidayOpsController.sendSeenToys

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, slotID)

**Attributes and Metadata (JSON):**

{
  "owner_class": "holiday_ops.notification.listeners.IHolidayOpsController"
}

**Additional Topics:** Entities and Components, Events and Handlers, Social Features and Communication

### holiday_ops.notification.listeners.IHolidayOpsController.serverSettings

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "holiday_ops.notification.listeners.IHolidayOpsController"
}

**Additional Topics:** Client-Server Communication, Entities and Components, Events and Handlers, Resources and Configuration

### holiday_ops.notification.listeners.IHolidayOpsController.setCustomizationObjectLevelUp

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "holiday_ops.notification.listeners.IHolidayOpsController"
}

**Additional Topics:** Vehicle Customization, Entities and Components, Events and Handlers, Hangar and Garage

### holiday_ops.notification.listeners.IHolidayOpsController.setFriendsResourcesFinishVisited

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, spaId)

**Attributes and Metadata (JSON):**

{
  "owner_class": "holiday_ops.notification.listeners.IHolidayOpsController"
}

**Additional Topics:** Resources and Configuration, Social Features and Communication, Entities and Components, Events and Handlers

### holiday_ops.notification.listeners.IHolidayOpsController.setHangToyEffectEnabled

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, value)

**Attributes and Metadata (JSON):**

{
  "owner_class": "holiday_ops.notification.listeners.IHolidayOpsController"
}

**Additional Topics:** Visual Effects, Entities and Components, Events and Handlers, Social Features and Communication

### holiday_ops.notification.listeners.IHolidayOpsController.setIsPiggyOpenAnimationTriggered

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, isTriggered)

**Attributes and Metadata (JSON):**

{
  "owner_class": "holiday_ops.notification.listeners.IHolidayOpsController"
}

**Additional Topics:** Animation, Entities and Components, Events and Handlers, Social Features and Communication

### holiday_ops.notification.listeners.IHolidayOpsController.setIsResourcesFinishVisited

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, isVisited)

**Attributes and Metadata (JSON):**

{
  "owner_class": "holiday_ops.notification.listeners.IHolidayOpsController"
}

**Additional Topics:** Resources and Configuration, Entities and Components, Events and Handlers, Social Features and Communication

### holiday_ops.notification.listeners.IHolidayOpsController.setIsSacksMarker

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, state)

**Attributes and Metadata (JSON):**

{
  "owner_class": "holiday_ops.notification.listeners.IHolidayOpsController"
}

**Additional Topics:** Entities and Components, Events and Handlers, Battle Interface and HUD, Social Features and Communication

### holiday_ops.notification.listeners.IHolidayOpsController.setLastViewedTab

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, menuName, tabName, isReset)

**Attributes and Metadata (JSON):**

{
  "owner_class": "holiday_ops.notification.listeners.IHolidayOpsController"
}

**Additional Topics:** Entities and Components, Events and Handlers, User Interface, Social Features and Communication

### holiday_ops.notification.listeners.IHolidayOpsController.setPiggyTokensCount

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, amount)

**Attributes and Metadata (JSON):**

{
  "owner_class": "holiday_ops.notification.listeners.IHolidayOpsController"
}

**Additional Topics:** Entities and Components, Events and Handlers, Social Features and Communication

### holiday_ops.notification.listeners.IHolidayOpsController.setResourceTypeFrom

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, resource)

**Attributes and Metadata (JSON):**

{
  "owner_class": "holiday_ops.notification.listeners.IHolidayOpsController"
}

**Additional Topics:** Entities and Components, Events and Handlers, Resources and Configuration, Social Features and Communication

### holiday_ops.notification.listeners.IHolidayOpsController.setResourceTypeTo

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, resource)

**Attributes and Metadata (JSON):**

{
  "owner_class": "holiday_ops.notification.listeners.IHolidayOpsController"
}

**Additional Topics:** Entities and Components, Events and Handlers, Resources and Configuration, Social Features and Communication

### holiday_ops.notification.listeners.IHolidayOpsController.setSomethingVisited

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "holiday_ops.notification.listeners.IHolidayOpsController"
}

**Additional Topics:** Entities and Components, Events and Handlers, Social Features and Communication

### holiday_ops.notification.listeners.IHolidayOpsController.setWidgetLevelUpAnimationEnd

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "holiday_ops.notification.listeners.IHolidayOpsController"
}

**Additional Topics:** Animation, Entities and Components, Events and Handlers, User Interface

### holiday_ops.notification.listeners.IHolidayOpsController.showStateMessage

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "holiday_ops.notification.listeners.IHolidayOpsController"
}

**Additional Topics:** Entities and Components, Events and Handlers, Social Features and Communication

### holiday_ops.notification.listeners.IHolidayOpsController.surpriseBannerHelper

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "holiday_ops.notification.listeners.IHolidayOpsController"
}

**Additional Topics:** Entities and Components, Events and Handlers, Social Features and Communication

### holiday_ops.notification.listeners.IItemsCache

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

### holiday_ops.notification.listeners.IItemsCache.compatVehiclesCache

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "holiday_ops.notification.listeners.IItemsCache"
}

**Additional Topics:** Events and Handlers, Social Features and Communication, Vehicles

### holiday_ops.notification.listeners.IItemsCache.fini

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "holiday_ops.notification.listeners.IItemsCache"
}

**Additional Topics:** Events and Handlers, Social Features and Communication

### holiday_ops.notification.listeners.IItemsCache.init

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "holiday_ops.notification.listeners.IItemsCache"
}

**Additional Topics:** Events and Handlers, Social Features and Communication

### holiday_ops.notification.listeners.IItemsCache.items

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "holiday_ops.notification.listeners.IItemsCache"
}

**Additional Topics:** Events and Handlers, Social Features and Communication

### holiday_ops.notification.listeners.IItemsCache.onDisconnected

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "holiday_ops.notification.listeners.IItemsCache"
}

**Additional Topics:** Events and Handlers, Social Features and Communication

### holiday_ops.notification.listeners.IItemsCache.update

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "holiday_ops.notification.listeners.IItemsCache"
}

**Additional Topics:** Events and Handlers, Social Features and Communication

### holiday_ops.notification.listeners.IItemsCache.waitForSync

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "holiday_ops.notification.listeners.IItemsCache"
}

**Additional Topics:** Client-Server Communication, Events and Handlers, Social Features and Communication

### holiday_ops.notification.listeners.ILobbyContext

- Type: class
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "attribute_count": 38, 
  "attribute_names": [
    "addFightButtonConfirmator", 
    "addHeaderNavigationConfirmator", 
    "addPlatoonCreationConfirmator", 
    "clear", 
    "collectUiStats", 
    "deleteFightButtonConfirmator", 
    "deleteHeaderNavigationConfirmator", 
    "deletePlatoonCreationConfirmator", 
    "getArenaUniqueIDByClientID", 
    "getBattlesCount", 
    "getClanAbbrev", 
    "getClientIDByArenaUniqueID", 
    "getCredentials", 
    "getGuiCtx", 
    "getPeripheryName", 
    "getPlayerFullName", 
    "getRegionCode", 
    "getServerSettings", 
    "isAccountComplete", 
    "isAnotherPeriphery", 
    "isFightButtonPressPossible", 
    "isHeaderNavigationPossible", 
    "isPeripheryAvailable", 
    "isPlatoonCreationPossible", 
    "needLogUXEvents", 
    "onAccountBecomePlayer", 
    "onAccountShowGUI", 
    "onServerSettingsChanged", 
    "setAccountComplete", 
    "setCredentials", 
    "setServerSettings", 
    "update", 
    "updateBattlesCount", 
    "updateGuiCtx"
  ], 
  "bases": [
    "__builtin__.object"
  ]
}

**Additional Topics:** Events and Handlers, Localization and Text, Social Features and Communication

### holiday_ops.notification.listeners.ILobbyContext.addFightButtonConfirmator

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, confirmator)

**Attributes and Metadata (JSON):**

{
  "owner_class": "holiday_ops.notification.listeners.ILobbyContext"
}

**Additional Topics:** Events and Handlers, Localization and Text, Social Features and Communication

### holiday_ops.notification.listeners.ILobbyContext.addHeaderNavigationConfirmator

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, confirmator)

**Attributes and Metadata (JSON):**

{
  "owner_class": "holiday_ops.notification.listeners.ILobbyContext"
}

**Additional Topics:** Events and Handlers, Localization and Text, Social Features and Communication

### holiday_ops.notification.listeners.ILobbyContext.addPlatoonCreationConfirmator

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, confirmator)

**Attributes and Metadata (JSON):**

{
  "owner_class": "holiday_ops.notification.listeners.ILobbyContext"
}

**Additional Topics:** Events and Handlers, Localization and Text, Social Features and Communication

### holiday_ops.notification.listeners.ILobbyContext.clear

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "holiday_ops.notification.listeners.ILobbyContext"
}

**Additional Topics:** Events and Handlers, Localization and Text, Social Features and Communication

### holiday_ops.notification.listeners.ILobbyContext.collectUiStats

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "holiday_ops.notification.listeners.ILobbyContext"
}

**Additional Topics:** Events and Handlers, Localization and Text, Social Features and Communication

### holiday_ops.notification.listeners.ILobbyContext.deleteFightButtonConfirmator

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, confirmator)

**Attributes and Metadata (JSON):**

{
  "owner_class": "holiday_ops.notification.listeners.ILobbyContext"
}

**Additional Topics:** Events and Handlers, Localization and Text, Social Features and Communication

### holiday_ops.notification.listeners.ILobbyContext.deleteHeaderNavigationConfirmator

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, confirmator)

**Attributes and Metadata (JSON):**

{
  "owner_class": "holiday_ops.notification.listeners.ILobbyContext"
}

**Additional Topics:** Events and Handlers, Localization and Text, Social Features and Communication

### holiday_ops.notification.listeners.ILobbyContext.deletePlatoonCreationConfirmator

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, confirmator)

**Attributes and Metadata (JSON):**

{
  "owner_class": "holiday_ops.notification.listeners.ILobbyContext"
}

**Additional Topics:** Events and Handlers, Localization and Text, Social Features and Communication

### holiday_ops.notification.listeners.ILobbyContext.getArenaUniqueIDByClientID

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, clientArenaID)

**Attributes and Metadata (JSON):**

{
  "owner_class": "holiday_ops.notification.listeners.ILobbyContext"
}

**Additional Topics:** Battle Logic, Client-Server Communication, Events and Handlers, Localization and Text

### holiday_ops.notification.listeners.ILobbyContext.getBattlesCount

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "holiday_ops.notification.listeners.ILobbyContext"
}

**Additional Topics:** Battle Logic, Events and Handlers, Localization and Text, Social Features and Communication

### holiday_ops.notification.listeners.ILobbyContext.getClanAbbrev

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, clanInfo)

**Attributes and Metadata (JSON):**

{
  "owner_class": "holiday_ops.notification.listeners.ILobbyContext"
}

**Additional Topics:** Clans and Team Play, Events and Handlers, Localization and Text, Social Features and Communication

### holiday_ops.notification.listeners.ILobbyContext.getClientIDByArenaUniqueID

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, arenaUniqueID)

**Attributes and Metadata (JSON):**

{
  "owner_class": "holiday_ops.notification.listeners.ILobbyContext"
}

**Additional Topics:** Battle Logic, Client-Server Communication, Events and Handlers, Localization and Text

### holiday_ops.notification.listeners.ILobbyContext.getCredentials

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "holiday_ops.notification.listeners.ILobbyContext"
}

**Additional Topics:** Events and Handlers, Localization and Text, Social Features and Communication

### holiday_ops.notification.listeners.ILobbyContext.getGuiCtx

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "holiday_ops.notification.listeners.ILobbyContext"
}

**Additional Topics:** Events and Handlers, Localization and Text, Social Features and Communication

### holiday_ops.notification.listeners.ILobbyContext.getPeripheryName

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "holiday_ops.notification.listeners.ILobbyContext"
}

**Additional Topics:** Events and Handlers, Localization and Text, Social Features and Communication

### holiday_ops.notification.listeners.ILobbyContext.getPlayerFullName

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "holiday_ops.notification.listeners.ILobbyContext"
}

**Additional Topics:** Events and Handlers, Localization and Text, Social Features and Communication

### holiday_ops.notification.listeners.ILobbyContext.getRegionCode

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, dbID)

**Attributes and Metadata (JSON):**

{
  "owner_class": "holiday_ops.notification.listeners.ILobbyContext"
}

**Additional Topics:** Events and Handlers, Localization and Text, Social Features and Communication

### holiday_ops.notification.listeners.ILobbyContext.getServerSettings

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "holiday_ops.notification.listeners.ILobbyContext"
}

**Additional Topics:** Client-Server Communication, Events and Handlers, Localization and Text, Resources and Configuration

### holiday_ops.notification.listeners.ILobbyContext.isAccountComplete

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "holiday_ops.notification.listeners.ILobbyContext"
}

**Additional Topics:** Events and Handlers, Localization and Text, Social Features and Communication

### holiday_ops.notification.listeners.ILobbyContext.isAnotherPeriphery

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, peripheryID)

**Attributes and Metadata (JSON):**

{
  "owner_class": "holiday_ops.notification.listeners.ILobbyContext"
}

**Additional Topics:** Events and Handlers, Localization and Text, Social Features and Communication

### holiday_ops.notification.listeners.ILobbyContext.isFightButtonPressPossible

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "holiday_ops.notification.listeners.ILobbyContext"
}

**Additional Topics:** Events and Handlers, Localization and Text, Social Features and Communication

### holiday_ops.notification.listeners.ILobbyContext.isHeaderNavigationPossible

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "holiday_ops.notification.listeners.ILobbyContext"
}

**Additional Topics:** Events and Handlers, Localization and Text, Social Features and Communication

### holiday_ops.notification.listeners.ILobbyContext.isPeripheryAvailable

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "holiday_ops.notification.listeners.ILobbyContext"
}

**Additional Topics:** Events and Handlers, Localization and Text, Social Features and Communication

### holiday_ops.notification.listeners.ILobbyContext.isPlatoonCreationPossible

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "holiday_ops.notification.listeners.ILobbyContext"
}

**Additional Topics:** Events and Handlers, Localization and Text, Social Features and Communication

### holiday_ops.notification.listeners.ILobbyContext.needLogUXEvents

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "holiday_ops.notification.listeners.ILobbyContext"
}

**Additional Topics:** Events and Handlers, Localization and Text, Social Features and Communication

### holiday_ops.notification.listeners.ILobbyContext.onAccountBecomePlayer

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "holiday_ops.notification.listeners.ILobbyContext"
}

**Additional Topics:** Events and Handlers, Localization and Text, Social Features and Communication

### holiday_ops.notification.listeners.ILobbyContext.onAccountShowGUI

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, ctx)

**Attributes and Metadata (JSON):**

{
  "owner_class": "holiday_ops.notification.listeners.ILobbyContext"
}

**Additional Topics:** Events and Handlers, Localization and Text, Social Features and Communication

### holiday_ops.notification.listeners.ILobbyContext.setAccountComplete

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, isComplete)

**Attributes and Metadata (JSON):**

{
  "owner_class": "holiday_ops.notification.listeners.ILobbyContext"
}

**Additional Topics:** Events and Handlers, Localization and Text, Social Features and Communication

### holiday_ops.notification.listeners.ILobbyContext.setCredentials

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, login, token)

**Attributes and Metadata (JSON):**

{
  "owner_class": "holiday_ops.notification.listeners.ILobbyContext"
}

**Additional Topics:** Events and Handlers, Localization and Text, Social Features and Communication

### holiday_ops.notification.listeners.ILobbyContext.setServerSettings

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, serverSettings)

**Attributes and Metadata (JSON):**

{
  "owner_class": "holiday_ops.notification.listeners.ILobbyContext"
}

**Additional Topics:** Client-Server Communication, Events and Handlers, Localization and Text, Resources and Configuration

### holiday_ops.notification.listeners.ILobbyContext.update

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, diff)

**Attributes and Metadata (JSON):**

{
  "owner_class": "holiday_ops.notification.listeners.ILobbyContext"
}

**Additional Topics:** Events and Handlers, Localization and Text, Social Features and Communication

### holiday_ops.notification.listeners.ILobbyContext.updateBattlesCount

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, battlesCount, epicBattlesCount)

**Attributes and Metadata (JSON):**

{
  "owner_class": "holiday_ops.notification.listeners.ILobbyContext"
}

**Additional Topics:** Battle Logic, Events and Handlers, Localization and Text, Social Features and Communication

### holiday_ops.notification.listeners.ILobbyContext.updateGuiCtx

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, ctx)

**Attributes and Metadata (JSON):**

{
  "owner_class": "holiday_ops.notification.listeners.ILobbyContext"
}

**Additional Topics:** Events and Handlers, Localization and Text, Social Features and Communication

### holiday_ops.notification.listeners.ISettingsCore

- Type: class
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "attribute_count": 29, 
  "attribute_names": [
    "applySetting", 
    "applySettings", 
    "applyStorages", 
    "clear", 
    "clearStorages", 
    "confirmChanges", 
    "fini", 
    "getApplyMethod", 
    "getSetting", 
    "init", 
    "interfaceScale", 
    "isReady", 
    "isSettingChanged", 
    "onOnceOnlyHintsChanged", 
    "onSettingsApplied", 
    "onSettingsChanged", 
    "onSettingsReady", 
    "options", 
    "packSettings", 
    "previewSetting", 
    "revertSettings", 
    "serverSettings", 
    "setOverrideSettings", 
    "storages", 
    "unsetOverrideSettings"
  ], 
  "bases": [
    "__builtin__.object"
  ]
}

**Additional Topics:** Events and Handlers, Resources and Configuration, Social Features and Communication, XML and Game Configuration

### holiday_ops.notification.listeners.ISettingsCore.applySetting

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, key, value)

**Attributes and Metadata (JSON):**

{
  "owner_class": "holiday_ops.notification.listeners.ISettingsCore"
}

**Additional Topics:** Events and Handlers, Resources and Configuration, Social Features and Communication, XML and Game Configuration

### holiday_ops.notification.listeners.ISettingsCore.applySettings

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, diff)

**Attributes and Metadata (JSON):**

{
  "owner_class": "holiday_ops.notification.listeners.ISettingsCore"
}

**Additional Topics:** Events and Handlers, Resources and Configuration, Social Features and Communication, XML and Game Configuration

### holiday_ops.notification.listeners.ISettingsCore.applyStorages

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "holiday_ops.notification.listeners.ISettingsCore"
}

**Additional Topics:** Events and Handlers, Resources and Configuration, Social Features and Communication, XML and Game Configuration

### holiday_ops.notification.listeners.ISettingsCore.clear

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "holiday_ops.notification.listeners.ISettingsCore"
}

**Additional Topics:** Events and Handlers, Resources and Configuration, Social Features and Communication, XML and Game Configuration

### holiday_ops.notification.listeners.ISettingsCore.clearStorages

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "holiday_ops.notification.listeners.ISettingsCore"
}

**Additional Topics:** Events and Handlers, Resources and Configuration, Social Features and Communication, XML and Game Configuration

### holiday_ops.notification.listeners.ISettingsCore.confirmChanges

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, confirmators)

**Attributes and Metadata (JSON):**

{
  "owner_class": "holiday_ops.notification.listeners.ISettingsCore"
}

**Additional Topics:** Events and Handlers, Resources and Configuration, Social Features and Communication, XML and Game Configuration

### holiday_ops.notification.listeners.ISettingsCore.fini

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "holiday_ops.notification.listeners.ISettingsCore"
}

**Additional Topics:** Events and Handlers, Resources and Configuration, Social Features and Communication, XML and Game Configuration

### holiday_ops.notification.listeners.ISettingsCore.getApplyMethod

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, diff)

**Attributes and Metadata (JSON):**

{
  "owner_class": "holiday_ops.notification.listeners.ISettingsCore"
}

**Additional Topics:** Events and Handlers, Resources and Configuration, Social Features and Communication, XML and Game Configuration

### holiday_ops.notification.listeners.ISettingsCore.getSetting

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, name)

**Attributes and Metadata (JSON):**

{
  "owner_class": "holiday_ops.notification.listeners.ISettingsCore"
}

**Additional Topics:** Events and Handlers, Resources and Configuration, Social Features and Communication, XML and Game Configuration

### holiday_ops.notification.listeners.ISettingsCore.init

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "holiday_ops.notification.listeners.ISettingsCore"
}

**Additional Topics:** Events and Handlers, Resources and Configuration, Social Features and Communication, XML and Game Configuration

### holiday_ops.notification.listeners.ISettingsCore.interfaceScale

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "holiday_ops.notification.listeners.ISettingsCore"
}

**Additional Topics:** Events and Handlers, Resources and Configuration, Social Features and Communication, XML and Game Configuration

### holiday_ops.notification.listeners.ISettingsCore.isReady

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "holiday_ops.notification.listeners.ISettingsCore"
}

**Additional Topics:** Events and Handlers, Resources and Configuration, Social Features and Communication, XML and Game Configuration

### holiday_ops.notification.listeners.ISettingsCore.isSettingChanged

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, name, value)

**Attributes and Metadata (JSON):**

{
  "owner_class": "holiday_ops.notification.listeners.ISettingsCore"
}

**Additional Topics:** Events and Handlers, Resources and Configuration, Social Features and Communication, XML and Game Configuration

### holiday_ops.notification.listeners.ISettingsCore.options

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "holiday_ops.notification.listeners.ISettingsCore"
}

**Additional Topics:** Events and Handlers, Resources and Configuration, Social Features and Communication, XML and Game Configuration

### holiday_ops.notification.listeners.ISettingsCore.packSettings

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, names)

**Attributes and Metadata (JSON):**

{
  "owner_class": "holiday_ops.notification.listeners.ISettingsCore"
}

**Additional Topics:** Events and Handlers, Resources and Configuration, Social Features and Communication, XML and Game Configuration

### holiday_ops.notification.listeners.ISettingsCore.previewSetting

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, name, value)

**Attributes and Metadata (JSON):**

{
  "owner_class": "holiday_ops.notification.listeners.ISettingsCore"
}

**Additional Topics:** Events and Handlers, User Interface, Resources and Configuration, Social Features and Communication

### holiday_ops.notification.listeners.ISettingsCore.revertSettings

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "holiday_ops.notification.listeners.ISettingsCore"
}

**Additional Topics:** Events and Handlers, Resources and Configuration, Social Features and Communication, XML and Game Configuration

### holiday_ops.notification.listeners.ISettingsCore.serverSettings

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "holiday_ops.notification.listeners.ISettingsCore"
}

**Additional Topics:** Client-Server Communication, Events and Handlers, Resources and Configuration, Social Features and Communication

### holiday_ops.notification.listeners.ISettingsCore.setOverrideSettings

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, overrideDict, disableStorages)

**Attributes and Metadata (JSON):**

{
  "owner_class": "holiday_ops.notification.listeners.ISettingsCore"
}

**Additional Topics:** Events and Handlers, Resources and Configuration, Social Features and Communication, XML and Game Configuration

### holiday_ops.notification.listeners.ISettingsCore.storages

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "holiday_ops.notification.listeners.ISettingsCore"
}

**Additional Topics:** Events and Handlers, Resources and Configuration, Social Features and Communication, XML and Game Configuration

### holiday_ops.notification.listeners.ISettingsCore.unsetOverrideSettings

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "holiday_ops.notification.listeners.ISettingsCore"
}

**Additional Topics:** Events and Handlers, Resources and Configuration, Social Features and Communication, XML and Game Configuration

### holiday_ops.notification.listeners.LootBoxConfigListener

- Type: class
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "attribute_count": 9, 
  "attribute_names": [
    "_LootBoxConfigListener__itemsCache", 
    "_LootBoxConfigListener__lobbyContext", 
    "_LootBoxConfigListener__onServerSettingsChange", 
    "_LootBoxConfigListener__processSettings", 
    "start", 
    "stop"
  ], 
  "bases": [
    "notification.listeners._NotificationListener"
  ]
}

**Additional Topics:** Events and Handlers, Resources and Configuration, Social Features and Communication

### holiday_ops.notification.listeners.LootBoxConfigListener._LootBoxConfigListener__onServerSettingsChange

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, _)

**Attributes and Metadata (JSON):**

{
  "owner_class": "holiday_ops.notification.listeners.LootBoxConfigListener"
}

**Additional Topics:** Resources and Configuration, Client-Server Communication, Events and Handlers, Social Features and Communication

### holiday_ops.notification.listeners.LootBoxConfigListener._LootBoxConfigListener__processSettings

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "holiday_ops.notification.listeners.LootBoxConfigListener"
}

**Additional Topics:** Resources and Configuration, Events and Handlers, Platform and System Integration, Social Features and Communication

### holiday_ops.notification.listeners.LootBoxConfigListener.start

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, model)

**Attributes and Metadata (JSON):**

{
  "owner_class": "holiday_ops.notification.listeners.LootBoxConfigListener"
}

**Additional Topics:** Events and Handlers, Resources and Configuration, Social Features and Communication

### holiday_ops.notification.listeners.LootBoxConfigListener.stop

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "holiday_ops.notification.listeners.LootBoxConfigListener"
}

**Additional Topics:** Events and Handlers, Resources and Configuration, Social Features and Communication

### holiday_ops.notification.listeners.MARKETPLACE_UNLOCK

- Type: constant
- Evidence Levels: CONFIRMED

**Representation:**

ho:marketplace_unlock

**Attributes and Metadata (JSON):**

{
  "value_type": "__builtin__.str"
}

**Additional Topics:** Events and Handlers, Social Features and Communication

### holiday_ops.notification.listeners.NOTIFICATION_TYPE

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

### holiday_ops.notification.listeners.NewYearLootBoxes

- Type: class
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "attribute_count": 3, 
  "attribute_names": [
    "PREMIUM"
  ], 
  "bases": [
    "shared_utils.CONST_CONTAINER"
  ]
}

**Additional Topics:** Events and Handlers, Social Features and Communication

### holiday_ops.notification.listeners.NotificationPriorityLevel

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

### holiday_ops.notification.listeners.NotificationPriorityLevel.convertFromNC

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (cls, priority)

**Attributes and Metadata (JSON):**

{
  "owner_class": "holiday_ops.notification.listeners.NotificationPriorityLevel"
}

**Additional Topics:** Events and Handlers, Social Features and Communication

### holiday_ops.notification.listeners.R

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

**Additional Topics:** XML and Game Configuration, Events and Handlers, Resources and Configuration, Social Features and Communication

### holiday_ops.notification.listeners.SackOwnerEvent

- Type: class
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "attribute_count": 6, 
  "attribute_names": [
    "END_PURCHASE", 
    "SACK_OWNER_PAGE_VISITED", 
    "START_PURCHASE", 
    "TO_HANGAR"
  ], 
  "bases": [
    "gui.shared.event_bus.SharedEvent"
  ]
}

**Additional Topics:** Events and Handlers, Social Features and Communication

### holiday_ops.notification.listeners._NotificationListener

- Type: class
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "attribute_count": 8, 
  "attribute_names": [
    "request", 
    "start", 
    "stop"
  ], 
  "bases": [
    "__builtin__.object"
  ]
}

**Additional Topics:** Events and Handlers, Social Features and Communication

### holiday_ops.notification.listeners._NotificationListener.request

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "holiday_ops.notification.listeners._NotificationListener"
}

**Additional Topics:** Client-Server Communication, Events and Handlers, Missions and Objectives, Social Features and Communication

### holiday_ops.notification.listeners._NotificationListener.start

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, model)

**Attributes and Metadata (JSON):**

{
  "owner_class": "holiday_ops.notification.listeners._NotificationListener"
}

**Additional Topics:** Events and Handlers, Social Features and Communication

### holiday_ops.notification.listeners._NotificationListener.stop

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "holiday_ops.notification.listeners._NotificationListener"
}

**Additional Topics:** Events and Handlers, Social Features and Communication

### holiday_ops.notification.listeners.adisp_process

- Type: function
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "callable": true
}

**Additional Topics:** Events and Handlers, Platform and System Integration, Social Features and Communication

### holiday_ops.notification.listeners.g_clientUpdateManager

- Type: runtime_instance
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "attribute_count": 2, 
  "attribute_names": [
    {
      "name": "_ClientUpdateManager__handlers", 
      "type": "__builtin__.dict"
    }, 
    {
      "name": "_ClientUpdateManager__removedHandlers", 
      "type": "__builtin__.set"
    }
  ], 
  "class": "gui.ClientUpdateManager._ClientUpdateManager"
}

**Additional Topics:** Client-Server Communication, Events and Handlers, Social Features and Communication

### holiday_ops.notification.listeners.getAvgResourcesByCollecting

- Type: function
- Evidence Levels: CONFIRMED
- Signature: (*args, **kwargs)

**Attributes and Metadata (JSON):**

{
  "callable": true
}

**Additional Topics:** Resources and Configuration, Events and Handlers, Social Features and Communication

### holiday_ops.notification.listeners.getHOResourceCollectingConfig

- Type: function
- Evidence Levels: CONFIRMED
- Signature: (*args, **kwargs)

**Attributes and Metadata (JSON):**

{
  "callable": true
}

**Additional Topics:** Resources and Configuration, Events and Handlers, Social Features and Communication

### holiday_ops.notification.listeners.getHolidayOpsSetting

- Type: function
- Evidence Levels: CONFIRMED
- Signature: (settingName)

**Attributes and Metadata (JSON):**

{
  "callable": true
}

**Additional Topics:** Events and Handlers, Social Features and Communication

### holiday_ops.notification.listeners.getLobbyStateMachine

- Type: function
- Evidence Levels: CONFIRMED
- Signature: ()

**Attributes and Metadata (JSON):**

{
  "callable": true
}

**Additional Topics:** Events and Handlers, Social Features and Communication

### holiday_ops.notification.listeners.isCollectingAvailable

- Type: function
- Evidence Levels: CONFIRMED
- Signature: (*args, **kwargs)

**Attributes and Metadata (JSON):**

{
  "callable": true
}

**Additional Topics:** Events and Handlers, Social Features and Communication

### holiday_ops.notification.listeners.isExtraCollectingAvailable

- Type: function
- Evidence Levels: CONFIRMED
- Signature: (*args, **kwargs)

**Attributes and Metadata (JSON):**

{
  "callable": true
}

**Additional Topics:** Events and Handlers, Social Features and Communication

### holiday_ops.notification.listeners.isSackOwnerPageVisited

- Type: function
- Evidence Levels: CONFIRMED
- Signature: ()

**Attributes and Metadata (JSON):**

{
  "callable": true
}

**Additional Topics:** Events and Handlers, Social Features and Communication

### holiday_ops.notification.listeners.reminderType

- Type: class
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "attribute_count": 14, 
  "attribute_names": [
    "FINDFRIENDS", 
    "FRIENDS", 
    "PERSONAL", 
    "_member_map_", 
    "_member_names_", 
    "_member_type_", 
    "_value2member_map_"
  ], 
  "bases": [
    "enum.Enum"
  ]
}

**Additional Topics:** Events and Handlers, Social Features and Communication

### holiday_ops.notification.listeners.reminderType._member_type_

- Type: method
- Evidence Levels: CONFIRMED

**Documentation:**

The most base type

**Attributes and Metadata (JSON):**

{
  "owner_class": "holiday_ops.notification.listeners.reminderType"
}

**Additional Topics:** Events and Handlers, Social Features and Communication

### holiday_ops.notification.listeners.setHolidayOpsSetting

- Type: function
- Evidence Levels: CONFIRMED
- Signature: (settingName, settingValue)

**Attributes and Metadata (JSON):**

{
  "callable": true
}

**Additional Topics:** Events and Handlers, Social Features and Communication

## Relationships

- holiday_ops.notification.listeners.reminderType - **INHERITS** -> enum.Enum (Runtime class __bases__)
- holiday_ops.notification.listeners.reminderType - **DECLARES_METHOD** -> holiday_ops.notification.listeners.reminderType._member_type_ (Runtime class dictionary)
- holiday_ops.notification.listeners - **IMPORTS** -> helpers.time_utils (Runtime module namespace reference)
- holiday_ops.notification.listeners._NotificationListener - **INHERITS** -> __builtin__.object (Runtime class __bases__)
- holiday_ops.notification.listeners._NotificationListener - **DECLARES_METHOD** -> holiday_ops.notification.listeners._NotificationListener.start (Runtime class dictionary)
- holiday_ops.notification.listeners._NotificationListener - **DECLARES_METHOD** -> holiday_ops.notification.listeners._NotificationListener.request (Runtime class dictionary)
- holiday_ops.notification.listeners._NotificationListener - **DECLARES_METHOD** -> holiday_ops.notification.listeners._NotificationListener.stop (Runtime class dictionary)
- holiday_ops.notification.listeners - **IMPORTS** -> gui.impl.backport (Runtime module namespace reference)
- holiday_ops.notification.listeners.NewYearLootBoxes - **INHERITS** -> shared_utils.CONST_CONTAINER (Runtime class __bases__)
- holiday_ops.notification.listeners.HONoFriendsReminderDecorator - **INHERITS** -> holiday_ops.notification.decorators.HOMessageButtonDecorator (Runtime class __bases__)
- holiday_ops.notification.listeners.HONoFriendsReminderDecorator - **DECLARES_METHOD** -> holiday_ops.notification.listeners.HONoFriendsReminderDecorator._HONoFriendsReminderDecorator__makeSettings (Runtime class dictionary)
- holiday_ops.notification.listeners.HONoFriendsReminderDecorator - **DECLARES_METHOD** -> holiday_ops.notification.listeners.HONoFriendsReminderDecorator.getType (Runtime class dictionary)
- holiday_ops.notification.listeners.HONoFriendsReminderDecorator - **DECLARES_METHOD** -> holiday_ops.notification.listeners.HONoFriendsReminderDecorator.getGroup (Runtime class dictionary)
- holiday_ops.notification.listeners.HONoFriendsReminderDecorator - **DECLARES_METHOD** -> holiday_ops.notification.listeners.HONoFriendsReminderDecorator._HONoFriendsReminderDecorator__makeEntity (Runtime class dictionary)
- holiday_ops.notification.listeners.HOFriendResourceReminderDecorator - **INHERITS** -> holiday_ops.notification.decorators.HOMessageButtonDecorator (Runtime class __bases__)
- holiday_ops.notification.listeners.HOFriendResourceReminderDecorator - **DECLARES_METHOD** -> holiday_ops.notification.listeners.HOFriendResourceReminderDecorator._HOFriendResourceReminderDecorator__makeEntity (Runtime class dictionary)
- holiday_ops.notification.listeners.HOFriendResourceReminderDecorator - **DECLARES_METHOD** -> holiday_ops.notification.listeners.HOFriendResourceReminderDecorator.getType (Runtime class dictionary)
- holiday_ops.notification.listeners.HOFriendResourceReminderDecorator - **DECLARES_METHOD** -> holiday_ops.notification.listeners.HOFriendResourceReminderDecorator.getGroup (Runtime class dictionary)
- holiday_ops.notification.listeners.HOFriendResourceReminderDecorator - **DECLARES_METHOD** -> holiday_ops.notification.listeners.HOFriendResourceReminderDecorator._HOFriendResourceReminderDecorator__makeSettings (Runtime class dictionary)
- holiday_ops.notification.listeners.HolidayOps - **INHERITS** -> __builtin__.object (Runtime class __bases__)
- holiday_ops.notification.listeners.HOResourceReminderListener - **INHERITS** -> notification.listeners.BaseReminderListener (Runtime class __bases__)
- holiday_ops.notification.listeners.HOResourceReminderListener - **DECLARES_METHOD** -> holiday_ops.notification.listeners.HOResourceReminderListener._createDecorator (Runtime class dictionary)
- holiday_ops.notification.listeners.HOResourceReminderListener - **DECLARES_METHOD** -> holiday_ops.notification.listeners.HOResourceReminderListener.stop (Runtime class dictionary)
- holiday_ops.notification.listeners.HOResourceReminderListener - **DECLARES_METHOD** -> holiday_ops.notification.listeners.HOResourceReminderListener.start (Runtime class dictionary)
- holiday_ops.notification.listeners.HOResourceReminderListener - **DECLARES_METHOD** -> holiday_ops.notification.listeners.HOResourceReminderListener.createCtx (Runtime class dictionary)
- holiday_ops.notification.listeners.HOResourceReminderListener - **DECLARES_METHOD** -> holiday_ops.notification.listeners.HOResourceReminderListener._createNotificationData (Runtime class dictionary)
- holiday_ops.notification.listeners.HOResourceReminderListener - **DECLARES_METHOD** -> holiday_ops.notification.listeners.HOResourceReminderListener._HOResourceReminderListener__tryNotify (Runtime class dictionary)
- holiday_ops.notification.listeners - **IMPORTS** -> helpers.dependency (Runtime module namespace reference)
- holiday_ops.notification.listeners.IEventsCache - **INHERITS** -> __builtin__.object (Runtime class __bases__)
- holiday_ops.notification.listeners.IEventsCache - **DECLARES_PROPERTY** -> holiday_ops.notification.listeners.IEventsCache.dailyQuests (Runtime property descriptor)
- holiday_ops.notification.listeners.IEventsCache - **DECLARES_METHOD** -> holiday_ops.notification.listeners.IEventsCache.getSquadXPFactor (Runtime class dictionary)
- holiday_ops.notification.listeners.IEventsCache - **DECLARES_METHOD** -> holiday_ops.notification.listeners.IEventsCache.getGroups (Runtime class dictionary)
- holiday_ops.notification.listeners.IEventsCache - **DECLARES_PROPERTY** -> holiday_ops.notification.listeners.IEventsCache.prefetcher (Runtime property descriptor)
- holiday_ops.notification.listeners.IEventsCache - **DECLARES_METHOD** -> holiday_ops.notification.listeners.IEventsCache.fini (Runtime class dictionary)
- holiday_ops.notification.listeners.IEventsCache - **DECLARES_METHOD** -> holiday_ops.notification.listeners.IEventsCache.getAnnouncedActions (Runtime class dictionary)
- holiday_ops.notification.listeners.IEventsCache - **DECLARES_METHOD** -> holiday_ops.notification.listeners.IEventsCache.getActiveQuests (Runtime class dictionary)
- holiday_ops.notification.listeners.IEventsCache - **DECLARES_METHOD** -> holiday_ops.notification.listeners.IEventsCache.getAllQuests (Runtime class dictionary)
- holiday_ops.notification.listeners.IEventsCache - **DECLARES_PROPERTY** -> holiday_ops.notification.listeners.IEventsCache.questsProgress (Runtime property descriptor)
- holiday_ops.notification.listeners.IEventsCache - **DECLARES_METHOD** -> holiday_ops.notification.listeners.IEventsCache.getCompensation (Runtime class dictionary)
- holiday_ops.notification.listeners.IEventsCache - **DECLARES_METHOD** -> holiday_ops.notification.listeners.IEventsCache.getQuestsByIDs (Runtime class dictionary)
- holiday_ops.notification.listeners.IEventsCache - **DECLARES_METHOD** -> holiday_ops.notification.listeners.IEventsCache.getLobbyHeaderTabCounter (Runtime class dictionary)
- holiday_ops.notification.listeners.IEventsCache - **DECLARES_METHOD** -> holiday_ops.notification.listeners.IEventsCache.isBalancedSquadEnabled (Runtime class dictionary)
- holiday_ops.notification.listeners.IEventsCache - **DECLARES_METHOD** -> holiday_ops.notification.listeners.IEventsCache.getBattleQuests (Runtime class dictionary)
- holiday_ops.notification.listeners.IEventsCache - **DECLARES_METHOD** -> holiday_ops.notification.listeners.IEventsCache.getQuestsByTokenRequirement (Runtime class dictionary)
- holiday_ops.notification.listeners.IEventsCache - **DECLARES_PROPERTY** -> holiday_ops.notification.listeners.IEventsCache.isStarted (Runtime property descriptor)
- holiday_ops.notification.listeners.IEventsCache - **DECLARES_METHOD** -> holiday_ops.notification.listeners.IEventsCache.getCurrentEvents (Runtime class dictionary)
- holiday_ops.notification.listeners.IEventsCache - **DECLARES_METHOD** -> holiday_ops.notification.listeners.IEventsCache.start (Runtime class dictionary)
- holiday_ops.notification.listeners.IEventsCache - **DECLARES_METHOD** -> holiday_ops.notification.listeners.IEventsCache.isSquadXpFactorsEnabled (Runtime class dictionary)
- holiday_ops.notification.listeners.IEventsCache - **DECLARES_METHOD** -> holiday_ops.notification.listeners.IEventsCache.getQuests (Runtime class dictionary)
- holiday_ops.notification.listeners.IEventsCache - **DECLARES_METHOD** -> holiday_ops.notification.listeners.IEventsCache.getPremiumQuests (Runtime class dictionary)
- holiday_ops.notification.listeners.IEventsCache - **DECLARES_METHOD** -> holiday_ops.notification.listeners.IEventsCache.getMotiveQuests (Runtime class dictionary)
- holiday_ops.notification.listeners.IEventsCache - **DECLARES_METHOD** -> holiday_ops.notification.listeners.IEventsCache.getDailyQuests (Runtime class dictionary)
- holiday_ops.notification.listeners.IEventsCache - **DECLARES_PROPERTY** -> holiday_ops.notification.listeners.IEventsCache.waitForSync (Runtime property descriptor)
- holiday_ops.notification.listeners.IEventsCache - **DECLARES_METHOD** -> holiday_ops.notification.listeners.IEventsCache.stop (Runtime class dictionary)
- holiday_ops.notification.listeners.IEventsCache - **DECLARES_METHOD** -> holiday_ops.notification.listeners.IEventsCache.getLockedPersonalMissions (Runtime class dictionary)
- holiday_ops.notification.listeners.IEventsCache - **DECLARES_METHOD** -> holiday_ops.notification.listeners.IEventsCache.getUngroupedBasicQuestByID (Runtime class dictionary)
- holiday_ops.notification.listeners.IEventsCache - **DECLARES_METHOD** -> holiday_ops.notification.listeners.IEventsCache.getActionEntities (Runtime class dictionary)
- holiday_ops.notification.listeners.IEventsCache - **DECLARES_METHOD** -> holiday_ops.notification.listeners.IEventsCache.getRankedQuests (Runtime class dictionary)
- holiday_ops.notification.listeners.IEventsCache - **DECLARES_METHOD** -> holiday_ops.notification.listeners.IEventsCache.init (Runtime class dictionary)
- holiday_ops.notification.listeners.IEventsCache - **DECLARES_METHOD** -> holiday_ops.notification.listeners.IEventsCache.getAllEvents (Runtime class dictionary)
- holiday_ops.notification.listeners.IEventsCache - **DECLARES_METHOD** -> holiday_ops.notification.listeners.IEventsCache.getWeeklyQuests (Runtime class dictionary)
- holiday_ops.notification.listeners.IEventsCache - **DECLARES_METHOD** -> holiday_ops.notification.listeners.IEventsCache.clear (Runtime class dictionary)
- holiday_ops.notification.listeners.IEventsCache - **DECLARES_METHOD** -> holiday_ops.notification.listeners.IEventsCache.getHiddenQuests (Runtime class dictionary)
- holiday_ops.notification.listeners.IEventsCache - **DECLARES_METHOD** -> holiday_ops.notification.listeners.IEventsCache.getQuestByID (Runtime class dictionary)
- holiday_ops.notification.listeners.IEventsCache - **DECLARES_METHOD** -> holiday_ops.notification.listeners.IEventsCache.getAffectedAction (Runtime class dictionary)
- holiday_ops.notification.listeners.IEventsCache - **DECLARES_METHOD** -> holiday_ops.notification.listeners.IEventsCache.getSquadBonusLevelDistance (Runtime class dictionary)
- holiday_ops.notification.listeners.IEventsCache - **DECLARES_METHOD** -> holiday_ops.notification.listeners.IEventsCache.getProgressiveReward (Runtime class dictionary)
- holiday_ops.notification.listeners.IEventsCache - **DECLARES_METHOD** -> holiday_ops.notification.listeners.IEventsCache.getRentAction (Runtime class dictionary)
- holiday_ops.notification.listeners.IEventsCache - **DECLARES_METHOD** -> holiday_ops.notification.listeners.IEventsCache.getEvents (Runtime class dictionary)
- holiday_ops.notification.listeners.IEventsCache - **DECLARES_METHOD** -> holiday_ops.notification.listeners.IEventsCache.getEconomicsAction (Runtime class dictionary)
- holiday_ops.notification.listeners.IEventsCache - **DECLARES_METHOD** -> holiday_ops.notification.listeners.IEventsCache.getLockedQuestTypes (Runtime class dictionary)
- holiday_ops.notification.listeners.IEventsCache - **DECLARES_METHOD** -> holiday_ops.notification.listeners.IEventsCache.hasQuestDelayedRewards (Runtime class dictionary)
- holiday_ops.notification.listeners.IEventsCache - **DECLARES_METHOD** -> holiday_ops.notification.listeners.IEventsCache.getActions (Runtime class dictionary)
- holiday_ops.notification.listeners.IEventsCache - **DECLARES_METHOD** -> holiday_ops.notification.listeners.IEventsCache.getSquadZeroBonuses (Runtime class dictionary)
- holiday_ops.notification.listeners.IEventsCache - **DECLARES_METHOD** -> holiday_ops.notification.listeners.IEventsCache.getBalancedSquadBounds (Runtime class dictionary)
- holiday_ops.notification.listeners.IEventsCache - **DECLARES_METHOD** -> holiday_ops.notification.listeners.IEventsCache.update (Runtime class dictionary)
- holiday_ops.notification.listeners.IEventsCache - **DECLARES_METHOD** -> holiday_ops.notification.listeners.IEventsCache.getAdvisableQuests (Runtime class dictionary)
- holiday_ops.notification.listeners.IEventsCache - **DECLARES_METHOD** -> holiday_ops.notification.listeners.IEventsCache.getPersonalMissions (Runtime class dictionary)
- holiday_ops.notification.listeners.IEventsCache - **DECLARES_METHOD** -> holiday_ops.notification.listeners.IEventsCache.getQuestsByTokenBonus (Runtime class dictionary)
- holiday_ops.notification.listeners.IEventsCache - **DECLARES_METHOD** -> holiday_ops.notification.listeners.IEventsCache.getItemAction (Runtime class dictionary)
- holiday_ops.notification.listeners.IEventsCache - **DECLARES_METHOD** -> holiday_ops.notification.listeners.IEventsCache.getBoosterAction (Runtime class dictionary)
- holiday_ops.notification.listeners.IEventsCache - **DECLARES_METHOD** -> holiday_ops.notification.listeners.IEventsCache.getDailyEpicQuest (Runtime class dictionary)
- holiday_ops.notification.listeners.IEventsCache - **DECLARES_METHOD** -> holiday_ops.notification.listeners.IEventsCache.getSquadPenaltyLevelDistance (Runtime class dictionary)
- holiday_ops.notification.listeners.IEventsCache - **DECLARES_METHOD** -> holiday_ops.notification.listeners.IEventsCache.getQuestsDossierBonuses (Runtime class dictionary)
- holiday_ops.notification.listeners.IEventsCache - **DECLARES_METHOD** -> holiday_ops.notification.listeners.IEventsCache.getFutureEvents (Runtime class dictionary)
- holiday_ops.notification.listeners.BestFriendStatus - **INHERITS** -> shared_utils.CONST_CONTAINER (Runtime class __bases__)
- holiday_ops.notification.listeners.HolidayOpsObserver - **INHERITS** -> frameworks_common.state_machine.observers.BaseStateObserver (Runtime class __bases__)
- holiday_ops.notification.listeners.HolidayOpsObserver - **DECLARES_METHOD** -> holiday_ops.notification.listeners.HolidayOpsObserver.onExitState (Runtime class dictionary)
- holiday_ops.notification.listeners.HolidayOpsObserver - **DECLARES_METHOD** -> holiday_ops.notification.listeners.HolidayOpsObserver.isObservingState (Runtime class dictionary)
- holiday_ops.notification.listeners.HolidayOpsObserver - **DECLARES_METHOD** -> holiday_ops.notification.listeners.HolidayOpsObserver.clear (Runtime class dictionary)
- holiday_ops.notification.listeners.HolidayOpsObserver - **DECLARES_METHOD** -> holiday_ops.notification.listeners.HolidayOpsObserver.onEnterState (Runtime class dictionary)
- holiday_ops.notification.listeners.BestFriendFields - **INHERITS** -> shared_utils.CONST_CONTAINER (Runtime class __bases__)
- holiday_ops.notification.listeners.HOWidgetTopMenu - **INHERITS** -> __builtin__.object (Runtime class __bases__)
- holiday_ops.notification.listeners.NotificationPriorityLevel - **INHERITS** -> __builtin__.object (Runtime class __bases__)
- holiday_ops.notification.listeners.NotificationPriorityLevel - **DECLARES_METHOD** -> holiday_ops.notification.listeners.NotificationPriorityLevel.convertFromNC (Runtime class dictionary)
- holiday_ops.notification.listeners.IFriendServiceController - **INHERITS** -> skeletons.gui.game_control.IGameController (Runtime class __bases__)
- holiday_ops.notification.listeners.IFriendServiceController - **DECLARES_PROPERTY** -> holiday_ops.notification.listeners.IFriendServiceController.isServiceEnabled (Runtime property descriptor)
- holiday_ops.notification.listeners.IFriendServiceController - **DECLARES_METHOD** -> holiday_ops.notification.listeners.IFriendServiceController.leaveFriendHangar (Runtime class dictionary)
- holiday_ops.notification.listeners.IFriendServiceController - **DECLARES_PROPERTY** -> holiday_ops.notification.listeners.IFriendServiceController.isInFriendHangar (Runtime property descriptor)
- holiday_ops.notification.listeners.IFriendServiceController - **DECLARES_METHOD** -> holiday_ops.notification.listeners.IFriendServiceController.getFriendCollectingCooldownTime (Runtime class dictionary)
- holiday_ops.notification.listeners.IFriendServiceController - **DECLARES_PROPERTY** -> holiday_ops.notification.listeners.IFriendServiceController.friendList (Runtime property descriptor)
- holiday_ops.notification.listeners.IFriendServiceController - **DECLARES_METHOD** -> holiday_ops.notification.listeners.IFriendServiceController.getBestFriendsResourceData (Runtime class dictionary)
- holiday_ops.notification.listeners.IFriendServiceController - **DECLARES_METHOD** -> holiday_ops.notification.listeners.IFriendServiceController.preLeaveFriendHangar (Runtime class dictionary)
- holiday_ops.notification.listeners.IFriendServiceController - **DECLARES_METHOD** -> holiday_ops.notification.listeners.IFriendServiceController.collectFriendResources (Runtime class dictionary)
- holiday_ops.notification.listeners.IFriendServiceController - **DECLARES_PROPERTY** -> holiday_ops.notification.listeners.IFriendServiceController.bestFriendList (Runtime property descriptor)
- holiday_ops.notification.listeners.IFriendServiceController - **DECLARES_METHOD** -> holiday_ops.notification.listeners.IFriendServiceController.getFriendState (Runtime class dictionary)
- holiday_ops.notification.listeners.IFriendServiceController - **DECLARES_METHOD** -> holiday_ops.notification.listeners.IFriendServiceController.enterFriendHangar (Runtime class dictionary)
- holiday_ops.notification.listeners.IFriendServiceController - **DECLARES_METHOD** -> holiday_ops.notification.listeners.IFriendServiceController.deleteBestFriend (Runtime class dictionary)
- holiday_ops.notification.listeners.IFriendServiceController - **DECLARES_METHOD** -> holiday_ops.notification.listeners.IFriendServiceController.getFriendName (Runtime class dictionary)
- holiday_ops.notification.listeners.IFriendServiceController - **DECLARES_METHOD** -> holiday_ops.notification.listeners.IFriendServiceController.getFriendTokens (Runtime class dictionary)
- holiday_ops.notification.listeners.IFriendServiceController - **DECLARES_METHOD** -> holiday_ops.notification.listeners.IFriendServiceController.addBestFriend (Runtime class dictionary)
- holiday_ops.notification.listeners.IFriendServiceController - **DECLARES_METHOD** -> holiday_ops.notification.listeners.IFriendServiceController.isFriendOnline (Runtime class dictionary)
- holiday_ops.notification.listeners.IFriendServiceController - **DECLARES_METHOD** -> holiday_ops.notification.listeners.IFriendServiceController.updateFriendList (Runtime class dictionary)
- holiday_ops.notification.listeners.IFriendServiceController - **DECLARES_PROPERTY** -> holiday_ops.notification.listeners.IFriendServiceController.friendHangarSpaId (Runtime property descriptor)
- holiday_ops.notification.listeners.IFriendServiceController - **DECLARES_PROPERTY** -> holiday_ops.notification.listeners.IFriendServiceController.hasBeenUpdatedOnce (Runtime property descriptor)
- holiday_ops.notification.listeners.IFriendServiceController - **DECLARES_PROPERTY** -> holiday_ops.notification.listeners.IFriendServiceController.maxBestFriendsCount (Runtime property descriptor)
- holiday_ops.notification.listeners.HONoFriendResourceReminderListener - **INHERITS** -> notification.listeners.BaseReminderListener (Runtime class __bases__)
- holiday_ops.notification.listeners.HONoFriendResourceReminderListener - **DECLARES_METHOD** -> holiday_ops.notification.listeners.HONoFriendResourceReminderListener._createDecorator (Runtime class dictionary)
- holiday_ops.notification.listeners.HONoFriendResourceReminderListener - **DECLARES_METHOD** -> holiday_ops.notification.listeners.HONoFriendResourceReminderListener.stop (Runtime class dictionary)
- holiday_ops.notification.listeners.HONoFriendResourceReminderListener - **DECLARES_METHOD** -> holiday_ops.notification.listeners.HONoFriendResourceReminderListener.start (Runtime class dictionary)
- holiday_ops.notification.listeners.HONoFriendResourceReminderListener - **DECLARES_METHOD** -> holiday_ops.notification.listeners.HONoFriendResourceReminderListener.createCtx (Runtime class dictionary)
- holiday_ops.notification.listeners.HONoFriendResourceReminderListener - **DECLARES_METHOD** -> holiday_ops.notification.listeners.HONoFriendResourceReminderListener._createNotificationData (Runtime class dictionary)
- holiday_ops.notification.listeners.HONoFriendResourceReminderListener - **DECLARES_METHOD** -> holiday_ops.notification.listeners.HONoFriendResourceReminderListener._HONoFriendResourceReminderListener__onSwitchView (Runtime class dictionary)
- holiday_ops.notification.listeners.HONoFriendResourceReminderListener - **DECLARES_METHOD** -> holiday_ops.notification.listeners.HONoFriendResourceReminderListener._HONoFriendResourceReminderListener__tryNotify (Runtime class dictionary)
- holiday_ops.notification.listeners.HOFriendResourceReminderListener - **INHERITS** -> notification.listeners.BaseReminderListener (Runtime class __bases__)
- holiday_ops.notification.listeners.HOFriendResourceReminderListener - **DECLARES_METHOD** -> holiday_ops.notification.listeners.HOFriendResourceReminderListener._HOFriendResourceReminderListener__friendStateChanged (Runtime class dictionary)
- holiday_ops.notification.listeners.HOFriendResourceReminderListener - **DECLARES_METHOD** -> holiday_ops.notification.listeners.HOFriendResourceReminderListener._createDecorator (Runtime class dictionary)
- holiday_ops.notification.listeners.HOFriendResourceReminderListener - **DECLARES_METHOD** -> holiday_ops.notification.listeners.HOFriendResourceReminderListener.stop (Runtime class dictionary)
- holiday_ops.notification.listeners.HOFriendResourceReminderListener - **DECLARES_METHOD** -> holiday_ops.notification.listeners.HOFriendResourceReminderListener.start (Runtime class dictionary)
- holiday_ops.notification.listeners.HOFriendResourceReminderListener - **DECLARES_METHOD** -> holiday_ops.notification.listeners.HOFriendResourceReminderListener.createCtx (Runtime class dictionary)
- holiday_ops.notification.listeners.HOFriendResourceReminderListener - **DECLARES_METHOD** -> holiday_ops.notification.listeners.HOFriendResourceReminderListener._createNotificationData (Runtime class dictionary)
- holiday_ops.notification.listeners.HOFriendResourceReminderListener - **DECLARES_METHOD** -> holiday_ops.notification.listeners.HOFriendResourceReminderListener._HOFriendResourceReminderListener__tryNotify (Runtime class dictionary)
- holiday_ops.notification.listeners.LootBoxConfigListener - **INHERITS** -> notification.listeners._NotificationListener (Runtime class __bases__)
- holiday_ops.notification.listeners.LootBoxConfigListener - **DECLARES_METHOD** -> holiday_ops.notification.listeners.LootBoxConfigListener.stop (Runtime class dictionary)
- holiday_ops.notification.listeners.LootBoxConfigListener - **DECLARES_METHOD** -> holiday_ops.notification.listeners.LootBoxConfigListener.start (Runtime class dictionary)
- holiday_ops.notification.listeners.LootBoxConfigListener - **DECLARES_METHOD** -> holiday_ops.notification.listeners.LootBoxConfigListener._LootBoxConfigListener__onServerSettingsChange (Runtime class dictionary)
- holiday_ops.notification.listeners.LootBoxConfigListener - **DECLARES_METHOD** -> holiday_ops.notification.listeners.LootBoxConfigListener._LootBoxConfigListener__processSettings (Runtime class dictionary)
- holiday_ops.notification.listeners.HOMarketplaceAvailableListener - **INHERITS** -> notification.listeners.BaseReminderListener (Runtime class __bases__)
- holiday_ops.notification.listeners.HOMarketplaceAvailableListener - **DECLARES_METHOD** -> holiday_ops.notification.listeners.HOMarketplaceAvailableListener._createDecorator (Runtime class dictionary)
- holiday_ops.notification.listeners.HOMarketplaceAvailableListener - **DECLARES_METHOD** -> holiday_ops.notification.listeners.HOMarketplaceAvailableListener.stop (Runtime class dictionary)
- holiday_ops.notification.listeners.HOMarketplaceAvailableListener - **DECLARES_METHOD** -> holiday_ops.notification.listeners.HOMarketplaceAvailableListener.start (Runtime class dictionary)
- holiday_ops.notification.listeners.HOMarketplaceAvailableListener - **DECLARES_METHOD** -> holiday_ops.notification.listeners.HOMarketplaceAvailableListener._HOMarketplaceAvailableListener__tryNotify (Runtime class dictionary)
- holiday_ops.notification.listeners.HOMarketplaceAvailableListener - **DECLARES_METHOD** -> holiday_ops.notification.listeners.HOMarketplaceAvailableListener._HOMarketplaceAvailableListener__onTokensUpdated (Runtime class dictionary)
- holiday_ops.notification.listeners.HOMarketplaceAvailableListener - **DECLARES_METHOD** -> holiday_ops.notification.listeners.HOMarketplaceAvailableListener._HOMarketplaceAvailableListener__isMarketplaceAvailable (Runtime class dictionary)
- holiday_ops.notification.listeners.IItemsCache - **INHERITS** -> skeletons.gui.shared.utils.requesters.IRequester (Runtime class __bases__)
- holiday_ops.notification.listeners.IItemsCache - **DECLARES_PROPERTY** -> holiday_ops.notification.listeners.IItemsCache.waitForSync (Runtime property descriptor)
- holiday_ops.notification.listeners.IItemsCache - **DECLARES_PROPERTY** -> holiday_ops.notification.listeners.IItemsCache.items (Runtime property descriptor)
- holiday_ops.notification.listeners.IItemsCache - **DECLARES_PROPERTY** -> holiday_ops.notification.listeners.IItemsCache.compatVehiclesCache (Runtime property descriptor)
- holiday_ops.notification.listeners.IItemsCache - **DECLARES_METHOD** -> holiday_ops.notification.listeners.IItemsCache.update (Runtime class dictionary)
- holiday_ops.notification.listeners.IItemsCache - **DECLARES_METHOD** -> holiday_ops.notification.listeners.IItemsCache.fini (Runtime class dictionary)
- holiday_ops.notification.listeners.IItemsCache - **DECLARES_METHOD** -> holiday_ops.notification.listeners.IItemsCache.init (Runtime class dictionary)
- holiday_ops.notification.listeners.IItemsCache - **DECLARES_METHOD** -> holiday_ops.notification.listeners.IItemsCache.onDisconnected (Runtime class dictionary)
- holiday_ops.notification.listeners.ILobbyContext - **INHERITS** -> __builtin__.object (Runtime class __bases__)
- holiday_ops.notification.listeners.ILobbyContext - **DECLARES_METHOD** -> holiday_ops.notification.listeners.ILobbyContext.getCredentials (Runtime class dictionary)
- holiday_ops.notification.listeners.ILobbyContext - **DECLARES_METHOD** -> holiday_ops.notification.listeners.ILobbyContext.updateGuiCtx (Runtime class dictionary)
- holiday_ops.notification.listeners.ILobbyContext - **DECLARES_METHOD** -> holiday_ops.notification.listeners.ILobbyContext.getPlayerFullName (Runtime class dictionary)
- holiday_ops.notification.listeners.ILobbyContext - **DECLARES_METHOD** -> holiday_ops.notification.listeners.ILobbyContext.addHeaderNavigationConfirmator (Runtime class dictionary)
- holiday_ops.notification.listeners.ILobbyContext - **DECLARES_METHOD** -> holiday_ops.notification.listeners.ILobbyContext.getRegionCode (Runtime class dictionary)
- holiday_ops.notification.listeners.ILobbyContext - **DECLARES_METHOD** -> holiday_ops.notification.listeners.ILobbyContext.getServerSettings (Runtime class dictionary)
- holiday_ops.notification.listeners.ILobbyContext - **DECLARES_PROPERTY** -> holiday_ops.notification.listeners.ILobbyContext.needLogUXEvents (Runtime property descriptor)
- holiday_ops.notification.listeners.ILobbyContext - **DECLARES_METHOD** -> holiday_ops.notification.listeners.ILobbyContext.getClientIDByArenaUniqueID (Runtime class dictionary)
- holiday_ops.notification.listeners.ILobbyContext - **DECLARES_METHOD** -> holiday_ops.notification.listeners.ILobbyContext.addPlatoonCreationConfirmator (Runtime class dictionary)
- holiday_ops.notification.listeners.ILobbyContext - **DECLARES_METHOD** -> holiday_ops.notification.listeners.ILobbyContext.onAccountBecomePlayer (Runtime class dictionary)
- holiday_ops.notification.listeners.ILobbyContext - **DECLARES_METHOD** -> holiday_ops.notification.listeners.ILobbyContext.deletePlatoonCreationConfirmator (Runtime class dictionary)
- holiday_ops.notification.listeners.ILobbyContext - **DECLARES_METHOD** -> holiday_ops.notification.listeners.ILobbyContext.deleteFightButtonConfirmator (Runtime class dictionary)
- holiday_ops.notification.listeners.ILobbyContext - **DECLARES_METHOD** -> holiday_ops.notification.listeners.ILobbyContext.isPeripheryAvailable (Runtime class dictionary)
- holiday_ops.notification.listeners.ILobbyContext - **DECLARES_METHOD** -> holiday_ops.notification.listeners.ILobbyContext.isAnotherPeriphery (Runtime class dictionary)
- holiday_ops.notification.listeners.ILobbyContext - **DECLARES_METHOD** -> holiday_ops.notification.listeners.ILobbyContext.onAccountShowGUI (Runtime class dictionary)
- holiday_ops.notification.listeners.ILobbyContext - **DECLARES_METHOD** -> holiday_ops.notification.listeners.ILobbyContext.isAccountComplete (Runtime class dictionary)
- holiday_ops.notification.listeners.ILobbyContext - **DECLARES_METHOD** -> holiday_ops.notification.listeners.ILobbyContext.addFightButtonConfirmator (Runtime class dictionary)
- holiday_ops.notification.listeners.ILobbyContext - **DECLARES_METHOD** -> holiday_ops.notification.listeners.ILobbyContext.getPeripheryName (Runtime class dictionary)
- holiday_ops.notification.listeners.ILobbyContext - **DECLARES_METHOD** -> holiday_ops.notification.listeners.ILobbyContext.setCredentials (Runtime class dictionary)
- holiday_ops.notification.listeners.ILobbyContext - **DECLARES_METHOD** -> holiday_ops.notification.listeners.ILobbyContext.isPlatoonCreationPossible (Runtime class dictionary)
- holiday_ops.notification.listeners.ILobbyContext - **DECLARES_METHOD** -> holiday_ops.notification.listeners.ILobbyContext.update (Runtime class dictionary)
- holiday_ops.notification.listeners.ILobbyContext - **DECLARES_METHOD** -> holiday_ops.notification.listeners.ILobbyContext.getClanAbbrev (Runtime class dictionary)
- holiday_ops.notification.listeners.ILobbyContext - **DECLARES_METHOD** -> holiday_ops.notification.listeners.ILobbyContext.isHeaderNavigationPossible (Runtime class dictionary)
- holiday_ops.notification.listeners.ILobbyContext - **DECLARES_METHOD** -> holiday_ops.notification.listeners.ILobbyContext.setServerSettings (Runtime class dictionary)
- holiday_ops.notification.listeners.ILobbyContext - **DECLARES_METHOD** -> holiday_ops.notification.listeners.ILobbyContext.setAccountComplete (Runtime class dictionary)
- holiday_ops.notification.listeners.ILobbyContext - **DECLARES_METHOD** -> holiday_ops.notification.listeners.ILobbyContext.updateBattlesCount (Runtime class dictionary)
- holiday_ops.notification.listeners.ILobbyContext - **DECLARES_METHOD** -> holiday_ops.notification.listeners.ILobbyContext.getBattlesCount (Runtime class dictionary)
- holiday_ops.notification.listeners.ILobbyContext - **DECLARES_METHOD** -> holiday_ops.notification.listeners.ILobbyContext.getArenaUniqueIDByClientID (Runtime class dictionary)
- holiday_ops.notification.listeners.ILobbyContext - **DECLARES_METHOD** -> holiday_ops.notification.listeners.ILobbyContext.clear (Runtime class dictionary)
- holiday_ops.notification.listeners.ILobbyContext - **DECLARES_METHOD** -> holiday_ops.notification.listeners.ILobbyContext.getGuiCtx (Runtime class dictionary)
- holiday_ops.notification.listeners.ILobbyContext - **DECLARES_METHOD** -> holiday_ops.notification.listeners.ILobbyContext.isFightButtonPressPossible (Runtime class dictionary)
- holiday_ops.notification.listeners.ILobbyContext - **DECLARES_PROPERTY** -> holiday_ops.notification.listeners.ILobbyContext.collectUiStats (Runtime property descriptor)
- holiday_ops.notification.listeners.ILobbyContext - **DECLARES_METHOD** -> holiday_ops.notification.listeners.ILobbyContext.deleteHeaderNavigationConfirmator (Runtime class dictionary)
- holiday_ops.notification.listeners.HOSackOwnerReminderListener - **INHERITS** -> notification.listeners.BaseReminderListener (Runtime class __bases__)
- holiday_ops.notification.listeners.HOSackOwnerReminderListener - **DECLARES_METHOD** -> holiday_ops.notification.listeners.HOSackOwnerReminderListener._createDecorator (Runtime class dictionary)
- holiday_ops.notification.listeners.HOSackOwnerReminderListener - **DECLARES_METHOD** -> holiday_ops.notification.listeners.HOSackOwnerReminderListener.stop (Runtime class dictionary)
- holiday_ops.notification.listeners.HOSackOwnerReminderListener - **DECLARES_METHOD** -> holiday_ops.notification.listeners.HOSackOwnerReminderListener.start (Runtime class dictionary)
- holiday_ops.notification.listeners.HOSackOwnerReminderListener - **DECLARES_METHOD** -> holiday_ops.notification.listeners.HOSackOwnerReminderListener._HOSackOwnerReminderListener__tryNotify (Runtime class dictionary)
- holiday_ops.notification.listeners.HOSackOwnerReminderListener - **DECLARES_METHOD** -> holiday_ops.notification.listeners.HOSackOwnerReminderListener._HOSackOwnerReminderListener__isSackOwnerAvailable (Runtime class dictionary)
- holiday_ops.notification.listeners.NOTIFICATION_TYPE - **INHERITS** -> __builtin__.object (Runtime class __bases__)
- holiday_ops.notification.listeners.HOResourceReminderDecorator - **INHERITS** -> holiday_ops.notification.decorators.HOMessageButtonDecorator (Runtime class __bases__)
- holiday_ops.notification.listeners.HOResourceReminderDecorator - **DECLARES_METHOD** -> holiday_ops.notification.listeners.HOResourceReminderDecorator._HOResourceReminderDecorator__makeEntity (Runtime class dictionary)
- holiday_ops.notification.listeners.HOResourceReminderDecorator - **DECLARES_METHOD** -> holiday_ops.notification.listeners.HOResourceReminderDecorator.getType (Runtime class dictionary)
- holiday_ops.notification.listeners.HOResourceReminderDecorator - **DECLARES_METHOD** -> holiday_ops.notification.listeners.HOResourceReminderDecorator._HOResourceReminderDecorator__makeSettings (Runtime class dictionary)
- holiday_ops.notification.listeners.HOResourceReminderDecorator - **DECLARES_METHOD** -> holiday_ops.notification.listeners.HOResourceReminderDecorator.getGroup (Runtime class dictionary)
- holiday_ops.notification.listeners.ISettingsCore - **INHERITS** -> __builtin__.object (Runtime class __bases__)
- holiday_ops.notification.listeners.ISettingsCore - **DECLARES_METHOD** -> holiday_ops.notification.listeners.ISettingsCore.clearStorages (Runtime class dictionary)
- holiday_ops.notification.listeners.ISettingsCore - **DECLARES_PROPERTY** -> holiday_ops.notification.listeners.ISettingsCore.isReady (Runtime property descriptor)
- holiday_ops.notification.listeners.ISettingsCore - **DECLARES_METHOD** -> holiday_ops.notification.listeners.ISettingsCore.setOverrideSettings (Runtime class dictionary)
- holiday_ops.notification.listeners.ISettingsCore - **DECLARES_METHOD** -> holiday_ops.notification.listeners.ISettingsCore.revertSettings (Runtime class dictionary)
- holiday_ops.notification.listeners.ISettingsCore - **DECLARES_METHOD** -> holiday_ops.notification.listeners.ISettingsCore.applySetting (Runtime class dictionary)
- holiday_ops.notification.listeners.ISettingsCore - **DECLARES_METHOD** -> holiday_ops.notification.listeners.ISettingsCore.fini (Runtime class dictionary)
- holiday_ops.notification.listeners.ISettingsCore - **DECLARES_METHOD** -> holiday_ops.notification.listeners.ISettingsCore.applyStorages (Runtime class dictionary)
- holiday_ops.notification.listeners.ISettingsCore - **DECLARES_PROPERTY** -> holiday_ops.notification.listeners.ISettingsCore.interfaceScale (Runtime property descriptor)
- holiday_ops.notification.listeners.ISettingsCore - **DECLARES_METHOD** -> holiday_ops.notification.listeners.ISettingsCore.packSettings (Runtime class dictionary)
- holiday_ops.notification.listeners.ISettingsCore - **DECLARES_METHOD** -> holiday_ops.notification.listeners.ISettingsCore.isSettingChanged (Runtime class dictionary)
- holiday_ops.notification.listeners.ISettingsCore - **DECLARES_METHOD** -> holiday_ops.notification.listeners.ISettingsCore.clear (Runtime class dictionary)
- holiday_ops.notification.listeners.ISettingsCore - **DECLARES_PROPERTY** -> holiday_ops.notification.listeners.ISettingsCore.serverSettings (Runtime property descriptor)
- holiday_ops.notification.listeners.ISettingsCore - **DECLARES_METHOD** -> holiday_ops.notification.listeners.ISettingsCore.init (Runtime class dictionary)
- holiday_ops.notification.listeners.ISettingsCore - **DECLARES_METHOD** -> holiday_ops.notification.listeners.ISettingsCore.previewSetting (Runtime class dictionary)
- holiday_ops.notification.listeners.ISettingsCore - **DECLARES_METHOD** -> holiday_ops.notification.listeners.ISettingsCore.unsetOverrideSettings (Runtime class dictionary)
- holiday_ops.notification.listeners.ISettingsCore - **DECLARES_METHOD** -> holiday_ops.notification.listeners.ISettingsCore.getSetting (Runtime class dictionary)
- holiday_ops.notification.listeners.ISettingsCore - **DECLARES_METHOD** -> holiday_ops.notification.listeners.ISettingsCore.getApplyMethod (Runtime class dictionary)
- holiday_ops.notification.listeners.ISettingsCore - **DECLARES_PROPERTY** -> holiday_ops.notification.listeners.ISettingsCore.storages (Runtime property descriptor)
- holiday_ops.notification.listeners.ISettingsCore - **DECLARES_PROPERTY** -> holiday_ops.notification.listeners.ISettingsCore.options (Runtime property descriptor)
- holiday_ops.notification.listeners.ISettingsCore - **DECLARES_METHOD** -> holiday_ops.notification.listeners.ISettingsCore.applySettings (Runtime class dictionary)
- holiday_ops.notification.listeners.ISettingsCore - **DECLARES_METHOD** -> holiday_ops.notification.listeners.ISettingsCore.confirmChanges (Runtime class dictionary)
- holiday_ops.notification.listeners.HOSackOwnerReminderDecorator - **INHERITS** -> holiday_ops.notification.decorators.HOMessageButtonDecorator (Runtime class __bases__)
- holiday_ops.notification.listeners.HOSackOwnerReminderDecorator - **DECLARES_METHOD** -> holiday_ops.notification.listeners.HOSackOwnerReminderDecorator._HOSackOwnerReminderDecorator__makeEntity (Runtime class dictionary)
- holiday_ops.notification.listeners.HOSackOwnerReminderDecorator - **DECLARES_METHOD** -> holiday_ops.notification.listeners.HOSackOwnerReminderDecorator._HOSackOwnerReminderDecorator__makeSettings (Runtime class dictionary)
- holiday_ops.notification.listeners.HOSackOwnerReminderDecorator - **DECLARES_METHOD** -> holiday_ops.notification.listeners.HOSackOwnerReminderDecorator.getType (Runtime class dictionary)
- holiday_ops.notification.listeners.HOSackOwnerReminderDecorator - **DECLARES_METHOD** -> holiday_ops.notification.listeners.HOSackOwnerReminderDecorator.getGroup (Runtime class dictionary)
- holiday_ops.notification.listeners.SackOwnerEvent - **INHERITS** -> gui.shared.event_bus.SharedEvent (Runtime class __bases__)
- holiday_ops.notification.listeners.IHolidayOpsController - **INHERITS** -> skeletons.gui.game_control.IFestivityController (Runtime class __bases__)
- holiday_ops.notification.listeners.IHolidayOpsController - **DECLARES_METHOD** -> holiday_ops.notification.listeners.IHolidayOpsController.setLastViewedTab (Runtime class dictionary)
- holiday_ops.notification.listeners.IHolidayOpsController - **DECLARES_METHOD** -> holiday_ops.notification.listeners.IHolidayOpsController.setWidgetLevelUpAnimationEnd (Runtime class dictionary)
- holiday_ops.notification.listeners.IHolidayOpsController - **DECLARES_PROPERTY** -> holiday_ops.notification.listeners.IHolidayOpsController.customizationObjects (Runtime property descriptor)
- holiday_ops.notification.listeners.IHolidayOpsController - **DECLARES_METHOD** -> holiday_ops.notification.listeners.IHolidayOpsController.isSacksMarkerShown (Runtime class dictionary)
- holiday_ops.notification.listeners.IHolidayOpsController - **DECLARES_METHOD** -> holiday_ops.notification.listeners.IHolidayOpsController.sendSeenToys (Runtime class dictionary)
- holiday_ops.notification.listeners.IHolidayOpsController - **DECLARES_METHOD** -> holiday_ops.notification.listeners.IHolidayOpsController.isEnabled (Runtime class dictionary)
- holiday_ops.notification.listeners.IHolidayOpsController - **DECLARES_METHOD** -> holiday_ops.notification.listeners.IHolidayOpsController.isSuspended (Runtime class dictionary)
- holiday_ops.notification.listeners.IHolidayOpsController - **DECLARES_METHOD** -> holiday_ops.notification.listeners.IHolidayOpsController.setCustomizationObjectLevelUp (Runtime class dictionary)
- holiday_ops.notification.listeners.IHolidayOpsController - **DECLARES_METHOD** -> holiday_ops.notification.listeners.IHolidayOpsController.getSlotDescrs (Runtime class dictionary)
- holiday_ops.notification.listeners.IHolidayOpsController - **DECLARES_METHOD** -> holiday_ops.notification.listeners.IHolidayOpsController.getHangToyEffectEnabled (Runtime class dictionary)
- holiday_ops.notification.listeners.IHolidayOpsController - **DECLARES_PROPERTY** -> holiday_ops.notification.listeners.IHolidayOpsController.resourceCollecting (Runtime property descriptor)
- holiday_ops.notification.listeners.IHolidayOpsController - **DECLARES_METHOD** -> holiday_ops.notification.listeners.IHolidayOpsController.setPiggyTokensCount (Runtime class dictionary)
- holiday_ops.notification.listeners.IHolidayOpsController - **DECLARES_METHOD** -> holiday_ops.notification.listeners.IHolidayOpsController.isRestoringSlots (Runtime class dictionary)
- holiday_ops.notification.listeners.IHolidayOpsController - **DECLARES_METHOD** -> holiday_ops.notification.listeners.IHolidayOpsController.showStateMessage (Runtime class dictionary)
- holiday_ops.notification.listeners.IHolidayOpsController - **DECLARES_METHOD** -> holiday_ops.notification.listeners.IHolidayOpsController.getFirstNonReceivedMarketPlaceCollectionData (Runtime class dictionary)
- holiday_ops.notification.listeners.IHolidayOpsController - **DECLARES_METHOD** -> holiday_ops.notification.listeners.IHolidayOpsController.getHangarEdgeColor (Runtime class dictionary)
- holiday_ops.notification.listeners.IHolidayOpsController - **DECLARES_PROPERTY** -> holiday_ops.notification.listeners.IHolidayOpsController.sacksHelper (Runtime property descriptor)
- holiday_ops.notification.listeners.IHolidayOpsController - **DECLARES_METHOD** -> holiday_ops.notification.listeners.IHolidayOpsController.setFriendsResourcesFinishVisited (Runtime class dictionary)
- holiday_ops.notification.listeners.IHolidayOpsController - **DECLARES_METHOD** -> holiday_ops.notification.listeners.IHolidayOpsController.checkForNewToys (Runtime class dictionary)
- holiday_ops.notification.listeners.IHolidayOpsController - **DECLARES_METHOD** -> holiday_ops.notification.listeners.IHolidayOpsController.getAllCollectedToysId (Runtime class dictionary)
- holiday_ops.notification.listeners.IHolidayOpsController - **DECLARES_METHOD** -> holiday_ops.notification.listeners.IHolidayOpsController.getToyDescr (Runtime class dictionary)
- holiday_ops.notification.listeners.IHolidayOpsController - **DECLARES_METHOD** -> holiday_ops.notification.listeners.IHolidayOpsController.getNumberOfSlotsByType (Runtime class dictionary)
- holiday_ops.notification.listeners.IHolidayOpsController - **DECLARES_METHOD** -> holiday_ops.notification.listeners.IHolidayOpsController.setIsPiggyOpenAnimationTriggered (Runtime class dictionary)
- holiday_ops.notification.listeners.IHolidayOpsController - **DECLARES_METHOD** -> holiday_ops.notification.listeners.IHolidayOpsController.setResourceTypeFrom (Runtime class dictionary)
- holiday_ops.notification.listeners.IHolidayOpsController - **DECLARES_METHOD** -> holiday_ops.notification.listeners.IHolidayOpsController.setIsResourcesFinishVisited (Runtime class dictionary)
- holiday_ops.notification.listeners.IHolidayOpsController - **DECLARES_METHOD** -> holiday_ops.notification.listeners.IHolidayOpsController.chooseXPBonus (Runtime class dictionary)
- holiday_ops.notification.listeners.IHolidayOpsController - **DECLARES_METHOD** -> holiday_ops.notification.listeners.IHolidayOpsController.getInstalledToyInSlot (Runtime class dictionary)
- holiday_ops.notification.listeners.IHolidayOpsController - **DECLARES_METHOD** -> holiday_ops.notification.listeners.IHolidayOpsController.getResourceTypeFrom (Runtime class dictionary)
- holiday_ops.notification.listeners.IHolidayOpsController - **DECLARES_METHOD** -> holiday_ops.notification.listeners.IHolidayOpsController.setSomethingVisited (Runtime class dictionary)
- holiday_ops.notification.listeners.IHolidayOpsController - **DECLARES_METHOD** -> holiday_ops.notification.listeners.IHolidayOpsController.isMaxAtmosphereLevel (Runtime class dictionary)
- holiday_ops.notification.listeners.IHolidayOpsController - **DECLARES_METHOD** -> holiday_ops.notification.listeners.IHolidayOpsController.getTokenCount (Runtime class dictionary)
- holiday_ops.notification.listeners.IHolidayOpsController - **DECLARES_METHOD** -> holiday_ops.notification.listeners.IHolidayOpsController.setHangToyEffectEnabled (Runtime class dictionary)
- holiday_ops.notification.listeners.IHolidayOpsController - **DECLARES_METHOD** -> holiday_ops.notification.listeners.IHolidayOpsController.getEnvironmentState (Runtime class dictionary)
- holiday_ops.notification.listeners.IHolidayOpsController - **DECLARES_METHOD** -> holiday_ops.notification.listeners.IHolidayOpsController.getResourceTypeTo (Runtime class dictionary)
- holiday_ops.notification.listeners.IHolidayOpsController - **DECLARES_PROPERTY** -> holiday_ops.notification.listeners.IHolidayOpsController.surpriseBannerHelper (Runtime property descriptor)
- holiday_ops.notification.listeners.IHolidayOpsController - **DECLARES_PROPERTY** -> holiday_ops.notification.listeners.IHolidayOpsController.serverSettings (Runtime property descriptor)
- holiday_ops.notification.listeners.IHolidayOpsController - **DECLARES_METHOD** -> holiday_ops.notification.listeners.IHolidayOpsController.getHangarNameMask (Runtime class dictionary)
- holiday_ops.notification.listeners.IHolidayOpsController - **DECLARES_METHOD** -> holiday_ops.notification.listeners.IHolidayOpsController.getLevel (Runtime class dictionary)
- holiday_ops.notification.listeners.IHolidayOpsController - **DECLARES_METHOD** -> holiday_ops.notification.listeners.IHolidayOpsController.setIsSacksMarker (Runtime class dictionary)
- holiday_ops.notification.listeners.IHolidayOpsController - **DECLARES_METHOD** -> holiday_ops.notification.listeners.IHolidayOpsController.isFinished (Runtime class dictionary)
- holiday_ops.notification.listeners.IHolidayOpsController - **DECLARES_METHOD** -> holiday_ops.notification.listeners.IHolidayOpsController.getIsResourcesFinishVisited (Runtime class dictionary)
- holiday_ops.notification.listeners.IHolidayOpsController - **DECLARES_PROPERTY** -> holiday_ops.notification.listeners.IHolidayOpsController.currencies (Runtime property descriptor)
- holiday_ops.notification.listeners.IHolidayOpsController - **DECLARES_METHOD** -> holiday_ops.notification.listeners.IHolidayOpsController.getToysBySlot (Runtime class dictionary)
- holiday_ops.notification.listeners.IHolidayOpsController - **DECLARES_METHOD** -> holiday_ops.notification.listeners.IHolidayOpsController.isSackOwnerTokenReceived (Runtime class dictionary)
- holiday_ops.notification.listeners.IHolidayOpsController - **DECLARES_METHOD** -> holiday_ops.notification.listeners.IHolidayOpsController.checkForNewToysByType (Runtime class dictionary)
- holiday_ops.notification.listeners.IHolidayOpsController - **DECLARES_METHOD** -> holiday_ops.notification.listeners.IHolidayOpsController.prepareNotifications (Runtime class dictionary)
- holiday_ops.notification.listeners.IHolidayOpsController - **DECLARES_METHOD** -> holiday_ops.notification.listeners.IHolidayOpsController.isTokenReceived (Runtime class dictionary)
- holiday_ops.notification.listeners.IHolidayOpsController - **DECLARES_METHOD** -> holiday_ops.notification.listeners.IHolidayOpsController.isDogObtainTokenReceived (Runtime class dictionary)
- holiday_ops.notification.listeners.IHolidayOpsController - **DECLARES_PROPERTY** -> holiday_ops.notification.listeners.IHolidayOpsController.requester (Runtime property descriptor)
- holiday_ops.notification.listeners.IHolidayOpsController - **DECLARES_METHOD** -> holiday_ops.notification.listeners.IHolidayOpsController.convertResources (Runtime class dictionary)
- holiday_ops.notification.listeners.IHolidayOpsController - **DECLARES_METHOD** -> holiday_ops.notification.listeners.IHolidayOpsController.getLastViewedTab (Runtime class dictionary)
- holiday_ops.notification.listeners.IHolidayOpsController - **DECLARES_METHOD** -> holiday_ops.notification.listeners.IHolidayOpsController.hangToy (Runtime class dictionary)
- holiday_ops.notification.listeners.IHolidayOpsController - **DECLARES_METHOD** -> holiday_ops.notification.listeners.IHolidayOpsController.getPiggyTokensCount (Runtime class dictionary)
- holiday_ops.notification.listeners.IHolidayOpsController - **DECLARES_METHOD** -> holiday_ops.notification.listeners.IHolidayOpsController.getFriendsResourcesFinishVisited (Runtime class dictionary)
- holiday_ops.notification.listeners.IHolidayOpsController - **DECLARES_METHOD** -> holiday_ops.notification.listeners.IHolidayOpsController.getIsPiggyOpenAnimationTriggered (Runtime class dictionary)
- holiday_ops.notification.listeners.IHolidayOpsController - **DECLARES_METHOD** -> holiday_ops.notification.listeners.IHolidayOpsController.setResourceTypeTo (Runtime class dictionary)
- holiday_ops.notification.listeners.IHolidayOpsController - **DECLARES_METHOD** -> holiday_ops.notification.listeners.IHolidayOpsController.checkForNewToysInSlot (Runtime class dictionary)
- holiday_ops.notification.listeners.BaseReminderListener - **INHERITS** -> notification.listeners._NotificationListener (Runtime class __bases__)
- holiday_ops.notification.listeners.BaseReminderListener - **DECLARES_METHOD** -> holiday_ops.notification.listeners.BaseReminderListener._removeNotification (Runtime class dictionary)
- holiday_ops.notification.listeners.BaseReminderListener - **DECLARES_METHOD** -> holiday_ops.notification.listeners.BaseReminderListener._getNotificationType (Runtime class dictionary)
- holiday_ops.notification.listeners.BaseReminderListener - **DECLARES_METHOD** -> holiday_ops.notification.listeners.BaseReminderListener._createDecorator (Runtime class dictionary)
- holiday_ops.notification.listeners.BaseReminderListener - **DECLARES_METHOD** -> holiday_ops.notification.listeners.BaseReminderListener._notify (Runtime class dictionary)
- holiday_ops.notification.listeners.BaseReminderListener - **DECLARES_METHOD** -> holiday_ops.notification.listeners.BaseReminderListener._cmpNotifications (Runtime class dictionary)
- holiday_ops.notification.listeners.BaseReminderListener - **DECLARES_METHOD** -> holiday_ops.notification.listeners.BaseReminderListener._createNotificationData (Runtime class dictionary)
- holiday_ops.notification.listeners.BaseReminderListener - **DECLARES_METHOD** -> holiday_ops.notification.listeners.BaseReminderListener._notifyOrRemove (Runtime class dictionary)
- holiday_ops.notification.listeners.BaseReminderListener - **DECLARES_METHOD** -> holiday_ops.notification.listeners.BaseReminderListener._getNotificationId (Runtime class dictionary)
- holiday_ops.notification.listeners - **EXPOSES_RUNTIME_INSTANCE** -> gui.ClientUpdateManager._ClientUpdateManager (Instance found in module global namespace)
- holiday_ops.notification.listeners.EVENT_STATE - **INHERITS** -> __builtin__.object (Runtime class __bases__)
- holiday_ops.notification.listeners.HOMarketplaceAvailableDecorator - **INHERITS** -> holiday_ops.notification.decorators.HOMessageButtonDecorator (Runtime class __bases__)
- holiday_ops.notification.listeners.HOMarketplaceAvailableDecorator - **DECLARES_METHOD** -> holiday_ops.notification.listeners.HOMarketplaceAvailableDecorator._HOMarketplaceAvailableDecorator__makeEntity (Runtime class dictionary)
- holiday_ops.notification.listeners.HOMarketplaceAvailableDecorator - **DECLARES_METHOD** -> holiday_ops.notification.listeners.HOMarketplaceAvailableDecorator._HOMarketplaceAvailableDecorator__makeSettings (Runtime class dictionary)
- holiday_ops.notification.listeners.HOMarketplaceAvailableDecorator - **DECLARES_METHOD** -> holiday_ops.notification.listeners.HOMarketplaceAvailableDecorator.getType (Runtime class dictionary)
- holiday_ops.notification.listeners.HOMarketplaceAvailableDecorator - **DECLARES_METHOD** -> holiday_ops.notification.listeners.HOMarketplaceAvailableDecorator.getGroup (Runtime class dictionary)
- holiday_ops.notification.listeners.EVENT_BUS_SCOPE - **INHERITS** -> __builtin__.object (Runtime class __bases__)
- holiday_ops.notification.listeners - **IMPORTS** -> gui.SystemMessages (Runtime module namespace reference)