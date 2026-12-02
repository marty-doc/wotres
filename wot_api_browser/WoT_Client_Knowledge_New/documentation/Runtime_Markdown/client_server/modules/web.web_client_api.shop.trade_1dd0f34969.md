# web.web_client_api.shop.trade

- **Source:** REPL
- **Source Status:** CONFIRMED
- **Topic:** Client-Server Communication
- **Identifier:** REPL://module/web.web_client_api.shop.trade
- **Objects:** 82
- **Updated:** 2026-12-02 11:23:45

## Objects

### web.web_client_api.shop.trade

- Type: module
- Evidence Levels: CONFIRMED

**Representation:**

scripts/client/web/web_client_api/shop/trade.pyc

**Attributes and Metadata (JSON):**

{
  "attribute_count": 34, 
  "attribute_names": [
    "BoosterBuyer", 
    "Currency", 
    "Field", 
    "GoldToCreditsExchanger", 
    "IGoodiesCache", 
    "IItemsCache", 
    "ModuleBuyer", 
    "PremiumAccountBuyer", 
    "ShopItemType", 
    "SoftException", 
    "SystemMessages", 
    "TradeWebApiMixin", 
    "VehicleBuyer", 
    "W2CSchema", 
    "_BuyItemsSchema", 
    "_CurrencyExchangeSchema", 
    "_EXCHANGER", 
    "_ItemBuySpec", 
    "_currencyExchangeValidator", 
    "absolute_import", 
    "dependency", 
    "itemsSpecValidator", 
    "namedtuple", 
    "parseItemsSpec", 
    "pushMessagesFromResult", 
    "showVehicleReceivedResultMessages", 
    "viewitems", 
    "w2c"
  ]
}

**Additional Topics:** Equipment and Consumables, Store and Purchases

### web.web_client_api.shop.trade.BoosterBuyer

- Type: class
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "attribute_count": 6, 
  "attribute_names": [
    "_getOpPrice", 
    "_request", 
    "_successHandler"
  ], 
  "bases": [
    "gui.shared.gui_items.processors.goodies.BoosterTradeProcessor"
  ]
}

**Additional Topics:** Equipment and Consumables, Store and Purchases

### web.web_client_api.shop.trade.BoosterBuyer._getOpPrice

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "web.web_client_api.shop.trade.BoosterBuyer"
}

**Additional Topics:** Equipment and Consumables, Store and Purchases

### web.web_client_api.shop.trade.BoosterBuyer._request

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, callback)

**Attributes and Metadata (JSON):**

{
  "owner_class": "web.web_client_api.shop.trade.BoosterBuyer"
}

**Additional Topics:** Equipment and Consumables, Missions and Objectives, Store and Purchases

### web.web_client_api.shop.trade.BoosterBuyer._successHandler

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "web.web_client_api.shop.trade.BoosterBuyer"
}

**Additional Topics:** Equipment and Consumables, Events and Handlers, Store and Purchases

### web.web_client_api.shop.trade.Currency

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

### web.web_client_api.shop.trade.Currency.convertExternal

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (cls, **kwargs)

**Attributes and Metadata (JSON):**

{
  "owner_class": "web.web_client_api.shop.trade.Currency"
}

**Additional Topics:** Equipment and Consumables, Localization and Text, Progression and Economy, Store and Purchases

### web.web_client_api.shop.trade.Currency.currencyExternalName

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (cls, currencyName)

**Attributes and Metadata (JSON):**

{
  "owner_class": "web.web_client_api.shop.trade.Currency"
}

**Additional Topics:** Equipment and Consumables, Progression and Economy, Store and Purchases

### web.web_client_api.shop.trade.Currency.currencyInternalName

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (cls, currencyName)

**Attributes and Metadata (JSON):**

{
  "owner_class": "web.web_client_api.shop.trade.Currency"
}

**Additional Topics:** Equipment and Consumables, Progression and Economy, Store and Purchases

### web.web_client_api.shop.trade.Field

- Type: class
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "attribute_count": 12, 
  "attribute_names": [
    "default", 
    "deprecated", 
    "hasType", 
    "hasValidator", 
    "required", 
    "type", 
    "validator"
  ], 
  "bases": [
    "__builtin__.object"
  ]
}

**Additional Topics:** Equipment and Consumables, Store and Purchases

### web.web_client_api.shop.trade.Field.hasType

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "web.web_client_api.shop.trade.Field"
}

**Additional Topics:** Equipment and Consumables, Store and Purchases

### web.web_client_api.shop.trade.Field.hasValidator

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "web.web_client_api.shop.trade.Field"
}

**Additional Topics:** Equipment and Consumables, Store and Purchases

### web.web_client_api.shop.trade.GoldToCreditsExchanger

- Type: class
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "attribute_count": 7, 
  "attribute_names": [
    "_GoldToCreditsExchanger__exchangeRatesProvider", 
    "_errorHandler", 
    "_request", 
    "_successHandler"
  ], 
  "bases": [
    "gui.shared.gui_items.processors.Processor"
  ]
}

