# gui.game_control.wot_plus.service_record_customization.models

- **Source:** REPL
- **Source Status:** CONFIRMED
- **Topic:** Battle Modes and Scenarios
- **Identifier:** REPL://module/gui.game_control.wot_plus.service_record_customization.models
- **Objects:** 46
- **Updated:** 2026-12-02 11:05:36

## Objects

### gui.game_control.wot_plus.service_record_customization.models

- Type: module
- Evidence Levels: CONFIRMED

**Representation:**

scripts/client/gui/game_control/wot_plus/service_record_customization/models.pyc

**Attributes and Metadata (JSON):**

{
  "attribute_count": 34, 
  "attribute_names": [
    "BackgroundModel", 
    "BackgroundModelLocal", 
    "ConfigModel", 
    "Model", 
    "ResMgr", 
    "RibbonModel", 
    "RibbonUrls", 
    "RibbonUrlsLocal", 
    "_logger", 
    "absolute_import", 
    "backgroundLocalSchema", 
    "backgroundSchema", 
    "configSchema", 
    "createConfigModel", 
    "createLocalConfigModel", 
    "fields", 
    "generateKey", 
    "getClientLanguage", 
    "getGfImagePath", 
    "localConfigSchema", 
    "logging", 
    "ribbonLocalSchema", 
    "ribbonSchema", 
    "ribbonUrlsLocalSchema", 
    "ribbonUrlsSchema", 
    "schemas", 
    "typing", 
    "validate"
  ]
}

**Additional Topics:** Vehicle Customization, Equipment and Consumables, User Interface, Hangar and Garage

### gui.game_control.wot_plus.service_record_customization.models.BackgroundModel

- Type: class
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "attribute_count": 17, 
  "attribute_names": [
    "_fileCache", 
    "_langCode", 
    "_loadLocalizationText", 
    "_localizationText", 
    "_urlHash", 
    "getAsset", 
    "getLocalization", 
    "id", 
    "isDownloaded", 
    "localization", 
    "name", 
    "setFileCache", 
    "url"
  ], 
  "bases": [
    "dict2model.models.Model"
  ]
}

**Additional Topics:** Vehicle Customization, Equipment and Consumables, User Interface, Hangar and Garage

### gui.game_control.wot_plus.service_record_customization.models.BackgroundModel._loadLocalizationText

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.game_control.wot_plus.service_record_customization.models.BackgroundModel"
}

**Additional Topics:** Localization and Text, Vehicle Customization, Equipment and Consumables, User Interface

### gui.game_control.wot_plus.service_record_customization.models.BackgroundModel.getAsset

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.game_control.wot_plus.service_record_customization.models.BackgroundModel"
}

**Additional Topics:** Vehicle Customization, Equipment and Consumables, User Interface, Hangar and Garage

### gui.game_control.wot_plus.service_record_customization.models.BackgroundModel.getLocalization

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.game_control.wot_plus.service_record_customization.models.BackgroundModel"
}

**Additional Topics:** Vehicle Customization, Equipment and Consumables, User Interface, Hangar and Garage

### gui.game_control.wot_plus.service_record_customization.models.BackgroundModel.isDownloaded

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.game_control.wot_plus.service_record_customization.models.BackgroundModel"
}

**Additional Topics:** Vehicle Customization, Equipment and Consumables, User Interface, Hangar and Garage

### gui.game_control.wot_plus.service_record_customization.models.BackgroundModel.setFileCache

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, fileCache)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.game_control.wot_plus.service_record_customization.models.BackgroundModel"
}

**Additional Topics:** Vehicle Customization, Equipment and Consumables, User Interface, Hangar and Garage

### gui.game_control.wot_plus.service_record_customization.models.BackgroundModelLocal

- Type: class
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "attribute_count": 8, 
  "attribute_names": [
    "getAsset", 
    "getLocalization", 
    "isDownloaded", 
    "setFileCache"
  ], 
  "bases": [
    "gui.game_control.wot_plus.service_record_customization.models.BackgroundModel"
  ]
}

**Additional Topics:** Vehicle Customization, Equipment and Consumables, User Interface, Hangar and Garage

### gui.game_control.wot_plus.service_record_customization.models.BackgroundModelLocal.getAsset

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.game_control.wot_plus.service_record_customization.models.BackgroundModelLocal"
}

