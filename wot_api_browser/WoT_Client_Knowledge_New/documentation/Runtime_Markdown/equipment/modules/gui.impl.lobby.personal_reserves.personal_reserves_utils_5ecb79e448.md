# gui.impl.lobby.personal_reserves.personal_reserves_utils

- **Source:** REPL
- **Source Status:** CONFIRMED
- **Topic:** Equipment and Consumables
- **Identifier:** REPL://module/gui.impl.lobby.personal_reserves.personal_reserves_utils
- **Objects:** 154
- **Updated:** 2026-12-02 11:12:57

## Objects

### gui.impl.lobby.personal_reserves.personal_reserves_utils

- Type: module
- Evidence Levels: CONFIRMED

**Representation:**

scripts/client/gui/impl/lobby/personal_reserves/personal_reserves_utils.pyc

**Attributes and Metadata (JSON):**

{
  "attribute_count": 43, 
  "attribute_names": [
    "Array", 
    "BoosterCategory", 
    "CLAN_RESOURCE_ORDER_BY_GROUP", 
    "CategoryType", 
    "DisabledCategory", 
    "EVENT_RESOURCE_ORDER", 
    "GOODIE_RESOURCE_TYPE", 
    "GOODIE_STATE", 
    "IBoostersStateProvider", 
    "IGoodiesCache", 
    "IWebController", 
    "ONE_DAY", 
    "PERSONAL_RESOURCE_ORDER", 
    "PREMIUM_BOOSTER_IDS", 
    "REQ_CRITERIA", 
    "RequestCriteria", 
    "_BOOSTER_CATEGORY_TO_MODEL_ENUM", 
    "addDisabledCategories", 
    "canBuyBooster", 
    "findNearestExpiryTimeInBoostersList", 
    "generatePersonalReserveTick", 
    "getActiveBoosters", 
    "getActiveClanBoosters", 
    "getBoostersInGroup", 
    "getGUIResourceOrder", 
    "getNearestExpirationTimeAndCountForToday", 
    "getNearestExpiryTimeAndAmountByGroup", 
    "getNearestExpiryTimeForToday", 
    "getSummedBoosterCount", 
    "getTotalBoostersByResourceAndPremium", 
    "getTotalBoostersByResourceType", 
    "getTotalLimitedBoostersByResourceType", 
    "getTotalLimitedReserves", 
    "getTotalReadyReserves", 
    "isCategoryActive", 
    "replace_none_kwargs", 
    "typing"
  ]
}

**Additional Topics:** User Interface

### gui.impl.lobby.personal_reserves.personal_reserves_utils.Array

- Type: class
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "attribute_count": 47, 
  "attribute_names": [
    "_abc_cache", 
    "_abc_generic_negative_cache", 
    "_abc_generic_negative_cache_version", 
    "_abc_registry", 
    "_gorg", 
    "addArray", 
    "addBool", 
    "addMap", 
    "addNumber", 
    "addReal", 
    "addResource", 
    "addString", 
    "addViewModel", 
    "clear", 
    "getValue", 
    "invalidate", 
    "remove", 
    "removeValues", 
    "reserve", 
    "setArray", 
    "setBool", 
    "setMap", 
    "setNumber", 
    "setReal", 
    "setResource", 
    "setString", 
    "setViewModel", 
    "slots", 
    "transaction"
  ], 
  "bases": [
    "typing.Iterable"
  ]
}

**Additional Topics:** User Interface

### gui.impl.lobby.personal_reserves.personal_reserves_utils.Array._gorg

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.personal_reserves.personal_reserves_utils.Array"
}

**Additional Topics:** User Interface

### gui.impl.lobby.personal_reserves.personal_reserves_utils.Array.addArray

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, value)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.personal_reserves.personal_reserves_utils.Array"
}

**Additional Topics:** User Interface

### gui.impl.lobby.personal_reserves.personal_reserves_utils.Array.addBool

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, value)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.personal_reserves.personal_reserves_utils.Array"
}

**Additional Topics:** User Interface

### gui.impl.lobby.personal_reserves.personal_reserves_utils.Array.addMap

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, value)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.personal_reserves.personal_reserves_utils.Array"
}

**Additional Topics:** User Interface

### gui.impl.lobby.personal_reserves.personal_reserves_utils.Array.addNumber

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, value)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.personal_reserves.personal_reserves_utils.Array"
}

**Additional Topics:** User Interface

### gui.impl.lobby.personal_reserves.personal_reserves_utils.Array.addReal

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, value)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.personal_reserves.personal_reserves_utils.Array"
}

**Additional Topics:** User Interface

### gui.impl.lobby.personal_reserves.personal_reserves_utils.Array.addResource

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, value)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.personal_reserves.personal_reserves_utils.Array"
}

**Additional Topics:** User Interface, Resources and Configuration

### gui.impl.lobby.personal_reserves.personal_reserves_utils.Array.addString

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, value)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.personal_reserves.personal_reserves_utils.Array"
}

**Additional Topics:** User Interface

### gui.impl.lobby.personal_reserves.personal_reserves_utils.Array.addViewModel

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, value)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.personal_reserves.personal_reserves_utils.Array"
}

**Additional Topics:** User Interface, Battle Modes and Scenarios

### gui.impl.lobby.personal_reserves.personal_reserves_utils.Array.clear

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.personal_reserves.personal_reserves_utils.Array"
}

**Additional Topics:** User Interface

### gui.impl.lobby.personal_reserves.personal_reserves_utils.Array.getValue

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, index)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.personal_reserves.personal_reserves_utils.Array"
}

**Additional Topics:** User Interface

### gui.impl.lobby.personal_reserves.personal_reserves_utils.Array.invalidate

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.personal_reserves.personal_reserves_utils.Array"
}

**Additional Topics:** User Interface, Security and Validation

### gui.impl.lobby.personal_reserves.personal_reserves_utils.Array.remove

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, index)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.personal_reserves.personal_reserves_utils.Array"
}

**Additional Topics:** User Interface

### gui.impl.lobby.personal_reserves.personal_reserves_utils.Array.removeValues

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, indexes)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.personal_reserves.personal_reserves_utils.Array"
}

**Additional Topics:** User Interface

### gui.impl.lobby.personal_reserves.personal_reserves_utils.Array.reserve

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, capacity)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.personal_reserves.personal_reserves_utils.Array"
}

**Additional Topics:** User Interface

### gui.impl.lobby.personal_reserves.personal_reserves_utils.Array.setArray

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, index, value)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.personal_reserves.personal_reserves_utils.Array"
}

**Additional Topics:** User Interface

### gui.impl.lobby.personal_reserves.personal_reserves_utils.Array.setBool

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, index, value)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.personal_reserves.personal_reserves_utils.Array"
}

**Additional Topics:** User Interface

### gui.impl.lobby.personal_reserves.personal_reserves_utils.Array.setMap

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, index, value)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.personal_reserves.personal_reserves_utils.Array"
}

**Additional Topics:** User Interface

### gui.impl.lobby.personal_reserves.personal_reserves_utils.Array.setNumber

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, index, value)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.personal_reserves.personal_reserves_utils.Array"
}

**Additional Topics:** User Interface

### gui.impl.lobby.personal_reserves.personal_reserves_utils.Array.setReal

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, index, value)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.personal_reserves.personal_reserves_utils.Array"
}

**Additional Topics:** User Interface

### gui.impl.lobby.personal_reserves.personal_reserves_utils.Array.setResource

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, index, value)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.personal_reserves.personal_reserves_utils.Array"
}

**Additional Topics:** User Interface, Resources and Configuration

### gui.impl.lobby.personal_reserves.personal_reserves_utils.Array.setString

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, index, value)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.personal_reserves.personal_reserves_utils.Array"
}

**Additional Topics:** User Interface

### gui.impl.lobby.personal_reserves.personal_reserves_utils.Array.setViewModel

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, index, value)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.personal_reserves.personal_reserves_utils.Array"
}

**Additional Topics:** User Interface, Battle Modes and Scenarios

### gui.impl.lobby.personal_reserves.personal_reserves_utils.Array.transaction

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (*args, **kwds)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.personal_reserves.personal_reserves_utils.Array"
}

**Additional Topics:** User Interface, Store and Purchases

### gui.impl.lobby.personal_reserves.personal_reserves_utils.BoosterCategory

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

**Additional Topics:** User Interface

### gui.impl.lobby.personal_reserves.personal_reserves_utils.BoosterCategory._member_type_

- Type: method
- Evidence Levels: CONFIRMED

**Documentation:**

The most base type

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.personal_reserves.personal_reserves_utils.BoosterCategory"
}

**Additional Topics:** User Interface

### gui.impl.lobby.personal_reserves.personal_reserves_utils.CategoryType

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

**Additional Topics:** User Interface

### gui.impl.lobby.personal_reserves.personal_reserves_utils.CategoryType._member_type_

- Type: method
- Evidence Levels: CONFIRMED

**Documentation:**

The most base type

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.personal_reserves.personal_reserves_utils.CategoryType"
}

**Additional Topics:** User Interface

### gui.impl.lobby.personal_reserves.personal_reserves_utils.DisabledCategory

