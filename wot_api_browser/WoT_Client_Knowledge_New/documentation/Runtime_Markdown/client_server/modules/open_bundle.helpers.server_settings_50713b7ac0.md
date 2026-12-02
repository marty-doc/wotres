# open_bundle.helpers.server_settings

- **Source:** REPL
- **Source Status:** CONFIRMED
- **Topic:** Client-Server Communication
- **Identifier:** REPL://module/open_bundle.helpers.server_settings
- **Objects:** 17
- **Updated:** 2026-12-02 11:22:22

## Objects

### open_bundle.helpers.server_settings

- Type: module
- Evidence Levels: CONFIRMED

**Representation:**

open_bundle/scripts/client/open_bundle/helpers/server_settings.pyc

**Attributes and Metadata (JSON):**

{
  "attribute_count": 17, 
  "attribute_names": [
    "BundleConfig", 
    "BundlesConfig", 
    "CellConfig", 
    "CoordinatesConfig", 
    "StepConfig", 
    "_logger", 
    "absolute_import", 
    "logging", 
    "makeTupleByDict", 
    "namedtuple", 
    "viewitems"
  ]
}

**Additional Topics:** Equipment and Consumables, Resources and Configuration, Store and Purchases, XML and Game Configuration

### open_bundle.helpers.server_settings.BundleConfig

- Type: class
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "attribute_count": 7, 
  "attribute_names": [
    "_BundleConfig__packCellConfigs", 
    "_BundleConfig__packStepConfigs", 
    "defaults"
  ], 
  "bases": [
    "open_bundle.helpers.server_settings._BundleConfig"
  ]
}

**Additional Topics:** Resources and Configuration, Equipment and Consumables, Store and Purchases, XML and Game Configuration

### open_bundle.helpers.server_settings.BundleConfig._BundleConfig__packCellConfigs

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (cls, data)

**Attributes and Metadata (JSON):**

{
  "owner_class": "open_bundle.helpers.server_settings.BundleConfig"
}

**Additional Topics:** Resources and Configuration, Equipment and Consumables, Store and Purchases, XML and Game Configuration

### open_bundle.helpers.server_settings.BundleConfig._BundleConfig__packStepConfigs

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (cls, data)

**Attributes and Metadata (JSON):**

{
  "owner_class": "open_bundle.helpers.server_settings.BundleConfig"
}

**Additional Topics:** Resources and Configuration, Equipment and Consumables, Store and Purchases, XML and Game Configuration

### open_bundle.helpers.server_settings.BundleConfig.defaults

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (cls)

**Attributes and Metadata (JSON):**

{
  "owner_class": "open_bundle.helpers.server_settings.BundleConfig"
}

**Additional Topics:** Resources and Configuration, Equipment and Consumables, Store and Purchases, XML and Game Configuration

### open_bundle.helpers.server_settings.BundlesConfig

- Type: class
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "attribute_count": 8, 
  "attribute_names": [
    "_BundlesConfig__bundles", 
    "getBundle", 
    "getBundleIDs", 
    "getBundles"
  ], 
  "bases": [
    "__builtin__.object"
  ]
}

**Additional Topics:** Resources and Configuration, Equipment and Consumables, Store and Purchases, XML and Game Configuration

### open_bundle.helpers.server_settings.BundlesConfig.getBundle

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, bundleID)

**Attributes and Metadata (JSON):**

{
  "owner_class": "open_bundle.helpers.server_settings.BundlesConfig"
}

**Additional Topics:** Resources and Configuration, Equipment and Consumables, Store and Purchases, XML and Game Configuration

### open_bundle.helpers.server_settings.BundlesConfig.getBundleIDs

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "open_bundle.helpers.server_settings.BundlesConfig"
}

**Additional Topics:** Resources and Configuration, Equipment and Consumables, Store and Purchases, XML and Game Configuration

### open_bundle.helpers.server_settings.BundlesConfig.getBundles

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "open_bundle.helpers.server_settings.BundlesConfig"
}

**Additional Topics:** Resources and Configuration, Equipment and Consumables, Store and Purchases, XML and Game Configuration

### open_bundle.helpers.server_settings.CellConfig

- Type: class
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "attribute_count": 5, 
  "attribute_names": [
    "_CellConfig__packCoordinatesConfig"
  ], 
  "bases": [
    "open_bundle.helpers.server_settings._CellConfig"
  ]
}

**Additional Topics:** Resources and Configuration, Equipment and Consumables, Store and Purchases, XML and Game Configuration

### open_bundle.helpers.server_settings.CellConfig._CellConfig__packCoordinatesConfig

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (cls, data)

