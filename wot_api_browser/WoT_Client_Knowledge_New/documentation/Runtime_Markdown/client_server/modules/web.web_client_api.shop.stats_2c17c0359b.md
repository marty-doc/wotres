# web.web_client_api.shop.stats

- **Source:** REPL
- **Source Status:** CONFIRMED
- **Topic:** Client-Server Communication
- **Identifier:** REPL://module/web.web_client_api.shop.stats
- **Objects:** 122
- **Updated:** 2026-12-02 11:23:45

## Objects

### web.web_client_api.shop.stats

- Type: module
- Evidence Levels: CONFIRMED

**Representation:**

scripts/client/web/web_client_api/shop/stats.pyc

**Attributes and Metadata (JSON):**

{
  "attribute_count": 30, 
  "attribute_names": [
    "BalanceWebApiMixin", 
    "Currency", 
    "Field", 
    "IEntitlementsController", 
    "IItemsCache", 
    "IStatsRequester", 
    "IWalletController", 
    "PREM_TYPE_TO_ENTITLEMENT", 
    "W2CSchema", 
    "_GetInventoryEntitlementsSchema", 
    "_logger", 
    "absolute_import", 
    "adisp", 
    "dependency", 
    "formatBalance", 
    "formatWalletCurrencyStatuses", 
    "hasCollectibleVehicles", 
    "logging", 
    "nations", 
    "time_utils", 
    "viewitems", 
    "w2c", 
    "wg_async", 
    "wg_await"
  ]
}

**Additional Topics:** Equipment and Consumables, Store and Purchases

### web.web_client_api.shop.stats.BalanceWebApiMixin

- Type: class
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "attribute_count": 13, 
  "attribute_names": [
    "_BalanceWebApiMixin__entitlementsController", 
    "_BalanceWebApiMixin__forceUpdateEntitlementsCache", 
    "_BalanceWebApiMixin__wallet", 
    "getBalance", 
    "getCollectionNations", 
    "getInventoryEntitlements", 
    "getPremiumInfo", 
    "getStats", 
    "itemsCache"
  ], 
  "bases": [
    "__builtin__.object"
  ]
}

**Additional Topics:** Equipment and Consumables, Store and Purchases

### web.web_client_api.shop.stats.BalanceWebApiMixin._BalanceWebApiMixin__forceUpdateEntitlementsCache

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (*args, **kwargs)

**Attributes and Metadata (JSON):**

{
  "owner_class": "web.web_client_api.shop.stats.BalanceWebApiMixin"
}

**Additional Topics:** Equipment and Consumables, Store and Purchases

### web.web_client_api.shop.stats.BalanceWebApiMixin.getBalance

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (*args, **kwargs)

**Attributes and Metadata (JSON):**

{
  "owner_class": "web.web_client_api.shop.stats.BalanceWebApiMixin"
}

**Additional Topics:** Equipment and Consumables, Store and Purchases

### web.web_client_api.shop.stats.BalanceWebApiMixin.getCollectionNations

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (*args, **kwargs)

**Attributes and Metadata (JSON):**

{
  "owner_class": "web.web_client_api.shop.stats.BalanceWebApiMixin"
}

**Additional Topics:** Equipment and Consumables, Store and Purchases

### web.web_client_api.shop.stats.BalanceWebApiMixin.getInventoryEntitlements

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (*args, **kwargs)

**Attributes and Metadata (JSON):**

{
  "owner_class": "web.web_client_api.shop.stats.BalanceWebApiMixin"
}

**Additional Topics:** Equipment and Consumables, Store and Purchases

### web.web_client_api.shop.stats.BalanceWebApiMixin.getPremiumInfo

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (*args, **kwargs)

**Attributes and Metadata (JSON):**

{
  "owner_class": "web.web_client_api.shop.stats.BalanceWebApiMixin"
}

**Additional Topics:** Store and Purchases, Equipment and Consumables

### web.web_client_api.shop.stats.BalanceWebApiMixin.getStats

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (*args, **kwargs)

**Attributes and Metadata (JSON):**

{
  "owner_class": "web.web_client_api.shop.stats.BalanceWebApiMixin"
}

**Additional Topics:** Equipment and Consumables, Store and Purchases

### web.web_client_api.shop.stats.Currency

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

### web.web_client_api.shop.stats.Currency.convertExternal

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (cls, **kwargs)

**Attributes and Metadata (JSON):**

{
  "owner_class": "web.web_client_api.shop.stats.Currency"
}

**Additional Topics:** Equipment and Consumables, Localization and Text, Progression and Economy, Store and Purchases

### web.web_client_api.shop.stats.Currency.currencyExternalName

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (cls, currencyName)

**Attributes and Metadata (JSON):**

{
  "owner_class": "web.web_client_api.shop.stats.Currency"
}

**Additional Topics:** Equipment and Consumables, Progression and Economy, Store and Purchases

### web.web_client_api.shop.stats.Currency.currencyInternalName

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (cls, currencyName)

**Attributes and Metadata (JSON):**

{
  "owner_class": "web.web_client_api.shop.stats.Currency"
}

**Additional Topics:** Equipment and Consumables, Progression and Economy, Store and Purchases

### web.web_client_api.shop.stats.Field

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

### web.web_client_api.shop.stats.Field.hasType

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "web.web_client_api.shop.stats.Field"
}

**Additional Topics:** Equipment and Consumables, Store and Purchases

### web.web_client_api.shop.stats.Field.hasValidator

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "web.web_client_api.shop.stats.Field"
}

**Additional Topics:** Equipment and Consumables, Store and Purchases

### web.web_client_api.shop.stats.IEntitlementsController

- Type: class
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "attribute_count": 10, 
  "attribute_names": [
    "forceUpdateCache", 
    "getBalanceEntitlementFromCache", 
    "getConsumedEntitlementFromCache", 
    "getGrantedEntitlementFromCache", 
    "isCacheInited", 
    "isCodesWasFailedInLastRequest", 
    "onCacheUpdated", 
    "updateCache"
  ], 
  "bases": [
    "skeletons.gui.game_control.IGameController"
  ]
}

**Additional Topics:** Entities and Components, Equipment and Consumables, Store and Purchases

### web.web_client_api.shop.stats.IEntitlementsController.forceUpdateCache

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, codes)

**Attributes and Metadata (JSON):**

{
  "owner_class": "web.web_client_api.shop.stats.IEntitlementsController"
}

**Additional Topics:** Entities and Components, Equipment and Consumables, Store and Purchases

### web.web_client_api.shop.stats.IEntitlementsController.getBalanceEntitlementFromCache

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, code)

**Attributes and Metadata (JSON):**

{
  "owner_class": "web.web_client_api.shop.stats.IEntitlementsController"
}

**Additional Topics:** Entities and Components, Equipment and Consumables, Store and Purchases

### web.web_client_api.shop.stats.IEntitlementsController.getConsumedEntitlementFromCache

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, code)

**Attributes and Metadata (JSON):**

{
  "owner_class": "web.web_client_api.shop.stats.IEntitlementsController"
}

**Additional Topics:** Entities and Components, Equipment and Consumables, Store and Purchases

### web.web_client_api.shop.stats.IEntitlementsController.getGrantedEntitlementFromCache

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, code)

**Attributes and Metadata (JSON):**

