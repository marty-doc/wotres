# gui.wgcg

- **Source:** REPL
- **Source Status:** CONFIRMED
- **Topic:** Equipment and Consumables
- **Identifier:** REPL://module/gui.wgcg
- **Objects:** 31
- **Updated:** 2026-12-02 11:17:48

## Objects

### gui.wgcg

- Type: module
- Evidence Levels: CONFIRMED

**Representation:**

scripts/client/gui/wgcg/__init__.pyc

**Attributes and Metadata (JSON):**

{
  "attribute_count": 37, 
  "attribute_names": [
    "IWebController", 
    "IWotShopController", 
    "agate", 
    "base", 
    "clan", 
    "clan_supply", 
    "craftmachine", 
    "elen", 
    "external_battle_handlers", 
    "factory", 
    "friends_service", 
    "getWebServicesConfig", 
    "gift_system", 
    "hof", 
    "ingame_tournaments", 
    "loadouts_assistant", 
    "mapbox", 
    "promo_screens", 
    "rank", 
    "requests", 
    "settings", 
    "states", 
    "strongholds", 
    "subscriptions", 
    "uilogging", 
    "utils", 
    "w2gt", 
    "web_controller", 
    "wot_shop"
  ]
}

**Additional Topics:** User Interface

### gui.wgcg.IWebController

- Type: class
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "attribute_count": 31, 
  "attribute_names": [
    "addListener", 
    "changeState", 
    "clearClanCommonDataCache", 
    "fini", 
    "getAccessTokenData", 
    "getAccountProfile", 
    "getClanCommonData", 
    "getClanDbID", 
    "getClanDossier", 
    "getLimits", 
    "getStateID", 
    "getWebRequester", 
    "init", 
    "invalidate", 
    "isAvailable", 
    "isEnabled", 
    "isLoggedOn", 
    "isStarted", 
    "login", 
    "onStateUpdated", 
    "removeListener", 
    "requestUsers", 
    "resyncLogin", 
    "sendRequest", 
    "start", 
    "stop", 
    "updateClanCommonDataCache"
  ], 
  "bases": [
    "__builtin__.object"
  ]
}

**Additional Topics:** Entities and Components, User Interface

### gui.wgcg.IWebController.addListener

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, listener)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.wgcg.IWebController"
}

**Additional Topics:** Entities and Components, Events and Handlers, User Interface

### gui.wgcg.IWebController.changeState

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, state)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.wgcg.IWebController"
}

**Additional Topics:** Entities and Components, User Interface

### gui.wgcg.IWebController.clearClanCommonDataCache

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.wgcg.IWebController"
}

**Additional Topics:** Clans and Team Play, Entities and Components, User Interface

### gui.wgcg.IWebController.fini

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.wgcg.IWebController"
}

**Additional Topics:** Entities and Components, User Interface

### gui.wgcg.IWebController.getAccessTokenData

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.wgcg.IWebController"
}

**Additional Topics:** Entities and Components, User Interface

### gui.wgcg.IWebController.getAccountProfile

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.wgcg.IWebController"
}

**Additional Topics:** Entities and Components, User Interface

### gui.wgcg.IWebController.getClanCommonData

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, clanDbID)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.wgcg.IWebController"
}

**Additional Topics:** Clans and Team Play, Entities and Components, User Interface

### gui.wgcg.IWebController.getClanDbID

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.wgcg.IWebController"
}

**Additional Topics:** Clans and Team Play, Entities and Components, User Interface

### gui.wgcg.IWebController.getClanDossier

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.wgcg.IWebController"
}

**Additional Topics:** Clans and Team Play, Entities and Components, User Interface

### gui.wgcg.IWebController.getLimits

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.wgcg.IWebController"
}

**Additional Topics:** Entities and Components, User Interface

### gui.wgcg.IWebController.getStateID

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.wgcg.IWebController"
}

**Additional Topics:** Entities and Components, User Interface

### gui.wgcg.IWebController.getWebRequester

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.wgcg.IWebController"
}

**Additional Topics:** Client-Server Communication, Entities and Components, User Interface, Missions and Objectives

### gui.wgcg.IWebController.init

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.wgcg.IWebController"
}

**Additional Topics:** Entities and Components, User Interface

### gui.wgcg.IWebController.invalidate

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.wgcg.IWebController"
}

**Additional Topics:** Entities and Components, User Interface, Security and Validation

### gui.wgcg.IWebController.isAvailable

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.wgcg.IWebController"
}

**Additional Topics:** Entities and Components, User Interface

### gui.wgcg.IWebController.isEnabled

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.wgcg.IWebController"
}

**Additional Topics:** Entities and Components, User Interface