- Type: class
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "attribute_count": 9, 
  "attribute_names": [
    "_initialize", 
    "getCategoryType", 
    "getIsDisabled", 
    "setCategoryType", 
    "setIsDisabled"
  ], 
  "bases": [
    "frameworks.wulf.view.view_model.ViewModel"
  ]
}

**Additional Topics:** User Interface

### gui.impl.lobby.personal_reserves.personal_reserves_utils.DisabledCategory._initialize

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.personal_reserves.personal_reserves_utils.DisabledCategory"
}

**Additional Topics:** User Interface

### gui.impl.lobby.personal_reserves.personal_reserves_utils.DisabledCategory.getCategoryType

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.personal_reserves.personal_reserves_utils.DisabledCategory"
}

**Additional Topics:** User Interface

### gui.impl.lobby.personal_reserves.personal_reserves_utils.DisabledCategory.getIsDisabled

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.personal_reserves.personal_reserves_utils.DisabledCategory"
}

**Additional Topics:** User Interface

### gui.impl.lobby.personal_reserves.personal_reserves_utils.DisabledCategory.setCategoryType

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, value)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.personal_reserves.personal_reserves_utils.DisabledCategory"
}

**Additional Topics:** User Interface

### gui.impl.lobby.personal_reserves.personal_reserves_utils.DisabledCategory.setIsDisabled

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, value)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.personal_reserves.personal_reserves_utils.DisabledCategory"
}

**Additional Topics:** User Interface

### gui.impl.lobby.personal_reserves.personal_reserves_utils.GOODIE_RESOURCE_TYPE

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

**Additional Topics:** User Interface, Resources and Configuration, Store and Purchases

### gui.impl.lobby.personal_reserves.personal_reserves_utils.GOODIE_STATE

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

**Additional Topics:** User Interface, Store and Purchases

### gui.impl.lobby.personal_reserves.personal_reserves_utils.IBoostersStateProvider

- Type: class
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "attribute_count": 13, 
  "attribute_names": [
    "getActiveBoosterTypes", 
    "getActiveResources", 
    "getBooster", 
    "getBoosterPriceData", 
    "getBoosters", 
    "getClanReserves", 
    "haveBooster", 
    "isBoosterHiddenInShop", 
    "personalGoodies"
  ], 
  "bases": [
    "__builtin__.object"
  ]
}

**Additional Topics:** User Interface

### gui.impl.lobby.personal_reserves.personal_reserves_utils.IBoostersStateProvider.getActiveBoosterTypes

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.personal_reserves.personal_reserves_utils.IBoostersStateProvider"
}

**Additional Topics:** User Interface

### gui.impl.lobby.personal_reserves.personal_reserves_utils.IBoostersStateProvider.getActiveResources

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.personal_reserves.personal_reserves_utils.IBoostersStateProvider"
}

**Additional Topics:** Resources and Configuration, User Interface

### gui.impl.lobby.personal_reserves.personal_reserves_utils.IBoostersStateProvider.getBooster

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, boosterID)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.personal_reserves.personal_reserves_utils.IBoostersStateProvider"
}

**Additional Topics:** User Interface

### gui.impl.lobby.personal_reserves.personal_reserves_utils.IBoostersStateProvider.getBoosterPriceData

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, boosterID)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.personal_reserves.personal_reserves_utils.IBoostersStateProvider"
}

**Additional Topics:** User Interface

### gui.impl.lobby.personal_reserves.personal_reserves_utils.IBoostersStateProvider.getBoosters

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.personal_reserves.personal_reserves_utils.IBoostersStateProvider"
}

**Additional Topics:** User Interface

### gui.impl.lobby.personal_reserves.personal_reserves_utils.IBoostersStateProvider.getClanReserves

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.personal_reserves.personal_reserves_utils.IBoostersStateProvider"
}

**Additional Topics:** Clans and Team Play, User Interface

### gui.impl.lobby.personal_reserves.personal_reserves_utils.IBoostersStateProvider.haveBooster

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, boosterID)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.personal_reserves.personal_reserves_utils.IBoostersStateProvider"
}

**Additional Topics:** User Interface

### gui.impl.lobby.personal_reserves.personal_reserves_utils.IBoostersStateProvider.isBoosterHiddenInShop

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, boosterID)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.personal_reserves.personal_reserves_utils.IBoostersStateProvider"
}

**Additional Topics:** User Interface, Store and Purchases

### gui.impl.lobby.personal_reserves.personal_reserves_utils.IBoostersStateProvider.personalGoodies

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.impl.lobby.personal_reserves.personal_reserves_utils.IBoostersStateProvider"
}

**Additional Topics:** User Interface, Store and Purchases

### gui.impl.lobby.personal_reserves.personal_reserves_utils.IGoodiesCache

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

**Additional Topics:** User Interface, Store and Purchases

### gui.impl.lobby.personal_reserves.personal_reserves_utils.IGoodiesCache.clear

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.personal_reserves.personal_reserves_utils.IGoodiesCache"
}

**Additional Topics:** User Interface, Store and Purchases

### gui.impl.lobby.personal_reserves.personal_reserves_utils.IGoodiesCache.fini

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.personal_reserves.personal_reserves_utils.IGoodiesCache"
}

**Additional Topics:** User Interface, Store and Purchases

### gui.impl.lobby.personal_reserves.personal_reserves_utils.IGoodiesCache.getDemountKit

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.personal_reserves.personal_reserves_utils.IGoodiesCache"
}

**Additional Topics:** User Interface, Store and Purchases

### gui.impl.lobby.personal_reserves.personal_reserves_utils.IGoodiesCache.getDemountKits

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.personal_reserves.personal_reserves_utils.IGoodiesCache"
}

**Additional Topics:** User Interface, Store and Purchases

### gui.impl.lobby.personal_reserves.personal_reserves_utils.IGoodiesCache.getDiscount

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, discoutID)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.personal_reserves.personal_reserves_utils.IGoodiesCache"
}

**Additional Topics:** User Interface, Store and Purchases

### gui.impl.lobby.personal_reserves.personal_reserves_utils.IGoodiesCache.getDiscounts

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.personal_reserves.personal_reserves_utils.IGoodiesCache"
}

**Additional Topics:** User Interface, Store and Purchases

### gui.impl.lobby.personal_reserves.personal_reserves_utils.IGoodiesCache.getGoodie

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, goodieID)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.personal_reserves.personal_reserves_utils.IGoodiesCache"
}

**Additional Topics:** User Interface, Store and Purchases

### gui.impl.lobby.personal_reserves.personal_reserves_utils.IGoodiesCache.getGoodieByID

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, goodieID)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.personal_reserves.personal_reserves_utils.IGoodiesCache"
}

**Additional Topics:** User Interface, Store and Purchases

### gui.impl.lobby.personal_reserves.personal_reserves_utils.IGoodiesCache.getItemByTargetValue

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, targetValue)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.personal_reserves.personal_reserves_utils.IGoodiesCache"
}

**Additional Topics:** User Interface, Store and Purchases

### gui.impl.lobby.personal_reserves.personal_reserves_utils.IGoodiesCache.getMentoringLicense

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.personal_reserves.personal_reserves_utils.IGoodiesCache"
}

**Additional Topics:** User Interface, Store and Purchases

### gui.impl.lobby.personal_reserves.personal_reserves_utils.IGoodiesCache.getMentoringLicenses

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.personal_reserves.personal_reserves_utils.IGoodiesCache"
}

**Additional Topics:** User Interface, Store and Purchases

### gui.impl.lobby.personal_reserves.personal_reserves_utils.IGoodiesCache.getRecertificationForm

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.personal_reserves.personal_reserves_utils.IGoodiesCache"
}

**Additional Topics:** User Interface, Store and Purchases

### gui.impl.lobby.personal_reserves.personal_reserves_utils.IGoodiesCache.getRecertificationForms

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.personal_reserves.personal_reserves_utils.IGoodiesCache"
}

**Additional Topics:** User Interface, Store and Purchases

### gui.impl.lobby.personal_reserves.personal_reserves_utils.IGoodiesCache.init

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.personal_reserves.personal_reserves_utils.IGoodiesCache"
}

**Additional Topics:** User Interface, Store and Purchases

### gui.impl.lobby.personal_reserves.personal_reserves_utils.IWebController

- Type: class
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "attribute_count": 31, 
  "attribute_names": [
    "addListener", 
    "changeState", 
    "clearClanCommonDataCache", 
    "fini", 
    "getAccessTokenData", 
    "getAccountProfile", 
    "getClanCommonData", 
    "getClanDbID", 
    "getClanDossier", 
    "getLimits", 
    "getStateID", 
    "getWebRequester", 
    "init", 
    "invalidate", 
    "isAvailable", 
    "isEnabled", 
    "isLoggedOn", 
    "isStarted", 
    "login", 
    "onStateUpdated", 
    "removeListener", 
    "requestUsers", 
    "resyncLogin", 
    "sendRequest", 
    "start", 
    "stop", 
    "updateClanCommonDataCache"
  ], 
  "bases": [
    "__builtin__.object"
  ]
}

**Additional Topics:** Entities and Components, User Interface

### gui.impl.lobby.personal_reserves.personal_reserves_utils.IWebController.addListener

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, listener)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.personal_reserves.personal_reserves_utils.IWebController"
}

