# web.web_client_api.shop.stock

- **Source:** REPL
- **Source Status:** CONFIRMED
- **Topic:** Client-Server Communication
- **Identifier:** REPL://module/web.web_client_api.shop.stock
- **Objects:** 181
- **Updated:** 2026-12-02 11:23:45

## Objects

### web.web_client_api.shop.stock

- Type: module
- Evidence Levels: CONFIRMED

**Representation:**

scripts/client/web/web_client_api/shop/stock.pyc

**Attributes and Metadata (JSON):**

{
  "attribute_count": 50, 
  "attribute_names": [
    "Field", 
    "GUI_ITEM_TYPE", 
    "ID_IN_LIST", 
    "IGoodiesCache", 
    "IItemsCache", 
    "IdInListCriteria", 
    "ItemPrice", 
    "ItemsWebApiMixin", 
    "Money", 
    "PredicateCondition", 
    "R", 
    "REQ_CRITERIA", 
    "RequestCriteria", 
    "ShopCrewCriteria", 
    "ShopItemType", 
    "SoftException", 
    "W2CSchema", 
    "WeakMethodProxy", 
    "_GUI_ITEMS_TYPE_MAP", 
    "_GetItemByCdSchema", 
    "_GetItemsByCdSchema", 
    "_GetItemsSchema", 
    "_ITEMS_CRITERIA_MAP", 
    "_InstalledEnhancements", 
    "_InventoryEnhancements", 
    "_PremiumPack", 
    "_SHOP_CUSTOMIZATION_TYPES", 
    "_SHOP_ITEM_TYPE_MAP", 
    "_parseCriteriaSpec", 
    "absolute_import", 
    "backport", 
    "basestring", 
    "dependency", 
    "formatters", 
    "getAllRecruitsInfo", 
    "getTypeOfCompactDescr", 
    "itertools", 
    "makeTankman", 
    "namedtuple", 
    "partial", 
    "typing", 
    "viewitems", 
    "viewvalues", 
    "w2c"
  ]
}

**Additional Topics:** Equipment and Consumables, Store and Purchases

### web.web_client_api.shop.stock.Field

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

### web.web_client_api.shop.stock.Field.hasType

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "web.web_client_api.shop.stock.Field"
}

**Additional Topics:** Equipment and Consumables, Store and Purchases

### web.web_client_api.shop.stock.Field.hasValidator

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "web.web_client_api.shop.stock.Field"
}

**Additional Topics:** Equipment and Consumables, Store and Purchases

### web.web_client_api.shop.stock.GUI_ITEM_TYPE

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

**Additional Topics:** Equipment and Consumables, Store and Purchases

### web.web_client_api.shop.stock.ID_IN_LIST

- Type: function
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "callable": true
}

**Additional Topics:** Equipment and Consumables, Store and Purchases

### web.web_client_api.shop.stock.IGoodiesCache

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

### web.web_client_api.shop.stock.IGoodiesCache.clear

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "web.web_client_api.shop.stock.IGoodiesCache"
}

**Additional Topics:** Store and Purchases, Equipment and Consumables

### web.web_client_api.shop.stock.IGoodiesCache.fini

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "web.web_client_api.shop.stock.IGoodiesCache"
}

**Additional Topics:** Store and Purchases, Equipment and Consumables

### web.web_client_api.shop.stock.IGoodiesCache.getDemountKit

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "web.web_client_api.shop.stock.IGoodiesCache"
}

**Additional Topics:** Store and Purchases, Equipment and Consumables

### web.web_client_api.shop.stock.IGoodiesCache.getDemountKits

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "web.web_client_api.shop.stock.IGoodiesCache"
}

**Additional Topics:** Store and Purchases, Equipment and Consumables

### web.web_client_api.shop.stock.IGoodiesCache.getDiscount

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, discoutID)

**Attributes and Metadata (JSON):**

{
  "owner_class": "web.web_client_api.shop.stock.IGoodiesCache"
}

**Additional Topics:** Store and Purchases, Equipment and Consumables

### web.web_client_api.shop.stock.IGoodiesCache.getDiscounts

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "web.web_client_api.shop.stock.IGoodiesCache"
}

**Additional Topics:** Store and Purchases, Equipment and Consumables

### web.web_client_api.shop.stock.IGoodiesCache.getGoodie

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, goodieID)

**Attributes and Metadata (JSON):**

{
  "owner_class": "web.web_client_api.shop.stock.IGoodiesCache"
}

**Additional Topics:** Store and Purchases, Equipment and Consumables

### web.web_client_api.shop.stock.IGoodiesCache.getGoodieByID

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, goodieID)

**Attributes and Metadata (JSON):**

{
  "owner_class": "web.web_client_api.shop.stock.IGoodiesCache"
}

**Additional Topics:** Store and Purchases, Equipment and Consumables

### web.web_client_api.shop.stock.IGoodiesCache.getItemByTargetValue

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, targetValue)

**Attributes and Metadata (JSON):**

{
  "owner_class": "web.web_client_api.shop.stock.IGoodiesCache"
}

**Additional Topics:** Store and Purchases, Equipment and Consumables

### web.web_client_api.shop.stock.IGoodiesCache.getMentoringLicense

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "web.web_client_api.shop.stock.IGoodiesCache"
}

**Additional Topics:** Store and Purchases, Equipment and Consumables

### web.web_client_api.shop.stock.IGoodiesCache.getMentoringLicenses

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "web.web_client_api.shop.stock.IGoodiesCache"
}

**Additional Topics:** Store and Purchases, Equipment and Consumables

### web.web_client_api.shop.stock.IGoodiesCache.getRecertificationForm

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "web.web_client_api.shop.stock.IGoodiesCache"
}

**Additional Topics:** Store and Purchases, Equipment and Consumables

### web.web_client_api.shop.stock.IGoodiesCache.getRecertificationForms

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "web.web_client_api.shop.stock.IGoodiesCache"
}

**Additional Topics:** Store and Purchases, Equipment and Consumables

### web.web_client_api.shop.stock.IGoodiesCache.init

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "web.web_client_api.shop.stock.IGoodiesCache"
}

**Additional Topics:** Store and Purchases, Equipment and Consumables

### web.web_client_api.shop.stock.IItemsCache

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

### web.web_client_api.shop.stock.IItemsCache.compatVehiclesCache

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "web.web_client_api.shop.stock.IItemsCache"
}

**Additional Topics:** Equipment and Consumables, Store and Purchases, Vehicles

### web.web_client_api.shop.stock.IItemsCache.fini

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "web.web_client_api.shop.stock.IItemsCache"
}

**Additional Topics:** Equipment and Consumables, Store and Purchases

### web.web_client_api.shop.stock.IItemsCache.init

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "web.web_client_api.shop.stock.IItemsCache"
}

**Additional Topics:** Equipment and Consumables, Store and Purchases

### web.web_client_api.shop.stock.IItemsCache.items

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "web.web_client_api.shop.stock.IItemsCache"
}

**Additional Topics:** Equipment and Consumables, Store and Purchases

### web.web_client_api.shop.stock.IItemsCache.onDisconnected

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "web.web_client_api.shop.stock.IItemsCache"
}

**Additional Topics:** Equipment and Consumables, Store and Purchases

### web.web_client_api.shop.stock.IItemsCache.update

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "web.web_client_api.shop.stock.IItemsCache"
}

**Additional Topics:** Equipment and Consumables, Store and Purchases

### web.web_client_api.shop.stock.IItemsCache.waitForSync

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "web.web_client_api.shop.stock.IItemsCache"
}

**Additional Topics:** Equipment and Consumables, Store and Purchases

### web.web_client_api.shop.stock.IdInListCriteria

- Type: class
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "attribute_count": 3, 
  "attribute_names": [], 
  "bases": [
    "gui.shared.utils.requesters.ItemsRequester.RequestCriteria"
  ]
}

**Additional Topics:** Equipment and Consumables, Store and Purchases

### web.web_client_api.shop.stock.ItemPrice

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

**Additional Topics:** Equipment and Consumables, Store and Purchases

### web.web_client_api.shop.stock.ItemPrice.defPrice

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "web.web_client_api.shop.stock.ItemPrice"
}

**Additional Topics:** Equipment and Consumables, Store and Purchases

### web.web_client_api.shop.stock.ItemPrice.getActionPrc

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "web.web_client_api.shop.stock.ItemPrice"
}

**Additional Topics:** Equipment and Consumables, Store and Purchases

### web.web_client_api.shop.stock.ItemPrice.getActionPrcAsMoney

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "web.web_client_api.shop.stock.ItemPrice"
}

**Additional Topics:** Equipment and Consumables, Store and Purchases

### web.web_client_api.shop.stock.ItemPrice.getCurrency

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "web.web_client_api.shop.stock.ItemPrice"
}

**Additional Topics:** Equipment and Consumables, Progression and Economy, Store and Purchases

### web.web_client_api.shop.stock.ItemPrice.isActionPrice

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "web.web_client_api.shop.stock.ItemPrice"
}

**Additional Topics:** Equipment and Consumables, Store and Purchases

### web.web_client_api.shop.stock.ItemPrice.isDefined

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "web.web_client_api.shop.stock.ItemPrice"
}

**Additional Topics:** Equipment and Consumables, Store and Purchases

### web.web_client_api.shop.stock.ItemPrice.price

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "web.web_client_api.shop.stock.ItemPrice"
}

**Additional Topics:** Equipment and Consumables, Store and Purchases

### web.web_client_api.shop.stock.ItemsWebApiMixin

