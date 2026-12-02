# advent_calendar_ho.gui.impl.lobby.feature.notifications.available_doors_view

- **Source:** REPL
- **Source Status:** CONFIRMED
- **Topic:** Equipment and Consumables
- **Identifier:** REPL://module/advent_calendar_ho.gui.impl.lobby.feature.notifications.available_doors_view
- **Objects:** 10
- **Updated:** 2026-12-02 10:57:23

## Objects

### advent_calendar_ho.gui.impl.lobby.feature.notifications.available_doors_view

- Type: module
- Evidence Levels: CONFIRMED

**Representation:**

advent_calendar_ho/scripts/client/advent_calendar_ho/gui/impl/lobby/feature/notifications/available_doors_view.pyc

**Attributes and Metadata (JSON):**

{
  "attribute_count": 11, 
  "attribute_names": [
    "AvailableDoorsView", 
    "BaseAvailableDoorsView", 
    "R", 
    "absolute_import", 
    "backport"
  ]
}

**Additional Topics:** User Interface, Social Features and Communication

### advent_calendar_ho.gui.impl.lobby.feature.notifications.available_doors_view.AvailableDoorsView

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

### advent_calendar_ho.gui.impl.lobby.feature.notifications.available_doors_view.AvailableDoorsView.rewardImagePath

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "advent_calendar_ho.gui.impl.lobby.feature.notifications.available_doors_view.AvailableDoorsView"
}

**Additional Topics:** User Interface, File System and Packages, Progression and Economy, Social Features and Communication

### advent_calendar_ho.gui.impl.lobby.feature.notifications.available_doors_view.BaseAvailableDoorsView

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

### advent_calendar_ho.gui.impl.lobby.feature.notifications.available_doors_view.BaseAvailableDoorsView._getEvents

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "advent_calendar_ho.gui.impl.lobby.feature.notifications.available_doors_view.BaseAvailableDoorsView"
}

**Additional Topics:** User Interface, Events and Handlers, Social Features and Communication

### advent_calendar_ho.gui.impl.lobby.feature.notifications.available_doors_view.BaseAvailableDoorsView._onClick

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "advent_calendar_ho.gui.impl.lobby.feature.notifications.available_doors_view.BaseAvailableDoorsView"
}

**Additional Topics:** User Interface, Social Features and Communication

### advent_calendar_ho.gui.impl.lobby.feature.notifications.available_doors_view.BaseAvailableDoorsView._update

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "advent_calendar_ho.gui.impl.lobby.feature.notifications.available_doors_view.BaseAvailableDoorsView"
}

**Additional Topics:** User Interface, Social Features and Communication

### advent_calendar_ho.gui.impl.lobby.feature.notifications.available_doors_view.BaseAvailableDoorsView.rewardImagePath

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "advent_calendar_ho.gui.impl.lobby.feature.notifications.available_doors_view.BaseAvailableDoorsView"
}

**Additional Topics:** User Interface, File System and Packages, Progression and Economy, Social Features and Communication

### advent_calendar_ho.gui.impl.lobby.feature.notifications.available_doors_view.BaseAvailableDoorsView.viewModel

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "advent_calendar_ho.gui.impl.lobby.feature.notifications.available_doors_view.BaseAvailableDoorsView"
}

**Additional Topics:** User Interface, Battle Modes and Scenarios, Social Features and Communication

### advent_calendar_ho.gui.impl.lobby.feature.notifications.available_doors_view.R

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

**Additional Topics:** User Interface, XML and Game Configuration, Resources and Configuration, Social Features and Communication

## Relationships

- advent_calendar_ho.gui.impl.lobby.feature.notifications.available_doors_view.AvailableDoorsView - **INHERITS** -> advent_calendar.gui.impl.lobby.feature.notifications.available_doors_view.AvailableDoorsView (Runtime class __bases__)
- advent_calendar_ho.gui.impl.lobby.feature.notifications.available_doors_view.AvailableDoorsView - **DECLARES_PROPERTY** -> advent_calendar_ho.gui.impl.lobby.feature.notifications.available_doors_view.AvailableDoorsView.rewardImagePath (Runtime property descriptor)
- advent_calendar_ho.gui.impl.lobby.feature.notifications.available_doors_view.BaseAvailableDoorsView - **INHERITS** -> gui.impl.lobby.gf_notifications.notification_base.NotificationBase (Runtime class __bases__)
- advent_calendar_ho.gui.impl.lobby.feature.notifications.available_doors_view.BaseAvailableDoorsView - **DECLARES_PROPERTY** -> advent_calendar_ho.gui.impl.lobby.feature.notifications.available_doors_view.BaseAvailableDoorsView.rewardImagePath (Runtime property descriptor)
- advent_calendar_ho.gui.impl.lobby.feature.notifications.available_doors_view.BaseAvailableDoorsView - **DECLARES_PROPERTY** -> advent_calendar_ho.gui.impl.lobby.feature.notifications.available_doors_view.BaseAvailableDoorsView.viewModel (Runtime property descriptor)
- advent_calendar_ho.gui.impl.lobby.feature.notifications.available_doors_view.BaseAvailableDoorsView - **DECLARES_METHOD** -> advent_calendar_ho.gui.impl.lobby.feature.notifications.available_doors_view.BaseAvailableDoorsView._update (Runtime class dictionary)
- advent_calendar_ho.gui.impl.lobby.feature.notifications.available_doors_view.BaseAvailableDoorsView - **DECLARES_METHOD** -> advent_calendar_ho.gui.impl.lobby.feature.notifications.available_doors_view.BaseAvailableDoorsView._getEvents (Runtime class dictionary)
- advent_calendar_ho.gui.impl.lobby.feature.notifications.available_doors_view.BaseAvailableDoorsView - **DECLARES_METHOD** -> advent_calendar_ho.gui.impl.lobby.feature.notifications.available_doors_view.BaseAvailableDoorsView._onClick (Runtime class dictionary)
- advent_calendar_ho.gui.impl.lobby.feature.notifications.available_doors_view - **IMPORTS** -> gui.impl.backport (Runtime module namespace reference)