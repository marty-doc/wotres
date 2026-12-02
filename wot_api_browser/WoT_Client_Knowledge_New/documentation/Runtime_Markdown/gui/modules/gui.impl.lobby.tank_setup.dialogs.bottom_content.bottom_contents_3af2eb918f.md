# gui.impl.lobby.tank_setup.dialogs.bottom_content.bottom_contents

- **Source:** REPL
- **Source Status:** CONFIRMED
- **Topic:** User Interface
- **Identifier:** REPL://module/gui.impl.lobby.tank_setup.dialogs.bottom_content.bottom_contents
- **Objects:** 83
- **Updated:** 2026-12-02 11:13:27

## Objects

### gui.impl.lobby.tank_setup.dialogs.bottom_content.bottom_contents

- Type: module
- Evidence Levels: CONFIRMED

**Representation:**

scripts/client/gui/impl/lobby/tank_setup/dialogs/bottom_content/bottom_contents.pyc

**Attributes and Metadata (JSON):**

{
  "attribute_count": 18, 
  "attribute_names": [
    "AmmunitionBuyBottomContent", 
    "BaseDealPanel", 
    "BaseSubModelView", 
    "BuyPriceModelBuilder", 
    "IItemsCache", 
    "Money", 
    "NeedRepairBottomContent", 
    "PriceBottomContent", 
    "VehicleAutoRepairProcessor", 
    "canBuyWithGoldExchange", 
    "decorators", 
    "dependency"
  ]
}

**Additional Topics:** Equipment and Consumables, Vehicles

### gui.impl.lobby.tank_setup.dialogs.bottom_content.bottom_contents.AmmunitionBuyBottomContent

- Type: class
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "attribute_count": 12, 
  "attribute_names": [
    "_abc_cache", 
    "_abc_negative_cache", 
    "_abc_negative_cache_version", 
    "_abc_registry", 
    "onLoading", 
    "update"
  ], 
  "bases": [
    "gui.impl.common.base_sub_model_view.BaseSubModelView"
  ]
}

**Additional Topics:** Equipment and Consumables, Vehicles

### gui.impl.lobby.tank_setup.dialogs.bottom_content.bottom_contents.AmmunitionBuyBottomContent.onLoading

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, *args, **kwargs)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.tank_setup.dialogs.bottom_content.bottom_contents.AmmunitionBuyBottomContent"
}

**Additional Topics:** Equipment and Consumables, Vehicles

### gui.impl.lobby.tank_setup.dialogs.bottom_content.bottom_contents.AmmunitionBuyBottomContent.update

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.tank_setup.dialogs.bottom_content.bottom_contents.AmmunitionBuyBottomContent"
}

**Additional Topics:** Equipment and Consumables, Vehicles

### gui.impl.lobby.tank_setup.dialogs.bottom_content.bottom_contents.BaseDealPanel

- Type: class
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "attribute_count": 13, 
  "attribute_names": [
    "_IN_STORAGE", 
    "_MONEY", 
    "_ON_VEHICLE_IN_SETUP", 
    "_itemsCache", 
    "_updateDisabled", 
    "addItem", 
    "removeItem", 
    "updateAutoRenewalState", 
    "updateDealPanelPrice"
  ], 
  "bases": [
    "__builtin__.object"
  ]
}

### gui.impl.lobby.tank_setup.dialogs.bottom_content.bottom_contents.BaseDealPanel._updateDisabled

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (cls, prices, dealPanelModel)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.tank_setup.dialogs.bottom_content.bottom_contents.BaseDealPanel"
}

### gui.impl.lobby.tank_setup.dialogs.bottom_content.bottom_contents.BaseDealPanel.addItem

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (cls, vehicle, item, prices)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.tank_setup.dialogs.bottom_content.bottom_contents.BaseDealPanel"
}

### gui.impl.lobby.tank_setup.dialogs.bottom_content.bottom_contents.BaseDealPanel.removeItem

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (cls, item, prices)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.tank_setup.dialogs.bottom_content.bottom_contents.BaseDealPanel"
}

### gui.impl.lobby.tank_setup.dialogs.bottom_content.bottom_contents.BaseDealPanel.updateAutoRenewalState

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (cls, interactor, dealPanelModel)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.tank_setup.dialogs.bottom_content.bottom_contents.BaseDealPanel"
}

### gui.impl.lobby.tank_setup.dialogs.bottom_content.bottom_contents.BaseDealPanel.updateDealPanelPrice

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (cls, vehicle, items, dealPanelModel)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.tank_setup.dialogs.bottom_content.bottom_contents.BaseDealPanel"
}

### gui.impl.lobby.tank_setup.dialogs.bottom_content.bottom_contents.BaseSubModelView

- Type: class
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "attribute_count": 18, 
  "attribute_names": [
    "_abc_cache", 
    "_abc_negative_cache", 
    "_abc_negative_cache_version", 
    "_abc_registry", 
    "_addListeners", 
    "_isLoaded", 
    "_removeListeners", 
    "_viewModel", 
    "finalize", 
    "initialize", 
    "isLoaded", 
    "onLoading", 
    "update"
  ], 
  "bases": [
    "py2to3.patched_typing.Generic", 
    "__builtin__.object"
  ]
}

### gui.impl.lobby.tank_setup.dialogs.bottom_content.bottom_contents.BaseSubModelView._addListeners

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.tank_setup.dialogs.bottom_content.bottom_contents.BaseSubModelView"
}

### gui.impl.lobby.tank_setup.dialogs.bottom_content.bottom_contents.BaseSubModelView._removeListeners

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.tank_setup.dialogs.bottom_content.bottom_contents.BaseSubModelView"
}

### gui.impl.lobby.tank_setup.dialogs.bottom_content.bottom_contents.BaseSubModelView.finalize

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.tank_setup.dialogs.bottom_content.bottom_contents.BaseSubModelView"
}

