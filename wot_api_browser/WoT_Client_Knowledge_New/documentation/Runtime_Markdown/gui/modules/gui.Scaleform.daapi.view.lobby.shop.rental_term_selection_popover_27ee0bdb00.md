# gui.Scaleform.daapi.view.lobby.shop.rental_term_selection_popover

- **Source:** REPL
- **Source Status:** CONFIRMED
- **Topic:** User Interface
- **Identifier:** REPL://module/gui.Scaleform.daapi.view.lobby.shop.rental_term_selection_popover
- **Objects:** 81
- **Updated:** 2026-12-02 11:01:56

## Objects

### gui.Scaleform.daapi.view.lobby.shop.rental_term_selection_popover

- Type: module
- Evidence Levels: CONFIRMED

**Representation:**

scripts/client/gui/Scaleform/daapi/view/lobby/shop/rental_term_selection_popover.pyc

**Attributes and Metadata (JSON):**

{
  "attribute_count": 31, 
  "attribute_names": [
    "EVENT_BUS_SCOPE", 
    "GameSeasonType", 
    "IItemsCache", 
    "ItemPrice", 
    "Money", 
    "R", 
    "RentType", 
    "RentalTermSelectionPopover", 
    "RentalTermSelectionPopoverMeta", 
    "STORE", 
    "SeasonRentDuration", 
    "ShopEvent", 
    "SoftException", 
    "_NOT_RENT_IDX", 
    "_SEASON_RENT_TERMS", 
    "absolute_import", 
    "backport", 
    "constants", 
    "dependency", 
    "getItemPricesVO", 
    "getMoneyVO", 
    "i18n", 
    "isWithinMaxRentTime", 
    "parseRentID", 
    "text_styles"
  ]
}

### gui.Scaleform.daapi.view.lobby.shop.rental_term_selection_popover.EVENT_BUS_SCOPE

- Type: class
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "attribute_count": 11, 
  "attribute_names": [
    "ALL", 
    "BATTLE", 
    "DEFAULT", 
    "GLOBAL", 
    "LOBBY", 
    "STATS", 
    "STRONGHOLD"
  ], 
  "bases": [
    "__builtin__.object"
  ]
}

### gui.Scaleform.daapi.view.lobby.shop.rental_term_selection_popover.GameSeasonType

- Type: class
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "attribute_count": 12, 
  "attribute_names": [
    "BATTLE_ROYALE", 
    "COMP7", 
    "EPIC", 
    "EVENT_BATTLES", 
    "GRINCH", 
    "MAPBOX", 
    "NONE", 
    "RANKED"
  ], 
  "bases": [
    "__builtin__.object"
  ]
}

### gui.Scaleform.daapi.view.lobby.shop.rental_term_selection_popover.IItemsCache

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

### gui.Scaleform.daapi.view.lobby.shop.rental_term_selection_popover.IItemsCache.compatVehiclesCache

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.Scaleform.daapi.view.lobby.shop.rental_term_selection_popover.IItemsCache"
}

### gui.Scaleform.daapi.view.lobby.shop.rental_term_selection_popover.IItemsCache.fini

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.lobby.shop.rental_term_selection_popover.IItemsCache"
}

### gui.Scaleform.daapi.view.lobby.shop.rental_term_selection_popover.IItemsCache.init

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.lobby.shop.rental_term_selection_popover.IItemsCache"
}

### gui.Scaleform.daapi.view.lobby.shop.rental_term_selection_popover.IItemsCache.items

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.Scaleform.daapi.view.lobby.shop.rental_term_selection_popover.IItemsCache"
}

### gui.Scaleform.daapi.view.lobby.shop.rental_term_selection_popover.IItemsCache.onDisconnected

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.lobby.shop.rental_term_selection_popover.IItemsCache"
}

### gui.Scaleform.daapi.view.lobby.shop.rental_term_selection_popover.IItemsCache.update

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.lobby.shop.rental_term_selection_popover.IItemsCache"
}

### gui.Scaleform.daapi.view.lobby.shop.rental_term_selection_popover.IItemsCache.waitForSync

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.Scaleform.daapi.view.lobby.shop.rental_term_selection_popover.IItemsCache"
}

### gui.Scaleform.daapi.view.lobby.shop.rental_term_selection_popover.ItemPrice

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

