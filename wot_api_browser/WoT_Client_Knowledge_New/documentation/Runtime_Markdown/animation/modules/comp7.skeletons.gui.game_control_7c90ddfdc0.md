# comp7.skeletons.gui.game_control

- **Source:** REPL
- **Source Status:** CONFIRMED
- **Topic:** Animation
- **Identifier:** REPL://module/comp7.skeletons.gui.game_control
- **Objects:** 22
- **Updated:** 2026-12-02 10:58:29

## Objects

### comp7.skeletons.gui.game_control

- Type: module
- Evidence Levels: CONFIRMED

**Representation:**

comp7/scripts/client/comp7/skeletons/gui/game_control.pyc

**Attributes and Metadata (JSON):**

{
  "attribute_count": 11, 
  "attribute_names": [
    "IComp7ShopController", 
    "IComp7WeeklyQuestsController", 
    "IGameController", 
    "absolute_import", 
    "typing"
  ]
}

**Additional Topics:** Equipment and Consumables, User Interface

### comp7.skeletons.gui.game_control.IComp7ShopController

- Type: class
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "attribute_count": 10, 
  "attribute_names": [
    "buyProduct", 
    "getProducts", 
    "hasNewDiscounts", 
    "hasNewProducts", 
    "isShopEnabled", 
    "onDataUpdated", 
    "onShopStateChanged", 
    "validateCachedProducts"
  ], 
  "bases": [
    "skeletons.gui.game_control.IGameController"
  ]
}

**Additional Topics:** Entities and Components, Equipment and Consumables, User Interface, Store and Purchases

### comp7.skeletons.gui.game_control.IComp7ShopController.buyProduct

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, productCode)

**Attributes and Metadata (JSON):**

{
  "owner_class": "comp7.skeletons.gui.game_control.IComp7ShopController"
}

**Additional Topics:** Store and Purchases, Entities and Components, Equipment and Consumables, User Interface

### comp7.skeletons.gui.game_control.IComp7ShopController.getProducts

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "comp7.skeletons.gui.game_control.IComp7ShopController"
}

**Additional Topics:** Store and Purchases, Entities and Components, Equipment and Consumables, User Interface

### comp7.skeletons.gui.game_control.IComp7ShopController.hasNewDiscounts

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, newRank)

**Attributes and Metadata (JSON):**

{
  "owner_class": "comp7.skeletons.gui.game_control.IComp7ShopController"
}

**Additional Topics:** Entities and Components, Equipment and Consumables, User Interface, Store and Purchases

### comp7.skeletons.gui.game_control.IComp7ShopController.hasNewProducts

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, rank)

**Attributes and Metadata (JSON):**

{
  "owner_class": "comp7.skeletons.gui.game_control.IComp7ShopController"
}

**Additional Topics:** Store and Purchases, Entities and Components, Equipment and Consumables, User Interface

### comp7.skeletons.gui.game_control.IComp7ShopController.isShopEnabled

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "comp7.skeletons.gui.game_control.IComp7ShopController"
}

**Additional Topics:** Entities and Components, Equipment and Consumables, User Interface, Store and Purchases

### comp7.skeletons.gui.game_control.IComp7ShopController.validateCachedProducts

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "comp7.skeletons.gui.game_control.IComp7ShopController"
}

**Additional Topics:** Store and Purchases, Entities and Components, Equipment and Consumables, User Interface

### comp7.skeletons.gui.game_control.IComp7WeeklyQuestsController

- Type: class
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "attribute_count": 4, 
  "attribute_names": [
    "getQuests", 
    "onWeeklyQuestsUpdated"
  ], 
  "bases": [
    "skeletons.gui.game_control.IGameController"
  ]
}

**Additional Topics:** Entities and Components, Equipment and Consumables, User Interface, Missions and Objectives

### comp7.skeletons.gui.game_control.IComp7WeeklyQuestsController.getQuests

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "comp7.skeletons.gui.game_control.IComp7WeeklyQuestsController"
}

**Additional Topics:** Entities and Components, Equipment and Consumables, User Interface, Missions and Objectives

### comp7.skeletons.gui.game_control.IGameController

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

**Additional Topics:** Entities and Components, Equipment and Consumables, User Interface

### comp7.skeletons.gui.game_control.IGameController.fini

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "comp7.skeletons.gui.game_control.IGameController"
}

**Additional Topics:** Entities and Components, Equipment and Consumables, User Interface

### comp7.skeletons.gui.game_control.IGameController.init

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "comp7.skeletons.gui.game_control.IGameController"
}

**Additional Topics:** Entities and Components, Equipment and Consumables, User Interface

### comp7.skeletons.gui.game_control.IGameController.onAccountBecomeNonPlayer

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "comp7.skeletons.gui.game_control.IGameController"
}

**Additional Topics:** Entities and Components, Equipment and Consumables, User Interface

### comp7.skeletons.gui.game_control.IGameController.onAccountBecomePlayer

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "comp7.skeletons.gui.game_control.IGameController"
}

**Additional Topics:** Entities and Components, Equipment and Consumables, User Interface

### comp7.skeletons.gui.game_control.IGameController.onAvatarBecomePlayer

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "comp7.skeletons.gui.game_control.IGameController"
}

**Additional Topics:** Entities and Components, Equipment and Consumables, User Interface

### comp7.skeletons.gui.game_control.IGameController.onConnected

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "comp7.skeletons.gui.game_control.IGameController"
}

**Additional Topics:** Entities and Components, Equipment and Consumables, User Interface

