# gui.impl.lobby.awards.items_collection_provider

- **Source:** REPL
- **Source Status:** CONFIRMED
- **Topic:** Equipment and Consumables
- **Identifier:** REPL://module/gui.impl.lobby.awards.items_collection_provider
- **Objects:** 25
- **Updated:** 2026-12-02 11:10:31

## Objects

### gui.impl.lobby.awards.items_collection_provider

- Type: module
- Evidence Levels: CONFIRMED

**Representation:**

scripts/client/gui/impl/lobby/awards/items_collection_provider.pyc

**Attributes and Metadata (JSON):**

{
  "attribute_count": 23, 
  "attribute_names": [
    "EMPTY_TUPLE", 
    "IPurchaseCache", 
    "MultipleProductAwardRewardsMainPacker", 
    "PREFETCHERS", 
    "_OrderHelper", 
    "_addCompensation", 
    "_logger", 
    "adisp_async", 
    "adisp_process", 
    "awardsFactory", 
    "deepcopy", 
    "dependency", 
    "getMultipleProductAwardsBonusPacker", 
    "logging", 
    "mergeBonuses", 
    "packProductBonusModelAndTooltipData", 
    "typing"
  ]
}

**Additional Topics:** User Interface

### gui.impl.lobby.awards.items_collection_provider.IPurchaseCache

- Type: class
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "attribute_count": 10, 
  "attribute_names": [
    "canBeRequestedFromProduct", 
    "fini", 
    "getCachedPurchase", 
    "getProductCode", 
    "init", 
    "requestPurchaseByID"
  ], 
  "bases": [
    "__builtin__.object"
  ]
}

**Additional Topics:** User Interface, Store and Purchases

### gui.impl.lobby.awards.items_collection_provider.IPurchaseCache.canBeRequestedFromProduct

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, data)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.awards.items_collection_provider.IPurchaseCache"
}

**Additional Topics:** Store and Purchases, Client-Server Communication, User Interface, Missions and Objectives

### gui.impl.lobby.awards.items_collection_provider.IPurchaseCache.fini

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.awards.items_collection_provider.IPurchaseCache"
}

**Additional Topics:** User Interface, Store and Purchases

### gui.impl.lobby.awards.items_collection_provider.IPurchaseCache.getCachedPurchase

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, pId)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.awards.items_collection_provider.IPurchaseCache"
}

**Additional Topics:** User Interface, Store and Purchases

### gui.impl.lobby.awards.items_collection_provider.IPurchaseCache.getProductCode

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, pId)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.awards.items_collection_provider.IPurchaseCache"
}

**Additional Topics:** Store and Purchases, User Interface

### gui.impl.lobby.awards.items_collection_provider.IPurchaseCache.init

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.awards.items_collection_provider.IPurchaseCache"
}

**Additional Topics:** User Interface, Store and Purchases

### gui.impl.lobby.awards.items_collection_provider.IPurchaseCache.requestPurchaseByID

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (*args, **kwargs)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.awards.items_collection_provider.IPurchaseCache"
}

**Additional Topics:** Client-Server Communication, User Interface, Missions and Objectives, Store and Purchases

### gui.impl.lobby.awards.items_collection_provider.MultipleProductAwardRewardsMainPacker

- Type: class
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "attribute_count": 8, 
  "attribute_names": [
    "_MultipleProductAwardRewardsMainPacker__extendSortedBonusList", 
    "_MultipleProductAwardRewardsMainPacker__prefetchEssentialData", 
    "_MultipleProductAwardRewardsMainPacker__purchaseCache", 
    "getWholeBonusesData"
  ], 
  "bases": [
    "__builtin__.object"
  ]
}

**Additional Topics:** User Interface, Progression and Economy, Store and Purchases

### gui.impl.lobby.awards.items_collection_provider.MultipleProductAwardRewardsMainPacker._MultipleProductAwardRewardsMainPacker__extendSortedBonusList

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, sortedBList, extraData)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.awards.items_collection_provider.MultipleProductAwardRewardsMainPacker"
}

