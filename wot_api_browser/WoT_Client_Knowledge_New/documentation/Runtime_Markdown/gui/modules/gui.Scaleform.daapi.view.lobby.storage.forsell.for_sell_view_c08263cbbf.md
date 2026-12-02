# gui.Scaleform.daapi.view.lobby.storage.forsell.for_sell_view

- **Source:** REPL
- **Source Status:** CONFIRMED
- **Topic:** User Interface
- **Identifier:** REPL://module/gui.Scaleform.daapi.view.lobby.storage.forsell.for_sell_view
- **Objects:** 175
- **Updated:** 2026-12-02 11:01:59

## Objects

### gui.Scaleform.daapi.view.lobby.storage.forsell.for_sell_view

- Type: module
- Evidence Levels: CONFIRMED

**Representation:**

scripts/client/gui/Scaleform/daapi/view/lobby/storage/forsell/for_sell_view.pyc

**Attributes and Metadata (JSON):**

{
  "attribute_count": 38, 
  "attribute_names": [
    "CONTEXT_MENU_HANDLER_TYPE", 
    "EVENT_BUS_SCOPE", 
    "FileLocalCache", 
    "GUI_ITEM_TYPE", 
    "ItemSellSpec", 
    "ItemsActionsFactory", 
    "Money", 
    "REQ_CRITERIA", 
    "RES_SHOP", 
    "STORE_CONSTANTS", 
    "StorageCategoryForSellView", 
    "StorageCategoryForSellViewMeta", 
    "StorageDataProvider", 
    "VERSION", 
    "_FOR_SELL_SORT_ORDER", 
    "_SelectableDataProvider", 
    "_StorageForSellCache", 
    "_sortKey", 
    "absolute_import", 
    "createStorageDefVO", 
    "events", 
    "getAccountDatabaseID", 
    "getItemPricesVO", 
    "getShopURL", 
    "getStorageItemDescr", 
    "getStorageItemIcon", 
    "getStorageItemName", 
    "getStorageShellsData", 
    "nations", 
    "parseIntCompactDescr", 
    "showSellDialog", 
    "showShop"
  ]
}

### gui.Scaleform.daapi.view.lobby.storage.forsell.for_sell_view.CONTEXT_MENU_HANDLER_TYPE

- Type: class
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "attribute_count": 64, 
  "attribute_names": [
    "BASE_CLAN", 
    "BASE_USER", 
    "BATTLE_RESULTS_USER", 
    "BATTLE_ROYALE_VEHICLE", 
    "BLUEPRINT_VEHICLE", 
    "BR_BATTLE_RESULT_CONTEXT_MENU", 
    "CHANNEL_LIST", 
    "COMP_LEADERBOARD_USER", 
    "CONTACTS_GROUP", 
    "CREW_MEMBER", 
    "CREW_TANKMAN", 
    "CUSTOMIZATION_ITEM", 
    "CUSTOM_USER", 
    "FORT_BUILDING", 
    "PLAYER_CONTACTS", 
    "POST_PROGRESSION_VEHICLE", 
    "PREBATTLE_USER", 
    "PROFILE_VEHICLE", 
    "QT_CREW_MEMBER", 
    "RESEARCH_ITEM", 
    "RESEARCH_VEHICLE", 
    "SHOP", 
    "STORAGE_BLUEPRINTS_ITEM", 
    "STORAGE_BONS_ITEM", 
    "STORAGE_CREW_BOOKS_ITEM", 
    "STORAGE_CREW_BOOKS_NO_SALE_ITEM", 
    "STORAGE_CUSTOMZIZATION_ITEM", 
    "STORAGE_DEMOUNT_KIT_ITEM", 
    "STORAGE_EQUIPMENT_ITEM", 
    "STORAGE_FOR_SELL_ITEM", 
    "STORAGE_MENTORING_LICENSE_ITEM", 
    "STORAGE_MODULES_SHELLS_ITEM", 
    "STORAGE_OPTIONAL_DEVICE_ITEM", 
    "STORAGE_OPTIONAL_MODERNIZED_DEVICE_ITEM", 
    "STORAGE_RECERTIFICATION_FORM_ITEM", 
    "STORAGE_VEHICLES_REGULAR_ITEM", 
    "STORAGE_VEHICLES_RENTED_ITEM", 
    "STORAGE_VEHICLES_RESTORE_ITEM", 
    "STORE_VEHICLE", 
    "STRONGHOLD_USER", 
    "TANK_SETUP_BATTLE_ABILITY_ITEM", 
    "TANK_SETUP_BATTLE_ABILITY_SLOT", 
    "TANK_SETUP_BATTLE_BOOSTER_ITEM", 
    "TANK_SETUP_BATTLE_BOOSTER_SLOT", 
    "TANK_SETUP_CONSUMABLE_ITEM", 
    "TANK_SETUP_CONSUMABLE_SLOT", 
    "TANK_SETUP_HANGAR_BATTLE_ABILITY_SLOT", 
    "TANK_SETUP_HANGAR_BATTLE_BOOSTER_SLOT", 
    "TANK_SETUP_HANGAR_CONSUMABLE_SLOT", 
    "TANK_SETUP_HANGAR_OPTIONAL_DEVICE_SLOT", 
    "TANK_SETUP_HANGAR_SHELL_SLOT", 
    "TANK_SETUP_MODULE_ITEM", 
    "TANK_SETUP_OPTIONAL_DEVICE_ITEM", 
    "TANK_SETUP_OPTIONAL_DEVICE_SLOT", 
    "TANK_SETUP_SHELL_ITEM", 
    "TANK_SETUP_SHELL_SLOT", 
    "TECHNICAL_MAINTENANCE", 
    "UNIT_USER", 
    "VEHICLE", 
    "VEH_COMPARE"
  ], 
  "bases": [
    "__builtin__.object"
  ]
}

### gui.Scaleform.daapi.view.lobby.storage.forsell.for_sell_view.EVENT_BUS_SCOPE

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

### gui.Scaleform.daapi.view.lobby.storage.forsell.for_sell_view.FileLocalCache

- Type: class
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "attribute_count": 15, 
  "attribute_names": [
    "_FileLocalCache__internal", 
    "_buildLocalCachePath", 
    "_getCache", 
    "_io", 
    "_ioEnabled", 
    "_onRead", 
    "_setCache", 
    "clear", 
    "onRead", 
    "read", 
    "write"
  ], 
  "bases": [
    "__builtin__.object"
  ]
}

### gui.Scaleform.daapi.view.lobby.storage.forsell.for_sell_view.FileLocalCache._buildLocalCachePath

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, space, tags)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.lobby.storage.forsell.for_sell_view.FileLocalCache"
}

### gui.Scaleform.daapi.view.lobby.storage.forsell.for_sell_view.FileLocalCache._getCache

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.lobby.storage.forsell.for_sell_view.FileLocalCache"
}

### gui.Scaleform.daapi.view.lobby.storage.forsell.for_sell_view.FileLocalCache._onRead

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, src)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.lobby.storage.forsell.for_sell_view.FileLocalCache"
}

### gui.Scaleform.daapi.view.lobby.storage.forsell.for_sell_view.FileLocalCache._setCache

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, data)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.lobby.storage.forsell.for_sell_view.FileLocalCache"
}

### gui.Scaleform.daapi.view.lobby.storage.forsell.for_sell_view.FileLocalCache.clear

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.lobby.storage.forsell.for_sell_view.FileLocalCache"
}

### gui.Scaleform.daapi.view.lobby.storage.forsell.for_sell_view.FileLocalCache.read

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.lobby.storage.forsell.for_sell_view.FileLocalCache"
}

### gui.Scaleform.daapi.view.lobby.storage.forsell.for_sell_view.FileLocalCache.write

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.lobby.storage.forsell.for_sell_view.FileLocalCache"
}

### gui.Scaleform.daapi.view.lobby.storage.forsell.for_sell_view.GUI_ITEM_TYPE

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

### gui.Scaleform.daapi.view.lobby.storage.forsell.for_sell_view.ItemSellSpec

- Type: class
- Evidence Levels: CONFIRMED

**Documentation:**

ItemSellSpec(typeIdx, intCD, count)

**Attributes and Metadata (JSON):**

{
  "attribute_count": 15, 
  "attribute_names": [
    "_asdict", 
    "_fields", 
    "_make", 
    "_replace", 
    "count", 
    "intCD", 
    "typeIdx"
  ], 
  "bases": [
    "__builtin__.tuple"
  ]
}

### gui.Scaleform.daapi.view.lobby.storage.forsell.for_sell_view.ItemSellSpec._asdict

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (t)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.lobby.storage.forsell.for_sell_view.ItemSellSpec"
}

### gui.Scaleform.daapi.view.lobby.storage.forsell.for_sell_view.ItemSellSpec._make

- Type: method
- Evidence Levels: CONFIRMED

**Documentation:**

Make a new ItemSellSpec object from a sequence or iterable

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.lobby.storage.forsell.for_sell_view.ItemSellSpec"
}

### gui.Scaleform.daapi.view.lobby.storage.forsell.for_sell_view.ItemSellSpec._replace

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (_self, **kwds)

**Documentation:**

Return a new ItemSellSpec object replacing specified fields with new values

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.lobby.storage.forsell.for_sell_view.ItemSellSpec"
}

### gui.Scaleform.daapi.view.lobby.storage.forsell.for_sell_view.ItemSellSpec.count

- Type: property
- Evidence Levels: CONFIRMED

**Documentation:**

Alias for field number 2

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.Scaleform.daapi.view.lobby.storage.forsell.for_sell_view.ItemSellSpec"
}

### gui.Scaleform.daapi.view.lobby.storage.forsell.for_sell_view.ItemSellSpec.intCD

- Type: property
- Evidence Levels: CONFIRMED

**Documentation:**

Alias for field number 1

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.Scaleform.daapi.view.lobby.storage.forsell.for_sell_view.ItemSellSpec"
}

### gui.Scaleform.daapi.view.lobby.storage.forsell.for_sell_view.ItemSellSpec.typeIdx

- Type: property
- Evidence Levels: CONFIRMED

**Documentation:**

Alias for field number 0

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.Scaleform.daapi.view.lobby.storage.forsell.for_sell_view.ItemSellSpec"
}

### gui.Scaleform.daapi.view.lobby.storage.forsell.for_sell_view.Money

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

### gui.Scaleform.daapi.view.lobby.storage.forsell.for_sell_view.Money._Money__convert

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, function, other)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.lobby.storage.forsell.for_sell_view.Money"
}

### gui.Scaleform.daapi.view.lobby.storage.forsell.for_sell_view.Money._Money__getCurrenciesIterator

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.lobby.storage.forsell.for_sell_view.Money"
}

### gui.Scaleform.daapi.view.lobby.storage.forsell.for_sell_view.Money._copy

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (cls, **values)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.lobby.storage.forsell.for_sell_view.Money"
}

### gui.Scaleform.daapi.view.lobby.storage.forsell.for_sell_view.Money._setValue

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (cls, values, currency, value)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.lobby.storage.forsell.for_sell_view.Money"
}

### gui.Scaleform.daapi.view.lobby.storage.forsell.for_sell_view.Money.apply

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, formatter)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.lobby.storage.forsell.for_sell_view.Money"
}

### gui.Scaleform.daapi.view.lobby.storage.forsell.for_sell_view.Money.bpcoin

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.Scaleform.daapi.view.lobby.storage.forsell.for_sell_view.Money"
}

### gui.Scaleform.daapi.view.lobby.storage.forsell.for_sell_view.Money.copy

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.lobby.storage.forsell.for_sell_view.Money"
}

### gui.Scaleform.daapi.view.lobby.storage.forsell.for_sell_view.Money.credits

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.Scaleform.daapi.view.lobby.storage.forsell.for_sell_view.Money"
}

### gui.Scaleform.daapi.view.lobby.storage.forsell.for_sell_view.Money.crystal

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.Scaleform.daapi.view.lobby.storage.forsell.for_sell_view.Money"
}

### gui.Scaleform.daapi.view.lobby.storage.forsell.for_sell_view.Money.currencies

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.Scaleform.daapi.view.lobby.storage.forsell.for_sell_view.Money"
}

### gui.Scaleform.daapi.view.lobby.storage.forsell.for_sell_view.Money.equipCoin

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.Scaleform.daapi.view.lobby.storage.forsell.for_sell_view.Money"
}

### gui.Scaleform.daapi.view.lobby.storage.forsell.for_sell_view.Money.eventCoin

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.Scaleform.daapi.view.lobby.storage.forsell.for_sell_view.Money"
}

### gui.Scaleform.daapi.view.lobby.storage.forsell.for_sell_view.Money.exchange

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.lobby.storage.forsell.for_sell_view.Money"
}

### gui.Scaleform.daapi.view.lobby.storage.forsell.for_sell_view.Money.extractMoneyDict

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (cls, data)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.lobby.storage.forsell.for_sell_view.Money"
}

### gui.Scaleform.daapi.view.lobby.storage.forsell.for_sell_view.Money.get

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.lobby.storage.forsell.for_sell_view.Money"
}

### gui.Scaleform.daapi.view.lobby.storage.forsell.for_sell_view.Money.getCurrency

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.lobby.storage.forsell.for_sell_view.Money"
}

### gui.Scaleform.daapi.view.lobby.storage.forsell.for_sell_view.Money.getNegative

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.lobby.storage.forsell.for_sell_view.Money"
}

