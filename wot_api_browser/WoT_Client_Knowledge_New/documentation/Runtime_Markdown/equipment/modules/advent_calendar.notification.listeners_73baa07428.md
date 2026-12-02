# advent_calendar.notification.listeners

- **Source:** REPL
- **Source Status:** CONFIRMED
- **Topic:** Equipment and Consumables
- **Identifier:** REPL://module/advent_calendar.notification.listeners
- **Objects:** 89
- **Updated:** 2026-12-02 10:57:22

## Objects

### advent_calendar.notification.listeners

- Type: module
- Evidence Levels: CONFIRMED

**Representation:**

advent_calendar/scripts/client/advent_calendar/notification/listeners.pyc

**Attributes and Metadata (JSON):**

{
  "attribute_count": 28, 
  "attribute_names": [
    "ADVENT_CALENDAR_DOORS_AVAILABLE_NOTIFICATION_NAME", 
    "AdventCalendar", 
    "AvailableDoorsNotificationState", 
    "BaseReminderListener", 
    "BigWorld", 
    "DoorState", 
    "DoorsAvailableDecorator", 
    "DoorsAvailableListener", 
    "IAdventCalendarController", 
    "IItemsCache", 
    "MIN_AVAILABLE_DOORS_REQUIRED_FOR_NOTIFICATION", 
    "NOTIFICATION_TYPE", 
    "NotificationData", 
    "NotificationPriorityLevel", 
    "SimpleNotifier", 
    "absolute_import", 
    "dependency", 
    "getAdventCalendarSetting", 
    "getDoorState", 
    "setAdventCalendarSetting", 
    "time_utils", 
    "uuid"
  ]
}

**Additional Topics:** Events and Handlers, Social Features and Communication

### advent_calendar.notification.listeners.ADVENT_CALENDAR_DOORS_AVAILABLE_NOTIFICATION_NAME

- Type: constant
- Evidence Levels: CONFIRMED

**Representation:**

AdventCalendarDoorsAvailable

**Attributes and Metadata (JSON):**

{
  "value_type": "__builtin__.str"
}

**Additional Topics:** Events and Handlers, Social Features and Communication

### advent_calendar.notification.listeners.AdventCalendar

- Type: class
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "attribute_count": 9, 
  "attribute_names": [
    "FIRST_ENTRY_NOTIFICATION_SHOWING_DAY", 
    "INTRO_SHOWN", 
    "LAST_DAY_POPUP_SEEN", 
    "LAST_HIGHLIGHTED_DOOR", 
    "SETTINGS"
  ], 
  "bases": [
    "__builtin__.object"
  ]
}

**Additional Topics:** Events and Handlers, Social Features and Communication

### advent_calendar.notification.listeners.AvailableDoorsNotificationState

- Type: class
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "attribute_count": 14, 
  "attribute_names": [
    "DOORS_AVAILABLE", 
    "FIRST_ENTRY", 
    "POST_EVENT", 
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

### advent_calendar.notification.listeners.AvailableDoorsNotificationState._member_type_

- Type: method
- Evidence Levels: CONFIRMED

**Documentation:**

The most base type

**Attributes and Metadata (JSON):**

{
  "owner_class": "advent_calendar.notification.listeners.AvailableDoorsNotificationState"
}

**Additional Topics:** Events and Handlers, Social Features and Communication

### advent_calendar.notification.listeners.BaseReminderListener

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

### advent_calendar.notification.listeners.BaseReminderListener._cmpNotifications

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, new, prev)

**Attributes and Metadata (JSON):**

{
  "owner_class": "advent_calendar.notification.listeners.BaseReminderListener"
}

**Additional Topics:** Events and Handlers, Social Features and Communication

### advent_calendar.notification.listeners.BaseReminderListener._createDecorator

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, data)

**Attributes and Metadata (JSON):**

{
  "owner_class": "advent_calendar.notification.listeners.BaseReminderListener"
}

**Additional Topics:** Events and Handlers, Python API and Object Model, Social Features and Communication

### advent_calendar.notification.listeners.BaseReminderListener._createNotificationData

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, **ctx)

**Attributes and Metadata (JSON):**

{
  "owner_class": "advent_calendar.notification.listeners.BaseReminderListener"
}

**Additional Topics:** Events and Handlers, Social Features and Communication

### advent_calendar.notification.listeners.BaseReminderListener._getNotificationId

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "advent_calendar.notification.listeners.BaseReminderListener"
}

**Additional Topics:** Events and Handlers, Social Features and Communication

### advent_calendar.notification.listeners.BaseReminderListener._getNotificationType

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "advent_calendar.notification.listeners.BaseReminderListener"
}

**Additional Topics:** Events and Handlers, Social Features and Communication

### advent_calendar.notification.listeners.BaseReminderListener._notify

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "advent_calendar.notification.listeners.BaseReminderListener"
}

**Additional Topics:** Events and Handlers, Social Features and Communication

### advent_calendar.notification.listeners.BaseReminderListener._notifyOrRemove

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "advent_calendar.notification.listeners.BaseReminderListener"
}

**Additional Topics:** Events and Handlers, Social Features and Communication

### advent_calendar.notification.listeners.BaseReminderListener._removeNotification

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "advent_calendar.notification.listeners.BaseReminderListener"
}

**Additional Topics:** Events and Handlers, Social Features and Communication

### advent_calendar.notification.listeners.DoorState

