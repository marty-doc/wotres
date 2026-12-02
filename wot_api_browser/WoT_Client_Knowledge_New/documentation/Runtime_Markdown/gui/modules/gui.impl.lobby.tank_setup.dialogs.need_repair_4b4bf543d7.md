# gui.impl.lobby.tank_setup.dialogs.need_repair

- **Source:** REPL
- **Source Status:** CONFIRMED
- **Topic:** User Interface
- **Identifier:** REPL://module/gui.impl.lobby.tank_setup.dialogs.need_repair
- **Objects:** 105
- **Updated:** 2026-12-02 11:13:29

## Objects

### gui.impl.lobby.tank_setup.dialogs.need_repair

- Type: module
- Evidence Levels: CONFIRMED

**Representation:**

scripts/client/gui/impl/lobby/tank_setup/dialogs/need_repair.pyc

**Attributes and Metadata (JSON):**

{
  "attribute_count": 17, 
  "attribute_names": [
    "BuyAndExchange", 
    "BuyAndExchangeStateEnum", 
    "ExchangeContentResult", 
    "Money", 
    "NeedRepair", 
    "NeedRepairBottomContent", 
    "NeedRepairBottomContentType", 
    "NeedRepairModel", 
    "R", 
    "ViewSettings", 
    "typing"
  ]
}

**Additional Topics:** Equipment and Consumables, Vehicles

### gui.impl.lobby.tank_setup.dialogs.need_repair.BuyAndExchange

- Type: class
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "attribute_count": 35, 
  "attribute_names": [
    "_BuyAndExchange__acceptShouldDisabled", 
    "_BuyAndExchange__exchange", 
    "_BuyAndExchange__getExchangePanelState", 
    "_BuyAndExchange__price", 
    "_BuyAndExchange__setLacksMoney", 
    "_BuyAndExchange__stateMachine", 
    "_abc_cache", 
    "_abc_negative_cache", 
    "_abc_negative_cache_version", 
    "_abc_registry", 
    "_buyAccept", 
    "_buyNotRequiredAccept", 
    "_createExchangeContent", 
    "_exchangeComplete", 
    "_exchangeContent", 
    "_finalize", 
    "_getCurrentDialogState", 
    "_getStartStateByStats", 
    "_initialize", 
    "_needExchange", 
    "_needItemsForExchange", 
    "_onAcceptClicked", 
    "_onInventoryResync", 
    "_onLoading", 
    "_skipNeedExchangeState", 
    "_stateToContent", 
    "_transitToExchange", 
    "_updatePrice", 
    "createToolTipContent", 
    "stateChanged"
  ], 
  "bases": [
    "gui.impl.lobby.dialogs.full_screen_dialog_view.FullScreenDialogView", 
    "py2to3.patched_typing.Generic"
  ]
}

**Additional Topics:** Equipment and Consumables, Vehicles

### gui.impl.lobby.tank_setup.dialogs.need_repair.BuyAndExchange._BuyAndExchange__acceptShouldDisabled

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.tank_setup.dialogs.need_repair.BuyAndExchange"
}

**Additional Topics:** Equipment and Consumables, Vehicles

### gui.impl.lobby.tank_setup.dialogs.need_repair.BuyAndExchange._BuyAndExchange__exchange

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (*kargs, **kwargs)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.tank_setup.dialogs.need_repair.BuyAndExchange"
}

**Additional Topics:** Equipment and Consumables, Vehicles

### gui.impl.lobby.tank_setup.dialogs.need_repair.BuyAndExchange._BuyAndExchange__getExchangePanelState

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, stateID)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.tank_setup.dialogs.need_repair.BuyAndExchange"
}

### gui.impl.lobby.tank_setup.dialogs.need_repair.BuyAndExchange._BuyAndExchange__setLacksMoney

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, lacksMoney, currencyType)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.tank_setup.dialogs.need_repair.BuyAndExchange"
}

**Additional Topics:** Equipment and Consumables, Vehicles

### gui.impl.lobby.tank_setup.dialogs.need_repair.BuyAndExchange._buyAccept

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.tank_setup.dialogs.need_repair.BuyAndExchange"
}

**Additional Topics:** Equipment and Consumables, Vehicles

### gui.impl.lobby.tank_setup.dialogs.need_repair.BuyAndExchange._buyNotRequiredAccept

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.tank_setup.dialogs.need_repair.BuyAndExchange"
}

**Additional Topics:** Equipment and Consumables, Vehicles

### gui.impl.lobby.tank_setup.dialogs.need_repair.BuyAndExchange._createExchangeContent

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.tank_setup.dialogs.need_repair.BuyAndExchange"
}

**Additional Topics:** Equipment and Consumables, Vehicles

### gui.impl.lobby.tank_setup.dialogs.need_repair.BuyAndExchange._exchangeComplete

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, result)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.tank_setup.dialogs.need_repair.BuyAndExchange"
}

**Additional Topics:** Equipment and Consumables, Vehicles

### gui.impl.lobby.tank_setup.dialogs.need_repair.BuyAndExchange._finalize

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.tank_setup.dialogs.need_repair.BuyAndExchange"
}

**Additional Topics:** Equipment and Consumables, Vehicles

### gui.impl.lobby.tank_setup.dialogs.need_repair.BuyAndExchange._getCurrentDialogState

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.tank_setup.dialogs.need_repair.BuyAndExchange"
}

**Additional Topics:** Equipment and Consumables, Vehicles

### gui.impl.lobby.tank_setup.dialogs.need_repair.BuyAndExchange._getStartStateByStats

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.tank_setup.dialogs.need_repair.BuyAndExchange"
}

**Additional Topics:** Equipment and Consumables, Vehicles

### gui.impl.lobby.tank_setup.dialogs.need_repair.BuyAndExchange._initialize

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, *args, **kwargs)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.tank_setup.dialogs.need_repair.BuyAndExchange"
}

**Additional Topics:** Equipment and Consumables, Vehicles

### gui.impl.lobby.tank_setup.dialogs.need_repair.BuyAndExchange._needExchange

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.tank_setup.dialogs.need_repair.BuyAndExchange"
}

**Additional Topics:** Equipment and Consumables, Vehicles

### gui.impl.lobby.tank_setup.dialogs.need_repair.BuyAndExchange._needItemsForExchange

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.tank_setup.dialogs.need_repair.BuyAndExchange"
}

**Additional Topics:** Equipment and Consumables, Vehicles

### gui.impl.lobby.tank_setup.dialogs.need_repair.BuyAndExchange._onAcceptClicked

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.tank_setup.dialogs.need_repair.BuyAndExchange"
}

**Additional Topics:** Equipment and Consumables, Vehicles

### gui.impl.lobby.tank_setup.dialogs.need_repair.BuyAndExchange._onInventoryResync

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, *args, **kwargs)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.tank_setup.dialogs.need_repair.BuyAndExchange"
}

**Additional Topics:** Client-Server Communication, Equipment and Consumables, Vehicles