- Type: class
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "attribute_count": 22, 
  "attribute_names": [
    "_ItemsWebApiMixin__collectBoosters", 
    "_ItemsWebApiMixin__collectCrew", 
    "_ItemsWebApiMixin__collectGuiItems", 
    "_ItemsWebApiMixin__collectInstalledEnhancements", 
    "_ItemsWebApiMixin__collectInventoryEnhancements", 
    "_ItemsWebApiMixin__collectItems", 
    "_ItemsWebApiMixin__collectPremiumPacks", 
    "_ItemsWebApiMixin__getCompatVehicles", 
    "_ItemsWebApiMixin__getFittedVehicles", 
    "_ItemsWebApiMixin__getFormatter", 
    "_ItemsWebApiMixin__getItemByCD", 
    "_ItemsWebApiMixin__goodiesCache", 
    "_ItemsWebApiMixin__itemsCache", 
    "_ItemsWebApiMixin__makeFormatterKey", 
    "getItemByCD", 
    "getItems", 
    "getItemsByCD"
  ], 
  "bases": [
    "__builtin__.object"
  ]
}

**Additional Topics:** Equipment and Consumables, Store and Purchases

### web.web_client_api.shop.stock.ItemsWebApiMixin._ItemsWebApiMixin__collectBoosters

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, criteria)

**Attributes and Metadata (JSON):**

{
  "owner_class": "web.web_client_api.shop.stock.ItemsWebApiMixin"
}

**Additional Topics:** Equipment and Consumables, Store and Purchases

### web.web_client_api.shop.stock.ItemsWebApiMixin._ItemsWebApiMixin__collectCrew

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, criteria)

**Attributes and Metadata (JSON):**

{
  "owner_class": "web.web_client_api.shop.stock.ItemsWebApiMixin"
}

**Additional Topics:** Crew and Skills, Equipment and Consumables, Store and Purchases

### web.web_client_api.shop.stock.ItemsWebApiMixin._ItemsWebApiMixin__collectGuiItems

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, itemType, criteria)

**Attributes and Metadata (JSON):**

{
  "owner_class": "web.web_client_api.shop.stock.ItemsWebApiMixin"
}

**Additional Topics:** Equipment and Consumables, Store and Purchases

### web.web_client_api.shop.stock.ItemsWebApiMixin._ItemsWebApiMixin__collectInstalledEnhancements

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "web.web_client_api.shop.stock.ItemsWebApiMixin"
}

**Additional Topics:** Equipment and Consumables, Store and Purchases

### web.web_client_api.shop.stock.ItemsWebApiMixin._ItemsWebApiMixin__collectInventoryEnhancements

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "web.web_client_api.shop.stock.ItemsWebApiMixin"
}

**Additional Topics:** Equipment and Consumables, Store and Purchases

### web.web_client_api.shop.stock.ItemsWebApiMixin._ItemsWebApiMixin__collectItems

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, itemType, criteria)

**Attributes and Metadata (JSON):**

{
  "owner_class": "web.web_client_api.shop.stock.ItemsWebApiMixin"
}

**Additional Topics:** Equipment and Consumables, Store and Purchases

### web.web_client_api.shop.stock.ItemsWebApiMixin._ItemsWebApiMixin__collectPremiumPacks

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "web.web_client_api.shop.stock.ItemsWebApiMixin"
}

**Additional Topics:** Store and Purchases, Equipment and Consumables

### web.web_client_api.shop.stock.ItemsWebApiMixin._ItemsWebApiMixin__getCompatVehicles

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, itemType, itemID)

**Attributes and Metadata (JSON):**

{
  "owner_class": "web.web_client_api.shop.stock.ItemsWebApiMixin"
}

**Additional Topics:** Equipment and Consumables, Store and Purchases, Vehicles

### web.web_client_api.shop.stock.ItemsWebApiMixin._ItemsWebApiMixin__getFittedVehicles

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, itemType, itemID)

**Attributes and Metadata (JSON):**

{
  "owner_class": "web.web_client_api.shop.stock.ItemsWebApiMixin"
}

**Additional Topics:** Equipment and Consumables, Store and Purchases, Vehicles

### web.web_client_api.shop.stock.ItemsWebApiMixin._ItemsWebApiMixin__getFormatter

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, itemType, criteria)

**Attributes and Metadata (JSON):**

{
  "owner_class": "web.web_client_api.shop.stock.ItemsWebApiMixin"
}

**Additional Topics:** Equipment and Consumables, Store and Purchases

### web.web_client_api.shop.stock.ItemsWebApiMixin._ItemsWebApiMixin__getItemByCD

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "web.web_client_api.shop.stock.ItemsWebApiMixin"
}

**Additional Topics:** Equipment and Consumables, Store and Purchases

### web.web_client_api.shop.stock.ItemsWebApiMixin._ItemsWebApiMixin__makeFormatterKey

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, itemType, criteria)

**Attributes and Metadata (JSON):**

{
  "owner_class": "web.web_client_api.shop.stock.ItemsWebApiMixin"
}

**Additional Topics:** Equipment and Consumables, Store and Purchases

### web.web_client_api.shop.stock.ItemsWebApiMixin.getItemByCD

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (*args, **kwargs)

**Attributes and Metadata (JSON):**

{
  "owner_class": "web.web_client_api.shop.stock.ItemsWebApiMixin"
}

**Additional Topics:** Equipment and Consumables, Store and Purchases

### web.web_client_api.shop.stock.ItemsWebApiMixin.getItems

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (*args, **kwargs)

**Attributes and Metadata (JSON):**

{
  "owner_class": "web.web_client_api.shop.stock.ItemsWebApiMixin"
}

**Additional Topics:** Equipment and Consumables, Store and Purchases

### web.web_client_api.shop.stock.ItemsWebApiMixin.getItemsByCD

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (*args, **kwargs)

**Attributes and Metadata (JSON):**

{
  "owner_class": "web.web_client_api.shop.stock.ItemsWebApiMixin"
}

**Additional Topics:** Equipment and Consumables, Store and Purchases

### web.web_client_api.shop.stock.Money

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

**Additional Topics:** Equipment and Consumables, Store and Purchases

### web.web_client_api.shop.stock.Money._Money__convert

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, function, other)

**Attributes and Metadata (JSON):**

{
  "owner_class": "web.web_client_api.shop.stock.Money"
}

**Additional Topics:** Equipment and Consumables, Store and Purchases

### web.web_client_api.shop.stock.Money._Money__getCurrenciesIterator

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "web.web_client_api.shop.stock.Money"
}

**Additional Topics:** Equipment and Consumables, Store and Purchases

### web.web_client_api.shop.stock.Money._copy

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (cls, **values)

**Attributes and Metadata (JSON):**

{
  "owner_class": "web.web_client_api.shop.stock.Money"
}

**Additional Topics:** Equipment and Consumables, Store and Purchases

### web.web_client_api.shop.stock.Money._setValue

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (cls, values, currency, value)

**Attributes and Metadata (JSON):**

{
  "owner_class": "web.web_client_api.shop.stock.Money"
}

**Additional Topics:** Equipment and Consumables, Store and Purchases

### web.web_client_api.shop.stock.Money.apply

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, formatter)

**Attributes and Metadata (JSON):**

{
  "owner_class": "web.web_client_api.shop.stock.Money"
}

**Additional Topics:** Equipment and Consumables, Store and Purchases

### web.web_client_api.shop.stock.Money.bpcoin

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "web.web_client_api.shop.stock.Money"
}

**Additional Topics:** Equipment and Consumables, Store and Purchases

### web.web_client_api.shop.stock.Money.copy

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "web.web_client_api.shop.stock.Money"
}

**Additional Topics:** Equipment and Consumables, Store and Purchases

### web.web_client_api.shop.stock.Money.credits

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "web.web_client_api.shop.stock.Money"
}

**Additional Topics:** Equipment and Consumables, Progression and Economy, Store and Purchases

### web.web_client_api.shop.stock.Money.crystal

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "web.web_client_api.shop.stock.Money"
}

**Additional Topics:** Equipment and Consumables, Store and Purchases

### web.web_client_api.shop.stock.Money.currencies

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "web.web_client_api.shop.stock.Money"
}

**Additional Topics:** Equipment and Consumables, Store and Purchases

### web.web_client_api.shop.stock.Money.equipCoin

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "web.web_client_api.shop.stock.Money"
}

**Additional Topics:** Equipment and Consumables, Store and Purchases

### web.web_client_api.shop.stock.Money.eventCoin

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "web.web_client_api.shop.stock.Money"
}

**Additional Topics:** Equipment and Consumables, Events and Handlers, Store and Purchases

### web.web_client_api.shop.stock.Money.exchange

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "web.web_client_api.shop.stock.Money"
}

**Additional Topics:** Equipment and Consumables, Store and Purchases

### web.web_client_api.shop.stock.Money.extractMoneyDict

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (cls, data)

**Attributes and Metadata (JSON):**

{
  "owner_class": "web.web_client_api.shop.stock.Money"
}

**Additional Topics:** Equipment and Consumables, Store and Purchases

### web.web_client_api.shop.stock.Money.get

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "web.web_client_api.shop.stock.Money"
}

**Additional Topics:** Equipment and Consumables, Store and Purchases

### web.web_client_api.shop.stock.Money.getCurrency

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "web.web_client_api.shop.stock.Money"
}

**Additional Topics:** Equipment and Consumables, Progression and Economy, Store and Purchases

### web.web_client_api.shop.stock.Money.getNegative

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "web.web_client_api.shop.stock.Money"
}

**Additional Topics:** Equipment and Consumables, Store and Purchases

### web.web_client_api.shop.stock.Money.getPositive

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "web.web_client_api.shop.stock.Money"
}

**Additional Topics:** Equipment and Consumables, Store and Purchases

### web.web_client_api.shop.stock.Money.getSetCurrencies

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "web.web_client_api.shop.stock.Money"
}

**Additional Topics:** Equipment and Consumables, Store and Purchases

### web.web_client_api.shop.stock.Money.getShortage

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, price)

**Attributes and Metadata (JSON):**

{
  "owner_class": "web.web_client_api.shop.stock.Money"
}

**Additional Topics:** Equipment and Consumables, Store and Purchases

### web.web_client_api.shop.stock.Money.getSignValue

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, currency)

**Attributes and Metadata (JSON):**

