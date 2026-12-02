# advent_calendar_ho.notification.listeners

- **Source:** REPL
- **Source Status:** CONFIRMED
- **Topic:** Events and Handlers
- **Identifier:** REPL://module/advent_calendar_ho.notification.listeners
- **Objects:** 33
- **Updated:** 2026-12-02 10:57:24

## Objects

### advent_calendar_ho.notification.listeners

- Type: module
- Evidence Levels: CONFIRMED

**Representation:**

advent_calendar_ho/scripts/client/advent_calendar_ho/notification/listeners.pyc

**Attributes and Metadata (JSON):**

{
  "attribute_count": 14, 
  "attribute_names": [
    "BaseDoorsAvailableListener", 
    "DOORS_AVAILABLE_NOTIFICATION_NAME", 
    "DoorsAvailableListener", 
    "EVENT_BUS_SCOPE", 
    "EventsHandler", 
    "InitialNotificationEvent", 
    "absolute_import", 
    "isHolidayOpsActive"
  ]
}

**Additional Topics:** Equipment and Consumables, Social Features and Communication

### advent_calendar_ho.notification.listeners.BaseDoorsAvailableListener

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

**Additional Topics:** Equipment and Consumables, Social Features and Communication

### advent_calendar_ho.notification.listeners.BaseDoorsAvailableListener._cancelPopUpNotificationCallback

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "advent_calendar_ho.notification.listeners.BaseDoorsAvailableListener"
}

**Additional Topics:** Client-Server Communication, Equipment and Consumables, Social Features and Communication

### advent_calendar_ho.notification.listeners.BaseDoorsAvailableListener._createDecorator

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, data)

**Attributes and Metadata (JSON):**

{
  "owner_class": "advent_calendar_ho.notification.listeners.BaseDoorsAvailableListener"
}

**Additional Topics:** Equipment and Consumables, Python API and Object Model, Social Features and Communication

### advent_calendar_ho.notification.listeners.BaseDoorsAvailableListener._createNotificationData

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, savedData, priorityLevel, **kwargs)

**Attributes and Metadata (JSON):**

{
  "owner_class": "advent_calendar_ho.notification.listeners.BaseDoorsAvailableListener"
}

**Additional Topics:** Equipment and Consumables, Social Features and Communication

### advent_calendar_ho.notification.listeners.BaseDoorsAvailableListener._getDelay

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "advent_calendar_ho.notification.listeners.BaseDoorsAvailableListener"
}

**Additional Topics:** Equipment and Consumables, Social Features and Communication, Timers and Scheduling

### advent_calendar_ho.notification.listeners.BaseDoorsAvailableListener._getFinalDayDelta

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "advent_calendar_ho.notification.listeners.BaseDoorsAvailableListener"
}

**Additional Topics:** Equipment and Consumables, Social Features and Communication

### advent_calendar_ho.notification.listeners.BaseDoorsAvailableListener._getNotificationInfo

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, availableDoorsAmount)

**Attributes and Metadata (JSON):**

{
  "owner_class": "advent_calendar_ho.notification.listeners.BaseDoorsAvailableListener"
}

**Additional Topics:** Equipment and Consumables, Social Features and Communication

### advent_calendar_ho.notification.listeners.BaseDoorsAvailableListener._getNotificationName

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "advent_calendar_ho.notification.listeners.BaseDoorsAvailableListener"
}

**Additional Topics:** Equipment and Consumables, Social Features and Communication

### advent_calendar_ho.notification.listeners.BaseDoorsAvailableListener._isFirstDayPostEvent

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "advent_calendar_ho.notification.listeners.BaseDoorsAvailableListener"
}

**Additional Topics:** Equipment and Consumables, Social Features and Communication

### advent_calendar_ho.notification.listeners.BaseDoorsAvailableListener._isLastDayPostEvent

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "advent_calendar_ho.notification.listeners.BaseDoorsAvailableListener"
}

**Additional Topics:** Equipment and Consumables, Social Features and Communication

### advent_calendar_ho.notification.listeners.BaseDoorsAvailableListener._notifyOrRemoveOrDelay

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "advent_calendar_ho.notification.listeners.BaseDoorsAvailableListener"
}