### gui.Scaleform.daapi.view.lobby.shop.rental_term_selection_popover.ItemPrice.defPrice

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.Scaleform.daapi.view.lobby.shop.rental_term_selection_popover.ItemPrice"
}

### gui.Scaleform.daapi.view.lobby.shop.rental_term_selection_popover.ItemPrice.getActionPrc

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.lobby.shop.rental_term_selection_popover.ItemPrice"
}

### gui.Scaleform.daapi.view.lobby.shop.rental_term_selection_popover.ItemPrice.getActionPrcAsMoney

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.lobby.shop.rental_term_selection_popover.ItemPrice"
}

### gui.Scaleform.daapi.view.lobby.shop.rental_term_selection_popover.ItemPrice.getCurrency

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.lobby.shop.rental_term_selection_popover.ItemPrice"
}

### gui.Scaleform.daapi.view.lobby.shop.rental_term_selection_popover.ItemPrice.isActionPrice

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.lobby.shop.rental_term_selection_popover.ItemPrice"
}

### gui.Scaleform.daapi.view.lobby.shop.rental_term_selection_popover.ItemPrice.isDefined

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.lobby.shop.rental_term_selection_popover.ItemPrice"
}

### gui.Scaleform.daapi.view.lobby.shop.rental_term_selection_popover.ItemPrice.price

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.Scaleform.daapi.view.lobby.shop.rental_term_selection_popover.ItemPrice"
}

### gui.Scaleform.daapi.view.lobby.shop.rental_term_selection_popover.Money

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

### gui.Scaleform.daapi.view.lobby.shop.rental_term_selection_popover.Money._Money__convert

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, function, other)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.lobby.shop.rental_term_selection_popover.Money"
}

### gui.Scaleform.daapi.view.lobby.shop.rental_term_selection_popover.Money._Money__getCurrenciesIterator

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.lobby.shop.rental_term_selection_popover.Money"
}

### gui.Scaleform.daapi.view.lobby.shop.rental_term_selection_popover.Money._copy

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (cls, **values)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.lobby.shop.rental_term_selection_popover.Money"
}

### gui.Scaleform.daapi.view.lobby.shop.rental_term_selection_popover.Money._setValue

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (cls, values, currency, value)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.lobby.shop.rental_term_selection_popover.Money"
}

### gui.Scaleform.daapi.view.lobby.shop.rental_term_selection_popover.Money.apply

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, formatter)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.lobby.shop.rental_term_selection_popover.Money"
}

### gui.Scaleform.daapi.view.lobby.shop.rental_term_selection_popover.Money.bpcoin

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.Scaleform.daapi.view.lobby.shop.rental_term_selection_popover.Money"
}

### gui.Scaleform.daapi.view.lobby.shop.rental_term_selection_popover.Money.copy

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.lobby.shop.rental_term_selection_popover.Money"
}

### gui.Scaleform.daapi.view.lobby.shop.rental_term_selection_popover.Money.credits

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.Scaleform.daapi.view.lobby.shop.rental_term_selection_popover.Money"
}

### gui.Scaleform.daapi.view.lobby.shop.rental_term_selection_popover.Money.crystal

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.Scaleform.daapi.view.lobby.shop.rental_term_selection_popover.Money"
}

### gui.Scaleform.daapi.view.lobby.shop.rental_term_selection_popover.Money.currencies

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.Scaleform.daapi.view.lobby.shop.rental_term_selection_popover.Money"
}

### gui.Scaleform.daapi.view.lobby.shop.rental_term_selection_popover.Money.equipCoin

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.Scaleform.daapi.view.lobby.shop.rental_term_selection_popover.Money"
}

### gui.Scaleform.daapi.view.lobby.shop.rental_term_selection_popover.Money.eventCoin

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.Scaleform.daapi.view.lobby.shop.rental_term_selection_popover.Money"
}

### gui.Scaleform.daapi.view.lobby.shop.rental_term_selection_popover.Money.exchange

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.lobby.shop.rental_term_selection_popover.Money"
}

### gui.Scaleform.daapi.view.lobby.shop.rental_term_selection_popover.Money.extractMoneyDict

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (cls, data)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.lobby.shop.rental_term_selection_popover.Money"
}

### gui.Scaleform.daapi.view.lobby.shop.rental_term_selection_popover.Money.get

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.lobby.shop.rental_term_selection_popover.Money"
}

