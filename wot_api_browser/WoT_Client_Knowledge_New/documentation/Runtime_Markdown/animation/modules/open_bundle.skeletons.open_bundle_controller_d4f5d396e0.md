# open_bundle.skeletons.open_bundle_controller

- **Source:** REPL
- **Source Status:** CONFIRMED
- **Topic:** Animation
- **Identifier:** REPL://module/open_bundle.skeletons.open_bundle_controller
- **Objects:** 29
- **Updated:** 2026-12-02 11:22:23

## Objects

### open_bundle.skeletons.open_bundle_controller

- Type: module
- Evidence Levels: CONFIRMED

**Representation:**

open_bundle/scripts/client/open_bundle/skeletons/open_bundle_controller.pyc

**Attributes and Metadata (JSON):**

{
  "attribute_count": 10, 
  "attribute_names": [
    "IGameController", 
    "IOpenBundleController", 
    "absolute_import", 
    "typing"
  ]
}

**Additional Topics:** Entities and Components, Equipment and Consumables, Store and Purchases

### open_bundle.skeletons.open_bundle_controller.IGameController

- Type: class
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "attribute_count": 15, 
  "attribute_names": [
    "fini", 
    "init", 
    "onAccountBecomeNonPlayer", 
    "onAccountBecomePlayer", 
    "onAvatarBecomePlayer", 
    "onConnected", 
    "onDisconnected", 
    "onLobbyInited", 
    "onLobbyStarted", 
    "onServerReplayEntering", 
    "onServerReplayExiting"
  ], 
  "bases": [
    "__builtin__.object"
  ]
}

**Additional Topics:** Entities and Components, Equipment and Consumables, Store and Purchases

### open_bundle.skeletons.open_bundle_controller.IGameController.fini

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "open_bundle.skeletons.open_bundle_controller.IGameController"
}

**Additional Topics:** Entities and Components, Equipment and Consumables, Store and Purchases

### open_bundle.skeletons.open_bundle_controller.IGameController.init

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "open_bundle.skeletons.open_bundle_controller.IGameController"
}

**Additional Topics:** Entities and Components, Equipment and Consumables, Store and Purchases

### open_bundle.skeletons.open_bundle_controller.IGameController.onAccountBecomeNonPlayer

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "open_bundle.skeletons.open_bundle_controller.IGameController"
}

**Additional Topics:** Entities and Components, Equipment and Consumables, Store and Purchases

### open_bundle.skeletons.open_bundle_controller.IGameController.onAccountBecomePlayer

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "open_bundle.skeletons.open_bundle_controller.IGameController"
}

**Additional Topics:** Entities and Components, Equipment and Consumables, Store and Purchases

### open_bundle.skeletons.open_bundle_controller.IGameController.onAvatarBecomePlayer

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "open_bundle.skeletons.open_bundle_controller.IGameController"
}

**Additional Topics:** Entities and Components, Equipment and Consumables, Store and Purchases

### open_bundle.skeletons.open_bundle_controller.IGameController.onConnected

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "open_bundle.skeletons.open_bundle_controller.IGameController"
}

**Additional Topics:** Entities and Components, Equipment and Consumables, Store and Purchases

### open_bundle.skeletons.open_bundle_controller.IGameController.onDisconnected

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "open_bundle.skeletons.open_bundle_controller.IGameController"
}

**Additional Topics:** Entities and Components, Equipment and Consumables, Store and Purchases

### open_bundle.skeletons.open_bundle_controller.IGameController.onLobbyInited

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, event)

**Attributes and Metadata (JSON):**

{
  "owner_class": "open_bundle.skeletons.open_bundle_controller.IGameController"
}

**Additional Topics:** Entities and Components, Equipment and Consumables, Store and Purchases

### open_bundle.skeletons.open_bundle_controller.IGameController.onLobbyStarted

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, ctx)

**Attributes and Metadata (JSON):**

{
  "owner_class": "open_bundle.skeletons.open_bundle_controller.IGameController"
}

