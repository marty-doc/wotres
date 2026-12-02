# advent_calendar_ho.notification

- **Source:** REPL
- **Source Status:** CONFIRMED
- **Topic:** Equipment and Consumables
- **Identifier:** REPL://module/advent_calendar_ho.notification
- **Objects:** 13
- **Updated:** 2026-12-02 10:57:24

## Objects

### advent_calendar_ho.notification

- Type: module
- Evidence Levels: CONFIRMED

**Representation:**

advent_calendar_ho/scripts/client/advent_calendar_ho/notification/__init__.pyc

**Attributes and Metadata (JSON):**

{
  "attribute_count": 16, 
  "attribute_names": [
    "AvailableDoorsView", 
    "DOORS_AVAILABLE_NOTIFICATION_NAME", 
    "DoorsAvailableListener", 
    "R", 
    "absolute_import", 
    "listeners", 
    "registerAdventNotifications", 
    "registerDoorsAvailableListener", 
    "registerGamefaceNotifications"
  ]
}

**Additional Topics:** Social Features and Communication

### advent_calendar_ho.notification.AvailableDoorsView

- Type: class
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "attribute_count": 10, 
  "attribute_names": [
    "_BACKGROUND_RESOURCE", 
    "_DESCRIPTION_RESOURCE", 
    "_abc_cache", 
    "_abc_negative_cache", 
    "_abc_negative_cache_version", 
    "_abc_registry", 
    "rewardImagePath"
  ], 
  "bases": [
    "advent_calendar.gui.impl.lobby.feature.notifications.available_doors_view.AvailableDoorsView"
  ]
}

**Additional Topics:** User Interface, Social Features and Communication

### advent_calendar_ho.notification.AvailableDoorsView.rewardImagePath

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "advent_calendar_ho.notification.AvailableDoorsView"
}

**Additional Topics:** File System and Packages, User Interface, Progression and Economy, Social Features and Communication

### advent_calendar_ho.notification.DOORS_AVAILABLE_NOTIFICATION_NAME

- Type: constant
- Evidence Levels: CONFIRMED

**Representation:**

AdventCalendarHODoorsAvailable

**Attributes and Metadata (JSON):**

{
  "value_type": "__builtin__.str"
}

**Additional Topics:** Social Features and Communication

### advent_calendar_ho.notification.DoorsAvailableListener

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

**Additional Topics:** Events and Handlers, Social Features and Communication

### advent_calendar_ho.notification.DoorsAvailableListener._DoorsAvailableListener__onNotificationShown

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, _)

**Attributes and Metadata (JSON):**

{
  "owner_class": "advent_calendar_ho.notification.DoorsAvailableListener"
}

**Additional Topics:** Events and Handlers, Social Features and Communication

### advent_calendar_ho.notification.DoorsAvailableListener._getDelay

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "advent_calendar_ho.notification.DoorsAvailableListener"
}

**Additional Topics:** Events and Handlers, Social Features and Communication, Timers and Scheduling

### advent_calendar_ho.notification.DoorsAvailableListener._getListeners

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "advent_calendar_ho.notification.DoorsAvailableListener"
}

**Additional Topics:** Events and Handlers, Social Features and Communication

### advent_calendar_ho.notification.DoorsAvailableListener._getNotificationName

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "advent_calendar_ho.notification.DoorsAvailableListener"
}

**Additional Topics:** Events and Handlers, Social Features and Communication

### advent_calendar_ho.notification.R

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

### advent_calendar_ho.notification.registerAdventNotifications

- Type: function
- Evidence Levels: CONFIRMED
- Signature: ()

**Attributes and Metadata (JSON):**

{
  "callable": true
}

**Additional Topics:** Social Features and Communication

### advent_calendar_ho.notification.registerDoorsAvailableListener

- Type: function
- Evidence Levels: CONFIRMED
- Signature: (listener)

**Attributes and Metadata (JSON):**

{
  "callable": true
}

**Additional Topics:** Events and Handlers, Social Features and Communication

### advent_calendar_ho.notification.registerGamefaceNotifications

- Type: function
- Evidence Levels: CONFIRMED
- Signature: (gamefaceNotifications)

**Attributes and Metadata (JSON):**

{
  "callable": true
}

**Additional Topics:** Social Features and Communication

## Relationships

- advent_calendar_ho.notification.AvailableDoorsView - **INHERITS** -> advent_calendar.gui.impl.lobby.feature.notifications.available_doors_view.AvailableDoorsView (Runtime class __bases__)
- advent_calendar_ho.notification.AvailableDoorsView - **DECLARES_PROPERTY** -> advent_calendar_ho.notification.AvailableDoorsView.rewardImagePath (Runtime property descriptor)
- advent_calendar_ho.notification - **IMPORTS** -> advent_calendar_ho.notification.listeners (Runtime module namespace reference)
- advent_calendar_ho.notification.DoorsAvailableListener - **INHERITS** -> advent_calendar.notification.listeners.DoorsAvailableListener (Runtime class __bases__)
- advent_calendar_ho.notification.DoorsAvailableListener - **INHERITS** -> helpers.events_handler.EventsHandler (Runtime class __bases__)
- advent_calendar_ho.notification.DoorsAvailableListener - **DECLARES_METHOD** -> advent_calendar_ho.notification.DoorsAvailableListener._getListeners (Runtime class dictionary)
- advent_calendar_ho.notification.DoorsAvailableListener - **DECLARES_METHOD** -> advent_calendar_ho.notification.DoorsAvailableListener._getDelay (Runtime class dictionary)
- advent_calendar_ho.notification.DoorsAvailableListener - **DECLARES_METHOD** -> advent_calendar_ho.notification.DoorsAvailableListener._getNotificationName (Runtime class dictionary)
- advent_calendar_ho.notification.DoorsAvailableListener - **DECLARES_METHOD** -> advent_calendar_ho.notification.DoorsAvailableListener._DoorsAvailableListener__onNotificationShown (Runtime class dictionary)