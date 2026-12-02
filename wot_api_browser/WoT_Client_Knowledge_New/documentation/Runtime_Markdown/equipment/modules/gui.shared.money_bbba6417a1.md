# gui.shared.money

- **Source:** REPL
- **Source Status:** CONFIRMED
- **Topic:** Equipment and Consumables
- **Identifier:** REPL://module/gui.shared.money
- **Objects:** 100
- **Updated:** 2026-12-02 11:17:07

## Objects

### gui.shared.money

- Type: module
- Evidence Levels: CONFIRMED

**Representation:**

scripts/client/gui/shared/money.pyc

**Attributes and Metadata (JSON):**

{
  "attribute_count": 41, 
  "attribute_names": [
    "CONST_CONTAINER", 
    "Currency", 
    "CurrencyCollection", 
    "DYNAMIC_MONEY_ZERO_BPCOIN", 
    "DYNAMIC_MONEY_ZERO_CREDITS", 
    "DYNAMIC_MONEY_ZERO_CRYSTAL", 
    "DYNAMIC_MONEY_ZERO_EVENT_COIN", 
    "DYNAMIC_MONEY_ZERO_GOLD", 
    "DynamicMoney", 
    "IExchangeRatesWithDiscountsProvider", 
    "MONEY_UNDEFINED", 
    "MONEY_ZERO_BPCOIN", 
    "MONEY_ZERO_CREDITS", 
    "MONEY_ZERO_CRYSTAL", 
    "MONEY_ZERO_EVENT_COIN", 
    "MONEY_ZERO_GOLD", 
    "Money", 
    "PY3", 
    "SoftException", 
    "TYPE_CHECKING", 
    "ZERO_MONEY", 
    "_BPCOIN", 
    "_CREDITS", 
    "_CRYSTAL", 
    "_CurrencyCollection", 
    "_EQUIP_COIN", 
    "_EVENT_COIN", 
    "_GOLD", 
    "_Money", 
    "absolute_import", 
    "dependency", 
    "division", 
    "namedtuple", 
    "viewitems"
  ]
}

**Additional Topics:** User Interface

### gui.shared.money.CONST_CONTAINER

- Type: class
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "attribute_count": 11, 
  "attribute_names": [
    "ALL", 
    "_CONST_CONTAINER__doInit", 
    "_CONST_CONTAINER__keyByValue", 
    "getIterator", 
    "getKeyByValue", 
    "hasKey", 
    "hasValue"
  ], 
  "bases": [
    "__builtin__.object"
  ]
}

**Additional Topics:** User Interface

### gui.shared.money.CONST_CONTAINER.ALL

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (cls)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.shared.money.CONST_CONTAINER"
}

**Additional Topics:** User Interface

### gui.shared.money.CONST_CONTAINER._CONST_CONTAINER__doInit

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (cls)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.shared.money.CONST_CONTAINER"
}

**Additional Topics:** User Interface

### gui.shared.money.CONST_CONTAINER.getIterator

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (cls)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.shared.money.CONST_CONTAINER"
}

**Additional Topics:** User Interface

### gui.shared.money.CONST_CONTAINER.getKeyByValue

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (cls, value)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.shared.money.CONST_CONTAINER"
}

**Additional Topics:** User Interface

### gui.shared.money.CONST_CONTAINER.hasKey

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (cls, key)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.shared.money.CONST_CONTAINER"
}

**Additional Topics:** User Interface

### gui.shared.money.CONST_CONTAINER.hasValue

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (cls, value)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.shared.money.CONST_CONTAINER"
}

**Additional Topics:** User Interface

### gui.shared.money.Currency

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

### gui.shared.money.Currency.convertExternal

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (cls, **kwargs)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.shared.money.Currency"
}

**Additional Topics:** User Interface, Localization and Text, Progression and Economy

### gui.shared.money.Currency.currencyExternalName

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (cls, currencyName)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.shared.money.Currency"
}

**Additional Topics:** User Interface, Progression and Economy

### gui.shared.money.Currency.currencyInternalName

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (cls, currencyName)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.shared.money.Currency"
}

**Additional Topics:** User Interface, Progression and Economy

### gui.shared.money.CurrencyCollection

