# gui.shared.gui_items.fitting_item

- **Source:** REPL
- **Source Status:** CONFIRMED
- **Topic:** Equipment and Consumables
- **Identifier:** REPL://module/gui.shared.gui_items.fitting_item
- **Objects:** 223
- **Updated:** 2026-12-02 11:16:45

## Objects

### gui.shared.gui_items.fitting_item

- Type: module
- Evidence Levels: CONFIRMED

**Representation:**

scripts/client/gui/shared/gui_items/fitting_item.pyc

**Attributes and Metadata (JSON):**

{
  "attribute_count": 51, 
  "attribute_names": [
    "BigWorld", 
    "Currency", 
    "FittingItem", 
    "GUIItem", 
    "GUI_ITEM_ECONOMY_CODE", 
    "GUI_ITEM_TYPE", 
    "GUI_SETTINGS", 
    "HasIntCD", 
    "ICONS_MASK", 
    "ISeasonsController", 
    "ITEM_PRICES_EMPTY", 
    "ITEM_PRICE_EMPTY", 
    "ItemHighlightTypes", 
    "ItemPrice", 
    "ItemPrices", 
    "LOG_CURRENT_EXCEPTION", 
    "MONEY_UNDEFINED", 
    "Money", 
    "RentalInfoProvider", 
    "SLOT_HIGHLIGHT_TO_ITEM_HIGHLIGHT_TYPES", 
    "SLOT_HIGHLIGHT_TYPES", 
    "SeasonRentDuration", 
    "SeasonRentInfo", 
    "TELECOM_RENTALS_RENT_KEY", 
    "_BIG_HIGHLIGHT_TYPES_MAP", 
    "_RentalInfoProvider", 
    "absolute_import", 
    "canBuyWithGoldExchange", 
    "chain", 
    "cmp", 
    "dependency", 
    "first", 
    "formatters", 
    "getShortDescr", 
    "getTypeInfoByName", 
    "i18n", 
    "iteritems", 
    "itervalues", 
    "namedtuple", 
    "params_helper", 
    "stripColorTagDescrTags", 
    "time_utils", 
    "typing", 
    "vehicles", 
    "viewitems"
  ]
}

**Additional Topics:** User Interface

### gui.shared.gui_items.fitting_item.Currency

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

### gui.shared.gui_items.fitting_item.Currency.convertExternal

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (cls, **kwargs)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.shared.gui_items.fitting_item.Currency"
}

**Additional Topics:** User Interface, Localization and Text, Progression and Economy

### gui.shared.gui_items.fitting_item.Currency.currencyExternalName

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (cls, currencyName)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.shared.gui_items.fitting_item.Currency"
}

**Additional Topics:** User Interface, Progression and Economy

### gui.shared.gui_items.fitting_item.Currency.currencyInternalName

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (cls, currencyName)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.shared.gui_items.fitting_item.Currency"
}

**Additional Topics:** User Interface, Progression and Economy

### gui.shared.gui_items.fitting_item.FittingItem

- Type: class
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "attribute_count": 97, 
  "attribute_names": [
    "TARGETS", 
    "_MECHANICS_FACTORY", 
    "_buyPrices", 
    "_compare", 
    "_descriptor", 
    "_fullyConfigured", 
    "_getAltPrice", 
    "_getDescriptor", 
    "_getShortInfo", 
    "_getShortInfoKey", 
    "_inventoryCount", 
    "_isBoughtForAltPrice", 
    "_isEnoughMoney", 
    "_isHidden", 
    "_isInitiallyUnlocked", 
    "_isUnlocked", 
    "_mayConsumeWalletResources", 
    "_mayPurchase", 
    "_rentInfo", 
    "_restoreInfo", 
    "_sellPrices", 
    "_sortByType", 
    "buyPrices", 
    "descriptor", 
    "fullDescription", 
    "fullyConfigured", 
    "getBigHighlightType", 
    "getBigOverlayType", 
    "getBonusIcon", 
    "getBuyPrice", 
    "getConflictedEquipments", 
    "getExtraIconInfo", 
    "getGUIEmblemID", 
    "getHighlightType", 
    "getInstalledVehicles", 
    "getMechanics", 
    "getOverlayType", 
    "getParams", 
    "getRentPackage", 
    "getSellPrice", 
    "getShopIcon", 
    "getShortInfo", 
    "getTarget", 
    "icon", 
    "iconSmall", 
    "inventoryCount", 
    "isBoughtForAltPrice", 
    "isCollectible", 
    "isForSale", 
    "isHidden", 
    "isInInventory", 
    "isInOtherLayout", 
    "isInSetup", 
    "isInitiallyUnlocked", 
    "isInstalled", 
    "isPremium", 
    "isPremiumIGR", 
    "isPreviewAllowed", 
    "isRemovable", 
    "isRentPromotion", 
    "isRentable", 
    "isRented", 
    "isRestoreAvailable", 
    "isRestorePossible", 
    "isSecret", 
    "isUnlocked", 
    "level", 
    "longDescriptionSpecial", 
    "longUserName", 
    "mayInstall", 
    "mayObtainForMoney", 
    "mayObtainWithMoneyExchange", 
    "mayPurchase", 
    "mayPurchaseWithExchange", 
    "mayRemove", 
    "mayRent", 
    "mayRestore", 
    "mayRestoreWithExchange", 
    "minRentPrice", 
    "name", 
    "rentInfo", 
    "rentLeftTime", 
    "restoreInfo", 
    "sellPrices", 
    "shortDescription", 
    "shortDescriptionSpecial", 
    "shortUserName", 
    "userName", 
    "userType"
  ], 
  "bases": [
    "gui.shared.gui_items.gui_item.GUIItem"
  ]
}

**Additional Topics:** User Interface

### gui.shared.gui_items.fitting_item.FittingItem.TARGETS

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.shared.gui_items.fitting_item.FittingItem"
}

**Additional Topics:** User Interface

### gui.shared.gui_items.fitting_item.FittingItem._compare

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, other)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.shared.gui_items.fitting_item.FittingItem"
}

**Additional Topics:** User Interface

### gui.shared.gui_items.fitting_item.FittingItem._getAltPrice

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, buyPrice, proxy)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.shared.gui_items.fitting_item.FittingItem"
}

**Additional Topics:** User Interface

### gui.shared.gui_items.fitting_item.FittingItem._getDescriptor

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.shared.gui_items.fitting_item.FittingItem"
}

**Additional Topics:** User Interface, Python API and Object Model, XML and Game Configuration

### gui.shared.gui_items.fitting_item.FittingItem._getShortInfo

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.shared.gui_items.fitting_item.FittingItem"
}

**Additional Topics:** User Interface

### gui.shared.gui_items.fitting_item.FittingItem._getShortInfoKey

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.shared.gui_items.fitting_item.FittingItem"
}

**Additional Topics:** User Interface

### gui.shared.gui_items.fitting_item.FittingItem._isEnoughMoney

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (cls, price, money)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.shared.gui_items.fitting_item.FittingItem"
}

**Additional Topics:** User Interface

### gui.shared.gui_items.fitting_item.FittingItem._mayPurchase

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, price, money)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.shared.gui_items.fitting_item.FittingItem"
}

**Additional Topics:** User Interface, Store and Purchases

### gui.shared.gui_items.fitting_item.FittingItem._sortByType

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, other)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.shared.gui_items.fitting_item.FittingItem"
}

**Additional Topics:** User Interface

### gui.shared.gui_items.fitting_item.FittingItem.buyPrices

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.shared.gui_items.fitting_item.FittingItem"
}

**Additional Topics:** User Interface

### gui.shared.gui_items.fitting_item.FittingItem.descriptor

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.shared.gui_items.fitting_item.FittingItem"
}

**Additional Topics:** User Interface, Python API and Object Model, XML and Game Configuration

### gui.shared.gui_items.fitting_item.FittingItem.fullDescription

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.shared.gui_items.fitting_item.FittingItem"
}

**Additional Topics:** User Interface

### gui.shared.gui_items.fitting_item.FittingItem.fullyConfigured

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.shared.gui_items.fitting_item.FittingItem"
}

**Additional Topics:** User Interface, Resources and Configuration

### gui.shared.gui_items.fitting_item.FittingItem.getBigHighlightType

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.shared.gui_items.fitting_item.FittingItem"
}

**Additional Topics:** User Interface

### gui.shared.gui_items.fitting_item.FittingItem.getBigOverlayType

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.shared.gui_items.fitting_item.FittingItem"
}

**Additional Topics:** User Interface

### gui.shared.gui_items.fitting_item.FittingItem.getBonusIcon

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.shared.gui_items.fitting_item.FittingItem"
}

**Additional Topics:** User Interface

### gui.shared.gui_items.fitting_item.FittingItem.getBuyPrice

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.shared.gui_items.fitting_item.FittingItem"
}

**Additional Topics:** User Interface

### gui.shared.gui_items.fitting_item.FittingItem.getConflictedEquipments

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, vehicle)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.shared.gui_items.fitting_item.FittingItem"
}

**Additional Topics:** User Interface

### gui.shared.gui_items.fitting_item.FittingItem.getExtraIconInfo

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.shared.gui_items.fitting_item.FittingItem"
}

**Additional Topics:** User Interface, Localization and Text

### gui.shared.gui_items.fitting_item.FittingItem.getGUIEmblemID

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.shared.gui_items.fitting_item.FittingItem"
}

**Additional Topics:** User Interface

### gui.shared.gui_items.fitting_item.FittingItem.getHighlightType

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.shared.gui_items.fitting_item.FittingItem"
}

**Additional Topics:** User Interface

### gui.shared.gui_items.fitting_item.FittingItem.getInstalledVehicles

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, vehicles)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.shared.gui_items.fitting_item.FittingItem"
}

**Additional Topics:** User Interface, Vehicles

### gui.shared.gui_items.fitting_item.FittingItem.getMechanics

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.shared.gui_items.fitting_item.FittingItem"
}

**Additional Topics:** User Interface

### gui.shared.gui_items.fitting_item.FittingItem.getOverlayType

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.shared.gui_items.fitting_item.FittingItem"
}

**Additional Topics:** User Interface

### gui.shared.gui_items.fitting_item.FittingItem.getParams

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.shared.gui_items.fitting_item.FittingItem"
}

**Additional Topics:** User Interface

### gui.shared.gui_items.fitting_item.FittingItem.getRentPackage

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.shared.gui_items.fitting_item.FittingItem"
}

**Additional Topics:** File System and Packages, User Interface, Resources and Configuration

### gui.shared.gui_items.fitting_item.FittingItem.getSellPrice

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.shared.gui_items.fitting_item.FittingItem"
}

**Additional Topics:** User Interface

### gui.shared.gui_items.fitting_item.FittingItem.getShopIcon

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, size)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.shared.gui_items.fitting_item.FittingItem"
}

**Additional Topics:** User Interface, Store and Purchases

### gui.shared.gui_items.fitting_item.FittingItem.getShortInfo

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.shared.gui_items.fitting_item.FittingItem"
}

**Additional Topics:** User Interface

### gui.shared.gui_items.fitting_item.FittingItem.getTarget

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, vehicle)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.shared.gui_items.fitting_item.FittingItem"
}

**Additional Topics:** User Interface

### gui.shared.gui_items.fitting_item.FittingItem.icon

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.shared.gui_items.fitting_item.FittingItem"
}

**Additional Topics:** User Interface

### gui.shared.gui_items.fitting_item.FittingItem.iconSmall

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.shared.gui_items.fitting_item.FittingItem"
}

**Additional Topics:** User Interface

### gui.shared.gui_items.fitting_item.FittingItem.inventoryCount

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.shared.gui_items.fitting_item.FittingItem"
}

**Additional Topics:** User Interface

### gui.shared.gui_items.fitting_item.FittingItem.isBoughtForAltPrice

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.shared.gui_items.fitting_item.FittingItem"
}

**Additional Topics:** User Interface

### gui.shared.gui_items.fitting_item.FittingItem.isCollectible

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.shared.gui_items.fitting_item.FittingItem"
}