**Additional Topics:** Vehicle Customization, Equipment and Consumables, User Interface, Hangar and Garage

### gui.game_control.wot_plus.service_record_customization.models.BackgroundModelLocal.getLocalization

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.game_control.wot_plus.service_record_customization.models.BackgroundModelLocal"
}

**Additional Topics:** Vehicle Customization, Equipment and Consumables, User Interface, Hangar and Garage

### gui.game_control.wot_plus.service_record_customization.models.BackgroundModelLocal.isDownloaded

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.game_control.wot_plus.service_record_customization.models.BackgroundModelLocal"
}

**Additional Topics:** Vehicle Customization, Equipment and Consumables, User Interface, Hangar and Garage

### gui.game_control.wot_plus.service_record_customization.models.BackgroundModelLocal.setFileCache

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, fileCache)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.game_control.wot_plus.service_record_customization.models.BackgroundModelLocal"
}

**Additional Topics:** Vehicle Customization, Equipment and Consumables, User Interface, Hangar and Garage

### gui.game_control.wot_plus.service_record_customization.models.ConfigModel

- Type: class
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "attribute_count": 15, 
  "attribute_names": [
    "_backgroundIDsMap", 
    "_fileCache", 
    "_ribbonURLs", 
    "_ribbonsIDsMap", 
    "_setFileCacheForChildren", 
    "backgrounds", 
    "getBackground", 
    "getRibbon", 
    "ribbonURLs", 
    "ribbons", 
    "setFileCache"
  ], 
  "bases": [
    "dict2model.models.Model"
  ]
}

**Additional Topics:** Vehicle Customization, Equipment and Consumables, User Interface, Hangar and Garage

### gui.game_control.wot_plus.service_record_customization.models.ConfigModel._setFileCacheForChildren

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, fileCache)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.game_control.wot_plus.service_record_customization.models.ConfigModel"
}

**Additional Topics:** Vehicle Customization, Equipment and Consumables, User Interface, Hangar and Garage

### gui.game_control.wot_plus.service_record_customization.models.ConfigModel.getBackground

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, id_)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.game_control.wot_plus.service_record_customization.models.ConfigModel"
}

**Additional Topics:** Vehicle Customization, Equipment and Consumables, User Interface, Hangar and Garage

### gui.game_control.wot_plus.service_record_customization.models.ConfigModel.getRibbon

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, id_)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.game_control.wot_plus.service_record_customization.models.ConfigModel"
}

**Additional Topics:** Vehicle Customization, Equipment and Consumables, User Interface, Hangar and Garage

### gui.game_control.wot_plus.service_record_customization.models.ConfigModel.ribbonURLs

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.game_control.wot_plus.service_record_customization.models.ConfigModel"
}

**Additional Topics:** Vehicle Customization, Equipment and Consumables, User Interface, Hangar and Garage

### gui.game_control.wot_plus.service_record_customization.models.ConfigModel.setFileCache

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, fileCache)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.game_control.wot_plus.service_record_customization.models.ConfigModel"
}

**Additional Topics:** Vehicle Customization, Equipment and Consumables, User Interface, Hangar and Garage

### gui.game_control.wot_plus.service_record_customization.models.Model

- Type: class
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "attribute_count": 7, 
  "attribute_names": [
    "_reprArgs", 
    "toDict"
  ], 
  "bases": [
    "__builtin__.object"
  ]
}

**Additional Topics:** Vehicle Customization, Equipment and Consumables, User Interface, Hangar and Garage

### gui.game_control.wot_plus.service_record_customization.models.Model._reprArgs

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.game_control.wot_plus.service_record_customization.models.Model"
}

**Additional Topics:** Vehicle Customization, Equipment and Consumables, User Interface, Hangar and Garage

### gui.game_control.wot_plus.service_record_customization.models.Model.toDict

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.game_control.wot_plus.service_record_customization.models.Model"
}

**Additional Topics:** Vehicle Customization, Equipment and Consumables, User Interface, Hangar and Garage

### gui.game_control.wot_plus.service_record_customization.models.RibbonModel

- Type: class
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "attribute_count": 11, 
  "attribute_names": [
    "_urls", 
    "allURLs", 
    "id", 
    "isDownloaded", 
    "name", 
    "setFileCache", 
    "urls"
  ], 
  "bases": [
    "dict2model.models.Model"
  ]
}

