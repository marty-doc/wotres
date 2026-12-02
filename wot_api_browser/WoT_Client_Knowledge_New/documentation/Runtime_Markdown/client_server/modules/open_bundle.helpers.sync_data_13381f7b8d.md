# open_bundle.helpers.sync_data

- **Source:** REPL
- **Source Status:** CONFIRMED
- **Topic:** Client-Server Communication
- **Identifier:** REPL://module/open_bundle.helpers.sync_data
- **Objects:** 7
- **Updated:** 2026-12-02 11:22:22

## Objects

### open_bundle.helpers.sync_data

- Type: module
- Evidence Levels: CONFIRMED

**Representation:**

open_bundle/scripts/client/open_bundle/helpers/sync_data.pyc

**Attributes and Metadata (JSON):**

{
  "attribute_count": 12, 
  "attribute_names": [
    "AccountSyncData", 
    "OPEN_BUNDLE_PDATA_KEY", 
    "OpenBundleSyncData", 
    "absolute_import", 
    "synchronizeDicts", 
    "typing"
  ]
}

**Additional Topics:** Equipment and Consumables, Store and Purchases

### open_bundle.helpers.sync_data.OPEN_BUNDLE_PDATA_KEY

- Type: constant
- Evidence Levels: CONFIRMED

**Representation:**

openBundle

**Attributes and Metadata (JSON):**

{
  "value_type": "__builtin__.str"
}

**Additional Topics:** Equipment and Consumables, Store and Purchases

### open_bundle.helpers.sync_data.OpenBundleSyncData

- Type: class
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "attribute_count": 8, 
  "attribute_names": [
    "clear", 
    "getTrackedByNameSections", 
    "update"
  ], 
  "bases": [
    "__builtin__.object"
  ]
}

**Additional Topics:** Equipment and Consumables, Store and Purchases

### open_bundle.helpers.sync_data.OpenBundleSyncData.clear

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "open_bundle.helpers.sync_data.OpenBundleSyncData"
}

**Additional Topics:** Equipment and Consumables, Store and Purchases

### open_bundle.helpers.sync_data.OpenBundleSyncData.getTrackedByNameSections

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, bundleID)

**Attributes and Metadata (JSON):**

{
  "owner_class": "open_bundle.helpers.sync_data.OpenBundleSyncData"
}

**Additional Topics:** Equipment and Consumables, Resources and Configuration, Store and Purchases, Vehicle Physics and Movement

### open_bundle.helpers.sync_data.OpenBundleSyncData.update

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, clientDiff)

**Attributes and Metadata (JSON):**

{
  "owner_class": "open_bundle.helpers.sync_data.OpenBundleSyncData"
}

**Additional Topics:** Equipment and Consumables, Store and Purchases

### open_bundle.helpers.sync_data.synchronizeDicts

- Type: function
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "callable": true
}

**Additional Topics:** Equipment and Consumables, Store and Purchases

## Relationships

- open_bundle.helpers.sync_data.OpenBundleSyncData - **INHERITS** -> __builtin__.object (Runtime class __bases__)
- open_bundle.helpers.sync_data.OpenBundleSyncData - **DECLARES_METHOD** -> open_bundle.helpers.sync_data.OpenBundleSyncData.clear (Runtime class dictionary)
- open_bundle.helpers.sync_data.OpenBundleSyncData - **DECLARES_METHOD** -> open_bundle.helpers.sync_data.OpenBundleSyncData.getTrackedByNameSections (Runtime class dictionary)
- open_bundle.helpers.sync_data.OpenBundleSyncData - **DECLARES_METHOD** -> open_bundle.helpers.sync_data.OpenBundleSyncData.update (Runtime class dictionary)
- open_bundle.helpers.sync_data - **IMPORTS** -> typing (Runtime module namespace reference)
- open_bundle.helpers.sync_data - **IMPORTS** -> account_helpers.AccountSyncData (Runtime module namespace reference)