### gui.Scaleform.daapi.view.lobby.shop.rental_term_selection_popover.Money.getCurrency

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.lobby.shop.rental_term_selection_popover.Money"
}

### gui.Scaleform.daapi.view.lobby.shop.rental_term_selection_popover.Money.getNegative

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.lobby.shop.rental_term_selection_popover.Money"
}

### gui.Scaleform.daapi.view.lobby.shop.rental_term_selection_popover.Money.getPositive

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.lobby.shop.rental_term_selection_popover.Money"
}

### gui.Scaleform.daapi.view.lobby.shop.rental_term_selection_popover.Money.getSetCurrencies

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.lobby.shop.rental_term_selection_popover.Money"
}

### gui.Scaleform.daapi.view.lobby.shop.rental_term_selection_popover.Money.getShortage

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, price)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.lobby.shop.rental_term_selection_popover.Money"
}

### gui.Scaleform.daapi.view.lobby.shop.rental_term_selection_popover.Money.getSignValue

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, currency)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.lobby.shop.rental_term_selection_popover.Money"
}

### gui.Scaleform.daapi.view.lobby.shop.rental_term_selection_popover.Money.gold

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.Scaleform.daapi.view.lobby.shop.rental_term_selection_popover.Money"
}

### gui.Scaleform.daapi.view.lobby.shop.rental_term_selection_popover.Money.hasMoney

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (cls, data)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.lobby.shop.rental_term_selection_popover.Money"
}

### gui.Scaleform.daapi.view.lobby.shop.rental_term_selection_popover.Money.isCompound

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.lobby.shop.rental_term_selection_popover.Money"
}

### gui.Scaleform.daapi.view.lobby.shop.rental_term_selection_popover.Money.isCurrencyDefined

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, currency)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.lobby.shop.rental_term_selection_popover.Money"
}

### gui.Scaleform.daapi.view.lobby.shop.rental_term_selection_popover.Money.isDefined

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.lobby.shop.rental_term_selection_popover.Money"
}

### gui.Scaleform.daapi.view.lobby.shop.rental_term_selection_popover.Money.isSet

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, currency)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.lobby.shop.rental_term_selection_popover.Money"
}

### gui.Scaleform.daapi.view.lobby.shop.rental_term_selection_popover.Money.items

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.lobby.shop.rental_term_selection_popover.Money"
}

### gui.Scaleform.daapi.view.lobby.shop.rental_term_selection_popover.Money.iterallitems

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.lobby.shop.rental_term_selection_popover.Money"
}

### gui.Scaleform.daapi.view.lobby.shop.rental_term_selection_popover.Money.iteritems

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.lobby.shop.rental_term_selection_popover.Money"
}

### gui.Scaleform.daapi.view.lobby.shop.rental_term_selection_popover.Money.makeFrom

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (cls, currency, value)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.lobby.shop.rental_term_selection_popover.Money"
}

### gui.Scaleform.daapi.view.lobby.shop.rental_term_selection_popover.Money.makeFromMoneyTuple

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (cls, moneyTuple)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.lobby.shop.rental_term_selection_popover.Money"
}

### gui.Scaleform.daapi.view.lobby.shop.rental_term_selection_popover.Money.makeMoney

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (cls, data)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.lobby.shop.rental_term_selection_popover.Money"
}

### gui.Scaleform.daapi.view.lobby.shop.rental_term_selection_popover.Money.replace

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, currency, value)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.lobby.shop.rental_term_selection_popover.Money"
}

### gui.Scaleform.daapi.view.lobby.shop.rental_term_selection_popover.Money.replaceAll

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, values)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.lobby.shop.rental_term_selection_popover.Money"
}

### gui.Scaleform.daapi.view.lobby.shop.rental_term_selection_popover.Money.toAbs

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.lobby.shop.rental_term_selection_popover.Money"
}

### gui.Scaleform.daapi.view.lobby.shop.rental_term_selection_popover.Money.toDict

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.lobby.shop.rental_term_selection_popover.Money"
}

### gui.Scaleform.daapi.view.lobby.shop.rental_term_selection_popover.Money.toDictsList

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.lobby.shop.rental_term_selection_popover.Money"
}

