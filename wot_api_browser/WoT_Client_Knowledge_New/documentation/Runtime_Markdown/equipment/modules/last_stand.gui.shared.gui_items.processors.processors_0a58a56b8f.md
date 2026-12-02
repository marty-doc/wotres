# last_stand.gui.shared.gui_items.processors.processors

- **Source:** REPL
- **Source Status:** CONFIRMED
- **Topic:** Equipment and Consumables
- **Identifier:** REPL://module/last_stand.gui.shared.gui_items.processors.processors
- **Objects:** 75
- **Updated:** 2026-12-02 11:21:36

## Objects

### last_stand.gui.shared.gui_items.processors.processors

- Type: module
- Evidence Levels: CONFIRMED

**Representation:**

last_stand/scripts/client/last_stand/gui/shared/gui_items/processors/processors.pyc

**Attributes and Metadata (JSON):**

{
  "attribute_count": 21, 
  "attribute_names": [
    "BigWorld", 
    "BuyBundleProcessor", 
    "CheckArtefact", 
    "Money", 
    "MoneyValidator", 
    "NotificationPriorityLevel", 
    "OpenArtefactProcessor", 
    "Processor", 
    "R", 
    "SM_TYPE", 
    "SystemMessages", 
    "absolute_import", 
    "backport", 
    "formatPrice", 
    "makeError"
  ]
}

**Additional Topics:** User Interface, Platform and System Integration

### last_stand.gui.shared.gui_items.processors.processors.BuyBundleProcessor

- Type: class
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "attribute_count": 8, 
  "attribute_names": [
    "MSG_KEY", 
    "_BuyBundleProcessor__pushSuccessMessage", 
    "_errorHandler", 
    "_request", 
    "_successHandler"
  ], 
  "bases": [
    "gui.shared.gui_items.processors.Processor"
  ]
}

**Additional Topics:** User Interface, Platform and System Integration, Store and Purchases

### last_stand.gui.shared.gui_items.processors.processors.BuyBundleProcessor.MSG_KEY

- Type: method
- Evidence Levels: CONFIRMED

**Documentation:**

Accessor for a node in the WULF resource tree (the 'R' object).
Attribute access (R.images.foo) walks the tree; each attribute returns
another ResAccessor for the child node. Mirrors the Gameface-side DynAccessor.

**Attributes and Metadata (JSON):**

{
  "owner_class": "last_stand.gui.shared.gui_items.processors.processors.BuyBundleProcessor"
}

**Additional Topics:** XML and Game Configuration, User Interface, Platform and System Integration, Resources and Configuration

### last_stand.gui.shared.gui_items.processors.processors.BuyBundleProcessor._BuyBundleProcessor__pushSuccessMessage

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "last_stand.gui.shared.gui_items.processors.processors.BuyBundleProcessor"
}

**Additional Topics:** User Interface, Platform and System Integration, Store and Purchases

### last_stand.gui.shared.gui_items.processors.processors.BuyBundleProcessor._errorHandler

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "last_stand.gui.shared.gui_items.processors.processors.BuyBundleProcessor"
}

**Additional Topics:** Events and Handlers, User Interface, Platform and System Integration, Store and Purchases

### last_stand.gui.shared.gui_items.processors.processors.BuyBundleProcessor._request

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, callback)

**Attributes and Metadata (JSON):**

{
  "owner_class": "last_stand.gui.shared.gui_items.processors.processors.BuyBundleProcessor"
}

**Additional Topics:** Client-Server Communication, User Interface, Missions and Objectives, Platform and System Integration

### last_stand.gui.shared.gui_items.processors.processors.BuyBundleProcessor._successHandler

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "last_stand.gui.shared.gui_items.processors.processors.BuyBundleProcessor"
}

**Additional Topics:** Events and Handlers, User Interface, Platform and System Integration, Store and Purchases

### last_stand.gui.shared.gui_items.processors.processors.CheckArtefact

- Type: class
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "attribute_count": 4, 
  "attribute_names": [
    "_validate"
  ], 
  "bases": [
    "gui.shared.gui_items.processors.plugins.SyncValidator"
  ]
}

**Additional Topics:** User Interface, Platform and System Integration

### last_stand.gui.shared.gui_items.processors.processors.CheckArtefact._validate

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "last_stand.gui.shared.gui_items.processors.processors.CheckArtefact"
}

**Additional Topics:** User Interface, Platform and System Integration, Security and Validation

### last_stand.gui.shared.gui_items.processors.processors.Money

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

**Additional Topics:** User Interface, Platform and System Integration

### last_stand.gui.shared.gui_items.processors.processors.Money._Money__convert

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, function, other)

**Attributes and Metadata (JSON):**

{
  "owner_class": "last_stand.gui.shared.gui_items.processors.processors.Money"
}

