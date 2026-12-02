# gui.impl.common.personal_reserves.personal_reserves_shared_model_utils

- **Source:** REPL
- **Source Status:** CONFIRMED
- **Topic:** Battle Modes and Scenarios
- **Identifier:** REPL://module/gui.impl.common.personal_reserves.personal_reserves_shared_model_utils
- **Objects:** 171
- **Updated:** 2026-12-02 11:06:11

## Objects

### gui.impl.common.personal_reserves.personal_reserves_shared_model_utils

- Type: module
- Evidence Levels: CONFIRMED

**Representation:**

scripts/client/gui/impl/common/personal_reserves/personal_reserves_shared_model_utils.pyc

**Attributes and Metadata (JSON):**

{
  "attribute_count": 49, 
  "attribute_names": [
    "BOOSTER_STATE_TO_BOOSTER_MODEL_STATE", 
    "BOOST_CATEGORY_TO_RESERVE_TYPE_LOOKUP", 
    "Booster", 
    "BoosterCategory", 
    "BoosterModel", 
    "BoosterModelData", 
    "BoosterUICommon", 
    "BoostersType", 
    "EVENT_BOOSTER_IDS", 
    "GOODIE_RESOURCE_TYPE", 
    "GOODIE_STATE", 
    "GroupCategory", 
    "NO_FUTURE_GIVEN", 
    "ONE_DAY", 
    "ONE_YEAR", 
    "PERSONAL_RESOURCE_ORDER", 
    "PREMIUM_BOOSTER_IDS", 
    "REQ_CRITERIA", 
    "RESERVE_GROUP_CATEGORY_LOOKUP", 
    "ReserveKind", 
    "ReservesGroupModel", 
    "absolute_import", 
    "addBoosterModel", 
    "addEventGroup", 
    "addPersonalBoostersGroup", 
    "addToReserveArrayByCategory", 
    "defaultdict", 
    "fillBoosterModelWithData", 
    "getBoosterGuiType", 
    "getFullNameForBoosterIcon", 
    "getGUIResourceOrder", 
    "getNearestExpirationTimeAndCountForToday", 
    "getNearestExpiryTimeAndAmountByGroup", 
    "getPersonalBoosterModelDataByResourceType", 
    "getReserveKind", 
    "getTotalBoostersByResourceType", 
    "getTotalLimitedBoostersByResourceType", 
    "iteritems", 
    "makeBonuses", 
    "makeLocalServerTime", 
    "namedtuple", 
    "time", 
    "typing"
  ]
}

**Additional Topics:** Equipment and Consumables, User Interface

### gui.impl.common.personal_reserves.personal_reserves_shared_model_utils.Booster

- Type: class
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "attribute_count": 37, 
  "attribute_names": [
    "_Booster__buildPrice", 
    "_Booster__epicController", 
    "_Booster__getActiveBoosterTypes", 
    "_Booster__getActiveBoostersByCategory", 
    "_Booster__getActiveResources", 
    "_Booster__readyForEvent", 
    "_isEnoughMoney", 
    "buyPrices", 
    "category", 
    "getBonusDescription", 
    "getBuyPrice", 
    "getDescription", 
    "getExpiryDate", 
    "getExpiryDateStr", 
    "getIsAttainable", 
    "getQualityIcon", 
    "getSellPrice", 
    "getShopIcon", 
    "getShortLeftTimeStr", 
    "getTypeAsString", 
    "inCooldown", 
    "isAvailable", 
    "isEventBooster", 
    "isHidden", 
    "isReadyToActivate", 
    "isReadyToUpdate", 
    "isReadyToUse", 
    "kpi", 
    "longDescriptionSpecial", 
    "mayPurchase", 
    "quality", 
    "sellPrices", 
    "shortDescriptionSpecial"
  ], 
  "bases": [
    "gui.goodies.goodie_items.BoosterUICommon"
  ]
}

**Additional Topics:** Equipment and Consumables, User Interface

### gui.impl.common.personal_reserves.personal_reserves_shared_model_utils.Booster._Booster__buildPrice

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.common.personal_reserves.personal_reserves_shared_model_utils.Booster"
}

**Additional Topics:** Equipment and Consumables, User Interface

### gui.impl.common.personal_reserves.personal_reserves_shared_model_utils.Booster._Booster__getActiveBoosterTypes

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.common.personal_reserves.personal_reserves_shared_model_utils.Booster"
}

**Additional Topics:** Equipment and Consumables, User Interface

### gui.impl.common.personal_reserves.personal_reserves_shared_model_utils.Booster._Booster__getActiveBoostersByCategory

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.common.personal_reserves.personal_reserves_shared_model_utils.Booster"
}

**Additional Topics:** Equipment and Consumables, User Interface

### gui.impl.common.personal_reserves.personal_reserves_shared_model_utils.Booster._Booster__getActiveResources

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.common.personal_reserves.personal_reserves_shared_model_utils.Booster"
}

**Additional Topics:** Equipment and Consumables, Resources and Configuration, User Interface

### gui.impl.common.personal_reserves.personal_reserves_shared_model_utils.Booster._Booster__readyForEvent

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.common.personal_reserves.personal_reserves_shared_model_utils.Booster"
}

**Additional Topics:** Equipment and Consumables, Events and Handlers, User Interface

### gui.impl.common.personal_reserves.personal_reserves_shared_model_utils.Booster._isEnoughMoney

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (cls, prices, money)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.common.personal_reserves.personal_reserves_shared_model_utils.Booster"
}

**Additional Topics:** Equipment and Consumables, User Interface

### gui.impl.common.personal_reserves.personal_reserves_shared_model_utils.Booster.buyPrices

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.impl.common.personal_reserves.personal_reserves_shared_model_utils.Booster"
}

**Additional Topics:** Equipment and Consumables, User Interface

### gui.impl.common.personal_reserves.personal_reserves_shared_model_utils.Booster.category

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.impl.common.personal_reserves.personal_reserves_shared_model_utils.Booster"
}

**Additional Topics:** Equipment and Consumables, User Interface

### gui.impl.common.personal_reserves.personal_reserves_shared_model_utils.Booster.getBonusDescription

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.common.personal_reserves.personal_reserves_shared_model_utils.Booster"
}

**Additional Topics:** Equipment and Consumables, User Interface

### gui.impl.common.personal_reserves.personal_reserves_shared_model_utils.Booster.getBuyPrice

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.common.personal_reserves.personal_reserves_shared_model_utils.Booster"
}

**Additional Topics:** Equipment and Consumables, User Interface

### gui.impl.common.personal_reserves.personal_reserves_shared_model_utils.Booster.getDescription

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.common.personal_reserves.personal_reserves_shared_model_utils.Booster"
}

**Additional Topics:** Equipment and Consumables, User Interface

### gui.impl.common.personal_reserves.personal_reserves_shared_model_utils.Booster.getExpiryDate

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.common.personal_reserves.personal_reserves_shared_model_utils.Booster"
}

**Additional Topics:** Equipment and Consumables, User Interface

### gui.impl.common.personal_reserves.personal_reserves_shared_model_utils.Booster.getExpiryDateStr

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.common.personal_reserves.personal_reserves_shared_model_utils.Booster"
}

**Additional Topics:** Equipment and Consumables, User Interface

### gui.impl.common.personal_reserves.personal_reserves_shared_model_utils.Booster.getIsAttainable

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.common.personal_reserves.personal_reserves_shared_model_utils.Booster"
}

**Additional Topics:** Equipment and Consumables, User Interface

### gui.impl.common.personal_reserves.personal_reserves_shared_model_utils.Booster.getQualityIcon

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.common.personal_reserves.personal_reserves_shared_model_utils.Booster"
}

**Additional Topics:** Equipment and Consumables, User Interface

### gui.impl.common.personal_reserves.personal_reserves_shared_model_utils.Booster.getSellPrice

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.common.personal_reserves.personal_reserves_shared_model_utils.Booster"
}

**Additional Topics:** Equipment and Consumables, User Interface

### gui.impl.common.personal_reserves.personal_reserves_shared_model_utils.Booster.getShopIcon

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.common.personal_reserves.personal_reserves_shared_model_utils.Booster"
}

**Additional Topics:** Equipment and Consumables, User Interface, Store and Purchases

### gui.impl.common.personal_reserves.personal_reserves_shared_model_utils.Booster.getShortLeftTimeStr

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.common.personal_reserves.personal_reserves_shared_model_utils.Booster"
}

**Additional Topics:** Equipment and Consumables, User Interface

### gui.impl.common.personal_reserves.personal_reserves_shared_model_utils.Booster.getTypeAsString

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.common.personal_reserves.personal_reserves_shared_model_utils.Booster"
}

**Additional Topics:** Equipment and Consumables, User Interface

### gui.impl.common.personal_reserves.personal_reserves_shared_model_utils.Booster.inCooldown

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.impl.common.personal_reserves.personal_reserves_shared_model_utils.Booster"
}

**Additional Topics:** Equipment and Consumables, User Interface

### gui.impl.common.personal_reserves.personal_reserves_shared_model_utils.Booster.isAvailable

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.impl.common.personal_reserves.personal_reserves_shared_model_utils.Booster"
}

**Additional Topics:** Equipment and Consumables, User Interface

### gui.impl.common.personal_reserves.personal_reserves_shared_model_utils.Booster.isEventBooster

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.impl.common.personal_reserves.personal_reserves_shared_model_utils.Booster"
}

**Additional Topics:** Equipment and Consumables, Events and Handlers, User Interface

### gui.impl.common.personal_reserves.personal_reserves_shared_model_utils.Booster.isHidden

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.impl.common.personal_reserves.personal_reserves_shared_model_utils.Booster"
}

**Additional Topics:** Equipment and Consumables, User Interface

### gui.impl.common.personal_reserves.personal_reserves_shared_model_utils.Booster.isReadyToActivate

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.impl.common.personal_reserves.personal_reserves_shared_model_utils.Booster"
}

**Additional Topics:** Equipment and Consumables, User Interface

### gui.impl.common.personal_reserves.personal_reserves_shared_model_utils.Booster.isReadyToUpdate

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.impl.common.personal_reserves.personal_reserves_shared_model_utils.Booster"
}

**Additional Topics:** Equipment and Consumables, User Interface

### gui.impl.common.personal_reserves.personal_reserves_shared_model_utils.Booster.isReadyToUse

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.impl.common.personal_reserves.personal_reserves_shared_model_utils.Booster"
}

**Additional Topics:** Equipment and Consumables, User Interface

### gui.impl.common.personal_reserves.personal_reserves_shared_model_utils.Booster.kpi

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.impl.common.personal_reserves.personal_reserves_shared_model_utils.Booster"
}

**Additional Topics:** Equipment and Consumables, User Interface

### gui.impl.common.personal_reserves.personal_reserves_shared_model_utils.Booster.longDescriptionSpecial

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.impl.common.personal_reserves.personal_reserves_shared_model_utils.Booster"
}

**Additional Topics:** Equipment and Consumables, User Interface

### gui.impl.common.personal_reserves.personal_reserves_shared_model_utils.Booster.mayPurchase

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, money)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.common.personal_reserves.personal_reserves_shared_model_utils.Booster"
}

**Additional Topics:** Equipment and Consumables, User Interface, Store and Purchases

### gui.impl.common.personal_reserves.personal_reserves_shared_model_utils.Booster.quality

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.impl.common.personal_reserves.personal_reserves_shared_model_utils.Booster"
}

**Additional Topics:** Equipment and Consumables, User Interface

### gui.impl.common.personal_reserves.personal_reserves_shared_model_utils.Booster.sellPrices

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.impl.common.personal_reserves.personal_reserves_shared_model_utils.Booster"
}

