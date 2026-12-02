# gui.shared.economics

- **Source:** REPL
- **Source Status:** CONFIRMED
- **Topic:** Equipment and Consumables
- **Identifier:** REPL://module/gui.shared.economics
- **Objects:** 63
- **Updated:** 2026-12-02 11:16:25

## Objects

### gui.shared.economics

- Type: module
- Evidence Levels: CONFIRMED

**Representation:**

scripts/client/gui/shared/economics.pyc

**Attributes and Metadata (JSON):**

{
  "attribute_count": 22, 
  "attribute_names": [
    "ActualPrice", 
    "Currency", 
    "Money", 
    "_DisplayPrice", 
    "absolute_import", 
    "calcRentPackages", 
    "calcVehicleRestorePrice", 
    "division", 
    "getActionPrc", 
    "getGUIPrice", 
    "getPremiumCostActionPrc", 
    "getVehicleRestorePrice", 
    "makeRentID", 
    "namedtuple", 
    "round_py2_style_int", 
    "typing"
  ]
}

**Additional Topics:** User Interface

### gui.shared.economics.ActualPrice

- Type: class
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "attribute_count": 7, 
  "attribute_names": [
    "BUY_PRICE", 
    "RENT_PRICE", 
    "RESTORE_PRICE"
  ], 
  "bases": [
    "__builtin__.object"
  ]
}

**Additional Topics:** User Interface

### gui.shared.economics.Currency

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

**Additional Topics:** User Interface, Progression and Economy

### gui.shared.economics.Currency.convertExternal

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (cls, **kwargs)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.shared.economics.Currency"
}

**Additional Topics:** User Interface, Localization and Text, Progression and Economy

### gui.shared.economics.Currency.currencyExternalName

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (cls, currencyName)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.shared.economics.Currency"
}

**Additional Topics:** User Interface, Progression and Economy

### gui.shared.economics.Currency.currencyInternalName

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (cls, currencyName)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.shared.economics.Currency"
}

**Additional Topics:** User Interface, Progression and Economy

### gui.shared.economics.Money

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

**Additional Topics:** User Interface

### gui.shared.economics.Money._Money__convert

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, function, other)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.shared.economics.Money"
}

**Additional Topics:** User Interface

### gui.shared.economics.Money._Money__getCurrenciesIterator

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.shared.economics.Money"
}

**Additional Topics:** User Interface

### gui.shared.economics.Money._copy

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (cls, **values)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.shared.economics.Money"
}

**Additional Topics:** User Interface

### gui.shared.economics.Money._setValue

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (cls, values, currency, value)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.shared.economics.Money"
}

**Additional Topics:** User Interface

### gui.shared.economics.Money.apply

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, formatter)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.shared.economics.Money"
}

**Additional Topics:** User Interface

### gui.shared.economics.Money.bpcoin

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.shared.economics.Money"
}

**Additional Topics:** User Interface

### gui.shared.economics.Money.copy

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.shared.economics.Money"
}

**Additional Topics:** User Interface

### gui.shared.economics.Money.credits

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.shared.economics.Money"
}

**Additional Topics:** User Interface, Progression and Economy

### gui.shared.economics.Money.crystal

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.shared.economics.Money"
}

**Additional Topics:** User Interface

### gui.shared.economics.Money.currencies

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.shared.economics.Money"
}

**Additional Topics:** User Interface

### gui.shared.economics.Money.equipCoin

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.shared.economics.Money"
}

**Additional Topics:** User Interface

### gui.shared.economics.Money.eventCoin

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.shared.economics.Money"
}

**Additional Topics:** Events and Handlers, User Interface

### gui.shared.economics.Money.exchange

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.shared.economics.Money"
}

**Additional Topics:** User Interface

### gui.shared.economics.Money.extractMoneyDict

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (cls, data)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.shared.economics.Money"
}

**Additional Topics:** User Interface

### gui.shared.economics.Money.get

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.shared.economics.Money"
}

**Additional Topics:** User Interface

### gui.shared.economics.Money.getCurrency

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.shared.economics.Money"
}

**Additional Topics:** User Interface, Progression and Economy

### gui.shared.economics.Money.getNegative

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.shared.economics.Money"
}

**Additional Topics:** User Interface

### gui.shared.economics.Money.getPositive

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.shared.economics.Money"
}

**Additional Topics:** User Interface

### gui.shared.economics.Money.getSetCurrencies

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.shared.economics.Money"
}

**Additional Topics:** User Interface

### gui.shared.economics.Money.getShortage

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, price)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.shared.economics.Money"
}

**Additional Topics:** User Interface

### gui.shared.economics.Money.getSignValue

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, currency)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.shared.economics.Money"
}

**Additional Topics:** User Interface