**Additional Topics:** User Interface, Platform and System Integration

### last_stand.gui.shared.gui_items.processors.processors.Money._Money__getCurrenciesIterator

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "last_stand.gui.shared.gui_items.processors.processors.Money"
}

**Additional Topics:** User Interface, Platform and System Integration

### last_stand.gui.shared.gui_items.processors.processors.Money._copy

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (cls, **values)

**Attributes and Metadata (JSON):**

{
  "owner_class": "last_stand.gui.shared.gui_items.processors.processors.Money"
}

**Additional Topics:** User Interface, Platform and System Integration

### last_stand.gui.shared.gui_items.processors.processors.Money._setValue

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (cls, values, currency, value)

**Attributes and Metadata (JSON):**

{
  "owner_class": "last_stand.gui.shared.gui_items.processors.processors.Money"
}

**Additional Topics:** User Interface, Platform and System Integration

### last_stand.gui.shared.gui_items.processors.processors.Money.apply

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, formatter)

**Attributes and Metadata (JSON):**

{
  "owner_class": "last_stand.gui.shared.gui_items.processors.processors.Money"
}

**Additional Topics:** User Interface, Platform and System Integration

### last_stand.gui.shared.gui_items.processors.processors.Money.bpcoin

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "last_stand.gui.shared.gui_items.processors.processors.Money"
}

**Additional Topics:** User Interface, Platform and System Integration

### last_stand.gui.shared.gui_items.processors.processors.Money.copy

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "last_stand.gui.shared.gui_items.processors.processors.Money"
}

**Additional Topics:** User Interface, Platform and System Integration

### last_stand.gui.shared.gui_items.processors.processors.Money.credits

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "last_stand.gui.shared.gui_items.processors.processors.Money"
}

**Additional Topics:** User Interface, Platform and System Integration, Progression and Economy

### last_stand.gui.shared.gui_items.processors.processors.Money.crystal

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "last_stand.gui.shared.gui_items.processors.processors.Money"
}

**Additional Topics:** User Interface, Platform and System Integration

### last_stand.gui.shared.gui_items.processors.processors.Money.currencies

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "last_stand.gui.shared.gui_items.processors.processors.Money"
}

**Additional Topics:** User Interface, Platform and System Integration

### last_stand.gui.shared.gui_items.processors.processors.Money.equipCoin

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "last_stand.gui.shared.gui_items.processors.processors.Money"
}

**Additional Topics:** User Interface, Platform and System Integration

### last_stand.gui.shared.gui_items.processors.processors.Money.eventCoin

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "last_stand.gui.shared.gui_items.processors.processors.Money"
}

**Additional Topics:** Events and Handlers, User Interface, Platform and System Integration

### last_stand.gui.shared.gui_items.processors.processors.Money.exchange

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "last_stand.gui.shared.gui_items.processors.processors.Money"
}

**Additional Topics:** User Interface, Platform and System Integration

### last_stand.gui.shared.gui_items.processors.processors.Money.extractMoneyDict

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (cls, data)

**Attributes and Metadata (JSON):**

{
  "owner_class": "last_stand.gui.shared.gui_items.processors.processors.Money"
}

**Additional Topics:** User Interface, Platform and System Integration

### last_stand.gui.shared.gui_items.processors.processors.Money.get

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "last_stand.gui.shared.gui_items.processors.processors.Money"
}

**Additional Topics:** User Interface, Platform and System Integration

### last_stand.gui.shared.gui_items.processors.processors.Money.getCurrency

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "last_stand.gui.shared.gui_items.processors.processors.Money"
}

**Additional Topics:** User Interface, Platform and System Integration, Progression and Economy

### last_stand.gui.shared.gui_items.processors.processors.Money.getNegative

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "last_stand.gui.shared.gui_items.processors.processors.Money"
}

**Additional Topics:** User Interface, Platform and System Integration

### last_stand.gui.shared.gui_items.processors.processors.Money.getPositive

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "last_stand.gui.shared.gui_items.processors.processors.Money"
}

**Additional Topics:** User Interface, Platform and System Integration

### last_stand.gui.shared.gui_items.processors.processors.Money.getSetCurrencies

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "last_stand.gui.shared.gui_items.processors.processors.Money"
}

**Additional Topics:** User Interface, Platform and System Integration

### last_stand.gui.shared.gui_items.processors.processors.Money.getShortage

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, price)

**Attributes and Metadata (JSON):**

{
  "owner_class": "last_stand.gui.shared.gui_items.processors.processors.Money"
}

**Additional Topics:** User Interface, Platform and System Integration

### last_stand.gui.shared.gui_items.processors.processors.Money.getSignValue

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, currency)

**Attributes and Metadata (JSON):**