**Additional Topics:** Entities and Components, Events and Handlers, User Interface

### gui.impl.lobby.personal_reserves.personal_reserves_utils.IWebController.changeState

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, state)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.personal_reserves.personal_reserves_utils.IWebController"
}

**Additional Topics:** Entities and Components, User Interface

### gui.impl.lobby.personal_reserves.personal_reserves_utils.IWebController.clearClanCommonDataCache

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.personal_reserves.personal_reserves_utils.IWebController"
}

**Additional Topics:** Clans and Team Play, Entities and Components, User Interface

### gui.impl.lobby.personal_reserves.personal_reserves_utils.IWebController.fini

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.personal_reserves.personal_reserves_utils.IWebController"
}

**Additional Topics:** Entities and Components, User Interface

### gui.impl.lobby.personal_reserves.personal_reserves_utils.IWebController.getAccessTokenData

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.personal_reserves.personal_reserves_utils.IWebController"
}

**Additional Topics:** Entities and Components, User Interface

### gui.impl.lobby.personal_reserves.personal_reserves_utils.IWebController.getAccountProfile

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.personal_reserves.personal_reserves_utils.IWebController"
}

**Additional Topics:** Entities and Components, User Interface

### gui.impl.lobby.personal_reserves.personal_reserves_utils.IWebController.getClanCommonData

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, clanDbID)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.personal_reserves.personal_reserves_utils.IWebController"
}

**Additional Topics:** Clans and Team Play, Entities and Components, User Interface

### gui.impl.lobby.personal_reserves.personal_reserves_utils.IWebController.getClanDbID

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.personal_reserves.personal_reserves_utils.IWebController"
}

**Additional Topics:** Clans and Team Play, Entities and Components, User Interface

### gui.impl.lobby.personal_reserves.personal_reserves_utils.IWebController.getClanDossier

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.personal_reserves.personal_reserves_utils.IWebController"
}

**Additional Topics:** Clans and Team Play, Entities and Components, User Interface

### gui.impl.lobby.personal_reserves.personal_reserves_utils.IWebController.getLimits

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.personal_reserves.personal_reserves_utils.IWebController"
}

**Additional Topics:** Entities and Components, User Interface

### gui.impl.lobby.personal_reserves.personal_reserves_utils.IWebController.getStateID

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.personal_reserves.personal_reserves_utils.IWebController"
}

**Additional Topics:** Entities and Components, User Interface

### gui.impl.lobby.personal_reserves.personal_reserves_utils.IWebController.getWebRequester

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.personal_reserves.personal_reserves_utils.IWebController"
}

**Additional Topics:** Client-Server Communication, Entities and Components, User Interface, Missions and Objectives

### gui.impl.lobby.personal_reserves.personal_reserves_utils.IWebController.init

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.personal_reserves.personal_reserves_utils.IWebController"
}

**Additional Topics:** Entities and Components, User Interface

### gui.impl.lobby.personal_reserves.personal_reserves_utils.IWebController.invalidate

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.personal_reserves.personal_reserves_utils.IWebController"
}

**Additional Topics:** Entities and Components, User Interface, Security and Validation

### gui.impl.lobby.personal_reserves.personal_reserves_utils.IWebController.isAvailable

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.personal_reserves.personal_reserves_utils.IWebController"
}

**Additional Topics:** Entities and Components, User Interface

### gui.impl.lobby.personal_reserves.personal_reserves_utils.IWebController.isEnabled

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.personal_reserves.personal_reserves_utils.IWebController"
}

**Additional Topics:** Entities and Components, User Interface

### gui.impl.lobby.personal_reserves.personal_reserves_utils.IWebController.isLoggedOn

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.personal_reserves.personal_reserves_utils.IWebController"
}

**Additional Topics:** Entities and Components, User Interface

### gui.impl.lobby.personal_reserves.personal_reserves_utils.IWebController.isStarted

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.impl.lobby.personal_reserves.personal_reserves_utils.IWebController"
}

**Additional Topics:** Entities and Components, User Interface

### gui.impl.lobby.personal_reserves.personal_reserves_utils.IWebController.login

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, callback)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.personal_reserves.personal_reserves_utils.IWebController"
}

**Additional Topics:** Entities and Components, User Interface

### gui.impl.lobby.personal_reserves.personal_reserves_utils.IWebController.onStateUpdated

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.personal_reserves.personal_reserves_utils.IWebController"
}

**Additional Topics:** Entities and Components, User Interface

### gui.impl.lobby.personal_reserves.personal_reserves_utils.IWebController.removeListener

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, listener)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.personal_reserves.personal_reserves_utils.IWebController"
}

**Additional Topics:** Entities and Components, Events and Handlers, User Interface

### gui.impl.lobby.personal_reserves.personal_reserves_utils.IWebController.requestUsers

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, dbIDs, callback)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.personal_reserves.personal_reserves_utils.IWebController"
}

**Additional Topics:** Client-Server Communication, Entities and Components, User Interface, Missions and Objectives

### gui.impl.lobby.personal_reserves.personal_reserves_utils.IWebController.resyncLogin

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.personal_reserves.personal_reserves_utils.IWebController"
}

**Additional Topics:** Client-Server Communication, Entities and Components, User Interface

### gui.impl.lobby.personal_reserves.personal_reserves_utils.IWebController.sendRequest

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.personal_reserves.personal_reserves_utils.IWebController"
}

**Additional Topics:** Client-Server Communication, Entities and Components, User Interface, Missions and Objectives

### gui.impl.lobby.personal_reserves.personal_reserves_utils.IWebController.start

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.personal_reserves.personal_reserves_utils.IWebController"
}

**Additional Topics:** Entities and Components, User Interface

### gui.impl.lobby.personal_reserves.personal_reserves_utils.IWebController.stop

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.personal_reserves.personal_reserves_utils.IWebController"
}

**Additional Topics:** Entities and Components, User Interface

### gui.impl.lobby.personal_reserves.personal_reserves_utils.IWebController.updateClanCommonDataCache

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, cache)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.personal_reserves.personal_reserves_utils.IWebController"
}

**Additional Topics:** Clans and Team Play, Entities and Components, User Interface

### gui.impl.lobby.personal_reserves.personal_reserves_utils.ONE_DAY

- Type: constant
- Evidence Levels: CONFIRMED

**Representation:**

86400

**Attributes and Metadata (JSON):**

{
  "value_type": "__builtin__.int"
}

**Additional Topics:** User Interface

### gui.impl.lobby.personal_reserves.personal_reserves_utils.REQ_CRITERIA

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

**Additional Topics:** User Interface

### gui.impl.lobby.personal_reserves.personal_reserves_utils.REQ_CRITERIA.ALL

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.personal_reserves.personal_reserves_utils.REQ_CRITERIA"
}

**Additional Topics:** User Interface

### gui.impl.lobby.personal_reserves.personal_reserves_utils.REQ_CRITERIA.ARTEFACT

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.personal_reserves.personal_reserves_utils.REQ_CRITERIA"
}

**Additional Topics:** User Interface

### gui.impl.lobby.personal_reserves.personal_reserves_utils.REQ_CRITERIA.BADGE

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.personal_reserves.personal_reserves_utils.REQ_CRITERIA"
}

**Additional Topics:** User Interface

### gui.impl.lobby.personal_reserves.personal_reserves_utils.REQ_CRITERIA.BATTLE_BOOSTER

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.personal_reserves.personal_reserves_utils.REQ_CRITERIA"
}

**Additional Topics:** Battle Logic, User Interface

### gui.impl.lobby.personal_reserves.personal_reserves_utils.REQ_CRITERIA.BOOSTER

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.personal_reserves.personal_reserves_utils.REQ_CRITERIA"
}

**Additional Topics:** User Interface

### gui.impl.lobby.personal_reserves.personal_reserves_utils.REQ_CRITERIA.COLLECTIBLE

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.personal_reserves.personal_reserves_utils.REQ_CRITERIA"
}

**Additional Topics:** User Interface

### gui.impl.lobby.personal_reserves.personal_reserves_utils.REQ_CRITERIA.CREW_ITEM

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.personal_reserves.personal_reserves_utils.REQ_CRITERIA"
}

**Additional Topics:** Crew and Skills, User Interface

### gui.impl.lobby.personal_reserves.personal_reserves_utils.REQ_CRITERIA.CREW_SKINS

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.personal_reserves.personal_reserves_utils.REQ_CRITERIA"
}

**Additional Topics:** Crew and Skills, User Interface

### gui.impl.lobby.personal_reserves.personal_reserves_utils.REQ_CRITERIA.CUSTOM

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (predicate)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.personal_reserves.personal_reserves_utils.REQ_CRITERIA"
}

**Additional Topics:** User Interface

### gui.impl.lobby.personal_reserves.personal_reserves_utils.REQ_CRITERIA.CUSTOMIZATION

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.personal_reserves.personal_reserves_utils.REQ_CRITERIA"
}

**Additional Topics:** Vehicle Customization, User Interface, Hangar and Garage

### gui.impl.lobby.personal_reserves.personal_reserves_utils.REQ_CRITERIA.DEMOUNT_KIT

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.personal_reserves.personal_reserves_utils.REQ_CRITERIA"
}