- Type: class
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "attribute_count": 15, 
  "attribute_names": [
    "CLOSED", 
    "EXPIRED", 
    "OPENED", 
    "READY_TO_OPEN", 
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

### advent_calendar.notification.listeners.DoorState._member_type_

- Type: method
- Evidence Levels: CONFIRMED

**Documentation:**

The most base type

**Attributes and Metadata (JSON):**

{
  "owner_class": "advent_calendar.notification.listeners.DoorState"
}

**Additional Topics:** Events and Handlers, Social Features and Communication

### advent_calendar.notification.listeners.DoorsAvailableDecorator

- Type: class
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "attribute_count": 7, 
  "attribute_names": [
    "_DoorsAvailableDecorator__makeEntity", 
    "_DoorsAvailableDecorator__makeSettings", 
    "getGroup", 
    "getType"
  ], 
  "bases": [
    "notification.decorators.MessageDecorator"
  ]
}

**Additional Topics:** Events and Handlers, Python API and Object Model, Social Features and Communication

### advent_calendar.notification.listeners.DoorsAvailableDecorator._DoorsAvailableDecorator__makeEntity

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, linkageData)

**Attributes and Metadata (JSON):**

{
  "owner_class": "advent_calendar.notification.listeners.DoorsAvailableDecorator"
}

**Additional Topics:** BigWorld Engine, Entities and Components, Events and Handlers, Python API and Object Model

### advent_calendar.notification.listeners.DoorsAvailableDecorator._DoorsAvailableDecorator__makeSettings

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (priority)

**Attributes and Metadata (JSON):**

{
  "owner_class": "advent_calendar.notification.listeners.DoorsAvailableDecorator"
}

**Additional Topics:** Events and Handlers, Python API and Object Model, Resources and Configuration, Social Features and Communication

### advent_calendar.notification.listeners.DoorsAvailableDecorator.getGroup

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "advent_calendar.notification.listeners.DoorsAvailableDecorator"
}

**Additional Topics:** Events and Handlers, Python API and Object Model, Social Features and Communication

### advent_calendar.notification.listeners.DoorsAvailableDecorator.getType

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "advent_calendar.notification.listeners.DoorsAvailableDecorator"
}

**Additional Topics:** Events and Handlers, Python API and Object Model, Social Features and Communication

### advent_calendar.notification.listeners.DoorsAvailableListener

- Type: class
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "attribute_count": 22, 
  "attribute_names": [
    "MSG_ID", 
    "_POPUP_NOTIFICATION_DELAY", 
    "_adventController", 
    "_cancelPopUpNotificationCallback", 
    "_createDecorator", 
    "_createNotificationData", 
    "_getDelay", 
    "_getFinalDayDelta", 
    "_getNotificationInfo", 
    "_getNotificationName", 
    "_isFirstDayPostEvent", 
    "_isLastDayPostEvent", 
    "_itemsCache", 
    "_notifyOrRemoveOrDelay", 
    "_startFinalDayNotifier", 
    "_stopFinalDayNotifier", 
    "_tryNotify", 
    "start", 
    "stop"
  ], 
  "bases": [
    "notification.listeners.BaseReminderListener"
  ]
}

**Additional Topics:** Events and Handlers, Social Features and Communication

### advent_calendar.notification.listeners.DoorsAvailableListener._cancelPopUpNotificationCallback

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "advent_calendar.notification.listeners.DoorsAvailableListener"
}

**Additional Topics:** Events and Handlers, Client-Server Communication, Social Features and Communication

### advent_calendar.notification.listeners.DoorsAvailableListener._createDecorator

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, data)

**Attributes and Metadata (JSON):**

{
  "owner_class": "advent_calendar.notification.listeners.DoorsAvailableListener"
}

**Additional Topics:** Events and Handlers, Python API and Object Model, Social Features and Communication

### advent_calendar.notification.listeners.DoorsAvailableListener._createNotificationData

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, savedData, priorityLevel, **kwargs)

**Attributes and Metadata (JSON):**

{
  "owner_class": "advent_calendar.notification.listeners.DoorsAvailableListener"
}

**Additional Topics:** Events and Handlers, Social Features and Communication

### advent_calendar.notification.listeners.DoorsAvailableListener._getDelay

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "advent_calendar.notification.listeners.DoorsAvailableListener"
}

**Additional Topics:** Events and Handlers, Social Features and Communication, Timers and Scheduling

### advent_calendar.notification.listeners.DoorsAvailableListener._getFinalDayDelta

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "advent_calendar.notification.listeners.DoorsAvailableListener"
}

**Additional Topics:** Events and Handlers, Social Features and Communication

### advent_calendar.notification.listeners.DoorsAvailableListener._getNotificationInfo

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, availableDoorsAmount)

**Attributes and Metadata (JSON):**

{
  "owner_class": "advent_calendar.notification.listeners.DoorsAvailableListener"
}

**Additional Topics:** Events and Handlers, Social Features and Communication

### advent_calendar.notification.listeners.DoorsAvailableListener._getNotificationName

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "advent_calendar.notification.listeners.DoorsAvailableListener"
}

**Additional Topics:** Events and Handlers, Social Features and Communication

### advent_calendar.notification.listeners.DoorsAvailableListener._isFirstDayPostEvent

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "advent_calendar.notification.listeners.DoorsAvailableListener"
}

**Additional Topics:** Events and Handlers, Social Features and Communication

### advent_calendar.notification.listeners.DoorsAvailableListener._isLastDayPostEvent

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "advent_calendar.notification.listeners.DoorsAvailableListener"
}

