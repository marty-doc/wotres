# open_bundle.helpers.resources

- **Source:** REPL
- **Source Status:** CONFIRMED
- **Topic:** Resources and Configuration
- **Identifier:** REPL://module/open_bundle.helpers.resources
- **Objects:** 26
- **Updated:** 2026-12-02 11:22:22

## Objects

### open_bundle.helpers.resources

- Type: module
- Evidence Levels: CONFIRMED

**Representation:**

open_bundle/scripts/client/open_bundle/helpers/resources.pyc

**Attributes and Metadata (JSON):**

{
  "attribute_count": 19, 
  "attribute_names": [
    "IOpenBundleController", 
    "OPEN_BUNDLE_ENTRY_POINT_NAME", 
    "R", 
    "_DEFAULT_BUNDLE_TYPE", 
    "_IMAGES_PATH_PREFIX", 
    "_TEXT_PATH_PREFIX", 
    "_getResourceFromPath", 
    "absolute_import", 
    "dependency", 
    "getBannerImagesPath", 
    "getDefaultTextResource", 
    "getTextResource", 
    "typing"
  ]
}

**Additional Topics:** Equipment and Consumables, Store and Purchases

### open_bundle.helpers.resources.IOpenBundleController

- Type: class
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "attribute_count": 19, 
  "attribute_names": [
    "bundleIDs", 
    "config", 
    "getBonusPriority", 
    "getBundle", 
    "getBundleTimeLeft", 
    "getCellBonusInfo", 
    "getReceivedCells", 
    "isAllBundleCellsReceived", 
    "isBonusVisible", 
    "isBundleActive", 
    "isEnabled", 
    "isRandomPrb", 
    "isRareCell", 
    "isUnicNotificationCell", 
    "onSettingsChanged", 
    "onStatusChanged", 
    "selectRandomBattle"
  ], 
  "bases": [
    "skeletons.gui.game_control.IGameController"
  ]
}

**Additional Topics:** Entities and Components, Equipment and Consumables, Store and Purchases

### open_bundle.helpers.resources.IOpenBundleController.bundleIDs

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "open_bundle.helpers.resources.IOpenBundleController"
}

**Additional Topics:** Entities and Components, Equipment and Consumables, Store and Purchases

### open_bundle.helpers.resources.IOpenBundleController.config

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "open_bundle.helpers.resources.IOpenBundleController"
}

### open_bundle.helpers.resources.IOpenBundleController.getBonusPriority

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, bonus)

**Attributes and Metadata (JSON):**

{
  "owner_class": "open_bundle.helpers.resources.IOpenBundleController"
}

**Additional Topics:** Entities and Components, Equipment and Consumables, Store and Purchases

### open_bundle.helpers.resources.IOpenBundleController.getBundle

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, bundleID)

**Attributes and Metadata (JSON):**

{
  "owner_class": "open_bundle.helpers.resources.IOpenBundleController"
}

**Additional Topics:** Entities and Components, Equipment and Consumables, Store and Purchases

### open_bundle.helpers.resources.IOpenBundleController.getBundleTimeLeft

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, bundleID)

**Attributes and Metadata (JSON):**

{
  "owner_class": "open_bundle.helpers.resources.IOpenBundleController"
}

**Additional Topics:** Entities and Components, Equipment and Consumables, Store and Purchases

### open_bundle.helpers.resources.IOpenBundleController.getCellBonusInfo

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, bundleID, cellName)

**Attributes and Metadata (JSON):**

{
  "owner_class": "open_bundle.helpers.resources.IOpenBundleController"
}

**Additional Topics:** Entities and Components, Equipment and Consumables, Store and Purchases

### open_bundle.helpers.resources.IOpenBundleController.getReceivedCells

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, bundleID)

**Attributes and Metadata (JSON):**

{
  "owner_class": "open_bundle.helpers.resources.IOpenBundleController"
}

**Additional Topics:** Entities and Components, Equipment and Consumables, Store and Purchases

### open_bundle.helpers.resources.IOpenBundleController.isAllBundleCellsReceived

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, bundleID)

**Attributes and Metadata (JSON):**

{
  "owner_class": "open_bundle.helpers.resources.IOpenBundleController"
}

**Additional Topics:** Entities and Components, Equipment and Consumables, Store and Purchases