{
  "owner_class": "last_stand.gui.shared.gui_items.processors.processors.Money"
}

**Additional Topics:** User Interface, Platform and System Integration

### last_stand.gui.shared.gui_items.processors.processors.Money.gold

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "last_stand.gui.shared.gui_items.processors.processors.Money"
}

**Additional Topics:** User Interface, Platform and System Integration

### last_stand.gui.shared.gui_items.processors.processors.Money.hasMoney

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (cls, data)

**Attributes and Metadata (JSON):**

{
  "owner_class": "last_stand.gui.shared.gui_items.processors.processors.Money"
}

**Additional Topics:** User Interface, Platform and System Integration

### last_stand.gui.shared.gui_items.processors.processors.Money.isCompound

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "last_stand.gui.shared.gui_items.processors.processors.Money"
}

**Additional Topics:** User Interface, Platform and System Integration

### last_stand.gui.shared.gui_items.processors.processors.Money.isCurrencyDefined

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, currency)

**Attributes and Metadata (JSON):**

{
  "owner_class": "last_stand.gui.shared.gui_items.processors.processors.Money"
}

**Additional Topics:** User Interface, Platform and System Integration, Progression and Economy

### last_stand.gui.shared.gui_items.processors.processors.Money.isDefined

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "last_stand.gui.shared.gui_items.processors.processors.Money"
}

**Additional Topics:** User Interface, Platform and System Integration

### last_stand.gui.shared.gui_items.processors.processors.Money.isSet

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, currency)

**Attributes and Metadata (JSON):**

{
  "owner_class": "last_stand.gui.shared.gui_items.processors.processors.Money"
}

**Additional Topics:** User Interface, Platform and System Integration

### last_stand.gui.shared.gui_items.processors.processors.Money.items

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "last_stand.gui.shared.gui_items.processors.processors.Money"
}

**Additional Topics:** User Interface, Platform and System Integration

### last_stand.gui.shared.gui_items.processors.processors.Money.iterallitems

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "last_stand.gui.shared.gui_items.processors.processors.Money"
}

**Additional Topics:** User Interface, Platform and System Integration

### last_stand.gui.shared.gui_items.processors.processors.Money.iteritems

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "last_stand.gui.shared.gui_items.processors.processors.Money"
}

**Additional Topics:** User Interface, Platform and System Integration

### last_stand.gui.shared.gui_items.processors.processors.Money.makeFrom

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (cls, currency, value)

**Attributes and Metadata (JSON):**

{
  "owner_class": "last_stand.gui.shared.gui_items.processors.processors.Money"
}

**Additional Topics:** User Interface, Platform and System Integration

### last_stand.gui.shared.gui_items.processors.processors.Money.makeFromMoneyTuple

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (cls, moneyTuple)

**Attributes and Metadata (JSON):**

{
  "owner_class": "last_stand.gui.shared.gui_items.processors.processors.Money"
}

**Additional Topics:** User Interface, Platform and System Integration

### last_stand.gui.shared.gui_items.processors.processors.Money.makeMoney

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (cls, data)

**Attributes and Metadata (JSON):**

{
  "owner_class": "last_stand.gui.shared.gui_items.processors.processors.Money"
}

**Additional Topics:** User Interface, Platform and System Integration

### last_stand.gui.shared.gui_items.processors.processors.Money.replace

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, currency, value)

**Attributes and Metadata (JSON):**

{
  "owner_class": "last_stand.gui.shared.gui_items.processors.processors.Money"
}

**Additional Topics:** User Interface, Platform and System Integration

### last_stand.gui.shared.gui_items.processors.processors.Money.replaceAll

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, values)

**Attributes and Metadata (JSON):**

{
  "owner_class": "last_stand.gui.shared.gui_items.processors.processors.Money"
}

**Additional Topics:** User Interface, Platform and System Integration

### last_stand.gui.shared.gui_items.processors.processors.Money.toAbs

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "last_stand.gui.shared.gui_items.processors.processors.Money"
}

**Additional Topics:** User Interface, Platform and System Integration

### last_stand.gui.shared.gui_items.processors.processors.Money.toDict

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "last_stand.gui.shared.gui_items.processors.processors.Money"
}

**Additional Topics:** User Interface, Platform and System Integration

### last_stand.gui.shared.gui_items.processors.processors.Money.toDictsList

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "last_stand.gui.shared.gui_items.processors.processors.Money"
}

**Additional Topics:** User Interface, Platform and System Integration

### last_stand.gui.shared.gui_items.processors.processors.Money.toMoneyTuple

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "last_stand.gui.shared.gui_items.processors.processors.Money"
}

**Additional Topics:** User Interface, Platform and System Integration