**Additional Topics:** Equipment and Consumables, Progression and Economy, Store and Purchases

### web.web_client_api.shop.trade.GoldToCreditsExchanger._errorHandler

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "web.web_client_api.shop.trade.GoldToCreditsExchanger"
}

**Additional Topics:** Equipment and Consumables, Events and Handlers, Progression and Economy, Store and Purchases

### web.web_client_api.shop.trade.GoldToCreditsExchanger._request

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, callback)

**Attributes and Metadata (JSON):**

{
  "owner_class": "web.web_client_api.shop.trade.GoldToCreditsExchanger"
}

**Additional Topics:** Equipment and Consumables, Missions and Objectives, Progression and Economy, Store and Purchases

### web.web_client_api.shop.trade.GoldToCreditsExchanger._successHandler

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "web.web_client_api.shop.trade.GoldToCreditsExchanger"
}

**Additional Topics:** Equipment and Consumables, Events and Handlers, Progression and Economy, Store and Purchases

### web.web_client_api.shop.trade.IGoodiesCache

- Type: class
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "attribute_count": 16, 
  "attribute_names": [
    "clear", 
    "fini", 
    "getDemountKit", 
    "getDemountKits", 
    "getDiscount", 
    "getDiscounts", 
    "getGoodie", 
    "getGoodieByID", 
    "getItemByTargetValue", 
    "getMentoringLicense", 
    "getMentoringLicenses", 
    "getRecertificationForm", 
    "getRecertificationForms", 
    "init"
  ], 
  "bases": [
    "skeletons.gui.goodies.IBoostersStateProvider"
  ]
}

**Additional Topics:** Store and Purchases, Equipment and Consumables

### web.web_client_api.shop.trade.IGoodiesCache.clear

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "web.web_client_api.shop.trade.IGoodiesCache"
}

**Additional Topics:** Store and Purchases, Equipment and Consumables

### web.web_client_api.shop.trade.IGoodiesCache.fini

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "web.web_client_api.shop.trade.IGoodiesCache"
}

**Additional Topics:** Store and Purchases, Equipment and Consumables

### web.web_client_api.shop.trade.IGoodiesCache.getDemountKit

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "web.web_client_api.shop.trade.IGoodiesCache"
}

**Additional Topics:** Store and Purchases, Equipment and Consumables

### web.web_client_api.shop.trade.IGoodiesCache.getDemountKits

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "web.web_client_api.shop.trade.IGoodiesCache"
}

**Additional Topics:** Store and Purchases, Equipment and Consumables

### web.web_client_api.shop.trade.IGoodiesCache.getDiscount

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, discoutID)

**Attributes and Metadata (JSON):**

{
  "owner_class": "web.web_client_api.shop.trade.IGoodiesCache"
}

**Additional Topics:** Store and Purchases, Equipment and Consumables

### web.web_client_api.shop.trade.IGoodiesCache.getDiscounts

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "web.web_client_api.shop.trade.IGoodiesCache"
}

**Additional Topics:** Store and Purchases, Equipment and Consumables

### web.web_client_api.shop.trade.IGoodiesCache.getGoodie

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, goodieID)

**Attributes and Metadata (JSON):**

{
  "owner_class": "web.web_client_api.shop.trade.IGoodiesCache"
}

**Additional Topics:** Store and Purchases, Equipment and Consumables

### web.web_client_api.shop.trade.IGoodiesCache.getGoodieByID

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, goodieID)

**Attributes and Metadata (JSON):**

{
  "owner_class": "web.web_client_api.shop.trade.IGoodiesCache"
}

**Additional Topics:** Store and Purchases, Equipment and Consumables

### web.web_client_api.shop.trade.IGoodiesCache.getItemByTargetValue

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, targetValue)

**Attributes and Metadata (JSON):**

{
  "owner_class": "web.web_client_api.shop.trade.IGoodiesCache"
}

**Additional Topics:** Store and Purchases, Equipment and Consumables

### web.web_client_api.shop.trade.IGoodiesCache.getMentoringLicense

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "web.web_client_api.shop.trade.IGoodiesCache"
}

**Additional Topics:** Store and Purchases, Equipment and Consumables

### web.web_client_api.shop.trade.IGoodiesCache.getMentoringLicenses

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "web.web_client_api.shop.trade.IGoodiesCache"
}

**Additional Topics:** Store and Purchases, Equipment and Consumables

### web.web_client_api.shop.trade.IGoodiesCache.getRecertificationForm

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "web.web_client_api.shop.trade.IGoodiesCache"
}

**Additional Topics:** Store and Purchases, Equipment and Consumables

### web.web_client_api.shop.trade.IGoodiesCache.getRecertificationForms

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "web.web_client_api.shop.trade.IGoodiesCache"
}

**Additional Topics:** Store and Purchases, Equipment and Consumables