**Additional Topics:** User Interface

### gui.impl.lobby.personal_reserves.personal_reserves_utils.REQ_CRITERIA.DISCLOSABLE

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.personal_reserves.personal_reserves_utils.REQ_CRITERIA"
}

**Additional Topics:** User Interface

### gui.impl.lobby.personal_reserves.personal_reserves_utils.REQ_CRITERIA.DISCOUNT_BUY

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.personal_reserves.personal_reserves_utils.REQ_CRITERIA"
}

**Additional Topics:** User Interface

### gui.impl.lobby.personal_reserves.personal_reserves_utils.REQ_CRITERIA.DISCOUNT_SELL

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.personal_reserves.personal_reserves_utils.REQ_CRITERIA"
}

**Additional Topics:** User Interface

### gui.impl.lobby.personal_reserves.personal_reserves_utils.REQ_CRITERIA.EMPTY

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.personal_reserves.personal_reserves_utils.REQ_CRITERIA"
}

**Additional Topics:** User Interface

### gui.impl.lobby.personal_reserves.personal_reserves_utils.REQ_CRITERIA.EQUIPMENT

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.personal_reserves.personal_reserves_utils.REQ_CRITERIA"
}

**Additional Topics:** User Interface

### gui.impl.lobby.personal_reserves.personal_reserves_utils.REQ_CRITERIA.HIDDEN

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.personal_reserves.personal_reserves_utils.REQ_CRITERIA"
}

**Additional Topics:** User Interface

### gui.impl.lobby.personal_reserves.personal_reserves_utils.REQ_CRITERIA.INNATION_IDS

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (innationIDs)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.personal_reserves.personal_reserves_utils.REQ_CRITERIA"
}

**Additional Topics:** User Interface

### gui.impl.lobby.personal_reserves.personal_reserves_utils.REQ_CRITERIA.INVENTORY

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.personal_reserves.personal_reserves_utils.REQ_CRITERIA"
}

**Additional Topics:** User Interface

### gui.impl.lobby.personal_reserves.personal_reserves_utils.REQ_CRITERIA.INVENTORY_OR_UNLOCKED

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.personal_reserves.personal_reserves_utils.REQ_CRITERIA"
}

**Additional Topics:** User Interface

### gui.impl.lobby.personal_reserves.personal_reserves_utils.REQ_CRITERIA.IN_CD_LIST

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (itemsList)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.personal_reserves.personal_reserves_utils.REQ_CRITERIA"
}

**Additional Topics:** User Interface

### gui.impl.lobby.personal_reserves.personal_reserves_utils.REQ_CRITERIA.IN_OWNERSHIP

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.personal_reserves.personal_reserves_utils.REQ_CRITERIA"
}

**Additional Topics:** User Interface

### gui.impl.lobby.personal_reserves.personal_reserves_utils.REQ_CRITERIA.ITEM_TYPES

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (*args)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.personal_reserves.personal_reserves_utils.REQ_CRITERIA"
}

**Additional Topics:** User Interface

### gui.impl.lobby.personal_reserves.personal_reserves_utils.REQ_CRITERIA.ITEM_TYPES_NAMES

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (*args)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.personal_reserves.personal_reserves_utils.REQ_CRITERIA"
}

**Additional Topics:** User Interface

### gui.impl.lobby.personal_reserves.personal_reserves_utils.REQ_CRITERIA.MENTORING_LICENSE

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.personal_reserves.personal_reserves_utils.REQ_CRITERIA"
}

**Additional Topics:** User Interface

### gui.impl.lobby.personal_reserves.personal_reserves_utils.REQ_CRITERIA.NATIONS

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (nationIDs=['sweden', 'ussr', 'china', 'usa', 'uk', 'czech', 'japan', 'poland', 'italy', 'g)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.personal_reserves.personal_reserves_utils.REQ_CRITERIA"
}

**Additional Topics:** User Interface

### gui.impl.lobby.personal_reserves.personal_reserves_utils.REQ_CRITERIA.NONE

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.personal_reserves.personal_reserves_utils.REQ_CRITERIA"
}

**Additional Topics:** User Interface

### gui.impl.lobby.personal_reserves.personal_reserves_utils.REQ_CRITERIA.OPTIONAL_DEVICE

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.personal_reserves.personal_reserves_utils.REQ_CRITERIA"
}

**Additional Topics:** User Interface

### gui.impl.lobby.personal_reserves.personal_reserves_utils.REQ_CRITERIA.RECERTIFICATION_FORM

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.personal_reserves.personal_reserves_utils.REQ_CRITERIA"
}

**Additional Topics:** User Interface

### gui.impl.lobby.personal_reserves.personal_reserves_utils.REQ_CRITERIA.RECRUIT

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.personal_reserves.personal_reserves_utils.REQ_CRITERIA"
}

**Additional Topics:** User Interface

### gui.impl.lobby.personal_reserves.personal_reserves_utils.REQ_CRITERIA.REMOVABLE

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.personal_reserves.personal_reserves_utils.REQ_CRITERIA"
}

**Additional Topics:** User Interface

### gui.impl.lobby.personal_reserves.personal_reserves_utils.REQ_CRITERIA.SECRET

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.personal_reserves.personal_reserves_utils.REQ_CRITERIA"
}

**Additional Topics:** User Interface

### gui.impl.lobby.personal_reserves.personal_reserves_utils.REQ_CRITERIA.SHELL

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.personal_reserves.personal_reserves_utils.REQ_CRITERIA"
}

**Additional Topics:** Ballistics and Shells, User Interface

### gui.impl.lobby.personal_reserves.personal_reserves_utils.REQ_CRITERIA.TANKMAN

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.personal_reserves.personal_reserves_utils.REQ_CRITERIA"
}

**Additional Topics:** User Interface, Vehicles

### gui.impl.lobby.personal_reserves.personal_reserves_utils.REQ_CRITERIA.TYPE_CRITERIA

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (itemsTypeID, condition)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.personal_reserves.personal_reserves_utils.REQ_CRITERIA"
}

**Additional Topics:** User Interface

### gui.impl.lobby.personal_reserves.personal_reserves_utils.REQ_CRITERIA.UNLOCKED

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.personal_reserves.personal_reserves_utils.REQ_CRITERIA"
}

**Additional Topics:** User Interface

### gui.impl.lobby.personal_reserves.personal_reserves_utils.REQ_CRITERIA.VEHICLE

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.personal_reserves.personal_reserves_utils.REQ_CRITERIA"
}

**Additional Topics:** User Interface, Vehicles

### gui.impl.lobby.personal_reserves.personal_reserves_utils.RequestCriteria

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

**Additional Topics:** Client-Server Communication, User Interface, Missions and Objectives

### gui.impl.lobby.personal_reserves.personal_reserves_utils.RequestCriteria.conditions

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.impl.lobby.personal_reserves.personal_reserves_utils.RequestCriteria"
}

**Additional Topics:** Client-Server Communication, User Interface, Missions and Objectives

### gui.impl.lobby.personal_reserves.personal_reserves_utils.RequestCriteria.getConditions

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.personal_reserves.personal_reserves_utils.RequestCriteria"
}

**Additional Topics:** Client-Server Communication, User Interface, Missions and Objectives

### gui.impl.lobby.personal_reserves.personal_reserves_utils.RequestCriteria.getIntCDProtector

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.personal_reserves.personal_reserves_utils.RequestCriteria"
}

**Additional Topics:** Client-Server Communication, User Interface, Missions and Objectives

### gui.impl.lobby.personal_reserves.personal_reserves_utils.RequestCriteria.lookInInventory

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.personal_reserves.personal_reserves_utils.RequestCriteria"
}

**Additional Topics:** Client-Server Communication, User Interface, Missions and Objectives

### gui.impl.lobby.personal_reserves.personal_reserves_utils.addDisabledCategories

- Type: function
- Evidence Levels: CONFIRMED
- Signature: (modelArray, controller)

**Attributes and Metadata (JSON):**

{
  "callable": true
}

**Additional Topics:** User Interface

### gui.impl.lobby.personal_reserves.personal_reserves_utils.canBuyBooster

- Type: function
- Evidence Levels: CONFIRMED
- Signature: (booster, itemsCache)

**Attributes and Metadata (JSON):**

{
  "callable": true
}

**Additional Topics:** User Interface

### gui.impl.lobby.personal_reserves.personal_reserves_utils.findNearestExpiryTimeInBoostersList

- Type: function
- Evidence Levels: CONFIRMED
- Signature: (goodies)

**Attributes and Metadata (JSON):**

{
  "callable": true
}

**Additional Topics:** User Interface

### gui.impl.lobby.personal_reserves.personal_reserves_utils.generatePersonalReserveTick

- Type: function
- Evidence Levels: CONFIRMED
- Signature: (boosters)

**Attributes and Metadata (JSON):**

{
  "callable": true
}

**Additional Topics:** User Interface, Timers and Scheduling

### gui.impl.lobby.personal_reserves.personal_reserves_utils.getActiveBoosters

- Type: function
- Evidence Levels: CONFIRMED
- Signature: (*args, **kwargs)

**Attributes and Metadata (JSON):**

{
  "callable": true
}

**Additional Topics:** User Interface

