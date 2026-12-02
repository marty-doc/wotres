# holiday_ops.helpers.ho_currencies_helper

- **Source:** REPL
- **Source Status:** CONFIRMED
- **Topic:** Equipment and Consumables
- **Identifier:** REPL://module/holiday_ops.helpers.ho_currencies_helper
- **Objects:** 42
- **Updated:** 2026-12-02 11:19:42

## Objects

### holiday_ops.helpers.ho_currencies_helper

- Type: module
- Evidence Levels: CONFIRMED

**Representation:**

holiday_ops/scripts/client/holiday_ops/helpers/ho_currencies_helper.pyc

**Attributes and Metadata (JSON):**

{
  "attribute_count": 20, 
  "attribute_names": [
    "DynamicMoney", 
    "Event", 
    "EventManager", 
    "HOCurrenciesHelper", 
    "HOCurrency", 
    "IItemsCache", 
    "absolute_import", 
    "dependency", 
    "g_clientUpdateManager", 
    "getCoinToken", 
    "getCoinType", 
    "getHOGeneralConfig", 
    "typing", 
    "viewvalues"
  ]
}

### holiday_ops.helpers.ho_currencies_helper.DynamicMoney

- Type: class
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "attribute_count": 10, 
  "attribute_names": [
    "UNDEFINED", 
    "isCompound", 
    "isDynCompound", 
    "isSpecCompound", 
    "toMoneyTuple"
  ], 
  "bases": [
    "gui.shared.money.Money"
  ]
}

### holiday_ops.helpers.ho_currencies_helper.DynamicMoney.isCompound

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "holiday_ops.helpers.ho_currencies_helper.DynamicMoney"
}

### holiday_ops.helpers.ho_currencies_helper.DynamicMoney.isDynCompound

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "holiday_ops.helpers.ho_currencies_helper.DynamicMoney"
}

### holiday_ops.helpers.ho_currencies_helper.DynamicMoney.isSpecCompound

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, currencies)

**Attributes and Metadata (JSON):**

{
  "owner_class": "holiday_ops.helpers.ho_currencies_helper.DynamicMoney"
}

### holiday_ops.helpers.ho_currencies_helper.DynamicMoney.toMoneyTuple

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "holiday_ops.helpers.ho_currencies_helper.DynamicMoney"
}

### holiday_ops.helpers.ho_currencies_helper.Event

- Type: class
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "attribute_count": 10, 
  "attribute_names": [
    "clear"
  ], 
  "bases": [
    "__builtin__.list"
  ]
}

**Additional Topics:** Events and Handlers

### holiday_ops.helpers.ho_currencies_helper.Event.clear

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "holiday_ops.helpers.ho_currencies_helper.Event"
}

**Additional Topics:** Events and Handlers

### holiday_ops.helpers.ho_currencies_helper.EventManager

- Type: class
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "attribute_count": 8, 
  "attribute_names": [
    "_EventManager__events", 
    "clear", 
    "hasAnyListener", 
    "register"
  ], 
  "bases": [
    "__builtin__.object"
  ]
}

**Additional Topics:** Events and Handlers

### holiday_ops.helpers.ho_currencies_helper.EventManager.clear

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "holiday_ops.helpers.ho_currencies_helper.EventManager"
}

**Additional Topics:** Events and Handlers

### holiday_ops.helpers.ho_currencies_helper.EventManager.hasAnyListener

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "holiday_ops.helpers.ho_currencies_helper.EventManager"
}

**Additional Topics:** Events and Handlers

### holiday_ops.helpers.ho_currencies_helper.EventManager.register

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, event)

**Attributes and Metadata (JSON):**

{
  "owner_class": "holiday_ops.helpers.ho_currencies_helper.EventManager"
}

**Additional Topics:** Events and Handlers

### holiday_ops.helpers.ho_currencies_helper.HOCurrenciesHelper

