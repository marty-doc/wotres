# advent_calendar.notification

- **Source:** REPL
- **Source Status:** CONFIRMED
- **Topic:** Equipment and Consumables
- **Identifier:** REPL://module/advent_calendar.notification
- **Objects:** 30
- **Updated:** 2026-12-02 10:57:22

## Objects

### advent_calendar.notification

- Type: module
- Evidence Levels: CONFIRMED

**Representation:**

advent_calendar/scripts/client/advent_calendar/notification/__init__.pyc

**Attributes and Metadata (JSON):**

{
  "attribute_count": 19, 
  "attribute_names": [
    "ADVENT_CALENDAR_DOORS_AVAILABLE_NOTIFICATION_NAME", 
    "AvailableDoorsView", 
    "DoorsAvailableListener", 
    "ProxyInjection", 
    "R", 
    "absolute_import", 
    "collectDoorsAvailableListener", 
    "decorators", 
    "listeners", 
    "registerAdventNotifications", 
    "registerGamefaceNotifications", 
    "registerNotificationsListeners"
  ]
}

**Additional Topics:** Social Features and Communication

### advent_calendar.notification.ADVENT_CALENDAR_DOORS_AVAILABLE_NOTIFICATION_NAME

- Type: constant
- Evidence Levels: CONFIRMED

**Representation:**

AdventCalendarDoorsAvailable

**Attributes and Metadata (JSON):**

{
  "value_type": "__builtin__.str"
}

**Additional Topics:** Social Features and Communication

### advent_calendar.notification.AvailableDoorsView

- Type: class
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "attribute_count": 16, 
  "attribute_names": [
    "_BACKGROUND_RESOURCE", 
    "_DESCRIPTION_RESOURCE", 
    "_abc_cache", 
    "_abc_negative_cache", 
    "_abc_negative_cache_version", 
    "_abc_registry", 
    "_adventController", 
    "_getEvents", 
    "_onClick", 
    "_update", 
    "rewardImagePath", 
    "viewModel"
  ], 
  "bases": [
    "gui.impl.lobby.gf_notifications.notification_base.NotificationBase"
  ]
}

**Additional Topics:** User Interface, Social Features and Communication

### advent_calendar.notification.AvailableDoorsView._getEvents

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "advent_calendar.notification.AvailableDoorsView"
}

**Additional Topics:** Events and Handlers, User Interface, Social Features and Communication

### advent_calendar.notification.AvailableDoorsView._onClick

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "advent_calendar.notification.AvailableDoorsView"
}

**Additional Topics:** User Interface, Social Features and Communication

### advent_calendar.notification.AvailableDoorsView._update

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "advent_calendar.notification.AvailableDoorsView"
}

**Additional Topics:** User Interface, Social Features and Communication

### advent_calendar.notification.AvailableDoorsView.rewardImagePath

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "advent_calendar.notification.AvailableDoorsView"
}

**Additional Topics:** File System and Packages, User Interface, Progression and Economy, Social Features and Communication

### advent_calendar.notification.AvailableDoorsView.viewModel

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "advent_calendar.notification.AvailableDoorsView"
}

**Additional Topics:** Battle Modes and Scenarios, User Interface, Social Features and Communication

### advent_calendar.notification.DoorsAvailableListener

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

### advent_calendar.notification.DoorsAvailableListener._cancelPopUpNotificationCallback

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "advent_calendar.notification.DoorsAvailableListener"
}

**Additional Topics:** Events and Handlers, Client-Server Communication, Social Features and Communication

### advent_calendar.notification.DoorsAvailableListener._createDecorator

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, data)

**Attributes and Metadata (JSON):**

{
  "owner_class": "advent_calendar.notification.DoorsAvailableListener"
}

**Additional Topics:** Events and Handlers, Python API and Object Model, Social Features and Communication

### advent_calendar.notification.DoorsAvailableListener._createNotificationData

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, savedData, priorityLevel, **kwargs)

**Attributes and Metadata (JSON):**

{
  "owner_class": "advent_calendar.notification.DoorsAvailableListener"
}

**Additional Topics:** Events and Handlers, Social Features and Communication

### advent_calendar.notification.DoorsAvailableListener._getDelay

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "advent_calendar.notification.DoorsAvailableListener"
}