### web.web_client_api.shop.trade.IGoodiesCache.init

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "web.web_client_api.shop.trade.IGoodiesCache"
}

**Additional Topics:** Store and Purchases, Equipment and Consumables

### web.web_client_api.shop.trade.IItemsCache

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

### web.web_client_api.shop.trade.IItemsCache.compatVehiclesCache

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "web.web_client_api.shop.trade.IItemsCache"
}

**Additional Topics:** Equipment and Consumables, Store and Purchases, Vehicles

### web.web_client_api.shop.trade.IItemsCache.fini

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "web.web_client_api.shop.trade.IItemsCache"
}

**Additional Topics:** Equipment and Consumables, Store and Purchases

### web.web_client_api.shop.trade.IItemsCache.init

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "web.web_client_api.shop.trade.IItemsCache"
}

**Additional Topics:** Equipment and Consumables, Store and Purchases

### web.web_client_api.shop.trade.IItemsCache.items

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "web.web_client_api.shop.trade.IItemsCache"
}

**Additional Topics:** Equipment and Consumables, Store and Purchases

### web.web_client_api.shop.trade.IItemsCache.onDisconnected

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "web.web_client_api.shop.trade.IItemsCache"
}

**Additional Topics:** Equipment and Consumables, Store and Purchases

### web.web_client_api.shop.trade.IItemsCache.update

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "web.web_client_api.shop.trade.IItemsCache"
}

**Additional Topics:** Equipment and Consumables, Store and Purchases

### web.web_client_api.shop.trade.IItemsCache.waitForSync

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "web.web_client_api.shop.trade.IItemsCache"
}

**Additional Topics:** Equipment and Consumables, Store and Purchases

### web.web_client_api.shop.trade.ModuleBuyer

- Type: class
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "attribute_count": 8, 
  "attribute_names": [
    "_getItemCurrencyAndPrice", 
    "_getOpPrice", 
    "_getSysMsgType", 
    "_request", 
    "_successHandler"
  ], 
  "bases": [
    "gui.shared.gui_items.processors.module.ModuleTradeProcessor"
  ]
}

**Additional Topics:** Equipment and Consumables, Store and Purchases

### web.web_client_api.shop.trade.ModuleBuyer._getItemCurrencyAndPrice

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, currency)

**Attributes and Metadata (JSON):**

{
  "owner_class": "web.web_client_api.shop.trade.ModuleBuyer"
}

**Additional Topics:** Equipment and Consumables, Progression and Economy, Store and Purchases

### web.web_client_api.shop.trade.ModuleBuyer._getOpPrice

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "web.web_client_api.shop.trade.ModuleBuyer"
}

**Additional Topics:** Equipment and Consumables, Store and Purchases

### web.web_client_api.shop.trade.ModuleBuyer._getSysMsgType

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "web.web_client_api.shop.trade.ModuleBuyer"
}

**Additional Topics:** Equipment and Consumables, Store and Purchases

### web.web_client_api.shop.trade.ModuleBuyer._request

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, callback)

**Attributes and Metadata (JSON):**

{
  "owner_class": "web.web_client_api.shop.trade.ModuleBuyer"
}

**Additional Topics:** Equipment and Consumables, Missions and Objectives, Store and Purchases

### web.web_client_api.shop.trade.ModuleBuyer._successHandler

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "web.web_client_api.shop.trade.ModuleBuyer"
}

**Additional Topics:** Equipment and Consumables, Events and Handlers, Store and Purchases

### web.web_client_api.shop.trade.PremiumAccountBuyer

- Type: class
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "attribute_count": 7, 
  "attribute_names": [
    "_PremiumAccountBuyer__getConfirmator", 
    "_errorHandler", 
    "_request", 
    "_successHandler"
  ], 
  "bases": [
    "gui.shared.gui_items.processors.Processor"
  ]
}

**Additional Topics:** Store and Purchases, Equipment and Consumables

### web.web_client_api.shop.trade.PremiumAccountBuyer._PremiumAccountBuyer__getConfirmator

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, withoutBenefits, period, price)

**Attributes and Metadata (JSON):**

{
  "owner_class": "web.web_client_api.shop.trade.PremiumAccountBuyer"
}

**Additional Topics:** Store and Purchases, Equipment and Consumables

### web.web_client_api.shop.trade.PremiumAccountBuyer._errorHandler

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "web.web_client_api.shop.trade.PremiumAccountBuyer"
}

**Additional Topics:** Store and Purchases, Equipment and Consumables, Events and Handlers

### web.web_client_api.shop.trade.PremiumAccountBuyer._request

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, callback)

**Attributes and Metadata (JSON):**

{
  "owner_class": "web.web_client_api.shop.trade.PremiumAccountBuyer"
}

**Additional Topics:** Store and Purchases, Equipment and Consumables, Missions and Objectives

### web.web_client_api.shop.trade.PremiumAccountBuyer._successHandler

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "web.web_client_api.shop.trade.PremiumAccountBuyer"
}