### gui.shared.economics.Money.gold

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.shared.economics.Money"
}

**Additional Topics:** User Interface

### gui.shared.economics.Money.hasMoney

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (cls, data)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.shared.economics.Money"
}

**Additional Topics:** User Interface

### gui.shared.economics.Money.isCompound

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.shared.economics.Money"
}

**Additional Topics:** User Interface

### gui.shared.economics.Money.isCurrencyDefined

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, currency)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.shared.economics.Money"
}

**Additional Topics:** User Interface, Progression and Economy

### gui.shared.economics.Money.isDefined

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.shared.economics.Money"
}

**Additional Topics:** User Interface

### gui.shared.economics.Money.isSet

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, currency)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.shared.economics.Money"
}

**Additional Topics:** User Interface

### gui.shared.economics.Money.items

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.shared.economics.Money"
}

**Additional Topics:** User Interface

### gui.shared.economics.Money.iterallitems

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.shared.economics.Money"
}

**Additional Topics:** User Interface

### gui.shared.economics.Money.iteritems

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.shared.economics.Money"
}

**Additional Topics:** User Interface

### gui.shared.economics.Money.makeFrom

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (cls, currency, value)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.shared.economics.Money"
}

**Additional Topics:** User Interface

### gui.shared.economics.Money.makeFromMoneyTuple

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (cls, moneyTuple)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.shared.economics.Money"
}

**Additional Topics:** User Interface

### gui.shared.economics.Money.makeMoney

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (cls, data)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.shared.economics.Money"
}

**Additional Topics:** User Interface

### gui.shared.economics.Money.replace

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, currency, value)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.shared.economics.Money"
}

**Additional Topics:** User Interface

### gui.shared.economics.Money.replaceAll

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, values)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.shared.economics.Money"
}

**Additional Topics:** User Interface

### gui.shared.economics.Money.toAbs

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.shared.economics.Money"
}

**Additional Topics:** User Interface

### gui.shared.economics.Money.toDict

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.shared.economics.Money"
}

**Additional Topics:** User Interface

### gui.shared.economics.Money.toDictsList

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.shared.economics.Money"
}

**Additional Topics:** User Interface

### gui.shared.economics.Money.toMoneyTuple

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.shared.economics.Money"
}

**Additional Topics:** User Interface

### gui.shared.economics.Money.toNonNegative

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.shared.economics.Money"
}

**Additional Topics:** User Interface

### gui.shared.economics.Money.toSignDict

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.shared.economics.Money"
}

**Additional Topics:** User Interface

### gui.shared.economics._DisplayPrice

- Type: class
- Evidence Levels: CONFIRMED

**Documentation:**

PriceTuple(type, cost)

**Attributes and Metadata (JSON):**

{
  "attribute_count": 14, 
  "attribute_names": [
    "_asdict", 
    "_fields", 
    "_make", 
    "_replace", 
    "cost", 
    "type"
  ], 
  "bases": [
    "__builtin__.tuple"
  ]
}

**Additional Topics:** User Interface

### gui.shared.economics._DisplayPrice._asdict

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (t)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.shared.economics._DisplayPrice"
}

**Additional Topics:** User Interface

### gui.shared.economics._DisplayPrice._make

- Type: method
- Evidence Levels: CONFIRMED

**Documentation:**

Make a new PriceTuple object from a sequence or iterable

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.shared.economics._DisplayPrice"
}

**Additional Topics:** User Interface

### gui.shared.economics._DisplayPrice._replace

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (_self, **kwds)

**Documentation:**

Return a new PriceTuple object replacing specified fields with new values

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.shared.economics._DisplayPrice"
}

**Additional Topics:** User Interface

### gui.shared.economics._DisplayPrice.cost

- Type: property
- Evidence Levels: CONFIRMED

**Documentation:**

Alias for field number 1

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.shared.economics._DisplayPrice"
}

**Additional Topics:** User Interface

### gui.shared.economics._DisplayPrice.type

- Type: property
- Evidence Levels: CONFIRMED

**Documentation:**

Alias for field number 0

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.shared.economics._DisplayPrice"
}

**Additional Topics:** User Interface

### gui.shared.economics.calcRentPackages

- Type: function
- Evidence Levels: CONFIRMED
- Signature: (vehicle, proxy, rentalsController)

**Attributes and Metadata (JSON):**

{
  "callable": true
}

**Additional Topics:** File System and Packages, User Interface, Resources and Configuration

### gui.shared.economics.calcVehicleRestorePrice

- Type: function
- Evidence Levels: CONFIRMED
- Signature: (defaultPrice, proxy)

**Attributes and Metadata (JSON):**

{
  "callable": true
}

**Additional Topics:** User Interface, Store and Purchases, Vehicles