**Additional Topics:** Equipment and Consumables, Social Features and Communication, Timers and Scheduling

### advent_calendar_ho.notification.listeners.BaseDoorsAvailableListener._startFinalDayNotifier

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "advent_calendar_ho.notification.listeners.BaseDoorsAvailableListener"
}

**Additional Topics:** Equipment and Consumables, Social Features and Communication

### advent_calendar_ho.notification.listeners.BaseDoorsAvailableListener._stopFinalDayNotifier

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "advent_calendar_ho.notification.listeners.BaseDoorsAvailableListener"
}

**Additional Topics:** Equipment and Consumables, Social Features and Communication

### advent_calendar_ho.notification.listeners.BaseDoorsAvailableListener._tryNotify

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "advent_calendar_ho.notification.listeners.BaseDoorsAvailableListener"
}

**Additional Topics:** Equipment and Consumables, Social Features and Communication

### advent_calendar_ho.notification.listeners.BaseDoorsAvailableListener.start

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, model)

**Attributes and Metadata (JSON):**

{
  "owner_class": "advent_calendar_ho.notification.listeners.BaseDoorsAvailableListener"
}

**Additional Topics:** Equipment and Consumables, Social Features and Communication

### advent_calendar_ho.notification.listeners.BaseDoorsAvailableListener.stop

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "advent_calendar_ho.notification.listeners.BaseDoorsAvailableListener"
}

**Additional Topics:** Equipment and Consumables, Social Features and Communication

### advent_calendar_ho.notification.listeners.DOORS_AVAILABLE_NOTIFICATION_NAME

- Type: constant
- Evidence Levels: CONFIRMED

**Representation:**

AdventCalendarHODoorsAvailable

**Attributes and Metadata (JSON):**

{
  "value_type": "__builtin__.str"
}

**Additional Topics:** Equipment and Consumables, Social Features and Communication

### advent_calendar_ho.notification.listeners.DoorsAvailableListener

- Type: class
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "attribute_count": 7, 
  "attribute_names": [
    "_DoorsAvailableListener__onNotificationShown", 
    "_POPUP_NOTIFICATION_DELAY_WITH_HO", 
    "_getDelay", 
    "_getListeners", 
    "_getNotificationName"
  ], 
  "bases": [
    "advent_calendar.notification.listeners.DoorsAvailableListener", 
    "helpers.events_handler.EventsHandler"
  ]
}

**Additional Topics:** Equipment and Consumables, Social Features and Communication

### advent_calendar_ho.notification.listeners.DoorsAvailableListener._DoorsAvailableListener__onNotificationShown

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, _)

**Attributes and Metadata (JSON):**

{
  "owner_class": "advent_calendar_ho.notification.listeners.DoorsAvailableListener"
}

**Additional Topics:** Equipment and Consumables, Social Features and Communication

### advent_calendar_ho.notification.listeners.DoorsAvailableListener._getDelay

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "advent_calendar_ho.notification.listeners.DoorsAvailableListener"
}

**Additional Topics:** Equipment and Consumables, Social Features and Communication, Timers and Scheduling

### advent_calendar_ho.notification.listeners.DoorsAvailableListener._getListeners

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "advent_calendar_ho.notification.listeners.DoorsAvailableListener"
}

**Additional Topics:** Equipment and Consumables, Social Features and Communication

### advent_calendar_ho.notification.listeners.DoorsAvailableListener._getNotificationName

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "advent_calendar_ho.notification.listeners.DoorsAvailableListener"
}

**Additional Topics:** Equipment and Consumables, Social Features and Communication

### advent_calendar_ho.notification.listeners.EVENT_BUS_SCOPE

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

**Additional Topics:** Equipment and Consumables, Social Features and Communication

### advent_calendar_ho.notification.listeners.EventsHandler

- Type: class
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "attribute_count": 9, 
  "attribute_names": [
    "_getCallbacks", 
    "_getEvents", 
    "_getListeners", 
    "_getRestrictions", 
    "_subscribe", 
    "_unsubscribe"
  ], 
  "bases": [
    "__builtin__.object"
  ]
}

