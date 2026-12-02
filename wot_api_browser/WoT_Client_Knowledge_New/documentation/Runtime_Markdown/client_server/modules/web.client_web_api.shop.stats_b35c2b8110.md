# web.client_web_api.shop.stats

- **Source:** REPL
- **Source Status:** CONFIRMED
- **Topic:** Client-Server Communication
- **Identifier:** REPL://module/web.client_web_api.shop.stats
- **Objects:** 36
- **Updated:** 2026-12-02 11:23:40

## Objects

### web.client_web_api.shop.stats

- Type: module
- Evidence Levels: CONFIRMED

**Representation:**

scripts/client/web/client_web_api/shop/stats.pyc

**Attributes and Metadata (JSON):**

{
  "attribute_count": 17, 
  "attribute_names": [
    "BalanceEventHandler", 
    "C2WHandler", 
    "Currency", 
    "IItemsCache", 
    "IWalletController", 
    "absolute_import", 
    "c2w", 
    "dependency", 
    "formatBalance", 
    "formatWalletCurrencyStatuses", 
    "g_clientUpdateManager"
  ]
}

**Additional Topics:** Equipment and Consumables, Store and Purchases

### web.client_web_api.shop.stats.BalanceEventHandler

- Type: class
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "attribute_count": 8, 
  "attribute_names": [
    "_BalanceEventHandler__itemsCache", 
    "_BalanceEventHandler__onBalanceUpdate", 
    "_BalanceEventHandler__onWalletUpdate", 
    "_BalanceEventHandler__walletController", 
    "fini", 
    "init"
  ], 
  "bases": [
    "web.client_web_api.api.C2WHandler"
  ]
}

**Additional Topics:** Events and Handlers, Equipment and Consumables, Store and Purchases

### web.client_web_api.shop.stats.BalanceEventHandler._BalanceEventHandler__onBalanceUpdate

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, *args, **kwargs)

**Attributes and Metadata (JSON):**

{
  "owner_class": "web.client_web_api.shop.stats.BalanceEventHandler"
}

**Additional Topics:** Events and Handlers, Equipment and Consumables, Store and Purchases

### web.client_web_api.shop.stats.BalanceEventHandler._BalanceEventHandler__onWalletUpdate

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, *args, **kwargs)

**Attributes and Metadata (JSON):**

{
  "owner_class": "web.client_web_api.shop.stats.BalanceEventHandler"
}

**Additional Topics:** Events and Handlers, Equipment and Consumables, Store and Purchases

### web.client_web_api.shop.stats.BalanceEventHandler.fini

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "web.client_web_api.shop.stats.BalanceEventHandler"
}

**Additional Topics:** Events and Handlers, Equipment and Consumables, Store and Purchases

### web.client_web_api.shop.stats.BalanceEventHandler.init

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "web.client_web_api.shop.stats.BalanceEventHandler"
}

**Additional Topics:** Events and Handlers, Equipment and Consumables, Store and Purchases

### web.client_web_api.shop.stats.C2WHandler

- Type: class
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "attribute_count": 12, 
  "attribute_names": [
    "_C2WHandler__cachePrevious", 
    "_C2WHandler__hashedEvent", 
    "_C2WHandler__isDuplicate", 
    "_sendWebEvent", 
    "fini", 
    "init", 
    "preventIdentical"
  ], 
  "bases": [
    "__builtin__.object"
  ]
}

**Additional Topics:** Equipment and Consumables, Events and Handlers, Store and Purchases

### web.client_web_api.shop.stats.C2WHandler._C2WHandler__cachePrevious

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, eTime, eType, eData)

**Attributes and Metadata (JSON):**

{
  "owner_class": "web.client_web_api.shop.stats.C2WHandler"
}

**Additional Topics:** Equipment and Consumables, Events and Handlers, Store and Purchases

### web.client_web_api.shop.stats.C2WHandler._C2WHandler__hashedEvent

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (webEvent)

**Attributes and Metadata (JSON):**

{
  "owner_class": "web.client_web_api.shop.stats.C2WHandler"
}

**Additional Topics:** Events and Handlers, Equipment and Consumables, Store and Purchases

### web.client_web_api.shop.stats.C2WHandler._C2WHandler__isDuplicate

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, eTime, eType, eData)

**Attributes and Metadata (JSON):**

{
  "owner_class": "web.client_web_api.shop.stats.C2WHandler"
}

**Additional Topics:** Equipment and Consumables, Events and Handlers, Store and Purchases

### web.client_web_api.shop.stats.C2WHandler._sendWebEvent

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, webEvent)