**Additional Topics:** User Interface

### gui.shared.gui_items.fitting_item.FittingItem.isForSale

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.shared.gui_items.fitting_item.FittingItem"
}

**Additional Topics:** User Interface

### gui.shared.gui_items.fitting_item.FittingItem.isHidden

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.shared.gui_items.fitting_item.FittingItem"
}

**Additional Topics:** User Interface

### gui.shared.gui_items.fitting_item.FittingItem.isInInventory

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.shared.gui_items.fitting_item.FittingItem"
}

**Additional Topics:** User Interface

### gui.shared.gui_items.fitting_item.FittingItem.isInOtherLayout

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, vehicle)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.shared.gui_items.fitting_item.FittingItem"
}

**Additional Topics:** User Interface

### gui.shared.gui_items.fitting_item.FittingItem.isInSetup

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.shared.gui_items.fitting_item.FittingItem"
}

**Additional Topics:** User Interface

### gui.shared.gui_items.fitting_item.FittingItem.isInitiallyUnlocked

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.shared.gui_items.fitting_item.FittingItem"
}

**Additional Topics:** User Interface

### gui.shared.gui_items.fitting_item.FittingItem.isInstalled

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.shared.gui_items.fitting_item.FittingItem"
}

**Additional Topics:** User Interface

### gui.shared.gui_items.fitting_item.FittingItem.isPremium

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.shared.gui_items.fitting_item.FittingItem"
}

**Additional Topics:** User Interface, Store and Purchases

### gui.shared.gui_items.fitting_item.FittingItem.isPremiumIGR

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.shared.gui_items.fitting_item.FittingItem"
}

**Additional Topics:** User Interface, Store and Purchases

### gui.shared.gui_items.fitting_item.FittingItem.isPreviewAllowed

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.shared.gui_items.fitting_item.FittingItem"
}

**Additional Topics:** User Interface

### gui.shared.gui_items.fitting_item.FittingItem.isRemovable

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.shared.gui_items.fitting_item.FittingItem"
}

**Additional Topics:** User Interface

### gui.shared.gui_items.fitting_item.FittingItem.isRentPromotion

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.shared.gui_items.fitting_item.FittingItem"
}

**Additional Topics:** Animation, User Interface

### gui.shared.gui_items.fitting_item.FittingItem.isRentable

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.shared.gui_items.fitting_item.FittingItem"
}

**Additional Topics:** User Interface

### gui.shared.gui_items.fitting_item.FittingItem.isRented

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.shared.gui_items.fitting_item.FittingItem"
}

**Additional Topics:** User Interface

### gui.shared.gui_items.fitting_item.FittingItem.isRestoreAvailable

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.shared.gui_items.fitting_item.FittingItem"
}

**Additional Topics:** User Interface, Store and Purchases

### gui.shared.gui_items.fitting_item.FittingItem.isRestorePossible

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.shared.gui_items.fitting_item.FittingItem"
}

**Additional Topics:** User Interface, Store and Purchases

### gui.shared.gui_items.fitting_item.FittingItem.isSecret

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.shared.gui_items.fitting_item.FittingItem"
}

**Additional Topics:** User Interface

### gui.shared.gui_items.fitting_item.FittingItem.isUnlocked

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": true, 
  "owner_class": "gui.shared.gui_items.fitting_item.FittingItem"
}

**Additional Topics:** User Interface

### gui.shared.gui_items.fitting_item.FittingItem.level

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.shared.gui_items.fitting_item.FittingItem"
}

**Additional Topics:** User Interface

### gui.shared.gui_items.fitting_item.FittingItem.longDescriptionSpecial

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.shared.gui_items.fitting_item.FittingItem"
}

**Additional Topics:** User Interface

### gui.shared.gui_items.fitting_item.FittingItem.longUserName

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.shared.gui_items.fitting_item.FittingItem"
}

**Additional Topics:** User Interface

### gui.shared.gui_items.fitting_item.FittingItem.mayInstall

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.shared.gui_items.fitting_item.FittingItem"
}

**Additional Topics:** User Interface

### gui.shared.gui_items.fitting_item.FittingItem.mayObtainForMoney

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, money)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.shared.gui_items.fitting_item.FittingItem"
}

**Additional Topics:** User Interface

### gui.shared.gui_items.fitting_item.FittingItem.mayObtainWithMoneyExchange

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, money, proxy)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.shared.gui_items.fitting_item.FittingItem"
}

**Additional Topics:** User Interface

### gui.shared.gui_items.fitting_item.FittingItem.mayPurchase

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, money)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.shared.gui_items.fitting_item.FittingItem"
}

**Additional Topics:** User Interface, Store and Purchases

### gui.shared.gui_items.fitting_item.FittingItem.mayPurchaseWithExchange

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, money, exchangeRate)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.shared.gui_items.fitting_item.FittingItem"
}

**Additional Topics:** User Interface, Store and Purchases

### gui.shared.gui_items.fitting_item.FittingItem.mayRemove

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, vehicle)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.shared.gui_items.fitting_item.FittingItem"
}

**Additional Topics:** User Interface

### gui.shared.gui_items.fitting_item.FittingItem.mayRent

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, money)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.shared.gui_items.fitting_item.FittingItem"
}

**Additional Topics:** User Interface

### gui.shared.gui_items.fitting_item.FittingItem.mayRestore

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, money)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.shared.gui_items.fitting_item.FittingItem"
}

**Additional Topics:** User Interface, Store and Purchases

### gui.shared.gui_items.fitting_item.FittingItem.mayRestoreWithExchange

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, money, exchangeRate)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.shared.gui_items.fitting_item.FittingItem"
}

**Additional Topics:** User Interface, Store and Purchases

### gui.shared.gui_items.fitting_item.FittingItem.minRentPrice

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.shared.gui_items.fitting_item.FittingItem"
}

**Additional Topics:** User Interface

### gui.shared.gui_items.fitting_item.FittingItem.name

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.shared.gui_items.fitting_item.FittingItem"
}

**Additional Topics:** User Interface

### gui.shared.gui_items.fitting_item.FittingItem.rentInfo

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.shared.gui_items.fitting_item.FittingItem"
}

**Additional Topics:** User Interface

### gui.shared.gui_items.fitting_item.FittingItem.rentLeftTime

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.shared.gui_items.fitting_item.FittingItem"
}

**Additional Topics:** User Interface

### gui.shared.gui_items.fitting_item.FittingItem.restoreInfo

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.shared.gui_items.fitting_item.FittingItem"
}

**Additional Topics:** User Interface, Store and Purchases

### gui.shared.gui_items.fitting_item.FittingItem.sellPrices

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.shared.gui_items.fitting_item.FittingItem"
}

**Additional Topics:** User Interface

### gui.shared.gui_items.fitting_item.FittingItem.shortDescription

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.shared.gui_items.fitting_item.FittingItem"
}

**Additional Topics:** User Interface

### gui.shared.gui_items.fitting_item.FittingItem.shortDescriptionSpecial

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.shared.gui_items.fitting_item.FittingItem"
}

**Additional Topics:** User Interface

### gui.shared.gui_items.fitting_item.FittingItem.shortUserName

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.shared.gui_items.fitting_item.FittingItem"
}

**Additional Topics:** User Interface

### gui.shared.gui_items.fitting_item.FittingItem.userName

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.shared.gui_items.fitting_item.FittingItem"
}

**Additional Topics:** User Interface

### gui.shared.gui_items.fitting_item.FittingItem.userType

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.shared.gui_items.fitting_item.FittingItem"
}

**Additional Topics:** User Interface

### gui.shared.gui_items.fitting_item.GUIItem

- Type: class
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "attribute_count": 25, 
  "attribute_names": [
    "_compare", 
    "_intCD", 
    "_strCD", 
    "innationID", 
    "intCD", 
    "intCDO", 
    "itemTypeID", 
    "itemTypeName", 
    "itemsFactory", 
    "nationID", 
    "nationName", 
    "nationUserName", 
    "strCD"
  ], 
  "bases": [
    "__builtin__.object"
  ]
}

**Additional Topics:** User Interface

### gui.shared.gui_items.fitting_item.GUIItem._compare

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, other)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.shared.gui_items.fitting_item.GUIItem"
}

**Additional Topics:** User Interface

### gui.shared.gui_items.fitting_item.GUIItem.innationID

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.shared.gui_items.fitting_item.GUIItem"
}

**Additional Topics:** User Interface

### gui.shared.gui_items.fitting_item.GUIItem.intCD

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.shared.gui_items.fitting_item.GUIItem"
}

**Additional Topics:** User Interface

### gui.shared.gui_items.fitting_item.GUIItem.intCDO

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.shared.gui_items.fitting_item.GUIItem"
}

**Additional Topics:** User Interface

### gui.shared.gui_items.fitting_item.GUIItem.itemTypeID

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": true, 
  "owner_class": "gui.shared.gui_items.fitting_item.GUIItem"
}

**Additional Topics:** User Interface

### gui.shared.gui_items.fitting_item.GUIItem.itemTypeName

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.shared.gui_items.fitting_item.GUIItem"
}

**Additional Topics:** User Interface

### gui.shared.gui_items.fitting_item.GUIItem.nationID

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.shared.gui_items.fitting_item.GUIItem"
}

**Additional Topics:** User Interface

### gui.shared.gui_items.fitting_item.GUIItem.nationName

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.shared.gui_items.fitting_item.GUIItem"
}

**Additional Topics:** User Interface

### gui.shared.gui_items.fitting_item.GUIItem.nationUserName

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.shared.gui_items.fitting_item.GUIItem"
}

**Additional Topics:** User Interface

### gui.shared.gui_items.fitting_item.GUIItem.strCD

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.shared.gui_items.fitting_item.GUIItem"
}

**Additional Topics:** User Interface

### gui.shared.gui_items.fitting_item.GUI_ITEM_ECONOMY_CODE

- Type: class
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "attribute_count": 23, 
  "attribute_names": [
    "CENTER_UNAVAILABLE", 
    "ITEM_IS_DUPLICATED", 
    "ITEM_IS_HIDDEN", 
    "ITEM_NO_PRICE", 
    "NOT_ENOUGH_BPCOIN", 
    "NOT_ENOUGH_CREDITS", 
    "NOT_ENOUGH_CRYSTAL", 
    "NOT_ENOUGH_CURRENCIES", 
    "NOT_ENOUGH_EQUIP_COIN", 
    "NOT_ENOUGH_EVENT_COIN", 
    "NOT_ENOUGH_GOLD", 
    "NOT_ENOUGH_MONEY", 
    "NO_RENT_PRICE", 
    "RENTAL_DISABLED", 
    "RENTAL_TIME_EXCEEDED", 
    "RESTORE_DISABLED", 
    "UNDEFINED", 
    "UNLOCK_ERROR", 
    "WALLET_NOT_AVAILABLE", 
    "getCurrencyError", 
    "isCurrencyError"
  ], 
  "bases": [
    "shared_utils.CONST_CONTAINER"
  ]
}

**Additional Topics:** User Interface, Progression and Economy

### gui.shared.gui_items.fitting_item.GUI_ITEM_ECONOMY_CODE.getCurrencyError

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (cls, currency)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.shared.gui_items.fitting_item.GUI_ITEM_ECONOMY_CODE"
}

**Additional Topics:** Progression and Economy, User Interface

### gui.shared.gui_items.fitting_item.GUI_ITEM_ECONOMY_CODE.isCurrencyError

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (cls, errCode)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.shared.gui_items.fitting_item.GUI_ITEM_ECONOMY_CODE"
}

**Additional Topics:** Progression and Economy, User Interface

### gui.shared.gui_items.fitting_item.GUI_ITEM_TYPE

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

### gui.shared.gui_items.fitting_item.GUI_SETTINGS

- Type: runtime_instance
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "attribute_count": 1, 
  "attribute_names": [
    {
      "name": "_GuiSettings__settings", 
      "type": "__builtin__.dict"
    }
  ], 
  "class": "gui.GuiSettings.GuiSettings"
}