- Type: class
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "attribute_count": 11, 
  "attribute_names": [
    "copy", 
    "get", 
    "items", 
    "iteritems", 
    "replace", 
    "replaceAll", 
    "toDict"
  ], 
  "bases": [
    "gui.shared.money.CurrencyCollection"
  ]
}

**Additional Topics:** User Interface, Progression and Economy

### gui.shared.money.CurrencyCollection.copy

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.shared.money.CurrencyCollection"
}

**Additional Topics:** User Interface, Progression and Economy

### gui.shared.money.CurrencyCollection.get

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, currency)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.shared.money.CurrencyCollection"
}

**Additional Topics:** User Interface, Progression and Economy

### gui.shared.money.CurrencyCollection.items

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.shared.money.CurrencyCollection"
}

**Additional Topics:** User Interface, Progression and Economy

### gui.shared.money.CurrencyCollection.iteritems

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.shared.money.CurrencyCollection"
}

**Additional Topics:** User Interface, Progression and Economy

### gui.shared.money.CurrencyCollection.replace

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, currency, value)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.shared.money.CurrencyCollection"
}

**Additional Topics:** User Interface, Progression and Economy

### gui.shared.money.CurrencyCollection.replaceAll

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, values)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.shared.money.CurrencyCollection"
}

**Additional Topics:** User Interface, Progression and Economy

### gui.shared.money.CurrencyCollection.toDict

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.shared.money.CurrencyCollection"
}

**Additional Topics:** User Interface, Progression and Economy

### gui.shared.money.DYNAMIC_MONEY_ZERO_BPCOIN

- Type: runtime_instance
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "attribute_count": 2, 
  "attribute_names": [
    {
      "name": "WEIGHT", 
      "type": "__builtin__.tuple"
    }, 
    {
      "name": "ALL", 
      "type": "__builtin__.tuple"
    }
  ], 
  "class": "gui.shared.money.DynamicMoney"
}

**Additional Topics:** User Interface

### gui.shared.money.DYNAMIC_MONEY_ZERO_CREDITS

- Type: runtime_instance
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "attribute_count": 2, 
  "attribute_names": [
    {
      "name": "WEIGHT", 
      "type": "__builtin__.tuple"
    }, 
    {
      "name": "ALL", 
      "type": "__builtin__.tuple"
    }
  ], 
  "class": "gui.shared.money.DynamicMoney"
}

**Additional Topics:** User Interface, Progression and Economy

### gui.shared.money.DYNAMIC_MONEY_ZERO_CRYSTAL

- Type: runtime_instance
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "attribute_count": 2, 
  "attribute_names": [
    {
      "name": "WEIGHT", 
      "type": "__builtin__.tuple"
    }, 
    {
      "name": "ALL", 
      "type": "__builtin__.tuple"
    }
  ], 
  "class": "gui.shared.money.DynamicMoney"
}

**Additional Topics:** User Interface

### gui.shared.money.DYNAMIC_MONEY_ZERO_EVENT_COIN

- Type: runtime_instance
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "attribute_count": 2, 
  "attribute_names": [
    {
      "name": "WEIGHT", 
      "type": "__builtin__.tuple"
    }, 
    {
      "name": "ALL", 
      "type": "__builtin__.tuple"
    }
  ], 
  "class": "gui.shared.money.DynamicMoney"
}

**Additional Topics:** Events and Handlers, User Interface

### gui.shared.money.DYNAMIC_MONEY_ZERO_GOLD

- Type: runtime_instance
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "attribute_count": 2, 
  "attribute_names": [
    {
      "name": "WEIGHT", 
      "type": "__builtin__.tuple"
    }, 
    {
      "name": "ALL", 
      "type": "__builtin__.tuple"
    }
  ], 
  "class": "gui.shared.money.DynamicMoney"
}

**Additional Topics:** User Interface

### gui.shared.money.DynamicMoney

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

**Additional Topics:** User Interface

### gui.shared.money.DynamicMoney.isCompound

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.shared.money.DynamicMoney"
}

**Additional Topics:** User Interface

### gui.shared.money.DynamicMoney.isDynCompound

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.shared.money.DynamicMoney"
}

**Additional Topics:** User Interface

### gui.shared.money.DynamicMoney.isSpecCompound

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, currencies)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.shared.money.DynamicMoney"
}

**Additional Topics:** User Interface