**Additional Topics:** Store and Purchases, Equipment and Consumables, Events and Handlers

### web.web_client_api.shop.trade.ShopItemType

- Type: class
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "attribute_count": 22, 
  "attribute_names": [
    "ATTACHMENT", 
    "BATTLE_BOOSTER", 
    "BOOSTER", 
    "CAMOUFLAGE", 
    "CREW", 
    "CREW_BOOKS", 
    "DECAL", 
    "DEVICE", 
    "EMBLEM", 
    "ENHANCEMENT", 
    "EQUIPMENT", 
    "INSCRIPTION", 
    "MODIFICATION", 
    "MODULE", 
    "PAINT", 
    "PREMIUM", 
    "PROJECTION_DECAL", 
    "SHELL", 
    "STYLE", 
    "VEHICLE"
  ], 
  "bases": [
    "shared_utils.CONST_CONTAINER"
  ]
}

**Additional Topics:** Equipment and Consumables, Store and Purchases

### web.web_client_api.shop.trade.SoftException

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

**Additional Topics:** Equipment and Consumables, Logging and Diagnostics, Store and Purchases

### web.web_client_api.shop.trade.TradeWebApiMixin

- Type: class
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "attribute_count": 9, 
  "attribute_names": [
    "_TradeWebApiMixin__makeResult", 
    "_goodiesCache", 
    "_itemsCache", 
    "buyItems", 
    "exchange"
  ], 
  "bases": [
    "__builtin__.object"
  ]
}

**Additional Topics:** Equipment and Consumables, Store and Purchases

### web.web_client_api.shop.trade.TradeWebApiMixin._TradeWebApiMixin__makeResult

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "web.web_client_api.shop.trade.TradeWebApiMixin"
}

**Additional Topics:** Equipment and Consumables, Store and Purchases

### web.web_client_api.shop.trade.TradeWebApiMixin.buyItems

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (*args, **kwargs)

**Attributes and Metadata (JSON):**

{
  "owner_class": "web.web_client_api.shop.trade.TradeWebApiMixin"
}

**Additional Topics:** Equipment and Consumables, Store and Purchases

### web.web_client_api.shop.trade.TradeWebApiMixin.exchange

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (*args, **kwargs)

**Attributes and Metadata (JSON):**

{
  "owner_class": "web.web_client_api.shop.trade.TradeWebApiMixin"
}

**Additional Topics:** Equipment and Consumables, Store and Purchases

### web.web_client_api.shop.trade.VehicleBuyer

- Type: class
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "attribute_count": 10, 
  "attribute_names": [
    "_errorHandler", 
    "_getApplyingConsumables", 
    "_getPluginsList", 
    "_getPrice", 
    "_getSysMsgType", 
    "_request", 
    "_successHandler"
  ], 
  "bases": [
    "gui.shared.gui_items.processors.vehicle.VehicleReceiveProcessor"
  ]
}

**Additional Topics:** Equipment and Consumables, Store and Purchases, Vehicles

### web.web_client_api.shop.trade.VehicleBuyer._errorHandler

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (*args, **kwargs)

**Attributes and Metadata (JSON):**

{
  "owner_class": "web.web_client_api.shop.trade.VehicleBuyer"
}

**Additional Topics:** Equipment and Consumables, Events and Handlers, Store and Purchases, Vehicles

### web.web_client_api.shop.trade.VehicleBuyer._getApplyingConsumables

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "web.web_client_api.shop.trade.VehicleBuyer"
}

**Additional Topics:** Equipment and Consumables, Store and Purchases, Vehicles

### web.web_client_api.shop.trade.VehicleBuyer._getPluginsList

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "web.web_client_api.shop.trade.VehicleBuyer"
}

**Additional Topics:** Equipment and Consumables, Store and Purchases, Vehicles

### web.web_client_api.shop.trade.VehicleBuyer._getPrice

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "web.web_client_api.shop.trade.VehicleBuyer"
}

**Additional Topics:** Equipment and Consumables, Store and Purchases, Vehicles

### web.web_client_api.shop.trade.VehicleBuyer._getSysMsgType

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "web.web_client_api.shop.trade.VehicleBuyer"
}

**Additional Topics:** Equipment and Consumables, Store and Purchases, Vehicles

### web.web_client_api.shop.trade.VehicleBuyer._request

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, callback)

**Attributes and Metadata (JSON):**

{
  "owner_class": "web.web_client_api.shop.trade.VehicleBuyer"
}

**Additional Topics:** Equipment and Consumables, Missions and Objectives, Store and Purchases, Vehicles

### web.web_client_api.shop.trade.VehicleBuyer._successHandler

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "web.web_client_api.shop.trade.VehicleBuyer"
}

**Additional Topics:** Equipment and Consumables, Events and Handlers, Store and Purchases, Vehicles

### web.web_client_api.shop.trade.W2CSchema

