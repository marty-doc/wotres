# gui.shared.gui_items.crew_book

- **Source:** REPL
- **Source Status:** CONFIRMED
- **Topic:** Crew and Skills
- **Identifier:** REPL://module/gui.shared.gui_items.crew_book
- **Objects:** 155
- **Updated:** 2026-12-02 11:16:34

## Objects

### gui.shared.gui_items.crew_book

- Type: module
- Evidence Levels: CONFIRMED

**Representation:**

scripts/client/gui/shared/gui_items/crew_book.pyc

**Attributes and Metadata (JSON):**

{
  "attribute_count": 25, 
  "attribute_names": [
    "CREW_BOOK_RARITY", 
    "CREW_BOOK_SPREAD", 
    "CrewBook", 
    "FittingItem", 
    "GUI_ITEM_TYPE", 
    "ILobbyContext", 
    "R", 
    "absolute_import", 
    "backport", 
    "cmp", 
    "dependency", 
    "nations", 
    "orderCmp", 
    "orderKey", 
    "parseIntCompactDescr", 
    "replaceHyphenToUnderscore", 
    "sortItems", 
    "stripExpAmountTags", 
    "tankmen"
  ]
}

**Additional Topics:** Equipment and Consumables, User Interface

### gui.shared.gui_items.crew_book.CREW_BOOK_RARITY

- Type: class
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "attribute_count": 12, 
  "attribute_names": [
    "ALL_TYPES", 
    "CREW_COMMON", 
    "CREW_EPIC", 
    "CREW_RARE", 
    "NO_NATION_TYPES", 
    "ORDER", 
    "PERSONAL", 
    "UNIVERSAL", 
    "UNIVERSAL_BROCHURE", 
    "UNIVERSAL_GUIDE"
  ], 
  "bases": []
}

**Additional Topics:** Equipment and Consumables, User Interface

### gui.shared.gui_items.crew_book.CREW_BOOK_SPREAD

- Type: class
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "attribute_count": 6, 
  "attribute_names": [
    "ALL_SPREADS", 
    "CREW_BOOK", 
    "CREW_BOOK_NO_NATION", 
    "PERSONAL_BOOK"
  ], 
  "bases": []
}

**Additional Topics:** Equipment and Consumables, User Interface

### gui.shared.gui_items.crew_book.CrewBook

- Type: class
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "attribute_count": 39, 
  "attribute_names": [
    "_CrewBook__count", 
    "_CrewBook__id", 
    "_CrewBook__lobbyContext", 
    "_bookData", 
    "_crewBookTypesConfig", 
    "_crewBooksConfig", 
    "_getDescriptor", 
    "_getShortInfo", 
    "_getShortInfoKey", 
    "formattedShortDescription", 
    "fullDescription", 
    "getBonusIconName", 
    "getBookSpread", 
    "getBookType", 
    "getBookTypeOrder", 
    "getFreeCount", 
    "getGUIEmblemID", 
    "getID", 
    "getName", 
    "getNation", 
    "getNationID", 
    "getShopIcon", 
    "getXP", 
    "hasNoNation", 
    "icon", 
    "inAccount", 
    "inventoryCount", 
    "isCommon", 
    "isForPurchase", 
    "isForSale", 
    "isPersonal", 
    "level", 
    "nationID", 
    "shortDescription", 
    "userName"
  ], 
  "bases": [
    "gui.shared.gui_items.fitting_item.FittingItem"
  ]
}

**Additional Topics:** Equipment and Consumables, User Interface

### gui.shared.gui_items.crew_book.CrewBook._bookData

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.shared.gui_items.crew_book.CrewBook"
}

**Additional Topics:** Equipment and Consumables, User Interface

### gui.shared.gui_items.crew_book.CrewBook._crewBookTypesConfig

- Type: method
- Evidence Levels: CONFIRMED
- Signature: ()

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.shared.gui_items.crew_book.CrewBook"
}

**Additional Topics:** Equipment and Consumables, User Interface, Resources and Configuration

### gui.shared.gui_items.crew_book.CrewBook._crewBooksConfig

- Type: method
- Evidence Levels: CONFIRMED
- Signature: ()

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.shared.gui_items.crew_book.CrewBook"
}

**Additional Topics:** Equipment and Consumables, User Interface, Resources and Configuration

### gui.shared.gui_items.crew_book.CrewBook._getDescriptor

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.shared.gui_items.crew_book.CrewBook"
}

**Additional Topics:** Equipment and Consumables, User Interface, Python API and Object Model, XML and Game Configuration

### gui.shared.gui_items.crew_book.CrewBook._getShortInfo

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.shared.gui_items.crew_book.CrewBook"
}

**Additional Topics:** Equipment and Consumables, User Interface

### gui.shared.gui_items.crew_book.CrewBook._getShortInfoKey

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.shared.gui_items.crew_book.CrewBook"
}

**Additional Topics:** Equipment and Consumables, User Interface

### gui.shared.gui_items.crew_book.CrewBook.formattedShortDescription

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, formatter)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.shared.gui_items.crew_book.CrewBook"
}

**Additional Topics:** Equipment and Consumables, User Interface

### gui.shared.gui_items.crew_book.CrewBook.fullDescription

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.shared.gui_items.crew_book.CrewBook"
}

**Additional Topics:** Equipment and Consumables, User Interface

### gui.shared.gui_items.crew_book.CrewBook.getBonusIconName

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.shared.gui_items.crew_book.CrewBook"
}

**Additional Topics:** Equipment and Consumables, User Interface

### gui.shared.gui_items.crew_book.CrewBook.getBookSpread

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.shared.gui_items.crew_book.CrewBook"
}

**Additional Topics:** Equipment and Consumables, User Interface

### gui.shared.gui_items.crew_book.CrewBook.getBookType

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.shared.gui_items.crew_book.CrewBook"
}

**Additional Topics:** Equipment and Consumables, User Interface

### gui.shared.gui_items.crew_book.CrewBook.getBookTypeOrder

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.shared.gui_items.crew_book.CrewBook"
}

**Additional Topics:** Equipment and Consumables, User Interface

### gui.shared.gui_items.crew_book.CrewBook.getFreeCount

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.shared.gui_items.crew_book.CrewBook"
}

**Additional Topics:** Equipment and Consumables, User Interface

### gui.shared.gui_items.crew_book.CrewBook.getGUIEmblemID

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.shared.gui_items.crew_book.CrewBook"
}

**Additional Topics:** Equipment and Consumables, User Interface

### gui.shared.gui_items.crew_book.CrewBook.getID

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.shared.gui_items.crew_book.CrewBook"
}

**Additional Topics:** Equipment and Consumables, User Interface

### gui.shared.gui_items.crew_book.CrewBook.getName

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.shared.gui_items.crew_book.CrewBook"
}

**Additional Topics:** Equipment and Consumables, User Interface

### gui.shared.gui_items.crew_book.CrewBook.getNation

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.shared.gui_items.crew_book.CrewBook"
}

**Additional Topics:** Equipment and Consumables, User Interface

### gui.shared.gui_items.crew_book.CrewBook.getNationID

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.shared.gui_items.crew_book.CrewBook"
}

**Additional Topics:** Equipment and Consumables, User Interface

### gui.shared.gui_items.crew_book.CrewBook.getShopIcon

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.shared.gui_items.crew_book.CrewBook"
}

**Additional Topics:** Equipment and Consumables, User Interface, Store and Purchases

### gui.shared.gui_items.crew_book.CrewBook.getXP

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.shared.gui_items.crew_book.CrewBook"
}

**Additional Topics:** Equipment and Consumables, User Interface

### gui.shared.gui_items.crew_book.CrewBook.hasNoNation

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.shared.gui_items.crew_book.CrewBook"
}

**Additional Topics:** Equipment and Consumables, User Interface

### gui.shared.gui_items.crew_book.CrewBook.icon

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.shared.gui_items.crew_book.CrewBook"
}

**Additional Topics:** Equipment and Consumables, User Interface

### gui.shared.gui_items.crew_book.CrewBook.inAccount

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.shared.gui_items.crew_book.CrewBook"
}

**Additional Topics:** Equipment and Consumables, User Interface

