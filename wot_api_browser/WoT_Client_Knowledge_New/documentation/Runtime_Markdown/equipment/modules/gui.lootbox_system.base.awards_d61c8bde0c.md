# gui.lootbox_system.base.awards

- **Source:** REPL
- **Source Status:** CONFIRMED
- **Topic:** Equipment and Consumables
- **Identifier:** REPL://module/gui.lootbox_system.base.awards
- **Objects:** 63
- **Updated:** 2026-12-02 11:14:30

## Objects

### gui.lootbox_system.base.awards

- Type: module
- Evidence Levels: CONFIRMED

**Representation:**

scripts/client/gui/lootbox_system/base/awards.pyc

**Attributes and Metadata (JSON):**

{
  "attribute_count": 21, 
  "attribute_names": [
    "Currency", 
    "IItemsCache", 
    "Money", 
    "ZERO_MONEY", 
    "_addLockedStyleForVehicle", 
    "_getCompensationValue", 
    "_logger", 
    "absolute_import", 
    "addCompensation", 
    "dependency", 
    "getCustomizationItem", 
    "logging", 
    "preformatRewardsInfo", 
    "viewitems", 
    "viewvalues"
  ]
}

**Additional Topics:** User Interface, Platform and System Integration

### gui.lootbox_system.base.awards.Currency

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

**Additional Topics:** User Interface, Platform and System Integration, Progression and Economy

### gui.lootbox_system.base.awards.Currency.convertExternal

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (cls, **kwargs)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.lootbox_system.base.awards.Currency"
}

**Additional Topics:** User Interface, Localization and Text, Platform and System Integration, Progression and Economy

### gui.lootbox_system.base.awards.Currency.currencyExternalName

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (cls, currencyName)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.lootbox_system.base.awards.Currency"
}

**Additional Topics:** User Interface, Platform and System Integration, Progression and Economy

### gui.lootbox_system.base.awards.Currency.currencyInternalName

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (cls, currencyName)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.lootbox_system.base.awards.Currency"
}

**Additional Topics:** User Interface, Platform and System Integration, Progression and Economy

### gui.lootbox_system.base.awards.IItemsCache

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

**Additional Topics:** User Interface, Platform and System Integration

### gui.lootbox_system.base.awards.IItemsCache.compatVehiclesCache

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.lootbox_system.base.awards.IItemsCache"
}

**Additional Topics:** User Interface, Platform and System Integration, Vehicles

### gui.lootbox_system.base.awards.IItemsCache.fini

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.lootbox_system.base.awards.IItemsCache"
}

**Additional Topics:** User Interface, Platform and System Integration

### gui.lootbox_system.base.awards.IItemsCache.init

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.lootbox_system.base.awards.IItemsCache"
}

**Additional Topics:** User Interface, Platform and System Integration

### gui.lootbox_system.base.awards.IItemsCache.items

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.lootbox_system.base.awards.IItemsCache"
}

**Additional Topics:** User Interface, Platform and System Integration

### gui.lootbox_system.base.awards.IItemsCache.onDisconnected

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.lootbox_system.base.awards.IItemsCache"
}

**Additional Topics:** User Interface, Platform and System Integration

### gui.lootbox_system.base.awards.IItemsCache.update

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.lootbox_system.base.awards.IItemsCache"
}

**Additional Topics:** User Interface, Platform and System Integration

### gui.lootbox_system.base.awards.IItemsCache.waitForSync

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.lootbox_system.base.awards.IItemsCache"
}

**Additional Topics:** Client-Server Communication, User Interface, Platform and System Integration

### gui.lootbox_system.base.awards.Money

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

### gui.lootbox_system.base.awards.Money._Money__convert

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, function, other)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.lootbox_system.base.awards.Money"
}

**Additional Topics:** User Interface, Platform and System Integration

### gui.lootbox_system.base.awards.Money._Money__getCurrenciesIterator

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.lootbox_system.base.awards.Money"
}

