# open_bundle.skeletons

- **Source:** REPL
- **Source Status:** CONFIRMED
- **Topic:** Animation
- **Identifier:** REPL://module/open_bundle.skeletons
- **Objects:** 48
- **Updated:** 2026-12-02 11:22:23

## Objects

### open_bundle.skeletons

- Type: module
- Evidence Levels: CONFIRMED

**Representation:**

open_bundle/scripts/client/open_bundle/skeletons/__init__.pyc

**Attributes and Metadata (JSON):**

{
  "attribute_count": 13, 
  "attribute_names": [
    "IOpenBundleController", 
    "OpenBundleController", 
    "absolute_import", 
    "open_bundle_controller", 
    "registerGameControllers", 
    "registerOpenBundleController"
  ]
}

**Additional Topics:** Equipment and Consumables, Store and Purchases

### open_bundle.skeletons.IOpenBundleController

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

### open_bundle.skeletons.IOpenBundleController.bundleIDs

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "open_bundle.skeletons.IOpenBundleController"
}

**Additional Topics:** Entities and Components, Equipment and Consumables, Store and Purchases

### open_bundle.skeletons.IOpenBundleController.config

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "open_bundle.skeletons.IOpenBundleController"
}

**Additional Topics:** Entities and Components, Equipment and Consumables, Resources and Configuration, Store and Purchases

### open_bundle.skeletons.IOpenBundleController.getBonusPriority

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, bonus)

**Attributes and Metadata (JSON):**

{
  "owner_class": "open_bundle.skeletons.IOpenBundleController"
}

**Additional Topics:** Entities and Components, Equipment and Consumables, Store and Purchases

### open_bundle.skeletons.IOpenBundleController.getBundle

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, bundleID)

**Attributes and Metadata (JSON):**

{
  "owner_class": "open_bundle.skeletons.IOpenBundleController"
}

**Additional Topics:** Entities and Components, Equipment and Consumables, Store and Purchases

### open_bundle.skeletons.IOpenBundleController.getBundleTimeLeft

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, bundleID)

**Attributes and Metadata (JSON):**

{
  "owner_class": "open_bundle.skeletons.IOpenBundleController"
}

**Additional Topics:** Entities and Components, Equipment and Consumables, Store and Purchases

### open_bundle.skeletons.IOpenBundleController.getCellBonusInfo

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, bundleID, cellName)

**Attributes and Metadata (JSON):**

{
  "owner_class": "open_bundle.skeletons.IOpenBundleController"
}

**Additional Topics:** Entities and Components, Equipment and Consumables, Store and Purchases

### open_bundle.skeletons.IOpenBundleController.getReceivedCells

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, bundleID)

**Attributes and Metadata (JSON):**

{
  "owner_class": "open_bundle.skeletons.IOpenBundleController"
}

**Additional Topics:** Entities and Components, Equipment and Consumables, Store and Purchases

### open_bundle.skeletons.IOpenBundleController.isAllBundleCellsReceived

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, bundleID)

**Attributes and Metadata (JSON):**

{
  "owner_class": "open_bundle.skeletons.IOpenBundleController"
}

**Additional Topics:** Entities and Components, Equipment and Consumables, Store and Purchases

### open_bundle.skeletons.IOpenBundleController.isBonusVisible

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, bonus)

**Attributes and Metadata (JSON):**

{
  "owner_class": "open_bundle.skeletons.IOpenBundleController"
}

**Additional Topics:** Entities and Components, Equipment and Consumables, Store and Purchases

### open_bundle.skeletons.IOpenBundleController.isBundleActive

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, bundleID)

**Attributes and Metadata (JSON):**

{
  "owner_class": "open_bundle.skeletons.IOpenBundleController"
}

**Additional Topics:** Entities and Components, Equipment and Consumables, Store and Purchases

### open_bundle.skeletons.IOpenBundleController.isEnabled

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, bundleID)

**Attributes and Metadata (JSON):**

