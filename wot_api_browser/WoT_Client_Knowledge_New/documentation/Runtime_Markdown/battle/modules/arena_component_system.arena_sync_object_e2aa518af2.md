# arena_component_system.arena_sync_object

- **Source:** REPL
- **Source Status:** CONFIRMED
- **Topic:** Battle Logic
- **Identifier:** REPL://module/arena_component_system.arena_sync_object
- **Objects:** 14
- **Updated:** 2026-12-02 10:57:25

## Objects

### arena_component_system.arena_sync_object

- Type: module
- Evidence Levels: CONFIRMED

**Representation:**

scripts/client_common/arena_component_system/arena_sync_object.pyc

**Attributes and Metadata (JSON):**

{
  "attribute_count": 13, 
  "attribute_names": [
    "ArenaSyncObject", 
    "AttributeDict", 
    "LOG_ERROR", 
    "absolute_import", 
    "defaultdict", 
    "synchronizeDicts", 
    "viewitems"
  ]
}

**Additional Topics:** Client-Server Communication, Entities and Components, Equipment and Consumables, User Interface

### arena_component_system.arena_sync_object.ArenaSyncObject

- Type: class
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "attribute_count": 13, 
  "attribute_names": [
    "EVENT_TYPE_DELIMITER", 
    "_ArenaSyncObject__processChangeList", 
    "_ArenaSyncObject__processDiffPath", 
    "addCallback", 
    "getData", 
    "removeCallback", 
    "synchronize"
  ], 
  "bases": [
    "__builtin__.object"
  ]
}

**Additional Topics:** Client-Server Communication, Entities and Components, Equipment and Consumables, User Interface

### arena_component_system.arena_sync_object.ArenaSyncObject._ArenaSyncObject__processChangeList

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, changeList)

**Attributes and Metadata (JSON):**

{
  "owner_class": "arena_component_system.arena_sync_object.ArenaSyncObject"
}

**Additional Topics:** Platform and System Integration, Client-Server Communication, Entities and Components, Equipment and Consumables

### arena_component_system.arena_sync_object.ArenaSyncObject._ArenaSyncObject__processDiffPath

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, diffpath, changeList)

**Attributes and Metadata (JSON):**

{
  "owner_class": "arena_component_system.arena_sync_object.ArenaSyncObject"
}

**Additional Topics:** Platform and System Integration, Client-Server Communication, Entities and Components, Equipment and Consumables

### arena_component_system.arena_sync_object.ArenaSyncObject.addCallback

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, syncEntryID, callback)

**Attributes and Metadata (JSON):**

{
  "owner_class": "arena_component_system.arena_sync_object.ArenaSyncObject"
}

**Additional Topics:** Client-Server Communication, Entities and Components, Equipment and Consumables, Events and Handlers

### arena_component_system.arena_sync_object.ArenaSyncObject.getData

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, key)

**Attributes and Metadata (JSON):**

{
  "owner_class": "arena_component_system.arena_sync_object.ArenaSyncObject"
}

**Additional Topics:** Client-Server Communication, Entities and Components, Equipment and Consumables, User Interface

### arena_component_system.arena_sync_object.ArenaSyncObject.removeCallback

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, syncEntryID, callback)

**Attributes and Metadata (JSON):**

{
  "owner_class": "arena_component_system.arena_sync_object.ArenaSyncObject"
}

**Additional Topics:** Client-Server Communication, Entities and Components, Equipment and Consumables, Events and Handlers

### arena_component_system.arena_sync_object.ArenaSyncObject.synchronize

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, isFullSync, diff)

**Attributes and Metadata (JSON):**

{
  "owner_class": "arena_component_system.arena_sync_object.ArenaSyncObject"
}

**Additional Topics:** Client-Server Communication, Entities and Components, Equipment and Consumables, User Interface

### arena_component_system.arena_sync_object.AttributeDict

- Type: class
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "attribute_count": 5, 
  "attribute_names": [], 
  "bases": [
    "__builtin__.dict"
  ]
}