**Additional Topics:** Equipment and Consumables, User Interface

### gui.impl.common.personal_reserves.personal_reserves_shared_model_utils.Booster.shortDescriptionSpecial

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.impl.common.personal_reserves.personal_reserves_shared_model_utils.Booster"
}

**Additional Topics:** Equipment and Consumables, User Interface

### gui.impl.common.personal_reserves.personal_reserves_shared_model_utils.BoosterCategory

- Type: class
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "attribute_count": 14, 
  "attribute_names": [
    "CLAN", 
    "EVENT", 
    "PERSONAL", 
    "_member_map_", 
    "_member_names_", 
    "_member_type_", 
    "_value2member_map_"
  ], 
  "bases": [
    "enum.Enum"
  ]
}

**Additional Topics:** Equipment and Consumables, User Interface

### gui.impl.common.personal_reserves.personal_reserves_shared_model_utils.BoosterCategory._member_type_

- Type: method
- Evidence Levels: CONFIRMED

**Documentation:**

The most base type

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.common.personal_reserves.personal_reserves_shared_model_utils.BoosterCategory"
}

**Additional Topics:** Equipment and Consumables, User Interface

### gui.impl.common.personal_reserves.personal_reserves_shared_model_utils.BoosterModel

- Type: class
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "attribute_count": 41, 
  "attribute_names": [
    "_initialize", 
    "getBoosterID", 
    "getIconId", 
    "getInDepot", 
    "getInDepotExpirableAmount", 
    "getInactivationTime", 
    "getIsExpiringSoon", 
    "getIsNew", 
    "getIsPremium", 
    "getMaxBonus", 
    "getMinBonus", 
    "getNextExpirationAmount", 
    "getNextExpirationTime", 
    "getPriceType", 
    "getReserveKind", 
    "getReserveType", 
    "getState", 
    "getTotalDuration", 
    "getWillExpireAfter", 
    "price", 
    "setBoosterID", 
    "setIconId", 
    "setInDepot", 
    "setInDepotExpirableAmount", 
    "setInactivationTime", 
    "setIsExpiringSoon", 
    "setIsNew", 
    "setIsPremium", 
    "setMaxBonus", 
    "setMinBonus", 
    "setNextExpirationAmount", 
    "setNextExpirationTime", 
    "setReserveKind", 
    "setReserveType", 
    "setState", 
    "setTotalDuration", 
    "setWillExpireAfter"
  ], 
  "bases": [
    "frameworks.wulf.view.view_model.ViewModel"
  ]
}

**Additional Topics:** Equipment and Consumables, User Interface

### gui.impl.common.personal_reserves.personal_reserves_shared_model_utils.BoosterModel._initialize

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.common.personal_reserves.personal_reserves_shared_model_utils.BoosterModel"
}

**Additional Topics:** Equipment and Consumables, User Interface

### gui.impl.common.personal_reserves.personal_reserves_shared_model_utils.BoosterModel.getBoosterID

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.common.personal_reserves.personal_reserves_shared_model_utils.BoosterModel"
}

**Additional Topics:** Equipment and Consumables, User Interface

### gui.impl.common.personal_reserves.personal_reserves_shared_model_utils.BoosterModel.getIconId

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.common.personal_reserves.personal_reserves_shared_model_utils.BoosterModel"
}

**Additional Topics:** Equipment and Consumables, User Interface

### gui.impl.common.personal_reserves.personal_reserves_shared_model_utils.BoosterModel.getInDepot

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.common.personal_reserves.personal_reserves_shared_model_utils.BoosterModel"
}

**Additional Topics:** Equipment and Consumables, User Interface

### gui.impl.common.personal_reserves.personal_reserves_shared_model_utils.BoosterModel.getInDepotExpirableAmount

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.common.personal_reserves.personal_reserves_shared_model_utils.BoosterModel"
}

**Additional Topics:** Equipment and Consumables, User Interface

### gui.impl.common.personal_reserves.personal_reserves_shared_model_utils.BoosterModel.getInactivationTime

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.common.personal_reserves.personal_reserves_shared_model_utils.BoosterModel"
}

**Additional Topics:** Equipment and Consumables, User Interface

### gui.impl.common.personal_reserves.personal_reserves_shared_model_utils.BoosterModel.getIsExpiringSoon

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.common.personal_reserves.personal_reserves_shared_model_utils.BoosterModel"
}

**Additional Topics:** Equipment and Consumables, User Interface

### gui.impl.common.personal_reserves.personal_reserves_shared_model_utils.BoosterModel.getIsNew

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.common.personal_reserves.personal_reserves_shared_model_utils.BoosterModel"
}

**Additional Topics:** Equipment and Consumables, User Interface

### gui.impl.common.personal_reserves.personal_reserves_shared_model_utils.BoosterModel.getIsPremium

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.common.personal_reserves.personal_reserves_shared_model_utils.BoosterModel"
}

**Additional Topics:** Equipment and Consumables, User Interface, Store and Purchases

### gui.impl.common.personal_reserves.personal_reserves_shared_model_utils.BoosterModel.getMaxBonus

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.common.personal_reserves.personal_reserves_shared_model_utils.BoosterModel"
}

**Additional Topics:** Equipment and Consumables, User Interface

### gui.impl.common.personal_reserves.personal_reserves_shared_model_utils.BoosterModel.getMinBonus

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.common.personal_reserves.personal_reserves_shared_model_utils.BoosterModel"
}

**Additional Topics:** Equipment and Consumables, User Interface

### gui.impl.common.personal_reserves.personal_reserves_shared_model_utils.BoosterModel.getNextExpirationAmount

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.common.personal_reserves.personal_reserves_shared_model_utils.BoosterModel"
}

**Additional Topics:** Equipment and Consumables, User Interface

### gui.impl.common.personal_reserves.personal_reserves_shared_model_utils.BoosterModel.getNextExpirationTime

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.common.personal_reserves.personal_reserves_shared_model_utils.BoosterModel"
}

**Additional Topics:** Equipment and Consumables, User Interface

### gui.impl.common.personal_reserves.personal_reserves_shared_model_utils.BoosterModel.getPriceType

- Type: method
- Evidence Levels: CONFIRMED
- Signature: ()

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.common.personal_reserves.personal_reserves_shared_model_utils.BoosterModel"
}

**Additional Topics:** Equipment and Consumables, User Interface

### gui.impl.common.personal_reserves.personal_reserves_shared_model_utils.BoosterModel.getReserveKind

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.common.personal_reserves.personal_reserves_shared_model_utils.BoosterModel"
}

**Additional Topics:** Equipment and Consumables, User Interface

### gui.impl.common.personal_reserves.personal_reserves_shared_model_utils.BoosterModel.getReserveType

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.common.personal_reserves.personal_reserves_shared_model_utils.BoosterModel"
}

**Additional Topics:** Equipment and Consumables, User Interface

### gui.impl.common.personal_reserves.personal_reserves_shared_model_utils.BoosterModel.getState

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.common.personal_reserves.personal_reserves_shared_model_utils.BoosterModel"
}

**Additional Topics:** Equipment and Consumables, User Interface

### gui.impl.common.personal_reserves.personal_reserves_shared_model_utils.BoosterModel.getTotalDuration

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.common.personal_reserves.personal_reserves_shared_model_utils.BoosterModel"
}

**Additional Topics:** Equipment and Consumables, User Interface

### gui.impl.common.personal_reserves.personal_reserves_shared_model_utils.BoosterModel.getWillExpireAfter

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.common.personal_reserves.personal_reserves_shared_model_utils.BoosterModel"
}

**Additional Topics:** Equipment and Consumables, User Interface

### gui.impl.common.personal_reserves.personal_reserves_shared_model_utils.BoosterModel.price

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.impl.common.personal_reserves.personal_reserves_shared_model_utils.BoosterModel"
}

**Additional Topics:** Equipment and Consumables, User Interface

### gui.impl.common.personal_reserves.personal_reserves_shared_model_utils.BoosterModel.setBoosterID

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, value)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.common.personal_reserves.personal_reserves_shared_model_utils.BoosterModel"
}

**Additional Topics:** Equipment and Consumables, User Interface

### gui.impl.common.personal_reserves.personal_reserves_shared_model_utils.BoosterModel.setIconId

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, value)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.common.personal_reserves.personal_reserves_shared_model_utils.BoosterModel"
}

**Additional Topics:** Equipment and Consumables, User Interface

### gui.impl.common.personal_reserves.personal_reserves_shared_model_utils.BoosterModel.setInDepot

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, value)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.common.personal_reserves.personal_reserves_shared_model_utils.BoosterModel"
}

**Additional Topics:** Equipment and Consumables, User Interface

### gui.impl.common.personal_reserves.personal_reserves_shared_model_utils.BoosterModel.setInDepotExpirableAmount

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, value)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.common.personal_reserves.personal_reserves_shared_model_utils.BoosterModel"
}

**Additional Topics:** Equipment and Consumables, User Interface

### gui.impl.common.personal_reserves.personal_reserves_shared_model_utils.BoosterModel.setInactivationTime

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, value)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.common.personal_reserves.personal_reserves_shared_model_utils.BoosterModel"
}

**Additional Topics:** Equipment and Consumables, User Interface

### gui.impl.common.personal_reserves.personal_reserves_shared_model_utils.BoosterModel.setIsExpiringSoon

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, value)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.common.personal_reserves.personal_reserves_shared_model_utils.BoosterModel"
}

**Additional Topics:** Equipment and Consumables, User Interface

### gui.impl.common.personal_reserves.personal_reserves_shared_model_utils.BoosterModel.setIsNew

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, value)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.common.personal_reserves.personal_reserves_shared_model_utils.BoosterModel"
}

**Additional Topics:** Equipment and Consumables, User Interface

### gui.impl.common.personal_reserves.personal_reserves_shared_model_utils.BoosterModel.setIsPremium

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, value)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.common.personal_reserves.personal_reserves_shared_model_utils.BoosterModel"
}

**Additional Topics:** Equipment and Consumables, User Interface, Store and Purchases

### gui.impl.common.personal_reserves.personal_reserves_shared_model_utils.BoosterModel.setMaxBonus

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, value)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.common.personal_reserves.personal_reserves_shared_model_utils.BoosterModel"
}

**Additional Topics:** Equipment and Consumables, User Interface

### gui.impl.common.personal_reserves.personal_reserves_shared_model_utils.BoosterModel.setMinBonus

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, value)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.common.personal_reserves.personal_reserves_shared_model_utils.BoosterModel"
}

**Additional Topics:** Equipment and Consumables, User Interface

### gui.impl.common.personal_reserves.personal_reserves_shared_model_utils.BoosterModel.setNextExpirationAmount

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, value)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.common.personal_reserves.personal_reserves_shared_model_utils.BoosterModel"
}

**Additional Topics:** Equipment and Consumables, User Interface

### gui.impl.common.personal_reserves.personal_reserves_shared_model_utils.BoosterModel.setNextExpirationTime

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, value)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.common.personal_reserves.personal_reserves_shared_model_utils.BoosterModel"
}

**Additional Topics:** Equipment and Consumables, User Interface

### gui.impl.common.personal_reserves.personal_reserves_shared_model_utils.BoosterModel.setReserveKind

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, value)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.common.personal_reserves.personal_reserves_shared_model_utils.BoosterModel"
}

**Additional Topics:** Equipment and Consumables, User Interface

### gui.impl.common.personal_reserves.personal_reserves_shared_model_utils.BoosterModel.setReserveType

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, value)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.common.personal_reserves.personal_reserves_shared_model_utils.BoosterModel"
}

**Additional Topics:** Equipment and Consumables, User Interface