{
  "owner_class": "web.web_client_api.shop.stock.Money"
}

**Additional Topics:** Equipment and Consumables, Store and Purchases

### web.web_client_api.shop.stock.Money.gold

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "web.web_client_api.shop.stock.Money"
}

**Additional Topics:** Equipment and Consumables, Store and Purchases

### web.web_client_api.shop.stock.Money.hasMoney

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (cls, data)

**Attributes and Metadata (JSON):**

{
  "owner_class": "web.web_client_api.shop.stock.Money"
}

**Additional Topics:** Equipment and Consumables, Store and Purchases

### web.web_client_api.shop.stock.Money.isCompound

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "web.web_client_api.shop.stock.Money"
}

**Additional Topics:** Equipment and Consumables, Store and Purchases

### web.web_client_api.shop.stock.Money.isCurrencyDefined

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, currency)

**Attributes and Metadata (JSON):**

{
  "owner_class": "web.web_client_api.shop.stock.Money"
}

**Additional Topics:** Equipment and Consumables, Progression and Economy, Store and Purchases

### web.web_client_api.shop.stock.Money.isDefined

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "web.web_client_api.shop.stock.Money"
}

**Additional Topics:** Equipment and Consumables, Store and Purchases

### web.web_client_api.shop.stock.Money.isSet

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, currency)

**Attributes and Metadata (JSON):**

{
  "owner_class": "web.web_client_api.shop.stock.Money"
}

**Additional Topics:** Equipment and Consumables, Store and Purchases

### web.web_client_api.shop.stock.Money.items

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "web.web_client_api.shop.stock.Money"
}

**Additional Topics:** Equipment and Consumables, Store and Purchases

### web.web_client_api.shop.stock.Money.iterallitems

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "web.web_client_api.shop.stock.Money"
}

**Additional Topics:** Equipment and Consumables, Store and Purchases

### web.web_client_api.shop.stock.Money.iteritems

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "web.web_client_api.shop.stock.Money"
}

**Additional Topics:** Equipment and Consumables, Store and Purchases

### web.web_client_api.shop.stock.Money.makeFrom

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (cls, currency, value)

**Attributes and Metadata (JSON):**

{
  "owner_class": "web.web_client_api.shop.stock.Money"
}

**Additional Topics:** Equipment and Consumables, Store and Purchases

### web.web_client_api.shop.stock.Money.makeFromMoneyTuple

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (cls, moneyTuple)

**Attributes and Metadata (JSON):**

{
  "owner_class": "web.web_client_api.shop.stock.Money"
}

**Additional Topics:** Equipment and Consumables, Store and Purchases

### web.web_client_api.shop.stock.Money.makeMoney

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (cls, data)

**Attributes and Metadata (JSON):**

{
  "owner_class": "web.web_client_api.shop.stock.Money"
}

**Additional Topics:** Equipment and Consumables, Store and Purchases

### web.web_client_api.shop.stock.Money.replace

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, currency, value)

**Attributes and Metadata (JSON):**

{
  "owner_class": "web.web_client_api.shop.stock.Money"
}

**Additional Topics:** Equipment and Consumables, Store and Purchases

### web.web_client_api.shop.stock.Money.replaceAll

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, values)

**Attributes and Metadata (JSON):**

{
  "owner_class": "web.web_client_api.shop.stock.Money"
}

**Additional Topics:** Equipment and Consumables, Store and Purchases

### web.web_client_api.shop.stock.Money.toAbs

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "web.web_client_api.shop.stock.Money"
}

**Additional Topics:** Equipment and Consumables, Store and Purchases

### web.web_client_api.shop.stock.Money.toDict

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "web.web_client_api.shop.stock.Money"
}

**Additional Topics:** Equipment and Consumables, Store and Purchases

### web.web_client_api.shop.stock.Money.toDictsList

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "web.web_client_api.shop.stock.Money"
}

**Additional Topics:** Equipment and Consumables, Store and Purchases

### web.web_client_api.shop.stock.Money.toMoneyTuple

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "web.web_client_api.shop.stock.Money"
}

**Additional Topics:** Equipment and Consumables, Store and Purchases

### web.web_client_api.shop.stock.Money.toNonNegative

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "web.web_client_api.shop.stock.Money"
}

**Additional Topics:** Equipment and Consumables, Store and Purchases

### web.web_client_api.shop.stock.Money.toSignDict

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "web.web_client_api.shop.stock.Money"
}

**Additional Topics:** Equipment and Consumables, Store and Purchases

### web.web_client_api.shop.stock.PredicateCondition

- Type: class
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "attribute_count": 6, 
  "attribute_names": [
    "getIntCDProtector", 
    "lookInInventory"
  ], 
  "bases": [
    "gui.shared.utils.requesters.ItemsRequester._CriteriaCondition"
  ]
}

**Additional Topics:** Equipment and Consumables, Store and Purchases

### web.web_client_api.shop.stock.PredicateCondition.getIntCDProtector

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "web.web_client_api.shop.stock.PredicateCondition"
}

**Additional Topics:** Equipment and Consumables, Store and Purchases

### web.web_client_api.shop.stock.PredicateCondition.lookInInventory

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "web.web_client_api.shop.stock.PredicateCondition"
}

**Additional Topics:** Equipment and Consumables, Store and Purchases

### web.web_client_api.shop.stock.R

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

**Additional Topics:** XML and Game Configuration, Equipment and Consumables, Resources and Configuration, Store and Purchases

### web.web_client_api.shop.stock.REQ_CRITERIA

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

**Additional Topics:** Equipment and Consumables, Store and Purchases

### web.web_client_api.shop.stock.REQ_CRITERIA.ALL

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "web.web_client_api.shop.stock.REQ_CRITERIA"
}

**Additional Topics:** Equipment and Consumables, Store and Purchases

### web.web_client_api.shop.stock.REQ_CRITERIA.ARTEFACT

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "web.web_client_api.shop.stock.REQ_CRITERIA"
}

**Additional Topics:** Equipment and Consumables, Store and Purchases

### web.web_client_api.shop.stock.REQ_CRITERIA.BADGE

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "web.web_client_api.shop.stock.REQ_CRITERIA"
}

**Additional Topics:** Equipment and Consumables, Store and Purchases

### web.web_client_api.shop.stock.REQ_CRITERIA.BATTLE_BOOSTER

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "web.web_client_api.shop.stock.REQ_CRITERIA"
}

**Additional Topics:** Equipment and Consumables, Battle Logic, Store and Purchases

### web.web_client_api.shop.stock.REQ_CRITERIA.BOOSTER

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "web.web_client_api.shop.stock.REQ_CRITERIA"
}

**Additional Topics:** Equipment and Consumables, Store and Purchases

### web.web_client_api.shop.stock.REQ_CRITERIA.COLLECTIBLE

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "web.web_client_api.shop.stock.REQ_CRITERIA"
}

**Additional Topics:** Equipment and Consumables, Store and Purchases

### web.web_client_api.shop.stock.REQ_CRITERIA.CREW_ITEM

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "web.web_client_api.shop.stock.REQ_CRITERIA"
}

**Additional Topics:** Crew and Skills, Equipment and Consumables, Store and Purchases

### web.web_client_api.shop.stock.REQ_CRITERIA.CREW_SKINS

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "web.web_client_api.shop.stock.REQ_CRITERIA"
}

**Additional Topics:** Crew and Skills, Equipment and Consumables, Store and Purchases

### web.web_client_api.shop.stock.REQ_CRITERIA.CUSTOM

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (predicate)

**Attributes and Metadata (JSON):**

{
  "owner_class": "web.web_client_api.shop.stock.REQ_CRITERIA"
}

**Additional Topics:** Equipment and Consumables, Store and Purchases

### web.web_client_api.shop.stock.REQ_CRITERIA.CUSTOMIZATION

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "web.web_client_api.shop.stock.REQ_CRITERIA"
}

**Additional Topics:** Vehicle Customization, Equipment and Consumables, Hangar and Garage, Store and Purchases

### web.web_client_api.shop.stock.REQ_CRITERIA.DEMOUNT_KIT

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "web.web_client_api.shop.stock.REQ_CRITERIA"
}

**Additional Topics:** Equipment and Consumables, Store and Purchases

### web.web_client_api.shop.stock.REQ_CRITERIA.DISCLOSABLE

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "web.web_client_api.shop.stock.REQ_CRITERIA"
}

**Additional Topics:** Equipment and Consumables, Store and Purchases

### web.web_client_api.shop.stock.REQ_CRITERIA.DISCOUNT_BUY

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "web.web_client_api.shop.stock.REQ_CRITERIA"
}

**Additional Topics:** Equipment and Consumables, Store and Purchases

### web.web_client_api.shop.stock.REQ_CRITERIA.DISCOUNT_SELL

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "web.web_client_api.shop.stock.REQ_CRITERIA"
}

**Additional Topics:** Equipment and Consumables, Store and Purchases

### web.web_client_api.shop.stock.REQ_CRITERIA.EMPTY

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "web.web_client_api.shop.stock.REQ_CRITERIA"
}

**Additional Topics:** Equipment and Consumables, Store and Purchases

### web.web_client_api.shop.stock.REQ_CRITERIA.EQUIPMENT

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "web.web_client_api.shop.stock.REQ_CRITERIA"
}

**Additional Topics:** Equipment and Consumables, Store and Purchases

### web.web_client_api.shop.stock.REQ_CRITERIA.HIDDEN

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "web.web_client_api.shop.stock.REQ_CRITERIA"
}

**Additional Topics:** Equipment and Consumables, Store and Purchases

### web.web_client_api.shop.stock.REQ_CRITERIA.INNATION_IDS

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (innationIDs)

**Attributes and Metadata (JSON):**

{
  "owner_class": "web.web_client_api.shop.stock.REQ_CRITERIA"
}

**Additional Topics:** Equipment and Consumables, Store and Purchases