### gui.impl.lobby.tank_setup.dialogs.need_repair.BuyAndExchange._onLoading

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, *args, **kwargs)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.tank_setup.dialogs.need_repair.BuyAndExchange"
}

**Additional Topics:** Equipment and Consumables, Vehicles

### gui.impl.lobby.tank_setup.dialogs.need_repair.BuyAndExchange._skipNeedExchangeState

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.tank_setup.dialogs.need_repair.BuyAndExchange"
}

**Additional Topics:** Equipment and Consumables, Vehicles

### gui.impl.lobby.tank_setup.dialogs.need_repair.BuyAndExchange._stateToContent

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.tank_setup.dialogs.need_repair.BuyAndExchange"
}

**Additional Topics:** Equipment and Consumables, Vehicles

### gui.impl.lobby.tank_setup.dialogs.need_repair.BuyAndExchange._transitToExchange

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.tank_setup.dialogs.need_repair.BuyAndExchange"
}

**Additional Topics:** Equipment and Consumables, Vehicles

### gui.impl.lobby.tank_setup.dialogs.need_repair.BuyAndExchange._updatePrice

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, price)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.tank_setup.dialogs.need_repair.BuyAndExchange"
}

**Additional Topics:** Equipment and Consumables, Vehicles

### gui.impl.lobby.tank_setup.dialogs.need_repair.BuyAndExchange.createToolTipContent

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, event, contentID)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.tank_setup.dialogs.need_repair.BuyAndExchange"
}

**Additional Topics:** Equipment and Consumables, Vehicles

### gui.impl.lobby.tank_setup.dialogs.need_repair.BuyAndExchange.stateChanged

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, stateID)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.tank_setup.dialogs.need_repair.BuyAndExchange"
}

**Additional Topics:** Equipment and Consumables, Vehicles

### gui.impl.lobby.tank_setup.dialogs.need_repair.BuyAndExchangeStateEnum

- Type: class
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "attribute_count": 19, 
  "attribute_names": [
    "BUY_CONTENT", 
    "BUY_NOT_REQUIRED", 
    "CAN_NOT_BUY", 
    "EXCHANGE_CONTENT", 
    "EXCHANGE_IN_PROCESS", 
    "EXCHANGE_NOT_REQUIRED", 
    "GOLD_NOT_ENOUGH", 
    "NEED_EXCHANGE", 
    "_member_map_", 
    "_member_names_", 
    "_member_type_", 
    "_value2member_map_"
  ], 
  "bases": [
    "enum.Enum"
  ]
}

**Additional Topics:** Equipment and Consumables, Vehicles

### gui.impl.lobby.tank_setup.dialogs.need_repair.BuyAndExchangeStateEnum._member_type_

- Type: method
- Evidence Levels: CONFIRMED

**Documentation:**

The most base type

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.tank_setup.dialogs.need_repair.BuyAndExchangeStateEnum"
}

**Additional Topics:** Equipment and Consumables, Vehicles

### gui.impl.lobby.tank_setup.dialogs.need_repair.ExchangeContentResult

- Type: class
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "attribute_count": 14, 
  "attribute_names": [
    "INVALID_VALUE", 
    "IS_OK", 
    "SERVER_ERROR", 
    "_member_map_", 
    "_member_names_", 
    "_member_type_", 
    "_value2member_map_"
  ], 
  "bases": [
    "enum.Enum"
  ]
}

**Additional Topics:** Equipment and Consumables, Vehicles

### gui.impl.lobby.tank_setup.dialogs.need_repair.ExchangeContentResult._member_type_

- Type: method
- Evidence Levels: CONFIRMED

**Documentation:**

The most base type

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.tank_setup.dialogs.need_repair.ExchangeContentResult"
}

**Additional Topics:** Equipment and Consumables, Vehicles

### gui.impl.lobby.tank_setup.dialogs.need_repair.Money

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

**Additional Topics:** Equipment and Consumables, Vehicles

### gui.impl.lobby.tank_setup.dialogs.need_repair.Money._Money__convert

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, function, other)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.tank_setup.dialogs.need_repair.Money"
}

**Additional Topics:** Equipment and Consumables, Vehicles

### gui.impl.lobby.tank_setup.dialogs.need_repair.Money._Money__getCurrenciesIterator

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.tank_setup.dialogs.need_repair.Money"
}

**Additional Topics:** Equipment and Consumables, Vehicles

### gui.impl.lobby.tank_setup.dialogs.need_repair.Money._copy

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (cls, **values)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.tank_setup.dialogs.need_repair.Money"
}

**Additional Topics:** Equipment and Consumables, Vehicles

### gui.impl.lobby.tank_setup.dialogs.need_repair.Money._setValue

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (cls, values, currency, value)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.tank_setup.dialogs.need_repair.Money"
}

**Additional Topics:** Equipment and Consumables, Vehicles

### gui.impl.lobby.tank_setup.dialogs.need_repair.Money.apply

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, formatter)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.tank_setup.dialogs.need_repair.Money"
}

**Additional Topics:** Equipment and Consumables, Vehicles

### gui.impl.lobby.tank_setup.dialogs.need_repair.Money.bpcoin

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.impl.lobby.tank_setup.dialogs.need_repair.Money"
}

**Additional Topics:** Equipment and Consumables, Vehicles

### gui.impl.lobby.tank_setup.dialogs.need_repair.Money.copy

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.tank_setup.dialogs.need_repair.Money"
}

**Additional Topics:** Equipment and Consumables, Vehicles

### gui.impl.lobby.tank_setup.dialogs.need_repair.Money.credits

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.impl.lobby.tank_setup.dialogs.need_repair.Money"
}

**Additional Topics:** Equipment and Consumables, Progression and Economy, Vehicles

### gui.impl.lobby.tank_setup.dialogs.need_repair.Money.crystal

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.impl.lobby.tank_setup.dialogs.need_repair.Money"
}

**Additional Topics:** Equipment and Consumables, Vehicles

### gui.impl.lobby.tank_setup.dialogs.need_repair.Money.currencies

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.impl.lobby.tank_setup.dialogs.need_repair.Money"
}

**Additional Topics:** Equipment and Consumables, Vehicles

### gui.impl.lobby.tank_setup.dialogs.need_repair.Money.equipCoin

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.impl.lobby.tank_setup.dialogs.need_repair.Money"
}

**Additional Topics:** Equipment and Consumables, Vehicles

### gui.impl.lobby.tank_setup.dialogs.need_repair.Money.eventCoin

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.impl.lobby.tank_setup.dialogs.need_repair.Money"
}

**Additional Topics:** Equipment and Consumables, Events and Handlers, Vehicles

### gui.impl.lobby.tank_setup.dialogs.need_repair.Money.exchange

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.tank_setup.dialogs.need_repair.Money"
}

**Additional Topics:** Equipment and Consumables, Vehicles

### gui.impl.lobby.tank_setup.dialogs.need_repair.Money.extractMoneyDict

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (cls, data)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.tank_setup.dialogs.need_repair.Money"
}