**Attributes and Metadata (JSON):**

{
  "owner_class": "web.client_web_api.shop.stats.C2WHandler"
}

**Additional Topics:** Events and Handlers, Equipment and Consumables, Store and Purchases

### web.client_web_api.shop.stats.C2WHandler.fini

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "web.client_web_api.shop.stats.C2WHandler"
}

**Additional Topics:** Equipment and Consumables, Events and Handlers, Store and Purchases

### web.client_web_api.shop.stats.C2WHandler.init

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "web.client_web_api.shop.stats.C2WHandler"
}

**Additional Topics:** Equipment and Consumables, Events and Handlers, Store and Purchases

### web.client_web_api.shop.stats.C2WHandler.preventIdentical

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "web.client_web_api.shop.stats.C2WHandler"
}

**Additional Topics:** Events and Handlers, Equipment and Consumables, Store and Purchases

### web.client_web_api.shop.stats.Currency

- Type: class
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "attribute_count": 20, 
  "attribute_names": [
    "ALL", 
    "BPCOIN", 
    "BRCOIN", 
    "BY_WEIGHT", 
    "CREDITS", 
    "CRYSTAL", 
    "EQUIP_COIN", 
    "EVENT_COIN", 
    "FREE_XP", 
    "GOLD", 
    "GUI_ALL", 
    "STPCOIN", 
    "TOUR_COIN", 
    "_CURRENCY_EXTERNAL_MAP", 
    "_CURRENCY_INTERNAL_MAP", 
    "convertExternal", 
    "currencyExternalName", 
    "currencyInternalName"
  ], 
  "bases": [
    "shared_utils.CONST_CONTAINER"
  ]
}

**Additional Topics:** Equipment and Consumables, Progression and Economy, Store and Purchases

### web.client_web_api.shop.stats.Currency.convertExternal

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (cls, **kwargs)

**Attributes and Metadata (JSON):**

{
  "owner_class": "web.client_web_api.shop.stats.Currency"
}

**Additional Topics:** Equipment and Consumables, Localization and Text, Progression and Economy, Store and Purchases

### web.client_web_api.shop.stats.Currency.currencyExternalName

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (cls, currencyName)

**Attributes and Metadata (JSON):**

{
  "owner_class": "web.client_web_api.shop.stats.Currency"
}

**Additional Topics:** Equipment and Consumables, Progression and Economy, Store and Purchases

### web.client_web_api.shop.stats.Currency.currencyInternalName

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (cls, currencyName)

**Attributes and Metadata (JSON):**

{
  "owner_class": "web.client_web_api.shop.stats.Currency"
}

**Additional Topics:** Equipment and Consumables, Progression and Economy, Store and Purchases

### web.client_web_api.shop.stats.IItemsCache

- Type: class
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "attribute_count": 12, 
  "attribute_names": [
    "compatVehiclesCache", 
    "fini", 
    "init", 
    "items", 
    "onDisconnected", 
    "onPMSyncCompleted", 
    "onSyncCompleted", 
    "onSyncStarted", 
    "update", 
    "waitForSync"
  ], 
  "bases": [
    "skeletons.gui.shared.utils.requesters.IRequester"
  ]
}

**Additional Topics:** Equipment and Consumables, Store and Purchases

### web.client_web_api.shop.stats.IItemsCache.compatVehiclesCache

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "web.client_web_api.shop.stats.IItemsCache"
}

**Additional Topics:** Equipment and Consumables, Store and Purchases, Vehicles

### web.client_web_api.shop.stats.IItemsCache.fini

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "web.client_web_api.shop.stats.IItemsCache"
}

**Additional Topics:** Equipment and Consumables, Store and Purchases

### web.client_web_api.shop.stats.IItemsCache.init

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "web.client_web_api.shop.stats.IItemsCache"
}

**Additional Topics:** Equipment and Consumables, Store and Purchases

### web.client_web_api.shop.stats.IItemsCache.items

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "web.client_web_api.shop.stats.IItemsCache"
}

**Additional Topics:** Equipment and Consumables, Store and Purchases

### web.client_web_api.shop.stats.IItemsCache.onDisconnected

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "web.client_web_api.shop.stats.IItemsCache"
}

**Additional Topics:** Equipment and Consumables, Store and Purchases

### web.client_web_api.shop.stats.IItemsCache.update

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "web.client_web_api.shop.stats.IItemsCache"
}

**Additional Topics:** Equipment and Consumables, Store and Purchases