### gui.Scaleform.daapi.view.lobby.storage.forsell.for_sell_view.Money.getPositive

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.lobby.storage.forsell.for_sell_view.Money"
}

### gui.Scaleform.daapi.view.lobby.storage.forsell.for_sell_view.Money.getSetCurrencies

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.lobby.storage.forsell.for_sell_view.Money"
}

### gui.Scaleform.daapi.view.lobby.storage.forsell.for_sell_view.Money.getShortage

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, price)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.lobby.storage.forsell.for_sell_view.Money"
}

### gui.Scaleform.daapi.view.lobby.storage.forsell.for_sell_view.Money.getSignValue

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, currency)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.lobby.storage.forsell.for_sell_view.Money"
}

### gui.Scaleform.daapi.view.lobby.storage.forsell.for_sell_view.Money.gold

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.Scaleform.daapi.view.lobby.storage.forsell.for_sell_view.Money"
}

### gui.Scaleform.daapi.view.lobby.storage.forsell.for_sell_view.Money.hasMoney

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (cls, data)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.lobby.storage.forsell.for_sell_view.Money"
}

### gui.Scaleform.daapi.view.lobby.storage.forsell.for_sell_view.Money.isCompound

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.lobby.storage.forsell.for_sell_view.Money"
}

### gui.Scaleform.daapi.view.lobby.storage.forsell.for_sell_view.Money.isCurrencyDefined

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, currency)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.lobby.storage.forsell.for_sell_view.Money"
}

### gui.Scaleform.daapi.view.lobby.storage.forsell.for_sell_view.Money.isDefined

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.lobby.storage.forsell.for_sell_view.Money"
}

### gui.Scaleform.daapi.view.lobby.storage.forsell.for_sell_view.Money.isSet

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, currency)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.lobby.storage.forsell.for_sell_view.Money"
}

### gui.Scaleform.daapi.view.lobby.storage.forsell.for_sell_view.Money.items

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.lobby.storage.forsell.for_sell_view.Money"
}

### gui.Scaleform.daapi.view.lobby.storage.forsell.for_sell_view.Money.iterallitems

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.lobby.storage.forsell.for_sell_view.Money"
}

### gui.Scaleform.daapi.view.lobby.storage.forsell.for_sell_view.Money.iteritems

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.lobby.storage.forsell.for_sell_view.Money"
}

### gui.Scaleform.daapi.view.lobby.storage.forsell.for_sell_view.Money.makeFrom

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (cls, currency, value)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.lobby.storage.forsell.for_sell_view.Money"
}

### gui.Scaleform.daapi.view.lobby.storage.forsell.for_sell_view.Money.makeFromMoneyTuple

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (cls, moneyTuple)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.lobby.storage.forsell.for_sell_view.Money"
}

### gui.Scaleform.daapi.view.lobby.storage.forsell.for_sell_view.Money.makeMoney

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (cls, data)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.lobby.storage.forsell.for_sell_view.Money"
}

### gui.Scaleform.daapi.view.lobby.storage.forsell.for_sell_view.Money.replace

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, currency, value)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.lobby.storage.forsell.for_sell_view.Money"
}

### gui.Scaleform.daapi.view.lobby.storage.forsell.for_sell_view.Money.replaceAll

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, values)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.lobby.storage.forsell.for_sell_view.Money"
}

### gui.Scaleform.daapi.view.lobby.storage.forsell.for_sell_view.Money.toAbs

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.lobby.storage.forsell.for_sell_view.Money"
}

### gui.Scaleform.daapi.view.lobby.storage.forsell.for_sell_view.Money.toDict

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.lobby.storage.forsell.for_sell_view.Money"
}

### gui.Scaleform.daapi.view.lobby.storage.forsell.for_sell_view.Money.toDictsList

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.lobby.storage.forsell.for_sell_view.Money"
}

### gui.Scaleform.daapi.view.lobby.storage.forsell.for_sell_view.Money.toMoneyTuple

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.lobby.storage.forsell.for_sell_view.Money"
}

### gui.Scaleform.daapi.view.lobby.storage.forsell.for_sell_view.Money.toNonNegative

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.lobby.storage.forsell.for_sell_view.Money"
}

### gui.Scaleform.daapi.view.lobby.storage.forsell.for_sell_view.Money.toSignDict

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.lobby.storage.forsell.for_sell_view.Money"
}

### gui.Scaleform.daapi.view.lobby.storage.forsell.for_sell_view.REQ_CRITERIA

- Type: class
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "attribute_count": 41, 
  "attribute_names": [
    "ALL", 
    "ARTEFACT", 
    "BADGE", 
    "BATTLE_BOOSTER", 
    "BOOSTER", 
    "COLLECTIBLE", 
    "CREW_ITEM", 
    "CREW_SKINS", 
    "CUSTOM", 
    "CUSTOMIZATION", 
    "DEMOUNT_KIT", 
    "DISCLOSABLE", 
    "DISCOUNT_BUY", 
    "DISCOUNT_SELL", 
    "EMPTY", 
    "EQUIPMENT", 
    "HIDDEN", 
    "INNATION_IDS", 
    "INVENTORY", 
    "INVENTORY_OR_UNLOCKED", 
    "IN_CD_LIST", 
    "IN_OWNERSHIP", 
    "ITEM_TYPES", 
    "ITEM_TYPES_NAMES", 
    "MENTORING_LICENSE", 
    "NATIONS", 
    "NONE", 
    "OPTIONAL_DEVICE", 
    "RECERTIFICATION_FORM", 
    "RECRUIT", 
    "REMOVABLE", 
    "SECRET", 
    "SHELL", 
    "TANKMAN", 
    "TYPE_CRITERIA", 
    "UNLOCKED", 
    "VEHICLE"
  ], 
  "bases": [
    "__builtin__.object"
  ]
}

### gui.Scaleform.daapi.view.lobby.storage.forsell.for_sell_view.REQ_CRITERIA.ALL

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.lobby.storage.forsell.for_sell_view.REQ_CRITERIA"
}

### gui.Scaleform.daapi.view.lobby.storage.forsell.for_sell_view.REQ_CRITERIA.ARTEFACT

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.lobby.storage.forsell.for_sell_view.REQ_CRITERIA"
}

### gui.Scaleform.daapi.view.lobby.storage.forsell.for_sell_view.REQ_CRITERIA.BADGE

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.lobby.storage.forsell.for_sell_view.REQ_CRITERIA"
}

### gui.Scaleform.daapi.view.lobby.storage.forsell.for_sell_view.REQ_CRITERIA.BATTLE_BOOSTER

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.lobby.storage.forsell.for_sell_view.REQ_CRITERIA"
}

**Additional Topics:** Equipment and Consumables

### gui.Scaleform.daapi.view.lobby.storage.forsell.for_sell_view.REQ_CRITERIA.BOOSTER

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.lobby.storage.forsell.for_sell_view.REQ_CRITERIA"
}

**Additional Topics:** Equipment and Consumables

### gui.Scaleform.daapi.view.lobby.storage.forsell.for_sell_view.REQ_CRITERIA.COLLECTIBLE

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.lobby.storage.forsell.for_sell_view.REQ_CRITERIA"
}

### gui.Scaleform.daapi.view.lobby.storage.forsell.for_sell_view.REQ_CRITERIA.CREW_ITEM

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.lobby.storage.forsell.for_sell_view.REQ_CRITERIA"
}

### gui.Scaleform.daapi.view.lobby.storage.forsell.for_sell_view.REQ_CRITERIA.CREW_SKINS

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.lobby.storage.forsell.for_sell_view.REQ_CRITERIA"
}

### gui.Scaleform.daapi.view.lobby.storage.forsell.for_sell_view.REQ_CRITERIA.CUSTOM

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (predicate)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.lobby.storage.forsell.for_sell_view.REQ_CRITERIA"
}

### gui.Scaleform.daapi.view.lobby.storage.forsell.for_sell_view.REQ_CRITERIA.CUSTOMIZATION

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.lobby.storage.forsell.for_sell_view.REQ_CRITERIA"
}

### gui.Scaleform.daapi.view.lobby.storage.forsell.for_sell_view.REQ_CRITERIA.DEMOUNT_KIT

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.lobby.storage.forsell.for_sell_view.REQ_CRITERIA"
}

### gui.Scaleform.daapi.view.lobby.storage.forsell.for_sell_view.REQ_CRITERIA.DISCLOSABLE

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.lobby.storage.forsell.for_sell_view.REQ_CRITERIA"
}

### gui.Scaleform.daapi.view.lobby.storage.forsell.for_sell_view.REQ_CRITERIA.DISCOUNT_BUY

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.lobby.storage.forsell.for_sell_view.REQ_CRITERIA"
}

### gui.Scaleform.daapi.view.lobby.storage.forsell.for_sell_view.REQ_CRITERIA.DISCOUNT_SELL

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.lobby.storage.forsell.for_sell_view.REQ_CRITERIA"
}

### gui.Scaleform.daapi.view.lobby.storage.forsell.for_sell_view.REQ_CRITERIA.EMPTY

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.lobby.storage.forsell.for_sell_view.REQ_CRITERIA"
}

### gui.Scaleform.daapi.view.lobby.storage.forsell.for_sell_view.REQ_CRITERIA.EQUIPMENT

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.lobby.storage.forsell.for_sell_view.REQ_CRITERIA"
}

**Additional Topics:** Equipment and Consumables

### gui.Scaleform.daapi.view.lobby.storage.forsell.for_sell_view.REQ_CRITERIA.HIDDEN

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.lobby.storage.forsell.for_sell_view.REQ_CRITERIA"
}

### gui.Scaleform.daapi.view.lobby.storage.forsell.for_sell_view.REQ_CRITERIA.INNATION_IDS

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (innationIDs)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.lobby.storage.forsell.for_sell_view.REQ_CRITERIA"
}

### gui.Scaleform.daapi.view.lobby.storage.forsell.for_sell_view.REQ_CRITERIA.INVENTORY

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.lobby.storage.forsell.for_sell_view.REQ_CRITERIA"
}

### gui.Scaleform.daapi.view.lobby.storage.forsell.for_sell_view.REQ_CRITERIA.INVENTORY_OR_UNLOCKED

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.lobby.storage.forsell.for_sell_view.REQ_CRITERIA"
}

### gui.Scaleform.daapi.view.lobby.storage.forsell.for_sell_view.REQ_CRITERIA.IN_CD_LIST

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (itemsList)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.lobby.storage.forsell.for_sell_view.REQ_CRITERIA"
}

### gui.Scaleform.daapi.view.lobby.storage.forsell.for_sell_view.REQ_CRITERIA.IN_OWNERSHIP

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.lobby.storage.forsell.for_sell_view.REQ_CRITERIA"
}

### gui.Scaleform.daapi.view.lobby.storage.forsell.for_sell_view.REQ_CRITERIA.ITEM_TYPES

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (*args)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.lobby.storage.forsell.for_sell_view.REQ_CRITERIA"
}

### gui.Scaleform.daapi.view.lobby.storage.forsell.for_sell_view.REQ_CRITERIA.ITEM_TYPES_NAMES

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (*args)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.lobby.storage.forsell.for_sell_view.REQ_CRITERIA"
}

### gui.Scaleform.daapi.view.lobby.storage.forsell.for_sell_view.REQ_CRITERIA.MENTORING_LICENSE

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.lobby.storage.forsell.for_sell_view.REQ_CRITERIA"
}

### gui.Scaleform.daapi.view.lobby.storage.forsell.for_sell_view.REQ_CRITERIA.NATIONS

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (nationIDs=['sweden', 'ussr', 'china', 'usa', 'uk', 'czech', 'japan', 'poland', 'italy', 'g)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.lobby.storage.forsell.for_sell_view.REQ_CRITERIA"
}

### gui.Scaleform.daapi.view.lobby.storage.forsell.for_sell_view.REQ_CRITERIA.NONE

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.lobby.storage.forsell.for_sell_view.REQ_CRITERIA"
}

### gui.Scaleform.daapi.view.lobby.storage.forsell.for_sell_view.REQ_CRITERIA.OPTIONAL_DEVICE

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.lobby.storage.forsell.for_sell_view.REQ_CRITERIA"
}

**Additional Topics:** Equipment and Consumables

### gui.Scaleform.daapi.view.lobby.storage.forsell.for_sell_view.REQ_CRITERIA.RECERTIFICATION_FORM

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.lobby.storage.forsell.for_sell_view.REQ_CRITERIA"
}

### gui.Scaleform.daapi.view.lobby.storage.forsell.for_sell_view.REQ_CRITERIA.RECRUIT

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.lobby.storage.forsell.for_sell_view.REQ_CRITERIA"
}

### gui.Scaleform.daapi.view.lobby.storage.forsell.for_sell_view.REQ_CRITERIA.REMOVABLE

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.lobby.storage.forsell.for_sell_view.REQ_CRITERIA"
}

### gui.Scaleform.daapi.view.lobby.storage.forsell.for_sell_view.REQ_CRITERIA.SECRET

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.lobby.storage.forsell.for_sell_view.REQ_CRITERIA"
}

### gui.Scaleform.daapi.view.lobby.storage.forsell.for_sell_view.REQ_CRITERIA.SHELL

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.lobby.storage.forsell.for_sell_view.REQ_CRITERIA"
}