### gui.impl.lobby.tank_setup.dialogs.bottom_content.bottom_contents.BaseSubModelView.initialize

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, *args, **kwargs)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.tank_setup.dialogs.bottom_content.bottom_contents.BaseSubModelView"
}

### gui.impl.lobby.tank_setup.dialogs.bottom_content.bottom_contents.BaseSubModelView.isLoaded

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.tank_setup.dialogs.bottom_content.bottom_contents.BaseSubModelView"
}

### gui.impl.lobby.tank_setup.dialogs.bottom_content.bottom_contents.BaseSubModelView.onLoading

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, *args, **kwargs)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.tank_setup.dialogs.bottom_content.bottom_contents.BaseSubModelView"
}

### gui.impl.lobby.tank_setup.dialogs.bottom_content.bottom_contents.BaseSubModelView.update

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, *args, **kwargs)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.tank_setup.dialogs.bottom_content.bottom_contents.BaseSubModelView"
}

### gui.impl.lobby.tank_setup.dialogs.bottom_content.bottom_contents.BuyPriceModelBuilder

- Type: class
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "attribute_count": 6, 
  "attribute_names": [
    "_createPriceItemModel", 
    "_itemsCache", 
    "fillPriceItemModel", 
    "fillPriceModel"
  ], 
  "bases": [
    "gui.impl.wrappers.user_compound_price_model.PriceModelBuilder"
  ]
}

**Additional Topics:** Battle Modes and Scenarios, Equipment and Consumables, Vehicles

### gui.impl.lobby.tank_setup.dialogs.bottom_content.bottom_contents.BuyPriceModelBuilder._createPriceItemModel

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.tank_setup.dialogs.bottom_content.bottom_contents.BuyPriceModelBuilder"
}

**Additional Topics:** Battle Modes and Scenarios, Equipment and Consumables, Vehicles

### gui.impl.lobby.tank_setup.dialogs.bottom_content.bottom_contents.BuyPriceModelBuilder.fillPriceItemModel

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.tank_setup.dialogs.bottom_content.bottom_contents.BuyPriceModelBuilder"
}

**Additional Topics:** Battle Modes and Scenarios, Equipment and Consumables, Vehicles

### gui.impl.lobby.tank_setup.dialogs.bottom_content.bottom_contents.BuyPriceModelBuilder.fillPriceModel

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.tank_setup.dialogs.bottom_content.bottom_contents.BuyPriceModelBuilder"
}

**Additional Topics:** Battle Modes and Scenarios, Equipment and Consumables, Vehicles

### gui.impl.lobby.tank_setup.dialogs.bottom_content.bottom_contents.IItemsCache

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

**Additional Topics:** Equipment and Consumables, Vehicles

### gui.impl.lobby.tank_setup.dialogs.bottom_content.bottom_contents.IItemsCache.compatVehiclesCache

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.impl.lobby.tank_setup.dialogs.bottom_content.bottom_contents.IItemsCache"
}

**Additional Topics:** Vehicles, Equipment and Consumables

### gui.impl.lobby.tank_setup.dialogs.bottom_content.bottom_contents.IItemsCache.fini

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.tank_setup.dialogs.bottom_content.bottom_contents.IItemsCache"
}

**Additional Topics:** Equipment and Consumables, Vehicles

### gui.impl.lobby.tank_setup.dialogs.bottom_content.bottom_contents.IItemsCache.init

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.tank_setup.dialogs.bottom_content.bottom_contents.IItemsCache"
}

**Additional Topics:** Equipment and Consumables, Vehicles

### gui.impl.lobby.tank_setup.dialogs.bottom_content.bottom_contents.IItemsCache.items

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.impl.lobby.tank_setup.dialogs.bottom_content.bottom_contents.IItemsCache"
}

**Additional Topics:** Equipment and Consumables, Vehicles

### gui.impl.lobby.tank_setup.dialogs.bottom_content.bottom_contents.IItemsCache.onDisconnected

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.tank_setup.dialogs.bottom_content.bottom_contents.IItemsCache"
}

**Additional Topics:** Equipment and Consumables, Vehicles

### gui.impl.lobby.tank_setup.dialogs.bottom_content.bottom_contents.IItemsCache.update

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.tank_setup.dialogs.bottom_content.bottom_contents.IItemsCache"
}

**Additional Topics:** Equipment and Consumables, Vehicles

### gui.impl.lobby.tank_setup.dialogs.bottom_content.bottom_contents.IItemsCache.waitForSync

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.impl.lobby.tank_setup.dialogs.bottom_content.bottom_contents.IItemsCache"
}

**Additional Topics:** Client-Server Communication, Equipment and Consumables, Vehicles

### gui.impl.lobby.tank_setup.dialogs.bottom_content.bottom_contents.Money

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

### gui.impl.lobby.tank_setup.dialogs.bottom_content.bottom_contents.Money._Money__convert

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, function, other)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.tank_setup.dialogs.bottom_content.bottom_contents.Money"
}

**Additional Topics:** Equipment and Consumables, Vehicles

### gui.impl.lobby.tank_setup.dialogs.bottom_content.bottom_contents.Money._Money__getCurrenciesIterator

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.tank_setup.dialogs.bottom_content.bottom_contents.Money"
}

**Additional Topics:** Equipment and Consumables, Vehicles

### gui.impl.lobby.tank_setup.dialogs.bottom_content.bottom_contents.Money._copy

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (cls, **values)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.tank_setup.dialogs.bottom_content.bottom_contents.Money"
}

**Additional Topics:** Equipment and Consumables, Vehicles

### gui.impl.lobby.tank_setup.dialogs.bottom_content.bottom_contents.Money._setValue

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (cls, values, currency, value)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.tank_setup.dialogs.bottom_content.bottom_contents.Money"
}

**Additional Topics:** Equipment and Consumables, Vehicles

### gui.impl.lobby.tank_setup.dialogs.bottom_content.bottom_contents.Money.apply

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, formatter)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.tank_setup.dialogs.bottom_content.bottom_contents.Money"
}

**Additional Topics:** Equipment and Consumables, Vehicles