### gui.shared.gui_items.crew_book.CrewBook.inventoryCount

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.shared.gui_items.crew_book.CrewBook"
}

**Additional Topics:** Equipment and Consumables, User Interface

### gui.shared.gui_items.crew_book.CrewBook.isCommon

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.shared.gui_items.crew_book.CrewBook"
}

**Additional Topics:** Equipment and Consumables, User Interface

### gui.shared.gui_items.crew_book.CrewBook.isForPurchase

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.shared.gui_items.crew_book.CrewBook"
}

**Additional Topics:** Equipment and Consumables, User Interface, Store and Purchases

### gui.shared.gui_items.crew_book.CrewBook.isForSale

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.shared.gui_items.crew_book.CrewBook"
}

**Additional Topics:** Equipment and Consumables, User Interface

### gui.shared.gui_items.crew_book.CrewBook.isPersonal

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.shared.gui_items.crew_book.CrewBook"
}

**Additional Topics:** Equipment and Consumables, User Interface

### gui.shared.gui_items.crew_book.CrewBook.level

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.shared.gui_items.crew_book.CrewBook"
}

**Additional Topics:** Equipment and Consumables, User Interface

### gui.shared.gui_items.crew_book.CrewBook.shortDescription

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.shared.gui_items.crew_book.CrewBook"
}

**Additional Topics:** Equipment and Consumables, User Interface

### gui.shared.gui_items.crew_book.CrewBook.userName

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.shared.gui_items.crew_book.CrewBook"
}

**Additional Topics:** Equipment and Consumables, User Interface

### gui.shared.gui_items.crew_book.FittingItem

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

**Additional Topics:** Equipment and Consumables, User Interface

### gui.shared.gui_items.crew_book.FittingItem.TARGETS

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.shared.gui_items.crew_book.FittingItem"
}

**Additional Topics:** Equipment and Consumables, User Interface

### gui.shared.gui_items.crew_book.FittingItem._compare

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, other)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.shared.gui_items.crew_book.FittingItem"
}

**Additional Topics:** Equipment and Consumables, User Interface

### gui.shared.gui_items.crew_book.FittingItem._getAltPrice

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, buyPrice, proxy)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.shared.gui_items.crew_book.FittingItem"
}

**Additional Topics:** Equipment and Consumables, User Interface

### gui.shared.gui_items.crew_book.FittingItem._getDescriptor

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.shared.gui_items.crew_book.FittingItem"
}

**Additional Topics:** Equipment and Consumables, User Interface, Python API and Object Model, XML and Game Configuration

### gui.shared.gui_items.crew_book.FittingItem._getShortInfo

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.shared.gui_items.crew_book.FittingItem"
}

**Additional Topics:** Equipment and Consumables, User Interface

### gui.shared.gui_items.crew_book.FittingItem._getShortInfoKey

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.shared.gui_items.crew_book.FittingItem"
}

**Additional Topics:** Equipment and Consumables, User Interface

### gui.shared.gui_items.crew_book.FittingItem._isEnoughMoney

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (cls, price, money)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.shared.gui_items.crew_book.FittingItem"
}

**Additional Topics:** Equipment and Consumables, User Interface

### gui.shared.gui_items.crew_book.FittingItem._mayPurchase

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, price, money)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.shared.gui_items.crew_book.FittingItem"
}

**Additional Topics:** Equipment and Consumables, User Interface, Store and Purchases

### gui.shared.gui_items.crew_book.FittingItem._sortByType

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, other)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.shared.gui_items.crew_book.FittingItem"
}

**Additional Topics:** Equipment and Consumables, User Interface

### gui.shared.gui_items.crew_book.FittingItem.buyPrices

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.shared.gui_items.crew_book.FittingItem"
}

**Additional Topics:** Equipment and Consumables, User Interface

### gui.shared.gui_items.crew_book.FittingItem.descriptor

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.shared.gui_items.crew_book.FittingItem"
}

**Additional Topics:** Equipment and Consumables, User Interface, Python API and Object Model, XML and Game Configuration

### gui.shared.gui_items.crew_book.FittingItem.fullDescription

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.shared.gui_items.crew_book.FittingItem"
}

**Additional Topics:** Equipment and Consumables, User Interface

### gui.shared.gui_items.crew_book.FittingItem.fullyConfigured

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.shared.gui_items.crew_book.FittingItem"
}

**Additional Topics:** Equipment and Consumables, User Interface, Resources and Configuration

### gui.shared.gui_items.crew_book.FittingItem.getBigHighlightType

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.shared.gui_items.crew_book.FittingItem"
}

**Additional Topics:** Equipment and Consumables, User Interface

### gui.shared.gui_items.crew_book.FittingItem.getBigOverlayType

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.shared.gui_items.crew_book.FittingItem"
}

**Additional Topics:** Equipment and Consumables, User Interface

### gui.shared.gui_items.crew_book.FittingItem.getBonusIcon

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.shared.gui_items.crew_book.FittingItem"
}

**Additional Topics:** Equipment and Consumables, User Interface

### gui.shared.gui_items.crew_book.FittingItem.getBuyPrice

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.shared.gui_items.crew_book.FittingItem"
}

**Additional Topics:** Equipment and Consumables, User Interface

### gui.shared.gui_items.crew_book.FittingItem.getConflictedEquipments

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, vehicle)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.shared.gui_items.crew_book.FittingItem"
}

**Additional Topics:** Equipment and Consumables, User Interface

### gui.shared.gui_items.crew_book.FittingItem.getExtraIconInfo

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.shared.gui_items.crew_book.FittingItem"
}

**Additional Topics:** Equipment and Consumables, User Interface, Localization and Text

### gui.shared.gui_items.crew_book.FittingItem.getGUIEmblemID

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.shared.gui_items.crew_book.FittingItem"
}

**Additional Topics:** Equipment and Consumables, User Interface

### gui.shared.gui_items.crew_book.FittingItem.getHighlightType

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.shared.gui_items.crew_book.FittingItem"
}

**Additional Topics:** Equipment and Consumables, User Interface

### gui.shared.gui_items.crew_book.FittingItem.getInstalledVehicles

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, vehicles)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.shared.gui_items.crew_book.FittingItem"
}

**Additional Topics:** Equipment and Consumables, User Interface, Vehicles

### gui.shared.gui_items.crew_book.FittingItem.getMechanics

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.shared.gui_items.crew_book.FittingItem"
}

**Additional Topics:** Equipment and Consumables, User Interface

### gui.shared.gui_items.crew_book.FittingItem.getOverlayType

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.shared.gui_items.crew_book.FittingItem"
}

**Additional Topics:** Equipment and Consumables, User Interface

### gui.shared.gui_items.crew_book.FittingItem.getParams

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.shared.gui_items.crew_book.FittingItem"
}

**Additional Topics:** Equipment and Consumables, User Interface

### gui.shared.gui_items.crew_book.FittingItem.getRentPackage

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.shared.gui_items.crew_book.FittingItem"
}

**Additional Topics:** Equipment and Consumables, File System and Packages, User Interface, Resources and Configuration

### gui.shared.gui_items.crew_book.FittingItem.getSellPrice

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.shared.gui_items.crew_book.FittingItem"
}

**Additional Topics:** Equipment and Consumables, User Interface

### gui.shared.gui_items.crew_book.FittingItem.getShopIcon

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, size)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.shared.gui_items.crew_book.FittingItem"
}

**Additional Topics:** Equipment and Consumables, User Interface, Store and Purchases

### gui.shared.gui_items.crew_book.FittingItem.getShortInfo

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.shared.gui_items.crew_book.FittingItem"
}

**Additional Topics:** Equipment and Consumables, User Interface

### gui.shared.gui_items.crew_book.FittingItem.getTarget

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, vehicle)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.shared.gui_items.crew_book.FittingItem"
}

**Additional Topics:** Equipment and Consumables, User Interface

### gui.shared.gui_items.crew_book.FittingItem.icon

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.shared.gui_items.crew_book.FittingItem"
}

**Additional Topics:** Equipment and Consumables, User Interface

### gui.shared.gui_items.crew_book.FittingItem.iconSmall

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.shared.gui_items.crew_book.FittingItem"
}

**Additional Topics:** Equipment and Consumables, User Interface