### gui.shared.economics.getActionPrc

- Type: function
- Evidence Levels: CONFIRMED
- Signature: (price, defaultPrice)

**Attributes and Metadata (JSON):**

{
  "callable": true
}

**Additional Topics:** User Interface

### gui.shared.economics.getGUIPrice

- Type: function
- Evidence Levels: CONFIRMED
- Signature: (item, money, exchangeRate)

**Attributes and Metadata (JSON):**

{
  "callable": true
}

**Additional Topics:** User Interface

### gui.shared.economics.getPremiumCostActionPrc

- Type: function
- Evidence Levels: CONFIRMED
- Signature: (discounts, packet, proxy)

**Attributes and Metadata (JSON):**

{
  "callable": true
}

**Additional Topics:** User Interface, Store and Purchases

### gui.shared.economics.getVehicleRestorePrice

- Type: function
- Evidence Levels: CONFIRMED
- Signature: (defaultBuyPrice, exchangeRate, sellPriceFactor, sellToRestoreFactor)

**Attributes and Metadata (JSON):**

{
  "callable": true
}

**Additional Topics:** User Interface, Store and Purchases, Vehicles

### gui.shared.economics.makeRentID

- Type: function
- Evidence Levels: CONFIRMED
- Signature: (rentType, packageID)

**Attributes and Metadata (JSON):**

{
  "callable": true
}

**Additional Topics:** User Interface

### gui.shared.economics.namedtuple

- Type: function
- Evidence Levels: CONFIRMED
- Signature: (*args, **kwargs)

**Attributes and Metadata (JSON):**

{
  "callable": true
}

**Additional Topics:** User Interface

### gui.shared.economics.round_py2_style_int

- Type: function
- Evidence Levels: CONFIRMED
- Signature: (number)

**Attributes and Metadata (JSON):**

{
  "callable": true
}

**Additional Topics:** Vehicle Customization, User Interface

## Relationships

