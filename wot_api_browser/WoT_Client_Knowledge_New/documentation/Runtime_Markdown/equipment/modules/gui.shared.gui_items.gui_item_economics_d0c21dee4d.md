# gui.shared.gui_items.gui_item_economics

- **Source:** REPL
- **Source Status:** CONFIRMED
- **Topic:** Equipment and Consumables
- **Identifier:** REPL://module/gui.shared.gui_items.gui_item_economics
- **Objects:** 92
- **Updated:** 2026-12-02 11:16:46

## Objects

### gui.shared.gui_items.gui_item_economics

- Type: module
- Evidence Levels: CONFIRMED

**Representation:**

scripts/client/gui/shared/gui_items/gui_item_economics.pyc

**Attributes and Metadata (JSON):**

{
  "attribute_count": 34, 
  "attribute_names": [
    "ActualPrice", 
    "Currency", 
    "GUI_ITEM_TYPE", 
    "IItemsCache", 
    "ITEM_PRICES_EMPTY", 
    "ITEM_PRICE_EMPTY", 
    "ITEM_PRICE_ZERO", 
    "ItemPrice", 
    "ItemPrices", 
    "MONEY_UNDEFINED", 
    "Money", 
    "ZERO_MONEY", 
    "_DisplayPrice", 
    "absolute_import", 
    "cmpByCurrencyWeight", 
    "dependency", 
    "division", 
    "getActionPrc", 
    "getItemBuyPrice", 
    "getMinRentItemPrice", 
    "getPriceTypeAndValue", 
    "getVehicleBattleBoostersLayoutPrice", 
    "getVehicleConsumablesLayoutPrice", 
    "getVehicleOptionalDevicesLayoutPrice", 
    "getVehicleShellsLayoutPrice", 
    "isItemBuyPriceAvailable", 
    "namedtuple", 
    "typing"
  ]
}

**Additional Topics:** User Interface

### gui.shared.gui_items.gui_item_economics.ActualPrice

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

### gui.shared.gui_items.gui_item_economics.Currency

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

### gui.shared.gui_items.gui_item_economics.Currency.convertExternal

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (cls, **kwargs)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.shared.gui_items.gui_item_economics.Currency"
}

**Additional Topics:** User Interface, Localization and Text, Progression and Economy

### gui.shared.gui_items.gui_item_economics.Currency.currencyExternalName

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (cls, currencyName)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.shared.gui_items.gui_item_economics.Currency"
}

**Additional Topics:** User Interface, Progression and Economy

### gui.shared.gui_items.gui_item_economics.Currency.currencyInternalName

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (cls, currencyName)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.shared.gui_items.gui_item_economics.Currency"
}

**Additional Topics:** User Interface, Progression and Economy

### gui.shared.gui_items.gui_item_economics.GUI_ITEM_TYPE

- Type: class
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "attribute_count": 55, 
  "attribute_names": [
    "ACCOUNT_DOSSIER", 
    "ACHIEVEMENT", 
    "ARTEFACTS", 
    "ATTACHMENT", 
    "ATTACHMENT_TYPES", 
    "BADGE", 
    "BATTLE_ABILITY", 
    "BATTLE_BOOSTER", 
    "CAMOUFLAGE", 
    "CHASSIS", 
    "COMMON", 
    "COMMON_C11NS", 
    "COMMON_C11N_COMPATIBLE_WITH_3D_STYLES", 
    "CREW_BOOKS", 
    "CREW_SKINS", 
    "CUSTOMIZATION", 
    "CUSTOMIZATIONS", 
    "CUSTOMIZATIONS_WITHOUT_STYLE", 
    "DECAL", 
    "DEMOUNT_KIT", 
    "EMBLEM", 
    "ENGINE", 
    "EQUIPMENT", 
    "FUEL_TANK", 
    "GUI", 
    "GUN", 
    "INSCRIPTION", 
    "INSIGNIA", 
    "LOOT_BOX", 
    "MENTORING_LICENSE", 
    "MODIFICATION", 
    "MODULE_MECHANIC", 
    "OPTIONALDEVICE", 
    "OUTFIT", 
    "PAINT", 
    "PERSONAL_NUMBER", 
    "PROJECTION_DECAL", 
    "RADIO", 
    "RECERTIFICATION_FORM", 
    "SEQUENCE", 
    "SHELL", 
    "SKILL", 
    "STAT_TRACKER", 
    "STYLE", 
    "TANKMAN", 
    "TANKMAN_DOSSIER", 
    "TURRET", 
    "VEHICLE", 
    "VEHICLE_COMPONENTS", 
    "VEHICLE_DOSSIER", 
    "VEHICLE_MECHANIC", 
    "VEHICLE_MODULES", 
    "VEH_POST_PROGRESSION"
  ], 
  "bases": [
    "shared_utils.CONST_CONTAINER"
  ]
}