### gui.impl.common.personal_reserves.personal_reserves_shared_model_utils.BoosterModel.setState

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, value)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.common.personal_reserves.personal_reserves_shared_model_utils.BoosterModel"
}

**Additional Topics:** Equipment and Consumables, User Interface

### gui.impl.common.personal_reserves.personal_reserves_shared_model_utils.BoosterModel.setTotalDuration

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, value)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.common.personal_reserves.personal_reserves_shared_model_utils.BoosterModel"
}

**Additional Topics:** Equipment and Consumables, User Interface

### gui.impl.common.personal_reserves.personal_reserves_shared_model_utils.BoosterModel.setWillExpireAfter

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, value)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.common.personal_reserves.personal_reserves_shared_model_utils.BoosterModel"
}

**Additional Topics:** Equipment and Consumables, User Interface

### gui.impl.common.personal_reserves.personal_reserves_shared_model_utils.BoosterModelData

- Type: class
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "attribute_count": 6, 
  "attribute_names": [
    "replace", 
    "validate"
  ], 
  "bases": [
    "gui.impl.common.personal_reserves.personal_reserves_shared_model_utils.BoosterModelArgs"
  ]
}

**Additional Topics:** Equipment and Consumables, User Interface

### gui.impl.common.personal_reserves.personal_reserves_shared_model_utils.BoosterModelData.replace

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, **kwargs)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.common.personal_reserves.personal_reserves_shared_model_utils.BoosterModelData"
}

**Additional Topics:** Equipment and Consumables, User Interface

### gui.impl.common.personal_reserves.personal_reserves_shared_model_utils.BoosterModelData.validate

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, data)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.common.personal_reserves.personal_reserves_shared_model_utils.BoosterModelData"
}

**Additional Topics:** Equipment and Consumables, User Interface, Security and Validation

### gui.impl.common.personal_reserves.personal_reserves_shared_model_utils.BoosterUICommon

- Type: class
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "attribute_count": 19, 
  "attribute_names": [
    "bigIcon", 
    "bigTooltipIcon", 
    "boosterGuiType", 
    "boosterID", 
    "boosterType", 
    "category", 
    "description", 
    "getCooldownAsPercent", 
    "getEffectTimeStr", 
    "getFormattedValue", 
    "getFullNameForResource", 
    "getIsAttainable", 
    "getIsPremium", 
    "getUsageLeftTime", 
    "getUsageLeftTimeStr", 
    "icon", 
    "userName"
  ], 
  "bases": [
    "gui.goodies.goodie_items._Goodie"
  ]
}

**Additional Topics:** Equipment and Consumables, User Interface

### gui.impl.common.personal_reserves.personal_reserves_shared_model_utils.BoosterUICommon.bigIcon

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.impl.common.personal_reserves.personal_reserves_shared_model_utils.BoosterUICommon"
}

**Additional Topics:** Equipment and Consumables, User Interface

### gui.impl.common.personal_reserves.personal_reserves_shared_model_utils.BoosterUICommon.bigTooltipIcon

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.impl.common.personal_reserves.personal_reserves_shared_model_utils.BoosterUICommon"
}

**Additional Topics:** Equipment and Consumables, User Interface

### gui.impl.common.personal_reserves.personal_reserves_shared_model_utils.BoosterUICommon.boosterGuiType

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.impl.common.personal_reserves.personal_reserves_shared_model_utils.BoosterUICommon"
}

**Additional Topics:** Equipment and Consumables, User Interface

### gui.impl.common.personal_reserves.personal_reserves_shared_model_utils.BoosterUICommon.boosterID

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.impl.common.personal_reserves.personal_reserves_shared_model_utils.BoosterUICommon"
}

**Additional Topics:** Equipment and Consumables, User Interface

### gui.impl.common.personal_reserves.personal_reserves_shared_model_utils.BoosterUICommon.boosterType

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.impl.common.personal_reserves.personal_reserves_shared_model_utils.BoosterUICommon"
}

**Additional Topics:** Equipment and Consumables, User Interface

### gui.impl.common.personal_reserves.personal_reserves_shared_model_utils.BoosterUICommon.category

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.impl.common.personal_reserves.personal_reserves_shared_model_utils.BoosterUICommon"
}

**Additional Topics:** Equipment and Consumables, User Interface

### gui.impl.common.personal_reserves.personal_reserves_shared_model_utils.BoosterUICommon.description

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.impl.common.personal_reserves.personal_reserves_shared_model_utils.BoosterUICommon"
}

**Additional Topics:** Equipment and Consumables, User Interface

### gui.impl.common.personal_reserves.personal_reserves_shared_model_utils.BoosterUICommon.getCooldownAsPercent

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.common.personal_reserves.personal_reserves_shared_model_utils.BoosterUICommon"
}

**Additional Topics:** Equipment and Consumables, User Interface

### gui.impl.common.personal_reserves.personal_reserves_shared_model_utils.BoosterUICommon.getEffectTimeStr

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.common.personal_reserves.personal_reserves_shared_model_utils.BoosterUICommon"
}

**Additional Topics:** Equipment and Consumables, Visual Effects, User Interface

### gui.impl.common.personal_reserves.personal_reserves_shared_model_utils.BoosterUICommon.getFormattedValue

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.common.personal_reserves.personal_reserves_shared_model_utils.BoosterUICommon"
}

**Additional Topics:** Equipment and Consumables, User Interface

### gui.impl.common.personal_reserves.personal_reserves_shared_model_utils.BoosterUICommon.getFullNameForResource

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.common.personal_reserves.personal_reserves_shared_model_utils.BoosterUICommon"
}

**Additional Topics:** Equipment and Consumables, User Interface, Resources and Configuration

### gui.impl.common.personal_reserves.personal_reserves_shared_model_utils.BoosterUICommon.getIsAttainable

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.common.personal_reserves.personal_reserves_shared_model_utils.BoosterUICommon"
}

**Additional Topics:** Equipment and Consumables, User Interface

### gui.impl.common.personal_reserves.personal_reserves_shared_model_utils.BoosterUICommon.getIsPremium

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.common.personal_reserves.personal_reserves_shared_model_utils.BoosterUICommon"
}

**Additional Topics:** Equipment and Consumables, User Interface, Store and Purchases

### gui.impl.common.personal_reserves.personal_reserves_shared_model_utils.BoosterUICommon.getUsageLeftTime

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.common.personal_reserves.personal_reserves_shared_model_utils.BoosterUICommon"
}

**Additional Topics:** Equipment and Consumables, User Interface

### gui.impl.common.personal_reserves.personal_reserves_shared_model_utils.BoosterUICommon.getUsageLeftTimeStr

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.common.personal_reserves.personal_reserves_shared_model_utils.BoosterUICommon"
}

**Additional Topics:** Equipment and Consumables, User Interface

### gui.impl.common.personal_reserves.personal_reserves_shared_model_utils.BoosterUICommon.icon

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.impl.common.personal_reserves.personal_reserves_shared_model_utils.BoosterUICommon"
}

**Additional Topics:** Equipment and Consumables, User Interface

### gui.impl.common.personal_reserves.personal_reserves_shared_model_utils.BoosterUICommon.userName

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.impl.common.personal_reserves.personal_reserves_shared_model_utils.BoosterUICommon"
}

**Additional Topics:** Equipment and Consumables, User Interface

### gui.impl.common.personal_reserves.personal_reserves_shared_model_utils.BoostersType

- Type: function
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "callable": true
}

**Additional Topics:** Equipment and Consumables, User Interface

### gui.impl.common.personal_reserves.personal_reserves_shared_model_utils.GOODIE_RESOURCE_TYPE

- Type: class
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "attribute_count": 10, 
  "attribute_names": [
    "CREDITS", 
    "CREW_XP", 
    "FL_XP", 
    "FREE_XP", 
    "FREE_XP_CREW_XP", 
    "FREE_XP_MAIN_XP", 
    "GOLD", 
    "XP"
  ], 
  "bases": []
}

**Additional Topics:** Equipment and Consumables, User Interface, Resources and Configuration, Store and Purchases

### gui.impl.common.personal_reserves.personal_reserves_shared_model_utils.GOODIE_STATE

- Type: class
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "attribute_count": 5, 
  "attribute_names": [
    "ACTIVE", 
    "INACTIVE", 
    "USED"
  ], 
  "bases": []
}

**Additional Topics:** Equipment and Consumables, User Interface, Store and Purchases

### gui.impl.common.personal_reserves.personal_reserves_shared_model_utils.GroupCategory

- Type: class
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "attribute_count": 16, 
  "attribute_names": [
    "CLAN", 
    "COMBINED_XP", 
    "CREDITS", 
    "EVENT", 
    "XP", 
    "_member_map_", 
    "_member_names_", 
    "_member_type_", 
    "_value2member_map_"
  ], 
  "bases": [
    "enum.Enum"
  ]
}

**Additional Topics:** Equipment and Consumables, User Interface

### gui.impl.common.personal_reserves.personal_reserves_shared_model_utils.GroupCategory._member_type_

- Type: method
- Evidence Levels: CONFIRMED

**Documentation:**

The most base type

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.common.personal_reserves.personal_reserves_shared_model_utils.GroupCategory"
}

**Additional Topics:** Equipment and Consumables, User Interface

### gui.impl.common.personal_reserves.personal_reserves_shared_model_utils.NO_FUTURE_GIVEN

- Type: constant
- Evidence Levels: CONFIRMED

**Representation:**

2111558599.52

**Attributes and Metadata (JSON):**

{
  "value_type": "__builtin__.float"
}

**Additional Topics:** Equipment and Consumables, User Interface

### gui.impl.common.personal_reserves.personal_reserves_shared_model_utils.ONE_DAY

- Type: constant
- Evidence Levels: CONFIRMED

**Representation:**

86400

**Attributes and Metadata (JSON):**

{
  "value_type": "__builtin__.int"
}

**Additional Topics:** Equipment and Consumables, User Interface

### gui.impl.common.personal_reserves.personal_reserves_shared_model_utils.ONE_YEAR

- Type: constant
- Evidence Levels: CONFIRMED

**Representation:**

31536000

**Attributes and Metadata (JSON):**

{
  "value_type": "__builtin__.int"
}

**Additional Topics:** Equipment and Consumables, User Interface

### gui.impl.common.personal_reserves.personal_reserves_shared_model_utils.REQ_CRITERIA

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

**Additional Topics:** Equipment and Consumables, User Interface

### gui.impl.common.personal_reserves.personal_reserves_shared_model_utils.REQ_CRITERIA.ALL

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.common.personal_reserves.personal_reserves_shared_model_utils.REQ_CRITERIA"
}

**Additional Topics:** Equipment and Consumables, User Interface

### gui.impl.common.personal_reserves.personal_reserves_shared_model_utils.REQ_CRITERIA.ARTEFACT

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.common.personal_reserves.personal_reserves_shared_model_utils.REQ_CRITERIA"
}

**Additional Topics:** Equipment and Consumables, User Interface

### gui.impl.common.personal_reserves.personal_reserves_shared_model_utils.REQ_CRITERIA.BADGE

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.common.personal_reserves.personal_reserves_shared_model_utils.REQ_CRITERIA"
}

**Additional Topics:** Equipment and Consumables, User Interface

### gui.impl.common.personal_reserves.personal_reserves_shared_model_utils.REQ_CRITERIA.BATTLE_BOOSTER

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.common.personal_reserves.personal_reserves_shared_model_utils.REQ_CRITERIA"
}

**Additional Topics:** Equipment and Consumables, Battle Logic, User Interface

### gui.impl.common.personal_reserves.personal_reserves_shared_model_utils.REQ_CRITERIA.BOOSTER

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.common.personal_reserves.personal_reserves_shared_model_utils.REQ_CRITERIA"
}