### gui.impl.lobby.tank_setup.dialogs.bottom_content.bottom_contents.Money.bpcoin

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.impl.lobby.tank_setup.dialogs.bottom_content.bottom_contents.Money"
}

**Additional Topics:** Equipment and Consumables, Vehicles

### gui.impl.lobby.tank_setup.dialogs.bottom_content.bottom_contents.Money.copy

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.tank_setup.dialogs.bottom_content.bottom_contents.Money"
}

**Additional Topics:** Equipment and Consumables, Vehicles

### gui.impl.lobby.tank_setup.dialogs.bottom_content.bottom_contents.Money.credits

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.impl.lobby.tank_setup.dialogs.bottom_content.bottom_contents.Money"
}

**Additional Topics:** Equipment and Consumables, Progression and Economy, Vehicles

### gui.impl.lobby.tank_setup.dialogs.bottom_content.bottom_contents.Money.crystal

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.impl.lobby.tank_setup.dialogs.bottom_content.bottom_contents.Money"
}

**Additional Topics:** Equipment and Consumables, Vehicles

### gui.impl.lobby.tank_setup.dialogs.bottom_content.bottom_contents.Money.currencies

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.impl.lobby.tank_setup.dialogs.bottom_content.bottom_contents.Money"
}

**Additional Topics:** Equipment and Consumables, Vehicles

### gui.impl.lobby.tank_setup.dialogs.bottom_content.bottom_contents.Money.equipCoin

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.impl.lobby.tank_setup.dialogs.bottom_content.bottom_contents.Money"
}

**Additional Topics:** Equipment and Consumables, Vehicles

### gui.impl.lobby.tank_setup.dialogs.bottom_content.bottom_contents.Money.eventCoin

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.impl.lobby.tank_setup.dialogs.bottom_content.bottom_contents.Money"
}

**Additional Topics:** Equipment and Consumables, Events and Handlers, Vehicles

### gui.impl.lobby.tank_setup.dialogs.bottom_content.bottom_contents.Money.exchange

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.tank_setup.dialogs.bottom_content.bottom_contents.Money"
}

**Additional Topics:** Equipment and Consumables, Vehicles

### gui.impl.lobby.tank_setup.dialogs.bottom_content.bottom_contents.Money.extractMoneyDict

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (cls, data)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.tank_setup.dialogs.bottom_content.bottom_contents.Money"
}

**Additional Topics:** Equipment and Consumables, Vehicles

### gui.impl.lobby.tank_setup.dialogs.bottom_content.bottom_contents.Money.get

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.tank_setup.dialogs.bottom_content.bottom_contents.Money"
}

**Additional Topics:** Equipment and Consumables, Vehicles

### gui.impl.lobby.tank_setup.dialogs.bottom_content.bottom_contents.Money.getCurrency

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.tank_setup.dialogs.bottom_content.bottom_contents.Money"
}

**Additional Topics:** Equipment and Consumables, Progression and Economy, Vehicles

### gui.impl.lobby.tank_setup.dialogs.bottom_content.bottom_contents.Money.getNegative

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.tank_setup.dialogs.bottom_content.bottom_contents.Money"
}

**Additional Topics:** Equipment and Consumables, Vehicles

### gui.impl.lobby.tank_setup.dialogs.bottom_content.bottom_contents.Money.getPositive

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.tank_setup.dialogs.bottom_content.bottom_contents.Money"
}

**Additional Topics:** Equipment and Consumables, Vehicles

### gui.impl.lobby.tank_setup.dialogs.bottom_content.bottom_contents.Money.getSetCurrencies

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.tank_setup.dialogs.bottom_content.bottom_contents.Money"
}

**Additional Topics:** Equipment and Consumables, Vehicles

### gui.impl.lobby.tank_setup.dialogs.bottom_content.bottom_contents.Money.getShortage

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, price)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.tank_setup.dialogs.bottom_content.bottom_contents.Money"
}

**Additional Topics:** Equipment and Consumables, Vehicles

### gui.impl.lobby.tank_setup.dialogs.bottom_content.bottom_contents.Money.getSignValue

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, currency)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.tank_setup.dialogs.bottom_content.bottom_contents.Money"
}

**Additional Topics:** Equipment and Consumables, Vehicles

### gui.impl.lobby.tank_setup.dialogs.bottom_content.bottom_contents.Money.gold

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.impl.lobby.tank_setup.dialogs.bottom_content.bottom_contents.Money"
}

**Additional Topics:** Equipment and Consumables, Vehicles

### gui.impl.lobby.tank_setup.dialogs.bottom_content.bottom_contents.Money.hasMoney

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (cls, data)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.tank_setup.dialogs.bottom_content.bottom_contents.Money"
}

**Additional Topics:** Equipment and Consumables, Vehicles

### gui.impl.lobby.tank_setup.dialogs.bottom_content.bottom_contents.Money.isCompound

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.tank_setup.dialogs.bottom_content.bottom_contents.Money"
}

**Additional Topics:** Equipment and Consumables, Vehicles

### gui.impl.lobby.tank_setup.dialogs.bottom_content.bottom_contents.Money.isCurrencyDefined

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, currency)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.tank_setup.dialogs.bottom_content.bottom_contents.Money"
}

**Additional Topics:** Equipment and Consumables, Progression and Economy, Vehicles

### gui.impl.lobby.tank_setup.dialogs.bottom_content.bottom_contents.Money.isDefined

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.tank_setup.dialogs.bottom_content.bottom_contents.Money"
}

**Additional Topics:** Equipment and Consumables, Vehicles

### gui.impl.lobby.tank_setup.dialogs.bottom_content.bottom_contents.Money.isSet

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, currency)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.tank_setup.dialogs.bottom_content.bottom_contents.Money"
}

**Additional Topics:** Equipment and Consumables, Vehicles

### gui.impl.lobby.tank_setup.dialogs.bottom_content.bottom_contents.Money.items

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.tank_setup.dialogs.bottom_content.bottom_contents.Money"
}

