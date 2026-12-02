# gui.Scaleform.framework.view_events_listener

- **Source:** REPL
- **Source Status:** CONFIRMED
- **Topic:** Events and Handlers
- **Identifier:** REPL://module/gui.Scaleform.framework.view_events_listener
- **Objects:** 29
- **Updated:** 2026-12-02 11:03:30

## Objects

### gui.Scaleform.framework.view_events_listener

- Type: module
- Evidence Levels: CONFIRMED

**Representation:**

scripts/client/gui/Scaleform/framework/view_events_listener.pyc

**Attributes and Metadata (JSON):**

{
  "attribute_count": 22, 
  "attribute_names": [
    "ChainItem", 
    "EVENT_BUS_SCOPE", 
    "EventSystemEntity", 
    "LOG_UNEXPECTED", 
    "SFViewLoadParams", 
    "ViewEventType", 
    "ViewEventsListener", 
    "ViewLoadMode", 
    "_EVENT_HANDLERS", 
    "_destroyGuiImplViewEventHandler", 
    "_destroyViewEventHandler", 
    "_loadGuiImplViewEventHandler", 
    "_loadViewEventHandler", 
    "_loadViewsChainEventHandler", 
    "_preLoadViewEventHandler", 
    "absolute_import"
  ]
}

**Additional Topics:** User Interface

### gui.Scaleform.framework.view_events_listener.ChainItem

- Type: class
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "attribute_count": 8, 
  "attribute_names": [
    "args", 
    "kwargs", 
    "loadParams"
  ], 
  "bases": [
    "__builtin__.object"
  ]
}

**Additional Topics:** User Interface

### gui.Scaleform.framework.view_events_listener.EVENT_BUS_SCOPE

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

**Additional Topics:** User Interface

### gui.Scaleform.framework.view_events_listener.EventSystemEntity

- Type: class
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "attribute_count": 7, 
  "attribute_names": [
    "addListener", 
    "addRestriction", 
    "fireEvent", 
    "removeListener", 
    "removeRestriction"
  ], 
  "bases": [
    "gui.Scaleform.framework.entities.DisposableEntity.DisposableEntity"
  ]
}

**Additional Topics:** User Interface

### gui.Scaleform.framework.view_events_listener.EventSystemEntity.addListener

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.framework.view_events_listener.EventSystemEntity"
}

**Additional Topics:** User Interface

### gui.Scaleform.framework.view_events_listener.EventSystemEntity.addRestriction

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.framework.view_events_listener.EventSystemEntity"
}

**Additional Topics:** User Interface

### gui.Scaleform.framework.view_events_listener.EventSystemEntity.fireEvent

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.framework.view_events_listener.EventSystemEntity"
}

**Additional Topics:** User Interface

### gui.Scaleform.framework.view_events_listener.EventSystemEntity.removeListener

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.framework.view_events_listener.EventSystemEntity"
}

**Additional Topics:** User Interface

### gui.Scaleform.framework.view_events_listener.EventSystemEntity.removeRestriction

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.framework.view_events_listener.EventSystemEntity"
}

**Additional Topics:** User Interface

### gui.Scaleform.framework.view_events_listener.LOG_UNEXPECTED

- Type: function
- Evidence Levels: CONFIRMED
- Signature: (msg, *kargs)

**Attributes and Metadata (JSON):**

{
  "callable": true
}

**Additional Topics:** User Interface

### gui.Scaleform.framework.view_events_listener.SFViewLoadParams

- Type: class
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "attribute_count": 6, 
  "attribute_names": [
    "uiImpl", 
    "window"
  ], 
  "bases": [
    "gui.Scaleform.framework.managers.loaders.ViewLoadParams"
  ]
}

**Additional Topics:** User Interface

### gui.Scaleform.framework.view_events_listener.SFViewLoadParams.uiImpl

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.Scaleform.framework.view_events_listener.SFViewLoadParams"
}

**Additional Topics:** User Interface

### gui.Scaleform.framework.view_events_listener.ViewEventType

- Type: class
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "attribute_count": 8, 
  "attribute_names": [
    "DESTROY_GUI_IMPL_VIEW", 
    "DESTROY_VIEW", 
    "LOAD_GUI_IMPL_VIEW", 
    "LOAD_VIEW", 
    "LOAD_VIEWS_CHAIN", 
    "PRELOAD_VIEW"
  ], 
  "bases": [
    "shared_utils.CONST_CONTAINER"
  ]
}

