# shared_utils.account_helpers.BattleResultsCache

- **Source:** REPL
- **Source Status:** CONFIRMED
- **Topic:** Battle Logic
- **Identifier:** REPL://module/shared_utils.account_helpers.BattleResultsCache
- **Objects:** 25
- **Updated:** 2026-12-02 11:22:44

## Objects

### shared_utils.account_helpers.BattleResultsCache

- Type: module
- Evidence Levels: CONFIRMED

**Representation:**

scripts/client_common/shared_utils/account_helpers/BattleResultsCache.pyc

**Attributes and Metadata (JSON):**

{
  "attribute_count": 28, 
  "attribute_names": [
    "AccountCommands", 
    "BATTLE_RESULTS_VERSION", 
    "BattleResultsCache", 
    "BigWorld", 
    "CACHE_DIR", 
    "LOG_CURRENT_EXCEPTION", 
    "VehicleInteractionDetails", 
    "absolute_import", 
    "base64compat", 
    "clean", 
    "constants", 
    "convertToFullForm", 
    "getFolderName", 
    "load", 
    "os", 
    "partial", 
    "pickle", 
    "save", 
    "unicode_from_utf8", 
    "unpackClientBattleResults", 
    "viewitems", 
    "zlib"
  ]
}

**Additional Topics:** Equipment and Consumables

### shared_utils.account_helpers.BattleResultsCache.BATTLE_RESULTS_VERSION

- Type: constant
- Evidence Levels: CONFIRMED

**Representation:**

1

**Attributes and Metadata (JSON):**

{
  "value_type": "__builtin__.int"
}

**Additional Topics:** Equipment and Consumables

### shared_utils.account_helpers.BattleResultsCache.BattleResultsCache

- Type: class
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "attribute_count": 13, 
  "attribute_names": [
    "_BattleResultsCache__checkErrorsAndGetFromCache", 
    "_BattleResultsCache__onGetResponse", 
    "_BattleResultsCache__onStreamComplete", 
    "get", 
    "getOther", 
    "onAccountBecomeNonPlayer", 
    "onAccountBecomePlayer", 
    "setAccount"
  ], 
  "bases": [
    "__builtin__.object"
  ]
}

**Additional Topics:** Equipment and Consumables

### shared_utils.account_helpers.BattleResultsCache.BattleResultsCache._BattleResultsCache__checkErrorsAndGetFromCache

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, arenaUniqueID, uniqueFolderName)

**Attributes and Metadata (JSON):**

{
  "owner_class": "shared_utils.account_helpers.BattleResultsCache.BattleResultsCache"
}

**Additional Topics:** Equipment and Consumables

### shared_utils.account_helpers.BattleResultsCache.BattleResultsCache._BattleResultsCache__onGetResponse

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "shared_utils.account_helpers.BattleResultsCache.BattleResultsCache"
}

**Additional Topics:** Client-Server Communication, Equipment and Consumables

### shared_utils.account_helpers.BattleResultsCache.BattleResultsCache._BattleResultsCache__onStreamComplete

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, callback, resultsSubUrl, isSuccess, data)

**Attributes and Metadata (JSON):**

{
  "owner_class": "shared_utils.account_helpers.BattleResultsCache.BattleResultsCache"
}

**Additional Topics:** Equipment and Consumables

### shared_utils.account_helpers.BattleResultsCache.BattleResultsCache.get

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, arenaUniqueID, callback)

**Attributes and Metadata (JSON):**

{
  "owner_class": "shared_utils.account_helpers.BattleResultsCache.BattleResultsCache"
}

**Additional Topics:** Equipment and Consumables

### shared_utils.account_helpers.BattleResultsCache.BattleResultsCache.getOther

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, arenaUniqueID, resultsSubUrl, callback)

**Attributes and Metadata (JSON):**

{
  "owner_class": "shared_utils.account_helpers.BattleResultsCache.BattleResultsCache"
}

**Additional Topics:** Equipment and Consumables

### shared_utils.account_helpers.BattleResultsCache.BattleResultsCache.onAccountBecomeNonPlayer

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "shared_utils.account_helpers.BattleResultsCache.BattleResultsCache"
}

**Additional Topics:** Equipment and Consumables