### gui.Scaleform.daapi.view.lobby.storage.forsell.for_sell_view.REQ_CRITERIA.TANKMAN

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.lobby.storage.forsell.for_sell_view.REQ_CRITERIA"
}

### gui.Scaleform.daapi.view.lobby.storage.forsell.for_sell_view.REQ_CRITERIA.TYPE_CRITERIA

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (itemsTypeID, condition)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.lobby.storage.forsell.for_sell_view.REQ_CRITERIA"
}

### gui.Scaleform.daapi.view.lobby.storage.forsell.for_sell_view.REQ_CRITERIA.UNLOCKED

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.lobby.storage.forsell.for_sell_view.REQ_CRITERIA"
}

### gui.Scaleform.daapi.view.lobby.storage.forsell.for_sell_view.REQ_CRITERIA.VEHICLE

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.lobby.storage.forsell.for_sell_view.REQ_CRITERIA"
}

### gui.Scaleform.daapi.view.lobby.storage.forsell.for_sell_view.RES_SHOP

- Type: class
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "attribute_count": 4028, 
  "attribute_names": [
    "MAPS_SHOP_ARTEFACTS_180X135_ADDITIONALINVISIBILITYDEVICE", 
    "MAPS_SHOP_ARTEFACTS_180X135_AIMINGSTABILIZER", 
    "MAPS_SHOP_ARTEFACTS_180X135_ANTIFRAGMENTATIONLINING", 
    "MAPS_SHOP_ARTEFACTS_180X135_AUTOEXTINGUISHERS", 
    "MAPS_SHOP_ARTEFACTS_180X135_BATTLEBOOSTERREPLACE_OVERLAY", 
    "MAPS_SHOP_ARTEFACTS_180X135_BATTLEBOOSTER_OVERLAY", 
    "MAPS_SHOP_ARTEFACTS_180X135_BUILTINEQUIPMENT_OVERLAY", 
    "MAPS_SHOP_ARTEFACTS_180X135_CAMOUFLAGE", 
    "MAPS_SHOP_ARTEFACTS_180X135_CAMOUFLAGENET", 
    "MAPS_SHOP_ARTEFACTS_180X135_CHOCOLATE", 
    "MAPS_SHOP_ARTEFACTS_180X135_COATEDOPTICS", 
    "MAPS_SHOP_ARTEFACTS_180X135_COCACOLA", 
    "MAPS_SHOP_ARTEFACTS_180X135_COMMANDERSVIEW", 
    "MAPS_SHOP_ARTEFACTS_180X135_COMMANDER_ENEMYSHOTPREDICTOR", 
    "MAPS_SHOP_ARTEFACTS_180X135_COMMANDER_PRACTICAL", 
    "MAPS_SHOP_ARTEFACTS_180X135_COMMANDER_SIXTHSENSE", 
    "MAPS_SHOP_ARTEFACTS_180X135_DRIVER_SMOOTHDRIVING", 
    "MAPS_SHOP_ARTEFACTS_180X135_DRIVER_VIRTUOSO", 
    "MAPS_SHOP_ARTEFACTS_180X135_ENHANCEDAIMDRIVES", 
    "MAPS_SHOP_ARTEFACTS_180X135_EQUIPMENTMODERNIZED_1_OVERLAY", 
    "MAPS_SHOP_ARTEFACTS_180X135_EQUIPMENTMODERNIZED_2_OVERLAY", 
    "MAPS_SHOP_ARTEFACTS_180X135_EQUIPMENTMODERNIZED_3_OVERLAY", 
    "MAPS_SHOP_ARTEFACTS_180X135_EQUIPMENTPLUS_OVERLAY", 
    "MAPS_SHOP_ARTEFACTS_180X135_EQUIPMENTTROPHYBASIC_OVERLAY", 
    "MAPS_SHOP_ARTEFACTS_180X135_EQUIPMENTTROPHYUPGRADED_OVERLAY", 
    "MAPS_SHOP_ARTEFACTS_180X135_EXCELLENTFUEL", 
    "MAPS_SHOP_ARTEFACTS_180X135_EXTRAHEALTHRESERVE", 
    "MAPS_SHOP_ARTEFACTS_180X135_FIREFIGHTING", 
    "MAPS_SHOP_ARTEFACTS_180X135_GROUSERS", 
    "MAPS_SHOP_ARTEFACTS_180X135_GUNNER_RANCOROUS", 
    "MAPS_SHOP_ARTEFACTS_180X135_GUNNER_SMOOTHTURRET", 
    "MAPS_SHOP_ARTEFACTS_180X135_HANDEXTINGUISHERS", 
    "MAPS_SHOP_ARTEFACTS_180X135_HOTCOFFEE", 
    "MAPS_SHOP_ARTEFACTS_180X135_IMPROVEDCONFIGURATION", 
    "MAPS_SHOP_ARTEFACTS_180X135_IMPROVEDRADIOCOMMUNICATION", 
    "MAPS_SHOP_ARTEFACTS_180X135_IMPROVEDROTATIONMECHANISM", 
    "MAPS_SHOP_ARTEFACTS_180X135_IMPROVEDSIGHTS", 
    "MAPS_SHOP_ARTEFACTS_180X135_IMPROVEDVENTILATION", 
    "MAPS_SHOP_ARTEFACTS_180X135_LARGEMEDKIT", 
    "MAPS_SHOP_ARTEFACTS_180X135_LARGEREPAIRKIT", 
    "MAPS_SHOP_ARTEFACTS_180X135_LOADER_PEDANT", 
    "MAPS_SHOP_ARTEFACTS_180X135_MENTORING_LICENSE", 
    "MAPS_SHOP_ARTEFACTS_180X135_MODERNIZEDAIMDRIVESAIMINGSTABILIZER", 
    "MAPS_SHOP_ARTEFACTS_180X135_MODERNIZEDEXTRAHEALTHRESERVEANTIFRAGMENTATIONLINING", 
    "MAPS_SHOP_ARTEFACTS_180X135_MODERNIZEDIMPROVEDSIGHTSENHANCEDAIMDRIVES", 
    "MAPS_SHOP_ARTEFACTS_180X135_MODERNIZEDTURBOCHARGERROTATIONMECHANISM", 
    "MAPS_SHOP_ARTEFACTS_180X135_NATURALCOVER", 
    "MAPS_SHOP_ARTEFACTS_180X135_QUALITYFUEL", 
    "MAPS_SHOP_ARTEFACTS_180X135_RAMMER", 
    "MAPS_SHOP_ARTEFACTS_180X135_RATION", 
    "MAPS_SHOP_ARTEFACTS_180X135_RATION_CHINA", 
    "MAPS_SHOP_ARTEFACTS_180X135_RATION_CZECH", 
    "MAPS_SHOP_ARTEFACTS_180X135_RATION_ITALY", 
    "MAPS_SHOP_ARTEFACTS_180X135_RATION_JAPAN", 
    "MAPS_SHOP_ARTEFACTS_180X135_RATION_POLAND", 
    "MAPS_SHOP_ARTEFACTS_180X135_RATION_SWEDEN", 
    "MAPS_SHOP_ARTEFACTS_180X135_RATION_UK", 
    "MAPS_SHOP_ARTEFACTS_180X135_RECERTIFICATION", 
    "MAPS_SHOP_ARTEFACTS_180X135_REMOVEDRPMLIMITER", 
    "MAPS_SHOP_ARTEFACTS_180X135_SMALLMEDKIT", 
    "MAPS_SHOP_ARTEFACTS_180X135_SMALLREPAIRKIT", 
    "MAPS_SHOP_ARTEFACTS_180X135_STEREOSCOPE", 
    "MAPS_SHOP_ARTEFACTS_180X135_TURBOCHARGER", 
    "MAPS_SHOP_ARTEFACTS_360X270_ADDITIONALINVISIBILITYDEVICE", 
    "MAPS_SHOP_ARTEFACTS_360X270_AIMINGSTABILIZER", 
    "MAPS_SHOP_ARTEFACTS_360X270_ANTIFRAGMENTATIONLINING", 
    "MAPS_SHOP_ARTEFACTS_360X270_AUTOEXTINGUISHERS", 
    "MAPS_SHOP_ARTEFACTS_360X270_BOOSTER_CREDITS_EXPIRABLE", 
    "MAPS_SHOP_ARTEFACTS_360X270_BOOSTER_CREDITS_PREMIUM_EXPIRABLE", 
    "MAPS_SHOP_ARTEFACTS_360X270_BOOSTER_FREE_XP_AND_CREW_XP_EXPIRABLE", 
    "MAPS_SHOP_ARTEFACTS_360X270_BOOSTER_FREE_XP_AND_CREW_XP_PREMIUM_EXPIRABLE", 
    "MAPS_SHOP_ARTEFACTS_360X270_BOOSTER_XP_EXPIRABLE", 
    "MAPS_SHOP_ARTEFACTS_360X270_BOOSTER_XP_PREMIUM_EXPIRABLE", 
    "MAPS_SHOP_ARTEFACTS_360X270_CAMOUFLAGE", 
    "MAPS_SHOP_ARTEFACTS_360X270_CAMOUFLAGENET", 
    "MAPS_SHOP_ARTEFACTS_360X270_CHOCOLATE", 
    "MAPS_SHOP_ARTEFACTS_360X270_COATEDOPTICS", 
    "MAPS_SHOP_ARTEFACTS_360X270_COCACOLA", 
    "MAPS_SHOP_ARTEFACTS_360X270_COMMANDERSVIEW", 
    "MAPS_SHOP_ARTEFACTS_360X270_COMMANDER_ENEMYSHOTPREDICTOR", 
    "MAPS_SHOP_ARTEFACTS_360X270_COMMANDER_PRACTICAL", 
    "MAPS_SHOP_ARTEFACTS_360X270_COMMANDER_SIXTHSENSE", 
    "MAPS_SHOP_ARTEFACTS_360X270_DRIVER_SMOOTHDRIVING", 
    "MAPS_SHOP_ARTEFACTS_360X270_DRIVER_VIRTUOSO", 
    "MAPS_SHOP_ARTEFACTS_360X270_ENHANCEDAIMDRIVES", 
    "MAPS_SHOP_ARTEFACTS_360X270_EXCELLENTFUEL", 
    "MAPS_SHOP_ARTEFACTS_360X270_EXTRAHEALTHRESERVE", 
    "MAPS_SHOP_ARTEFACTS_360X270_FIREFIGHTING", 
    "MAPS_SHOP_ARTEFACTS_360X270_GROUSERS", 
    "MAPS_SHOP_ARTEFACTS_360X270_GUNNER_RANCOROUS", 
    "MAPS_SHOP_ARTEFACTS_360X270_GUNNER_SMOOTHTURRET", 
    "MAPS_SHOP_ARTEFACTS_360X270_HANDEXTINGUISHERS", 
    "MAPS_SHOP_ARTEFACTS_360X270_HOTCOFFEE", 
    "MAPS_SHOP_ARTEFACTS_360X270_IMPROVEDCONFIGURATION", 
    "MAPS_SHOP_ARTEFACTS_360X270_IMPROVEDRADIOCOMMUNICATION", 
    "MAPS_SHOP_ARTEFACTS_360X270_IMPROVEDROTATIONMECHANISM", 
    "MAPS_SHOP_ARTEFACTS_360X270_IMPROVEDSIGHTS", 
    "MAPS_SHOP_ARTEFACTS_360X270_IMPROVEDVENTILATION", 
    "MAPS_SHOP_ARTEFACTS_360X270_LARGEMEDKIT", 
    "MAPS_SHOP_ARTEFACTS_360X270_LARGEREPAIRKIT", 
    "MAPS_SHOP_ARTEFACTS_360X270_LOADER_PEDANT", 
    "MAPS_SHOP_ARTEFACTS_360X270_MODERNIZEDIMPROVEDSIGHTSENHANCEDAIMDRIVES", 
    "MAPS_SHOP_ARTEFACTS_360X270_NATURALCOVER", 
    "MAPS_SHOP_ARTEFACTS_360X270_QUALITYFUEL", 
    "MAPS_SHOP_ARTEFACTS_360X270_RAMMER", 
    "MAPS_SHOP_ARTEFACTS_360X270_RATION", 
    "MAPS_SHOP_ARTEFACTS_360X270_RATION_CHINA", 
    "MAPS_SHOP_ARTEFACTS_360X270_RATION_CZECH", 
    "MAPS_SHOP_ARTEFACTS_360X270_RATION_ITALY", 
    "MAPS_SHOP_ARTEFACTS_360X270_RATION_JAPAN", 
    "MAPS_SHOP_ARTEFACTS_360X270_RATION_POLAND", 
    "MAPS_SHOP_ARTEFACTS_360X270_RATION_SWEDEN", 
    "MAPS_SHOP_ARTEFACTS_360X270_RATION_UK", 
    "MAPS_SHOP_ARTEFACTS_360X270_RECERTIFICATION", 
    "MAPS_SHOP_ARTEFACTS_360X270_REMOVEDRPMLIMITER", 
    "MAPS_SHOP_ARTEFACTS_360X270_SMALLMEDKIT", 
    "MAPS_SHOP_ARTEFACTS_360X270_SMALLREPAIRKIT", 
    "MAPS_SHOP_ARTEFACTS_360X270_STEREOSCOPE", 
    "MAPS_SHOP_ARTEFACTS_360X270_TURBOCHARGER", 
    "MAPS_SHOP_ARTEFACTS_600X450_ADDITIONALINVISIBILITYDEVICE", 
    "MAPS_SHOP_ARTEFACTS_600X450_AIMINGSTABILIZER", 
    "MAPS_SHOP_ARTEFACTS_600X450_ANTIFRAGMENTATIONLINING", 
    "MAPS_SHOP_ARTEFACTS_600X450_AUTOEXTINGUISHERS", 
    "MAPS_SHOP_ARTEFACTS_600X450_CAMOUFLAGE", 
    "MAPS_SHOP_ARTEFACTS_600X450_CAMOUFLAGENET", 
    "MAPS_SHOP_ARTEFACTS_600X450_CHOCOLATE", 
    "MAPS_SHOP_ARTEFACTS_600X450_COATEDOPTICS", 
    "MAPS_SHOP_ARTEFACTS_600X450_COCACOLA", 
    "MAPS_SHOP_ARTEFACTS_600X450_COMMANDERSVIEW", 
    "MAPS_SHOP_ARTEFACTS_600X450_COMMANDER_ENEMYSHOTPREDICTOR", 
    "MAPS_SHOP_ARTEFACTS_600X450_COMMANDER_PRACTICAL", 
    "MAPS_SHOP_ARTEFACTS_600X450_COMMANDER_SIXTHSENSE", 
    "MAPS_SHOP_ARTEFACTS_600X450_DRIVER_SMOOTHDRIVING", 
    "MAPS_SHOP_ARTEFACTS_600X450_DRIVER_VIRTUOSO", 
    "MAPS_SHOP_ARTEFACTS_600X450_ENHANCEDAIMDRIVES", 
    "MAPS_SHOP_ARTEFACTS_600X450_EXCELLENTFUEL", 
    "MAPS_SHOP_ARTEFACTS_600X450_EXTRAHEALTHRESERVE", 
    "MAPS_SHOP_ARTEFACTS_600X450_FIREFIGHTING", 
    "MAPS_SHOP_ARTEFACTS_600X450_GROUSERS", 
    "MAPS_SHOP_ARTEFACTS_600X450_GUNNER_RANCOROUS", 
    "MAPS_SHOP_ARTEFACTS_600X450_GUNNER_SMOOTHTURRET", 
    "MAPS_SHOP_ARTEFACTS_600X450_HANDEXTINGUISHERS", 
    "MAPS_SHOP_ARTEFACTS_600X450_HOTCOFFEE", 
    "MAPS_SHOP_ARTEFACTS_600X450_IMPROVEDCONFIGURATION", 
    "MAPS_SHOP_ARTEFACTS_600X450_IMPROVEDRADIOCOMMUNICATION", 
    "MAPS_SHOP_ARTEFACTS_600X450_IMPROVEDROTATIONMECHANISM", 
    "MAPS_SHOP_ARTEFACTS_600X450_IMPROVEDSIGHTS", 
    "MAPS_SHOP_ARTEFACTS_600X450_IMPROVEDVENTILATION", 
    "MAPS_SHOP_ARTEFACTS_600X450_LARGEMEDKIT", 
    "MAPS_SHOP_ARTEFACTS_600X450_LARGEREPAIRKIT", 
    "MAPS_SHOP_ARTEFACTS_600X450_LOADER_PEDANT", 
    "MAPS_SHOP_ARTEFACTS_600X450_MODERNIZEDIMPROVEDSIGHTSENHANCEDAIMDRIVES", 
    "MAPS_SHOP_ARTEFACTS_600X450_NATURALCOVER", 
    "MAPS_SHOP_ARTEFACTS_600X450_QUALITYFUEL", 
    "MAPS_SHOP_ARTEFACTS_600X450_RAMMER", 
    "MAPS_SHOP_ARTEFACTS_600X450_RATION", 
    "MAPS_SHOP_ARTEFACTS_600X450_RATION_CHINA", 
    "MAPS_SHOP_ARTEFACTS_600X450_RATION_CZECH", 
    "MAPS_SHOP_ARTEFACTS_600X450_RATION_ITALY", 
    "MAPS_SHOP_ARTEFACTS_600X450_RATION_JAPAN", 
    "MAPS_SHOP_ARTEFACTS_600X450_RATION_POLAND", 
    "MAPS_SHOP_ARTEFACTS_600X450_RATION_SWEDEN", 
    "MAPS_SHOP_ARTEFACTS_600X450_RATION_UK", 
    "MAPS_SHOP_ARTEFACTS_600X450_RECERTIFICATION", 
    "MAPS_SHOP_ARTEFACTS_600X450_REMOVEDRPMLIMITER", 
    "MAPS_SHOP_ARTEFACTS_600X450_SMALLMEDKIT", 
    "MAPS_SHOP_ARTEFACTS_600X450_SMALLREPAIRKIT", 
    "MAPS_SHOP_ARTEFACTS_600X450_STEREOSCOPE", 
    "MAPS_SHOP_ARTEFACTS_600X450_TURBOCHARGER", 
    "MAPS_SHOP_ARTEFACTS_ALL_ENUM", 
    "MAPS_SHOP_BOOSTERS_180X135_BOOSTER_CREDITS", 
    "MAPS_SHOP_BOOSTERS_180X135_BOOSTER_CREDITS_EXPIRABLE", 
    "MAPS_SHOP_BOOSTERS_180X135_BOOSTER_CREDITS_PREMIUM", 
    "MAPS_SHOP_BOOSTERS_180X135_BOOSTER_CREDITS_PREMIUM_EXPIRABLE", 
    "MAPS_SHOP_BOOSTERS_180X135_BOOSTER_CREW_XP", 
    "MAPS_SHOP_BOOSTERS_180X135_BOOSTER_FL_XP", 
    "MAPS_SHOP_BOOSTERS_180X135_BOOSTER_FREE_XP", 
    "MAPS_SHOP_BOOSTERS_180X135_BOOSTER_FREE_XP_AND_CREW_XP", 
    "MAPS_SHOP_BOOSTERS_180X135_BOOSTER_FREE_XP_AND_CREW_XP_EXPIRABLE", 
    "MAPS_SHOP_BOOSTERS_180X135_BOOSTER_FREE_XP_AND_CREW_XP_PREMIUM", 
    "MAPS_SHOP_BOOSTERS_180X135_BOOSTER_FREE_XP_AND_CREW_XP_PREMIUM_EXPIRABLE", 
    "MAPS_SHOP_BOOSTERS_180X135_BOOSTER_XP", 
    "MAPS_SHOP_BOOSTERS_180X135_BOOSTER_XP_EXPIRABLE", 
    "MAPS_SHOP_BOOSTERS_180X135_BOOSTER_XP_PREMIUM", 
    "MAPS_SHOP_BOOSTERS_180X135_BOOSTER_XP_PREMIUM_EXPIRABLE", 
    "MAPS_SHOP_BOOSTERS_360X270_BOOSTER_CREDITS", 
    "MAPS_SHOP_BOOSTERS_360X270_BOOSTER_CREDITS_EXPIRABLE", 
    "MAPS_SHOP_BOOSTERS_360X270_BOOSTER_CREDITS_PREMIUM", 
    "MAPS_SHOP_BOOSTERS_360X270_BOOSTER_CREDITS_PREMIUM_EXPIRABLE", 
    "MAPS_SHOP_BOOSTERS_360X270_BOOSTER_CREW_XP", 
    "MAPS_SHOP_BOOSTERS_360X270_BOOSTER_FL_XP", 
    "MAPS_SHOP_BOOSTERS_360X270_BOOSTER_FREE_XP", 
    "MAPS_SHOP_BOOSTERS_360X270_BOOSTER_FREE_XP_AND_CREW_XP", 
    "MAPS_SHOP_BOOSTERS_360X270_BOOSTER_FREE_XP_AND_CREW_XP_EXPIRABLE", 
    "MAPS_SHOP_BOOSTERS_360X270_BOOSTER_FREE_XP_AND_CREW_XP_PREMIUM", 
    "MAPS_SHOP_BOOSTERS_360X270_BOOSTER_FREE_XP_AND_CREW_XP_PREMIUM_EXPIRABLE", 
    "MAPS_SHOP_BOOSTERS_360X270_BOOSTER_XP", 
    "MAPS_SHOP_BOOSTERS_360X270_BOOSTER_XP_EXPIRABLE", 
    "MAPS_SHOP_BOOSTERS_360X270_BOOSTER_XP_PREMIUM", 
    "MAPS_SHOP_BOOSTERS_360X270_BOOSTER_XP_PREMIUM_EXPIRABLE", 
    "MAPS_SHOP_BOOSTERS_600X450_BOOSTER_CREDITS", 
    "MAPS_SHOP_BOOSTERS_600X450_BOOSTER_CREDITS_EXPIRABLE", 
    "MAPS_SHOP_BOOSTERS_600X450_BOOSTER_CREDITS_PREMIUM", 
    "MAPS_SHOP_BOOSTERS_600X450_BOOSTER_CREDITS_PREMIUM_EXPIRABLE", 
    "MAPS_SHOP_BOOSTERS_600X450_BOOSTER_CREW_XP", 
    "MAPS_SHOP_BOOSTERS_600X450_BOOSTER_FL_XP", 
    "MAPS_SHOP_BOOSTERS_600X450_BOOSTER_FREE_XP", 
    "MAPS_SHOP_BOOSTERS_600X450_BOOSTER_FREE_XP_AND_CREW_XP", 
    "MAPS_SHOP_BOOSTERS_600X450_BOOSTER_FREE_XP_AND_CREW_XP_EXPIRABLE", 
    "MAPS_SHOP_BOOSTERS_600X450_BOOSTER_FREE_XP_AND_CREW_XP_PREMIUM", 
    "MAPS_SHOP_BOOSTERS_600X450_BOOSTER_FREE_XP_AND_CREW_XP_PREMIUM_EXPIRABLE", 
    "MAPS_SHOP_BOOSTERS_600X450_BOOSTER_XP", 
    "MAPS_SHOP_BOOSTERS_600X450_BOOSTER_XP_EXPIRABLE", 
    "MAPS_SHOP_BOOSTERS_600X450_BOOSTER_XP_PREMIUM", 
    "MAPS_SHOP_BOOSTERS_600X450_BOOSTER_XP_PREMIUM_EXPIRABLE", 
    "MAPS_SHOP_BOOSTERS_ALL_ENUM", 
    "MAPS_SHOP_CURRENCY_180X135_BON", 
    "MAPS_SHOP_CURRENCY_180X135_CREDITS", 
    "MAPS_SHOP_CURRENCY_180X135_FREEXP", 
    "MAPS_SHOP_CURRENCY_180X135_GOLD", 
    "MAPS_SHOP_CUSTOMIZATION_180X135_CAMO", 
    "MAPS_SHOP_CUSTOMIZATION_180X135_STYLE", 
    "MAPS_SHOP_CUSTOMIZATION_STYLES_180X135_348", 
    "MAPS_SHOP_CUSTOMIZATION_STYLES_180X135_349", 
    "MAPS_SHOP_CUSTOMIZATION_STYLES_360X270_348", 
    "MAPS_SHOP_CUSTOMIZATION_STYLES_360X270_349", 
    "MAPS_SHOP_CUSTOMIZATION_STYLES_600X450_348", 
    "MAPS_SHOP_CUSTOMIZATION_STYLES_600X450_349", 
    "MAPS_SHOP_CUSTOMIZATION_STYLES_ALL_ENUM", 
    "MAPS_SHOP_KPI_BONS_BENEFITS", 
    "MAPS_SHOP_KPI_CROW_BENEFITS", 
    "MAPS_SHOP_KPI_FREEXP_RESERVE", 
    "MAPS_SHOP_KPI_INFINITY_BENEFITS", 
    "MAPS_SHOP_KPI_MONEY_BENEFITS", 
    "MAPS_SHOP_KPI_STAR_ICON_BENEFITS", 
    "MAPS_SHOP_MODULES_180X135_VEHICLECHASSIS", 
    "MAPS_SHOP_MODULES_180X135_VEHICLEENGINE", 
    "MAPS_SHOP_MODULES_180X135_VEHICLEGUN", 
    "MAPS_SHOP_MODULES_180X135_VEHICLERADIO", 
    "MAPS_SHOP_MODULES_180X135_VEHICLETURRET", 
    "MAPS_SHOP_MODULES_180X135_VEHICLEWHEELEDCHASSIS", 
    "MAPS_SHOP_MODULES_360X270_VEHICLECHASSIS", 
    "MAPS_SHOP_MODULES_360X270_VEHICLEENGINE", 
    "MAPS_SHOP_MODULES_360X270_VEHICLEGUN", 
    "MAPS_SHOP_MODULES_360X270_VEHICLERADIO", 
    "MAPS_SHOP_MODULES_360X270_VEHICLETURRET", 
    "MAPS_SHOP_MODULES_360X270_VEHICLEWHEELEDCHASSIS", 
    "MAPS_SHOP_MODULES_600X450_VEHICLECHASSIS", 
    "MAPS_SHOP_MODULES_600X450_VEHICLEENGINE", 
    "MAPS_SHOP_MODULES_600X450_VEHICLEGUN", 
    "MAPS_SHOP_MODULES_600X450_VEHICLERADIO", 
    "MAPS_SHOP_MODULES_600X450_VEHICLETURRET", 
    "MAPS_SHOP_MODULES_600X450_VEHICLEWHEELEDCHASSIS", 
    "MAPS_SHOP_MODULES_ALL_ENUM", 
    "MAPS_SHOP_NATIONS_FLAG_CHINA", 
    "MAPS_SHOP_NATIONS_FLAG_CZECH", 
    "MAPS_SHOP_NATIONS_FLAG_ENUM", 
    "MAPS_SHOP_NATIONS_FLAG_FRANCE", 
    "MAPS_SHOP_NATIONS_FLAG_GERMANY", 
    "MAPS_SHOP_NATIONS_FLAG_ITALY", 
    "MAPS_SHOP_NATIONS_FLAG_JAPAN", 
    "MAPS_SHOP_NATIONS_FLAG_POLAND", 
    "MAPS_SHOP_NATIONS_FLAG_SWEDEN", 
    "MAPS_SHOP_NATIONS_FLAG_UK", 
    "MAPS_SHOP_NATIONS_FLAG_USA", 
    "MAPS_SHOP_NATIONS_FLAG_USSR", 
    "MAPS_SHOP_PREMIUM_180X135_PREMIUM_ICON_1", 
    "MAPS_SHOP_PREMIUM_180X135_PREMIUM_ICON_14", 
    "MAPS_SHOP_PREMIUM_180X135_PREMIUM_ICON_180", 
    "MAPS_SHOP_PREMIUM_180X135_PREMIUM_ICON_2", 
    "MAPS_SHOP_PREMIUM_180X135_PREMIUM_ICON_3", 
    "MAPS_SHOP_PREMIUM_180X135_PREMIUM_ICON_30", 
    "MAPS_SHOP_PREMIUM_180X135_PREMIUM_ICON_360", 
    "MAPS_SHOP_PREMIUM_180X135_PREMIUM_ICON_7", 
    "MAPS_SHOP_PREMIUM_180X135_PREMIUM_ICON_90", 
    "MAPS_SHOP_PREMIUM_180X135_PREMIUM_ICON_WOT", 
    "MAPS_SHOP_REWARDS_48X48_ADDITIONALBRIEFING", 
    "MAPS_SHOP_REWARDS_48X48_COMBATPAYMENTS", 
    "MAPS_SHOP_REWARDS_48X48_CREW", 
    "MAPS_SHOP_REWARDS_48X48_EFFECT_ICON", 
    "MAPS_SHOP_REWARDS_48X48_EQUIPCOIN", 
    "MAPS_SHOP_REWARDS_48X48_EXP", 
    "MAPS_SHOP_REWARDS_48X48_FREEEXP", 
    "MAPS_SHOP_REWARDS_48X48_FRONTLINE_COUPON", 
    "MAPS_SHOP_REWARDS_48X48_ICON_BATTLE_MISSIONS_PRIZE_14DAYPREM", 
    "MAPS_SHOP_REWARDS_48X48_ICON_BATTLE_MISSIONS_PRIZE_180DAYPREM", 
    "MAPS_SHOP_REWARDS_48X48_ICON_BATTLE_MISSIONS_PRIZE_1DAYPREM", 
    "MAPS_SHOP_REWARDS_48X48_ICON_BATTLE_MISSIONS_PRIZE_2DAYPREM", 
    "MAPS_SHOP_REWARDS_48X48_ICON_BATTLE_MISSIONS_PRIZE_30DAYPREM", 
    "MAPS_SHOP_REWARDS_48X48_ICON_BATTLE_MISSIONS_PRIZE_360DAYPREM", 
    "MAPS_SHOP_REWARDS_48X48_ICON_BATTLE_MISSIONS_PRIZE_3DAYPREM", 
    "MAPS_SHOP_REWARDS_48X48_ICON_BATTLE_MISSIONS_PRIZE_7DAYPREM", 
    "MAPS_SHOP_REWARDS_48X48_ICON_BATTLE_MISSIONS_PRIZE_90DAYPREM", 
    "MAPS_SHOP_REWARDS_48X48_ICON_BATTLE_MISSIONS_PRIZE_PREMTANK", 
    "MAPS_SHOP_REWARDS_48X48_ICON_BATTLE_MISSIONS_PRIZE_PREMTANKRENT", 
    "MAPS_SHOP_REWARDS_48X48_MILITARYEXERCISES", 
    "MAPS_SHOP_REWARDS_48X48_MONEY_BONDS", 
    "MAPS_SHOP_REWARDS_48X48_MONEY_BPCOIN", 
    "MAPS_SHOP_REWARDS_48X48_MONEY_EVENT_COIN", 
    "MAPS_SHOP_REWARDS_48X48_MONEY_GOLD"
  ], 
  "bases": [
    "__builtin__.object"
  ]
}

