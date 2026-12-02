# resource_well.gui.feature.resource_well_sync_data

- **Source:** REPL
- **Source Status:** CONFIRMED
- **Topic:** Client-Server Communication
- **Identifier:** REPL://module/resource_well.gui.feature.resource_well_sync_data
- **Objects:** 14
- **Updated:** 2026-12-02 11:22:35

## Objects

### resource_well.gui.feature.resource_well_sync_data

- Type: module
- Evidence Levels: CONFIRMED

**Representation:**

resource_well/scripts/client/resource_well/gui/feature/resource_well_sync_data.pyc

**Attributes and Metadata (JSON):**

{
  "attribute_count": 12, 
  "attribute_names": [
    "AccountSyncData", 
    "Dict", 
    "RESOURCE_WELL_PDATA_KEY", 
    "ResourceWellSyncData", 
    "absolute_import", 
    "synchronizeDicts"
  ]
}

**Additional Topics:** Equipment and Consumables, User Interface, Resources and Configuration

### resource_well.gui.feature.resource_well_sync_data.Dict

- Type: class
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "attribute_count": 20, 
  "attribute_names": [
    "_abc_cache", 
    "_abc_generic_negative_cache", 
    "_abc_generic_negative_cache_version", 
    "_abc_registry", 
    "_gorg"
  ], 
  "bases": [
    "__builtin__.dict", 
    "typing.MutableMapping"
  ]
}

**Additional Topics:** Equipment and Consumables, User Interface, Resources and Configuration

### resource_well.gui.feature.resource_well_sync_data.Dict._gorg

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "resource_well.gui.feature.resource_well_sync_data.Dict"
}

**Additional Topics:** Equipment and Consumables, User Interface, Resources and Configuration

### resource_well.gui.feature.resource_well_sync_data.RESOURCE_WELL_PDATA_KEY

- Type: constant
- Evidence Levels: CONFIRMED

**Representation:**

resourceWell

**Attributes and Metadata (JSON):**

{
  "value_type": "__builtin__.str"
}

**Additional Topics:** Equipment and Consumables, User Interface, Resources and Configuration

### resource_well.gui.feature.resource_well_sync_data.ResourceWellSyncData

- Type: class
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "attribute_count": 13, 
  "attribute_names": [
    "clear", 
    "getBalance", 
    "getCurrentPoints", 
    "getCurrentRewardID", 
    "getInitialNumberAmounts", 
    "getReward", 
    "getSeason", 
    "update"
  ], 
  "bases": [
    "__builtin__.object"
  ]
}

**Additional Topics:** Equipment and Consumables, User Interface, Resources and Configuration

### resource_well.gui.feature.resource_well_sync_data.ResourceWellSyncData.clear

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "resource_well.gui.feature.resource_well_sync_data.ResourceWellSyncData"
}

**Additional Topics:** Equipment and Consumables, User Interface, Resources and Configuration

### resource_well.gui.feature.resource_well_sync_data.ResourceWellSyncData.getBalance

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "resource_well.gui.feature.resource_well_sync_data.ResourceWellSyncData"
}

**Additional Topics:** Equipment and Consumables, User Interface, Resources and Configuration

### resource_well.gui.feature.resource_well_sync_data.ResourceWellSyncData.getCurrentPoints

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "resource_well.gui.feature.resource_well_sync_data.ResourceWellSyncData"
}

**Additional Topics:** Equipment and Consumables, User Interface, Resources and Configuration

### resource_well.gui.feature.resource_well_sync_data.ResourceWellSyncData.getCurrentRewardID

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "resource_well.gui.feature.resource_well_sync_data.ResourceWellSyncData"
}

**Additional Topics:** Equipment and Consumables, User Interface, Progression and Economy, Resources and Configuration

### resource_well.gui.feature.resource_well_sync_data.ResourceWellSyncData.getInitialNumberAmounts

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "resource_well.gui.feature.resource_well_sync_data.ResourceWellSyncData"
}