**Additional Topics:** User Interface, Platform and System Integration

### gui.lootbox_system.base.awards.Money._copy

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (cls, **values)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.lootbox_system.base.awards.Money"
}

**Additional Topics:** User Interface, Platform and System Integration

### gui.lootbox_system.base.awards.Money._setValue

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (cls, values, currency, value)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.lootbox_system.base.awards.Money"
}

**Additional Topics:** User Interface, Platform and System Integration

### gui.lootbox_system.base.awards.Money.apply

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, formatter)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.lootbox_system.base.awards.Money"
}

**Additional Topics:** User Interface, Platform and System Integration

### gui.lootbox_system.base.awards.Money.bpcoin

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.lootbox_system.base.awards.Money"
}

**Additional Topics:** User Interface, Platform and System Integration

### gui.lootbox_system.base.awards.Money.copy

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.lootbox_system.base.awards.Money"
}

**Additional Topics:** User Interface, Platform and System Integration

### gui.lootbox_system.base.awards.Money.credits

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.lootbox_system.base.awards.Money"
}

**Additional Topics:** User Interface, Platform and System Integration, Progression and Economy

### gui.lootbox_system.base.awards.Money.crystal

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.lootbox_system.base.awards.Money"
}

**Additional Topics:** User Interface, Platform and System Integration

### gui.lootbox_system.base.awards.Money.currencies

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.lootbox_system.base.awards.Money"
}

**Additional Topics:** User Interface, Platform and System Integration

### gui.lootbox_system.base.awards.Money.equipCoin

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.lootbox_system.base.awards.Money"
}

**Additional Topics:** User Interface, Platform and System Integration

### gui.lootbox_system.base.awards.Money.eventCoin

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.lootbox_system.base.awards.Money"
}

**Additional Topics:** Events and Handlers, User Interface, Platform and System Integration

### gui.lootbox_system.base.awards.Money.exchange

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.lootbox_system.base.awards.Money"
}

**Additional Topics:** User Interface, Platform and System Integration

### gui.lootbox_system.base.awards.Money.extractMoneyDict

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (cls, data)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.lootbox_system.base.awards.Money"
}

**Additional Topics:** User Interface, Platform and System Integration

### gui.lootbox_system.base.awards.Money.get

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.lootbox_system.base.awards.Money"
}

**Additional Topics:** User Interface, Platform and System Integration

### gui.lootbox_system.base.awards.Money.getCurrency

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.lootbox_system.base.awards.Money"
}

**Additional Topics:** User Interface, Platform and System Integration, Progression and Economy

### gui.lootbox_system.base.awards.Money.getNegative

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.lootbox_system.base.awards.Money"
}

**Additional Topics:** User Interface, Platform and System Integration

### gui.lootbox_system.base.awards.Money.getPositive

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.lootbox_system.base.awards.Money"
}

**Additional Topics:** User Interface, Platform and System Integration

### gui.lootbox_system.base.awards.Money.getSetCurrencies

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.lootbox_system.base.awards.Money"
}

**Additional Topics:** User Interface, Platform and System Integration

### gui.lootbox_system.base.awards.Money.getShortage

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, price)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.lootbox_system.base.awards.Money"
}

**Additional Topics:** User Interface, Platform and System Integration

### gui.lootbox_system.base.awards.Money.getSignValue

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, currency)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.lootbox_system.base.awards.Money"
}

**Additional Topics:** User Interface, Platform and System Integration

### gui.lootbox_system.base.awards.Money.gold

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.lootbox_system.base.awards.Money"
}

**Additional Topics:** User Interface, Platform and System Integration

### gui.lootbox_system.base.awards.Money.hasMoney

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (cls, data)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.lootbox_system.base.awards.Money"
}

**Additional Topics:** User Interface, Platform and System Integration

### gui.lootbox_system.base.awards.Money.isCompound

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.lootbox_system.base.awards.Money"
}

**Additional Topics:** User Interface, Platform and System Integration