**Additional Topics:** User Interface, Resources and Configuration, XML and Game Configuration

### gui.shared.gui_items.fitting_item.HasIntCD

- Type: class
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "attribute_count": 21, 
  "attribute_names": [
    "_HasIntCD__compare", 
    "_parseIntCompDescr", 
    "innationID", 
    "intCD", 
    "intCompactDescr", 
    "itemTypeID", 
    "itemTypeName", 
    "nationID", 
    "nationName", 
    "nationUserName"
  ], 
  "bases": [
    "__builtin__.object"
  ]
}

**Additional Topics:** User Interface

### gui.shared.gui_items.fitting_item.HasIntCD._HasIntCD__compare

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, other)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.shared.gui_items.fitting_item.HasIntCD"
}

**Additional Topics:** User Interface

### gui.shared.gui_items.fitting_item.HasIntCD._parseIntCompDescr

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, intCompactDescr)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.shared.gui_items.fitting_item.HasIntCD"
}

**Additional Topics:** User Interface

### gui.shared.gui_items.fitting_item.HasIntCD.intCD

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.shared.gui_items.fitting_item.HasIntCD"
}

**Additional Topics:** User Interface

### gui.shared.gui_items.fitting_item.HasIntCD.itemTypeName

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.shared.gui_items.fitting_item.HasIntCD"
}

**Additional Topics:** User Interface

### gui.shared.gui_items.fitting_item.HasIntCD.nationName

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.shared.gui_items.fitting_item.HasIntCD"
}

**Additional Topics:** User Interface

### gui.shared.gui_items.fitting_item.HasIntCD.nationUserName

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.shared.gui_items.fitting_item.HasIntCD"
}

**Additional Topics:** User Interface

### gui.shared.gui_items.fitting_item.ICONS_MASK

- Type: constant
- Evidence Levels: CONFIRMED

**Representation:**

../maps/icons/%(type)s/%(subtype)s%(unicName)s.png

**Attributes and Metadata (JSON):**

{
  "value_type": "__builtin__.str"
}

**Additional Topics:** User Interface

### gui.shared.gui_items.fitting_item.ISeasonsController

- Type: class
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "attribute_count": 10, 
  "attribute_names": [
    "getCurrentCycleID", 
    "getCurrentSeason", 
    "getSeason", 
    "hasAnySeason", 
    "isSeasonActive", 
    "isSeasonCycleActive", 
    "isWithinSeasonTime", 
    "onSeasonChangeNotify"
  ], 
  "bases": [
    "skeletons.gui.game_control.IGameController"
  ]
}

**Additional Topics:** Entities and Components, User Interface

### gui.shared.gui_items.fitting_item.ISeasonsController.getCurrentCycleID

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, seasonType)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.shared.gui_items.fitting_item.ISeasonsController"
}

**Additional Topics:** Entities and Components, User Interface

### gui.shared.gui_items.fitting_item.ISeasonsController.getCurrentSeason

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, seasonType)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.shared.gui_items.fitting_item.ISeasonsController"
}

**Additional Topics:** Entities and Components, User Interface

### gui.shared.gui_items.fitting_item.ISeasonsController.getSeason

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, seasonType, seasonID)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.shared.gui_items.fitting_item.ISeasonsController"
}

**Additional Topics:** Entities and Components, User Interface

### gui.shared.gui_items.fitting_item.ISeasonsController.hasAnySeason

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, seasonType)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.shared.gui_items.fitting_item.ISeasonsController"
}

**Additional Topics:** Entities and Components, User Interface

### gui.shared.gui_items.fitting_item.ISeasonsController.isSeasonActive

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, seasonID, seasonType)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.shared.gui_items.fitting_item.ISeasonsController"
}

**Additional Topics:** Entities and Components, User Interface

### gui.shared.gui_items.fitting_item.ISeasonsController.isSeasonCycleActive

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, cycleID, seasonType)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.shared.gui_items.fitting_item.ISeasonsController"
}

**Additional Topics:** Entities and Components, User Interface

### gui.shared.gui_items.fitting_item.ISeasonsController.isWithinSeasonTime

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, seasonID, seasonType)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.shared.gui_items.fitting_item.ISeasonsController"
}

**Additional Topics:** Entities and Components, User Interface

### gui.shared.gui_items.fitting_item.ItemHighlightTypes

- Type: class
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "attribute_count": 22, 
  "attribute_names": [
    "BATTLE_ABILITY", 
    "BATTLE_BOOSTER", 
    "BATTLE_BOOSTER_REPLACE", 
    "BUILT_IN_EQUIPMENT", 
    "EMPTY", 
    "EQUIPMENT_PLUS", 
    "INCOMPATIBLE_EQUIPMENT", 
    "MODERNIZED", 
    "MODERNIZED1", 
    "MODERNIZED2", 
    "MODERNIZED3", 
    "OPTIONAL_DEVICE", 
    "POST_PROGRESSION_MODIFICATION", 
    "PROGRESSION_STYLE_UPGRADED", 
    "TROPHY", 
    "TROPHY_BASIC", 
    "TROPHY_UPGRADED", 
    "_initialize"
  ], 
  "bases": [
    "frameworks.wulf.view.view_model.ViewModel"
  ]
}

**Additional Topics:** User Interface

### gui.shared.gui_items.fitting_item.ItemHighlightTypes._initialize

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.shared.gui_items.fitting_item.ItemHighlightTypes"
}

**Additional Topics:** User Interface

### gui.shared.gui_items.fitting_item.ItemPrice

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

### gui.shared.gui_items.fitting_item.ItemPrice.defPrice

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.shared.gui_items.fitting_item.ItemPrice"
}

**Additional Topics:** User Interface

### gui.shared.gui_items.fitting_item.ItemPrice.getActionPrc

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.shared.gui_items.fitting_item.ItemPrice"
}

**Additional Topics:** User Interface

### gui.shared.gui_items.fitting_item.ItemPrice.getActionPrcAsMoney

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.shared.gui_items.fitting_item.ItemPrice"
}

**Additional Topics:** User Interface

### gui.shared.gui_items.fitting_item.ItemPrice.getCurrency

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.shared.gui_items.fitting_item.ItemPrice"
}

**Additional Topics:** User Interface, Progression and Economy

### gui.shared.gui_items.fitting_item.ItemPrice.isActionPrice

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.shared.gui_items.fitting_item.ItemPrice"
}

**Additional Topics:** User Interface

### gui.shared.gui_items.fitting_item.ItemPrice.isDefined

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.shared.gui_items.fitting_item.ItemPrice"
}

**Additional Topics:** User Interface

### gui.shared.gui_items.fitting_item.ItemPrice.price

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.shared.gui_items.fitting_item.ItemPrice"
}

**Additional Topics:** User Interface

### gui.shared.gui_items.fitting_item.ItemPrices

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

### gui.shared.gui_items.fitting_item.ItemPrices._priceValueGenerator

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, currency)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.shared.gui_items.fitting_item.ItemPrices"
}

**Additional Topics:** User Interface

### gui.shared.gui_items.fitting_item.ItemPrices.getMaxValuesAsMoney

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.shared.gui_items.fitting_item.ItemPrices"
}

**Additional Topics:** User Interface

### gui.shared.gui_items.fitting_item.ItemPrices.getMinItemPriceByCurrency

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, currency)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.shared.gui_items.fitting_item.ItemPrices"
}

**Additional Topics:** User Interface, Progression and Economy

### gui.shared.gui_items.fitting_item.ItemPrices.getSum

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.shared.gui_items.fitting_item.ItemPrices"
}

**Additional Topics:** User Interface

### gui.shared.gui_items.fitting_item.ItemPrices.hasAltPrice

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.shared.gui_items.fitting_item.ItemPrices"
}

**Additional Topics:** User Interface

### gui.shared.gui_items.fitting_item.ItemPrices.hasPriceIn

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, currency)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.shared.gui_items.fitting_item.ItemPrices"
}

**Additional Topics:** User Interface

### gui.shared.gui_items.fitting_item.ItemPrices.itemAltPrice

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.shared.gui_items.fitting_item.ItemPrices"
}

**Additional Topics:** User Interface

### gui.shared.gui_items.fitting_item.ItemPrices.itemPrice

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.shared.gui_items.fitting_item.ItemPrices"
}

**Additional Topics:** User Interface

### gui.shared.gui_items.fitting_item.ItemPrices.iteritems

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.shared.gui_items.fitting_item.ItemPrices"
}

**Additional Topics:** User Interface

### gui.shared.gui_items.fitting_item.LOG_CURRENT_EXCEPTION

- Type: function
- Evidence Levels: CONFIRMED
- Signature: (tags=())

**Attributes and Metadata (JSON):**

{
  "callable": true
}

**Additional Topics:** User Interface, Logging and Diagnostics

### gui.shared.gui_items.fitting_item.Money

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

### gui.shared.gui_items.fitting_item.Money._Money__convert

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, function, other)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.shared.gui_items.fitting_item.Money"
}

**Additional Topics:** User Interface

### gui.shared.gui_items.fitting_item.Money._Money__getCurrenciesIterator

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.shared.gui_items.fitting_item.Money"
}

**Additional Topics:** User Interface

### gui.shared.gui_items.fitting_item.Money._copy

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (cls, **values)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.shared.gui_items.fitting_item.Money"
}

**Additional Topics:** User Interface

### gui.shared.gui_items.fitting_item.Money._setValue

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (cls, values, currency, value)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.shared.gui_items.fitting_item.Money"
}

**Additional Topics:** User Interface

### gui.shared.gui_items.fitting_item.Money.apply

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, formatter)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.shared.gui_items.fitting_item.Money"
}

**Additional Topics:** User Interface

### gui.shared.gui_items.fitting_item.Money.bpcoin

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.shared.gui_items.fitting_item.Money"
}

**Additional Topics:** User Interface

### gui.shared.gui_items.fitting_item.Money.copy

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.shared.gui_items.fitting_item.Money"
}

**Additional Topics:** User Interface

### gui.shared.gui_items.fitting_item.Money.credits

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.shared.gui_items.fitting_item.Money"
}

**Additional Topics:** User Interface, Progression and Economy

### gui.shared.gui_items.fitting_item.Money.crystal

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.shared.gui_items.fitting_item.Money"
}

**Additional Topics:** User Interface

### gui.shared.gui_items.fitting_item.Money.currencies

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.shared.gui_items.fitting_item.Money"
}

**Additional Topics:** User Interface

### gui.shared.gui_items.fitting_item.Money.equipCoin

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.shared.gui_items.fitting_item.Money"
}

**Additional Topics:** User Interface

### gui.shared.gui_items.fitting_item.Money.eventCoin

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.shared.gui_items.fitting_item.Money"
}

**Additional Topics:** Events and Handlers, User Interface

### gui.shared.gui_items.fitting_item.Money.exchange

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.shared.gui_items.fitting_item.Money"
}

**Additional Topics:** User Interface

### gui.shared.gui_items.fitting_item.Money.extractMoneyDict

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (cls, data)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.shared.gui_items.fitting_item.Money"
}

**Additional Topics:** User Interface

### gui.shared.gui_items.fitting_item.Money.get

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.shared.gui_items.fitting_item.Money"
}

**Additional Topics:** User Interface

### gui.shared.gui_items.fitting_item.Money.getCurrency

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.shared.gui_items.fitting_item.Money"
}

**Additional Topics:** User Interface, Progression and Economy

### gui.shared.gui_items.fitting_item.Money.getNegative

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.shared.gui_items.fitting_item.Money"
}

**Additional Topics:** User Interface

### gui.shared.gui_items.fitting_item.Money.getPositive

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.shared.gui_items.fitting_item.Money"
}

**Additional Topics:** User Interface

### gui.shared.gui_items.fitting_item.Money.getSetCurrencies

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.shared.gui_items.fitting_item.Money"
}

**Additional Topics:** User Interface

### gui.shared.gui_items.fitting_item.Money.getShortage

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, price)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.shared.gui_items.fitting_item.Money"
}

**Additional Topics:** User Interface