**Additional Topics:** Equipment and Consumables, Vehicles

### gui.impl.lobby.tank_setup.dialogs.need_repair.Money.get

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.tank_setup.dialogs.need_repair.Money"
}

**Additional Topics:** Equipment and Consumables, Vehicles

### gui.impl.lobby.tank_setup.dialogs.need_repair.Money.getCurrency

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.tank_setup.dialogs.need_repair.Money"
}

**Additional Topics:** Equipment and Consumables, Progression and Economy, Vehicles

### gui.impl.lobby.tank_setup.dialogs.need_repair.Money.getNegative

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.tank_setup.dialogs.need_repair.Money"
}

**Additional Topics:** Equipment and Consumables, Vehicles

### gui.impl.lobby.tank_setup.dialogs.need_repair.Money.getPositive

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.tank_setup.dialogs.need_repair.Money"
}

**Additional Topics:** Equipment and Consumables, Vehicles

### gui.impl.lobby.tank_setup.dialogs.need_repair.Money.getSetCurrencies

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.tank_setup.dialogs.need_repair.Money"
}

**Additional Topics:** Equipment and Consumables, Vehicles

### gui.impl.lobby.tank_setup.dialogs.need_repair.Money.getShortage

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, price)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.tank_setup.dialogs.need_repair.Money"
}

**Additional Topics:** Equipment and Consumables, Vehicles

### gui.impl.lobby.tank_setup.dialogs.need_repair.Money.getSignValue

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, currency)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.tank_setup.dialogs.need_repair.Money"
}

**Additional Topics:** Equipment and Consumables, Vehicles

### gui.impl.lobby.tank_setup.dialogs.need_repair.Money.gold

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.impl.lobby.tank_setup.dialogs.need_repair.Money"
}

**Additional Topics:** Equipment and Consumables, Vehicles

### gui.impl.lobby.tank_setup.dialogs.need_repair.Money.hasMoney

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (cls, data)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.tank_setup.dialogs.need_repair.Money"
}

**Additional Topics:** Equipment and Consumables, Vehicles

### gui.impl.lobby.tank_setup.dialogs.need_repair.Money.isCompound

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.tank_setup.dialogs.need_repair.Money"
}

**Additional Topics:** Equipment and Consumables, Vehicles

### gui.impl.lobby.tank_setup.dialogs.need_repair.Money.isCurrencyDefined

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, currency)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.tank_setup.dialogs.need_repair.Money"
}

**Additional Topics:** Equipment and Consumables, Progression and Economy, Vehicles

### gui.impl.lobby.tank_setup.dialogs.need_repair.Money.isDefined

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.tank_setup.dialogs.need_repair.Money"
}

**Additional Topics:** Equipment and Consumables, Vehicles

### gui.impl.lobby.tank_setup.dialogs.need_repair.Money.isSet

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, currency)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.tank_setup.dialogs.need_repair.Money"
}

**Additional Topics:** Equipment and Consumables, Vehicles

### gui.impl.lobby.tank_setup.dialogs.need_repair.Money.items

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.tank_setup.dialogs.need_repair.Money"
}

**Additional Topics:** Equipment and Consumables, Vehicles

### gui.impl.lobby.tank_setup.dialogs.need_repair.Money.iterallitems

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.tank_setup.dialogs.need_repair.Money"
}

**Additional Topics:** Equipment and Consumables, Vehicles

### gui.impl.lobby.tank_setup.dialogs.need_repair.Money.iteritems

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.tank_setup.dialogs.need_repair.Money"
}

**Additional Topics:** Equipment and Consumables, Vehicles

### gui.impl.lobby.tank_setup.dialogs.need_repair.Money.makeFrom

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (cls, currency, value)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.tank_setup.dialogs.need_repair.Money"
}

**Additional Topics:** Equipment and Consumables, Vehicles

### gui.impl.lobby.tank_setup.dialogs.need_repair.Money.makeFromMoneyTuple

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (cls, moneyTuple)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.tank_setup.dialogs.need_repair.Money"
}

**Additional Topics:** Equipment and Consumables, Vehicles

### gui.impl.lobby.tank_setup.dialogs.need_repair.Money.makeMoney

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (cls, data)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.tank_setup.dialogs.need_repair.Money"
}

**Additional Topics:** Equipment and Consumables, Vehicles

### gui.impl.lobby.tank_setup.dialogs.need_repair.Money.replace

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, currency, value)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.tank_setup.dialogs.need_repair.Money"
}

**Additional Topics:** Equipment and Consumables, Vehicles

### gui.impl.lobby.tank_setup.dialogs.need_repair.Money.replaceAll

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, values)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.tank_setup.dialogs.need_repair.Money"
}

**Additional Topics:** Equipment and Consumables, Vehicles

### gui.impl.lobby.tank_setup.dialogs.need_repair.Money.toAbs

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.tank_setup.dialogs.need_repair.Money"
}

**Additional Topics:** Equipment and Consumables, Vehicles

### gui.impl.lobby.tank_setup.dialogs.need_repair.Money.toDict

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.tank_setup.dialogs.need_repair.Money"
}

**Additional Topics:** Equipment and Consumables, Vehicles

### gui.impl.lobby.tank_setup.dialogs.need_repair.Money.toDictsList

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.tank_setup.dialogs.need_repair.Money"
}

**Additional Topics:** Equipment and Consumables, Vehicles

### gui.impl.lobby.tank_setup.dialogs.need_repair.Money.toMoneyTuple

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.tank_setup.dialogs.need_repair.Money"
}

**Additional Topics:** Equipment and Consumables, Vehicles

### gui.impl.lobby.tank_setup.dialogs.need_repair.Money.toNonNegative

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.tank_setup.dialogs.need_repair.Money"
}

**Additional Topics:** Equipment and Consumables, Vehicles

### gui.impl.lobby.tank_setup.dialogs.need_repair.Money.toSignDict

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.tank_setup.dialogs.need_repair.Money"
}

**Additional Topics:** Equipment and Consumables, Vehicles

### gui.impl.lobby.tank_setup.dialogs.need_repair.NeedRepair

- Type: class
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "attribute_count": 24, 
  "attribute_names": [
    "_NeedRepair__calculateRepairPercentage", 
    "_NeedRepair__getPrice", 
    "_NeedRepair__repairClazz", 
    "_NeedRepair__vehicle", 
    "_abc_cache", 
    "_abc_negative_cache", 
    "_abc_negative_cache_version", 
    "_abc_registry", 
    "_buyContent", 
    "_exchangeComplete", 
    "_finalize", 
    "_initialize", 
    "_mainContent", 
    "_onAccept", 
    "_onCancel", 
    "_onInventoryResync", 
    "_onLoading", 
    "_stateToContent", 
    "viewModel"
  ], 
  "bases": [
    "gui.impl.lobby.dialogs.buy_and_exchange.BuyAndExchange"
  ]
}

**Additional Topics:** Equipment and Consumables, Vehicles