### last_stand.gui.shared.gui_items.processors.processors.Money.toNonNegative

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "last_stand.gui.shared.gui_items.processors.processors.Money"
}

**Additional Topics:** User Interface, Platform and System Integration

### last_stand.gui.shared.gui_items.processors.processors.Money.toSignDict

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "last_stand.gui.shared.gui_items.processors.processors.Money"
}

**Additional Topics:** User Interface, Platform and System Integration

### last_stand.gui.shared.gui_items.processors.processors.MoneyValidator

- Type: class
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "attribute_count": 4, 
  "attribute_names": [
    "_validate"
  ], 
  "bases": [
    "gui.shared.gui_items.processors.plugins.SyncValidator"
  ]
}

**Additional Topics:** User Interface, Platform and System Integration

### last_stand.gui.shared.gui_items.processors.processors.MoneyValidator._validate

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "last_stand.gui.shared.gui_items.processors.processors.MoneyValidator"
}

**Additional Topics:** User Interface, Platform and System Integration, Security and Validation

### last_stand.gui.shared.gui_items.processors.processors.NotificationPriorityLevel

- Type: class
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "attribute_count": 10, 
  "attribute_names": [
    "HIGH", 
    "LOW", 
    "MEDIUM", 
    "NC_MAPPING", 
    "RANGE", 
    "convertFromNC"
  ], 
  "bases": [
    "__builtin__.object"
  ]
}

**Additional Topics:** User Interface, Platform and System Integration, Social Features and Communication

### last_stand.gui.shared.gui_items.processors.processors.NotificationPriorityLevel.convertFromNC

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (cls, priority)

**Attributes and Metadata (JSON):**

{
  "owner_class": "last_stand.gui.shared.gui_items.processors.processors.NotificationPriorityLevel"
}

**Additional Topics:** User Interface, Platform and System Integration, Social Features and Communication

### last_stand.gui.shared.gui_items.processors.processors.OpenArtefactProcessor

- Type: class
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "attribute_count": 7, 
  "attribute_names": [
    "MSG_KEY", 
    "MSG_TYPE", 
    "_errorHandler", 
    "_request"
  ], 
  "bases": [
    "gui.shared.gui_items.processors.Processor"
  ]
}

**Additional Topics:** User Interface, Platform and System Integration

### last_stand.gui.shared.gui_items.processors.processors.OpenArtefactProcessor.MSG_KEY

- Type: method
- Evidence Levels: CONFIRMED

**Documentation:**

Accessor for a node in the WULF resource tree (the 'R' object).
Attribute access (R.images.foo) walks the tree; each attribute returns
another ResAccessor for the child node. Mirrors the Gameface-side DynAccessor.

**Attributes and Metadata (JSON):**

{
  "owner_class": "last_stand.gui.shared.gui_items.processors.processors.OpenArtefactProcessor"
}

**Additional Topics:** XML and Game Configuration, User Interface, Platform and System Integration, Resources and Configuration

### last_stand.gui.shared.gui_items.processors.processors.OpenArtefactProcessor._errorHandler

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "last_stand.gui.shared.gui_items.processors.processors.OpenArtefactProcessor"
}

**Additional Topics:** Events and Handlers, User Interface, Platform and System Integration

### last_stand.gui.shared.gui_items.processors.processors.OpenArtefactProcessor._request

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, callback)

**Attributes and Metadata (JSON):**

{
  "owner_class": "last_stand.gui.shared.gui_items.processors.processors.OpenArtefactProcessor"
}

**Additional Topics:** Client-Server Communication, User Interface, Missions and Objectives, Platform and System Integration

### last_stand.gui.shared.gui_items.processors.processors.Processor

- Type: class
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "attribute_count": 19, 
  "attribute_names": [
    "PLUGIN_RES_CODE", 
    "_Processor__confirm", 
    "_Processor__validate", 
    "_errorHandler", 
    "_getResCodeHandler", 
    "_lockedVehicleHandler", 
    "_request", 
    "_response", 
    "_successHandler", 
    "addPlugin", 
    "addPlugins", 
    "getPluginsByType", 
    "itemsCache", 
    "request"
  ], 
  "bases": [
    "__builtin__.object"
  ]
}

**Additional Topics:** User Interface, Platform and System Integration

### last_stand.gui.shared.gui_items.processors.processors.Processor._Processor__confirm

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (*args, **kwargs)

**Attributes and Metadata (JSON):**

{
  "owner_class": "last_stand.gui.shared.gui_items.processors.processors.Processor"
}

**Additional Topics:** User Interface, Platform and System Integration

### last_stand.gui.shared.gui_items.processors.processors.Processor._Processor__validate

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (*args, **kwargs)

**Attributes and Metadata (JSON):**

{
  "owner_class": "last_stand.gui.shared.gui_items.processors.processors.Processor"
}

