# gui.shared.gui_items.dossier.achievements.abstract.mixins.HasVehicleList

- **Source:** REPL
- **Source Status:** CONFIRMED
- **Topic:** Equipment and Consumables
- **Identifier:** REPL://module/gui.shared.gui_items.dossier.achievements.abstract.mixins.HasVehicleList
- **Objects:** 18
- **Updated:** 2026-12-02 11:16:38

## Objects

### gui.shared.gui_items.dossier.achievements.abstract.mixins.HasVehicleList

- Type: module
- Evidence Levels: CONFIRMED

**Representation:**

scripts/client/gui/shared/gui_items/dossier/achievements/abstract/mixins/HasVehicleList.pyc

**Attributes and Metadata (JSON):**

{
  "attribute_count": 12, 
  "attribute_names": [
    "HasVehiclesList", 
    "IItemsCache", 
    "absolute_import", 
    "dependency", 
    "namedtuple", 
    "nationSortKeyByIndex"
  ]
}

**Additional Topics:** User Interface, Progression and Economy, Vehicles

### gui.shared.gui_items.dossier.achievements.abstract.mixins.HasVehicleList.HasVehiclesList

- Type: class
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "attribute_count": 12, 
  "attribute_names": [
    "VehicleData", 
    "_LIST_NAME", 
    "_getVehiclesDescrsList", 
    "_sortKey", 
    "getVehiclesData", 
    "getVehiclesListTitle", 
    "hasVehiclesList", 
    "itemsCache"
  ], 
  "bases": [
    "__builtin__.object"
  ]
}

**Additional Topics:** User Interface, Progression and Economy, Vehicles

### gui.shared.gui_items.dossier.achievements.abstract.mixins.HasVehicleList.HasVehiclesList.VehicleData

- Type: method
- Evidence Levels: CONFIRMED

**Documentation:**

VehicleData(name, nation, level, type, icon, innationID)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.shared.gui_items.dossier.achievements.abstract.mixins.HasVehicleList.HasVehiclesList"
}

**Additional Topics:** User Interface, Progression and Economy, Vehicles

### gui.shared.gui_items.dossier.achievements.abstract.mixins.HasVehicleList.HasVehiclesList._getVehiclesDescrsList

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.shared.gui_items.dossier.achievements.abstract.mixins.HasVehicleList.HasVehiclesList"
}

**Additional Topics:** User Interface, Progression and Economy, Vehicles

### gui.shared.gui_items.dossier.achievements.abstract.mixins.HasVehicleList.HasVehiclesList._sortKey

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (cls, v)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.shared.gui_items.dossier.achievements.abstract.mixins.HasVehicleList.HasVehiclesList"
}

**Additional Topics:** User Interface, Progression and Economy, Vehicles

### gui.shared.gui_items.dossier.achievements.abstract.mixins.HasVehicleList.HasVehiclesList.getVehiclesData

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.shared.gui_items.dossier.achievements.abstract.mixins.HasVehicleList.HasVehiclesList"
}

**Additional Topics:** User Interface, Progression and Economy, Vehicles

### gui.shared.gui_items.dossier.achievements.abstract.mixins.HasVehicleList.HasVehiclesList.getVehiclesListTitle

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (cls)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.shared.gui_items.dossier.achievements.abstract.mixins.HasVehicleList.HasVehiclesList"
}

**Additional Topics:** User Interface, Progression and Economy, Vehicles

### gui.shared.gui_items.dossier.achievements.abstract.mixins.HasVehicleList.HasVehiclesList.hasVehiclesList

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.shared.gui_items.dossier.achievements.abstract.mixins.HasVehicleList.HasVehiclesList"
}

**Additional Topics:** User Interface, Progression and Economy, Vehicles

### gui.shared.gui_items.dossier.achievements.abstract.mixins.HasVehicleList.IItemsCache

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

**Additional Topics:** User Interface, Progression and Economy, Vehicles

### gui.shared.gui_items.dossier.achievements.abstract.mixins.HasVehicleList.IItemsCache.compatVehiclesCache

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.shared.gui_items.dossier.achievements.abstract.mixins.HasVehicleList.IItemsCache"
}

**Additional Topics:** User Interface, Progression and Economy, Vehicles

### gui.shared.gui_items.dossier.achievements.abstract.mixins.HasVehicleList.IItemsCache.fini

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.shared.gui_items.dossier.achievements.abstract.mixins.HasVehicleList.IItemsCache"
}

**Additional Topics:** User Interface, Progression and Economy, Vehicles

### gui.shared.gui_items.dossier.achievements.abstract.mixins.HasVehicleList.IItemsCache.init

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.shared.gui_items.dossier.achievements.abstract.mixins.HasVehicleList.IItemsCache"
}

**Additional Topics:** User Interface, Progression and Economy, Vehicles

### gui.shared.gui_items.dossier.achievements.abstract.mixins.HasVehicleList.IItemsCache.items

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.shared.gui_items.dossier.achievements.abstract.mixins.HasVehicleList.IItemsCache"
}

**Additional Topics:** User Interface, Progression and Economy, Vehicles

### gui.shared.gui_items.dossier.achievements.abstract.mixins.HasVehicleList.IItemsCache.onDisconnected

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.shared.gui_items.dossier.achievements.abstract.mixins.HasVehicleList.IItemsCache"
}

**Additional Topics:** User Interface, Progression and Economy, Vehicles

### gui.shared.gui_items.dossier.achievements.abstract.mixins.HasVehicleList.IItemsCache.update

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.shared.gui_items.dossier.achievements.abstract.mixins.HasVehicleList.IItemsCache"
}