- Type: class
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "attribute_count": 21, 
  "attribute_names": [
    "_HOCurrenciesHelper__addEventHandlers", 
    "_HOCurrenciesHelper__initBalanceCurrencies", 
    "_HOCurrenciesHelper__itemsCache", 
    "_HOCurrenciesHelper__onTokensChanged", 
    "_HOCurrenciesHelper__removeEventHandlers", 
    "_HOCurrenciesHelper__updateBalanceCurrencies", 
    "_HOCurrenciesHelper__updateCoinsCount", 
    "_HOCurrenciesHelper__updateDynamicCurrencies", 
    "calculateInitialValueByReceived", 
    "clear", 
    "getCoins", 
    "getCoinsCount", 
    "getResourceBalance", 
    "getResourceConverterCoefficients", 
    "getResourcesBalance", 
    "onLobbyInited"
  ], 
  "bases": [
    "__builtin__.object"
  ]
}

### holiday_ops.helpers.ho_currencies_helper.HOCurrenciesHelper._HOCurrenciesHelper__addEventHandlers

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "holiday_ops.helpers.ho_currencies_helper.HOCurrenciesHelper"
}

**Additional Topics:** Events and Handlers

### holiday_ops.helpers.ho_currencies_helper.HOCurrenciesHelper._HOCurrenciesHelper__initBalanceCurrencies

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "holiday_ops.helpers.ho_currencies_helper.HOCurrenciesHelper"
}

### holiday_ops.helpers.ho_currencies_helper.HOCurrenciesHelper._HOCurrenciesHelper__onTokensChanged

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, tokens)

**Attributes and Metadata (JSON):**

{
  "owner_class": "holiday_ops.helpers.ho_currencies_helper.HOCurrenciesHelper"
}

### holiday_ops.helpers.ho_currencies_helper.HOCurrenciesHelper._HOCurrenciesHelper__removeEventHandlers

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "holiday_ops.helpers.ho_currencies_helper.HOCurrenciesHelper"
}

**Additional Topics:** Events and Handlers

### holiday_ops.helpers.ho_currencies_helper.HOCurrenciesHelper._HOCurrenciesHelper__updateBalanceCurrencies

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "holiday_ops.helpers.ho_currencies_helper.HOCurrenciesHelper"
}

### holiday_ops.helpers.ho_currencies_helper.HOCurrenciesHelper._HOCurrenciesHelper__updateCoinsCount

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "holiday_ops.helpers.ho_currencies_helper.HOCurrenciesHelper"
}

### holiday_ops.helpers.ho_currencies_helper.HOCurrenciesHelper._HOCurrenciesHelper__updateDynamicCurrencies

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, currencies)

**Attributes and Metadata (JSON):**

{
  "owner_class": "holiday_ops.helpers.ho_currencies_helper.HOCurrenciesHelper"
}

### holiday_ops.helpers.ho_currencies_helper.HOCurrenciesHelper.calculateInitialValueByReceived

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (value)

**Attributes and Metadata (JSON):**

{
  "owner_class": "holiday_ops.helpers.ho_currencies_helper.HOCurrenciesHelper"
}

### holiday_ops.helpers.ho_currencies_helper.HOCurrenciesHelper.clear

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "holiday_ops.helpers.ho_currencies_helper.HOCurrenciesHelper"
}

### holiday_ops.helpers.ho_currencies_helper.HOCurrenciesHelper.getCoins

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "holiday_ops.helpers.ho_currencies_helper.HOCurrenciesHelper"
}

### holiday_ops.helpers.ho_currencies_helper.HOCurrenciesHelper.getCoinsCount

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "holiday_ops.helpers.ho_currencies_helper.HOCurrenciesHelper"
}

### holiday_ops.helpers.ho_currencies_helper.HOCurrenciesHelper.getResourceBalance

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "holiday_ops.helpers.ho_currencies_helper.HOCurrenciesHelper"
}

**Additional Topics:** Resources and Configuration

### holiday_ops.helpers.ho_currencies_helper.HOCurrenciesHelper.getResourceConverterCoefficients

- Type: method
- Evidence Levels: CONFIRMED
- Signature: ()

**Attributes and Metadata (JSON):**