**Additional Topics:** Entities and Components, Equipment and Consumables, Store and Purchases

### open_bundle.skeletons.open_bundle_controller.IGameController.onServerReplayEntering

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "open_bundle.skeletons.open_bundle_controller.IGameController"
}

**Additional Topics:** Client-Server Communication, Entities and Components, Equipment and Consumables, Replays and Battle Recording

### open_bundle.skeletons.open_bundle_controller.IGameController.onServerReplayExiting

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "open_bundle.skeletons.open_bundle_controller.IGameController"
}

**Additional Topics:** Client-Server Communication, Entities and Components, Equipment and Consumables, Replays and Battle Recording

### open_bundle.skeletons.open_bundle_controller.IOpenBundleController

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

### open_bundle.skeletons.open_bundle_controller.IOpenBundleController.bundleIDs

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "open_bundle.skeletons.open_bundle_controller.IOpenBundleController"
}

**Additional Topics:** Entities and Components, Equipment and Consumables, Store and Purchases

### open_bundle.skeletons.open_bundle_controller.IOpenBundleController.config

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "open_bundle.skeletons.open_bundle_controller.IOpenBundleController"
}

**Additional Topics:** Entities and Components, Equipment and Consumables, Resources and Configuration, Store and Purchases

### open_bundle.skeletons.open_bundle_controller.IOpenBundleController.getBonusPriority

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, bonus)

**Attributes and Metadata (JSON):**

{
  "owner_class": "open_bundle.skeletons.open_bundle_controller.IOpenBundleController"
}

**Additional Topics:** Entities and Components, Equipment and Consumables, Store and Purchases

### open_bundle.skeletons.open_bundle_controller.IOpenBundleController.getBundle

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, bundleID)

**Attributes and Metadata (JSON):**

{
  "owner_class": "open_bundle.skeletons.open_bundle_controller.IOpenBundleController"
}

**Additional Topics:** Entities and Components, Equipment and Consumables, Store and Purchases

### open_bundle.skeletons.open_bundle_controller.IOpenBundleController.getBundleTimeLeft

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, bundleID)

**Attributes and Metadata (JSON):**

{
  "owner_class": "open_bundle.skeletons.open_bundle_controller.IOpenBundleController"
}

**Additional Topics:** Entities and Components, Equipment and Consumables, Store and Purchases

### open_bundle.skeletons.open_bundle_controller.IOpenBundleController.getCellBonusInfo

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, bundleID, cellName)

**Attributes and Metadata (JSON):**

{
  "owner_class": "open_bundle.skeletons.open_bundle_controller.IOpenBundleController"
}

**Additional Topics:** Entities and Components, Equipment and Consumables, Store and Purchases

### open_bundle.skeletons.open_bundle_controller.IOpenBundleController.getReceivedCells

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, bundleID)

**Attributes and Metadata (JSON):**

{
  "owner_class": "open_bundle.skeletons.open_bundle_controller.IOpenBundleController"
}

**Additional Topics:** Entities and Components, Equipment and Consumables, Store and Purchases

### open_bundle.skeletons.open_bundle_controller.IOpenBundleController.isAllBundleCellsReceived

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, bundleID)

**Attributes and Metadata (JSON):**

{
  "owner_class": "open_bundle.skeletons.open_bundle_controller.IOpenBundleController"
}

**Additional Topics:** Entities and Components, Equipment and Consumables, Store and Purchases

### open_bundle.skeletons.open_bundle_controller.IOpenBundleController.isBonusVisible

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, bonus)

**Attributes and Metadata (JSON):**

{
  "owner_class": "open_bundle.skeletons.open_bundle_controller.IOpenBundleController"
}

**Additional Topics:** Entities and Components, Equipment and Consumables, Store and Purchases

### open_bundle.skeletons.open_bundle_controller.IOpenBundleController.isBundleActive

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, bundleID)

**Attributes and Metadata (JSON):**

{
  "owner_class": "open_bundle.skeletons.open_bundle_controller.IOpenBundleController"
}