### gui.shared.money.DynamicMoney.toMoneyTuple

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.shared.money.DynamicMoney"
}

**Additional Topics:** User Interface

### gui.shared.money.IExchangeRatesWithDiscountsProvider

- Type: class
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "attribute_count": 6, 
  "attribute_names": [
    "exchange", 
    "freeXpTranslation", 
    "get", 
    "goldToCredits"
  ], 
  "bases": [
    "skeletons.gui.game_control.IGameController"
  ]
}

**Additional Topics:** User Interface

### gui.shared.money.IExchangeRatesWithDiscountsProvider.exchange

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, currency, toCurrency, amount)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.shared.money.IExchangeRatesWithDiscountsProvider"
}

**Additional Topics:** User Interface

### gui.shared.money.IExchangeRatesWithDiscountsProvider.freeXpTranslation

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.shared.money.IExchangeRatesWithDiscountsProvider"
}

**Additional Topics:** User Interface, Localization and Text

### gui.shared.money.IExchangeRatesWithDiscountsProvider.get

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, rateType)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.shared.money.IExchangeRatesWithDiscountsProvider"
}

**Additional Topics:** User Interface

### gui.shared.money.IExchangeRatesWithDiscountsProvider.goldToCredits

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.shared.money.IExchangeRatesWithDiscountsProvider"
}

**Additional Topics:** User Interface, Progression and Economy

### gui.shared.money.Money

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

### gui.shared.money.Money._Money__convert

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, function, other)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.shared.money.Money"
}

**Additional Topics:** User Interface

### gui.shared.money.Money._Money__getCurrenciesIterator

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.shared.money.Money"
}

**Additional Topics:** User Interface

### gui.shared.money.Money._copy

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (cls, **values)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.shared.money.Money"
}

**Additional Topics:** User Interface

### gui.shared.money.Money._setValue

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (cls, values, currency, value)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.shared.money.Money"
}

**Additional Topics:** User Interface

### gui.shared.money.Money.apply

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, formatter)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.shared.money.Money"
}

**Additional Topics:** User Interface

### gui.shared.money.Money.bpcoin

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.shared.money.Money"
}

**Additional Topics:** User Interface

### gui.shared.money.Money.copy

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.shared.money.Money"
}

**Additional Topics:** User Interface

### gui.shared.money.Money.credits

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.shared.money.Money"
}

**Additional Topics:** User Interface, Progression and Economy

### gui.shared.money.Money.crystal

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.shared.money.Money"
}

**Additional Topics:** User Interface

### gui.shared.money.Money.currencies

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.shared.money.Money"
}

**Additional Topics:** User Interface

### gui.shared.money.Money.equipCoin

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.shared.money.Money"
}

**Additional Topics:** User Interface

### gui.shared.money.Money.eventCoin

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.shared.money.Money"
}

**Additional Topics:** Events and Handlers, User Interface

### gui.shared.money.Money.exchange

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.shared.money.Money"
}

**Additional Topics:** User Interface

### gui.shared.money.Money.extractMoneyDict

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (cls, data)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.shared.money.Money"
}

**Additional Topics:** User Interface

### gui.shared.money.Money.get

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.shared.money.Money"
}

**Additional Topics:** User Interface

### gui.shared.money.Money.getCurrency

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.shared.money.Money"
}

**Additional Topics:** User Interface, Progression and Economy

### gui.shared.money.Money.getNegative

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.shared.money.Money"
}

**Additional Topics:** User Interface

### gui.shared.money.Money.getPositive

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.shared.money.Money"
}

**Additional Topics:** User Interface

### gui.shared.money.Money.getSetCurrencies

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.shared.money.Money"
}

**Additional Topics:** User Interface

### gui.shared.money.Money.getShortage

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, price)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.shared.money.Money"
}

**Additional Topics:** User Interface

### gui.shared.money.Money.getSignValue

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, currency)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.shared.money.Money"
}

**Additional Topics:** User Interface

### gui.shared.money.Money.gold

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.shared.money.Money"
}

**Additional Topics:** User Interface

### gui.shared.money.Money.hasMoney

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (cls, data)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.shared.money.Money"
}

**Additional Topics:** User Interface

### gui.shared.money.Money.isCompound

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.shared.money.Money"
}

**Additional Topics:** User Interface

