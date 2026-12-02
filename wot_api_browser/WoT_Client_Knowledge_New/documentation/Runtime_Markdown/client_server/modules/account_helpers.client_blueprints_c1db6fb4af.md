# account_helpers.client_blueprints

- **Source:** REPL
- **Source Status:** CONFIRMED
- **Topic:** Client-Server Communication
- **Identifier:** REPL://module/account_helpers.client_blueprints
- **Objects:** 27
- **Updated:** 2026-12-02 10:57:14

## Objects

### account_helpers.client_blueprints

- Type: module
- Evidence Levels: CONFIRMED

**Representation:**

scripts/client/account_helpers/client_blueprints.pyc

**Attributes and Metadata (JSON):**

{
  "attribute_count": 20, 
  "attribute_names": [
    "AccountCommands", 
    "ClientBlueprints", 
    "IItemsCache", 
    "_BLUEPRINT_KEY", 
    "_logger", 
    "absolute_import", 
    "dependency", 
    "getFragmentNationID", 
    "logging", 
    "partial", 
    "synchronizeDicts", 
    "typing", 
    "vehicles", 
    "viewitems"
  ]
}

**Additional Topics:** Equipment and Consumables

### account_helpers.client_blueprints.ClientBlueprints

- Type: class
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "attribute_count": 17, 
  "attribute_names": [
    "_ClientBlueprints__itemsCache", 
    "_ClientBlueprints__onGetCacheResponse", 
    "_ClientBlueprints__onGetResponse", 
    "clear", 
    "convertBlueprintFragment", 
    "get", 
    "getCache", 
    "markFragmentsAsSeen", 
    "onAccountBecomeNonPlayer", 
    "onAccountBecomePlayer", 
    "setAccount", 
    "synchronize"
  ], 
  "bases": [
    "__builtin__.object"
  ]
}

**Additional Topics:** Equipment and Consumables

### account_helpers.client_blueprints.ClientBlueprints._ClientBlueprints__onGetCacheResponse

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, callback, resultID)

**Attributes and Metadata (JSON):**

{
  "owner_class": "account_helpers.client_blueprints.ClientBlueprints"
}

**Additional Topics:** Equipment and Consumables

### account_helpers.client_blueprints.ClientBlueprints._ClientBlueprints__onGetResponse

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, callback, resultID)

**Attributes and Metadata (JSON):**

{
  "owner_class": "account_helpers.client_blueprints.ClientBlueprints"
}

**Additional Topics:** Equipment and Consumables

### account_helpers.client_blueprints.ClientBlueprints.clear

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "account_helpers.client_blueprints.ClientBlueprints"
}

**Additional Topics:** Equipment and Consumables

### account_helpers.client_blueprints.ClientBlueprints.convertBlueprintFragment

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, fragmentTypeCD, position, requestedCount, usedNationalFragments, callback)

**Attributes and Metadata (JSON):**

{
  "owner_class": "account_helpers.client_blueprints.ClientBlueprints"
}

**Additional Topics:** Equipment and Consumables

### account_helpers.client_blueprints.ClientBlueprints.get

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, callback)

**Attributes and Metadata (JSON):**

{
  "owner_class": "account_helpers.client_blueprints.ClientBlueprints"
}

**Additional Topics:** Equipment and Consumables

### account_helpers.client_blueprints.ClientBlueprints.getCache

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "account_helpers.client_blueprints.ClientBlueprints"
}

**Additional Topics:** Equipment and Consumables

### account_helpers.client_blueprints.ClientBlueprints.markFragmentsAsSeen

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, fragmentCDs, callback)

**Attributes and Metadata (JSON):**

{
  "owner_class": "account_helpers.client_blueprints.ClientBlueprints"
}

**Additional Topics:** Equipment and Consumables

### account_helpers.client_blueprints.ClientBlueprints.onAccountBecomeNonPlayer

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "account_helpers.client_blueprints.ClientBlueprints"
}