{
  "owner_class": "web.web_client_api.shop.stats.IEntitlementsController"
}

**Additional Topics:** Entities and Components, Equipment and Consumables, Store and Purchases

### web.web_client_api.shop.stats.IEntitlementsController.isCacheInited

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "web.web_client_api.shop.stats.IEntitlementsController"
}

**Additional Topics:** Entities and Components, Equipment and Consumables, Store and Purchases

### web.web_client_api.shop.stats.IEntitlementsController.isCodesWasFailedInLastRequest

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, codes)

**Attributes and Metadata (JSON):**

{
  "owner_class": "web.web_client_api.shop.stats.IEntitlementsController"
}

**Additional Topics:** Entities and Components, Equipment and Consumables, Missions and Objectives, Store and Purchases

### web.web_client_api.shop.stats.IEntitlementsController.updateCache

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, codes)

**Attributes and Metadata (JSON):**

{
  "owner_class": "web.web_client_api.shop.stats.IEntitlementsController"
}

**Additional Topics:** Entities and Components, Equipment and Consumables, Store and Purchases

### web.web_client_api.shop.stats.IItemsCache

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

### web.web_client_api.shop.stats.IItemsCache.compatVehiclesCache

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "web.web_client_api.shop.stats.IItemsCache"
}

**Additional Topics:** Equipment and Consumables, Store and Purchases, Vehicles

### web.web_client_api.shop.stats.IItemsCache.fini

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "web.web_client_api.shop.stats.IItemsCache"
}

**Additional Topics:** Equipment and Consumables, Store and Purchases

### web.web_client_api.shop.stats.IItemsCache.init

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "web.web_client_api.shop.stats.IItemsCache"
}

**Additional Topics:** Equipment and Consumables, Store and Purchases

### web.web_client_api.shop.stats.IItemsCache.items

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "web.web_client_api.shop.stats.IItemsCache"
}

**Additional Topics:** Equipment and Consumables, Store and Purchases

### web.web_client_api.shop.stats.IItemsCache.onDisconnected

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "web.web_client_api.shop.stats.IItemsCache"
}

**Additional Topics:** Equipment and Consumables, Store and Purchases

### web.web_client_api.shop.stats.IItemsCache.update

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "web.web_client_api.shop.stats.IItemsCache"
}

**Additional Topics:** Equipment and Consumables, Store and Purchases

### web.web_client_api.shop.stats.IItemsCache.waitForSync

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "web.web_client_api.shop.stats.IItemsCache"
}

**Additional Topics:** Equipment and Consumables, Store and Purchases

### web.web_client_api.shop.stats.IStatsRequester

- Type: class
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "attribute_count": 76, 
  "attribute_names": [
    "SPA", 
    "accountDossier", 
    "activePremiumExpiryTime", 
    "activePremiumType", 
    "actualBpcoin", 
    "actualCredits", 
    "actualCrystal", 
    "actualEquipCoin", 
    "actualEventCoin", 
    "actualFreeXP", 
    "actualGold", 
    "actualMoney", 
    "additionalXPCache", 
    "applyAdditionalWoTPlusXPCount", 
    "applyAdditionalXPCount", 
    "attributes", 
    "bpcoin", 
    "clanDBID", 
    "clanInfo", 
    "credits", 
    "crystal", 
    "dailyAppliedAdditionalXP", 
    "dailyPlayHours", 
    "denunciationsLeft", 
    "dummySessionStats", 
    "dynamicCurrencies", 
    "eliteVehicles", 
    "entitlements", 
    "equipCoin", 
    "eventCoin", 
    "freeTankmenLeft", 
    "freeVehiclesLeft", 
    "freeXP", 
    "getABGroup", 
    "getCacheValue", 
    "getDailyTimeLimits", 
    "getDynamicMoney", 
    "getMapsBlackList", 
    "getMaxResearchedLevel", 
    "getMaxResearchedLevelByNations", 
    "getMoneyExt", 
    "getPlayTimeLimits", 
    "getWeeklyTimeLimits", 
    "getWeeklyVehicleCrystals", 
    "globalRating", 
    "globalVehicleLocks", 
    "gold", 
    "initialUnlocks", 
    "isActivePremium", 
    "isAnonymousRestricted", 
    "isEmergencyModeEnabled", 
    "isPremium", 
    "isResourcesConsumptionAllowed", 
    "isSsrPlayEnabled", 
    "isTeamKiller", 
    "luiVersion", 
    "money", 
    "multipliedRankedVehicles", 
    "multipliedVehicles", 
    "oldVehInvIDs", 
    "piggyBank", 
    "playLimits", 
    "postProgressionXP", 
    "premiumInfo", 
    "prestigeMilestonesAchieved", 
    "restrictions", 
    "tankmenBerthsCount", 
    "todayPlayHours", 
    "totalPremiumExpiryTime", 
    "unlocks", 
    "vehicleSellsLeft", 
    "vehicleSlots", 
    "vehicleTypeLocks", 
    "vehiclesXPs"
  ], 
  "bases": [
    "skeletons.gui.shared.utils.requesters.IRequester"
  ]
}

**Additional Topics:** Equipment and Consumables, Missions and Objectives, Store and Purchases

### web.web_client_api.shop.stats.IStatsRequester.SPA

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "web.web_client_api.shop.stats.IStatsRequester"
}

**Additional Topics:** Equipment and Consumables, Missions and Objectives, Store and Purchases

### web.web_client_api.shop.stats.IStatsRequester.accountDossier

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "web.web_client_api.shop.stats.IStatsRequester"
}

**Additional Topics:** Equipment and Consumables, Missions and Objectives, Store and Purchases

### web.web_client_api.shop.stats.IStatsRequester.activePremiumExpiryTime

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "web.web_client_api.shop.stats.IStatsRequester"
}

**Additional Topics:** Store and Purchases, Equipment and Consumables, Missions and Objectives

### web.web_client_api.shop.stats.IStatsRequester.activePremiumType

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "web.web_client_api.shop.stats.IStatsRequester"
}

**Additional Topics:** Store and Purchases, Equipment and Consumables, Missions and Objectives

### web.web_client_api.shop.stats.IStatsRequester.actualBpcoin

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "web.web_client_api.shop.stats.IStatsRequester"
}

**Additional Topics:** Equipment and Consumables, Missions and Objectives, Store and Purchases

### web.web_client_api.shop.stats.IStatsRequester.actualCredits

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "web.web_client_api.shop.stats.IStatsRequester"
}

**Additional Topics:** Equipment and Consumables, Missions and Objectives, Progression and Economy, Store and Purchases

### web.web_client_api.shop.stats.IStatsRequester.actualCrystal

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "web.web_client_api.shop.stats.IStatsRequester"
}

**Additional Topics:** Equipment and Consumables, Missions and Objectives, Store and Purchases

### web.web_client_api.shop.stats.IStatsRequester.actualEquipCoin

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "web.web_client_api.shop.stats.IStatsRequester"
}

**Additional Topics:** Equipment and Consumables, Missions and Objectives, Store and Purchases

### web.web_client_api.shop.stats.IStatsRequester.actualEventCoin

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "web.web_client_api.shop.stats.IStatsRequester"
}

**Additional Topics:** Equipment and Consumables, Events and Handlers, Missions and Objectives, Store and Purchases