**Additional Topics:** Events and Handlers, Social Features and Communication

### advent_calendar.notification.listeners.DoorsAvailableListener._notifyOrRemoveOrDelay

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "advent_calendar.notification.listeners.DoorsAvailableListener"
}

**Additional Topics:** Events and Handlers, Social Features and Communication, Timers and Scheduling

### advent_calendar.notification.listeners.DoorsAvailableListener._startFinalDayNotifier

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "advent_calendar.notification.listeners.DoorsAvailableListener"
}

**Additional Topics:** Events and Handlers, Social Features and Communication

### advent_calendar.notification.listeners.DoorsAvailableListener._stopFinalDayNotifier

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "advent_calendar.notification.listeners.DoorsAvailableListener"
}

**Additional Topics:** Events and Handlers, Social Features and Communication

### advent_calendar.notification.listeners.DoorsAvailableListener._tryNotify

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "advent_calendar.notification.listeners.DoorsAvailableListener"
}

**Additional Topics:** Events and Handlers, Social Features and Communication

### advent_calendar.notification.listeners.DoorsAvailableListener.start

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, model)

**Attributes and Metadata (JSON):**

{
  "owner_class": "advent_calendar.notification.listeners.DoorsAvailableListener"
}

**Additional Topics:** Events and Handlers, Social Features and Communication

### advent_calendar.notification.listeners.DoorsAvailableListener.stop

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "advent_calendar.notification.listeners.DoorsAvailableListener"
}

**Additional Topics:** Events and Handlers, Social Features and Communication

### advent_calendar.notification.listeners.IAdventCalendarController

- Type: class
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "attribute_count": 32, 
  "attribute_names": [
    "awaitDoorOpenQuestCompletion", 
    "completedAwardsQuests", 
    "config", 
    "getAdventCalendarGroupedQuestsRewards", 
    "getCurrentDayNumber", 
    "getCurrentTime", 
    "getDoorOpenQuestName", 
    "getDoorOpenTimeUI", 
    "getDoorOpenTokenName", 
    "getQuestByDayId", 
    "getRewardsLootBox", 
    "isActive", 
    "isAvailable", 
    "isAvailableAndActivePhase", 
    "isAvailableAndPostActivePhase", 
    "isDoorOpened", 
    "isEnabled", 
    "isFirstEventDay", 
    "isInActivePhase", 
    "isInPostActivePhase", 
    "lootBoxesTooltipConfig", 
    "onConfigChanged", 
    "onDoorOpened", 
    "onDoorsStateChanged", 
    "onLootBoxesConfigChanged", 
    "postEventEndDate", 
    "postEventStartDate", 
    "progressionQuestMayBeCompleted", 
    "progressionRewardQuestsOrdered", 
    "startDate"
  ], 
  "bases": [
    "skeletons.gui.game_control.IGameController"
  ]
}

**Additional Topics:** Entities and Components, Events and Handlers, Social Features and Communication

### advent_calendar.notification.listeners.IAdventCalendarController.awaitDoorOpenQuestCompletion

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, dayID, currency)

**Attributes and Metadata (JSON):**

{
  "owner_class": "advent_calendar.notification.listeners.IAdventCalendarController"
}

**Additional Topics:** Entities and Components, Events and Handlers, Missions and Objectives, Social Features and Communication

### advent_calendar.notification.listeners.IAdventCalendarController.completedAwardsQuests

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "advent_calendar.notification.listeners.IAdventCalendarController"
}

**Additional Topics:** Entities and Components, Events and Handlers, Missions and Objectives, Social Features and Communication

### advent_calendar.notification.listeners.IAdventCalendarController.config

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "advent_calendar.notification.listeners.IAdventCalendarController"
}

**Additional Topics:** Entities and Components, Events and Handlers, Resources and Configuration, Social Features and Communication

### advent_calendar.notification.listeners.IAdventCalendarController.getAdventCalendarGroupedQuestsRewards

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "advent_calendar.notification.listeners.IAdventCalendarController"
}

**Additional Topics:** Entities and Components, Events and Handlers, Missions and Objectives, Progression and Economy

### advent_calendar.notification.listeners.IAdventCalendarController.getCurrentDayNumber

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "advent_calendar.notification.listeners.IAdventCalendarController"
}

**Additional Topics:** Entities and Components, Events and Handlers, Social Features and Communication

### advent_calendar.notification.listeners.IAdventCalendarController.getCurrentTime

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "advent_calendar.notification.listeners.IAdventCalendarController"
}

**Additional Topics:** Entities and Components, Events and Handlers, Social Features and Communication

### advent_calendar.notification.listeners.IAdventCalendarController.getDoorOpenQuestName

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, day)

**Attributes and Metadata (JSON):**

{
  "owner_class": "advent_calendar.notification.listeners.IAdventCalendarController"
}

**Additional Topics:** Entities and Components, Events and Handlers, Missions and Objectives, Social Features and Communication

### advent_calendar.notification.listeners.IAdventCalendarController.getDoorOpenTimeUI

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, doorId)

**Attributes and Metadata (JSON):**

{
  "owner_class": "advent_calendar.notification.listeners.IAdventCalendarController"
}

**Additional Topics:** Entities and Components, Events and Handlers, Social Features and Communication

### advent_calendar.notification.listeners.IAdventCalendarController.getDoorOpenTokenName

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, day)

**Attributes and Metadata (JSON):**