{
  "owner_class": "holiday_ops.helpers.ho_currencies_helper.HOCurrenciesHelper"
}

**Additional Topics:** Resources and Configuration

### holiday_ops.helpers.ho_currencies_helper.HOCurrenciesHelper.getResourcesBalance

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "holiday_ops.helpers.ho_currencies_helper.HOCurrenciesHelper"
}

**Additional Topics:** Resources and Configuration

### holiday_ops.helpers.ho_currencies_helper.HOCurrenciesHelper.onLobbyInited

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "holiday_ops.helpers.ho_currencies_helper.HOCurrenciesHelper"
}

### holiday_ops.helpers.ho_currencies_helper.HOCurrency

- Type: class
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "attribute_count": 9, 
  "attribute_names": [
    "ALL", 
    "AMBER", 
    "CRYSTAL", 
    "EMERALD", 
    "IRON"
  ], 
  "bases": [
    "__builtin__.object"
  ]
}

**Additional Topics:** Progression and Economy

### holiday_ops.helpers.ho_currencies_helper.IItemsCache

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

### holiday_ops.helpers.ho_currencies_helper.IItemsCache.compatVehiclesCache

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "holiday_ops.helpers.ho_currencies_helper.IItemsCache"
}

**Additional Topics:** Vehicles

### holiday_ops.helpers.ho_currencies_helper.IItemsCache.fini

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "holiday_ops.helpers.ho_currencies_helper.IItemsCache"
}

### holiday_ops.helpers.ho_currencies_helper.IItemsCache.init

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "holiday_ops.helpers.ho_currencies_helper.IItemsCache"
}

### holiday_ops.helpers.ho_currencies_helper.IItemsCache.items

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "holiday_ops.helpers.ho_currencies_helper.IItemsCache"
}

### holiday_ops.helpers.ho_currencies_helper.IItemsCache.onDisconnected

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "holiday_ops.helpers.ho_currencies_helper.IItemsCache"
}

### holiday_ops.helpers.ho_currencies_helper.IItemsCache.update

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "holiday_ops.helpers.ho_currencies_helper.IItemsCache"
}

### holiday_ops.helpers.ho_currencies_helper.IItemsCache.waitForSync

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "holiday_ops.helpers.ho_currencies_helper.IItemsCache"
}

**Additional Topics:** Client-Server Communication

### holiday_ops.helpers.ho_currencies_helper.g_clientUpdateManager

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

**Additional Topics:** Client-Server Communication

### holiday_ops.helpers.ho_currencies_helper.getCoinToken

- Type: function
- Evidence Levels: CONFIRMED
- Signature: ()

**Attributes and Metadata (JSON):**

{
  "callable": true
}

### holiday_ops.helpers.ho_currencies_helper.getCoinType

- Type: function
- Evidence Levels: CONFIRMED
- Signature: ()

**Attributes and Metadata (JSON):**

{
  "callable": true
}

### holiday_ops.helpers.ho_currencies_helper.getHOGeneralConfig

- Type: function
- Evidence Levels: CONFIRMED
- Signature: (*args, **kwargs)

**Attributes and Metadata (JSON):**

{
  "callable": true
}

**Additional Topics:** Resources and Configuration

### holiday_ops.helpers.ho_currencies_helper.viewvalues

- Type: function
- Evidence Levels: CONFIRMED
- Signature: (obj, **kwargs)

**Attributes and Metadata (JSON):**

{
  "callable": true
}

**Additional Topics:** User Interface

## Relationships

