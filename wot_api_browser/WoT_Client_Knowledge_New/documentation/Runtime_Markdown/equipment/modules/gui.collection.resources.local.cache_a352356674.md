# gui.collection.resources.local.cache

- **Source:** REPL
- **Source Status:** CONFIRMED
- **Topic:** Equipment and Consumables
- **Identifier:** REPL://module/gui.collection.resources.local.cache
- **Objects:** 9
- **Updated:** 2026-12-02 11:04:54

## Objects

### gui.collection.resources.local.cache

- Type: module
- Evidence Levels: CONFIRMED

**Representation:**

scripts/client/gui/collection/resources/local/cache.pyc

**Attributes and Metadata (JSON):**

{
  "attribute_count": 12, 
  "attribute_names": [
    "CollectionsLocalCacheMgr", 
    "R", 
    "_logger", 
    "backport", 
    "loggers", 
    "typing"
  ]
}

**Additional Topics:** Resources and Configuration, User Interface

### gui.collection.resources.local.cache.CollectionsLocalCacheMgr

- Type: class
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "attribute_count": 9, 
  "attribute_names": [
    "_CollectionsLocalCacheMgr__IMG", 
    "_CollectionsLocalCacheMgr__packImages", 
    "getImagesPaths", 
    "startSync", 
    "stopSync"
  ], 
  "bases": [
    "__builtin__.object"
  ]
}

**Additional Topics:** Resources and Configuration, User Interface

### gui.collection.resources.local.cache.CollectionsLocalCacheMgr._CollectionsLocalCacheMgr__IMG

- Type: method
- Evidence Levels: CONFIRMED

**Documentation:**

Accessor for a node in the WULF resource tree (the 'R' object).
Attribute access (R.images.foo) walks the tree; each attribute returns
another ResAccessor for the child node. Mirrors the Gameface-side DynAccessor.

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.collection.resources.local.cache.CollectionsLocalCacheMgr"
}

**Additional Topics:** Resources and Configuration, XML and Game Configuration, User Interface

### gui.collection.resources.local.cache.CollectionsLocalCacheMgr._CollectionsLocalCacheMgr__packImages

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, imagesIDs)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.collection.resources.local.cache.CollectionsLocalCacheMgr"
}

**Additional Topics:** Resources and Configuration, User Interface

### gui.collection.resources.local.cache.CollectionsLocalCacheMgr.getImagesPaths

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.collection.resources.local.cache.CollectionsLocalCacheMgr"
}

**Additional Topics:** Resources and Configuration, File System and Packages, User Interface

### gui.collection.resources.local.cache.CollectionsLocalCacheMgr.startSync

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, *args, **kwargs)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.collection.resources.local.cache.CollectionsLocalCacheMgr"
}

**Additional Topics:** Resources and Configuration, Client-Server Communication, User Interface

### gui.collection.resources.local.cache.CollectionsLocalCacheMgr.stopSync

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, *args, **kwargs)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.collection.resources.local.cache.CollectionsLocalCacheMgr"
}

**Additional Topics:** Resources and Configuration, Client-Server Communication, User Interface

### gui.collection.resources.local.cache.R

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

**Additional Topics:** Resources and Configuration, XML and Game Configuration, User Interface

### gui.collection.resources.local.cache._logger

- Type: runtime_instance
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "attribute_count": 8, 
  "attribute_names": [
    {
      "name": "disabled", 
      "type": "__builtin__.int"
    }, 
    {
      "name": "manager", 
      "type": "logging.Manager"
    }, 
    {
      "name": "propagate", 
      "type": "__builtin__.int"
    }, 
    {
      "name": "name", 
      "type": "__builtin__.str"
    }, 
    {
      "name": "filters", 
      "type": "__builtin__.list"
    }, 
    {
      "name": "handlers", 
      "type": "__builtin__.list"
    }, 
    {
      "name": "parent", 
      "type": "logging.RootLogger"
    }, 
    {
      "name": "level", 
      "type": "__builtin__.int"
    }
  ], 
  "class": "BWLogging.BWLogger"
}

**Additional Topics:** Resources and Configuration, User Interface, Logging and Diagnostics

## Relationships

- gui.collection.resources.local.cache - **IMPORTS** -> gui.collection.loggers (Runtime module namespace reference)
- gui.collection.resources.local.cache - **EXPOSES_RUNTIME_INSTANCE** -> BWLogging.BWLogger (Instance found in module global namespace)
- gui.collection.resources.local.cache - **IMPORTS** -> gui.impl.backport (Runtime module namespace reference)
- gui.collection.resources.local.cache - **IMPORTS** -> typing (Runtime module namespace reference)
- gui.collection.resources.local.cache.CollectionsLocalCacheMgr - **INHERITS** -> __builtin__.object (Runtime class __bases__)
- gui.collection.resources.local.cache.CollectionsLocalCacheMgr - **DECLARES_METHOD** -> gui.collection.resources.local.cache.CollectionsLocalCacheMgr.getImagesPaths (Runtime class dictionary)
- gui.collection.resources.local.cache.CollectionsLocalCacheMgr - **DECLARES_METHOD** -> gui.collection.resources.local.cache.CollectionsLocalCacheMgr._CollectionsLocalCacheMgr__IMG (Runtime class dictionary)
- gui.collection.resources.local.cache.CollectionsLocalCacheMgr - **DECLARES_METHOD** -> gui.collection.resources.local.cache.CollectionsLocalCacheMgr.stopSync (Runtime class dictionary)
- gui.collection.resources.local.cache.CollectionsLocalCacheMgr - **DECLARES_METHOD** -> gui.collection.resources.local.cache.CollectionsLocalCacheMgr.startSync (Runtime class dictionary)
- gui.collection.resources.local.cache.CollectionsLocalCacheMgr - **DECLARES_METHOD** -> gui.collection.resources.local.cache.CollectionsLocalCacheMgr._CollectionsLocalCacheMgr__packImages (Runtime class dictionary)