### gui.Scaleform.daapi.view.lobby.shop.rental_term_selection_popover.Money.toMoneyTuple

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.lobby.shop.rental_term_selection_popover.Money"
}

### gui.Scaleform.daapi.view.lobby.shop.rental_term_selection_popover.Money.toNonNegative

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.lobby.shop.rental_term_selection_popover.Money"
}

### gui.Scaleform.daapi.view.lobby.shop.rental_term_selection_popover.Money.toSignDict

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.lobby.shop.rental_term_selection_popover.Money"
}

### gui.Scaleform.daapi.view.lobby.shop.rental_term_selection_popover.R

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

**Additional Topics:** XML and Game Configuration

### gui.Scaleform.daapi.view.lobby.shop.rental_term_selection_popover.RentType

- Type: class
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "attribute_count": 12, 
  "attribute_names": [
    "BATTLES_RENT", 
    "NO_RENT", 
    "SEASON_CYCLE_RENT", 
    "SEASON_RENT", 
    "TELECOM_RENT", 
    "TIME_RENT", 
    "WINS_RENT", 
    "WOTPLUS_RENT"
  ], 
  "bases": [
    "__builtin__.object"
  ]
}

### gui.Scaleform.daapi.view.lobby.shop.rental_term_selection_popover.RentalTermSelectionPopover

- Type: class
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "attribute_count": 8, 
  "attribute_names": [
    "_RentalTermSelectionPopover__getInitialVO", 
    "_RentalTermSelectionPopover__onItemCacheSyncCompleted", 
    "_populate", 
    "itemsCache", 
    "selectTerm"
  ], 
  "bases": [
    "gui.Scaleform.daapi.view.meta.RentalTermSelectionPopoverMeta.RentalTermSelectionPopoverMeta"
  ]
}

### gui.Scaleform.daapi.view.lobby.shop.rental_term_selection_popover.RentalTermSelectionPopover._RentalTermSelectionPopover__getInitialVO

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.lobby.shop.rental_term_selection_popover.RentalTermSelectionPopover"
}

### gui.Scaleform.daapi.view.lobby.shop.rental_term_selection_popover.RentalTermSelectionPopover._RentalTermSelectionPopover__onItemCacheSyncCompleted

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, *args)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.lobby.shop.rental_term_selection_popover.RentalTermSelectionPopover"
}

### gui.Scaleform.daapi.view.lobby.shop.rental_term_selection_popover.RentalTermSelectionPopover._populate

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.lobby.shop.rental_term_selection_popover.RentalTermSelectionPopover"
}

### gui.Scaleform.daapi.view.lobby.shop.rental_term_selection_popover.RentalTermSelectionPopover.selectTerm

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, itemId)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.lobby.shop.rental_term_selection_popover.RentalTermSelectionPopover"
}

### gui.Scaleform.daapi.view.lobby.shop.rental_term_selection_popover.RentalTermSelectionPopoverMeta

- Type: class
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "attribute_count": 4, 
  "attribute_names": [
    "as_setInitDataS", 
    "selectTerm"
  ], 
  "bases": [
    "gui.Scaleform.daapi.view.lobby.popover.SmartPopOverView.SmartPopOverView"
  ]
}

### gui.Scaleform.daapi.view.lobby.shop.rental_term_selection_popover.RentalTermSelectionPopoverMeta.as_setInitDataS

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, data)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.lobby.shop.rental_term_selection_popover.RentalTermSelectionPopoverMeta"
}

### gui.Scaleform.daapi.view.lobby.shop.rental_term_selection_popover.RentalTermSelectionPopoverMeta.selectTerm

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, itemId)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.lobby.shop.rental_term_selection_popover.RentalTermSelectionPopoverMeta"
}

### gui.Scaleform.daapi.view.lobby.shop.rental_term_selection_popover.STORE