### gui.shared.gui_items.crew_book.FittingItem.inventoryCount

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.shared.gui_items.crew_book.FittingItem"
}

**Additional Topics:** Equipment and Consumables, User Interface

### gui.shared.gui_items.crew_book.FittingItem.isBoughtForAltPrice

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.shared.gui_items.crew_book.FittingItem"
}

**Additional Topics:** Equipment and Consumables, User Interface

### gui.shared.gui_items.crew_book.FittingItem.isCollectible

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.shared.gui_items.crew_book.FittingItem"
}

**Additional Topics:** Equipment and Consumables, User Interface

### gui.shared.gui_items.crew_book.FittingItem.isForSale

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.shared.gui_items.crew_book.FittingItem"
}

**Additional Topics:** Equipment and Consumables, User Interface

### gui.shared.gui_items.crew_book.FittingItem.isHidden

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.shared.gui_items.crew_book.FittingItem"
}

**Additional Topics:** Equipment and Consumables, User Interface

### gui.shared.gui_items.crew_book.FittingItem.isInInventory

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.shared.gui_items.crew_book.FittingItem"
}

**Additional Topics:** Equipment and Consumables, User Interface

### gui.shared.gui_items.crew_book.FittingItem.isInOtherLayout

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, vehicle)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.shared.gui_items.crew_book.FittingItem"
}

**Additional Topics:** Equipment and Consumables, User Interface

### gui.shared.gui_items.crew_book.FittingItem.isInSetup

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.shared.gui_items.crew_book.FittingItem"
}

**Additional Topics:** Equipment and Consumables, User Interface

### gui.shared.gui_items.crew_book.FittingItem.isInitiallyUnlocked

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.shared.gui_items.crew_book.FittingItem"
}

**Additional Topics:** Equipment and Consumables, User Interface

### gui.shared.gui_items.crew_book.FittingItem.isInstalled

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.shared.gui_items.crew_book.FittingItem"
}

**Additional Topics:** Equipment and Consumables, User Interface

### gui.shared.gui_items.crew_book.FittingItem.isPremium

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.shared.gui_items.crew_book.FittingItem"
}

**Additional Topics:** Equipment and Consumables, User Interface, Store and Purchases

### gui.shared.gui_items.crew_book.FittingItem.isPremiumIGR

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.shared.gui_items.crew_book.FittingItem"
}

**Additional Topics:** Equipment and Consumables, User Interface, Store and Purchases

### gui.shared.gui_items.crew_book.FittingItem.isPreviewAllowed

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.shared.gui_items.crew_book.FittingItem"
}

**Additional Topics:** User Interface, Equipment and Consumables

### gui.shared.gui_items.crew_book.FittingItem.isRemovable

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.shared.gui_items.crew_book.FittingItem"
}

**Additional Topics:** Equipment and Consumables, User Interface

### gui.shared.gui_items.crew_book.FittingItem.isRentPromotion

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.shared.gui_items.crew_book.FittingItem"
}

**Additional Topics:** Animation, Equipment and Consumables, User Interface

### gui.shared.gui_items.crew_book.FittingItem.isRentable

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.shared.gui_items.crew_book.FittingItem"
}

**Additional Topics:** Equipment and Consumables, User Interface

### gui.shared.gui_items.crew_book.FittingItem.isRented

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.shared.gui_items.crew_book.FittingItem"
}

**Additional Topics:** Equipment and Consumables, User Interface

### gui.shared.gui_items.crew_book.FittingItem.isRestoreAvailable

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.shared.gui_items.crew_book.FittingItem"
}

**Additional Topics:** Equipment and Consumables, User Interface, Store and Purchases

### gui.shared.gui_items.crew_book.FittingItem.isRestorePossible

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.shared.gui_items.crew_book.FittingItem"
}

**Additional Topics:** Equipment and Consumables, User Interface, Store and Purchases

### gui.shared.gui_items.crew_book.FittingItem.isSecret

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.shared.gui_items.crew_book.FittingItem"
}

**Additional Topics:** Equipment and Consumables, User Interface

### gui.shared.gui_items.crew_book.FittingItem.isUnlocked

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": true, 
  "owner_class": "gui.shared.gui_items.crew_book.FittingItem"
}

**Additional Topics:** Equipment and Consumables, User Interface

### gui.shared.gui_items.crew_book.FittingItem.level

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.shared.gui_items.crew_book.FittingItem"
}

**Additional Topics:** Equipment and Consumables, User Interface

### gui.shared.gui_items.crew_book.FittingItem.longDescriptionSpecial

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.shared.gui_items.crew_book.FittingItem"
}

**Additional Topics:** Equipment and Consumables, User Interface

### gui.shared.gui_items.crew_book.FittingItem.longUserName

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.shared.gui_items.crew_book.FittingItem"
}

**Additional Topics:** Equipment and Consumables, User Interface

### gui.shared.gui_items.crew_book.FittingItem.mayInstall

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.shared.gui_items.crew_book.FittingItem"
}

**Additional Topics:** Equipment and Consumables, User Interface

### gui.shared.gui_items.crew_book.FittingItem.mayObtainForMoney

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, money)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.shared.gui_items.crew_book.FittingItem"
}

**Additional Topics:** Equipment and Consumables, User Interface

### gui.shared.gui_items.crew_book.FittingItem.mayObtainWithMoneyExchange

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, money, proxy)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.shared.gui_items.crew_book.FittingItem"
}

**Additional Topics:** Equipment and Consumables, User Interface

### gui.shared.gui_items.crew_book.FittingItem.mayPurchase

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, money)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.shared.gui_items.crew_book.FittingItem"
}

**Additional Topics:** Equipment and Consumables, User Interface, Store and Purchases

### gui.shared.gui_items.crew_book.FittingItem.mayPurchaseWithExchange

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, money, exchangeRate)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.shared.gui_items.crew_book.FittingItem"
}

**Additional Topics:** Equipment and Consumables, User Interface, Store and Purchases

### gui.shared.gui_items.crew_book.FittingItem.mayRemove

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, vehicle)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.shared.gui_items.crew_book.FittingItem"
}

**Additional Topics:** Equipment and Consumables, User Interface

### gui.shared.gui_items.crew_book.FittingItem.mayRent

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, money)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.shared.gui_items.crew_book.FittingItem"
}

**Additional Topics:** Equipment and Consumables, User Interface

### gui.shared.gui_items.crew_book.FittingItem.mayRestore

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, money)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.shared.gui_items.crew_book.FittingItem"
}

**Additional Topics:** Equipment and Consumables, User Interface, Store and Purchases

### gui.shared.gui_items.crew_book.FittingItem.mayRestoreWithExchange

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, money, exchangeRate)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.shared.gui_items.crew_book.FittingItem"
}

**Additional Topics:** Equipment and Consumables, User Interface, Store and Purchases

### gui.shared.gui_items.crew_book.FittingItem.minRentPrice

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.shared.gui_items.crew_book.FittingItem"
}

**Additional Topics:** Equipment and Consumables, User Interface

### gui.shared.gui_items.crew_book.FittingItem.name

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.shared.gui_items.crew_book.FittingItem"
}

**Additional Topics:** Equipment and Consumables, User Interface

### gui.shared.gui_items.crew_book.FittingItem.rentInfo

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.shared.gui_items.crew_book.FittingItem"
}

**Additional Topics:** Equipment and Consumables, User Interface

### gui.shared.gui_items.crew_book.FittingItem.rentLeftTime

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.shared.gui_items.crew_book.FittingItem"
}

**Additional Topics:** Equipment and Consumables, User Interface

### gui.shared.gui_items.crew_book.FittingItem.restoreInfo

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.shared.gui_items.crew_book.FittingItem"
}

**Additional Topics:** Equipment and Consumables, User Interface, Store and Purchases

### gui.shared.gui_items.crew_book.FittingItem.sellPrices

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.shared.gui_items.crew_book.FittingItem"
}

**Additional Topics:** Equipment and Consumables, User Interface

### gui.shared.gui_items.crew_book.FittingItem.shortDescription

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.shared.gui_items.crew_book.FittingItem"
}

**Additional Topics:** Equipment and Consumables, User Interface

### gui.shared.gui_items.crew_book.FittingItem.shortDescriptionSpecial

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.shared.gui_items.crew_book.FittingItem"
}

