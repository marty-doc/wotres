# account_helpers.gift_system

- **Source:** REPL
- **Source Status:** CONFIRMED
- **Topic:** Equipment and Consumables
- **Identifier:** REPL://module/account_helpers.gift_system
- **Objects:** 22
- **Updated:** 2026-12-02 10:57:14

## Objects

### account_helpers.gift_system

- Type: module
- Evidence Levels: CONFIRMED

**Representation:**

scripts/client/account_helpers/gift_system.pyc

**Attributes and Metadata (JSON):**

{
  "attribute_count": 20, 
  "attribute_names": [
    "AccountCommands", 
    "GiftSystem", 
    "GiftsHistoryData", 
    "_CACHE_DIFF_KEY", 
    "_GIFT_SYSTEM_KEY", 
    "_RequestHistoryProxy", 
    "_logger", 
    "_packEventHistoryData", 
    "absolute_import", 
    "logging", 
    "makeTupleByDict", 
    "partial", 
    "synchronizeDicts", 
    "typing"
  ]
}

**Additional Topics:** Platform and System Integration

### account_helpers.gift_system.GiftSystem

- Type: class
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "attribute_count": 11, 
  "attribute_names": [
    "_GiftSystem__onGetCacheResponse", 
    "getCache", 
    "onAccountBecomeNonPlayer", 
    "onAccountBecomePlayer", 
    "requestGiftsHistory", 
    "synchronize"
  ], 
  "bases": [
    "__builtin__.object"
  ]
}

**Additional Topics:** Platform and System Integration

### account_helpers.gift_system.GiftSystem._GiftSystem__onGetCacheResponse

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, callback, resultID)

**Attributes and Metadata (JSON):**

{
  "owner_class": "account_helpers.gift_system.GiftSystem"
}

**Additional Topics:** Client-Server Communication, Platform and System Integration

### account_helpers.gift_system.GiftSystem.getCache

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "account_helpers.gift_system.GiftSystem"
}

**Additional Topics:** Platform and System Integration

### account_helpers.gift_system.GiftSystem.onAccountBecomeNonPlayer

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "account_helpers.gift_system.GiftSystem"
}

**Additional Topics:** Platform and System Integration

### account_helpers.gift_system.GiftSystem.onAccountBecomePlayer

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "account_helpers.gift_system.GiftSystem"
}

**Additional Topics:** Platform and System Integration

### account_helpers.gift_system.GiftSystem.requestGiftsHistory

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, reqEventIds, callback)

**Attributes and Metadata (JSON):**

{
  "owner_class": "account_helpers.gift_system.GiftSystem"
}

**Additional Topics:** Client-Server Communication, Missions and Objectives, Platform and System Integration

### account_helpers.gift_system.GiftSystem.synchronize

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, isFullSync, diff)

**Attributes and Metadata (JSON):**

{
  "owner_class": "account_helpers.gift_system.GiftSystem"
}

**Additional Topics:** Client-Server Communication, Platform and System Integration

### account_helpers.gift_system.GiftsHistoryData

- Type: class
- Evidence Levels: CONFIRMED

**Documentation:**

GiftsHistoryData(aggregated, detailed)

**Attributes and Metadata (JSON):**

{
  "attribute_count": 14, 
  "attribute_names": [
    "_asdict", 
    "_fields", 
    "_make", 
    "_replace", 
    "aggregated", 
    "detailed"
  ], 
  "bases": [
    "__builtin__.tuple"
  ]
}

**Additional Topics:** Platform and System Integration

### account_helpers.gift_system.GiftsHistoryData._asdict

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (t)

**Attributes and Metadata (JSON):**

{
  "owner_class": "account_helpers.gift_system.GiftsHistoryData"
}

**Additional Topics:** Platform and System Integration

### account_helpers.gift_system.GiftsHistoryData._make

- Type: method
- Evidence Levels: CONFIRMED

**Documentation:**

Make a new GiftsHistoryData object from a sequence or iterable

**Attributes and Metadata (JSON):**

{
  "owner_class": "account_helpers.gift_system.GiftsHistoryData"
}

**Additional Topics:** Platform and System Integration

### account_helpers.gift_system.GiftsHistoryData._replace

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (_self, **kwds)

**Documentation:**

Return a new GiftsHistoryData object replacing specified fields with new values

**Attributes and Metadata (JSON):**

{
  "owner_class": "account_helpers.gift_system.GiftsHistoryData"
}

**Additional Topics:** Platform and System Integration

### account_helpers.gift_system.GiftsHistoryData.aggregated

- Type: property
- Evidence Levels: CONFIRMED

**Documentation:**

Alias for field number 0

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "account_helpers.gift_system.GiftsHistoryData"
}

**Additional Topics:** Platform and System Integration

### account_helpers.gift_system.GiftsHistoryData.detailed

- Type: property
- Evidence Levels: CONFIRMED

**Documentation:**

Alias for field number 1

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "account_helpers.gift_system.GiftsHistoryData"
}

**Additional Topics:** Platform and System Integration

### account_helpers.gift_system._CACHE_DIFF_KEY