**Additional Topics:** Equipment and Consumables, User Interface, Resources and Configuration

### resource_well.gui.feature.resource_well_sync_data.ResourceWellSyncData.getReward

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "resource_well.gui.feature.resource_well_sync_data.ResourceWellSyncData"
}

**Additional Topics:** Equipment and Consumables, User Interface, Progression and Economy, Resources and Configuration

### resource_well.gui.feature.resource_well_sync_data.ResourceWellSyncData.getSeason

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "resource_well.gui.feature.resource_well_sync_data.ResourceWellSyncData"
}

**Additional Topics:** Equipment and Consumables, User Interface, Resources and Configuration

### resource_well.gui.feature.resource_well_sync_data.ResourceWellSyncData.update

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, clientDiff)

**Attributes and Metadata (JSON):**

{
  "owner_class": "resource_well.gui.feature.resource_well_sync_data.ResourceWellSyncData"
}

**Additional Topics:** Equipment and Consumables, User Interface, Resources and Configuration

### resource_well.gui.feature.resource_well_sync_data.synchronizeDicts

- Type: function
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "callable": true
}

**Additional Topics:** Equipment and Consumables, User Interface, Resources and Configuration

## Relationships

- resource_well.gui.feature.resource_well_sync_data.Dict - **INHERITS** -> __builtin__.dict (Runtime class __bases__)
- resource_well.gui.feature.resource_well_sync_data.Dict - **INHERITS** -> typing.MutableMapping (Runtime class __bases__)
- resource_well.gui.feature.resource_well_sync_data.Dict - **DECLARES_METHOD** -> resource_well.gui.feature.resource_well_sync_data.Dict._gorg (Runtime class dictionary)
- resource_well.gui.feature.resource_well_sync_data.ResourceWellSyncData - **INHERITS** -> __builtin__.object (Runtime class __bases__)
- resource_well.gui.feature.resource_well_sync_data.ResourceWellSyncData - **DECLARES_METHOD** -> resource_well.gui.feature.resource_well_sync_data.ResourceWellSyncData.getReward (Runtime class dictionary)
- resource_well.gui.feature.resource_well_sync_data.ResourceWellSyncData - **DECLARES_METHOD** -> resource_well.gui.feature.resource_well_sync_data.ResourceWellSyncData.getSeason (Runtime class dictionary)
- resource_well.gui.feature.resource_well_sync_data.ResourceWellSyncData - **DECLARES_METHOD** -> resource_well.gui.feature.resource_well_sync_data.ResourceWellSyncData.getCurrentPoints (Runtime class dictionary)
- resource_well.gui.feature.resource_well_sync_data.ResourceWellSyncData - **DECLARES_METHOD** -> resource_well.gui.feature.resource_well_sync_data.ResourceWellSyncData.getInitialNumberAmounts (Runtime class dictionary)
- resource_well.gui.feature.resource_well_sync_data.ResourceWellSyncData - **DECLARES_METHOD** -> resource_well.gui.feature.resource_well_sync_data.ResourceWellSyncData.clear (Runtime class dictionary)
- resource_well.gui.feature.resource_well_sync_data.ResourceWellSyncData - **DECLARES_METHOD** -> resource_well.gui.feature.resource_well_sync_data.ResourceWellSyncData.getCurrentRewardID (Runtime class dictionary)
- resource_well.gui.feature.resource_well_sync_data.ResourceWellSyncData - **DECLARES_METHOD** -> resource_well.gui.feature.resource_well_sync_data.ResourceWellSyncData.update (Runtime class dictionary)
- resource_well.gui.feature.resource_well_sync_data.ResourceWellSyncData - **DECLARES_METHOD** -> resource_well.gui.feature.resource_well_sync_data.ResourceWellSyncData.getBalance (Runtime class dictionary)
- resource_well.gui.feature.resource_well_sync_data - **IMPORTS** -> account_helpers.AccountSyncData (Runtime module namespace reference)