**Additional Topics:** Equipment and Consumables, User Interface

### gui.shared.gui_items.crew_book.FittingItem.shortUserName

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.shared.gui_items.crew_book.FittingItem"
}

**Additional Topics:** Equipment and Consumables, User Interface

### gui.shared.gui_items.crew_book.FittingItem.userName

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.shared.gui_items.crew_book.FittingItem"
}

**Additional Topics:** Equipment and Consumables, User Interface

### gui.shared.gui_items.crew_book.FittingItem.userType

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.shared.gui_items.crew_book.FittingItem"
}

**Additional Topics:** Equipment and Consumables, User Interface

### gui.shared.gui_items.crew_book.GUI_ITEM_TYPE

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

**Additional Topics:** Equipment and Consumables, User Interface

### gui.shared.gui_items.crew_book.ILobbyContext

- Type: class
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "attribute_count": 38, 
  "attribute_names": [
    "addFightButtonConfirmator", 
    "addHeaderNavigationConfirmator", 
    "addPlatoonCreationConfirmator", 
    "clear", 
    "collectUiStats", 
    "deleteFightButtonConfirmator", 
    "deleteHeaderNavigationConfirmator", 
    "deletePlatoonCreationConfirmator", 
    "getArenaUniqueIDByClientID", 
    "getBattlesCount", 
    "getClanAbbrev", 
    "getClientIDByArenaUniqueID", 
    "getCredentials", 
    "getGuiCtx", 
    "getPeripheryName", 
    "getPlayerFullName", 
    "getRegionCode", 
    "getServerSettings", 
    "isAccountComplete", 
    "isAnotherPeriphery", 
    "isFightButtonPressPossible", 
    "isHeaderNavigationPossible", 
    "isPeripheryAvailable", 
    "isPlatoonCreationPossible", 
    "needLogUXEvents", 
    "onAccountBecomePlayer", 
    "onAccountShowGUI", 
    "onServerSettingsChanged", 
    "setAccountComplete", 
    "setCredentials", 
    "setServerSettings", 
    "update", 
    "updateBattlesCount", 
    "updateGuiCtx"
  ], 
  "bases": [
    "__builtin__.object"
  ]
}

**Additional Topics:** Equipment and Consumables, User Interface, Localization and Text

### gui.shared.gui_items.crew_book.ILobbyContext.addFightButtonConfirmator

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, confirmator)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.shared.gui_items.crew_book.ILobbyContext"
}

**Additional Topics:** Equipment and Consumables, User Interface, Localization and Text

### gui.shared.gui_items.crew_book.ILobbyContext.addHeaderNavigationConfirmator

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, confirmator)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.shared.gui_items.crew_book.ILobbyContext"
}

**Additional Topics:** Equipment and Consumables, User Interface, Localization and Text

### gui.shared.gui_items.crew_book.ILobbyContext.addPlatoonCreationConfirmator

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, confirmator)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.shared.gui_items.crew_book.ILobbyContext"
}

**Additional Topics:** Equipment and Consumables, User Interface, Localization and Text

### gui.shared.gui_items.crew_book.ILobbyContext.clear

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.shared.gui_items.crew_book.ILobbyContext"
}

**Additional Topics:** Equipment and Consumables, User Interface, Localization and Text

### gui.shared.gui_items.crew_book.ILobbyContext.collectUiStats

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.shared.gui_items.crew_book.ILobbyContext"
}

**Additional Topics:** Equipment and Consumables, User Interface, Localization and Text

### gui.shared.gui_items.crew_book.ILobbyContext.deleteFightButtonConfirmator

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, confirmator)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.shared.gui_items.crew_book.ILobbyContext"
}

**Additional Topics:** Equipment and Consumables, User Interface, Localization and Text

### gui.shared.gui_items.crew_book.ILobbyContext.deleteHeaderNavigationConfirmator

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, confirmator)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.shared.gui_items.crew_book.ILobbyContext"
}

**Additional Topics:** Equipment and Consumables, User Interface, Localization and Text

### gui.shared.gui_items.crew_book.ILobbyContext.deletePlatoonCreationConfirmator

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, confirmator)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.shared.gui_items.crew_book.ILobbyContext"
}

**Additional Topics:** Equipment and Consumables, User Interface, Localization and Text

### gui.shared.gui_items.crew_book.ILobbyContext.getArenaUniqueIDByClientID

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, clientArenaID)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.shared.gui_items.crew_book.ILobbyContext"
}

**Additional Topics:** Battle Logic, Client-Server Communication, Equipment and Consumables, User Interface

### gui.shared.gui_items.crew_book.ILobbyContext.getBattlesCount

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.shared.gui_items.crew_book.ILobbyContext"
}

**Additional Topics:** Battle Logic, Equipment and Consumables, User Interface, Localization and Text

### gui.shared.gui_items.crew_book.ILobbyContext.getClanAbbrev

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, clanInfo)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.shared.gui_items.crew_book.ILobbyContext"
}

**Additional Topics:** Clans and Team Play, Equipment and Consumables, User Interface, Localization and Text

### gui.shared.gui_items.crew_book.ILobbyContext.getClientIDByArenaUniqueID

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, arenaUniqueID)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.shared.gui_items.crew_book.ILobbyContext"
}

**Additional Topics:** Battle Logic, Client-Server Communication, Equipment and Consumables, User Interface

### gui.shared.gui_items.crew_book.ILobbyContext.getCredentials

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.shared.gui_items.crew_book.ILobbyContext"
}

**Additional Topics:** Equipment and Consumables, User Interface, Localization and Text

### gui.shared.gui_items.crew_book.ILobbyContext.getGuiCtx

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.shared.gui_items.crew_book.ILobbyContext"
}

**Additional Topics:** Equipment and Consumables, User Interface, Localization and Text

### gui.shared.gui_items.crew_book.ILobbyContext.getPeripheryName

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.shared.gui_items.crew_book.ILobbyContext"
}

**Additional Topics:** Equipment and Consumables, User Interface, Localization and Text

### gui.shared.gui_items.crew_book.ILobbyContext.getPlayerFullName

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.shared.gui_items.crew_book.ILobbyContext"
}

**Additional Topics:** Equipment and Consumables, User Interface, Localization and Text

### gui.shared.gui_items.crew_book.ILobbyContext.getRegionCode

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, dbID)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.shared.gui_items.crew_book.ILobbyContext"
}

**Additional Topics:** Equipment and Consumables, User Interface, Localization and Text

### gui.shared.gui_items.crew_book.ILobbyContext.getServerSettings

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.shared.gui_items.crew_book.ILobbyContext"
}

**Additional Topics:** Client-Server Communication, Equipment and Consumables, User Interface, Localization and Text

### gui.shared.gui_items.crew_book.ILobbyContext.isAccountComplete

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.shared.gui_items.crew_book.ILobbyContext"
}

**Additional Topics:** Equipment and Consumables, User Interface, Localization and Text

### gui.shared.gui_items.crew_book.ILobbyContext.isAnotherPeriphery

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, peripheryID)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.shared.gui_items.crew_book.ILobbyContext"
}

**Additional Topics:** Equipment and Consumables, User Interface, Localization and Text

### gui.shared.gui_items.crew_book.ILobbyContext.isFightButtonPressPossible

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.shared.gui_items.crew_book.ILobbyContext"
}

**Additional Topics:** Equipment and Consumables, User Interface, Localization and Text

### gui.shared.gui_items.crew_book.ILobbyContext.isHeaderNavigationPossible

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.shared.gui_items.crew_book.ILobbyContext"
}

**Additional Topics:** Equipment and Consumables, User Interface, Localization and Text

### gui.shared.gui_items.crew_book.ILobbyContext.isPeripheryAvailable

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.shared.gui_items.crew_book.ILobbyContext"
}

**Additional Topics:** Equipment and Consumables, User Interface, Localization and Text

### gui.shared.gui_items.crew_book.ILobbyContext.isPlatoonCreationPossible

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.shared.gui_items.crew_book.ILobbyContext"
}

**Additional Topics:** Equipment and Consumables, User Interface, Localization and Text

### gui.shared.gui_items.crew_book.ILobbyContext.needLogUXEvents

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.shared.gui_items.crew_book.ILobbyContext"
}