**Additional Topics:** Entities and Components, Equipment and Consumables, Store and Purchases

### open_bundle.skeletons.open_bundle_controller.IOpenBundleController.isEnabled

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, bundleID)

**Attributes and Metadata (JSON):**

{
  "owner_class": "open_bundle.skeletons.open_bundle_controller.IOpenBundleController"
}

**Additional Topics:** Entities and Components, Equipment and Consumables, Store and Purchases

### open_bundle.skeletons.open_bundle_controller.IOpenBundleController.isRandomPrb

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "open_bundle.skeletons.open_bundle_controller.IOpenBundleController"
}

**Additional Topics:** Entities and Components, Equipment and Consumables, Store and Purchases

### open_bundle.skeletons.open_bundle_controller.IOpenBundleController.isRareCell

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, bundleID, cellName)

**Attributes and Metadata (JSON):**

{
  "owner_class": "open_bundle.skeletons.open_bundle_controller.IOpenBundleController"
}

**Additional Topics:** Entities and Components, Equipment and Consumables, Store and Purchases

### open_bundle.skeletons.open_bundle_controller.IOpenBundleController.isUnicNotificationCell

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, bundleID, cellName)

**Attributes and Metadata (JSON):**

{
  "owner_class": "open_bundle.skeletons.open_bundle_controller.IOpenBundleController"
}

**Additional Topics:** Entities and Components, Equipment and Consumables, Social Features and Communication, Store and Purchases

### open_bundle.skeletons.open_bundle_controller.IOpenBundleController.selectRandomBattle

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, callback)

**Attributes and Metadata (JSON):**

{
  "owner_class": "open_bundle.skeletons.open_bundle_controller.IOpenBundleController"
}

**Additional Topics:** Battle Logic, Entities and Components, Equipment and Consumables, Store and Purchases

## Relationships