**Additional Topics:** User Interface

### gui.Scaleform.framework.view_events_listener.ViewEventsListener

- Type: class
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "attribute_count": 11, 
  "attribute_names": [
    "_addListeners", 
    "_dispose", 
    "_handleEvent", 
    "_populate", 
    "_removeListeners", 
    "addWaitingEvent", 
    "handleEvent", 
    "handleWaitingEvents"
  ], 
  "bases": [
    "gui.Scaleform.framework.entities.EventSystemEntity.EventSystemEntity"
  ]
}

**Additional Topics:** User Interface

### gui.Scaleform.framework.view_events_listener.ViewEventsListener._addListeners

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.framework.view_events_listener.ViewEventsListener"
}

**Additional Topics:** User Interface

### gui.Scaleform.framework.view_events_listener.ViewEventsListener._dispose

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.framework.view_events_listener.ViewEventsListener"
}

**Additional Topics:** User Interface

### gui.Scaleform.framework.view_events_listener.ViewEventsListener._handleEvent

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, e)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.framework.view_events_listener.ViewEventsListener"
}

**Additional Topics:** User Interface

### gui.Scaleform.framework.view_events_listener.ViewEventsListener._populate

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.framework.view_events_listener.ViewEventsListener"
}

**Additional Topics:** User Interface

### gui.Scaleform.framework.view_events_listener.ViewEventsListener._removeListeners

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.framework.view_events_listener.ViewEventsListener"
}

**Additional Topics:** User Interface

### gui.Scaleform.framework.view_events_listener.ViewEventsListener.addWaitingEvent

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, e)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.framework.view_events_listener.ViewEventsListener"
}

**Additional Topics:** User Interface

### gui.Scaleform.framework.view_events_listener.ViewEventsListener.handleEvent

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, e)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.framework.view_events_listener.ViewEventsListener"
}

**Additional Topics:** User Interface

### gui.Scaleform.framework.view_events_listener.ViewEventsListener.handleWaitingEvents

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.framework.view_events_listener.ViewEventsListener"
}

**Additional Topics:** User Interface

### gui.Scaleform.framework.view_events_listener.ViewLoadMode

- Type: class
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "attribute_count": 4, 
  "attribute_names": [
    "DEFAULT", 
    "PRELOAD"
  ], 
  "bases": [
    "shared_utils.CONST_CONTAINER"
  ]
}

**Additional Topics:** User Interface

### gui.Scaleform.framework.view_events_listener._destroyGuiImplViewEventHandler

- Type: function
- Evidence Levels: CONFIRMED
- Signature: (app, e)

**Attributes and Metadata (JSON):**

{
  "callable": true
}

**Additional Topics:** User Interface

### gui.Scaleform.framework.view_events_listener._destroyViewEventHandler

- Type: function
- Evidence Levels: CONFIRMED
- Signature: (app, e)

**Attributes and Metadata (JSON):**

{
  "callable": true
}

**Additional Topics:** User Interface

### gui.Scaleform.framework.view_events_listener._loadGuiImplViewEventHandler

- Type: function
- Evidence Levels: CONFIRMED
- Signature: (app, e)

**Attributes and Metadata (JSON):**

{
  "callable": true
}

**Additional Topics:** User Interface

### gui.Scaleform.framework.view_events_listener._loadViewEventHandler

- Type: function
- Evidence Levels: CONFIRMED
- Signature: (app, e)

**Attributes and Metadata (JSON):**

{
  "callable": true
}

**Additional Topics:** User Interface

### gui.Scaleform.framework.view_events_listener._loadViewsChainEventHandler

- Type: function
- Evidence Levels: CONFIRMED
- Signature: (app, e)

**Attributes and Metadata (JSON):**

{
  "callable": true
}

**Additional Topics:** User Interface

### gui.Scaleform.framework.view_events_listener._preLoadViewEventHandler

- Type: function
- Evidence Levels: CONFIRMED
- Signature: (app, e)

**Attributes and Metadata (JSON):**

{
  "callable": true
}

**Additional Topics:** User Interface

## Relationships