### gui.Scaleform.daapi.view.lobby.storage.forsell.for_sell_view.RES_SHOP.getArtefactIcon

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (cls, size, name)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.lobby.storage.forsell.for_sell_view.RES_SHOP"
}

### gui.Scaleform.daapi.view.lobby.storage.forsell.for_sell_view.RES_SHOP.getBoosterIcon

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (cls, size, name)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.lobby.storage.forsell.for_sell_view.RES_SHOP"
}

**Additional Topics:** Equipment and Consumables

### gui.Scaleform.daapi.view.lobby.storage.forsell.for_sell_view.RES_SHOP.getModuleIcon

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (cls, size, name)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.lobby.storage.forsell.for_sell_view.RES_SHOP"
}

### gui.Scaleform.daapi.view.lobby.storage.forsell.for_sell_view.RES_SHOP.getNationFlagIcon

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (cls, nation)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.lobby.storage.forsell.for_sell_view.RES_SHOP"
}

### gui.Scaleform.daapi.view.lobby.storage.forsell.for_sell_view.RES_SHOP.getShellIcon

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (cls, size, name)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.lobby.storage.forsell.for_sell_view.RES_SHOP"
}

### gui.Scaleform.daapi.view.lobby.storage.forsell.for_sell_view.RES_SHOP.getStyleIcon

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (cls, size, styleID)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.lobby.storage.forsell.for_sell_view.RES_SHOP"
}