**Additional Topics:** User Interface

### gui.shared.gui_items.gui_item_economics.IItemsCache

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

**Additional Topics:** User Interface

### gui.shared.gui_items.gui_item_economics.IItemsCache.compatVehiclesCache

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.shared.gui_items.gui_item_economics.IItemsCache"
}

**Additional Topics:** User Interface, Vehicles

### gui.shared.gui_items.gui_item_economics.IItemsCache.fini

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.shared.gui_items.gui_item_economics.IItemsCache"
}

**Additional Topics:** User Interface

### gui.shared.gui_items.gui_item_economics.IItemsCache.init

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.shared.gui_items.gui_item_economics.IItemsCache"
}

**Additional Topics:** User Interface

### gui.shared.gui_items.gui_item_economics.IItemsCache.items

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.shared.gui_items.gui_item_economics.IItemsCache"
}

**Additional Topics:** User Interface

### gui.shared.gui_items.gui_item_economics.IItemsCache.onDisconnected

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.shared.gui_items.gui_item_economics.IItemsCache"
}

**Additional Topics:** User Interface

### gui.shared.gui_items.gui_item_economics.IItemsCache.update

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.shared.gui_items.gui_item_economics.IItemsCache"
}

**Additional Topics:** User Interface

### gui.shared.gui_items.gui_item_economics.IItemsCache.waitForSync

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.shared.gui_items.gui_item_economics.IItemsCache"
}

**Additional Topics:** Client-Server Communication, User Interface

### gui.shared.gui_items.gui_item_economics.ItemPrice

- Type: class
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "attribute_count": 29, 
  "attribute_names": [
    "_ItemPrice__defPrice", 
    "_ItemPrice__price", 
    "defPrice", 
    "getActionPrc", 
    "getActionPrcAsMoney", 
    "getCurrency", 
    "isActionPrice", 
    "isDefined", 
    "price"
  ], 
  "bases": [
    "__builtin__.object"
  ]
}

**Additional Topics:** User Interface

### gui.shared.gui_items.gui_item_economics.ItemPrice.defPrice

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.shared.gui_items.gui_item_economics.ItemPrice"
}

**Additional Topics:** User Interface

### gui.shared.gui_items.gui_item_economics.ItemPrice.getActionPrc

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.shared.gui_items.gui_item_economics.ItemPrice"
}

**Additional Topics:** User Interface

### gui.shared.gui_items.gui_item_economics.ItemPrice.getActionPrcAsMoney

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.shared.gui_items.gui_item_economics.ItemPrice"
}

**Additional Topics:** User Interface

### gui.shared.gui_items.gui_item_economics.ItemPrice.getCurrency

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.shared.gui_items.gui_item_economics.ItemPrice"
}

**Additional Topics:** User Interface, Progression and Economy

### gui.shared.gui_items.gui_item_economics.ItemPrice.isActionPrice

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.shared.gui_items.gui_item_economics.ItemPrice"
}

**Additional Topics:** User Interface

### gui.shared.gui_items.gui_item_economics.ItemPrice.isDefined

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.shared.gui_items.gui_item_economics.ItemPrice"
}

**Additional Topics:** User Interface

### gui.shared.gui_items.gui_item_economics.ItemPrice.price

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.shared.gui_items.gui_item_economics.ItemPrice"
}

**Additional Topics:** User Interface

### gui.shared.gui_items.gui_item_economics.ItemPrices

- Type: class
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "attribute_count": 18, 
  "attribute_names": [
    "_ItemPrices__itemAltPrice", 
    "_ItemPrices__itemPrice", 
    "_priceValueGenerator", 
    "getMaxValuesAsMoney", 
    "getMinItemPriceByCurrency", 
    "getSum", 
    "hasAltPrice", 
    "hasPriceIn", 
    "itemAltPrice", 
    "itemPrice", 
    "iteritems"
  ], 
  "bases": [
    "__builtin__.object"
  ]
}

**Additional Topics:** User Interface

### gui.shared.gui_items.gui_item_economics.ItemPrices._priceValueGenerator

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, currency)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.shared.gui_items.gui_item_economics.ItemPrices"
}

**Additional Topics:** User Interface

### gui.shared.gui_items.gui_item_economics.ItemPrices.getMaxValuesAsMoney

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.shared.gui_items.gui_item_economics.ItemPrices"
}

**Additional Topics:** User Interface

### gui.shared.gui_items.gui_item_economics.ItemPrices.getMinItemPriceByCurrency

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, currency)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.shared.gui_items.gui_item_economics.ItemPrices"
}

**Additional Topics:** User Interface, Progression and Economy

### gui.shared.gui_items.gui_item_economics.ItemPrices.getSum

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.shared.gui_items.gui_item_economics.ItemPrices"
}