- gui.Scaleform.framework.view_events_listener.ViewLoadMode - **INHERITS** -> shared_utils.CONST_CONTAINER (Runtime class __bases__)
- gui.Scaleform.framework.view_events_listener.ViewEventsListener - **INHERITS** -> gui.Scaleform.framework.entities.EventSystemEntity.EventSystemEntity (Runtime class __bases__)
- gui.Scaleform.framework.view_events_listener.ViewEventsListener - **DECLARES_METHOD** -> gui.Scaleform.framework.view_events_listener.ViewEventsListener.addWaitingEvent (Runtime class dictionary)
- gui.Scaleform.framework.view_events_listener.ViewEventsListener - **DECLARES_METHOD** -> gui.Scaleform.framework.view_events_listener.ViewEventsListener._dispose (Runtime class dictionary)
- gui.Scaleform.framework.view_events_listener.ViewEventsListener - **DECLARES_METHOD** -> gui.Scaleform.framework.view_events_listener.ViewEventsListener._removeListeners (Runtime class dictionary)
- gui.Scaleform.framework.view_events_listener.ViewEventsListener - **DECLARES_METHOD** -> gui.Scaleform.framework.view_events_listener.ViewEventsListener.handleEvent (Runtime class dictionary)
- gui.Scaleform.framework.view_events_listener.ViewEventsListener - **DECLARES_METHOD** -> gui.Scaleform.framework.view_events_listener.ViewEventsListener._populate (Runtime class dictionary)
- gui.Scaleform.framework.view_events_listener.ViewEventsListener - **DECLARES_METHOD** -> gui.Scaleform.framework.view_events_listener.ViewEventsListener._addListeners (Runtime class dictionary)
- gui.Scaleform.framework.view_events_listener.ViewEventsListener - **DECLARES_METHOD** -> gui.Scaleform.framework.view_events_listener.ViewEventsListener.handleWaitingEvents (Runtime class dictionary)
- gui.Scaleform.framework.view_events_listener.ViewEventsListener - **DECLARES_METHOD** -> gui.Scaleform.framework.view_events_listener.ViewEventsListener._handleEvent (Runtime class dictionary)
- gui.Scaleform.framework.view_events_listener.ViewEventType - **INHERITS** -> shared_utils.CONST_CONTAINER (Runtime class __bases__)
- gui.Scaleform.framework.view_events_listener.ChainItem - **INHERITS** -> __builtin__.object (Runtime class __bases__)
- gui.Scaleform.framework.view_events_listener.EventSystemEntity - **INHERITS** -> gui.Scaleform.framework.entities.DisposableEntity.DisposableEntity (Runtime class __bases__)
- gui.Scaleform.framework.view_events_listener.EventSystemEntity - **DECLARES_METHOD** -> gui.Scaleform.framework.view_events_listener.EventSystemEntity.addListener (Runtime class dictionary)
- gui.Scaleform.framework.view_events_listener.EventSystemEntity - **DECLARES_METHOD** -> gui.Scaleform.framework.view_events_listener.EventSystemEntity.removeRestriction (Runtime class dictionary)
- gui.Scaleform.framework.view_events_listener.EventSystemEntity - **DECLARES_METHOD** -> gui.Scaleform.framework.view_events_listener.EventSystemEntity.addRestriction (Runtime class dictionary)
- gui.Scaleform.framework.view_events_listener.EventSystemEntity - **DECLARES_METHOD** -> gui.Scaleform.framework.view_events_listener.EventSystemEntity.fireEvent (Runtime class dictionary)
- gui.Scaleform.framework.view_events_listener.EventSystemEntity - **DECLARES_METHOD** -> gui.Scaleform.framework.view_events_listener.EventSystemEntity.removeListener (Runtime class dictionary)
- gui.Scaleform.framework.view_events_listener.EVENT_BUS_SCOPE - **INHERITS** -> __builtin__.object (Runtime class __bases__)
- gui.Scaleform.framework.view_events_listener.SFViewLoadParams - **INHERITS** -> gui.Scaleform.framework.managers.loaders.ViewLoadParams (Runtime class __bases__)
- gui.Scaleform.framework.view_events_listener.SFViewLoadParams - **DECLARES_PROPERTY** -> gui.Scaleform.framework.view_events_listener.SFViewLoadParams.uiImpl (Runtime property descriptor)