### web.web_client_api.shop.stock.REQ_CRITERIA.INVENTORY

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "web.web_client_api.shop.stock.REQ_CRITERIA"
}

**Additional Topics:** Equipment and Consumables, Store and Purchases

### web.web_client_api.shop.stock.REQ_CRITERIA.INVENTORY_OR_UNLOCKED

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "web.web_client_api.shop.stock.REQ_CRITERIA"
}

**Additional Topics:** Equipment and Consumables, Store and Purchases

### web.web_client_api.shop.stock.REQ_CRITERIA.IN_CD_LIST

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (itemsList)

**Attributes and Metadata (JSON):**

{
  "owner_class": "web.web_client_api.shop.stock.REQ_CRITERIA"
}

**Additional Topics:** Equipment and Consumables, Store and Purchases

### web.web_client_api.shop.stock.REQ_CRITERIA.IN_OWNERSHIP

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "web.web_client_api.shop.stock.REQ_CRITERIA"
}

**Additional Topics:** Equipment and Consumables, Store and Purchases

### web.web_client_api.shop.stock.REQ_CRITERIA.ITEM_TYPES

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (*args)

**Attributes and Metadata (JSON):**

{
  "owner_class": "web.web_client_api.shop.stock.REQ_CRITERIA"
}

**Additional Topics:** Equipment and Consumables, Store and Purchases

### web.web_client_api.shop.stock.REQ_CRITERIA.ITEM_TYPES_NAMES

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (*args)

**Attributes and Metadata (JSON):**

{
  "owner_class": "web.web_client_api.shop.stock.REQ_CRITERIA"
}

**Additional Topics:** Equipment and Consumables, Store and Purchases

### web.web_client_api.shop.stock.REQ_CRITERIA.MENTORING_LICENSE

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "web.web_client_api.shop.stock.REQ_CRITERIA"
}

**Additional Topics:** Equipment and Consumables, Store and Purchases

### web.web_client_api.shop.stock.REQ_CRITERIA.NATIONS

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (nationIDs=['sweden', 'ussr', 'china', 'usa', 'uk', 'czech', 'japan', 'poland', 'italy', 'g)

**Attributes and Metadata (JSON):**

{
  "owner_class": "web.web_client_api.shop.stock.REQ_CRITERIA"
}

**Additional Topics:** Equipment and Consumables, Store and Purchases

### web.web_client_api.shop.stock.REQ_CRITERIA.NONE

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "web.web_client_api.shop.stock.REQ_CRITERIA"
}

**Additional Topics:** Equipment and Consumables, Store and Purchases

### web.web_client_api.shop.stock.REQ_CRITERIA.OPTIONAL_DEVICE

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "web.web_client_api.shop.stock.REQ_CRITERIA"
}

**Additional Topics:** Equipment and Consumables, Store and Purchases

### web.web_client_api.shop.stock.REQ_CRITERIA.RECERTIFICATION_FORM

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "web.web_client_api.shop.stock.REQ_CRITERIA"
}

**Additional Topics:** Equipment and Consumables, Store and Purchases

### web.web_client_api.shop.stock.REQ_CRITERIA.RECRUIT

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "web.web_client_api.shop.stock.REQ_CRITERIA"
}

**Additional Topics:** Equipment and Consumables, Store and Purchases

### web.web_client_api.shop.stock.REQ_CRITERIA.REMOVABLE

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "web.web_client_api.shop.stock.REQ_CRITERIA"
}

**Additional Topics:** Equipment and Consumables, Store and Purchases

### web.web_client_api.shop.stock.REQ_CRITERIA.SECRET

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "web.web_client_api.shop.stock.REQ_CRITERIA"
}

**Additional Topics:** Equipment and Consumables, Store and Purchases

### web.web_client_api.shop.stock.REQ_CRITERIA.SHELL

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "web.web_client_api.shop.stock.REQ_CRITERIA"
}

**Additional Topics:** Ballistics and Shells, Equipment and Consumables, Store and Purchases

### web.web_client_api.shop.stock.REQ_CRITERIA.TANKMAN

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "web.web_client_api.shop.stock.REQ_CRITERIA"
}

**Additional Topics:** Equipment and Consumables, Store and Purchases, Vehicles

### web.web_client_api.shop.stock.REQ_CRITERIA.TYPE_CRITERIA

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (itemsTypeID, condition)

**Attributes and Metadata (JSON):**

{
  "owner_class": "web.web_client_api.shop.stock.REQ_CRITERIA"
}

**Additional Topics:** Equipment and Consumables, Store and Purchases

### web.web_client_api.shop.stock.REQ_CRITERIA.UNLOCKED

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "web.web_client_api.shop.stock.REQ_CRITERIA"
}

**Additional Topics:** Equipment and Consumables, Store and Purchases

### web.web_client_api.shop.stock.REQ_CRITERIA.VEHICLE

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "web.web_client_api.shop.stock.REQ_CRITERIA"
}

**Additional Topics:** Equipment and Consumables, Store and Purchases, Vehicles

### web.web_client_api.shop.stock.RequestCriteria

- Type: class
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "attribute_count": 13, 
  "attribute_names": [
    "conditions", 
    "getConditions", 
    "getIntCDProtector", 
    "lookInInventory"
  ], 
  "bases": [
    "__builtin__.object"
  ]
}

**Additional Topics:** Equipment and Consumables, Missions and Objectives, Store and Purchases

### web.web_client_api.shop.stock.RequestCriteria.conditions

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "web.web_client_api.shop.stock.RequestCriteria"
}

**Additional Topics:** Equipment and Consumables, Missions and Objectives, Store and Purchases

### web.web_client_api.shop.stock.RequestCriteria.getConditions

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "web.web_client_api.shop.stock.RequestCriteria"
}

**Additional Topics:** Equipment and Consumables, Missions and Objectives, Store and Purchases

### web.web_client_api.shop.stock.RequestCriteria.getIntCDProtector

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "web.web_client_api.shop.stock.RequestCriteria"
}

**Additional Topics:** Equipment and Consumables, Missions and Objectives, Store and Purchases

### web.web_client_api.shop.stock.RequestCriteria.lookInInventory

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "web.web_client_api.shop.stock.RequestCriteria"
}

**Additional Topics:** Equipment and Consumables, Missions and Objectives, Store and Purchases

### web.web_client_api.shop.stock.ShopCrewCriteria

- Type: class
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "attribute_count": 5, 
  "attribute_names": [
    "PREMIUM"
  ], 
  "bases": [
    "__builtin__.object"
  ]
}

**Additional Topics:** Crew and Skills, Equipment and Consumables, Store and Purchases

### web.web_client_api.shop.stock.ShopCrewCriteria.PREMIUM

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "web.web_client_api.shop.stock.ShopCrewCriteria"
}

**Additional Topics:** Store and Purchases, Crew and Skills, Equipment and Consumables

### web.web_client_api.shop.stock.ShopItemType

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

### web.web_client_api.shop.stock.SoftException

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

### web.web_client_api.shop.stock.W2CSchema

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

### web.web_client_api.shop.stock.WeakMethodProxy

- Type: class
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "attribute_count": 12, 
  "attribute_names": [], 
  "bases": [
    "__builtin__.object"
  ]
}

**Additional Topics:** Equipment and Consumables, Store and Purchases

### web.web_client_api.shop.stock._GetItemByCdSchema

- Type: class
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "attribute_count": 6, 
  "attribute_names": [
    "_W2CSchemaMeta__methods", 
    "_W2CSchemaMeta__schema", 
    "cd", 
    "fields"
  ], 
  "bases": [
    "web.web_client_api.W2CSchema"
  ]
}

**Additional Topics:** Equipment and Consumables, Store and Purchases

### web.web_client_api.shop.stock._GetItemsByCdSchema

- Type: class
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "attribute_count": 6, 
  "attribute_names": [
    "_W2CSchemaMeta__methods", 
    "_W2CSchemaMeta__schema", 
    "cds", 
    "fields"
  ], 
  "bases": [
    "web.web_client_api.W2CSchema"
  ]
}

**Additional Topics:** Equipment and Consumables, Store and Purchases

### web.web_client_api.shop.stock._GetItemsSchema

- Type: class
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "attribute_count": 8, 
  "attribute_names": [
    "_W2CSchemaMeta__methods", 
    "_W2CSchemaMeta__schema", 
    "criteria", 
    "fields", 
    "id_list", 
    "type"
  ], 
  "bases": [
    "web.web_client_api.W2CSchema"
  ]
}

**Additional Topics:** Equipment and Consumables, Store and Purchases

### web.web_client_api.shop.stock._InstalledEnhancements

- Type: class
- Evidence Levels: CONFIRMED

**Documentation:**

_InstalledEnhancements(vehIntCD, enhancements)

**Attributes and Metadata (JSON):**

{
  "attribute_count": 14, 
  "attribute_names": [
    "_asdict", 
    "_fields", 
    "_make", 
    "_replace", 
    "enhancements", 
    "vehIntCD"
  ], 
  "bases": [
    "__builtin__.tuple"
  ]
}

**Additional Topics:** Equipment and Consumables, Store and Purchases

### web.web_client_api.shop.stock._InstalledEnhancements._asdict

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (t)

**Attributes and Metadata (JSON):**

{
  "owner_class": "web.web_client_api.shop.stock._InstalledEnhancements"
}

**Additional Topics:** Equipment and Consumables, Store and Purchases

### web.web_client_api.shop.stock._InstalledEnhancements._make

- Type: method
- Evidence Levels: CONFIRMED

**Documentation:**

Make a new _InstalledEnhancements object from a sequence or iterable

**Attributes and Metadata (JSON):**

{
  "owner_class": "web.web_client_api.shop.stock._InstalledEnhancements"
}

**Additional Topics:** Equipment and Consumables, Store and Purchases

### web.web_client_api.shop.stock._InstalledEnhancements._replace

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (_self, **kwds)

**Documentation:**

Return a new _InstalledEnhancements object replacing specified fields with new values