**Additional Topics:** User Interface

### gui.shared.gui_items.gui_item_economics.ItemPrices.hasAltPrice

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.shared.gui_items.gui_item_economics.ItemPrices"
}

**Additional Topics:** User Interface

### gui.shared.gui_items.gui_item_economics.ItemPrices.hasPriceIn

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, currency)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.shared.gui_items.gui_item_economics.ItemPrices"
}

**Additional Topics:** User Interface

### gui.shared.gui_items.gui_item_economics.ItemPrices.itemAltPrice

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.shared.gui_items.gui_item_economics.ItemPrices"
}

**Additional Topics:** User Interface

### gui.shared.gui_items.gui_item_economics.ItemPrices.itemPrice

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.shared.gui_items.gui_item_economics.ItemPrices"
}

**Additional Topics:** User Interface

### gui.shared.gui_items.gui_item_economics.ItemPrices.iteritems

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.shared.gui_items.gui_item_economics.ItemPrices"
}

**Additional Topics:** User Interface

### gui.shared.gui_items.gui_item_economics.Money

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

### gui.shared.gui_items.gui_item_economics.Money._Money__convert

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, function, other)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.shared.gui_items.gui_item_economics.Money"
}

**Additional Topics:** User Interface

### gui.shared.gui_items.gui_item_economics.Money._Money__getCurrenciesIterator

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.shared.gui_items.gui_item_economics.Money"
}

**Additional Topics:** User Interface

### gui.shared.gui_items.gui_item_economics.Money._copy

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (cls, **values)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.shared.gui_items.gui_item_economics.Money"
}

**Additional Topics:** User Interface

### gui.shared.gui_items.gui_item_economics.Money._setValue

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (cls, values, currency, value)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.shared.gui_items.gui_item_economics.Money"
}

**Additional Topics:** User Interface

### gui.shared.gui_items.gui_item_economics.Money.apply

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, formatter)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.shared.gui_items.gui_item_economics.Money"
}

**Additional Topics:** User Interface

### gui.shared.gui_items.gui_item_economics.Money.bpcoin

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.shared.gui_items.gui_item_economics.Money"
}

**Additional Topics:** User Interface

### gui.shared.gui_items.gui_item_economics.Money.copy

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.shared.gui_items.gui_item_economics.Money"
}

**Additional Topics:** User Interface

### gui.shared.gui_items.gui_item_economics.Money.credits

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.shared.gui_items.gui_item_economics.Money"
}

**Additional Topics:** User Interface, Progression and Economy

### gui.shared.gui_items.gui_item_economics.Money.crystal

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.shared.gui_items.gui_item_economics.Money"
}

**Additional Topics:** User Interface

### gui.shared.gui_items.gui_item_economics.Money.currencies

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.shared.gui_items.gui_item_economics.Money"
}

**Additional Topics:** User Interface

### gui.shared.gui_items.gui_item_economics.Money.equipCoin

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.shared.gui_items.gui_item_economics.Money"
}

**Additional Topics:** User Interface

### gui.shared.gui_items.gui_item_economics.Money.eventCoin

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.shared.gui_items.gui_item_economics.Money"
}

**Additional Topics:** Events and Handlers, User Interface

### gui.shared.gui_items.gui_item_economics.Money.exchange

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.shared.gui_items.gui_item_economics.Money"
}

**Additional Topics:** User Interface

### gui.shared.gui_items.gui_item_economics.Money.extractMoneyDict

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (cls, data)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.shared.gui_items.gui_item_economics.Money"
}

**Additional Topics:** User Interface

### gui.shared.gui_items.gui_item_economics.Money.get

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.shared.gui_items.gui_item_economics.Money"
}

**Additional Topics:** User Interface

### gui.shared.gui_items.gui_item_economics.Money.getCurrency

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.shared.gui_items.gui_item_economics.Money"
}

**Additional Topics:** User Interface, Progression and Economy

### gui.shared.gui_items.gui_item_economics.Money.getNegative

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.shared.gui_items.gui_item_economics.Money"
}

**Additional Topics:** User Interface

### gui.shared.gui_items.gui_item_economics.Money.getPositive

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.shared.gui_items.gui_item_economics.Money"
}

**Additional Topics:** User Interface

### gui.shared.gui_items.gui_item_economics.Money.getSetCurrencies

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.shared.gui_items.gui_item_economics.Money"
}

**Additional Topics:** User Interface

### gui.shared.gui_items.gui_item_economics.Money.getShortage

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, price)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.shared.gui_items.gui_item_economics.Money"
}

**Additional Topics:** User Interface

### gui.shared.gui_items.gui_item_economics.Money.getSignValue

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, currency)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.shared.gui_items.gui_item_economics.Money"
}

**Additional Topics:** User Interface