### gui.impl.lobby.personal_reserves.personal_reserves_utils.getActiveClanBoosters

- Type: function
- Evidence Levels: CONFIRMED
- Signature: (*args, **kwargs)

**Attributes and Metadata (JSON):**

{
  "callable": true
}

**Additional Topics:** Clans and Team Play, User Interface

### gui.impl.lobby.personal_reserves.personal_reserves_utils.getBoostersInGroup

- Type: function
- Evidence Levels: CONFIRMED
- Signature: (booster, cache)

**Attributes and Metadata (JSON):**

{
  "callable": true
}

**Additional Topics:** User Interface

### gui.impl.lobby.personal_reserves.personal_reserves_utils.getGUIResourceOrder

- Type: function
- Evidence Levels: CONFIRMED
- Signature: (category, boostersByResource)

**Attributes and Metadata (JSON):**

{
  "callable": true
}

**Additional Topics:** User Interface, Resources and Configuration

### gui.impl.lobby.personal_reserves.personal_reserves_utils.getNearestExpirationTimeAndCountForToday

- Type: function
- Evidence Levels: CONFIRMED
- Signature: (boosters)

**Attributes and Metadata (JSON):**

{
  "callable": true
}

**Additional Topics:** User Interface

### gui.impl.lobby.personal_reserves.personal_reserves_utils.getNearestExpiryTimeAndAmountByGroup

- Type: function
- Evidence Levels: CONFIRMED
- Signature: (category, resourceType, cache)

**Attributes and Metadata (JSON):**

{
  "callable": true
}

**Additional Topics:** User Interface

### gui.impl.lobby.personal_reserves.personal_reserves_utils.getNearestExpiryTimeForToday

- Type: function
- Evidence Levels: CONFIRMED
- Signature: (cache)

**Attributes and Metadata (JSON):**

{
  "callable": true
}

**Additional Topics:** User Interface

### gui.impl.lobby.personal_reserves.personal_reserves_utils.getSummedBoosterCount

- Type: function
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "callable": true
}

**Additional Topics:** User Interface

### gui.impl.lobby.personal_reserves.personal_reserves_utils.getTotalBoostersByResourceAndPremium

- Type: function
- Evidence Levels: CONFIRMED
- Signature: (booster, cache)

**Attributes and Metadata (JSON):**

{
  "callable": true
}

**Additional Topics:** User Interface, Resources and Configuration, Store and Purchases

### gui.impl.lobby.personal_reserves.personal_reserves_utils.getTotalBoostersByResourceType

- Type: function
- Evidence Levels: CONFIRMED
- Signature: (category, resourceType, cache)

**Attributes and Metadata (JSON):**

{
  "callable": true
}

**Additional Topics:** User Interface, Resources and Configuration

### gui.impl.lobby.personal_reserves.personal_reserves_utils.getTotalLimitedBoostersByResourceType

- Type: function
- Evidence Levels: CONFIRMED
- Signature: (category, resourceType, cache)

**Attributes and Metadata (JSON):**

{
  "callable": true
}

**Additional Topics:** User Interface, Resources and Configuration

### gui.impl.lobby.personal_reserves.personal_reserves_utils.getTotalLimitedReserves

- Type: function
- Evidence Levels: CONFIRMED
- Signature: (cache)

**Attributes and Metadata (JSON):**

{
  "callable": true
}

**Additional Topics:** User Interface

### gui.impl.lobby.personal_reserves.personal_reserves_utils.getTotalReadyReserves

- Type: function
- Evidence Levels: CONFIRMED
- Signature: (cache)

**Attributes and Metadata (JSON):**

{
  "callable": true
}

**Additional Topics:** User Interface

### gui.impl.lobby.personal_reserves.personal_reserves_utils.isCategoryActive

- Type: function
- Evidence Levels: CONFIRMED
- Signature: (*args, **kwargs)

**Attributes and Metadata (JSON):**

{
  "callable": true
}

**Additional Topics:** User Interface

### gui.impl.lobby.personal_reserves.personal_reserves_utils.replace_none_kwargs

- Type: class
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "attribute_count": 6, 
  "attribute_names": [], 
  "bases": [
    "__builtin__.object"
  ]
}

**Additional Topics:** User Interface

## Relationships