**Additional Topics:** Vehicle Customization, Equipment and Consumables, User Interface, Hangar and Garage

### gui.game_control.wot_plus.service_record_customization.models.RibbonModel.allURLs

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.game_control.wot_plus.service_record_customization.models.RibbonModel"
}

**Additional Topics:** Vehicle Customization, Equipment and Consumables, User Interface, Hangar and Garage

### gui.game_control.wot_plus.service_record_customization.models.RibbonModel.isDownloaded

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.game_control.wot_plus.service_record_customization.models.RibbonModel"
}

**Additional Topics:** Vehicle Customization, Equipment and Consumables, User Interface, Hangar and Garage

### gui.game_control.wot_plus.service_record_customization.models.RibbonModel.setFileCache

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, fileCache)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.game_control.wot_plus.service_record_customization.models.RibbonModel"
}

**Additional Topics:** Vehicle Customization, Equipment and Consumables, User Interface, Hangar and Garage

### gui.game_control.wot_plus.service_record_customization.models.RibbonUrls

- Type: class
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "attribute_count": 17, 
  "attribute_names": [
    "_fileCache", 
    "_getGFPath", 
    "_urlHashes", 
    "base", 
    "getBaseAsset", 
    "getIconAsset", 
    "getLargeAsset", 
    "getSmallAsset", 
    "icon", 
    "isDownloaded", 
    "large", 
    "setFileCache", 
    "small"
  ], 
  "bases": [
    "dict2model.models.Model"
  ]
}

**Additional Topics:** Vehicle Customization, Equipment and Consumables, User Interface, Hangar and Garage

### gui.game_control.wot_plus.service_record_customization.models.RibbonUrls._getGFPath

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, url)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.game_control.wot_plus.service_record_customization.models.RibbonUrls"
}

**Additional Topics:** Vehicle Customization, Equipment and Consumables, File System and Packages, User Interface

### gui.game_control.wot_plus.service_record_customization.models.RibbonUrls.getBaseAsset

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.game_control.wot_plus.service_record_customization.models.RibbonUrls"
}

**Additional Topics:** Vehicle Customization, Equipment and Consumables, User Interface, Hangar and Garage

### gui.game_control.wot_plus.service_record_customization.models.RibbonUrls.getIconAsset

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.game_control.wot_plus.service_record_customization.models.RibbonUrls"
}

**Additional Topics:** Vehicle Customization, Equipment and Consumables, User Interface, Hangar and Garage

### gui.game_control.wot_plus.service_record_customization.models.RibbonUrls.getLargeAsset

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.game_control.wot_plus.service_record_customization.models.RibbonUrls"
}

**Additional Topics:** Vehicle Customization, Equipment and Consumables, User Interface, Hangar and Garage

### gui.game_control.wot_plus.service_record_customization.models.RibbonUrls.getSmallAsset

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.game_control.wot_plus.service_record_customization.models.RibbonUrls"
}

**Additional Topics:** Vehicle Customization, Equipment and Consumables, User Interface, Hangar and Garage

### gui.game_control.wot_plus.service_record_customization.models.RibbonUrls.isDownloaded

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.game_control.wot_plus.service_record_customization.models.RibbonUrls"
}

**Additional Topics:** Vehicle Customization, Equipment and Consumables, User Interface, Hangar and Garage

### gui.game_control.wot_plus.service_record_customization.models.RibbonUrls.setFileCache

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, fileCache)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.game_control.wot_plus.service_record_customization.models.RibbonUrls"
}

**Additional Topics:** Vehicle Customization, Equipment and Consumables, User Interface, Hangar and Garage

### gui.game_control.wot_plus.service_record_customization.models.RibbonUrlsLocal

- Type: class
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "attribute_count": 10, 
  "attribute_names": [
    "getBaseAsset", 
    "getIconAsset", 
    "getLargeAsset", 
    "getSmallAsset", 
    "isDownloaded", 
    "setFileCache"
  ], 
  "bases": [
    "gui.game_control.wot_plus.service_record_customization.models.RibbonUrls"
  ]
}

**Additional Topics:** Vehicle Customization, Equipment and Consumables, User Interface, Hangar and Garage

### gui.game_control.wot_plus.service_record_customization.models.RibbonUrlsLocal.getBaseAsset

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.game_control.wot_plus.service_record_customization.models.RibbonUrlsLocal"
}