{
  "owner_class": "open_bundle.skeletons.IOpenBundleController"
}

**Additional Topics:** Entities and Components, Equipment and Consumables, Store and Purchases

### open_bundle.skeletons.IOpenBundleController.isRandomPrb

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "open_bundle.skeletons.IOpenBundleController"
}

**Additional Topics:** Entities and Components, Equipment and Consumables, Store and Purchases

### open_bundle.skeletons.IOpenBundleController.isRareCell

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, bundleID, cellName)

**Attributes and Metadata (JSON):**

{
  "owner_class": "open_bundle.skeletons.IOpenBundleController"
}

**Additional Topics:** Entities and Components, Equipment and Consumables, Store and Purchases

### open_bundle.skeletons.IOpenBundleController.isUnicNotificationCell

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, bundleID, cellName)

**Attributes and Metadata (JSON):**

{
  "owner_class": "open_bundle.skeletons.IOpenBundleController"
}

**Additional Topics:** Entities and Components, Equipment and Consumables, Social Features and Communication, Store and Purchases

### open_bundle.skeletons.IOpenBundleController.selectRandomBattle

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, callback)

**Attributes and Metadata (JSON):**

{
  "owner_class": "open_bundle.skeletons.IOpenBundleController"
}

**Additional Topics:** Battle Logic, Entities and Components, Equipment and Consumables, Store and Purchases

### open_bundle.skeletons.OpenBundleController

- Type: class
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "attribute_count": 32, 
  "attribute_names": [
    "_OpenBundleController__clear", 
    "_OpenBundleController__createConfig", 
    "_OpenBundleController__getTimeToStatusChange", 
    "_OpenBundleController__lobbyContext", 
    "_OpenBundleController__onClientUpdated", 
    "_OpenBundleController__onServerSettingsChanged", 
    "_OpenBundleController__startNotifiers", 
    "_OpenBundleController__stop", 
    "_getEvents", 
    "bundleIDs", 
    "config", 
    "fini", 
    "getBonusPriority", 
    "getBundle", 
    "getBundleTimeLeft", 
    "getCellBonusInfo", 
    "getReceivedCells", 
    "init", 
    "isAllBundleCellsReceived", 
    "isBonusVisible", 
    "isBundleActive", 
    "isEnabled", 
    "isRandomPrb", 
    "isRareCell", 
    "isUnicNotificationCell", 
    "onAvatarBecomePlayer", 
    "onDisconnected", 
    "onLobbyInited", 
    "selectRandomBattle"
  ], 
  "bases": [
    "open_bundle.skeletons.open_bundle_controller.IOpenBundleController", 
    "helpers.events_handler.EventsHandler"
  ]
}

**Additional Topics:** Entities and Components, Equipment and Consumables, Store and Purchases

### open_bundle.skeletons.OpenBundleController._OpenBundleController__clear

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "open_bundle.skeletons.OpenBundleController"
}

**Additional Topics:** Entities and Components, Equipment and Consumables, Store and Purchases

### open_bundle.skeletons.OpenBundleController._OpenBundleController__createConfig

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "open_bundle.skeletons.OpenBundleController"
}

**Additional Topics:** Entities and Components, Equipment and Consumables, Resources and Configuration, Store and Purchases

### open_bundle.skeletons.OpenBundleController._OpenBundleController__getTimeToStatusChange

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, bundleID)

**Attributes and Metadata (JSON):**

{
  "owner_class": "open_bundle.skeletons.OpenBundleController"
}

**Additional Topics:** Entities and Components, Equipment and Consumables, Store and Purchases

### open_bundle.skeletons.OpenBundleController._OpenBundleController__onClientUpdated

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, diff, _)

**Attributes and Metadata (JSON):**

{
  "owner_class": "open_bundle.skeletons.OpenBundleController"
}

**Additional Topics:** Client-Server Communication, Entities and Components, Equipment and Consumables, Store and Purchases