### shared_utils.account_helpers.BattleResultsCache.BattleResultsCache.onAccountBecomePlayer

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "shared_utils.account_helpers.BattleResultsCache.BattleResultsCache"
}

**Additional Topics:** Equipment and Consumables

### shared_utils.account_helpers.BattleResultsCache.BattleResultsCache.setAccount

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, account)

**Attributes and Metadata (JSON):**

{
  "owner_class": "shared_utils.account_helpers.BattleResultsCache.BattleResultsCache"
}

**Additional Topics:** Equipment and Consumables

### shared_utils.account_helpers.BattleResultsCache.LOG_CURRENT_EXCEPTION

- Type: function
- Evidence Levels: CONFIRMED
- Signature: (tags=())

**Attributes and Metadata (JSON):**

{
  "callable": true
}

**Additional Topics:** Equipment and Consumables, Logging and Diagnostics

### shared_utils.account_helpers.BattleResultsCache.VehicleInteractionDetails

- Type: class
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "attribute_count": 11, 
  "attribute_names": [
    "fromPacked", 
    "pack", 
    "toDict"
  ], 
  "bases": [
    "__builtin__.object"
  ]
}

**Additional Topics:** Equipment and Consumables, Vehicles

### shared_utils.account_helpers.BattleResultsCache.VehicleInteractionDetails.fromPacked

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (packed)

**Attributes and Metadata (JSON):**

{
  "owner_class": "shared_utils.account_helpers.BattleResultsCache.VehicleInteractionDetails"
}

**Additional Topics:** Equipment and Consumables, Vehicles

### shared_utils.account_helpers.BattleResultsCache.VehicleInteractionDetails.pack

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "shared_utils.account_helpers.BattleResultsCache.VehicleInteractionDetails"
}

**Additional Topics:** Equipment and Consumables, Vehicles

### shared_utils.account_helpers.BattleResultsCache.VehicleInteractionDetails.toDict

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "shared_utils.account_helpers.BattleResultsCache.VehicleInteractionDetails"
}

**Additional Topics:** Equipment and Consumables, Vehicles

### shared_utils.account_helpers.BattleResultsCache.clean

- Type: function
- Evidence Levels: CONFIRMED
- Signature: ()

**Attributes and Metadata (JSON):**

{
  "callable": true
}

**Additional Topics:** Equipment and Consumables

### shared_utils.account_helpers.BattleResultsCache.convertToFullForm

- Type: function
- Evidence Levels: CONFIRMED
- Signature: (compactForm)

**Attributes and Metadata (JSON):**

{
  "callable": true
}

**Additional Topics:** Equipment and Consumables

### shared_utils.account_helpers.BattleResultsCache.getFolderName

- Type: function
- Evidence Levels: CONFIRMED
- Signature: (uniqueFolderName, arenaUniqueID)

**Attributes and Metadata (JSON):**

{
  "callable": true
}

**Additional Topics:** Equipment and Consumables

### shared_utils.account_helpers.BattleResultsCache.load

- Type: function
- Evidence Levels: CONFIRMED
- Signature: (uniqueFolderName, arenaUniqueID)

**Attributes and Metadata (JSON):**

{
  "callable": true
}

**Additional Topics:** Equipment and Consumables

### shared_utils.account_helpers.BattleResultsCache.partial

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

### shared_utils.account_helpers.BattleResultsCache.save

- Type: function
- Evidence Levels: CONFIRMED
- Signature: (accountName, battleResults)

**Attributes and Metadata (JSON):**

{
  "callable": true
}

**Additional Topics:** Equipment and Consumables

### shared_utils.account_helpers.BattleResultsCache.unicode_from_utf8

- Type: function
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "callable": true
}

**Additional Topics:** Localization and Text, Equipment and Consumables

### shared_utils.account_helpers.BattleResultsCache.unpackClientBattleResults

- Type: function
- Evidence Levels: CONFIRMED
- Signature: (data)

**Attributes and Metadata (JSON):**

{
  "callable": true
}

**Additional Topics:** Client-Server Communication, Equipment and Consumables

### shared_utils.account_helpers.BattleResultsCache.viewitems

- Type: function
- Evidence Levels: CONFIRMED
- Signature: (obj, **kwargs)