### gui.Scaleform.daapi.view.lobby.storage.forsell.for_sell_view.RES_SHOP.hasShellIcon

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (cls, size, name)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.lobby.storage.forsell.for_sell_view.RES_SHOP"
}

### gui.Scaleform.daapi.view.lobby.storage.forsell.for_sell_view.RES_SHOP.hasStyleIcon

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (cls, size, styleID)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.lobby.storage.forsell.for_sell_view.RES_SHOP"
}

### gui.Scaleform.daapi.view.lobby.storage.forsell.for_sell_view.RES_SHOP.hasVehicleIcon

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (cls, size, name)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.lobby.storage.forsell.for_sell_view.RES_SHOP"
}

### gui.Scaleform.daapi.view.lobby.storage.forsell.for_sell_view.STORE_CONSTANTS

- Type: class
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "attribute_count": 64, 
  "attribute_names": [
    "ACTION_CARD_NORMAL_SELECT_FRAME_LABEL", 
    "ACTION_CARD_SMALL_SELECT_FRAME_LABEL", 
    "ACTION_EMPTY_LINKAGE", 
    "ALL_FILTER_NAME", 
    "ALL_KIND_FIT", 
    "ARMOR_PIERCING_CR_SHELL", 
    "ARMOR_PIERCING_SHELL", 
    "AT_SPG_FILTER_NAME", 
    "BATTLE_BOOSTER", 
    "BATTLE_BOOSTER_FILTER_VO_CLASS", 
    "BROCKEN_EXTRA_NAME", 
    "CHASSIS_MODULE_NAME", 
    "CREW_BOOKS", 
    "CREW_BOOK_FILTER_VO_CLASS", 
    "CURRENT_VEHICLE_ARTEFACT_FIT", 
    "CURRENT_VEHICLE_SHELL_FIT", 
    "ENGINE_MODULE_NAME", 
    "EQUIPMENT", 
    "EXT_FIT_ITEMS_FILTERS_VO_CLASS", 
    "FIT_ITEMS_FILTERS_VO_CLASS", 
    "FOR_BROCHURE_FIT", 
    "FOR_CREW_BOOK_FIT", 
    "FOR_CREW_FIT", 
    "FOR_EQUIPMENT_FIT", 
    "FOR_GUIDE_FIT", 
    "FOR_PERSONAL_BOOK_FIT", 
    "GUN_MODULE_NAME", 
    "HEAVY_TANK_FILTER_NAME", 
    "HIGH_EXPLOSIVE_SHELL", 
    "HOLLOW_CHARGE_SHELL", 
    "ICON_SIZE_LARGE", 
    "ICON_SIZE_MEDIUM", 
    "ICON_SIZE_SMALL", 
    "INVENTORY", 
    "INVENTORY_VEHICLE_SHELL_FIT", 
    "IN_HANGAR_EXTRA_NAME", 
    "LIGHT_TANK_FILTER_NAME", 
    "LOCKED_EXTRA_NAME", 
    "MEDIUM_TANK_FILTER_NAME", 
    "MODULE", 
    "MY_VEHICLES_ARTEFACT_FIT", 
    "MY_VEHICLES_SHELL_FIT", 
    "ON_VEHICLE_EXTRA_NAME", 
    "OPTIONAL_DEVICE", 
    "OTHER_VEHICLES_ARTEFACT_FIT", 
    "OTHER_VEHICLES_SHELL_FIT", 
    "PREMIUM_IGR_EXTRA_NAME", 
    "RADIO_MODULE_NAME", 
    "RENTALS_EXTRA_NAME", 
    "RESTORE_VEHICLE", 
    "SHELL", 
    "SHOP", 
    "SHOP_VEHICLES_FILTERS_VO_CLASS", 
    "SPG_FILTER_NAME", 
    "STORE", 
    "STORE_ACTIONS", 
    "TRADE_IN_VEHICLE", 
    "TURRET_MODULE_NAME", 
    "VEHICLE", 
    "VEHICLES_FILTERS_VO_CLASS"
  ], 
  "bases": [
    "__builtin__.object"
  ]
}

### gui.Scaleform.daapi.view.lobby.storage.forsell.for_sell_view.StorageCategoryForSellView

- Type: class
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "attribute_count": 19, 
  "attribute_names": [
    "_StorageCategoryForSellView__onCacheResync", 
    "_StorageCategoryForSellView__onSellModule", 
    "_StorageCategoryForSellView__updateUI", 
    "_buildItems", 
    "_createDataProvider", 
    "_dispose", 
    "_getItemSortKey", 
    "_getItemTypeID", 
    "_getRequestCriteria", 
    "_getVO", 
    "_getVoList", 
    "_populate", 
    "navigateToStore", 
    "selectAll", 
    "selectItem", 
    "sellAll", 
    "sellItem"
  ], 
  "bases": [
    "gui.Scaleform.daapi.view.meta.StorageCategoryForSellViewMeta.StorageCategoryForSellViewMeta"
  ]
}

### gui.Scaleform.daapi.view.lobby.storage.forsell.for_sell_view.StorageCategoryForSellView._StorageCategoryForSellView__onCacheResync

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, *args)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.lobby.storage.forsell.for_sell_view.StorageCategoryForSellView"
}

### gui.Scaleform.daapi.view.lobby.storage.forsell.for_sell_view.StorageCategoryForSellView._StorageCategoryForSellView__onSellModule

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, event)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.lobby.storage.forsell.for_sell_view.StorageCategoryForSellView"
}

### gui.Scaleform.daapi.view.lobby.storage.forsell.for_sell_view.StorageCategoryForSellView._StorageCategoryForSellView__updateUI

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.lobby.storage.forsell.for_sell_view.StorageCategoryForSellView"
}

### gui.Scaleform.daapi.view.lobby.storage.forsell.for_sell_view.StorageCategoryForSellView._buildItems

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.lobby.storage.forsell.for_sell_view.StorageCategoryForSellView"
}

### gui.Scaleform.daapi.view.lobby.storage.forsell.for_sell_view.StorageCategoryForSellView._createDataProvider

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.lobby.storage.forsell.for_sell_view.StorageCategoryForSellView"
}

### gui.Scaleform.daapi.view.lobby.storage.forsell.for_sell_view.StorageCategoryForSellView._dispose

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.lobby.storage.forsell.for_sell_view.StorageCategoryForSellView"
}

### gui.Scaleform.daapi.view.lobby.storage.forsell.for_sell_view.StorageCategoryForSellView._getItemSortKey

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, item)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.lobby.storage.forsell.for_sell_view.StorageCategoryForSellView"
}

### gui.Scaleform.daapi.view.lobby.storage.forsell.for_sell_view.StorageCategoryForSellView._getItemTypeID

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.lobby.storage.forsell.for_sell_view.StorageCategoryForSellView"
}

### gui.Scaleform.daapi.view.lobby.storage.forsell.for_sell_view.StorageCategoryForSellView._getRequestCriteria

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, invVehicles)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.lobby.storage.forsell.for_sell_view.StorageCategoryForSellView"
}

### gui.Scaleform.daapi.view.lobby.storage.forsell.for_sell_view.StorageCategoryForSellView._getVO

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, item)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.lobby.storage.forsell.for_sell_view.StorageCategoryForSellView"
}

