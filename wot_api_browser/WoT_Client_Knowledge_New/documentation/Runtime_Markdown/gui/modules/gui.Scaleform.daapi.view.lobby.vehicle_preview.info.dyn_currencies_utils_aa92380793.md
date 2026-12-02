# gui.Scaleform.daapi.view.lobby.vehicle_preview.info.dyn_currencies_utils

- **Source:** REPL
- **Source Status:** CONFIRMED
- **Topic:** User Interface
- **Identifier:** REPL://module/gui.Scaleform.daapi.view.lobby.vehicle_preview.info.dyn_currencies_utils
- **Objects:** 79
- **Updated:** 2026-12-02 11:02:31

## Objects

### gui.Scaleform.daapi.view.lobby.vehicle_preview.info.dyn_currencies_utils

- Type: module
- Evidence Levels: CONFIRMED

**Representation:**

scripts/client/gui/Scaleform/daapi/view/lobby/vehicle_preview/info/dyn_currencies_utils.pyc

**Attributes and Metadata (JSON):**

{
  "attribute_count": 35, 
  "attribute_names": [
    "Currency", 
    "CurrencyBP", 
    "DynMoney", 
    "IItemsCache", 
    "Money", 
    "SoftException", 
    "WDR_CURRENCY", 
    "_BUY_PRODUCT_USING_DYN", 
    "_DYN_CURRENCIES", 
    "_getUserDynCurrency", 
    "_getUserMoney", 
    "_mayObtainForDynCurrency", 
    "absolute_import", 
    "dependency", 
    "event_dispatcher", 
    "first", 
    "getBuyProductMethod", 
    "getMoney", 
    "getUserMoney", 
    "isCurrency", 
    "isDynCurrency", 
    "isDynMoney", 
    "isMoney", 
    "mayObtainForMoney", 
    "mayObtainWithMoneyExchange", 
    "separatePrice", 
    "showBuyProductOverlay", 
    "typing", 
    "viewitems"
  ]
}

### gui.Scaleform.daapi.view.lobby.vehicle_preview.info.dyn_currencies_utils.Currency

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

### gui.Scaleform.daapi.view.lobby.vehicle_preview.info.dyn_currencies_utils.Currency.convertExternal

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (cls, **kwargs)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.lobby.vehicle_preview.info.dyn_currencies_utils.Currency"
}

### gui.Scaleform.daapi.view.lobby.vehicle_preview.info.dyn_currencies_utils.Currency.currencyExternalName

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (cls, currencyName)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.lobby.vehicle_preview.info.dyn_currencies_utils.Currency"
}

### gui.Scaleform.daapi.view.lobby.vehicle_preview.info.dyn_currencies_utils.Currency.currencyInternalName

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (cls, currencyName)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.lobby.vehicle_preview.info.dyn_currencies_utils.Currency"
}

### gui.Scaleform.daapi.view.lobby.vehicle_preview.info.dyn_currencies_utils.CurrencyBP

- Type: class
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "attribute_count": 13, 
  "attribute_names": [
    "BIT", 
    "TALER", 
    "_member_map_", 
    "_member_names_", 
    "_member_type_", 
    "_value2member_map_"
  ], 
  "bases": [
    "enum.Enum"
  ]
}

### gui.Scaleform.daapi.view.lobby.vehicle_preview.info.dyn_currencies_utils.CurrencyBP._member_type_

- Type: method
- Evidence Levels: CONFIRMED

**Documentation:**

The most base type

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.lobby.vehicle_preview.info.dyn_currencies_utils.CurrencyBP"
}

### gui.Scaleform.daapi.view.lobby.vehicle_preview.info.dyn_currencies_utils.DynMoney

- Type: class
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "attribute_count": 8, 
  "attribute_names": [
    "get", 
    "getCurrency", 
    "isDefined"
  ], 
  "bases": [
    "__builtin__.object"
  ]
}

### gui.Scaleform.daapi.view.lobby.vehicle_preview.info.dyn_currencies_utils.DynMoney.get

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.lobby.vehicle_preview.info.dyn_currencies_utils.DynMoney"
}

