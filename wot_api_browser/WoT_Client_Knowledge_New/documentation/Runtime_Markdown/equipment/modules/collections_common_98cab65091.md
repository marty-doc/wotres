# collections_common

- **Source:** REPL
- **Source Status:** CONFIRMED
- **Topic:** Equipment and Consumables
- **Identifier:** REPL://module/collections_common
- **Objects:** 22
- **Updated:** 2026-12-02 10:57:59

## Objects

### collections_common

- Type: module
- Evidence Levels: CONFIRMED

**Representation:**

scripts/common/collections_common.pyc

**Attributes and Metadata (JSON):**

{
  "attribute_count": 23, 
  "attribute_names": [
    "COLLECTIONS_PREFIX", 
    "COLLECTION_ITEM_TYPE_NAMES", 
    "Collection", 
    "CollectionItem", 
    "CollectionRelatedItems", 
    "CollectionsConfig", 
    "UNUSABLE_COLLECTION_ENTITIES", 
    "USABLE_COLLECTION_ENTITIES", 
    "absolute_import", 
    "deepcopy", 
    "g_collectionsRelatedItems", 
    "isCollectionsPrefix", 
    "makeCollectionItemEntitlementName", 
    "makeCollectionRewardEntitlementName", 
    "namedtuple", 
    "typing", 
    "viewitems"
  ]
}

### collections_common.COLLECTIONS_PREFIX

- Type: constant
- Evidence Levels: CONFIRMED

**Representation:**

cllc

**Attributes and Metadata (JSON):**

{
  "value_type": "__builtin__.str"
}

### collections_common.Collection

- Type: class
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "attribute_count": 7, 
  "attribute_names": [
    "_Collection__packItemConfigs", 
    "defaults", 
    "replace"
  ], 
  "bases": [
    "collections_common.Collection"
  ]
}

### collections_common.Collection._Collection__packItemConfigs

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (cls, dataToUpdate)

**Attributes and Metadata (JSON):**

{
  "owner_class": "collections_common.Collection"
}

**Additional Topics:** Resources and Configuration

### collections_common.Collection.defaults

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (cls)

**Attributes and Metadata (JSON):**

{
  "owner_class": "collections_common.Collection"
}

### collections_common.Collection.replace

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, data)

**Attributes and Metadata (JSON):**

{
  "owner_class": "collections_common.Collection"
}

### collections_common.CollectionItem

- Type: class
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "attribute_count": 5, 
  "attribute_names": [
    "defaults"
  ], 
  "bases": [
    "collections_common.CollectionItem"
  ]
}

### collections_common.CollectionItem.defaults

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (cls)

**Attributes and Metadata (JSON):**

{
  "owner_class": "collections_common.CollectionItem"
}

### collections_common.CollectionRelatedItems

- Type: class
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "attribute_count": 5, 
  "attribute_names": [
    "items", 
    "setData"
  ], 
  "bases": []
}

### collections_common.CollectionRelatedItems.items

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "collections_common.CollectionRelatedItems"
}

### collections_common.CollectionRelatedItems.setData

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, data)

**Attributes and Metadata (JSON):**

{
  "owner_class": "collections_common.CollectionRelatedItems"
}

### collections_common.CollectionsConfig

- Type: class
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "attribute_count": 9, 
  "attribute_names": [
    "_CollectionsConfig__packCollectionConfigs", 
    "_CollectionsConfig__rawData", 
    "getCollection", 
    "getRawData", 
    "replace"
  ], 
  "bases": [
    "collections_common.CollectionsConfig"
  ]
}

**Additional Topics:** Resources and Configuration

### collections_common.CollectionsConfig._CollectionsConfig__packCollectionConfigs

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (cls, dataToUpdate)

**Attributes and Metadata (JSON):**

{
  "owner_class": "collections_common.CollectionsConfig"
}

**Additional Topics:** Resources and Configuration

### collections_common.CollectionsConfig.getCollection

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, collectionId)

**Attributes and Metadata (JSON):**

{
  "owner_class": "collections_common.CollectionsConfig"
}

**Additional Topics:** Resources and Configuration

### collections_common.CollectionsConfig.getRawData

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "collections_common.CollectionsConfig"
}

**Additional Topics:** Resources and Configuration

### collections_common.CollectionsConfig.replace

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, data)

**Attributes and Metadata (JSON):**

{
  "owner_class": "collections_common.CollectionsConfig"
}

**Additional Topics:** Resources and Configuration

### collections_common.deepcopy

- Type: function
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "callable": true
}

### collections_common.isCollectionsPrefix

- Type: function
- Evidence Levels: CONFIRMED
- Signature: (itemName)

**Attributes and Metadata (JSON):**

{
  "callable": true
}

### collections_common.makeCollectionItemEntitlementName

- Type: function
- Evidence Levels: CONFIRMED
- Signature: (collectionId, itemId)

**Attributes and Metadata (JSON):**

{
  "callable": true
}

### collections_common.makeCollectionRewardEntitlementName

- Type: function
- Evidence Levels: CONFIRMED
- Signature: (collectionId, requiredCount)

**Attributes and Metadata (JSON):**

{
  "callable": true
}

**Additional Topics:** Progression and Economy

### collections_common.namedtuple

- Type: function
- Evidence Levels: CONFIRMED
- Signature: (*args, **kwargs)

**Attributes and Metadata (JSON):**

{
  "callable": true
}

### collections_common.viewitems

- Type: function
- Evidence Levels: CONFIRMED
- Signature: (obj, **kwargs)

**Attributes and Metadata (JSON):**

{
  "callable": true
}

**Additional Topics:** User Interface

## Relationships

- collections_common.Collection - **INHERITS** -> collections_common.Collection (Runtime class __bases__)
- collections_common.Collection - **DECLARES_METHOD** -> collections_common.Collection._Collection__packItemConfigs (Runtime class dictionary)
- collections_common.Collection - **DECLARES_METHOD** -> collections_common.Collection.defaults (Runtime class dictionary)
- collections_common.Collection - **DECLARES_METHOD** -> collections_common.Collection.replace (Runtime class dictionary)
- collections_common - **IMPORTS** -> typing (Runtime module namespace reference)
- collections_common.CollectionsConfig - **INHERITS** -> collections_common.CollectionsConfig (Runtime class __bases__)
- collections_common.CollectionsConfig - **DECLARES_METHOD** -> collections_common.CollectionsConfig.replace (Runtime class dictionary)
- collections_common.CollectionsConfig - **DECLARES_METHOD** -> collections_common.CollectionsConfig.getRawData (Runtime class dictionary)
- collections_common.CollectionsConfig - **DECLARES_METHOD** -> collections_common.CollectionsConfig.getCollection (Runtime class dictionary)
- collections_common.CollectionsConfig - **DECLARES_METHOD** -> collections_common.CollectionsConfig._CollectionsConfig__packCollectionConfigs (Runtime class dictionary)
- collections_common.CollectionRelatedItems - **DECLARES_PROPERTY** -> collections_common.CollectionRelatedItems.items (Runtime property descriptor)
- collections_common.CollectionRelatedItems - **DECLARES_METHOD** -> collections_common.CollectionRelatedItems.setData (Runtime class dictionary)
- collections_common.CollectionItem - **INHERITS** -> collections_common.CollectionItem (Runtime class __bases__)
- collections_common.CollectionItem - **DECLARES_METHOD** -> collections_common.CollectionItem.defaults (Runtime class dictionary)