### gui.impl.lobby.tank_setup.dialogs.need_repair.NeedRepair._NeedRepair__calculateRepairPercentage

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.tank_setup.dialogs.need_repair.NeedRepair"
}

**Additional Topics:** Equipment and Consumables, Vehicles

### gui.impl.lobby.tank_setup.dialogs.need_repair.NeedRepair._NeedRepair__getPrice

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.tank_setup.dialogs.need_repair.NeedRepair"
}

**Additional Topics:** Equipment and Consumables, Vehicles

### gui.impl.lobby.tank_setup.dialogs.need_repair.NeedRepair._exchangeComplete

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, result)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.tank_setup.dialogs.need_repair.NeedRepair"
}

**Additional Topics:** Equipment and Consumables, Vehicles

### gui.impl.lobby.tank_setup.dialogs.need_repair.NeedRepair._finalize

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.tank_setup.dialogs.need_repair.NeedRepair"
}

**Additional Topics:** Equipment and Consumables, Vehicles

### gui.impl.lobby.tank_setup.dialogs.need_repair.NeedRepair._initialize

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, *args, **kwargs)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.tank_setup.dialogs.need_repair.NeedRepair"
}

**Additional Topics:** Equipment and Consumables, Vehicles

### gui.impl.lobby.tank_setup.dialogs.need_repair.NeedRepair._onAccept

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.tank_setup.dialogs.need_repair.NeedRepair"
}

**Additional Topics:** Equipment and Consumables, Vehicles

### gui.impl.lobby.tank_setup.dialogs.need_repair.NeedRepair._onCancel

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.tank_setup.dialogs.need_repair.NeedRepair"
}

**Additional Topics:** Equipment and Consumables, Vehicles

### gui.impl.lobby.tank_setup.dialogs.need_repair.NeedRepair._onInventoryResync

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, *args, **kwargs)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.tank_setup.dialogs.need_repair.NeedRepair"
}

**Additional Topics:** Client-Server Communication, Equipment and Consumables, Vehicles

### gui.impl.lobby.tank_setup.dialogs.need_repair.NeedRepair._onLoading

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, *args, **kwargs)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.tank_setup.dialogs.need_repair.NeedRepair"
}

**Additional Topics:** Equipment and Consumables, Vehicles

### gui.impl.lobby.tank_setup.dialogs.need_repair.NeedRepair._stateToContent

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.tank_setup.dialogs.need_repair.NeedRepair"
}

**Additional Topics:** Equipment and Consumables, Vehicles

### gui.impl.lobby.tank_setup.dialogs.need_repair.NeedRepair.viewModel

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.impl.lobby.tank_setup.dialogs.need_repair.NeedRepair"
}

### gui.impl.lobby.tank_setup.dialogs.need_repair.NeedRepairBottomContent

- Type: class
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "attribute_count": 13, 
  "attribute_names": [
    "_NeedRepairBottomContent__updateAutoRepair", 
    "_abc_cache", 
    "_abc_negative_cache", 
    "_abc_negative_cache_version", 
    "_abc_registry", 
    "_addListeners", 
    "_removeListeners", 
    "processAutoRepair", 
    "update"
  ], 
  "bases": [
    "gui.impl.lobby.tank_setup.dialogs.bottom_content.bottom_contents.PriceBottomContent"
  ]
}

**Additional Topics:** Equipment and Consumables, Vehicles

### gui.impl.lobby.tank_setup.dialogs.need_repair.NeedRepairBottomContent._NeedRepairBottomContent__updateAutoRepair

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, args)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.tank_setup.dialogs.need_repair.NeedRepairBottomContent"
}

**Additional Topics:** Equipment and Consumables, Vehicles

### gui.impl.lobby.tank_setup.dialogs.need_repair.NeedRepairBottomContent._addListeners

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.tank_setup.dialogs.need_repair.NeedRepairBottomContent"
}

**Additional Topics:** Equipment and Consumables, Events and Handlers, Vehicles

### gui.impl.lobby.tank_setup.dialogs.need_repair.NeedRepairBottomContent._removeListeners

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.tank_setup.dialogs.need_repair.NeedRepairBottomContent"
}

**Additional Topics:** Equipment and Consumables, Events and Handlers, Vehicles

### gui.impl.lobby.tank_setup.dialogs.need_repair.NeedRepairBottomContent.processAutoRepair

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (*kargs, **kwargs)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.tank_setup.dialogs.need_repair.NeedRepairBottomContent"
}

**Additional Topics:** Equipment and Consumables, Platform and System Integration, Vehicles

### gui.impl.lobby.tank_setup.dialogs.need_repair.NeedRepairBottomContent.update

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.tank_setup.dialogs.need_repair.NeedRepairBottomContent"
}

**Additional Topics:** Equipment and Consumables, Vehicles

### gui.impl.lobby.tank_setup.dialogs.need_repair.NeedRepairBottomContentType

- Type: class
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "attribute_count": 6, 
  "attribute_names": [
    "NOT_NEED_REPAIR", 
    "_initialize"
  ], 
  "bases": [
    "gui.impl.gen.view_models.views.lobby.common.buy_and_exchange_bottom_content_type.BuyAndExchangeBottomContentType"
  ]
}

**Additional Topics:** Equipment and Consumables, Vehicles

### gui.impl.lobby.tank_setup.dialogs.need_repair.NeedRepairBottomContentType._initialize

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.tank_setup.dialogs.need_repair.NeedRepairBottomContentType"
}

**Additional Topics:** Equipment and Consumables, Vehicles

### gui.impl.lobby.tank_setup.dialogs.need_repair.NeedRepairModel

- Type: class
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "attribute_count": 9, 
  "attribute_names": [
    "_initialize", 
    "dealPanel", 
    "getDealPanelType", 
    "getNeedRepairContentType", 
    "needRepairContent"
  ], 
  "bases": [
    "gui.impl.gen.view_models.views.lobby.common.dialog_with_exchange.DialogWithExchange"
  ]
}

**Additional Topics:** Battle Modes and Scenarios, Equipment and Consumables, Vehicles

### gui.impl.lobby.tank_setup.dialogs.need_repair.NeedRepairModel._initialize

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.tank_setup.dialogs.need_repair.NeedRepairModel"
}

**Additional Topics:** Battle Modes and Scenarios, Equipment and Consumables, Vehicles

### gui.impl.lobby.tank_setup.dialogs.need_repair.NeedRepairModel.dealPanel

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.impl.lobby.tank_setup.dialogs.need_repair.NeedRepairModel"
}

### gui.impl.lobby.tank_setup.dialogs.need_repair.NeedRepairModel.getDealPanelType

- Type: method
- Evidence Levels: CONFIRMED
- Signature: ()

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.tank_setup.dialogs.need_repair.NeedRepairModel"
}

### gui.impl.lobby.tank_setup.dialogs.need_repair.NeedRepairModel.getNeedRepairContentType

- Type: method
- Evidence Levels: CONFIRMED
- Signature: ()

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.tank_setup.dialogs.need_repair.NeedRepairModel"
}