### gui.shared.gui_items.gui_item_economics.Money.gold

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.shared.gui_items.gui_item_economics.Money"
}

**Additional Topics:** User Interface

### gui.shared.gui_items.gui_item_economics.Money.hasMoney

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (cls, data)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.shared.gui_items.gui_item_economics.Money"
}

**Additional Topics:** User Interface

### gui.shared.gui_items.gui_item_economics.Money.isCompound

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.shared.gui_items.gui_item_economics.Money"
}

**Additional Topics:** User Interface

### gui.shared.gui_items.gui_item_economics.Money.isCurrencyDefined

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, currency)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.shared.gui_items.gui_item_economics.Money"
}

**Additional Topics:** User Interface, Progression and Economy

### gui.shared.gui_items.gui_item_economics.Money.isDefined

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.shared.gui_items.gui_item_economics.Money"
}

**Additional Topics:** User Interface

### gui.shared.gui_items.gui_item_economics.Money.isSet

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, currency)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.shared.gui_items.gui_item_economics.Money"
}

**Additional Topics:** User Interface

### gui.shared.gui_items.gui_item_economics.Money.items

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.shared.gui_items.gui_item_economics.Money"
}

**Additional Topics:** User Interface

### gui.shared.gui_items.gui_item_economics.Money.iterallitems

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.shared.gui_items.gui_item_economics.Money"
}

**Additional Topics:** User Interface

### gui.shared.gui_items.gui_item_economics.Money.iteritems

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.shared.gui_items.gui_item_economics.Money"
}

**Additional Topics:** User Interface

### gui.shared.gui_items.gui_item_economics.Money.makeFrom

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (cls, currency, value)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.shared.gui_items.gui_item_economics.Money"
}

**Additional Topics:** User Interface

### gui.shared.gui_items.gui_item_economics.Money.makeFromMoneyTuple

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (cls, moneyTuple)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.shared.gui_items.gui_item_economics.Money"
}

**Additional Topics:** User Interface

### gui.shared.gui_items.gui_item_economics.Money.makeMoney

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (cls, data)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.shared.gui_items.gui_item_economics.Money"
}

**Additional Topics:** User Interface

### gui.shared.gui_items.gui_item_economics.Money.replace

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, currency, value)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.shared.gui_items.gui_item_economics.Money"
}

**Additional Topics:** User Interface

### gui.shared.gui_items.gui_item_economics.Money.replaceAll

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, values)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.shared.gui_items.gui_item_economics.Money"
}

**Additional Topics:** User Interface

### gui.shared.gui_items.gui_item_economics.Money.toAbs

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.shared.gui_items.gui_item_economics.Money"
}

**Additional Topics:** User Interface

### gui.shared.gui_items.gui_item_economics.Money.toDict

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.shared.gui_items.gui_item_economics.Money"
}

**Additional Topics:** User Interface

### gui.shared.gui_items.gui_item_economics.Money.toDictsList

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.shared.gui_items.gui_item_economics.Money"
}

**Additional Topics:** User Interface

### gui.shared.gui_items.gui_item_economics.Money.toMoneyTuple

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.shared.gui_items.gui_item_economics.Money"
}

**Additional Topics:** User Interface

### gui.shared.gui_items.gui_item_economics.Money.toNonNegative

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.shared.gui_items.gui_item_economics.Money"
}

**Additional Topics:** User Interface

### gui.shared.gui_items.gui_item_economics.Money.toSignDict

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.shared.gui_items.gui_item_economics.Money"
}

**Additional Topics:** User Interface

### gui.shared.gui_items.gui_item_economics._DisplayPrice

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

### gui.shared.gui_items.gui_item_economics._DisplayPrice._asdict

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (t)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.shared.gui_items.gui_item_economics._DisplayPrice"
}

**Additional Topics:** User Interface

### gui.shared.gui_items.gui_item_economics._DisplayPrice._make

- Type: method
- Evidence Levels: CONFIRMED

**Documentation:**

Make a new PriceTuple object from a sequence or iterable

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.shared.gui_items.gui_item_economics._DisplayPrice"
}

**Additional Topics:** User Interface

### gui.shared.gui_items.gui_item_economics._DisplayPrice._replace

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (_self, **kwds)

**Documentation:**

Return a new PriceTuple object replacing specified fields with new values

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.shared.gui_items.gui_item_economics._DisplayPrice"
}

**Additional Topics:** User Interface

### gui.shared.gui_items.gui_item_economics._DisplayPrice.cost

- Type: property
- Evidence Levels: CONFIRMED

**Documentation:**

Alias for field number 1

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.shared.gui_items.gui_item_economics._DisplayPrice"
}

**Additional Topics:** User Interface

### gui.shared.gui_items.gui_item_economics._DisplayPrice.type

- Type: property
- Evidence Levels: CONFIRMED

