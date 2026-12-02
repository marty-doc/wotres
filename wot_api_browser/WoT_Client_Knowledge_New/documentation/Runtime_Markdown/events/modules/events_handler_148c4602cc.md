# events_handler

- **Source:** REPL
- **Source Status:** CONFIRMED
- **Topic:** Events and Handlers
- **Identifier:** REPL://module/events_handler
- **Objects:** 29
- **Updated:** 2026-12-02 10:58:56

## Objects

### events_handler

- Type: module
- Evidence Levels: CONFIRMED

**Representation:**

scripts/common/events_handler.pyc

**Attributes and Metadata (JSON):**

{
  "attribute_count": 26, 
  "attribute_names": [
    "Callable", 
    "Event", 
    "EventsHandler", 
    "EventsQuery", 
    "Metaclass", 
    "Type", 
    "_getEventHandlers", 
    "_isEventHandler", 
    "_isFunctionEventHandler", 
    "_isMethodEventHandler", 
    "absolute_import", 
    "attrgetter", 
    "eventHandler", 
    "eventHandlerFor", 
    "getmembers", 
    "isfunction", 
    "ismethod", 
    "subscribeToEvents", 
    "unsubscribeFromEvents", 
    "with_metaclass"
  ]
}

**Additional Topics:** Equipment and Consumables

### events_handler.Callable

- Type: class
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "attribute_count": 17, 
  "attribute_names": [
    "_abc_cache", 
    "_abc_registry", 
    "_gorg"
  ], 
  "bases": [
    "_abcoll.Callable", 
    "__builtin__.object"
  ]
}

**Additional Topics:** Client-Server Communication, Equipment and Consumables, Python API and Object Model

### events_handler.Callable._gorg

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "events_handler.Callable"
}

**Additional Topics:** Client-Server Communication, Equipment and Consumables, Python API and Object Model

### events_handler.Event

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

**Additional Topics:** Equipment and Consumables

### events_handler.Event.clear

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "events_handler.Event"
}

**Additional Topics:** Equipment and Consumables

### events_handler.EventsHandler

- Type: class
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "attribute_count": 11, 
  "attribute_names": [
    "_subscribeToEvents", 
    "_unsubscribeFromEvents", 
    "onEventsContainerDestroy", 
    "subscribeTo", 
    "unsubscribeFrom"
  ], 
  "bases": [
    "__builtin__.object"
  ]
}

**Additional Topics:** Equipment and Consumables

### events_handler.EventsHandler._subscribeToEvents

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "events_handler.EventsHandler"
}

### events_handler.EventsHandler._unsubscribeFromEvents

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, events)

**Attributes and Metadata (JSON):**

{
  "owner_class": "events_handler.EventsHandler"
}

### events_handler.EventsHandler.onEventsContainerDestroy

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, events)

**Attributes and Metadata (JSON):**

{
  "owner_class": "events_handler.EventsHandler"
}

**Additional Topics:** Damage and Destruction, Equipment and Consumables

### events_handler.EventsHandler.subscribeTo

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "events_handler.EventsHandler"
}

### events_handler.EventsHandler.unsubscribeFrom

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, events)

**Attributes and Metadata (JSON):**

{
  "owner_class": "events_handler.EventsHandler"
}

### events_handler.EventsQuery

- Type: class
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "attribute_count": 8, 
  "attribute_names": [
    "EVENTS_PROPERTY_NAME", 
    "_getEvents"
  ], 
  "bases": [
    "__builtin__.object"
  ]
}

**Additional Topics:** Equipment and Consumables

### events_handler.EventsQuery._getEvents

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, object)

**Attributes and Metadata (JSON):**

{
  "owner_class": "events_handler.EventsQuery"
}

**Additional Topics:** Equipment and Consumables

### events_handler.Metaclass

- Type: class
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "attribute_count": 3, 
  "attribute_names": [], 
  "bases": [
    "__builtin__.type"
  ]
}

**Additional Topics:** Equipment and Consumables, Python API and Object Model

### events_handler.Type

- Type: class
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "attribute_count": 17, 
  "attribute_names": [
    "_abc_cache", 
    "_abc_generic_negative_cache", 
    "_abc_generic_negative_cache_version", 
    "_abc_registry", 
    "_gorg"
  ], 
  "bases": [
    "typing.Generic"
  ]
}

**Additional Topics:** Equipment and Consumables

### events_handler.Type._gorg

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "events_handler.Type"
}

**Additional Topics:** Equipment and Consumables

### events_handler._getEventHandlers

- Type: function
- Evidence Levels: CONFIRMED
- Signature: (handler)

**Attributes and Metadata (JSON):**

{
  "callable": true
}

**Additional Topics:** Equipment and Consumables

### events_handler._isEventHandler

- Type: function
- Evidence Levels: CONFIRMED
- Signature: (func)

**Attributes and Metadata (JSON):**

{
  "callable": true
}

