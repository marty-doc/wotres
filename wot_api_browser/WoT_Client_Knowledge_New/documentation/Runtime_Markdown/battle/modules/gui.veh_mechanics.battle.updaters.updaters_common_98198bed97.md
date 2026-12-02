# gui.veh_mechanics.battle.updaters.updaters_common

- **Source:** REPL
- **Source Status:** CONFIRMED
- **Topic:** Battle Logic
- **Identifier:** REPL://module/gui.veh_mechanics.battle.updaters.updaters_common
- **Objects:** 18
- **Updated:** 2026-12-02 11:17:43

## Objects

### gui.veh_mechanics.battle.updaters.updaters_common

- Type: module
- Evidence Levels: CONFIRMED

**Representation:**

scripts/client/gui/veh_mechanics/battle/updaters/updaters_common.pyc

**Attributes and Metadata (JSON):**

{
  "attribute_count": 13, 
  "attribute_names": [
    "ClientEventsContainer", 
    "IViewUpdater", 
    "ViewUpdater", 
    "ViewUpdatersCollection", 
    "absolute_import", 
    "typing", 
    "weakref"
  ]
}

**Additional Topics:** Equipment and Consumables, User Interface

### gui.veh_mechanics.battle.updaters.updaters_common.ClientEventsContainer

- Type: class
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "attribute_count": 9, 
  "attribute_names": [
    "_createCoreIntegration", 
    "_createEventsDebugger", 
    "_createLateEvent", 
    "_createTimeIntervalEvent", 
    "hasListeners"
  ], 
  "bases": [
    "events_container.EventsContainer", 
    "events_containers.common.containers.interfaces.IClientEventsContainer"
  ]
}

**Additional Topics:** Client-Server Communication, Equipment and Consumables, Events and Handlers, User Interface

### gui.veh_mechanics.battle.updaters.updaters_common.ClientEventsContainer._createCoreIntegration

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.veh_mechanics.battle.updaters.updaters_common.ClientEventsContainer"
}

**Additional Topics:** Client-Server Communication, Equipment and Consumables, Events and Handlers, User Interface

### gui.veh_mechanics.battle.updaters.updaters_common.ClientEventsContainer._createEventsDebugger

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.veh_mechanics.battle.updaters.updaters_common.ClientEventsContainer"
}

**Additional Topics:** Client-Server Communication, Equipment and Consumables, Events and Handlers, User Interface

### gui.veh_mechanics.battle.updaters.updaters_common.ClientEventsContainer._createLateEvent

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, lateCallback)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.veh_mechanics.battle.updaters.updaters_common.ClientEventsContainer"
}

**Additional Topics:** Client-Server Communication, Equipment and Consumables, Events and Handlers, User Interface

### gui.veh_mechanics.battle.updaters.updaters_common.ClientEventsContainer._createTimeIntervalEvent

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.veh_mechanics.battle.updaters.updaters_common.ClientEventsContainer"
}

**Additional Topics:** Client-Server Communication, Equipment and Consumables, Events and Handlers, User Interface

### gui.veh_mechanics.battle.updaters.updaters_common.ClientEventsContainer.hasListeners

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.veh_mechanics.battle.updaters.updaters_common.ClientEventsContainer"
}

**Additional Topics:** Events and Handlers, Client-Server Communication, Equipment and Consumables, User Interface

### gui.veh_mechanics.battle.updaters.updaters_common.IViewUpdater

- Type: class
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "attribute_count": 7, 
  "attribute_names": [
    "destroy", 
    "finalize", 
    "initialize"
  ], 
  "bases": [
    "__builtin__.object"
  ]
}

**Additional Topics:** User Interface, Equipment and Consumables

### gui.veh_mechanics.battle.updaters.updaters_common.IViewUpdater.destroy

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.veh_mechanics.battle.updaters.updaters_common.IViewUpdater"
}

**Additional Topics:** User Interface, Damage and Destruction, Equipment and Consumables

### gui.veh_mechanics.battle.updaters.updaters_common.IViewUpdater.finalize

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.veh_mechanics.battle.updaters.updaters_common.IViewUpdater"
}

**Additional Topics:** User Interface, Equipment and Consumables

### gui.veh_mechanics.battle.updaters.updaters_common.IViewUpdater.initialize

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.veh_mechanics.battle.updaters.updaters_common.IViewUpdater"
}

**Additional Topics:** User Interface, Equipment and Consumables

### gui.veh_mechanics.battle.updaters.updaters_common.ViewUpdater

- Type: class
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "attribute_count": 5, 
  "attribute_names": [
    "destroy", 
    "view"
  ], 
  "bases": [
    "events_containers.common.containers.events.ClientEventsContainer", 
    "gui.veh_mechanics.battle.updaters.updaters_common.IViewUpdater"
  ]
}

**Additional Topics:** User Interface, Equipment and Consumables

### gui.veh_mechanics.battle.updaters.updaters_common.ViewUpdater.destroy

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.veh_mechanics.battle.updaters.updaters_common.ViewUpdater"
}

**Additional Topics:** User Interface, Damage and Destruction, Equipment and Consumables

### gui.veh_mechanics.battle.updaters.updaters_common.ViewUpdater.view

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.veh_mechanics.battle.updaters.updaters_common.ViewUpdater"
}

**Additional Topics:** User Interface, Equipment and Consumables

### gui.veh_mechanics.battle.updaters.updaters_common.ViewUpdatersCollection

- Type: class
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "attribute_count": 8, 
  "attribute_names": [
    "destroy", 
    "finalize", 
    "initialize"
  ], 
  "bases": [
    "__builtin__.object"
  ]
}