**Attributes and Metadata (JSON):**

{
  "owner_class": "web.web_client_api.shop.stock._InstalledEnhancements"
}

**Additional Topics:** Equipment and Consumables, Store and Purchases

### web.web_client_api.shop.stock._InstalledEnhancements.enhancements

- Type: property
- Evidence Levels: CONFIRMED

**Documentation:**

Alias for field number 1

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "web.web_client_api.shop.stock._InstalledEnhancements"
}

**Additional Topics:** Equipment and Consumables, Store and Purchases

### web.web_client_api.shop.stock._InstalledEnhancements.vehIntCD

- Type: property
- Evidence Levels: CONFIRMED

**Documentation:**

Alias for field number 0

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "web.web_client_api.shop.stock._InstalledEnhancements"
}

**Additional Topics:** Equipment and Consumables, Store and Purchases

### web.web_client_api.shop.stock._InventoryEnhancements

- Type: class
- Evidence Levels: CONFIRMED

**Documentation:**

_InventoryEnhancements(id, count)

**Attributes and Metadata (JSON):**

{
  "attribute_count": 14, 
  "attribute_names": [
    "_asdict", 
    "_fields", 
    "_make", 
    "_replace", 
    "count", 
    "id"
  ], 
  "bases": [
    "__builtin__.tuple"
  ]
}

**Additional Topics:** Equipment and Consumables, Store and Purchases

### web.web_client_api.shop.stock._InventoryEnhancements._asdict

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (t)

**Attributes and Metadata (JSON):**

{
  "owner_class": "web.web_client_api.shop.stock._InventoryEnhancements"
}

**Additional Topics:** Equipment and Consumables, Store and Purchases

### web.web_client_api.shop.stock._InventoryEnhancements._make

- Type: method
- Evidence Levels: CONFIRMED

**Documentation:**

Make a new _InventoryEnhancements object from a sequence or iterable

**Attributes and Metadata (JSON):**

{
  "owner_class": "web.web_client_api.shop.stock._InventoryEnhancements"
}

**Additional Topics:** Equipment and Consumables, Store and Purchases

### web.web_client_api.shop.stock._InventoryEnhancements._replace

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (_self, **kwds)

**Documentation:**

Return a new _InventoryEnhancements object replacing specified fields with new values

**Attributes and Metadata (JSON):**

{
  "owner_class": "web.web_client_api.shop.stock._InventoryEnhancements"
}

**Additional Topics:** Equipment and Consumables, Store and Purchases

### web.web_client_api.shop.stock._InventoryEnhancements.count

- Type: property
- Evidence Levels: CONFIRMED

**Documentation:**

Alias for field number 1

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "web.web_client_api.shop.stock._InventoryEnhancements"
}

**Additional Topics:** Equipment and Consumables, Store and Purchases

### web.web_client_api.shop.stock._InventoryEnhancements.id

- Type: property
- Evidence Levels: CONFIRMED

**Documentation:**

Alias for field number 0

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "web.web_client_api.shop.stock._InventoryEnhancements"
}

**Additional Topics:** Equipment and Consumables, Store and Purchases

### web.web_client_api.shop.stock._PremiumPack

- Type: class
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "attribute_count": 11, 
  "attribute_names": [
    "buyPrice", 
    "duration", 
    "id", 
    "longDescriptionSpecial", 
    "shortDescriptionSpecial", 
    "userName"
  ], 
  "bases": [
    "__builtin__.object"
  ]
}

**Additional Topics:** Store and Purchases, Equipment and Consumables

### web.web_client_api.shop.stock._PremiumPack.buyPrice

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "web.web_client_api.shop.stock._PremiumPack"
}

**Additional Topics:** Store and Purchases, Equipment and Consumables

### web.web_client_api.shop.stock._PremiumPack.duration

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "web.web_client_api.shop.stock._PremiumPack"
}

**Additional Topics:** Store and Purchases, Equipment and Consumables

### web.web_client_api.shop.stock._PremiumPack.id

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "web.web_client_api.shop.stock._PremiumPack"
}

**Additional Topics:** Store and Purchases, Equipment and Consumables

### web.web_client_api.shop.stock._PremiumPack.longDescriptionSpecial

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "web.web_client_api.shop.stock._PremiumPack"
}

**Additional Topics:** Store and Purchases, Equipment and Consumables

### web.web_client_api.shop.stock._PremiumPack.shortDescriptionSpecial

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "web.web_client_api.shop.stock._PremiumPack"
}

**Additional Topics:** Store and Purchases, Equipment and Consumables

### web.web_client_api.shop.stock._PremiumPack.userName

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "web.web_client_api.shop.stock._PremiumPack"
}

**Additional Topics:** Store and Purchases, Equipment and Consumables

### web.web_client_api.shop.stock._parseCriteriaSpec

- Type: function
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "callable": true
}

**Additional Topics:** Equipment and Consumables, Store and Purchases

### web.web_client_api.shop.stock.basestring

- Type: class
- Evidence Levels: CONFIRMED

**Documentation:**

Type basestring cannot be instantiated; it is the base for str and unicode.

**Attributes and Metadata (JSON):**

{
  "attribute_count": 2, 
  "attribute_names": [], 
  "bases": [
    "__builtin__.object"
  ]
}

**Additional Topics:** Equipment and Consumables, Localization and Text, Store and Purchases

### web.web_client_api.shop.stock.getAllRecruitsInfo

- Type: function
- Evidence Levels: CONFIRMED
- Signature: (*args, **kwargs)

**Attributes and Metadata (JSON):**

{
  "callable": true
}

**Additional Topics:** Equipment and Consumables, Store and Purchases

### web.web_client_api.shop.stock.getTypeOfCompactDescr

- Type: function
- Evidence Levels: CONFIRMED
- Signature: (compactDescr)

**Attributes and Metadata (JSON):**

{
  "callable": true
}

**Additional Topics:** Equipment and Consumables, Store and Purchases

### web.web_client_api.shop.stock.makeTankman

- Type: function
- Evidence Levels: CONFIRMED
- Signature: (crewItem)

**Attributes and Metadata (JSON):**

{
  "callable": true
}

**Additional Topics:** Equipment and Consumables, Store and Purchases, Vehicles

### web.web_client_api.shop.stock.namedtuple

- Type: function
- Evidence Levels: CONFIRMED
- Signature: (*args, **kwargs)

**Attributes and Metadata (JSON):**

{
  "callable": true
}

**Additional Topics:** Equipment and Consumables, Store and Purchases

### web.web_client_api.shop.stock.partial

- Type: class
- Evidence Levels: CONFIRMED

**Documentation:**

partial(func, *args, **keywords) - new function with partial application
    of the given arguments and keywords.

**Attributes and Metadata (JSON):**

{
  "attribute_count": 12, 
  "attribute_names": [
    "args", 
    "func", 
    "keywords"
  ], 
  "bases": [
    "__builtin__.object"
  ]
}

**Additional Topics:** Equipment and Consumables, Store and Purchases

### web.web_client_api.shop.stock.viewitems

- Type: function
- Evidence Levels: CONFIRMED
- Signature: (obj, **kwargs)

**Attributes and Metadata (JSON):**

{
  "callable": true
}

**Additional Topics:** Equipment and Consumables, User Interface, Store and Purchases

### web.web_client_api.shop.stock.viewvalues

- Type: function
- Evidence Levels: CONFIRMED
- Signature: (obj, **kwargs)

**Attributes and Metadata (JSON):**

{
  "callable": true
}

**Additional Topics:** Equipment and Consumables, User Interface, Store and Purchases

### web.web_client_api.shop.stock.w2c

- Type: function
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "callable": true
}

**Additional Topics:** Equipment and Consumables, Store and Purchases

## Relationships

