# last_stand.gui.shared.gui_items.items_actions.actions

- **Source:** REPL
- **Source Status:** CONFIRMED
- **Topic:** Equipment and Consumables
- **Identifier:** REPL://module/last_stand.gui.shared.gui_items.items_actions.actions
- **Objects:** 78
- **Updated:** 2026-12-02 11:21:35

## Objects

### last_stand.gui.shared.gui_items.items_actions.actions

- Type: module
- Evidence Levels: CONFIRMED

**Representation:**

last_stand/scripts/client/last_stand/gui/shared/gui_items/items_actions/actions.pyc

**Attributes and Metadata (JSON):**

{
  "attribute_count": 30, 
  "attribute_names": [
    "BigWorld", 
    "BuyAndExchangeStateEnum", 
    "BuyAndInstallConsumables", 
    "BuyAndInstallConsumablesProcessor", 
    "ITEM_PRICE_ZERO", 
    "ItemBuyProcessorMessage", 
    "LSBuyAndInstallConsumables", 
    "LSBuyAndInstallConsumablesProcessor", 
    "LSConsumablesInstallValidator", 
    "LSItemBuyProcessorMessage", 
    "Money", 
    "R", 
    "ZERO_MONEY", 
    "_needExchangeForBuy", 
    "absolute_import", 
    "adisp_async", 
    "backport", 
    "decorators", 
    "future_async", 
    "getConsumablesPrice", 
    "getLSConsumables", 
    "makeSuccess", 
    "proc_plugs", 
    "showTankSetupConfirmDialog"
  ]
}

**Additional Topics:** User Interface

### last_stand.gui.shared.gui_items.items_actions.actions.BuyAndExchangeStateEnum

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

**Additional Topics:** User Interface

### last_stand.gui.shared.gui_items.items_actions.actions.BuyAndExchangeStateEnum._member_type_

- Type: method
- Evidence Levels: CONFIRMED

**Documentation:**

The most base type

**Attributes and Metadata (JSON):**

{
  "owner_class": "last_stand.gui.shared.gui_items.items_actions.actions.BuyAndExchangeStateEnum"
}

**Additional Topics:** User Interface

### last_stand.gui.shared.gui_items.items_actions.actions.BuyAndInstallConsumables

- Type: class
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "attribute_count": 5, 
  "attribute_names": [
    "_action"
  ], 
  "bases": [
    "gui.shared.gui_items.items_actions.actions.AmmunitionBuyAndInstall"
  ]
}

**Additional Topics:** User Interface

### last_stand.gui.shared.gui_items.items_actions.actions.BuyAndInstallConsumables._action

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (*args, **kwargs)

**Attributes and Metadata (JSON):**

{
  "owner_class": "last_stand.gui.shared.gui_items.items_actions.actions.BuyAndInstallConsumables"
}

**Additional Topics:** User Interface

### last_stand.gui.shared.gui_items.items_actions.actions.BuyAndInstallConsumablesProcessor

- Type: class
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "attribute_count": 8, 
  "attribute_names": [
    "_BuyAndInstallConsumablesProcessor__getLayoutRaw", 
    "_errorHandler", 
    "_request", 
    "_setupPlugins", 
    "_successHandler"
  ], 
  "bases": [
    "gui.shared.gui_items.processors.Processor"
  ]
}

**Additional Topics:** User Interface, Platform and System Integration

### last_stand.gui.shared.gui_items.items_actions.actions.BuyAndInstallConsumablesProcessor._BuyAndInstallConsumablesProcessor__getLayoutRaw

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "last_stand.gui.shared.gui_items.items_actions.actions.BuyAndInstallConsumablesProcessor"
}

**Additional Topics:** User Interface, Platform and System Integration

### last_stand.gui.shared.gui_items.items_actions.actions.BuyAndInstallConsumablesProcessor._errorHandler

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "last_stand.gui.shared.gui_items.items_actions.actions.BuyAndInstallConsumablesProcessor"
}

**Additional Topics:** Events and Handlers, User Interface, Platform and System Integration

### last_stand.gui.shared.gui_items.items_actions.actions.BuyAndInstallConsumablesProcessor._request

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, callback)

**Attributes and Metadata (JSON):**

{
  "owner_class": "last_stand.gui.shared.gui_items.items_actions.actions.BuyAndInstallConsumablesProcessor"
}

**Additional Topics:** Client-Server Communication, User Interface, Missions and Objectives, Platform and System Integration

### last_stand.gui.shared.gui_items.items_actions.actions.BuyAndInstallConsumablesProcessor._setupPlugins

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "last_stand.gui.shared.gui_items.items_actions.actions.BuyAndInstallConsumablesProcessor"
}

**Additional Topics:** User Interface, Platform and System Integration

### last_stand.gui.shared.gui_items.items_actions.actions.BuyAndInstallConsumablesProcessor._successHandler

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "last_stand.gui.shared.gui_items.items_actions.actions.BuyAndInstallConsumablesProcessor"
}

**Additional Topics:** Events and Handlers, User Interface, Platform and System Integration