### open_bundle.skeletons.OpenBundleController._OpenBundleController__onServerSettingsChanged

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, diff)

**Attributes and Metadata (JSON):**

{
  "owner_class": "open_bundle.skeletons.OpenBundleController"
}

**Additional Topics:** Client-Server Communication, Entities and Components, Equipment and Consumables, Resources and Configuration

### open_bundle.skeletons.OpenBundleController._OpenBundleController__startNotifiers

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "open_bundle.skeletons.OpenBundleController"
}

**Additional Topics:** Entities and Components, Equipment and Consumables, Store and Purchases

### open_bundle.skeletons.OpenBundleController._OpenBundleController__stop

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "open_bundle.skeletons.OpenBundleController"
}

**Additional Topics:** Entities and Components, Equipment and Consumables, Store and Purchases

### open_bundle.skeletons.OpenBundleController._getEvents

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "open_bundle.skeletons.OpenBundleController"
}

**Additional Topics:** Entities and Components, Equipment and Consumables, Events and Handlers, Store and Purchases

### open_bundle.skeletons.OpenBundleController.bundleIDs

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "open_bundle.skeletons.OpenBundleController"
}

**Additional Topics:** Entities and Components, Equipment and Consumables, Store and Purchases

### open_bundle.skeletons.OpenBundleController.config

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "open_bundle.skeletons.OpenBundleController"
}

**Additional Topics:** Entities and Components, Equipment and Consumables, Resources and Configuration, Store and Purchases

### open_bundle.skeletons.OpenBundleController.fini

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "open_bundle.skeletons.OpenBundleController"
}

**Additional Topics:** Entities and Components, Equipment and Consumables, Store and Purchases

### open_bundle.skeletons.OpenBundleController.getBonusPriority

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, bonus)

**Attributes and Metadata (JSON):**

{
  "owner_class": "open_bundle.skeletons.OpenBundleController"
}

**Additional Topics:** Entities and Components, Equipment and Consumables, Store and Purchases

### open_bundle.skeletons.OpenBundleController.getBundle

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, bundleID)

**Attributes and Metadata (JSON):**

{
  "owner_class": "open_bundle.skeletons.OpenBundleController"
}

**Additional Topics:** Entities and Components, Equipment and Consumables, Store and Purchases

### open_bundle.skeletons.OpenBundleController.getBundleTimeLeft

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, bundleID)

**Attributes and Metadata (JSON):**

{
  "owner_class": "open_bundle.skeletons.OpenBundleController"
}

**Additional Topics:** Entities and Components, Equipment and Consumables, Store and Purchases

### open_bundle.skeletons.OpenBundleController.getCellBonusInfo

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, bundleID, cellName)

**Attributes and Metadata (JSON):**

{
  "owner_class": "open_bundle.skeletons.OpenBundleController"
}

**Additional Topics:** Entities and Components, Equipment and Consumables, Store and Purchases

### open_bundle.skeletons.OpenBundleController.getReceivedCells

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, bundleID)

**Attributes and Metadata (JSON):**

{
  "owner_class": "open_bundle.skeletons.OpenBundleController"
}

**Additional Topics:** Entities and Components, Equipment and Consumables, Store and Purchases

### open_bundle.skeletons.OpenBundleController.init

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "open_bundle.skeletons.OpenBundleController"
}

**Additional Topics:** Entities and Components, Equipment and Consumables, Store and Purchases

### open_bundle.skeletons.OpenBundleController.isAllBundleCellsReceived

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, bundleID)

**Attributes and Metadata (JSON):**

{
  "owner_class": "open_bundle.skeletons.OpenBundleController"
}

**Additional Topics:** Entities and Components, Equipment and Consumables, Store and Purchases

### open_bundle.skeletons.OpenBundleController.isBonusVisible

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, bonus)

**Attributes and Metadata (JSON):**

{
  "owner_class": "open_bundle.skeletons.OpenBundleController"
}