{
  "owner_class": "advent_calendar.notification.listeners.IAdventCalendarController"
}

**Additional Topics:** Entities and Components, Events and Handlers, Social Features and Communication

### advent_calendar.notification.listeners.IAdventCalendarController.getQuestByDayId

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, dayId)

**Attributes and Metadata (JSON):**

{
  "owner_class": "advent_calendar.notification.listeners.IAdventCalendarController"
}

**Additional Topics:** Entities and Components, Events and Handlers, Missions and Objectives, Social Features and Communication

### advent_calendar.notification.listeners.IAdventCalendarController.getRewardsLootBox

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "advent_calendar.notification.listeners.IAdventCalendarController"
}

**Additional Topics:** Entities and Components, Events and Handlers, Progression and Economy, Social Features and Communication

### advent_calendar.notification.listeners.IAdventCalendarController.isActive

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "advent_calendar.notification.listeners.IAdventCalendarController"
}

**Additional Topics:** Entities and Components, Events and Handlers, Social Features and Communication

### advent_calendar.notification.listeners.IAdventCalendarController.isAvailable

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "advent_calendar.notification.listeners.IAdventCalendarController"
}

**Additional Topics:** Entities and Components, Events and Handlers, Social Features and Communication

### advent_calendar.notification.listeners.IAdventCalendarController.isAvailableAndActivePhase

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "advent_calendar.notification.listeners.IAdventCalendarController"
}

**Additional Topics:** Entities and Components, Events and Handlers, Social Features and Communication

### advent_calendar.notification.listeners.IAdventCalendarController.isAvailableAndPostActivePhase

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "advent_calendar.notification.listeners.IAdventCalendarController"
}

**Additional Topics:** Entities and Components, Events and Handlers, Social Features and Communication

### advent_calendar.notification.listeners.IAdventCalendarController.isDoorOpened

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, dayID)

**Attributes and Metadata (JSON):**

{
  "owner_class": "advent_calendar.notification.listeners.IAdventCalendarController"
}

**Additional Topics:** Entities and Components, Events and Handlers, Social Features and Communication

### advent_calendar.notification.listeners.IAdventCalendarController.isEnabled

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "advent_calendar.notification.listeners.IAdventCalendarController"
}

**Additional Topics:** Entities and Components, Events and Handlers, Social Features and Communication

### advent_calendar.notification.listeners.IAdventCalendarController.isFirstEventDay

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "advent_calendar.notification.listeners.IAdventCalendarController"
}

**Additional Topics:** Events and Handlers, Entities and Components, Social Features and Communication

### advent_calendar.notification.listeners.IAdventCalendarController.isInActivePhase

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "advent_calendar.notification.listeners.IAdventCalendarController"
}

**Additional Topics:** Entities and Components, Events and Handlers, Social Features and Communication

### advent_calendar.notification.listeners.IAdventCalendarController.isInPostActivePhase

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "advent_calendar.notification.listeners.IAdventCalendarController"
}

**Additional Topics:** Entities and Components, Events and Handlers, Social Features and Communication

### advent_calendar.notification.listeners.IAdventCalendarController.lootBoxesTooltipConfig

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "advent_calendar.notification.listeners.IAdventCalendarController"
}

**Additional Topics:** Entities and Components, Events and Handlers, Resources and Configuration, Social Features and Communication

### advent_calendar.notification.listeners.IAdventCalendarController.postEventEndDate

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "advent_calendar.notification.listeners.IAdventCalendarController"
}

**Additional Topics:** Events and Handlers, Entities and Components, Social Features and Communication

### advent_calendar.notification.listeners.IAdventCalendarController.postEventStartDate

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "advent_calendar.notification.listeners.IAdventCalendarController"
}

**Additional Topics:** Events and Handlers, Entities and Components, Social Features and Communication

### advent_calendar.notification.listeners.IAdventCalendarController.progressionQuestMayBeCompleted

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "advent_calendar.notification.listeners.IAdventCalendarController"
}

**Additional Topics:** Entities and Components, Events and Handlers, Missions and Objectives, Progression and Economy

### advent_calendar.notification.listeners.IAdventCalendarController.progressionRewardQuestsOrdered

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "advent_calendar.notification.listeners.IAdventCalendarController"
}

**Additional Topics:** Progression and Economy, Entities and Components, Events and Handlers, Missions and Objectives

### advent_calendar.notification.listeners.IAdventCalendarController.startDate

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "advent_calendar.notification.listeners.IAdventCalendarController"
}

**Additional Topics:** Entities and Components, Events and Handlers, Social Features and Communication

### advent_calendar.notification.listeners.IItemsCache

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

### advent_calendar.notification.listeners.IItemsCache.compatVehiclesCache

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "advent_calendar.notification.listeners.IItemsCache"
}

**Additional Topics:** Events and Handlers, Social Features and Communication, Vehicles

### advent_calendar.notification.listeners.IItemsCache.fini

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "advent_calendar.notification.listeners.IItemsCache"
}

**Additional Topics:** Events and Handlers, Social Features and Communication

### advent_calendar.notification.listeners.IItemsCache.init

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "advent_calendar.notification.listeners.IItemsCache"
}

**Additional Topics:** Events and Handlers, Social Features and Communication

### advent_calendar.notification.listeners.IItemsCache.items

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "advent_calendar.notification.listeners.IItemsCache"
}

**Additional Topics:** Events and Handlers, Social Features and Communication