### last_stand.gui.shared.gui_items.items_actions.actions.ItemBuyProcessorMessage

- Type: class
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "attribute_count": 9, 
  "attribute_names": [
    "_ItemBuyProcessorMessage__getPrice", 
    "_getMsgCtx", 
    "_getOperation", 
    "_getSuccessMsgType"
  ], 
  "bases": [
    "gui.shared.gui_items.processors.messages.items_processor_messages._ItemProcessorMessage"
  ]
}

**Additional Topics:** User Interface, Platform and System Integration

### last_stand.gui.shared.gui_items.items_actions.actions.ItemBuyProcessorMessage._ItemBuyProcessorMessage__getPrice

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "last_stand.gui.shared.gui_items.items_actions.actions.ItemBuyProcessorMessage"
}

**Additional Topics:** User Interface, Platform and System Integration

### last_stand.gui.shared.gui_items.items_actions.actions.ItemBuyProcessorMessage._getMsgCtx

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "last_stand.gui.shared.gui_items.items_actions.actions.ItemBuyProcessorMessage"
}

**Additional Topics:** User Interface, Platform and System Integration

### last_stand.gui.shared.gui_items.items_actions.actions.ItemBuyProcessorMessage._getOperation

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "last_stand.gui.shared.gui_items.items_actions.actions.ItemBuyProcessorMessage"
}

**Additional Topics:** User Interface, Missions and Objectives, Platform and System Integration

### last_stand.gui.shared.gui_items.items_actions.actions.ItemBuyProcessorMessage._getSuccessMsgType

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "last_stand.gui.shared.gui_items.items_actions.actions.ItemBuyProcessorMessage"
}

**Additional Topics:** User Interface, Platform and System Integration

### last_stand.gui.shared.gui_items.items_actions.actions.LSBuyAndInstallConsumables

- Type: class
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "attribute_count": 7, 
  "attribute_names": [
    "_LSBuyAndInstallConsumables__confirmOnlyExchange", 
    "_action", 
    "_confirm"
  ], 
  "bases": [
    "gui.shared.gui_items.items_actions.actions.BuyAndInstallConsumables"
  ]
}

**Additional Topics:** User Interface

### last_stand.gui.shared.gui_items.items_actions.actions.LSBuyAndInstallConsumables._action

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (*args, **kwargs)

**Attributes and Metadata (JSON):**

{
  "owner_class": "last_stand.gui.shared.gui_items.items_actions.actions.LSBuyAndInstallConsumables"
}

**Additional Topics:** User Interface

### last_stand.gui.shared.gui_items.items_actions.actions.LSBuyAndInstallConsumables._confirm

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (*args, **kwargs)

**Attributes and Metadata (JSON):**

{
  "owner_class": "last_stand.gui.shared.gui_items.items_actions.actions.LSBuyAndInstallConsumables"
}

**Additional Topics:** User Interface

### last_stand.gui.shared.gui_items.items_actions.actions.LSBuyAndInstallConsumablesProcessor

- Type: class
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "attribute_count": 6, 
  "attribute_names": [
    "_LSBuyAndInstallConsumablesProcessor__getLayoutRaw", 
    "_request", 
    "_setupPlugins", 
    "_successHandler"
  ], 
  "bases": [
    "gui.shared.gui_items.processors.vehicle.BuyAndInstallConsumablesProcessor"
  ]
}

**Additional Topics:** User Interface, Platform and System Integration

### last_stand.gui.shared.gui_items.items_actions.actions.LSBuyAndInstallConsumablesProcessor._LSBuyAndInstallConsumablesProcessor__getLayoutRaw

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "last_stand.gui.shared.gui_items.items_actions.actions.LSBuyAndInstallConsumablesProcessor"
}

**Additional Topics:** User Interface, Platform and System Integration

### last_stand.gui.shared.gui_items.items_actions.actions.LSBuyAndInstallConsumablesProcessor._request

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, callback)

**Attributes and Metadata (JSON):**

{
  "owner_class": "last_stand.gui.shared.gui_items.items_actions.actions.LSBuyAndInstallConsumablesProcessor"
}

**Additional Topics:** Client-Server Communication, User Interface, Missions and Objectives, Platform and System Integration

### last_stand.gui.shared.gui_items.items_actions.actions.LSBuyAndInstallConsumablesProcessor._setupPlugins

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "last_stand.gui.shared.gui_items.items_actions.actions.LSBuyAndInstallConsumablesProcessor"
}

**Additional Topics:** User Interface, Platform and System Integration

### last_stand.gui.shared.gui_items.items_actions.actions.LSBuyAndInstallConsumablesProcessor._successHandler

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "last_stand.gui.shared.gui_items.items_actions.actions.LSBuyAndInstallConsumablesProcessor"
}

**Additional Topics:** Events and Handlers, User Interface, Platform and System Integration

### last_stand.gui.shared.gui_items.items_actions.actions.LSConsumablesInstallValidator