- Type: constant
- Evidence Levels: CONFIRMED

**Representation:**

cache

**Attributes and Metadata (JSON):**

{
  "value_type": "__builtin__.str"
}

**Additional Topics:** Platform and System Integration

### account_helpers.gift_system._GIFT_SYSTEM_KEY

- Type: constant
- Evidence Levels: CONFIRMED

**Representation:**

giftsData

**Attributes and Metadata (JSON):**

{
  "value_type": "__builtin__.str"
}

**Additional Topics:** Platform and System Integration

### account_helpers.gift_system._RequestHistoryProxy

- Type: class
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "attribute_count": 6, 
  "attribute_names": [], 
  "bases": [
    "__builtin__.object"
  ]
}

**Additional Topics:** Client-Server Communication, Missions and Objectives, Platform and System Integration

### account_helpers.gift_system._logger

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

**Additional Topics:** Logging and Diagnostics, Platform and System Integration

### account_helpers.gift_system._packEventHistoryData

- Type: function
- Evidence Levels: CONFIRMED
- Signature: (eventExt)

**Attributes and Metadata (JSON):**

{
  "callable": true
}

**Additional Topics:** Events and Handlers, Platform and System Integration

### account_helpers.gift_system.makeTupleByDict

- Type: function
- Evidence Levels: CONFIRMED
- Signature: (ntClass, data)

**Attributes and Metadata (JSON):**

{
  "callable": true
}

**Additional Topics:** Platform and System Integration

### account_helpers.gift_system.partial

- Type: class
- Evidence Levels: CONFIRMED

**Documentation:**

partial(func, *args, **keywords) - new function with partial application
    of the given arguments and keywords.

**Attributes and Metadata (JSON):**

{
  "attribute_count": 12, 
  "attribute_names": [
    "args", 
    "func", 
    "keywords"
  ], 
  "bases": [
    "__builtin__.object"
  ]
}

**Additional Topics:** Platform and System Integration

### account_helpers.gift_system.synchronizeDicts

- Type: function
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "callable": true
}

**Additional Topics:** Client-Server Communication, Platform and System Integration

## Relationships

- account_helpers.gift_system - **IMPORTS** -> logging (Runtime module namespace reference)
- account_helpers.gift_system.GiftSystem - **INHERITS** -> __builtin__.object (Runtime class __bases__)
- account_helpers.gift_system.GiftSystem - **DECLARES_METHOD** -> account_helpers.gift_system.GiftSystem.requestGiftsHistory (Runtime class dictionary)
- account_helpers.gift_system.GiftSystem - **DECLARES_METHOD** -> account_helpers.gift_system.GiftSystem.synchronize (Runtime class dictionary)
- account_helpers.gift_system.GiftSystem - **DECLARES_METHOD** -> account_helpers.gift_system.GiftSystem.onAccountBecomeNonPlayer (Runtime class dictionary)
- account_helpers.gift_system.GiftSystem - **DECLARES_METHOD** -> account_helpers.gift_system.GiftSystem.onAccountBecomePlayer (Runtime class dictionary)
- account_helpers.gift_system.GiftSystem - **DECLARES_METHOD** -> account_helpers.gift_system.GiftSystem._GiftSystem__onGetCacheResponse (Runtime class dictionary)
- account_helpers.gift_system.GiftSystem - **DECLARES_METHOD** -> account_helpers.gift_system.GiftSystem.getCache (Runtime class dictionary)
- account_helpers.gift_system.GiftsHistoryData - **INHERITS** -> __builtin__.tuple (Runtime class __bases__)
- account_helpers.gift_system.GiftsHistoryData - **DECLARES_PROPERTY** -> account_helpers.gift_system.GiftsHistoryData.detailed (Runtime property descriptor)
- account_helpers.gift_system.GiftsHistoryData - **DECLARES_METHOD** -> account_helpers.gift_system.GiftsHistoryData._make (Runtime class dictionary)
- account_helpers.gift_system.GiftsHistoryData - **DECLARES_PROPERTY** -> account_helpers.gift_system.GiftsHistoryData.aggregated (Runtime property descriptor)
- account_helpers.gift_system.GiftsHistoryData - **DECLARES_METHOD** -> account_helpers.gift_system.GiftsHistoryData._replace (Runtime class dictionary)
- account_helpers.gift_system.GiftsHistoryData - **DECLARES_METHOD** -> account_helpers.gift_system.GiftsHistoryData._asdict (Runtime class dictionary)
- account_helpers.gift_system - **IMPORTS** -> AccountCommands (Runtime module namespace reference)
- account_helpers.gift_system - **EXPOSES_RUNTIME_INSTANCE** -> BWLogging.BWLogger (Instance found in module global namespace)
- account_helpers.gift_system._RequestHistoryProxy - **INHERITS** -> __builtin__.object (Runtime class __bases__)
- account_helpers.gift_system - **IMPORTS** -> typing (Runtime module namespace reference)
- account_helpers.gift_system.partial - **INHERITS** -> __builtin__.object (Runtime class __bases__)