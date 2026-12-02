# gui.game_loading.resources.cdn.images

- **Source:** REPL
- **Source Status:** CONFIRMED
- **Topic:** Resources and Configuration
- **Identifier:** REPL://module/gui.game_loading.resources.cdn.images
- **Objects:** 30
- **Updated:** 2026-12-02 11:05:41

## Objects

### gui.game_loading.resources.cdn.images

- Type: module
- Evidence Levels: CONFIRMED

**Representation:**

scripts/client/gui/game_loading/resources/cdn/images.pyc

**Attributes and Metadata (JSON):**

{
  "attribute_count": 13, 
  "attribute_names": [
    "BaseResources", 
    "CdnImagesResources", 
    "GameLoadingCdnCacheMgr", 
    "LocalSlideModel", 
    "_logger", 
    "loggers", 
    "typing"
  ]
}

**Additional Topics:** Equipment and Consumables, User Interface

### gui.game_loading.resources.cdn.images.BaseResources

- Type: class
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "attribute_count": 9, 
  "attribute_names": [
    "destroy", 
    "get", 
    "onConnected", 
    "onDisconnected", 
    "reset"
  ], 
  "bases": [
    "__builtin__.object"
  ]
}

**Additional Topics:** Equipment and Consumables, User Interface

### gui.game_loading.resources.cdn.images.BaseResources.destroy

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, *args, **kwargs)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.game_loading.resources.cdn.images.BaseResources"
}

**Additional Topics:** Damage and Destruction, Equipment and Consumables, User Interface

### gui.game_loading.resources.cdn.images.BaseResources.get

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, *args, **kwargs)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.game_loading.resources.cdn.images.BaseResources"
}

**Additional Topics:** Equipment and Consumables, User Interface

### gui.game_loading.resources.cdn.images.BaseResources.onConnected

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, *args, **kwargs)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.game_loading.resources.cdn.images.BaseResources"
}

**Additional Topics:** Equipment and Consumables, User Interface

### gui.game_loading.resources.cdn.images.BaseResources.onDisconnected

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, *args, **kwargs)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.game_loading.resources.cdn.images.BaseResources"
}

**Additional Topics:** Equipment and Consumables, User Interface

### gui.game_loading.resources.cdn.images.BaseResources.reset

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, *args, **kwargs)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.game_loading.resources.cdn.images.BaseResources"
}

**Additional Topics:** Equipment and Consumables, User Interface

### gui.game_loading.resources.cdn.images.CdnImagesResources

- Type: class
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "attribute_count": 9, 
  "attribute_names": [
    "_cdnCacheMgr", 
    "destroy", 
    "get", 
    "onConnected", 
    "onDisconnected"
  ], 
  "bases": [
    "gui.game_loading.resources.base.BaseResources"
  ]
}

**Additional Topics:** Equipment and Consumables, User Interface

### gui.game_loading.resources.cdn.images.CdnImagesResources.destroy

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.game_loading.resources.cdn.images.CdnImagesResources"
}

**Additional Topics:** Damage and Destruction, Equipment and Consumables, User Interface

### gui.game_loading.resources.cdn.images.CdnImagesResources.get

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.game_loading.resources.cdn.images.CdnImagesResources"
}

**Additional Topics:** Equipment and Consumables, User Interface

### gui.game_loading.resources.cdn.images.CdnImagesResources.onConnected

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.game_loading.resources.cdn.images.CdnImagesResources"
}

**Additional Topics:** Equipment and Consumables, User Interface

### gui.game_loading.resources.cdn.images.CdnImagesResources.onDisconnected

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.game_loading.resources.cdn.images.CdnImagesResources"
}

**Additional Topics:** Equipment and Consumables, User Interface

### gui.game_loading.resources.cdn.images.GameLoadingCdnCacheMgr

- Type: class
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "attribute_count": 18, 
  "attribute_names": [
    "_DEFAULT_SYNC_TIMEOUT", 
    "_REQUEST_TIMEOUT", 
    "_createCache", 
    "_getCohort", 
    "_getExternalConfigUrl", 
    "_onItemsCacheUpdated", 
    "_onServerSettingsChanged", 
    "_onServerSettingsUpdated", 
    "_onSynced", 
    "_tryToDownload", 
    "destroy", 
    "nextSlide", 
    "onConnected", 
    "onDisconnected", 
    "stopSync"
  ], 
  "bases": [
    "web.cache.web_cache.BaseExternalCacheManager"
  ]
}

**Additional Topics:** Equipment and Consumables, User Interface

### gui.game_loading.resources.cdn.images.GameLoadingCdnCacheMgr._createCache

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.game_loading.resources.cdn.images.GameLoadingCdnCacheMgr"
}

**Additional Topics:** Equipment and Consumables, User Interface

### gui.game_loading.resources.cdn.images.GameLoadingCdnCacheMgr._getCohort

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.game_loading.resources.cdn.images.GameLoadingCdnCacheMgr"
}

**Additional Topics:** Equipment and Consumables, User Interface

### gui.game_loading.resources.cdn.images.GameLoadingCdnCacheMgr._getExternalConfigUrl

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.game_loading.resources.cdn.images.GameLoadingCdnCacheMgr"
}