- Type: class
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "attribute_count": 25, 
  "attribute_names": [
    "CONGRATULATIONANIM_BACKLABEL", 
    "CONGRATULATIONANIM_BUYINGLABEL", 
    "CONGRATULATIONANIM_COLLECTIBLELABEL", 
    "CONGRATULATIONANIM_CONFIRMLABEL", 
    "CONGRATULATIONANIM_DESCRIPTIONLABEL_STYLE", 
    "CONGRATULATIONANIM_RESTORELABEL", 
    "CONGRATULATIONANIM_SHOWPREVIEWBTNLABEL", 
    "RENTALTERMSELECTIONPOPOVER_TERMSLOT30DAYS", 
    "RENTALTERMSELECTIONPOPOVER_TERMSLOT3DAYS", 
    "RENTALTERMSELECTIONPOPOVER_TERMSLOT7DAYS", 
    "RENTALTERMSELECTIONPOPOVER_TERMSLOTALLDAYS_ENUM", 
    "RENTALTERMSELECTIONPOPOVER_TERMSLOTANY", 
    "RENTALTERMSELECTIONPOPOVER_TERMSLOTSEASON_EPICCYCLE", 
    "RENTALTERMSELECTIONPOPOVER_TERMSLOTSEASON_EPICSEASON", 
    "RENTALTERMSELECTIONPOPOVER_TERMSLOTSEASON_RANKEDCYCLE", 
    "RENTALTERMSELECTIONPOPOVER_TERMSLOTSEASON_RANKEDSEASON", 
    "RENTALTERMSELECTIONPOPOVER_TERMSLOTUNLIM", 
    "RENTALTERMSELECTIONPOPOVER_TITLELABEL", 
    "SELLCONFIRMATIONPOPOVER_PRICELABEL", 
    "SELLCONFIRMATIONPOPOVER_TITLELABEL", 
    "getRentTermDays"
  ], 
  "bases": [
    "__builtin__.object"
  ]
}

**Additional Topics:** Store and Purchases

### gui.Scaleform.daapi.view.lobby.shop.rental_term_selection_popover.STORE.getRentTermDays

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (cls, days)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.lobby.shop.rental_term_selection_popover.STORE"
}

**Additional Topics:** Store and Purchases

### gui.Scaleform.daapi.view.lobby.shop.rental_term_selection_popover.SeasonRentDuration

- Type: class
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "attribute_count": 6, 
  "attribute_names": [
    "ENTIRE_SEASON", 
    "SEASON_CYCLE"
  ], 
  "bases": [
    "__builtin__.object"
  ]
}

### gui.Scaleform.daapi.view.lobby.shop.rental_term_selection_popover.ShopEvent

- Type: class
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "attribute_count": 8, 
  "attribute_names": [
    "CONFIRM_TRADE_IN", 
    "SELECT_RENT_TERM", 
    "SHOP_ACTIVATED", 
    "SHOP_DATA_UNAVAILABLE", 
    "SHOP_DEACTIVATED", 
    "SHOP_ON_TIMER"
  ], 
  "bases": [
    "gui.shared.events.HasCtxEvent"
  ]
}

### gui.Scaleform.daapi.view.lobby.shop.rental_term_selection_popover.SoftException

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

### gui.Scaleform.daapi.view.lobby.shop.rental_term_selection_popover._NOT_RENT_IDX

- Type: constant
- Evidence Levels: CONFIRMED

**Representation:**

-1

**Attributes and Metadata (JSON):**

{
  "value_type": "__builtin__.int"
}

### gui.Scaleform.daapi.view.lobby.shop.rental_term_selection_popover.getItemPricesVO

- Type: function
- Evidence Levels: CONFIRMED
- Signature: (*itemPrices)

**Attributes and Metadata (JSON):**

{
  "callable": true
}

### gui.Scaleform.daapi.view.lobby.shop.rental_term_selection_popover.getMoneyVO

- Type: function
- Evidence Levels: CONFIRMED
- Signature: (moneyObj)

**Attributes and Metadata (JSON):**

{
  "callable": true
}

### gui.Scaleform.daapi.view.lobby.shop.rental_term_selection_popover.isWithinMaxRentTime

- Type: function
- Evidence Levels: CONFIRMED
- Signature: (maxRentDuration, rentLeftTime, daysToRent)

**Attributes and Metadata (JSON):**

{
  "callable": true
}

### gui.Scaleform.daapi.view.lobby.shop.rental_term_selection_popover.parseRentID

- Type: function
- Evidence Levels: CONFIRMED
- Signature: (rentID)

**Attributes and Metadata (JSON):**

{
  "callable": true
}

## Relationships