**Additional Topics:** Entities and Components, Equipment and Consumables, Store and Purchases

### open_bundle.skeletons.OpenBundleController.isBundleActive

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, bundleID)

**Attributes and Metadata (JSON):**

{
  "owner_class": "open_bundle.skeletons.OpenBundleController"
}

**Additional Topics:** Entities and Components, Equipment and Consumables, Store and Purchases

### open_bundle.skeletons.OpenBundleController.isEnabled

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, bundleID)

**Attributes and Metadata (JSON):**

{
  "owner_class": "open_bundle.skeletons.OpenBundleController"
}

**Additional Topics:** Entities and Components, Equipment and Consumables, Store and Purchases

### open_bundle.skeletons.OpenBundleController.isRandomPrb

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "open_bundle.skeletons.OpenBundleController"
}

**Additional Topics:** Entities and Components, Equipment and Consumables, Store and Purchases

### open_bundle.skeletons.OpenBundleController.isRareCell

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, bundleID, cellName)

**Attributes and Metadata (JSON):**

{
  "owner_class": "open_bundle.skeletons.OpenBundleController"
}

**Additional Topics:** Entities and Components, Equipment and Consumables, Store and Purchases

### open_bundle.skeletons.OpenBundleController.isUnicNotificationCell

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, bundleID, cellName)

**Attributes and Metadata (JSON):**

{
  "owner_class": "open_bundle.skeletons.OpenBundleController"
}

**Additional Topics:** Entities and Components, Equipment and Consumables, Social Features and Communication, Store and Purchases

### open_bundle.skeletons.OpenBundleController.onAvatarBecomePlayer

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "open_bundle.skeletons.OpenBundleController"
}

**Additional Topics:** Entities and Components, Equipment and Consumables, Store and Purchases

### open_bundle.skeletons.OpenBundleController.onDisconnected

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "open_bundle.skeletons.OpenBundleController"
}

**Additional Topics:** Entities and Components, Equipment and Consumables, Store and Purchases

### open_bundle.skeletons.OpenBundleController.onLobbyInited

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, _)

**Attributes and Metadata (JSON):**

{
  "owner_class": "open_bundle.skeletons.OpenBundleController"
}

**Additional Topics:** Entities and Components, Equipment and Consumables, Store and Purchases

### open_bundle.skeletons.OpenBundleController.selectRandomBattle

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, callback)

**Attributes and Metadata (JSON):**

{
  "owner_class": "open_bundle.skeletons.OpenBundleController"
}

**Additional Topics:** Battle Logic, Entities and Components, Equipment and Consumables, Store and Purchases

### open_bundle.skeletons.registerGameControllers

- Type: function
- Evidence Levels: CONFIRMED
- Signature: (controllersList)

**Attributes and Metadata (JSON):**

{
  "callable": true
}

**Additional Topics:** Entities and Components, Equipment and Consumables, Store and Purchases

### open_bundle.skeletons.registerOpenBundleController

- Type: function
- Evidence Levels: CONFIRMED
- Signature: ()

**Attributes and Metadata (JSON):**

{
  "callable": true
}

**Additional Topics:** Entities and Components, Equipment and Consumables, Store and Purchases

## Relationships