### gui.lootbox_system.base.awards.Money.isCurrencyDefined

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, currency)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.lootbox_system.base.awards.Money"
}

**Additional Topics:** User Interface, Platform and System Integration, Progression and Economy

### gui.lootbox_system.base.awards.Money.isDefined

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.lootbox_system.base.awards.Money"
}

**Additional Topics:** User Interface, Platform and System Integration

### gui.lootbox_system.base.awards.Money.isSet

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, currency)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.lootbox_system.base.awards.Money"
}

**Additional Topics:** User Interface, Platform and System Integration

### gui.lootbox_system.base.awards.Money.items

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.lootbox_system.base.awards.Money"
}

**Additional Topics:** User Interface, Platform and System Integration

### gui.lootbox_system.base.awards.Money.iterallitems

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.lootbox_system.base.awards.Money"
}

**Additional Topics:** User Interface, Platform and System Integration

### gui.lootbox_system.base.awards.Money.iteritems

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.lootbox_system.base.awards.Money"
}

**Additional Topics:** User Interface, Platform and System Integration

### gui.lootbox_system.base.awards.Money.makeFrom

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (cls, currency, value)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.lootbox_system.base.awards.Money"
}

**Additional Topics:** User Interface, Platform and System Integration

### gui.lootbox_system.base.awards.Money.makeFromMoneyTuple

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (cls, moneyTuple)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.lootbox_system.base.awards.Money"
}

**Additional Topics:** User Interface, Platform and System Integration

### gui.lootbox_system.base.awards.Money.makeMoney

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (cls, data)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.lootbox_system.base.awards.Money"
}

**Additional Topics:** User Interface, Platform and System Integration

### gui.lootbox_system.base.awards.Money.replace

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, currency, value)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.lootbox_system.base.awards.Money"
}

**Additional Topics:** User Interface, Platform and System Integration

### gui.lootbox_system.base.awards.Money.replaceAll

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, values)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.lootbox_system.base.awards.Money"
}

**Additional Topics:** User Interface, Platform and System Integration

### gui.lootbox_system.base.awards.Money.toAbs

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.lootbox_system.base.awards.Money"
}

**Additional Topics:** User Interface, Platform and System Integration

### gui.lootbox_system.base.awards.Money.toDict

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.lootbox_system.base.awards.Money"
}

**Additional Topics:** User Interface, Platform and System Integration

### gui.lootbox_system.base.awards.Money.toDictsList

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.lootbox_system.base.awards.Money"
}

**Additional Topics:** User Interface, Platform and System Integration

### gui.lootbox_system.base.awards.Money.toMoneyTuple

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.lootbox_system.base.awards.Money"
}

**Additional Topics:** User Interface, Platform and System Integration

### gui.lootbox_system.base.awards.Money.toNonNegative

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.lootbox_system.base.awards.Money"
}

**Additional Topics:** User Interface, Platform and System Integration

### gui.lootbox_system.base.awards.Money.toSignDict

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.lootbox_system.base.awards.Money"
}

**Additional Topics:** User Interface, Platform and System Integration

### gui.lootbox_system.base.awards._addLockedStyleForVehicle

- Type: function
- Evidence Levels: CONFIRMED
- Signature: (*args, **kwargs)

**Attributes and Metadata (JSON):**

{
  "callable": true
}

**Additional Topics:** Vehicle Customization, User Interface, Platform and System Integration, Vehicles

### gui.lootbox_system.base.awards._getCompensationValue

- Type: function
- Evidence Levels: CONFIRMED
- Signature: (vehicles)

**Attributes and Metadata (JSON):**

{
  "callable": true
}

**Additional Topics:** User Interface, Platform and System Integration

### gui.lootbox_system.base.awards._logger