### web.client_web_api.shop.stats.IItemsCache.waitForSync

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "web.client_web_api.shop.stats.IItemsCache"
}

**Additional Topics:** Equipment and Consumables, Store and Purchases

### web.client_web_api.shop.stats.IWalletController

- Type: class
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "attribute_count": 8, 
  "attribute_names": [
    "componentsStatuses", 
    "isAvailable", 
    "isNotAvailable", 
    "isSyncing", 
    "onWalletStatusChanged", 
    "status"
  ], 
  "bases": [
    "skeletons.gui.game_control.IGameController"
  ]
}

**Additional Topics:** Entities and Components, Equipment and Consumables, Store and Purchases

### web.client_web_api.shop.stats.IWalletController.componentsStatuses

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "web.client_web_api.shop.stats.IWalletController"
}

**Additional Topics:** Entities and Components, Equipment and Consumables, User Interface, Store and Purchases

### web.client_web_api.shop.stats.IWalletController.isAvailable

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "web.client_web_api.shop.stats.IWalletController"
}

**Additional Topics:** Entities and Components, Equipment and Consumables, Store and Purchases

### web.client_web_api.shop.stats.IWalletController.isNotAvailable

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "web.client_web_api.shop.stats.IWalletController"
}

**Additional Topics:** Entities and Components, Equipment and Consumables, Store and Purchases

### web.client_web_api.shop.stats.IWalletController.isSyncing

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "web.client_web_api.shop.stats.IWalletController"
}

**Additional Topics:** Entities and Components, Equipment and Consumables, Store and Purchases

### web.client_web_api.shop.stats.IWalletController.status

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "web.client_web_api.shop.stats.IWalletController"
}

**Additional Topics:** Entities and Components, Equipment and Consumables, Store and Purchases

### web.client_web_api.shop.stats.c2w

- Type: function
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "callable": true
}

**Additional Topics:** Equipment and Consumables, Store and Purchases

### web.client_web_api.shop.stats.formatBalance

- Type: function
- Evidence Levels: CONFIRMED
- Signature: (stats)

**Attributes and Metadata (JSON):**

{
  "callable": true
}

**Additional Topics:** Equipment and Consumables, Store and Purchases

### web.client_web_api.shop.stats.formatWalletCurrencyStatuses

- Type: function
- Evidence Levels: CONFIRMED
- Signature: (*args, **kwargs)

**Attributes and Metadata (JSON):**

{
  "callable": true
}

**Additional Topics:** Equipment and Consumables, Progression and Economy, Store and Purchases

### web.client_web_api.shop.stats.g_clientUpdateManager

- Type: runtime_instance
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "attribute_count": 2, 
  "attribute_names": [
    {
      "name": "_ClientUpdateManager__handlers", 
      "type": "__builtin__.dict"
    }, 
    {
      "name": "_ClientUpdateManager__removedHandlers", 
      "type": "__builtin__.set"
    }
  ], 
  "class": "gui.ClientUpdateManager._ClientUpdateManager"
}

**Additional Topics:** Equipment and Consumables, Store and Purchases

## Relationships