### web.web_client_api.shop.stats.IStatsRequester.actualFreeXP

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "web.web_client_api.shop.stats.IStatsRequester"
}

**Additional Topics:** Equipment and Consumables, Missions and Objectives, Store and Purchases

### web.web_client_api.shop.stats.IStatsRequester.actualGold

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "web.web_client_api.shop.stats.IStatsRequester"
}

**Additional Topics:** Equipment and Consumables, Missions and Objectives, Store and Purchases

### web.web_client_api.shop.stats.IStatsRequester.actualMoney

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "web.web_client_api.shop.stats.IStatsRequester"
}

**Additional Topics:** Equipment and Consumables, Missions and Objectives, Store and Purchases

### web.web_client_api.shop.stats.IStatsRequester.additionalXPCache

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "web.web_client_api.shop.stats.IStatsRequester"
}

**Additional Topics:** Equipment and Consumables, Missions and Objectives, Store and Purchases

### web.web_client_api.shop.stats.IStatsRequester.applyAdditionalWoTPlusXPCount

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "web.web_client_api.shop.stats.IStatsRequester"
}

**Additional Topics:** Equipment and Consumables, Missions and Objectives, Store and Purchases

### web.web_client_api.shop.stats.IStatsRequester.applyAdditionalXPCount

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "web.web_client_api.shop.stats.IStatsRequester"
}

**Additional Topics:** Equipment and Consumables, Missions and Objectives, Store and Purchases

### web.web_client_api.shop.stats.IStatsRequester.attributes

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "web.web_client_api.shop.stats.IStatsRequester"
}

**Additional Topics:** Equipment and Consumables, Missions and Objectives, Store and Purchases, XML and Game Configuration

### web.web_client_api.shop.stats.IStatsRequester.bpcoin

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "web.web_client_api.shop.stats.IStatsRequester"
}

**Additional Topics:** Equipment and Consumables, Missions and Objectives, Store and Purchases

### web.web_client_api.shop.stats.IStatsRequester.clanDBID

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "web.web_client_api.shop.stats.IStatsRequester"
}

**Additional Topics:** Clans and Team Play, Equipment and Consumables, Missions and Objectives, Store and Purchases

### web.web_client_api.shop.stats.IStatsRequester.clanInfo

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "web.web_client_api.shop.stats.IStatsRequester"
}

**Additional Topics:** Clans and Team Play, Equipment and Consumables, Missions and Objectives, Store and Purchases

### web.web_client_api.shop.stats.IStatsRequester.credits

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "web.web_client_api.shop.stats.IStatsRequester"
}

**Additional Topics:** Equipment and Consumables, Missions and Objectives, Progression and Economy, Store and Purchases

### web.web_client_api.shop.stats.IStatsRequester.crystal

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "web.web_client_api.shop.stats.IStatsRequester"
}

**Additional Topics:** Equipment and Consumables, Missions and Objectives, Store and Purchases

### web.web_client_api.shop.stats.IStatsRequester.dailyAppliedAdditionalXP

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "web.web_client_api.shop.stats.IStatsRequester"
}

**Additional Topics:** Equipment and Consumables, Missions and Objectives, Store and Purchases

### web.web_client_api.shop.stats.IStatsRequester.dailyPlayHours

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "web.web_client_api.shop.stats.IStatsRequester"
}

**Additional Topics:** Equipment and Consumables, Missions and Objectives, Store and Purchases

### web.web_client_api.shop.stats.IStatsRequester.denunciationsLeft

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "web.web_client_api.shop.stats.IStatsRequester"
}

**Additional Topics:** Equipment and Consumables, Missions and Objectives, Store and Purchases

### web.web_client_api.shop.stats.IStatsRequester.dummySessionStats

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "web.web_client_api.shop.stats.IStatsRequester"
}

**Additional Topics:** Equipment and Consumables, Missions and Objectives, Store and Purchases

### web.web_client_api.shop.stats.IStatsRequester.dynamicCurrencies

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "web.web_client_api.shop.stats.IStatsRequester"
}

**Additional Topics:** Equipment and Consumables, Missions and Objectives, Store and Purchases

### web.web_client_api.shop.stats.IStatsRequester.eliteVehicles

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "web.web_client_api.shop.stats.IStatsRequester"
}

**Additional Topics:** Equipment and Consumables, Missions and Objectives, Store and Purchases, Vehicles

### web.web_client_api.shop.stats.IStatsRequester.entitlements

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "web.web_client_api.shop.stats.IStatsRequester"
}

**Additional Topics:** Equipment and Consumables, Missions and Objectives, Store and Purchases

### web.web_client_api.shop.stats.IStatsRequester.equipCoin

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "web.web_client_api.shop.stats.IStatsRequester"
}

**Additional Topics:** Equipment and Consumables, Missions and Objectives, Store and Purchases

### web.web_client_api.shop.stats.IStatsRequester.eventCoin

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "web.web_client_api.shop.stats.IStatsRequester"
}

**Additional Topics:** Equipment and Consumables, Events and Handlers, Missions and Objectives, Store and Purchases

### web.web_client_api.shop.stats.IStatsRequester.freeTankmenLeft

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "web.web_client_api.shop.stats.IStatsRequester"
}

**Additional Topics:** Equipment and Consumables, Missions and Objectives, Store and Purchases, Vehicles

### web.web_client_api.shop.stats.IStatsRequester.freeVehiclesLeft

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "web.web_client_api.shop.stats.IStatsRequester"
}

**Additional Topics:** Equipment and Consumables, Missions and Objectives, Store and Purchases, Vehicles

### web.web_client_api.shop.stats.IStatsRequester.freeXP

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "web.web_client_api.shop.stats.IStatsRequester"
}

**Additional Topics:** Equipment and Consumables, Missions and Objectives, Store and Purchases

### web.web_client_api.shop.stats.IStatsRequester.getABGroup

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, feature)

**Attributes and Metadata (JSON):**

{
  "owner_class": "web.web_client_api.shop.stats.IStatsRequester"
}

**Additional Topics:** Equipment and Consumables, Missions and Objectives, Store and Purchases

### web.web_client_api.shop.stats.IStatsRequester.getCacheValue

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, key, defaultValue)

**Attributes and Metadata (JSON):**

{
  "owner_class": "web.web_client_api.shop.stats.IStatsRequester"
}

**Additional Topics:** Equipment and Consumables, Missions and Objectives, Store and Purchases

### web.web_client_api.shop.stats.IStatsRequester.getDailyTimeLimits

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "web.web_client_api.shop.stats.IStatsRequester"
}

**Additional Topics:** Equipment and Consumables, Missions and Objectives, Store and Purchases

### web.web_client_api.shop.stats.IStatsRequester.getDynamicMoney

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "web.web_client_api.shop.stats.IStatsRequester"
}

**Additional Topics:** Equipment and Consumables, Missions and Objectives, Store and Purchases

### web.web_client_api.shop.stats.IStatsRequester.getMapsBlackList

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "web.web_client_api.shop.stats.IStatsRequester"
}

**Additional Topics:** Equipment and Consumables, Missions and Objectives, Store and Purchases

### web.web_client_api.shop.stats.IStatsRequester.getMaxResearchedLevel

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, nationID)

**Attributes and Metadata (JSON):**