**Additional Topics:** User Interface, Platform and System Integration, Security and Validation

### last_stand.gui.shared.gui_items.processors.processors.Processor._errorHandler

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "last_stand.gui.shared.gui_items.processors.processors.Processor"
}

**Additional Topics:** Events and Handlers, User Interface, Platform and System Integration

### last_stand.gui.shared.gui_items.processors.processors.Processor._getResCodeHandler

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, code, baseHandler)

**Attributes and Metadata (JSON):**

{
  "owner_class": "last_stand.gui.shared.gui_items.processors.processors.Processor"
}

**Additional Topics:** Events and Handlers, User Interface, Platform and System Integration

### last_stand.gui.shared.gui_items.processors.processors.Processor._lockedVehicleHandler

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "last_stand.gui.shared.gui_items.processors.processors.Processor"
}

**Additional Topics:** Events and Handlers, User Interface, Platform and System Integration, Vehicles

### last_stand.gui.shared.gui_items.processors.processors.Processor._request

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, callback)

**Attributes and Metadata (JSON):**

{
  "owner_class": "last_stand.gui.shared.gui_items.processors.processors.Processor"
}

**Additional Topics:** Client-Server Communication, User Interface, Missions and Objectives, Platform and System Integration

### last_stand.gui.shared.gui_items.processors.processors.Processor._response

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "last_stand.gui.shared.gui_items.processors.processors.Processor"
}

**Additional Topics:** Client-Server Communication, User Interface, Platform and System Integration

### last_stand.gui.shared.gui_items.processors.processors.Processor._successHandler

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "last_stand.gui.shared.gui_items.processors.processors.Processor"
}

**Additional Topics:** Events and Handlers, User Interface, Platform and System Integration

### last_stand.gui.shared.gui_items.processors.processors.Processor.addPlugin

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, plugin)

**Attributes and Metadata (JSON):**

{
  "owner_class": "last_stand.gui.shared.gui_items.processors.processors.Processor"
}

**Additional Topics:** User Interface, Platform and System Integration

### last_stand.gui.shared.gui_items.processors.processors.Processor.addPlugins

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, plugins)

**Attributes and Metadata (JSON):**

{
  "owner_class": "last_stand.gui.shared.gui_items.processors.processors.Processor"
}

**Additional Topics:** User Interface, Platform and System Integration

### last_stand.gui.shared.gui_items.processors.processors.Processor.getPluginsByType

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, pluginType)

**Attributes and Metadata (JSON):**

{
  "owner_class": "last_stand.gui.shared.gui_items.processors.processors.Processor"
}

**Additional Topics:** User Interface, Platform and System Integration

### last_stand.gui.shared.gui_items.processors.processors.Processor.request

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (*args, **kwargs)

**Attributes and Metadata (JSON):**

{
  "owner_class": "last_stand.gui.shared.gui_items.processors.processors.Processor"
}

**Additional Topics:** Client-Server Communication, User Interface, Missions and Objectives, Platform and System Integration

### last_stand.gui.shared.gui_items.processors.processors.R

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

**Additional Topics:** XML and Game Configuration, User Interface, Platform and System Integration, Resources and Configuration

### last_stand.gui.shared.gui_items.processors.processors.formatPrice

- Type: function
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "callable": true
}

**Additional Topics:** User Interface, Platform and System Integration

### last_stand.gui.shared.gui_items.processors.processors.makeError

- Type: function
- Evidence Levels: CONFIRMED
- Signature: (userMsg=, msgType=Error, auxData=, msgData=, msgPriority=)

**Attributes and Metadata (JSON):**

{
  "callable": true
}

**Additional Topics:** User Interface, Platform and System Integration

## Relationships