- web.client_web_api.shop.stats.BalanceEventHandler - **INHERITS** -> web.client_web_api.api.C2WHandler (Runtime class __bases__)
- web.client_web_api.shop.stats.BalanceEventHandler - **DECLARES_METHOD** -> web.client_web_api.shop.stats.BalanceEventHandler.fini (Runtime class dictionary)
- web.client_web_api.shop.stats.BalanceEventHandler - **DECLARES_METHOD** -> web.client_web_api.shop.stats.BalanceEventHandler.init (Runtime class dictionary)
- web.client_web_api.shop.stats.BalanceEventHandler - **DECLARES_METHOD** -> web.client_web_api.shop.stats.BalanceEventHandler._BalanceEventHandler__onWalletUpdate (Runtime class dictionary)
- web.client_web_api.shop.stats.BalanceEventHandler - **DECLARES_METHOD** -> web.client_web_api.shop.stats.BalanceEventHandler._BalanceEventHandler__onBalanceUpdate (Runtime class dictionary)
- web.client_web_api.shop.stats - **IMPORTS** -> helpers.dependency (Runtime module namespace reference)
- web.client_web_api.shop.stats.Currency - **INHERITS** -> shared_utils.CONST_CONTAINER (Runtime class __bases__)
- web.client_web_api.shop.stats.Currency - **DECLARES_METHOD** -> web.client_web_api.shop.stats.Currency.currencyExternalName (Runtime class dictionary)
- web.client_web_api.shop.stats.Currency - **DECLARES_METHOD** -> web.client_web_api.shop.stats.Currency.currencyInternalName (Runtime class dictionary)
- web.client_web_api.shop.stats.Currency - **DECLARES_METHOD** -> web.client_web_api.shop.stats.Currency.convertExternal (Runtime class dictionary)
- web.client_web_api.shop.stats.C2WHandler - **INHERITS** -> __builtin__.object (Runtime class __bases__)
- web.client_web_api.shop.stats.C2WHandler - **DECLARES_PROPERTY** -> web.client_web_api.shop.stats.C2WHandler.preventIdentical (Runtime property descriptor)
- web.client_web_api.shop.stats.C2WHandler - **DECLARES_METHOD** -> web.client_web_api.shop.stats.C2WHandler._C2WHandler__isDuplicate (Runtime class dictionary)
- web.client_web_api.shop.stats.C2WHandler - **DECLARES_METHOD** -> web.client_web_api.shop.stats.C2WHandler._C2WHandler__cachePrevious (Runtime class dictionary)
- web.client_web_api.shop.stats.C2WHandler - **DECLARES_METHOD** -> web.client_web_api.shop.stats.C2WHandler.fini (Runtime class dictionary)
- web.client_web_api.shop.stats.C2WHandler - **DECLARES_METHOD** -> web.client_web_api.shop.stats.C2WHandler.init (Runtime class dictionary)
- web.client_web_api.shop.stats.C2WHandler - **DECLARES_METHOD** -> web.client_web_api.shop.stats.C2WHandler._C2WHandler__hashedEvent (Runtime class dictionary)
- web.client_web_api.shop.stats.C2WHandler - **DECLARES_METHOD** -> web.client_web_api.shop.stats.C2WHandler._sendWebEvent (Runtime class dictionary)
- web.client_web_api.shop.stats - **EXPOSES_RUNTIME_INSTANCE** -> gui.ClientUpdateManager._ClientUpdateManager (Instance found in module global namespace)
- web.client_web_api.shop.stats.IWalletController - **INHERITS** -> skeletons.gui.game_control.IGameController (Runtime class __bases__)
- web.client_web_api.shop.stats.IWalletController - **DECLARES_PROPERTY** -> web.client_web_api.shop.stats.IWalletController.status (Runtime property descriptor)
- web.client_web_api.shop.stats.IWalletController - **DECLARES_PROPERTY** -> web.client_web_api.shop.stats.IWalletController.componentsStatuses (Runtime property descriptor)
- web.client_web_api.shop.stats.IWalletController - **DECLARES_PROPERTY** -> web.client_web_api.shop.stats.IWalletController.isAvailable (Runtime property descriptor)
- web.client_web_api.shop.stats.IWalletController - **DECLARES_PROPERTY** -> web.client_web_api.shop.stats.IWalletController.isNotAvailable (Runtime property descriptor)
- web.client_web_api.shop.stats.IWalletController - **DECLARES_PROPERTY** -> web.client_web_api.shop.stats.IWalletController.isSyncing (Runtime property descriptor)
- web.client_web_api.shop.stats.IItemsCache - **INHERITS** -> skeletons.gui.shared.utils.requesters.IRequester (Runtime class __bases__)
- web.client_web_api.shop.stats.IItemsCache - **DECLARES_PROPERTY** -> web.client_web_api.shop.stats.IItemsCache.waitForSync (Runtime property descriptor)
- web.client_web_api.shop.stats.IItemsCache - **DECLARES_PROPERTY** -> web.client_web_api.shop.stats.IItemsCache.items (Runtime property descriptor)
- web.client_web_api.shop.stats.IItemsCache - **DECLARES_PROPERTY** -> web.client_web_api.shop.stats.IItemsCache.compatVehiclesCache (Runtime property descriptor)
- web.client_web_api.shop.stats.IItemsCache - **DECLARES_METHOD** -> web.client_web_api.shop.stats.IItemsCache.update (Runtime class dictionary)
- web.client_web_api.shop.stats.IItemsCache - **DECLARES_METHOD** -> web.client_web_api.shop.stats.IItemsCache.fini (Runtime class dictionary)
- web.client_web_api.shop.stats.IItemsCache - **DECLARES_METHOD** -> web.client_web_api.shop.stats.IItemsCache.init (Runtime class dictionary)
- web.client_web_api.shop.stats.IItemsCache - **DECLARES_METHOD** -> web.client_web_api.shop.stats.IItemsCache.onDisconnected (Runtime class dictionary)