- holiday_ops.helpers.ho_currencies_helper - **IMPORTS** -> helpers.dependency (Runtime module namespace reference)
- holiday_ops.helpers.ho_currencies_helper.HOCurrenciesHelper - **INHERITS** -> __builtin__.object (Runtime class __bases__)
- holiday_ops.helpers.ho_currencies_helper.HOCurrenciesHelper - **DECLARES_METHOD** -> holiday_ops.helpers.ho_currencies_helper.HOCurrenciesHelper.getResourcesBalance (Runtime class dictionary)
- holiday_ops.helpers.ho_currencies_helper.HOCurrenciesHelper - **DECLARES_METHOD** -> holiday_ops.helpers.ho_currencies_helper.HOCurrenciesHelper._HOCurrenciesHelper__initBalanceCurrencies (Runtime class dictionary)
- holiday_ops.helpers.ho_currencies_helper.HOCurrenciesHelper - **DECLARES_METHOD** -> holiday_ops.helpers.ho_currencies_helper.HOCurrenciesHelper.getCoinsCount (Runtime class dictionary)
- holiday_ops.helpers.ho_currencies_helper.HOCurrenciesHelper - **DECLARES_METHOD** -> holiday_ops.helpers.ho_currencies_helper.HOCurrenciesHelper.getResourceBalance (Runtime class dictionary)
- holiday_ops.helpers.ho_currencies_helper.HOCurrenciesHelper - **DECLARES_METHOD** -> holiday_ops.helpers.ho_currencies_helper.HOCurrenciesHelper.getCoins (Runtime class dictionary)
- holiday_ops.helpers.ho_currencies_helper.HOCurrenciesHelper - **DECLARES_METHOD** -> holiday_ops.helpers.ho_currencies_helper.HOCurrenciesHelper.onLobbyInited (Runtime class dictionary)
- holiday_ops.helpers.ho_currencies_helper.HOCurrenciesHelper - **DECLARES_METHOD** -> holiday_ops.helpers.ho_currencies_helper.HOCurrenciesHelper.calculateInitialValueByReceived (Runtime class dictionary)
- holiday_ops.helpers.ho_currencies_helper.HOCurrenciesHelper - **DECLARES_METHOD** -> holiday_ops.helpers.ho_currencies_helper.HOCurrenciesHelper.getResourceConverterCoefficients (Runtime class dictionary)
- holiday_ops.helpers.ho_currencies_helper.HOCurrenciesHelper - **DECLARES_METHOD** -> holiday_ops.helpers.ho_currencies_helper.HOCurrenciesHelper.clear (Runtime class dictionary)
- holiday_ops.helpers.ho_currencies_helper.HOCurrenciesHelper - **DECLARES_METHOD** -> holiday_ops.helpers.ho_currencies_helper.HOCurrenciesHelper._HOCurrenciesHelper__onTokensChanged (Runtime class dictionary)
- holiday_ops.helpers.ho_currencies_helper.HOCurrenciesHelper - **DECLARES_METHOD** -> holiday_ops.helpers.ho_currencies_helper.HOCurrenciesHelper._HOCurrenciesHelper__removeEventHandlers (Runtime class dictionary)
- holiday_ops.helpers.ho_currencies_helper.HOCurrenciesHelper - **DECLARES_METHOD** -> holiday_ops.helpers.ho_currencies_helper.HOCurrenciesHelper._HOCurrenciesHelper__addEventHandlers (Runtime class dictionary)
- holiday_ops.helpers.ho_currencies_helper.HOCurrenciesHelper - **DECLARES_METHOD** -> holiday_ops.helpers.ho_currencies_helper.HOCurrenciesHelper._HOCurrenciesHelper__updateCoinsCount (Runtime class dictionary)
- holiday_ops.helpers.ho_currencies_helper.HOCurrenciesHelper - **DECLARES_METHOD** -> holiday_ops.helpers.ho_currencies_helper.HOCurrenciesHelper._HOCurrenciesHelper__updateDynamicCurrencies (Runtime class dictionary)
- holiday_ops.helpers.ho_currencies_helper.HOCurrenciesHelper - **DECLARES_METHOD** -> holiday_ops.helpers.ho_currencies_helper.HOCurrenciesHelper._HOCurrenciesHelper__updateBalanceCurrencies (Runtime class dictionary)
- holiday_ops.helpers.ho_currencies_helper.DynamicMoney - **INHERITS** -> gui.shared.money.Money (Runtime class __bases__)
- holiday_ops.helpers.ho_currencies_helper.DynamicMoney - **DECLARES_METHOD** -> holiday_ops.helpers.ho_currencies_helper.DynamicMoney.isDynCompound (Runtime class dictionary)
- holiday_ops.helpers.ho_currencies_helper.DynamicMoney - **DECLARES_METHOD** -> holiday_ops.helpers.ho_currencies_helper.DynamicMoney.toMoneyTuple (Runtime class dictionary)
- holiday_ops.helpers.ho_currencies_helper.DynamicMoney - **DECLARES_METHOD** -> holiday_ops.helpers.ho_currencies_helper.DynamicMoney.isSpecCompound (Runtime class dictionary)
- holiday_ops.helpers.ho_currencies_helper.DynamicMoney - **DECLARES_METHOD** -> holiday_ops.helpers.ho_currencies_helper.DynamicMoney.isCompound (Runtime class dictionary)
- holiday_ops.helpers.ho_currencies_helper.EventManager - **INHERITS** -> __builtin__.object (Runtime class __bases__)
- holiday_ops.helpers.ho_currencies_helper.EventManager - **DECLARES_PROPERTY** -> holiday_ops.helpers.ho_currencies_helper.EventManager.hasAnyListener (Runtime property descriptor)
- holiday_ops.helpers.ho_currencies_helper.EventManager - **DECLARES_METHOD** -> holiday_ops.helpers.ho_currencies_helper.EventManager.clear (Runtime class dictionary)
- holiday_ops.helpers.ho_currencies_helper.EventManager - **DECLARES_METHOD** -> holiday_ops.helpers.ho_currencies_helper.EventManager.register (Runtime class dictionary)
- holiday_ops.helpers.ho_currencies_helper - **EXPOSES_RUNTIME_INSTANCE** -> gui.ClientUpdateManager._ClientUpdateManager (Instance found in module global namespace)
- holiday_ops.helpers.ho_currencies_helper - **IMPORTS** -> typing (Runtime module namespace reference)
- holiday_ops.helpers.ho_currencies_helper.HOCurrency - **INHERITS** -> __builtin__.object (Runtime class __bases__)
- holiday_ops.helpers.ho_currencies_helper.IItemsCache - **INHERITS** -> skeletons.gui.shared.utils.requesters.IRequester (Runtime class __bases__)
- holiday_ops.helpers.ho_currencies_helper.IItemsCache - **DECLARES_PROPERTY** -> holiday_ops.helpers.ho_currencies_helper.IItemsCache.waitForSync (Runtime property descriptor)
- holiday_ops.helpers.ho_currencies_helper.IItemsCache - **DECLARES_PROPERTY** -> holiday_ops.helpers.ho_currencies_helper.IItemsCache.items (Runtime property descriptor)
- holiday_ops.helpers.ho_currencies_helper.IItemsCache - **DECLARES_PROPERTY** -> holiday_ops.helpers.ho_currencies_helper.IItemsCache.compatVehiclesCache (Runtime property descriptor)
- holiday_ops.helpers.ho_currencies_helper.IItemsCache - **DECLARES_METHOD** -> holiday_ops.helpers.ho_currencies_helper.IItemsCache.update (Runtime class dictionary)
- holiday_ops.helpers.ho_currencies_helper.IItemsCache - **DECLARES_METHOD** -> holiday_ops.helpers.ho_currencies_helper.IItemsCache.fini (Runtime class dictionary)
- holiday_ops.helpers.ho_currencies_helper.IItemsCache - **DECLARES_METHOD** -> holiday_ops.helpers.ho_currencies_helper.IItemsCache.init (Runtime class dictionary)
- holiday_ops.helpers.ho_currencies_helper.IItemsCache - **DECLARES_METHOD** -> holiday_ops.helpers.ho_currencies_helper.IItemsCache.onDisconnected (Runtime class dictionary)
- holiday_ops.helpers.ho_currencies_helper.Event - **INHERITS** -> __builtin__.list (Runtime class __bases__)
- holiday_ops.helpers.ho_currencies_helper.Event - **DECLARES_METHOD** -> holiday_ops.helpers.ho_currencies_helper.Event.clear (Runtime class dictionary)