- gui.impl.lobby.personal_reserves.personal_reserves_utils.IBoostersStateProvider - **INHERITS** -> __builtin__.object (Runtime class __bases__)
- gui.impl.lobby.personal_reserves.personal_reserves_utils.IBoostersStateProvider - **DECLARES_METHOD** -> gui.impl.lobby.personal_reserves.personal_reserves_utils.IBoostersStateProvider.getBoosterPriceData (Runtime class dictionary)
- gui.impl.lobby.personal_reserves.personal_reserves_utils.IBoostersStateProvider - **DECLARES_METHOD** -> gui.impl.lobby.personal_reserves.personal_reserves_utils.IBoostersStateProvider.getBoosters (Runtime class dictionary)
- gui.impl.lobby.personal_reserves.personal_reserves_utils.IBoostersStateProvider - **DECLARES_METHOD** -> gui.impl.lobby.personal_reserves.personal_reserves_utils.IBoostersStateProvider.getActiveResources (Runtime class dictionary)
- gui.impl.lobby.personal_reserves.personal_reserves_utils.IBoostersStateProvider - **DECLARES_METHOD** -> gui.impl.lobby.personal_reserves.personal_reserves_utils.IBoostersStateProvider.getActiveBoosterTypes (Runtime class dictionary)
- gui.impl.lobby.personal_reserves.personal_reserves_utils.IBoostersStateProvider - **DECLARES_METHOD** -> gui.impl.lobby.personal_reserves.personal_reserves_utils.IBoostersStateProvider.haveBooster (Runtime class dictionary)
- gui.impl.lobby.personal_reserves.personal_reserves_utils.IBoostersStateProvider - **DECLARES_METHOD** -> gui.impl.lobby.personal_reserves.personal_reserves_utils.IBoostersStateProvider.getClanReserves (Runtime class dictionary)
- gui.impl.lobby.personal_reserves.personal_reserves_utils.IBoostersStateProvider - **DECLARES_PROPERTY** -> gui.impl.lobby.personal_reserves.personal_reserves_utils.IBoostersStateProvider.personalGoodies (Runtime property descriptor)
- gui.impl.lobby.personal_reserves.personal_reserves_utils.IBoostersStateProvider - **DECLARES_METHOD** -> gui.impl.lobby.personal_reserves.personal_reserves_utils.IBoostersStateProvider.isBoosterHiddenInShop (Runtime class dictionary)
- gui.impl.lobby.personal_reserves.personal_reserves_utils.IBoostersStateProvider - **DECLARES_METHOD** -> gui.impl.lobby.personal_reserves.personal_reserves_utils.IBoostersStateProvider.getBooster (Runtime class dictionary)
- gui.impl.lobby.personal_reserves.personal_reserves_utils.IWebController - **INHERITS** -> __builtin__.object (Runtime class __bases__)
- gui.impl.lobby.personal_reserves.personal_reserves_utils.IWebController - **DECLARES_METHOD** -> gui.impl.lobby.personal_reserves.personal_reserves_utils.IWebController.invalidate (Runtime class dictionary)
- gui.impl.lobby.personal_reserves.personal_reserves_utils.IWebController - **DECLARES_METHOD** -> gui.impl.lobby.personal_reserves.personal_reserves_utils.IWebController.addListener (Runtime class dictionary)
- gui.impl.lobby.personal_reserves.personal_reserves_utils.IWebController - **DECLARES_METHOD** -> gui.impl.lobby.personal_reserves.personal_reserves_utils.IWebController.getAccountProfile (Runtime class dictionary)
- gui.impl.lobby.personal_reserves.personal_reserves_utils.IWebController - **DECLARES_METHOD** -> gui.impl.lobby.personal_reserves.personal_reserves_utils.IWebController.requestUsers (Runtime class dictionary)
- gui.impl.lobby.personal_reserves.personal_reserves_utils.IWebController - **DECLARES_METHOD** -> gui.impl.lobby.personal_reserves.personal_reserves_utils.IWebController.getClanCommonData (Runtime class dictionary)
- gui.impl.lobby.personal_reserves.personal_reserves_utils.IWebController - **DECLARES_METHOD** -> gui.impl.lobby.personal_reserves.personal_reserves_utils.IWebController.stop (Runtime class dictionary)
- gui.impl.lobby.personal_reserves.personal_reserves_utils.IWebController - **DECLARES_METHOD** -> gui.impl.lobby.personal_reserves.personal_reserves_utils.IWebController.getClanDbID (Runtime class dictionary)
- gui.impl.lobby.personal_reserves.personal_reserves_utils.IWebController - **DECLARES_METHOD** -> gui.impl.lobby.personal_reserves.personal_reserves_utils.IWebController.isLoggedOn (Runtime class dictionary)
- gui.impl.lobby.personal_reserves.personal_reserves_utils.IWebController - **DECLARES_METHOD** -> gui.impl.lobby.personal_reserves.personal_reserves_utils.IWebController.fini (Runtime class dictionary)
- gui.impl.lobby.personal_reserves.personal_reserves_utils.IWebController - **DECLARES_METHOD** -> gui.impl.lobby.personal_reserves.personal_reserves_utils.IWebController.sendRequest (Runtime class dictionary)
- gui.impl.lobby.personal_reserves.personal_reserves_utils.IWebController - **DECLARES_METHOD** -> gui.impl.lobby.personal_reserves.personal_reserves_utils.IWebController.login (Runtime class dictionary)
- gui.impl.lobby.personal_reserves.personal_reserves_utils.IWebController - **DECLARES_METHOD** -> gui.impl.lobby.personal_reserves.personal_reserves_utils.IWebController.removeListener (Runtime class dictionary)
- gui.impl.lobby.personal_reserves.personal_reserves_utils.IWebController - **DECLARES_METHOD** -> gui.impl.lobby.personal_reserves.personal_reserves_utils.IWebController.getLimits (Runtime class dictionary)
- gui.impl.lobby.personal_reserves.personal_reserves_utils.IWebController - **DECLARES_METHOD** -> gui.impl.lobby.personal_reserves.personal_reserves_utils.IWebController.isAvailable (Runtime class dictionary)
- gui.impl.lobby.personal_reserves.personal_reserves_utils.IWebController - **DECLARES_METHOD** -> gui.impl.lobby.personal_reserves.personal_reserves_utils.IWebController.getClanDossier (Runtime class dictionary)
- gui.impl.lobby.personal_reserves.personal_reserves_utils.IWebController - **DECLARES_METHOD** -> gui.impl.lobby.personal_reserves.personal_reserves_utils.IWebController.resyncLogin (Runtime class dictionary)
- gui.impl.lobby.personal_reserves.personal_reserves_utils.IWebController - **DECLARES_METHOD** -> gui.impl.lobby.personal_reserves.personal_reserves_utils.IWebController.getWebRequester (Runtime class dictionary)
- gui.impl.lobby.personal_reserves.personal_reserves_utils.IWebController - **DECLARES_PROPERTY** -> gui.impl.lobby.personal_reserves.personal_reserves_utils.IWebController.isStarted (Runtime property descriptor)
- gui.impl.lobby.personal_reserves.personal_reserves_utils.IWebController - **DECLARES_METHOD** -> gui.impl.lobby.personal_reserves.personal_reserves_utils.IWebController.start (Runtime class dictionary)
- gui.impl.lobby.personal_reserves.personal_reserves_utils.IWebController - **DECLARES_METHOD** -> gui.impl.lobby.personal_reserves.personal_reserves_utils.IWebController.init (Runtime class dictionary)
- gui.impl.lobby.personal_reserves.personal_reserves_utils.IWebController - **DECLARES_METHOD** -> gui.impl.lobby.personal_reserves.personal_reserves_utils.IWebController.changeState (Runtime class dictionary)
- gui.impl.lobby.personal_reserves.personal_reserves_utils.IWebController - **DECLARES_METHOD** -> gui.impl.lobby.personal_reserves.personal_reserves_utils.IWebController.getStateID (Runtime class dictionary)
- gui.impl.lobby.personal_reserves.personal_reserves_utils.IWebController - **DECLARES_METHOD** -> gui.impl.lobby.personal_reserves.personal_reserves_utils.IWebController.onStateUpdated (Runtime class dictionary)
- gui.impl.lobby.personal_reserves.personal_reserves_utils.IWebController - **DECLARES_METHOD** -> gui.impl.lobby.personal_reserves.personal_reserves_utils.IWebController.clearClanCommonDataCache (Runtime class dictionary)
- gui.impl.lobby.personal_reserves.personal_reserves_utils.IWebController - **DECLARES_METHOD** -> gui.impl.lobby.personal_reserves.personal_reserves_utils.IWebController.getAccessTokenData (Runtime class dictionary)
- gui.impl.lobby.personal_reserves.personal_reserves_utils.IWebController - **DECLARES_METHOD** -> gui.impl.lobby.personal_reserves.personal_reserves_utils.IWebController.isEnabled (Runtime class dictionary)
- gui.impl.lobby.personal_reserves.personal_reserves_utils.IWebController - **DECLARES_METHOD** -> gui.impl.lobby.personal_reserves.personal_reserves_utils.IWebController.updateClanCommonDataCache (Runtime class dictionary)
- gui.impl.lobby.personal_reserves.personal_reserves_utils.RequestCriteria - **INHERITS** -> __builtin__.object (Runtime class __bases__)
- gui.impl.lobby.personal_reserves.personal_reserves_utils.RequestCriteria - **DECLARES_METHOD** -> gui.impl.lobby.personal_reserves.personal_reserves_utils.RequestCriteria.lookInInventory (Runtime class dictionary)
- gui.impl.lobby.personal_reserves.personal_reserves_utils.RequestCriteria - **DECLARES_METHOD** -> gui.impl.lobby.personal_reserves.personal_reserves_utils.RequestCriteria.getIntCDProtector (Runtime class dictionary)
- gui.impl.lobby.personal_reserves.personal_reserves_utils.RequestCriteria - **DECLARES_METHOD** -> gui.impl.lobby.personal_reserves.personal_reserves_utils.RequestCriteria.getConditions (Runtime class dictionary)
- gui.impl.lobby.personal_reserves.personal_reserves_utils.RequestCriteria - **DECLARES_PROPERTY** -> gui.impl.lobby.personal_reserves.personal_reserves_utils.RequestCriteria.conditions (Runtime property descriptor)
- gui.impl.lobby.personal_reserves.personal_reserves_utils.BoosterCategory - **INHERITS** -> enum.Enum (Runtime class __bases__)
- gui.impl.lobby.personal_reserves.personal_reserves_utils.BoosterCategory - **DECLARES_METHOD** -> gui.impl.lobby.personal_reserves.personal_reserves_utils.BoosterCategory._member_type_ (Runtime class dictionary)
- gui.impl.lobby.personal_reserves.personal_reserves_utils.CategoryType - **INHERITS** -> enum.Enum (Runtime class __bases__)
- gui.impl.lobby.personal_reserves.personal_reserves_utils.CategoryType - **DECLARES_METHOD** -> gui.impl.lobby.personal_reserves.personal_reserves_utils.CategoryType._member_type_ (Runtime class dictionary)
- gui.impl.lobby.personal_reserves.personal_reserves_utils.replace_none_kwargs - **INHERITS** -> __builtin__.object (Runtime class __bases__)
- gui.impl.lobby.personal_reserves.personal_reserves_utils.IGoodiesCache - **INHERITS** -> skeletons.gui.goodies.IBoostersStateProvider (Runtime class __bases__)
- gui.impl.lobby.personal_reserves.personal_reserves_utils.IGoodiesCache - **DECLARES_METHOD** -> gui.impl.lobby.personal_reserves.personal_reserves_utils.IGoodiesCache.fini (Runtime class dictionary)
- gui.impl.lobby.personal_reserves.personal_reserves_utils.IGoodiesCache - **DECLARES_METHOD** -> gui.impl.lobby.personal_reserves.personal_reserves_utils.IGoodiesCache.getDemountKits (Runtime class dictionary)
- gui.impl.lobby.personal_reserves.personal_reserves_utils.IGoodiesCache - **DECLARES_METHOD** -> gui.impl.lobby.personal_reserves.personal_reserves_utils.IGoodiesCache.clear (Runtime class dictionary)
- gui.impl.lobby.personal_reserves.personal_reserves_utils.IGoodiesCache - **DECLARES_METHOD** -> gui.impl.lobby.personal_reserves.personal_reserves_utils.IGoodiesCache.getRecertificationForm (Runtime class dictionary)
- gui.impl.lobby.personal_reserves.personal_reserves_utils.IGoodiesCache - **DECLARES_METHOD** -> gui.impl.lobby.personal_reserves.personal_reserves_utils.IGoodiesCache.getItemByTargetValue (Runtime class dictionary)
- gui.impl.lobby.personal_reserves.personal_reserves_utils.IGoodiesCache - **DECLARES_METHOD** -> gui.impl.lobby.personal_reserves.personal_reserves_utils.IGoodiesCache.getDiscount (Runtime class dictionary)
- gui.impl.lobby.personal_reserves.personal_reserves_utils.IGoodiesCache - **DECLARES_METHOD** -> gui.impl.lobby.personal_reserves.personal_reserves_utils.IGoodiesCache.getDiscounts (Runtime class dictionary)
- gui.impl.lobby.personal_reserves.personal_reserves_utils.IGoodiesCache - **DECLARES_METHOD** -> gui.impl.lobby.personal_reserves.personal_reserves_utils.IGoodiesCache.getDemountKit (Runtime class dictionary)
- gui.impl.lobby.personal_reserves.personal_reserves_utils.IGoodiesCache - **DECLARES_METHOD** -> gui.impl.lobby.personal_reserves.personal_reserves_utils.IGoodiesCache.init (Runtime class dictionary)
- gui.impl.lobby.personal_reserves.personal_reserves_utils.IGoodiesCache - **DECLARES_METHOD** -> gui.impl.lobby.personal_reserves.personal_reserves_utils.IGoodiesCache.getRecertificationForms (Runtime class dictionary)
- gui.impl.lobby.personal_reserves.personal_reserves_utils.IGoodiesCache - **DECLARES_METHOD** -> gui.impl.lobby.personal_reserves.personal_reserves_utils.IGoodiesCache.getGoodie (Runtime class dictionary)
- gui.impl.lobby.personal_reserves.personal_reserves_utils.IGoodiesCache - **DECLARES_METHOD** -> gui.impl.lobby.personal_reserves.personal_reserves_utils.IGoodiesCache.getMentoringLicenses (Runtime class dictionary)
- gui.impl.lobby.personal_reserves.personal_reserves_utils.IGoodiesCache - **DECLARES_METHOD** -> gui.impl.lobby.personal_reserves.personal_reserves_utils.IGoodiesCache.getGoodieByID (Runtime class dictionary)
- gui.impl.lobby.personal_reserves.personal_reserves_utils.IGoodiesCache - **DECLARES_METHOD** -> gui.impl.lobby.personal_reserves.personal_reserves_utils.IGoodiesCache.getMentoringLicense (Runtime class dictionary)
- gui.impl.lobby.personal_reserves.personal_reserves_utils.DisabledCategory - **INHERITS** -> frameworks.wulf.view.view_model.ViewModel (Runtime class __bases__)
- gui.impl.lobby.personal_reserves.personal_reserves_utils.DisabledCategory - **DECLARES_METHOD** -> gui.impl.lobby.personal_reserves.personal_reserves_utils.DisabledCategory._initialize (Runtime class dictionary)
- gui.impl.lobby.personal_reserves.personal_reserves_utils.DisabledCategory - **DECLARES_METHOD** -> gui.impl.lobby.personal_reserves.personal_reserves_utils.DisabledCategory.getCategoryType (Runtime class dictionary)
- gui.impl.lobby.personal_reserves.personal_reserves_utils.DisabledCategory - **DECLARES_METHOD** -> gui.impl.lobby.personal_reserves.personal_reserves_utils.DisabledCategory.setIsDisabled (Runtime class dictionary)
- gui.impl.lobby.personal_reserves.personal_reserves_utils.DisabledCategory - **DECLARES_METHOD** -> gui.impl.lobby.personal_reserves.personal_reserves_utils.DisabledCategory.getIsDisabled (Runtime class dictionary)
- gui.impl.lobby.personal_reserves.personal_reserves_utils.DisabledCategory - **DECLARES_METHOD** -> gui.impl.lobby.personal_reserves.personal_reserves_utils.DisabledCategory.setCategoryType (Runtime class dictionary)
- gui.impl.lobby.personal_reserves.personal_reserves_utils - **IMPORTS** -> typing (Runtime module namespace reference)
- gui.impl.lobby.personal_reserves.personal_reserves_utils.REQ_CRITERIA - **INHERITS** -> __builtin__.object (Runtime class __bases__)
- gui.impl.lobby.personal_reserves.personal_reserves_utils.REQ_CRITERIA - **DECLARES_METHOD** -> gui.impl.lobby.personal_reserves.personal_reserves_utils.REQ_CRITERIA.TYPE_CRITERIA (Runtime class dictionary)
- gui.impl.lobby.personal_reserves.personal_reserves_utils.REQ_CRITERIA - **DECLARES_METHOD** -> gui.impl.lobby.personal_reserves.personal_reserves_utils.REQ_CRITERIA.CREW_ITEM (Runtime class dictionary)
- gui.impl.lobby.personal_reserves.personal_reserves_utils.REQ_CRITERIA - **DECLARES_METHOD** -> gui.impl.lobby.personal_reserves.personal_reserves_utils.REQ_CRITERIA.EQUIPMENT (Runtime class dictionary)
- gui.impl.lobby.personal_reserves.personal_reserves_utils.REQ_CRITERIA - **DECLARES_METHOD** -> gui.impl.lobby.personal_reserves.personal_reserves_utils.REQ_CRITERIA.MENTORING_LICENSE (Runtime class dictionary)
- gui.impl.lobby.personal_reserves.personal_reserves_utils.REQ_CRITERIA - **DECLARES_METHOD** -> gui.impl.lobby.personal_reserves.personal_reserves_utils.REQ_CRITERIA.EMPTY (Runtime class dictionary)
- gui.impl.lobby.personal_reserves.personal_reserves_utils.REQ_CRITERIA - **DECLARES_METHOD** -> gui.impl.lobby.personal_reserves.personal_reserves_utils.REQ_CRITERIA.ARTEFACT (Runtime class dictionary)
- gui.impl.lobby.personal_reserves.personal_reserves_utils.REQ_CRITERIA - **DECLARES_METHOD** -> gui.impl.lobby.personal_reserves.personal_reserves_utils.REQ_CRITERIA.INVENTORY_OR_UNLOCKED (Runtime class dictionary)
- gui.impl.lobby.personal_reserves.personal_reserves_utils.REQ_CRITERIA - **DECLARES_METHOD** -> gui.impl.lobby.personal_reserves.personal_reserves_utils.REQ_CRITERIA.NONE (Runtime class dictionary)
- gui.impl.lobby.personal_reserves.personal_reserves_utils.REQ_CRITERIA - **DECLARES_METHOD** -> gui.impl.lobby.personal_reserves.personal_reserves_utils.REQ_CRITERIA.SHELL (Runtime class dictionary)
- gui.impl.lobby.personal_reserves.personal_reserves_utils.REQ_CRITERIA - **DECLARES_METHOD** -> gui.impl.lobby.personal_reserves.personal_reserves_utils.REQ_CRITERIA.UNLOCKED (Runtime class dictionary)
- gui.impl.lobby.personal_reserves.personal_reserves_utils.REQ_CRITERIA - **DECLARES_METHOD** -> gui.impl.lobby.personal_reserves.personal_reserves_utils.REQ_CRITERIA.BATTLE_BOOSTER (Runtime class dictionary)
- gui.impl.lobby.personal_reserves.personal_reserves_utils.REQ_CRITERIA - **DECLARES_METHOD** -> gui.impl.lobby.personal_reserves.personal_reserves_utils.REQ_CRITERIA.ITEM_TYPES_NAMES (Runtime class dictionary)
- gui.impl.lobby.personal_reserves.personal_reserves_utils.REQ_CRITERIA - **DECLARES_METHOD** -> gui.impl.lobby.personal_reserves.personal_reserves_utils.REQ_CRITERIA.CUSTOM (Runtime class dictionary)
- gui.impl.lobby.personal_reserves.personal_reserves_utils.REQ_CRITERIA - **DECLARES_METHOD** -> gui.impl.lobby.personal_reserves.personal_reserves_utils.REQ_CRITERIA.SECRET (Runtime class dictionary)
- gui.impl.lobby.personal_reserves.personal_reserves_utils.REQ_CRITERIA - **DECLARES_METHOD** -> gui.impl.lobby.personal_reserves.personal_reserves_utils.REQ_CRITERIA.DISCLOSABLE (Runtime class dictionary)
- gui.impl.lobby.personal_reserves.personal_reserves_utils.REQ_CRITERIA - **DECLARES_METHOD** -> gui.impl.lobby.personal_reserves.personal_reserves_utils.REQ_CRITERIA.CUSTOMIZATION (Runtime class dictionary)
- gui.impl.lobby.personal_reserves.personal_reserves_utils.REQ_CRITERIA - **DECLARES_METHOD** -> gui.impl.lobby.personal_reserves.personal_reserves_utils.REQ_CRITERIA.RECERTIFICATION_FORM (Runtime class dictionary)
- gui.impl.lobby.personal_reserves.personal_reserves_utils.REQ_CRITERIA - **DECLARES_METHOD** -> gui.impl.lobby.personal_reserves.personal_reserves_utils.REQ_CRITERIA.DISCOUNT_SELL (Runtime class dictionary)
- gui.impl.lobby.personal_reserves.personal_reserves_utils.REQ_CRITERIA - **DECLARES_METHOD** -> gui.impl.lobby.personal_reserves.personal_reserves_utils.REQ_CRITERIA.COLLECTIBLE (Runtime class dictionary)
- gui.impl.lobby.personal_reserves.personal_reserves_utils.REQ_CRITERIA - **DECLARES_METHOD** -> gui.impl.lobby.personal_reserves.personal_reserves_utils.REQ_CRITERIA.IN_CD_LIST (Runtime class dictionary)
- gui.impl.lobby.personal_reserves.personal_reserves_utils.REQ_CRITERIA - **DECLARES_METHOD** -> gui.impl.lobby.personal_reserves.personal_reserves_utils.REQ_CRITERIA.RECRUIT (Runtime class dictionary)
- gui.impl.lobby.personal_reserves.personal_reserves_utils.REQ_CRITERIA - **DECLARES_METHOD** -> gui.impl.lobby.personal_reserves.personal_reserves_utils.REQ_CRITERIA.NATIONS (Runtime class dictionary)
- gui.impl.lobby.personal_reserves.personal_reserves_utils.REQ_CRITERIA - **DECLARES_METHOD** -> gui.impl.lobby.personal_reserves.personal_reserves_utils.REQ_CRITERIA.IN_OWNERSHIP (Runtime class dictionary)
- gui.impl.lobby.personal_reserves.personal_reserves_utils.REQ_CRITERIA - **DECLARES_METHOD** -> gui.impl.lobby.personal_reserves.personal_reserves_utils.REQ_CRITERIA.INVENTORY (Runtime class dictionary)
- gui.impl.lobby.personal_reserves.personal_reserves_utils.REQ_CRITERIA - **DECLARES_METHOD** -> gui.impl.lobby.personal_reserves.personal_reserves_utils.REQ_CRITERIA.REMOVABLE (Runtime class dictionary)
- gui.impl.lobby.personal_reserves.personal_reserves_utils.REQ_CRITERIA - **DECLARES_METHOD** -> gui.impl.lobby.personal_reserves.personal_reserves_utils.REQ_CRITERIA.VEHICLE (Runtime class dictionary)
- gui.impl.lobby.personal_reserves.personal_reserves_utils.REQ_CRITERIA - **DECLARES_METHOD** -> gui.impl.lobby.personal_reserves.personal_reserves_utils.REQ_CRITERIA.DISCOUNT_BUY (Runtime class dictionary)
- gui.impl.lobby.personal_reserves.personal_reserves_utils.REQ_CRITERIA - **DECLARES_METHOD** -> gui.impl.lobby.personal_reserves.personal_reserves_utils.REQ_CRITERIA.TANKMAN (Runtime class dictionary)
- gui.impl.lobby.personal_reserves.personal_reserves_utils.REQ_CRITERIA - **DECLARES_METHOD** -> gui.impl.lobby.personal_reserves.personal_reserves_utils.REQ_CRITERIA.BADGE (Runtime class dictionary)
- gui.impl.lobby.personal_reserves.personal_reserves_utils.REQ_CRITERIA - **DECLARES_METHOD** -> gui.impl.lobby.personal_reserves.personal_reserves_utils.REQ_CRITERIA.HIDDEN (Runtime class dictionary)
- gui.impl.lobby.personal_reserves.personal_reserves_utils.REQ_CRITERIA - **DECLARES_METHOD** -> gui.impl.lobby.personal_reserves.personal_reserves_utils.REQ_CRITERIA.ALL (Runtime class dictionary)
- gui.impl.lobby.personal_reserves.personal_reserves_utils.REQ_CRITERIA - **DECLARES_METHOD** -> gui.impl.lobby.personal_reserves.personal_reserves_utils.REQ_CRITERIA.INNATION_IDS (Runtime class dictionary)
- gui.impl.lobby.personal_reserves.personal_reserves_utils.REQ_CRITERIA - **DECLARES_METHOD** -> gui.impl.lobby.personal_reserves.personal_reserves_utils.REQ_CRITERIA.ITEM_TYPES (Runtime class dictionary)
- gui.impl.lobby.personal_reserves.personal_reserves_utils.REQ_CRITERIA - **DECLARES_METHOD** -> gui.impl.lobby.personal_reserves.personal_reserves_utils.REQ_CRITERIA.OPTIONAL_DEVICE (Runtime class dictionary)
- gui.impl.lobby.personal_reserves.personal_reserves_utils.REQ_CRITERIA - **DECLARES_METHOD** -> gui.impl.lobby.personal_reserves.personal_reserves_utils.REQ_CRITERIA.CREW_SKINS (Runtime class dictionary)
- gui.impl.lobby.personal_reserves.personal_reserves_utils.REQ_CRITERIA - **DECLARES_METHOD** -> gui.impl.lobby.personal_reserves.personal_reserves_utils.REQ_CRITERIA.DEMOUNT_KIT (Runtime class dictionary)
- gui.impl.lobby.personal_reserves.personal_reserves_utils.REQ_CRITERIA - **DECLARES_METHOD** -> gui.impl.lobby.personal_reserves.personal_reserves_utils.REQ_CRITERIA.BOOSTER (Runtime class dictionary)
- gui.impl.lobby.personal_reserves.personal_reserves_utils.Array - **INHERITS** -> typing.Iterable (Runtime class __bases__)
- gui.impl.lobby.personal_reserves.personal_reserves_utils.Array - **DECLARES_METHOD** -> gui.impl.lobby.personal_reserves.personal_reserves_utils.Array.invalidate (Runtime class dictionary)
- gui.impl.lobby.personal_reserves.personal_reserves_utils.Array - **DECLARES_METHOD** -> gui.impl.lobby.personal_reserves.personal_reserves_utils.Array.addMap (Runtime class dictionary)
- gui.impl.lobby.personal_reserves.personal_reserves_utils.Array - **DECLARES_METHOD** -> gui.impl.lobby.personal_reserves.personal_reserves_utils.Array.addReal (Runtime class dictionary)
- gui.impl.lobby.personal_reserves.personal_reserves_utils.Array - **DECLARES_METHOD** -> gui.impl.lobby.personal_reserves.personal_reserves_utils.Array.addResource (Runtime class dictionary)
- gui.impl.lobby.personal_reserves.personal_reserves_utils.Array - **DECLARES_METHOD** -> gui.impl.lobby.personal_reserves.personal_reserves_utils.Array.setBool (Runtime class dictionary)
- gui.impl.lobby.personal_reserves.personal_reserves_utils.Array - **DECLARES_METHOD** -> gui.impl.lobby.personal_reserves.personal_reserves_utils.Array.addBool (Runtime class dictionary)
- gui.impl.lobby.personal_reserves.personal_reserves_utils.Array - **DECLARES_METHOD** -> gui.impl.lobby.personal_reserves.personal_reserves_utils.Array.addViewModel (Runtime class dictionary)
- gui.impl.lobby.personal_reserves.personal_reserves_utils.Array - **DECLARES_METHOD** -> gui.impl.lobby.personal_reserves.personal_reserves_utils.Array.addArray (Runtime class dictionary)
- gui.impl.lobby.personal_reserves.personal_reserves_utils.Array - **DECLARES_METHOD** -> gui.impl.lobby.personal_reserves.personal_reserves_utils.Array.setReal (Runtime class dictionary)
- gui.impl.lobby.personal_reserves.personal_reserves_utils.Array - **DECLARES_METHOD** -> gui.impl.lobby.personal_reserves.personal_reserves_utils.Array.setMap (Runtime class dictionary)
- gui.impl.lobby.personal_reserves.personal_reserves_utils.Array - **DECLARES_METHOD** -> gui.impl.lobby.personal_reserves.personal_reserves_utils.Array.setString (Runtime class dictionary)
- gui.impl.lobby.personal_reserves.personal_reserves_utils.Array - **DECLARES_METHOD** -> gui.impl.lobby.personal_reserves.personal_reserves_utils.Array.setViewModel (Runtime class dictionary)
- gui.impl.lobby.personal_reserves.personal_reserves_utils.Array - **DECLARES_METHOD** -> gui.impl.lobby.personal_reserves.personal_reserves_utils.Array.addString (Runtime class dictionary)
- gui.impl.lobby.personal_reserves.personal_reserves_utils.Array - **DECLARES_METHOD** -> gui.impl.lobby.personal_reserves.personal_reserves_utils.Array.addNumber (Runtime class dictionary)
- gui.impl.lobby.personal_reserves.personal_reserves_utils.Array - **DECLARES_METHOD** -> gui.impl.lobby.personal_reserves.personal_reserves_utils.Array.setResource (Runtime class dictionary)
- gui.impl.lobby.personal_reserves.personal_reserves_utils.Array - **DECLARES_METHOD** -> gui.impl.lobby.personal_reserves.personal_reserves_utils.Array.setNumber (Runtime class dictionary)
- gui.impl.lobby.personal_reserves.personal_reserves_utils.Array - **DECLARES_METHOD** -> gui.impl.lobby.personal_reserves.personal_reserves_utils.Array.transaction (Runtime class dictionary)
- gui.impl.lobby.personal_reserves.personal_reserves_utils.Array - **DECLARES_METHOD** -> gui.impl.lobby.personal_reserves.personal_reserves_utils.Array.removeValues (Runtime class dictionary)
- gui.impl.lobby.personal_reserves.personal_reserves_utils.Array - **DECLARES_METHOD** -> gui.impl.lobby.personal_reserves.personal_reserves_utils.Array.clear (Runtime class dictionary)
- gui.impl.lobby.personal_reserves.personal_reserves_utils.Array - **DECLARES_METHOD** -> gui.impl.lobby.personal_reserves.personal_reserves_utils.Array.remove (Runtime class dictionary)
- gui.impl.lobby.personal_reserves.personal_reserves_utils.Array - **DECLARES_METHOD** -> gui.impl.lobby.personal_reserves.personal_reserves_utils.Array.getValue (Runtime class dictionary)
- gui.impl.lobby.personal_reserves.personal_reserves_utils.Array - **DECLARES_METHOD** -> gui.impl.lobby.personal_reserves.personal_reserves_utils.Array._gorg (Runtime class dictionary)
- gui.impl.lobby.personal_reserves.personal_reserves_utils.Array - **DECLARES_METHOD** -> gui.impl.lobby.personal_reserves.personal_reserves_utils.Array.setArray (Runtime class dictionary)
- gui.impl.lobby.personal_reserves.personal_reserves_utils.Array - **DECLARES_METHOD** -> gui.impl.lobby.personal_reserves.personal_reserves_utils.Array.reserve (Runtime class dictionary)