- Type: runtime_instance
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "attribute_count": 8, 
  "attribute_names": [
    {
      "name": "disabled", 
      "type": "__builtin__.int"
    }, 
    {
      "name": "manager", 
      "type": "logging.Manager"
    }, 
    {
      "name": "propagate", 
      "type": "__builtin__.int"
    }, 
    {
      "name": "name", 
      "type": "__builtin__.str"
    }, 
    {
      "name": "filters", 
      "type": "__builtin__.list"
    }, 
    {
      "name": "handlers", 
      "type": "__builtin__.list"
    }, 
    {
      "name": "parent", 
      "type": "BWLogging.BWLogger"
    }, 
    {
      "name": "level", 
      "type": "__builtin__.int"
    }
  ], 
  "class": "BWLogging.BWLogger"
}

**Additional Topics:** User Interface, Logging and Diagnostics, Platform and System Integration

### gui.lootbox_system.base.awards.addCompensation

- Type: function
- Evidence Levels: CONFIRMED
- Signature: (*args, **kwargs)

**Attributes and Metadata (JSON):**

{
  "callable": true
}

**Additional Topics:** User Interface, Platform and System Integration

### gui.lootbox_system.base.awards.getCustomizationItem

- Type: function
- Evidence Levels: CONFIRMED
- Signature: (itemId, customizationName)

**Attributes and Metadata (JSON):**

{
  "callable": true
}

**Additional Topics:** Vehicle Customization, User Interface, Hangar and Garage, Platform and System Integration

### gui.lootbox_system.base.awards.preformatRewardsInfo

- Type: function
- Evidence Levels: CONFIRMED
- Signature: (rewards)

**Attributes and Metadata (JSON):**

{
  "callable": true
}

**Additional Topics:** User Interface, Platform and System Integration, Progression and Economy

### gui.lootbox_system.base.awards.viewitems

- Type: function
- Evidence Levels: CONFIRMED
- Signature: (obj, **kwargs)

**Attributes and Metadata (JSON):**

{
  "callable": true
}

**Additional Topics:** User Interface, Platform and System Integration

### gui.lootbox_system.base.awards.viewvalues

- Type: function
- Evidence Levels: CONFIRMED
- Signature: (obj, **kwargs)

**Attributes and Metadata (JSON):**

{
  "callable": true
}

**Additional Topics:** User Interface, Platform and System Integration

## Relationships