### gui.Scaleform.daapi.view.lobby.vehicle_preview.info.dyn_currencies_utils.DynMoney.getCurrency

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.lobby.vehicle_preview.info.dyn_currencies_utils.DynMoney"
}

### gui.Scaleform.daapi.view.lobby.vehicle_preview.info.dyn_currencies_utils.DynMoney.isDefined

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.lobby.vehicle_preview.info.dyn_currencies_utils.DynMoney"
}

### gui.Scaleform.daapi.view.lobby.vehicle_preview.info.dyn_currencies_utils.IItemsCache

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

### gui.Scaleform.daapi.view.lobby.vehicle_preview.info.dyn_currencies_utils.IItemsCache.compatVehiclesCache

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.Scaleform.daapi.view.lobby.vehicle_preview.info.dyn_currencies_utils.IItemsCache"
}

### gui.Scaleform.daapi.view.lobby.vehicle_preview.info.dyn_currencies_utils.IItemsCache.fini

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.lobby.vehicle_preview.info.dyn_currencies_utils.IItemsCache"
}

### gui.Scaleform.daapi.view.lobby.vehicle_preview.info.dyn_currencies_utils.IItemsCache.init

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.lobby.vehicle_preview.info.dyn_currencies_utils.IItemsCache"
}

### gui.Scaleform.daapi.view.lobby.vehicle_preview.info.dyn_currencies_utils.IItemsCache.items

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.Scaleform.daapi.view.lobby.vehicle_preview.info.dyn_currencies_utils.IItemsCache"
}

### gui.Scaleform.daapi.view.lobby.vehicle_preview.info.dyn_currencies_utils.IItemsCache.onDisconnected

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.lobby.vehicle_preview.info.dyn_currencies_utils.IItemsCache"
}

### gui.Scaleform.daapi.view.lobby.vehicle_preview.info.dyn_currencies_utils.IItemsCache.update

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.lobby.vehicle_preview.info.dyn_currencies_utils.IItemsCache"
}

### gui.Scaleform.daapi.view.lobby.vehicle_preview.info.dyn_currencies_utils.IItemsCache.waitForSync

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.Scaleform.daapi.view.lobby.vehicle_preview.info.dyn_currencies_utils.IItemsCache"
}

### gui.Scaleform.daapi.view.lobby.vehicle_preview.info.dyn_currencies_utils.Money

- Type: class
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "attribute_count": 74, 
  "attribute_names": [
    "ALL", 
    "UNDEFINED", 
    "WEIGHT", 
    "_Money__convert", 
    "_Money__getCurrenciesIterator", 
    "_copy", 
    "_setValue", 
    "_values", 
    "apply", 
    "bpcoin", 
    "copy", 
    "credits", 
    "crystal", 
    "currencies", 
    "equipCoin", 
    "eventCoin", 
    "exchange", 
    "exchange_rates_with_discount_provider", 
    "extractMoneyDict", 
    "get", 
    "getCurrency", 
    "getNegative", 
    "getPositive", 
    "getSetCurrencies", 
    "getShortage", 
    "getSignValue", 
    "gold", 
    "hasMoney", 
    "isCompound", 
    "isCurrencyDefined", 
    "isDefined", 
    "isSet", 
    "items", 
    "iterallitems", 
    "iteritems", 
    "makeFrom", 
    "makeFromMoneyTuple", 
    "makeMoney", 
    "replace", 
    "replaceAll", 
    "toAbs", 
    "toDict", 
    "toDictsList", 
    "toMoneyTuple", 
    "toNonNegative", 
    "toSignDict"
  ], 
  "bases": [
    "__builtin__.object"
  ]
}

### gui.Scaleform.daapi.view.lobby.vehicle_preview.info.dyn_currencies_utils.Money._Money__convert

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, function, other)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.lobby.vehicle_preview.info.dyn_currencies_utils.Money"
}

### gui.Scaleform.daapi.view.lobby.vehicle_preview.info.dyn_currencies_utils.Money._Money__getCurrenciesIterator

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.lobby.vehicle_preview.info.dyn_currencies_utils.Money"
}

### gui.Scaleform.daapi.view.lobby.vehicle_preview.info.dyn_currencies_utils.Money._copy

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (cls, **values)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.lobby.vehicle_preview.info.dyn_currencies_utils.Money"
}

