# gui.impl.lobby.awards.prefetch

- **Source:** REPL
- **Source Status:** CONFIRMED
- **Topic:** Equipment and Consumables
- **Identifier:** REPL://module/gui.impl.lobby.awards.prefetch
- **Objects:** 25
- **Updated:** 2026-12-02 11:10:31

## Objects

### gui.impl.lobby.awards.prefetch

- Type: module
- Evidence Levels: CONFIRMED

**Representation:**

scripts/client/gui/impl/lobby/awards/prefetch.pyc

**Attributes and Metadata (JSON):**

{
  "attribute_count": 21, 
  "attribute_names": [
    "IPurchaseCache", 
    "PREFETCHERS", 
    "SupportedTokenTypes", 
    "TokenDataPrefetcher", 
    "WebImageHelper", 
    "_IPrefetcher", 
    "_LOCAL_FOLDER_NAME", 
    "_logger", 
    "adisp_async", 
    "adisp_process", 
    "dependency", 
    "getGfImagePath", 
    "getWebCache", 
    "logging", 
    "typing"
  ]
}

**Additional Topics:** User Interface

### gui.impl.lobby.awards.prefetch.IPurchaseCache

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

### gui.impl.lobby.awards.prefetch.IPurchaseCache.canBeRequestedFromProduct

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, data)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.awards.prefetch.IPurchaseCache"
}

**Additional Topics:** Store and Purchases, Client-Server Communication, User Interface, Missions and Objectives

### gui.impl.lobby.awards.prefetch.IPurchaseCache.fini

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.awards.prefetch.IPurchaseCache"
}

**Additional Topics:** User Interface, Store and Purchases

### gui.impl.lobby.awards.prefetch.IPurchaseCache.getCachedPurchase

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, pId)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.awards.prefetch.IPurchaseCache"
}

**Additional Topics:** User Interface, Store and Purchases

### gui.impl.lobby.awards.prefetch.IPurchaseCache.getProductCode

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, pId)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.awards.prefetch.IPurchaseCache"
}

**Additional Topics:** Store and Purchases, User Interface

### gui.impl.lobby.awards.prefetch.IPurchaseCache.init

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.awards.prefetch.IPurchaseCache"
}

**Additional Topics:** User Interface, Store and Purchases

### gui.impl.lobby.awards.prefetch.IPurchaseCache.requestPurchaseByID

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (*args, **kwargs)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.awards.prefetch.IPurchaseCache"
}

**Additional Topics:** Client-Server Communication, User Interface, Missions and Objectives, Store and Purchases

### gui.impl.lobby.awards.prefetch.SupportedTokenTypes

- Type: class
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "attribute_count": 5, 
  "attribute_names": [
    "BATTLE_TOKEN", 
    "PROGRESSION_XP_TOKEN", 
    "TOKENS"
  ], 
  "bases": [
    "shared_utils.CONST_CONTAINER"
  ]
}

**Additional Topics:** User Interface

### gui.impl.lobby.awards.prefetch.TokenDataPrefetcher

- Type: class
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "attribute_count": 5, 
  "attribute_names": [
    "_TokenDataPrefetcher__purchaseCache", 
    "getImageData", 
    "prefetch"
  ], 
  "bases": [
    "gui.impl.lobby.awards.prefetch._IPrefetcher"
  ]
}

**Additional Topics:** User Interface

### gui.impl.lobby.awards.prefetch.TokenDataPrefetcher.getImageData

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (*args, **kwargs)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.awards.prefetch.TokenDataPrefetcher"
}

**Additional Topics:** User Interface

### gui.impl.lobby.awards.prefetch.TokenDataPrefetcher.prefetch

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (*args, **kwargs)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.awards.prefetch.TokenDataPrefetcher"
}

**Additional Topics:** User Interface

### gui.impl.lobby.awards.prefetch.WebImageHelper

- Type: class
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "attribute_count": 14, 
  "attribute_names": [
    "_WebImageHelper__DEFAULT_TIMEOUT", 
    "_WebImageHelper__callMethod", 
    "_WebImageHelper__callbackDelayer", 
    "_WebImageHelper__callbackMethod", 
    "_WebImageHelper__defLocalDirPath", 
    "_WebImageHelper__imageUrl", 
    "_WebImageHelper__onTimer", 
    "_WebImageHelper__stop", 
    "_WebImageHelper__webCache", 
    "getLocalPath"
  ], 
  "bases": [
    "__builtin__.object"
  ]
}

**Additional Topics:** User Interface

### gui.impl.lobby.awards.prefetch.WebImageHelper._WebImageHelper__callMethod

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, localPath)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.awards.prefetch.WebImageHelper"
}

**Additional Topics:** Client-Server Communication, User Interface

### gui.impl.lobby.awards.prefetch.WebImageHelper._WebImageHelper__onTimer

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.awards.prefetch.WebImageHelper"
}

**Additional Topics:** User Interface, Timers and Scheduling

### gui.impl.lobby.awards.prefetch.WebImageHelper._WebImageHelper__stop

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.awards.prefetch.WebImageHelper"
}

**Additional Topics:** User Interface

### gui.impl.lobby.awards.prefetch.WebImageHelper.getLocalPath

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (*args, **kwargs)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.awards.prefetch.WebImageHelper"
}

**Additional Topics:** File System and Packages, User Interface

### gui.impl.lobby.awards.prefetch._IPrefetcher

- Type: class
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "attribute_count": 6, 
  "attribute_names": [
    "prefetch"
  ], 
  "bases": [
    "__builtin__.object"
  ]
}

**Additional Topics:** User Interface