### advent_calendar_ho.notification.listeners.EventsHandler._getCallbacks

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "advent_calendar_ho.notification.listeners.EventsHandler"
}

### advent_calendar_ho.notification.listeners.EventsHandler._getEvents

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "advent_calendar_ho.notification.listeners.EventsHandler"
}

### advent_calendar_ho.notification.listeners.EventsHandler._getListeners

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "advent_calendar_ho.notification.listeners.EventsHandler"
}

### advent_calendar_ho.notification.listeners.EventsHandler._getRestrictions

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "advent_calendar_ho.notification.listeners.EventsHandler"
}

### advent_calendar_ho.notification.listeners.EventsHandler._subscribe

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "advent_calendar_ho.notification.listeners.EventsHandler"
}

### advent_calendar_ho.notification.listeners.EventsHandler._unsubscribe

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "advent_calendar_ho.notification.listeners.EventsHandler"
}

### advent_calendar_ho.notification.listeners.InitialNotificationEvent

- Type: class
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "attribute_count": 3, 
  "attribute_names": [
    "INITIAL_NOTIFICATION_SHOWN"
  ], 
  "bases": [
    "gui.shared.event_bus.SharedEvent"
  ]
}

**Additional Topics:** Equipment and Consumables, Social Features and Communication

### advent_calendar_ho.notification.listeners.isHolidayOpsActive

- Type: function
- Evidence Levels: CONFIRMED
- Signature: (*args, **kwargs)

**Attributes and Metadata (JSON):**

{
  "callable": true
}

**Additional Topics:** Equipment and Consumables, Social Features and Communication

## Relationships