**Additional Topics:** Battle Modes and Scenarios, Equipment and Consumables, Vehicles

### gui.impl.lobby.tank_setup.dialogs.need_repair.NeedRepairModel.needRepairContent

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.impl.lobby.tank_setup.dialogs.need_repair.NeedRepairModel"
}

**Additional Topics:** Battle Modes and Scenarios, Equipment and Consumables, Vehicles

### gui.impl.lobby.tank_setup.dialogs.need_repair.R

- Type: function
- Evidence Levels: CONFIRMED

**Documentation:**

Accessor for a node in the WULF resource tree (the 'R' object).
Attribute access (R.images.foo) walks the tree; each attribute returns
another ResAccessor for the child node. Mirrors the Gameface-side DynAccessor.

**Attributes and Metadata (JSON):**

{
  "callable": true
}

**Additional Topics:** XML and Game Configuration, Equipment and Consumables, Resources and Configuration, Vehicles

### gui.impl.lobby.tank_setup.dialogs.need_repair.ViewSettings

- Type: class
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "attribute_count": 18, 
  "attribute_names": [
    "_ViewSettings__proxy", 
    "_abc_cache", 
    "_abc_negative_cache", 
    "_abc_negative_cache_version", 
    "_abc_registry", 
    "args", 
    "clear", 
    "flags", 
    "kwargs", 
    "layoutID", 
    "model", 
    "proxy", 
    "sharedLayoutID"
  ], 
  "bases": [
    "py2to3.patched_typing.Generic"
  ]
}

### gui.impl.lobby.tank_setup.dialogs.need_repair.ViewSettings.clear

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.tank_setup.dialogs.need_repair.ViewSettings"
}

### gui.impl.lobby.tank_setup.dialogs.need_repair.ViewSettings.flags

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": true, 
  "owner_class": "gui.impl.lobby.tank_setup.dialogs.need_repair.ViewSettings"
}

### gui.impl.lobby.tank_setup.dialogs.need_repair.ViewSettings.layoutID

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": true, 
  "owner_class": "gui.impl.lobby.tank_setup.dialogs.need_repair.ViewSettings"
}

### gui.impl.lobby.tank_setup.dialogs.need_repair.ViewSettings.model

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": true, 
  "owner_class": "gui.impl.lobby.tank_setup.dialogs.need_repair.ViewSettings"
}

### gui.impl.lobby.tank_setup.dialogs.need_repair.ViewSettings.proxy

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.impl.lobby.tank_setup.dialogs.need_repair.ViewSettings"
}

### gui.impl.lobby.tank_setup.dialogs.need_repair.ViewSettings.sharedLayoutID

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": true, 
  "owner_class": "gui.impl.lobby.tank_setup.dialogs.need_repair.ViewSettings"
}

## Relationships