### gui.game_loading.resources.cdn.images.GameLoadingCdnCacheMgr._onItemsCacheUpdated

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, *args, **kwargs)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.game_loading.resources.cdn.images.GameLoadingCdnCacheMgr"
}

**Additional Topics:** Equipment and Consumables, User Interface

### gui.game_loading.resources.cdn.images.GameLoadingCdnCacheMgr._onServerSettingsChanged

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, *args, **kwargs)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.game_loading.resources.cdn.images.GameLoadingCdnCacheMgr"
}

### gui.game_loading.resources.cdn.images.GameLoadingCdnCacheMgr._onServerSettingsUpdated

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, *args, **kwargs)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.game_loading.resources.cdn.images.GameLoadingCdnCacheMgr"
}

### gui.game_loading.resources.cdn.images.GameLoadingCdnCacheMgr._onSynced

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, result)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.game_loading.resources.cdn.images.GameLoadingCdnCacheMgr"
}

**Additional Topics:** Client-Server Communication, Equipment and Consumables, User Interface

### gui.game_loading.resources.cdn.images.GameLoadingCdnCacheMgr._tryToDownload

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, *args, **kwargs)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.game_loading.resources.cdn.images.GameLoadingCdnCacheMgr"
}

**Additional Topics:** Equipment and Consumables, User Interface

### gui.game_loading.resources.cdn.images.GameLoadingCdnCacheMgr.destroy

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.game_loading.resources.cdn.images.GameLoadingCdnCacheMgr"
}

**Additional Topics:** Damage and Destruction, Equipment and Consumables, User Interface

### gui.game_loading.resources.cdn.images.GameLoadingCdnCacheMgr.nextSlide

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.game_loading.resources.cdn.images.GameLoadingCdnCacheMgr"
}

**Additional Topics:** Equipment and Consumables, User Interface

### gui.game_loading.resources.cdn.images.GameLoadingCdnCacheMgr.onConnected

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.game_loading.resources.cdn.images.GameLoadingCdnCacheMgr"
}

**Additional Topics:** Equipment and Consumables, User Interface

### gui.game_loading.resources.cdn.images.GameLoadingCdnCacheMgr.onDisconnected

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.game_loading.resources.cdn.images.GameLoadingCdnCacheMgr"
}

**Additional Topics:** Equipment and Consumables, User Interface

### gui.game_loading.resources.cdn.images.GameLoadingCdnCacheMgr.stopSync

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, *args, **kwargs)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.game_loading.resources.cdn.images.GameLoadingCdnCacheMgr"
}

**Additional Topics:** Client-Server Communication, Equipment and Consumables, User Interface

### gui.game_loading.resources.cdn.images.LocalSlideModel

- Type: class
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "attribute_count": 7, 
  "attribute_names": [
    "_historyKey", 
    "historyKey", 
    "isDownloaded"
  ], 
  "bases": [
    "gui.game_loading.resources.models.LocalImageModel"
  ]
}

**Additional Topics:** Battle Modes and Scenarios, Equipment and Consumables, User Interface

### gui.game_loading.resources.cdn.images.LocalSlideModel.historyKey

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.game_loading.resources.cdn.images.LocalSlideModel"
}

**Additional Topics:** Battle Modes and Scenarios, Equipment and Consumables, User Interface

### gui.game_loading.resources.cdn.images.LocalSlideModel.isDownloaded

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (*args)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.game_loading.resources.cdn.images.LocalSlideModel"
}

**Additional Topics:** Battle Modes and Scenarios, Equipment and Consumables, User Interface

### gui.game_loading.resources.cdn.images._logger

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

**Additional Topics:** Equipment and Consumables, User Interface, Logging and Diagnostics

## Relationships

