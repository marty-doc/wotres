# skeletons.gui.techtree_events

- **Source:** REPL
- **Source Status:** CONFIRMED
- **Topic:** Animation
- **Identifier:** REPL://module/skeletons.gui.techtree_events
- **Objects:** 15
- **Updated:** 2026-12-02 11:22:49

## Objects

### skeletons.gui.techtree_events

- Type: module
- Evidence Levels: CONFIRMED

**Representation:**

scripts/client/skeletons/gui/techtree_events.pyc

**Attributes and Metadata (JSON):**

{
  "attribute_count": 9, 
  "attribute_names": [
    "Event", 
    "ITechTreeEventsListener", 
    "absolute_import"
  ]
}

**Additional Topics:** Equipment and Consumables, Events and Handlers, User Interface

### skeletons.gui.techtree_events.Event

- Type: class
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "attribute_count": 10, 
  "attribute_names": [
    "clear"
  ], 
  "bases": [
    "__builtin__.list"
  ]
}

**Additional Topics:** Equipment and Consumables, Events and Handlers, User Interface

### skeletons.gui.techtree_events.Event.clear

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "skeletons.gui.techtree_events.Event"
}

**Additional Topics:** Equipment and Consumables, Events and Handlers, User Interface

### skeletons.gui.techtree_events.ITechTreeEventsListener

- Type: class
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "attribute_count": 17, 
  "attribute_names": [
    "actions", 
    "fini", 
    "getActiveAction", 
    "getFinishTime", 
    "getNations", 
    "getTimeTillEnd", 
    "getUserName", 
    "getVehicles", 
    "hasActiveAction", 
    "init", 
    "onEventsUpdated", 
    "onSettingsChanged", 
    "setNationViewed"
  ], 
  "bases": [
    "__builtin__.object"
  ]
}

**Additional Topics:** Events and Handlers, Equipment and Consumables, User Interface

### skeletons.gui.techtree_events.ITechTreeEventsListener.actions

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "skeletons.gui.techtree_events.ITechTreeEventsListener"
}

**Additional Topics:** Events and Handlers, Equipment and Consumables, User Interface

### skeletons.gui.techtree_events.ITechTreeEventsListener.fini

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "skeletons.gui.techtree_events.ITechTreeEventsListener"
}

**Additional Topics:** Events and Handlers, Equipment and Consumables, User Interface

### skeletons.gui.techtree_events.ITechTreeEventsListener.getActiveAction

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "skeletons.gui.techtree_events.ITechTreeEventsListener"
}

**Additional Topics:** Events and Handlers, Equipment and Consumables, User Interface

### skeletons.gui.techtree_events.ITechTreeEventsListener.getFinishTime

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, actionID)

**Attributes and Metadata (JSON):**

{
  "owner_class": "skeletons.gui.techtree_events.ITechTreeEventsListener"
}

**Additional Topics:** Events and Handlers, Equipment and Consumables, User Interface

### skeletons.gui.techtree_events.ITechTreeEventsListener.getNations

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "skeletons.gui.techtree_events.ITechTreeEventsListener"
}

**Additional Topics:** Events and Handlers, Equipment and Consumables, User Interface

### skeletons.gui.techtree_events.ITechTreeEventsListener.getTimeTillEnd

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, actionID)

**Attributes and Metadata (JSON):**

{
  "owner_class": "skeletons.gui.techtree_events.ITechTreeEventsListener"
}

**Additional Topics:** Events and Handlers, Equipment and Consumables, User Interface

### skeletons.gui.techtree_events.ITechTreeEventsListener.getUserName

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, actionID)

**Attributes and Metadata (JSON):**

{
  "owner_class": "skeletons.gui.techtree_events.ITechTreeEventsListener"
}

**Additional Topics:** Events and Handlers, Equipment and Consumables, User Interface

### skeletons.gui.techtree_events.ITechTreeEventsListener.getVehicles

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "skeletons.gui.techtree_events.ITechTreeEventsListener"
}

**Additional Topics:** Events and Handlers, Equipment and Consumables, User Interface, Vehicles

### skeletons.gui.techtree_events.ITechTreeEventsListener.hasActiveAction

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "skeletons.gui.techtree_events.ITechTreeEventsListener"
}

**Additional Topics:** Events and Handlers, Equipment and Consumables, User Interface

### skeletons.gui.techtree_events.ITechTreeEventsListener.init

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "skeletons.gui.techtree_events.ITechTreeEventsListener"
}

**Additional Topics:** Events and Handlers, Equipment and Consumables, User Interface

### skeletons.gui.techtree_events.ITechTreeEventsListener.setNationViewed

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, nationID)

**Attributes and Metadata (JSON):**

{
  "owner_class": "skeletons.gui.techtree_events.ITechTreeEventsListener"
}

**Additional Topics:** Events and Handlers, User Interface, Equipment and Consumables

## Relationships

- skeletons.gui.techtree_events.ITechTreeEventsListener - **INHERITS** -> __builtin__.object (Runtime class __bases__)
- skeletons.gui.techtree_events.ITechTreeEventsListener - **DECLARES_METHOD** -> skeletons.gui.techtree_events.ITechTreeEventsListener.getActiveAction (Runtime class dictionary)
- skeletons.gui.techtree_events.ITechTreeEventsListener - **DECLARES_METHOD** -> skeletons.gui.techtree_events.ITechTreeEventsListener.setNationViewed (Runtime class dictionary)
- skeletons.gui.techtree_events.ITechTreeEventsListener - **DECLARES_METHOD** -> skeletons.gui.techtree_events.ITechTreeEventsListener.getFinishTime (Runtime class dictionary)
- skeletons.gui.techtree_events.ITechTreeEventsListener - **DECLARES_METHOD** -> skeletons.gui.techtree_events.ITechTreeEventsListener.getVehicles (Runtime class dictionary)
- skeletons.gui.techtree_events.ITechTreeEventsListener - **DECLARES_METHOD** -> skeletons.gui.techtree_events.ITechTreeEventsListener.getNations (Runtime class dictionary)
- skeletons.gui.techtree_events.ITechTreeEventsListener - **DECLARES_METHOD** -> skeletons.gui.techtree_events.ITechTreeEventsListener.hasActiveAction (Runtime class dictionary)
- skeletons.gui.techtree_events.ITechTreeEventsListener - **DECLARES_METHOD** -> skeletons.gui.techtree_events.ITechTreeEventsListener.fini (Runtime class dictionary)
- skeletons.gui.techtree_events.ITechTreeEventsListener - **DECLARES_METHOD** -> skeletons.gui.techtree_events.ITechTreeEventsListener.init (Runtime class dictionary)
- skeletons.gui.techtree_events.ITechTreeEventsListener - **DECLARES_PROPERTY** -> skeletons.gui.techtree_events.ITechTreeEventsListener.actions (Runtime property descriptor)
- skeletons.gui.techtree_events.ITechTreeEventsListener - **DECLARES_METHOD** -> skeletons.gui.techtree_events.ITechTreeEventsListener.getTimeTillEnd (Runtime class dictionary)
- skeletons.gui.techtree_events.ITechTreeEventsListener - **DECLARES_METHOD** -> skeletons.gui.techtree_events.ITechTreeEventsListener.getUserName (Runtime class dictionary)
- skeletons.gui.techtree_events.Event - **INHERITS** -> __builtin__.list (Runtime class __bases__)
- skeletons.gui.techtree_events.Event - **DECLARES_METHOD** -> skeletons.gui.techtree_events.Event.clear (Runtime class dictionary)