### gui.Scaleform.daapi.view.lobby.storage.forsell.for_sell_view.StorageCategoryForSellView._getVoList

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.lobby.storage.forsell.for_sell_view.StorageCategoryForSellView"
}

### gui.Scaleform.daapi.view.lobby.storage.forsell.for_sell_view.StorageCategoryForSellView._populate

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.lobby.storage.forsell.for_sell_view.StorageCategoryForSellView"
}

### gui.Scaleform.daapi.view.lobby.storage.forsell.for_sell_view.StorageCategoryForSellView.navigateToStore

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.lobby.storage.forsell.for_sell_view.StorageCategoryForSellView"
}

### gui.Scaleform.daapi.view.lobby.storage.forsell.for_sell_view.StorageCategoryForSellView.selectAll

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, isSelected)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.lobby.storage.forsell.for_sell_view.StorageCategoryForSellView"
}

### gui.Scaleform.daapi.view.lobby.storage.forsell.for_sell_view.StorageCategoryForSellView.selectItem

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, itemId, _)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.lobby.storage.forsell.for_sell_view.StorageCategoryForSellView"
}

### gui.Scaleform.daapi.view.lobby.storage.forsell.for_sell_view.StorageCategoryForSellView.sellAll

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.lobby.storage.forsell.for_sell_view.StorageCategoryForSellView"
}

### gui.Scaleform.daapi.view.lobby.storage.forsell.for_sell_view.StorageCategoryForSellView.sellItem

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, itemId)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.lobby.storage.forsell.for_sell_view.StorageCategoryForSellView"
}

### gui.Scaleform.daapi.view.lobby.storage.forsell.for_sell_view.StorageCategoryForSellViewMeta

- Type: class
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "attribute_count": 8, 
  "attribute_names": [
    "as_initS", 
    "navigateToStore", 
    "selectAll", 
    "selectItem", 
    "sellAll", 
    "sellItem"
  ], 
  "bases": [
    "gui.Scaleform.daapi.view.lobby.storage.category_view.InventoryCategoryView"
  ]
}

### gui.Scaleform.daapi.view.lobby.storage.forsell.for_sell_view.StorageCategoryForSellViewMeta.as_initS

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, data)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.lobby.storage.forsell.for_sell_view.StorageCategoryForSellViewMeta"
}

### gui.Scaleform.daapi.view.lobby.storage.forsell.for_sell_view.StorageCategoryForSellViewMeta.navigateToStore

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.lobby.storage.forsell.for_sell_view.StorageCategoryForSellViewMeta"
}

### gui.Scaleform.daapi.view.lobby.storage.forsell.for_sell_view.StorageCategoryForSellViewMeta.selectAll

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, isSelected)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.lobby.storage.forsell.for_sell_view.StorageCategoryForSellViewMeta"
}

### gui.Scaleform.daapi.view.lobby.storage.forsell.for_sell_view.StorageCategoryForSellViewMeta.selectItem

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, itemId, isSelected)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.lobby.storage.forsell.for_sell_view.StorageCategoryForSellViewMeta"
}

### gui.Scaleform.daapi.view.lobby.storage.forsell.for_sell_view.StorageCategoryForSellViewMeta.sellAll

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.lobby.storage.forsell.for_sell_view.StorageCategoryForSellViewMeta"
}

### gui.Scaleform.daapi.view.lobby.storage.forsell.for_sell_view.StorageCategoryForSellViewMeta.sellItem

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, itemId)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.lobby.storage.forsell.for_sell_view.StorageCategoryForSellViewMeta"
}

### gui.Scaleform.daapi.view.lobby.storage.forsell.for_sell_view.StorageDataProvider

- Type: class
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "attribute_count": 7, 
  "attribute_names": [
    "buildList", 
    "collection", 
    "emptyItem", 
    "fini"
  ], 
  "bases": [
    "gui.Scaleform.framework.entities.DAAPIDataProvider.DAAPIDataProvider"
  ]
}

### gui.Scaleform.daapi.view.lobby.storage.forsell.for_sell_view.StorageDataProvider.buildList

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, itemsVoList)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.lobby.storage.forsell.for_sell_view.StorageDataProvider"
}

### gui.Scaleform.daapi.view.lobby.storage.forsell.for_sell_view.StorageDataProvider.collection

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.Scaleform.daapi.view.lobby.storage.forsell.for_sell_view.StorageDataProvider"
}

### gui.Scaleform.daapi.view.lobby.storage.forsell.for_sell_view.StorageDataProvider.emptyItem

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.lobby.storage.forsell.for_sell_view.StorageDataProvider"
}

### gui.Scaleform.daapi.view.lobby.storage.forsell.for_sell_view.StorageDataProvider.fini

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.lobby.storage.forsell.for_sell_view.StorageDataProvider"
}

### gui.Scaleform.daapi.view.lobby.storage.forsell.for_sell_view.VERSION

- Type: constant
- Evidence Levels: CONFIRMED

**Representation:**

1

**Attributes and Metadata (JSON):**

{
  "value_type": "__builtin__.int"
}

### gui.Scaleform.daapi.view.lobby.storage.forsell.for_sell_view._SelectableDataProvider

- Type: class
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "attribute_count": 18, 
  "attribute_names": [
    "_SelectableDataProvider__createVO", 
    "_SelectableDataProvider__getOriginalItemPrice", 
    "_SelectableDataProvider__updateSelectedSet", 
    "_createCache", 
    "_refreshItemsByIndexes", 
    "_refreshSingleItem", 
    "buildList", 
    "collection", 
    "fini", 
    "getSelectedItemsCount", 
    "getTotalPrice", 
    "isAllSelected", 
    "selectAll", 
    "toggleItem", 
    "writeCache"
  ], 
  "bases": [
    "gui.Scaleform.daapi.view.lobby.storage.category_view.StorageDataProvider"
  ]
}

### gui.Scaleform.daapi.view.lobby.storage.forsell.for_sell_view._SelectableDataProvider._SelectableDataProvider__createVO

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, item)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.lobby.storage.forsell.for_sell_view._SelectableDataProvider"
}

### gui.Scaleform.daapi.view.lobby.storage.forsell.for_sell_view._SelectableDataProvider._SelectableDataProvider__getOriginalItemPrice

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, item)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.lobby.storage.forsell.for_sell_view._SelectableDataProvider"
}

### gui.Scaleform.daapi.view.lobby.storage.forsell.for_sell_view._SelectableDataProvider._SelectableDataProvider__updateSelectedSet

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, itemVO)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.lobby.storage.forsell.for_sell_view._SelectableDataProvider"
}

### gui.Scaleform.daapi.view.lobby.storage.forsell.for_sell_view._SelectableDataProvider._createCache

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.lobby.storage.forsell.for_sell_view._SelectableDataProvider"
}

### gui.Scaleform.daapi.view.lobby.storage.forsell.for_sell_view._SelectableDataProvider._refreshItemsByIndexes

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, indexes, voItems)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.lobby.storage.forsell.for_sell_view._SelectableDataProvider"
}

### gui.Scaleform.daapi.view.lobby.storage.forsell.for_sell_view._SelectableDataProvider._refreshSingleItem

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, index, itemVO)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.lobby.storage.forsell.for_sell_view._SelectableDataProvider"
}

### gui.Scaleform.daapi.view.lobby.storage.forsell.for_sell_view._SelectableDataProvider.buildList

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, itemsVoList)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.lobby.storage.forsell.for_sell_view._SelectableDataProvider"
}

### gui.Scaleform.daapi.view.lobby.storage.forsell.for_sell_view._SelectableDataProvider.collection

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.Scaleform.daapi.view.lobby.storage.forsell.for_sell_view._SelectableDataProvider"
}

### gui.Scaleform.daapi.view.lobby.storage.forsell.for_sell_view._SelectableDataProvider.fini

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.lobby.storage.forsell.for_sell_view._SelectableDataProvider"
}

### gui.Scaleform.daapi.view.lobby.storage.forsell.for_sell_view._SelectableDataProvider.getSelectedItemsCount

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.lobby.storage.forsell.for_sell_view._SelectableDataProvider"
}

### gui.Scaleform.daapi.view.lobby.storage.forsell.for_sell_view._SelectableDataProvider.getTotalPrice

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.lobby.storage.forsell.for_sell_view._SelectableDataProvider"
}

### gui.Scaleform.daapi.view.lobby.storage.forsell.for_sell_view._SelectableDataProvider.isAllSelected

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.lobby.storage.forsell.for_sell_view._SelectableDataProvider"
}

### gui.Scaleform.daapi.view.lobby.storage.forsell.for_sell_view._SelectableDataProvider.selectAll

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, isSelected)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.lobby.storage.forsell.for_sell_view._SelectableDataProvider"
}

### gui.Scaleform.daapi.view.lobby.storage.forsell.for_sell_view._SelectableDataProvider.toggleItem

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, itemID)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.lobby.storage.forsell.for_sell_view._SelectableDataProvider"
}

### gui.Scaleform.daapi.view.lobby.storage.forsell.for_sell_view._SelectableDataProvider.writeCache

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.lobby.storage.forsell.for_sell_view._SelectableDataProvider"
}

### gui.Scaleform.daapi.view.lobby.storage.forsell.for_sell_view._StorageForSellCache

- Type: class
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "attribute_count": 11, 
  "attribute_names": [
    "_getCache", 
    "_setCache", 
    "clear", 
    "get", 
    "set"
  ], 
  "bases": [
    "helpers.local_cache.FileLocalCache"
  ]
}

### gui.Scaleform.daapi.view.lobby.storage.forsell.for_sell_view._StorageForSellCache._getCache

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.lobby.storage.forsell.for_sell_view._StorageForSellCache"
}

### gui.Scaleform.daapi.view.lobby.storage.forsell.for_sell_view._StorageForSellCache._setCache

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, data)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.lobby.storage.forsell.for_sell_view._StorageForSellCache"
}

### gui.Scaleform.daapi.view.lobby.storage.forsell.for_sell_view._StorageForSellCache.clear

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.lobby.storage.forsell.for_sell_view._StorageForSellCache"
}

### gui.Scaleform.daapi.view.lobby.storage.forsell.for_sell_view._StorageForSellCache.get

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.lobby.storage.forsell.for_sell_view._StorageForSellCache"
}

### gui.Scaleform.daapi.view.lobby.storage.forsell.for_sell_view._StorageForSellCache.set

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, itemsIDs)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.lobby.storage.forsell.for_sell_view._StorageForSellCache"
}

### gui.Scaleform.daapi.view.lobby.storage.forsell.for_sell_view._sortKey

- Type: function
- Evidence Levels: CONFIRMED
- Signature: (item)

**Attributes and Metadata (JSON):**

{
  "callable": true
}

### gui.Scaleform.daapi.view.lobby.storage.forsell.for_sell_view.createStorageDefVO

- Type: function
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "callable": true
}

### gui.Scaleform.daapi.view.lobby.storage.forsell.for_sell_view.getAccountDatabaseID

- Type: function
- Evidence Levels: CONFIRMED
- Signature: ()

**Attributes and Metadata (JSON):**

{
  "callable": true
}

### gui.Scaleform.daapi.view.lobby.storage.forsell.for_sell_view.getItemPricesVO

- Type: function
- Evidence Levels: CONFIRMED
- Signature: (*itemPrices)

**Attributes and Metadata (JSON):**

{
  "callable": true
}

### gui.Scaleform.daapi.view.lobby.storage.forsell.for_sell_view.getShopURL

- Type: function
- Evidence Levels: CONFIRMED
- Signature: ()

**Attributes and Metadata (JSON):**

{
  "callable": true
}

### gui.Scaleform.daapi.view.lobby.storage.forsell.for_sell_view.getStorageItemDescr

- Type: function
- Evidence Levels: CONFIRMED
- Signature: (item)

**Attributes and Metadata (JSON):**

{
  "callable": true
}

### gui.Scaleform.daapi.view.lobby.storage.forsell.for_sell_view.getStorageItemIcon

- Type: function
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "callable": true
}

### gui.Scaleform.daapi.view.lobby.storage.forsell.for_sell_view.getStorageItemName

- Type: function
- Evidence Levels: CONFIRMED
- Signature: (item)

**Attributes and Metadata (JSON):**

{
  "callable": true
}

### gui.Scaleform.daapi.view.lobby.storage.forsell.for_sell_view.getStorageShellsData

- Type: function
- Evidence Levels: CONFIRMED
- Signature: (*args, **kwargs)

**Attributes and Metadata (JSON):**

{
  "callable": true
}

### gui.Scaleform.daapi.view.lobby.storage.forsell.for_sell_view.parseIntCompactDescr

- Type: function
- Evidence Levels: CONFIRMED
- Signature: (compactDescr)

**Attributes and Metadata (JSON):**

{
  "callable": true
}

### gui.Scaleform.daapi.view.lobby.storage.forsell.for_sell_view.showSellDialog

- Type: function
- Evidence Levels: CONFIRMED
- Signature: (*args, **kwargs)

**Attributes and Metadata (JSON):**

{
  "callable": true
}

### gui.Scaleform.daapi.view.lobby.storage.forsell.for_sell_view.showShop

- Type: function
- Evidence Levels: CONFIRMED
- Signature: (*args, **kwargs)

**Attributes and Metadata (JSON):**

{
  "callable": true
}

## Relationships