- gui.game_loading.resources.cdn.images - **IMPORTS** -> gui.game_loading.loggers (Runtime module namespace reference)
- gui.game_loading.resources.cdn.images.GameLoadingCdnCacheMgr - **INHERITS** -> web.cache.web_cache.BaseExternalCacheManager (Runtime class __bases__)
- gui.game_loading.resources.cdn.images.GameLoadingCdnCacheMgr - **DECLARES_METHOD** -> gui.game_loading.resources.cdn.images.GameLoadingCdnCacheMgr._createCache (Runtime class dictionary)
- gui.game_loading.resources.cdn.images.GameLoadingCdnCacheMgr - **DECLARES_METHOD** -> gui.game_loading.resources.cdn.images.GameLoadingCdnCacheMgr._getCohort (Runtime class dictionary)
- gui.game_loading.resources.cdn.images.GameLoadingCdnCacheMgr - **DECLARES_METHOD** -> gui.game_loading.resources.cdn.images.GameLoadingCdnCacheMgr._onServerSettingsUpdated (Runtime class dictionary)
- gui.game_loading.resources.cdn.images.GameLoadingCdnCacheMgr - **DECLARES_METHOD** -> gui.game_loading.resources.cdn.images.GameLoadingCdnCacheMgr._getExternalConfigUrl (Runtime class dictionary)
- gui.game_loading.resources.cdn.images.GameLoadingCdnCacheMgr - **DECLARES_METHOD** -> gui.game_loading.resources.cdn.images.GameLoadingCdnCacheMgr.onDisconnected (Runtime class dictionary)
- gui.game_loading.resources.cdn.images.GameLoadingCdnCacheMgr - **DECLARES_METHOD** -> gui.game_loading.resources.cdn.images.GameLoadingCdnCacheMgr.onConnected (Runtime class dictionary)
- gui.game_loading.resources.cdn.images.GameLoadingCdnCacheMgr - **DECLARES_METHOD** -> gui.game_loading.resources.cdn.images.GameLoadingCdnCacheMgr.stopSync (Runtime class dictionary)
- gui.game_loading.resources.cdn.images.GameLoadingCdnCacheMgr - **DECLARES_METHOD** -> gui.game_loading.resources.cdn.images.GameLoadingCdnCacheMgr._tryToDownload (Runtime class dictionary)
- gui.game_loading.resources.cdn.images.GameLoadingCdnCacheMgr - **DECLARES_METHOD** -> gui.game_loading.resources.cdn.images.GameLoadingCdnCacheMgr.nextSlide (Runtime class dictionary)
- gui.game_loading.resources.cdn.images.GameLoadingCdnCacheMgr - **DECLARES_METHOD** -> gui.game_loading.resources.cdn.images.GameLoadingCdnCacheMgr._onServerSettingsChanged (Runtime class dictionary)
- gui.game_loading.resources.cdn.images.GameLoadingCdnCacheMgr - **DECLARES_METHOD** -> gui.game_loading.resources.cdn.images.GameLoadingCdnCacheMgr.destroy (Runtime class dictionary)
- gui.game_loading.resources.cdn.images.GameLoadingCdnCacheMgr - **DECLARES_METHOD** -> gui.game_loading.resources.cdn.images.GameLoadingCdnCacheMgr._onSynced (Runtime class dictionary)
- gui.game_loading.resources.cdn.images.GameLoadingCdnCacheMgr - **DECLARES_METHOD** -> gui.game_loading.resources.cdn.images.GameLoadingCdnCacheMgr._onItemsCacheUpdated (Runtime class dictionary)
- gui.game_loading.resources.cdn.images - **EXPOSES_RUNTIME_INSTANCE** -> BWLogging.BWLogger (Instance found in module global namespace)
- gui.game_loading.resources.cdn.images.LocalSlideModel - **INHERITS** -> gui.game_loading.resources.models.LocalImageModel (Runtime class __bases__)
- gui.game_loading.resources.cdn.images.LocalSlideModel - **DECLARES_PROPERTY** -> gui.game_loading.resources.cdn.images.LocalSlideModel.historyKey (Runtime property descriptor)
- gui.game_loading.resources.cdn.images.LocalSlideModel - **DECLARES_METHOD** -> gui.game_loading.resources.cdn.images.LocalSlideModel.isDownloaded (Runtime class dictionary)
- gui.game_loading.resources.cdn.images - **IMPORTS** -> typing (Runtime module namespace reference)
- gui.game_loading.resources.cdn.images.CdnImagesResources - **INHERITS** -> gui.game_loading.resources.base.BaseResources (Runtime class __bases__)
- gui.game_loading.resources.cdn.images.CdnImagesResources - **DECLARES_METHOD** -> gui.game_loading.resources.cdn.images.CdnImagesResources.onDisconnected (Runtime class dictionary)
- gui.game_loading.resources.cdn.images.CdnImagesResources - **DECLARES_METHOD** -> gui.game_loading.resources.cdn.images.CdnImagesResources.get (Runtime class dictionary)
- gui.game_loading.resources.cdn.images.CdnImagesResources - **DECLARES_METHOD** -> gui.game_loading.resources.cdn.images.CdnImagesResources.destroy (Runtime class dictionary)
- gui.game_loading.resources.cdn.images.CdnImagesResources - **DECLARES_METHOD** -> gui.game_loading.resources.cdn.images.CdnImagesResources.onConnected (Runtime class dictionary)
- gui.game_loading.resources.cdn.images.BaseResources - **INHERITS** -> __builtin__.object (Runtime class __bases__)
- gui.game_loading.resources.cdn.images.BaseResources - **DECLARES_METHOD** -> gui.game_loading.resources.cdn.images.BaseResources.reset (Runtime class dictionary)
- gui.game_loading.resources.cdn.images.BaseResources - **DECLARES_METHOD** -> gui.game_loading.resources.cdn.images.BaseResources.get (Runtime class dictionary)
- gui.game_loading.resources.cdn.images.BaseResources - **DECLARES_METHOD** -> gui.game_loading.resources.cdn.images.BaseResources.onDisconnected (Runtime class dictionary)
- gui.game_loading.resources.cdn.images.BaseResources - **DECLARES_METHOD** -> gui.game_loading.resources.cdn.images.BaseResources.onConnected (Runtime class dictionary)
- gui.game_loading.resources.cdn.images.BaseResources - **DECLARES_METHOD** -> gui.game_loading.resources.cdn.images.BaseResources.destroy (Runtime class dictionary)