- gui.lootbox_system.base.awards - **IMPORTS** -> logging (Runtime module namespace reference)
- gui.lootbox_system.base.awards - **IMPORTS** -> helpers.dependency (Runtime module namespace reference)
- gui.lootbox_system.base.awards.Money - **INHERITS** -> __builtin__.object (Runtime class __bases__)
- gui.lootbox_system.base.awards.Money - **DECLARES_PROPERTY** -> gui.lootbox_system.base.awards.Money.gold (Runtime property descriptor)
- gui.lootbox_system.base.awards.Money - **DECLARES_METHOD** -> gui.lootbox_system.base.awards.Money.getShortage (Runtime class dictionary)
- gui.lootbox_system.base.awards.Money - **DECLARES_METHOD** -> gui.lootbox_system.base.awards.Money.replace (Runtime class dictionary)
- gui.lootbox_system.base.awards.Money - **DECLARES_METHOD** -> gui.lootbox_system.base.awards.Money._setValue (Runtime class dictionary)
- gui.lootbox_system.base.awards.Money - **DECLARES_METHOD** -> gui.lootbox_system.base.awards.Money.apply (Runtime class dictionary)
- gui.lootbox_system.base.awards.Money - **DECLARES_PROPERTY** -> gui.lootbox_system.base.awards.Money.eventCoin (Runtime property descriptor)
- gui.lootbox_system.base.awards.Money - **DECLARES_PROPERTY** -> gui.lootbox_system.base.awards.Money.equipCoin (Runtime property descriptor)
- gui.lootbox_system.base.awards.Money - **DECLARES_METHOD** -> gui.lootbox_system.base.awards.Money.iterallitems (Runtime class dictionary)
- gui.lootbox_system.base.awards.Money - **DECLARES_METHOD** -> gui.lootbox_system.base.awards.Money.getNegative (Runtime class dictionary)
- gui.lootbox_system.base.awards.Money - **DECLARES_METHOD** -> gui.lootbox_system.base.awards.Money.toMoneyTuple (Runtime class dictionary)
- gui.lootbox_system.base.awards.Money - **DECLARES_METHOD** -> gui.lootbox_system.base.awards.Money.hasMoney (Runtime class dictionary)
- gui.lootbox_system.base.awards.Money - **DECLARES_METHOD** -> gui.lootbox_system.base.awards.Money.get (Runtime class dictionary)
- gui.lootbox_system.base.awards.Money - **DECLARES_PROPERTY** -> gui.lootbox_system.base.awards.Money.bpcoin (Runtime property descriptor)
- gui.lootbox_system.base.awards.Money - **DECLARES_METHOD** -> gui.lootbox_system.base.awards.Money.replaceAll (Runtime class dictionary)
- gui.lootbox_system.base.awards.Money - **DECLARES_METHOD** -> gui.lootbox_system.base.awards.Money.iteritems (Runtime class dictionary)
- gui.lootbox_system.base.awards.Money - **DECLARES_METHOD** -> gui.lootbox_system.base.awards.Money.copy (Runtime class dictionary)
- gui.lootbox_system.base.awards.Money - **DECLARES_PROPERTY** -> gui.lootbox_system.base.awards.Money.crystal (Runtime property descriptor)
- gui.lootbox_system.base.awards.Money - **DECLARES_METHOD** -> gui.lootbox_system.base.awards.Money._Money__getCurrenciesIterator (Runtime class dictionary)
- gui.lootbox_system.base.awards.Money - **DECLARES_METHOD** -> gui.lootbox_system.base.awards.Money.getPositive (Runtime class dictionary)
- gui.lootbox_system.base.awards.Money - **DECLARES_METHOD** -> gui.lootbox_system.base.awards.Money.toAbs (Runtime class dictionary)
- gui.lootbox_system.base.awards.Money - **DECLARES_METHOD** -> gui.lootbox_system.base.awards.Money.getCurrency (Runtime class dictionary)
- gui.lootbox_system.base.awards.Money - **DECLARES_METHOD** -> gui.lootbox_system.base.awards.Money.isDefined (Runtime class dictionary)
- gui.lootbox_system.base.awards.Money - **DECLARES_METHOD** -> gui.lootbox_system.base.awards.Money.makeFromMoneyTuple (Runtime class dictionary)
- gui.lootbox_system.base.awards.Money - **DECLARES_METHOD** -> gui.lootbox_system.base.awards.Money.makeMoney (Runtime class dictionary)
- gui.lootbox_system.base.awards.Money - **DECLARES_METHOD** -> gui.lootbox_system.base.awards.Money.isCompound (Runtime class dictionary)
- gui.lootbox_system.base.awards.Money - **DECLARES_METHOD** -> gui.lootbox_system.base.awards.Money.extractMoneyDict (Runtime class dictionary)
- gui.lootbox_system.base.awards.Money - **DECLARES_METHOD** -> gui.lootbox_system.base.awards.Money._Money__convert (Runtime class dictionary)
- gui.lootbox_system.base.awards.Money - **DECLARES_METHOD** -> gui.lootbox_system.base.awards.Money.isSet (Runtime class dictionary)
- gui.lootbox_system.base.awards.Money - **DECLARES_PROPERTY** -> gui.lootbox_system.base.awards.Money.currencies (Runtime property descriptor)
- gui.lootbox_system.base.awards.Money - **DECLARES_METHOD** -> gui.lootbox_system.base.awards.Money.exchange (Runtime class dictionary)
- gui.lootbox_system.base.awards.Money - **DECLARES_METHOD** -> gui.lootbox_system.base.awards.Money.makeFrom (Runtime class dictionary)
- gui.lootbox_system.base.awards.Money - **DECLARES_METHOD** -> gui.lootbox_system.base.awards.Money.isCurrencyDefined (Runtime class dictionary)
- gui.lootbox_system.base.awards.Money - **DECLARES_METHOD** -> gui.lootbox_system.base.awards.Money._copy (Runtime class dictionary)
- gui.lootbox_system.base.awards.Money - **DECLARES_METHOD** -> gui.lootbox_system.base.awards.Money.toNonNegative (Runtime class dictionary)
- gui.lootbox_system.base.awards.Money - **DECLARES_METHOD** -> gui.lootbox_system.base.awards.Money.toDictsList (Runtime class dictionary)
- gui.lootbox_system.base.awards.Money - **DECLARES_METHOD** -> gui.lootbox_system.base.awards.Money.toSignDict (Runtime class dictionary)
- gui.lootbox_system.base.awards.Money - **DECLARES_METHOD** -> gui.lootbox_system.base.awards.Money.getSetCurrencies (Runtime class dictionary)
- gui.lootbox_system.base.awards.Money - **DECLARES_PROPERTY** -> gui.lootbox_system.base.awards.Money.credits (Runtime property descriptor)
- gui.lootbox_system.base.awards.Money - **DECLARES_METHOD** -> gui.lootbox_system.base.awards.Money.items (Runtime class dictionary)
- gui.lootbox_system.base.awards.Money - **DECLARES_METHOD** -> gui.lootbox_system.base.awards.Money.toDict (Runtime class dictionary)
- gui.lootbox_system.base.awards.Money - **DECLARES_METHOD** -> gui.lootbox_system.base.awards.Money.getSignValue (Runtime class dictionary)
- gui.lootbox_system.base.awards - **EXPOSES_RUNTIME_INSTANCE** -> BWLogging.BWLogger (Instance found in module global namespace)
- gui.lootbox_system.base.awards.Currency - **INHERITS** -> shared_utils.CONST_CONTAINER (Runtime class __bases__)
- gui.lootbox_system.base.awards.Currency - **DECLARES_METHOD** -> gui.lootbox_system.base.awards.Currency.currencyExternalName (Runtime class dictionary)
- gui.lootbox_system.base.awards.Currency - **DECLARES_METHOD** -> gui.lootbox_system.base.awards.Currency.currencyInternalName (Runtime class dictionary)
- gui.lootbox_system.base.awards.Currency - **DECLARES_METHOD** -> gui.lootbox_system.base.awards.Currency.convertExternal (Runtime class dictionary)
- gui.lootbox_system.base.awards.IItemsCache - **INHERITS** -> skeletons.gui.shared.utils.requesters.IRequester (Runtime class __bases__)
- gui.lootbox_system.base.awards.IItemsCache - **DECLARES_PROPERTY** -> gui.lootbox_system.base.awards.IItemsCache.waitForSync (Runtime property descriptor)
- gui.lootbox_system.base.awards.IItemsCache - **DECLARES_PROPERTY** -> gui.lootbox_system.base.awards.IItemsCache.items (Runtime property descriptor)
- gui.lootbox_system.base.awards.IItemsCache - **DECLARES_PROPERTY** -> gui.lootbox_system.base.awards.IItemsCache.compatVehiclesCache (Runtime property descriptor)
- gui.lootbox_system.base.awards.IItemsCache - **DECLARES_METHOD** -> gui.lootbox_system.base.awards.IItemsCache.update (Runtime class dictionary)
- gui.lootbox_system.base.awards.IItemsCache - **DECLARES_METHOD** -> gui.lootbox_system.base.awards.IItemsCache.fini (Runtime class dictionary)
- gui.lootbox_system.base.awards.IItemsCache - **DECLARES_METHOD** -> gui.lootbox_system.base.awards.IItemsCache.init (Runtime class dictionary)
- gui.lootbox_system.base.awards.IItemsCache - **DECLARES_METHOD** -> gui.lootbox_system.base.awards.IItemsCache.onDisconnected (Runtime class dictionary)