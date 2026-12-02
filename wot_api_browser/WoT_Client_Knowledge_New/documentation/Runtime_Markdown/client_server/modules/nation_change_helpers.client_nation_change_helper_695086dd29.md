# nation_change_helpers.client_nation_change_helper

- **Source:** REPL
- **Source Status:** CONFIRMED
- **Topic:** Client-Server Communication
- **Identifier:** REPL://module/nation_change_helpers.client_nation_change_helper
- **Objects:** 16
- **Updated:** 2026-12-02 11:22:05

## Objects

### nation_change_helpers.client_nation_change_helper

- Type: module
- Evidence Levels: CONFIRMED

**Representation:**

scripts/client/nation_change_helpers/client_nation_change_helper.pyc

**Attributes and Metadata (JSON):**

{
  "attribute_count": 18, 
  "attribute_names": [
    "IItemsCache", 
    "R", 
    "_getItem", 
    "absolute_import", 
    "backport", 
    "dependency", 
    "getChangeNationTooltip", 
    "getValidVehicleCDForNationChange", 
    "isMainInNationGroup", 
    "iterVehTypeCDsInNationGroup", 
    "makeTooltip", 
    "typing"
  ]
}

**Additional Topics:** Equipment and Consumables

### nation_change_helpers.client_nation_change_helper.IItemsCache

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

**Additional Topics:** Equipment and Consumables

### nation_change_helpers.client_nation_change_helper.IItemsCache.compatVehiclesCache

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "nation_change_helpers.client_nation_change_helper.IItemsCache"
}

**Additional Topics:** Equipment and Consumables, Vehicles

### nation_change_helpers.client_nation_change_helper.IItemsCache.fini

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "nation_change_helpers.client_nation_change_helper.IItemsCache"
}

**Additional Topics:** Equipment and Consumables

### nation_change_helpers.client_nation_change_helper.IItemsCache.init

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "nation_change_helpers.client_nation_change_helper.IItemsCache"
}

**Additional Topics:** Equipment and Consumables

### nation_change_helpers.client_nation_change_helper.IItemsCache.items

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "nation_change_helpers.client_nation_change_helper.IItemsCache"
}

**Additional Topics:** Equipment and Consumables

### nation_change_helpers.client_nation_change_helper.IItemsCache.onDisconnected

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "nation_change_helpers.client_nation_change_helper.IItemsCache"
}

**Additional Topics:** Equipment and Consumables

### nation_change_helpers.client_nation_change_helper.IItemsCache.update

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "nation_change_helpers.client_nation_change_helper.IItemsCache"
}

**Additional Topics:** Equipment and Consumables

### nation_change_helpers.client_nation_change_helper.IItemsCache.waitForSync

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "nation_change_helpers.client_nation_change_helper.IItemsCache"
}

**Additional Topics:** Equipment and Consumables

### nation_change_helpers.client_nation_change_helper.R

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

**Additional Topics:** XML and Game Configuration, Equipment and Consumables, Resources and Configuration

### nation_change_helpers.client_nation_change_helper._getItem

- Type: function
- Evidence Levels: CONFIRMED
- Signature: (*args, **kwargs)

**Attributes and Metadata (JSON):**

{
  "callable": true
}

**Additional Topics:** Equipment and Consumables

### nation_change_helpers.client_nation_change_helper.getChangeNationTooltip

- Type: function
- Evidence Levels: CONFIRMED
- Signature: (vehicle)

**Attributes and Metadata (JSON):**

{
  "callable": true
}

**Additional Topics:** Equipment and Consumables

### nation_change_helpers.client_nation_change_helper.getValidVehicleCDForNationChange

- Type: function
- Evidence Levels: CONFIRMED
- Signature: (vehCompDescr)

**Attributes and Metadata (JSON):**

{
  "callable": true
}

**Additional Topics:** Equipment and Consumables, Vehicles

### nation_change_helpers.client_nation_change_helper.isMainInNationGroup

- Type: function
- Evidence Levels: CONFIRMED
- Signature: (vehCompDescr)

**Attributes and Metadata (JSON):**

{
  "callable": true
}

**Additional Topics:** Equipment and Consumables

### nation_change_helpers.client_nation_change_helper.iterVehTypeCDsInNationGroup

- Type: function
- Evidence Levels: CONFIRMED
- Signature: (requestVehTypeCD)

**Attributes and Metadata (JSON):**

{
  "callable": true
}

**Additional Topics:** Equipment and Consumables

### nation_change_helpers.client_nation_change_helper.makeTooltip

- Type: function
- Evidence Levels: CONFIRMED
- Signature: (header=, body=, note=, attention=)

**Attributes and Metadata (JSON):**

{
  "callable": true
}

**Additional Topics:** Equipment and Consumables

## Relationships

- nation_change_helpers.client_nation_change_helper - **IMPORTS** -> helpers.dependency (Runtime module namespace reference)
- nation_change_helpers.client_nation_change_helper - **IMPORTS** -> gui.impl.backport (Runtime module namespace reference)
- nation_change_helpers.client_nation_change_helper - **IMPORTS** -> typing (Runtime module namespace reference)
- nation_change_helpers.client_nation_change_helper.IItemsCache - **INHERITS** -> skeletons.gui.shared.utils.requesters.IRequester (Runtime class __bases__)
- nation_change_helpers.client_nation_change_helper.IItemsCache - **DECLARES_PROPERTY** -> nation_change_helpers.client_nation_change_helper.IItemsCache.waitForSync (Runtime property descriptor)
- nation_change_helpers.client_nation_change_helper.IItemsCache - **DECLARES_PROPERTY** -> nation_change_helpers.client_nation_change_helper.IItemsCache.items (Runtime property descriptor)
- nation_change_helpers.client_nation_change_helper.IItemsCache - **DECLARES_PROPERTY** -> nation_change_helpers.client_nation_change_helper.IItemsCache.compatVehiclesCache (Runtime property descriptor)
- nation_change_helpers.client_nation_change_helper.IItemsCache - **DECLARES_METHOD** -> nation_change_helpers.client_nation_change_helper.IItemsCache.update (Runtime class dictionary)
- nation_change_helpers.client_nation_change_helper.IItemsCache - **DECLARES_METHOD** -> nation_change_helpers.client_nation_change_helper.IItemsCache.fini (Runtime class dictionary)
- nation_change_helpers.client_nation_change_helper.IItemsCache - **DECLARES_METHOD** -> nation_change_helpers.client_nation_change_helper.IItemsCache.init (Runtime class dictionary)
- nation_change_helpers.client_nation_change_helper.IItemsCache - **DECLARES_METHOD** -> nation_change_helpers.client_nation_change_helper.IItemsCache.onDisconnected (Runtime class dictionary)