- Type: class
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "attribute_count": 6, 
  "attribute_names": [
    "_W2CSchemaMeta__methods", 
    "_W2CSchemaMeta__schema"
  ], 
  "bases": [
    "web.web_client_api.Schema"
  ]
}

**Additional Topics:** Equipment and Consumables, Store and Purchases

### web.web_client_api.shop.trade._BuyItemsSchema

- Type: class
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "attribute_count": 5, 
  "attribute_names": [
    "_W2CSchemaMeta__methods", 
    "_W2CSchemaMeta__schema", 
    "items"
  ], 
  "bases": [
    "web.web_client_api.W2CSchema"
  ]
}

**Additional Topics:** Equipment and Consumables, Store and Purchases

### web.web_client_api.shop.trade._CurrencyExchangeSchema

- Type: class
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "attribute_count": 5, 
  "attribute_names": [
    "_W2CSchemaMeta__methods", 
    "_W2CSchemaMeta__schema", 
    "currencies"
  ], 
  "bases": [
    "web.web_client_api.W2CSchema"
  ]
}

**Additional Topics:** Equipment and Consumables, Progression and Economy, Store and Purchases

### web.web_client_api.shop.trade._ItemBuySpec

- Type: class
- Evidence Levels: CONFIRMED

**Documentation:**

ItemBuySpec(type, id, count)

**Attributes and Metadata (JSON):**

{
  "attribute_count": 15, 
  "attribute_names": [
    "_asdict", 
    "_fields", 
    "_make", 
    "_replace", 
    "count", 
    "id", 
    "type"
  ], 
  "bases": [
    "__builtin__.tuple"
  ]
}

**Additional Topics:** Equipment and Consumables, Store and Purchases

### web.web_client_api.shop.trade._ItemBuySpec._asdict

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (t)

**Attributes and Metadata (JSON):**

{
  "owner_class": "web.web_client_api.shop.trade._ItemBuySpec"
}

**Additional Topics:** Equipment and Consumables, Store and Purchases

### web.web_client_api.shop.trade._ItemBuySpec._make

- Type: method
- Evidence Levels: CONFIRMED

**Documentation:**

Make a new ItemBuySpec object from a sequence or iterable

**Attributes and Metadata (JSON):**

{
  "owner_class": "web.web_client_api.shop.trade._ItemBuySpec"
}

**Additional Topics:** Equipment and Consumables, Store and Purchases

### web.web_client_api.shop.trade._ItemBuySpec._replace

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (_self, **kwds)

**Documentation:**

Return a new ItemBuySpec object replacing specified fields with new values

**Attributes and Metadata (JSON):**

{
  "owner_class": "web.web_client_api.shop.trade._ItemBuySpec"
}

**Additional Topics:** Equipment and Consumables, Store and Purchases

### web.web_client_api.shop.trade._ItemBuySpec.count

- Type: property
- Evidence Levels: CONFIRMED

**Documentation:**

Alias for field number 2

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "web.web_client_api.shop.trade._ItemBuySpec"
}

**Additional Topics:** Equipment and Consumables, Store and Purchases

### web.web_client_api.shop.trade._ItemBuySpec.id

- Type: property
- Evidence Levels: CONFIRMED

**Documentation:**

Alias for field number 1

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "web.web_client_api.shop.trade._ItemBuySpec"
}

**Additional Topics:** Equipment and Consumables, Store and Purchases

### web.web_client_api.shop.trade._ItemBuySpec.type

- Type: property
- Evidence Levels: CONFIRMED

**Documentation:**

Alias for field number 0

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "web.web_client_api.shop.trade._ItemBuySpec"
}

**Additional Topics:** Equipment and Consumables, Store and Purchases

### web.web_client_api.shop.trade._currencyExchangeValidator

- Type: function
- Evidence Levels: CONFIRMED
- Signature: (_, data)

**Attributes and Metadata (JSON):**

{
  "callable": true
}

**Additional Topics:** Equipment and Consumables, Progression and Economy, Store and Purchases

### web.web_client_api.shop.trade.itemsSpecValidator

- Type: function
- Evidence Levels: CONFIRMED
- Signature: (specList)

**Attributes and Metadata (JSON):**

{
  "callable": true
}

**Additional Topics:** Equipment and Consumables, Store and Purchases

### web.web_client_api.shop.trade.namedtuple

- Type: function
- Evidence Levels: CONFIRMED
- Signature: (*args, **kwargs)

**Attributes and Metadata (JSON):**

{
  "callable": true
}

**Additional Topics:** Equipment and Consumables, Store and Purchases

### web.web_client_api.shop.trade.parseItemsSpec

- Type: function
- Evidence Levels: CONFIRMED
- Signature: (specList)

**Attributes and Metadata (JSON):**

{
  "callable": true
}

**Additional Topics:** Equipment and Consumables, Store and Purchases

### web.web_client_api.shop.trade.pushMessagesFromResult

- Type: function
- Evidence Levels: CONFIRMED
- Signature: (resultMsg)