### gui.wgcg.IWebController.isLoggedOn

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.wgcg.IWebController"
}

**Additional Topics:** Entities and Components, User Interface

### gui.wgcg.IWebController.isStarted

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.wgcg.IWebController"
}

**Additional Topics:** Entities and Components, User Interface

### gui.wgcg.IWebController.login

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, callback)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.wgcg.IWebController"
}

**Additional Topics:** Entities and Components, User Interface

### gui.wgcg.IWebController.onStateUpdated

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.wgcg.IWebController"
}

**Additional Topics:** Entities and Components, User Interface

### gui.wgcg.IWebController.removeListener

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, listener)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.wgcg.IWebController"
}

**Additional Topics:** Entities and Components, Events and Handlers, User Interface

### gui.wgcg.IWebController.requestUsers

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, dbIDs, callback)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.wgcg.IWebController"
}

**Additional Topics:** Client-Server Communication, Entities and Components, User Interface, Missions and Objectives

### gui.wgcg.IWebController.resyncLogin

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.wgcg.IWebController"
}

**Additional Topics:** Client-Server Communication, Entities and Components, User Interface

### gui.wgcg.IWebController.sendRequest

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.wgcg.IWebController"
}

**Additional Topics:** Client-Server Communication, Entities and Components, User Interface, Missions and Objectives

### gui.wgcg.IWebController.start

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.wgcg.IWebController"
}

**Additional Topics:** Entities and Components, User Interface

### gui.wgcg.IWebController.stop

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.wgcg.IWebController"
}

**Additional Topics:** Entities and Components, User Interface

### gui.wgcg.IWebController.updateClanCommonDataCache

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, cache)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.wgcg.IWebController"
}

**Additional Topics:** Clans and Team Play, Entities and Components, User Interface

### gui.wgcg.IWotShopController

- Type: class
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "attribute_count": 2, 
  "attribute_names": [], 
  "bases": [
    "gui.wgcg.wot_shop.controller.IShopController"
  ]
}

**Additional Topics:** Entities and Components, User Interface, Store and Purchases

### gui.wgcg.getWebServicesConfig

- Type: function
- Evidence Levels: CONFIRMED
- Signature: (manager)

**Attributes and Metadata (JSON):**

{
  "callable": true
}

**Additional Topics:** User Interface, Resources and Configuration

## Relationships