### gui.shared.money.Money.isCurrencyDefined

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, currency)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.shared.money.Money"
}

**Additional Topics:** User Interface, Progression and Economy

### gui.shared.money.Money.isDefined

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.shared.money.Money"
}

**Additional Topics:** User Interface

### gui.shared.money.Money.isSet

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, currency)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.shared.money.Money"
}

**Additional Topics:** User Interface

### gui.shared.money.Money.items

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.shared.money.Money"
}

**Additional Topics:** User Interface

### gui.shared.money.Money.iterallitems

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.shared.money.Money"
}

**Additional Topics:** User Interface

### gui.shared.money.Money.iteritems

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.shared.money.Money"
}

**Additional Topics:** User Interface

### gui.shared.money.Money.makeFrom

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (cls, currency, value)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.shared.money.Money"
}

**Additional Topics:** User Interface

### gui.shared.money.Money.makeFromMoneyTuple

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (cls, moneyTuple)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.shared.money.Money"
}

**Additional Topics:** User Interface

### gui.shared.money.Money.makeMoney

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (cls, data)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.shared.money.Money"
}

**Additional Topics:** User Interface

### gui.shared.money.Money.replace

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, currency, value)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.shared.money.Money"
}

**Additional Topics:** User Interface

### gui.shared.money.Money.replaceAll

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, values)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.shared.money.Money"
}

**Additional Topics:** User Interface

### gui.shared.money.Money.toAbs

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.shared.money.Money"
}

**Additional Topics:** User Interface

### gui.shared.money.Money.toDict

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.shared.money.Money"
}

**Additional Topics:** User Interface

### gui.shared.money.Money.toDictsList

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.shared.money.Money"
}

**Additional Topics:** User Interface

### gui.shared.money.Money.toMoneyTuple

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.shared.money.Money"
}

**Additional Topics:** User Interface

### gui.shared.money.Money.toNonNegative

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.shared.money.Money"
}

**Additional Topics:** User Interface

### gui.shared.money.Money.toSignDict

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.shared.money.Money"
}

**Additional Topics:** User Interface

### gui.shared.money.PY3

- Type: constant
- Evidence Levels: CONFIRMED

**Representation:**

False

**Attributes and Metadata (JSON):**

{
  "value_type": "__builtin__.bool"
}

**Additional Topics:** User Interface

### gui.shared.money.SoftException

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

**Additional Topics:** User Interface, Logging and Diagnostics

### gui.shared.money.TYPE_CHECKING

- Type: constant
- Evidence Levels: CONFIRMED

**Representation:**

False

**Attributes and Metadata (JSON):**

{
  "value_type": "__builtin__.bool"
}

**Additional Topics:** User Interface

### gui.shared.money._BPCOIN

- Type: constant
- Evidence Levels: CONFIRMED

**Representation:**

bpcoin

**Attributes and Metadata (JSON):**

{
  "value_type": "__builtin__.str"
}

**Additional Topics:** User Interface

### gui.shared.money._CREDITS

- Type: constant
- Evidence Levels: CONFIRMED

**Representation:**

credits

**Attributes and Metadata (JSON):**

{
  "value_type": "__builtin__.str"
}

**Additional Topics:** User Interface, Progression and Economy

### gui.shared.money._CRYSTAL

- Type: constant
- Evidence Levels: CONFIRMED

**Representation:**

crystal

**Attributes and Metadata (JSON):**

{
  "value_type": "__builtin__.str"
}

**Additional Topics:** User Interface

### gui.shared.money._CurrencyCollection

- Type: class
- Evidence Levels: CONFIRMED

**Documentation:**

CurrencyCollection(credits, gold, crystal, eventCoin, bpcoin, equipCoin)

**Attributes and Metadata (JSON):**

{
  "attribute_count": 18, 
  "attribute_names": [
    "_asdict", 
    "_fields", 
    "_make", 
    "_replace", 
    "bpcoin", 
    "credits", 
    "crystal", 
    "equipCoin", 
    "eventCoin", 
    "gold"
  ], 
  "bases": [
    "__builtin__.tuple"
  ]
}

**Additional Topics:** Progression and Economy, Events and Handlers, User Interface

### gui.shared.money._CurrencyCollection._asdict

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (t)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.shared.money._CurrencyCollection"
}