**Additional Topics:** Equipment and Consumables, User Interface

### gui.impl.common.personal_reserves.personal_reserves_shared_model_utils.REQ_CRITERIA.COLLECTIBLE

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.common.personal_reserves.personal_reserves_shared_model_utils.REQ_CRITERIA"
}

**Additional Topics:** Equipment and Consumables, User Interface

### gui.impl.common.personal_reserves.personal_reserves_shared_model_utils.REQ_CRITERIA.CREW_ITEM

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.common.personal_reserves.personal_reserves_shared_model_utils.REQ_CRITERIA"
}

**Additional Topics:** Crew and Skills, Equipment and Consumables, User Interface

### gui.impl.common.personal_reserves.personal_reserves_shared_model_utils.REQ_CRITERIA.CREW_SKINS

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.common.personal_reserves.personal_reserves_shared_model_utils.REQ_CRITERIA"
}

**Additional Topics:** Crew and Skills, Equipment and Consumables, User Interface

### gui.impl.common.personal_reserves.personal_reserves_shared_model_utils.REQ_CRITERIA.CUSTOM

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (predicate)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.common.personal_reserves.personal_reserves_shared_model_utils.REQ_CRITERIA"
}

**Additional Topics:** Equipment and Consumables, User Interface

### gui.impl.common.personal_reserves.personal_reserves_shared_model_utils.REQ_CRITERIA.CUSTOMIZATION

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.common.personal_reserves.personal_reserves_shared_model_utils.REQ_CRITERIA"
}

**Additional Topics:** Vehicle Customization, Equipment and Consumables, User Interface, Hangar and Garage

### gui.impl.common.personal_reserves.personal_reserves_shared_model_utils.REQ_CRITERIA.DEMOUNT_KIT

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.common.personal_reserves.personal_reserves_shared_model_utils.REQ_CRITERIA"
}

**Additional Topics:** Equipment and Consumables, User Interface

### gui.impl.common.personal_reserves.personal_reserves_shared_model_utils.REQ_CRITERIA.DISCLOSABLE

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.common.personal_reserves.personal_reserves_shared_model_utils.REQ_CRITERIA"
}

**Additional Topics:** Equipment and Consumables, User Interface

### gui.impl.common.personal_reserves.personal_reserves_shared_model_utils.REQ_CRITERIA.DISCOUNT_BUY

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.common.personal_reserves.personal_reserves_shared_model_utils.REQ_CRITERIA"
}

**Additional Topics:** Equipment and Consumables, User Interface

### gui.impl.common.personal_reserves.personal_reserves_shared_model_utils.REQ_CRITERIA.DISCOUNT_SELL

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.common.personal_reserves.personal_reserves_shared_model_utils.REQ_CRITERIA"
}

**Additional Topics:** Equipment and Consumables, User Interface

### gui.impl.common.personal_reserves.personal_reserves_shared_model_utils.REQ_CRITERIA.EMPTY

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.common.personal_reserves.personal_reserves_shared_model_utils.REQ_CRITERIA"
}

**Additional Topics:** Equipment and Consumables, User Interface

### gui.impl.common.personal_reserves.personal_reserves_shared_model_utils.REQ_CRITERIA.EQUIPMENT

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.common.personal_reserves.personal_reserves_shared_model_utils.REQ_CRITERIA"
}

**Additional Topics:** Equipment and Consumables, User Interface

### gui.impl.common.personal_reserves.personal_reserves_shared_model_utils.REQ_CRITERIA.HIDDEN

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.common.personal_reserves.personal_reserves_shared_model_utils.REQ_CRITERIA"
}

**Additional Topics:** Equipment and Consumables, User Interface

### gui.impl.common.personal_reserves.personal_reserves_shared_model_utils.REQ_CRITERIA.INNATION_IDS

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (innationIDs)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.common.personal_reserves.personal_reserves_shared_model_utils.REQ_CRITERIA"
}

**Additional Topics:** Equipment and Consumables, User Interface

### gui.impl.common.personal_reserves.personal_reserves_shared_model_utils.REQ_CRITERIA.INVENTORY

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.common.personal_reserves.personal_reserves_shared_model_utils.REQ_CRITERIA"
}

**Additional Topics:** Equipment and Consumables, User Interface

### gui.impl.common.personal_reserves.personal_reserves_shared_model_utils.REQ_CRITERIA.INVENTORY_OR_UNLOCKED

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.common.personal_reserves.personal_reserves_shared_model_utils.REQ_CRITERIA"
}

**Additional Topics:** Equipment and Consumables, User Interface

### gui.impl.common.personal_reserves.personal_reserves_shared_model_utils.REQ_CRITERIA.IN_CD_LIST

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (itemsList)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.common.personal_reserves.personal_reserves_shared_model_utils.REQ_CRITERIA"
}

**Additional Topics:** Equipment and Consumables, User Interface

### gui.impl.common.personal_reserves.personal_reserves_shared_model_utils.REQ_CRITERIA.IN_OWNERSHIP

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.common.personal_reserves.personal_reserves_shared_model_utils.REQ_CRITERIA"
}

**Additional Topics:** Equipment and Consumables, User Interface

### gui.impl.common.personal_reserves.personal_reserves_shared_model_utils.REQ_CRITERIA.ITEM_TYPES

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (*args)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.common.personal_reserves.personal_reserves_shared_model_utils.REQ_CRITERIA"
}

**Additional Topics:** Equipment and Consumables, User Interface

### gui.impl.common.personal_reserves.personal_reserves_shared_model_utils.REQ_CRITERIA.ITEM_TYPES_NAMES

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (*args)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.common.personal_reserves.personal_reserves_shared_model_utils.REQ_CRITERIA"
}

**Additional Topics:** Equipment and Consumables, User Interface

### gui.impl.common.personal_reserves.personal_reserves_shared_model_utils.REQ_CRITERIA.MENTORING_LICENSE

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.common.personal_reserves.personal_reserves_shared_model_utils.REQ_CRITERIA"
}

**Additional Topics:** Equipment and Consumables, User Interface

### gui.impl.common.personal_reserves.personal_reserves_shared_model_utils.REQ_CRITERIA.NATIONS

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (nationIDs=['sweden', 'ussr', 'china', 'usa', 'uk', 'czech', 'japan', 'poland', 'italy', 'g)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.common.personal_reserves.personal_reserves_shared_model_utils.REQ_CRITERIA"
}

**Additional Topics:** Equipment and Consumables, User Interface

### gui.impl.common.personal_reserves.personal_reserves_shared_model_utils.REQ_CRITERIA.NONE

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.common.personal_reserves.personal_reserves_shared_model_utils.REQ_CRITERIA"
}

**Additional Topics:** Equipment and Consumables, User Interface

### gui.impl.common.personal_reserves.personal_reserves_shared_model_utils.REQ_CRITERIA.OPTIONAL_DEVICE

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.common.personal_reserves.personal_reserves_shared_model_utils.REQ_CRITERIA"
}

**Additional Topics:** Equipment and Consumables, User Interface

### gui.impl.common.personal_reserves.personal_reserves_shared_model_utils.REQ_CRITERIA.RECERTIFICATION_FORM

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.common.personal_reserves.personal_reserves_shared_model_utils.REQ_CRITERIA"
}

**Additional Topics:** Equipment and Consumables, User Interface

### gui.impl.common.personal_reserves.personal_reserves_shared_model_utils.REQ_CRITERIA.RECRUIT

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.common.personal_reserves.personal_reserves_shared_model_utils.REQ_CRITERIA"
}

**Additional Topics:** Equipment and Consumables, User Interface

### gui.impl.common.personal_reserves.personal_reserves_shared_model_utils.REQ_CRITERIA.REMOVABLE

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.common.personal_reserves.personal_reserves_shared_model_utils.REQ_CRITERIA"
}

**Additional Topics:** Equipment and Consumables, User Interface

### gui.impl.common.personal_reserves.personal_reserves_shared_model_utils.REQ_CRITERIA.SECRET

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.common.personal_reserves.personal_reserves_shared_model_utils.REQ_CRITERIA"
}

**Additional Topics:** Equipment and Consumables, User Interface

### gui.impl.common.personal_reserves.personal_reserves_shared_model_utils.REQ_CRITERIA.SHELL

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.common.personal_reserves.personal_reserves_shared_model_utils.REQ_CRITERIA"
}

**Additional Topics:** Ballistics and Shells, Equipment and Consumables, User Interface

### gui.impl.common.personal_reserves.personal_reserves_shared_model_utils.REQ_CRITERIA.TANKMAN

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.common.personal_reserves.personal_reserves_shared_model_utils.REQ_CRITERIA"
}

**Additional Topics:** Equipment and Consumables, User Interface, Vehicles

### gui.impl.common.personal_reserves.personal_reserves_shared_model_utils.REQ_CRITERIA.TYPE_CRITERIA

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (itemsTypeID, condition)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.common.personal_reserves.personal_reserves_shared_model_utils.REQ_CRITERIA"
}

**Additional Topics:** Equipment and Consumables, User Interface

### gui.impl.common.personal_reserves.personal_reserves_shared_model_utils.REQ_CRITERIA.UNLOCKED

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.common.personal_reserves.personal_reserves_shared_model_utils.REQ_CRITERIA"
}

**Additional Topics:** Equipment and Consumables, User Interface

### gui.impl.common.personal_reserves.personal_reserves_shared_model_utils.REQ_CRITERIA.VEHICLE

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.common.personal_reserves.personal_reserves_shared_model_utils.REQ_CRITERIA"
}

**Additional Topics:** Equipment and Consumables, User Interface, Vehicles

### gui.impl.common.personal_reserves.personal_reserves_shared_model_utils.ReserveKind

- Type: class
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "attribute_count": 19, 
  "attribute_names": [
    "CREDITS", 
    "CREWXP", 
    "FL_XP", 
    "FREEXP", 
    "FREEXPCREWXP", 
    "FREEXPMAINXP", 
    "GOLD", 
    "XP", 
    "_member_map_", 
    "_member_names_", 
    "_member_type_", 
    "_value2member_map_"
  ], 
  "bases": [
    "enum.Enum"
  ]
}

**Additional Topics:** Equipment and Consumables, User Interface

### gui.impl.common.personal_reserves.personal_reserves_shared_model_utils.ReserveKind._member_type_

- Type: method
- Evidence Levels: CONFIRMED

**Documentation:**

The most base type

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.common.personal_reserves.personal_reserves_shared_model_utils.ReserveKind"
}

**Additional Topics:** Equipment and Consumables, User Interface

### gui.impl.common.personal_reserves.personal_reserves_shared_model_utils.ReservesGroupModel

- Type: class
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "attribute_count": 10, 
  "attribute_names": [
    "_initialize", 
    "getCategory", 
    "getReserves", 
    "getReservesType", 
    "setCategory", 
    "setReserves"
  ], 
  "bases": [
    "frameworks.wulf.view.view_model.ViewModel"
  ]
}

**Additional Topics:** Equipment and Consumables, User Interface

### gui.impl.common.personal_reserves.personal_reserves_shared_model_utils.ReservesGroupModel._initialize

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.common.personal_reserves.personal_reserves_shared_model_utils.ReservesGroupModel"
}

**Additional Topics:** Equipment and Consumables, User Interface

### gui.impl.common.personal_reserves.personal_reserves_shared_model_utils.ReservesGroupModel.getCategory

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.common.personal_reserves.personal_reserves_shared_model_utils.ReservesGroupModel"
}

**Additional Topics:** Equipment and Consumables, User Interface