**Additional Topics:** Events and Handlers, Social Features and Communication, Timers and Scheduling

### advent_calendar.notification.DoorsAvailableListener._getFinalDayDelta

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "advent_calendar.notification.DoorsAvailableListener"
}

**Additional Topics:** Events and Handlers, Social Features and Communication

### advent_calendar.notification.DoorsAvailableListener._getNotificationInfo

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, availableDoorsAmount)

**Attributes and Metadata (JSON):**

{
  "owner_class": "advent_calendar.notification.DoorsAvailableListener"
}

**Additional Topics:** Events and Handlers, Social Features and Communication

### advent_calendar.notification.DoorsAvailableListener._getNotificationName

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "advent_calendar.notification.DoorsAvailableListener"
}

**Additional Topics:** Events and Handlers, Social Features and Communication

### advent_calendar.notification.DoorsAvailableListener._isFirstDayPostEvent

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "advent_calendar.notification.DoorsAvailableListener"
}

**Additional Topics:** Events and Handlers, Social Features and Communication

### advent_calendar.notification.DoorsAvailableListener._isLastDayPostEvent

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "advent_calendar.notification.DoorsAvailableListener"
}

**Additional Topics:** Events and Handlers, Social Features and Communication

### advent_calendar.notification.DoorsAvailableListener._notifyOrRemoveOrDelay

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "advent_calendar.notification.DoorsAvailableListener"
}

**Additional Topics:** Events and Handlers, Social Features and Communication, Timers and Scheduling

### advent_calendar.notification.DoorsAvailableListener._startFinalDayNotifier

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "advent_calendar.notification.DoorsAvailableListener"
}

**Additional Topics:** Events and Handlers, Social Features and Communication

### advent_calendar.notification.DoorsAvailableListener._stopFinalDayNotifier

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "advent_calendar.notification.DoorsAvailableListener"
}

**Additional Topics:** Events and Handlers, Social Features and Communication

### advent_calendar.notification.DoorsAvailableListener._tryNotify

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "advent_calendar.notification.DoorsAvailableListener"
}

**Additional Topics:** Events and Handlers, Social Features and Communication

### advent_calendar.notification.DoorsAvailableListener.start

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, model)

**Attributes and Metadata (JSON):**

{
  "owner_class": "advent_calendar.notification.DoorsAvailableListener"
}

**Additional Topics:** Events and Handlers, Social Features and Communication

### advent_calendar.notification.DoorsAvailableListener.stop

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "advent_calendar.notification.DoorsAvailableListener"
}

**Additional Topics:** Events and Handlers, Social Features and Communication

### advent_calendar.notification.ProxyInjection

- Type: class
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "attribute_count": 6, 
  "attribute_names": [], 
  "bases": [
    "__builtin__.object"
  ]
}

**Additional Topics:** Social Features and Communication

### advent_calendar.notification.R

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

**Additional Topics:** XML and Game Configuration, Resources and Configuration, Social Features and Communication

### advent_calendar.notification.collectDoorsAvailableListener

- Type: function
- Evidence Levels: CONFIRMED
- Signature: ()

**Attributes and Metadata (JSON):**

{
  "callable": true
}

**Additional Topics:** Events and Handlers, Social Features and Communication

### advent_calendar.notification.registerAdventNotifications

- Type: function
- Evidence Levels: CONFIRMED
- Signature: ()

**Attributes and Metadata (JSON):**

{
  "callable": true
}

**Additional Topics:** Social Features and Communication

### advent_calendar.notification.registerGamefaceNotifications

- Type: function
- Evidence Levels: CONFIRMED
- Signature: (gamefaceNotifications)

**Attributes and Metadata (JSON):**

{
  "callable": true
}

**Additional Topics:** Social Features and Communication

### advent_calendar.notification.registerNotificationsListeners

- Type: function
- Evidence Levels: CONFIRMED
- Signature: (listenerClasses)

**Attributes and Metadata (JSON):**

{
  "callable": true
}

**Additional Topics:** Events and Handlers, Social Features and Communication

## Relationships