- gui.Scaleform.daapi.view.lobby.storage.forsell.for_sell_view.ItemSellSpec - **INHERITS** -> __builtin__.tuple (Runtime class __bases__)
- gui.Scaleform.daapi.view.lobby.storage.forsell.for_sell_view.ItemSellSpec - **DECLARES_PROPERTY** -> gui.Scaleform.daapi.view.lobby.storage.forsell.for_sell_view.ItemSellSpec.count (Runtime property descriptor)
- gui.Scaleform.daapi.view.lobby.storage.forsell.for_sell_view.ItemSellSpec - **DECLARES_PROPERTY** -> gui.Scaleform.daapi.view.lobby.storage.forsell.for_sell_view.ItemSellSpec.intCD (Runtime property descriptor)
- gui.Scaleform.daapi.view.lobby.storage.forsell.for_sell_view.ItemSellSpec - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.lobby.storage.forsell.for_sell_view.ItemSellSpec._make (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.storage.forsell.for_sell_view.ItemSellSpec - **DECLARES_PROPERTY** -> gui.Scaleform.daapi.view.lobby.storage.forsell.for_sell_view.ItemSellSpec.typeIdx (Runtime property descriptor)
- gui.Scaleform.daapi.view.lobby.storage.forsell.for_sell_view.ItemSellSpec - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.lobby.storage.forsell.for_sell_view.ItemSellSpec._replace (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.storage.forsell.for_sell_view.ItemSellSpec - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.lobby.storage.forsell.for_sell_view.ItemSellSpec._asdict (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.storage.forsell.for_sell_view._StorageForSellCache - **INHERITS** -> helpers.local_cache.FileLocalCache (Runtime class __bases__)
- gui.Scaleform.daapi.view.lobby.storage.forsell.for_sell_view._StorageForSellCache - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.lobby.storage.forsell.for_sell_view._StorageForSellCache.set (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.storage.forsell.for_sell_view._StorageForSellCache - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.lobby.storage.forsell.for_sell_view._StorageForSellCache.get (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.storage.forsell.for_sell_view._StorageForSellCache - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.lobby.storage.forsell.for_sell_view._StorageForSellCache.clear (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.storage.forsell.for_sell_view._StorageForSellCache - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.lobby.storage.forsell.for_sell_view._StorageForSellCache._getCache (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.storage.forsell.for_sell_view._StorageForSellCache - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.lobby.storage.forsell.for_sell_view._StorageForSellCache._setCache (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.storage.forsell.for_sell_view.STORE_CONSTANTS - **INHERITS** -> __builtin__.object (Runtime class __bases__)
- gui.Scaleform.daapi.view.lobby.storage.forsell.for_sell_view.FileLocalCache - **INHERITS** -> __builtin__.object (Runtime class __bases__)
- gui.Scaleform.daapi.view.lobby.storage.forsell.for_sell_view.FileLocalCache - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.lobby.storage.forsell.for_sell_view.FileLocalCache._onRead (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.storage.forsell.for_sell_view.FileLocalCache - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.lobby.storage.forsell.for_sell_view.FileLocalCache.read (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.storage.forsell.for_sell_view.FileLocalCache - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.lobby.storage.forsell.for_sell_view.FileLocalCache.clear (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.storage.forsell.for_sell_view.FileLocalCache - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.lobby.storage.forsell.for_sell_view.FileLocalCache.write (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.storage.forsell.for_sell_view.FileLocalCache - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.lobby.storage.forsell.for_sell_view.FileLocalCache._buildLocalCachePath (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.storage.forsell.for_sell_view.FileLocalCache - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.lobby.storage.forsell.for_sell_view.FileLocalCache._getCache (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.storage.forsell.for_sell_view.FileLocalCache - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.lobby.storage.forsell.for_sell_view.FileLocalCache._setCache (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.storage.forsell.for_sell_view - **IMPORTS** -> gui.shared.gui_items.items_actions.factory (Runtime module namespace reference)
- gui.Scaleform.daapi.view.lobby.storage.forsell.for_sell_view.CONTEXT_MENU_HANDLER_TYPE - **INHERITS** -> __builtin__.object (Runtime class __bases__)
- gui.Scaleform.daapi.view.lobby.storage.forsell.for_sell_view.StorageDataProvider - **INHERITS** -> gui.Scaleform.framework.entities.DAAPIDataProvider.DAAPIDataProvider (Runtime class __bases__)
- gui.Scaleform.daapi.view.lobby.storage.forsell.for_sell_view.StorageDataProvider - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.lobby.storage.forsell.for_sell_view.StorageDataProvider.fini (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.storage.forsell.for_sell_view.StorageDataProvider - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.lobby.storage.forsell.for_sell_view.StorageDataProvider.buildList (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.storage.forsell.for_sell_view.StorageDataProvider - **DECLARES_PROPERTY** -> gui.Scaleform.daapi.view.lobby.storage.forsell.for_sell_view.StorageDataProvider.collection (Runtime property descriptor)
- gui.Scaleform.daapi.view.lobby.storage.forsell.for_sell_view.StorageDataProvider - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.lobby.storage.forsell.for_sell_view.StorageDataProvider.emptyItem (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.storage.forsell.for_sell_view - **IMPORTS** -> nations (Runtime module namespace reference)
- gui.Scaleform.daapi.view.lobby.storage.forsell.for_sell_view.StorageCategoryForSellView - **INHERITS** -> gui.Scaleform.daapi.view.meta.StorageCategoryForSellViewMeta.StorageCategoryForSellViewMeta (Runtime class __bases__)
- gui.Scaleform.daapi.view.lobby.storage.forsell.for_sell_view.StorageCategoryForSellView - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.lobby.storage.forsell.for_sell_view.StorageCategoryForSellView.selectAll (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.storage.forsell.for_sell_view.StorageCategoryForSellView - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.lobby.storage.forsell.for_sell_view.StorageCategoryForSellView._StorageCategoryForSellView__onSellModule (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.storage.forsell.for_sell_view.StorageCategoryForSellView - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.lobby.storage.forsell.for_sell_view.StorageCategoryForSellView._populate (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.storage.forsell.for_sell_view.StorageCategoryForSellView - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.lobby.storage.forsell.for_sell_view.StorageCategoryForSellView._getItemTypeID (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.storage.forsell.for_sell_view.StorageCategoryForSellView - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.lobby.storage.forsell.for_sell_view.StorageCategoryForSellView._dispose (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.storage.forsell.for_sell_view.StorageCategoryForSellView - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.lobby.storage.forsell.for_sell_view.StorageCategoryForSellView._createDataProvider (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.storage.forsell.for_sell_view.StorageCategoryForSellView - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.lobby.storage.forsell.for_sell_view.StorageCategoryForSellView._StorageCategoryForSellView__onCacheResync (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.storage.forsell.for_sell_view.StorageCategoryForSellView - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.lobby.storage.forsell.for_sell_view.StorageCategoryForSellView.navigateToStore (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.storage.forsell.for_sell_view.StorageCategoryForSellView - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.lobby.storage.forsell.for_sell_view.StorageCategoryForSellView._buildItems (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.storage.forsell.for_sell_view.StorageCategoryForSellView - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.lobby.storage.forsell.for_sell_view.StorageCategoryForSellView.selectItem (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.storage.forsell.for_sell_view.StorageCategoryForSellView - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.lobby.storage.forsell.for_sell_view.StorageCategoryForSellView.sellAll (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.storage.forsell.for_sell_view.StorageCategoryForSellView - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.lobby.storage.forsell.for_sell_view.StorageCategoryForSellView._StorageCategoryForSellView__updateUI (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.storage.forsell.for_sell_view.StorageCategoryForSellView - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.lobby.storage.forsell.for_sell_view.StorageCategoryForSellView._getItemSortKey (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.storage.forsell.for_sell_view.StorageCategoryForSellView - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.lobby.storage.forsell.for_sell_view.StorageCategoryForSellView._getVO (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.storage.forsell.for_sell_view.StorageCategoryForSellView - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.lobby.storage.forsell.for_sell_view.StorageCategoryForSellView._getVoList (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.storage.forsell.for_sell_view.StorageCategoryForSellView - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.lobby.storage.forsell.for_sell_view.StorageCategoryForSellView.sellItem (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.storage.forsell.for_sell_view.StorageCategoryForSellView - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.lobby.storage.forsell.for_sell_view.StorageCategoryForSellView._getRequestCriteria (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.storage.forsell.for_sell_view.GUI_ITEM_TYPE - **INHERITS** -> shared_utils.CONST_CONTAINER (Runtime class __bases__)
- gui.Scaleform.daapi.view.lobby.storage.forsell.for_sell_view.RES_SHOP - **INHERITS** -> __builtin__.object (Runtime class __bases__)
- gui.Scaleform.daapi.view.lobby.storage.forsell.for_sell_view.RES_SHOP - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.lobby.storage.forsell.for_sell_view.RES_SHOP.getBoosterIcon (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.storage.forsell.for_sell_view.RES_SHOP - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.lobby.storage.forsell.for_sell_view.RES_SHOP.hasVehicleIcon (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.storage.forsell.for_sell_view.RES_SHOP - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.lobby.storage.forsell.for_sell_view.RES_SHOP.getModuleIcon (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.storage.forsell.for_sell_view.RES_SHOP - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.lobby.storage.forsell.for_sell_view.RES_SHOP.getShellIcon (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.storage.forsell.for_sell_view.RES_SHOP - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.lobby.storage.forsell.for_sell_view.RES_SHOP.getNationFlagIcon (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.storage.forsell.for_sell_view.RES_SHOP - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.lobby.storage.forsell.for_sell_view.RES_SHOP.hasStyleIcon (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.storage.forsell.for_sell_view.RES_SHOP - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.lobby.storage.forsell.for_sell_view.RES_SHOP.getArtefactIcon (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.storage.forsell.for_sell_view.RES_SHOP - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.lobby.storage.forsell.for_sell_view.RES_SHOP.hasShellIcon (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.storage.forsell.for_sell_view.RES_SHOP - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.lobby.storage.forsell.for_sell_view.RES_SHOP.getStyleIcon (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.storage.forsell.for_sell_view.EVENT_BUS_SCOPE - **INHERITS** -> __builtin__.object (Runtime class __bases__)
- gui.Scaleform.daapi.view.lobby.storage.forsell.for_sell_view.REQ_CRITERIA - **INHERITS** -> __builtin__.object (Runtime class __bases__)
- gui.Scaleform.daapi.view.lobby.storage.forsell.for_sell_view.REQ_CRITERIA - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.lobby.storage.forsell.for_sell_view.REQ_CRITERIA.TYPE_CRITERIA (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.storage.forsell.for_sell_view.REQ_CRITERIA - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.lobby.storage.forsell.for_sell_view.REQ_CRITERIA.CREW_ITEM (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.storage.forsell.for_sell_view.REQ_CRITERIA - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.lobby.storage.forsell.for_sell_view.REQ_CRITERIA.EQUIPMENT (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.storage.forsell.for_sell_view.REQ_CRITERIA - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.lobby.storage.forsell.for_sell_view.REQ_CRITERIA.MENTORING_LICENSE (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.storage.forsell.for_sell_view.REQ_CRITERIA - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.lobby.storage.forsell.for_sell_view.REQ_CRITERIA.EMPTY (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.storage.forsell.for_sell_view.REQ_CRITERIA - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.lobby.storage.forsell.for_sell_view.REQ_CRITERIA.ARTEFACT (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.storage.forsell.for_sell_view.REQ_CRITERIA - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.lobby.storage.forsell.for_sell_view.REQ_CRITERIA.INVENTORY_OR_UNLOCKED (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.storage.forsell.for_sell_view.REQ_CRITERIA - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.lobby.storage.forsell.for_sell_view.REQ_CRITERIA.NONE (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.storage.forsell.for_sell_view.REQ_CRITERIA - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.lobby.storage.forsell.for_sell_view.REQ_CRITERIA.SHELL (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.storage.forsell.for_sell_view.REQ_CRITERIA - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.lobby.storage.forsell.for_sell_view.REQ_CRITERIA.UNLOCKED (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.storage.forsell.for_sell_view.REQ_CRITERIA - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.lobby.storage.forsell.for_sell_view.REQ_CRITERIA.BATTLE_BOOSTER (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.storage.forsell.for_sell_view.REQ_CRITERIA - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.lobby.storage.forsell.for_sell_view.REQ_CRITERIA.ITEM_TYPES_NAMES (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.storage.forsell.for_sell_view.REQ_CRITERIA - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.lobby.storage.forsell.for_sell_view.REQ_CRITERIA.CUSTOM (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.storage.forsell.for_sell_view.REQ_CRITERIA - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.lobby.storage.forsell.for_sell_view.REQ_CRITERIA.SECRET (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.storage.forsell.for_sell_view.REQ_CRITERIA - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.lobby.storage.forsell.for_sell_view.REQ_CRITERIA.DISCLOSABLE (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.storage.forsell.for_sell_view.REQ_CRITERIA - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.lobby.storage.forsell.for_sell_view.REQ_CRITERIA.CUSTOMIZATION (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.storage.forsell.for_sell_view.REQ_CRITERIA - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.lobby.storage.forsell.for_sell_view.REQ_CRITERIA.RECERTIFICATION_FORM (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.storage.forsell.for_sell_view.REQ_CRITERIA - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.lobby.storage.forsell.for_sell_view.REQ_CRITERIA.DISCOUNT_SELL (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.storage.forsell.for_sell_view.REQ_CRITERIA - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.lobby.storage.forsell.for_sell_view.REQ_CRITERIA.COLLECTIBLE (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.storage.forsell.for_sell_view.REQ_CRITERIA - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.lobby.storage.forsell.for_sell_view.REQ_CRITERIA.IN_CD_LIST (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.storage.forsell.for_sell_view.REQ_CRITERIA - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.lobby.storage.forsell.for_sell_view.REQ_CRITERIA.RECRUIT (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.storage.forsell.for_sell_view.REQ_CRITERIA - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.lobby.storage.forsell.for_sell_view.REQ_CRITERIA.NATIONS (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.storage.forsell.for_sell_view.REQ_CRITERIA - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.lobby.storage.forsell.for_sell_view.REQ_CRITERIA.IN_OWNERSHIP (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.storage.forsell.for_sell_view.REQ_CRITERIA - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.lobby.storage.forsell.for_sell_view.REQ_CRITERIA.INVENTORY (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.storage.forsell.for_sell_view.REQ_CRITERIA - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.lobby.storage.forsell.for_sell_view.REQ_CRITERIA.REMOVABLE (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.storage.forsell.for_sell_view.REQ_CRITERIA - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.lobby.storage.forsell.for_sell_view.REQ_CRITERIA.VEHICLE (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.storage.forsell.for_sell_view.REQ_CRITERIA - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.lobby.storage.forsell.for_sell_view.REQ_CRITERIA.DISCOUNT_BUY (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.storage.forsell.for_sell_view.REQ_CRITERIA - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.lobby.storage.forsell.for_sell_view.REQ_CRITERIA.TANKMAN (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.storage.forsell.for_sell_view.REQ_CRITERIA - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.lobby.storage.forsell.for_sell_view.REQ_CRITERIA.BADGE (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.storage.forsell.for_sell_view.REQ_CRITERIA - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.lobby.storage.forsell.for_sell_view.REQ_CRITERIA.HIDDEN (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.storage.forsell.for_sell_view.REQ_CRITERIA - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.lobby.storage.forsell.for_sell_view.REQ_CRITERIA.ALL (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.storage.forsell.for_sell_view.REQ_CRITERIA - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.lobby.storage.forsell.for_sell_view.REQ_CRITERIA.INNATION_IDS (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.storage.forsell.for_sell_view.REQ_CRITERIA - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.lobby.storage.forsell.for_sell_view.REQ_CRITERIA.ITEM_TYPES (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.storage.forsell.for_sell_view.REQ_CRITERIA - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.lobby.storage.forsell.for_sell_view.REQ_CRITERIA.OPTIONAL_DEVICE (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.storage.forsell.for_sell_view.REQ_CRITERIA - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.lobby.storage.forsell.for_sell_view.REQ_CRITERIA.CREW_SKINS (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.storage.forsell.for_sell_view.REQ_CRITERIA - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.lobby.storage.forsell.for_sell_view.REQ_CRITERIA.DEMOUNT_KIT (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.storage.forsell.for_sell_view.REQ_CRITERIA - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.lobby.storage.forsell.for_sell_view.REQ_CRITERIA.BOOSTER (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.storage.forsell.for_sell_view._SelectableDataProvider - **INHERITS** -> gui.Scaleform.daapi.view.lobby.storage.category_view.StorageDataProvider (Runtime class __bases__)
- gui.Scaleform.daapi.view.lobby.storage.forsell.for_sell_view._SelectableDataProvider - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.lobby.storage.forsell.for_sell_view._SelectableDataProvider.selectAll (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.storage.forsell.for_sell_view._SelectableDataProvider - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.lobby.storage.forsell.for_sell_view._SelectableDataProvider._createCache (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.storage.forsell.for_sell_view._SelectableDataProvider - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.lobby.storage.forsell.for_sell_view._SelectableDataProvider.toggleItem (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.storage.forsell.for_sell_view._SelectableDataProvider - **DECLARES_PROPERTY** -> gui.Scaleform.daapi.view.lobby.storage.forsell.for_sell_view._SelectableDataProvider.collection (Runtime property descriptor)
- gui.Scaleform.daapi.view.lobby.storage.forsell.for_sell_view._SelectableDataProvider - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.lobby.storage.forsell.for_sell_view._SelectableDataProvider.fini (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.storage.forsell.for_sell_view._SelectableDataProvider - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.lobby.storage.forsell.for_sell_view._SelectableDataProvider._SelectableDataProvider__updateSelectedSet (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.storage.forsell.for_sell_view._SelectableDataProvider - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.lobby.storage.forsell.for_sell_view._SelectableDataProvider.getSelectedItemsCount (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.storage.forsell.for_sell_view._SelectableDataProvider - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.lobby.storage.forsell.for_sell_view._SelectableDataProvider._SelectableDataProvider__getOriginalItemPrice (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.storage.forsell.for_sell_view._SelectableDataProvider - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.lobby.storage.forsell.for_sell_view._SelectableDataProvider.isAllSelected (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.storage.forsell.for_sell_view._SelectableDataProvider - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.lobby.storage.forsell.for_sell_view._SelectableDataProvider.getTotalPrice (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.storage.forsell.for_sell_view._SelectableDataProvider - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.lobby.storage.forsell.for_sell_view._SelectableDataProvider.buildList (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.storage.forsell.for_sell_view._SelectableDataProvider - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.lobby.storage.forsell.for_sell_view._SelectableDataProvider._refreshItemsByIndexes (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.storage.forsell.for_sell_view._SelectableDataProvider - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.lobby.storage.forsell.for_sell_view._SelectableDataProvider.writeCache (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.storage.forsell.for_sell_view._SelectableDataProvider - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.lobby.storage.forsell.for_sell_view._SelectableDataProvider._SelectableDataProvider__createVO (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.storage.forsell.for_sell_view._SelectableDataProvider - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.lobby.storage.forsell.for_sell_view._SelectableDataProvider._refreshSingleItem (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.storage.forsell.for_sell_view.Money - **INHERITS** -> __builtin__.object (Runtime class __bases__)
- gui.Scaleform.daapi.view.lobby.storage.forsell.for_sell_view.Money - **DECLARES_PROPERTY** -> gui.Scaleform.daapi.view.lobby.storage.forsell.for_sell_view.Money.gold (Runtime property descriptor)
- gui.Scaleform.daapi.view.lobby.storage.forsell.for_sell_view.Money - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.lobby.storage.forsell.for_sell_view.Money.getShortage (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.storage.forsell.for_sell_view.Money - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.lobby.storage.forsell.for_sell_view.Money.replace (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.storage.forsell.for_sell_view.Money - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.lobby.storage.forsell.for_sell_view.Money._setValue (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.storage.forsell.for_sell_view.Money - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.lobby.storage.forsell.for_sell_view.Money.apply (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.storage.forsell.for_sell_view.Money - **DECLARES_PROPERTY** -> gui.Scaleform.daapi.view.lobby.storage.forsell.for_sell_view.Money.eventCoin (Runtime property descriptor)
- gui.Scaleform.daapi.view.lobby.storage.forsell.for_sell_view.Money - **DECLARES_PROPERTY** -> gui.Scaleform.daapi.view.lobby.storage.forsell.for_sell_view.Money.equipCoin (Runtime property descriptor)
- gui.Scaleform.daapi.view.lobby.storage.forsell.for_sell_view.Money - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.lobby.storage.forsell.for_sell_view.Money.iterallitems (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.storage.forsell.for_sell_view.Money - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.lobby.storage.forsell.for_sell_view.Money.getNegative (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.storage.forsell.for_sell_view.Money - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.lobby.storage.forsell.for_sell_view.Money.toMoneyTuple (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.storage.forsell.for_sell_view.Money - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.lobby.storage.forsell.for_sell_view.Money.hasMoney (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.storage.forsell.for_sell_view.Money - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.lobby.storage.forsell.for_sell_view.Money.get (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.storage.forsell.for_sell_view.Money - **DECLARES_PROPERTY** -> gui.Scaleform.daapi.view.lobby.storage.forsell.for_sell_view.Money.bpcoin (Runtime property descriptor)
- gui.Scaleform.daapi.view.lobby.storage.forsell.for_sell_view.Money - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.lobby.storage.forsell.for_sell_view.Money.replaceAll (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.storage.forsell.for_sell_view.Money - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.lobby.storage.forsell.for_sell_view.Money.iteritems (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.storage.forsell.for_sell_view.Money - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.lobby.storage.forsell.for_sell_view.Money.copy (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.storage.forsell.for_sell_view.Money - **DECLARES_PROPERTY** -> gui.Scaleform.daapi.view.lobby.storage.forsell.for_sell_view.Money.crystal (Runtime property descriptor)
- gui.Scaleform.daapi.view.lobby.storage.forsell.for_sell_view.Money - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.lobby.storage.forsell.for_sell_view.Money._Money__getCurrenciesIterator (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.storage.forsell.for_sell_view.Money - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.lobby.storage.forsell.for_sell_view.Money.getPositive (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.storage.forsell.for_sell_view.Money - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.lobby.storage.forsell.for_sell_view.Money.toAbs (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.storage.forsell.for_sell_view.Money - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.lobby.storage.forsell.for_sell_view.Money.getCurrency (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.storage.forsell.for_sell_view.Money - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.lobby.storage.forsell.for_sell_view.Money.isDefined (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.storage.forsell.for_sell_view.Money - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.lobby.storage.forsell.for_sell_view.Money.makeFromMoneyTuple (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.storage.forsell.for_sell_view.Money - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.lobby.storage.forsell.for_sell_view.Money.makeMoney (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.storage.forsell.for_sell_view.Money - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.lobby.storage.forsell.for_sell_view.Money.isCompound (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.storage.forsell.for_sell_view.Money - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.lobby.storage.forsell.for_sell_view.Money.extractMoneyDict (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.storage.forsell.for_sell_view.Money - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.lobby.storage.forsell.for_sell_view.Money._Money__convert (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.storage.forsell.for_sell_view.Money - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.lobby.storage.forsell.for_sell_view.Money.isSet (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.storage.forsell.for_sell_view.Money - **DECLARES_PROPERTY** -> gui.Scaleform.daapi.view.lobby.storage.forsell.for_sell_view.Money.currencies (Runtime property descriptor)
- gui.Scaleform.daapi.view.lobby.storage.forsell.for_sell_view.Money - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.lobby.storage.forsell.for_sell_view.Money.exchange (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.storage.forsell.for_sell_view.Money - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.lobby.storage.forsell.for_sell_view.Money.makeFrom (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.storage.forsell.for_sell_view.Money - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.lobby.storage.forsell.for_sell_view.Money.isCurrencyDefined (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.storage.forsell.for_sell_view.Money - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.lobby.storage.forsell.for_sell_view.Money._copy (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.storage.forsell.for_sell_view.Money - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.lobby.storage.forsell.for_sell_view.Money.toNonNegative (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.storage.forsell.for_sell_view.Money - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.lobby.storage.forsell.for_sell_view.Money.toDictsList (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.storage.forsell.for_sell_view.Money - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.lobby.storage.forsell.for_sell_view.Money.toSignDict (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.storage.forsell.for_sell_view.Money - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.lobby.storage.forsell.for_sell_view.Money.getSetCurrencies (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.storage.forsell.for_sell_view.Money - **DECLARES_PROPERTY** -> gui.Scaleform.daapi.view.lobby.storage.forsell.for_sell_view.Money.credits (Runtime property descriptor)
- gui.Scaleform.daapi.view.lobby.storage.forsell.for_sell_view.Money - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.lobby.storage.forsell.for_sell_view.Money.items (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.storage.forsell.for_sell_view.Money - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.lobby.storage.forsell.for_sell_view.Money.toDict (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.storage.forsell.for_sell_view.Money - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.lobby.storage.forsell.for_sell_view.Money.getSignValue (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.storage.forsell.for_sell_view - **IMPORTS** -> gui.shared.events (Runtime module namespace reference)
- gui.Scaleform.daapi.view.lobby.storage.forsell.for_sell_view.StorageCategoryForSellViewMeta - **INHERITS** -> gui.Scaleform.daapi.view.lobby.storage.category_view.InventoryCategoryView (Runtime class __bases__)
- gui.Scaleform.daapi.view.lobby.storage.forsell.for_sell_view.StorageCategoryForSellViewMeta - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.lobby.storage.forsell.for_sell_view.StorageCategoryForSellViewMeta.selectAll (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.storage.forsell.for_sell_view.StorageCategoryForSellViewMeta - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.lobby.storage.forsell.for_sell_view.StorageCategoryForSellViewMeta.as_initS (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.storage.forsell.for_sell_view.StorageCategoryForSellViewMeta - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.lobby.storage.forsell.for_sell_view.StorageCategoryForSellViewMeta.selectItem (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.storage.forsell.for_sell_view.StorageCategoryForSellViewMeta - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.lobby.storage.forsell.for_sell_view.StorageCategoryForSellViewMeta.sellItem (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.storage.forsell.for_sell_view.StorageCategoryForSellViewMeta - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.lobby.storage.forsell.for_sell_view.StorageCategoryForSellViewMeta.navigateToStore (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.storage.forsell.for_sell_view.StorageCategoryForSellViewMeta - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.lobby.storage.forsell.for_sell_view.StorageCategoryForSellViewMeta.sellAll (Runtime class dictionary)