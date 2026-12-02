# persistent_data_cache_common.events

- **Source:** REPL
- **Source Status:** CONFIRMED
- **Topic:** Equipment and Consumables
- **Identifier:** REPL://module/persistent_data_cache_common.events
- **Objects:** 8
- **Updated:** 2026-12-02 11:22:26

## Objects

### persistent_data_cache_common.events

- Type: module
- Evidence Levels: CONFIRMED

**Representation:**

scripts/common/persistent_data_cache_common/events.pyc

**Attributes and Metadata (JSON):**

{
  "attribute_count": 10, 
  "attribute_names": [
    "DefaultPDCEventsDispatcher", 
    "EventManager", 
    "SafeEvent", 
    "absolute_import"
  ]
}

**Additional Topics:** Events and Handlers

### persistent_data_cache_common.events.DefaultPDCEventsDispatcher

- Type: class
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "attribute_count": 12, 
  "attribute_names": [
    "_manager", 
    "fini", 
    "onCacheDataSavingStarted", 
    "onCachedDataLoaded", 
    "onCachedDataSaved", 
    "onDataDeserialized", 
    "onFailedToLoadCachedData", 
    "onFailedToSaveCachedData"
  ], 
  "bases": [
    "__builtin__.object"
  ]
}

**Additional Topics:** Events and Handlers

### persistent_data_cache_common.events.DefaultPDCEventsDispatcher.fini

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "persistent_data_cache_common.events.DefaultPDCEventsDispatcher"
}

**Additional Topics:** Events and Handlers

### persistent_data_cache_common.events.EventManager

- Type: class
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "attribute_count": 8, 
  "attribute_names": [
    "_EventManager__events", 
    "clear", 
    "hasAnyListener", 
    "register"
  ], 
  "bases": [
    "__builtin__.object"
  ]
}

**Additional Topics:** Events and Handlers

### persistent_data_cache_common.events.EventManager.clear

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "persistent_data_cache_common.events.EventManager"
}

**Additional Topics:** Events and Handlers

### persistent_data_cache_common.events.EventManager.hasAnyListener

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "persistent_data_cache_common.events.EventManager"
}

**Additional Topics:** Events and Handlers

### persistent_data_cache_common.events.EventManager.register

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, event)

**Attributes and Metadata (JSON):**

{
  "owner_class": "persistent_data_cache_common.events.EventManager"
}

**Additional Topics:** Events and Handlers

### persistent_data_cache_common.events.SafeEvent

- Type: class
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "attribute_count": 4, 
  "attribute_names": [], 
  "bases": [
    "Event.Event"
  ]
}

**Additional Topics:** Events and Handlers

## Relationships

- persistent_data_cache_common.events.EventManager - **INHERITS** -> __builtin__.object (Runtime class __bases__)
- persistent_data_cache_common.events.EventManager - **DECLARES_PROPERTY** -> persistent_data_cache_common.events.EventManager.hasAnyListener (Runtime property descriptor)
- persistent_data_cache_common.events.EventManager - **DECLARES_METHOD** -> persistent_data_cache_common.events.EventManager.clear (Runtime class dictionary)
- persistent_data_cache_common.events.EventManager - **DECLARES_METHOD** -> persistent_data_cache_common.events.EventManager.register (Runtime class dictionary)
- persistent_data_cache_common.events.SafeEvent - **INHERITS** -> Event.Event (Runtime class __bases__)
- persistent_data_cache_common.events.DefaultPDCEventsDispatcher - **INHERITS** -> __builtin__.object (Runtime class __bases__)
- persistent_data_cache_common.events.DefaultPDCEventsDispatcher - **DECLARES_METHOD** -> persistent_data_cache_common.events.DefaultPDCEventsDispatcher.fini (Runtime class dictionary)