### gui.impl.common.personal_reserves.personal_reserves_shared_model_utils.ReservesGroupModel.getReserves

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.common.personal_reserves.personal_reserves_shared_model_utils.ReservesGroupModel"
}

**Additional Topics:** Equipment and Consumables, User Interface

### gui.impl.common.personal_reserves.personal_reserves_shared_model_utils.ReservesGroupModel.getReservesType

- Type: method
- Evidence Levels: CONFIRMED
- Signature: ()

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.common.personal_reserves.personal_reserves_shared_model_utils.ReservesGroupModel"
}

**Additional Topics:** Equipment and Consumables, User Interface

### gui.impl.common.personal_reserves.personal_reserves_shared_model_utils.ReservesGroupModel.setCategory

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, value)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.common.personal_reserves.personal_reserves_shared_model_utils.ReservesGroupModel"
}

**Additional Topics:** Equipment and Consumables, User Interface

### gui.impl.common.personal_reserves.personal_reserves_shared_model_utils.ReservesGroupModel.setReserves

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, value)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.common.personal_reserves.personal_reserves_shared_model_utils.ReservesGroupModel"
}

**Additional Topics:** Equipment and Consumables, User Interface

### gui.impl.common.personal_reserves.personal_reserves_shared_model_utils.addBoosterModel

- Type: function
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "callable": true
}

**Additional Topics:** Equipment and Consumables, User Interface

### gui.impl.common.personal_reserves.personal_reserves_shared_model_utils.addEventGroup

- Type: function
- Evidence Levels: CONFIRMED
- Signature: (groupArray, cache)

**Attributes and Metadata (JSON):**

{
  "callable": true
}

**Additional Topics:** Equipment and Consumables, Events and Handlers, User Interface

### gui.impl.common.personal_reserves.personal_reserves_shared_model_utils.addPersonalBoostersGroup

- Type: function
- Evidence Levels: CONFIRMED
- Signature: (resourceType, boosterModelDataByType, groupArray)

**Attributes and Metadata (JSON):**

{
  "callable": true
}

**Additional Topics:** Equipment and Consumables, User Interface

### gui.impl.common.personal_reserves.personal_reserves_shared_model_utils.addToReserveArrayByCategory

- Type: function
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "callable": true
}

**Additional Topics:** Equipment and Consumables, User Interface

### gui.impl.common.personal_reserves.personal_reserves_shared_model_utils.defaultdict

- Type: class
- Evidence Levels: CONFIRMED

**Documentation:**

defaultdict(default_factory[, ...]) --> dict with default factory

The default factory is called without arguments to produce
a new value when a key is not present, in __getitem__ only.
A defaultdict compares equal to a dict with the same items.
All remaining arguments are treated the same as if they were
passed to the dict constructor, including keyword arguments.

**Attributes and Metadata (JSON):**

{
  "attribute_count": 9, 
  "attribute_names": [
    "copy", 
    "default_factory"
  ], 
  "bases": [
    "__builtin__.dict"
  ]
}

**Additional Topics:** Client-Server Communication, Equipment and Consumables, User Interface

### gui.impl.common.personal_reserves.personal_reserves_shared_model_utils.defaultdict.copy

- Type: method
- Evidence Levels: CONFIRMED

**Documentation:**

D.copy() -> a shallow copy of D.

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.common.personal_reserves.personal_reserves_shared_model_utils.defaultdict"
}

**Additional Topics:** Equipment and Consumables, User Interface

### gui.impl.common.personal_reserves.personal_reserves_shared_model_utils.fillBoosterModelWithData

- Type: function
- Evidence Levels: CONFIRMED
- Signature: (model, booster)

**Attributes and Metadata (JSON):**

{
  "callable": true
}

**Additional Topics:** Equipment and Consumables, User Interface

### gui.impl.common.personal_reserves.personal_reserves_shared_model_utils.getBoosterGuiType

- Type: function
- Evidence Levels: CONFIRMED
- Signature: (boosterType)

**Attributes and Metadata (JSON):**

{
  "callable": true
}

**Additional Topics:** Equipment and Consumables, User Interface

### gui.impl.common.personal_reserves.personal_reserves_shared_model_utils.getFullNameForBoosterIcon

- Type: function
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "callable": true
}

**Additional Topics:** Equipment and Consumables, User Interface

### gui.impl.common.personal_reserves.personal_reserves_shared_model_utils.getGUIResourceOrder

- Type: function
- Evidence Levels: CONFIRMED
- Signature: (category, boostersByResource)

**Attributes and Metadata (JSON):**

{
  "callable": true
}

**Additional Topics:** Equipment and Consumables, User Interface, Resources and Configuration

### gui.impl.common.personal_reserves.personal_reserves_shared_model_utils.getNearestExpirationTimeAndCountForToday

- Type: function
- Evidence Levels: CONFIRMED
- Signature: (boosters)

**Attributes and Metadata (JSON):**

{
  "callable": true
}

**Additional Topics:** Equipment and Consumables, User Interface

### gui.impl.common.personal_reserves.personal_reserves_shared_model_utils.getNearestExpiryTimeAndAmountByGroup

- Type: function
- Evidence Levels: CONFIRMED
- Signature: (category, resourceType, cache)

**Attributes and Metadata (JSON):**

{
  "callable": true
}

**Additional Topics:** Equipment and Consumables, User Interface

### gui.impl.common.personal_reserves.personal_reserves_shared_model_utils.getPersonalBoosterModelDataByResourceType

- Type: function
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "callable": true
}

**Additional Topics:** Equipment and Consumables, User Interface, Resources and Configuration

### gui.impl.common.personal_reserves.personal_reserves_shared_model_utils.getReserveKind

- Type: function
- Evidence Levels: CONFIRMED
- Signature: (boosterType)

**Attributes and Metadata (JSON):**

{
  "callable": true
}

**Additional Topics:** Equipment and Consumables, User Interface

### gui.impl.common.personal_reserves.personal_reserves_shared_model_utils.getTotalBoostersByResourceType

- Type: function
- Evidence Levels: CONFIRMED
- Signature: (category, resourceType, cache)

**Attributes and Metadata (JSON):**

{
  "callable": true
}

**Additional Topics:** Equipment and Consumables, User Interface, Resources and Configuration

### gui.impl.common.personal_reserves.personal_reserves_shared_model_utils.getTotalLimitedBoostersByResourceType

- Type: function
- Evidence Levels: CONFIRMED
- Signature: (category, resourceType, cache)

**Attributes and Metadata (JSON):**

{
  "callable": true
}

**Additional Topics:** Equipment and Consumables, User Interface, Resources and Configuration

### gui.impl.common.personal_reserves.personal_reserves_shared_model_utils.iteritems

- Type: function
- Evidence Levels: CONFIRMED
- Signature: (obj, **kwargs)

**Attributes and Metadata (JSON):**

{
  "callable": true
}

**Additional Topics:** Equipment and Consumables, User Interface

### gui.impl.common.personal_reserves.personal_reserves_shared_model_utils.makeBonuses

- Type: function
- Evidence Levels: CONFIRMED
- Signature: (booster)

**Attributes and Metadata (JSON):**

{
  "callable": true
}

**Additional Topics:** Equipment and Consumables, User Interface

### gui.impl.common.personal_reserves.personal_reserves_shared_model_utils.makeLocalServerTime

- Type: function
- Evidence Levels: CONFIRMED
- Signature: (serverTime)

**Attributes and Metadata (JSON):**

{
  "callable": true
}

**Additional Topics:** Client-Server Communication, Equipment and Consumables, User Interface

### gui.impl.common.personal_reserves.personal_reserves_shared_model_utils.namedtuple

- Type: function
- Evidence Levels: CONFIRMED
- Signature: (*args, **kwargs)

**Attributes and Metadata (JSON):**

{
  "callable": true
}

**Additional Topics:** Equipment and Consumables, User Interface

### gui.impl.common.personal_reserves.personal_reserves_shared_model_utils.time

- Type: function
- Evidence Levels: CONFIRMED

**Documentation:**

time() -> floating point number

Return the current time in seconds since the Epoch.
Fractions of a second may be present if the system clock provides them.

**Attributes and Metadata (JSON):**

{
  "callable": true
}

**Additional Topics:** Equipment and Consumables, User Interface, Platform and System Integration

## Relationships