**Additional Topics:** Vehicle Customization, Equipment and Consumables, User Interface, Hangar and Garage

### gui.game_control.wot_plus.service_record_customization.models.RibbonUrlsLocal.getIconAsset

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.game_control.wot_plus.service_record_customization.models.RibbonUrlsLocal"
}

**Additional Topics:** Vehicle Customization, Equipment and Consumables, User Interface, Hangar and Garage

### gui.game_control.wot_plus.service_record_customization.models.RibbonUrlsLocal.getLargeAsset

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.game_control.wot_plus.service_record_customization.models.RibbonUrlsLocal"
}

**Additional Topics:** Vehicle Customization, Equipment and Consumables, User Interface, Hangar and Garage

### gui.game_control.wot_plus.service_record_customization.models.RibbonUrlsLocal.getSmallAsset

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.game_control.wot_plus.service_record_customization.models.RibbonUrlsLocal"
}

**Additional Topics:** Vehicle Customization, Equipment and Consumables, User Interface, Hangar and Garage

### gui.game_control.wot_plus.service_record_customization.models.RibbonUrlsLocal.isDownloaded

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.game_control.wot_plus.service_record_customization.models.RibbonUrlsLocal"
}

**Additional Topics:** Vehicle Customization, Equipment and Consumables, User Interface, Hangar and Garage

### gui.game_control.wot_plus.service_record_customization.models.RibbonUrlsLocal.setFileCache

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, fileCache)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.game_control.wot_plus.service_record_customization.models.RibbonUrlsLocal"
}

**Additional Topics:** Vehicle Customization, Equipment and Consumables, User Interface, Hangar and Garage

### gui.game_control.wot_plus.service_record_customization.models._logger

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

**Additional Topics:** Vehicle Customization, Equipment and Consumables, User Interface, Hangar and Garage

### gui.game_control.wot_plus.service_record_customization.models.createConfigModel

- Type: function
- Evidence Levels: CONFIRMED
- Signature: (rawData)

**Attributes and Metadata (JSON):**

{
  "callable": true
}

**Additional Topics:** Vehicle Customization, Equipment and Consumables, User Interface, Hangar and Garage

### gui.game_control.wot_plus.service_record_customization.models.createLocalConfigModel

- Type: function
- Evidence Levels: CONFIRMED
- Signature: (rawData)

**Attributes and Metadata (JSON):**

{
  "callable": true
}

**Additional Topics:** Vehicle Customization, Equipment and Consumables, User Interface, Hangar and Garage

### gui.game_control.wot_plus.service_record_customization.models.generateKey

- Type: function
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "callable": true
}

**Additional Topics:** Vehicle Customization, Equipment and Consumables, User Interface, Hangar and Garage

### gui.game_control.wot_plus.service_record_customization.models.getClientLanguage

- Type: function
- Evidence Levels: CONFIRMED
- Signature: ()

**Attributes and Metadata (JSON):**

{
  "callable": true
}

**Additional Topics:** Client-Server Communication, Vehicle Customization, Equipment and Consumables, User Interface

### gui.game_control.wot_plus.service_record_customization.models.getGfImagePath

- Type: function
- Evidence Levels: CONFIRMED
- Signature: (imgPath)

**Attributes and Metadata (JSON):**

{
  "callable": true
}

**Additional Topics:** Vehicle Customization, Equipment and Consumables, File System and Packages, User Interface

## Relationships

