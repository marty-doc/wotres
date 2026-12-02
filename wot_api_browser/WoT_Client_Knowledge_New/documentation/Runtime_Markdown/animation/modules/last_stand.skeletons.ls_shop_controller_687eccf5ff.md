# last_stand.skeletons.ls_shop_controller

- **Source:** REPL
- **Source Status:** CONFIRMED
- **Topic:** Animation
- **Identifier:** REPL://module/last_stand.skeletons.ls_shop_controller
- **Objects:** 21
- **Updated:** 2026-12-02 11:21:40

## Objects

### last_stand.skeletons.ls_shop_controller

- Type: module
- Evidence Levels: CONFIRMED

**Representation:**

last_stand/scripts/client/last_stand/skeletons/ls_shop_controller.pyc

**Attributes and Metadata (JSON):**

{
  "attribute_count": 9, 
  "attribute_names": [
    "IGameController", 
    "ILSShopController", 
    "absolute_import"
  ]
}

**Additional Topics:** Entities and Components, Equipment and Consumables, Store and Purchases

### last_stand.skeletons.ls_shop_controller.IGameController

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

### last_stand.skeletons.ls_shop_controller.IGameController.fini

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "last_stand.skeletons.ls_shop_controller.IGameController"
}

**Additional Topics:** Entities and Components, Equipment and Consumables, Store and Purchases

### last_stand.skeletons.ls_shop_controller.IGameController.init

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "last_stand.skeletons.ls_shop_controller.IGameController"
}

**Additional Topics:** Entities and Components, Equipment and Consumables, Store and Purchases

### last_stand.skeletons.ls_shop_controller.IGameController.onAccountBecomeNonPlayer

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "last_stand.skeletons.ls_shop_controller.IGameController"
}

**Additional Topics:** Entities and Components, Equipment and Consumables, Store and Purchases

### last_stand.skeletons.ls_shop_controller.IGameController.onAccountBecomePlayer

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "last_stand.skeletons.ls_shop_controller.IGameController"
}

**Additional Topics:** Entities and Components, Equipment and Consumables, Store and Purchases

### last_stand.skeletons.ls_shop_controller.IGameController.onAvatarBecomePlayer

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "last_stand.skeletons.ls_shop_controller.IGameController"
}

**Additional Topics:** Entities and Components, Equipment and Consumables, Store and Purchases

### last_stand.skeletons.ls_shop_controller.IGameController.onConnected

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "last_stand.skeletons.ls_shop_controller.IGameController"
}

**Additional Topics:** Entities and Components, Equipment and Consumables, Store and Purchases

### last_stand.skeletons.ls_shop_controller.IGameController.onDisconnected

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "last_stand.skeletons.ls_shop_controller.IGameController"
}

**Additional Topics:** Entities and Components, Equipment and Consumables, Store and Purchases

### last_stand.skeletons.ls_shop_controller.IGameController.onLobbyInited

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, event)

**Attributes and Metadata (JSON):**

{
  "owner_class": "last_stand.skeletons.ls_shop_controller.IGameController"
}

**Additional Topics:** Entities and Components, Equipment and Consumables, Store and Purchases

### last_stand.skeletons.ls_shop_controller.IGameController.onLobbyStarted

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, ctx)

**Attributes and Metadata (JSON):**

{
  "owner_class": "last_stand.skeletons.ls_shop_controller.IGameController"
}

**Additional Topics:** Entities and Components, Equipment and Consumables, Store and Purchases

### last_stand.skeletons.ls_shop_controller.IGameController.onServerReplayEntering

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "last_stand.skeletons.ls_shop_controller.IGameController"
}

**Additional Topics:** Client-Server Communication, Entities and Components, Equipment and Consumables, Replays and Battle Recording

### last_stand.skeletons.ls_shop_controller.IGameController.onServerReplayExiting

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "last_stand.skeletons.ls_shop_controller.IGameController"
}

**Additional Topics:** Client-Server Communication, Entities and Components, Equipment and Consumables, Replays and Battle Recording

### last_stand.skeletons.ls_shop_controller.ILSShopController

- Type: class
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "attribute_count": 11, 
  "attribute_names": [
    "checkIsEnoughBundles", 
    "getBundleByID", 
    "getProgressPointsInBundle", 
    "getPurchaseCount", 
    "isEnabled", 
    "keyBundles", 
    "onBundlesUpdated", 
    "onShopSettingsUpdated", 
    "purchaseBundle"
  ], 
  "bases": [
    "skeletons.gui.game_control.IGameController"
  ]
}

**Additional Topics:** Entities and Components, Equipment and Consumables, Store and Purchases

### last_stand.skeletons.ls_shop_controller.ILSShopController.checkIsEnoughBundles

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "last_stand.skeletons.ls_shop_controller.ILSShopController"
}

**Additional Topics:** Store and Purchases, Entities and Components, Equipment and Consumables

### last_stand.skeletons.ls_shop_controller.ILSShopController.getBundleByID

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, bundleID)

**Attributes and Metadata (JSON):**

{
  "owner_class": "last_stand.skeletons.ls_shop_controller.ILSShopController"
}

**Additional Topics:** Store and Purchases, Entities and Components, Equipment and Consumables

### last_stand.skeletons.ls_shop_controller.ILSShopController.getProgressPointsInBundle

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, bundleID)

**Attributes and Metadata (JSON):**