- gui.wgcg - **IMPORTS** -> gui.wgcg.hof (Runtime module namespace reference)
- gui.wgcg - **IMPORTS** -> gui.wgcg.promo_screens (Runtime module namespace reference)
- gui.wgcg - **IMPORTS** -> gui.wgcg.friends_service (Runtime module namespace reference)
- gui.wgcg - **IMPORTS** -> gui.wgcg.strongholds (Runtime module namespace reference)
- gui.wgcg - **IMPORTS** -> gui.wgcg.subscriptions (Runtime module namespace reference)
- gui.wgcg.IWebController - **INHERITS** -> __builtin__.object (Runtime class __bases__)
- gui.wgcg.IWebController - **DECLARES_METHOD** -> gui.wgcg.IWebController.invalidate (Runtime class dictionary)
- gui.wgcg.IWebController - **DECLARES_METHOD** -> gui.wgcg.IWebController.addListener (Runtime class dictionary)
- gui.wgcg.IWebController - **DECLARES_METHOD** -> gui.wgcg.IWebController.getAccountProfile (Runtime class dictionary)
- gui.wgcg.IWebController - **DECLARES_METHOD** -> gui.wgcg.IWebController.requestUsers (Runtime class dictionary)
- gui.wgcg.IWebController - **DECLARES_METHOD** -> gui.wgcg.IWebController.getClanCommonData (Runtime class dictionary)
- gui.wgcg.IWebController - **DECLARES_METHOD** -> gui.wgcg.IWebController.stop (Runtime class dictionary)
- gui.wgcg.IWebController - **DECLARES_METHOD** -> gui.wgcg.IWebController.getClanDbID (Runtime class dictionary)
- gui.wgcg.IWebController - **DECLARES_METHOD** -> gui.wgcg.IWebController.isLoggedOn (Runtime class dictionary)
- gui.wgcg.IWebController - **DECLARES_METHOD** -> gui.wgcg.IWebController.fini (Runtime class dictionary)
- gui.wgcg.IWebController - **DECLARES_METHOD** -> gui.wgcg.IWebController.sendRequest (Runtime class dictionary)
- gui.wgcg.IWebController - **DECLARES_METHOD** -> gui.wgcg.IWebController.login (Runtime class dictionary)
- gui.wgcg.IWebController - **DECLARES_METHOD** -> gui.wgcg.IWebController.removeListener (Runtime class dictionary)
- gui.wgcg.IWebController - **DECLARES_METHOD** -> gui.wgcg.IWebController.getLimits (Runtime class dictionary)
- gui.wgcg.IWebController - **DECLARES_METHOD** -> gui.wgcg.IWebController.isAvailable (Runtime class dictionary)
- gui.wgcg.IWebController - **DECLARES_METHOD** -> gui.wgcg.IWebController.getClanDossier (Runtime class dictionary)
- gui.wgcg.IWebController - **DECLARES_METHOD** -> gui.wgcg.IWebController.resyncLogin (Runtime class dictionary)
- gui.wgcg.IWebController - **DECLARES_METHOD** -> gui.wgcg.IWebController.getWebRequester (Runtime class dictionary)
- gui.wgcg.IWebController - **DECLARES_PROPERTY** -> gui.wgcg.IWebController.isStarted (Runtime property descriptor)
- gui.wgcg.IWebController - **DECLARES_METHOD** -> gui.wgcg.IWebController.start (Runtime class dictionary)
- gui.wgcg.IWebController - **DECLARES_METHOD** -> gui.wgcg.IWebController.init (Runtime class dictionary)
- gui.wgcg.IWebController - **DECLARES_METHOD** -> gui.wgcg.IWebController.changeState (Runtime class dictionary)
- gui.wgcg.IWebController - **DECLARES_METHOD** -> gui.wgcg.IWebController.getStateID (Runtime class dictionary)
- gui.wgcg.IWebController - **DECLARES_METHOD** -> gui.wgcg.IWebController.onStateUpdated (Runtime class dictionary)
- gui.wgcg.IWebController - **DECLARES_METHOD** -> gui.wgcg.IWebController.clearClanCommonDataCache (Runtime class dictionary)
- gui.wgcg.IWebController - **DECLARES_METHOD** -> gui.wgcg.IWebController.getAccessTokenData (Runtime class dictionary)
- gui.wgcg.IWebController - **DECLARES_METHOD** -> gui.wgcg.IWebController.isEnabled (Runtime class dictionary)
- gui.wgcg.IWebController - **DECLARES_METHOD** -> gui.wgcg.IWebController.updateClanCommonDataCache (Runtime class dictionary)
- gui.wgcg - **IMPORTS** -> gui.wgcg.wot_shop (Runtime module namespace reference)
- gui.wgcg - **IMPORTS** -> gui.wgcg.rank (Runtime module namespace reference)
- gui.wgcg - **IMPORTS** -> gui.wgcg.factory (Runtime module namespace reference)
- gui.wgcg - **IMPORTS** -> gui.wgcg.states (Runtime module namespace reference)
- gui.wgcg - **IMPORTS** -> gui.wgcg.base (Runtime module namespace reference)
- gui.wgcg - **IMPORTS** -> gui.wgcg.craftmachine (Runtime module namespace reference)
- gui.wgcg - **IMPORTS** -> gui.wgcg.w2gt (Runtime module namespace reference)
- gui.wgcg - **IMPORTS** -> gui.wgcg.ingame_tournaments (Runtime module namespace reference)
- gui.wgcg - **IMPORTS** -> gui.wgcg.clan_supply (Runtime module namespace reference)
- gui.wgcg - **IMPORTS** -> gui.wgcg.utils (Runtime module namespace reference)
- gui.wgcg - **IMPORTS** -> gui.wgcg.clan (Runtime module namespace reference)
- gui.wgcg - **IMPORTS** -> gui.wgcg.web_controller (Runtime module namespace reference)
- gui.wgcg.IWotShopController - **INHERITS** -> gui.wgcg.wot_shop.controller.IShopController (Runtime class __bases__)
- gui.wgcg - **IMPORTS** -> gui.wgcg.loadouts_assistant (Runtime module namespace reference)
- gui.wgcg - **IMPORTS** -> gui.wgcg.external_battle_handlers (Runtime module namespace reference)
- gui.wgcg - **IMPORTS** -> gui.wgcg.settings (Runtime module namespace reference)
- gui.wgcg - **IMPORTS** -> gui.wgcg.gift_system (Runtime module namespace reference)
- gui.wgcg - **IMPORTS** -> gui.wgcg.elen (Runtime module namespace reference)
- gui.wgcg - **IMPORTS** -> gui.wgcg.mapbox (Runtime module namespace reference)
- gui.wgcg - **IMPORTS** -> gui.wgcg.uilogging (Runtime module namespace reference)
- gui.wgcg - **IMPORTS** -> gui.wgcg.agate (Runtime module namespace reference)
- gui.wgcg - **IMPORTS** -> gui.wgcg.requests (Runtime module namespace reference)