**Additional Topics:** User Interface, Progression and Economy, Store and Purchases

### gui.impl.lobby.awards.items_collection_provider.MultipleProductAwardRewardsMainPacker._MultipleProductAwardRewardsMainPacker__prefetchEssentialData

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, bonuses, productCode)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.awards.items_collection_provider.MultipleProductAwardRewardsMainPacker"
}

**Additional Topics:** User Interface, Progression and Economy, Store and Purchases

### gui.impl.lobby.awards.items_collection_provider.MultipleProductAwardRewardsMainPacker.getWholeBonusesData

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (*args, **kwargs)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.awards.items_collection_provider.MultipleProductAwardRewardsMainPacker"
}

**Additional Topics:** User Interface, Progression and Economy, Store and Purchases

### gui.impl.lobby.awards.items_collection_provider._OrderHelper

- Type: class
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "attribute_count": 7, 
  "attribute_names": [
    "_getItemByDictKey", 
    "_getItemByID", 
    "buildSortedBonusList"
  ], 
  "bases": [
    "__builtin__.object"
  ]
}

**Additional Topics:** User Interface

### gui.impl.lobby.awards.items_collection_provider._OrderHelper._getItemByDictKey

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (cls, key, validSection)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.awards.items_collection_provider._OrderHelper"
}

**Additional Topics:** User Interface

### gui.impl.lobby.awards.items_collection_provider._OrderHelper._getItemByID

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (cls, itemID, validSection)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.awards.items_collection_provider._OrderHelper"
}

**Additional Topics:** User Interface

### gui.impl.lobby.awards.items_collection_provider._OrderHelper.buildSortedBonusList

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (cls, validData, order, entitlements)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.awards.items_collection_provider._OrderHelper"
}

**Additional Topics:** User Interface

### gui.impl.lobby.awards.items_collection_provider._addCompensation

- Type: function
- Evidence Levels: CONFIRMED
- Signature: (compensation, toUpdate)

**Attributes and Metadata (JSON):**

{
  "callable": true
}

**Additional Topics:** User Interface

### gui.impl.lobby.awards.items_collection_provider._logger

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
      "type": "BWLogging.BWLogger"
    }, 
    {
      "name": "level", 
      "type": "__builtin__.int"
    }
  ], 
  "class": "BWLogging.BWLogger"
}

**Additional Topics:** User Interface, Logging and Diagnostics

### gui.impl.lobby.awards.items_collection_provider.adisp_async

- Type: function
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "callable": true
}

**Additional Topics:** Client-Server Communication, User Interface

### gui.impl.lobby.awards.items_collection_provider.adisp_process

- Type: function
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "callable": true
}

**Additional Topics:** User Interface, Platform and System Integration

### gui.impl.lobby.awards.items_collection_provider.awardsFactory

- Type: function
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "callable": true
}

**Additional Topics:** User Interface

### gui.impl.lobby.awards.items_collection_provider.deepcopy

- Type: function
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "callable": true
}

**Additional Topics:** User Interface

### gui.impl.lobby.awards.items_collection_provider.getMultipleProductAwardsBonusPacker

- Type: function
- Evidence Levels: CONFIRMED
- Signature: (productCode)

**Attributes and Metadata (JSON):**

{
  "callable": true
}

**Additional Topics:** User Interface, Store and Purchases

### gui.impl.lobby.awards.items_collection_provider.mergeBonuses

- Type: function
- Evidence Levels: CONFIRMED
- Signature: (bonuses)

**Attributes and Metadata (JSON):**

{
  "callable": true
}

**Additional Topics:** User Interface

### gui.impl.lobby.awards.items_collection_provider.packProductBonusModelAndTooltipData

- Type: function
- Evidence Levels: CONFIRMED
- Signature: (*args, **kwargs)

**Attributes and Metadata (JSON):**

{
  "callable": true
}

**Additional Topics:** Battle Modes and Scenarios, User Interface, Store and Purchases

## Relationships