- gui.game_control.wot_plus.service_record_customization.models.RibbonUrls - **INHERITS** -> dict2model.models.Model (Runtime class __bases__)
- gui.game_control.wot_plus.service_record_customization.models.RibbonUrls - **DECLARES_METHOD** -> gui.game_control.wot_plus.service_record_customization.models.RibbonUrls.setFileCache (Runtime class dictionary)
- gui.game_control.wot_plus.service_record_customization.models.RibbonUrls - **DECLARES_METHOD** -> gui.game_control.wot_plus.service_record_customization.models.RibbonUrls._getGFPath (Runtime class dictionary)
- gui.game_control.wot_plus.service_record_customization.models.RibbonUrls - **DECLARES_METHOD** -> gui.game_control.wot_plus.service_record_customization.models.RibbonUrls.getSmallAsset (Runtime class dictionary)
- gui.game_control.wot_plus.service_record_customization.models.RibbonUrls - **DECLARES_METHOD** -> gui.game_control.wot_plus.service_record_customization.models.RibbonUrls.isDownloaded (Runtime class dictionary)
- gui.game_control.wot_plus.service_record_customization.models.RibbonUrls - **DECLARES_METHOD** -> gui.game_control.wot_plus.service_record_customization.models.RibbonUrls.getBaseAsset (Runtime class dictionary)
- gui.game_control.wot_plus.service_record_customization.models.RibbonUrls - **DECLARES_METHOD** -> gui.game_control.wot_plus.service_record_customization.models.RibbonUrls.getLargeAsset (Runtime class dictionary)
- gui.game_control.wot_plus.service_record_customization.models.RibbonUrls - **DECLARES_METHOD** -> gui.game_control.wot_plus.service_record_customization.models.RibbonUrls.getIconAsset (Runtime class dictionary)
- gui.game_control.wot_plus.service_record_customization.models.RibbonUrlsLocal - **INHERITS** -> gui.game_control.wot_plus.service_record_customization.models.RibbonUrls (Runtime class __bases__)
- gui.game_control.wot_plus.service_record_customization.models.RibbonUrlsLocal - **DECLARES_METHOD** -> gui.game_control.wot_plus.service_record_customization.models.RibbonUrlsLocal.setFileCache (Runtime class dictionary)
- gui.game_control.wot_plus.service_record_customization.models.RibbonUrlsLocal - **DECLARES_METHOD** -> gui.game_control.wot_plus.service_record_customization.models.RibbonUrlsLocal.getSmallAsset (Runtime class dictionary)
- gui.game_control.wot_plus.service_record_customization.models.RibbonUrlsLocal - **DECLARES_METHOD** -> gui.game_control.wot_plus.service_record_customization.models.RibbonUrlsLocal.isDownloaded (Runtime class dictionary)
- gui.game_control.wot_plus.service_record_customization.models.RibbonUrlsLocal - **DECLARES_METHOD** -> gui.game_control.wot_plus.service_record_customization.models.RibbonUrlsLocal.getBaseAsset (Runtime class dictionary)
- gui.game_control.wot_plus.service_record_customization.models.RibbonUrlsLocal - **DECLARES_METHOD** -> gui.game_control.wot_plus.service_record_customization.models.RibbonUrlsLocal.getLargeAsset (Runtime class dictionary)
- gui.game_control.wot_plus.service_record_customization.models.RibbonUrlsLocal - **DECLARES_METHOD** -> gui.game_control.wot_plus.service_record_customization.models.RibbonUrlsLocal.getIconAsset (Runtime class dictionary)
- gui.game_control.wot_plus.service_record_customization.models.ConfigModel - **INHERITS** -> dict2model.models.Model (Runtime class __bases__)
- gui.game_control.wot_plus.service_record_customization.models.ConfigModel - **DECLARES_METHOD** -> gui.game_control.wot_plus.service_record_customization.models.ConfigModel.setFileCache (Runtime class dictionary)
- gui.game_control.wot_plus.service_record_customization.models.ConfigModel - **DECLARES_METHOD** -> gui.game_control.wot_plus.service_record_customization.models.ConfigModel.getRibbon (Runtime class dictionary)
- gui.game_control.wot_plus.service_record_customization.models.ConfigModel - **DECLARES_METHOD** -> gui.game_control.wot_plus.service_record_customization.models.ConfigModel._setFileCacheForChildren (Runtime class dictionary)
- gui.game_control.wot_plus.service_record_customization.models.ConfigModel - **DECLARES_PROPERTY** -> gui.game_control.wot_plus.service_record_customization.models.ConfigModel.ribbonURLs (Runtime property descriptor)
- gui.game_control.wot_plus.service_record_customization.models.ConfigModel - **DECLARES_METHOD** -> gui.game_control.wot_plus.service_record_customization.models.ConfigModel.getBackground (Runtime class dictionary)
- gui.game_control.wot_plus.service_record_customization.models.BackgroundModelLocal - **INHERITS** -> gui.game_control.wot_plus.service_record_customization.models.BackgroundModel (Runtime class __bases__)
- gui.game_control.wot_plus.service_record_customization.models.BackgroundModelLocal - **DECLARES_METHOD** -> gui.game_control.wot_plus.service_record_customization.models.BackgroundModelLocal.getLocalization (Runtime class dictionary)
- gui.game_control.wot_plus.service_record_customization.models.BackgroundModelLocal - **DECLARES_METHOD** -> gui.game_control.wot_plus.service_record_customization.models.BackgroundModelLocal.setFileCache (Runtime class dictionary)
- gui.game_control.wot_plus.service_record_customization.models.BackgroundModelLocal - **DECLARES_METHOD** -> gui.game_control.wot_plus.service_record_customization.models.BackgroundModelLocal.getAsset (Runtime class dictionary)
- gui.game_control.wot_plus.service_record_customization.models.BackgroundModelLocal - **DECLARES_METHOD** -> gui.game_control.wot_plus.service_record_customization.models.BackgroundModelLocal.isDownloaded (Runtime class dictionary)
- gui.game_control.wot_plus.service_record_customization.models - **IMPORTS** -> dict2model.validate (Runtime module namespace reference)
- gui.game_control.wot_plus.service_record_customization.models.Model - **INHERITS** -> __builtin__.object (Runtime class __bases__)
- gui.game_control.wot_plus.service_record_customization.models.Model - **DECLARES_METHOD** -> gui.game_control.wot_plus.service_record_customization.models.Model._reprArgs (Runtime class dictionary)
- gui.game_control.wot_plus.service_record_customization.models.Model - **DECLARES_METHOD** -> gui.game_control.wot_plus.service_record_customization.models.Model.toDict (Runtime class dictionary)
- gui.game_control.wot_plus.service_record_customization.models - **IMPORTS** -> dict2model.schemas (Runtime module namespace reference)
- gui.game_control.wot_plus.service_record_customization.models - **IMPORTS** -> logging (Runtime module namespace reference)
- gui.game_control.wot_plus.service_record_customization.models - **IMPORTS** -> dict2model.fields (Runtime module namespace reference)
- gui.game_control.wot_plus.service_record_customization.models - **IMPORTS** -> ResMgr (Runtime module namespace reference)
- gui.game_control.wot_plus.service_record_customization.models - **EXPOSES_RUNTIME_INSTANCE** -> BWLogging.BWLogger (Instance found in module global namespace)
- gui.game_control.wot_plus.service_record_customization.models.BackgroundModel - **INHERITS** -> dict2model.models.Model (Runtime class __bases__)
- gui.game_control.wot_plus.service_record_customization.models.BackgroundModel - **DECLARES_METHOD** -> gui.game_control.wot_plus.service_record_customization.models.BackgroundModel.setFileCache (Runtime class dictionary)
- gui.game_control.wot_plus.service_record_customization.models.BackgroundModel - **DECLARES_METHOD** -> gui.game_control.wot_plus.service_record_customization.models.BackgroundModel.getAsset (Runtime class dictionary)
- gui.game_control.wot_plus.service_record_customization.models.BackgroundModel - **DECLARES_METHOD** -> gui.game_control.wot_plus.service_record_customization.models.BackgroundModel.isDownloaded (Runtime class dictionary)
- gui.game_control.wot_plus.service_record_customization.models.BackgroundModel - **DECLARES_METHOD** -> gui.game_control.wot_plus.service_record_customization.models.BackgroundModel.getLocalization (Runtime class dictionary)
- gui.game_control.wot_plus.service_record_customization.models.BackgroundModel - **DECLARES_METHOD** -> gui.game_control.wot_plus.service_record_customization.models.BackgroundModel._loadLocalizationText (Runtime class dictionary)
- gui.game_control.wot_plus.service_record_customization.models - **IMPORTS** -> typing (Runtime module namespace reference)
- gui.game_control.wot_plus.service_record_customization.models.RibbonModel - **INHERITS** -> dict2model.models.Model (Runtime class __bases__)
- gui.game_control.wot_plus.service_record_customization.models.RibbonModel - **DECLARES_PROPERTY** -> gui.game_control.wot_plus.service_record_customization.models.RibbonModel.allURLs (Runtime property descriptor)
- gui.game_control.wot_plus.service_record_customization.models.RibbonModel - **DECLARES_METHOD** -> gui.game_control.wot_plus.service_record_customization.models.RibbonModel.setFileCache (Runtime class dictionary)
- gui.game_control.wot_plus.service_record_customization.models.RibbonModel - **DECLARES_METHOD** -> gui.game_control.wot_plus.service_record_customization.models.RibbonModel.isDownloaded (Runtime class dictionary)