### gui.impl.lobby.awards.prefetch._IPrefetcher.prefetch

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, data)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.awards.prefetch._IPrefetcher"
}

**Additional Topics:** User Interface

### gui.impl.lobby.awards.prefetch._LOCAL_FOLDER_NAME

- Type: constant
- Evidence Levels: CONFIRMED

**Representation:**

multiple_awards

**Attributes and Metadata (JSON):**

{
  "value_type": "__builtin__.str"
}

**Additional Topics:** User Interface

### gui.impl.lobby.awards.prefetch._logger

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

### gui.impl.lobby.awards.prefetch.adisp_async

- Type: function
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "callable": true
}

**Additional Topics:** Client-Server Communication, User Interface

### gui.impl.lobby.awards.prefetch.adisp_process

- Type: function
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "callable": true
}

**Additional Topics:** User Interface, Platform and System Integration

### gui.impl.lobby.awards.prefetch.getGfImagePath

- Type: function
- Evidence Levels: CONFIRMED
- Signature: (imgPath)

**Attributes and Metadata (JSON):**

{
  "callable": true
}

**Additional Topics:** File System and Packages, User Interface

### gui.impl.lobby.awards.prefetch.getWebCache

- Type: function
- Evidence Levels: CONFIRMED
- Signature: ()

**Attributes and Metadata (JSON):**

{
  "callable": true
}

**Additional Topics:** User Interface

## Relationships

- gui.impl.lobby.awards.prefetch.WebImageHelper - **INHERITS** -> __builtin__.object (Runtime class __bases__)
- gui.impl.lobby.awards.prefetch.WebImageHelper - **DECLARES_METHOD** -> gui.impl.lobby.awards.prefetch.WebImageHelper._WebImageHelper__onTimer (Runtime class dictionary)
- gui.impl.lobby.awards.prefetch.WebImageHelper - **DECLARES_METHOD** -> gui.impl.lobby.awards.prefetch.WebImageHelper.getLocalPath (Runtime class dictionary)
- gui.impl.lobby.awards.prefetch.WebImageHelper - **DECLARES_METHOD** -> gui.impl.lobby.awards.prefetch.WebImageHelper._WebImageHelper__callMethod (Runtime class dictionary)
- gui.impl.lobby.awards.prefetch.WebImageHelper - **DECLARES_METHOD** -> gui.impl.lobby.awards.prefetch.WebImageHelper._WebImageHelper__stop (Runtime class dictionary)
- gui.impl.lobby.awards.prefetch - **IMPORTS** -> logging (Runtime module namespace reference)
- gui.impl.lobby.awards.prefetch._IPrefetcher - **INHERITS** -> __builtin__.object (Runtime class __bases__)
- gui.impl.lobby.awards.prefetch._IPrefetcher - **DECLARES_METHOD** -> gui.impl.lobby.awards.prefetch._IPrefetcher.prefetch (Runtime class dictionary)
- gui.impl.lobby.awards.prefetch.IPurchaseCache - **INHERITS** -> __builtin__.object (Runtime class __bases__)
- gui.impl.lobby.awards.prefetch.IPurchaseCache - **DECLARES_METHOD** -> gui.impl.lobby.awards.prefetch.IPurchaseCache.fini (Runtime class dictionary)
- gui.impl.lobby.awards.prefetch.IPurchaseCache - **DECLARES_METHOD** -> gui.impl.lobby.awards.prefetch.IPurchaseCache.getProductCode (Runtime class dictionary)
- gui.impl.lobby.awards.prefetch.IPurchaseCache - **DECLARES_METHOD** -> gui.impl.lobby.awards.prefetch.IPurchaseCache.init (Runtime class dictionary)
- gui.impl.lobby.awards.prefetch.IPurchaseCache - **DECLARES_METHOD** -> gui.impl.lobby.awards.prefetch.IPurchaseCache.canBeRequestedFromProduct (Runtime class dictionary)
- gui.impl.lobby.awards.prefetch.IPurchaseCache - **DECLARES_METHOD** -> gui.impl.lobby.awards.prefetch.IPurchaseCache.getCachedPurchase (Runtime class dictionary)
- gui.impl.lobby.awards.prefetch.IPurchaseCache - **DECLARES_METHOD** -> gui.impl.lobby.awards.prefetch.IPurchaseCache.requestPurchaseByID (Runtime class dictionary)
- gui.impl.lobby.awards.prefetch - **EXPOSES_RUNTIME_INSTANCE** -> BWLogging.BWLogger (Instance found in module global namespace)
- gui.impl.lobby.awards.prefetch - **IMPORTS** -> helpers.dependency (Runtime module namespace reference)
- gui.impl.lobby.awards.prefetch - **IMPORTS** -> typing (Runtime module namespace reference)
- gui.impl.lobby.awards.prefetch.SupportedTokenTypes - **INHERITS** -> shared_utils.CONST_CONTAINER (Runtime class __bases__)
- gui.impl.lobby.awards.prefetch.TokenDataPrefetcher - **INHERITS** -> gui.impl.lobby.awards.prefetch._IPrefetcher (Runtime class __bases__)
- gui.impl.lobby.awards.prefetch.TokenDataPrefetcher - **DECLARES_METHOD** -> gui.impl.lobby.awards.prefetch.TokenDataPrefetcher.prefetch (Runtime class dictionary)
- gui.impl.lobby.awards.prefetch.TokenDataPrefetcher - **DECLARES_METHOD** -> gui.impl.lobby.awards.prefetch.TokenDataPrefetcher.getImageData (Runtime class dictionary)