- gui.impl.lobby.awards.items_collection_provider - **IMPORTS** -> logging (Runtime module namespace reference)
- gui.impl.lobby.awards.items_collection_provider - **IMPORTS** -> typing (Runtime module namespace reference)
- gui.impl.lobby.awards.items_collection_provider.IPurchaseCache - **INHERITS** -> __builtin__.object (Runtime class __bases__)
- gui.impl.lobby.awards.items_collection_provider.IPurchaseCache - **DECLARES_METHOD** -> gui.impl.lobby.awards.items_collection_provider.IPurchaseCache.fini (Runtime class dictionary)
- gui.impl.lobby.awards.items_collection_provider.IPurchaseCache - **DECLARES_METHOD** -> gui.impl.lobby.awards.items_collection_provider.IPurchaseCache.getProductCode (Runtime class dictionary)
- gui.impl.lobby.awards.items_collection_provider.IPurchaseCache - **DECLARES_METHOD** -> gui.impl.lobby.awards.items_collection_provider.IPurchaseCache.init (Runtime class dictionary)
- gui.impl.lobby.awards.items_collection_provider.IPurchaseCache - **DECLARES_METHOD** -> gui.impl.lobby.awards.items_collection_provider.IPurchaseCache.canBeRequestedFromProduct (Runtime class dictionary)
- gui.impl.lobby.awards.items_collection_provider.IPurchaseCache - **DECLARES_METHOD** -> gui.impl.lobby.awards.items_collection_provider.IPurchaseCache.getCachedPurchase (Runtime class dictionary)
- gui.impl.lobby.awards.items_collection_provider.IPurchaseCache - **DECLARES_METHOD** -> gui.impl.lobby.awards.items_collection_provider.IPurchaseCache.requestPurchaseByID (Runtime class dictionary)
- gui.impl.lobby.awards.items_collection_provider - **EXPOSES_RUNTIME_INSTANCE** -> BWLogging.BWLogger (Instance found in module global namespace)
- gui.impl.lobby.awards.items_collection_provider - **IMPORTS** -> helpers.dependency (Runtime module namespace reference)
- gui.impl.lobby.awards.items_collection_provider.MultipleProductAwardRewardsMainPacker - **INHERITS** -> __builtin__.object (Runtime class __bases__)
- gui.impl.lobby.awards.items_collection_provider.MultipleProductAwardRewardsMainPacker - **DECLARES_METHOD** -> gui.impl.lobby.awards.items_collection_provider.MultipleProductAwardRewardsMainPacker.getWholeBonusesData (Runtime class dictionary)
- gui.impl.lobby.awards.items_collection_provider.MultipleProductAwardRewardsMainPacker - **DECLARES_METHOD** -> gui.impl.lobby.awards.items_collection_provider.MultipleProductAwardRewardsMainPacker._MultipleProductAwardRewardsMainPacker__extendSortedBonusList (Runtime class dictionary)
- gui.impl.lobby.awards.items_collection_provider.MultipleProductAwardRewardsMainPacker - **DECLARES_METHOD** -> gui.impl.lobby.awards.items_collection_provider.MultipleProductAwardRewardsMainPacker._MultipleProductAwardRewardsMainPacker__prefetchEssentialData (Runtime class dictionary)
- gui.impl.lobby.awards.items_collection_provider._OrderHelper - **INHERITS** -> __builtin__.object (Runtime class __bases__)
- gui.impl.lobby.awards.items_collection_provider._OrderHelper - **DECLARES_METHOD** -> gui.impl.lobby.awards.items_collection_provider._OrderHelper._getItemByDictKey (Runtime class dictionary)
- gui.impl.lobby.awards.items_collection_provider._OrderHelper - **DECLARES_METHOD** -> gui.impl.lobby.awards.items_collection_provider._OrderHelper.buildSortedBonusList (Runtime class dictionary)
- gui.impl.lobby.awards.items_collection_provider._OrderHelper - **DECLARES_METHOD** -> gui.impl.lobby.awards.items_collection_provider._OrderHelper._getItemByID (Runtime class dictionary)