- gui.impl.common.personal_reserves.personal_reserves_shared_model_utils.defaultdict - **INHERITS** -> __builtin__.dict (Runtime class __bases__)
- gui.impl.common.personal_reserves.personal_reserves_shared_model_utils.defaultdict - **DECLARES_METHOD** -> gui.impl.common.personal_reserves.personal_reserves_shared_model_utils.defaultdict.copy (Runtime class dictionary)
- gui.impl.common.personal_reserves.personal_reserves_shared_model_utils.ReserveKind - **INHERITS** -> enum.Enum (Runtime class __bases__)
- gui.impl.common.personal_reserves.personal_reserves_shared_model_utils.ReserveKind - **DECLARES_METHOD** -> gui.impl.common.personal_reserves.personal_reserves_shared_model_utils.ReserveKind._member_type_ (Runtime class dictionary)
- gui.impl.common.personal_reserves.personal_reserves_shared_model_utils - **IMPORTS** -> typing (Runtime module namespace reference)
- gui.impl.common.personal_reserves.personal_reserves_shared_model_utils.ReservesGroupModel - **INHERITS** -> frameworks.wulf.view.view_model.ViewModel (Runtime class __bases__)
- gui.impl.common.personal_reserves.personal_reserves_shared_model_utils.ReservesGroupModel - **DECLARES_METHOD** -> gui.impl.common.personal_reserves.personal_reserves_shared_model_utils.ReservesGroupModel.setCategory (Runtime class dictionary)
- gui.impl.common.personal_reserves.personal_reserves_shared_model_utils.ReservesGroupModel - **DECLARES_METHOD** -> gui.impl.common.personal_reserves.personal_reserves_shared_model_utils.ReservesGroupModel.getCategory (Runtime class dictionary)
- gui.impl.common.personal_reserves.personal_reserves_shared_model_utils.ReservesGroupModel - **DECLARES_METHOD** -> gui.impl.common.personal_reserves.personal_reserves_shared_model_utils.ReservesGroupModel.getReservesType (Runtime class dictionary)
- gui.impl.common.personal_reserves.personal_reserves_shared_model_utils.ReservesGroupModel - **DECLARES_METHOD** -> gui.impl.common.personal_reserves.personal_reserves_shared_model_utils.ReservesGroupModel._initialize (Runtime class dictionary)
- gui.impl.common.personal_reserves.personal_reserves_shared_model_utils.ReservesGroupModel - **DECLARES_METHOD** -> gui.impl.common.personal_reserves.personal_reserves_shared_model_utils.ReservesGroupModel.setReserves (Runtime class dictionary)
- gui.impl.common.personal_reserves.personal_reserves_shared_model_utils.ReservesGroupModel - **DECLARES_METHOD** -> gui.impl.common.personal_reserves.personal_reserves_shared_model_utils.ReservesGroupModel.getReserves (Runtime class dictionary)
- gui.impl.common.personal_reserves.personal_reserves_shared_model_utils.GroupCategory - **INHERITS** -> enum.Enum (Runtime class __bases__)
- gui.impl.common.personal_reserves.personal_reserves_shared_model_utils.GroupCategory - **DECLARES_METHOD** -> gui.impl.common.personal_reserves.personal_reserves_shared_model_utils.GroupCategory._member_type_ (Runtime class dictionary)
- gui.impl.common.personal_reserves.personal_reserves_shared_model_utils.BoosterModelData - **INHERITS** -> gui.impl.common.personal_reserves.personal_reserves_shared_model_utils.BoosterModelArgs (Runtime class __bases__)
- gui.impl.common.personal_reserves.personal_reserves_shared_model_utils.BoosterModelData - **DECLARES_METHOD** -> gui.impl.common.personal_reserves.personal_reserves_shared_model_utils.BoosterModelData.validate (Runtime class dictionary)
- gui.impl.common.personal_reserves.personal_reserves_shared_model_utils.BoosterModelData - **DECLARES_METHOD** -> gui.impl.common.personal_reserves.personal_reserves_shared_model_utils.BoosterModelData.replace (Runtime class dictionary)
- gui.impl.common.personal_reserves.personal_reserves_shared_model_utils.BoosterUICommon - **INHERITS** -> gui.goodies.goodie_items._Goodie (Runtime class __bases__)
- gui.impl.common.personal_reserves.personal_reserves_shared_model_utils.BoosterUICommon - **DECLARES_PROPERTY** -> gui.impl.common.personal_reserves.personal_reserves_shared_model_utils.BoosterUICommon.category (Runtime property descriptor)
- gui.impl.common.personal_reserves.personal_reserves_shared_model_utils.BoosterUICommon - **DECLARES_PROPERTY** -> gui.impl.common.personal_reserves.personal_reserves_shared_model_utils.BoosterUICommon.description (Runtime property descriptor)
- gui.impl.common.personal_reserves.personal_reserves_shared_model_utils.BoosterUICommon - **DECLARES_PROPERTY** -> gui.impl.common.personal_reserves.personal_reserves_shared_model_utils.BoosterUICommon.boosterGuiType (Runtime property descriptor)
- gui.impl.common.personal_reserves.personal_reserves_shared_model_utils.BoosterUICommon - **DECLARES_PROPERTY** -> gui.impl.common.personal_reserves.personal_reserves_shared_model_utils.BoosterUICommon.boosterType (Runtime property descriptor)
- gui.impl.common.personal_reserves.personal_reserves_shared_model_utils.BoosterUICommon - **DECLARES_PROPERTY** -> gui.impl.common.personal_reserves.personal_reserves_shared_model_utils.BoosterUICommon.boosterID (Runtime property descriptor)
- gui.impl.common.personal_reserves.personal_reserves_shared_model_utils.BoosterUICommon - **DECLARES_METHOD** -> gui.impl.common.personal_reserves.personal_reserves_shared_model_utils.BoosterUICommon.getEffectTimeStr (Runtime class dictionary)
- gui.impl.common.personal_reserves.personal_reserves_shared_model_utils.BoosterUICommon - **DECLARES_METHOD** -> gui.impl.common.personal_reserves.personal_reserves_shared_model_utils.BoosterUICommon.getFullNameForResource (Runtime class dictionary)
- gui.impl.common.personal_reserves.personal_reserves_shared_model_utils.BoosterUICommon - **DECLARES_METHOD** -> gui.impl.common.personal_reserves.personal_reserves_shared_model_utils.BoosterUICommon.getIsPremium (Runtime class dictionary)
- gui.impl.common.personal_reserves.personal_reserves_shared_model_utils.BoosterUICommon - **DECLARES_PROPERTY** -> gui.impl.common.personal_reserves.personal_reserves_shared_model_utils.BoosterUICommon.bigTooltipIcon (Runtime property descriptor)
- gui.impl.common.personal_reserves.personal_reserves_shared_model_utils.BoosterUICommon - **DECLARES_METHOD** -> gui.impl.common.personal_reserves.personal_reserves_shared_model_utils.BoosterUICommon.getUsageLeftTimeStr (Runtime class dictionary)
- gui.impl.common.personal_reserves.personal_reserves_shared_model_utils.BoosterUICommon - **DECLARES_PROPERTY** -> gui.impl.common.personal_reserves.personal_reserves_shared_model_utils.BoosterUICommon.userName (Runtime property descriptor)
- gui.impl.common.personal_reserves.personal_reserves_shared_model_utils.BoosterUICommon - **DECLARES_METHOD** -> gui.impl.common.personal_reserves.personal_reserves_shared_model_utils.BoosterUICommon.getFormattedValue (Runtime class dictionary)
- gui.impl.common.personal_reserves.personal_reserves_shared_model_utils.BoosterUICommon - **DECLARES_METHOD** -> gui.impl.common.personal_reserves.personal_reserves_shared_model_utils.BoosterUICommon.getCooldownAsPercent (Runtime class dictionary)
- gui.impl.common.personal_reserves.personal_reserves_shared_model_utils.BoosterUICommon - **DECLARES_METHOD** -> gui.impl.common.personal_reserves.personal_reserves_shared_model_utils.BoosterUICommon.getIsAttainable (Runtime class dictionary)
- gui.impl.common.personal_reserves.personal_reserves_shared_model_utils.BoosterUICommon - **DECLARES_METHOD** -> gui.impl.common.personal_reserves.personal_reserves_shared_model_utils.BoosterUICommon.getUsageLeftTime (Runtime class dictionary)
- gui.impl.common.personal_reserves.personal_reserves_shared_model_utils.BoosterUICommon - **DECLARES_PROPERTY** -> gui.impl.common.personal_reserves.personal_reserves_shared_model_utils.BoosterUICommon.icon (Runtime property descriptor)
- gui.impl.common.personal_reserves.personal_reserves_shared_model_utils.BoosterUICommon - **DECLARES_PROPERTY** -> gui.impl.common.personal_reserves.personal_reserves_shared_model_utils.BoosterUICommon.bigIcon (Runtime property descriptor)
- gui.impl.common.personal_reserves.personal_reserves_shared_model_utils.BoosterCategory - **INHERITS** -> enum.Enum (Runtime class __bases__)
- gui.impl.common.personal_reserves.personal_reserves_shared_model_utils.BoosterCategory - **DECLARES_METHOD** -> gui.impl.common.personal_reserves.personal_reserves_shared_model_utils.BoosterCategory._member_type_ (Runtime class dictionary)
- gui.impl.common.personal_reserves.personal_reserves_shared_model_utils.REQ_CRITERIA - **INHERITS** -> __builtin__.object (Runtime class __bases__)
- gui.impl.common.personal_reserves.personal_reserves_shared_model_utils.REQ_CRITERIA - **DECLARES_METHOD** -> gui.impl.common.personal_reserves.personal_reserves_shared_model_utils.REQ_CRITERIA.TYPE_CRITERIA (Runtime class dictionary)
- gui.impl.common.personal_reserves.personal_reserves_shared_model_utils.REQ_CRITERIA - **DECLARES_METHOD** -> gui.impl.common.personal_reserves.personal_reserves_shared_model_utils.REQ_CRITERIA.CREW_ITEM (Runtime class dictionary)
- gui.impl.common.personal_reserves.personal_reserves_shared_model_utils.REQ_CRITERIA - **DECLARES_METHOD** -> gui.impl.common.personal_reserves.personal_reserves_shared_model_utils.REQ_CRITERIA.EQUIPMENT (Runtime class dictionary)
- gui.impl.common.personal_reserves.personal_reserves_shared_model_utils.REQ_CRITERIA - **DECLARES_METHOD** -> gui.impl.common.personal_reserves.personal_reserves_shared_model_utils.REQ_CRITERIA.MENTORING_LICENSE (Runtime class dictionary)
- gui.impl.common.personal_reserves.personal_reserves_shared_model_utils.REQ_CRITERIA - **DECLARES_METHOD** -> gui.impl.common.personal_reserves.personal_reserves_shared_model_utils.REQ_CRITERIA.EMPTY (Runtime class dictionary)
- gui.impl.common.personal_reserves.personal_reserves_shared_model_utils.REQ_CRITERIA - **DECLARES_METHOD** -> gui.impl.common.personal_reserves.personal_reserves_shared_model_utils.REQ_CRITERIA.ARTEFACT (Runtime class dictionary)
- gui.impl.common.personal_reserves.personal_reserves_shared_model_utils.REQ_CRITERIA - **DECLARES_METHOD** -> gui.impl.common.personal_reserves.personal_reserves_shared_model_utils.REQ_CRITERIA.INVENTORY_OR_UNLOCKED (Runtime class dictionary)
- gui.impl.common.personal_reserves.personal_reserves_shared_model_utils.REQ_CRITERIA - **DECLARES_METHOD** -> gui.impl.common.personal_reserves.personal_reserves_shared_model_utils.REQ_CRITERIA.NONE (Runtime class dictionary)
- gui.impl.common.personal_reserves.personal_reserves_shared_model_utils.REQ_CRITERIA - **DECLARES_METHOD** -> gui.impl.common.personal_reserves.personal_reserves_shared_model_utils.REQ_CRITERIA.SHELL (Runtime class dictionary)
- gui.impl.common.personal_reserves.personal_reserves_shared_model_utils.REQ_CRITERIA - **DECLARES_METHOD** -> gui.impl.common.personal_reserves.personal_reserves_shared_model_utils.REQ_CRITERIA.UNLOCKED (Runtime class dictionary)
- gui.impl.common.personal_reserves.personal_reserves_shared_model_utils.REQ_CRITERIA - **DECLARES_METHOD** -> gui.impl.common.personal_reserves.personal_reserves_shared_model_utils.REQ_CRITERIA.BATTLE_BOOSTER (Runtime class dictionary)
- gui.impl.common.personal_reserves.personal_reserves_shared_model_utils.REQ_CRITERIA - **DECLARES_METHOD** -> gui.impl.common.personal_reserves.personal_reserves_shared_model_utils.REQ_CRITERIA.ITEM_TYPES_NAMES (Runtime class dictionary)
- gui.impl.common.personal_reserves.personal_reserves_shared_model_utils.REQ_CRITERIA - **DECLARES_METHOD** -> gui.impl.common.personal_reserves.personal_reserves_shared_model_utils.REQ_CRITERIA.CUSTOM (Runtime class dictionary)
- gui.impl.common.personal_reserves.personal_reserves_shared_model_utils.REQ_CRITERIA - **DECLARES_METHOD** -> gui.impl.common.personal_reserves.personal_reserves_shared_model_utils.REQ_CRITERIA.SECRET (Runtime class dictionary)
- gui.impl.common.personal_reserves.personal_reserves_shared_model_utils.REQ_CRITERIA - **DECLARES_METHOD** -> gui.impl.common.personal_reserves.personal_reserves_shared_model_utils.REQ_CRITERIA.DISCLOSABLE (Runtime class dictionary)
- gui.impl.common.personal_reserves.personal_reserves_shared_model_utils.REQ_CRITERIA - **DECLARES_METHOD** -> gui.impl.common.personal_reserves.personal_reserves_shared_model_utils.REQ_CRITERIA.CUSTOMIZATION (Runtime class dictionary)
- gui.impl.common.personal_reserves.personal_reserves_shared_model_utils.REQ_CRITERIA - **DECLARES_METHOD** -> gui.impl.common.personal_reserves.personal_reserves_shared_model_utils.REQ_CRITERIA.RECERTIFICATION_FORM (Runtime class dictionary)
- gui.impl.common.personal_reserves.personal_reserves_shared_model_utils.REQ_CRITERIA - **DECLARES_METHOD** -> gui.impl.common.personal_reserves.personal_reserves_shared_model_utils.REQ_CRITERIA.DISCOUNT_SELL (Runtime class dictionary)
- gui.impl.common.personal_reserves.personal_reserves_shared_model_utils.REQ_CRITERIA - **DECLARES_METHOD** -> gui.impl.common.personal_reserves.personal_reserves_shared_model_utils.REQ_CRITERIA.COLLECTIBLE (Runtime class dictionary)
- gui.impl.common.personal_reserves.personal_reserves_shared_model_utils.REQ_CRITERIA - **DECLARES_METHOD** -> gui.impl.common.personal_reserves.personal_reserves_shared_model_utils.REQ_CRITERIA.IN_CD_LIST (Runtime class dictionary)
- gui.impl.common.personal_reserves.personal_reserves_shared_model_utils.REQ_CRITERIA - **DECLARES_METHOD** -> gui.impl.common.personal_reserves.personal_reserves_shared_model_utils.REQ_CRITERIA.RECRUIT (Runtime class dictionary)
- gui.impl.common.personal_reserves.personal_reserves_shared_model_utils.REQ_CRITERIA - **DECLARES_METHOD** -> gui.impl.common.personal_reserves.personal_reserves_shared_model_utils.REQ_CRITERIA.NATIONS (Runtime class dictionary)
- gui.impl.common.personal_reserves.personal_reserves_shared_model_utils.REQ_CRITERIA - **DECLARES_METHOD** -> gui.impl.common.personal_reserves.personal_reserves_shared_model_utils.REQ_CRITERIA.IN_OWNERSHIP (Runtime class dictionary)
- gui.impl.common.personal_reserves.personal_reserves_shared_model_utils.REQ_CRITERIA - **DECLARES_METHOD** -> gui.impl.common.personal_reserves.personal_reserves_shared_model_utils.REQ_CRITERIA.INVENTORY (Runtime class dictionary)
- gui.impl.common.personal_reserves.personal_reserves_shared_model_utils.REQ_CRITERIA - **DECLARES_METHOD** -> gui.impl.common.personal_reserves.personal_reserves_shared_model_utils.REQ_CRITERIA.REMOVABLE (Runtime class dictionary)
- gui.impl.common.personal_reserves.personal_reserves_shared_model_utils.REQ_CRITERIA - **DECLARES_METHOD** -> gui.impl.common.personal_reserves.personal_reserves_shared_model_utils.REQ_CRITERIA.VEHICLE (Runtime class dictionary)
- gui.impl.common.personal_reserves.personal_reserves_shared_model_utils.REQ_CRITERIA - **DECLARES_METHOD** -> gui.impl.common.personal_reserves.personal_reserves_shared_model_utils.REQ_CRITERIA.DISCOUNT_BUY (Runtime class dictionary)
- gui.impl.common.personal_reserves.personal_reserves_shared_model_utils.REQ_CRITERIA - **DECLARES_METHOD** -> gui.impl.common.personal_reserves.personal_reserves_shared_model_utils.REQ_CRITERIA.TANKMAN (Runtime class dictionary)
- gui.impl.common.personal_reserves.personal_reserves_shared_model_utils.REQ_CRITERIA - **DECLARES_METHOD** -> gui.impl.common.personal_reserves.personal_reserves_shared_model_utils.REQ_CRITERIA.BADGE (Runtime class dictionary)
- gui.impl.common.personal_reserves.personal_reserves_shared_model_utils.REQ_CRITERIA - **DECLARES_METHOD** -> gui.impl.common.personal_reserves.personal_reserves_shared_model_utils.REQ_CRITERIA.HIDDEN (Runtime class dictionary)
- gui.impl.common.personal_reserves.personal_reserves_shared_model_utils.REQ_CRITERIA - **DECLARES_METHOD** -> gui.impl.common.personal_reserves.personal_reserves_shared_model_utils.REQ_CRITERIA.ALL (Runtime class dictionary)
- gui.impl.common.personal_reserves.personal_reserves_shared_model_utils.REQ_CRITERIA - **DECLARES_METHOD** -> gui.impl.common.personal_reserves.personal_reserves_shared_model_utils.REQ_CRITERIA.INNATION_IDS (Runtime class dictionary)
- gui.impl.common.personal_reserves.personal_reserves_shared_model_utils.REQ_CRITERIA - **DECLARES_METHOD** -> gui.impl.common.personal_reserves.personal_reserves_shared_model_utils.REQ_CRITERIA.ITEM_TYPES (Runtime class dictionary)
- gui.impl.common.personal_reserves.personal_reserves_shared_model_utils.REQ_CRITERIA - **DECLARES_METHOD** -> gui.impl.common.personal_reserves.personal_reserves_shared_model_utils.REQ_CRITERIA.OPTIONAL_DEVICE (Runtime class dictionary)
- gui.impl.common.personal_reserves.personal_reserves_shared_model_utils.REQ_CRITERIA - **DECLARES_METHOD** -> gui.impl.common.personal_reserves.personal_reserves_shared_model_utils.REQ_CRITERIA.CREW_SKINS (Runtime class dictionary)
- gui.impl.common.personal_reserves.personal_reserves_shared_model_utils.REQ_CRITERIA - **DECLARES_METHOD** -> gui.impl.common.personal_reserves.personal_reserves_shared_model_utils.REQ_CRITERIA.DEMOUNT_KIT (Runtime class dictionary)
- gui.impl.common.personal_reserves.personal_reserves_shared_model_utils.REQ_CRITERIA - **DECLARES_METHOD** -> gui.impl.common.personal_reserves.personal_reserves_shared_model_utils.REQ_CRITERIA.BOOSTER (Runtime class dictionary)
- gui.impl.common.personal_reserves.personal_reserves_shared_model_utils.BoosterModel - **INHERITS** -> frameworks.wulf.view.view_model.ViewModel (Runtime class __bases__)
- gui.impl.common.personal_reserves.personal_reserves_shared_model_utils.BoosterModel - **DECLARES_METHOD** -> gui.impl.common.personal_reserves.personal_reserves_shared_model_utils.BoosterModel.setReserveKind (Runtime class dictionary)
- gui.impl.common.personal_reserves.personal_reserves_shared_model_utils.BoosterModel - **DECLARES_METHOD** -> gui.impl.common.personal_reserves.personal_reserves_shared_model_utils.BoosterModel.getReserveKind (Runtime class dictionary)
- gui.impl.common.personal_reserves.personal_reserves_shared_model_utils.BoosterModel - **DECLARES_METHOD** -> gui.impl.common.personal_reserves.personal_reserves_shared_model_utils.BoosterModel.setInDepotExpirableAmount (Runtime class dictionary)
- gui.impl.common.personal_reserves.personal_reserves_shared_model_utils.BoosterModel - **DECLARES_METHOD** -> gui.impl.common.personal_reserves.personal_reserves_shared_model_utils.BoosterModel.getInDepotExpirableAmount (Runtime class dictionary)
- gui.impl.common.personal_reserves.personal_reserves_shared_model_utils.BoosterModel - **DECLARES_METHOD** -> gui.impl.common.personal_reserves.personal_reserves_shared_model_utils.BoosterModel.getMaxBonus (Runtime class dictionary)
- gui.impl.common.personal_reserves.personal_reserves_shared_model_utils.BoosterModel - **DECLARES_METHOD** -> gui.impl.common.personal_reserves.personal_reserves_shared_model_utils.BoosterModel.setTotalDuration (Runtime class dictionary)
- gui.impl.common.personal_reserves.personal_reserves_shared_model_utils.BoosterModel - **DECLARES_METHOD** -> gui.impl.common.personal_reserves.personal_reserves_shared_model_utils.BoosterModel.getPriceType (Runtime class dictionary)
- gui.impl.common.personal_reserves.personal_reserves_shared_model_utils.BoosterModel - **DECLARES_METHOD** -> gui.impl.common.personal_reserves.personal_reserves_shared_model_utils.BoosterModel.getIsPremium (Runtime class dictionary)
- gui.impl.common.personal_reserves.personal_reserves_shared_model_utils.BoosterModel - **DECLARES_METHOD** -> gui.impl.common.personal_reserves.personal_reserves_shared_model_utils.BoosterModel.setIconId (Runtime class dictionary)
- gui.impl.common.personal_reserves.personal_reserves_shared_model_utils.BoosterModel - **DECLARES_METHOD** -> gui.impl.common.personal_reserves.personal_reserves_shared_model_utils.BoosterModel.getIconId (Runtime class dictionary)
- gui.impl.common.personal_reserves.personal_reserves_shared_model_utils.BoosterModel - **DECLARES_METHOD** -> gui.impl.common.personal_reserves.personal_reserves_shared_model_utils.BoosterModel.setWillExpireAfter (Runtime class dictionary)
- gui.impl.common.personal_reserves.personal_reserves_shared_model_utils.BoosterModel - **DECLARES_METHOD** -> gui.impl.common.personal_reserves.personal_reserves_shared_model_utils.BoosterModel.getTotalDuration (Runtime class dictionary)
- gui.impl.common.personal_reserves.personal_reserves_shared_model_utils.BoosterModel - **DECLARES_METHOD** -> gui.impl.common.personal_reserves.personal_reserves_shared_model_utils.BoosterModel.setIsNew (Runtime class dictionary)
- gui.impl.common.personal_reserves.personal_reserves_shared_model_utils.BoosterModel - **DECLARES_METHOD** -> gui.impl.common.personal_reserves.personal_reserves_shared_model_utils.BoosterModel.setBoosterID (Runtime class dictionary)
- gui.impl.common.personal_reserves.personal_reserves_shared_model_utils.BoosterModel - **DECLARES_METHOD** -> gui.impl.common.personal_reserves.personal_reserves_shared_model_utils.BoosterModel.getWillExpireAfter (Runtime class dictionary)
- gui.impl.common.personal_reserves.personal_reserves_shared_model_utils.BoosterModel - **DECLARES_METHOD** -> gui.impl.common.personal_reserves.personal_reserves_shared_model_utils.BoosterModel.getInDepot (Runtime class dictionary)
- gui.impl.common.personal_reserves.personal_reserves_shared_model_utils.BoosterModel - **DECLARES_METHOD** -> gui.impl.common.personal_reserves.personal_reserves_shared_model_utils.BoosterModel.getIsNew (Runtime class dictionary)
- gui.impl.common.personal_reserves.personal_reserves_shared_model_utils.BoosterModel - **DECLARES_METHOD** -> gui.impl.common.personal_reserves.personal_reserves_shared_model_utils.BoosterModel.setInactivationTime (Runtime class dictionary)
- gui.impl.common.personal_reserves.personal_reserves_shared_model_utils.BoosterModel - **DECLARES_METHOD** -> gui.impl.common.personal_reserves.personal_reserves_shared_model_utils.BoosterModel.setState (Runtime class dictionary)
- gui.impl.common.personal_reserves.personal_reserves_shared_model_utils.BoosterModel - **DECLARES_METHOD** -> gui.impl.common.personal_reserves.personal_reserves_shared_model_utils.BoosterModel.setNextExpirationAmount (Runtime class dictionary)
- gui.impl.common.personal_reserves.personal_reserves_shared_model_utils.BoosterModel - **DECLARES_METHOD** -> gui.impl.common.personal_reserves.personal_reserves_shared_model_utils.BoosterModel.getState (Runtime class dictionary)
- gui.impl.common.personal_reserves.personal_reserves_shared_model_utils.BoosterModel - **DECLARES_METHOD** -> gui.impl.common.personal_reserves.personal_reserves_shared_model_utils.BoosterModel.getInactivationTime (Runtime class dictionary)
- gui.impl.common.personal_reserves.personal_reserves_shared_model_utils.BoosterModel - **DECLARES_METHOD** -> gui.impl.common.personal_reserves.personal_reserves_shared_model_utils.BoosterModel.setIsExpiringSoon (Runtime class dictionary)
- gui.impl.common.personal_reserves.personal_reserves_shared_model_utils.BoosterModel - **DECLARES_PROPERTY** -> gui.impl.common.personal_reserves.personal_reserves_shared_model_utils.BoosterModel.price (Runtime property descriptor)
- gui.impl.common.personal_reserves.personal_reserves_shared_model_utils.BoosterModel - **DECLARES_METHOD** -> gui.impl.common.personal_reserves.personal_reserves_shared_model_utils.BoosterModel.getNextExpirationAmount (Runtime class dictionary)
- gui.impl.common.personal_reserves.personal_reserves_shared_model_utils.BoosterModel - **DECLARES_METHOD** -> gui.impl.common.personal_reserves.personal_reserves_shared_model_utils.BoosterModel.getIsExpiringSoon (Runtime class dictionary)
- gui.impl.common.personal_reserves.personal_reserves_shared_model_utils.BoosterModel - **DECLARES_METHOD** -> gui.impl.common.personal_reserves.personal_reserves_shared_model_utils.BoosterModel.setReserveType (Runtime class dictionary)
- gui.impl.common.personal_reserves.personal_reserves_shared_model_utils.BoosterModel - **DECLARES_METHOD** -> gui.impl.common.personal_reserves.personal_reserves_shared_model_utils.BoosterModel.setNextExpirationTime (Runtime class dictionary)
- gui.impl.common.personal_reserves.personal_reserves_shared_model_utils.BoosterModel - **DECLARES_METHOD** -> gui.impl.common.personal_reserves.personal_reserves_shared_model_utils.BoosterModel.getMinBonus (Runtime class dictionary)
- gui.impl.common.personal_reserves.personal_reserves_shared_model_utils.BoosterModel - **DECLARES_METHOD** -> gui.impl.common.personal_reserves.personal_reserves_shared_model_utils.BoosterModel.getNextExpirationTime (Runtime class dictionary)
- gui.impl.common.personal_reserves.personal_reserves_shared_model_utils.BoosterModel - **DECLARES_METHOD** -> gui.impl.common.personal_reserves.personal_reserves_shared_model_utils.BoosterModel.setMaxBonus (Runtime class dictionary)
- gui.impl.common.personal_reserves.personal_reserves_shared_model_utils.BoosterModel - **DECLARES_METHOD** -> gui.impl.common.personal_reserves.personal_reserves_shared_model_utils.BoosterModel.getReserveType (Runtime class dictionary)
- gui.impl.common.personal_reserves.personal_reserves_shared_model_utils.BoosterModel - **DECLARES_METHOD** -> gui.impl.common.personal_reserves.personal_reserves_shared_model_utils.BoosterModel.setIsPremium (Runtime class dictionary)
- gui.impl.common.personal_reserves.personal_reserves_shared_model_utils.BoosterModel - **DECLARES_METHOD** -> gui.impl.common.personal_reserves.personal_reserves_shared_model_utils.BoosterModel._initialize (Runtime class dictionary)
- gui.impl.common.personal_reserves.personal_reserves_shared_model_utils.BoosterModel - **DECLARES_METHOD** -> gui.impl.common.personal_reserves.personal_reserves_shared_model_utils.BoosterModel.getBoosterID (Runtime class dictionary)
- gui.impl.common.personal_reserves.personal_reserves_shared_model_utils.BoosterModel - **DECLARES_METHOD** -> gui.impl.common.personal_reserves.personal_reserves_shared_model_utils.BoosterModel.setMinBonus (Runtime class dictionary)
- gui.impl.common.personal_reserves.personal_reserves_shared_model_utils.BoosterModel - **DECLARES_METHOD** -> gui.impl.common.personal_reserves.personal_reserves_shared_model_utils.BoosterModel.setInDepot (Runtime class dictionary)
- gui.impl.common.personal_reserves.personal_reserves_shared_model_utils.Booster - **INHERITS** -> gui.goodies.goodie_items.BoosterUICommon (Runtime class __bases__)
- gui.impl.common.personal_reserves.personal_reserves_shared_model_utils.Booster - **DECLARES_PROPERTY** -> gui.impl.common.personal_reserves.personal_reserves_shared_model_utils.Booster.inCooldown (Runtime property descriptor)
- gui.impl.common.personal_reserves.personal_reserves_shared_model_utils.Booster - **DECLARES_METHOD** -> gui.impl.common.personal_reserves.personal_reserves_shared_model_utils.Booster.getQualityIcon (Runtime class dictionary)
- gui.impl.common.personal_reserves.personal_reserves_shared_model_utils.Booster - **DECLARES_METHOD** -> gui.impl.common.personal_reserves.personal_reserves_shared_model_utils.Booster.getTypeAsString (Runtime class dictionary)
- gui.impl.common.personal_reserves.personal_reserves_shared_model_utils.Booster - **DECLARES_METHOD** -> gui.impl.common.personal_reserves.personal_reserves_shared_model_utils.Booster.getShortLeftTimeStr (Runtime class dictionary)
- gui.impl.common.personal_reserves.personal_reserves_shared_model_utils.Booster - **DECLARES_METHOD** -> gui.impl.common.personal_reserves.personal_reserves_shared_model_utils.Booster.getBonusDescription (Runtime class dictionary)
- gui.impl.common.personal_reserves.personal_reserves_shared_model_utils.Booster - **DECLARES_METHOD** -> gui.impl.common.personal_reserves.personal_reserves_shared_model_utils.Booster.getShopIcon (Runtime class dictionary)
- gui.impl.common.personal_reserves.personal_reserves_shared_model_utils.Booster - **DECLARES_METHOD** -> gui.impl.common.personal_reserves.personal_reserves_shared_model_utils.Booster._Booster__getActiveResources (Runtime class dictionary)
- gui.impl.common.personal_reserves.personal_reserves_shared_model_utils.Booster - **DECLARES_PROPERTY** -> gui.impl.common.personal_reserves.personal_reserves_shared_model_utils.Booster.quality (Runtime property descriptor)
- gui.impl.common.personal_reserves.personal_reserves_shared_model_utils.Booster - **DECLARES_PROPERTY** -> gui.impl.common.personal_reserves.personal_reserves_shared_model_utils.Booster.category (Runtime property descriptor)
- gui.impl.common.personal_reserves.personal_reserves_shared_model_utils.Booster - **DECLARES_PROPERTY** -> gui.impl.common.personal_reserves.personal_reserves_shared_model_utils.Booster.longDescriptionSpecial (Runtime property descriptor)
- gui.impl.common.personal_reserves.personal_reserves_shared_model_utils.Booster - **DECLARES_METHOD** -> gui.impl.common.personal_reserves.personal_reserves_shared_model_utils.Booster._Booster__readyForEvent (Runtime class dictionary)
- gui.impl.common.personal_reserves.personal_reserves_shared_model_utils.Booster - **DECLARES_METHOD** -> gui.impl.common.personal_reserves.personal_reserves_shared_model_utils.Booster.getExpiryDateStr (Runtime class dictionary)
- gui.impl.common.personal_reserves.personal_reserves_shared_model_utils.Booster - **DECLARES_PROPERTY** -> gui.impl.common.personal_reserves.personal_reserves_shared_model_utils.Booster.isReadyToActivate (Runtime property descriptor)
- gui.impl.common.personal_reserves.personal_reserves_shared_model_utils.Booster - **DECLARES_PROPERTY** -> gui.impl.common.personal_reserves.personal_reserves_shared_model_utils.Booster.shortDescriptionSpecial (Runtime property descriptor)
- gui.impl.common.personal_reserves.personal_reserves_shared_model_utils.Booster - **DECLARES_PROPERTY** -> gui.impl.common.personal_reserves.personal_reserves_shared_model_utils.Booster.isHidden (Runtime property descriptor)
- gui.impl.common.personal_reserves.personal_reserves_shared_model_utils.Booster - **DECLARES_PROPERTY** -> gui.impl.common.personal_reserves.personal_reserves_shared_model_utils.Booster.sellPrices (Runtime property descriptor)
- gui.impl.common.personal_reserves.personal_reserves_shared_model_utils.Booster - **DECLARES_METHOD** -> gui.impl.common.personal_reserves.personal_reserves_shared_model_utils.Booster.getSellPrice (Runtime class dictionary)
- gui.impl.common.personal_reserves.personal_reserves_shared_model_utils.Booster - **DECLARES_METHOD** -> gui.impl.common.personal_reserves.personal_reserves_shared_model_utils.Booster._Booster__getActiveBoostersByCategory (Runtime class dictionary)
- gui.impl.common.personal_reserves.personal_reserves_shared_model_utils.Booster - **DECLARES_METHOD** -> gui.impl.common.personal_reserves.personal_reserves_shared_model_utils.Booster._Booster__getActiveBoosterTypes (Runtime class dictionary)
- gui.impl.common.personal_reserves.personal_reserves_shared_model_utils.Booster - **DECLARES_METHOD** -> gui.impl.common.personal_reserves.personal_reserves_shared_model_utils.Booster.getDescription (Runtime class dictionary)
- gui.impl.common.personal_reserves.personal_reserves_shared_model_utils.Booster - **DECLARES_METHOD** -> gui.impl.common.personal_reserves.personal_reserves_shared_model_utils.Booster.mayPurchase (Runtime class dictionary)
- gui.impl.common.personal_reserves.personal_reserves_shared_model_utils.Booster - **DECLARES_PROPERTY** -> gui.impl.common.personal_reserves.personal_reserves_shared_model_utils.Booster.isReadyToUse (Runtime property descriptor)
- gui.impl.common.personal_reserves.personal_reserves_shared_model_utils.Booster - **DECLARES_METHOD** -> gui.impl.common.personal_reserves.personal_reserves_shared_model_utils.Booster.getBuyPrice (Runtime class dictionary)
- gui.impl.common.personal_reserves.personal_reserves_shared_model_utils.Booster - **DECLARES_PROPERTY** -> gui.impl.common.personal_reserves.personal_reserves_shared_model_utils.Booster.isReadyToUpdate (Runtime property descriptor)
- gui.impl.common.personal_reserves.personal_reserves_shared_model_utils.Booster - **DECLARES_METHOD** -> gui.impl.common.personal_reserves.personal_reserves_shared_model_utils.Booster._isEnoughMoney (Runtime class dictionary)
- gui.impl.common.personal_reserves.personal_reserves_shared_model_utils.Booster - **DECLARES_METHOD** -> gui.impl.common.personal_reserves.personal_reserves_shared_model_utils.Booster._Booster__buildPrice (Runtime class dictionary)
- gui.impl.common.personal_reserves.personal_reserves_shared_model_utils.Booster - **DECLARES_METHOD** -> gui.impl.common.personal_reserves.personal_reserves_shared_model_utils.Booster.getExpiryDate (Runtime class dictionary)
- gui.impl.common.personal_reserves.personal_reserves_shared_model_utils.Booster - **DECLARES_PROPERTY** -> gui.impl.common.personal_reserves.personal_reserves_shared_model_utils.Booster.isEventBooster (Runtime property descriptor)
- gui.impl.common.personal_reserves.personal_reserves_shared_model_utils.Booster - **DECLARES_PROPERTY** -> gui.impl.common.personal_reserves.personal_reserves_shared_model_utils.Booster.buyPrices (Runtime property descriptor)
- gui.impl.common.personal_reserves.personal_reserves_shared_model_utils.Booster - **DECLARES_METHOD** -> gui.impl.common.personal_reserves.personal_reserves_shared_model_utils.Booster.getIsAttainable (Runtime class dictionary)
- gui.impl.common.personal_reserves.personal_reserves_shared_model_utils.Booster - **DECLARES_PROPERTY** -> gui.impl.common.personal_reserves.personal_reserves_shared_model_utils.Booster.kpi (Runtime property descriptor)
- gui.impl.common.personal_reserves.personal_reserves_shared_model_utils.Booster - **DECLARES_PROPERTY** -> gui.impl.common.personal_reserves.personal_reserves_shared_model_utils.Booster.isAvailable (Runtime property descriptor)