**Additional Topics:** Client-Server Communication, Entities and Components, Equipment and Consumables, User Interface

### arena_component_system.arena_sync_object.LOG_ERROR

- Type: function
- Evidence Levels: CONFIRMED
- Signature: (msg, *kargs, **kwargs)

**Attributes and Metadata (JSON):**

{
  "callable": true
}

**Additional Topics:** Client-Server Communication, Entities and Components, Equipment and Consumables, User Interface

### arena_component_system.arena_sync_object.defaultdict

- Type: class
- Evidence Levels: CONFIRMED

**Documentation:**

defaultdict(default_factory[, ...]) --> dict with default factory

The default factory is called without arguments to produce
a new value when a key is not present, in __getitem__ only.
A defaultdict compares equal to a dict with the same items.
All remaining arguments are treated the same as if they were
passed to the dict constructor, including keyword arguments.

**Attributes and Metadata (JSON):**

{
  "attribute_count": 9, 
  "attribute_names": [
    "copy", 
    "default_factory"
  ], 
  "bases": [
    "__builtin__.dict"
  ]
}

**Additional Topics:** Client-Server Communication, Entities and Components, Equipment and Consumables, User Interface

### arena_component_system.arena_sync_object.defaultdict.copy

- Type: method
- Evidence Levels: CONFIRMED

**Documentation:**

D.copy() -> a shallow copy of D.

**Attributes and Metadata (JSON):**

{
  "owner_class": "arena_component_system.arena_sync_object.defaultdict"
}

**Additional Topics:** Client-Server Communication, Entities and Components, Equipment and Consumables, User Interface

### arena_component_system.arena_sync_object.synchronizeDicts

- Type: function
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "callable": true
}

**Additional Topics:** Client-Server Communication, Entities and Components, Equipment and Consumables, User Interface

### arena_component_system.arena_sync_object.viewitems

- Type: function
- Evidence Levels: CONFIRMED
- Signature: (obj, **kwargs)

**Attributes and Metadata (JSON):**

{
  "callable": true
}

**Additional Topics:** User Interface, Client-Server Communication, Entities and Components, Equipment and Consumables

## Relationships

- arena_component_system.arena_sync_object.defaultdict - **INHERITS** -> __builtin__.dict (Runtime class __bases__)
- arena_component_system.arena_sync_object.defaultdict - **DECLARES_METHOD** -> arena_component_system.arena_sync_object.defaultdict.copy (Runtime class dictionary)
- arena_component_system.arena_sync_object.ArenaSyncObject - **INHERITS** -> __builtin__.object (Runtime class __bases__)
- arena_component_system.arena_sync_object.ArenaSyncObject - **DECLARES_METHOD** -> arena_component_system.arena_sync_object.ArenaSyncObject._ArenaSyncObject__processDiffPath (Runtime class dictionary)
- arena_component_system.arena_sync_object.ArenaSyncObject - **DECLARES_METHOD** -> arena_component_system.arena_sync_object.ArenaSyncObject.removeCallback (Runtime class dictionary)
- arena_component_system.arena_sync_object.ArenaSyncObject - **DECLARES_METHOD** -> arena_component_system.arena_sync_object.ArenaSyncObject.synchronize (Runtime class dictionary)
- arena_component_system.arena_sync_object.ArenaSyncObject - **DECLARES_METHOD** -> arena_component_system.arena_sync_object.ArenaSyncObject._ArenaSyncObject__processChangeList (Runtime class dictionary)
- arena_component_system.arena_sync_object.ArenaSyncObject - **DECLARES_METHOD** -> arena_component_system.arena_sync_object.ArenaSyncObject.getData (Runtime class dictionary)
- arena_component_system.arena_sync_object.ArenaSyncObject - **DECLARES_METHOD** -> arena_component_system.arena_sync_object.ArenaSyncObject.addCallback (Runtime class dictionary)
- arena_component_system.arena_sync_object.AttributeDict - **INHERITS** -> __builtin__.dict (Runtime class __bases__)