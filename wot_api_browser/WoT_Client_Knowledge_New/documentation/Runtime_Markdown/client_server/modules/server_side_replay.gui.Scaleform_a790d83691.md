# server_side_replay.gui.Scaleform

- **Source:** REPL
- **Source Status:** CONFIRMED
- **Topic:** Client-Server Communication
- **Identifier:** REPL://module/server_side_replay.gui.Scaleform
- **Objects:** 13
- **Updated:** 2026-12-02 11:22:43

## Objects

### server_side_replay.gui.Scaleform

- Type: module
- Evidence Levels: CONFIRMED

**Representation:**

server_side_replay/scripts/client/server_side_replay/gui/Scaleform/__init__.pyc

**Attributes and Metadata (JSON):**

{
  "attribute_count": 14, 
  "attribute_names": [
    "IItemsCache", 
    "absolute_import", 
    "dependency", 
    "isSsrPlayEnabled", 
    "registerMainMenuEntries", 
    "registerMenuItems", 
    "showReplays"
  ]
}

**Additional Topics:** User Interface, Equipment and Consumables, Replays and Battle Recording

### server_side_replay.gui.Scaleform.IItemsCache

- Type: class
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "attribute_count": 12, 
  "attribute_names": [
    "compatVehiclesCache", 
    "fini", 
    "init", 
    "items", 
    "onDisconnected", 
    "onPMSyncCompleted", 
    "onSyncCompleted", 
    "onSyncStarted", 
    "update", 
    "waitForSync"
  ], 
  "bases": [
    "skeletons.gui.shared.utils.requesters.IRequester"
  ]
}

**Additional Topics:** User Interface, Equipment and Consumables, Replays and Battle Recording

### server_side_replay.gui.Scaleform.IItemsCache.compatVehiclesCache

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "server_side_replay.gui.Scaleform.IItemsCache"
}

**Additional Topics:** User Interface, Equipment and Consumables, Replays and Battle Recording, Vehicles

### server_side_replay.gui.Scaleform.IItemsCache.fini

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "server_side_replay.gui.Scaleform.IItemsCache"
}

**Additional Topics:** User Interface, Equipment and Consumables, Replays and Battle Recording

### server_side_replay.gui.Scaleform.IItemsCache.init

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "server_side_replay.gui.Scaleform.IItemsCache"
}

**Additional Topics:** User Interface, Equipment and Consumables, Replays and Battle Recording

### server_side_replay.gui.Scaleform.IItemsCache.items

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "server_side_replay.gui.Scaleform.IItemsCache"
}

**Additional Topics:** User Interface, Equipment and Consumables, Replays and Battle Recording

### server_side_replay.gui.Scaleform.IItemsCache.onDisconnected

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "server_side_replay.gui.Scaleform.IItemsCache"
}

**Additional Topics:** User Interface, Equipment and Consumables, Replays and Battle Recording

### server_side_replay.gui.Scaleform.IItemsCache.update

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "server_side_replay.gui.Scaleform.IItemsCache"
}

**Additional Topics:** User Interface, Equipment and Consumables, Replays and Battle Recording

### server_side_replay.gui.Scaleform.IItemsCache.waitForSync

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "server_side_replay.gui.Scaleform.IItemsCache"
}

**Additional Topics:** User Interface, Equipment and Consumables, Replays and Battle Recording

### server_side_replay.gui.Scaleform.isSsrPlayEnabled

- Type: function
- Evidence Levels: CONFIRMED
- Signature: (*args, **kwargs)

**Attributes and Metadata (JSON):**

{
  "callable": true
}

**Additional Topics:** User Interface, Equipment and Consumables, Replays and Battle Recording

### server_side_replay.gui.Scaleform.registerMainMenuEntries

- Type: function
- Evidence Levels: CONFIRMED
- Signature: ()

**Attributes and Metadata (JSON):**

{
  "callable": true
}

**Additional Topics:** User Interface, Equipment and Consumables, Replays and Battle Recording

### server_side_replay.gui.Scaleform.registerMenuItems

- Type: function
- Evidence Levels: CONFIRMED
- Signature: (hangarMode, menuItems)

**Attributes and Metadata (JSON):**

{
  "callable": true
}

**Additional Topics:** User Interface, Equipment and Consumables, Replays and Battle Recording

### server_side_replay.gui.Scaleform.showReplays

- Type: function
- Evidence Levels: CONFIRMED
- Signature: (location=)

**Attributes and Metadata (JSON):**

{
  "callable": true
}

**Additional Topics:** User Interface, Equipment and Consumables, Replays and Battle Recording

## Relationships

- server_side_replay.gui.Scaleform - **IMPORTS** -> helpers.dependency (Runtime module namespace reference)
- server_side_replay.gui.Scaleform.IItemsCache - **INHERITS** -> skeletons.gui.shared.utils.requesters.IRequester (Runtime class __bases__)
- server_side_replay.gui.Scaleform.IItemsCache - **DECLARES_PROPERTY** -> server_side_replay.gui.Scaleform.IItemsCache.waitForSync (Runtime property descriptor)
- server_side_replay.gui.Scaleform.IItemsCache - **DECLARES_PROPERTY** -> server_side_replay.gui.Scaleform.IItemsCache.items (Runtime property descriptor)
- server_side_replay.gui.Scaleform.IItemsCache - **DECLARES_PROPERTY** -> server_side_replay.gui.Scaleform.IItemsCache.compatVehiclesCache (Runtime property descriptor)
- server_side_replay.gui.Scaleform.IItemsCache - **DECLARES_METHOD** -> server_side_replay.gui.Scaleform.IItemsCache.update (Runtime class dictionary)
- server_side_replay.gui.Scaleform.IItemsCache - **DECLARES_METHOD** -> server_side_replay.gui.Scaleform.IItemsCache.fini (Runtime class dictionary)
- server_side_replay.gui.Scaleform.IItemsCache - **DECLARES_METHOD** -> server_side_replay.gui.Scaleform.IItemsCache.init (Runtime class dictionary)
- server_side_replay.gui.Scaleform.IItemsCache - **DECLARES_METHOD** -> server_side_replay.gui.Scaleform.IItemsCache.onDisconnected (Runtime class dictionary)