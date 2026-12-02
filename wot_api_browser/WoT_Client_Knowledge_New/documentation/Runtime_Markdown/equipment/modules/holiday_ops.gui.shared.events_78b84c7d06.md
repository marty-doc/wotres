# holiday_ops.gui.shared.events

- **Source:** REPL
- **Source Status:** CONFIRMED
- **Topic:** Equipment and Consumables
- **Identifier:** REPL://module/holiday_ops.gui.shared.events
- **Objects:** 14
- **Updated:** 2026-12-02 11:19:41

## Objects

### holiday_ops.gui.shared.events

- Type: module
- Evidence Levels: CONFIRMED

**Representation:**

holiday_ops/scripts/client/holiday_ops/gui/shared/events.pyc

**Attributes and Metadata (JSON):**

{
  "attribute_count": 20, 
  "attribute_names": [
    "CelebrityAnimationEvent", 
    "CelebrityStoriesEvent", 
    "GladeVisibilityEvent", 
    "HasCtxEvent", 
    "HolidayOpsEvent", 
    "InitialNotificationEvent", 
    "LevelUpAnimation", 
    "MarketPlaceRewardEvent", 
    "ObjectHoverEvent", 
    "ResourcesConverterPopup", 
    "ResourcesEvent", 
    "SackOwnerEvent", 
    "SharedEvent", 
    "absolute_import"
  ]
}

**Additional Topics:** Events and Handlers, User Interface

### holiday_ops.gui.shared.events.CelebrityAnimationEvent

- Type: class
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "attribute_count": 4, 
  "attribute_names": [
    "ANIMATION_VIEW_CLOSED", 
    "CLOSE_ANIMATION_VIEW"
  ], 
  "bases": [
    "gui.shared.events.HasCtxEvent"
  ]
}

**Additional Topics:** Animation, Events and Handlers, User Interface

### holiday_ops.gui.shared.events.CelebrityStoriesEvent

- Type: class
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "attribute_count": 3, 
  "attribute_names": [
    "STORIES_VIEW_CLOSED"
  ], 
  "bases": [
    "gui.shared.events.HasCtxEvent"
  ]
}

**Additional Topics:** Events and Handlers, User Interface

### holiday_ops.gui.shared.events.GladeVisibilityEvent

- Type: class
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "attribute_count": 7, 
  "attribute_names": [
    "END_FADE_IN", 
    "END_FADE_OUT", 
    "GLADE_FINALIZE", 
    "START_FADE_IN", 
    "START_FADE_OUT"
  ], 
  "bases": [
    "gui.shared.events.HasCtxEvent"
  ]
}

**Additional Topics:** Detection and Visibility, Events and Handlers, User Interface

### holiday_ops.gui.shared.events.HasCtxEvent

- Type: class
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "attribute_count": 3, 
  "attribute_names": [], 
  "bases": [
    "gui.shared.event_bus.SharedEvent"
  ]
}

**Additional Topics:** Events and Handlers, User Interface

### holiday_ops.gui.shared.events.HolidayOpsEvent

- Type: class
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "attribute_count": 3, 
  "attribute_names": [
    "SWITCH_HOLIDAY_OPS_VIEW"
  ], 
  "bases": [
    "gui.shared.events.HasCtxEvent"
  ]
}

**Additional Topics:** Events and Handlers, User Interface

### holiday_ops.gui.shared.events.InitialNotificationEvent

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

**Additional Topics:** Events and Handlers, User Interface, Social Features and Communication

### holiday_ops.gui.shared.events.LevelUpAnimation

- Type: class
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "attribute_count": 5, 
  "attribute_names": [
    "CHANGED_VIEW", 
    "END", 
    "START"
  ], 
  "bases": [
    "gui.shared.events.HasCtxEvent"
  ]
}

**Additional Topics:** Animation, Events and Handlers, User Interface

### holiday_ops.gui.shared.events.MarketPlaceRewardEvent