**Additional Topics:** User Interface, Equipment and Consumables

### gui.veh_mechanics.battle.updaters.updaters_common.ViewUpdatersCollection.destroy

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.veh_mechanics.battle.updaters.updaters_common.ViewUpdatersCollection"
}

**Additional Topics:** User Interface, Damage and Destruction, Equipment and Consumables

### gui.veh_mechanics.battle.updaters.updaters_common.ViewUpdatersCollection.finalize

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.veh_mechanics.battle.updaters.updaters_common.ViewUpdatersCollection"
}

**Additional Topics:** User Interface, Equipment and Consumables

### gui.veh_mechanics.battle.updaters.updaters_common.ViewUpdatersCollection.initialize

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, updaters)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.veh_mechanics.battle.updaters.updaters_common.ViewUpdatersCollection"
}

**Additional Topics:** User Interface, Equipment and Consumables

## Relationships

- gui.veh_mechanics.battle.updaters.updaters_common.IViewUpdater - **INHERITS** -> __builtin__.object (Runtime class __bases__)
- gui.veh_mechanics.battle.updaters.updaters_common.IViewUpdater - **DECLARES_METHOD** -> gui.veh_mechanics.battle.updaters.updaters_common.IViewUpdater.finalize (Runtime class dictionary)
- gui.veh_mechanics.battle.updaters.updaters_common.IViewUpdater - **DECLARES_METHOD** -> gui.veh_mechanics.battle.updaters.updaters_common.IViewUpdater.initialize (Runtime class dictionary)
- gui.veh_mechanics.battle.updaters.updaters_common.IViewUpdater - **DECLARES_METHOD** -> gui.veh_mechanics.battle.updaters.updaters_common.IViewUpdater.destroy (Runtime class dictionary)
- gui.veh_mechanics.battle.updaters.updaters_common.ViewUpdater - **INHERITS** -> events_containers.common.containers.events.ClientEventsContainer (Runtime class __bases__)
- gui.veh_mechanics.battle.updaters.updaters_common.ViewUpdater - **INHERITS** -> gui.veh_mechanics.battle.updaters.updaters_common.IViewUpdater (Runtime class __bases__)
- gui.veh_mechanics.battle.updaters.updaters_common.ViewUpdater - **DECLARES_METHOD** -> gui.veh_mechanics.battle.updaters.updaters_common.ViewUpdater.destroy (Runtime class dictionary)
- gui.veh_mechanics.battle.updaters.updaters_common.ViewUpdater - **DECLARES_PROPERTY** -> gui.veh_mechanics.battle.updaters.updaters_common.ViewUpdater.view (Runtime property descriptor)
- gui.veh_mechanics.battle.updaters.updaters_common - **IMPORTS** -> weakref (Runtime module namespace reference)
- gui.veh_mechanics.battle.updaters.updaters_common.ViewUpdatersCollection - **INHERITS** -> __builtin__.object (Runtime class __bases__)
- gui.veh_mechanics.battle.updaters.updaters_common.ViewUpdatersCollection - **DECLARES_METHOD** -> gui.veh_mechanics.battle.updaters.updaters_common.ViewUpdatersCollection.finalize (Runtime class dictionary)
- gui.veh_mechanics.battle.updaters.updaters_common.ViewUpdatersCollection - **DECLARES_METHOD** -> gui.veh_mechanics.battle.updaters.updaters_common.ViewUpdatersCollection.initialize (Runtime class dictionary)
- gui.veh_mechanics.battle.updaters.updaters_common.ViewUpdatersCollection - **DECLARES_METHOD** -> gui.veh_mechanics.battle.updaters.updaters_common.ViewUpdatersCollection.destroy (Runtime class dictionary)
- gui.veh_mechanics.battle.updaters.updaters_common.ClientEventsContainer - **INHERITS** -> events_container.EventsContainer (Runtime class __bases__)
- gui.veh_mechanics.battle.updaters.updaters_common.ClientEventsContainer - **INHERITS** -> events_containers.common.containers.interfaces.IClientEventsContainer (Runtime class __bases__)
- gui.veh_mechanics.battle.updaters.updaters_common.ClientEventsContainer - **DECLARES_METHOD** -> gui.veh_mechanics.battle.updaters.updaters_common.ClientEventsContainer._createCoreIntegration (Runtime class dictionary)
- gui.veh_mechanics.battle.updaters.updaters_common.ClientEventsContainer - **DECLARES_METHOD** -> gui.veh_mechanics.battle.updaters.updaters_common.ClientEventsContainer._createLateEvent (Runtime class dictionary)
- gui.veh_mechanics.battle.updaters.updaters_common.ClientEventsContainer - **DECLARES_METHOD** -> gui.veh_mechanics.battle.updaters.updaters_common.ClientEventsContainer._createEventsDebugger (Runtime class dictionary)
- gui.veh_mechanics.battle.updaters.updaters_common.ClientEventsContainer - **DECLARES_METHOD** -> gui.veh_mechanics.battle.updaters.updaters_common.ClientEventsContainer._createTimeIntervalEvent (Runtime class dictionary)
- gui.veh_mechanics.battle.updaters.updaters_common.ClientEventsContainer - **DECLARES_PROPERTY** -> gui.veh_mechanics.battle.updaters.updaters_common.ClientEventsContainer.hasListeners (Runtime property descriptor)
- gui.veh_mechanics.battle.updaters.updaters_common - **IMPORTS** -> typing (Runtime module namespace reference)