**Attributes and Metadata (JSON):**

{
  "owner_class": "open_bundle.helpers.server_settings.CellConfig"
}

**Additional Topics:** Resources and Configuration, Equipment and Consumables, Store and Purchases, XML and Game Configuration

### open_bundle.helpers.server_settings.CoordinatesConfig

- Type: class
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "attribute_count": 4, 
  "attribute_names": [], 
  "bases": [
    "open_bundle.helpers.server_settings._CoordinatesConfig"
  ]
}

**Additional Topics:** Resources and Configuration, Equipment and Consumables, Store and Purchases, XML and Game Configuration

### open_bundle.helpers.server_settings.StepConfig

- Type: class
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "attribute_count": 4, 
  "attribute_names": [], 
  "bases": [
    "open_bundle.helpers.server_settings._StepConfig"
  ]
}

**Additional Topics:** Resources and Configuration, Equipment and Consumables, Store and Purchases, XML and Game Configuration

### open_bundle.helpers.server_settings._logger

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

**Additional Topics:** Equipment and Consumables, Logging and Diagnostics, Resources and Configuration, Store and Purchases

### open_bundle.helpers.server_settings.makeTupleByDict

- Type: function
- Evidence Levels: CONFIRMED
- Signature: (ntClass, data)

**Attributes and Metadata (JSON):**

{
  "callable": true
}

**Additional Topics:** Equipment and Consumables, Resources and Configuration, Store and Purchases, XML and Game Configuration

### open_bundle.helpers.server_settings.namedtuple

- Type: function
- Evidence Levels: CONFIRMED
- Signature: (*args, **kwargs)

**Attributes and Metadata (JSON):**

{
  "callable": true
}

**Additional Topics:** Equipment and Consumables, Resources and Configuration, Store and Purchases, XML and Game Configuration

### open_bundle.helpers.server_settings.viewitems

- Type: function
- Evidence Levels: CONFIRMED
- Signature: (obj, **kwargs)

**Attributes and Metadata (JSON):**

{
  "callable": true
}

**Additional Topics:** Equipment and Consumables, User Interface, Resources and Configuration, Store and Purchases

## Relationships

- open_bundle.helpers.server_settings - **IMPORTS** -> logging (Runtime module namespace reference)
- open_bundle.helpers.server_settings - **EXPOSES_RUNTIME_INSTANCE** -> BWLogging.BWLogger (Instance found in module global namespace)
- open_bundle.helpers.server_settings.BundlesConfig - **INHERITS** -> __builtin__.object (Runtime class __bases__)
- open_bundle.helpers.server_settings.BundlesConfig - **DECLARES_METHOD** -> open_bundle.helpers.server_settings.BundlesConfig.getBundles (Runtime class dictionary)
- open_bundle.helpers.server_settings.BundlesConfig - **DECLARES_METHOD** -> open_bundle.helpers.server_settings.BundlesConfig.getBundleIDs (Runtime class dictionary)
- open_bundle.helpers.server_settings.BundlesConfig - **DECLARES_METHOD** -> open_bundle.helpers.server_settings.BundlesConfig.getBundle (Runtime class dictionary)
- open_bundle.helpers.server_settings.StepConfig - **INHERITS** -> open_bundle.helpers.server_settings._StepConfig (Runtime class __bases__)
- open_bundle.helpers.server_settings.CoordinatesConfig - **INHERITS** -> open_bundle.helpers.server_settings._CoordinatesConfig (Runtime class __bases__)
- open_bundle.helpers.server_settings.BundleConfig - **INHERITS** -> open_bundle.helpers.server_settings._BundleConfig (Runtime class __bases__)
- open_bundle.helpers.server_settings.BundleConfig - **DECLARES_METHOD** -> open_bundle.helpers.server_settings.BundleConfig.defaults (Runtime class dictionary)
- open_bundle.helpers.server_settings.BundleConfig - **DECLARES_METHOD** -> open_bundle.helpers.server_settings.BundleConfig._BundleConfig__packStepConfigs (Runtime class dictionary)
- open_bundle.helpers.server_settings.BundleConfig - **DECLARES_METHOD** -> open_bundle.helpers.server_settings.BundleConfig._BundleConfig__packCellConfigs (Runtime class dictionary)
- open_bundle.helpers.server_settings.CellConfig - **INHERITS** -> open_bundle.helpers.server_settings._CellConfig (Runtime class __bases__)
- open_bundle.helpers.server_settings.CellConfig - **DECLARES_METHOD** -> open_bundle.helpers.server_settings.CellConfig._CellConfig__packCoordinatesConfig (Runtime class dictionary)