**Additional Topics:** Equipment and Consumables, Events and Handlers, User Interface, Localization and Text

### gui.shared.gui_items.crew_book.ILobbyContext.onAccountBecomePlayer

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.shared.gui_items.crew_book.ILobbyContext"
}

**Additional Topics:** Equipment and Consumables, User Interface, Localization and Text

### gui.shared.gui_items.crew_book.ILobbyContext.onAccountShowGUI

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, ctx)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.shared.gui_items.crew_book.ILobbyContext"
}

**Additional Topics:** Equipment and Consumables, User Interface, Localization and Text

### gui.shared.gui_items.crew_book.ILobbyContext.setAccountComplete

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, isComplete)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.shared.gui_items.crew_book.ILobbyContext"
}

**Additional Topics:** Equipment and Consumables, User Interface, Localization and Text

### gui.shared.gui_items.crew_book.ILobbyContext.setCredentials

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, login, token)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.shared.gui_items.crew_book.ILobbyContext"
}

**Additional Topics:** Equipment and Consumables, User Interface, Localization and Text

### gui.shared.gui_items.crew_book.ILobbyContext.setServerSettings

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, serverSettings)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.shared.gui_items.crew_book.ILobbyContext"
}

**Additional Topics:** Client-Server Communication, Equipment and Consumables, User Interface, Localization and Text

### gui.shared.gui_items.crew_book.ILobbyContext.update

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, diff)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.shared.gui_items.crew_book.ILobbyContext"
}

**Additional Topics:** Equipment and Consumables, User Interface, Localization and Text

### gui.shared.gui_items.crew_book.ILobbyContext.updateBattlesCount

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, battlesCount, epicBattlesCount)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.shared.gui_items.crew_book.ILobbyContext"
}

**Additional Topics:** Battle Logic, Equipment and Consumables, User Interface, Localization and Text

### gui.shared.gui_items.crew_book.ILobbyContext.updateGuiCtx

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, ctx)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.shared.gui_items.crew_book.ILobbyContext"
}

**Additional Topics:** Equipment and Consumables, User Interface, Localization and Text

### gui.shared.gui_items.crew_book.R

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

**Additional Topics:** XML and Game Configuration, Equipment and Consumables, User Interface, Resources and Configuration

### gui.shared.gui_items.crew_book.cmp

- Type: function
- Evidence Levels: CONFIRMED

**Documentation:**

cmp(x, y) -> integer

Return negative if x<y, zero if x==y, positive if x>y.

**Attributes and Metadata (JSON):**

{
  "callable": true
}

**Additional Topics:** Equipment and Consumables, User Interface

### gui.shared.gui_items.crew_book.orderCmp

- Type: function
- Evidence Levels: CONFIRMED
- Signature: (item1, item2)

**Attributes and Metadata (JSON):**

{
  "callable": true
}

**Additional Topics:** Equipment and Consumables, User Interface

### gui.shared.gui_items.crew_book.orderKey

- Type: function
- Evidence Levels: CONFIRMED
- Signature: (item)

**Attributes and Metadata (JSON):**

{
  "callable": true
}

**Additional Topics:** Equipment and Consumables, User Interface

### gui.shared.gui_items.crew_book.parseIntCompactDescr

- Type: function
- Evidence Levels: CONFIRMED
- Signature: (compactDescr)

**Attributes and Metadata (JSON):**

{
  "callable": true
}

**Additional Topics:** Equipment and Consumables, User Interface

### gui.shared.gui_items.crew_book.replaceHyphenToUnderscore

- Type: function
- Evidence Levels: CONFIRMED
- Signature: (text)

**Attributes and Metadata (JSON):**

{
  "callable": true
}

**Additional Topics:** Equipment and Consumables, User Interface

### gui.shared.gui_items.crew_book.sortItems

- Type: function
- Evidence Levels: CONFIRMED
- Signature: (items)

**Attributes and Metadata (JSON):**

{
  "callable": true
}

**Additional Topics:** Equipment and Consumables, User Interface

### gui.shared.gui_items.crew_book.stripExpAmountTags

- Type: function
- Evidence Levels: CONFIRMED
- Signature: (descr)

**Attributes and Metadata (JSON):**

{
  "callable": true
}

**Additional Topics:** Equipment and Consumables, User Interface

## Relationships