### comp7.skeletons.gui.game_control.IGameController.onDisconnected

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "comp7.skeletons.gui.game_control.IGameController"
}

**Additional Topics:** Entities and Components, Equipment and Consumables, User Interface

### comp7.skeletons.gui.game_control.IGameController.onLobbyInited

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, event)

**Attributes and Metadata (JSON):**

{
  "owner_class": "comp7.skeletons.gui.game_control.IGameController"
}

**Additional Topics:** Entities and Components, Equipment and Consumables, User Interface

### comp7.skeletons.gui.game_control.IGameController.onLobbyStarted

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, ctx)

**Attributes and Metadata (JSON):**

{
  "owner_class": "comp7.skeletons.gui.game_control.IGameController"
}

**Additional Topics:** Entities and Components, Equipment and Consumables, User Interface

### comp7.skeletons.gui.game_control.IGameController.onServerReplayEntering

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "comp7.skeletons.gui.game_control.IGameController"
}

**Additional Topics:** Client-Server Communication, Entities and Components, Equipment and Consumables, User Interface

### comp7.skeletons.gui.game_control.IGameController.onServerReplayExiting

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "comp7.skeletons.gui.game_control.IGameController"
}

**Additional Topics:** Client-Server Communication, Entities and Components, Equipment and Consumables, User Interface

## Relationships

- comp7.skeletons.gui.game_control.IGameController - **INHERITS** -> __builtin__.object (Runtime class __bases__)
- comp7.skeletons.gui.game_control.IGameController - **DECLARES_METHOD** -> comp7.skeletons.gui.game_control.IGameController.onLobbyStarted (Runtime class dictionary)
- comp7.skeletons.gui.game_control.IGameController - **DECLARES_METHOD** -> comp7.skeletons.gui.game_control.IGameController.fini (Runtime class dictionary)
- comp7.skeletons.gui.game_control.IGameController - **DECLARES_METHOD** -> comp7.skeletons.gui.game_control.IGameController.init (Runtime class dictionary)
- comp7.skeletons.gui.game_control.IGameController - **DECLARES_METHOD** -> comp7.skeletons.gui.game_control.IGameController.onAccountBecomeNonPlayer (Runtime class dictionary)
- comp7.skeletons.gui.game_control.IGameController - **DECLARES_METHOD** -> comp7.skeletons.gui.game_control.IGameController.onAvatarBecomePlayer (Runtime class dictionary)
- comp7.skeletons.gui.game_control.IGameController - **DECLARES_METHOD** -> comp7.skeletons.gui.game_control.IGameController.onAccountBecomePlayer (Runtime class dictionary)
- comp7.skeletons.gui.game_control.IGameController - **DECLARES_METHOD** -> comp7.skeletons.gui.game_control.IGameController.onConnected (Runtime class dictionary)
- comp7.skeletons.gui.game_control.IGameController - **DECLARES_METHOD** -> comp7.skeletons.gui.game_control.IGameController.onServerReplayExiting (Runtime class dictionary)
- comp7.skeletons.gui.game_control.IGameController - **DECLARES_METHOD** -> comp7.skeletons.gui.game_control.IGameController.onDisconnected (Runtime class dictionary)
- comp7.skeletons.gui.game_control.IGameController - **DECLARES_METHOD** -> comp7.skeletons.gui.game_control.IGameController.onServerReplayEntering (Runtime class dictionary)
- comp7.skeletons.gui.game_control.IGameController - **DECLARES_METHOD** -> comp7.skeletons.gui.game_control.IGameController.onLobbyInited (Runtime class dictionary)
- comp7.skeletons.gui.game_control.IComp7WeeklyQuestsController - **INHERITS** -> skeletons.gui.game_control.IGameController (Runtime class __bases__)
- comp7.skeletons.gui.game_control.IComp7WeeklyQuestsController - **DECLARES_METHOD** -> comp7.skeletons.gui.game_control.IComp7WeeklyQuestsController.getQuests (Runtime class dictionary)
- comp7.skeletons.gui.game_control.IComp7ShopController - **INHERITS** -> skeletons.gui.game_control.IGameController (Runtime class __bases__)
- comp7.skeletons.gui.game_control.IComp7ShopController - **DECLARES_METHOD** -> comp7.skeletons.gui.game_control.IComp7ShopController.validateCachedProducts (Runtime class dictionary)
- comp7.skeletons.gui.game_control.IComp7ShopController - **DECLARES_METHOD** -> comp7.skeletons.gui.game_control.IComp7ShopController.buyProduct (Runtime class dictionary)
- comp7.skeletons.gui.game_control.IComp7ShopController - **DECLARES_METHOD** -> comp7.skeletons.gui.game_control.IComp7ShopController.hasNewProducts (Runtime class dictionary)
- comp7.skeletons.gui.game_control.IComp7ShopController - **DECLARES_PROPERTY** -> comp7.skeletons.gui.game_control.IComp7ShopController.isShopEnabled (Runtime property descriptor)
- comp7.skeletons.gui.game_control.IComp7ShopController - **DECLARES_METHOD** -> comp7.skeletons.gui.game_control.IComp7ShopController.getProducts (Runtime class dictionary)
- comp7.skeletons.gui.game_control.IComp7ShopController - **DECLARES_METHOD** -> comp7.skeletons.gui.game_control.IComp7ShopController.hasNewDiscounts (Runtime class dictionary)
- comp7.skeletons.gui.game_control - **IMPORTS** -> typing (Runtime module namespace reference)