### gui.Scaleform.daapi.view.lobby.vehicle_preview.info.dyn_currencies_utils.Money._setValue

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (cls, values, currency, value)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.lobby.vehicle_preview.info.dyn_currencies_utils.Money"
}

### gui.Scaleform.daapi.view.lobby.vehicle_preview.info.dyn_currencies_utils.Money.apply

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, formatter)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.lobby.vehicle_preview.info.dyn_currencies_utils.Money"
}

### gui.Scaleform.daapi.view.lobby.vehicle_preview.info.dyn_currencies_utils.Money.bpcoin

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.Scaleform.daapi.view.lobby.vehicle_preview.info.dyn_currencies_utils.Money"
}

### gui.Scaleform.daapi.view.lobby.vehicle_preview.info.dyn_currencies_utils.Money.copy

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.lobby.vehicle_preview.info.dyn_currencies_utils.Money"
}

### gui.Scaleform.daapi.view.lobby.vehicle_preview.info.dyn_currencies_utils.Money.credits

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.Scaleform.daapi.view.lobby.vehicle_preview.info.dyn_currencies_utils.Money"
}

### gui.Scaleform.daapi.view.lobby.vehicle_preview.info.dyn_currencies_utils.Money.crystal

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.Scaleform.daapi.view.lobby.vehicle_preview.info.dyn_currencies_utils.Money"
}

### gui.Scaleform.daapi.view.lobby.vehicle_preview.info.dyn_currencies_utils.Money.currencies

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.Scaleform.daapi.view.lobby.vehicle_preview.info.dyn_currencies_utils.Money"
}

### gui.Scaleform.daapi.view.lobby.vehicle_preview.info.dyn_currencies_utils.Money.equipCoin

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.Scaleform.daapi.view.lobby.vehicle_preview.info.dyn_currencies_utils.Money"
}

### gui.Scaleform.daapi.view.lobby.vehicle_preview.info.dyn_currencies_utils.Money.eventCoin

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.Scaleform.daapi.view.lobby.vehicle_preview.info.dyn_currencies_utils.Money"
}

### gui.Scaleform.daapi.view.lobby.vehicle_preview.info.dyn_currencies_utils.Money.exchange

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.lobby.vehicle_preview.info.dyn_currencies_utils.Money"
}

### gui.Scaleform.daapi.view.lobby.vehicle_preview.info.dyn_currencies_utils.Money.extractMoneyDict

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (cls, data)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.lobby.vehicle_preview.info.dyn_currencies_utils.Money"
}

### gui.Scaleform.daapi.view.lobby.vehicle_preview.info.dyn_currencies_utils.Money.get

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.lobby.vehicle_preview.info.dyn_currencies_utils.Money"
}

### gui.Scaleform.daapi.view.lobby.vehicle_preview.info.dyn_currencies_utils.Money.getCurrency

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.lobby.vehicle_preview.info.dyn_currencies_utils.Money"
}

### gui.Scaleform.daapi.view.lobby.vehicle_preview.info.dyn_currencies_utils.Money.getNegative

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.lobby.vehicle_preview.info.dyn_currencies_utils.Money"
}

### gui.Scaleform.daapi.view.lobby.vehicle_preview.info.dyn_currencies_utils.Money.getPositive

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.lobby.vehicle_preview.info.dyn_currencies_utils.Money"
}

### gui.Scaleform.daapi.view.lobby.vehicle_preview.info.dyn_currencies_utils.Money.getSetCurrencies

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.lobby.vehicle_preview.info.dyn_currencies_utils.Money"
}

### gui.Scaleform.daapi.view.lobby.vehicle_preview.info.dyn_currencies_utils.Money.getShortage

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, price)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.lobby.vehicle_preview.info.dyn_currencies_utils.Money"
}

### gui.Scaleform.daapi.view.lobby.vehicle_preview.info.dyn_currencies_utils.Money.getSignValue

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, currency)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.lobby.vehicle_preview.info.dyn_currencies_utils.Money"
}

### gui.Scaleform.daapi.view.lobby.vehicle_preview.info.dyn_currencies_utils.Money.gold

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.Scaleform.daapi.view.lobby.vehicle_preview.info.dyn_currencies_utils.Money"
}