**Additional Topics:** User Interface, Progression and Economy, Vehicles

### gui.shared.gui_items.dossier.achievements.abstract.mixins.HasVehicleList.IItemsCache.waitForSync

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.shared.gui_items.dossier.achievements.abstract.mixins.HasVehicleList.IItemsCache"
}

**Additional Topics:** Client-Server Communication, User Interface, Progression and Economy, Vehicles

### gui.shared.gui_items.dossier.achievements.abstract.mixins.HasVehicleList.namedtuple

- Type: function
- Evidence Levels: CONFIRMED
- Signature: (*args, **kwargs)

**Attributes and Metadata (JSON):**

{
  "callable": true
}

**Additional Topics:** User Interface, Progression and Economy, Vehicles

### gui.shared.gui_items.dossier.achievements.abstract.mixins.HasVehicleList.nationSortKeyByIndex

- Type: function
- Evidence Levels: CONFIRMED
- Signature: (index)

**Attributes and Metadata (JSON):**

{
  "callable": true
}

**Additional Topics:** User Interface, Progression and Economy, Vehicles

## Relationships

- gui.shared.gui_items.dossier.achievements.abstract.mixins.HasVehicleList.HasVehiclesList - **INHERITS** -> __builtin__.object (Runtime class __bases__)
- gui.shared.gui_items.dossier.achievements.abstract.mixins.HasVehicleList.HasVehiclesList - **DECLARES_METHOD** -> gui.shared.gui_items.dossier.achievements.abstract.mixins.HasVehicleList.HasVehiclesList.hasVehiclesList (Runtime class dictionary)
- gui.shared.gui_items.dossier.achievements.abstract.mixins.HasVehicleList.HasVehiclesList - **DECLARES_METHOD** -> gui.shared.gui_items.dossier.achievements.abstract.mixins.HasVehicleList.HasVehiclesList.VehicleData (Runtime class dictionary)
- gui.shared.gui_items.dossier.achievements.abstract.mixins.HasVehicleList.HasVehiclesList - **DECLARES_METHOD** -> gui.shared.gui_items.dossier.achievements.abstract.mixins.HasVehicleList.HasVehiclesList.getVehiclesData (Runtime class dictionary)
- gui.shared.gui_items.dossier.achievements.abstract.mixins.HasVehicleList.HasVehiclesList - **DECLARES_METHOD** -> gui.shared.gui_items.dossier.achievements.abstract.mixins.HasVehicleList.HasVehiclesList._getVehiclesDescrsList (Runtime class dictionary)
- gui.shared.gui_items.dossier.achievements.abstract.mixins.HasVehicleList.HasVehiclesList - **DECLARES_METHOD** -> gui.shared.gui_items.dossier.achievements.abstract.mixins.HasVehicleList.HasVehiclesList._sortKey (Runtime class dictionary)
- gui.shared.gui_items.dossier.achievements.abstract.mixins.HasVehicleList.HasVehiclesList - **DECLARES_METHOD** -> gui.shared.gui_items.dossier.achievements.abstract.mixins.HasVehicleList.HasVehiclesList.getVehiclesListTitle (Runtime class dictionary)
- gui.shared.gui_items.dossier.achievements.abstract.mixins.HasVehicleList.IItemsCache - **INHERITS** -> skeletons.gui.shared.utils.requesters.IRequester (Runtime class __bases__)
- gui.shared.gui_items.dossier.achievements.abstract.mixins.HasVehicleList.IItemsCache - **DECLARES_PROPERTY** -> gui.shared.gui_items.dossier.achievements.abstract.mixins.HasVehicleList.IItemsCache.waitForSync (Runtime property descriptor)
- gui.shared.gui_items.dossier.achievements.abstract.mixins.HasVehicleList.IItemsCache - **DECLARES_PROPERTY** -> gui.shared.gui_items.dossier.achievements.abstract.mixins.HasVehicleList.IItemsCache.items (Runtime property descriptor)
- gui.shared.gui_items.dossier.achievements.abstract.mixins.HasVehicleList.IItemsCache - **DECLARES_PROPERTY** -> gui.shared.gui_items.dossier.achievements.abstract.mixins.HasVehicleList.IItemsCache.compatVehiclesCache (Runtime property descriptor)
- gui.shared.gui_items.dossier.achievements.abstract.mixins.HasVehicleList.IItemsCache - **DECLARES_METHOD** -> gui.shared.gui_items.dossier.achievements.abstract.mixins.HasVehicleList.IItemsCache.update (Runtime class dictionary)
- gui.shared.gui_items.dossier.achievements.abstract.mixins.HasVehicleList.IItemsCache - **DECLARES_METHOD** -> gui.shared.gui_items.dossier.achievements.abstract.mixins.HasVehicleList.IItemsCache.fini (Runtime class dictionary)
- gui.shared.gui_items.dossier.achievements.abstract.mixins.HasVehicleList.IItemsCache - **DECLARES_METHOD** -> gui.shared.gui_items.dossier.achievements.abstract.mixins.HasVehicleList.IItemsCache.init (Runtime class dictionary)
- gui.shared.gui_items.dossier.achievements.abstract.mixins.HasVehicleList.IItemsCache - **DECLARES_METHOD** -> gui.shared.gui_items.dossier.achievements.abstract.mixins.HasVehicleList.IItemsCache.onDisconnected (Runtime class dictionary)
- gui.shared.gui_items.dossier.achievements.abstract.mixins.HasVehicleList - **IMPORTS** -> helpers.dependency (Runtime module namespace reference)