- open_bundle.skeletons.IOpenBundleController - **INHERITS** -> skeletons.gui.game_control.IGameController (Runtime class __bases__)
- open_bundle.skeletons.IOpenBundleController - **DECLARES_METHOD** -> open_bundle.skeletons.IOpenBundleController.getBundleTimeLeft (Runtime class dictionary)
- open_bundle.skeletons.IOpenBundleController - **DECLARES_METHOD** -> open_bundle.skeletons.IOpenBundleController.isBonusVisible (Runtime class dictionary)
- open_bundle.skeletons.IOpenBundleController - **DECLARES_METHOD** -> open_bundle.skeletons.IOpenBundleController.selectRandomBattle (Runtime class dictionary)
- open_bundle.skeletons.IOpenBundleController - **DECLARES_PROPERTY** -> open_bundle.skeletons.IOpenBundleController.bundleIDs (Runtime property descriptor)
- open_bundle.skeletons.IOpenBundleController - **DECLARES_METHOD** -> open_bundle.skeletons.IOpenBundleController.isBundleActive (Runtime class dictionary)
- open_bundle.skeletons.IOpenBundleController - **DECLARES_METHOD** -> open_bundle.skeletons.IOpenBundleController.isRandomPrb (Runtime class dictionary)
- open_bundle.skeletons.IOpenBundleController - **DECLARES_METHOD** -> open_bundle.skeletons.IOpenBundleController.getBonusPriority (Runtime class dictionary)
- open_bundle.skeletons.IOpenBundleController - **DECLARES_METHOD** -> open_bundle.skeletons.IOpenBundleController.isEnabled (Runtime class dictionary)
- open_bundle.skeletons.IOpenBundleController - **DECLARES_METHOD** -> open_bundle.skeletons.IOpenBundleController.isAllBundleCellsReceived (Runtime class dictionary)
- open_bundle.skeletons.IOpenBundleController - **DECLARES_METHOD** -> open_bundle.skeletons.IOpenBundleController.getReceivedCells (Runtime class dictionary)
- open_bundle.skeletons.IOpenBundleController - **DECLARES_METHOD** -> open_bundle.skeletons.IOpenBundleController.getCellBonusInfo (Runtime class dictionary)
- open_bundle.skeletons.IOpenBundleController - **DECLARES_METHOD** -> open_bundle.skeletons.IOpenBundleController.isUnicNotificationCell (Runtime class dictionary)
- open_bundle.skeletons.IOpenBundleController - **DECLARES_METHOD** -> open_bundle.skeletons.IOpenBundleController.isRareCell (Runtime class dictionary)
- open_bundle.skeletons.IOpenBundleController - **DECLARES_PROPERTY** -> open_bundle.skeletons.IOpenBundleController.config (Runtime property descriptor)
- open_bundle.skeletons.IOpenBundleController - **DECLARES_METHOD** -> open_bundle.skeletons.IOpenBundleController.getBundle (Runtime class dictionary)
- open_bundle.skeletons - **IMPORTS** -> open_bundle.skeletons.open_bundle_controller (Runtime module namespace reference)
- open_bundle.skeletons.OpenBundleController - **INHERITS** -> open_bundle.skeletons.open_bundle_controller.IOpenBundleController (Runtime class __bases__)
- open_bundle.skeletons.OpenBundleController - **INHERITS** -> helpers.events_handler.EventsHandler (Runtime class __bases__)
- open_bundle.skeletons.OpenBundleController - **DECLARES_METHOD** -> open_bundle.skeletons.OpenBundleController._OpenBundleController__clear (Runtime class dictionary)
- open_bundle.skeletons.OpenBundleController - **DECLARES_METHOD** -> open_bundle.skeletons.OpenBundleController._OpenBundleController__onServerSettingsChanged (Runtime class dictionary)
- open_bundle.skeletons.OpenBundleController - **DECLARES_METHOD** -> open_bundle.skeletons.OpenBundleController.getBundleTimeLeft (Runtime class dictionary)
- open_bundle.skeletons.OpenBundleController - **DECLARES_METHOD** -> open_bundle.skeletons.OpenBundleController.isBonusVisible (Runtime class dictionary)
- open_bundle.skeletons.OpenBundleController - **DECLARES_METHOD** -> open_bundle.skeletons.OpenBundleController._OpenBundleController__createConfig (Runtime class dictionary)
- open_bundle.skeletons.OpenBundleController - **DECLARES_METHOD** -> open_bundle.skeletons.OpenBundleController._OpenBundleController__startNotifiers (Runtime class dictionary)
- open_bundle.skeletons.OpenBundleController - **DECLARES_METHOD** -> open_bundle.skeletons.OpenBundleController.isEnabled (Runtime class dictionary)
- open_bundle.skeletons.OpenBundleController - **DECLARES_METHOD** -> open_bundle.skeletons.OpenBundleController.onDisconnected (Runtime class dictionary)
- open_bundle.skeletons.OpenBundleController - **DECLARES_METHOD** -> open_bundle.skeletons.OpenBundleController._getEvents (Runtime class dictionary)
- open_bundle.skeletons.OpenBundleController - **DECLARES_METHOD** -> open_bundle.skeletons.OpenBundleController.selectRandomBattle (Runtime class dictionary)
- open_bundle.skeletons.OpenBundleController - **DECLARES_PROPERTY** -> open_bundle.skeletons.OpenBundleController.bundleIDs (Runtime property descriptor)
- open_bundle.skeletons.OpenBundleController - **DECLARES_METHOD** -> open_bundle.skeletons.OpenBundleController.isBundleActive (Runtime class dictionary)
- open_bundle.skeletons.OpenBundleController - **DECLARES_METHOD** -> open_bundle.skeletons.OpenBundleController.fini (Runtime class dictionary)
- open_bundle.skeletons.OpenBundleController - **DECLARES_METHOD** -> open_bundle.skeletons.OpenBundleController.isRandomPrb (Runtime class dictionary)
- open_bundle.skeletons.OpenBundleController - **DECLARES_METHOD** -> open_bundle.skeletons.OpenBundleController._OpenBundleController__onClientUpdated (Runtime class dictionary)
- open_bundle.skeletons.OpenBundleController - **DECLARES_METHOD** -> open_bundle.skeletons.OpenBundleController.getBonusPriority (Runtime class dictionary)
- open_bundle.skeletons.OpenBundleController - **DECLARES_METHOD** -> open_bundle.skeletons.OpenBundleController._OpenBundleController__stop (Runtime class dictionary)
- open_bundle.skeletons.OpenBundleController - **DECLARES_METHOD** -> open_bundle.skeletons.OpenBundleController.getBundle (Runtime class dictionary)
- open_bundle.skeletons.OpenBundleController - **DECLARES_METHOD** -> open_bundle.skeletons.OpenBundleController.isUnicNotificationCell (Runtime class dictionary)
- open_bundle.skeletons.OpenBundleController - **DECLARES_METHOD** -> open_bundle.skeletons.OpenBundleController.onLobbyInited (Runtime class dictionary)
- open_bundle.skeletons.OpenBundleController - **DECLARES_METHOD** -> open_bundle.skeletons.OpenBundleController.getReceivedCells (Runtime class dictionary)
- open_bundle.skeletons.OpenBundleController - **DECLARES_METHOD** -> open_bundle.skeletons.OpenBundleController.getCellBonusInfo (Runtime class dictionary)
- open_bundle.skeletons.OpenBundleController - **DECLARES_METHOD** -> open_bundle.skeletons.OpenBundleController.init (Runtime class dictionary)
- open_bundle.skeletons.OpenBundleController - **DECLARES_METHOD** -> open_bundle.skeletons.OpenBundleController.isRareCell (Runtime class dictionary)
- open_bundle.skeletons.OpenBundleController - **DECLARES_METHOD** -> open_bundle.skeletons.OpenBundleController.isAllBundleCellsReceived (Runtime class dictionary)
- open_bundle.skeletons.OpenBundleController - **DECLARES_METHOD** -> open_bundle.skeletons.OpenBundleController.onAvatarBecomePlayer (Runtime class dictionary)
- open_bundle.skeletons.OpenBundleController - **DECLARES_PROPERTY** -> open_bundle.skeletons.OpenBundleController.config (Runtime property descriptor)
- open_bundle.skeletons.OpenBundleController - **DECLARES_METHOD** -> open_bundle.skeletons.OpenBundleController._OpenBundleController__getTimeToStatusChange (Runtime class dictionary)