### gui.Scaleform.daapi.view.lobby.vehicle_preview.info.dyn_currencies_utils.Money.hasMoney

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (cls, data)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.lobby.vehicle_preview.info.dyn_currencies_utils.Money"
}

### gui.Scaleform.daapi.view.lobby.vehicle_preview.info.dyn_currencies_utils.Money.isCompound

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.lobby.vehicle_preview.info.dyn_currencies_utils.Money"
}

### gui.Scaleform.daapi.view.lobby.vehicle_preview.info.dyn_currencies_utils.Money.isCurrencyDefined

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, currency)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.lobby.vehicle_preview.info.dyn_currencies_utils.Money"
}

### gui.Scaleform.daapi.view.lobby.vehicle_preview.info.dyn_currencies_utils.Money.isDefined

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.lobby.vehicle_preview.info.dyn_currencies_utils.Money"
}

### gui.Scaleform.daapi.view.lobby.vehicle_preview.info.dyn_currencies_utils.Money.isSet

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, currency)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.lobby.vehicle_preview.info.dyn_currencies_utils.Money"
}

### gui.Scaleform.daapi.view.lobby.vehicle_preview.info.dyn_currencies_utils.Money.items

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.lobby.vehicle_preview.info.dyn_currencies_utils.Money"
}

### gui.Scaleform.daapi.view.lobby.vehicle_preview.info.dyn_currencies_utils.Money.iterallitems

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.lobby.vehicle_preview.info.dyn_currencies_utils.Money"
}

### gui.Scaleform.daapi.view.lobby.vehicle_preview.info.dyn_currencies_utils.Money.iteritems

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.lobby.vehicle_preview.info.dyn_currencies_utils.Money"
}

### gui.Scaleform.daapi.view.lobby.vehicle_preview.info.dyn_currencies_utils.Money.makeFrom

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (cls, currency, value)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.lobby.vehicle_preview.info.dyn_currencies_utils.Money"
}

### gui.Scaleform.daapi.view.lobby.vehicle_preview.info.dyn_currencies_utils.Money.makeFromMoneyTuple

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (cls, moneyTuple)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.lobby.vehicle_preview.info.dyn_currencies_utils.Money"
}

### gui.Scaleform.daapi.view.lobby.vehicle_preview.info.dyn_currencies_utils.Money.makeMoney

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (cls, data)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.lobby.vehicle_preview.info.dyn_currencies_utils.Money"
}

### gui.Scaleform.daapi.view.lobby.vehicle_preview.info.dyn_currencies_utils.Money.replace

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, currency, value)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.lobby.vehicle_preview.info.dyn_currencies_utils.Money"
}

### gui.Scaleform.daapi.view.lobby.vehicle_preview.info.dyn_currencies_utils.Money.replaceAll

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, values)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.lobby.vehicle_preview.info.dyn_currencies_utils.Money"
}

### gui.Scaleform.daapi.view.lobby.vehicle_preview.info.dyn_currencies_utils.Money.toAbs

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.lobby.vehicle_preview.info.dyn_currencies_utils.Money"
}

### gui.Scaleform.daapi.view.lobby.vehicle_preview.info.dyn_currencies_utils.Money.toDict

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.lobby.vehicle_preview.info.dyn_currencies_utils.Money"
}

### gui.Scaleform.daapi.view.lobby.vehicle_preview.info.dyn_currencies_utils.Money.toDictsList

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.lobby.vehicle_preview.info.dyn_currencies_utils.Money"
}

### gui.Scaleform.daapi.view.lobby.vehicle_preview.info.dyn_currencies_utils.Money.toMoneyTuple

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.lobby.vehicle_preview.info.dyn_currencies_utils.Money"
}

### gui.Scaleform.daapi.view.lobby.vehicle_preview.info.dyn_currencies_utils.Money.toNonNegative

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.lobby.vehicle_preview.info.dyn_currencies_utils.Money"
}

### gui.Scaleform.daapi.view.lobby.vehicle_preview.info.dyn_currencies_utils.Money.toSignDict

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.lobby.vehicle_preview.info.dyn_currencies_utils.Money"
}

### gui.Scaleform.daapi.view.lobby.vehicle_preview.info.dyn_currencies_utils.SoftException