- Type: class
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "attribute_count": 4, 
  "attribute_names": [
    "_getInstalled", 
    "_getLayout"
  ], 
  "bases": [
    "gui.shared.gui_items.processors.plugins.ConsumablesInstallValidator"
  ]
}

**Additional Topics:** User Interface

### last_stand.gui.shared.gui_items.items_actions.actions.LSConsumablesInstallValidator._getInstalled

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "last_stand.gui.shared.gui_items.items_actions.actions.LSConsumablesInstallValidator"
}

**Additional Topics:** User Interface

### last_stand.gui.shared.gui_items.items_actions.actions.LSConsumablesInstallValidator._getLayout

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "last_stand.gui.shared.gui_items.items_actions.actions.LSConsumablesInstallValidator"
}

**Additional Topics:** User Interface

### last_stand.gui.shared.gui_items.items_actions.actions.LSItemBuyProcessorMessage

- Type: class
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "attribute_count": 3, 
  "attribute_names": [
    "_getMsgCtx"
  ], 
  "bases": [
    "gui.shared.gui_items.processors.messages.items_processor_messages.ItemBuyProcessorMessage"
  ]
}

**Additional Topics:** User Interface, Platform and System Integration

### last_stand.gui.shared.gui_items.items_actions.actions.LSItemBuyProcessorMessage._getMsgCtx

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "last_stand.gui.shared.gui_items.items_actions.actions.LSItemBuyProcessorMessage"
}

**Additional Topics:** User Interface, Platform and System Integration

### last_stand.gui.shared.gui_items.items_actions.actions.Money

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

### last_stand.gui.shared.gui_items.items_actions.actions.Money._Money__convert

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, function, other)

**Attributes and Metadata (JSON):**

{
  "owner_class": "last_stand.gui.shared.gui_items.items_actions.actions.Money"
}

**Additional Topics:** User Interface

### last_stand.gui.shared.gui_items.items_actions.actions.Money._Money__getCurrenciesIterator

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "last_stand.gui.shared.gui_items.items_actions.actions.Money"
}

**Additional Topics:** User Interface

### last_stand.gui.shared.gui_items.items_actions.actions.Money._copy

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (cls, **values)

**Attributes and Metadata (JSON):**

{
  "owner_class": "last_stand.gui.shared.gui_items.items_actions.actions.Money"
}

**Additional Topics:** User Interface

### last_stand.gui.shared.gui_items.items_actions.actions.Money._setValue

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (cls, values, currency, value)

**Attributes and Metadata (JSON):**

{
  "owner_class": "last_stand.gui.shared.gui_items.items_actions.actions.Money"
}

**Additional Topics:** User Interface

### last_stand.gui.shared.gui_items.items_actions.actions.Money.apply

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, formatter)

**Attributes and Metadata (JSON):**

{
  "owner_class": "last_stand.gui.shared.gui_items.items_actions.actions.Money"
}

**Additional Topics:** User Interface

### last_stand.gui.shared.gui_items.items_actions.actions.Money.bpcoin

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "last_stand.gui.shared.gui_items.items_actions.actions.Money"
}

**Additional Topics:** User Interface

### last_stand.gui.shared.gui_items.items_actions.actions.Money.copy

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "last_stand.gui.shared.gui_items.items_actions.actions.Money"
}

**Additional Topics:** User Interface

### last_stand.gui.shared.gui_items.items_actions.actions.Money.credits

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "last_stand.gui.shared.gui_items.items_actions.actions.Money"
}

**Additional Topics:** User Interface, Progression and Economy

### last_stand.gui.shared.gui_items.items_actions.actions.Money.crystal

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "last_stand.gui.shared.gui_items.items_actions.actions.Money"
}

**Additional Topics:** User Interface

### last_stand.gui.shared.gui_items.items_actions.actions.Money.currencies

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "last_stand.gui.shared.gui_items.items_actions.actions.Money"
}

**Additional Topics:** User Interface

### last_stand.gui.shared.gui_items.items_actions.actions.Money.equipCoin

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "last_stand.gui.shared.gui_items.items_actions.actions.Money"
}

**Additional Topics:** User Interface

### last_stand.gui.shared.gui_items.items_actions.actions.Money.eventCoin

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "last_stand.gui.shared.gui_items.items_actions.actions.Money"
}

**Additional Topics:** Events and Handlers, User Interface

### last_stand.gui.shared.gui_items.items_actions.actions.Money.exchange

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "last_stand.gui.shared.gui_items.items_actions.actions.Money"
}

**Additional Topics:** User Interface

### last_stand.gui.shared.gui_items.items_actions.actions.Money.extractMoneyDict

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (cls, data)

**Attributes and Metadata (JSON):**

{
  "owner_class": "last_stand.gui.shared.gui_items.items_actions.actions.Money"
}

**Additional Topics:** User Interface

### last_stand.gui.shared.gui_items.items_actions.actions.Money.get

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "last_stand.gui.shared.gui_items.items_actions.actions.Money"
}

**Additional Topics:** User Interface

