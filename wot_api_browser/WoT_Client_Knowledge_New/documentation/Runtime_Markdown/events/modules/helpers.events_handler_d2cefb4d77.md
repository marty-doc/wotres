# helpers.events_handler

- **Source:** REPL
- **Source Status:** CONFIRMED
- **Topic:** Events and Handlers
- **Identifier:** REPL://module/helpers.events_handler
- **Objects:** 10
- **Updated:** 2026-12-02 11:18:14

## Objects

### helpers.events_handler

- Type: module
- Evidence Levels: CONFIRMED

**Representation:**

scripts/client/helpers/events_handler.pyc

**Attributes and Metadata (JSON):**

{
  "attribute_count": 11, 
  "attribute_names": [
    "EventsHandler", 
    "TYPE_CHECKING", 
    "absolute_import", 
    "g_clientUpdateManager", 
    "g_eventBus"
  ]
}

**Additional Topics:** Equipment and Consumables

### helpers.events_handler.EventsHandler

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

**Additional Topics:** Equipment and Consumables

### helpers.events_handler.EventsHandler._getCallbacks

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "helpers.events_handler.EventsHandler"
}

### helpers.events_handler.EventsHandler._getEvents

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "helpers.events_handler.EventsHandler"
}

**Additional Topics:** Equipment and Consumables

### helpers.events_handler.EventsHandler._getListeners

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "helpers.events_handler.EventsHandler"
}

### helpers.events_handler.EventsHandler._getRestrictions

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "helpers.events_handler.EventsHandler"
}

**Additional Topics:** Equipment and Consumables

### helpers.events_handler.EventsHandler._subscribe

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "helpers.events_handler.EventsHandler"
}

### helpers.events_handler.EventsHandler._unsubscribe

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "helpers.events_handler.EventsHandler"
}

### helpers.events_handler.TYPE_CHECKING

- Type: constant
- Evidence Levels: CONFIRMED

**Representation:**

False

**Attributes and Metadata (JSON):**

{
  "value_type": "__builtin__.bool"
}

**Additional Topics:** Equipment and Consumables

### helpers.events_handler.g_clientUpdateManager

- Type: runtime_instance
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "attribute_count": 2, 
  "attribute_names": [
    {
      "name": "_ClientUpdateManager__handlers", 
      "type": "__builtin__.dict"
    }, 
    {
      "name": "_ClientUpdateManager__removedHandlers", 
      "type": "__builtin__.set"
    }
  ], 
  "class": "gui.ClientUpdateManager._ClientUpdateManager"
}

**Additional Topics:** Client-Server Communication, Equipment and Consumables

## Relationships

- helpers.events_handler.EventsHandler - **INHERITS** -> __builtin__.object (Runtime class __bases__)
- helpers.events_handler.EventsHandler - **DECLARES_METHOD** -> helpers.events_handler.EventsHandler._getRestrictions (Runtime class dictionary)
- helpers.events_handler.EventsHandler - **DECLARES_METHOD** -> helpers.events_handler.EventsHandler._getListeners (Runtime class dictionary)
- helpers.events_handler.EventsHandler - **DECLARES_METHOD** -> helpers.events_handler.EventsHandler._getCallbacks (Runtime class dictionary)
- helpers.events_handler.EventsHandler - **DECLARES_METHOD** -> helpers.events_handler.EventsHandler._unsubscribe (Runtime class dictionary)
- helpers.events_handler.EventsHandler - **DECLARES_METHOD** -> helpers.events_handler.EventsHandler._subscribe (Runtime class dictionary)
- helpers.events_handler.EventsHandler - **DECLARES_METHOD** -> helpers.events_handler.EventsHandler._getEvents (Runtime class dictionary)
- helpers.events_handler - **EXPOSES_RUNTIME_INSTANCE** -> gui.ClientUpdateManager._ClientUpdateManager (Instance found in module global namespace)