- web.web_client_api.shop.stock._GetItemsSchema - **INHERITS** -> web.web_client_api.W2CSchema (Runtime class __bases__)
- web.web_client_api.shop.stock.partial - **INHERITS** -> __builtin__.object (Runtime class __bases__)
- web.web_client_api.shop.stock._InstalledEnhancements - **INHERITS** -> __builtin__.tuple (Runtime class __bases__)
- web.web_client_api.shop.stock._InstalledEnhancements - **DECLARES_METHOD** -> web.web_client_api.shop.stock._InstalledEnhancements._make (Runtime class dictionary)
- web.web_client_api.shop.stock._InstalledEnhancements - **DECLARES_PROPERTY** -> web.web_client_api.shop.stock._InstalledEnhancements.vehIntCD (Runtime property descriptor)
- web.web_client_api.shop.stock._InstalledEnhancements - **DECLARES_METHOD** -> web.web_client_api.shop.stock._InstalledEnhancements._replace (Runtime class dictionary)
- web.web_client_api.shop.stock._InstalledEnhancements - **DECLARES_METHOD** -> web.web_client_api.shop.stock._InstalledEnhancements._asdict (Runtime class dictionary)
- web.web_client_api.shop.stock._InstalledEnhancements - **DECLARES_PROPERTY** -> web.web_client_api.shop.stock._InstalledEnhancements.enhancements (Runtime property descriptor)
- web.web_client_api.shop.stock.W2CSchema - **INHERITS** -> web.web_client_api.Schema (Runtime class __bases__)
- web.web_client_api.shop.stock._PremiumPack - **INHERITS** -> __builtin__.object (Runtime class __bases__)
- web.web_client_api.shop.stock._PremiumPack - **DECLARES_PROPERTY** -> web.web_client_api.shop.stock._PremiumPack.userName (Runtime property descriptor)
- web.web_client_api.shop.stock._PremiumPack - **DECLARES_PROPERTY** -> web.web_client_api.shop.stock._PremiumPack.buyPrice (Runtime property descriptor)
- web.web_client_api.shop.stock._PremiumPack - **DECLARES_PROPERTY** -> web.web_client_api.shop.stock._PremiumPack.longDescriptionSpecial (Runtime property descriptor)
- web.web_client_api.shop.stock._PremiumPack - **DECLARES_PROPERTY** -> web.web_client_api.shop.stock._PremiumPack.duration (Runtime property descriptor)
- web.web_client_api.shop.stock._PremiumPack - **DECLARES_PROPERTY** -> web.web_client_api.shop.stock._PremiumPack.shortDescriptionSpecial (Runtime property descriptor)
- web.web_client_api.shop.stock._PremiumPack - **DECLARES_PROPERTY** -> web.web_client_api.shop.stock._PremiumPack.id (Runtime property descriptor)
- web.web_client_api.shop.stock - **IMPORTS** -> typing (Runtime module namespace reference)
- web.web_client_api.shop.stock.Field - **INHERITS** -> __builtin__.object (Runtime class __bases__)
- web.web_client_api.shop.stock.Field - **DECLARES_METHOD** -> web.web_client_api.shop.stock.Field.hasType (Runtime class dictionary)
- web.web_client_api.shop.stock.Field - **DECLARES_METHOD** -> web.web_client_api.shop.stock.Field.hasValidator (Runtime class dictionary)
- web.web_client_api.shop.stock - **IMPORTS** -> gui.impl.backport (Runtime module namespace reference)
- web.web_client_api.shop.stock.IdInListCriteria - **INHERITS** -> gui.shared.utils.requesters.ItemsRequester.RequestCriteria (Runtime class __bases__)
- web.web_client_api.shop.stock.RequestCriteria - **INHERITS** -> __builtin__.object (Runtime class __bases__)
- web.web_client_api.shop.stock.RequestCriteria - **DECLARES_METHOD** -> web.web_client_api.shop.stock.RequestCriteria.lookInInventory (Runtime class dictionary)
- web.web_client_api.shop.stock.RequestCriteria - **DECLARES_METHOD** -> web.web_client_api.shop.stock.RequestCriteria.getIntCDProtector (Runtime class dictionary)
- web.web_client_api.shop.stock.RequestCriteria - **DECLARES_METHOD** -> web.web_client_api.shop.stock.RequestCriteria.getConditions (Runtime class dictionary)
- web.web_client_api.shop.stock.RequestCriteria - **DECLARES_PROPERTY** -> web.web_client_api.shop.stock.RequestCriteria.conditions (Runtime property descriptor)
- web.web_client_api.shop.stock - **IMPORTS** -> web.web_client_api.shop.formatters (Runtime module namespace reference)
- web.web_client_api.shop.stock.SoftException - **INHERITS** -> exceptions.Exception (Runtime class __bases__)
- web.web_client_api.shop.stock.ItemsWebApiMixin - **INHERITS** -> __builtin__.object (Runtime class __bases__)
- web.web_client_api.shop.stock.ItemsWebApiMixin - **DECLARES_METHOD** -> web.web_client_api.shop.stock.ItemsWebApiMixin._ItemsWebApiMixin__getFormatter (Runtime class dictionary)
- web.web_client_api.shop.stock.ItemsWebApiMixin - **DECLARES_METHOD** -> web.web_client_api.shop.stock.ItemsWebApiMixin._ItemsWebApiMixin__collectItems (Runtime class dictionary)
- web.web_client_api.shop.stock.ItemsWebApiMixin - **DECLARES_METHOD** -> web.web_client_api.shop.stock.ItemsWebApiMixin.getItems (Runtime class dictionary)
- web.web_client_api.shop.stock.ItemsWebApiMixin - **DECLARES_METHOD** -> web.web_client_api.shop.stock.ItemsWebApiMixin._ItemsWebApiMixin__makeFormatterKey (Runtime class dictionary)
- web.web_client_api.shop.stock.ItemsWebApiMixin - **DECLARES_METHOD** -> web.web_client_api.shop.stock.ItemsWebApiMixin._ItemsWebApiMixin__collectCrew (Runtime class dictionary)
- web.web_client_api.shop.stock.ItemsWebApiMixin - **DECLARES_METHOD** -> web.web_client_api.shop.stock.ItemsWebApiMixin._ItemsWebApiMixin__getItemByCD (Runtime class dictionary)
- web.web_client_api.shop.stock.ItemsWebApiMixin - **DECLARES_METHOD** -> web.web_client_api.shop.stock.ItemsWebApiMixin._ItemsWebApiMixin__collectInstalledEnhancements (Runtime class dictionary)
- web.web_client_api.shop.stock.ItemsWebApiMixin - **DECLARES_METHOD** -> web.web_client_api.shop.stock.ItemsWebApiMixin._ItemsWebApiMixin__getFittedVehicles (Runtime class dictionary)
- web.web_client_api.shop.stock.ItemsWebApiMixin - **DECLARES_METHOD** -> web.web_client_api.shop.stock.ItemsWebApiMixin._ItemsWebApiMixin__getCompatVehicles (Runtime class dictionary)
- web.web_client_api.shop.stock.ItemsWebApiMixin - **DECLARES_METHOD** -> web.web_client_api.shop.stock.ItemsWebApiMixin._ItemsWebApiMixin__collectInventoryEnhancements (Runtime class dictionary)
- web.web_client_api.shop.stock.ItemsWebApiMixin - **DECLARES_METHOD** -> web.web_client_api.shop.stock.ItemsWebApiMixin._ItemsWebApiMixin__collectBoosters (Runtime class dictionary)
- web.web_client_api.shop.stock.ItemsWebApiMixin - **DECLARES_METHOD** -> web.web_client_api.shop.stock.ItemsWebApiMixin.getItemsByCD (Runtime class dictionary)
- web.web_client_api.shop.stock.ItemsWebApiMixin - **DECLARES_METHOD** -> web.web_client_api.shop.stock.ItemsWebApiMixin._ItemsWebApiMixin__collectGuiItems (Runtime class dictionary)
- web.web_client_api.shop.stock.ItemsWebApiMixin - **DECLARES_METHOD** -> web.web_client_api.shop.stock.ItemsWebApiMixin.getItemByCD (Runtime class dictionary)
- web.web_client_api.shop.stock.ItemsWebApiMixin - **DECLARES_METHOD** -> web.web_client_api.shop.stock.ItemsWebApiMixin._ItemsWebApiMixin__collectPremiumPacks (Runtime class dictionary)
- web.web_client_api.shop.stock.basestring - **INHERITS** -> __builtin__.object (Runtime class __bases__)
- web.web_client_api.shop.stock._GetItemsByCdSchema - **INHERITS** -> web.web_client_api.W2CSchema (Runtime class __bases__)
- web.web_client_api.shop.stock._GetItemByCdSchema - **INHERITS** -> web.web_client_api.W2CSchema (Runtime class __bases__)
- web.web_client_api.shop.stock.GUI_ITEM_TYPE - **INHERITS** -> shared_utils.CONST_CONTAINER (Runtime class __bases__)
- web.web_client_api.shop.stock.IGoodiesCache - **INHERITS** -> skeletons.gui.goodies.IBoostersStateProvider (Runtime class __bases__)
- web.web_client_api.shop.stock.IGoodiesCache - **DECLARES_METHOD** -> web.web_client_api.shop.stock.IGoodiesCache.fini (Runtime class dictionary)
- web.web_client_api.shop.stock.IGoodiesCache - **DECLARES_METHOD** -> web.web_client_api.shop.stock.IGoodiesCache.getDemountKits (Runtime class dictionary)
- web.web_client_api.shop.stock.IGoodiesCache - **DECLARES_METHOD** -> web.web_client_api.shop.stock.IGoodiesCache.clear (Runtime class dictionary)
- web.web_client_api.shop.stock.IGoodiesCache - **DECLARES_METHOD** -> web.web_client_api.shop.stock.IGoodiesCache.getRecertificationForm (Runtime class dictionary)
- web.web_client_api.shop.stock.IGoodiesCache - **DECLARES_METHOD** -> web.web_client_api.shop.stock.IGoodiesCache.getItemByTargetValue (Runtime class dictionary)
- web.web_client_api.shop.stock.IGoodiesCache - **DECLARES_METHOD** -> web.web_client_api.shop.stock.IGoodiesCache.getDiscount (Runtime class dictionary)
- web.web_client_api.shop.stock.IGoodiesCache - **DECLARES_METHOD** -> web.web_client_api.shop.stock.IGoodiesCache.getDiscounts (Runtime class dictionary)
- web.web_client_api.shop.stock.IGoodiesCache - **DECLARES_METHOD** -> web.web_client_api.shop.stock.IGoodiesCache.getDemountKit (Runtime class dictionary)
- web.web_client_api.shop.stock.IGoodiesCache - **DECLARES_METHOD** -> web.web_client_api.shop.stock.IGoodiesCache.init (Runtime class dictionary)
- web.web_client_api.shop.stock.IGoodiesCache - **DECLARES_METHOD** -> web.web_client_api.shop.stock.IGoodiesCache.getRecertificationForms (Runtime class dictionary)
- web.web_client_api.shop.stock.IGoodiesCache - **DECLARES_METHOD** -> web.web_client_api.shop.stock.IGoodiesCache.getGoodie (Runtime class dictionary)
- web.web_client_api.shop.stock.IGoodiesCache - **DECLARES_METHOD** -> web.web_client_api.shop.stock.IGoodiesCache.getMentoringLicenses (Runtime class dictionary)
- web.web_client_api.shop.stock.IGoodiesCache - **DECLARES_METHOD** -> web.web_client_api.shop.stock.IGoodiesCache.getGoodieByID (Runtime class dictionary)
- web.web_client_api.shop.stock.IGoodiesCache - **DECLARES_METHOD** -> web.web_client_api.shop.stock.IGoodiesCache.getMentoringLicense (Runtime class dictionary)
- web.web_client_api.shop.stock._InventoryEnhancements - **INHERITS** -> __builtin__.tuple (Runtime class __bases__)
- web.web_client_api.shop.stock._InventoryEnhancements - **DECLARES_PROPERTY** -> web.web_client_api.shop.stock._InventoryEnhancements.count (Runtime property descriptor)
- web.web_client_api.shop.stock._InventoryEnhancements - **DECLARES_METHOD** -> web.web_client_api.shop.stock._InventoryEnhancements._make (Runtime class dictionary)
- web.web_client_api.shop.stock._InventoryEnhancements - **DECLARES_PROPERTY** -> web.web_client_api.shop.stock._InventoryEnhancements.id (Runtime property descriptor)
- web.web_client_api.shop.stock._InventoryEnhancements - **DECLARES_METHOD** -> web.web_client_api.shop.stock._InventoryEnhancements._replace (Runtime class dictionary)
- web.web_client_api.shop.stock._InventoryEnhancements - **DECLARES_METHOD** -> web.web_client_api.shop.stock._InventoryEnhancements._asdict (Runtime class dictionary)
- web.web_client_api.shop.stock.ItemPrice - **INHERITS** -> __builtin__.object (Runtime class __bases__)
- web.web_client_api.shop.stock.ItemPrice - **DECLARES_PROPERTY** -> web.web_client_api.shop.stock.ItemPrice.price (Runtime property descriptor)
- web.web_client_api.shop.stock.ItemPrice - **DECLARES_METHOD** -> web.web_client_api.shop.stock.ItemPrice.getCurrency (Runtime class dictionary)
- web.web_client_api.shop.stock.ItemPrice - **DECLARES_METHOD** -> web.web_client_api.shop.stock.ItemPrice.isDefined (Runtime class dictionary)
- web.web_client_api.shop.stock.ItemPrice - **DECLARES_PROPERTY** -> web.web_client_api.shop.stock.ItemPrice.defPrice (Runtime property descriptor)
- web.web_client_api.shop.stock.ItemPrice - **DECLARES_METHOD** -> web.web_client_api.shop.stock.ItemPrice.getActionPrcAsMoney (Runtime class dictionary)
- web.web_client_api.shop.stock.ItemPrice - **DECLARES_METHOD** -> web.web_client_api.shop.stock.ItemPrice.getActionPrc (Runtime class dictionary)
- web.web_client_api.shop.stock.ItemPrice - **DECLARES_METHOD** -> web.web_client_api.shop.stock.ItemPrice.isActionPrice (Runtime class dictionary)
- web.web_client_api.shop.stock - **IMPORTS** -> itertools (Runtime module namespace reference)
- web.web_client_api.shop.stock.PredicateCondition - **INHERITS** -> gui.shared.utils.requesters.ItemsRequester._CriteriaCondition (Runtime class __bases__)
- web.web_client_api.shop.stock.PredicateCondition - **DECLARES_METHOD** -> web.web_client_api.shop.stock.PredicateCondition.lookInInventory (Runtime class dictionary)
- web.web_client_api.shop.stock.PredicateCondition - **DECLARES_METHOD** -> web.web_client_api.shop.stock.PredicateCondition.getIntCDProtector (Runtime class dictionary)
- web.web_client_api.shop.stock.ShopItemType - **INHERITS** -> shared_utils.CONST_CONTAINER (Runtime class __bases__)
- web.web_client_api.shop.stock.Money - **INHERITS** -> __builtin__.object (Runtime class __bases__)
- web.web_client_api.shop.stock.Money - **DECLARES_PROPERTY** -> web.web_client_api.shop.stock.Money.gold (Runtime property descriptor)
- web.web_client_api.shop.stock.Money - **DECLARES_METHOD** -> web.web_client_api.shop.stock.Money.getShortage (Runtime class dictionary)
- web.web_client_api.shop.stock.Money - **DECLARES_METHOD** -> web.web_client_api.shop.stock.Money.replace (Runtime class dictionary)
- web.web_client_api.shop.stock.Money - **DECLARES_METHOD** -> web.web_client_api.shop.stock.Money._setValue (Runtime class dictionary)
- web.web_client_api.shop.stock.Money - **DECLARES_METHOD** -> web.web_client_api.shop.stock.Money.apply (Runtime class dictionary)
- web.web_client_api.shop.stock.Money - **DECLARES_PROPERTY** -> web.web_client_api.shop.stock.Money.eventCoin (Runtime property descriptor)
- web.web_client_api.shop.stock.Money - **DECLARES_PROPERTY** -> web.web_client_api.shop.stock.Money.equipCoin (Runtime property descriptor)
- web.web_client_api.shop.stock.Money - **DECLARES_METHOD** -> web.web_client_api.shop.stock.Money.iterallitems (Runtime class dictionary)
- web.web_client_api.shop.stock.Money - **DECLARES_METHOD** -> web.web_client_api.shop.stock.Money.getNegative (Runtime class dictionary)
- web.web_client_api.shop.stock.Money - **DECLARES_METHOD** -> web.web_client_api.shop.stock.Money.toMoneyTuple (Runtime class dictionary)
- web.web_client_api.shop.stock.Money - **DECLARES_METHOD** -> web.web_client_api.shop.stock.Money.hasMoney (Runtime class dictionary)
- web.web_client_api.shop.stock.Money - **DECLARES_METHOD** -> web.web_client_api.shop.stock.Money.get (Runtime class dictionary)
- web.web_client_api.shop.stock.Money - **DECLARES_PROPERTY** -> web.web_client_api.shop.stock.Money.bpcoin (Runtime property descriptor)
- web.web_client_api.shop.stock.Money - **DECLARES_METHOD** -> web.web_client_api.shop.stock.Money.replaceAll (Runtime class dictionary)
- web.web_client_api.shop.stock.Money - **DECLARES_METHOD** -> web.web_client_api.shop.stock.Money.iteritems (Runtime class dictionary)
- web.web_client_api.shop.stock.Money - **DECLARES_METHOD** -> web.web_client_api.shop.stock.Money.copy (Runtime class dictionary)
- web.web_client_api.shop.stock.Money - **DECLARES_PROPERTY** -> web.web_client_api.shop.stock.Money.crystal (Runtime property descriptor)
- web.web_client_api.shop.stock.Money - **DECLARES_METHOD** -> web.web_client_api.shop.stock.Money._Money__getCurrenciesIterator (Runtime class dictionary)
- web.web_client_api.shop.stock.Money - **DECLARES_METHOD** -> web.web_client_api.shop.stock.Money.getPositive (Runtime class dictionary)
- web.web_client_api.shop.stock.Money - **DECLARES_METHOD** -> web.web_client_api.shop.stock.Money.toAbs (Runtime class dictionary)
- web.web_client_api.shop.stock.Money - **DECLARES_METHOD** -> web.web_client_api.shop.stock.Money.getCurrency (Runtime class dictionary)
- web.web_client_api.shop.stock.Money - **DECLARES_METHOD** -> web.web_client_api.shop.stock.Money.isDefined (Runtime class dictionary)
- web.web_client_api.shop.stock.Money - **DECLARES_METHOD** -> web.web_client_api.shop.stock.Money.makeFromMoneyTuple (Runtime class dictionary)
- web.web_client_api.shop.stock.Money - **DECLARES_METHOD** -> web.web_client_api.shop.stock.Money.makeMoney (Runtime class dictionary)
- web.web_client_api.shop.stock.Money - **DECLARES_METHOD** -> web.web_client_api.shop.stock.Money.isCompound (Runtime class dictionary)
- web.web_client_api.shop.stock.Money - **DECLARES_METHOD** -> web.web_client_api.shop.stock.Money.extractMoneyDict (Runtime class dictionary)
- web.web_client_api.shop.stock.Money - **DECLARES_METHOD** -> web.web_client_api.shop.stock.Money._Money__convert (Runtime class dictionary)
- web.web_client_api.shop.stock.Money - **DECLARES_METHOD** -> web.web_client_api.shop.stock.Money.isSet (Runtime class dictionary)
- web.web_client_api.shop.stock.Money - **DECLARES_PROPERTY** -> web.web_client_api.shop.stock.Money.currencies (Runtime property descriptor)
- web.web_client_api.shop.stock.Money - **DECLARES_METHOD** -> web.web_client_api.shop.stock.Money.exchange (Runtime class dictionary)
- web.web_client_api.shop.stock.Money - **DECLARES_METHOD** -> web.web_client_api.shop.stock.Money.makeFrom (Runtime class dictionary)
- web.web_client_api.shop.stock.Money - **DECLARES_METHOD** -> web.web_client_api.shop.stock.Money.isCurrencyDefined (Runtime class dictionary)
- web.web_client_api.shop.stock.Money - **DECLARES_METHOD** -> web.web_client_api.shop.stock.Money._copy (Runtime class dictionary)
- web.web_client_api.shop.stock.Money - **DECLARES_METHOD** -> web.web_client_api.shop.stock.Money.toNonNegative (Runtime class dictionary)
- web.web_client_api.shop.stock.Money - **DECLARES_METHOD** -> web.web_client_api.shop.stock.Money.toDictsList (Runtime class dictionary)
- web.web_client_api.shop.stock.Money - **DECLARES_METHOD** -> web.web_client_api.shop.stock.Money.toSignDict (Runtime class dictionary)
- web.web_client_api.shop.stock.Money - **DECLARES_METHOD** -> web.web_client_api.shop.stock.Money.getSetCurrencies (Runtime class dictionary)
- web.web_client_api.shop.stock.Money - **DECLARES_PROPERTY** -> web.web_client_api.shop.stock.Money.credits (Runtime property descriptor)
- web.web_client_api.shop.stock.Money - **DECLARES_METHOD** -> web.web_client_api.shop.stock.Money.items (Runtime class dictionary)
- web.web_client_api.shop.stock.Money - **DECLARES_METHOD** -> web.web_client_api.shop.stock.Money.toDict (Runtime class dictionary)
- web.web_client_api.shop.stock.Money - **DECLARES_METHOD** -> web.web_client_api.shop.stock.Money.getSignValue (Runtime class dictionary)
- web.web_client_api.shop.stock.REQ_CRITERIA - **INHERITS** -> __builtin__.object (Runtime class __bases__)
- web.web_client_api.shop.stock.REQ_CRITERIA - **DECLARES_METHOD** -> web.web_client_api.shop.stock.REQ_CRITERIA.TYPE_CRITERIA (Runtime class dictionary)
- web.web_client_api.shop.stock.REQ_CRITERIA - **DECLARES_METHOD** -> web.web_client_api.shop.stock.REQ_CRITERIA.CREW_ITEM (Runtime class dictionary)
- web.web_client_api.shop.stock.REQ_CRITERIA - **DECLARES_METHOD** -> web.web_client_api.shop.stock.REQ_CRITERIA.EQUIPMENT (Runtime class dictionary)
- web.web_client_api.shop.stock.REQ_CRITERIA - **DECLARES_METHOD** -> web.web_client_api.shop.stock.REQ_CRITERIA.MENTORING_LICENSE (Runtime class dictionary)
- web.web_client_api.shop.stock.REQ_CRITERIA - **DECLARES_METHOD** -> web.web_client_api.shop.stock.REQ_CRITERIA.EMPTY (Runtime class dictionary)
- web.web_client_api.shop.stock.REQ_CRITERIA - **DECLARES_METHOD** -> web.web_client_api.shop.stock.REQ_CRITERIA.ARTEFACT (Runtime class dictionary)
- web.web_client_api.shop.stock.REQ_CRITERIA - **DECLARES_METHOD** -> web.web_client_api.shop.stock.REQ_CRITERIA.INVENTORY_OR_UNLOCKED (Runtime class dictionary)
- web.web_client_api.shop.stock.REQ_CRITERIA - **DECLARES_METHOD** -> web.web_client_api.shop.stock.REQ_CRITERIA.NONE (Runtime class dictionary)
- web.web_client_api.shop.stock.REQ_CRITERIA - **DECLARES_METHOD** -> web.web_client_api.shop.stock.REQ_CRITERIA.SHELL (Runtime class dictionary)
- web.web_client_api.shop.stock.REQ_CRITERIA - **DECLARES_METHOD** -> web.web_client_api.shop.stock.REQ_CRITERIA.UNLOCKED (Runtime class dictionary)
- web.web_client_api.shop.stock.REQ_CRITERIA - **DECLARES_METHOD** -> web.web_client_api.shop.stock.REQ_CRITERIA.BATTLE_BOOSTER (Runtime class dictionary)
- web.web_client_api.shop.stock.REQ_CRITERIA - **DECLARES_METHOD** -> web.web_client_api.shop.stock.REQ_CRITERIA.ITEM_TYPES_NAMES (Runtime class dictionary)
- web.web_client_api.shop.stock.REQ_CRITERIA - **DECLARES_METHOD** -> web.web_client_api.shop.stock.REQ_CRITERIA.CUSTOM (Runtime class dictionary)
- web.web_client_api.shop.stock.REQ_CRITERIA - **DECLARES_METHOD** -> web.web_client_api.shop.stock.REQ_CRITERIA.SECRET (Runtime class dictionary)
- web.web_client_api.shop.stock.REQ_CRITERIA - **DECLARES_METHOD** -> web.web_client_api.shop.stock.REQ_CRITERIA.DISCLOSABLE (Runtime class dictionary)
- web.web_client_api.shop.stock.REQ_CRITERIA - **DECLARES_METHOD** -> web.web_client_api.shop.stock.REQ_CRITERIA.CUSTOMIZATION (Runtime class dictionary)
- web.web_client_api.shop.stock.REQ_CRITERIA - **DECLARES_METHOD** -> web.web_client_api.shop.stock.REQ_CRITERIA.RECERTIFICATION_FORM (Runtime class dictionary)
- web.web_client_api.shop.stock.REQ_CRITERIA - **DECLARES_METHOD** -> web.web_client_api.shop.stock.REQ_CRITERIA.DISCOUNT_SELL (Runtime class dictionary)
- web.web_client_api.shop.stock.REQ_CRITERIA - **DECLARES_METHOD** -> web.web_client_api.shop.stock.REQ_CRITERIA.COLLECTIBLE (Runtime class dictionary)
- web.web_client_api.shop.stock.REQ_CRITERIA - **DECLARES_METHOD** -> web.web_client_api.shop.stock.REQ_CRITERIA.IN_CD_LIST (Runtime class dictionary)
- web.web_client_api.shop.stock.REQ_CRITERIA - **DECLARES_METHOD** -> web.web_client_api.shop.stock.REQ_CRITERIA.RECRUIT (Runtime class dictionary)
- web.web_client_api.shop.stock.REQ_CRITERIA - **DECLARES_METHOD** -> web.web_client_api.shop.stock.REQ_CRITERIA.NATIONS (Runtime class dictionary)
- web.web_client_api.shop.stock.REQ_CRITERIA - **DECLARES_METHOD** -> web.web_client_api.shop.stock.REQ_CRITERIA.IN_OWNERSHIP (Runtime class dictionary)
- web.web_client_api.shop.stock.REQ_CRITERIA - **DECLARES_METHOD** -> web.web_client_api.shop.stock.REQ_CRITERIA.INVENTORY (Runtime class dictionary)
- web.web_client_api.shop.stock.REQ_CRITERIA - **DECLARES_METHOD** -> web.web_client_api.shop.stock.REQ_CRITERIA.REMOVABLE (Runtime class dictionary)
- web.web_client_api.shop.stock.REQ_CRITERIA - **DECLARES_METHOD** -> web.web_client_api.shop.stock.REQ_CRITERIA.VEHICLE (Runtime class dictionary)
- web.web_client_api.shop.stock.REQ_CRITERIA - **DECLARES_METHOD** -> web.web_client_api.shop.stock.REQ_CRITERIA.DISCOUNT_BUY (Runtime class dictionary)
- web.web_client_api.shop.stock.REQ_CRITERIA - **DECLARES_METHOD** -> web.web_client_api.shop.stock.REQ_CRITERIA.TANKMAN (Runtime class dictionary)
- web.web_client_api.shop.stock.REQ_CRITERIA - **DECLARES_METHOD** -> web.web_client_api.shop.stock.REQ_CRITERIA.BADGE (Runtime class dictionary)
- web.web_client_api.shop.stock.REQ_CRITERIA - **DECLARES_METHOD** -> web.web_client_api.shop.stock.REQ_CRITERIA.HIDDEN (Runtime class dictionary)
- web.web_client_api.shop.stock.REQ_CRITERIA - **DECLARES_METHOD** -> web.web_client_api.shop.stock.REQ_CRITERIA.ALL (Runtime class dictionary)
- web.web_client_api.shop.stock.REQ_CRITERIA - **DECLARES_METHOD** -> web.web_client_api.shop.stock.REQ_CRITERIA.INNATION_IDS (Runtime class dictionary)
- web.web_client_api.shop.stock.REQ_CRITERIA - **DECLARES_METHOD** -> web.web_client_api.shop.stock.REQ_CRITERIA.ITEM_TYPES (Runtime class dictionary)
- web.web_client_api.shop.stock.REQ_CRITERIA - **DECLARES_METHOD** -> web.web_client_api.shop.stock.REQ_CRITERIA.OPTIONAL_DEVICE (Runtime class dictionary)
- web.web_client_api.shop.stock.REQ_CRITERIA - **DECLARES_METHOD** -> web.web_client_api.shop.stock.REQ_CRITERIA.CREW_SKINS (Runtime class dictionary)
- web.web_client_api.shop.stock.REQ_CRITERIA - **DECLARES_METHOD** -> web.web_client_api.shop.stock.REQ_CRITERIA.DEMOUNT_KIT (Runtime class dictionary)
- web.web_client_api.shop.stock.REQ_CRITERIA - **DECLARES_METHOD** -> web.web_client_api.shop.stock.REQ_CRITERIA.BOOSTER (Runtime class dictionary)
- web.web_client_api.shop.stock.IItemsCache - **INHERITS** -> skeletons.gui.shared.utils.requesters.IRequester (Runtime class __bases__)
- web.web_client_api.shop.stock.IItemsCache - **DECLARES_PROPERTY** -> web.web_client_api.shop.stock.IItemsCache.waitForSync (Runtime property descriptor)
- web.web_client_api.shop.stock.IItemsCache - **DECLARES_PROPERTY** -> web.web_client_api.shop.stock.IItemsCache.items (Runtime property descriptor)
- web.web_client_api.shop.stock.IItemsCache - **DECLARES_PROPERTY** -> web.web_client_api.shop.stock.IItemsCache.compatVehiclesCache (Runtime property descriptor)
- web.web_client_api.shop.stock.IItemsCache - **DECLARES_METHOD** -> web.web_client_api.shop.stock.IItemsCache.update (Runtime class dictionary)
- web.web_client_api.shop.stock.IItemsCache - **DECLARES_METHOD** -> web.web_client_api.shop.stock.IItemsCache.fini (Runtime class dictionary)
- web.web_client_api.shop.stock.IItemsCache - **DECLARES_METHOD** -> web.web_client_api.shop.stock.IItemsCache.init (Runtime class dictionary)
- web.web_client_api.shop.stock.IItemsCache - **DECLARES_METHOD** -> web.web_client_api.shop.stock.IItemsCache.onDisconnected (Runtime class dictionary)
- web.web_client_api.shop.stock.WeakMethodProxy - **INHERITS** -> __builtin__.object (Runtime class __bases__)
- web.web_client_api.shop.stock - **IMPORTS** -> helpers.dependency (Runtime module namespace reference)
- web.web_client_api.shop.stock.ShopCrewCriteria - **INHERITS** -> __builtin__.object (Runtime class __bases__)
- web.web_client_api.shop.stock.ShopCrewCriteria - **DECLARES_METHOD** -> web.web_client_api.shop.stock.ShopCrewCriteria.PREMIUM (Runtime class dictionary)