**Additional Topics:** User Interface, Progression and Economy

### gui.shared.money._CurrencyCollection._make

- Type: method
- Evidence Levels: CONFIRMED

**Documentation:**

Make a new CurrencyCollection object from a sequence or iterable

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.shared.money._CurrencyCollection"
}

**Additional Topics:** User Interface, Progression and Economy

### gui.shared.money._CurrencyCollection._replace

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (_self, **kwds)

**Documentation:**

Return a new CurrencyCollection object replacing specified fields with new values

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.shared.money._CurrencyCollection"
}

**Additional Topics:** User Interface, Progression and Economy

### gui.shared.money._CurrencyCollection.bpcoin

- Type: property
- Evidence Levels: CONFIRMED

**Documentation:**

Alias for field number 4

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.shared.money._CurrencyCollection"
}

**Additional Topics:** User Interface, Progression and Economy

### gui.shared.money._CurrencyCollection.credits

- Type: property
- Evidence Levels: CONFIRMED

**Documentation:**

Alias for field number 0

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.shared.money._CurrencyCollection"
}

**Additional Topics:** Progression and Economy, User Interface

### gui.shared.money._CurrencyCollection.crystal

- Type: property
- Evidence Levels: CONFIRMED

**Documentation:**

Alias for field number 2

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.shared.money._CurrencyCollection"
}

**Additional Topics:** User Interface, Progression and Economy

### gui.shared.money._CurrencyCollection.equipCoin

- Type: property
- Evidence Levels: CONFIRMED

**Documentation:**

Alias for field number 5

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.shared.money._CurrencyCollection"
}

**Additional Topics:** User Interface, Progression and Economy

### gui.shared.money._CurrencyCollection.eventCoin

- Type: property
- Evidence Levels: CONFIRMED

**Documentation:**

Alias for field number 3

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.shared.money._CurrencyCollection"
}

**Additional Topics:** Events and Handlers, User Interface, Progression and Economy

### gui.shared.money._CurrencyCollection.gold

- Type: property
- Evidence Levels: CONFIRMED

**Documentation:**

Alias for field number 1

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.shared.money._CurrencyCollection"
}

**Additional Topics:** User Interface, Progression and Economy

### gui.shared.money._EQUIP_COIN

- Type: constant
- Evidence Levels: CONFIRMED

**Representation:**

equipCoin

**Attributes and Metadata (JSON):**

{
  "value_type": "__builtin__.str"
}

**Additional Topics:** User Interface

### gui.shared.money._EVENT_COIN

- Type: constant
- Evidence Levels: CONFIRMED

**Representation:**

eventCoin

**Attributes and Metadata (JSON):**

{
  "value_type": "__builtin__.str"
}

**Additional Topics:** Events and Handlers, User Interface

### gui.shared.money._GOLD

- Type: constant
- Evidence Levels: CONFIRMED

**Representation:**

gold

**Attributes and Metadata (JSON):**

{
  "value_type": "__builtin__.str"
}

**Additional Topics:** User Interface

### gui.shared.money._Money

- Type: class
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "attribute_count": 4, 
  "attribute_names": [
    "get"
  ], 
  "bases": [
    "gui.shared.money._Money"
  ]
}

**Additional Topics:** User Interface

### gui.shared.money._Money.get

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, currency)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.shared.money._Money"
}

**Additional Topics:** User Interface

### gui.shared.money.namedtuple

- Type: function
- Evidence Levels: CONFIRMED
- Signature: (*args, **kwargs)

**Attributes and Metadata (JSON):**

{
  "callable": true
}

**Additional Topics:** User Interface

### gui.shared.money.viewitems

- Type: function
- Evidence Levels: CONFIRMED
- Signature: (obj, **kwargs)

**Attributes and Metadata (JSON):**

{
  "callable": true
}

**Additional Topics:** User Interface

## Relationships