**Additional Topics:** Equipment and Consumables, Vehicles

### gui.impl.lobby.tank_setup.dialogs.bottom_content.bottom_contents.Money.iterallitems

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.tank_setup.dialogs.bottom_content.bottom_contents.Money"
}

**Additional Topics:** Equipment and Consumables, Vehicles

### gui.impl.lobby.tank_setup.dialogs.bottom_content.bottom_contents.Money.iteritems

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.tank_setup.dialogs.bottom_content.bottom_contents.Money"
}

**Additional Topics:** Equipment and Consumables, Vehicles

### gui.impl.lobby.tank_setup.dialogs.bottom_content.bottom_contents.Money.makeFrom

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (cls, currency, value)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.tank_setup.dialogs.bottom_content.bottom_contents.Money"
}

**Additional Topics:** Equipment and Consumables, Vehicles

### gui.impl.lobby.tank_setup.dialogs.bottom_content.bottom_contents.Money.makeFromMoneyTuple

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (cls, moneyTuple)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.tank_setup.dialogs.bottom_content.bottom_contents.Money"
}

**Additional Topics:** Equipment and Consumables, Vehicles

### gui.impl.lobby.tank_setup.dialogs.bottom_content.bottom_contents.Money.makeMoney

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (cls, data)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.tank_setup.dialogs.bottom_content.bottom_contents.Money"
}

**Additional Topics:** Equipment and Consumables, Vehicles

### gui.impl.lobby.tank_setup.dialogs.bottom_content.bottom_contents.Money.replace

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, currency, value)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.tank_setup.dialogs.bottom_content.bottom_contents.Money"
}

**Additional Topics:** Equipment and Consumables, Vehicles

### gui.impl.lobby.tank_setup.dialogs.bottom_content.bottom_contents.Money.replaceAll

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, values)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.tank_setup.dialogs.bottom_content.bottom_contents.Money"
}

**Additional Topics:** Equipment and Consumables, Vehicles

### gui.impl.lobby.tank_setup.dialogs.bottom_content.bottom_contents.Money.toAbs

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.tank_setup.dialogs.bottom_content.bottom_contents.Money"
}

**Additional Topics:** Equipment and Consumables, Vehicles

### gui.impl.lobby.tank_setup.dialogs.bottom_content.bottom_contents.Money.toDict

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.tank_setup.dialogs.bottom_content.bottom_contents.Money"
}

**Additional Topics:** Equipment and Consumables, Vehicles

### gui.impl.lobby.tank_setup.dialogs.bottom_content.bottom_contents.Money.toDictsList

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.tank_setup.dialogs.bottom_content.bottom_contents.Money"
}

**Additional Topics:** Equipment and Consumables, Vehicles

### gui.impl.lobby.tank_setup.dialogs.bottom_content.bottom_contents.Money.toMoneyTuple

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.tank_setup.dialogs.bottom_content.bottom_contents.Money"
}

**Additional Topics:** Equipment and Consumables, Vehicles

### gui.impl.lobby.tank_setup.dialogs.bottom_content.bottom_contents.Money.toNonNegative

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.tank_setup.dialogs.bottom_content.bottom_contents.Money"
}

**Additional Topics:** Equipment and Consumables, Vehicles

### gui.impl.lobby.tank_setup.dialogs.bottom_content.bottom_contents.Money.toSignDict

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.tank_setup.dialogs.bottom_content.bottom_contents.Money"
}

**Additional Topics:** Equipment and Consumables, Vehicles

### gui.impl.lobby.tank_setup.dialogs.bottom_content.bottom_contents.NeedRepairBottomContent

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

### gui.impl.lobby.tank_setup.dialogs.bottom_content.bottom_contents.NeedRepairBottomContent._NeedRepairBottomContent__updateAutoRepair

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, args)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.tank_setup.dialogs.bottom_content.bottom_contents.NeedRepairBottomContent"
}

**Additional Topics:** Equipment and Consumables, Vehicles

### gui.impl.lobby.tank_setup.dialogs.bottom_content.bottom_contents.NeedRepairBottomContent._addListeners

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.tank_setup.dialogs.bottom_content.bottom_contents.NeedRepairBottomContent"
}

**Additional Topics:** Equipment and Consumables, Events and Handlers, Vehicles

### gui.impl.lobby.tank_setup.dialogs.bottom_content.bottom_contents.NeedRepairBottomContent._removeListeners

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.tank_setup.dialogs.bottom_content.bottom_contents.NeedRepairBottomContent"
}

**Additional Topics:** Equipment and Consumables, Events and Handlers, Vehicles

### gui.impl.lobby.tank_setup.dialogs.bottom_content.bottom_contents.NeedRepairBottomContent.processAutoRepair

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (*kargs, **kwargs)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.tank_setup.dialogs.bottom_content.bottom_contents.NeedRepairBottomContent"
}

**Additional Topics:** Equipment and Consumables, Platform and System Integration, Vehicles

### gui.impl.lobby.tank_setup.dialogs.bottom_content.bottom_contents.NeedRepairBottomContent.update

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.tank_setup.dialogs.bottom_content.bottom_contents.NeedRepairBottomContent"
}

**Additional Topics:** Equipment and Consumables, Vehicles

### gui.impl.lobby.tank_setup.dialogs.bottom_content.bottom_contents.PriceBottomContent

- Type: class
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "attribute_count": 13, 
  "attribute_names": [
    "_PriceBottomContent__itemsCache", 
    "_abc_cache", 
    "_abc_negative_cache", 
    "_abc_negative_cache_version", 
    "_abc_registry", 
    "onLoading", 
    "update"
  ], 
  "bases": [
    "gui.impl.common.base_sub_model_view.BaseSubModelView"
  ]
}

**Additional Topics:** Equipment and Consumables, Vehicles

### gui.impl.lobby.tank_setup.dialogs.bottom_content.bottom_contents.PriceBottomContent.onLoading

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, *args, **kwargs)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.tank_setup.dialogs.bottom_content.bottom_contents.PriceBottomContent"
}