### gui.shared.gui_items.fitting_item.Money.getSignValue

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, currency)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.shared.gui_items.fitting_item.Money"
}

**Additional Topics:** User Interface

### gui.shared.gui_items.fitting_item.Money.gold

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.shared.gui_items.fitting_item.Money"
}

**Additional Topics:** User Interface

### gui.shared.gui_items.fitting_item.Money.hasMoney

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (cls, data)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.shared.gui_items.fitting_item.Money"
}

**Additional Topics:** User Interface

### gui.shared.gui_items.fitting_item.Money.isCompound

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.shared.gui_items.fitting_item.Money"
}

**Additional Topics:** User Interface

### gui.shared.gui_items.fitting_item.Money.isCurrencyDefined

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, currency)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.shared.gui_items.fitting_item.Money"
}

**Additional Topics:** User Interface, Progression and Economy

### gui.shared.gui_items.fitting_item.Money.isDefined

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.shared.gui_items.fitting_item.Money"
}

**Additional Topics:** User Interface

### gui.shared.gui_items.fitting_item.Money.isSet

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, currency)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.shared.gui_items.fitting_item.Money"
}

**Additional Topics:** User Interface

### gui.shared.gui_items.fitting_item.Money.items

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.shared.gui_items.fitting_item.Money"
}

**Additional Topics:** User Interface

### gui.shared.gui_items.fitting_item.Money.iterallitems

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.shared.gui_items.fitting_item.Money"
}

**Additional Topics:** User Interface

### gui.shared.gui_items.fitting_item.Money.iteritems

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.shared.gui_items.fitting_item.Money"
}

**Additional Topics:** User Interface

### gui.shared.gui_items.fitting_item.Money.makeFrom

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (cls, currency, value)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.shared.gui_items.fitting_item.Money"
}

**Additional Topics:** User Interface

### gui.shared.gui_items.fitting_item.Money.makeFromMoneyTuple

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (cls, moneyTuple)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.shared.gui_items.fitting_item.Money"
}

**Additional Topics:** User Interface

### gui.shared.gui_items.fitting_item.Money.makeMoney

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (cls, data)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.shared.gui_items.fitting_item.Money"
}

**Additional Topics:** User Interface

### gui.shared.gui_items.fitting_item.Money.replace

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, currency, value)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.shared.gui_items.fitting_item.Money"
}

**Additional Topics:** User Interface

### gui.shared.gui_items.fitting_item.Money.replaceAll

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, values)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.shared.gui_items.fitting_item.Money"
}

**Additional Topics:** User Interface

### gui.shared.gui_items.fitting_item.Money.toAbs

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.shared.gui_items.fitting_item.Money"
}

**Additional Topics:** User Interface

### gui.shared.gui_items.fitting_item.Money.toDict

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.shared.gui_items.fitting_item.Money"
}

**Additional Topics:** User Interface

### gui.shared.gui_items.fitting_item.Money.toDictsList

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.shared.gui_items.fitting_item.Money"
}

**Additional Topics:** User Interface

### gui.shared.gui_items.fitting_item.Money.toMoneyTuple

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.shared.gui_items.fitting_item.Money"
}

**Additional Topics:** User Interface

### gui.shared.gui_items.fitting_item.Money.toNonNegative

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.shared.gui_items.fitting_item.Money"
}

**Additional Topics:** User Interface

### gui.shared.gui_items.fitting_item.Money.toSignDict

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.shared.gui_items.fitting_item.Money"
}

**Additional Topics:** User Interface

### gui.shared.gui_items.fitting_item.RentalInfoProvider

- Type: class
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "attribute_count": 13, 
  "attribute_names": [
    "_getLastFutureCycleRentInfo", 
    "_getSeasonExpiryTime", 
    "canRentRenewForSeason", 
    "getActiveSeasonRent", 
    "getExpiryState", 
    "getLastCycleRentInfo", 
    "getRentalPeriodInCycles", 
    "getTimeLeft", 
    "seasonsController"
  ], 
  "bases": [
    "gui.shared.gui_items.fitting_item.RentalInfoProvider"
  ]
}

**Additional Topics:** User Interface

### gui.shared.gui_items.fitting_item.RentalInfoProvider._getLastFutureCycleRentInfo

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.shared.gui_items.fitting_item.RentalInfoProvider"
}

**Additional Topics:** User Interface

### gui.shared.gui_items.fitting_item.RentalInfoProvider._getSeasonExpiryTime

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.shared.gui_items.fitting_item.RentalInfoProvider"
}

**Additional Topics:** User Interface

### gui.shared.gui_items.fitting_item.RentalInfoProvider.canRentRenewForSeason

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, seasonType)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.shared.gui_items.fitting_item.RentalInfoProvider"
}

**Additional Topics:** User Interface

### gui.shared.gui_items.fitting_item.RentalInfoProvider.getActiveSeasonRent

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.shared.gui_items.fitting_item.RentalInfoProvider"
}

**Additional Topics:** User Interface

### gui.shared.gui_items.fitting_item.RentalInfoProvider.getExpiryState

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.shared.gui_items.fitting_item.RentalInfoProvider"
}

**Additional Topics:** User Interface

### gui.shared.gui_items.fitting_item.RentalInfoProvider.getLastCycleRentInfo

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, seasonType)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.shared.gui_items.fitting_item.RentalInfoProvider"
}

**Additional Topics:** User Interface

### gui.shared.gui_items.fitting_item.RentalInfoProvider.getRentalPeriodInCycles

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.shared.gui_items.fitting_item.RentalInfoProvider"
}

**Additional Topics:** User Interface

### gui.shared.gui_items.fitting_item.RentalInfoProvider.getTimeLeft

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.shared.gui_items.fitting_item.RentalInfoProvider"
}

**Additional Topics:** User Interface

### gui.shared.gui_items.fitting_item.SLOT_HIGHLIGHT_TYPES

- Type: class
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "attribute_count": 33, 
  "attribute_names": [
    "BATTLE_BOOSTER", 
    "BATTLE_BOOSTER_BIG", 
    "BATTLE_BOOSTER_CREW_REPLACE", 
    "BATTLE_BOOSTER_CREW_REPLACE_BIG", 
    "BATTLE_BOOSTER_NAME", 
    "BUILT_IN_EQUIPMENT", 
    "BUILT_IN_EQUIPMENT_BIG", 
    "EQUIPMENT_MODERNIZED", 
    "EQUIPMENT_MODERNIZED_BIG", 
    "EQUIPMENT_PLUS", 
    "EQUIPMENT_PLUS_BIG", 
    "EQUIPMENT_TROPHY", 
    "EQUIPMENT_TROPHY_BASIC", 
    "EQUIPMENT_TROPHY_BASIC_BIG", 
    "EQUIPMENT_TROPHY_BIG", 
    "EQUIPMENT_TROPHY_UPGRADED", 
    "EQUIPMENT_TROPHY_UPGRADED_BIG", 
    "NO_HIGHLIGHT", 
    "OPTIONAL_DEVICE_NAME", 
    "TOOLTIP_BIG_HIGHLIGHT_PADDING_LEFT", 
    "TOOLTIP_BIG_HIGHLIGHT_PADDING_TOP", 
    "TOOLTIP_BIG_OVERLAY_PADDING_LEFT", 
    "TOOLTIP_BIG_OVERLAY_PADDING_TOP", 
    "TOOLTIP_BUILD_IN_180_X_135_OVERLAY_PADDING_LEFT", 
    "TOOLTIP_BUILD_IN_180_X_135_OVERLAY_PADDING_TOP", 
    "TOOLTIP_HIGHLIGHT_PADDING_LEFT", 
    "TOOLTIP_HIGHLIGHT_PADDING_TOP", 
    "TOOLTIP_OVERLAY_PADDING_LEFT", 
    "TOOLTIP_OVERLAY_PADDING_TOP"
  ], 
  "bases": [
    "__builtin__.object"
  ]
}

**Additional Topics:** User Interface

### gui.shared.gui_items.fitting_item.SeasonRentDuration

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

**Additional Topics:** User Interface

### gui.shared.gui_items.fitting_item.SeasonRentInfo

- Type: class
- Evidence Levels: CONFIRMED

**Documentation:**

SeasonRentInfo(seasonType, seasonID, duration, expiryTime)

**Attributes and Metadata (JSON):**

{
  "attribute_count": 16, 
  "attribute_names": [
    "_asdict", 
    "_fields", 
    "_make", 
    "_replace", 
    "duration", 
    "expiryTime", 
    "seasonID", 
    "seasonType"
  ], 
  "bases": [
    "__builtin__.tuple"
  ]
}

**Additional Topics:** User Interface

### gui.shared.gui_items.fitting_item.SeasonRentInfo._asdict

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (t)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.shared.gui_items.fitting_item.SeasonRentInfo"
}

**Additional Topics:** User Interface

### gui.shared.gui_items.fitting_item.SeasonRentInfo._make

- Type: method
- Evidence Levels: CONFIRMED

**Documentation:**

Make a new SeasonRentInfo object from a sequence or iterable

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.shared.gui_items.fitting_item.SeasonRentInfo"
}

**Additional Topics:** User Interface

### gui.shared.gui_items.fitting_item.SeasonRentInfo._replace

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (_self, **kwds)

**Documentation:**

Return a new SeasonRentInfo object replacing specified fields with new values

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.shared.gui_items.fitting_item.SeasonRentInfo"
}

**Additional Topics:** User Interface

### gui.shared.gui_items.fitting_item.SeasonRentInfo.duration

- Type: property
- Evidence Levels: CONFIRMED

**Documentation:**

Alias for field number 2

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.shared.gui_items.fitting_item.SeasonRentInfo"
}

**Additional Topics:** User Interface

### gui.shared.gui_items.fitting_item.SeasonRentInfo.expiryTime

- Type: property
- Evidence Levels: CONFIRMED

**Documentation:**

Alias for field number 3

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.shared.gui_items.fitting_item.SeasonRentInfo"
}

**Additional Topics:** User Interface

### gui.shared.gui_items.fitting_item.SeasonRentInfo.seasonID

- Type: property
- Evidence Levels: CONFIRMED

**Documentation:**

Alias for field number 1

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.shared.gui_items.fitting_item.SeasonRentInfo"
}

**Additional Topics:** User Interface

### gui.shared.gui_items.fitting_item.SeasonRentInfo.seasonType

- Type: property
- Evidence Levels: CONFIRMED

**Documentation:**

Alias for field number 0

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.shared.gui_items.fitting_item.SeasonRentInfo"
}

**Additional Topics:** User Interface

### gui.shared.gui_items.fitting_item.TELECOM_RENTALS_RENT_KEY

- Type: constant
- Evidence Levels: CONFIRMED

**Representation:**

telecom

**Attributes and Metadata (JSON):**

{
  "value_type": "__builtin__.str"
}

**Additional Topics:** User Interface

### gui.shared.gui_items.fitting_item._RentalInfoProvider

- Type: class
- Evidence Levels: CONFIRMED

**Documentation:**

RentalInfoProvider(rentExpiryTime, compensations, battlesLeft, winsLeft, seasonRent, isRented, isTelecomRent, anyExpires, isExternalRent)

**Attributes and Metadata (JSON):**

{
  "attribute_count": 21, 
  "attribute_names": [
    "_asdict", 
    "_fields", 
    "_make", 
    "_replace", 
    "anyExpires", 
    "battlesLeft", 
    "compensations", 
    "isExternalRent", 
    "isRented", 
    "isTelecomRent", 
    "rentExpiryTime", 
    "seasonRent", 
    "winsLeft"
  ], 
  "bases": [
    "__builtin__.tuple"
  ]
}

**Additional Topics:** Battle Logic, User Interface

### gui.shared.gui_items.fitting_item._RentalInfoProvider._asdict

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (t)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.shared.gui_items.fitting_item._RentalInfoProvider"
}

**Additional Topics:** User Interface

### gui.shared.gui_items.fitting_item._RentalInfoProvider._make

- Type: method
- Evidence Levels: CONFIRMED