- last_stand.gui.shared.gui_items.processors.processors.Processor - **INHERITS** -> __builtin__.object (Runtime class __bases__)
- last_stand.gui.shared.gui_items.processors.processors.Processor - **DECLARES_METHOD** -> last_stand.gui.shared.gui_items.processors.processors.Processor.getPluginsByType (Runtime class dictionary)
- last_stand.gui.shared.gui_items.processors.processors.Processor - **DECLARES_METHOD** -> last_stand.gui.shared.gui_items.processors.processors.Processor._Processor__validate (Runtime class dictionary)
- last_stand.gui.shared.gui_items.processors.processors.Processor - **DECLARES_METHOD** -> last_stand.gui.shared.gui_items.processors.processors.Processor._request (Runtime class dictionary)
- last_stand.gui.shared.gui_items.processors.processors.Processor - **DECLARES_METHOD** -> last_stand.gui.shared.gui_items.processors.processors.Processor._lockedVehicleHandler (Runtime class dictionary)
- last_stand.gui.shared.gui_items.processors.processors.Processor - **DECLARES_METHOD** -> last_stand.gui.shared.gui_items.processors.processors.Processor.addPlugin (Runtime class dictionary)
- last_stand.gui.shared.gui_items.processors.processors.Processor - **DECLARES_METHOD** -> last_stand.gui.shared.gui_items.processors.processors.Processor._successHandler (Runtime class dictionary)
- last_stand.gui.shared.gui_items.processors.processors.Processor - **DECLARES_METHOD** -> last_stand.gui.shared.gui_items.processors.processors.Processor._errorHandler (Runtime class dictionary)
- last_stand.gui.shared.gui_items.processors.processors.Processor - **DECLARES_METHOD** -> last_stand.gui.shared.gui_items.processors.processors.Processor.request (Runtime class dictionary)
- last_stand.gui.shared.gui_items.processors.processors.Processor - **DECLARES_METHOD** -> last_stand.gui.shared.gui_items.processors.processors.Processor.addPlugins (Runtime class dictionary)
- last_stand.gui.shared.gui_items.processors.processors.Processor - **DECLARES_METHOD** -> last_stand.gui.shared.gui_items.processors.processors.Processor._Processor__confirm (Runtime class dictionary)
- last_stand.gui.shared.gui_items.processors.processors.Processor - **DECLARES_METHOD** -> last_stand.gui.shared.gui_items.processors.processors.Processor._getResCodeHandler (Runtime class dictionary)
- last_stand.gui.shared.gui_items.processors.processors.Processor - **DECLARES_METHOD** -> last_stand.gui.shared.gui_items.processors.processors.Processor._response (Runtime class dictionary)
- last_stand.gui.shared.gui_items.processors.processors.Money - **INHERITS** -> __builtin__.object (Runtime class __bases__)
- last_stand.gui.shared.gui_items.processors.processors.Money - **DECLARES_PROPERTY** -> last_stand.gui.shared.gui_items.processors.processors.Money.gold (Runtime property descriptor)
- last_stand.gui.shared.gui_items.processors.processors.Money - **DECLARES_METHOD** -> last_stand.gui.shared.gui_items.processors.processors.Money.getShortage (Runtime class dictionary)
- last_stand.gui.shared.gui_items.processors.processors.Money - **DECLARES_METHOD** -> last_stand.gui.shared.gui_items.processors.processors.Money.replace (Runtime class dictionary)
- last_stand.gui.shared.gui_items.processors.processors.Money - **DECLARES_METHOD** -> last_stand.gui.shared.gui_items.processors.processors.Money._setValue (Runtime class dictionary)
- last_stand.gui.shared.gui_items.processors.processors.Money - **DECLARES_METHOD** -> last_stand.gui.shared.gui_items.processors.processors.Money.apply (Runtime class dictionary)
- last_stand.gui.shared.gui_items.processors.processors.Money - **DECLARES_PROPERTY** -> last_stand.gui.shared.gui_items.processors.processors.Money.eventCoin (Runtime property descriptor)
- last_stand.gui.shared.gui_items.processors.processors.Money - **DECLARES_PROPERTY** -> last_stand.gui.shared.gui_items.processors.processors.Money.equipCoin (Runtime property descriptor)
- last_stand.gui.shared.gui_items.processors.processors.Money - **DECLARES_METHOD** -> last_stand.gui.shared.gui_items.processors.processors.Money.iterallitems (Runtime class dictionary)
- last_stand.gui.shared.gui_items.processors.processors.Money - **DECLARES_METHOD** -> last_stand.gui.shared.gui_items.processors.processors.Money.getNegative (Runtime class dictionary)
- last_stand.gui.shared.gui_items.processors.processors.Money - **DECLARES_METHOD** -> last_stand.gui.shared.gui_items.processors.processors.Money.toMoneyTuple (Runtime class dictionary)
- last_stand.gui.shared.gui_items.processors.processors.Money - **DECLARES_METHOD** -> last_stand.gui.shared.gui_items.processors.processors.Money.hasMoney (Runtime class dictionary)
- last_stand.gui.shared.gui_items.processors.processors.Money - **DECLARES_METHOD** -> last_stand.gui.shared.gui_items.processors.processors.Money.get (Runtime class dictionary)
- last_stand.gui.shared.gui_items.processors.processors.Money - **DECLARES_PROPERTY** -> last_stand.gui.shared.gui_items.processors.processors.Money.bpcoin (Runtime property descriptor)
- last_stand.gui.shared.gui_items.processors.processors.Money - **DECLARES_METHOD** -> last_stand.gui.shared.gui_items.processors.processors.Money.replaceAll (Runtime class dictionary)
- last_stand.gui.shared.gui_items.processors.processors.Money - **DECLARES_METHOD** -> last_stand.gui.shared.gui_items.processors.processors.Money.iteritems (Runtime class dictionary)
- last_stand.gui.shared.gui_items.processors.processors.Money - **DECLARES_METHOD** -> last_stand.gui.shared.gui_items.processors.processors.Money.copy (Runtime class dictionary)
- last_stand.gui.shared.gui_items.processors.processors.Money - **DECLARES_PROPERTY** -> last_stand.gui.shared.gui_items.processors.processors.Money.crystal (Runtime property descriptor)
- last_stand.gui.shared.gui_items.processors.processors.Money - **DECLARES_METHOD** -> last_stand.gui.shared.gui_items.processors.processors.Money._Money__getCurrenciesIterator (Runtime class dictionary)
- last_stand.gui.shared.gui_items.processors.processors.Money - **DECLARES_METHOD** -> last_stand.gui.shared.gui_items.processors.processors.Money.getPositive (Runtime class dictionary)
- last_stand.gui.shared.gui_items.processors.processors.Money - **DECLARES_METHOD** -> last_stand.gui.shared.gui_items.processors.processors.Money.toAbs (Runtime class dictionary)
- last_stand.gui.shared.gui_items.processors.processors.Money - **DECLARES_METHOD** -> last_stand.gui.shared.gui_items.processors.processors.Money.getCurrency (Runtime class dictionary)
- last_stand.gui.shared.gui_items.processors.processors.Money - **DECLARES_METHOD** -> last_stand.gui.shared.gui_items.processors.processors.Money.isDefined (Runtime class dictionary)
- last_stand.gui.shared.gui_items.processors.processors.Money - **DECLARES_METHOD** -> last_stand.gui.shared.gui_items.processors.processors.Money.makeFromMoneyTuple (Runtime class dictionary)
- last_stand.gui.shared.gui_items.processors.processors.Money - **DECLARES_METHOD** -> last_stand.gui.shared.gui_items.processors.processors.Money.makeMoney (Runtime class dictionary)
- last_stand.gui.shared.gui_items.processors.processors.Money - **DECLARES_METHOD** -> last_stand.gui.shared.gui_items.processors.processors.Money.isCompound (Runtime class dictionary)
- last_stand.gui.shared.gui_items.processors.processors.Money - **DECLARES_METHOD** -> last_stand.gui.shared.gui_items.processors.processors.Money.extractMoneyDict (Runtime class dictionary)
- last_stand.gui.shared.gui_items.processors.processors.Money - **DECLARES_METHOD** -> last_stand.gui.shared.gui_items.processors.processors.Money._Money__convert (Runtime class dictionary)
- last_stand.gui.shared.gui_items.processors.processors.Money - **DECLARES_METHOD** -> last_stand.gui.shared.gui_items.processors.processors.Money.isSet (Runtime class dictionary)
- last_stand.gui.shared.gui_items.processors.processors.Money - **DECLARES_PROPERTY** -> last_stand.gui.shared.gui_items.processors.processors.Money.currencies (Runtime property descriptor)
- last_stand.gui.shared.gui_items.processors.processors.Money - **DECLARES_METHOD** -> last_stand.gui.shared.gui_items.processors.processors.Money.exchange (Runtime class dictionary)
- last_stand.gui.shared.gui_items.processors.processors.Money - **DECLARES_METHOD** -> last_stand.gui.shared.gui_items.processors.processors.Money.makeFrom (Runtime class dictionary)
- last_stand.gui.shared.gui_items.processors.processors.Money - **DECLARES_METHOD** -> last_stand.gui.shared.gui_items.processors.processors.Money.isCurrencyDefined (Runtime class dictionary)
- last_stand.gui.shared.gui_items.processors.processors.Money - **DECLARES_METHOD** -> last_stand.gui.shared.gui_items.processors.processors.Money._copy (Runtime class dictionary)
- last_stand.gui.shared.gui_items.processors.processors.Money - **DECLARES_METHOD** -> last_stand.gui.shared.gui_items.processors.processors.Money.toNonNegative (Runtime class dictionary)
- last_stand.gui.shared.gui_items.processors.processors.Money - **DECLARES_METHOD** -> last_stand.gui.shared.gui_items.processors.processors.Money.toDictsList (Runtime class dictionary)
- last_stand.gui.shared.gui_items.processors.processors.Money - **DECLARES_METHOD** -> last_stand.gui.shared.gui_items.processors.processors.Money.toSignDict (Runtime class dictionary)
- last_stand.gui.shared.gui_items.processors.processors.Money - **DECLARES_METHOD** -> last_stand.gui.shared.gui_items.processors.processors.Money.getSetCurrencies (Runtime class dictionary)
- last_stand.gui.shared.gui_items.processors.processors.Money - **DECLARES_PROPERTY** -> last_stand.gui.shared.gui_items.processors.processors.Money.credits (Runtime property descriptor)
- last_stand.gui.shared.gui_items.processors.processors.Money - **DECLARES_METHOD** -> last_stand.gui.shared.gui_items.processors.processors.Money.items (Runtime class dictionary)
- last_stand.gui.shared.gui_items.processors.processors.Money - **DECLARES_METHOD** -> last_stand.gui.shared.gui_items.processors.processors.Money.toDict (Runtime class dictionary)
- last_stand.gui.shared.gui_items.processors.processors.Money - **DECLARES_METHOD** -> last_stand.gui.shared.gui_items.processors.processors.Money.getSignValue (Runtime class dictionary)
- last_stand.gui.shared.gui_items.processors.processors.OpenArtefactProcessor - **INHERITS** -> gui.shared.gui_items.processors.Processor (Runtime class __bases__)
- last_stand.gui.shared.gui_items.processors.processors.OpenArtefactProcessor - **DECLARES_METHOD** -> last_stand.gui.shared.gui_items.processors.processors.OpenArtefactProcessor._request (Runtime class dictionary)
- last_stand.gui.shared.gui_items.processors.processors.OpenArtefactProcessor - **DECLARES_METHOD** -> last_stand.gui.shared.gui_items.processors.processors.OpenArtefactProcessor._errorHandler (Runtime class dictionary)
- last_stand.gui.shared.gui_items.processors.processors.OpenArtefactProcessor - **DECLARES_METHOD** -> last_stand.gui.shared.gui_items.processors.processors.OpenArtefactProcessor.MSG_KEY (Runtime class dictionary)
- last_stand.gui.shared.gui_items.processors.processors.BuyBundleProcessor - **INHERITS** -> gui.shared.gui_items.processors.Processor (Runtime class __bases__)
- last_stand.gui.shared.gui_items.processors.processors.BuyBundleProcessor - **DECLARES_METHOD** -> last_stand.gui.shared.gui_items.processors.processors.BuyBundleProcessor._successHandler (Runtime class dictionary)
- last_stand.gui.shared.gui_items.processors.processors.BuyBundleProcessor - **DECLARES_METHOD** -> last_stand.gui.shared.gui_items.processors.processors.BuyBundleProcessor._request (Runtime class dictionary)
- last_stand.gui.shared.gui_items.processors.processors.BuyBundleProcessor - **DECLARES_METHOD** -> last_stand.gui.shared.gui_items.processors.processors.BuyBundleProcessor._errorHandler (Runtime class dictionary)
- last_stand.gui.shared.gui_items.processors.processors.BuyBundleProcessor - **DECLARES_METHOD** -> last_stand.gui.shared.gui_items.processors.processors.BuyBundleProcessor._BuyBundleProcessor__pushSuccessMessage (Runtime class dictionary)
- last_stand.gui.shared.gui_items.processors.processors.BuyBundleProcessor - **DECLARES_METHOD** -> last_stand.gui.shared.gui_items.processors.processors.BuyBundleProcessor.MSG_KEY (Runtime class dictionary)
- last_stand.gui.shared.gui_items.processors.processors.MoneyValidator - **INHERITS** -> gui.shared.gui_items.processors.plugins.SyncValidator (Runtime class __bases__)
- last_stand.gui.shared.gui_items.processors.processors.MoneyValidator - **DECLARES_METHOD** -> last_stand.gui.shared.gui_items.processors.processors.MoneyValidator._validate (Runtime class dictionary)
- last_stand.gui.shared.gui_items.processors.processors - **IMPORTS** -> gui.impl.backport (Runtime module namespace reference)
- last_stand.gui.shared.gui_items.processors.processors - **IMPORTS** -> gui.SystemMessages (Runtime module namespace reference)
- last_stand.gui.shared.gui_items.processors.processors.NotificationPriorityLevel - **INHERITS** -> __builtin__.object (Runtime class __bases__)
- last_stand.gui.shared.gui_items.processors.processors.NotificationPriorityLevel - **DECLARES_METHOD** -> last_stand.gui.shared.gui_items.processors.processors.NotificationPriorityLevel.convertFromNC (Runtime class dictionary)
- last_stand.gui.shared.gui_items.processors.processors.CheckArtefact - **INHERITS** -> gui.shared.gui_items.processors.plugins.SyncValidator (Runtime class __bases__)
- last_stand.gui.shared.gui_items.processors.processors.CheckArtefact - **DECLARES_METHOD** -> last_stand.gui.shared.gui_items.processors.processors.CheckArtefact._validate (Runtime class dictionary)
- last_stand.gui.shared.gui_items.processors.processors - **IMPORTS** -> BigWorld (Runtime module namespace reference)