**Documentation:**

Alias for field number 0

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.shared.gui_items.gui_item_economics._DisplayPrice"
}

**Additional Topics:** User Interface

### gui.shared.gui_items.gui_item_economics.cmpByCurrencyWeight

- Type: function
- Evidence Levels: CONFIRMED
- Signature: (p1, p2)

**Attributes and Metadata (JSON):**

{
  "callable": true
}

**Additional Topics:** User Interface, Progression and Economy

### gui.shared.gui_items.gui_item_economics.getActionPrc

- Type: function
- Evidence Levels: CONFIRMED
- Signature: (price, defaultPrice)

**Attributes and Metadata (JSON):**

{
  "callable": true
}

**Additional Topics:** User Interface

### gui.shared.gui_items.gui_item_economics.getItemBuyPrice

- Type: function
- Evidence Levels: CONFIRMED
- Signature: (item, currency, shop)

**Attributes and Metadata (JSON):**

{
  "callable": true
}

**Additional Topics:** User Interface

### gui.shared.gui_items.gui_item_economics.getMinRentItemPrice

- Type: function
- Evidence Levels: CONFIRMED
- Signature: (item)

**Attributes and Metadata (JSON):**

{
  "callable": true
}

**Additional Topics:** User Interface

### gui.shared.gui_items.gui_item_economics.getPriceTypeAndValue

- Type: function
- Evidence Levels: CONFIRMED
- Signature: (item, money, exchangeRate)

**Attributes and Metadata (JSON):**

{
  "callable": true
}

**Additional Topics:** User Interface

### gui.shared.gui_items.gui_item_economics.getVehicleBattleBoostersLayoutPrice

- Type: function
- Evidence Levels: CONFIRMED
- Signature: (vehicle)

**Attributes and Metadata (JSON):**

{
  "callable": true
}

### gui.shared.gui_items.gui_item_economics.getVehicleConsumablesLayoutPrice

- Type: function
- Evidence Levels: CONFIRMED
- Signature: (vehicle)

**Attributes and Metadata (JSON):**

{
  "callable": true
}

**Additional Topics:** User Interface, Vehicles

### gui.shared.gui_items.gui_item_economics.getVehicleOptionalDevicesLayoutPrice

- Type: function
- Evidence Levels: CONFIRMED
- Signature: (vehicle)

**Attributes and Metadata (JSON):**

{
  "callable": true
}

### gui.shared.gui_items.gui_item_economics.getVehicleShellsLayoutPrice

- Type: function
- Evidence Levels: CONFIRMED
- Signature: (*args, **kwargs)

**Attributes and Metadata (JSON):**

{
  "callable": true
}

**Additional Topics:** Ballistics and Shells, User Interface, Vehicles

### gui.shared.gui_items.gui_item_economics.isItemBuyPriceAvailable

- Type: function
- Evidence Levels: CONFIRMED
- Signature: (item, itemPrice, shop)

**Attributes and Metadata (JSON):**

{
  "callable": true
}

**Additional Topics:** User Interface

### gui.shared.gui_items.gui_item_economics.namedtuple

- Type: function
- Evidence Levels: CONFIRMED
- Signature: (*args, **kwargs)

**Attributes and Metadata (JSON):**

{
  "callable": true
}

**Additional Topics:** User Interface

## Relationships