**Documentation:**

Make a new RentalInfoProvider object from a sequence or iterable

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.shared.gui_items.fitting_item._RentalInfoProvider"
}

**Additional Topics:** User Interface

### gui.shared.gui_items.fitting_item._RentalInfoProvider._replace

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (_self, **kwds)

**Documentation:**

Return a new RentalInfoProvider object replacing specified fields with new values

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.shared.gui_items.fitting_item._RentalInfoProvider"
}

**Additional Topics:** User Interface

### gui.shared.gui_items.fitting_item._RentalInfoProvider.anyExpires

- Type: property
- Evidence Levels: CONFIRMED

**Documentation:**

Alias for field number 7

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.shared.gui_items.fitting_item._RentalInfoProvider"
}

**Additional Topics:** User Interface

### gui.shared.gui_items.fitting_item._RentalInfoProvider.battlesLeft

- Type: property
- Evidence Levels: CONFIRMED

**Documentation:**

Alias for field number 2

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.shared.gui_items.fitting_item._RentalInfoProvider"
}

**Additional Topics:** Battle Logic, User Interface

### gui.shared.gui_items.fitting_item._RentalInfoProvider.compensations

- Type: property
- Evidence Levels: CONFIRMED

**Documentation:**

Alias for field number 1

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.shared.gui_items.fitting_item._RentalInfoProvider"
}

**Additional Topics:** User Interface

### gui.shared.gui_items.fitting_item._RentalInfoProvider.isExternalRent

- Type: property
- Evidence Levels: CONFIRMED

**Documentation:**

Alias for field number 8

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.shared.gui_items.fitting_item._RentalInfoProvider"
}

**Additional Topics:** User Interface

### gui.shared.gui_items.fitting_item._RentalInfoProvider.isRented

- Type: property
- Evidence Levels: CONFIRMED

**Documentation:**

Alias for field number 5

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.shared.gui_items.fitting_item._RentalInfoProvider"
}

**Additional Topics:** User Interface

### gui.shared.gui_items.fitting_item._RentalInfoProvider.isTelecomRent

- Type: property
- Evidence Levels: CONFIRMED

**Documentation:**

Alias for field number 6

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.shared.gui_items.fitting_item._RentalInfoProvider"
}

**Additional Topics:** User Interface

### gui.shared.gui_items.fitting_item._RentalInfoProvider.rentExpiryTime

- Type: property
- Evidence Levels: CONFIRMED

**Documentation:**

Alias for field number 0

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.shared.gui_items.fitting_item._RentalInfoProvider"
}

**Additional Topics:** User Interface

### gui.shared.gui_items.fitting_item._RentalInfoProvider.seasonRent

- Type: property
- Evidence Levels: CONFIRMED

**Documentation:**

Alias for field number 4

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.shared.gui_items.fitting_item._RentalInfoProvider"
}

**Additional Topics:** User Interface

### gui.shared.gui_items.fitting_item._RentalInfoProvider.winsLeft

- Type: property
- Evidence Levels: CONFIRMED

**Documentation:**

Alias for field number 3

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.shared.gui_items.fitting_item._RentalInfoProvider"
}

**Additional Topics:** User Interface

### gui.shared.gui_items.fitting_item.canBuyWithGoldExchange

- Type: function
- Evidence Levels: CONFIRMED
- Signature: (price, money, exchangeRate)

**Attributes and Metadata (JSON):**

{
  "callable": true
}

**Additional Topics:** User Interface

### gui.shared.gui_items.fitting_item.chain

- Type: class
- Evidence Levels: CONFIRMED

**Documentation:**

chain(*iterables) --> chain object

Return a chain object whose .next() method returns elements from the
first iterable until it is exhausted, then elements from the next
iterable, until all of the iterables are exhausted.

**Attributes and Metadata (JSON):**

{
  "attribute_count": 6, 
  "attribute_names": [
    "from_iterable", 
    "next"
  ], 
  "bases": [
    "__builtin__.object"
  ]
}

**Additional Topics:** User Interface

### gui.shared.gui_items.fitting_item.chain.from_iterable

- Type: method
- Evidence Levels: CONFIRMED

**Documentation:**

chain.from_iterable(iterable) --> chain object

Alternate chain() constructor taking a single iterable argument
that evaluates lazily.

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.shared.gui_items.fitting_item.chain"
}

**Additional Topics:** User Interface

### gui.shared.gui_items.fitting_item.chain.next

- Type: method
- Evidence Levels: CONFIRMED

**Documentation:**

x.next() -> the next value, or raise StopIteration

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.shared.gui_items.fitting_item.chain"
}

**Additional Topics:** User Interface

### gui.shared.gui_items.fitting_item.cmp

- Type: function
- Evidence Levels: CONFIRMED

**Documentation:**

cmp(x, y) -> integer

Return negative if x<y, zero if x==y, positive if x>y.

**Attributes and Metadata (JSON):**

{
  "callable": true
}

**Additional Topics:** User Interface

### gui.shared.gui_items.fitting_item.first

- Type: function
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "callable": true
}

**Additional Topics:** User Interface

### gui.shared.gui_items.fitting_item.getShortDescr

- Type: function
- Evidence Levels: CONFIRMED
- Signature: (descr)

**Attributes and Metadata (JSON):**

{
  "callable": true
}

**Additional Topics:** User Interface

### gui.shared.gui_items.fitting_item.getTypeInfoByName

- Type: function
- Evidence Levels: CONFIRMED
- Signature: (typeName)

**Attributes and Metadata (JSON):**

{
  "callable": true
}

**Additional Topics:** User Interface

### gui.shared.gui_items.fitting_item.iteritems

- Type: function
- Evidence Levels: CONFIRMED
- Signature: (obj, **kwargs)

**Attributes and Metadata (JSON):**

{
  "callable": true
}

**Additional Topics:** User Interface

### gui.shared.gui_items.fitting_item.itervalues

- Type: function
- Evidence Levels: CONFIRMED
- Signature: (obj, **kwargs)

**Attributes and Metadata (JSON):**

{
  "callable": true
}

**Additional Topics:** User Interface

### gui.shared.gui_items.fitting_item.namedtuple

- Type: function
- Evidence Levels: CONFIRMED
- Signature: (*args, **kwargs)

**Attributes and Metadata (JSON):**

{
  "callable": true
}

**Additional Topics:** User Interface

### gui.shared.gui_items.fitting_item.stripColorTagDescrTags

- Type: function
- Evidence Levels: CONFIRMED
- Signature: (descr)

**Attributes and Metadata (JSON):**

{
  "callable": true
}

**Additional Topics:** User Interface

### gui.shared.gui_items.fitting_item.viewitems

- Type: function
- Evidence Levels: CONFIRMED
- Signature: (obj, **kwargs)

**Attributes and Metadata (JSON):**

{
  "callable": true
}

**Additional Topics:** User Interface

## Relationships