- advent_calendar.notification.AvailableDoorsView - **INHERITS** -> gui.impl.lobby.gf_notifications.notification_base.NotificationBase (Runtime class __bases__)
- advent_calendar.notification.AvailableDoorsView - **DECLARES_PROPERTY** -> advent_calendar.notification.AvailableDoorsView.rewardImagePath (Runtime property descriptor)
- advent_calendar.notification.AvailableDoorsView - **DECLARES_PROPERTY** -> advent_calendar.notification.AvailableDoorsView.viewModel (Runtime property descriptor)
- advent_calendar.notification.AvailableDoorsView - **DECLARES_METHOD** -> advent_calendar.notification.AvailableDoorsView._update (Runtime class dictionary)
- advent_calendar.notification.AvailableDoorsView - **DECLARES_METHOD** -> advent_calendar.notification.AvailableDoorsView._getEvents (Runtime class dictionary)
- advent_calendar.notification.AvailableDoorsView - **DECLARES_METHOD** -> advent_calendar.notification.AvailableDoorsView._onClick (Runtime class dictionary)
- advent_calendar.notification.ProxyInjection - **INHERITS** -> __builtin__.object (Runtime class __bases__)
- advent_calendar.notification - **IMPORTS** -> advent_calendar.notification.listeners (Runtime module namespace reference)
- advent_calendar.notification.DoorsAvailableListener - **INHERITS** -> notification.listeners.BaseReminderListener (Runtime class __bases__)
- advent_calendar.notification.DoorsAvailableListener - **DECLARES_METHOD** -> advent_calendar.notification.DoorsAvailableListener._tryNotify (Runtime class dictionary)
- advent_calendar.notification.DoorsAvailableListener - **DECLARES_METHOD** -> advent_calendar.notification.DoorsAvailableListener._createDecorator (Runtime class dictionary)
- advent_calendar.notification.DoorsAvailableListener - **DECLARES_METHOD** -> advent_calendar.notification.DoorsAvailableListener.stop (Runtime class dictionary)
- advent_calendar.notification.DoorsAvailableListener - **DECLARES_METHOD** -> advent_calendar.notification.DoorsAvailableListener._stopFinalDayNotifier (Runtime class dictionary)
- advent_calendar.notification.DoorsAvailableListener - **DECLARES_METHOD** -> advent_calendar.notification.DoorsAvailableListener._isLastDayPostEvent (Runtime class dictionary)
- advent_calendar.notification.DoorsAvailableListener - **DECLARES_METHOD** -> advent_calendar.notification.DoorsAvailableListener._getFinalDayDelta (Runtime class dictionary)
- advent_calendar.notification.DoorsAvailableListener - **DECLARES_METHOD** -> advent_calendar.notification.DoorsAvailableListener._getDelay (Runtime class dictionary)
- advent_calendar.notification.DoorsAvailableListener - **DECLARES_METHOD** -> advent_calendar.notification.DoorsAvailableListener._startFinalDayNotifier (Runtime class dictionary)
- advent_calendar.notification.DoorsAvailableListener - **DECLARES_METHOD** -> advent_calendar.notification.DoorsAvailableListener._getNotificationName (Runtime class dictionary)
- advent_calendar.notification.DoorsAvailableListener - **DECLARES_METHOD** -> advent_calendar.notification.DoorsAvailableListener._getNotificationInfo (Runtime class dictionary)
- advent_calendar.notification.DoorsAvailableListener - **DECLARES_METHOD** -> advent_calendar.notification.DoorsAvailableListener._cancelPopUpNotificationCallback (Runtime class dictionary)
- advent_calendar.notification.DoorsAvailableListener - **DECLARES_METHOD** -> advent_calendar.notification.DoorsAvailableListener._isFirstDayPostEvent (Runtime class dictionary)
- advent_calendar.notification.DoorsAvailableListener - **DECLARES_METHOD** -> advent_calendar.notification.DoorsAvailableListener.start (Runtime class dictionary)
- advent_calendar.notification.DoorsAvailableListener - **DECLARES_METHOD** -> advent_calendar.notification.DoorsAvailableListener._notifyOrRemoveOrDelay (Runtime class dictionary)
- advent_calendar.notification.DoorsAvailableListener - **DECLARES_METHOD** -> advent_calendar.notification.DoorsAvailableListener._createNotificationData (Runtime class dictionary)
- advent_calendar.notification - **IMPORTS** -> advent_calendar.notification.decorators (Runtime module namespace reference)