### advent_calendar.notification.listeners.IItemsCache.onDisconnected

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "advent_calendar.notification.listeners.IItemsCache"
}

**Additional Topics:** Events and Handlers, Social Features and Communication

### advent_calendar.notification.listeners.IItemsCache.update

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "advent_calendar.notification.listeners.IItemsCache"
}

**Additional Topics:** Events and Handlers, Social Features and Communication

### advent_calendar.notification.listeners.IItemsCache.waitForSync

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "advent_calendar.notification.listeners.IItemsCache"
}

**Additional Topics:** Client-Server Communication, Events and Handlers, Social Features and Communication

### advent_calendar.notification.listeners.MIN_AVAILABLE_DOORS_REQUIRED_FOR_NOTIFICATION

- Type: constant
- Evidence Levels: CONFIRMED

**Representation:**

2

**Attributes and Metadata (JSON):**

{
  "value_type": "__builtin__.int"
}

**Additional Topics:** Events and Handlers, Social Features and Communication

### advent_calendar.notification.listeners.NOTIFICATION_TYPE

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

### advent_calendar.notification.listeners.NotificationData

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

### advent_calendar.notification.listeners.NotificationData._asdict

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (t)

**Attributes and Metadata (JSON):**

{
  "owner_class": "advent_calendar.notification.listeners.NotificationData"
}

**Additional Topics:** Events and Handlers, Social Features and Communication

### advent_calendar.notification.listeners.NotificationData._make

- Type: method
- Evidence Levels: CONFIRMED

**Documentation:**

Make a new NotificationData object from a sequence or iterable

**Attributes and Metadata (JSON):**

{
  "owner_class": "advent_calendar.notification.listeners.NotificationData"
}

**Additional Topics:** Events and Handlers, Social Features and Communication

### advent_calendar.notification.listeners.NotificationData._replace

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (_self, **kwds)

**Documentation:**

Return a new NotificationData object replacing specified fields with new values

**Attributes and Metadata (JSON):**

{
  "owner_class": "advent_calendar.notification.listeners.NotificationData"
}

**Additional Topics:** Events and Handlers, Social Features and Communication

### advent_calendar.notification.listeners.NotificationData.entity

- Type: property
- Evidence Levels: CONFIRMED

**Documentation:**

Alias for field number 3

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "advent_calendar.notification.listeners.NotificationData"
}

**Additional Topics:** BigWorld Engine, Entities and Components, Events and Handlers, Social Features and Communication

### advent_calendar.notification.listeners.NotificationData.entityID

- Type: property
- Evidence Levels: CONFIRMED

**Documentation:**

Alias for field number 0

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "advent_calendar.notification.listeners.NotificationData"
}

**Additional Topics:** BigWorld Engine, Entities and Components, Events and Handlers, Social Features and Communication

### advent_calendar.notification.listeners.NotificationData.priorityLevel

- Type: property
- Evidence Levels: CONFIRMED

**Documentation:**

Alias for field number 2

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "advent_calendar.notification.listeners.NotificationData"
}

**Additional Topics:** Events and Handlers, Social Features and Communication

### advent_calendar.notification.listeners.NotificationData.savedData

- Type: property
- Evidence Levels: CONFIRMED

**Documentation:**

Alias for field number 1

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "advent_calendar.notification.listeners.NotificationData"
}

**Additional Topics:** Events and Handlers, Social Features and Communication

### advent_calendar.notification.listeners.NotificationPriorityLevel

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

### advent_calendar.notification.listeners.NotificationPriorityLevel.convertFromNC

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (cls, priority)

**Attributes and Metadata (JSON):**

{
  "owner_class": "advent_calendar.notification.listeners.NotificationPriorityLevel"
}

**Additional Topics:** Events and Handlers, Social Features and Communication

### advent_calendar.notification.listeners.SimpleNotifier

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

**Additional Topics:** Events and Handlers, Social Features and Communication

### advent_calendar.notification.listeners.SimpleNotifier._getNextNotificationDelta

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, delta)

**Attributes and Metadata (JSON):**

{
  "owner_class": "advent_calendar.notification.listeners.SimpleNotifier"
}

**Additional Topics:** Events and Handlers, Social Features and Communication

### advent_calendar.notification.listeners.getAdventCalendarSetting

- Type: function
- Evidence Levels: CONFIRMED
- Signature: (settingName)

**Attributes and Metadata (JSON):**

{
  "callable": true
}

**Additional Topics:** Events and Handlers, Social Features and Communication

### advent_calendar.notification.listeners.getDoorState

- Type: function
- Evidence Levels: CONFIRMED
- Signature: (*args, **kwargs)

**Attributes and Metadata (JSON):**

{
  "callable": true
}

**Additional Topics:** Events and Handlers, Social Features and Communication

### advent_calendar.notification.listeners.setAdventCalendarSetting

- Type: function
- Evidence Levels: CONFIRMED
- Signature: (settingName, settingValue)

**Attributes and Metadata (JSON):**

{
  "callable": true
}

**Additional Topics:** Events and Handlers, Social Features and Communication

## Relationships