### last_stand.gui.shared.gui_items.items_actions.actions.Money.getCurrency

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "last_stand.gui.shared.gui_items.items_actions.actions.Money"
}

**Additional Topics:** User Interface, Progression and Economy

### last_stand.gui.shared.gui_items.items_actions.actions.Money.getNegative

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "last_stand.gui.shared.gui_items.items_actions.actions.Money"
}

**Additional Topics:** User Interface

### last_stand.gui.shared.gui_items.items_actions.actions.Money.getPositive

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "last_stand.gui.shared.gui_items.items_actions.actions.Money"
}

**Additional Topics:** User Interface

### last_stand.gui.shared.gui_items.items_actions.actions.Money.getSetCurrencies

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "last_stand.gui.shared.gui_items.items_actions.actions.Money"
}

**Additional Topics:** User Interface

### last_stand.gui.shared.gui_items.items_actions.actions.Money.getShortage

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, price)

**Attributes and Metadata (JSON):**

{
  "owner_class": "last_stand.gui.shared.gui_items.items_actions.actions.Money"
}

**Additional Topics:** User Interface

### last_stand.gui.shared.gui_items.items_actions.actions.Money.getSignValue

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, currency)

**Attributes and Metadata (JSON):**

{
  "owner_class": "last_stand.gui.shared.gui_items.items_actions.actions.Money"
}

**Additional Topics:** User Interface

### last_stand.gui.shared.gui_items.items_actions.actions.Money.gold

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "last_stand.gui.shared.gui_items.items_actions.actions.Money"
}

**Additional Topics:** User Interface

### last_stand.gui.shared.gui_items.items_actions.actions.Money.hasMoney

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (cls, data)

**Attributes and Metadata (JSON):**

{
  "owner_class": "last_stand.gui.shared.gui_items.items_actions.actions.Money"
}

**Additional Topics:** User Interface

### last_stand.gui.shared.gui_items.items_actions.actions.Money.isCompound

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "last_stand.gui.shared.gui_items.items_actions.actions.Money"
}

**Additional Topics:** User Interface

### last_stand.gui.shared.gui_items.items_actions.actions.Money.isCurrencyDefined

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, currency)

**Attributes and Metadata (JSON):**

{
  "owner_class": "last_stand.gui.shared.gui_items.items_actions.actions.Money"
}

**Additional Topics:** User Interface, Progression and Economy

### last_stand.gui.shared.gui_items.items_actions.actions.Money.isDefined

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "last_stand.gui.shared.gui_items.items_actions.actions.Money"
}

**Additional Topics:** User Interface

### last_stand.gui.shared.gui_items.items_actions.actions.Money.isSet

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, currency)

**Attributes and Metadata (JSON):**

{
  "owner_class": "last_stand.gui.shared.gui_items.items_actions.actions.Money"
}

**Additional Topics:** User Interface

### last_stand.gui.shared.gui_items.items_actions.actions.Money.items

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "last_stand.gui.shared.gui_items.items_actions.actions.Money"
}

**Additional Topics:** User Interface

### last_stand.gui.shared.gui_items.items_actions.actions.Money.iterallitems

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "last_stand.gui.shared.gui_items.items_actions.actions.Money"
}

**Additional Topics:** User Interface

### last_stand.gui.shared.gui_items.items_actions.actions.Money.iteritems

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "last_stand.gui.shared.gui_items.items_actions.actions.Money"
}

**Additional Topics:** User Interface

### last_stand.gui.shared.gui_items.items_actions.actions.Money.makeFrom

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (cls, currency, value)

**Attributes and Metadata (JSON):**

{
  "owner_class": "last_stand.gui.shared.gui_items.items_actions.actions.Money"
}

**Additional Topics:** User Interface

### last_stand.gui.shared.gui_items.items_actions.actions.Money.makeFromMoneyTuple

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (cls, moneyTuple)

**Attributes and Metadata (JSON):**

{
  "owner_class": "last_stand.gui.shared.gui_items.items_actions.actions.Money"
}

**Additional Topics:** User Interface

### last_stand.gui.shared.gui_items.items_actions.actions.Money.makeMoney

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (cls, data)

**Attributes and Metadata (JSON):**

{
  "owner_class": "last_stand.gui.shared.gui_items.items_actions.actions.Money"
}

**Additional Topics:** User Interface

### last_stand.gui.shared.gui_items.items_actions.actions.Money.replace

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, currency, value)

**Attributes and Metadata (JSON):**

{
  "owner_class": "last_stand.gui.shared.gui_items.items_actions.actions.Money"
}

**Additional Topics:** User Interface

### last_stand.gui.shared.gui_items.items_actions.actions.Money.replaceAll

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, values)

**Attributes and Metadata (JSON):**

{
  "owner_class": "last_stand.gui.shared.gui_items.items_actions.actions.Money"
}

**Additional Topics:** User Interface

### last_stand.gui.shared.gui_items.items_actions.actions.Money.toAbs

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "last_stand.gui.shared.gui_items.items_actions.actions.Money"
}

**Additional Topics:** User Interface