### open_bundle.helpers.resources.IOpenBundleController.isBonusVisible

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, bonus)

**Attributes and Metadata (JSON):**

{
  "owner_class": "open_bundle.helpers.resources.IOpenBundleController"
}

**Additional Topics:** Entities and Components, Equipment and Consumables, Store and Purchases

### open_bundle.helpers.resources.IOpenBundleController.isBundleActive

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, bundleID)

**Attributes and Metadata (JSON):**

{
  "owner_class": "open_bundle.helpers.resources.IOpenBundleController"
}

**Additional Topics:** Entities and Components, Equipment and Consumables, Store and Purchases

### open_bundle.helpers.resources.IOpenBundleController.isEnabled

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, bundleID)

**Attributes and Metadata (JSON):**

{
  "owner_class": "open_bundle.helpers.resources.IOpenBundleController"
}

**Additional Topics:** Entities and Components, Equipment and Consumables, Store and Purchases

### open_bundle.helpers.resources.IOpenBundleController.isRandomPrb

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "open_bundle.helpers.resources.IOpenBundleController"
}

**Additional Topics:** Entities and Components, Equipment and Consumables, Store and Purchases

### open_bundle.helpers.resources.IOpenBundleController.isRareCell

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, bundleID, cellName)

**Attributes and Metadata (JSON):**

{
  "owner_class": "open_bundle.helpers.resources.IOpenBundleController"
}

**Additional Topics:** Entities and Components, Equipment and Consumables, Store and Purchases

### open_bundle.helpers.resources.IOpenBundleController.isUnicNotificationCell

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, bundleID, cellName)

**Attributes and Metadata (JSON):**

{
  "owner_class": "open_bundle.helpers.resources.IOpenBundleController"
}

**Additional Topics:** Entities and Components, Equipment and Consumables, Social Features and Communication, Store and Purchases

### open_bundle.helpers.resources.IOpenBundleController.selectRandomBattle

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, callback)

**Attributes and Metadata (JSON):**

{
  "owner_class": "open_bundle.helpers.resources.IOpenBundleController"
}

**Additional Topics:** Battle Logic, Entities and Components, Equipment and Consumables, Store and Purchases

### open_bundle.helpers.resources.OPEN_BUNDLE_ENTRY_POINT_NAME

- Type: constant
- Evidence Levels: CONFIRMED

**Representation:**

OpenBundleEntryPoint

**Attributes and Metadata (JSON):**

{
  "value_type": "__builtin__.str"
}

**Additional Topics:** Equipment and Consumables, Store and Purchases

### open_bundle.helpers.resources.R

- Type: function
- Evidence Levels: CONFIRMED

**Documentation:**

Accessor for a node in the WULF resource tree (the 'R' object).
Attribute access (R.images.foo) walks the tree; each attribute returns
another ResAccessor for the child node. Mirrors the Gameface-side DynAccessor.

**Attributes and Metadata (JSON):**

{
  "callable": true
}

**Additional Topics:** XML and Game Configuration, Equipment and Consumables, Store and Purchases

### open_bundle.helpers.resources._DEFAULT_BUNDLE_TYPE

- Type: constant
- Evidence Levels: CONFIRMED

**Representation:**

default

**Attributes and Metadata (JSON):**

{
  "value_type": "__builtin__.str"
}

**Additional Topics:** Equipment and Consumables, Store and Purchases

### open_bundle.helpers.resources._IMAGES_PATH_PREFIX

- Type: constant
- Evidence Levels: CONFIRMED

**Representation:**

open_bundle.gui.maps.icons.bundles.{}

**Attributes and Metadata (JSON):**

{
  "value_type": "__builtin__.str"
}

**Additional Topics:** Equipment and Consumables, File System and Packages, Store and Purchases

### open_bundle.helpers.resources._TEXT_PATH_PREFIX

- Type: constant
- Evidence Levels: CONFIRMED

**Representation:**

open_bundle_lobby_{}

**Attributes and Metadata (JSON):**

{
  "value_type": "__builtin__.str"
}

**Additional Topics:** Equipment and Consumables, File System and Packages, Localization and Text, Store and Purchases

### open_bundle.helpers.resources._getResourceFromPath

- Type: function
- Evidence Levels: CONFIRMED
- Signature: (resource, path)

**Attributes and Metadata (JSON):**

{
  "callable": true
}