{
  "owner_class": "last_stand.skeletons.ls_shop_controller.ILSShopController"
}

**Additional Topics:** Store and Purchases, Entities and Components, Equipment and Consumables

### last_stand.skeletons.ls_shop_controller.ILSShopController.getPurchaseCount

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, bundleID)

**Attributes and Metadata (JSON):**

{
  "owner_class": "last_stand.skeletons.ls_shop_controller.ILSShopController"
}

**Additional Topics:** Store and Purchases, Entities and Components, Equipment and Consumables

### last_stand.skeletons.ls_shop_controller.ILSShopController.isEnabled

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "last_stand.skeletons.ls_shop_controller.ILSShopController"
}

**Additional Topics:** Entities and Components, Equipment and Consumables, Store and Purchases

### last_stand.skeletons.ls_shop_controller.ILSShopController.keyBundles

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "last_stand.skeletons.ls_shop_controller.ILSShopController"
}

**Additional Topics:** Store and Purchases, Entities and Components, Equipment and Consumables

### last_stand.skeletons.ls_shop_controller.ILSShopController.purchaseBundle

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, bundleID, int)

**Attributes and Metadata (JSON):**

{
  "owner_class": "last_stand.skeletons.ls_shop_controller.ILSShopController"
}

**Additional Topics:** Store and Purchases

## Relationships

- last_stand.skeletons.ls_shop_controller.IGameController - **INHERITS** -> __builtin__.object (Runtime class __bases__)
- last_stand.skeletons.ls_shop_controller.IGameController - **DECLARES_METHOD** -> last_stand.skeletons.ls_shop_controller.IGameController.onLobbyStarted (Runtime class dictionary)
- last_stand.skeletons.ls_shop_controller.IGameController - **DECLARES_METHOD** -> last_stand.skeletons.ls_shop_controller.IGameController.fini (Runtime class dictionary)
- last_stand.skeletons.ls_shop_controller.IGameController - **DECLARES_METHOD** -> last_stand.skeletons.ls_shop_controller.IGameController.init (Runtime class dictionary)
- last_stand.skeletons.ls_shop_controller.IGameController - **DECLARES_METHOD** -> last_stand.skeletons.ls_shop_controller.IGameController.onAccountBecomeNonPlayer (Runtime class dictionary)
- last_stand.skeletons.ls_shop_controller.IGameController - **DECLARES_METHOD** -> last_stand.skeletons.ls_shop_controller.IGameController.onAvatarBecomePlayer (Runtime class dictionary)
- last_stand.skeletons.ls_shop_controller.IGameController - **DECLARES_METHOD** -> last_stand.skeletons.ls_shop_controller.IGameController.onAccountBecomePlayer (Runtime class dictionary)
- last_stand.skeletons.ls_shop_controller.IGameController - **DECLARES_METHOD** -> last_stand.skeletons.ls_shop_controller.IGameController.onConnected (Runtime class dictionary)
- last_stand.skeletons.ls_shop_controller.IGameController - **DECLARES_METHOD** -> last_stand.skeletons.ls_shop_controller.IGameController.onServerReplayExiting (Runtime class dictionary)
- last_stand.skeletons.ls_shop_controller.IGameController - **DECLARES_METHOD** -> last_stand.skeletons.ls_shop_controller.IGameController.onDisconnected (Runtime class dictionary)
- last_stand.skeletons.ls_shop_controller.IGameController - **DECLARES_METHOD** -> last_stand.skeletons.ls_shop_controller.IGameController.onServerReplayEntering (Runtime class dictionary)
- last_stand.skeletons.ls_shop_controller.IGameController - **DECLARES_METHOD** -> last_stand.skeletons.ls_shop_controller.IGameController.onLobbyInited (Runtime class dictionary)
- last_stand.skeletons.ls_shop_controller.ILSShopController - **INHERITS** -> skeletons.gui.game_control.IGameController (Runtime class __bases__)
- last_stand.skeletons.ls_shop_controller.ILSShopController - **DECLARES_METHOD** -> last_stand.skeletons.ls_shop_controller.ILSShopController.getProgressPointsInBundle (Runtime class dictionary)
- last_stand.skeletons.ls_shop_controller.ILSShopController - **DECLARES_METHOD** -> last_stand.skeletons.ls_shop_controller.ILSShopController.purchaseBundle (Runtime class dictionary)
- last_stand.skeletons.ls_shop_controller.ILSShopController - **DECLARES_METHOD** -> last_stand.skeletons.ls_shop_controller.ILSShopController.getBundleByID (Runtime class dictionary)
- last_stand.skeletons.ls_shop_controller.ILSShopController - **DECLARES_METHOD** -> last_stand.skeletons.ls_shop_controller.ILSShopController.isEnabled (Runtime class dictionary)
- last_stand.skeletons.ls_shop_controller.ILSShopController - **DECLARES_METHOD** -> last_stand.skeletons.ls_shop_controller.ILSShopController.getPurchaseCount (Runtime class dictionary)
- last_stand.skeletons.ls_shop_controller.ILSShopController - **DECLARES_METHOD** -> last_stand.skeletons.ls_shop_controller.ILSShopController.checkIsEnoughBundles (Runtime class dictionary)
- last_stand.skeletons.ls_shop_controller.ILSShopController - **DECLARES_METHOD** -> last_stand.skeletons.ls_shop_controller.ILSShopController.keyBundles (Runtime class dictionary)