### last_stand.gui.shared.gui_items.items_actions.actions.Money.toDict

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "last_stand.gui.shared.gui_items.items_actions.actions.Money"
}

**Additional Topics:** User Interface

### last_stand.gui.shared.gui_items.items_actions.actions.Money.toDictsList

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "last_stand.gui.shared.gui_items.items_actions.actions.Money"
}

**Additional Topics:** User Interface

### last_stand.gui.shared.gui_items.items_actions.actions.Money.toMoneyTuple

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "last_stand.gui.shared.gui_items.items_actions.actions.Money"
}

**Additional Topics:** User Interface

### last_stand.gui.shared.gui_items.items_actions.actions.Money.toNonNegative

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "last_stand.gui.shared.gui_items.items_actions.actions.Money"
}

**Additional Topics:** User Interface

### last_stand.gui.shared.gui_items.items_actions.actions.Money.toSignDict

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "last_stand.gui.shared.gui_items.items_actions.actions.Money"
}

**Additional Topics:** User Interface

### last_stand.gui.shared.gui_items.items_actions.actions.R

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

**Additional Topics:** XML and Game Configuration, User Interface, Resources and Configuration

### last_stand.gui.shared.gui_items.items_actions.actions._needExchangeForBuy

- Type: function
- Evidence Levels: CONFIRMED
- Signature: (*args, **kwargs)

**Attributes and Metadata (JSON):**

{
  "callable": true
}

**Additional Topics:** User Interface

### last_stand.gui.shared.gui_items.items_actions.actions.adisp_async

- Type: function
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "callable": true
}

**Additional Topics:** Client-Server Communication, User Interface

### last_stand.gui.shared.gui_items.items_actions.actions.getConsumablesPrice

- Type: function
- Evidence Levels: CONFIRMED
- Signature: (consumables)

**Attributes and Metadata (JSON):**

{
  "callable": true
}

**Additional Topics:** User Interface

### last_stand.gui.shared.gui_items.items_actions.actions.getLSConsumables

- Type: function
- Evidence Levels: CONFIRMED
- Signature: (vehicle)

**Attributes and Metadata (JSON):**

{
  "callable": true
}

**Additional Topics:** User Interface

### last_stand.gui.shared.gui_items.items_actions.actions.makeSuccess

- Type: function
- Evidence Levels: CONFIRMED
- Signature: (userMsg=, msgType=Information, auxData=, msgData=, msgPriority=)

**Attributes and Metadata (JSON):**

{
  "callable": true
}

**Additional Topics:** User Interface

### last_stand.gui.shared.gui_items.items_actions.actions.showTankSetupConfirmDialog

- Type: function
- Evidence Levels: CONFIRMED
- Signature: (*args, **kwargs)

**Attributes and Metadata (JSON):**

{
  "callable": true
}

**Additional Topics:** User Interface, Vehicles

## Relationships