- Type: class
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "attribute_count": 3, 
  "attribute_names": [
    "ON_VEHICLE_APPEARANCE_RESET"
  ], 
  "bases": [
    "gui.shared.events.HasCtxEvent"
  ]
}

**Additional Topics:** Events and Handlers, User Interface, Progression and Economy

### holiday_ops.gui.shared.events.ObjectHoverEvent

- Type: class
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "attribute_count": 4, 
  "attribute_names": [
    "HOVER_IN", 
    "HOVER_OUT"
  ], 
  "bases": [
    "gui.shared.events.HasCtxEvent"
  ]
}

**Additional Topics:** Events and Handlers, User Interface

### holiday_ops.gui.shared.events.ResourcesConverterPopup

- Type: class
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "attribute_count": 4, 
  "attribute_names": [
    "HIDE", 
    "SHOW"
  ], 
  "bases": [
    "gui.shared.event_bus.SharedEvent"
  ]
}

**Additional Topics:** Resources and Configuration, Events and Handlers, User Interface

### holiday_ops.gui.shared.events.ResourcesEvent

- Type: class
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "attribute_count": 4, 
  "attribute_names": [
    "FRIEND_RESOURCE_COLLECTED", 
    "RESOURCE_COLLECTED"
  ], 
  "bases": [
    "gui.shared.events.HasCtxEvent"
  ]
}

**Additional Topics:** Resources and Configuration, Events and Handlers, User Interface

### holiday_ops.gui.shared.events.SackOwnerEvent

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

**Additional Topics:** Events and Handlers, User Interface

### holiday_ops.gui.shared.events.SharedEvent

- Type: class
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "attribute_count": 7, 
  "attribute_names": [], 
  "bases": [
    "__builtin__.object"
  ]
}

**Additional Topics:** Events and Handlers, User Interface

## Relationships

- holiday_ops.gui.shared.events.LevelUpAnimation - **INHERITS** -> gui.shared.events.HasCtxEvent (Runtime class __bases__)
- holiday_ops.gui.shared.events.ResourcesConverterPopup - **INHERITS** -> gui.shared.event_bus.SharedEvent (Runtime class __bases__)
- holiday_ops.gui.shared.events.CelebrityStoriesEvent - **INHERITS** -> gui.shared.events.HasCtxEvent (Runtime class __bases__)
- holiday_ops.gui.shared.events.SharedEvent - **INHERITS** -> __builtin__.object (Runtime class __bases__)
- holiday_ops.gui.shared.events.HolidayOpsEvent - **INHERITS** -> gui.shared.events.HasCtxEvent (Runtime class __bases__)
- holiday_ops.gui.shared.events.SackOwnerEvent - **INHERITS** -> gui.shared.event_bus.SharedEvent (Runtime class __bases__)
- holiday_ops.gui.shared.events.ResourcesEvent - **INHERITS** -> gui.shared.events.HasCtxEvent (Runtime class __bases__)
- holiday_ops.gui.shared.events.HasCtxEvent - **INHERITS** -> gui.shared.event_bus.SharedEvent (Runtime class __bases__)
- holiday_ops.gui.shared.events.ObjectHoverEvent - **INHERITS** -> gui.shared.events.HasCtxEvent (Runtime class __bases__)
- holiday_ops.gui.shared.events.MarketPlaceRewardEvent - **INHERITS** -> gui.shared.events.HasCtxEvent (Runtime class __bases__)
- holiday_ops.gui.shared.events.InitialNotificationEvent - **INHERITS** -> gui.shared.event_bus.SharedEvent (Runtime class __bases__)
- holiday_ops.gui.shared.events.CelebrityAnimationEvent - **INHERITS** -> gui.shared.events.HasCtxEvent (Runtime class __bases__)
- holiday_ops.gui.shared.events.GladeVisibilityEvent - **INHERITS** -> gui.shared.events.HasCtxEvent (Runtime class __bases__)