- gui.shared.gui_items.gui_item_economics._DisplayPrice - **INHERITS** -> __builtin__.tuple (Runtime class __bases__)
- gui.shared.gui_items.gui_item_economics._DisplayPrice - **DECLARES_METHOD** -> gui.shared.gui_items.gui_item_economics._DisplayPrice._make (Runtime class dictionary)
- gui.shared.gui_items.gui_item_economics._DisplayPrice - **DECLARES_METHOD** -> gui.shared.gui_items.gui_item_economics._DisplayPrice._replace (Runtime class dictionary)
- gui.shared.gui_items.gui_item_economics._DisplayPrice - **DECLARES_PROPERTY** -> gui.shared.gui_items.gui_item_economics._DisplayPrice.cost (Runtime property descriptor)
- gui.shared.gui_items.gui_item_economics._DisplayPrice - **DECLARES_METHOD** -> gui.shared.gui_items.gui_item_economics._DisplayPrice._asdict (Runtime class dictionary)
- gui.shared.gui_items.gui_item_economics._DisplayPrice - **DECLARES_PROPERTY** -> gui.shared.gui_items.gui_item_economics._DisplayPrice.type (Runtime property descriptor)
- gui.shared.gui_items.gui_item_economics.ItemPrices - **INHERITS** -> __builtin__.object (Runtime class __bases__)
- gui.shared.gui_items.gui_item_economics.ItemPrices - **DECLARES_METHOD** -> gui.shared.gui_items.gui_item_economics.ItemPrices.getMinItemPriceByCurrency (Runtime class dictionary)
- gui.shared.gui_items.gui_item_economics.ItemPrices - **DECLARES_PROPERTY** -> gui.shared.gui_items.gui_item_economics.ItemPrices.itemAltPrice (Runtime property descriptor)
- gui.shared.gui_items.gui_item_economics.ItemPrices - **DECLARES_METHOD** -> gui.shared.gui_items.gui_item_economics.ItemPrices.getMaxValuesAsMoney (Runtime class dictionary)
- gui.shared.gui_items.gui_item_economics.ItemPrices - **DECLARES_METHOD** -> gui.shared.gui_items.gui_item_economics.ItemPrices.hasPriceIn (Runtime class dictionary)
- gui.shared.gui_items.gui_item_economics.ItemPrices - **DECLARES_PROPERTY** -> gui.shared.gui_items.gui_item_economics.ItemPrices.itemPrice (Runtime property descriptor)
- gui.shared.gui_items.gui_item_economics.ItemPrices - **DECLARES_METHOD** -> gui.shared.gui_items.gui_item_economics.ItemPrices.getSum (Runtime class dictionary)
- gui.shared.gui_items.gui_item_economics.ItemPrices - **DECLARES_METHOD** -> gui.shared.gui_items.gui_item_economics.ItemPrices._priceValueGenerator (Runtime class dictionary)
- gui.shared.gui_items.gui_item_economics.ItemPrices - **DECLARES_METHOD** -> gui.shared.gui_items.gui_item_economics.ItemPrices.iteritems (Runtime class dictionary)
- gui.shared.gui_items.gui_item_economics.ItemPrices - **DECLARES_METHOD** -> gui.shared.gui_items.gui_item_economics.ItemPrices.hasAltPrice (Runtime class dictionary)
- gui.shared.gui_items.gui_item_economics - **IMPORTS** -> helpers.dependency (Runtime module namespace reference)
- gui.shared.gui_items.gui_item_economics.ItemPrice - **INHERITS** -> __builtin__.object (Runtime class __bases__)
- gui.shared.gui_items.gui_item_economics.ItemPrice - **DECLARES_PROPERTY** -> gui.shared.gui_items.gui_item_economics.ItemPrice.price (Runtime property descriptor)
- gui.shared.gui_items.gui_item_economics.ItemPrice - **DECLARES_METHOD** -> gui.shared.gui_items.gui_item_economics.ItemPrice.getCurrency (Runtime class dictionary)
- gui.shared.gui_items.gui_item_economics.ItemPrice - **DECLARES_METHOD** -> gui.shared.gui_items.gui_item_economics.ItemPrice.isDefined (Runtime class dictionary)
- gui.shared.gui_items.gui_item_economics.ItemPrice - **DECLARES_PROPERTY** -> gui.shared.gui_items.gui_item_economics.ItemPrice.defPrice (Runtime property descriptor)
- gui.shared.gui_items.gui_item_economics.ItemPrice - **DECLARES_METHOD** -> gui.shared.gui_items.gui_item_economics.ItemPrice.getActionPrcAsMoney (Runtime class dictionary)
- gui.shared.gui_items.gui_item_economics.ItemPrice - **DECLARES_METHOD** -> gui.shared.gui_items.gui_item_economics.ItemPrice.getActionPrc (Runtime class dictionary)
- gui.shared.gui_items.gui_item_economics.ItemPrice - **DECLARES_METHOD** -> gui.shared.gui_items.gui_item_economics.ItemPrice.isActionPrice (Runtime class dictionary)
- gui.shared.gui_items.gui_item_economics.Money - **INHERITS** -> __builtin__.object (Runtime class __bases__)
- gui.shared.gui_items.gui_item_economics.Money - **DECLARES_PROPERTY** -> gui.shared.gui_items.gui_item_economics.Money.gold (Runtime property descriptor)
- gui.shared.gui_items.gui_item_economics.Money - **DECLARES_METHOD** -> gui.shared.gui_items.gui_item_economics.Money.getShortage (Runtime class dictionary)
- gui.shared.gui_items.gui_item_economics.Money - **DECLARES_METHOD** -> gui.shared.gui_items.gui_item_economics.Money.replace (Runtime class dictionary)
- gui.shared.gui_items.gui_item_economics.Money - **DECLARES_METHOD** -> gui.shared.gui_items.gui_item_economics.Money._setValue (Runtime class dictionary)
- gui.shared.gui_items.gui_item_economics.Money - **DECLARES_METHOD** -> gui.shared.gui_items.gui_item_economics.Money.apply (Runtime class dictionary)
- gui.shared.gui_items.gui_item_economics.Money - **DECLARES_PROPERTY** -> gui.shared.gui_items.gui_item_economics.Money.eventCoin (Runtime property descriptor)
- gui.shared.gui_items.gui_item_economics.Money - **DECLARES_PROPERTY** -> gui.shared.gui_items.gui_item_economics.Money.equipCoin (Runtime property descriptor)
- gui.shared.gui_items.gui_item_economics.Money - **DECLARES_METHOD** -> gui.shared.gui_items.gui_item_economics.Money.iterallitems (Runtime class dictionary)
- gui.shared.gui_items.gui_item_economics.Money - **DECLARES_METHOD** -> gui.shared.gui_items.gui_item_economics.Money.getNegative (Runtime class dictionary)
- gui.shared.gui_items.gui_item_economics.Money - **DECLARES_METHOD** -> gui.shared.gui_items.gui_item_economics.Money.toMoneyTuple (Runtime class dictionary)
- gui.shared.gui_items.gui_item_economics.Money - **DECLARES_METHOD** -> gui.shared.gui_items.gui_item_economics.Money.hasMoney (Runtime class dictionary)
- gui.shared.gui_items.gui_item_economics.Money - **DECLARES_METHOD** -> gui.shared.gui_items.gui_item_economics.Money.get (Runtime class dictionary)
- gui.shared.gui_items.gui_item_economics.Money - **DECLARES_PROPERTY** -> gui.shared.gui_items.gui_item_economics.Money.bpcoin (Runtime property descriptor)
- gui.shared.gui_items.gui_item_economics.Money - **DECLARES_METHOD** -> gui.shared.gui_items.gui_item_economics.Money.replaceAll (Runtime class dictionary)
- gui.shared.gui_items.gui_item_economics.Money - **DECLARES_METHOD** -> gui.shared.gui_items.gui_item_economics.Money.iteritems (Runtime class dictionary)
- gui.shared.gui_items.gui_item_economics.Money - **DECLARES_METHOD** -> gui.shared.gui_items.gui_item_economics.Money.copy (Runtime class dictionary)
- gui.shared.gui_items.gui_item_economics.Money - **DECLARES_PROPERTY** -> gui.shared.gui_items.gui_item_economics.Money.crystal (Runtime property descriptor)
- gui.shared.gui_items.gui_item_economics.Money - **DECLARES_METHOD** -> gui.shared.gui_items.gui_item_economics.Money._Money__getCurrenciesIterator (Runtime class dictionary)
- gui.shared.gui_items.gui_item_economics.Money - **DECLARES_METHOD** -> gui.shared.gui_items.gui_item_economics.Money.getPositive (Runtime class dictionary)
- gui.shared.gui_items.gui_item_economics.Money - **DECLARES_METHOD** -> gui.shared.gui_items.gui_item_economics.Money.toAbs (Runtime class dictionary)
- gui.shared.gui_items.gui_item_economics.Money - **DECLARES_METHOD** -> gui.shared.gui_items.gui_item_economics.Money.getCurrency (Runtime class dictionary)
- gui.shared.gui_items.gui_item_economics.Money - **DECLARES_METHOD** -> gui.shared.gui_items.gui_item_economics.Money.isDefined (Runtime class dictionary)
- gui.shared.gui_items.gui_item_economics.Money - **DECLARES_METHOD** -> gui.shared.gui_items.gui_item_economics.Money.makeFromMoneyTuple (Runtime class dictionary)
- gui.shared.gui_items.gui_item_economics.Money - **DECLARES_METHOD** -> gui.shared.gui_items.gui_item_economics.Money.makeMoney (Runtime class dictionary)
- gui.shared.gui_items.gui_item_economics.Money - **DECLARES_METHOD** -> gui.shared.gui_items.gui_item_economics.Money.isCompound (Runtime class dictionary)
- gui.shared.gui_items.gui_item_economics.Money - **DECLARES_METHOD** -> gui.shared.gui_items.gui_item_economics.Money.extractMoneyDict (Runtime class dictionary)
- gui.shared.gui_items.gui_item_economics.Money - **DECLARES_METHOD** -> gui.shared.gui_items.gui_item_economics.Money._Money__convert (Runtime class dictionary)
- gui.shared.gui_items.gui_item_economics.Money - **DECLARES_METHOD** -> gui.shared.gui_items.gui_item_economics.Money.isSet (Runtime class dictionary)
- gui.shared.gui_items.gui_item_economics.Money - **DECLARES_PROPERTY** -> gui.shared.gui_items.gui_item_economics.Money.currencies (Runtime property descriptor)
- gui.shared.gui_items.gui_item_economics.Money - **DECLARES_METHOD** -> gui.shared.gui_items.gui_item_economics.Money.exchange (Runtime class dictionary)
- gui.shared.gui_items.gui_item_economics.Money - **DECLARES_METHOD** -> gui.shared.gui_items.gui_item_economics.Money.makeFrom (Runtime class dictionary)
- gui.shared.gui_items.gui_item_economics.Money - **DECLARES_METHOD** -> gui.shared.gui_items.gui_item_economics.Money.isCurrencyDefined (Runtime class dictionary)
- gui.shared.gui_items.gui_item_economics.Money - **DECLARES_METHOD** -> gui.shared.gui_items.gui_item_economics.Money._copy (Runtime class dictionary)
- gui.shared.gui_items.gui_item_economics.Money - **DECLARES_METHOD** -> gui.shared.gui_items.gui_item_economics.Money.toNonNegative (Runtime class dictionary)
- gui.shared.gui_items.gui_item_economics.Money - **DECLARES_METHOD** -> gui.shared.gui_items.gui_item_economics.Money.toDictsList (Runtime class dictionary)
- gui.shared.gui_items.gui_item_economics.Money - **DECLARES_METHOD** -> gui.shared.gui_items.gui_item_economics.Money.toSignDict (Runtime class dictionary)
- gui.shared.gui_items.gui_item_economics.Money - **DECLARES_METHOD** -> gui.shared.gui_items.gui_item_economics.Money.getSetCurrencies (Runtime class dictionary)
- gui.shared.gui_items.gui_item_economics.Money - **DECLARES_PROPERTY** -> gui.shared.gui_items.gui_item_economics.Money.credits (Runtime property descriptor)
- gui.shared.gui_items.gui_item_economics.Money - **DECLARES_METHOD** -> gui.shared.gui_items.gui_item_economics.Money.items (Runtime class dictionary)
- gui.shared.gui_items.gui_item_economics.Money - **DECLARES_METHOD** -> gui.shared.gui_items.gui_item_economics.Money.toDict (Runtime class dictionary)
- gui.shared.gui_items.gui_item_economics.Money - **DECLARES_METHOD** -> gui.shared.gui_items.gui_item_economics.Money.getSignValue (Runtime class dictionary)
- gui.shared.gui_items.gui_item_economics.Currency - **INHERITS** -> shared_utils.CONST_CONTAINER (Runtime class __bases__)
- gui.shared.gui_items.gui_item_economics.Currency - **DECLARES_METHOD** -> gui.shared.gui_items.gui_item_economics.Currency.currencyExternalName (Runtime class dictionary)
- gui.shared.gui_items.gui_item_economics.Currency - **DECLARES_METHOD** -> gui.shared.gui_items.gui_item_economics.Currency.currencyInternalName (Runtime class dictionary)
- gui.shared.gui_items.gui_item_economics.Currency - **DECLARES_METHOD** -> gui.shared.gui_items.gui_item_economics.Currency.convertExternal (Runtime class dictionary)
- gui.shared.gui_items.gui_item_economics.ActualPrice - **INHERITS** -> __builtin__.object (Runtime class __bases__)
- gui.shared.gui_items.gui_item_economics - **IMPORTS** -> typing (Runtime module namespace reference)
- gui.shared.gui_items.gui_item_economics.IItemsCache - **INHERITS** -> skeletons.gui.shared.utils.requesters.IRequester (Runtime class __bases__)
- gui.shared.gui_items.gui_item_economics.IItemsCache - **DECLARES_PROPERTY** -> gui.shared.gui_items.gui_item_economics.IItemsCache.waitForSync (Runtime property descriptor)
- gui.shared.gui_items.gui_item_economics.IItemsCache - **DECLARES_PROPERTY** -> gui.shared.gui_items.gui_item_economics.IItemsCache.items (Runtime property descriptor)
- gui.shared.gui_items.gui_item_economics.IItemsCache - **DECLARES_PROPERTY** -> gui.shared.gui_items.gui_item_economics.IItemsCache.compatVehiclesCache (Runtime property descriptor)
- gui.shared.gui_items.gui_item_economics.IItemsCache - **DECLARES_METHOD** -> gui.shared.gui_items.gui_item_economics.IItemsCache.update (Runtime class dictionary)
- gui.shared.gui_items.gui_item_economics.IItemsCache - **DECLARES_METHOD** -> gui.shared.gui_items.gui_item_economics.IItemsCache.fini (Runtime class dictionary)
- gui.shared.gui_items.gui_item_economics.IItemsCache - **DECLARES_METHOD** -> gui.shared.gui_items.gui_item_economics.IItemsCache.init (Runtime class dictionary)
- gui.shared.gui_items.gui_item_economics.IItemsCache - **DECLARES_METHOD** -> gui.shared.gui_items.gui_item_economics.IItemsCache.onDisconnected (Runtime class dictionary)
- gui.shared.gui_items.gui_item_economics.GUI_ITEM_TYPE - **INHERITS** -> shared_utils.CONST_CONTAINER (Runtime class __bases__)