**Additional Topics:** Equipment and Consumables, Vehicles

### gui.impl.lobby.tank_setup.dialogs.bottom_content.bottom_contents.PriceBottomContent.update

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.tank_setup.dialogs.bottom_content.bottom_contents.PriceBottomContent"
}

**Additional Topics:** Equipment and Consumables, Vehicles

### gui.impl.lobby.tank_setup.dialogs.bottom_content.bottom_contents.VehicleAutoRepairProcessor

- Type: class
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "attribute_count": 3, 
  "attribute_names": [], 
  "bases": [
    "gui.shared.gui_items.processors.vehicle.VehicleSettingsProcessor"
  ]
}

**Additional Topics:** Vehicles, Equipment and Consumables, Platform and System Integration

### gui.impl.lobby.tank_setup.dialogs.bottom_content.bottom_contents.canBuyWithGoldExchange

- Type: function
- Evidence Levels: CONFIRMED
- Signature: (price, money, exchangeRate)

**Attributes and Metadata (JSON):**

{
  "callable": true
}

**Additional Topics:** Equipment and Consumables, Vehicles

## Relationships

- gui.impl.lobby.tank_setup.dialogs.bottom_content.bottom_contents - **IMPORTS** -> helpers.dependency (Runtime module namespace reference)
- gui.impl.lobby.tank_setup.dialogs.bottom_content.bottom_contents.Money - **INHERITS** -> __builtin__.object (Runtime class __bases__)
- gui.impl.lobby.tank_setup.dialogs.bottom_content.bottom_contents.Money - **DECLARES_PROPERTY** -> gui.impl.lobby.tank_setup.dialogs.bottom_content.bottom_contents.Money.gold (Runtime property descriptor)
- gui.impl.lobby.tank_setup.dialogs.bottom_content.bottom_contents.Money - **DECLARES_METHOD** -> gui.impl.lobby.tank_setup.dialogs.bottom_content.bottom_contents.Money.getShortage (Runtime class dictionary)
- gui.impl.lobby.tank_setup.dialogs.bottom_content.bottom_contents.Money - **DECLARES_METHOD** -> gui.impl.lobby.tank_setup.dialogs.bottom_content.bottom_contents.Money.replace (Runtime class dictionary)
- gui.impl.lobby.tank_setup.dialogs.bottom_content.bottom_contents.Money - **DECLARES_METHOD** -> gui.impl.lobby.tank_setup.dialogs.bottom_content.bottom_contents.Money._setValue (Runtime class dictionary)
- gui.impl.lobby.tank_setup.dialogs.bottom_content.bottom_contents.Money - **DECLARES_METHOD** -> gui.impl.lobby.tank_setup.dialogs.bottom_content.bottom_contents.Money.apply (Runtime class dictionary)
- gui.impl.lobby.tank_setup.dialogs.bottom_content.bottom_contents.Money - **DECLARES_PROPERTY** -> gui.impl.lobby.tank_setup.dialogs.bottom_content.bottom_contents.Money.eventCoin (Runtime property descriptor)
- gui.impl.lobby.tank_setup.dialogs.bottom_content.bottom_contents.Money - **DECLARES_PROPERTY** -> gui.impl.lobby.tank_setup.dialogs.bottom_content.bottom_contents.Money.equipCoin (Runtime property descriptor)
- gui.impl.lobby.tank_setup.dialogs.bottom_content.bottom_contents.Money - **DECLARES_METHOD** -> gui.impl.lobby.tank_setup.dialogs.bottom_content.bottom_contents.Money.iterallitems (Runtime class dictionary)
- gui.impl.lobby.tank_setup.dialogs.bottom_content.bottom_contents.Money - **DECLARES_METHOD** -> gui.impl.lobby.tank_setup.dialogs.bottom_content.bottom_contents.Money.getNegative (Runtime class dictionary)
- gui.impl.lobby.tank_setup.dialogs.bottom_content.bottom_contents.Money - **DECLARES_METHOD** -> gui.impl.lobby.tank_setup.dialogs.bottom_content.bottom_contents.Money.toMoneyTuple (Runtime class dictionary)
- gui.impl.lobby.tank_setup.dialogs.bottom_content.bottom_contents.Money - **DECLARES_METHOD** -> gui.impl.lobby.tank_setup.dialogs.bottom_content.bottom_contents.Money.hasMoney (Runtime class dictionary)
- gui.impl.lobby.tank_setup.dialogs.bottom_content.bottom_contents.Money - **DECLARES_METHOD** -> gui.impl.lobby.tank_setup.dialogs.bottom_content.bottom_contents.Money.get (Runtime class dictionary)
- gui.impl.lobby.tank_setup.dialogs.bottom_content.bottom_contents.Money - **DECLARES_PROPERTY** -> gui.impl.lobby.tank_setup.dialogs.bottom_content.bottom_contents.Money.bpcoin (Runtime property descriptor)
- gui.impl.lobby.tank_setup.dialogs.bottom_content.bottom_contents.Money - **DECLARES_METHOD** -> gui.impl.lobby.tank_setup.dialogs.bottom_content.bottom_contents.Money.replaceAll (Runtime class dictionary)
- gui.impl.lobby.tank_setup.dialogs.bottom_content.bottom_contents.Money - **DECLARES_METHOD** -> gui.impl.lobby.tank_setup.dialogs.bottom_content.bottom_contents.Money.iteritems (Runtime class dictionary)
- gui.impl.lobby.tank_setup.dialogs.bottom_content.bottom_contents.Money - **DECLARES_METHOD** -> gui.impl.lobby.tank_setup.dialogs.bottom_content.bottom_contents.Money.copy (Runtime class dictionary)
- gui.impl.lobby.tank_setup.dialogs.bottom_content.bottom_contents.Money - **DECLARES_PROPERTY** -> gui.impl.lobby.tank_setup.dialogs.bottom_content.bottom_contents.Money.crystal (Runtime property descriptor)
- gui.impl.lobby.tank_setup.dialogs.bottom_content.bottom_contents.Money - **DECLARES_METHOD** -> gui.impl.lobby.tank_setup.dialogs.bottom_content.bottom_contents.Money._Money__getCurrenciesIterator (Runtime class dictionary)
- gui.impl.lobby.tank_setup.dialogs.bottom_content.bottom_contents.Money - **DECLARES_METHOD** -> gui.impl.lobby.tank_setup.dialogs.bottom_content.bottom_contents.Money.getPositive (Runtime class dictionary)
- gui.impl.lobby.tank_setup.dialogs.bottom_content.bottom_contents.Money - **DECLARES_METHOD** -> gui.impl.lobby.tank_setup.dialogs.bottom_content.bottom_contents.Money.toAbs (Runtime class dictionary)
- gui.impl.lobby.tank_setup.dialogs.bottom_content.bottom_contents.Money - **DECLARES_METHOD** -> gui.impl.lobby.tank_setup.dialogs.bottom_content.bottom_contents.Money.getCurrency (Runtime class dictionary)
- gui.impl.lobby.tank_setup.dialogs.bottom_content.bottom_contents.Money - **DECLARES_METHOD** -> gui.impl.lobby.tank_setup.dialogs.bottom_content.bottom_contents.Money.isDefined (Runtime class dictionary)
- gui.impl.lobby.tank_setup.dialogs.bottom_content.bottom_contents.Money - **DECLARES_METHOD** -> gui.impl.lobby.tank_setup.dialogs.bottom_content.bottom_contents.Money.makeFromMoneyTuple (Runtime class dictionary)
- gui.impl.lobby.tank_setup.dialogs.bottom_content.bottom_contents.Money - **DECLARES_METHOD** -> gui.impl.lobby.tank_setup.dialogs.bottom_content.bottom_contents.Money.makeMoney (Runtime class dictionary)
- gui.impl.lobby.tank_setup.dialogs.bottom_content.bottom_contents.Money - **DECLARES_METHOD** -> gui.impl.lobby.tank_setup.dialogs.bottom_content.bottom_contents.Money.isCompound (Runtime class dictionary)
- gui.impl.lobby.tank_setup.dialogs.bottom_content.bottom_contents.Money - **DECLARES_METHOD** -> gui.impl.lobby.tank_setup.dialogs.bottom_content.bottom_contents.Money.extractMoneyDict (Runtime class dictionary)
- gui.impl.lobby.tank_setup.dialogs.bottom_content.bottom_contents.Money - **DECLARES_METHOD** -> gui.impl.lobby.tank_setup.dialogs.bottom_content.bottom_contents.Money._Money__convert (Runtime class dictionary)
- gui.impl.lobby.tank_setup.dialogs.bottom_content.bottom_contents.Money - **DECLARES_METHOD** -> gui.impl.lobby.tank_setup.dialogs.bottom_content.bottom_contents.Money.isSet (Runtime class dictionary)
- gui.impl.lobby.tank_setup.dialogs.bottom_content.bottom_contents.Money - **DECLARES_PROPERTY** -> gui.impl.lobby.tank_setup.dialogs.bottom_content.bottom_contents.Money.currencies (Runtime property descriptor)
- gui.impl.lobby.tank_setup.dialogs.bottom_content.bottom_contents.Money - **DECLARES_METHOD** -> gui.impl.lobby.tank_setup.dialogs.bottom_content.bottom_contents.Money.exchange (Runtime class dictionary)
- gui.impl.lobby.tank_setup.dialogs.bottom_content.bottom_contents.Money - **DECLARES_METHOD** -> gui.impl.lobby.tank_setup.dialogs.bottom_content.bottom_contents.Money.makeFrom (Runtime class dictionary)
- gui.impl.lobby.tank_setup.dialogs.bottom_content.bottom_contents.Money - **DECLARES_METHOD** -> gui.impl.lobby.tank_setup.dialogs.bottom_content.bottom_contents.Money.isCurrencyDefined (Runtime class dictionary)
- gui.impl.lobby.tank_setup.dialogs.bottom_content.bottom_contents.Money - **DECLARES_METHOD** -> gui.impl.lobby.tank_setup.dialogs.bottom_content.bottom_contents.Money._copy (Runtime class dictionary)
- gui.impl.lobby.tank_setup.dialogs.bottom_content.bottom_contents.Money - **DECLARES_METHOD** -> gui.impl.lobby.tank_setup.dialogs.bottom_content.bottom_contents.Money.toNonNegative (Runtime class dictionary)
- gui.impl.lobby.tank_setup.dialogs.bottom_content.bottom_contents.Money - **DECLARES_METHOD** -> gui.impl.lobby.tank_setup.dialogs.bottom_content.bottom_contents.Money.toDictsList (Runtime class dictionary)
- gui.impl.lobby.tank_setup.dialogs.bottom_content.bottom_contents.Money - **DECLARES_METHOD** -> gui.impl.lobby.tank_setup.dialogs.bottom_content.bottom_contents.Money.toSignDict (Runtime class dictionary)
- gui.impl.lobby.tank_setup.dialogs.bottom_content.bottom_contents.Money - **DECLARES_METHOD** -> gui.impl.lobby.tank_setup.dialogs.bottom_content.bottom_contents.Money.getSetCurrencies (Runtime class dictionary)
- gui.impl.lobby.tank_setup.dialogs.bottom_content.bottom_contents.Money - **DECLARES_PROPERTY** -> gui.impl.lobby.tank_setup.dialogs.bottom_content.bottom_contents.Money.credits (Runtime property descriptor)
- gui.impl.lobby.tank_setup.dialogs.bottom_content.bottom_contents.Money - **DECLARES_METHOD** -> gui.impl.lobby.tank_setup.dialogs.bottom_content.bottom_contents.Money.items (Runtime class dictionary)
- gui.impl.lobby.tank_setup.dialogs.bottom_content.bottom_contents.Money - **DECLARES_METHOD** -> gui.impl.lobby.tank_setup.dialogs.bottom_content.bottom_contents.Money.toDict (Runtime class dictionary)
- gui.impl.lobby.tank_setup.dialogs.bottom_content.bottom_contents.Money - **DECLARES_METHOD** -> gui.impl.lobby.tank_setup.dialogs.bottom_content.bottom_contents.Money.getSignValue (Runtime class dictionary)
- gui.impl.lobby.tank_setup.dialogs.bottom_content.bottom_contents.BuyPriceModelBuilder - **INHERITS** -> gui.impl.wrappers.user_compound_price_model.PriceModelBuilder (Runtime class __bases__)
- gui.impl.lobby.tank_setup.dialogs.bottom_content.bottom_contents.BuyPriceModelBuilder - **DECLARES_METHOD** -> gui.impl.lobby.tank_setup.dialogs.bottom_content.bottom_contents.BuyPriceModelBuilder._createPriceItemModel (Runtime class dictionary)
- gui.impl.lobby.tank_setup.dialogs.bottom_content.bottom_contents.BuyPriceModelBuilder - **DECLARES_METHOD** -> gui.impl.lobby.tank_setup.dialogs.bottom_content.bottom_contents.BuyPriceModelBuilder.fillPriceItemModel (Runtime class dictionary)
- gui.impl.lobby.tank_setup.dialogs.bottom_content.bottom_contents.BuyPriceModelBuilder - **DECLARES_METHOD** -> gui.impl.lobby.tank_setup.dialogs.bottom_content.bottom_contents.BuyPriceModelBuilder.fillPriceModel (Runtime class dictionary)
- gui.impl.lobby.tank_setup.dialogs.bottom_content.bottom_contents.VehicleAutoRepairProcessor - **INHERITS** -> gui.shared.gui_items.processors.vehicle.VehicleSettingsProcessor (Runtime class __bases__)
- gui.impl.lobby.tank_setup.dialogs.bottom_content.bottom_contents.BaseDealPanel - **INHERITS** -> __builtin__.object (Runtime class __bases__)
- gui.impl.lobby.tank_setup.dialogs.bottom_content.bottom_contents.BaseDealPanel - **DECLARES_METHOD** -> gui.impl.lobby.tank_setup.dialogs.bottom_content.bottom_contents.BaseDealPanel.updateAutoRenewalState (Runtime class dictionary)
- gui.impl.lobby.tank_setup.dialogs.bottom_content.bottom_contents.BaseDealPanel - **DECLARES_METHOD** -> gui.impl.lobby.tank_setup.dialogs.bottom_content.bottom_contents.BaseDealPanel.addItem (Runtime class dictionary)
- gui.impl.lobby.tank_setup.dialogs.bottom_content.bottom_contents.BaseDealPanel - **DECLARES_METHOD** -> gui.impl.lobby.tank_setup.dialogs.bottom_content.bottom_contents.BaseDealPanel._updateDisabled (Runtime class dictionary)
- gui.impl.lobby.tank_setup.dialogs.bottom_content.bottom_contents.BaseDealPanel - **DECLARES_METHOD** -> gui.impl.lobby.tank_setup.dialogs.bottom_content.bottom_contents.BaseDealPanel.removeItem (Runtime class dictionary)
- gui.impl.lobby.tank_setup.dialogs.bottom_content.bottom_contents.BaseDealPanel - **DECLARES_METHOD** -> gui.impl.lobby.tank_setup.dialogs.bottom_content.bottom_contents.BaseDealPanel.updateDealPanelPrice (Runtime class dictionary)
- gui.impl.lobby.tank_setup.dialogs.bottom_content.bottom_contents.BaseSubModelView - **INHERITS** -> py2to3.patched_typing.Generic (Runtime class __bases__)
- gui.impl.lobby.tank_setup.dialogs.bottom_content.bottom_contents.BaseSubModelView - **INHERITS** -> __builtin__.object (Runtime class __bases__)
- gui.impl.lobby.tank_setup.dialogs.bottom_content.bottom_contents.BaseSubModelView - **DECLARES_METHOD** -> gui.impl.lobby.tank_setup.dialogs.bottom_content.bottom_contents.BaseSubModelView.onLoading (Runtime class dictionary)
- gui.impl.lobby.tank_setup.dialogs.bottom_content.bottom_contents.BaseSubModelView - **DECLARES_METHOD** -> gui.impl.lobby.tank_setup.dialogs.bottom_content.bottom_contents.BaseSubModelView.finalize (Runtime class dictionary)
- gui.impl.lobby.tank_setup.dialogs.bottom_content.bottom_contents.BaseSubModelView - **DECLARES_METHOD** -> gui.impl.lobby.tank_setup.dialogs.bottom_content.bottom_contents.BaseSubModelView._addListeners (Runtime class dictionary)
- gui.impl.lobby.tank_setup.dialogs.bottom_content.bottom_contents.BaseSubModelView - **DECLARES_METHOD** -> gui.impl.lobby.tank_setup.dialogs.bottom_content.bottom_contents.BaseSubModelView._removeListeners (Runtime class dictionary)
- gui.impl.lobby.tank_setup.dialogs.bottom_content.bottom_contents.BaseSubModelView - **DECLARES_METHOD** -> gui.impl.lobby.tank_setup.dialogs.bottom_content.bottom_contents.BaseSubModelView.update (Runtime class dictionary)
- gui.impl.lobby.tank_setup.dialogs.bottom_content.bottom_contents.BaseSubModelView - **DECLARES_METHOD** -> gui.impl.lobby.tank_setup.dialogs.bottom_content.bottom_contents.BaseSubModelView.initialize (Runtime class dictionary)
- gui.impl.lobby.tank_setup.dialogs.bottom_content.bottom_contents.BaseSubModelView - **DECLARES_METHOD** -> gui.impl.lobby.tank_setup.dialogs.bottom_content.bottom_contents.BaseSubModelView.isLoaded (Runtime class dictionary)
- gui.impl.lobby.tank_setup.dialogs.bottom_content.bottom_contents.NeedRepairBottomContent - **INHERITS** -> gui.impl.lobby.tank_setup.dialogs.bottom_content.bottom_contents.PriceBottomContent (Runtime class __bases__)
- gui.impl.lobby.tank_setup.dialogs.bottom_content.bottom_contents.NeedRepairBottomContent - **DECLARES_METHOD** -> gui.impl.lobby.tank_setup.dialogs.bottom_content.bottom_contents.NeedRepairBottomContent._removeListeners (Runtime class dictionary)
- gui.impl.lobby.tank_setup.dialogs.bottom_content.bottom_contents.NeedRepairBottomContent - **DECLARES_METHOD** -> gui.impl.lobby.tank_setup.dialogs.bottom_content.bottom_contents.NeedRepairBottomContent.update (Runtime class dictionary)
- gui.impl.lobby.tank_setup.dialogs.bottom_content.bottom_contents.NeedRepairBottomContent - **DECLARES_METHOD** -> gui.impl.lobby.tank_setup.dialogs.bottom_content.bottom_contents.NeedRepairBottomContent.processAutoRepair (Runtime class dictionary)
- gui.impl.lobby.tank_setup.dialogs.bottom_content.bottom_contents.NeedRepairBottomContent - **DECLARES_METHOD** -> gui.impl.lobby.tank_setup.dialogs.bottom_content.bottom_contents.NeedRepairBottomContent._NeedRepairBottomContent__updateAutoRepair (Runtime class dictionary)
- gui.impl.lobby.tank_setup.dialogs.bottom_content.bottom_contents.NeedRepairBottomContent - **DECLARES_METHOD** -> gui.impl.lobby.tank_setup.dialogs.bottom_content.bottom_contents.NeedRepairBottomContent._addListeners (Runtime class dictionary)
- gui.impl.lobby.tank_setup.dialogs.bottom_content.bottom_contents.IItemsCache - **INHERITS** -> skeletons.gui.shared.utils.requesters.IRequester (Runtime class __bases__)
- gui.impl.lobby.tank_setup.dialogs.bottom_content.bottom_contents.IItemsCache - **DECLARES_PROPERTY** -> gui.impl.lobby.tank_setup.dialogs.bottom_content.bottom_contents.IItemsCache.waitForSync (Runtime property descriptor)
- gui.impl.lobby.tank_setup.dialogs.bottom_content.bottom_contents.IItemsCache - **DECLARES_PROPERTY** -> gui.impl.lobby.tank_setup.dialogs.bottom_content.bottom_contents.IItemsCache.items (Runtime property descriptor)
- gui.impl.lobby.tank_setup.dialogs.bottom_content.bottom_contents.IItemsCache - **DECLARES_PROPERTY** -> gui.impl.lobby.tank_setup.dialogs.bottom_content.bottom_contents.IItemsCache.compatVehiclesCache (Runtime property descriptor)
- gui.impl.lobby.tank_setup.dialogs.bottom_content.bottom_contents.IItemsCache - **DECLARES_METHOD** -> gui.impl.lobby.tank_setup.dialogs.bottom_content.bottom_contents.IItemsCache.update (Runtime class dictionary)
- gui.impl.lobby.tank_setup.dialogs.bottom_content.bottom_contents.IItemsCache - **DECLARES_METHOD** -> gui.impl.lobby.tank_setup.dialogs.bottom_content.bottom_contents.IItemsCache.fini (Runtime class dictionary)
- gui.impl.lobby.tank_setup.dialogs.bottom_content.bottom_contents.IItemsCache - **DECLARES_METHOD** -> gui.impl.lobby.tank_setup.dialogs.bottom_content.bottom_contents.IItemsCache.init (Runtime class dictionary)
- gui.impl.lobby.tank_setup.dialogs.bottom_content.bottom_contents.IItemsCache - **DECLARES_METHOD** -> gui.impl.lobby.tank_setup.dialogs.bottom_content.bottom_contents.IItemsCache.onDisconnected (Runtime class dictionary)
- gui.impl.lobby.tank_setup.dialogs.bottom_content.bottom_contents.PriceBottomContent - **INHERITS** -> gui.impl.common.base_sub_model_view.BaseSubModelView (Runtime class __bases__)
- gui.impl.lobby.tank_setup.dialogs.bottom_content.bottom_contents.PriceBottomContent - **DECLARES_METHOD** -> gui.impl.lobby.tank_setup.dialogs.bottom_content.bottom_contents.PriceBottomContent.onLoading (Runtime class dictionary)
- gui.impl.lobby.tank_setup.dialogs.bottom_content.bottom_contents.PriceBottomContent - **DECLARES_METHOD** -> gui.impl.lobby.tank_setup.dialogs.bottom_content.bottom_contents.PriceBottomContent.update (Runtime class dictionary)
- gui.impl.lobby.tank_setup.dialogs.bottom_content.bottom_contents - **IMPORTS** -> gui.shared.utils.decorators (Runtime module namespace reference)
- gui.impl.lobby.tank_setup.dialogs.bottom_content.bottom_contents.AmmunitionBuyBottomContent - **INHERITS** -> gui.impl.common.base_sub_model_view.BaseSubModelView (Runtime class __bases__)
- gui.impl.lobby.tank_setup.dialogs.bottom_content.bottom_contents.AmmunitionBuyBottomContent - **DECLARES_METHOD** -> gui.impl.lobby.tank_setup.dialogs.bottom_content.bottom_contents.AmmunitionBuyBottomContent.onLoading (Runtime class dictionary)
- gui.impl.lobby.tank_setup.dialogs.bottom_content.bottom_contents.AmmunitionBuyBottomContent - **DECLARES_METHOD** -> gui.impl.lobby.tank_setup.dialogs.bottom_content.bottom_contents.AmmunitionBuyBottomContent.update (Runtime class dictionary)