- gui.shared.money._Money - **INHERITS** -> gui.shared.money._Money (Runtime class __bases__)
- gui.shared.money._Money - **DECLARES_METHOD** -> gui.shared.money._Money.get (Runtime class dictionary)
- gui.shared.money._CurrencyCollection - **INHERITS** -> __builtin__.tuple (Runtime class __bases__)
- gui.shared.money._CurrencyCollection - **DECLARES_PROPERTY** -> gui.shared.money._CurrencyCollection.gold (Runtime property descriptor)
- gui.shared.money._CurrencyCollection - **DECLARES_METHOD** -> gui.shared.money._CurrencyCollection._make (Runtime class dictionary)
- gui.shared.money._CurrencyCollection - **DECLARES_PROPERTY** -> gui.shared.money._CurrencyCollection.bpcoin (Runtime property descriptor)
- gui.shared.money._CurrencyCollection - **DECLARES_PROPERTY** -> gui.shared.money._CurrencyCollection.credits (Runtime property descriptor)
- gui.shared.money._CurrencyCollection - **DECLARES_METHOD** -> gui.shared.money._CurrencyCollection._asdict (Runtime class dictionary)
- gui.shared.money._CurrencyCollection - **DECLARES_PROPERTY** -> gui.shared.money._CurrencyCollection.equipCoin (Runtime property descriptor)
- gui.shared.money._CurrencyCollection - **DECLARES_METHOD** -> gui.shared.money._CurrencyCollection._replace (Runtime class dictionary)
- gui.shared.money._CurrencyCollection - **DECLARES_PROPERTY** -> gui.shared.money._CurrencyCollection.eventCoin (Runtime property descriptor)
- gui.shared.money._CurrencyCollection - **DECLARES_PROPERTY** -> gui.shared.money._CurrencyCollection.crystal (Runtime property descriptor)
- gui.shared.money.SoftException - **INHERITS** -> exceptions.Exception (Runtime class __bases__)
- gui.shared.money - **EXPOSES_RUNTIME_INSTANCE** -> gui.shared.money.DynamicMoney (Instance found in module global namespace)
- gui.shared.money.CurrencyCollection - **INHERITS** -> gui.shared.money.CurrencyCollection (Runtime class __bases__)
- gui.shared.money.CurrencyCollection - **DECLARES_METHOD** -> gui.shared.money.CurrencyCollection.get (Runtime class dictionary)
- gui.shared.money.CurrencyCollection - **DECLARES_METHOD** -> gui.shared.money.CurrencyCollection.items (Runtime class dictionary)
- gui.shared.money.CurrencyCollection - **DECLARES_METHOD** -> gui.shared.money.CurrencyCollection.replace (Runtime class dictionary)
- gui.shared.money.CurrencyCollection - **DECLARES_METHOD** -> gui.shared.money.CurrencyCollection.replaceAll (Runtime class dictionary)
- gui.shared.money.CurrencyCollection - **DECLARES_METHOD** -> gui.shared.money.CurrencyCollection.iteritems (Runtime class dictionary)
- gui.shared.money.CurrencyCollection - **DECLARES_METHOD** -> gui.shared.money.CurrencyCollection.toDict (Runtime class dictionary)
- gui.shared.money.CurrencyCollection - **DECLARES_METHOD** -> gui.shared.money.CurrencyCollection.copy (Runtime class dictionary)
- gui.shared.money - **EXPOSES_RUNTIME_INSTANCE** -> gui.shared.money.DynamicMoney (Instance found in module global namespace)
- gui.shared.money.CONST_CONTAINER - **INHERITS** -> __builtin__.object (Runtime class __bases__)
- gui.shared.money.CONST_CONTAINER - **DECLARES_METHOD** -> gui.shared.money.CONST_CONTAINER.getKeyByValue (Runtime class dictionary)
- gui.shared.money.CONST_CONTAINER - **DECLARES_METHOD** -> gui.shared.money.CONST_CONTAINER._CONST_CONTAINER__doInit (Runtime class dictionary)
- gui.shared.money.CONST_CONTAINER - **DECLARES_METHOD** -> gui.shared.money.CONST_CONTAINER.getIterator (Runtime class dictionary)
- gui.shared.money.CONST_CONTAINER - **DECLARES_METHOD** -> gui.shared.money.CONST_CONTAINER.hasValue (Runtime class dictionary)
- gui.shared.money.CONST_CONTAINER - **DECLARES_METHOD** -> gui.shared.money.CONST_CONTAINER.ALL (Runtime class dictionary)
- gui.shared.money.CONST_CONTAINER - **DECLARES_METHOD** -> gui.shared.money.CONST_CONTAINER.hasKey (Runtime class dictionary)
- gui.shared.money.Currency - **INHERITS** -> shared_utils.CONST_CONTAINER (Runtime class __bases__)
- gui.shared.money.Currency - **DECLARES_METHOD** -> gui.shared.money.Currency.currencyExternalName (Runtime class dictionary)
- gui.shared.money.Currency - **DECLARES_METHOD** -> gui.shared.money.Currency.currencyInternalName (Runtime class dictionary)
- gui.shared.money.Currency - **DECLARES_METHOD** -> gui.shared.money.Currency.convertExternal (Runtime class dictionary)
- gui.shared.money.DynamicMoney - **INHERITS** -> gui.shared.money.Money (Runtime class __bases__)
- gui.shared.money.DynamicMoney - **DECLARES_METHOD** -> gui.shared.money.DynamicMoney.isDynCompound (Runtime class dictionary)
- gui.shared.money.DynamicMoney - **DECLARES_METHOD** -> gui.shared.money.DynamicMoney.toMoneyTuple (Runtime class dictionary)
- gui.shared.money.DynamicMoney - **DECLARES_METHOD** -> gui.shared.money.DynamicMoney.isSpecCompound (Runtime class dictionary)
- gui.shared.money.DynamicMoney - **DECLARES_METHOD** -> gui.shared.money.DynamicMoney.isCompound (Runtime class dictionary)
- gui.shared.money - **IMPORTS** -> helpers.dependency (Runtime module namespace reference)
- gui.shared.money - **EXPOSES_RUNTIME_INSTANCE** -> gui.shared.money.DynamicMoney (Instance found in module global namespace)
- gui.shared.money.Money - **INHERITS** -> __builtin__.object (Runtime class __bases__)
- gui.shared.money.Money - **DECLARES_PROPERTY** -> gui.shared.money.Money.gold (Runtime property descriptor)
- gui.shared.money.Money - **DECLARES_METHOD** -> gui.shared.money.Money.getShortage (Runtime class dictionary)
- gui.shared.money.Money - **DECLARES_METHOD** -> gui.shared.money.Money.replace (Runtime class dictionary)
- gui.shared.money.Money - **DECLARES_METHOD** -> gui.shared.money.Money._setValue (Runtime class dictionary)
- gui.shared.money.Money - **DECLARES_METHOD** -> gui.shared.money.Money.apply (Runtime class dictionary)
- gui.shared.money.Money - **DECLARES_PROPERTY** -> gui.shared.money.Money.eventCoin (Runtime property descriptor)
- gui.shared.money.Money - **DECLARES_PROPERTY** -> gui.shared.money.Money.equipCoin (Runtime property descriptor)
- gui.shared.money.Money - **DECLARES_METHOD** -> gui.shared.money.Money.iterallitems (Runtime class dictionary)
- gui.shared.money.Money - **DECLARES_METHOD** -> gui.shared.money.Money.getNegative (Runtime class dictionary)
- gui.shared.money.Money - **DECLARES_METHOD** -> gui.shared.money.Money.toMoneyTuple (Runtime class dictionary)
- gui.shared.money.Money - **DECLARES_METHOD** -> gui.shared.money.Money.hasMoney (Runtime class dictionary)
- gui.shared.money.Money - **DECLARES_METHOD** -> gui.shared.money.Money.get (Runtime class dictionary)
- gui.shared.money.Money - **DECLARES_PROPERTY** -> gui.shared.money.Money.bpcoin (Runtime property descriptor)
- gui.shared.money.Money - **DECLARES_METHOD** -> gui.shared.money.Money.replaceAll (Runtime class dictionary)
- gui.shared.money.Money - **DECLARES_METHOD** -> gui.shared.money.Money.iteritems (Runtime class dictionary)
- gui.shared.money.Money - **DECLARES_METHOD** -> gui.shared.money.Money.copy (Runtime class dictionary)
- gui.shared.money.Money - **DECLARES_PROPERTY** -> gui.shared.money.Money.crystal (Runtime property descriptor)
- gui.shared.money.Money - **DECLARES_METHOD** -> gui.shared.money.Money._Money__getCurrenciesIterator (Runtime class dictionary)
- gui.shared.money.Money - **DECLARES_METHOD** -> gui.shared.money.Money.getPositive (Runtime class dictionary)
- gui.shared.money.Money - **DECLARES_METHOD** -> gui.shared.money.Money.toAbs (Runtime class dictionary)
- gui.shared.money.Money - **DECLARES_METHOD** -> gui.shared.money.Money.getCurrency (Runtime class dictionary)
- gui.shared.money.Money - **DECLARES_METHOD** -> gui.shared.money.Money.isDefined (Runtime class dictionary)
- gui.shared.money.Money - **DECLARES_METHOD** -> gui.shared.money.Money.makeFromMoneyTuple (Runtime class dictionary)
- gui.shared.money.Money - **DECLARES_METHOD** -> gui.shared.money.Money.makeMoney (Runtime class dictionary)
- gui.shared.money.Money - **DECLARES_METHOD** -> gui.shared.money.Money.isCompound (Runtime class dictionary)
- gui.shared.money.Money - **DECLARES_METHOD** -> gui.shared.money.Money.extractMoneyDict (Runtime class dictionary)
- gui.shared.money.Money - **DECLARES_METHOD** -> gui.shared.money.Money._Money__convert (Runtime class dictionary)
- gui.shared.money.Money - **DECLARES_METHOD** -> gui.shared.money.Money.isSet (Runtime class dictionary)
- gui.shared.money.Money - **DECLARES_PROPERTY** -> gui.shared.money.Money.currencies (Runtime property descriptor)
- gui.shared.money.Money - **DECLARES_METHOD** -> gui.shared.money.Money.exchange (Runtime class dictionary)
- gui.shared.money.Money - **DECLARES_METHOD** -> gui.shared.money.Money.makeFrom (Runtime class dictionary)
- gui.shared.money.Money - **DECLARES_METHOD** -> gui.shared.money.Money.isCurrencyDefined (Runtime class dictionary)
- gui.shared.money.Money - **DECLARES_METHOD** -> gui.shared.money.Money._copy (Runtime class dictionary)
- gui.shared.money.Money - **DECLARES_METHOD** -> gui.shared.money.Money.toNonNegative (Runtime class dictionary)
- gui.shared.money.Money - **DECLARES_METHOD** -> gui.shared.money.Money.toDictsList (Runtime class dictionary)
- gui.shared.money.Money - **DECLARES_METHOD** -> gui.shared.money.Money.toSignDict (Runtime class dictionary)
- gui.shared.money.Money - **DECLARES_METHOD** -> gui.shared.money.Money.getSetCurrencies (Runtime class dictionary)
- gui.shared.money.Money - **DECLARES_PROPERTY** -> gui.shared.money.Money.credits (Runtime property descriptor)
- gui.shared.money.Money - **DECLARES_METHOD** -> gui.shared.money.Money.items (Runtime class dictionary)
- gui.shared.money.Money - **DECLARES_METHOD** -> gui.shared.money.Money.toDict (Runtime class dictionary)
- gui.shared.money.Money - **DECLARES_METHOD** -> gui.shared.money.Money.getSignValue (Runtime class dictionary)
- gui.shared.money.IExchangeRatesWithDiscountsProvider - **INHERITS** -> skeletons.gui.game_control.IGameController (Runtime class __bases__)
- gui.shared.money.IExchangeRatesWithDiscountsProvider - **DECLARES_PROPERTY** -> gui.shared.money.IExchangeRatesWithDiscountsProvider.freeXpTranslation (Runtime property descriptor)
- gui.shared.money.IExchangeRatesWithDiscountsProvider - **DECLARES_METHOD** -> gui.shared.money.IExchangeRatesWithDiscountsProvider.exchange (Runtime class dictionary)
- gui.shared.money.IExchangeRatesWithDiscountsProvider - **DECLARES_METHOD** -> gui.shared.money.IExchangeRatesWithDiscountsProvider.get (Runtime class dictionary)
- gui.shared.money.IExchangeRatesWithDiscountsProvider - **DECLARES_PROPERTY** -> gui.shared.money.IExchangeRatesWithDiscountsProvider.goldToCredits (Runtime property descriptor)
- gui.shared.money - **EXPOSES_RUNTIME_INSTANCE** -> gui.shared.money.DynamicMoney (Instance found in module global namespace)
- gui.shared.money - **EXPOSES_RUNTIME_INSTANCE** -> gui.shared.money.DynamicMoney (Instance found in module global namespace)