- advent_calendar_ho.notification.listeners.EventsHandler - **INHERITS** -> __builtin__.object (Runtime class __bases__)
- advent_calendar_ho.notification.listeners.EventsHandler - **DECLARES_METHOD** -> advent_calendar_ho.notification.listeners.EventsHandler._getRestrictions (Runtime class dictionary)
- advent_calendar_ho.notification.listeners.EventsHandler - **DECLARES_METHOD** -> advent_calendar_ho.notification.listeners.EventsHandler._getListeners (Runtime class dictionary)
- advent_calendar_ho.notification.listeners.EventsHandler - **DECLARES_METHOD** -> advent_calendar_ho.notification.listeners.EventsHandler._getCallbacks (Runtime class dictionary)
- advent_calendar_ho.notification.listeners.EventsHandler - **DECLARES_METHOD** -> advent_calendar_ho.notification.listeners.EventsHandler._unsubscribe (Runtime class dictionary)
- advent_calendar_ho.notification.listeners.EventsHandler - **DECLARES_METHOD** -> advent_calendar_ho.notification.listeners.EventsHandler._subscribe (Runtime class dictionary)
- advent_calendar_ho.notification.listeners.EventsHandler - **DECLARES_METHOD** -> advent_calendar_ho.notification.listeners.EventsHandler._getEvents (Runtime class dictionary)
- advent_calendar_ho.notification.listeners.BaseDoorsAvailableListener - **INHERITS** -> notification.listeners.BaseReminderListener (Runtime class __bases__)
- advent_calendar_ho.notification.listeners.BaseDoorsAvailableListener - **DECLARES_METHOD** -> advent_calendar_ho.notification.listeners.BaseDoorsAvailableListener._tryNotify (Runtime class dictionary)
- advent_calendar_ho.notification.listeners.BaseDoorsAvailableListener - **DECLARES_METHOD** -> advent_calendar_ho.notification.listeners.BaseDoorsAvailableListener._createDecorator (Runtime class dictionary)
- advent_calendar_ho.notification.listeners.BaseDoorsAvailableListener - **DECLARES_METHOD** -> advent_calendar_ho.notification.listeners.BaseDoorsAvailableListener.stop (Runtime class dictionary)
- advent_calendar_ho.notification.listeners.BaseDoorsAvailableListener - **DECLARES_METHOD** -> advent_calendar_ho.notification.listeners.BaseDoorsAvailableListener._stopFinalDayNotifier (Runtime class dictionary)
- advent_calendar_ho.notification.listeners.BaseDoorsAvailableListener - **DECLARES_METHOD** -> advent_calendar_ho.notification.listeners.BaseDoorsAvailableListener._isLastDayPostEvent (Runtime class dictionary)
- advent_calendar_ho.notification.listeners.BaseDoorsAvailableListener - **DECLARES_METHOD** -> advent_calendar_ho.notification.listeners.BaseDoorsAvailableListener._getFinalDayDelta (Runtime class dictionary)
- advent_calendar_ho.notification.listeners.BaseDoorsAvailableListener - **DECLARES_METHOD** -> advent_calendar_ho.notification.listeners.BaseDoorsAvailableListener._getDelay (Runtime class dictionary)
- advent_calendar_ho.notification.listeners.BaseDoorsAvailableListener - **DECLARES_METHOD** -> advent_calendar_ho.notification.listeners.BaseDoorsAvailableListener._startFinalDayNotifier (Runtime class dictionary)
- advent_calendar_ho.notification.listeners.BaseDoorsAvailableListener - **DECLARES_METHOD** -> advent_calendar_ho.notification.listeners.BaseDoorsAvailableListener._getNotificationName (Runtime class dictionary)
- advent_calendar_ho.notification.listeners.BaseDoorsAvailableListener - **DECLARES_METHOD** -> advent_calendar_ho.notification.listeners.BaseDoorsAvailableListener._getNotificationInfo (Runtime class dictionary)
- advent_calendar_ho.notification.listeners.BaseDoorsAvailableListener - **DECLARES_METHOD** -> advent_calendar_ho.notification.listeners.BaseDoorsAvailableListener._cancelPopUpNotificationCallback (Runtime class dictionary)
- advent_calendar_ho.notification.listeners.BaseDoorsAvailableListener - **DECLARES_METHOD** -> advent_calendar_ho.notification.listeners.BaseDoorsAvailableListener._isFirstDayPostEvent (Runtime class dictionary)
- advent_calendar_ho.notification.listeners.BaseDoorsAvailableListener - **DECLARES_METHOD** -> advent_calendar_ho.notification.listeners.BaseDoorsAvailableListener.start (Runtime class dictionary)
- advent_calendar_ho.notification.listeners.BaseDoorsAvailableListener - **DECLARES_METHOD** -> advent_calendar_ho.notification.listeners.BaseDoorsAvailableListener._notifyOrRemoveOrDelay (Runtime class dictionary)
- advent_calendar_ho.notification.listeners.BaseDoorsAvailableListener - **DECLARES_METHOD** -> advent_calendar_ho.notification.listeners.BaseDoorsAvailableListener._createNotificationData (Runtime class dictionary)
- advent_calendar_ho.notification.listeners.DoorsAvailableListener - **INHERITS** -> advent_calendar.notification.listeners.DoorsAvailableListener (Runtime class __bases__)
- advent_calendar_ho.notification.listeners.DoorsAvailableListener - **INHERITS** -> helpers.events_handler.EventsHandler (Runtime class __bases__)
- advent_calendar_ho.notification.listeners.DoorsAvailableListener - **DECLARES_METHOD** -> advent_calendar_ho.notification.listeners.DoorsAvailableListener._getListeners (Runtime class dictionary)
- advent_calendar_ho.notification.listeners.DoorsAvailableListener - **DECLARES_METHOD** -> advent_calendar_ho.notification.listeners.DoorsAvailableListener._getDelay (Runtime class dictionary)
- advent_calendar_ho.notification.listeners.DoorsAvailableListener - **DECLARES_METHOD** -> advent_calendar_ho.notification.listeners.DoorsAvailableListener._getNotificationName (Runtime class dictionary)
- advent_calendar_ho.notification.listeners.DoorsAvailableListener - **DECLARES_METHOD** -> advent_calendar_ho.notification.listeners.DoorsAvailableListener._DoorsAvailableListener__onNotificationShown (Runtime class dictionary)
- advent_calendar_ho.notification.listeners.InitialNotificationEvent - **INHERITS** -> gui.shared.event_bus.SharedEvent (Runtime class __bases__)
- advent_calendar_ho.notification.listeners.EVENT_BUS_SCOPE - **INHERITS** -> __builtin__.object (Runtime class __bases__)