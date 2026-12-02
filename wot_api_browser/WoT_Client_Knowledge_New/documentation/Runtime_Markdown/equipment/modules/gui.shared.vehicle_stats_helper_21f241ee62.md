# gui.shared.vehicle_stats_helper

- **Source:** REPL
- **Source Status:** CONFIRMED
- **Topic:** Equipment and Consumables
- **Identifier:** REPL://module/gui.shared.vehicle_stats_helper
- **Objects:** 11
- **Updated:** 2026-12-02 11:17:35

## Objects

### gui.shared.vehicle_stats_helper

- Type: module
- Evidence Levels: CONFIRMED

**Representation:**

scripts/client/gui/shared/vehicle_stats_helper.pyc

**Attributes and Metadata (JSON):**

{
  "attribute_count": 12, 
  "attribute_names": [
    "DEFAULT_VEHICLE_STATS", 
    "IItemsCache", 
    "absolute_import", 
    "dependency", 
    "getStatTrackersVehicleStats", 
    "typing"
  ]
}

**Additional Topics:** User Interface, Vehicles

### gui.shared.vehicle_stats_helper.DEFAULT_VEHICLE_STATS

- Type: constant
- Evidence Levels: CONFIRMED

**Representation:**

0

**Attributes and Metadata (JSON):**

{
  "value_type": "__builtin__.int"
}

**Additional Topics:** User Interface, Vehicles

### gui.shared.vehicle_stats_helper.IItemsCache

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

**Additional Topics:** User Interface, Vehicles

### gui.shared.vehicle_stats_helper.IItemsCache.compatVehiclesCache

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.shared.vehicle_stats_helper.IItemsCache"
}

**Additional Topics:** User Interface, Vehicles

### gui.shared.vehicle_stats_helper.IItemsCache.fini

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.shared.vehicle_stats_helper.IItemsCache"
}

**Additional Topics:** User Interface, Vehicles

### gui.shared.vehicle_stats_helper.IItemsCache.init

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.shared.vehicle_stats_helper.IItemsCache"
}

**Additional Topics:** User Interface, Vehicles

### gui.shared.vehicle_stats_helper.IItemsCache.items

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.shared.vehicle_stats_helper.IItemsCache"
}

**Additional Topics:** User Interface, Vehicles

### gui.shared.vehicle_stats_helper.IItemsCache.onDisconnected

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.shared.vehicle_stats_helper.IItemsCache"
}

**Additional Topics:** User Interface, Vehicles

### gui.shared.vehicle_stats_helper.IItemsCache.update

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.shared.vehicle_stats_helper.IItemsCache"
}

**Additional Topics:** User Interface, Vehicles

### gui.shared.vehicle_stats_helper.IItemsCache.waitForSync

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.shared.vehicle_stats_helper.IItemsCache"
}

**Additional Topics:** Client-Server Communication, User Interface, Vehicles

### gui.shared.vehicle_stats_helper.getStatTrackersVehicleStats

- Type: function
- Evidence Levels: CONFIRMED
- Signature: (*args, **kwargs)

**Attributes and Metadata (JSON):**

{
  "callable": true
}

**Additional Topics:** User Interface, Vehicles, Vehicle Physics and Movement

## Relationships

- gui.shared.vehicle_stats_helper - **IMPORTS** -> helpers.dependency (Runtime module namespace reference)
- gui.shared.vehicle_stats_helper.IItemsCache - **INHERITS** -> skeletons.gui.shared.utils.requesters.IRequester (Runtime class __bases__)
- gui.shared.vehicle_stats_helper.IItemsCache - **DECLARES_PROPERTY** -> gui.shared.vehicle_stats_helper.IItemsCache.waitForSync (Runtime property descriptor)
- gui.shared.vehicle_stats_helper.IItemsCache - **DECLARES_PROPERTY** -> gui.shared.vehicle_stats_helper.IItemsCache.items (Runtime property descriptor)
- gui.shared.vehicle_stats_helper.IItemsCache - **DECLARES_PROPERTY** -> gui.shared.vehicle_stats_helper.IItemsCache.compatVehiclesCache (Runtime property descriptor)
- gui.shared.vehicle_stats_helper.IItemsCache - **DECLARES_METHOD** -> gui.shared.vehicle_stats_helper.IItemsCache.update (Runtime class dictionary)
- gui.shared.vehicle_stats_helper.IItemsCache - **DECLARES_METHOD** -> gui.shared.vehicle_stats_helper.IItemsCache.fini (Runtime class dictionary)
- gui.shared.vehicle_stats_helper.IItemsCache - **DECLARES_METHOD** -> gui.shared.vehicle_stats_helper.IItemsCache.init (Runtime class dictionary)
- gui.shared.vehicle_stats_helper.IItemsCache - **DECLARES_METHOD** -> gui.shared.vehicle_stats_helper.IItemsCache.onDisconnected (Runtime class dictionary)
- gui.shared.vehicle_stats_helper - **IMPORTS** -> typing (Runtime module namespace reference)