{
  "owner_class": "web.web_client_api.shop.stats.IStatsRequester"
}

**Additional Topics:** Equipment and Consumables, Missions and Objectives, Progression and Economy, Store and Purchases

### web.web_client_api.shop.stats.IStatsRequester.getMaxResearchedLevelByNations

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "web.web_client_api.shop.stats.IStatsRequester"
}

**Additional Topics:** Equipment and Consumables, Missions and Objectives, Progression and Economy, Store and Purchases

### web.web_client_api.shop.stats.IStatsRequester.getMoneyExt

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, vehCD)

**Attributes and Metadata (JSON):**

{
  "owner_class": "web.web_client_api.shop.stats.IStatsRequester"
}

**Additional Topics:** Equipment and Consumables, Missions and Objectives, Store and Purchases

### web.web_client_api.shop.stats.IStatsRequester.getPlayTimeLimits

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "web.web_client_api.shop.stats.IStatsRequester"
}

**Additional Topics:** Equipment and Consumables, Missions and Objectives, Store and Purchases

### web.web_client_api.shop.stats.IStatsRequester.getWeeklyTimeLimits

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "web.web_client_api.shop.stats.IStatsRequester"
}

**Additional Topics:** Equipment and Consumables, Missions and Objectives, Store and Purchases

### web.web_client_api.shop.stats.IStatsRequester.getWeeklyVehicleCrystals

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, vehCD)

**Attributes and Metadata (JSON):**

{
  "owner_class": "web.web_client_api.shop.stats.IStatsRequester"
}

**Additional Topics:** Equipment and Consumables, Missions and Objectives, Store and Purchases, Vehicles

### web.web_client_api.shop.stats.IStatsRequester.globalRating

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "web.web_client_api.shop.stats.IStatsRequester"
}

**Additional Topics:** Equipment and Consumables, Missions and Objectives, Store and Purchases

### web.web_client_api.shop.stats.IStatsRequester.globalVehicleLocks

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "web.web_client_api.shop.stats.IStatsRequester"
}

**Additional Topics:** Equipment and Consumables, Missions and Objectives, Store and Purchases, Vehicles

### web.web_client_api.shop.stats.IStatsRequester.gold

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "web.web_client_api.shop.stats.IStatsRequester"
}

**Additional Topics:** Equipment and Consumables, Missions and Objectives, Store and Purchases

### web.web_client_api.shop.stats.IStatsRequester.initialUnlocks

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "web.web_client_api.shop.stats.IStatsRequester"
}

**Additional Topics:** Equipment and Consumables, Missions and Objectives, Store and Purchases

### web.web_client_api.shop.stats.IStatsRequester.isActivePremium

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, checkPremiumType)

**Attributes and Metadata (JSON):**

{
  "owner_class": "web.web_client_api.shop.stats.IStatsRequester"
}

**Additional Topics:** Store and Purchases, Equipment and Consumables, Missions and Objectives

### web.web_client_api.shop.stats.IStatsRequester.isAnonymousRestricted

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "web.web_client_api.shop.stats.IStatsRequester"
}

**Additional Topics:** Equipment and Consumables, Missions and Objectives, Store and Purchases

### web.web_client_api.shop.stats.IStatsRequester.isEmergencyModeEnabled

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "web.web_client_api.shop.stats.IStatsRequester"
}

**Additional Topics:** Battle Modes and Scenarios, Equipment and Consumables, Missions and Objectives, Store and Purchases

### web.web_client_api.shop.stats.IStatsRequester.isPremium

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "web.web_client_api.shop.stats.IStatsRequester"
}

**Additional Topics:** Store and Purchases, Equipment and Consumables, Missions and Objectives

### web.web_client_api.shop.stats.IStatsRequester.isResourcesConsumptionAllowed

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "web.web_client_api.shop.stats.IStatsRequester"
}

**Additional Topics:** Resources and Configuration, Equipment and Consumables, Missions and Objectives, Store and Purchases

### web.web_client_api.shop.stats.IStatsRequester.isSsrPlayEnabled

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "web.web_client_api.shop.stats.IStatsRequester"
}

**Additional Topics:** Equipment and Consumables, Missions and Objectives, Store and Purchases

### web.web_client_api.shop.stats.IStatsRequester.isTeamKiller

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "web.web_client_api.shop.stats.IStatsRequester"
}

**Additional Topics:** Equipment and Consumables, Missions and Objectives, Store and Purchases

### web.web_client_api.shop.stats.IStatsRequester.luiVersion

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "web.web_client_api.shop.stats.IStatsRequester"
}

**Additional Topics:** Equipment and Consumables, Missions and Objectives, Store and Purchases

### web.web_client_api.shop.stats.IStatsRequester.money

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "web.web_client_api.shop.stats.IStatsRequester"
}

**Additional Topics:** Equipment and Consumables, Missions and Objectives, Store and Purchases

### web.web_client_api.shop.stats.IStatsRequester.multipliedRankedVehicles

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "web.web_client_api.shop.stats.IStatsRequester"
}

**Additional Topics:** Battle Modes and Scenarios, Equipment and Consumables, Missions and Objectives, Store and Purchases

### web.web_client_api.shop.stats.IStatsRequester.multipliedVehicles

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "web.web_client_api.shop.stats.IStatsRequester"
}

**Additional Topics:** Equipment and Consumables, Missions and Objectives, Store and Purchases, Vehicles

### web.web_client_api.shop.stats.IStatsRequester.oldVehInvIDs

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "web.web_client_api.shop.stats.IStatsRequester"
}

**Additional Topics:** Equipment and Consumables, Missions and Objectives, Store and Purchases

### web.web_client_api.shop.stats.IStatsRequester.piggyBank

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "web.web_client_api.shop.stats.IStatsRequester"
}

**Additional Topics:** Equipment and Consumables, Missions and Objectives, Store and Purchases

### web.web_client_api.shop.stats.IStatsRequester.playLimits

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "web.web_client_api.shop.stats.IStatsRequester"
}

**Additional Topics:** Equipment and Consumables, Missions and Objectives, Store and Purchases

### web.web_client_api.shop.stats.IStatsRequester.postProgressionXP

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "web.web_client_api.shop.stats.IStatsRequester"
}

**Additional Topics:** Equipment and Consumables, Missions and Objectives, Progression and Economy, Store and Purchases

### web.web_client_api.shop.stats.IStatsRequester.premiumInfo

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "web.web_client_api.shop.stats.IStatsRequester"
}

**Additional Topics:** Store and Purchases, Equipment and Consumables, Missions and Objectives

### web.web_client_api.shop.stats.IStatsRequester.prestigeMilestonesAchieved

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "web.web_client_api.shop.stats.IStatsRequester"
}

**Additional Topics:** Equipment and Consumables, Missions and Objectives, Store and Purchases

### web.web_client_api.shop.stats.IStatsRequester.restrictions

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "web.web_client_api.shop.stats.IStatsRequester"
}

**Additional Topics:** Equipment and Consumables, Missions and Objectives, Store and Purchases

### web.web_client_api.shop.stats.IStatsRequester.tankmenBerthsCount

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "web.web_client_api.shop.stats.IStatsRequester"
}

**Additional Topics:** Equipment and Consumables, Missions and Objectives, Store and Purchases, Vehicles