- open_bundle.skeletons.open_bundle_controller.IGameController - **INHERITS** -> __builtin__.object (Runtime class __bases__)
- open_bundle.skeletons.open_bundle_controller.IGameController - **DECLARES_METHOD** -> open_bundle.skeletons.open_bundle_controller.IGameController.onLobbyStarted (Runtime class dictionary)
- open_bundle.skeletons.open_bundle_controller.IGameController - **DECLARES_METHOD** -> open_bundle.skeletons.open_bundle_controller.IGameController.fini (Runtime class dictionary)
- open_bundle.skeletons.open_bundle_controller.IGameController - **DECLARES_METHOD** -> open_bundle.skeletons.open_bundle_controller.IGameController.init (Runtime class dictionary)
- open_bundle.skeletons.open_bundle_controller.IGameController - **DECLARES_METHOD** -> open_bundle.skeletons.open_bundle_controller.IGameController.onAccountBecomeNonPlayer (Runtime class dictionary)
- open_bundle.skeletons.open_bundle_controller.IGameController - **DECLARES_METHOD** -> open_bundle.skeletons.open_bundle_controller.IGameController.onAvatarBecomePlayer (Runtime class dictionary)
- open_bundle.skeletons.open_bundle_controller.IGameController - **DECLARES_METHOD** -> open_bundle.skeletons.open_bundle_controller.IGameController.onAccountBecomePlayer (Runtime class dictionary)
- open_bundle.skeletons.open_bundle_controller.IGameController - **DECLARES_METHOD** -> open_bundle.skeletons.open_bundle_controller.IGameController.onConnected (Runtime class dictionary)
- open_bundle.skeletons.open_bundle_controller.IGameController - **DECLARES_METHOD** -> open_bundle.skeletons.open_bundle_controller.IGameController.onServerReplayExiting (Runtime class dictionary)
- open_bundle.skeletons.open_bundle_controller.IGameController - **DECLARES_METHOD** -> open_bundle.skeletons.open_bundle_controller.IGameController.onDisconnected (Runtime class dictionary)
- open_bundle.skeletons.open_bundle_controller.IGameController - **DECLARES_METHOD** -> open_bundle.skeletons.open_bundle_controller.IGameController.onServerReplayEntering (Runtime class dictionary)
- open_bundle.skeletons.open_bundle_controller.IGameController - **DECLARES_METHOD** -> open_bundle.skeletons.open_bundle_controller.IGameController.onLobbyInited (Runtime class dictionary)
- open_bundle.skeletons.open_bundle_controller.IOpenBundleController - **INHERITS** -> skeletons.gui.game_control.IGameController (Runtime class __bases__)
- open_bundle.skeletons.open_bundle_controller.IOpenBundleController - **DECLARES_METHOD** -> open_bundle.skeletons.open_bundle_controller.IOpenBundleController.getBundleTimeLeft (Runtime class dictionary)
- open_bundle.skeletons.open_bundle_controller.IOpenBundleController - **DECLARES_METHOD** -> open_bundle.skeletons.open_bundle_controller.IOpenBundleController.isBonusVisible (Runtime class dictionary)
- open_bundle.skeletons.open_bundle_controller.IOpenBundleController - **DECLARES_METHOD** -> open_bundle.skeletons.open_bundle_controller.IOpenBundleController.selectRandomBattle (Runtime class dictionary)
- open_bundle.skeletons.open_bundle_controller.IOpenBundleController - **DECLARES_PROPERTY** -> open_bundle.skeletons.open_bundle_controller.IOpenBundleController.bundleIDs (Runtime property descriptor)
- open_bundle.skeletons.open_bundle_controller.IOpenBundleController - **DECLARES_METHOD** -> open_bundle.skeletons.open_bundle_controller.IOpenBundleController.isBundleActive (Runtime class dictionary)
- open_bundle.skeletons.open_bundle_controller.IOpenBundleController - **DECLARES_METHOD** -> open_bundle.skeletons.open_bundle_controller.IOpenBundleController.isRandomPrb (Runtime class dictionary)
- open_bundle.skeletons.open_bundle_controller.IOpenBundleController - **DECLARES_METHOD** -> open_bundle.skeletons.open_bundle_controller.IOpenBundleController.getBonusPriority (Runtime class dictionary)
- open_bundle.skeletons.open_bundle_controller.IOpenBundleController - **DECLARES_METHOD** -> open_bundle.skeletons.open_bundle_controller.IOpenBundleController.isEnabled (Runtime class dictionary)
- open_bundle.skeletons.open_bundle_controller.IOpenBundleController - **DECLARES_METHOD** -> open_bundle.skeletons.open_bundle_controller.IOpenBundleController.isAllBundleCellsReceived (Runtime class dictionary)
- open_bundle.skeletons.open_bundle_controller.IOpenBundleController - **DECLARES_METHOD** -> open_bundle.skeletons.open_bundle_controller.IOpenBundleController.getReceivedCells (Runtime class dictionary)
- open_bundle.skeletons.open_bundle_controller.IOpenBundleController - **DECLARES_METHOD** -> open_bundle.skeletons.open_bundle_controller.IOpenBundleController.getCellBonusInfo (Runtime class dictionary)
- open_bundle.skeletons.open_bundle_controller.IOpenBundleController - **DECLARES_METHOD** -> open_bundle.skeletons.open_bundle_controller.IOpenBundleController.isUnicNotificationCell (Runtime class dictionary)
- open_bundle.skeletons.open_bundle_controller.IOpenBundleController - **DECLARES_METHOD** -> open_bundle.skeletons.open_bundle_controller.IOpenBundleController.isRareCell (Runtime class dictionary)
- open_bundle.skeletons.open_bundle_controller.IOpenBundleController - **DECLARES_PROPERTY** -> open_bundle.skeletons.open_bundle_controller.IOpenBundleController.config (Runtime property descriptor)
- open_bundle.skeletons.open_bundle_controller.IOpenBundleController - **DECLARES_METHOD** -> open_bundle.skeletons.open_bundle_controller.IOpenBundleController.getBundle (Runtime class dictionary)
- open_bundle.skeletons.open_bundle_controller - **IMPORTS** -> typing (Runtime module namespace reference)