- gui.shared.gui_items.crew_book.FittingItem - **INHERITS** -> gui.shared.gui_items.gui_item.GUIItem (Runtime class __bases__)
- gui.shared.gui_items.crew_book.FittingItem - **DECLARES_PROPERTY** -> gui.shared.gui_items.crew_book.FittingItem.iconSmall (Runtime property descriptor)
- gui.shared.gui_items.crew_book.FittingItem - **DECLARES_METHOD** -> gui.shared.gui_items.crew_book.FittingItem.getTarget (Runtime class dictionary)
- gui.shared.gui_items.crew_book.FittingItem - **DECLARES_METHOD** -> gui.shared.gui_items.crew_book.FittingItem.getShopIcon (Runtime class dictionary)
- gui.shared.gui_items.crew_book.FittingItem - **DECLARES_METHOD** -> gui.shared.gui_items.crew_book.FittingItem.mayInstall (Runtime class dictionary)
- gui.shared.gui_items.crew_book.FittingItem - **DECLARES_PROPERTY** -> gui.shared.gui_items.crew_book.FittingItem.isRentPromotion (Runtime property descriptor)
- gui.shared.gui_items.crew_book.FittingItem - **DECLARES_METHOD** -> gui.shared.gui_items.crew_book.FittingItem.getBonusIcon (Runtime class dictionary)
- gui.shared.gui_items.crew_book.FittingItem - **DECLARES_PROPERTY** -> gui.shared.gui_items.crew_book.FittingItem.longDescriptionSpecial (Runtime property descriptor)
- gui.shared.gui_items.crew_book.FittingItem - **DECLARES_METHOD** -> gui.shared.gui_items.crew_book.FittingItem.getExtraIconInfo (Runtime class dictionary)
- gui.shared.gui_items.crew_book.FittingItem - **DECLARES_METHOD** -> gui.shared.gui_items.crew_book.FittingItem.mayRestoreWithExchange (Runtime class dictionary)
- gui.shared.gui_items.crew_book.FittingItem - **DECLARES_METHOD** -> gui.shared.gui_items.crew_book.FittingItem.mayRestore (Runtime class dictionary)
- gui.shared.gui_items.crew_book.FittingItem - **DECLARES_METHOD** -> gui.shared.gui_items.crew_book.FittingItem.getBigOverlayType (Runtime class dictionary)
- gui.shared.gui_items.crew_book.FittingItem - **DECLARES_METHOD** -> gui.shared.gui_items.crew_book.FittingItem.isInSetup (Runtime class dictionary)
- gui.shared.gui_items.crew_book.FittingItem - **DECLARES_METHOD** -> gui.shared.gui_items.crew_book.FittingItem.getGUIEmblemID (Runtime class dictionary)
- gui.shared.gui_items.crew_book.FittingItem - **DECLARES_PROPERTY** -> gui.shared.gui_items.crew_book.FittingItem.isRented (Runtime property descriptor)
- gui.shared.gui_items.crew_book.FittingItem - **DECLARES_PROPERTY** -> gui.shared.gui_items.crew_book.FittingItem.inventoryCount (Runtime property descriptor)
- gui.shared.gui_items.crew_book.FittingItem - **DECLARES_PROPERTY** -> gui.shared.gui_items.crew_book.FittingItem.shortDescriptionSpecial (Runtime property descriptor)
- gui.shared.gui_items.crew_book.FittingItem - **DECLARES_METHOD** -> gui.shared.gui_items.crew_book.FittingItem._mayPurchase (Runtime class dictionary)
- gui.shared.gui_items.crew_book.FittingItem - **DECLARES_PROPERTY** -> gui.shared.gui_items.crew_book.FittingItem.isHidden (Runtime property descriptor)
- gui.shared.gui_items.crew_book.FittingItem - **DECLARES_METHOD** -> gui.shared.gui_items.crew_book.FittingItem.getShortInfo (Runtime class dictionary)
- gui.shared.gui_items.crew_book.FittingItem - **DECLARES_PROPERTY** -> gui.shared.gui_items.crew_book.FittingItem.sellPrices (Runtime property descriptor)
- gui.shared.gui_items.crew_book.FittingItem - **DECLARES_METHOD** -> gui.shared.gui_items.crew_book.FittingItem.getSellPrice (Runtime class dictionary)
- gui.shared.gui_items.crew_book.FittingItem - **DECLARES_PROPERTY** -> gui.shared.gui_items.crew_book.FittingItem.isInitiallyUnlocked (Runtime property descriptor)
- gui.shared.gui_items.crew_book.FittingItem - **DECLARES_METHOD** -> gui.shared.gui_items.crew_book.FittingItem.isRestorePossible (Runtime class dictionary)
- gui.shared.gui_items.crew_book.FittingItem - **DECLARES_METHOD** -> gui.shared.gui_items.crew_book.FittingItem.isInOtherLayout (Runtime class dictionary)
- gui.shared.gui_items.crew_book.FittingItem - **DECLARES_METHOD** -> gui.shared.gui_items.crew_book.FittingItem.mayPurchase (Runtime class dictionary)
- gui.shared.gui_items.crew_book.FittingItem - **DECLARES_METHOD** -> gui.shared.gui_items.crew_book.FittingItem._getShortInfoKey (Runtime class dictionary)
- gui.shared.gui_items.crew_book.FittingItem - **DECLARES_METHOD** -> gui.shared.gui_items.crew_book.FittingItem._getShortInfo (Runtime class dictionary)
- gui.shared.gui_items.crew_book.FittingItem - **DECLARES_PROPERTY** -> gui.shared.gui_items.crew_book.FittingItem.isForSale (Runtime property descriptor)
- gui.shared.gui_items.crew_book.FittingItem - **DECLARES_METHOD** -> gui.shared.gui_items.crew_book.FittingItem._isEnoughMoney (Runtime class dictionary)
- gui.shared.gui_items.crew_book.FittingItem - **DECLARES_METHOD** -> gui.shared.gui_items.crew_book.FittingItem.mayRemove (Runtime class dictionary)
- gui.shared.gui_items.crew_book.FittingItem - **DECLARES_PROPERTY** -> gui.shared.gui_items.crew_book.FittingItem.isPremiumIGR (Runtime property descriptor)
- gui.shared.gui_items.crew_book.FittingItem - **DECLARES_PROPERTY** -> gui.shared.gui_items.crew_book.FittingItem.name (Runtime property descriptor)
- gui.shared.gui_items.crew_book.FittingItem - **DECLARES_METHOD** -> gui.shared.gui_items.crew_book.FittingItem.getParams (Runtime class dictionary)
- gui.shared.gui_items.crew_book.FittingItem - **DECLARES_PROPERTY** -> gui.shared.gui_items.crew_book.FittingItem.level (Runtime property descriptor)
- gui.shared.gui_items.crew_book.FittingItem - **DECLARES_PROPERTY** -> gui.shared.gui_items.crew_book.FittingItem.fullDescription (Runtime property descriptor)
- gui.shared.gui_items.crew_book.FittingItem - **DECLARES_METHOD** -> gui.shared.gui_items.crew_book.FittingItem.mayObtainWithMoneyExchange (Runtime class dictionary)
- gui.shared.gui_items.crew_book.FittingItem - **DECLARES_PROPERTY** -> gui.shared.gui_items.crew_book.FittingItem.isUnlocked (Runtime property descriptor)
- gui.shared.gui_items.crew_book.FittingItem - **DECLARES_PROPERTY** -> gui.shared.gui_items.crew_book.FittingItem.descriptor (Runtime property descriptor)
- gui.shared.gui_items.crew_book.FittingItem - **DECLARES_PROPERTY** -> gui.shared.gui_items.crew_book.FittingItem.restoreInfo (Runtime property descriptor)
- gui.shared.gui_items.crew_book.FittingItem - **DECLARES_METHOD** -> gui.shared.gui_items.crew_book.FittingItem.getConflictedEquipments (Runtime class dictionary)
- gui.shared.gui_items.crew_book.FittingItem - **DECLARES_METHOD** -> gui.shared.gui_items.crew_book.FittingItem.getRentPackage (Runtime class dictionary)
- gui.shared.gui_items.crew_book.FittingItem - **DECLARES_PROPERTY** -> gui.shared.gui_items.crew_book.FittingItem.icon (Runtime property descriptor)
- gui.shared.gui_items.crew_book.FittingItem - **DECLARES_METHOD** -> gui.shared.gui_items.crew_book.FittingItem.isPreviewAllowed (Runtime class dictionary)
- gui.shared.gui_items.crew_book.FittingItem - **DECLARES_METHOD** -> gui.shared.gui_items.crew_book.FittingItem.getOverlayType (Runtime class dictionary)
- gui.shared.gui_items.crew_book.FittingItem - **DECLARES_PROPERTY** -> gui.shared.gui_items.crew_book.FittingItem.isPremium (Runtime property descriptor)
- gui.shared.gui_items.crew_book.FittingItem - **DECLARES_PROPERTY** -> gui.shared.gui_items.crew_book.FittingItem.userType (Runtime property descriptor)
- gui.shared.gui_items.crew_book.FittingItem - **DECLARES_PROPERTY** -> gui.shared.gui_items.crew_book.FittingItem.rentInfo (Runtime property descriptor)
- gui.shared.gui_items.crew_book.FittingItem - **DECLARES_PROPERTY** -> gui.shared.gui_items.crew_book.FittingItem.shortUserName (Runtime property descriptor)
- gui.shared.gui_items.crew_book.FittingItem - **DECLARES_PROPERTY** -> gui.shared.gui_items.crew_book.FittingItem.shortDescription (Runtime property descriptor)
- gui.shared.gui_items.crew_book.FittingItem - **DECLARES_PROPERTY** -> gui.shared.gui_items.crew_book.FittingItem.isBoughtForAltPrice (Runtime property descriptor)
- gui.shared.gui_items.crew_book.FittingItem - **DECLARES_METHOD** -> gui.shared.gui_items.crew_book.FittingItem.getHighlightType (Runtime class dictionary)
- gui.shared.gui_items.crew_book.FittingItem - **DECLARES_METHOD** -> gui.shared.gui_items.crew_book.FittingItem.isRestoreAvailable (Runtime class dictionary)
- gui.shared.gui_items.crew_book.FittingItem - **DECLARES_PROPERTY** -> gui.shared.gui_items.crew_book.FittingItem.fullyConfigured (Runtime property descriptor)
- gui.shared.gui_items.crew_book.FittingItem - **DECLARES_PROPERTY** -> gui.shared.gui_items.crew_book.FittingItem.isRemovable (Runtime property descriptor)
- gui.shared.gui_items.crew_book.FittingItem - **DECLARES_METHOD** -> gui.shared.gui_items.crew_book.FittingItem.getInstalledVehicles (Runtime class dictionary)
- gui.shared.gui_items.crew_book.FittingItem - **DECLARES_PROPERTY** -> gui.shared.gui_items.crew_book.FittingItem.longUserName (Runtime property descriptor)
- gui.shared.gui_items.crew_book.FittingItem - **DECLARES_PROPERTY** -> gui.shared.gui_items.crew_book.FittingItem.isSecret (Runtime property descriptor)
- gui.shared.gui_items.crew_book.FittingItem - **DECLARES_PROPERTY** -> gui.shared.gui_items.crew_book.FittingItem.minRentPrice (Runtime property descriptor)
- gui.shared.gui_items.crew_book.FittingItem - **DECLARES_METHOD** -> gui.shared.gui_items.crew_book.FittingItem.TARGETS (Runtime class dictionary)
- gui.shared.gui_items.crew_book.FittingItem - **DECLARES_PROPERTY** -> gui.shared.gui_items.crew_book.FittingItem.isInInventory (Runtime property descriptor)
- gui.shared.gui_items.crew_book.FittingItem - **DECLARES_METHOD** -> gui.shared.gui_items.crew_book.FittingItem.mayObtainForMoney (Runtime class dictionary)
- gui.shared.gui_items.crew_book.FittingItem - **DECLARES_METHOD** -> gui.shared.gui_items.crew_book.FittingItem.getBigHighlightType (Runtime class dictionary)
- gui.shared.gui_items.crew_book.FittingItem - **DECLARES_PROPERTY** -> gui.shared.gui_items.crew_book.FittingItem.isRentable (Runtime property descriptor)
- gui.shared.gui_items.crew_book.FittingItem - **DECLARES_METHOD** -> gui.shared.gui_items.crew_book.FittingItem.getBuyPrice (Runtime class dictionary)
- gui.shared.gui_items.crew_book.FittingItem - **DECLARES_PROPERTY** -> gui.shared.gui_items.crew_book.FittingItem.isCollectible (Runtime property descriptor)
- gui.shared.gui_items.crew_book.FittingItem - **DECLARES_PROPERTY** -> gui.shared.gui_items.crew_book.FittingItem.userName (Runtime property descriptor)
- gui.shared.gui_items.crew_book.FittingItem - **DECLARES_METHOD** -> gui.shared.gui_items.crew_book.FittingItem._getDescriptor (Runtime class dictionary)
- gui.shared.gui_items.crew_book.FittingItem - **DECLARES_PROPERTY** -> gui.shared.gui_items.crew_book.FittingItem.rentLeftTime (Runtime property descriptor)
- gui.shared.gui_items.crew_book.FittingItem - **DECLARES_METHOD** -> gui.shared.gui_items.crew_book.FittingItem._sortByType (Runtime class dictionary)
- gui.shared.gui_items.crew_book.FittingItem - **DECLARES_METHOD** -> gui.shared.gui_items.crew_book.FittingItem._compare (Runtime class dictionary)
- gui.shared.gui_items.crew_book.FittingItem - **DECLARES_METHOD** -> gui.shared.gui_items.crew_book.FittingItem._getAltPrice (Runtime class dictionary)
- gui.shared.gui_items.crew_book.FittingItem - **DECLARES_METHOD** -> gui.shared.gui_items.crew_book.FittingItem.getMechanics (Runtime class dictionary)
- gui.shared.gui_items.crew_book.FittingItem - **DECLARES_METHOD** -> gui.shared.gui_items.crew_book.FittingItem.mayRent (Runtime class dictionary)
- gui.shared.gui_items.crew_book.FittingItem - **DECLARES_METHOD** -> gui.shared.gui_items.crew_book.FittingItem.isInstalled (Runtime class dictionary)
- gui.shared.gui_items.crew_book.FittingItem - **DECLARES_PROPERTY** -> gui.shared.gui_items.crew_book.FittingItem.buyPrices (Runtime property descriptor)
- gui.shared.gui_items.crew_book.FittingItem - **DECLARES_METHOD** -> gui.shared.gui_items.crew_book.FittingItem.mayPurchaseWithExchange (Runtime class dictionary)
- gui.shared.gui_items.crew_book.GUI_ITEM_TYPE - **INHERITS** -> shared_utils.CONST_CONTAINER (Runtime class __bases__)
- gui.shared.gui_items.crew_book - **IMPORTS** -> nations (Runtime module namespace reference)
- gui.shared.gui_items.crew_book - **IMPORTS** -> helpers.dependency (Runtime module namespace reference)
- gui.shared.gui_items.crew_book - **IMPORTS** -> gui.impl.backport (Runtime module namespace reference)
- gui.shared.gui_items.crew_book.CrewBook - **INHERITS** -> gui.shared.gui_items.fitting_item.FittingItem (Runtime class __bases__)
- gui.shared.gui_items.crew_book.CrewBook - **DECLARES_METHOD** -> gui.shared.gui_items.crew_book.CrewBook.formattedShortDescription (Runtime class dictionary)
- gui.shared.gui_items.crew_book.CrewBook - **DECLARES_METHOD** -> gui.shared.gui_items.crew_book.CrewBook.getID (Runtime class dictionary)
- gui.shared.gui_items.crew_book.CrewBook - **DECLARES_METHOD** -> gui.shared.gui_items.crew_book.CrewBook.getShopIcon (Runtime class dictionary)
- gui.shared.gui_items.crew_book.CrewBook - **DECLARES_METHOD** -> gui.shared.gui_items.crew_book.CrewBook._bookData (Runtime class dictionary)
- gui.shared.gui_items.crew_book.CrewBook - **DECLARES_METHOD** -> gui.shared.gui_items.crew_book.CrewBook.getNation (Runtime class dictionary)
- gui.shared.gui_items.crew_book.CrewBook - **DECLARES_PROPERTY** -> gui.shared.gui_items.crew_book.CrewBook.shortDescription (Runtime property descriptor)
- gui.shared.gui_items.crew_book.CrewBook - **DECLARES_METHOD** -> gui.shared.gui_items.crew_book.CrewBook.getBookType (Runtime class dictionary)
- gui.shared.gui_items.crew_book.CrewBook - **DECLARES_METHOD** -> gui.shared.gui_items.crew_book.CrewBook.getName (Runtime class dictionary)
- gui.shared.gui_items.crew_book.CrewBook - **DECLARES_METHOD** -> gui.shared.gui_items.crew_book.CrewBook.getGUIEmblemID (Runtime class dictionary)
- gui.shared.gui_items.crew_book.CrewBook - **DECLARES_METHOD** -> gui.shared.gui_items.crew_book.CrewBook.isPersonal (Runtime class dictionary)
- gui.shared.gui_items.crew_book.CrewBook - **DECLARES_METHOD** -> gui.shared.gui_items.crew_book.CrewBook._crewBooksConfig (Runtime class dictionary)
- gui.shared.gui_items.crew_book.CrewBook - **DECLARES_PROPERTY** -> gui.shared.gui_items.crew_book.CrewBook.inventoryCount (Runtime property descriptor)
- gui.shared.gui_items.crew_book.CrewBook - **DECLARES_METHOD** -> gui.shared.gui_items.crew_book.CrewBook.getBookTypeOrder (Runtime class dictionary)
- gui.shared.gui_items.crew_book.CrewBook - **DECLARES_METHOD** -> gui.shared.gui_items.crew_book.CrewBook.getFreeCount (Runtime class dictionary)
- gui.shared.gui_items.crew_book.CrewBook - **DECLARES_METHOD** -> gui.shared.gui_items.crew_book.CrewBook.getBookSpread (Runtime class dictionary)
- gui.shared.gui_items.crew_book.CrewBook - **DECLARES_PROPERTY** -> gui.shared.gui_items.crew_book.CrewBook.isForPurchase (Runtime property descriptor)
- gui.shared.gui_items.crew_book.CrewBook - **DECLARES_METHOD** -> gui.shared.gui_items.crew_book.CrewBook.inAccount (Runtime class dictionary)
- gui.shared.gui_items.crew_book.CrewBook - **DECLARES_METHOD** -> gui.shared.gui_items.crew_book.CrewBook._crewBookTypesConfig (Runtime class dictionary)
- gui.shared.gui_items.crew_book.CrewBook - **DECLARES_METHOD** -> gui.shared.gui_items.crew_book.CrewBook.getBonusIconName (Runtime class dictionary)
- gui.shared.gui_items.crew_book.CrewBook - **DECLARES_METHOD** -> gui.shared.gui_items.crew_book.CrewBook.getNationID (Runtime class dictionary)
- gui.shared.gui_items.crew_book.CrewBook - **DECLARES_METHOD** -> gui.shared.gui_items.crew_book.CrewBook._getShortInfo (Runtime class dictionary)
- gui.shared.gui_items.crew_book.CrewBook - **DECLARES_PROPERTY** -> gui.shared.gui_items.crew_book.CrewBook.isForSale (Runtime property descriptor)
- gui.shared.gui_items.crew_book.CrewBook - **DECLARES_PROPERTY** -> gui.shared.gui_items.crew_book.CrewBook.icon (Runtime property descriptor)
- gui.shared.gui_items.crew_book.CrewBook - **DECLARES_PROPERTY** -> gui.shared.gui_items.crew_book.CrewBook.userName (Runtime property descriptor)
- gui.shared.gui_items.crew_book.CrewBook - **DECLARES_METHOD** -> gui.shared.gui_items.crew_book.CrewBook.isCommon (Runtime class dictionary)
- gui.shared.gui_items.crew_book.CrewBook - **DECLARES_METHOD** -> gui.shared.gui_items.crew_book.CrewBook._getDescriptor (Runtime class dictionary)
- gui.shared.gui_items.crew_book.CrewBook - **DECLARES_PROPERTY** -> gui.shared.gui_items.crew_book.CrewBook.level (Runtime property descriptor)
- gui.shared.gui_items.crew_book.CrewBook - **DECLARES_METHOD** -> gui.shared.gui_items.crew_book.CrewBook._getShortInfoKey (Runtime class dictionary)
- gui.shared.gui_items.crew_book.CrewBook - **DECLARES_METHOD** -> gui.shared.gui_items.crew_book.CrewBook.getXP (Runtime class dictionary)
- gui.shared.gui_items.crew_book.CrewBook - **DECLARES_PROPERTY** -> gui.shared.gui_items.crew_book.CrewBook.fullDescription (Runtime property descriptor)
- gui.shared.gui_items.crew_book.CrewBook - **DECLARES_METHOD** -> gui.shared.gui_items.crew_book.CrewBook.hasNoNation (Runtime class dictionary)
- gui.shared.gui_items.crew_book - **IMPORTS** -> items.tankmen (Runtime module namespace reference)
- gui.shared.gui_items.crew_book.ILobbyContext - **INHERITS** -> __builtin__.object (Runtime class __bases__)
- gui.shared.gui_items.crew_book.ILobbyContext - **DECLARES_METHOD** -> gui.shared.gui_items.crew_book.ILobbyContext.getCredentials (Runtime class dictionary)
- gui.shared.gui_items.crew_book.ILobbyContext - **DECLARES_METHOD** -> gui.shared.gui_items.crew_book.ILobbyContext.updateGuiCtx (Runtime class dictionary)
- gui.shared.gui_items.crew_book.ILobbyContext - **DECLARES_METHOD** -> gui.shared.gui_items.crew_book.ILobbyContext.getPlayerFullName (Runtime class dictionary)
- gui.shared.gui_items.crew_book.ILobbyContext - **DECLARES_METHOD** -> gui.shared.gui_items.crew_book.ILobbyContext.addHeaderNavigationConfirmator (Runtime class dictionary)
- gui.shared.gui_items.crew_book.ILobbyContext - **DECLARES_METHOD** -> gui.shared.gui_items.crew_book.ILobbyContext.getRegionCode (Runtime class dictionary)
- gui.shared.gui_items.crew_book.ILobbyContext - **DECLARES_METHOD** -> gui.shared.gui_items.crew_book.ILobbyContext.getServerSettings (Runtime class dictionary)
- gui.shared.gui_items.crew_book.ILobbyContext - **DECLARES_PROPERTY** -> gui.shared.gui_items.crew_book.ILobbyContext.needLogUXEvents (Runtime property descriptor)
- gui.shared.gui_items.crew_book.ILobbyContext - **DECLARES_METHOD** -> gui.shared.gui_items.crew_book.ILobbyContext.getClientIDByArenaUniqueID (Runtime class dictionary)
- gui.shared.gui_items.crew_book.ILobbyContext - **DECLARES_METHOD** -> gui.shared.gui_items.crew_book.ILobbyContext.addPlatoonCreationConfirmator (Runtime class dictionary)
- gui.shared.gui_items.crew_book.ILobbyContext - **DECLARES_METHOD** -> gui.shared.gui_items.crew_book.ILobbyContext.onAccountBecomePlayer (Runtime class dictionary)
- gui.shared.gui_items.crew_book.ILobbyContext - **DECLARES_METHOD** -> gui.shared.gui_items.crew_book.ILobbyContext.deletePlatoonCreationConfirmator (Runtime class dictionary)
- gui.shared.gui_items.crew_book.ILobbyContext - **DECLARES_METHOD** -> gui.shared.gui_items.crew_book.ILobbyContext.deleteFightButtonConfirmator (Runtime class dictionary)
- gui.shared.gui_items.crew_book.ILobbyContext - **DECLARES_METHOD** -> gui.shared.gui_items.crew_book.ILobbyContext.isPeripheryAvailable (Runtime class dictionary)
- gui.shared.gui_items.crew_book.ILobbyContext - **DECLARES_METHOD** -> gui.shared.gui_items.crew_book.ILobbyContext.isAnotherPeriphery (Runtime class dictionary)
- gui.shared.gui_items.crew_book.ILobbyContext - **DECLARES_METHOD** -> gui.shared.gui_items.crew_book.ILobbyContext.onAccountShowGUI (Runtime class dictionary)
- gui.shared.gui_items.crew_book.ILobbyContext - **DECLARES_METHOD** -> gui.shared.gui_items.crew_book.ILobbyContext.isAccountComplete (Runtime class dictionary)
- gui.shared.gui_items.crew_book.ILobbyContext - **DECLARES_METHOD** -> gui.shared.gui_items.crew_book.ILobbyContext.addFightButtonConfirmator (Runtime class dictionary)
- gui.shared.gui_items.crew_book.ILobbyContext - **DECLARES_METHOD** -> gui.shared.gui_items.crew_book.ILobbyContext.getPeripheryName (Runtime class dictionary)
- gui.shared.gui_items.crew_book.ILobbyContext - **DECLARES_METHOD** -> gui.shared.gui_items.crew_book.ILobbyContext.setCredentials (Runtime class dictionary)
- gui.shared.gui_items.crew_book.ILobbyContext - **DECLARES_METHOD** -> gui.shared.gui_items.crew_book.ILobbyContext.isPlatoonCreationPossible (Runtime class dictionary)
- gui.shared.gui_items.crew_book.ILobbyContext - **DECLARES_METHOD** -> gui.shared.gui_items.crew_book.ILobbyContext.update (Runtime class dictionary)
- gui.shared.gui_items.crew_book.ILobbyContext - **DECLARES_METHOD** -> gui.shared.gui_items.crew_book.ILobbyContext.getClanAbbrev (Runtime class dictionary)
- gui.shared.gui_items.crew_book.ILobbyContext - **DECLARES_METHOD** -> gui.shared.gui_items.crew_book.ILobbyContext.isHeaderNavigationPossible (Runtime class dictionary)
- gui.shared.gui_items.crew_book.ILobbyContext - **DECLARES_METHOD** -> gui.shared.gui_items.crew_book.ILobbyContext.setServerSettings (Runtime class dictionary)
- gui.shared.gui_items.crew_book.ILobbyContext - **DECLARES_METHOD** -> gui.shared.gui_items.crew_book.ILobbyContext.setAccountComplete (Runtime class dictionary)
- gui.shared.gui_items.crew_book.ILobbyContext - **DECLARES_METHOD** -> gui.shared.gui_items.crew_book.ILobbyContext.updateBattlesCount (Runtime class dictionary)
- gui.shared.gui_items.crew_book.ILobbyContext - **DECLARES_METHOD** -> gui.shared.gui_items.crew_book.ILobbyContext.getBattlesCount (Runtime class dictionary)
- gui.shared.gui_items.crew_book.ILobbyContext - **DECLARES_METHOD** -> gui.shared.gui_items.crew_book.ILobbyContext.getArenaUniqueIDByClientID (Runtime class dictionary)
- gui.shared.gui_items.crew_book.ILobbyContext - **DECLARES_METHOD** -> gui.shared.gui_items.crew_book.ILobbyContext.clear (Runtime class dictionary)
- gui.shared.gui_items.crew_book.ILobbyContext - **DECLARES_METHOD** -> gui.shared.gui_items.crew_book.ILobbyContext.getGuiCtx (Runtime class dictionary)
- gui.shared.gui_items.crew_book.ILobbyContext - **DECLARES_METHOD** -> gui.shared.gui_items.crew_book.ILobbyContext.isFightButtonPressPossible (Runtime class dictionary)
- gui.shared.gui_items.crew_book.ILobbyContext - **DECLARES_PROPERTY** -> gui.shared.gui_items.crew_book.ILobbyContext.collectUiStats (Runtime property descriptor)
- gui.shared.gui_items.crew_book.ILobbyContext - **DECLARES_METHOD** -> gui.shared.gui_items.crew_book.ILobbyContext.deleteHeaderNavigationConfirmator (Runtime class dictionary)