### web.web_client_api.shop.stats.IStatsRequester.todayPlayHours

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "web.web_client_api.shop.stats.IStatsRequester"
}

**Additional Topics:** Equipment and Consumables, Missions and Objectives, Store and Purchases

### web.web_client_api.shop.stats.IStatsRequester.totalPremiumExpiryTime

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "web.web_client_api.shop.stats.IStatsRequester"
}

**Additional Topics:** Store and Purchases, Equipment and Consumables, Missions and Objectives

### web.web_client_api.shop.stats.IStatsRequester.unlocks

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "web.web_client_api.shop.stats.IStatsRequester"
}

**Additional Topics:** Equipment and Consumables, Missions and Objectives, Store and Purchases

### web.web_client_api.shop.stats.IStatsRequester.vehicleSellsLeft

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "web.web_client_api.shop.stats.IStatsRequester"
}

**Additional Topics:** Equipment and Consumables, Missions and Objectives, Store and Purchases, Vehicles

### web.web_client_api.shop.stats.IStatsRequester.vehicleSlots

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "web.web_client_api.shop.stats.IStatsRequester"
}

**Additional Topics:** Equipment and Consumables, Missions and Objectives, Store and Purchases, Vehicles

### web.web_client_api.shop.stats.IStatsRequester.vehicleTypeLocks

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "web.web_client_api.shop.stats.IStatsRequester"
}

**Additional Topics:** Equipment and Consumables, Missions and Objectives, Store and Purchases, Vehicles

### web.web_client_api.shop.stats.IStatsRequester.vehiclesXPs

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "web.web_client_api.shop.stats.IStatsRequester"
}

**Additional Topics:** Equipment and Consumables, Missions and Objectives, Store and Purchases, Vehicles

### web.web_client_api.shop.stats.IWalletController

- Type: class
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "attribute_count": 8, 
  "attribute_names": [
    "componentsStatuses", 
    "isAvailable", 
    "isNotAvailable", 
    "isSyncing", 
    "onWalletStatusChanged", 
    "status"
  ], 
  "bases": [
    "skeletons.gui.game_control.IGameController"
  ]
}

**Additional Topics:** Entities and Components, Equipment and Consumables, Store and Purchases

### web.web_client_api.shop.stats.IWalletController.componentsStatuses

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "web.web_client_api.shop.stats.IWalletController"
}

**Additional Topics:** Entities and Components, Equipment and Consumables, User Interface, Store and Purchases

### web.web_client_api.shop.stats.IWalletController.isAvailable

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "web.web_client_api.shop.stats.IWalletController"
}

**Additional Topics:** Entities and Components, Equipment and Consumables, Store and Purchases

### web.web_client_api.shop.stats.IWalletController.isNotAvailable

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "web.web_client_api.shop.stats.IWalletController"
}

**Additional Topics:** Entities and Components, Equipment and Consumables, Store and Purchases

### web.web_client_api.shop.stats.IWalletController.isSyncing

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "web.web_client_api.shop.stats.IWalletController"
}

**Additional Topics:** Entities and Components, Equipment and Consumables, Store and Purchases

### web.web_client_api.shop.stats.IWalletController.status

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "web.web_client_api.shop.stats.IWalletController"
}

**Additional Topics:** Entities and Components, Equipment and Consumables, Store and Purchases

### web.web_client_api.shop.stats.W2CSchema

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

### web.web_client_api.shop.stats._GetInventoryEntitlementsSchema

- Type: class
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "attribute_count": 6, 
  "attribute_names": [
    "_W2CSchemaMeta__methods", 
    "_W2CSchemaMeta__schema", 
    "codes", 
    "force"
  ], 
  "bases": [
    "web.web_client_api.W2CSchema"
  ]
}

**Additional Topics:** Equipment and Consumables, Store and Purchases

### web.web_client_api.shop.stats._logger

- Type: runtime_instance
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "attribute_count": 8, 
  "attribute_names": [
    {
      "name": "disabled", 
      "type": "__builtin__.int"
    }, 
    {
      "name": "manager", 
      "type": "logging.Manager"
    }, 
    {
      "name": "propagate", 
      "type": "__builtin__.int"
    }, 
    {
      "name": "name", 
      "type": "__builtin__.str"
    }, 
    {
      "name": "filters", 
      "type": "__builtin__.list"
    }, 
    {
      "name": "handlers", 
      "type": "__builtin__.list"
    }, 
    {
      "name": "parent", 
      "type": "BWLogging.BWLogger"
    }, 
    {
      "name": "level", 
      "type": "__builtin__.int"
    }
  ], 
  "class": "BWLogging.BWLogger"
}

**Additional Topics:** Equipment and Consumables, Logging and Diagnostics, Store and Purchases

### web.web_client_api.shop.stats.formatBalance

- Type: function
- Evidence Levels: CONFIRMED
- Signature: (stats)

**Attributes and Metadata (JSON):**

{
  "callable": true
}

**Additional Topics:** Equipment and Consumables, Store and Purchases

### web.web_client_api.shop.stats.formatWalletCurrencyStatuses

- Type: function
- Evidence Levels: CONFIRMED
- Signature: (*args, **kwargs)

**Attributes and Metadata (JSON):**

{
  "callable": true
}

**Additional Topics:** Equipment and Consumables, Progression and Economy, Store and Purchases

### web.web_client_api.shop.stats.hasCollectibleVehicles

- Type: function
- Evidence Levels: CONFIRMED
- Signature: (*args, **kwds)

**Attributes and Metadata (JSON):**

{
  "callable": true
}

**Additional Topics:** Equipment and Consumables, Store and Purchases, Vehicles

### web.web_client_api.shop.stats.viewitems

- Type: function
- Evidence Levels: CONFIRMED
- Signature: (obj, **kwargs)

**Attributes and Metadata (JSON):**

{
  "callable": true
}

**Additional Topics:** Equipment and Consumables, User Interface, Store and Purchases

### web.web_client_api.shop.stats.w2c

- Type: function
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "callable": true
}

**Additional Topics:** Equipment and Consumables, Store and Purchases

### web.web_client_api.shop.stats.wg_async

- Type: function
- Evidence Levels: CONFIRMED
- Signature: (func)

**Attributes and Metadata (JSON):**

{
  "callable": true
}

**Additional Topics:** Equipment and Consumables, Store and Purchases

### web.web_client_api.shop.stats.wg_await

- Type: function
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "callable": true
}

**Additional Topics:** Equipment and Consumables, Store and Purchases

## Relationships