- last_stand.gui.shared.gui_items.items_actions.actions.BuyAndExchangeStateEnum - **INHERITS** -> enum.Enum (Runtime class __bases__)
- last_stand.gui.shared.gui_items.items_actions.actions.BuyAndExchangeStateEnum - **DECLARES_METHOD** -> last_stand.gui.shared.gui_items.items_actions.actions.BuyAndExchangeStateEnum._member_type_ (Runtime class dictionary)
- last_stand.gui.shared.gui_items.items_actions.actions.LSConsumablesInstallValidator - **INHERITS** -> gui.shared.gui_items.processors.plugins.ConsumablesInstallValidator (Runtime class __bases__)
- last_stand.gui.shared.gui_items.items_actions.actions.LSConsumablesInstallValidator - **DECLARES_METHOD** -> last_stand.gui.shared.gui_items.items_actions.actions.LSConsumablesInstallValidator._getInstalled (Runtime class dictionary)
- last_stand.gui.shared.gui_items.items_actions.actions.LSConsumablesInstallValidator - **DECLARES_METHOD** -> last_stand.gui.shared.gui_items.items_actions.actions.LSConsumablesInstallValidator._getLayout (Runtime class dictionary)
- last_stand.gui.shared.gui_items.items_actions.actions.BuyAndInstallConsumablesProcessor - **INHERITS** -> gui.shared.gui_items.processors.Processor (Runtime class __bases__)
- last_stand.gui.shared.gui_items.items_actions.actions.BuyAndInstallConsumablesProcessor - **DECLARES_METHOD** -> last_stand.gui.shared.gui_items.items_actions.actions.BuyAndInstallConsumablesProcessor._successHandler (Runtime class dictionary)
- last_stand.gui.shared.gui_items.items_actions.actions.BuyAndInstallConsumablesProcessor - **DECLARES_METHOD** -> last_stand.gui.shared.gui_items.items_actions.actions.BuyAndInstallConsumablesProcessor._request (Runtime class dictionary)
- last_stand.gui.shared.gui_items.items_actions.actions.BuyAndInstallConsumablesProcessor - **DECLARES_METHOD** -> last_stand.gui.shared.gui_items.items_actions.actions.BuyAndInstallConsumablesProcessor._BuyAndInstallConsumablesProcessor__getLayoutRaw (Runtime class dictionary)
- last_stand.gui.shared.gui_items.items_actions.actions.BuyAndInstallConsumablesProcessor - **DECLARES_METHOD** -> last_stand.gui.shared.gui_items.items_actions.actions.BuyAndInstallConsumablesProcessor._errorHandler (Runtime class dictionary)
- last_stand.gui.shared.gui_items.items_actions.actions.BuyAndInstallConsumablesProcessor - **DECLARES_METHOD** -> last_stand.gui.shared.gui_items.items_actions.actions.BuyAndInstallConsumablesProcessor._setupPlugins (Runtime class dictionary)
- last_stand.gui.shared.gui_items.items_actions.actions.LSBuyAndInstallConsumables - **INHERITS** -> gui.shared.gui_items.items_actions.actions.BuyAndInstallConsumables (Runtime class __bases__)
- last_stand.gui.shared.gui_items.items_actions.actions.LSBuyAndInstallConsumables - **DECLARES_METHOD** -> last_stand.gui.shared.gui_items.items_actions.actions.LSBuyAndInstallConsumables._confirm (Runtime class dictionary)
- last_stand.gui.shared.gui_items.items_actions.actions.LSBuyAndInstallConsumables - **DECLARES_METHOD** -> last_stand.gui.shared.gui_items.items_actions.actions.LSBuyAndInstallConsumables._action (Runtime class dictionary)
- last_stand.gui.shared.gui_items.items_actions.actions - **IMPORTS** -> wg_async (Runtime module namespace reference)
- last_stand.gui.shared.gui_items.items_actions.actions.LSItemBuyProcessorMessage - **INHERITS** -> gui.shared.gui_items.processors.messages.items_processor_messages.ItemBuyProcessorMessage (Runtime class __bases__)
- last_stand.gui.shared.gui_items.items_actions.actions.LSItemBuyProcessorMessage - **DECLARES_METHOD** -> last_stand.gui.shared.gui_items.items_actions.actions.LSItemBuyProcessorMessage._getMsgCtx (Runtime class dictionary)
- last_stand.gui.shared.gui_items.items_actions.actions - **IMPORTS** -> gui.impl.backport (Runtime module namespace reference)
- last_stand.gui.shared.gui_items.items_actions.actions - **IMPORTS** -> gui.shared.gui_items.processors.plugins (Runtime module namespace reference)
- last_stand.gui.shared.gui_items.items_actions.actions.Money - **INHERITS** -> __builtin__.object (Runtime class __bases__)
- last_stand.gui.shared.gui_items.items_actions.actions.Money - **DECLARES_PROPERTY** -> last_stand.gui.shared.gui_items.items_actions.actions.Money.gold (Runtime property descriptor)
- last_stand.gui.shared.gui_items.items_actions.actions.Money - **DECLARES_METHOD** -> last_stand.gui.shared.gui_items.items_actions.actions.Money.getShortage (Runtime class dictionary)
- last_stand.gui.shared.gui_items.items_actions.actions.Money - **DECLARES_METHOD** -> last_stand.gui.shared.gui_items.items_actions.actions.Money.replace (Runtime class dictionary)
- last_stand.gui.shared.gui_items.items_actions.actions.Money - **DECLARES_METHOD** -> last_stand.gui.shared.gui_items.items_actions.actions.Money._setValue (Runtime class dictionary)
- last_stand.gui.shared.gui_items.items_actions.actions.Money - **DECLARES_METHOD** -> last_stand.gui.shared.gui_items.items_actions.actions.Money.apply (Runtime class dictionary)
- last_stand.gui.shared.gui_items.items_actions.actions.Money - **DECLARES_PROPERTY** -> last_stand.gui.shared.gui_items.items_actions.actions.Money.eventCoin (Runtime property descriptor)
- last_stand.gui.shared.gui_items.items_actions.actions.Money - **DECLARES_PROPERTY** -> last_stand.gui.shared.gui_items.items_actions.actions.Money.equipCoin (Runtime property descriptor)
- last_stand.gui.shared.gui_items.items_actions.actions.Money - **DECLARES_METHOD** -> last_stand.gui.shared.gui_items.items_actions.actions.Money.iterallitems (Runtime class dictionary)
- last_stand.gui.shared.gui_items.items_actions.actions.Money - **DECLARES_METHOD** -> last_stand.gui.shared.gui_items.items_actions.actions.Money.getNegative (Runtime class dictionary)
- last_stand.gui.shared.gui_items.items_actions.actions.Money - **DECLARES_METHOD** -> last_stand.gui.shared.gui_items.items_actions.actions.Money.toMoneyTuple (Runtime class dictionary)
- last_stand.gui.shared.gui_items.items_actions.actions.Money - **DECLARES_METHOD** -> last_stand.gui.shared.gui_items.items_actions.actions.Money.hasMoney (Runtime class dictionary)
- last_stand.gui.shared.gui_items.items_actions.actions.Money - **DECLARES_METHOD** -> last_stand.gui.shared.gui_items.items_actions.actions.Money.get (Runtime class dictionary)
- last_stand.gui.shared.gui_items.items_actions.actions.Money - **DECLARES_PROPERTY** -> last_stand.gui.shared.gui_items.items_actions.actions.Money.bpcoin (Runtime property descriptor)
- last_stand.gui.shared.gui_items.items_actions.actions.Money - **DECLARES_METHOD** -> last_stand.gui.shared.gui_items.items_actions.actions.Money.replaceAll (Runtime class dictionary)
- last_stand.gui.shared.gui_items.items_actions.actions.Money - **DECLARES_METHOD** -> last_stand.gui.shared.gui_items.items_actions.actions.Money.iteritems (Runtime class dictionary)
- last_stand.gui.shared.gui_items.items_actions.actions.Money - **DECLARES_METHOD** -> last_stand.gui.shared.gui_items.items_actions.actions.Money.copy (Runtime class dictionary)
- last_stand.gui.shared.gui_items.items_actions.actions.Money - **DECLARES_PROPERTY** -> last_stand.gui.shared.gui_items.items_actions.actions.Money.crystal (Runtime property descriptor)
- last_stand.gui.shared.gui_items.items_actions.actions.Money - **DECLARES_METHOD** -> last_stand.gui.shared.gui_items.items_actions.actions.Money._Money__getCurrenciesIterator (Runtime class dictionary)
- last_stand.gui.shared.gui_items.items_actions.actions.Money - **DECLARES_METHOD** -> last_stand.gui.shared.gui_items.items_actions.actions.Money.getPositive (Runtime class dictionary)
- last_stand.gui.shared.gui_items.items_actions.actions.Money - **DECLARES_METHOD** -> last_stand.gui.shared.gui_items.items_actions.actions.Money.toAbs (Runtime class dictionary)
- last_stand.gui.shared.gui_items.items_actions.actions.Money - **DECLARES_METHOD** -> last_stand.gui.shared.gui_items.items_actions.actions.Money.getCurrency (Runtime class dictionary)
- last_stand.gui.shared.gui_items.items_actions.actions.Money - **DECLARES_METHOD** -> last_stand.gui.shared.gui_items.items_actions.actions.Money.isDefined (Runtime class dictionary)
- last_stand.gui.shared.gui_items.items_actions.actions.Money - **DECLARES_METHOD** -> last_stand.gui.shared.gui_items.items_actions.actions.Money.makeFromMoneyTuple (Runtime class dictionary)
- last_stand.gui.shared.gui_items.items_actions.actions.Money - **DECLARES_METHOD** -> last_stand.gui.shared.gui_items.items_actions.actions.Money.makeMoney (Runtime class dictionary)
- last_stand.gui.shared.gui_items.items_actions.actions.Money - **DECLARES_METHOD** -> last_stand.gui.shared.gui_items.items_actions.actions.Money.isCompound (Runtime class dictionary)
- last_stand.gui.shared.gui_items.items_actions.actions.Money - **DECLARES_METHOD** -> last_stand.gui.shared.gui_items.items_actions.actions.Money.extractMoneyDict (Runtime class dictionary)
- last_stand.gui.shared.gui_items.items_actions.actions.Money - **DECLARES_METHOD** -> last_stand.gui.shared.gui_items.items_actions.actions.Money._Money__convert (Runtime class dictionary)
- last_stand.gui.shared.gui_items.items_actions.actions.Money - **DECLARES_METHOD** -> last_stand.gui.shared.gui_items.items_actions.actions.Money.isSet (Runtime class dictionary)
- last_stand.gui.shared.gui_items.items_actions.actions.Money - **DECLARES_PROPERTY** -> last_stand.gui.shared.gui_items.items_actions.actions.Money.currencies (Runtime property descriptor)
- last_stand.gui.shared.gui_items.items_actions.actions.Money - **DECLARES_METHOD** -> last_stand.gui.shared.gui_items.items_actions.actions.Money.exchange (Runtime class dictionary)
- last_stand.gui.shared.gui_items.items_actions.actions.Money - **DECLARES_METHOD** -> last_stand.gui.shared.gui_items.items_actions.actions.Money.makeFrom (Runtime class dictionary)
- last_stand.gui.shared.gui_items.items_actions.actions.Money - **DECLARES_METHOD** -> last_stand.gui.shared.gui_items.items_actions.actions.Money.isCurrencyDefined (Runtime class dictionary)
- last_stand.gui.shared.gui_items.items_actions.actions.Money - **DECLARES_METHOD** -> last_stand.gui.shared.gui_items.items_actions.actions.Money._copy (Runtime class dictionary)
- last_stand.gui.shared.gui_items.items_actions.actions.Money - **DECLARES_METHOD** -> last_stand.gui.shared.gui_items.items_actions.actions.Money.toNonNegative (Runtime class dictionary)
- last_stand.gui.shared.gui_items.items_actions.actions.Money - **DECLARES_METHOD** -> last_stand.gui.shared.gui_items.items_actions.actions.Money.toDictsList (Runtime class dictionary)
- last_stand.gui.shared.gui_items.items_actions.actions.Money - **DECLARES_METHOD** -> last_stand.gui.shared.gui_items.items_actions.actions.Money.toSignDict (Runtime class dictionary)
- last_stand.gui.shared.gui_items.items_actions.actions.Money - **DECLARES_METHOD** -> last_stand.gui.shared.gui_items.items_actions.actions.Money.getSetCurrencies (Runtime class dictionary)
- last_stand.gui.shared.gui_items.items_actions.actions.Money - **DECLARES_PROPERTY** -> last_stand.gui.shared.gui_items.items_actions.actions.Money.credits (Runtime property descriptor)
- last_stand.gui.shared.gui_items.items_actions.actions.Money - **DECLARES_METHOD** -> last_stand.gui.shared.gui_items.items_actions.actions.Money.items (Runtime class dictionary)
- last_stand.gui.shared.gui_items.items_actions.actions.Money - **DECLARES_METHOD** -> last_stand.gui.shared.gui_items.items_actions.actions.Money.toDict (Runtime class dictionary)
- last_stand.gui.shared.gui_items.items_actions.actions.Money - **DECLARES_METHOD** -> last_stand.gui.shared.gui_items.items_actions.actions.Money.getSignValue (Runtime class dictionary)
- last_stand.gui.shared.gui_items.items_actions.actions.LSBuyAndInstallConsumablesProcessor - **INHERITS** -> gui.shared.gui_items.processors.vehicle.BuyAndInstallConsumablesProcessor (Runtime class __bases__)
- last_stand.gui.shared.gui_items.items_actions.actions.LSBuyAndInstallConsumablesProcessor - **DECLARES_METHOD** -> last_stand.gui.shared.gui_items.items_actions.actions.LSBuyAndInstallConsumablesProcessor._successHandler (Runtime class dictionary)
- last_stand.gui.shared.gui_items.items_actions.actions.LSBuyAndInstallConsumablesProcessor - **DECLARES_METHOD** -> last_stand.gui.shared.gui_items.items_actions.actions.LSBuyAndInstallConsumablesProcessor._LSBuyAndInstallConsumablesProcessor__getLayoutRaw (Runtime class dictionary)
- last_stand.gui.shared.gui_items.items_actions.actions.LSBuyAndInstallConsumablesProcessor - **DECLARES_METHOD** -> last_stand.gui.shared.gui_items.items_actions.actions.LSBuyAndInstallConsumablesProcessor._request (Runtime class dictionary)
- last_stand.gui.shared.gui_items.items_actions.actions.LSBuyAndInstallConsumablesProcessor - **DECLARES_METHOD** -> last_stand.gui.shared.gui_items.items_actions.actions.LSBuyAndInstallConsumablesProcessor._setupPlugins (Runtime class dictionary)
- last_stand.gui.shared.gui_items.items_actions.actions.BuyAndInstallConsumables - **INHERITS** -> gui.shared.gui_items.items_actions.actions.AmmunitionBuyAndInstall (Runtime class __bases__)
- last_stand.gui.shared.gui_items.items_actions.actions.BuyAndInstallConsumables - **DECLARES_METHOD** -> last_stand.gui.shared.gui_items.items_actions.actions.BuyAndInstallConsumables._action (Runtime class dictionary)
- last_stand.gui.shared.gui_items.items_actions.actions - **IMPORTS** -> gui.shared.utils.decorators (Runtime module namespace reference)
- last_stand.gui.shared.gui_items.items_actions.actions.ItemBuyProcessorMessage - **INHERITS** -> gui.shared.gui_items.processors.messages.items_processor_messages._ItemProcessorMessage (Runtime class __bases__)
- last_stand.gui.shared.gui_items.items_actions.actions.ItemBuyProcessorMessage - **DECLARES_METHOD** -> last_stand.gui.shared.gui_items.items_actions.actions.ItemBuyProcessorMessage._ItemBuyProcessorMessage__getPrice (Runtime class dictionary)
- last_stand.gui.shared.gui_items.items_actions.actions.ItemBuyProcessorMessage - **DECLARES_METHOD** -> last_stand.gui.shared.gui_items.items_actions.actions.ItemBuyProcessorMessage._getSuccessMsgType (Runtime class dictionary)
- last_stand.gui.shared.gui_items.items_actions.actions.ItemBuyProcessorMessage - **DECLARES_METHOD** -> last_stand.gui.shared.gui_items.items_actions.actions.ItemBuyProcessorMessage._getOperation (Runtime class dictionary)
- last_stand.gui.shared.gui_items.items_actions.actions.ItemBuyProcessorMessage - **DECLARES_METHOD** -> last_stand.gui.shared.gui_items.items_actions.actions.ItemBuyProcessorMessage._getMsgCtx (Runtime class dictionary)
- last_stand.gui.shared.gui_items.items_actions.actions - **IMPORTS** -> BigWorld (Runtime module namespace reference)