**Additional Topics:** Equipment and Consumables

### events_handler._isFunctionEventHandler

- Type: function
- Evidence Levels: CONFIRMED
- Signature: (function)

**Attributes and Metadata (JSON):**

{
  "callable": true
}

**Additional Topics:** Equipment and Consumables

### events_handler._isMethodEventHandler

- Type: function
- Evidence Levels: CONFIRMED
- Signature: (method)

**Attributes and Metadata (JSON):**

{
  "callable": true
}

**Additional Topics:** Equipment and Consumables

### events_handler.attrgetter

- Type: class
- Evidence Levels: CONFIRMED

**Documentation:**

attrgetter(attr, ...) --> attrgetter object

Return a callable object that fetches the given attribute(s) from its operand.
After f = attrgetter('name'), the call f(r) returns r.name.
After g = attrgetter('name', 'date'), the call g(r) returns (r.name, r.date).
After h = attrgetter('name.first', 'name.last'), the call h(r) returns
(r.name.first, r.name.last).

**Attributes and Metadata (JSON):**

{
  "attribute_count": 4, 
  "attribute_names": [], 
  "bases": [
    "__builtin__.object"
  ]
}

**Additional Topics:** Client-Server Communication, Equipment and Consumables, Python API and Object Model, XML and Game Configuration

### events_handler.eventHandler

- Type: function
- Evidence Levels: CONFIRMED
- Signature: (func)

**Attributes and Metadata (JSON):**

{
  "callable": true
}

**Additional Topics:** Equipment and Consumables

### events_handler.eventHandlerFor

- Type: function
- Evidence Levels: CONFIRMED
- Signature: (events)

**Attributes and Metadata (JSON):**

{
  "callable": true
}

**Additional Topics:** Equipment and Consumables

### events_handler.getmembers

- Type: function
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "callable": true
}

**Additional Topics:** Equipment and Consumables

### events_handler.isfunction

- Type: function
- Evidence Levels: CONFIRMED
- Signature: (object)

**Attributes and Metadata (JSON):**

{
  "callable": true
}

**Additional Topics:** Equipment and Consumables

### events_handler.ismethod

- Type: function
- Evidence Levels: CONFIRMED
- Signature: (object)

**Attributes and Metadata (JSON):**

{
  "callable": true
}

**Additional Topics:** Equipment and Consumables

### events_handler.subscribeToEvents

- Type: function
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "callable": true
}

### events_handler.unsubscribeFromEvents

- Type: function
- Evidence Levels: CONFIRMED
- Signature: (handler, events)

**Attributes and Metadata (JSON):**

{
  "callable": true
}

### events_handler.with_metaclass

- Type: function
- Evidence Levels: CONFIRMED
- Signature: (meta, *bases)

**Attributes and Metadata (JSON):**

{
  "callable": true
}

**Additional Topics:** Equipment and Consumables, Python API and Object Model

## Relationships

- events_handler.EventsHandler - **INHERITS** -> __builtin__.object (Runtime class __bases__)
- events_handler.EventsHandler - **DECLARES_METHOD** -> events_handler.EventsHandler.subscribeTo (Runtime class dictionary)
- events_handler.EventsHandler - **DECLARES_METHOD** -> events_handler.EventsHandler.unsubscribeFrom (Runtime class dictionary)
- events_handler.EventsHandler - **DECLARES_METHOD** -> events_handler.EventsHandler._subscribeToEvents (Runtime class dictionary)
- events_handler.EventsHandler - **DECLARES_METHOD** -> events_handler.EventsHandler.onEventsContainerDestroy (Runtime class dictionary)
- events_handler.EventsHandler - **DECLARES_METHOD** -> events_handler.EventsHandler._unsubscribeFromEvents (Runtime class dictionary)
- events_handler.Metaclass - **INHERITS** -> __builtin__.type (Runtime class __bases__)
- events_handler.EventsQuery - **INHERITS** -> __builtin__.object (Runtime class __bases__)
- events_handler.EventsQuery - **DECLARES_METHOD** -> events_handler.EventsQuery._getEvents (Runtime class dictionary)
- events_handler.Type - **INHERITS** -> typing.Generic (Runtime class __bases__)
- events_handler.Type - **DECLARES_METHOD** -> events_handler.Type._gorg (Runtime class dictionary)
- events_handler.Callable - **INHERITS** -> _abcoll.Callable (Runtime class __bases__)
- events_handler.Callable - **INHERITS** -> __builtin__.object (Runtime class __bases__)
- events_handler.Callable - **DECLARES_METHOD** -> events_handler.Callable._gorg (Runtime class dictionary)
- events_handler.attrgetter - **INHERITS** -> __builtin__.object (Runtime class __bases__)
- events_handler.Event - **INHERITS** -> __builtin__.list (Runtime class __bases__)
- events_handler.Event - **DECLARES_METHOD** -> events_handler.Event.clear (Runtime class dictionary)