**Additional Topics:** Equipment and Consumables

### account_helpers.client_blueprints.ClientBlueprints.onAccountBecomePlayer

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "account_helpers.client_blueprints.ClientBlueprints"
}

**Additional Topics:** Equipment and Consumables

### account_helpers.client_blueprints.ClientBlueprints.setAccount

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, account)

**Attributes and Metadata (JSON):**

{
  "owner_class": "account_helpers.client_blueprints.ClientBlueprints"
}

**Additional Topics:** Equipment and Consumables

### account_helpers.client_blueprints.ClientBlueprints.synchronize

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, isFullSync, diff)

**Attributes and Metadata (JSON):**

{
  "owner_class": "account_helpers.client_blueprints.ClientBlueprints"
}

### account_helpers.client_blueprints.IItemsCache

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

### account_helpers.client_blueprints.IItemsCache.compatVehiclesCache

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "account_helpers.client_blueprints.IItemsCache"
}

**Additional Topics:** Equipment and Consumables, Vehicles

### account_helpers.client_blueprints.IItemsCache.fini

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "account_helpers.client_blueprints.IItemsCache"
}

**Additional Topics:** Equipment and Consumables

### account_helpers.client_blueprints.IItemsCache.init

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "account_helpers.client_blueprints.IItemsCache"
}

**Additional Topics:** Equipment and Consumables

### account_helpers.client_blueprints.IItemsCache.items

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "account_helpers.client_blueprints.IItemsCache"
}

**Additional Topics:** Equipment and Consumables

### account_helpers.client_blueprints.IItemsCache.onDisconnected

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "account_helpers.client_blueprints.IItemsCache"
}

**Additional Topics:** Equipment and Consumables

### account_helpers.client_blueprints.IItemsCache.update

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "account_helpers.client_blueprints.IItemsCache"
}

**Additional Topics:** Equipment and Consumables

### account_helpers.client_blueprints.IItemsCache.waitForSync

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "account_helpers.client_blueprints.IItemsCache"
}

**Additional Topics:** Equipment and Consumables

### account_helpers.client_blueprints._BLUEPRINT_KEY

- Type: constant
- Evidence Levels: CONFIRMED

**Representation:**

blueprints

**Attributes and Metadata (JSON):**

{
  "value_type": "__builtin__.str"
}

**Additional Topics:** Equipment and Consumables

### account_helpers.client_blueprints._logger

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

**Additional Topics:** Equipment and Consumables, Logging and Diagnostics

### account_helpers.client_blueprints.getFragmentNationID

- Type: function
- Evidence Levels: CONFIRMED
- Signature: (fragmentCD)

**Attributes and Metadata (JSON):**

{
  "callable": true
}

**Additional Topics:** Equipment and Consumables

### account_helpers.client_blueprints.partial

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

**Additional Topics:** Equipment and Consumables

### account_helpers.client_blueprints.synchronizeDicts

- Type: function
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "callable": true
}

### account_helpers.client_blueprints.viewitems

- Type: function
- Evidence Levels: CONFIRMED
- Signature: (obj, **kwargs)

**Attributes and Metadata (JSON):**

{
  "callable": true
}

**Additional Topics:** Equipment and Consumables, User Interface

## Relationships