- gui.Scaleform.daapi.view.lobby.shop.rental_term_selection_popover.ShopEvent - **INHERITS** -> gui.shared.events.HasCtxEvent (Runtime class __bases__)
- gui.Scaleform.daapi.view.lobby.shop.rental_term_selection_popover - **IMPORTS** -> gui.impl.backport (Runtime module namespace reference)
- gui.Scaleform.daapi.view.lobby.shop.rental_term_selection_popover - **IMPORTS** -> helpers.i18n (Runtime module namespace reference)
- gui.Scaleform.daapi.view.lobby.shop.rental_term_selection_popover.STORE - **INHERITS** -> __builtin__.object (Runtime class __bases__)
- gui.Scaleform.daapi.view.lobby.shop.rental_term_selection_popover.STORE - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.lobby.shop.rental_term_selection_popover.STORE.getRentTermDays (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.shop.rental_term_selection_popover.RentalTermSelectionPopoverMeta - **INHERITS** -> gui.Scaleform.daapi.view.lobby.popover.SmartPopOverView.SmartPopOverView (Runtime class __bases__)
- gui.Scaleform.daapi.view.lobby.shop.rental_term_selection_popover.RentalTermSelectionPopoverMeta - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.lobby.shop.rental_term_selection_popover.RentalTermSelectionPopoverMeta.as_setInitDataS (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.shop.rental_term_selection_popover.RentalTermSelectionPopoverMeta - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.lobby.shop.rental_term_selection_popover.RentalTermSelectionPopoverMeta.selectTerm (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.shop.rental_term_selection_popover.SoftException - **INHERITS** -> exceptions.Exception (Runtime class __bases__)
- gui.Scaleform.daapi.view.lobby.shop.rental_term_selection_popover.ItemPrice - **INHERITS** -> __builtin__.object (Runtime class __bases__)
- gui.Scaleform.daapi.view.lobby.shop.rental_term_selection_popover.ItemPrice - **DECLARES_PROPERTY** -> gui.Scaleform.daapi.view.lobby.shop.rental_term_selection_popover.ItemPrice.price (Runtime property descriptor)
- gui.Scaleform.daapi.view.lobby.shop.rental_term_selection_popover.ItemPrice - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.lobby.shop.rental_term_selection_popover.ItemPrice.getCurrency (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.shop.rental_term_selection_popover.ItemPrice - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.lobby.shop.rental_term_selection_popover.ItemPrice.isDefined (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.shop.rental_term_selection_popover.ItemPrice - **DECLARES_PROPERTY** -> gui.Scaleform.daapi.view.lobby.shop.rental_term_selection_popover.ItemPrice.defPrice (Runtime property descriptor)
- gui.Scaleform.daapi.view.lobby.shop.rental_term_selection_popover.ItemPrice - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.lobby.shop.rental_term_selection_popover.ItemPrice.getActionPrcAsMoney (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.shop.rental_term_selection_popover.ItemPrice - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.lobby.shop.rental_term_selection_popover.ItemPrice.getActionPrc (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.shop.rental_term_selection_popover.ItemPrice - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.lobby.shop.rental_term_selection_popover.ItemPrice.isActionPrice (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.shop.rental_term_selection_popover.Money - **INHERITS** -> __builtin__.object (Runtime class __bases__)
- gui.Scaleform.daapi.view.lobby.shop.rental_term_selection_popover.Money - **DECLARES_PROPERTY** -> gui.Scaleform.daapi.view.lobby.shop.rental_term_selection_popover.Money.gold (Runtime property descriptor)
- gui.Scaleform.daapi.view.lobby.shop.rental_term_selection_popover.Money - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.lobby.shop.rental_term_selection_popover.Money.getShortage (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.shop.rental_term_selection_popover.Money - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.lobby.shop.rental_term_selection_popover.Money.replace (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.shop.rental_term_selection_popover.Money - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.lobby.shop.rental_term_selection_popover.Money._setValue (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.shop.rental_term_selection_popover.Money - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.lobby.shop.rental_term_selection_popover.Money.apply (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.shop.rental_term_selection_popover.Money - **DECLARES_PROPERTY** -> gui.Scaleform.daapi.view.lobby.shop.rental_term_selection_popover.Money.eventCoin (Runtime property descriptor)
- gui.Scaleform.daapi.view.lobby.shop.rental_term_selection_popover.Money - **DECLARES_PROPERTY** -> gui.Scaleform.daapi.view.lobby.shop.rental_term_selection_popover.Money.equipCoin (Runtime property descriptor)
- gui.Scaleform.daapi.view.lobby.shop.rental_term_selection_popover.Money - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.lobby.shop.rental_term_selection_popover.Money.iterallitems (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.shop.rental_term_selection_popover.Money - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.lobby.shop.rental_term_selection_popover.Money.getNegative (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.shop.rental_term_selection_popover.Money - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.lobby.shop.rental_term_selection_popover.Money.toMoneyTuple (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.shop.rental_term_selection_popover.Money - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.lobby.shop.rental_term_selection_popover.Money.hasMoney (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.shop.rental_term_selection_popover.Money - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.lobby.shop.rental_term_selection_popover.Money.get (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.shop.rental_term_selection_popover.Money - **DECLARES_PROPERTY** -> gui.Scaleform.daapi.view.lobby.shop.rental_term_selection_popover.Money.bpcoin (Runtime property descriptor)
- gui.Scaleform.daapi.view.lobby.shop.rental_term_selection_popover.Money - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.lobby.shop.rental_term_selection_popover.Money.replaceAll (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.shop.rental_term_selection_popover.Money - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.lobby.shop.rental_term_selection_popover.Money.iteritems (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.shop.rental_term_selection_popover.Money - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.lobby.shop.rental_term_selection_popover.Money.copy (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.shop.rental_term_selection_popover.Money - **DECLARES_PROPERTY** -> gui.Scaleform.daapi.view.lobby.shop.rental_term_selection_popover.Money.crystal (Runtime property descriptor)
- gui.Scaleform.daapi.view.lobby.shop.rental_term_selection_popover.Money - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.lobby.shop.rental_term_selection_popover.Money._Money__getCurrenciesIterator (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.shop.rental_term_selection_popover.Money - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.lobby.shop.rental_term_selection_popover.Money.getPositive (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.shop.rental_term_selection_popover.Money - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.lobby.shop.rental_term_selection_popover.Money.toAbs (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.shop.rental_term_selection_popover.Money - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.lobby.shop.rental_term_selection_popover.Money.getCurrency (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.shop.rental_term_selection_popover.Money - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.lobby.shop.rental_term_selection_popover.Money.isDefined (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.shop.rental_term_selection_popover.Money - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.lobby.shop.rental_term_selection_popover.Money.makeFromMoneyTuple (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.shop.rental_term_selection_popover.Money - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.lobby.shop.rental_term_selection_popover.Money.makeMoney (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.shop.rental_term_selection_popover.Money - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.lobby.shop.rental_term_selection_popover.Money.isCompound (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.shop.rental_term_selection_popover.Money - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.lobby.shop.rental_term_selection_popover.Money.extractMoneyDict (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.shop.rental_term_selection_popover.Money - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.lobby.shop.rental_term_selection_popover.Money._Money__convert (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.shop.rental_term_selection_popover.Money - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.lobby.shop.rental_term_selection_popover.Money.isSet (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.shop.rental_term_selection_popover.Money - **DECLARES_PROPERTY** -> gui.Scaleform.daapi.view.lobby.shop.rental_term_selection_popover.Money.currencies (Runtime property descriptor)
- gui.Scaleform.daapi.view.lobby.shop.rental_term_selection_popover.Money - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.lobby.shop.rental_term_selection_popover.Money.exchange (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.shop.rental_term_selection_popover.Money - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.lobby.shop.rental_term_selection_popover.Money.makeFrom (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.shop.rental_term_selection_popover.Money - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.lobby.shop.rental_term_selection_popover.Money.isCurrencyDefined (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.shop.rental_term_selection_popover.Money - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.lobby.shop.rental_term_selection_popover.Money._copy (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.shop.rental_term_selection_popover.Money - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.lobby.shop.rental_term_selection_popover.Money.toNonNegative (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.shop.rental_term_selection_popover.Money - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.lobby.shop.rental_term_selection_popover.Money.toDictsList (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.shop.rental_term_selection_popover.Money - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.lobby.shop.rental_term_selection_popover.Money.toSignDict (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.shop.rental_term_selection_popover.Money - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.lobby.shop.rental_term_selection_popover.Money.getSetCurrencies (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.shop.rental_term_selection_popover.Money - **DECLARES_PROPERTY** -> gui.Scaleform.daapi.view.lobby.shop.rental_term_selection_popover.Money.credits (Runtime property descriptor)
- gui.Scaleform.daapi.view.lobby.shop.rental_term_selection_popover.Money - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.lobby.shop.rental_term_selection_popover.Money.items (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.shop.rental_term_selection_popover.Money - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.lobby.shop.rental_term_selection_popover.Money.toDict (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.shop.rental_term_selection_popover.Money - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.lobby.shop.rental_term_selection_popover.Money.getSignValue (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.shop.rental_term_selection_popover.RentalTermSelectionPopover - **INHERITS** -> gui.Scaleform.daapi.view.meta.RentalTermSelectionPopoverMeta.RentalTermSelectionPopoverMeta (Runtime class __bases__)
- gui.Scaleform.daapi.view.lobby.shop.rental_term_selection_popover.RentalTermSelectionPopover - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.lobby.shop.rental_term_selection_popover.RentalTermSelectionPopover._populate (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.shop.rental_term_selection_popover.RentalTermSelectionPopover - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.lobby.shop.rental_term_selection_popover.RentalTermSelectionPopover.selectTerm (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.shop.rental_term_selection_popover.RentalTermSelectionPopover - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.lobby.shop.rental_term_selection_popover.RentalTermSelectionPopover._RentalTermSelectionPopover__onItemCacheSyncCompleted (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.shop.rental_term_selection_popover.RentalTermSelectionPopover - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.lobby.shop.rental_term_selection_popover.RentalTermSelectionPopover._RentalTermSelectionPopover__getInitialVO (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.shop.rental_term_selection_popover - **IMPORTS** -> helpers.dependency (Runtime module namespace reference)
- gui.Scaleform.daapi.view.lobby.shop.rental_term_selection_popover - **IMPORTS** -> constants (Runtime module namespace reference)
- gui.Scaleform.daapi.view.lobby.shop.rental_term_selection_popover.RentType - **INHERITS** -> __builtin__.object (Runtime class __bases__)
- gui.Scaleform.daapi.view.lobby.shop.rental_term_selection_popover.SeasonRentDuration - **INHERITS** -> __builtin__.object (Runtime class __bases__)
- gui.Scaleform.daapi.view.lobby.shop.rental_term_selection_popover.IItemsCache - **INHERITS** -> skeletons.gui.shared.utils.requesters.IRequester (Runtime class __bases__)
- gui.Scaleform.daapi.view.lobby.shop.rental_term_selection_popover.IItemsCache - **DECLARES_PROPERTY** -> gui.Scaleform.daapi.view.lobby.shop.rental_term_selection_popover.IItemsCache.waitForSync (Runtime property descriptor)
- gui.Scaleform.daapi.view.lobby.shop.rental_term_selection_popover.IItemsCache - **DECLARES_PROPERTY** -> gui.Scaleform.daapi.view.lobby.shop.rental_term_selection_popover.IItemsCache.items (Runtime property descriptor)
- gui.Scaleform.daapi.view.lobby.shop.rental_term_selection_popover.IItemsCache - **DECLARES_PROPERTY** -> gui.Scaleform.daapi.view.lobby.shop.rental_term_selection_popover.IItemsCache.compatVehiclesCache (Runtime property descriptor)
- gui.Scaleform.daapi.view.lobby.shop.rental_term_selection_popover.IItemsCache - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.lobby.shop.rental_term_selection_popover.IItemsCache.update (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.shop.rental_term_selection_popover.IItemsCache - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.lobby.shop.rental_term_selection_popover.IItemsCache.fini (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.shop.rental_term_selection_popover.IItemsCache - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.lobby.shop.rental_term_selection_popover.IItemsCache.init (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.shop.rental_term_selection_popover.IItemsCache - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.lobby.shop.rental_term_selection_popover.IItemsCache.onDisconnected (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.shop.rental_term_selection_popover.GameSeasonType - **INHERITS** -> __builtin__.object (Runtime class __bases__)
- gui.Scaleform.daapi.view.lobby.shop.rental_term_selection_popover.EVENT_BUS_SCOPE - **INHERITS** -> __builtin__.object (Runtime class __bases__)
- gui.Scaleform.daapi.view.lobby.shop.rental_term_selection_popover - **IMPORTS** -> gui.shared.formatters.text_styles (Runtime module namespace reference)