- gui.impl.lobby.tank_setup.dialogs.need_repair.NeedRepair - **INHERITS** -> gui.impl.lobby.dialogs.buy_and_exchange.BuyAndExchange (Runtime class __bases__)
- gui.impl.lobby.tank_setup.dialogs.need_repair.NeedRepair - **DECLARES_METHOD** -> gui.impl.lobby.tank_setup.dialogs.need_repair.NeedRepair._stateToContent (Runtime class dictionary)
- gui.impl.lobby.tank_setup.dialogs.need_repair.NeedRepair - **DECLARES_METHOD** -> gui.impl.lobby.tank_setup.dialogs.need_repair.NeedRepair._finalize (Runtime class dictionary)
- gui.impl.lobby.tank_setup.dialogs.need_repair.NeedRepair - **DECLARES_METHOD** -> gui.impl.lobby.tank_setup.dialogs.need_repair.NeedRepair._onLoading (Runtime class dictionary)
- gui.impl.lobby.tank_setup.dialogs.need_repair.NeedRepair - **DECLARES_METHOD** -> gui.impl.lobby.tank_setup.dialogs.need_repair.NeedRepair._NeedRepair__getPrice (Runtime class dictionary)
- gui.impl.lobby.tank_setup.dialogs.need_repair.NeedRepair - **DECLARES_METHOD** -> gui.impl.lobby.tank_setup.dialogs.need_repair.NeedRepair._onAccept (Runtime class dictionary)
- gui.impl.lobby.tank_setup.dialogs.need_repair.NeedRepair - **DECLARES_METHOD** -> gui.impl.lobby.tank_setup.dialogs.need_repair.NeedRepair._initialize (Runtime class dictionary)
- gui.impl.lobby.tank_setup.dialogs.need_repair.NeedRepair - **DECLARES_METHOD** -> gui.impl.lobby.tank_setup.dialogs.need_repair.NeedRepair._NeedRepair__calculateRepairPercentage (Runtime class dictionary)
- gui.impl.lobby.tank_setup.dialogs.need_repair.NeedRepair - **DECLARES_PROPERTY** -> gui.impl.lobby.tank_setup.dialogs.need_repair.NeedRepair.viewModel (Runtime property descriptor)
- gui.impl.lobby.tank_setup.dialogs.need_repair.NeedRepair - **DECLARES_METHOD** -> gui.impl.lobby.tank_setup.dialogs.need_repair.NeedRepair._exchangeComplete (Runtime class dictionary)
- gui.impl.lobby.tank_setup.dialogs.need_repair.NeedRepair - **DECLARES_METHOD** -> gui.impl.lobby.tank_setup.dialogs.need_repair.NeedRepair._onInventoryResync (Runtime class dictionary)
- gui.impl.lobby.tank_setup.dialogs.need_repair.NeedRepair - **DECLARES_METHOD** -> gui.impl.lobby.tank_setup.dialogs.need_repair.NeedRepair._onCancel (Runtime class dictionary)
- gui.impl.lobby.tank_setup.dialogs.need_repair.NeedRepairBottomContentType - **INHERITS** -> gui.impl.gen.view_models.views.lobby.common.buy_and_exchange_bottom_content_type.BuyAndExchangeBottomContentType (Runtime class __bases__)
- gui.impl.lobby.tank_setup.dialogs.need_repair.NeedRepairBottomContentType - **DECLARES_METHOD** -> gui.impl.lobby.tank_setup.dialogs.need_repair.NeedRepairBottomContentType._initialize (Runtime class dictionary)
- gui.impl.lobby.tank_setup.dialogs.need_repair.Money - **INHERITS** -> __builtin__.object (Runtime class __bases__)
- gui.impl.lobby.tank_setup.dialogs.need_repair.Money - **DECLARES_PROPERTY** -> gui.impl.lobby.tank_setup.dialogs.need_repair.Money.gold (Runtime property descriptor)
- gui.impl.lobby.tank_setup.dialogs.need_repair.Money - **DECLARES_METHOD** -> gui.impl.lobby.tank_setup.dialogs.need_repair.Money.getShortage (Runtime class dictionary)
- gui.impl.lobby.tank_setup.dialogs.need_repair.Money - **DECLARES_METHOD** -> gui.impl.lobby.tank_setup.dialogs.need_repair.Money.replace (Runtime class dictionary)
- gui.impl.lobby.tank_setup.dialogs.need_repair.Money - **DECLARES_METHOD** -> gui.impl.lobby.tank_setup.dialogs.need_repair.Money._setValue (Runtime class dictionary)
- gui.impl.lobby.tank_setup.dialogs.need_repair.Money - **DECLARES_METHOD** -> gui.impl.lobby.tank_setup.dialogs.need_repair.Money.apply (Runtime class dictionary)
- gui.impl.lobby.tank_setup.dialogs.need_repair.Money - **DECLARES_PROPERTY** -> gui.impl.lobby.tank_setup.dialogs.need_repair.Money.eventCoin (Runtime property descriptor)
- gui.impl.lobby.tank_setup.dialogs.need_repair.Money - **DECLARES_PROPERTY** -> gui.impl.lobby.tank_setup.dialogs.need_repair.Money.equipCoin (Runtime property descriptor)
- gui.impl.lobby.tank_setup.dialogs.need_repair.Money - **DECLARES_METHOD** -> gui.impl.lobby.tank_setup.dialogs.need_repair.Money.iterallitems (Runtime class dictionary)
- gui.impl.lobby.tank_setup.dialogs.need_repair.Money - **DECLARES_METHOD** -> gui.impl.lobby.tank_setup.dialogs.need_repair.Money.getNegative (Runtime class dictionary)
- gui.impl.lobby.tank_setup.dialogs.need_repair.Money - **DECLARES_METHOD** -> gui.impl.lobby.tank_setup.dialogs.need_repair.Money.toMoneyTuple (Runtime class dictionary)
- gui.impl.lobby.tank_setup.dialogs.need_repair.Money - **DECLARES_METHOD** -> gui.impl.lobby.tank_setup.dialogs.need_repair.Money.hasMoney (Runtime class dictionary)
- gui.impl.lobby.tank_setup.dialogs.need_repair.Money - **DECLARES_METHOD** -> gui.impl.lobby.tank_setup.dialogs.need_repair.Money.get (Runtime class dictionary)
- gui.impl.lobby.tank_setup.dialogs.need_repair.Money - **DECLARES_PROPERTY** -> gui.impl.lobby.tank_setup.dialogs.need_repair.Money.bpcoin (Runtime property descriptor)
- gui.impl.lobby.tank_setup.dialogs.need_repair.Money - **DECLARES_METHOD** -> gui.impl.lobby.tank_setup.dialogs.need_repair.Money.replaceAll (Runtime class dictionary)
- gui.impl.lobby.tank_setup.dialogs.need_repair.Money - **DECLARES_METHOD** -> gui.impl.lobby.tank_setup.dialogs.need_repair.Money.iteritems (Runtime class dictionary)
- gui.impl.lobby.tank_setup.dialogs.need_repair.Money - **DECLARES_METHOD** -> gui.impl.lobby.tank_setup.dialogs.need_repair.Money.copy (Runtime class dictionary)
- gui.impl.lobby.tank_setup.dialogs.need_repair.Money - **DECLARES_PROPERTY** -> gui.impl.lobby.tank_setup.dialogs.need_repair.Money.crystal (Runtime property descriptor)
- gui.impl.lobby.tank_setup.dialogs.need_repair.Money - **DECLARES_METHOD** -> gui.impl.lobby.tank_setup.dialogs.need_repair.Money._Money__getCurrenciesIterator (Runtime class dictionary)
- gui.impl.lobby.tank_setup.dialogs.need_repair.Money - **DECLARES_METHOD** -> gui.impl.lobby.tank_setup.dialogs.need_repair.Money.getPositive (Runtime class dictionary)
- gui.impl.lobby.tank_setup.dialogs.need_repair.Money - **DECLARES_METHOD** -> gui.impl.lobby.tank_setup.dialogs.need_repair.Money.toAbs (Runtime class dictionary)
- gui.impl.lobby.tank_setup.dialogs.need_repair.Money - **DECLARES_METHOD** -> gui.impl.lobby.tank_setup.dialogs.need_repair.Money.getCurrency (Runtime class dictionary)
- gui.impl.lobby.tank_setup.dialogs.need_repair.Money - **DECLARES_METHOD** -> gui.impl.lobby.tank_setup.dialogs.need_repair.Money.isDefined (Runtime class dictionary)
- gui.impl.lobby.tank_setup.dialogs.need_repair.Money - **DECLARES_METHOD** -> gui.impl.lobby.tank_setup.dialogs.need_repair.Money.makeFromMoneyTuple (Runtime class dictionary)
- gui.impl.lobby.tank_setup.dialogs.need_repair.Money - **DECLARES_METHOD** -> gui.impl.lobby.tank_setup.dialogs.need_repair.Money.makeMoney (Runtime class dictionary)
- gui.impl.lobby.tank_setup.dialogs.need_repair.Money - **DECLARES_METHOD** -> gui.impl.lobby.tank_setup.dialogs.need_repair.Money.isCompound (Runtime class dictionary)
- gui.impl.lobby.tank_setup.dialogs.need_repair.Money - **DECLARES_METHOD** -> gui.impl.lobby.tank_setup.dialogs.need_repair.Money.extractMoneyDict (Runtime class dictionary)
- gui.impl.lobby.tank_setup.dialogs.need_repair.Money - **DECLARES_METHOD** -> gui.impl.lobby.tank_setup.dialogs.need_repair.Money._Money__convert (Runtime class dictionary)
- gui.impl.lobby.tank_setup.dialogs.need_repair.Money - **DECLARES_METHOD** -> gui.impl.lobby.tank_setup.dialogs.need_repair.Money.isSet (Runtime class dictionary)
- gui.impl.lobby.tank_setup.dialogs.need_repair.Money - **DECLARES_PROPERTY** -> gui.impl.lobby.tank_setup.dialogs.need_repair.Money.currencies (Runtime property descriptor)
- gui.impl.lobby.tank_setup.dialogs.need_repair.Money - **DECLARES_METHOD** -> gui.impl.lobby.tank_setup.dialogs.need_repair.Money.exchange (Runtime class dictionary)
- gui.impl.lobby.tank_setup.dialogs.need_repair.Money - **DECLARES_METHOD** -> gui.impl.lobby.tank_setup.dialogs.need_repair.Money.makeFrom (Runtime class dictionary)
- gui.impl.lobby.tank_setup.dialogs.need_repair.Money - **DECLARES_METHOD** -> gui.impl.lobby.tank_setup.dialogs.need_repair.Money.isCurrencyDefined (Runtime class dictionary)
- gui.impl.lobby.tank_setup.dialogs.need_repair.Money - **DECLARES_METHOD** -> gui.impl.lobby.tank_setup.dialogs.need_repair.Money._copy (Runtime class dictionary)
- gui.impl.lobby.tank_setup.dialogs.need_repair.Money - **DECLARES_METHOD** -> gui.impl.lobby.tank_setup.dialogs.need_repair.Money.toNonNegative (Runtime class dictionary)
- gui.impl.lobby.tank_setup.dialogs.need_repair.Money - **DECLARES_METHOD** -> gui.impl.lobby.tank_setup.dialogs.need_repair.Money.toDictsList (Runtime class dictionary)
- gui.impl.lobby.tank_setup.dialogs.need_repair.Money - **DECLARES_METHOD** -> gui.impl.lobby.tank_setup.dialogs.need_repair.Money.toSignDict (Runtime class dictionary)
- gui.impl.lobby.tank_setup.dialogs.need_repair.Money - **DECLARES_METHOD** -> gui.impl.lobby.tank_setup.dialogs.need_repair.Money.getSetCurrencies (Runtime class dictionary)
- gui.impl.lobby.tank_setup.dialogs.need_repair.Money - **DECLARES_PROPERTY** -> gui.impl.lobby.tank_setup.dialogs.need_repair.Money.credits (Runtime property descriptor)
- gui.impl.lobby.tank_setup.dialogs.need_repair.Money - **DECLARES_METHOD** -> gui.impl.lobby.tank_setup.dialogs.need_repair.Money.items (Runtime class dictionary)
- gui.impl.lobby.tank_setup.dialogs.need_repair.Money - **DECLARES_METHOD** -> gui.impl.lobby.tank_setup.dialogs.need_repair.Money.toDict (Runtime class dictionary)
- gui.impl.lobby.tank_setup.dialogs.need_repair.Money - **DECLARES_METHOD** -> gui.impl.lobby.tank_setup.dialogs.need_repair.Money.getSignValue (Runtime class dictionary)
- gui.impl.lobby.tank_setup.dialogs.need_repair.BuyAndExchangeStateEnum - **INHERITS** -> enum.Enum (Runtime class __bases__)
- gui.impl.lobby.tank_setup.dialogs.need_repair.BuyAndExchangeStateEnum - **DECLARES_METHOD** -> gui.impl.lobby.tank_setup.dialogs.need_repair.BuyAndExchangeStateEnum._member_type_ (Runtime class dictionary)
- gui.impl.lobby.tank_setup.dialogs.need_repair.NeedRepairBottomContent - **INHERITS** -> gui.impl.lobby.tank_setup.dialogs.bottom_content.bottom_contents.PriceBottomContent (Runtime class __bases__)
- gui.impl.lobby.tank_setup.dialogs.need_repair.NeedRepairBottomContent - **DECLARES_METHOD** -> gui.impl.lobby.tank_setup.dialogs.need_repair.NeedRepairBottomContent._removeListeners (Runtime class dictionary)
- gui.impl.lobby.tank_setup.dialogs.need_repair.NeedRepairBottomContent - **DECLARES_METHOD** -> gui.impl.lobby.tank_setup.dialogs.need_repair.NeedRepairBottomContent.update (Runtime class dictionary)
- gui.impl.lobby.tank_setup.dialogs.need_repair.NeedRepairBottomContent - **DECLARES_METHOD** -> gui.impl.lobby.tank_setup.dialogs.need_repair.NeedRepairBottomContent.processAutoRepair (Runtime class dictionary)
- gui.impl.lobby.tank_setup.dialogs.need_repair.NeedRepairBottomContent - **DECLARES_METHOD** -> gui.impl.lobby.tank_setup.dialogs.need_repair.NeedRepairBottomContent._NeedRepairBottomContent__updateAutoRepair (Runtime class dictionary)
- gui.impl.lobby.tank_setup.dialogs.need_repair.NeedRepairBottomContent - **DECLARES_METHOD** -> gui.impl.lobby.tank_setup.dialogs.need_repair.NeedRepairBottomContent._addListeners (Runtime class dictionary)
- gui.impl.lobby.tank_setup.dialogs.need_repair.NeedRepairModel - **INHERITS** -> gui.impl.gen.view_models.views.lobby.common.dialog_with_exchange.DialogWithExchange (Runtime class __bases__)
- gui.impl.lobby.tank_setup.dialogs.need_repair.NeedRepairModel - **DECLARES_METHOD** -> gui.impl.lobby.tank_setup.dialogs.need_repair.NeedRepairModel.getDealPanelType (Runtime class dictionary)
- gui.impl.lobby.tank_setup.dialogs.need_repair.NeedRepairModel - **DECLARES_PROPERTY** -> gui.impl.lobby.tank_setup.dialogs.need_repair.NeedRepairModel.needRepairContent (Runtime property descriptor)
- gui.impl.lobby.tank_setup.dialogs.need_repair.NeedRepairModel - **DECLARES_METHOD** -> gui.impl.lobby.tank_setup.dialogs.need_repair.NeedRepairModel._initialize (Runtime class dictionary)
- gui.impl.lobby.tank_setup.dialogs.need_repair.NeedRepairModel - **DECLARES_METHOD** -> gui.impl.lobby.tank_setup.dialogs.need_repair.NeedRepairModel.getNeedRepairContentType (Runtime class dictionary)
- gui.impl.lobby.tank_setup.dialogs.need_repair.NeedRepairModel - **DECLARES_PROPERTY** -> gui.impl.lobby.tank_setup.dialogs.need_repair.NeedRepairModel.dealPanel (Runtime property descriptor)
- gui.impl.lobby.tank_setup.dialogs.need_repair.BuyAndExchange - **INHERITS** -> gui.impl.lobby.dialogs.full_screen_dialog_view.FullScreenDialogView (Runtime class __bases__)
- gui.impl.lobby.tank_setup.dialogs.need_repair.BuyAndExchange - **INHERITS** -> py2to3.patched_typing.Generic (Runtime class __bases__)
- gui.impl.lobby.tank_setup.dialogs.need_repair.BuyAndExchange - **DECLARES_METHOD** -> gui.impl.lobby.tank_setup.dialogs.need_repair.BuyAndExchange._finalize (Runtime class dictionary)
- gui.impl.lobby.tank_setup.dialogs.need_repair.BuyAndExchange - **DECLARES_METHOD** -> gui.impl.lobby.tank_setup.dialogs.need_repair.BuyAndExchange.stateChanged (Runtime class dictionary)
- gui.impl.lobby.tank_setup.dialogs.need_repair.BuyAndExchange - **DECLARES_METHOD** -> gui.impl.lobby.tank_setup.dialogs.need_repair.BuyAndExchange._buyAccept (Runtime class dictionary)
- gui.impl.lobby.tank_setup.dialogs.need_repair.BuyAndExchange - **DECLARES_METHOD** -> gui.impl.lobby.tank_setup.dialogs.need_repair.BuyAndExchange._BuyAndExchange__getExchangePanelState (Runtime class dictionary)
- gui.impl.lobby.tank_setup.dialogs.need_repair.BuyAndExchange - **DECLARES_METHOD** -> gui.impl.lobby.tank_setup.dialogs.need_repair.BuyAndExchange._needItemsForExchange (Runtime class dictionary)
- gui.impl.lobby.tank_setup.dialogs.need_repair.BuyAndExchange - **DECLARES_METHOD** -> gui.impl.lobby.tank_setup.dialogs.need_repair.BuyAndExchange._buyNotRequiredAccept (Runtime class dictionary)
- gui.impl.lobby.tank_setup.dialogs.need_repair.BuyAndExchange - **DECLARES_METHOD** -> gui.impl.lobby.tank_setup.dialogs.need_repair.BuyAndExchange._stateToContent (Runtime class dictionary)
- gui.impl.lobby.tank_setup.dialogs.need_repair.BuyAndExchange - **DECLARES_METHOD** -> gui.impl.lobby.tank_setup.dialogs.need_repair.BuyAndExchange._exchangeComplete (Runtime class dictionary)
- gui.impl.lobby.tank_setup.dialogs.need_repair.BuyAndExchange - **DECLARES_METHOD** -> gui.impl.lobby.tank_setup.dialogs.need_repair.BuyAndExchange._onInventoryResync (Runtime class dictionary)
- gui.impl.lobby.tank_setup.dialogs.need_repair.BuyAndExchange - **DECLARES_METHOD** -> gui.impl.lobby.tank_setup.dialogs.need_repair.BuyAndExchange._needExchange (Runtime class dictionary)
- gui.impl.lobby.tank_setup.dialogs.need_repair.BuyAndExchange - **DECLARES_METHOD** -> gui.impl.lobby.tank_setup.dialogs.need_repair.BuyAndExchange._createExchangeContent (Runtime class dictionary)
- gui.impl.lobby.tank_setup.dialogs.need_repair.BuyAndExchange - **DECLARES_METHOD** -> gui.impl.lobby.tank_setup.dialogs.need_repair.BuyAndExchange._skipNeedExchangeState (Runtime class dictionary)
- gui.impl.lobby.tank_setup.dialogs.need_repair.BuyAndExchange - **DECLARES_METHOD** -> gui.impl.lobby.tank_setup.dialogs.need_repair.BuyAndExchange._getStartStateByStats (Runtime class dictionary)
- gui.impl.lobby.tank_setup.dialogs.need_repair.BuyAndExchange - **DECLARES_METHOD** -> gui.impl.lobby.tank_setup.dialogs.need_repair.BuyAndExchange._onLoading (Runtime class dictionary)
- gui.impl.lobby.tank_setup.dialogs.need_repair.BuyAndExchange - **DECLARES_METHOD** -> gui.impl.lobby.tank_setup.dialogs.need_repair.BuyAndExchange._initialize (Runtime class dictionary)
- gui.impl.lobby.tank_setup.dialogs.need_repair.BuyAndExchange - **DECLARES_METHOD** -> gui.impl.lobby.tank_setup.dialogs.need_repair.BuyAndExchange._BuyAndExchange__setLacksMoney (Runtime class dictionary)
- gui.impl.lobby.tank_setup.dialogs.need_repair.BuyAndExchange - **DECLARES_METHOD** -> gui.impl.lobby.tank_setup.dialogs.need_repair.BuyAndExchange.createToolTipContent (Runtime class dictionary)
- gui.impl.lobby.tank_setup.dialogs.need_repair.BuyAndExchange - **DECLARES_METHOD** -> gui.impl.lobby.tank_setup.dialogs.need_repair.BuyAndExchange._transitToExchange (Runtime class dictionary)
- gui.impl.lobby.tank_setup.dialogs.need_repair.BuyAndExchange - **DECLARES_METHOD** -> gui.impl.lobby.tank_setup.dialogs.need_repair.BuyAndExchange._getCurrentDialogState (Runtime class dictionary)
- gui.impl.lobby.tank_setup.dialogs.need_repair.BuyAndExchange - **DECLARES_METHOD** -> gui.impl.lobby.tank_setup.dialogs.need_repair.BuyAndExchange._onAcceptClicked (Runtime class dictionary)
- gui.impl.lobby.tank_setup.dialogs.need_repair.BuyAndExchange - **DECLARES_METHOD** -> gui.impl.lobby.tank_setup.dialogs.need_repair.BuyAndExchange._BuyAndExchange__exchange (Runtime class dictionary)
- gui.impl.lobby.tank_setup.dialogs.need_repair.BuyAndExchange - **DECLARES_METHOD** -> gui.impl.lobby.tank_setup.dialogs.need_repair.BuyAndExchange._BuyAndExchange__acceptShouldDisabled (Runtime class dictionary)
- gui.impl.lobby.tank_setup.dialogs.need_repair.BuyAndExchange - **DECLARES_METHOD** -> gui.impl.lobby.tank_setup.dialogs.need_repair.BuyAndExchange._updatePrice (Runtime class dictionary)
- gui.impl.lobby.tank_setup.dialogs.need_repair.ExchangeContentResult - **INHERITS** -> enum.Enum (Runtime class __bases__)
- gui.impl.lobby.tank_setup.dialogs.need_repair.ExchangeContentResult - **DECLARES_METHOD** -> gui.impl.lobby.tank_setup.dialogs.need_repair.ExchangeContentResult._member_type_ (Runtime class dictionary)
- gui.impl.lobby.tank_setup.dialogs.need_repair - **IMPORTS** -> typing (Runtime module namespace reference)
- gui.impl.lobby.tank_setup.dialogs.need_repair.ViewSettings - **INHERITS** -> py2to3.patched_typing.Generic (Runtime class __bases__)
- gui.impl.lobby.tank_setup.dialogs.need_repair.ViewSettings - **DECLARES_PROPERTY** -> gui.impl.lobby.tank_setup.dialogs.need_repair.ViewSettings.sharedLayoutID (Runtime property descriptor)
- gui.impl.lobby.tank_setup.dialogs.need_repair.ViewSettings - **DECLARES_PROPERTY** -> gui.impl.lobby.tank_setup.dialogs.need_repair.ViewSettings.layoutID (Runtime property descriptor)
- gui.impl.lobby.tank_setup.dialogs.need_repair.ViewSettings - **DECLARES_METHOD** -> gui.impl.lobby.tank_setup.dialogs.need_repair.ViewSettings.clear (Runtime class dictionary)
- gui.impl.lobby.tank_setup.dialogs.need_repair.ViewSettings - **DECLARES_PROPERTY** -> gui.impl.lobby.tank_setup.dialogs.need_repair.ViewSettings.flags (Runtime property descriptor)
- gui.impl.lobby.tank_setup.dialogs.need_repair.ViewSettings - **DECLARES_PROPERTY** -> gui.impl.lobby.tank_setup.dialogs.need_repair.ViewSettings.proxy (Runtime property descriptor)
- gui.impl.lobby.tank_setup.dialogs.need_repair.ViewSettings - **DECLARES_PROPERTY** -> gui.impl.lobby.tank_setup.dialogs.need_repair.ViewSettings.model (Runtime property descriptor)