- account_helpers.client_blueprints - **IMPORTS** -> logging (Runtime module namespace reference)
- account_helpers.client_blueprints - **EXPOSES_RUNTIME_INSTANCE** -> BWLogging.BWLogger (Instance found in module global namespace)
- account_helpers.client_blueprints.ClientBlueprints - **INHERITS** -> __builtin__.object (Runtime class __bases__)
- account_helpers.client_blueprints.ClientBlueprints - **DECLARES_METHOD** -> account_helpers.client_blueprints.ClientBlueprints.markFragmentsAsSeen (Runtime class dictionary)
- account_helpers.client_blueprints.ClientBlueprints - **DECLARES_METHOD** -> account_helpers.client_blueprints.ClientBlueprints._ClientBlueprints__onGetResponse (Runtime class dictionary)
- account_helpers.client_blueprints.ClientBlueprints - **DECLARES_METHOD** -> account_helpers.client_blueprints.ClientBlueprints._ClientBlueprints__onGetCacheResponse (Runtime class dictionary)
- account_helpers.client_blueprints.ClientBlueprints - **DECLARES_METHOD** -> account_helpers.client_blueprints.ClientBlueprints.convertBlueprintFragment (Runtime class dictionary)
- account_helpers.client_blueprints.ClientBlueprints - **DECLARES_METHOD** -> account_helpers.client_blueprints.ClientBlueprints.get (Runtime class dictionary)
- account_helpers.client_blueprints.ClientBlueprints - **DECLARES_METHOD** -> account_helpers.client_blueprints.ClientBlueprints.clear (Runtime class dictionary)
- account_helpers.client_blueprints.ClientBlueprints - **DECLARES_METHOD** -> account_helpers.client_blueprints.ClientBlueprints.setAccount (Runtime class dictionary)
- account_helpers.client_blueprints.ClientBlueprints - **DECLARES_METHOD** -> account_helpers.client_blueprints.ClientBlueprints.synchronize (Runtime class dictionary)
- account_helpers.client_blueprints.ClientBlueprints - **DECLARES_METHOD** -> account_helpers.client_blueprints.ClientBlueprints.onAccountBecomeNonPlayer (Runtime class dictionary)
- account_helpers.client_blueprints.ClientBlueprints - **DECLARES_METHOD** -> account_helpers.client_blueprints.ClientBlueprints.onAccountBecomePlayer (Runtime class dictionary)
- account_helpers.client_blueprints.ClientBlueprints - **DECLARES_METHOD** -> account_helpers.client_blueprints.ClientBlueprints.getCache (Runtime class dictionary)
- account_helpers.client_blueprints - **IMPORTS** -> items.vehicles (Runtime module namespace reference)
- account_helpers.client_blueprints - **IMPORTS** -> AccountCommands (Runtime module namespace reference)
- account_helpers.client_blueprints - **IMPORTS** -> helpers.dependency (Runtime module namespace reference)
- account_helpers.client_blueprints - **IMPORTS** -> typing (Runtime module namespace reference)
- account_helpers.client_blueprints.partial - **INHERITS** -> __builtin__.object (Runtime class __bases__)
- account_helpers.client_blueprints.IItemsCache - **INHERITS** -> skeletons.gui.shared.utils.requesters.IRequester (Runtime class __bases__)
- account_helpers.client_blueprints.IItemsCache - **DECLARES_PROPERTY** -> account_helpers.client_blueprints.IItemsCache.waitForSync (Runtime property descriptor)
- account_helpers.client_blueprints.IItemsCache - **DECLARES_PROPERTY** -> account_helpers.client_blueprints.IItemsCache.items (Runtime property descriptor)
- account_helpers.client_blueprints.IItemsCache - **DECLARES_PROPERTY** -> account_helpers.client_blueprints.IItemsCache.compatVehiclesCache (Runtime property descriptor)
- account_helpers.client_blueprints.IItemsCache - **DECLARES_METHOD** -> account_helpers.client_blueprints.IItemsCache.update (Runtime class dictionary)
- account_helpers.client_blueprints.IItemsCache - **DECLARES_METHOD** -> account_helpers.client_blueprints.IItemsCache.fini (Runtime class dictionary)
- account_helpers.client_blueprints.IItemsCache - **DECLARES_METHOD** -> account_helpers.client_blueprints.IItemsCache.init (Runtime class dictionary)
- account_helpers.client_blueprints.IItemsCache - **DECLARES_METHOD** -> account_helpers.client_blueprints.IItemsCache.onDisconnected (Runtime class dictionary)