- Type: class
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "attribute_count": 3, 
  "attribute_names": [], 
  "bases": [
    "exceptions.Exception"
  ]
}

### gui.Scaleform.daapi.view.lobby.vehicle_preview.info.dyn_currencies_utils.WDR_CURRENCY

- Type: constant
- Evidence Levels: CONFIRMED

**Representation:**

wdrcoin

**Attributes and Metadata (JSON):**

{
  "value_type": "__builtin__.str"
}

### gui.Scaleform.daapi.view.lobby.vehicle_preview.info.dyn_currencies_utils._getUserDynCurrency

- Type: function
- Evidence Levels: CONFIRMED
- Signature: (*args, **kwargs)

**Attributes and Metadata (JSON):**

{
  "callable": true
}

### gui.Scaleform.daapi.view.lobby.vehicle_preview.info.dyn_currencies_utils._getUserMoney

- Type: function
- Evidence Levels: CONFIRMED
- Signature: (*args, **kwargs)

**Attributes and Metadata (JSON):**

{
  "callable": true
}

### gui.Scaleform.daapi.view.lobby.vehicle_preview.info.dyn_currencies_utils._mayObtainForDynCurrency

- Type: function
- Evidence Levels: CONFIRMED
- Signature: (money)

**Attributes and Metadata (JSON):**

{
  "callable": true
}

### gui.Scaleform.daapi.view.lobby.vehicle_preview.info.dyn_currencies_utils.first

- Type: function
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "callable": true
}

### gui.Scaleform.daapi.view.lobby.vehicle_preview.info.dyn_currencies_utils.getBuyProductMethod

- Type: function
- Evidence Levels: CONFIRMED
- Signature: (money)

**Attributes and Metadata (JSON):**

{
  "callable": true
}

### gui.Scaleform.daapi.view.lobby.vehicle_preview.info.dyn_currencies_utils.getMoney

- Type: function
- Evidence Levels: CONFIRMED
- Signature: (price, dynPrice)

**Attributes and Metadata (JSON):**

{
  "callable": true
}

### gui.Scaleform.daapi.view.lobby.vehicle_preview.info.dyn_currencies_utils.getUserMoney

- Type: function
- Evidence Levels: CONFIRMED
- Signature: (*args, **kwargs)

**Attributes and Metadata (JSON):**

{
  "callable": true
}

### gui.Scaleform.daapi.view.lobby.vehicle_preview.info.dyn_currencies_utils.isCurrency

- Type: function
- Evidence Levels: CONFIRMED
- Signature: (currency)

**Attributes and Metadata (JSON):**

{
  "callable": true
}

### gui.Scaleform.daapi.view.lobby.vehicle_preview.info.dyn_currencies_utils.isDynCurrency

- Type: function
- Evidence Levels: CONFIRMED
- Signature: (currency)

**Attributes and Metadata (JSON):**

{
  "callable": true
}

### gui.Scaleform.daapi.view.lobby.vehicle_preview.info.dyn_currencies_utils.isDynMoney

- Type: function
- Evidence Levels: CONFIRMED
- Signature: (money)

**Attributes and Metadata (JSON):**

{
  "callable": true
}

### gui.Scaleform.daapi.view.lobby.vehicle_preview.info.dyn_currencies_utils.isMoney

- Type: function
- Evidence Levels: CONFIRMED
- Signature: (money)

**Attributes and Metadata (JSON):**

{
  "callable": true
}

### gui.Scaleform.daapi.view.lobby.vehicle_preview.info.dyn_currencies_utils.mayObtainForMoney

- Type: function
- Evidence Levels: CONFIRMED
- Signature: (money)

**Attributes and Metadata (JSON):**

{
  "callable": true
}

### gui.Scaleform.daapi.view.lobby.vehicle_preview.info.dyn_currencies_utils.mayObtainWithMoneyExchange

- Type: function
- Evidence Levels: CONFIRMED
- Signature: (money)

**Attributes and Metadata (JSON):**

{
  "callable": true
}

### gui.Scaleform.daapi.view.lobby.vehicle_preview.info.dyn_currencies_utils.separatePrice

- Type: function
- Evidence Levels: CONFIRMED
- Signature: (price)