**Attributes and Metadata (JSON):**

{
  "callable": true
}

**Additional Topics:** Equipment and Consumables, Store and Purchases

### web.web_client_api.shop.trade.showVehicleReceivedResultMessages

- Type: function
- Evidence Levels: CONFIRMED
- Signature: (result)

**Attributes and Metadata (JSON):**

{
  "callable": true
}

**Additional Topics:** Equipment and Consumables, Store and Purchases, Vehicles

### web.web_client_api.shop.trade.viewitems

- Type: function
- Evidence Levels: CONFIRMED
- Signature: (obj, **kwargs)

**Attributes and Metadata (JSON):**

{
  "callable": true
}

**Additional Topics:** Equipment and Consumables, User Interface, Store and Purchases

### web.web_client_api.shop.trade.w2c

- Type: function
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "callable": true
}

**Additional Topics:** Equipment and Consumables, Store and Purchases

## Relationships

- web.web_client_api.shop.trade.TradeWebApiMixin - **INHERITS** -> __builtin__.object (Runtime class __bases__)
- web.web_client_api.shop.trade.TradeWebApiMixin - **DECLARES_METHOD** -> web.web_client_api.shop.trade.TradeWebApiMixin.buyItems (Runtime class dictionary)
- web.web_client_api.shop.trade.TradeWebApiMixin - **DECLARES_METHOD** -> web.web_client_api.shop.trade.TradeWebApiMixin._TradeWebApiMixin__makeResult (Runtime class dictionary)
- web.web_client_api.shop.trade.TradeWebApiMixin - **DECLARES_METHOD** -> web.web_client_api.shop.trade.TradeWebApiMixin.exchange (Runtime class dictionary)
- web.web_client_api.shop.trade.W2CSchema - **INHERITS** -> web.web_client_api.Schema (Runtime class __bases__)
- web.web_client_api.shop.trade.VehicleBuyer - **INHERITS** -> gui.shared.gui_items.processors.vehicle.VehicleReceiveProcessor (Runtime class __bases__)
- web.web_client_api.shop.trade.VehicleBuyer - **DECLARES_METHOD** -> web.web_client_api.shop.trade.VehicleBuyer._getSysMsgType (Runtime class dictionary)
- web.web_client_api.shop.trade.VehicleBuyer - **DECLARES_METHOD** -> web.web_client_api.shop.trade.VehicleBuyer._successHandler (Runtime class dictionary)
- web.web_client_api.shop.trade.VehicleBuyer - **DECLARES_METHOD** -> web.web_client_api.shop.trade.VehicleBuyer._getPluginsList (Runtime class dictionary)
- web.web_client_api.shop.trade.VehicleBuyer - **DECLARES_METHOD** -> web.web_client_api.shop.trade.VehicleBuyer._request (Runtime class dictionary)
- web.web_client_api.shop.trade.VehicleBuyer - **DECLARES_METHOD** -> web.web_client_api.shop.trade.VehicleBuyer._getPrice (Runtime class dictionary)
- web.web_client_api.shop.trade.VehicleBuyer - **DECLARES_METHOD** -> web.web_client_api.shop.trade.VehicleBuyer._errorHandler (Runtime class dictionary)
- web.web_client_api.shop.trade.VehicleBuyer - **DECLARES_METHOD** -> web.web_client_api.shop.trade.VehicleBuyer._getApplyingConsumables (Runtime class dictionary)
- web.web_client_api.shop.trade._ItemBuySpec - **INHERITS** -> __builtin__.tuple (Runtime class __bases__)
- web.web_client_api.shop.trade._ItemBuySpec - **DECLARES_PROPERTY** -> web.web_client_api.shop.trade._ItemBuySpec.count (Runtime property descriptor)
- web.web_client_api.shop.trade._ItemBuySpec - **DECLARES_METHOD** -> web.web_client_api.shop.trade._ItemBuySpec._make (Runtime class dictionary)
- web.web_client_api.shop.trade._ItemBuySpec - **DECLARES_METHOD** -> web.web_client_api.shop.trade._ItemBuySpec._replace (Runtime class dictionary)
- web.web_client_api.shop.trade._ItemBuySpec - **DECLARES_METHOD** -> web.web_client_api.shop.trade._ItemBuySpec._asdict (Runtime class dictionary)
- web.web_client_api.shop.trade._ItemBuySpec - **DECLARES_PROPERTY** -> web.web_client_api.shop.trade._ItemBuySpec.type (Runtime property descriptor)
- web.web_client_api.shop.trade._ItemBuySpec - **DECLARES_PROPERTY** -> web.web_client_api.shop.trade._ItemBuySpec.id (Runtime property descriptor)
- web.web_client_api.shop.trade.Field - **INHERITS** -> __builtin__.object (Runtime class __bases__)
- web.web_client_api.shop.trade.Field - **DECLARES_METHOD** -> web.web_client_api.shop.trade.Field.hasType (Runtime class dictionary)
- web.web_client_api.shop.trade.Field - **DECLARES_METHOD** -> web.web_client_api.shop.trade.Field.hasValidator (Runtime class dictionary)
- web.web_client_api.shop.trade.IItemsCache - **INHERITS** -> skeletons.gui.shared.utils.requesters.IRequester (Runtime class __bases__)
- web.web_client_api.shop.trade.IItemsCache - **DECLARES_PROPERTY** -> web.web_client_api.shop.trade.IItemsCache.waitForSync (Runtime property descriptor)
- web.web_client_api.shop.trade.IItemsCache - **DECLARES_PROPERTY** -> web.web_client_api.shop.trade.IItemsCache.items (Runtime property descriptor)
- web.web_client_api.shop.trade.IItemsCache - **DECLARES_PROPERTY** -> web.web_client_api.shop.trade.IItemsCache.compatVehiclesCache (Runtime property descriptor)
- web.web_client_api.shop.trade.IItemsCache - **DECLARES_METHOD** -> web.web_client_api.shop.trade.IItemsCache.update (Runtime class dictionary)
- web.web_client_api.shop.trade.IItemsCache - **DECLARES_METHOD** -> web.web_client_api.shop.trade.IItemsCache.fini (Runtime class dictionary)
- web.web_client_api.shop.trade.IItemsCache - **DECLARES_METHOD** -> web.web_client_api.shop.trade.IItemsCache.init (Runtime class dictionary)
- web.web_client_api.shop.trade.IItemsCache - **DECLARES_METHOD** -> web.web_client_api.shop.trade.IItemsCache.onDisconnected (Runtime class dictionary)
- web.web_client_api.shop.trade.GoldToCreditsExchanger - **INHERITS** -> gui.shared.gui_items.processors.Processor (Runtime class __bases__)
- web.web_client_api.shop.trade.GoldToCreditsExchanger - **DECLARES_METHOD** -> web.web_client_api.shop.trade.GoldToCreditsExchanger._successHandler (Runtime class dictionary)
- web.web_client_api.shop.trade.GoldToCreditsExchanger - **DECLARES_METHOD** -> web.web_client_api.shop.trade.GoldToCreditsExchanger._request (Runtime class dictionary)
- web.web_client_api.shop.trade.GoldToCreditsExchanger - **DECLARES_METHOD** -> web.web_client_api.shop.trade.GoldToCreditsExchanger._errorHandler (Runtime class dictionary)
- web.web_client_api.shop.trade._BuyItemsSchema - **INHERITS** -> web.web_client_api.W2CSchema (Runtime class __bases__)
- web.web_client_api.shop.trade.SoftException - **INHERITS** -> exceptions.Exception (Runtime class __bases__)
- web.web_client_api.shop.trade._CurrencyExchangeSchema - **INHERITS** -> web.web_client_api.W2CSchema (Runtime class __bases__)
- web.web_client_api.shop.trade - **IMPORTS** -> helpers.dependency (Runtime module namespace reference)
- web.web_client_api.shop.trade.IGoodiesCache - **INHERITS** -> skeletons.gui.goodies.IBoostersStateProvider (Runtime class __bases__)
- web.web_client_api.shop.trade.IGoodiesCache - **DECLARES_METHOD** -> web.web_client_api.shop.trade.IGoodiesCache.fini (Runtime class dictionary)
- web.web_client_api.shop.trade.IGoodiesCache - **DECLARES_METHOD** -> web.web_client_api.shop.trade.IGoodiesCache.getDemountKits (Runtime class dictionary)
- web.web_client_api.shop.trade.IGoodiesCache - **DECLARES_METHOD** -> web.web_client_api.shop.trade.IGoodiesCache.clear (Runtime class dictionary)
- web.web_client_api.shop.trade.IGoodiesCache - **DECLARES_METHOD** -> web.web_client_api.shop.trade.IGoodiesCache.getRecertificationForm (Runtime class dictionary)
- web.web_client_api.shop.trade.IGoodiesCache - **DECLARES_METHOD** -> web.web_client_api.shop.trade.IGoodiesCache.getItemByTargetValue (Runtime class dictionary)
- web.web_client_api.shop.trade.IGoodiesCache - **DECLARES_METHOD** -> web.web_client_api.shop.trade.IGoodiesCache.getDiscount (Runtime class dictionary)
- web.web_client_api.shop.trade.IGoodiesCache - **DECLARES_METHOD** -> web.web_client_api.shop.trade.IGoodiesCache.getDiscounts (Runtime class dictionary)
- web.web_client_api.shop.trade.IGoodiesCache - **DECLARES_METHOD** -> web.web_client_api.shop.trade.IGoodiesCache.getDemountKit (Runtime class dictionary)
- web.web_client_api.shop.trade.IGoodiesCache - **DECLARES_METHOD** -> web.web_client_api.shop.trade.IGoodiesCache.init (Runtime class dictionary)
- web.web_client_api.shop.trade.IGoodiesCache - **DECLARES_METHOD** -> web.web_client_api.shop.trade.IGoodiesCache.getRecertificationForms (Runtime class dictionary)
- web.web_client_api.shop.trade.IGoodiesCache - **DECLARES_METHOD** -> web.web_client_api.shop.trade.IGoodiesCache.getGoodie (Runtime class dictionary)
- web.web_client_api.shop.trade.IGoodiesCache - **DECLARES_METHOD** -> web.web_client_api.shop.trade.IGoodiesCache.getMentoringLicenses (Runtime class dictionary)
- web.web_client_api.shop.trade.IGoodiesCache - **DECLARES_METHOD** -> web.web_client_api.shop.trade.IGoodiesCache.getGoodieByID (Runtime class dictionary)
- web.web_client_api.shop.trade.IGoodiesCache - **DECLARES_METHOD** -> web.web_client_api.shop.trade.IGoodiesCache.getMentoringLicense (Runtime class dictionary)
- web.web_client_api.shop.trade.ModuleBuyer - **INHERITS** -> gui.shared.gui_items.processors.module.ModuleTradeProcessor (Runtime class __bases__)
- web.web_client_api.shop.trade.ModuleBuyer - **DECLARES_METHOD** -> web.web_client_api.shop.trade.ModuleBuyer._getSysMsgType (Runtime class dictionary)
- web.web_client_api.shop.trade.ModuleBuyer - **DECLARES_METHOD** -> web.web_client_api.shop.trade.ModuleBuyer._getItemCurrencyAndPrice (Runtime class dictionary)
- web.web_client_api.shop.trade.ModuleBuyer - **DECLARES_METHOD** -> web.web_client_api.shop.trade.ModuleBuyer._getOpPrice (Runtime class dictionary)
- web.web_client_api.shop.trade.ModuleBuyer - **DECLARES_METHOD** -> web.web_client_api.shop.trade.ModuleBuyer._request (Runtime class dictionary)
- web.web_client_api.shop.trade.ModuleBuyer - **DECLARES_METHOD** -> web.web_client_api.shop.trade.ModuleBuyer._successHandler (Runtime class dictionary)
- web.web_client_api.shop.trade.Currency - **INHERITS** -> shared_utils.CONST_CONTAINER (Runtime class __bases__)
- web.web_client_api.shop.trade.Currency - **DECLARES_METHOD** -> web.web_client_api.shop.trade.Currency.currencyExternalName (Runtime class dictionary)
- web.web_client_api.shop.trade.Currency - **DECLARES_METHOD** -> web.web_client_api.shop.trade.Currency.currencyInternalName (Runtime class dictionary)
- web.web_client_api.shop.trade.Currency - **DECLARES_METHOD** -> web.web_client_api.shop.trade.Currency.convertExternal (Runtime class dictionary)
- web.web_client_api.shop.trade.ShopItemType - **INHERITS** -> shared_utils.CONST_CONTAINER (Runtime class __bases__)
- web.web_client_api.shop.trade.PremiumAccountBuyer - **INHERITS** -> gui.shared.gui_items.processors.Processor (Runtime class __bases__)
- web.web_client_api.shop.trade.PremiumAccountBuyer - **DECLARES_METHOD** -> web.web_client_api.shop.trade.PremiumAccountBuyer._successHandler (Runtime class dictionary)
- web.web_client_api.shop.trade.PremiumAccountBuyer - **DECLARES_METHOD** -> web.web_client_api.shop.trade.PremiumAccountBuyer._request (Runtime class dictionary)
- web.web_client_api.shop.trade.PremiumAccountBuyer - **DECLARES_METHOD** -> web.web_client_api.shop.trade.PremiumAccountBuyer._errorHandler (Runtime class dictionary)
- web.web_client_api.shop.trade.PremiumAccountBuyer - **DECLARES_METHOD** -> web.web_client_api.shop.trade.PremiumAccountBuyer._PremiumAccountBuyer__getConfirmator (Runtime class dictionary)
- web.web_client_api.shop.trade.BoosterBuyer - **INHERITS** -> gui.shared.gui_items.processors.goodies.BoosterTradeProcessor (Runtime class __bases__)
- web.web_client_api.shop.trade.BoosterBuyer - **DECLARES_METHOD** -> web.web_client_api.shop.trade.BoosterBuyer._successHandler (Runtime class dictionary)
- web.web_client_api.shop.trade.BoosterBuyer - **DECLARES_METHOD** -> web.web_client_api.shop.trade.BoosterBuyer._getOpPrice (Runtime class dictionary)
- web.web_client_api.shop.trade.BoosterBuyer - **DECLARES_METHOD** -> web.web_client_api.shop.trade.BoosterBuyer._request (Runtime class dictionary)
- web.web_client_api.shop.trade - **IMPORTS** -> gui.SystemMessages (Runtime module namespace reference)