- gui.shared.gui_items.fitting_item - **IMPORTS** -> helpers.i18n (Runtime module namespace reference)
- gui.shared.gui_items.fitting_item.HasIntCD - **INHERITS** -> __builtin__.object (Runtime class __bases__)
- gui.shared.gui_items.fitting_item.HasIntCD - **DECLARES_PROPERTY** -> gui.shared.gui_items.fitting_item.HasIntCD.itemTypeName (Runtime property descriptor)
- gui.shared.gui_items.fitting_item.HasIntCD - **DECLARES_PROPERTY** -> gui.shared.gui_items.fitting_item.HasIntCD.intCD (Runtime property descriptor)
- gui.shared.gui_items.fitting_item.HasIntCD - **DECLARES_PROPERTY** -> gui.shared.gui_items.fitting_item.HasIntCD.nationName (Runtime property descriptor)
- gui.shared.gui_items.fitting_item.HasIntCD - **DECLARES_METHOD** -> gui.shared.gui_items.fitting_item.HasIntCD._HasIntCD__compare (Runtime class dictionary)
- gui.shared.gui_items.fitting_item.HasIntCD - **DECLARES_METHOD** -> gui.shared.gui_items.fitting_item.HasIntCD._parseIntCompDescr (Runtime class dictionary)
- gui.shared.gui_items.fitting_item.HasIntCD - **DECLARES_PROPERTY** -> gui.shared.gui_items.fitting_item.HasIntCD.nationUserName (Runtime property descriptor)
- gui.shared.gui_items.fitting_item.GUIItem - **INHERITS** -> __builtin__.object (Runtime class __bases__)
- gui.shared.gui_items.fitting_item.GUIItem - **DECLARES_PROPERTY** -> gui.shared.gui_items.fitting_item.GUIItem.itemTypeName (Runtime property descriptor)
- gui.shared.gui_items.fitting_item.GUIItem - **DECLARES_PROPERTY** -> gui.shared.gui_items.fitting_item.GUIItem.itemTypeID (Runtime property descriptor)
- gui.shared.gui_items.fitting_item.GUIItem - **DECLARES_PROPERTY** -> gui.shared.gui_items.fitting_item.GUIItem.nationName (Runtime property descriptor)
- gui.shared.gui_items.fitting_item.GUIItem - **DECLARES_PROPERTY** -> gui.shared.gui_items.fitting_item.GUIItem.strCD (Runtime property descriptor)
- gui.shared.gui_items.fitting_item.GUIItem - **DECLARES_PROPERTY** -> gui.shared.gui_items.fitting_item.GUIItem.nationUserName (Runtime property descriptor)
- gui.shared.gui_items.fitting_item.GUIItem - **DECLARES_PROPERTY** -> gui.shared.gui_items.fitting_item.GUIItem.intCD (Runtime property descriptor)
- gui.shared.gui_items.fitting_item.GUIItem - **DECLARES_METHOD** -> gui.shared.gui_items.fitting_item.GUIItem._compare (Runtime class dictionary)
- gui.shared.gui_items.fitting_item.GUIItem - **DECLARES_PROPERTY** -> gui.shared.gui_items.fitting_item.GUIItem.intCDO (Runtime property descriptor)
- gui.shared.gui_items.fitting_item.GUIItem - **DECLARES_PROPERTY** -> gui.shared.gui_items.fitting_item.GUIItem.nationID (Runtime property descriptor)
- gui.shared.gui_items.fitting_item.GUIItem - **DECLARES_PROPERTY** -> gui.shared.gui_items.fitting_item.GUIItem.innationID (Runtime property descriptor)
- gui.shared.gui_items.fitting_item.ItemHighlightTypes - **INHERITS** -> frameworks.wulf.view.view_model.ViewModel (Runtime class __bases__)
- gui.shared.gui_items.fitting_item.ItemHighlightTypes - **DECLARES_METHOD** -> gui.shared.gui_items.fitting_item.ItemHighlightTypes._initialize (Runtime class dictionary)
- gui.shared.gui_items.fitting_item.chain - **INHERITS** -> __builtin__.object (Runtime class __bases__)
- gui.shared.gui_items.fitting_item.chain - **DECLARES_METHOD** -> gui.shared.gui_items.fitting_item.chain.from_iterable (Runtime class dictionary)
- gui.shared.gui_items.fitting_item.chain - **DECLARES_METHOD** -> gui.shared.gui_items.fitting_item.chain.next (Runtime class dictionary)
- gui.shared.gui_items.fitting_item - **IMPORTS** -> typing (Runtime module namespace reference)
- gui.shared.gui_items.fitting_item._RentalInfoProvider - **INHERITS** -> __builtin__.tuple (Runtime class __bases__)
- gui.shared.gui_items.fitting_item._RentalInfoProvider - **DECLARES_PROPERTY** -> gui.shared.gui_items.fitting_item._RentalInfoProvider.compensations (Runtime property descriptor)
- gui.shared.gui_items.fitting_item._RentalInfoProvider - **DECLARES_METHOD** -> gui.shared.gui_items.fitting_item._RentalInfoProvider._make (Runtime class dictionary)
- gui.shared.gui_items.fitting_item._RentalInfoProvider - **DECLARES_PROPERTY** -> gui.shared.gui_items.fitting_item._RentalInfoProvider.seasonRent (Runtime property descriptor)
- gui.shared.gui_items.fitting_item._RentalInfoProvider - **DECLARES_PROPERTY** -> gui.shared.gui_items.fitting_item._RentalInfoProvider.winsLeft (Runtime property descriptor)
- gui.shared.gui_items.fitting_item._RentalInfoProvider - **DECLARES_PROPERTY** -> gui.shared.gui_items.fitting_item._RentalInfoProvider.battlesLeft (Runtime property descriptor)
- gui.shared.gui_items.fitting_item._RentalInfoProvider - **DECLARES_METHOD** -> gui.shared.gui_items.fitting_item._RentalInfoProvider._replace (Runtime class dictionary)
- gui.shared.gui_items.fitting_item._RentalInfoProvider - **DECLARES_PROPERTY** -> gui.shared.gui_items.fitting_item._RentalInfoProvider.isTelecomRent (Runtime property descriptor)
- gui.shared.gui_items.fitting_item._RentalInfoProvider - **DECLARES_METHOD** -> gui.shared.gui_items.fitting_item._RentalInfoProvider._asdict (Runtime class dictionary)
- gui.shared.gui_items.fitting_item._RentalInfoProvider - **DECLARES_PROPERTY** -> gui.shared.gui_items.fitting_item._RentalInfoProvider.isExternalRent (Runtime property descriptor)
- gui.shared.gui_items.fitting_item._RentalInfoProvider - **DECLARES_PROPERTY** -> gui.shared.gui_items.fitting_item._RentalInfoProvider.rentExpiryTime (Runtime property descriptor)
- gui.shared.gui_items.fitting_item._RentalInfoProvider - **DECLARES_PROPERTY** -> gui.shared.gui_items.fitting_item._RentalInfoProvider.anyExpires (Runtime property descriptor)
- gui.shared.gui_items.fitting_item._RentalInfoProvider - **DECLARES_PROPERTY** -> gui.shared.gui_items.fitting_item._RentalInfoProvider.isRented (Runtime property descriptor)
- gui.shared.gui_items.fitting_item - **IMPORTS** -> helpers.time_utils (Runtime module namespace reference)
- gui.shared.gui_items.fitting_item.SeasonRentInfo - **INHERITS** -> __builtin__.tuple (Runtime class __bases__)
- gui.shared.gui_items.fitting_item.SeasonRentInfo - **DECLARES_METHOD** -> gui.shared.gui_items.fitting_item.SeasonRentInfo._make (Runtime class dictionary)
- gui.shared.gui_items.fitting_item.SeasonRentInfo - **DECLARES_PROPERTY** -> gui.shared.gui_items.fitting_item.SeasonRentInfo.expiryTime (Runtime property descriptor)
- gui.shared.gui_items.fitting_item.SeasonRentInfo - **DECLARES_METHOD** -> gui.shared.gui_items.fitting_item.SeasonRentInfo._replace (Runtime class dictionary)
- gui.shared.gui_items.fitting_item.SeasonRentInfo - **DECLARES_METHOD** -> gui.shared.gui_items.fitting_item.SeasonRentInfo._asdict (Runtime class dictionary)
- gui.shared.gui_items.fitting_item.SeasonRentInfo - **DECLARES_PROPERTY** -> gui.shared.gui_items.fitting_item.SeasonRentInfo.duration (Runtime property descriptor)
- gui.shared.gui_items.fitting_item.SeasonRentInfo - **DECLARES_PROPERTY** -> gui.shared.gui_items.fitting_item.SeasonRentInfo.seasonID (Runtime property descriptor)
- gui.shared.gui_items.fitting_item.SeasonRentInfo - **DECLARES_PROPERTY** -> gui.shared.gui_items.fitting_item.SeasonRentInfo.seasonType (Runtime property descriptor)
- gui.shared.gui_items.fitting_item.ItemPrices - **INHERITS** -> __builtin__.object (Runtime class __bases__)
- gui.shared.gui_items.fitting_item.ItemPrices - **DECLARES_METHOD** -> gui.shared.gui_items.fitting_item.ItemPrices.getMinItemPriceByCurrency (Runtime class dictionary)
- gui.shared.gui_items.fitting_item.ItemPrices - **DECLARES_PROPERTY** -> gui.shared.gui_items.fitting_item.ItemPrices.itemAltPrice (Runtime property descriptor)
- gui.shared.gui_items.fitting_item.ItemPrices - **DECLARES_METHOD** -> gui.shared.gui_items.fitting_item.ItemPrices.getMaxValuesAsMoney (Runtime class dictionary)
- gui.shared.gui_items.fitting_item.ItemPrices - **DECLARES_METHOD** -> gui.shared.gui_items.fitting_item.ItemPrices.hasPriceIn (Runtime class dictionary)
- gui.shared.gui_items.fitting_item.ItemPrices - **DECLARES_PROPERTY** -> gui.shared.gui_items.fitting_item.ItemPrices.itemPrice (Runtime property descriptor)
- gui.shared.gui_items.fitting_item.ItemPrices - **DECLARES_METHOD** -> gui.shared.gui_items.fitting_item.ItemPrices.getSum (Runtime class dictionary)
- gui.shared.gui_items.fitting_item.ItemPrices - **DECLARES_METHOD** -> gui.shared.gui_items.fitting_item.ItemPrices._priceValueGenerator (Runtime class dictionary)
- gui.shared.gui_items.fitting_item.ItemPrices - **DECLARES_METHOD** -> gui.shared.gui_items.fitting_item.ItemPrices.iteritems (Runtime class dictionary)
- gui.shared.gui_items.fitting_item.ItemPrices - **DECLARES_METHOD** -> gui.shared.gui_items.fitting_item.ItemPrices.hasAltPrice (Runtime class dictionary)
- gui.shared.gui_items.fitting_item - **IMPORTS** -> helpers.dependency (Runtime module namespace reference)
- gui.shared.gui_items.fitting_item - **IMPORTS** -> gui.shared.items_parameters.params_helper (Runtime module namespace reference)
- gui.shared.gui_items.fitting_item.SLOT_HIGHLIGHT_TYPES - **INHERITS** -> __builtin__.object (Runtime class __bases__)
- gui.shared.gui_items.fitting_item.ISeasonsController - **INHERITS** -> skeletons.gui.game_control.IGameController (Runtime class __bases__)
- gui.shared.gui_items.fitting_item.ISeasonsController - **DECLARES_METHOD** -> gui.shared.gui_items.fitting_item.ISeasonsController.isSeasonCycleActive (Runtime class dictionary)
- gui.shared.gui_items.fitting_item.ISeasonsController - **DECLARES_METHOD** -> gui.shared.gui_items.fitting_item.ISeasonsController.isWithinSeasonTime (Runtime class dictionary)
- gui.shared.gui_items.fitting_item.ISeasonsController - **DECLARES_METHOD** -> gui.shared.gui_items.fitting_item.ISeasonsController.hasAnySeason (Runtime class dictionary)
- gui.shared.gui_items.fitting_item.ISeasonsController - **DECLARES_METHOD** -> gui.shared.gui_items.fitting_item.ISeasonsController.getCurrentCycleID (Runtime class dictionary)
- gui.shared.gui_items.fitting_item.ISeasonsController - **DECLARES_METHOD** -> gui.shared.gui_items.fitting_item.ISeasonsController.isSeasonActive (Runtime class dictionary)
- gui.shared.gui_items.fitting_item.ISeasonsController - **DECLARES_METHOD** -> gui.shared.gui_items.fitting_item.ISeasonsController.getCurrentSeason (Runtime class dictionary)
- gui.shared.gui_items.fitting_item.ISeasonsController - **DECLARES_METHOD** -> gui.shared.gui_items.fitting_item.ISeasonsController.getSeason (Runtime class dictionary)
- gui.shared.gui_items.fitting_item.GUI_ITEM_ECONOMY_CODE - **INHERITS** -> shared_utils.CONST_CONTAINER (Runtime class __bases__)
- gui.shared.gui_items.fitting_item.GUI_ITEM_ECONOMY_CODE - **DECLARES_METHOD** -> gui.shared.gui_items.fitting_item.GUI_ITEM_ECONOMY_CODE.isCurrencyError (Runtime class dictionary)
- gui.shared.gui_items.fitting_item.GUI_ITEM_ECONOMY_CODE - **DECLARES_METHOD** -> gui.shared.gui_items.fitting_item.GUI_ITEM_ECONOMY_CODE.getCurrencyError (Runtime class dictionary)
- gui.shared.gui_items.fitting_item.RentalInfoProvider - **INHERITS** -> gui.shared.gui_items.fitting_item.RentalInfoProvider (Runtime class __bases__)
- gui.shared.gui_items.fitting_item.RentalInfoProvider - **DECLARES_METHOD** -> gui.shared.gui_items.fitting_item.RentalInfoProvider.getLastCycleRentInfo (Runtime class dictionary)
- gui.shared.gui_items.fitting_item.RentalInfoProvider - **DECLARES_METHOD** -> gui.shared.gui_items.fitting_item.RentalInfoProvider._getSeasonExpiryTime (Runtime class dictionary)
- gui.shared.gui_items.fitting_item.RentalInfoProvider - **DECLARES_METHOD** -> gui.shared.gui_items.fitting_item.RentalInfoProvider._getLastFutureCycleRentInfo (Runtime class dictionary)
- gui.shared.gui_items.fitting_item.RentalInfoProvider - **DECLARES_METHOD** -> gui.shared.gui_items.fitting_item.RentalInfoProvider.canRentRenewForSeason (Runtime class dictionary)
- gui.shared.gui_items.fitting_item.RentalInfoProvider - **DECLARES_METHOD** -> gui.shared.gui_items.fitting_item.RentalInfoProvider.getExpiryState (Runtime class dictionary)
- gui.shared.gui_items.fitting_item.RentalInfoProvider - **DECLARES_METHOD** -> gui.shared.gui_items.fitting_item.RentalInfoProvider.getRentalPeriodInCycles (Runtime class dictionary)
- gui.shared.gui_items.fitting_item.RentalInfoProvider - **DECLARES_METHOD** -> gui.shared.gui_items.fitting_item.RentalInfoProvider.getTimeLeft (Runtime class dictionary)
- gui.shared.gui_items.fitting_item.RentalInfoProvider - **DECLARES_METHOD** -> gui.shared.gui_items.fitting_item.RentalInfoProvider.getActiveSeasonRent (Runtime class dictionary)
- gui.shared.gui_items.fitting_item.Currency - **INHERITS** -> shared_utils.CONST_CONTAINER (Runtime class __bases__)
- gui.shared.gui_items.fitting_item.Currency - **DECLARES_METHOD** -> gui.shared.gui_items.fitting_item.Currency.currencyExternalName (Runtime class dictionary)
- gui.shared.gui_items.fitting_item.Currency - **DECLARES_METHOD** -> gui.shared.gui_items.fitting_item.Currency.currencyInternalName (Runtime class dictionary)
- gui.shared.gui_items.fitting_item.Currency - **DECLARES_METHOD** -> gui.shared.gui_items.fitting_item.Currency.convertExternal (Runtime class dictionary)
- gui.shared.gui_items.fitting_item.GUI_ITEM_TYPE - **INHERITS** -> shared_utils.CONST_CONTAINER (Runtime class __bases__)
- gui.shared.gui_items.fitting_item.Money - **INHERITS** -> __builtin__.object (Runtime class __bases__)
- gui.shared.gui_items.fitting_item.Money - **DECLARES_PROPERTY** -> gui.shared.gui_items.fitting_item.Money.gold (Runtime property descriptor)
- gui.shared.gui_items.fitting_item.Money - **DECLARES_METHOD** -> gui.shared.gui_items.fitting_item.Money.getShortage (Runtime class dictionary)
- gui.shared.gui_items.fitting_item.Money - **DECLARES_METHOD** -> gui.shared.gui_items.fitting_item.Money.replace (Runtime class dictionary)
- gui.shared.gui_items.fitting_item.Money - **DECLARES_METHOD** -> gui.shared.gui_items.fitting_item.Money._setValue (Runtime class dictionary)
- gui.shared.gui_items.fitting_item.Money - **DECLARES_METHOD** -> gui.shared.gui_items.fitting_item.Money.apply (Runtime class dictionary)
- gui.shared.gui_items.fitting_item.Money - **DECLARES_PROPERTY** -> gui.shared.gui_items.fitting_item.Money.eventCoin (Runtime property descriptor)
- gui.shared.gui_items.fitting_item.Money - **DECLARES_PROPERTY** -> gui.shared.gui_items.fitting_item.Money.equipCoin (Runtime property descriptor)
- gui.shared.gui_items.fitting_item.Money - **DECLARES_METHOD** -> gui.shared.gui_items.fitting_item.Money.iterallitems (Runtime class dictionary)
- gui.shared.gui_items.fitting_item.Money - **DECLARES_METHOD** -> gui.shared.gui_items.fitting_item.Money.getNegative (Runtime class dictionary)
- gui.shared.gui_items.fitting_item.Money - **DECLARES_METHOD** -> gui.shared.gui_items.fitting_item.Money.toMoneyTuple (Runtime class dictionary)
- gui.shared.gui_items.fitting_item.Money - **DECLARES_METHOD** -> gui.shared.gui_items.fitting_item.Money.hasMoney (Runtime class dictionary)
- gui.shared.gui_items.fitting_item.Money - **DECLARES_METHOD** -> gui.shared.gui_items.fitting_item.Money.get (Runtime class dictionary)
- gui.shared.gui_items.fitting_item.Money - **DECLARES_PROPERTY** -> gui.shared.gui_items.fitting_item.Money.bpcoin (Runtime property descriptor)
- gui.shared.gui_items.fitting_item.Money - **DECLARES_METHOD** -> gui.shared.gui_items.fitting_item.Money.replaceAll (Runtime class dictionary)
- gui.shared.gui_items.fitting_item.Money - **DECLARES_METHOD** -> gui.shared.gui_items.fitting_item.Money.iteritems (Runtime class dictionary)
- gui.shared.gui_items.fitting_item.Money - **DECLARES_METHOD** -> gui.shared.gui_items.fitting_item.Money.copy (Runtime class dictionary)
- gui.shared.gui_items.fitting_item.Money - **DECLARES_PROPERTY** -> gui.shared.gui_items.fitting_item.Money.crystal (Runtime property descriptor)
- gui.shared.gui_items.fitting_item.Money - **DECLARES_METHOD** -> gui.shared.gui_items.fitting_item.Money._Money__getCurrenciesIterator (Runtime class dictionary)
- gui.shared.gui_items.fitting_item.Money - **DECLARES_METHOD** -> gui.shared.gui_items.fitting_item.Money.getPositive (Runtime class dictionary)
- gui.shared.gui_items.fitting_item.Money - **DECLARES_METHOD** -> gui.shared.gui_items.fitting_item.Money.toAbs (Runtime class dictionary)
- gui.shared.gui_items.fitting_item.Money - **DECLARES_METHOD** -> gui.shared.gui_items.fitting_item.Money.getCurrency (Runtime class dictionary)
- gui.shared.gui_items.fitting_item.Money - **DECLARES_METHOD** -> gui.shared.gui_items.fitting_item.Money.isDefined (Runtime class dictionary)
- gui.shared.gui_items.fitting_item.Money - **DECLARES_METHOD** -> gui.shared.gui_items.fitting_item.Money.makeFromMoneyTuple (Runtime class dictionary)
- gui.shared.gui_items.fitting_item.Money - **DECLARES_METHOD** -> gui.shared.gui_items.fitting_item.Money.makeMoney (Runtime class dictionary)
- gui.shared.gui_items.fitting_item.Money - **DECLARES_METHOD** -> gui.shared.gui_items.fitting_item.Money.isCompound (Runtime class dictionary)
- gui.shared.gui_items.fitting_item.Money - **DECLARES_METHOD** -> gui.shared.gui_items.fitting_item.Money.extractMoneyDict (Runtime class dictionary)
- gui.shared.gui_items.fitting_item.Money - **DECLARES_METHOD** -> gui.shared.gui_items.fitting_item.Money._Money__convert (Runtime class dictionary)
- gui.shared.gui_items.fitting_item.Money - **DECLARES_METHOD** -> gui.shared.gui_items.fitting_item.Money.isSet (Runtime class dictionary)
- gui.shared.gui_items.fitting_item.Money - **DECLARES_PROPERTY** -> gui.shared.gui_items.fitting_item.Money.currencies (Runtime property descriptor)
- gui.shared.gui_items.fitting_item.Money - **DECLARES_METHOD** -> gui.shared.gui_items.fitting_item.Money.exchange (Runtime class dictionary)
- gui.shared.gui_items.fitting_item.Money - **DECLARES_METHOD** -> gui.shared.gui_items.fitting_item.Money.makeFrom (Runtime class dictionary)
- gui.shared.gui_items.fitting_item.Money - **DECLARES_METHOD** -> gui.shared.gui_items.fitting_item.Money.isCurrencyDefined (Runtime class dictionary)
- gui.shared.gui_items.fitting_item.Money - **DECLARES_METHOD** -> gui.shared.gui_items.fitting_item.Money._copy (Runtime class dictionary)
- gui.shared.gui_items.fitting_item.Money - **DECLARES_METHOD** -> gui.shared.gui_items.fitting_item.Money.toNonNegative (Runtime class dictionary)
- gui.shared.gui_items.fitting_item.Money - **DECLARES_METHOD** -> gui.shared.gui_items.fitting_item.Money.toDictsList (Runtime class dictionary)
- gui.shared.gui_items.fitting_item.Money - **DECLARES_METHOD** -> gui.shared.gui_items.fitting_item.Money.toSignDict (Runtime class dictionary)
- gui.shared.gui_items.fitting_item.Money - **DECLARES_METHOD** -> gui.shared.gui_items.fitting_item.Money.getSetCurrencies (Runtime class dictionary)
- gui.shared.gui_items.fitting_item.Money - **DECLARES_PROPERTY** -> gui.shared.gui_items.fitting_item.Money.credits (Runtime property descriptor)
- gui.shared.gui_items.fitting_item.Money - **DECLARES_METHOD** -> gui.shared.gui_items.fitting_item.Money.items (Runtime class dictionary)
- gui.shared.gui_items.fitting_item.Money - **DECLARES_METHOD** -> gui.shared.gui_items.fitting_item.Money.toDict (Runtime class dictionary)
- gui.shared.gui_items.fitting_item.Money - **DECLARES_METHOD** -> gui.shared.gui_items.fitting_item.Money.getSignValue (Runtime class dictionary)
- gui.shared.gui_items.fitting_item.ItemPrice - **INHERITS** -> __builtin__.object (Runtime class __bases__)
- gui.shared.gui_items.fitting_item.ItemPrice - **DECLARES_PROPERTY** -> gui.shared.gui_items.fitting_item.ItemPrice.price (Runtime property descriptor)
- gui.shared.gui_items.fitting_item.ItemPrice - **DECLARES_METHOD** -> gui.shared.gui_items.fitting_item.ItemPrice.getCurrency (Runtime class dictionary)
- gui.shared.gui_items.fitting_item.ItemPrice - **DECLARES_METHOD** -> gui.shared.gui_items.fitting_item.ItemPrice.isDefined (Runtime class dictionary)
- gui.shared.gui_items.fitting_item.ItemPrice - **DECLARES_PROPERTY** -> gui.shared.gui_items.fitting_item.ItemPrice.defPrice (Runtime property descriptor)
- gui.shared.gui_items.fitting_item.ItemPrice - **DECLARES_METHOD** -> gui.shared.gui_items.fitting_item.ItemPrice.getActionPrcAsMoney (Runtime class dictionary)
- gui.shared.gui_items.fitting_item.ItemPrice - **DECLARES_METHOD** -> gui.shared.gui_items.fitting_item.ItemPrice.getActionPrc (Runtime class dictionary)
- gui.shared.gui_items.fitting_item.ItemPrice - **DECLARES_METHOD** -> gui.shared.gui_items.fitting_item.ItemPrice.isActionPrice (Runtime class dictionary)
- gui.shared.gui_items.fitting_item.FittingItem - **INHERITS** -> gui.shared.gui_items.gui_item.GUIItem (Runtime class __bases__)
- gui.shared.gui_items.fitting_item.FittingItem - **DECLARES_PROPERTY** -> gui.shared.gui_items.fitting_item.FittingItem.iconSmall (Runtime property descriptor)
- gui.shared.gui_items.fitting_item.FittingItem - **DECLARES_METHOD** -> gui.shared.gui_items.fitting_item.FittingItem.getTarget (Runtime class dictionary)
- gui.shared.gui_items.fitting_item.FittingItem - **DECLARES_METHOD** -> gui.shared.gui_items.fitting_item.FittingItem.getShopIcon (Runtime class dictionary)
- gui.shared.gui_items.fitting_item.FittingItem - **DECLARES_METHOD** -> gui.shared.gui_items.fitting_item.FittingItem.mayInstall (Runtime class dictionary)
- gui.shared.gui_items.fitting_item.FittingItem - **DECLARES_PROPERTY** -> gui.shared.gui_items.fitting_item.FittingItem.isRentPromotion (Runtime property descriptor)
- gui.shared.gui_items.fitting_item.FittingItem - **DECLARES_METHOD** -> gui.shared.gui_items.fitting_item.FittingItem.getBonusIcon (Runtime class dictionary)
- gui.shared.gui_items.fitting_item.FittingItem - **DECLARES_PROPERTY** -> gui.shared.gui_items.fitting_item.FittingItem.longDescriptionSpecial (Runtime property descriptor)
- gui.shared.gui_items.fitting_item.FittingItem - **DECLARES_METHOD** -> gui.shared.gui_items.fitting_item.FittingItem.getExtraIconInfo (Runtime class dictionary)
- gui.shared.gui_items.fitting_item.FittingItem - **DECLARES_METHOD** -> gui.shared.gui_items.fitting_item.FittingItem.mayRestoreWithExchange (Runtime class dictionary)
- gui.shared.gui_items.fitting_item.FittingItem - **DECLARES_METHOD** -> gui.shared.gui_items.fitting_item.FittingItem.mayRestore (Runtime class dictionary)
- gui.shared.gui_items.fitting_item.FittingItem - **DECLARES_METHOD** -> gui.shared.gui_items.fitting_item.FittingItem.getBigOverlayType (Runtime class dictionary)
- gui.shared.gui_items.fitting_item.FittingItem - **DECLARES_METHOD** -> gui.shared.gui_items.fitting_item.FittingItem.isInSetup (Runtime class dictionary)
- gui.shared.gui_items.fitting_item.FittingItem - **DECLARES_METHOD** -> gui.shared.gui_items.fitting_item.FittingItem.getGUIEmblemID (Runtime class dictionary)
- gui.shared.gui_items.fitting_item.FittingItem - **DECLARES_PROPERTY** -> gui.shared.gui_items.fitting_item.FittingItem.isRented (Runtime property descriptor)
- gui.shared.gui_items.fitting_item.FittingItem - **DECLARES_PROPERTY** -> gui.shared.gui_items.fitting_item.FittingItem.inventoryCount (Runtime property descriptor)
- gui.shared.gui_items.fitting_item.FittingItem - **DECLARES_PROPERTY** -> gui.shared.gui_items.fitting_item.FittingItem.shortDescriptionSpecial (Runtime property descriptor)
- gui.shared.gui_items.fitting_item.FittingItem - **DECLARES_METHOD** -> gui.shared.gui_items.fitting_item.FittingItem._mayPurchase (Runtime class dictionary)
- gui.shared.gui_items.fitting_item.FittingItem - **DECLARES_PROPERTY** -> gui.shared.gui_items.fitting_item.FittingItem.isHidden (Runtime property descriptor)
- gui.shared.gui_items.fitting_item.FittingItem - **DECLARES_METHOD** -> gui.shared.gui_items.fitting_item.FittingItem.getShortInfo (Runtime class dictionary)
- gui.shared.gui_items.fitting_item.FittingItem - **DECLARES_PROPERTY** -> gui.shared.gui_items.fitting_item.FittingItem.sellPrices (Runtime property descriptor)
- gui.shared.gui_items.fitting_item.FittingItem - **DECLARES_METHOD** -> gui.shared.gui_items.fitting_item.FittingItem.getSellPrice (Runtime class dictionary)
- gui.shared.gui_items.fitting_item.FittingItem - **DECLARES_PROPERTY** -> gui.shared.gui_items.fitting_item.FittingItem.isInitiallyUnlocked (Runtime property descriptor)
- gui.shared.gui_items.fitting_item.FittingItem - **DECLARES_METHOD** -> gui.shared.gui_items.fitting_item.FittingItem.isRestorePossible (Runtime class dictionary)
- gui.shared.gui_items.fitting_item.FittingItem - **DECLARES_METHOD** -> gui.shared.gui_items.fitting_item.FittingItem.isInOtherLayout (Runtime class dictionary)
- gui.shared.gui_items.fitting_item.FittingItem - **DECLARES_METHOD** -> gui.shared.gui_items.fitting_item.FittingItem.mayPurchase (Runtime class dictionary)
- gui.shared.gui_items.fitting_item.FittingItem - **DECLARES_METHOD** -> gui.shared.gui_items.fitting_item.FittingItem._getShortInfoKey (Runtime class dictionary)
- gui.shared.gui_items.fitting_item.FittingItem - **DECLARES_METHOD** -> gui.shared.gui_items.fitting_item.FittingItem._getShortInfo (Runtime class dictionary)
- gui.shared.gui_items.fitting_item.FittingItem - **DECLARES_PROPERTY** -> gui.shared.gui_items.fitting_item.FittingItem.isForSale (Runtime property descriptor)
- gui.shared.gui_items.fitting_item.FittingItem - **DECLARES_METHOD** -> gui.shared.gui_items.fitting_item.FittingItem._isEnoughMoney (Runtime class dictionary)
- gui.shared.gui_items.fitting_item.FittingItem - **DECLARES_METHOD** -> gui.shared.gui_items.fitting_item.FittingItem.mayRemove (Runtime class dictionary)
- gui.shared.gui_items.fitting_item.FittingItem - **DECLARES_PROPERTY** -> gui.shared.gui_items.fitting_item.FittingItem.isPremiumIGR (Runtime property descriptor)
- gui.shared.gui_items.fitting_item.FittingItem - **DECLARES_PROPERTY** -> gui.shared.gui_items.fitting_item.FittingItem.name (Runtime property descriptor)
- gui.shared.gui_items.fitting_item.FittingItem - **DECLARES_METHOD** -> gui.shared.gui_items.fitting_item.FittingItem.getParams (Runtime class dictionary)
- gui.shared.gui_items.fitting_item.FittingItem - **DECLARES_PROPERTY** -> gui.shared.gui_items.fitting_item.FittingItem.level (Runtime property descriptor)
- gui.shared.gui_items.fitting_item.FittingItem - **DECLARES_PROPERTY** -> gui.shared.gui_items.fitting_item.FittingItem.fullDescription (Runtime property descriptor)
- gui.shared.gui_items.fitting_item.FittingItem - **DECLARES_METHOD** -> gui.shared.gui_items.fitting_item.FittingItem.mayObtainWithMoneyExchange (Runtime class dictionary)
- gui.shared.gui_items.fitting_item.FittingItem - **DECLARES_PROPERTY** -> gui.shared.gui_items.fitting_item.FittingItem.isUnlocked (Runtime property descriptor)
- gui.shared.gui_items.fitting_item.FittingItem - **DECLARES_PROPERTY** -> gui.shared.gui_items.fitting_item.FittingItem.descriptor (Runtime property descriptor)
- gui.shared.gui_items.fitting_item.FittingItem - **DECLARES_PROPERTY** -> gui.shared.gui_items.fitting_item.FittingItem.restoreInfo (Runtime property descriptor)
- gui.shared.gui_items.fitting_item.FittingItem - **DECLARES_METHOD** -> gui.shared.gui_items.fitting_item.FittingItem.getConflictedEquipments (Runtime class dictionary)
- gui.shared.gui_items.fitting_item.FittingItem - **DECLARES_METHOD** -> gui.shared.gui_items.fitting_item.FittingItem.getRentPackage (Runtime class dictionary)
- gui.shared.gui_items.fitting_item.FittingItem - **DECLARES_PROPERTY** -> gui.shared.gui_items.fitting_item.FittingItem.icon (Runtime property descriptor)
- gui.shared.gui_items.fitting_item.FittingItem - **DECLARES_METHOD** -> gui.shared.gui_items.fitting_item.FittingItem.isPreviewAllowed (Runtime class dictionary)
- gui.shared.gui_items.fitting_item.FittingItem - **DECLARES_METHOD** -> gui.shared.gui_items.fitting_item.FittingItem.getOverlayType (Runtime class dictionary)
- gui.shared.gui_items.fitting_item.FittingItem - **DECLARES_PROPERTY** -> gui.shared.gui_items.fitting_item.FittingItem.isPremium (Runtime property descriptor)
- gui.shared.gui_items.fitting_item.FittingItem - **DECLARES_PROPERTY** -> gui.shared.gui_items.fitting_item.FittingItem.userType (Runtime property descriptor)
- gui.shared.gui_items.fitting_item.FittingItem - **DECLARES_PROPERTY** -> gui.shared.gui_items.fitting_item.FittingItem.rentInfo (Runtime property descriptor)
- gui.shared.gui_items.fitting_item.FittingItem - **DECLARES_PROPERTY** -> gui.shared.gui_items.fitting_item.FittingItem.shortUserName (Runtime property descriptor)
- gui.shared.gui_items.fitting_item.FittingItem - **DECLARES_PROPERTY** -> gui.shared.gui_items.fitting_item.FittingItem.shortDescription (Runtime property descriptor)
- gui.shared.gui_items.fitting_item.FittingItem - **DECLARES_PROPERTY** -> gui.shared.gui_items.fitting_item.FittingItem.isBoughtForAltPrice (Runtime property descriptor)
- gui.shared.gui_items.fitting_item.FittingItem - **DECLARES_METHOD** -> gui.shared.gui_items.fitting_item.FittingItem.getHighlightType (Runtime class dictionary)
- gui.shared.gui_items.fitting_item.FittingItem - **DECLARES_METHOD** -> gui.shared.gui_items.fitting_item.FittingItem.isRestoreAvailable (Runtime class dictionary)
- gui.shared.gui_items.fitting_item.FittingItem - **DECLARES_PROPERTY** -> gui.shared.gui_items.fitting_item.FittingItem.fullyConfigured (Runtime property descriptor)
- gui.shared.gui_items.fitting_item.FittingItem - **DECLARES_PROPERTY** -> gui.shared.gui_items.fitting_item.FittingItem.isRemovable (Runtime property descriptor)
- gui.shared.gui_items.fitting_item.FittingItem - **DECLARES_METHOD** -> gui.shared.gui_items.fitting_item.FittingItem.getInstalledVehicles (Runtime class dictionary)
- gui.shared.gui_items.fitting_item.FittingItem - **DECLARES_PROPERTY** -> gui.shared.gui_items.fitting_item.FittingItem.longUserName (Runtime property descriptor)
- gui.shared.gui_items.fitting_item.FittingItem - **DECLARES_PROPERTY** -> gui.shared.gui_items.fitting_item.FittingItem.isSecret (Runtime property descriptor)
- gui.shared.gui_items.fitting_item.FittingItem - **DECLARES_PROPERTY** -> gui.shared.gui_items.fitting_item.FittingItem.minRentPrice (Runtime property descriptor)
- gui.shared.gui_items.fitting_item.FittingItem - **DECLARES_METHOD** -> gui.shared.gui_items.fitting_item.FittingItem.TARGETS (Runtime class dictionary)
- gui.shared.gui_items.fitting_item.FittingItem - **DECLARES_PROPERTY** -> gui.shared.gui_items.fitting_item.FittingItem.isInInventory (Runtime property descriptor)
- gui.shared.gui_items.fitting_item.FittingItem - **DECLARES_METHOD** -> gui.shared.gui_items.fitting_item.FittingItem.mayObtainForMoney (Runtime class dictionary)
- gui.shared.gui_items.fitting_item.FittingItem - **DECLARES_METHOD** -> gui.shared.gui_items.fitting_item.FittingItem.getBigHighlightType (Runtime class dictionary)
- gui.shared.gui_items.fitting_item.FittingItem - **DECLARES_PROPERTY** -> gui.shared.gui_items.fitting_item.FittingItem.isRentable (Runtime property descriptor)
- gui.shared.gui_items.fitting_item.FittingItem - **DECLARES_METHOD** -> gui.shared.gui_items.fitting_item.FittingItem.getBuyPrice (Runtime class dictionary)
- gui.shared.gui_items.fitting_item.FittingItem - **DECLARES_PROPERTY** -> gui.shared.gui_items.fitting_item.FittingItem.isCollectible (Runtime property descriptor)
- gui.shared.gui_items.fitting_item.FittingItem - **DECLARES_PROPERTY** -> gui.shared.gui_items.fitting_item.FittingItem.userName (Runtime property descriptor)
- gui.shared.gui_items.fitting_item.FittingItem - **DECLARES_METHOD** -> gui.shared.gui_items.fitting_item.FittingItem._getDescriptor (Runtime class dictionary)
- gui.shared.gui_items.fitting_item.FittingItem - **DECLARES_PROPERTY** -> gui.shared.gui_items.fitting_item.FittingItem.rentLeftTime (Runtime property descriptor)
- gui.shared.gui_items.fitting_item.FittingItem - **DECLARES_METHOD** -> gui.shared.gui_items.fitting_item.FittingItem._sortByType (Runtime class dictionary)
- gui.shared.gui_items.fitting_item.FittingItem - **DECLARES_METHOD** -> gui.shared.gui_items.fitting_item.FittingItem._compare (Runtime class dictionary)
- gui.shared.gui_items.fitting_item.FittingItem - **DECLARES_METHOD** -> gui.shared.gui_items.fitting_item.FittingItem._getAltPrice (Runtime class dictionary)
- gui.shared.gui_items.fitting_item.FittingItem - **DECLARES_METHOD** -> gui.shared.gui_items.fitting_item.FittingItem.getMechanics (Runtime class dictionary)
- gui.shared.gui_items.fitting_item.FittingItem - **DECLARES_METHOD** -> gui.shared.gui_items.fitting_item.FittingItem.mayRent (Runtime class dictionary)
- gui.shared.gui_items.fitting_item.FittingItem - **DECLARES_METHOD** -> gui.shared.gui_items.fitting_item.FittingItem.isInstalled (Runtime class dictionary)
- gui.shared.gui_items.fitting_item.FittingItem - **DECLARES_PROPERTY** -> gui.shared.gui_items.fitting_item.FittingItem.buyPrices (Runtime property descriptor)
- gui.shared.gui_items.fitting_item.FittingItem - **DECLARES_METHOD** -> gui.shared.gui_items.fitting_item.FittingItem.mayPurchaseWithExchange (Runtime class dictionary)
- gui.shared.gui_items.fitting_item - **IMPORTS** -> items.vehicles (Runtime module namespace reference)
- gui.shared.gui_items.fitting_item - **IMPORTS** -> gui.shared.items_parameters.formatters (Runtime module namespace reference)
- gui.shared.gui_items.fitting_item - **EXPOSES_RUNTIME_INSTANCE** -> gui.GuiSettings.GuiSettings (Instance found in module global namespace)
- gui.shared.gui_items.fitting_item.SeasonRentDuration - **INHERITS** -> __builtin__.object (Runtime class __bases__)
- gui.shared.gui_items.fitting_item - **IMPORTS** -> BigWorld (Runtime module namespace reference)