- advent_calendar.notification.listeners.IAdventCalendarController - **INHERITS** -> skeletons.gui.game_control.IGameController (Runtime class __bases__)
- advent_calendar.notification.listeners.IAdventCalendarController - **DECLARES_PROPERTY** -> advent_calendar.notification.listeners.IAdventCalendarController.startDate (Runtime property descriptor)
- advent_calendar.notification.listeners.IAdventCalendarController - **DECLARES_METHOD** -> advent_calendar.notification.listeners.IAdventCalendarController.isAvailableAndPostActivePhase (Runtime class dictionary)
- advent_calendar.notification.listeners.IAdventCalendarController - **DECLARES_PROPERTY** -> advent_calendar.notification.listeners.IAdventCalendarController.lootBoxesTooltipConfig (Runtime property descriptor)
- advent_calendar.notification.listeners.IAdventCalendarController - **DECLARES_METHOD** -> advent_calendar.notification.listeners.IAdventCalendarController.getDoorOpenTokenName (Runtime class dictionary)
- advent_calendar.notification.listeners.IAdventCalendarController - **DECLARES_PROPERTY** -> advent_calendar.notification.listeners.IAdventCalendarController.isActive (Runtime property descriptor)
- advent_calendar.notification.listeners.IAdventCalendarController - **DECLARES_METHOD** -> advent_calendar.notification.listeners.IAdventCalendarController.getAdventCalendarGroupedQuestsRewards (Runtime class dictionary)
- advent_calendar.notification.listeners.IAdventCalendarController - **DECLARES_METHOD** -> advent_calendar.notification.listeners.IAdventCalendarController.isInPostActivePhase (Runtime class dictionary)
- advent_calendar.notification.listeners.IAdventCalendarController - **DECLARES_PROPERTY** -> advent_calendar.notification.listeners.IAdventCalendarController.postEventStartDate (Runtime property descriptor)
- advent_calendar.notification.listeners.IAdventCalendarController - **DECLARES_METHOD** -> advent_calendar.notification.listeners.IAdventCalendarController.getQuestByDayId (Runtime class dictionary)
- advent_calendar.notification.listeners.IAdventCalendarController - **DECLARES_METHOD** -> advent_calendar.notification.listeners.IAdventCalendarController.isAvailableAndActivePhase (Runtime class dictionary)
- advent_calendar.notification.listeners.IAdventCalendarController - **DECLARES_METHOD** -> advent_calendar.notification.listeners.IAdventCalendarController.getCurrentDayNumber (Runtime class dictionary)
- advent_calendar.notification.listeners.IAdventCalendarController - **DECLARES_METHOD** -> advent_calendar.notification.listeners.IAdventCalendarController.getDoorOpenTimeUI (Runtime class dictionary)
- advent_calendar.notification.listeners.IAdventCalendarController - **DECLARES_PROPERTY** -> advent_calendar.notification.listeners.IAdventCalendarController.isEnabled (Runtime property descriptor)
- advent_calendar.notification.listeners.IAdventCalendarController - **DECLARES_METHOD** -> advent_calendar.notification.listeners.IAdventCalendarController.isDoorOpened (Runtime class dictionary)
- advent_calendar.notification.listeners.IAdventCalendarController - **DECLARES_PROPERTY** -> advent_calendar.notification.listeners.IAdventCalendarController.postEventEndDate (Runtime property descriptor)
- advent_calendar.notification.listeners.IAdventCalendarController - **DECLARES_PROPERTY** -> advent_calendar.notification.listeners.IAdventCalendarController.getCurrentTime (Runtime property descriptor)
- advent_calendar.notification.listeners.IAdventCalendarController - **DECLARES_METHOD** -> advent_calendar.notification.listeners.IAdventCalendarController.progressionQuestMayBeCompleted (Runtime class dictionary)
- advent_calendar.notification.listeners.IAdventCalendarController - **DECLARES_METHOD** -> advent_calendar.notification.listeners.IAdventCalendarController.getDoorOpenQuestName (Runtime class dictionary)
- advent_calendar.notification.listeners.IAdventCalendarController - **DECLARES_PROPERTY** -> advent_calendar.notification.listeners.IAdventCalendarController.completedAwardsQuests (Runtime property descriptor)
- advent_calendar.notification.listeners.IAdventCalendarController - **DECLARES_METHOD** -> advent_calendar.notification.listeners.IAdventCalendarController.awaitDoorOpenQuestCompletion (Runtime class dictionary)
- advent_calendar.notification.listeners.IAdventCalendarController - **DECLARES_METHOD** -> advent_calendar.notification.listeners.IAdventCalendarController.getRewardsLootBox (Runtime class dictionary)
- advent_calendar.notification.listeners.IAdventCalendarController - **DECLARES_METHOD** -> advent_calendar.notification.listeners.IAdventCalendarController.isAvailable (Runtime class dictionary)
- advent_calendar.notification.listeners.IAdventCalendarController - **DECLARES_METHOD** -> advent_calendar.notification.listeners.IAdventCalendarController.isInActivePhase (Runtime class dictionary)
- advent_calendar.notification.listeners.IAdventCalendarController - **DECLARES_PROPERTY** -> advent_calendar.notification.listeners.IAdventCalendarController.config (Runtime property descriptor)
- advent_calendar.notification.listeners.IAdventCalendarController - **DECLARES_PROPERTY** -> advent_calendar.notification.listeners.IAdventCalendarController.progressionRewardQuestsOrdered (Runtime property descriptor)
- advent_calendar.notification.listeners.IAdventCalendarController - **DECLARES_METHOD** -> advent_calendar.notification.listeners.IAdventCalendarController.isFirstEventDay (Runtime class dictionary)
- advent_calendar.notification.listeners.SimpleNotifier - **INHERITS** -> gui.shared.utils.scheduled_notifications._Notifier (Runtime class __bases__)
- advent_calendar.notification.listeners.SimpleNotifier - **DECLARES_METHOD** -> advent_calendar.notification.listeners.SimpleNotifier._getNextNotificationDelta (Runtime class dictionary)
- advent_calendar.notification.listeners.AdventCalendar - **INHERITS** -> __builtin__.object (Runtime class __bases__)
- advent_calendar.notification.listeners - **IMPORTS** -> helpers.time_utils (Runtime module namespace reference)
- advent_calendar.notification.listeners.NOTIFICATION_TYPE - **INHERITS** -> __builtin__.object (Runtime class __bases__)
- advent_calendar.notification.listeners.DoorsAvailableListener - **INHERITS** -> notification.listeners.BaseReminderListener (Runtime class __bases__)
- advent_calendar.notification.listeners.DoorsAvailableListener - **DECLARES_METHOD** -> advent_calendar.notification.listeners.DoorsAvailableListener._tryNotify (Runtime class dictionary)
- advent_calendar.notification.listeners.DoorsAvailableListener - **DECLARES_METHOD** -> advent_calendar.notification.listeners.DoorsAvailableListener._createDecorator (Runtime class dictionary)
- advent_calendar.notification.listeners.DoorsAvailableListener - **DECLARES_METHOD** -> advent_calendar.notification.listeners.DoorsAvailableListener.stop (Runtime class dictionary)
- advent_calendar.notification.listeners.DoorsAvailableListener - **DECLARES_METHOD** -> advent_calendar.notification.listeners.DoorsAvailableListener._stopFinalDayNotifier (Runtime class dictionary)
- advent_calendar.notification.listeners.DoorsAvailableListener - **DECLARES_METHOD** -> advent_calendar.notification.listeners.DoorsAvailableListener._isLastDayPostEvent (Runtime class dictionary)
- advent_calendar.notification.listeners.DoorsAvailableListener - **DECLARES_METHOD** -> advent_calendar.notification.listeners.DoorsAvailableListener._getFinalDayDelta (Runtime class dictionary)
- advent_calendar.notification.listeners.DoorsAvailableListener - **DECLARES_METHOD** -> advent_calendar.notification.listeners.DoorsAvailableListener._getDelay (Runtime class dictionary)
- advent_calendar.notification.listeners.DoorsAvailableListener - **DECLARES_METHOD** -> advent_calendar.notification.listeners.DoorsAvailableListener._startFinalDayNotifier (Runtime class dictionary)
- advent_calendar.notification.listeners.DoorsAvailableListener - **DECLARES_METHOD** -> advent_calendar.notification.listeners.DoorsAvailableListener._getNotificationName (Runtime class dictionary)
- advent_calendar.notification.listeners.DoorsAvailableListener - **DECLARES_METHOD** -> advent_calendar.notification.listeners.DoorsAvailableListener._getNotificationInfo (Runtime class dictionary)
- advent_calendar.notification.listeners.DoorsAvailableListener - **DECLARES_METHOD** -> advent_calendar.notification.listeners.DoorsAvailableListener._cancelPopUpNotificationCallback (Runtime class dictionary)
- advent_calendar.notification.listeners.DoorsAvailableListener - **DECLARES_METHOD** -> advent_calendar.notification.listeners.DoorsAvailableListener._isFirstDayPostEvent (Runtime class dictionary)
- advent_calendar.notification.listeners.DoorsAvailableListener - **DECLARES_METHOD** -> advent_calendar.notification.listeners.DoorsAvailableListener.start (Runtime class dictionary)
- advent_calendar.notification.listeners.DoorsAvailableListener - **DECLARES_METHOD** -> advent_calendar.notification.listeners.DoorsAvailableListener._notifyOrRemoveOrDelay (Runtime class dictionary)
- advent_calendar.notification.listeners.DoorsAvailableListener - **DECLARES_METHOD** -> advent_calendar.notification.listeners.DoorsAvailableListener._createNotificationData (Runtime class dictionary)
- advent_calendar.notification.listeners.IItemsCache - **INHERITS** -> skeletons.gui.shared.utils.requesters.IRequester (Runtime class __bases__)
- advent_calendar.notification.listeners.IItemsCache - **DECLARES_PROPERTY** -> advent_calendar.notification.listeners.IItemsCache.waitForSync (Runtime property descriptor)
- advent_calendar.notification.listeners.IItemsCache - **DECLARES_PROPERTY** -> advent_calendar.notification.listeners.IItemsCache.items (Runtime property descriptor)
- advent_calendar.notification.listeners.IItemsCache - **DECLARES_PROPERTY** -> advent_calendar.notification.listeners.IItemsCache.compatVehiclesCache (Runtime property descriptor)
- advent_calendar.notification.listeners.IItemsCache - **DECLARES_METHOD** -> advent_calendar.notification.listeners.IItemsCache.update (Runtime class dictionary)
- advent_calendar.notification.listeners.IItemsCache - **DECLARES_METHOD** -> advent_calendar.notification.listeners.IItemsCache.fini (Runtime class dictionary)
- advent_calendar.notification.listeners.IItemsCache - **DECLARES_METHOD** -> advent_calendar.notification.listeners.IItemsCache.init (Runtime class dictionary)
- advent_calendar.notification.listeners.IItemsCache - **DECLARES_METHOD** -> advent_calendar.notification.listeners.IItemsCache.onDisconnected (Runtime class dictionary)
- advent_calendar.notification.listeners - **IMPORTS** -> uuid (Runtime module namespace reference)
- advent_calendar.notification.listeners.AvailableDoorsNotificationState - **INHERITS** -> enum.Enum (Runtime class __bases__)
- advent_calendar.notification.listeners.AvailableDoorsNotificationState - **DECLARES_METHOD** -> advent_calendar.notification.listeners.AvailableDoorsNotificationState._member_type_ (Runtime class dictionary)
- advent_calendar.notification.listeners.NotificationData - **INHERITS** -> __builtin__.tuple (Runtime class __bases__)
- advent_calendar.notification.listeners.NotificationData - **DECLARES_PROPERTY** -> advent_calendar.notification.listeners.NotificationData.priorityLevel (Runtime property descriptor)
- advent_calendar.notification.listeners.NotificationData - **DECLARES_METHOD** -> advent_calendar.notification.listeners.NotificationData._make (Runtime class dictionary)
- advent_calendar.notification.listeners.NotificationData - **DECLARES_PROPERTY** -> advent_calendar.notification.listeners.NotificationData.entity (Runtime property descriptor)
- advent_calendar.notification.listeners.NotificationData - **DECLARES_METHOD** -> advent_calendar.notification.listeners.NotificationData._replace (Runtime class dictionary)
- advent_calendar.notification.listeners.NotificationData - **DECLARES_METHOD** -> advent_calendar.notification.listeners.NotificationData._asdict (Runtime class dictionary)
- advent_calendar.notification.listeners.NotificationData - **DECLARES_PROPERTY** -> advent_calendar.notification.listeners.NotificationData.savedData (Runtime property descriptor)
- advent_calendar.notification.listeners.NotificationData - **DECLARES_PROPERTY** -> advent_calendar.notification.listeners.NotificationData.entityID (Runtime property descriptor)
- advent_calendar.notification.listeners.BaseReminderListener - **INHERITS** -> notification.listeners._NotificationListener (Runtime class __bases__)
- advent_calendar.notification.listeners.BaseReminderListener - **DECLARES_METHOD** -> advent_calendar.notification.listeners.BaseReminderListener._removeNotification (Runtime class dictionary)
- advent_calendar.notification.listeners.BaseReminderListener - **DECLARES_METHOD** -> advent_calendar.notification.listeners.BaseReminderListener._getNotificationType (Runtime class dictionary)
- advent_calendar.notification.listeners.BaseReminderListener - **DECLARES_METHOD** -> advent_calendar.notification.listeners.BaseReminderListener._createDecorator (Runtime class dictionary)
- advent_calendar.notification.listeners.BaseReminderListener - **DECLARES_METHOD** -> advent_calendar.notification.listeners.BaseReminderListener._notify (Runtime class dictionary)
- advent_calendar.notification.listeners.BaseReminderListener - **DECLARES_METHOD** -> advent_calendar.notification.listeners.BaseReminderListener._cmpNotifications (Runtime class dictionary)
- advent_calendar.notification.listeners.BaseReminderListener - **DECLARES_METHOD** -> advent_calendar.notification.listeners.BaseReminderListener._createNotificationData (Runtime class dictionary)
- advent_calendar.notification.listeners.BaseReminderListener - **DECLARES_METHOD** -> advent_calendar.notification.listeners.BaseReminderListener._notifyOrRemove (Runtime class dictionary)
- advent_calendar.notification.listeners.BaseReminderListener - **DECLARES_METHOD** -> advent_calendar.notification.listeners.BaseReminderListener._getNotificationId (Runtime class dictionary)
- advent_calendar.notification.listeners.NotificationPriorityLevel - **INHERITS** -> __builtin__.object (Runtime class __bases__)
- advent_calendar.notification.listeners.NotificationPriorityLevel - **DECLARES_METHOD** -> advent_calendar.notification.listeners.NotificationPriorityLevel.convertFromNC (Runtime class dictionary)
- advent_calendar.notification.listeners - **IMPORTS** -> BigWorld (Runtime module namespace reference)
- advent_calendar.notification.listeners.DoorsAvailableDecorator - **INHERITS** -> notification.decorators.MessageDecorator (Runtime class __bases__)
- advent_calendar.notification.listeners.DoorsAvailableDecorator - **DECLARES_METHOD** -> advent_calendar.notification.listeners.DoorsAvailableDecorator._DoorsAvailableDecorator__makeEntity (Runtime class dictionary)
- advent_calendar.notification.listeners.DoorsAvailableDecorator - **DECLARES_METHOD** -> advent_calendar.notification.listeners.DoorsAvailableDecorator._DoorsAvailableDecorator__makeSettings (Runtime class dictionary)
- advent_calendar.notification.listeners.DoorsAvailableDecorator - **DECLARES_METHOD** -> advent_calendar.notification.listeners.DoorsAvailableDecorator.getType (Runtime class dictionary)
- advent_calendar.notification.listeners.DoorsAvailableDecorator - **DECLARES_METHOD** -> advent_calendar.notification.listeners.DoorsAvailableDecorator.getGroup (Runtime class dictionary)
- advent_calendar.notification.listeners - **IMPORTS** -> helpers.dependency (Runtime module namespace reference)
- advent_calendar.notification.listeners.DoorState - **INHERITS** -> enum.Enum (Runtime class __bases__)
- advent_calendar.notification.listeners.DoorState - **DECLARES_METHOD** -> advent_calendar.notification.listeners.DoorState._member_type_ (Runtime class dictionary)