**Additional Topics:** Equipment and Consumables, File System and Packages, Store and Purchases

### open_bundle.helpers.resources.getBannerImagesPath

- Type: function
- Evidence Levels: CONFIRMED
- Signature: (*args, **kwargs)

**Attributes and Metadata (JSON):**

{
  "callable": true
}

**Additional Topics:** Equipment and Consumables, File System and Packages, Store and Purchases

### open_bundle.helpers.resources.getDefaultTextResource

- Type: function
- Evidence Levels: CONFIRMED
- Signature: (path)

**Attributes and Metadata (JSON):**

{
  "callable": true
}

**Additional Topics:** Equipment and Consumables, Localization and Text, Store and Purchases

### open_bundle.helpers.resources.getTextResource

- Type: function
- Evidence Levels: CONFIRMED
- Signature: (*args, **kwargs)

**Attributes and Metadata (JSON):**

{
  "callable": true
}

**Additional Topics:** Equipment and Consumables, Localization and Text, Store and Purchases

## Relationships

- open_bundle.helpers.resources.IOpenBundleController - **INHERITS** -> skeletons.gui.game_control.IGameController (Runtime class __bases__)
- open_bundle.helpers.resources.IOpenBundleController - **DECLARES_METHOD** -> open_bundle.helpers.resources.IOpenBundleController.getBundleTimeLeft (Runtime class dictionary)
- open_bundle.helpers.resources.IOpenBundleController - **DECLARES_METHOD** -> open_bundle.helpers.resources.IOpenBundleController.isBonusVisible (Runtime class dictionary)
- open_bundle.helpers.resources.IOpenBundleController - **DECLARES_METHOD** -> open_bundle.helpers.resources.IOpenBundleController.selectRandomBattle (Runtime class dictionary)
- open_bundle.helpers.resources.IOpenBundleController - **DECLARES_PROPERTY** -> open_bundle.helpers.resources.IOpenBundleController.bundleIDs (Runtime property descriptor)
- open_bundle.helpers.resources.IOpenBundleController - **DECLARES_METHOD** -> open_bundle.helpers.resources.IOpenBundleController.isBundleActive (Runtime class dictionary)
- open_bundle.helpers.resources.IOpenBundleController - **DECLARES_METHOD** -> open_bundle.helpers.resources.IOpenBundleController.isRandomPrb (Runtime class dictionary)
- open_bundle.helpers.resources.IOpenBundleController - **DECLARES_METHOD** -> open_bundle.helpers.resources.IOpenBundleController.getBonusPriority (Runtime class dictionary)
- open_bundle.helpers.resources.IOpenBundleController - **DECLARES_METHOD** -> open_bundle.helpers.resources.IOpenBundleController.isEnabled (Runtime class dictionary)
- open_bundle.helpers.resources.IOpenBundleController - **DECLARES_METHOD** -> open_bundle.helpers.resources.IOpenBundleController.isAllBundleCellsReceived (Runtime class dictionary)
- open_bundle.helpers.resources.IOpenBundleController - **DECLARES_METHOD** -> open_bundle.helpers.resources.IOpenBundleController.getReceivedCells (Runtime class dictionary)
- open_bundle.helpers.resources.IOpenBundleController - **DECLARES_METHOD** -> open_bundle.helpers.resources.IOpenBundleController.getCellBonusInfo (Runtime class dictionary)
- open_bundle.helpers.resources.IOpenBundleController - **DECLARES_METHOD** -> open_bundle.helpers.resources.IOpenBundleController.isUnicNotificationCell (Runtime class dictionary)
- open_bundle.helpers.resources.IOpenBundleController - **DECLARES_METHOD** -> open_bundle.helpers.resources.IOpenBundleController.isRareCell (Runtime class dictionary)
- open_bundle.helpers.resources.IOpenBundleController - **DECLARES_PROPERTY** -> open_bundle.helpers.resources.IOpenBundleController.config (Runtime property descriptor)
- open_bundle.helpers.resources.IOpenBundleController - **DECLARES_METHOD** -> open_bundle.helpers.resources.IOpenBundleController.getBundle (Runtime class dictionary)
- open_bundle.helpers.resources - **IMPORTS** -> helpers.dependency (Runtime module namespace reference)
- open_bundle.helpers.resources - **IMPORTS** -> typing (Runtime module namespace reference)