- gui.shared.economics.Money - **INHERITS** -> __builtin__.object (Runtime class __bases__)
- gui.shared.economics.Money - **DECLARES_PROPERTY** -> gui.shared.economics.Money.gold (Runtime property descriptor)
- gui.shared.economics.Money - **DECLARES_METHOD** -> gui.shared.economics.Money.getShortage (Runtime class dictionary)
- gui.shared.economics.Money - **DECLARES_METHOD** -> gui.shared.economics.Money.replace (Runtime class dictionary)
- gui.shared.economics.Money - **DECLARES_METHOD** -> gui.shared.economics.Money._setValue (Runtime class dictionary)
- gui.shared.economics.Money - **DECLARES_METHOD** -> gui.shared.economics.Money.apply (Runtime class dictionary)
- gui.shared.economics.Money - **DECLARES_PROPERTY** -> gui.shared.economics.Money.eventCoin (Runtime property descriptor)
- gui.shared.economics.Money - **DECLARES_PROPERTY** -> gui.shared.economics.Money.equipCoin (Runtime property descriptor)
- gui.shared.economics.Money - **DECLARES_METHOD** -> gui.shared.economics.Money.iterallitems (Runtime class dictionary)
- gui.shared.economics.Money - **DECLARES_METHOD** -> gui.shared.economics.Money.getNegative (Runtime class dictionary)
- gui.shared.economics.Money - **DECLARES_METHOD** -> gui.shared.economics.Money.toMoneyTuple (Runtime class dictionary)
- gui.shared.economics.Money - **DECLARES_METHOD** -> gui.shared.economics.Money.hasMoney (Runtime class dictionary)
- gui.shared.economics.Money - **DECLARES_METHOD** -> gui.shared.economics.Money.get (Runtime class dictionary)
- gui.shared.economics.Money - **DECLARES_PROPERTY** -> gui.shared.economics.Money.bpcoin (Runtime property descriptor)
- gui.shared.economics.Money - **DECLARES_METHOD** -> gui.shared.economics.Money.replaceAll (Runtime class dictionary)
- gui.shared.economics.Money - **DECLARES_METHOD** -> gui.shared.economics.Money.iteritems (Runtime class dictionary)
- gui.shared.economics.Money - **DECLARES_METHOD** -> gui.shared.economics.Money.copy (Runtime class dictionary)
- gui.shared.economics.Money - **DECLARES_PROPERTY** -> gui.shared.economics.Money.crystal (Runtime property descriptor)
- gui.shared.economics.Money - **DECLARES_METHOD** -> gui.shared.economics.Money._Money__getCurrenciesIterator (Runtime class dictionary)
- gui.shared.economics.Money - **DECLARES_METHOD** -> gui.shared.economics.Money.getPositive (Runtime class dictionary)
- gui.shared.economics.Money - **DECLARES_METHOD** -> gui.shared.economics.Money.toAbs (Runtime class dictionary)
- gui.shared.economics.Money - **DECLARES_METHOD** -> gui.shared.economics.Money.getCurrency (Runtime class dictionary)
- gui.shared.economics.Money - **DECLARES_METHOD** -> gui.shared.economics.Money.isDefined (Runtime class dictionary)
- gui.shared.economics.Money - **DECLARES_METHOD** -> gui.shared.economics.Money.makeFromMoneyTuple (Runtime class dictionary)
- gui.shared.economics.Money - **DECLARES_METHOD** -> gui.shared.economics.Money.makeMoney (Runtime class dictionary)
- gui.shared.economics.Money - **DECLARES_METHOD** -> gui.shared.economics.Money.isCompound (Runtime class dictionary)
- gui.shared.economics.Money - **DECLARES_METHOD** -> gui.shared.economics.Money.extractMoneyDict (Runtime class dictionary)
- gui.shared.economics.Money - **DECLARES_METHOD** -> gui.shared.economics.Money._Money__convert (Runtime class dictionary)
- gui.shared.economics.Money - **DECLARES_METHOD** -> gui.shared.economics.Money.isSet (Runtime class dictionary)
- gui.shared.economics.Money - **DECLARES_PROPERTY** -> gui.shared.economics.Money.currencies (Runtime property descriptor)
- gui.shared.economics.Money - **DECLARES_METHOD** -> gui.shared.economics.Money.exchange (Runtime class dictionary)
- gui.shared.economics.Money - **DECLARES_METHOD** -> gui.shared.economics.Money.makeFrom (Runtime class dictionary)
- gui.shared.economics.Money - **DECLARES_METHOD** -> gui.shared.economics.Money.isCurrencyDefined (Runtime class dictionary)
- gui.shared.economics.Money - **DECLARES_METHOD** -> gui.shared.economics.Money._copy (Runtime class dictionary)
- gui.shared.economics.Money - **DECLARES_METHOD** -> gui.shared.economics.Money.toNonNegative (Runtime class dictionary)
- gui.shared.economics.Money - **DECLARES_METHOD** -> gui.shared.economics.Money.toDictsList (Runtime class dictionary)
- gui.shared.economics.Money - **DECLARES_METHOD** -> gui.shared.economics.Money.toSignDict (Runtime class dictionary)
- gui.shared.economics.Money - **DECLARES_METHOD** -> gui.shared.economics.Money.getSetCurrencies (Runtime class dictionary)
- gui.shared.economics.Money - **DECLARES_PROPERTY** -> gui.shared.economics.Money.credits (Runtime property descriptor)
- gui.shared.economics.Money - **DECLARES_METHOD** -> gui.shared.economics.Money.items (Runtime class dictionary)
- gui.shared.economics.Money - **DECLARES_METHOD** -> gui.shared.economics.Money.toDict (Runtime class dictionary)
- gui.shared.economics.Money - **DECLARES_METHOD** -> gui.shared.economics.Money.getSignValue (Runtime class dictionary)
- gui.shared.economics - **IMPORTS** -> typing (Runtime module namespace reference)
- gui.shared.economics.Currency - **INHERITS** -> shared_utils.CONST_CONTAINER (Runtime class __bases__)
- gui.shared.economics.Currency - **DECLARES_METHOD** -> gui.shared.economics.Currency.currencyExternalName (Runtime class dictionary)
- gui.shared.economics.Currency - **DECLARES_METHOD** -> gui.shared.economics.Currency.currencyInternalName (Runtime class dictionary)
- gui.shared.economics.Currency - **DECLARES_METHOD** -> gui.shared.economics.Currency.convertExternal (Runtime class dictionary)
- gui.shared.economics.ActualPrice - **INHERITS** -> __builtin__.object (Runtime class __bases__)
- gui.shared.economics._DisplayPrice - **INHERITS** -> __builtin__.tuple (Runtime class __bases__)
- gui.shared.economics._DisplayPrice - **DECLARES_METHOD** -> gui.shared.economics._DisplayPrice._make (Runtime class dictionary)
- gui.shared.economics._DisplayPrice - **DECLARES_METHOD** -> gui.shared.economics._DisplayPrice._replace (Runtime class dictionary)
- gui.shared.economics._DisplayPrice - **DECLARES_PROPERTY** -> gui.shared.economics._DisplayPrice.cost (Runtime property descriptor)
- gui.shared.economics._DisplayPrice - **DECLARES_METHOD** -> gui.shared.economics._DisplayPrice._asdict (Runtime class dictionary)
- gui.shared.economics._DisplayPrice - **DECLARES_PROPERTY** -> gui.shared.economics._DisplayPrice.type (Runtime property descriptor)