- web.web_client_api.shop.stats - **IMPORTS** -> adisp (Runtime module namespace reference)
- web.web_client_api.shop.stats.W2CSchema - **INHERITS** -> web.web_client_api.Schema (Runtime class __bases__)
- web.web_client_api.shop.stats - **IMPORTS** -> helpers.time_utils (Runtime module namespace reference)
- web.web_client_api.shop.stats - **EXPOSES_RUNTIME_INSTANCE** -> BWLogging.BWLogger (Instance found in module global namespace)
- web.web_client_api.shop.stats.Field - **INHERITS** -> __builtin__.object (Runtime class __bases__)
- web.web_client_api.shop.stats.Field - **DECLARES_METHOD** -> web.web_client_api.shop.stats.Field.hasType (Runtime class dictionary)
- web.web_client_api.shop.stats.Field - **DECLARES_METHOD** -> web.web_client_api.shop.stats.Field.hasValidator (Runtime class dictionary)
- web.web_client_api.shop.stats.IItemsCache - **INHERITS** -> skeletons.gui.shared.utils.requesters.IRequester (Runtime class __bases__)
- web.web_client_api.shop.stats.IItemsCache - **DECLARES_PROPERTY** -> web.web_client_api.shop.stats.IItemsCache.waitForSync (Runtime property descriptor)
- web.web_client_api.shop.stats.IItemsCache - **DECLARES_PROPERTY** -> web.web_client_api.shop.stats.IItemsCache.items (Runtime property descriptor)
- web.web_client_api.shop.stats.IItemsCache - **DECLARES_PROPERTY** -> web.web_client_api.shop.stats.IItemsCache.compatVehiclesCache (Runtime property descriptor)
- web.web_client_api.shop.stats.IItemsCache - **DECLARES_METHOD** -> web.web_client_api.shop.stats.IItemsCache.update (Runtime class dictionary)
- web.web_client_api.shop.stats.IItemsCache - **DECLARES_METHOD** -> web.web_client_api.shop.stats.IItemsCache.fini (Runtime class dictionary)
- web.web_client_api.shop.stats.IItemsCache - **DECLARES_METHOD** -> web.web_client_api.shop.stats.IItemsCache.init (Runtime class dictionary)
- web.web_client_api.shop.stats.IItemsCache - **DECLARES_METHOD** -> web.web_client_api.shop.stats.IItemsCache.onDisconnected (Runtime class dictionary)
- web.web_client_api.shop.stats - **IMPORTS** -> logging (Runtime module namespace reference)
- web.web_client_api.shop.stats.Currency - **INHERITS** -> shared_utils.CONST_CONTAINER (Runtime class __bases__)
- web.web_client_api.shop.stats.Currency - **DECLARES_METHOD** -> web.web_client_api.shop.stats.Currency.currencyExternalName (Runtime class dictionary)
- web.web_client_api.shop.stats.Currency - **DECLARES_METHOD** -> web.web_client_api.shop.stats.Currency.currencyInternalName (Runtime class dictionary)
- web.web_client_api.shop.stats.Currency - **DECLARES_METHOD** -> web.web_client_api.shop.stats.Currency.convertExternal (Runtime class dictionary)
- web.web_client_api.shop.stats._GetInventoryEntitlementsSchema - **INHERITS** -> web.web_client_api.W2CSchema (Runtime class __bases__)
- web.web_client_api.shop.stats - **IMPORTS** -> nations (Runtime module namespace reference)
- web.web_client_api.shop.stats - **IMPORTS** -> helpers.dependency (Runtime module namespace reference)
- web.web_client_api.shop.stats.IStatsRequester - **INHERITS** -> skeletons.gui.shared.utils.requesters.IRequester (Runtime class __bases__)
- web.web_client_api.shop.stats.IStatsRequester - **DECLARES_PROPERTY** -> web.web_client_api.shop.stats.IStatsRequester.isSsrPlayEnabled (Runtime property descriptor)
- web.web_client_api.shop.stats.IStatsRequester - **DECLARES_METHOD** -> web.web_client_api.shop.stats.IStatsRequester.getDynamicMoney (Runtime class dictionary)
- web.web_client_api.shop.stats.IStatsRequester - **DECLARES_PROPERTY** -> web.web_client_api.shop.stats.IStatsRequester.gold (Runtime property descriptor)
- web.web_client_api.shop.stats.IStatsRequester - **DECLARES_PROPERTY** -> web.web_client_api.shop.stats.IStatsRequester.actualBpcoin (Runtime property descriptor)
- web.web_client_api.shop.stats.IStatsRequester - **DECLARES_METHOD** -> web.web_client_api.shop.stats.IStatsRequester.getABGroup (Runtime class dictionary)
- web.web_client_api.shop.stats.IStatsRequester - **DECLARES_PROPERTY** -> web.web_client_api.shop.stats.IStatsRequester.money (Runtime property descriptor)
- web.web_client_api.shop.stats.IStatsRequester - **DECLARES_PROPERTY** -> web.web_client_api.shop.stats.IStatsRequester.freeVehiclesLeft (Runtime property descriptor)
- web.web_client_api.shop.stats.IStatsRequester - **DECLARES_PROPERTY** -> web.web_client_api.shop.stats.IStatsRequester.dynamicCurrencies (Runtime property descriptor)
- web.web_client_api.shop.stats.IStatsRequester - **DECLARES_METHOD** -> web.web_client_api.shop.stats.IStatsRequester.getMoneyExt (Runtime class dictionary)
- web.web_client_api.shop.stats.IStatsRequester - **DECLARES_PROPERTY** -> web.web_client_api.shop.stats.IStatsRequester.premiumInfo (Runtime property descriptor)
- web.web_client_api.shop.stats.IStatsRequester - **DECLARES_PROPERTY** -> web.web_client_api.shop.stats.IStatsRequester.equipCoin (Runtime property descriptor)
- web.web_client_api.shop.stats.IStatsRequester - **DECLARES_PROPERTY** -> web.web_client_api.shop.stats.IStatsRequester.vehicleSlots (Runtime property descriptor)
- web.web_client_api.shop.stats.IStatsRequester - **DECLARES_PROPERTY** -> web.web_client_api.shop.stats.IStatsRequester.isAnonymousRestricted (Runtime property descriptor)
- web.web_client_api.shop.stats.IStatsRequester - **DECLARES_PROPERTY** -> web.web_client_api.shop.stats.IStatsRequester.vehiclesXPs (Runtime property descriptor)
- web.web_client_api.shop.stats.IStatsRequester - **DECLARES_PROPERTY** -> web.web_client_api.shop.stats.IStatsRequester.vehicleSellsLeft (Runtime property descriptor)
- web.web_client_api.shop.stats.IStatsRequester - **DECLARES_PROPERTY** -> web.web_client_api.shop.stats.IStatsRequester.SPA (Runtime property descriptor)
- web.web_client_api.shop.stats.IStatsRequester - **DECLARES_METHOD** -> web.web_client_api.shop.stats.IStatsRequester.getWeeklyVehicleCrystals (Runtime class dictionary)
- web.web_client_api.shop.stats.IStatsRequester - **DECLARES_PROPERTY** -> web.web_client_api.shop.stats.IStatsRequester.luiVersion (Runtime property descriptor)
- web.web_client_api.shop.stats.IStatsRequester - **DECLARES_PROPERTY** -> web.web_client_api.shop.stats.IStatsRequester.actualEquipCoin (Runtime property descriptor)
- web.web_client_api.shop.stats.IStatsRequester - **DECLARES_PROPERTY** -> web.web_client_api.shop.stats.IStatsRequester.freeXP (Runtime property descriptor)
- web.web_client_api.shop.stats.IStatsRequester - **DECLARES_PROPERTY** -> web.web_client_api.shop.stats.IStatsRequester.bpcoin (Runtime property descriptor)
- web.web_client_api.shop.stats.IStatsRequester - **DECLARES_PROPERTY** -> web.web_client_api.shop.stats.IStatsRequester.dailyPlayHours (Runtime property descriptor)
- web.web_client_api.shop.stats.IStatsRequester - **DECLARES_PROPERTY** -> web.web_client_api.shop.stats.IStatsRequester.globalRating (Runtime property descriptor)
- web.web_client_api.shop.stats.IStatsRequester - **DECLARES_PROPERTY** -> web.web_client_api.shop.stats.IStatsRequester.actualCredits (Runtime property descriptor)
- web.web_client_api.shop.stats.IStatsRequester - **DECLARES_METHOD** -> web.web_client_api.shop.stats.IStatsRequester.getPlayTimeLimits (Runtime class dictionary)
- web.web_client_api.shop.stats.IStatsRequester - **DECLARES_PROPERTY** -> web.web_client_api.shop.stats.IStatsRequester.todayPlayHours (Runtime property descriptor)
- web.web_client_api.shop.stats.IStatsRequester - **DECLARES_PROPERTY** -> web.web_client_api.shop.stats.IStatsRequester.accountDossier (Runtime property descriptor)
- web.web_client_api.shop.stats.IStatsRequester - **DECLARES_PROPERTY** -> web.web_client_api.shop.stats.IStatsRequester.crystal (Runtime property descriptor)
- web.web_client_api.shop.stats.IStatsRequester - **DECLARES_PROPERTY** -> web.web_client_api.shop.stats.IStatsRequester.multipliedVehicles (Runtime property descriptor)
- web.web_client_api.shop.stats.IStatsRequester - **DECLARES_METHOD** -> web.web_client_api.shop.stats.IStatsRequester.getWeeklyTimeLimits (Runtime class dictionary)
- web.web_client_api.shop.stats.IStatsRequester - **DECLARES_PROPERTY** -> web.web_client_api.shop.stats.IStatsRequester.eliteVehicles (Runtime property descriptor)
- web.web_client_api.shop.stats.IStatsRequester - **DECLARES_PROPERTY** -> web.web_client_api.shop.stats.IStatsRequester.playLimits (Runtime property descriptor)
- web.web_client_api.shop.stats.IStatsRequester - **DECLARES_PROPERTY** -> web.web_client_api.shop.stats.IStatsRequester.additionalXPCache (Runtime property descriptor)
- web.web_client_api.shop.stats.IStatsRequester - **DECLARES_PROPERTY** -> web.web_client_api.shop.stats.IStatsRequester.tankmenBerthsCount (Runtime property descriptor)
- web.web_client_api.shop.stats.IStatsRequester - **DECLARES_PROPERTY** -> web.web_client_api.shop.stats.IStatsRequester.globalVehicleLocks (Runtime property descriptor)
- web.web_client_api.shop.stats.IStatsRequester - **DECLARES_PROPERTY** -> web.web_client_api.shop.stats.IStatsRequester.denunciationsLeft (Runtime property descriptor)
- web.web_client_api.shop.stats.IStatsRequester - **DECLARES_PROPERTY** -> web.web_client_api.shop.stats.IStatsRequester.freeTankmenLeft (Runtime property descriptor)
- web.web_client_api.shop.stats.IStatsRequester - **DECLARES_PROPERTY** -> web.web_client_api.shop.stats.IStatsRequester.dailyAppliedAdditionalXP (Runtime property descriptor)
- web.web_client_api.shop.stats.IStatsRequester - **DECLARES_PROPERTY** -> web.web_client_api.shop.stats.IStatsRequester.actualCrystal (Runtime property descriptor)
- web.web_client_api.shop.stats.IStatsRequester - **DECLARES_METHOD** -> web.web_client_api.shop.stats.IStatsRequester.getDailyTimeLimits (Runtime class dictionary)
- web.web_client_api.shop.stats.IStatsRequester - **DECLARES_PROPERTY** -> web.web_client_api.shop.stats.IStatsRequester.applyAdditionalWoTPlusXPCount (Runtime property descriptor)
- web.web_client_api.shop.stats.IStatsRequester - **DECLARES_PROPERTY** -> web.web_client_api.shop.stats.IStatsRequester.activePremiumType (Runtime property descriptor)
- web.web_client_api.shop.stats.IStatsRequester - **DECLARES_METHOD** -> web.web_client_api.shop.stats.IStatsRequester.isActivePremium (Runtime class dictionary)
- web.web_client_api.shop.stats.IStatsRequester - **DECLARES_PROPERTY** -> web.web_client_api.shop.stats.IStatsRequester.dummySessionStats (Runtime property descriptor)
- web.web_client_api.shop.stats.IStatsRequester - **DECLARES_PROPERTY** -> web.web_client_api.shop.stats.IStatsRequester.actualMoney (Runtime property descriptor)
- web.web_client_api.shop.stats.IStatsRequester - **DECLARES_PROPERTY** -> web.web_client_api.shop.stats.IStatsRequester.vehicleTypeLocks (Runtime property descriptor)
- web.web_client_api.shop.stats.IStatsRequester - **DECLARES_PROPERTY** -> web.web_client_api.shop.stats.IStatsRequester.isResourcesConsumptionAllowed (Runtime property descriptor)
- web.web_client_api.shop.stats.IStatsRequester - **DECLARES_PROPERTY** -> web.web_client_api.shop.stats.IStatsRequester.activePremiumExpiryTime (Runtime property descriptor)
- web.web_client_api.shop.stats.IStatsRequester - **DECLARES_PROPERTY** -> web.web_client_api.shop.stats.IStatsRequester.oldVehInvIDs (Runtime property descriptor)
- web.web_client_api.shop.stats.IStatsRequester - **DECLARES_PROPERTY** -> web.web_client_api.shop.stats.IStatsRequester.actualGold (Runtime property descriptor)
- web.web_client_api.shop.stats.IStatsRequester - **DECLARES_PROPERTY** -> web.web_client_api.shop.stats.IStatsRequester.entitlements (Runtime property descriptor)
- web.web_client_api.shop.stats.IStatsRequester - **DECLARES_METHOD** -> web.web_client_api.shop.stats.IStatsRequester.getCacheValue (Runtime class dictionary)
- web.web_client_api.shop.stats.IStatsRequester - **DECLARES_PROPERTY** -> web.web_client_api.shop.stats.IStatsRequester.isPremium (Runtime property descriptor)
- web.web_client_api.shop.stats.IStatsRequester - **DECLARES_PROPERTY** -> web.web_client_api.shop.stats.IStatsRequester.clanInfo (Runtime property descriptor)
- web.web_client_api.shop.stats.IStatsRequester - **DECLARES_METHOD** -> web.web_client_api.shop.stats.IStatsRequester.getMapsBlackList (Runtime class dictionary)
- web.web_client_api.shop.stats.IStatsRequester - **DECLARES_PROPERTY** -> web.web_client_api.shop.stats.IStatsRequester.postProgressionXP (Runtime property descriptor)
- web.web_client_api.shop.stats.IStatsRequester - **DECLARES_PROPERTY** -> web.web_client_api.shop.stats.IStatsRequester.credits (Runtime property descriptor)
- web.web_client_api.shop.stats.IStatsRequester - **DECLARES_PROPERTY** -> web.web_client_api.shop.stats.IStatsRequester.piggyBank (Runtime property descriptor)
- web.web_client_api.shop.stats.IStatsRequester - **DECLARES_PROPERTY** -> web.web_client_api.shop.stats.IStatsRequester.attributes (Runtime property descriptor)
- web.web_client_api.shop.stats.IStatsRequester - **DECLARES_METHOD** -> web.web_client_api.shop.stats.IStatsRequester.getMaxResearchedLevelByNations (Runtime class dictionary)
- web.web_client_api.shop.stats.IStatsRequester - **DECLARES_PROPERTY** -> web.web_client_api.shop.stats.IStatsRequester.unlocks (Runtime property descriptor)
- web.web_client_api.shop.stats.IStatsRequester - **DECLARES_PROPERTY** -> web.web_client_api.shop.stats.IStatsRequester.isTeamKiller (Runtime property descriptor)
- web.web_client_api.shop.stats.IStatsRequester - **DECLARES_PROPERTY** -> web.web_client_api.shop.stats.IStatsRequester.restrictions (Runtime property descriptor)
- web.web_client_api.shop.stats.IStatsRequester - **DECLARES_PROPERTY** -> web.web_client_api.shop.stats.IStatsRequester.isEmergencyModeEnabled (Runtime property descriptor)
- web.web_client_api.shop.stats.IStatsRequester - **DECLARES_PROPERTY** -> web.web_client_api.shop.stats.IStatsRequester.eventCoin (Runtime property descriptor)
- web.web_client_api.shop.stats.IStatsRequester - **DECLARES_PROPERTY** -> web.web_client_api.shop.stats.IStatsRequester.prestigeMilestonesAchieved (Runtime property descriptor)
- web.web_client_api.shop.stats.IStatsRequester - **DECLARES_PROPERTY** -> web.web_client_api.shop.stats.IStatsRequester.multipliedRankedVehicles (Runtime property descriptor)
- web.web_client_api.shop.stats.IStatsRequester - **DECLARES_PROPERTY** -> web.web_client_api.shop.stats.IStatsRequester.totalPremiumExpiryTime (Runtime property descriptor)
- web.web_client_api.shop.stats.IStatsRequester - **DECLARES_PROPERTY** -> web.web_client_api.shop.stats.IStatsRequester.actualEventCoin (Runtime property descriptor)
- web.web_client_api.shop.stats.IStatsRequester - **DECLARES_METHOD** -> web.web_client_api.shop.stats.IStatsRequester.getMaxResearchedLevel (Runtime class dictionary)
- web.web_client_api.shop.stats.IStatsRequester - **DECLARES_PROPERTY** -> web.web_client_api.shop.stats.IStatsRequester.actualFreeXP (Runtime property descriptor)
- web.web_client_api.shop.stats.IStatsRequester - **DECLARES_PROPERTY** -> web.web_client_api.shop.stats.IStatsRequester.clanDBID (Runtime property descriptor)
- web.web_client_api.shop.stats.IStatsRequester - **DECLARES_PROPERTY** -> web.web_client_api.shop.stats.IStatsRequester.initialUnlocks (Runtime property descriptor)
- web.web_client_api.shop.stats.IStatsRequester - **DECLARES_PROPERTY** -> web.web_client_api.shop.stats.IStatsRequester.applyAdditionalXPCount (Runtime property descriptor)
- web.web_client_api.shop.stats.IEntitlementsController - **INHERITS** -> skeletons.gui.game_control.IGameController (Runtime class __bases__)
- web.web_client_api.shop.stats.IEntitlementsController - **DECLARES_METHOD** -> web.web_client_api.shop.stats.IEntitlementsController.forceUpdateCache (Runtime class dictionary)
- web.web_client_api.shop.stats.IEntitlementsController - **DECLARES_METHOD** -> web.web_client_api.shop.stats.IEntitlementsController.getGrantedEntitlementFromCache (Runtime class dictionary)
- web.web_client_api.shop.stats.IEntitlementsController - **DECLARES_METHOD** -> web.web_client_api.shop.stats.IEntitlementsController.getBalanceEntitlementFromCache (Runtime class dictionary)
- web.web_client_api.shop.stats.IEntitlementsController - **DECLARES_METHOD** -> web.web_client_api.shop.stats.IEntitlementsController.getConsumedEntitlementFromCache (Runtime class dictionary)
- web.web_client_api.shop.stats.IEntitlementsController - **DECLARES_METHOD** -> web.web_client_api.shop.stats.IEntitlementsController.isCodesWasFailedInLastRequest (Runtime class dictionary)
- web.web_client_api.shop.stats.IEntitlementsController - **DECLARES_METHOD** -> web.web_client_api.shop.stats.IEntitlementsController.isCacheInited (Runtime class dictionary)
- web.web_client_api.shop.stats.IEntitlementsController - **DECLARES_METHOD** -> web.web_client_api.shop.stats.IEntitlementsController.updateCache (Runtime class dictionary)
- web.web_client_api.shop.stats.IWalletController - **INHERITS** -> skeletons.gui.game_control.IGameController (Runtime class __bases__)
- web.web_client_api.shop.stats.IWalletController - **DECLARES_PROPERTY** -> web.web_client_api.shop.stats.IWalletController.status (Runtime property descriptor)
- web.web_client_api.shop.stats.IWalletController - **DECLARES_PROPERTY** -> web.web_client_api.shop.stats.IWalletController.componentsStatuses (Runtime property descriptor)
- web.web_client_api.shop.stats.IWalletController - **DECLARES_PROPERTY** -> web.web_client_api.shop.stats.IWalletController.isAvailable (Runtime property descriptor)
- web.web_client_api.shop.stats.IWalletController - **DECLARES_PROPERTY** -> web.web_client_api.shop.stats.IWalletController.isNotAvailable (Runtime property descriptor)
- web.web_client_api.shop.stats.IWalletController - **DECLARES_PROPERTY** -> web.web_client_api.shop.stats.IWalletController.isSyncing (Runtime property descriptor)
- web.web_client_api.shop.stats.BalanceWebApiMixin - **INHERITS** -> __builtin__.object (Runtime class __bases__)
- web.web_client_api.shop.stats.BalanceWebApiMixin - **DECLARES_METHOD** -> web.web_client_api.shop.stats.BalanceWebApiMixin.getInventoryEntitlements (Runtime class dictionary)
- web.web_client_api.shop.stats.BalanceWebApiMixin - **DECLARES_METHOD** -> web.web_client_api.shop.stats.BalanceWebApiMixin.getBalance (Runtime class dictionary)
- web.web_client_api.shop.stats.BalanceWebApiMixin - **DECLARES_METHOD** -> web.web_client_api.shop.stats.BalanceWebApiMixin._BalanceWebApiMixin__forceUpdateEntitlementsCache (Runtime class dictionary)
- web.web_client_api.shop.stats.BalanceWebApiMixin - **DECLARES_METHOD** -> web.web_client_api.shop.stats.BalanceWebApiMixin.getPremiumInfo (Runtime class dictionary)
- web.web_client_api.shop.stats.BalanceWebApiMixin - **DECLARES_METHOD** -> web.web_client_api.shop.stats.BalanceWebApiMixin.getStats (Runtime class dictionary)
- web.web_client_api.shop.stats.BalanceWebApiMixin - **DECLARES_METHOD** -> web.web_client_api.shop.stats.BalanceWebApiMixin.getCollectionNations (Runtime class dictionary)