**Attributes and Metadata (JSON):**

{
  "callable": true
}

### gui.Scaleform.daapi.view.lobby.vehicle_preview.info.dyn_currencies_utils.showBuyProductOverlay

- Type: function
- Evidence Levels: CONFIRMED
- Signature: (params=)

**Attributes and Metadata (JSON):**

{
  "callable": true
}

### gui.Scaleform.daapi.view.lobby.vehicle_preview.info.dyn_currencies_utils.viewitems

- Type: function
- Evidence Levels: CONFIRMED
- Signature: (obj, **kwargs)

**Attributes and Metadata (JSON):**

{
  "callable": true
}

## Relationships

- gui.Scaleform.daapi.view.lobby.vehicle_preview.info.dyn_currencies_utils - **IMPORTS** -> typing (Runtime module namespace reference)
- gui.Scaleform.daapi.view.lobby.vehicle_preview.info.dyn_currencies_utils.DynMoney - **INHERITS** -> __builtin__.object (Runtime class __bases__)
- gui.Scaleform.daapi.view.lobby.vehicle_preview.info.dyn_currencies_utils.DynMoney - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.lobby.vehicle_preview.info.dyn_currencies_utils.DynMoney.getCurrency (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.vehicle_preview.info.dyn_currencies_utils.DynMoney - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.lobby.vehicle_preview.info.dyn_currencies_utils.DynMoney.get (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.vehicle_preview.info.dyn_currencies_utils.DynMoney - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.lobby.vehicle_preview.info.dyn_currencies_utils.DynMoney.isDefined (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.vehicle_preview.info.dyn_currencies_utils.IItemsCache - **INHERITS** -> skeletons.gui.shared.utils.requesters.IRequester (Runtime class __bases__)
- gui.Scaleform.daapi.view.lobby.vehicle_preview.info.dyn_currencies_utils.IItemsCache - **DECLARES_PROPERTY** -> gui.Scaleform.daapi.view.lobby.vehicle_preview.info.dyn_currencies_utils.IItemsCache.waitForSync (Runtime property descriptor)
- gui.Scaleform.daapi.view.lobby.vehicle_preview.info.dyn_currencies_utils.IItemsCache - **DECLARES_PROPERTY** -> gui.Scaleform.daapi.view.lobby.vehicle_preview.info.dyn_currencies_utils.IItemsCache.items (Runtime property descriptor)
- gui.Scaleform.daapi.view.lobby.vehicle_preview.info.dyn_currencies_utils.IItemsCache - **DECLARES_PROPERTY** -> gui.Scaleform.daapi.view.lobby.vehicle_preview.info.dyn_currencies_utils.IItemsCache.compatVehiclesCache (Runtime property descriptor)
- gui.Scaleform.daapi.view.lobby.vehicle_preview.info.dyn_currencies_utils.IItemsCache - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.lobby.vehicle_preview.info.dyn_currencies_utils.IItemsCache.update (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.vehicle_preview.info.dyn_currencies_utils.IItemsCache - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.lobby.vehicle_preview.info.dyn_currencies_utils.IItemsCache.fini (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.vehicle_preview.info.dyn_currencies_utils.IItemsCache - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.lobby.vehicle_preview.info.dyn_currencies_utils.IItemsCache.init (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.vehicle_preview.info.dyn_currencies_utils.IItemsCache - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.lobby.vehicle_preview.info.dyn_currencies_utils.IItemsCache.onDisconnected (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.vehicle_preview.info.dyn_currencies_utils - **IMPORTS** -> gui.shared.event_dispatcher (Runtime module namespace reference)
- gui.Scaleform.daapi.view.lobby.vehicle_preview.info.dyn_currencies_utils.CurrencyBP - **INHERITS** -> enum.Enum (Runtime class __bases__)
- gui.Scaleform.daapi.view.lobby.vehicle_preview.info.dyn_currencies_utils.CurrencyBP - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.lobby.vehicle_preview.info.dyn_currencies_utils.CurrencyBP._member_type_ (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.vehicle_preview.info.dyn_currencies_utils - **IMPORTS** -> helpers.dependency (Runtime module namespace reference)
- gui.Scaleform.daapi.view.lobby.vehicle_preview.info.dyn_currencies_utils.Money - **INHERITS** -> __builtin__.object (Runtime class __bases__)
- gui.Scaleform.daapi.view.lobby.vehicle_preview.info.dyn_currencies_utils.Money - **DECLARES_PROPERTY** -> gui.Scaleform.daapi.view.lobby.vehicle_preview.info.dyn_currencies_utils.Money.gold (Runtime property descriptor)
- gui.Scaleform.daapi.view.lobby.vehicle_preview.info.dyn_currencies_utils.Money - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.lobby.vehicle_preview.info.dyn_currencies_utils.Money.getShortage (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.vehicle_preview.info.dyn_currencies_utils.Money - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.lobby.vehicle_preview.info.dyn_currencies_utils.Money.replace (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.vehicle_preview.info.dyn_currencies_utils.Money - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.lobby.vehicle_preview.info.dyn_currencies_utils.Money._setValue (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.vehicle_preview.info.dyn_currencies_utils.Money - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.lobby.vehicle_preview.info.dyn_currencies_utils.Money.apply (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.vehicle_preview.info.dyn_currencies_utils.Money - **DECLARES_PROPERTY** -> gui.Scaleform.daapi.view.lobby.vehicle_preview.info.dyn_currencies_utils.Money.eventCoin (Runtime property descriptor)
- gui.Scaleform.daapi.view.lobby.vehicle_preview.info.dyn_currencies_utils.Money - **DECLARES_PROPERTY** -> gui.Scaleform.daapi.view.lobby.vehicle_preview.info.dyn_currencies_utils.Money.equipCoin (Runtime property descriptor)
- gui.Scaleform.daapi.view.lobby.vehicle_preview.info.dyn_currencies_utils.Money - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.lobby.vehicle_preview.info.dyn_currencies_utils.Money.iterallitems (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.vehicle_preview.info.dyn_currencies_utils.Money - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.lobby.vehicle_preview.info.dyn_currencies_utils.Money.getNegative (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.vehicle_preview.info.dyn_currencies_utils.Money - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.lobby.vehicle_preview.info.dyn_currencies_utils.Money.toMoneyTuple (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.vehicle_preview.info.dyn_currencies_utils.Money - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.lobby.vehicle_preview.info.dyn_currencies_utils.Money.hasMoney (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.vehicle_preview.info.dyn_currencies_utils.Money - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.lobby.vehicle_preview.info.dyn_currencies_utils.Money.get (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.vehicle_preview.info.dyn_currencies_utils.Money - **DECLARES_PROPERTY** -> gui.Scaleform.daapi.view.lobby.vehicle_preview.info.dyn_currencies_utils.Money.bpcoin (Runtime property descriptor)
- gui.Scaleform.daapi.view.lobby.vehicle_preview.info.dyn_currencies_utils.Money - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.lobby.vehicle_preview.info.dyn_currencies_utils.Money.replaceAll (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.vehicle_preview.info.dyn_currencies_utils.Money - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.lobby.vehicle_preview.info.dyn_currencies_utils.Money.iteritems (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.vehicle_preview.info.dyn_currencies_utils.Money - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.lobby.vehicle_preview.info.dyn_currencies_utils.Money.copy (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.vehicle_preview.info.dyn_currencies_utils.Money - **DECLARES_PROPERTY** -> gui.Scaleform.daapi.view.lobby.vehicle_preview.info.dyn_currencies_utils.Money.crystal (Runtime property descriptor)
- gui.Scaleform.daapi.view.lobby.vehicle_preview.info.dyn_currencies_utils.Money - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.lobby.vehicle_preview.info.dyn_currencies_utils.Money._Money__getCurrenciesIterator (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.vehicle_preview.info.dyn_currencies_utils.Money - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.lobby.vehicle_preview.info.dyn_currencies_utils.Money.getPositive (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.vehicle_preview.info.dyn_currencies_utils.Money - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.lobby.vehicle_preview.info.dyn_currencies_utils.Money.toAbs (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.vehicle_preview.info.dyn_currencies_utils.Money - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.lobby.vehicle_preview.info.dyn_currencies_utils.Money.getCurrency (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.vehicle_preview.info.dyn_currencies_utils.Money - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.lobby.vehicle_preview.info.dyn_currencies_utils.Money.isDefined (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.vehicle_preview.info.dyn_currencies_utils.Money - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.lobby.vehicle_preview.info.dyn_currencies_utils.Money.makeFromMoneyTuple (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.vehicle_preview.info.dyn_currencies_utils.Money - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.lobby.vehicle_preview.info.dyn_currencies_utils.Money.makeMoney (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.vehicle_preview.info.dyn_currencies_utils.Money - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.lobby.vehicle_preview.info.dyn_currencies_utils.Money.isCompound (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.vehicle_preview.info.dyn_currencies_utils.Money - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.lobby.vehicle_preview.info.dyn_currencies_utils.Money.extractMoneyDict (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.vehicle_preview.info.dyn_currencies_utils.Money - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.lobby.vehicle_preview.info.dyn_currencies_utils.Money._Money__convert (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.vehicle_preview.info.dyn_currencies_utils.Money - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.lobby.vehicle_preview.info.dyn_currencies_utils.Money.isSet (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.vehicle_preview.info.dyn_currencies_utils.Money - **DECLARES_PROPERTY** -> gui.Scaleform.daapi.view.lobby.vehicle_preview.info.dyn_currencies_utils.Money.currencies (Runtime property descriptor)
- gui.Scaleform.daapi.view.lobby.vehicle_preview.info.dyn_currencies_utils.Money - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.lobby.vehicle_preview.info.dyn_currencies_utils.Money.exchange (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.vehicle_preview.info.dyn_currencies_utils.Money - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.lobby.vehicle_preview.info.dyn_currencies_utils.Money.makeFrom (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.vehicle_preview.info.dyn_currencies_utils.Money - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.lobby.vehicle_preview.info.dyn_currencies_utils.Money.isCurrencyDefined (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.vehicle_preview.info.dyn_currencies_utils.Money - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.lobby.vehicle_preview.info.dyn_currencies_utils.Money._copy (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.vehicle_preview.info.dyn_currencies_utils.Money - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.lobby.vehicle_preview.info.dyn_currencies_utils.Money.toNonNegative (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.vehicle_preview.info.dyn_currencies_utils.Money - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.lobby.vehicle_preview.info.dyn_currencies_utils.Money.toDictsList (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.vehicle_preview.info.dyn_currencies_utils.Money - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.lobby.vehicle_preview.info.dyn_currencies_utils.Money.toSignDict (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.vehicle_preview.info.dyn_currencies_utils.Money - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.lobby.vehicle_preview.info.dyn_currencies_utils.Money.getSetCurrencies (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.vehicle_preview.info.dyn_currencies_utils.Money - **DECLARES_PROPERTY** -> gui.Scaleform.daapi.view.lobby.vehicle_preview.info.dyn_currencies_utils.Money.credits (Runtime property descriptor)
- gui.Scaleform.daapi.view.lobby.vehicle_preview.info.dyn_currencies_utils.Money - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.lobby.vehicle_preview.info.dyn_currencies_utils.Money.items (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.vehicle_preview.info.dyn_currencies_utils.Money - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.lobby.vehicle_preview.info.dyn_currencies_utils.Money.toDict (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.vehicle_preview.info.dyn_currencies_utils.Money - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.lobby.vehicle_preview.info.dyn_currencies_utils.Money.getSignValue (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.vehicle_preview.info.dyn_currencies_utils.Currency - **INHERITS** -> shared_utils.CONST_CONTAINER (Runtime class __bases__)
- gui.Scaleform.daapi.view.lobby.vehicle_preview.info.dyn_currencies_utils.Currency - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.lobby.vehicle_preview.info.dyn_currencies_utils.Currency.currencyExternalName (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.vehicle_preview.info.dyn_currencies_utils.Currency - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.lobby.vehicle_preview.info.dyn_currencies_utils.Currency.currencyInternalName (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.vehicle_preview.info.dyn_currencies_utils.Currency - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.lobby.vehicle_preview.info.dyn_currencies_utils.Currency.convertExternal (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.vehicle_preview.info.dyn_currencies_utils.SoftException - **INHERITS** -> exceptions.Exception (Runtime class __bases__)