**Attributes and Metadata (JSON):**

{
  "callable": true
}

**Additional Topics:** Equipment and Consumables, User Interface

## Relationships

- shared_utils.account_helpers.BattleResultsCache.partial - **INHERITS** -> __builtin__.object (Runtime class __bases__)
- shared_utils.account_helpers.BattleResultsCache.BattleResultsCache - **INHERITS** -> __builtin__.object (Runtime class __bases__)
- shared_utils.account_helpers.BattleResultsCache.BattleResultsCache - **DECLARES_METHOD** -> shared_utils.account_helpers.BattleResultsCache.BattleResultsCache.get (Runtime class dictionary)
- shared_utils.account_helpers.BattleResultsCache.BattleResultsCache - **DECLARES_METHOD** -> shared_utils.account_helpers.BattleResultsCache.BattleResultsCache._BattleResultsCache__onStreamComplete (Runtime class dictionary)
- shared_utils.account_helpers.BattleResultsCache.BattleResultsCache - **DECLARES_METHOD** -> shared_utils.account_helpers.BattleResultsCache.BattleResultsCache.setAccount (Runtime class dictionary)
- shared_utils.account_helpers.BattleResultsCache.BattleResultsCache - **DECLARES_METHOD** -> shared_utils.account_helpers.BattleResultsCache.BattleResultsCache.getOther (Runtime class dictionary)
- shared_utils.account_helpers.BattleResultsCache.BattleResultsCache - **DECLARES_METHOD** -> shared_utils.account_helpers.BattleResultsCache.BattleResultsCache.onAccountBecomeNonPlayer (Runtime class dictionary)
- shared_utils.account_helpers.BattleResultsCache.BattleResultsCache - **DECLARES_METHOD** -> shared_utils.account_helpers.BattleResultsCache.BattleResultsCache.onAccountBecomePlayer (Runtime class dictionary)
- shared_utils.account_helpers.BattleResultsCache.BattleResultsCache - **DECLARES_METHOD** -> shared_utils.account_helpers.BattleResultsCache.BattleResultsCache._BattleResultsCache__checkErrorsAndGetFromCache (Runtime class dictionary)
- shared_utils.account_helpers.BattleResultsCache.BattleResultsCache - **DECLARES_METHOD** -> shared_utils.account_helpers.BattleResultsCache.BattleResultsCache._BattleResultsCache__onGetResponse (Runtime class dictionary)
- shared_utils.account_helpers.BattleResultsCache - **IMPORTS** -> AccountCommands (Runtime module namespace reference)
- shared_utils.account_helpers.BattleResultsCache - **IMPORTS** -> constants (Runtime module namespace reference)
- shared_utils.account_helpers.BattleResultsCache.VehicleInteractionDetails - **INHERITS** -> __builtin__.object (Runtime class __bases__)
- shared_utils.account_helpers.BattleResultsCache.VehicleInteractionDetails - **DECLARES_METHOD** -> shared_utils.account_helpers.BattleResultsCache.VehicleInteractionDetails.fromPacked (Runtime class dictionary)
- shared_utils.account_helpers.BattleResultsCache.VehicleInteractionDetails - **DECLARES_METHOD** -> shared_utils.account_helpers.BattleResultsCache.VehicleInteractionDetails.toDict (Runtime class dictionary)
- shared_utils.account_helpers.BattleResultsCache.VehicleInteractionDetails - **DECLARES_METHOD** -> shared_utils.account_helpers.BattleResultsCache.VehicleInteractionDetails.pack (Runtime class dictionary)
- shared_utils.account_helpers.BattleResultsCache - **IMPORTS** -> py2to3.compat.base64compat (Runtime module namespace reference)
- shared_utils.account_helpers.BattleResultsCache - **IMPORTS** -> future.moves.pickle (Runtime module namespace reference)
- shared_utils.account_helpers.BattleResultsCache - **IMPORTS** -> zlib (Runtime module namespace reference)
- shared_utils.account_helpers.BattleResultsCache - **IMPORTS** -> os (Runtime module namespace reference)
- shared_utils.account_helpers.BattleResultsCache - **IMPORTS** -> BigWorld (Runtime module namespace reference)