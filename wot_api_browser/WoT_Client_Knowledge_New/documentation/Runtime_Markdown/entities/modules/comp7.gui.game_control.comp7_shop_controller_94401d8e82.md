# comp7.gui.game_control.comp7_shop_controller

- **Source:** REPL
- **Source Status:** CONFIRMED
- **Topic:** Entities and Components
- **Identifier:** REPL://module/comp7.gui.game_control.comp7_shop_controller
- **Objects:** 141
- **Updated:** 2026-12-02 10:58:04

## Objects

### comp7.gui.game_control.comp7_shop_controller

- Type: module
- Evidence Levels: CONFIRMED

**Representation:**

comp7/scripts/client/comp7/gui/game_control/comp7_shop_controller.pyc

**Attributes and Metadata (JSON):**

{
  "attribute_count": 34, 
  "attribute_names": [
    "AsyncReturn", 
    "Comp7ShopController", 
    "Enum", 
    "Event", 
    "IComp7Controller", 
    "IComp7ShopController", 
    "IWotShopController", 
    "R", 
    "Rank", 
    "ResponseData", 
    "ResponseStatus", 
    "SM_TYPE", 
    "ShopControllerStatus", 
    "ShopPageProductInfo", 
    "WotShopPrice", 
    "_logger", 
    "absolute_import", 
    "backport", 
    "comp7_shared", 
    "dependency", 
    "findFirst", 
    "logging", 
    "namedtuple", 
    "pushMessage", 
    "typing", 
    "viewitems", 
    "wg_async", 
    "wg_await"
  ]
}

**Additional Topics:** Equipment and Consumables, User Interface, Store and Purchases

### comp7.gui.game_control.comp7_shop_controller.AsyncReturn

- Type: class
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "attribute_count": 5, 
  "attribute_names": [
    "value"
  ], 
  "bases": [
    "exceptions.StopIteration"
  ]
}

**Additional Topics:** Client-Server Communication, Equipment and Consumables, User Interface, Store and Purchases

### comp7.gui.game_control.comp7_shop_controller.Comp7ShopController

- Type: class
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "attribute_count": 29, 
  "attribute_names": [
    "_Comp7ShopController__PRODUCTS_STOREFRONT", 
    "_Comp7ShopController__comp7Controller", 
    "_Comp7ShopController__convertCategoriesToRanks", 
    "_Comp7ShopController__convertProducts", 
    "_Comp7ShopController__isResponseReadyToProcess", 
    "_Comp7ShopController__onConfigChanged", 
    "_Comp7ShopController__onNewMaxRank", 
    "_Comp7ShopController__processDiscounts", 
    "_Comp7ShopController__processShopResponse", 
    "_Comp7ShopController__requestProducts", 
    "_Comp7ShopController__resetCache", 
    "_Comp7ShopController__sendNewDiscountsForRankMessage", 
    "_Comp7ShopController__sendNewProductsForRankMessage", 
    "_Comp7ShopController__sendPurchaseErrorSystemMessage", 
    "_Comp7ShopController__setStatus", 
    "_Comp7ShopController__shopController", 
    "buyProduct", 
    "fini", 
    "getProducts", 
    "hasNewDiscounts", 
    "hasNewProducts", 
    "init", 
    "isShopEnabled", 
    "onConnected", 
    "onDisconnected", 
    "validateCachedProducts"
  ], 
  "bases": [
    "comp7.skeletons.gui.game_control.IComp7ShopController"
  ]
}

**Additional Topics:** Equipment and Consumables, User Interface, Store and Purchases

### comp7.gui.game_control.comp7_shop_controller.Comp7ShopController._Comp7ShopController__convertCategoriesToRanks

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, categories)

**Attributes and Metadata (JSON):**

{
  "owner_class": "comp7.gui.game_control.comp7_shop_controller.Comp7ShopController"
}

**Additional Topics:** Equipment and Consumables, User Interface, Store and Purchases

### comp7.gui.game_control.comp7_shop_controller.Comp7ShopController._Comp7ShopController__convertProducts

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, products, accountLimits)

**Attributes and Metadata (JSON):**

{
  "owner_class": "comp7.gui.game_control.comp7_shop_controller.Comp7ShopController"
}

**Additional Topics:** Store and Purchases, Equipment and Consumables, User Interface

### comp7.gui.game_control.comp7_shop_controller.Comp7ShopController._Comp7ShopController__isResponseReadyToProcess

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, response)

**Attributes and Metadata (JSON):**

{
  "owner_class": "comp7.gui.game_control.comp7_shop_controller.Comp7ShopController"
}

**Additional Topics:** Client-Server Communication, Equipment and Consumables, User Interface, Platform and System Integration

### comp7.gui.game_control.comp7_shop_controller.Comp7ShopController._Comp7ShopController__onConfigChanged

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "comp7.gui.game_control.comp7_shop_controller.Comp7ShopController"
}

**Additional Topics:** Equipment and Consumables, User Interface, Resources and Configuration, Store and Purchases

### comp7.gui.game_control.comp7_shop_controller.Comp7ShopController._Comp7ShopController__onNewMaxRank

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (*args, **kwargs)

**Attributes and Metadata (JSON):**

{
  "owner_class": "comp7.gui.game_control.comp7_shop_controller.Comp7ShopController"
}

**Additional Topics:** Equipment and Consumables, User Interface, Store and Purchases

### comp7.gui.game_control.comp7_shop_controller.Comp7ShopController._Comp7ShopController__processDiscounts

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, categories)

**Attributes and Metadata (JSON):**

{
  "owner_class": "comp7.gui.game_control.comp7_shop_controller.Comp7ShopController"
}

**Additional Topics:** Equipment and Consumables, User Interface, Platform and System Integration, Store and Purchases

### comp7.gui.game_control.comp7_shop_controller.Comp7ShopController._Comp7ShopController__processShopResponse

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, response)

**Attributes and Metadata (JSON):**

{
  "owner_class": "comp7.gui.game_control.comp7_shop_controller.Comp7ShopController"
}

**Additional Topics:** Client-Server Communication, Equipment and Consumables, User Interface, Platform and System Integration

### comp7.gui.game_control.comp7_shop_controller.Comp7ShopController._Comp7ShopController__requestProducts

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (*args, **kwargs)

**Attributes and Metadata (JSON):**

{
  "owner_class": "comp7.gui.game_control.comp7_shop_controller.Comp7ShopController"
}

**Additional Topics:** Store and Purchases, Client-Server Communication, Equipment and Consumables, User Interface

### comp7.gui.game_control.comp7_shop_controller.Comp7ShopController._Comp7ShopController__resetCache

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "comp7.gui.game_control.comp7_shop_controller.Comp7ShopController"
}

**Additional Topics:** Equipment and Consumables, User Interface, Store and Purchases

### comp7.gui.game_control.comp7_shop_controller.Comp7ShopController._Comp7ShopController__sendNewDiscountsForRankMessage

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "comp7.gui.game_control.comp7_shop_controller.Comp7ShopController"
}

**Additional Topics:** Equipment and Consumables, User Interface, Store and Purchases

### comp7.gui.game_control.comp7_shop_controller.Comp7ShopController._Comp7ShopController__sendNewProductsForRankMessage

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "comp7.gui.game_control.comp7_shop_controller.Comp7ShopController"
}

**Additional Topics:** Store and Purchases, Equipment and Consumables, User Interface

### comp7.gui.game_control.comp7_shop_controller.Comp7ShopController._Comp7ShopController__sendPurchaseErrorSystemMessage

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "comp7.gui.game_control.comp7_shop_controller.Comp7ShopController"
}

**Additional Topics:** Store and Purchases, Equipment and Consumables, User Interface, Platform and System Integration

### comp7.gui.game_control.comp7_shop_controller.Comp7ShopController._Comp7ShopController__setStatus

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, status)

**Attributes and Metadata (JSON):**

{
  "owner_class": "comp7.gui.game_control.comp7_shop_controller.Comp7ShopController"
}

**Additional Topics:** Equipment and Consumables, User Interface, Store and Purchases

### comp7.gui.game_control.comp7_shop_controller.Comp7ShopController.buyProduct

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (*args, **kwargs)

**Attributes and Metadata (JSON):**

{
  "owner_class": "comp7.gui.game_control.comp7_shop_controller.Comp7ShopController"
}

**Additional Topics:** Store and Purchases, Equipment and Consumables, User Interface

### comp7.gui.game_control.comp7_shop_controller.Comp7ShopController.fini

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "comp7.gui.game_control.comp7_shop_controller.Comp7ShopController"
}

**Additional Topics:** Equipment and Consumables, User Interface, Store and Purchases

### comp7.gui.game_control.comp7_shop_controller.Comp7ShopController.getProducts

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "comp7.gui.game_control.comp7_shop_controller.Comp7ShopController"
}

**Additional Topics:** Store and Purchases, Equipment and Consumables, User Interface

### comp7.gui.game_control.comp7_shop_controller.Comp7ShopController.hasNewDiscounts

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, newRank)

**Attributes and Metadata (JSON):**

{
  "owner_class": "comp7.gui.game_control.comp7_shop_controller.Comp7ShopController"
}

**Additional Topics:** Equipment and Consumables, User Interface, Store and Purchases

### comp7.gui.game_control.comp7_shop_controller.Comp7ShopController.hasNewProducts

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, rank)

**Attributes and Metadata (JSON):**

{
  "owner_class": "comp7.gui.game_control.comp7_shop_controller.Comp7ShopController"
}

**Additional Topics:** Store and Purchases, Equipment and Consumables, User Interface

### comp7.gui.game_control.comp7_shop_controller.Comp7ShopController.init

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "comp7.gui.game_control.comp7_shop_controller.Comp7ShopController"
}

**Additional Topics:** Equipment and Consumables, User Interface, Store and Purchases

### comp7.gui.game_control.comp7_shop_controller.Comp7ShopController.isShopEnabled

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "comp7.gui.game_control.comp7_shop_controller.Comp7ShopController"
}

**Additional Topics:** Equipment and Consumables, User Interface, Store and Purchases

### comp7.gui.game_control.comp7_shop_controller.Comp7ShopController.onConnected

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "comp7.gui.game_control.comp7_shop_controller.Comp7ShopController"
}

**Additional Topics:** Equipment and Consumables, User Interface, Store and Purchases

### comp7.gui.game_control.comp7_shop_controller.Comp7ShopController.onDisconnected

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "comp7.gui.game_control.comp7_shop_controller.Comp7ShopController"
}

**Additional Topics:** Equipment and Consumables, User Interface, Store and Purchases

### comp7.gui.game_control.comp7_shop_controller.Comp7ShopController.validateCachedProducts

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "comp7.gui.game_control.comp7_shop_controller.Comp7ShopController"
}

**Additional Topics:** Store and Purchases, Equipment and Consumables, User Interface, Security and Validation

### comp7.gui.game_control.comp7_shop_controller.Enum

- Type: class
- Evidence Levels: CONFIRMED

**Documentation:**

Generic enumeration.

    Derive from this class to define new enumerations.

**Attributes and Metadata (JSON):**

{
  "attribute_count": 23, 
  "attribute_names": [
    "_convert", 
    "_member_map_", 
    "_member_names_", 
    "_member_type_", 
    "_value2member_map_", 
    "name", 
    "value"
  ], 
  "bases": [
    "__builtin__.object"
  ]
}

**Additional Topics:** Equipment and Consumables, User Interface, Store and Purchases

### comp7.gui.game_control.comp7_shop_controller.Enum._convert

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "comp7.gui.game_control.comp7_shop_controller.Enum"
}

**Additional Topics:** Equipment and Consumables, User Interface, Store and Purchases

### comp7.gui.game_control.comp7_shop_controller.Enum._member_type_

- Type: method
- Evidence Levels: CONFIRMED

**Documentation:**

The most base type

**Attributes and Metadata (JSON):**

{
  "owner_class": "comp7.gui.game_control.comp7_shop_controller.Enum"
}

**Additional Topics:** Equipment and Consumables, User Interface, Store and Purchases

### comp7.gui.game_control.comp7_shop_controller.IComp7Controller

- Type: class
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "attribute_count": 75, 
  "attribute_names": [
    "activityPoints", 
    "banDuration", 
    "bans", 
    "battleModifiers", 
    "getActualSeasonNumber", 
    "getCurrentSeason", 
    "getEquipmentStartLevel", 
    "getMaxAvailableSeasonPoints", 
    "getMaxRankNumberForSeason", 
    "getPlatoonMaxRankRestriction", 
    "getPlatoonRankRestriction", 
    "getPoiEquipmentOverrides", 
    "getPreannouncedSeason", 
    "getRanksConfig", 
    "getRatingForSeason", 
    "getReceivedSeasonPoints", 
    "getRoleEquipment", 
    "getRoleEquipmentKey", 
    "getRoleEquipmentOverrides", 
    "getStatsSeasonsKeys", 
    "getViewData", 
    "getYearlyRewards", 
    "hasActiveSeason", 
    "hasEnoughReadyToFightVehicles", 
    "hasPlayableVehicle", 
    "hasSuitableVehicles", 
    "isAvailable", 
    "isBanned", 
    "isBattleModifiersAvailable", 
    "isElite", 
    "isEliteForSeason", 
    "isEnabled", 
    "isFrozen", 
    "isInPreannounceState", 
    "isModePrbActive", 
    "isOffline", 
    "isQualificationActive", 
    "isQualificationCalculationRating", 
    "isQualificationPassedInSeason", 
    "isQualificationResultsProcessing", 
    "isQualificationSquadAllowed", 
    "isSuitableVehicle", 
    "isSuperSquadEnabled", 
    "isTrainingEnabled", 
    "isVehicleBanEnabled", 
    "leaderboard", 
    "onBanUpdated", 
    "onComp7RanksConfigChanged", 
    "onComp7RewardsConfigChanged", 
    "onEntitlementsUpdateFailed", 
    "onEntitlementsUpdated", 
    "onModeConfigChanged", 
    "onNewMaxRank", 
    "onOfflineStatusUpdated", 
    "onQualificationBattlesUpdated", 
    "onQualificationStateUpdated", 
    "onRankUpdated", 
    "onSeasonPointsUpdated", 
    "onStatusTick", 
    "onStatusUpdated", 
    "preannounceSeasonId", 
    "progression", 
    "qualificationBattlesNumber", 
    "qualificationBattlesStatuses", 
    "qualificationState", 
    "rating", 
    "remainingOfferTokensNotifications", 
    "subModes", 
    "tryToShowSeasonStatistics", 
    "updateEntitlementsCache", 
    "vehicleCopiesInfo", 
    "vehicleIsAvailableForBuy", 
    "vehicleIsAvailableForRestore"
  ], 
  "bases": [
    "skeletons.gui.game_control.IGameController", 
    "skeletons.gui.game_control.ISeasonProvider"
  ]
}

**Additional Topics:** Equipment and Consumables, User Interface, Store and Purchases

### comp7.gui.game_control.comp7_shop_controller.IComp7Controller.activityPoints

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "comp7.gui.game_control.comp7_shop_controller.IComp7Controller"
}

**Additional Topics:** Equipment and Consumables, User Interface, Store and Purchases

### comp7.gui.game_control.comp7_shop_controller.IComp7Controller.banDuration

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "comp7.gui.game_control.comp7_shop_controller.IComp7Controller"
}

**Additional Topics:** Equipment and Consumables, User Interface, Store and Purchases

### comp7.gui.game_control.comp7_shop_controller.IComp7Controller.bans

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "comp7.gui.game_control.comp7_shop_controller.IComp7Controller"
}

**Additional Topics:** Equipment and Consumables, User Interface, Store and Purchases

### comp7.gui.game_control.comp7_shop_controller.IComp7Controller.battleModifiers

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "comp7.gui.game_control.comp7_shop_controller.IComp7Controller"
}

**Additional Topics:** Battle Logic, Equipment and Consumables, User Interface, Store and Purchases

### comp7.gui.game_control.comp7_shop_controller.IComp7Controller.getActualSeasonNumber

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "comp7.gui.game_control.comp7_shop_controller.IComp7Controller"
}

**Additional Topics:** Equipment and Consumables, User Interface, Store and Purchases

### comp7.gui.game_control.comp7_shop_controller.IComp7Controller.getCurrentSeason

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "comp7.gui.game_control.comp7_shop_controller.IComp7Controller"
}

**Additional Topics:** Equipment and Consumables, User Interface, Store and Purchases

### comp7.gui.game_control.comp7_shop_controller.IComp7Controller.getEquipmentStartLevel

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, roleName)

**Attributes and Metadata (JSON):**

{
  "owner_class": "comp7.gui.game_control.comp7_shop_controller.IComp7Controller"
}

**Additional Topics:** Equipment and Consumables, User Interface, Store and Purchases

### comp7.gui.game_control.comp7_shop_controller.IComp7Controller.getMaxAvailableSeasonPoints

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "comp7.gui.game_control.comp7_shop_controller.IComp7Controller"
}

**Additional Topics:** Equipment and Consumables, User Interface, Store and Purchases

### comp7.gui.game_control.comp7_shop_controller.IComp7Controller.getMaxRankNumberForSeason

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "comp7.gui.game_control.comp7_shop_controller.IComp7Controller"
}

**Additional Topics:** Equipment and Consumables, User Interface, Store and Purchases

### comp7.gui.game_control.comp7_shop_controller.IComp7Controller.getPlatoonMaxRankRestriction

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "comp7.gui.game_control.comp7_shop_controller.IComp7Controller"
}

**Additional Topics:** Equipment and Consumables, User Interface, Store and Purchases

### comp7.gui.game_control.comp7_shop_controller.IComp7Controller.getPlatoonRankRestriction

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "comp7.gui.game_control.comp7_shop_controller.IComp7Controller"
}

**Additional Topics:** Equipment and Consumables, User Interface, Store and Purchases

### comp7.gui.game_control.comp7_shop_controller.IComp7Controller.getPoiEquipmentOverrides

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, poiName)

**Attributes and Metadata (JSON):**

{
  "owner_class": "comp7.gui.game_control.comp7_shop_controller.IComp7Controller"
}

**Additional Topics:** Equipment and Consumables, User Interface, Store and Purchases

### comp7.gui.game_control.comp7_shop_controller.IComp7Controller.getPreannouncedSeason

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "comp7.gui.game_control.comp7_shop_controller.IComp7Controller"
}

**Additional Topics:** Equipment and Consumables, User Interface, Store and Purchases

### comp7.gui.game_control.comp7_shop_controller.IComp7Controller.getRanksConfig

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "comp7.gui.game_control.comp7_shop_controller.IComp7Controller"
}

**Additional Topics:** Equipment and Consumables, User Interface, Resources and Configuration, Store and Purchases

### comp7.gui.game_control.comp7_shop_controller.IComp7Controller.getRatingForSeason

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, seasonNumber)

**Attributes and Metadata (JSON):**

{
  "owner_class": "comp7.gui.game_control.comp7_shop_controller.IComp7Controller"
}

**Additional Topics:** Equipment and Consumables, User Interface, Store and Purchases

### comp7.gui.game_control.comp7_shop_controller.IComp7Controller.getReceivedSeasonPoints

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "comp7.gui.game_control.comp7_shop_controller.IComp7Controller"
}

**Additional Topics:** Equipment and Consumables, User Interface, Store and Purchases

### comp7.gui.game_control.comp7_shop_controller.IComp7Controller.getRoleEquipment

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, roleName)

**Attributes and Metadata (JSON):**

{
  "owner_class": "comp7.gui.game_control.comp7_shop_controller.IComp7Controller"
}

**Additional Topics:** Equipment and Consumables, User Interface, Store and Purchases

### comp7.gui.game_control.comp7_shop_controller.IComp7Controller.getRoleEquipmentKey

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, vehType)

**Attributes and Metadata (JSON):**

{
  "owner_class": "comp7.gui.game_control.comp7_shop_controller.IComp7Controller"
}

**Additional Topics:** Equipment and Consumables, User Interface, Store and Purchases

### comp7.gui.game_control.comp7_shop_controller.IComp7Controller.getRoleEquipmentOverrides

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, roleName)

**Attributes and Metadata (JSON):**

{
  "owner_class": "comp7.gui.game_control.comp7_shop_controller.IComp7Controller"
}

**Additional Topics:** Equipment and Consumables, User Interface, Store and Purchases

### comp7.gui.game_control.comp7_shop_controller.IComp7Controller.getStatsSeasonsKeys

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "comp7.gui.game_control.comp7_shop_controller.IComp7Controller"
}

**Additional Topics:** Equipment and Consumables, User Interface, Store and Purchases

### comp7.gui.game_control.comp7_shop_controller.IComp7Controller.getViewData

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, viewAlias)

**Attributes and Metadata (JSON):**

{
  "owner_class": "comp7.gui.game_control.comp7_shop_controller.IComp7Controller"
}

**Additional Topics:** User Interface, Equipment and Consumables, Store and Purchases

### comp7.gui.game_control.comp7_shop_controller.IComp7Controller.getYearlyRewards

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "comp7.gui.game_control.comp7_shop_controller.IComp7Controller"
}

**Additional Topics:** Equipment and Consumables, User Interface, Progression and Economy, Store and Purchases

### comp7.gui.game_control.comp7_shop_controller.IComp7Controller.hasActiveSeason

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "comp7.gui.game_control.comp7_shop_controller.IComp7Controller"
}

**Additional Topics:** Equipment and Consumables, User Interface, Store and Purchases

### comp7.gui.game_control.comp7_shop_controller.IComp7Controller.hasEnoughReadyToFightVehicles

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "comp7.gui.game_control.comp7_shop_controller.IComp7Controller"
}

**Additional Topics:** Equipment and Consumables, User Interface, Store and Purchases, Vehicles

### comp7.gui.game_control.comp7_shop_controller.IComp7Controller.hasPlayableVehicle

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "comp7.gui.game_control.comp7_shop_controller.IComp7Controller"
}

**Additional Topics:** Equipment and Consumables, User Interface, Store and Purchases, Vehicles

### comp7.gui.game_control.comp7_shop_controller.IComp7Controller.hasSuitableVehicles

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "comp7.gui.game_control.comp7_shop_controller.IComp7Controller"
}

**Additional Topics:** Equipment and Consumables, User Interface, Store and Purchases, Vehicles

### comp7.gui.game_control.comp7_shop_controller.IComp7Controller.isAvailable

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "comp7.gui.game_control.comp7_shop_controller.IComp7Controller"
}

**Additional Topics:** Equipment and Consumables, User Interface, Store and Purchases

### comp7.gui.game_control.comp7_shop_controller.IComp7Controller.isBanned

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "comp7.gui.game_control.comp7_shop_controller.IComp7Controller"
}

**Additional Topics:** Equipment and Consumables, User Interface, Store and Purchases

### comp7.gui.game_control.comp7_shop_controller.IComp7Controller.isBattleModifiersAvailable

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "comp7.gui.game_control.comp7_shop_controller.IComp7Controller"
}

**Additional Topics:** Battle Logic, Equipment and Consumables, User Interface, Store and Purchases

### comp7.gui.game_control.comp7_shop_controller.IComp7Controller.isElite

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "comp7.gui.game_control.comp7_shop_controller.IComp7Controller"
}

**Additional Topics:** Equipment and Consumables, User Interface, Store and Purchases

### comp7.gui.game_control.comp7_shop_controller.IComp7Controller.isEliteForSeason

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "comp7.gui.game_control.comp7_shop_controller.IComp7Controller"
}

**Additional Topics:** Equipment and Consumables, User Interface, Store and Purchases

### comp7.gui.game_control.comp7_shop_controller.IComp7Controller.isEnabled

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "comp7.gui.game_control.comp7_shop_controller.IComp7Controller"
}

**Additional Topics:** Equipment and Consumables, User Interface, Store and Purchases

### comp7.gui.game_control.comp7_shop_controller.IComp7Controller.isFrozen

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "comp7.gui.game_control.comp7_shop_controller.IComp7Controller"
}

**Additional Topics:** Equipment and Consumables, User Interface, Store and Purchases

### comp7.gui.game_control.comp7_shop_controller.IComp7Controller.isInPreannounceState

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "comp7.gui.game_control.comp7_shop_controller.IComp7Controller"
}

**Additional Topics:** Equipment and Consumables, User Interface, Store and Purchases

### comp7.gui.game_control.comp7_shop_controller.IComp7Controller.isModePrbActive

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "comp7.gui.game_control.comp7_shop_controller.IComp7Controller"
}

**Additional Topics:** Battle Modes and Scenarios, Equipment and Consumables, User Interface, Store and Purchases

### comp7.gui.game_control.comp7_shop_controller.IComp7Controller.isOffline

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "comp7.gui.game_control.comp7_shop_controller.IComp7Controller"
}

**Additional Topics:** Equipment and Consumables, User Interface, Store and Purchases

### comp7.gui.game_control.comp7_shop_controller.IComp7Controller.isQualificationActive

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "comp7.gui.game_control.comp7_shop_controller.IComp7Controller"
}

**Additional Topics:** Crew and Skills, Equipment and Consumables, User Interface, Store and Purchases

### comp7.gui.game_control.comp7_shop_controller.IComp7Controller.isQualificationCalculationRating

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "comp7.gui.game_control.comp7_shop_controller.IComp7Controller"
}

**Additional Topics:** Crew and Skills, Equipment and Consumables, User Interface, Store and Purchases

### comp7.gui.game_control.comp7_shop_controller.IComp7Controller.isQualificationPassedInSeason

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, seasonNumber)

**Attributes and Metadata (JSON):**

{
  "owner_class": "comp7.gui.game_control.comp7_shop_controller.IComp7Controller"
}

**Additional Topics:** Crew and Skills, Equipment and Consumables, User Interface, Store and Purchases

### comp7.gui.game_control.comp7_shop_controller.IComp7Controller.isQualificationResultsProcessing

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "comp7.gui.game_control.comp7_shop_controller.IComp7Controller"
}

**Additional Topics:** Crew and Skills, Equipment and Consumables, User Interface, Platform and System Integration

### comp7.gui.game_control.comp7_shop_controller.IComp7Controller.isQualificationSquadAllowed

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "comp7.gui.game_control.comp7_shop_controller.IComp7Controller"
}

**Additional Topics:** Crew and Skills, Equipment and Consumables, User Interface, Store and Purchases

### comp7.gui.game_control.comp7_shop_controller.IComp7Controller.isSuitableVehicle

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, vehicle)

**Attributes and Metadata (JSON):**

{
  "owner_class": "comp7.gui.game_control.comp7_shop_controller.IComp7Controller"
}

**Additional Topics:** Equipment and Consumables, User Interface, Store and Purchases, Vehicles

### comp7.gui.game_control.comp7_shop_controller.IComp7Controller.isSuperSquadEnabled

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "comp7.gui.game_control.comp7_shop_controller.IComp7Controller"
}

**Additional Topics:** Equipment and Consumables, User Interface, Store and Purchases

### comp7.gui.game_control.comp7_shop_controller.IComp7Controller.isTrainingEnabled

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "comp7.gui.game_control.comp7_shop_controller.IComp7Controller"
}

**Additional Topics:** Battle Modes and Scenarios, Equipment and Consumables, User Interface, Store and Purchases

### comp7.gui.game_control.comp7_shop_controller.IComp7Controller.isVehicleBanEnabled

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "comp7.gui.game_control.comp7_shop_controller.IComp7Controller"
}

**Additional Topics:** Equipment and Consumables, User Interface, Store and Purchases, Vehicles

### comp7.gui.game_control.comp7_shop_controller.IComp7Controller.leaderboard

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "comp7.gui.game_control.comp7_shop_controller.IComp7Controller"
}

**Additional Topics:** Equipment and Consumables, User Interface, Store and Purchases

### comp7.gui.game_control.comp7_shop_controller.IComp7Controller.preannounceSeasonId

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "comp7.gui.game_control.comp7_shop_controller.IComp7Controller"
}

**Additional Topics:** Equipment and Consumables, User Interface, Store and Purchases

### comp7.gui.game_control.comp7_shop_controller.IComp7Controller.progression

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "comp7.gui.game_control.comp7_shop_controller.IComp7Controller"
}

**Additional Topics:** Equipment and Consumables, User Interface, Progression and Economy, Store and Purchases

### comp7.gui.game_control.comp7_shop_controller.IComp7Controller.qualificationBattlesNumber

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "comp7.gui.game_control.comp7_shop_controller.IComp7Controller"
}

**Additional Topics:** Battle Logic, Crew and Skills, Equipment and Consumables, User Interface

### comp7.gui.game_control.comp7_shop_controller.IComp7Controller.qualificationBattlesStatuses

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "comp7.gui.game_control.comp7_shop_controller.IComp7Controller"
}

**Additional Topics:** Battle Logic, Crew and Skills, Equipment and Consumables, User Interface

### comp7.gui.game_control.comp7_shop_controller.IComp7Controller.qualificationState

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "comp7.gui.game_control.comp7_shop_controller.IComp7Controller"
}

**Additional Topics:** Crew and Skills, Equipment and Consumables, User Interface, Store and Purchases

### comp7.gui.game_control.comp7_shop_controller.IComp7Controller.rating

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "comp7.gui.game_control.comp7_shop_controller.IComp7Controller"
}

**Additional Topics:** Equipment and Consumables, User Interface, Store and Purchases

### comp7.gui.game_control.comp7_shop_controller.IComp7Controller.remainingOfferTokensNotifications

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "comp7.gui.game_control.comp7_shop_controller.IComp7Controller"
}

**Additional Topics:** Store and Purchases, Equipment and Consumables, User Interface, Social Features and Communication

### comp7.gui.game_control.comp7_shop_controller.IComp7Controller.subModes

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "comp7.gui.game_control.comp7_shop_controller.IComp7Controller"
}

**Additional Topics:** Battle Modes and Scenarios, Equipment and Consumables, User Interface, Store and Purchases

### comp7.gui.game_control.comp7_shop_controller.IComp7Controller.tryToShowSeasonStatistics

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "comp7.gui.game_control.comp7_shop_controller.IComp7Controller"
}

**Additional Topics:** Statistics and Analytics, Equipment and Consumables, User Interface, Store and Purchases

### comp7.gui.game_control.comp7_shop_controller.IComp7Controller.updateEntitlementsCache

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "comp7.gui.game_control.comp7_shop_controller.IComp7Controller"
}

**Additional Topics:** Equipment and Consumables, User Interface, Store and Purchases

### comp7.gui.game_control.comp7_shop_controller.IComp7Controller.vehicleCopiesInfo

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "comp7.gui.game_control.comp7_shop_controller.IComp7Controller"
}

**Additional Topics:** Equipment and Consumables, User Interface, Store and Purchases, Vehicles

### comp7.gui.game_control.comp7_shop_controller.IComp7Controller.vehicleIsAvailableForBuy

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "comp7.gui.game_control.comp7_shop_controller.IComp7Controller"
}

**Additional Topics:** Equipment and Consumables, User Interface, Store and Purchases, Vehicles

### comp7.gui.game_control.comp7_shop_controller.IComp7Controller.vehicleIsAvailableForRestore

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "comp7.gui.game_control.comp7_shop_controller.IComp7Controller"
}

**Additional Topics:** Store and Purchases, Equipment and Consumables, User Interface, Vehicles

### comp7.gui.game_control.comp7_shop_controller.IComp7ShopController

- Type: class
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "attribute_count": 10, 
  "attribute_names": [
    "buyProduct", 
    "getProducts", 
    "hasNewDiscounts", 
    "hasNewProducts", 
    "isShopEnabled", 
    "onDataUpdated", 
    "onShopStateChanged", 
    "validateCachedProducts"
  ], 
  "bases": [
    "skeletons.gui.game_control.IGameController"
  ]
}

**Additional Topics:** Equipment and Consumables, User Interface, Store and Purchases

### comp7.gui.game_control.comp7_shop_controller.IComp7ShopController.buyProduct

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, productCode)

**Attributes and Metadata (JSON):**

{
  "owner_class": "comp7.gui.game_control.comp7_shop_controller.IComp7ShopController"
}

**Additional Topics:** Store and Purchases, Equipment and Consumables, User Interface

### comp7.gui.game_control.comp7_shop_controller.IComp7ShopController.getProducts

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "comp7.gui.game_control.comp7_shop_controller.IComp7ShopController"
}

**Additional Topics:** Store and Purchases, Equipment and Consumables, User Interface

### comp7.gui.game_control.comp7_shop_controller.IComp7ShopController.hasNewDiscounts

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, newRank)

**Attributes and Metadata (JSON):**

{
  "owner_class": "comp7.gui.game_control.comp7_shop_controller.IComp7ShopController"
}

**Additional Topics:** Equipment and Consumables, User Interface, Store and Purchases

### comp7.gui.game_control.comp7_shop_controller.IComp7ShopController.hasNewProducts

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, rank)

**Attributes and Metadata (JSON):**

{
  "owner_class": "comp7.gui.game_control.comp7_shop_controller.IComp7ShopController"
}

**Additional Topics:** Store and Purchases, Equipment and Consumables, User Interface

### comp7.gui.game_control.comp7_shop_controller.IComp7ShopController.isShopEnabled

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "comp7.gui.game_control.comp7_shop_controller.IComp7ShopController"
}

**Additional Topics:** Equipment and Consumables, User Interface, Store and Purchases

### comp7.gui.game_control.comp7_shop_controller.IComp7ShopController.validateCachedProducts

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "comp7.gui.game_control.comp7_shop_controller.IComp7ShopController"
}

**Additional Topics:** Store and Purchases, Equipment and Consumables, User Interface, Security and Validation

### comp7.gui.game_control.comp7_shop_controller.IWotShopController

- Type: class
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "attribute_count": 2, 
  "attribute_names": [], 
  "bases": [
    "gui.wgcg.wot_shop.controller.IShopController"
  ]
}

**Additional Topics:** Equipment and Consumables, User Interface, Store and Purchases

### comp7.gui.game_control.comp7_shop_controller.R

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

### comp7.gui.game_control.comp7_shop_controller.Rank

- Type: class
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "attribute_count": 24, 
  "attribute_names": [
    "FIFTH", 
    "FIRST", 
    "FOURTH", 
    "SECOND", 
    "SIXTH", 
    "THIRD", 
    "_member_map_", 
    "_member_names_", 
    "_member_type_", 
    "_value2member_map_"
  ], 
  "bases": [
    "enum.IntEnum"
  ]
}

**Additional Topics:** Equipment and Consumables, User Interface, Store and Purchases

### comp7.gui.game_control.comp7_shop_controller.Rank._member_type_

- Type: method
- Evidence Levels: CONFIRMED

**Documentation:**

int(x=0) -> int or long
int(x, base=10) -> int or long

Convert a number or string to an integer, or return 0 if no arguments
are given.  If x is floating point, the conversion truncates towards zero.
If x is outside the integer range, the function returns a long instead.

If x is not a number or if base is given, then x must be a string or
Unicode object representing an integer literal in the given base.  The
literal can be preceded by '+' or '-' and be surrounded by whitespace.
The base defaults to 10.  Valid bases are 0 and 2-36.  Base 0 means to
interpret the base from the string as an integer literal.
>>> int('0b100', base=0)
4

**Attributes and Metadata (JSON):**

{
  "owner_class": "comp7.gui.game_control.comp7_shop_controller.Rank"
}

**Additional Topics:** Equipment and Consumables, User Interface, Localization and Text, Store and Purchases

### comp7.gui.game_control.comp7_shop_controller.ResponseData

- Type: class
- Evidence Levels: CONFIRMED

**Documentation:**

ResponseData(status, products, accountLimits, categories)

**Attributes and Metadata (JSON):**

{
  "attribute_count": 16, 
  "attribute_names": [
    "_asdict", 
    "_fields", 
    "_make", 
    "_replace", 
    "accountLimits", 
    "categories", 
    "products", 
    "status"
  ], 
  "bases": [
    "__builtin__.tuple"
  ]
}

**Additional Topics:** Store and Purchases, Client-Server Communication, Equipment and Consumables, User Interface

### comp7.gui.game_control.comp7_shop_controller.ResponseData._asdict

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (t)

**Attributes and Metadata (JSON):**

{
  "owner_class": "comp7.gui.game_control.comp7_shop_controller.ResponseData"
}

**Additional Topics:** Client-Server Communication, Equipment and Consumables, User Interface, Store and Purchases

### comp7.gui.game_control.comp7_shop_controller.ResponseData._make

- Type: method
- Evidence Levels: CONFIRMED

**Documentation:**

Make a new ResponseData object from a sequence or iterable

**Attributes and Metadata (JSON):**

{
  "owner_class": "comp7.gui.game_control.comp7_shop_controller.ResponseData"
}

**Additional Topics:** Client-Server Communication, Equipment and Consumables, User Interface, Store and Purchases

### comp7.gui.game_control.comp7_shop_controller.ResponseData._replace

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (_self, **kwds)

**Documentation:**

Return a new ResponseData object replacing specified fields with new values

**Attributes and Metadata (JSON):**

{
  "owner_class": "comp7.gui.game_control.comp7_shop_controller.ResponseData"
}

**Additional Topics:** Client-Server Communication, Equipment and Consumables, User Interface, Store and Purchases

### comp7.gui.game_control.comp7_shop_controller.ResponseData.accountLimits

- Type: property
- Evidence Levels: CONFIRMED

**Documentation:**

Alias for field number 2

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "comp7.gui.game_control.comp7_shop_controller.ResponseData"
}

**Additional Topics:** Client-Server Communication, Equipment and Consumables, User Interface, Store and Purchases

### comp7.gui.game_control.comp7_shop_controller.ResponseData.categories

- Type: property
- Evidence Levels: CONFIRMED

**Documentation:**

Alias for field number 3

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "comp7.gui.game_control.comp7_shop_controller.ResponseData"
}

**Additional Topics:** Client-Server Communication, Equipment and Consumables, User Interface, Store and Purchases

### comp7.gui.game_control.comp7_shop_controller.ResponseData.products

- Type: property
- Evidence Levels: CONFIRMED

**Documentation:**

Alias for field number 1

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "comp7.gui.game_control.comp7_shop_controller.ResponseData"
}

**Additional Topics:** Store and Purchases, Client-Server Communication, Equipment and Consumables, User Interface

### comp7.gui.game_control.comp7_shop_controller.ResponseData.status

- Type: property
- Evidence Levels: CONFIRMED

**Documentation:**

Alias for field number 0

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "comp7.gui.game_control.comp7_shop_controller.ResponseData"
}

**Additional Topics:** Client-Server Communication, Equipment and Consumables, User Interface, Store and Purchases

### comp7.gui.game_control.comp7_shop_controller.ResponseStatus

- Type: class
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "attribute_count": 15, 
  "attribute_names": [
    "FAILED", 
    "FAILED_BY_TIMEOUT", 
    "PROCESSED", 
    "UNDEFINED", 
    "_member_map_", 
    "_member_names_", 
    "_member_type_", 
    "_value2member_map_"
  ], 
  "bases": [
    "enum.Enum"
  ]
}

**Additional Topics:** Client-Server Communication, Equipment and Consumables, User Interface, Store and Purchases

### comp7.gui.game_control.comp7_shop_controller.ResponseStatus._member_type_

- Type: method
- Evidence Levels: CONFIRMED

**Documentation:**

The most base type

**Attributes and Metadata (JSON):**

{
  "owner_class": "comp7.gui.game_control.comp7_shop_controller.ResponseStatus"
}

**Additional Topics:** Client-Server Communication, Equipment and Consumables, User Interface, Store and Purchases

### comp7.gui.game_control.comp7_shop_controller.ShopControllerStatus

- Type: class
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "attribute_count": 15, 
  "attribute_names": [
    "DATA_READY", 
    "ERROR", 
    "IDLE", 
    "PENDING", 
    "_member_map_", 
    "_member_names_", 
    "_member_type_", 
    "_value2member_map_"
  ], 
  "bases": [
    "enum.Enum"
  ]
}

**Additional Topics:** Equipment and Consumables, User Interface, Store and Purchases

### comp7.gui.game_control.comp7_shop_controller.ShopControllerStatus._member_type_

- Type: method
- Evidence Levels: CONFIRMED

**Documentation:**

The most base type

**Attributes and Metadata (JSON):**

{
  "owner_class": "comp7.gui.game_control.comp7_shop_controller.ShopControllerStatus"
}

**Additional Topics:** Equipment and Consumables, User Interface, Store and Purchases

### comp7.gui.game_control.comp7_shop_controller.ShopPageProductInfo

- Type: class
- Evidence Levels: CONFIRMED

**Documentation:**

_ShopPageProductInfo(code, description, rank, category, purchasable, entitlements, currencyName, originalPrice, discountPrice, limitedQuantity, limitsPurchaseAllowed, discounts)

**Attributes and Metadata (JSON):**

{
  "attribute_count": 24, 
  "attribute_names": [
    "_asdict", 
    "_fields", 
    "_make", 
    "_replace", 
    "category", 
    "code", 
    "currencyName", 
    "description", 
    "discountPrice", 
    "discounts", 
    "entitlements", 
    "limitedQuantity", 
    "limitsPurchaseAllowed", 
    "originalPrice", 
    "purchasable", 
    "rank"
  ], 
  "bases": [
    "__builtin__.tuple"
  ]
}

**Additional Topics:** Store and Purchases

### comp7.gui.game_control.comp7_shop_controller.ShopPageProductInfo._asdict

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (t)

**Attributes and Metadata (JSON):**

{
  "owner_class": "comp7.gui.game_control.comp7_shop_controller.ShopPageProductInfo"
}

**Additional Topics:** Store and Purchases, Equipment and Consumables, User Interface

### comp7.gui.game_control.comp7_shop_controller.ShopPageProductInfo._make

- Type: method
- Evidence Levels: CONFIRMED

**Documentation:**

Make a new _ShopPageProductInfo object from a sequence or iterable

**Attributes and Metadata (JSON):**

{
  "owner_class": "comp7.gui.game_control.comp7_shop_controller.ShopPageProductInfo"
}

**Additional Topics:** Store and Purchases, Equipment and Consumables, User Interface

### comp7.gui.game_control.comp7_shop_controller.ShopPageProductInfo._replace

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (_self, **kwds)

**Documentation:**

Return a new _ShopPageProductInfo object replacing specified fields with new values

**Attributes and Metadata (JSON):**

{
  "owner_class": "comp7.gui.game_control.comp7_shop_controller.ShopPageProductInfo"
}

**Additional Topics:** Store and Purchases, Equipment and Consumables, User Interface

### comp7.gui.game_control.comp7_shop_controller.ShopPageProductInfo.category

- Type: property
- Evidence Levels: CONFIRMED

**Documentation:**

Alias for field number 3

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "comp7.gui.game_control.comp7_shop_controller.ShopPageProductInfo"
}

**Additional Topics:** Store and Purchases, Equipment and Consumables, User Interface

### comp7.gui.game_control.comp7_shop_controller.ShopPageProductInfo.code

- Type: property
- Evidence Levels: CONFIRMED

**Documentation:**

Alias for field number 0

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "comp7.gui.game_control.comp7_shop_controller.ShopPageProductInfo"
}

**Additional Topics:** Store and Purchases, Equipment and Consumables, User Interface

### comp7.gui.game_control.comp7_shop_controller.ShopPageProductInfo.currencyName

- Type: property
- Evidence Levels: CONFIRMED

**Documentation:**

Alias for field number 6

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "comp7.gui.game_control.comp7_shop_controller.ShopPageProductInfo"
}

**Additional Topics:** Store and Purchases, Equipment and Consumables, User Interface, Progression and Economy

### comp7.gui.game_control.comp7_shop_controller.ShopPageProductInfo.description

- Type: property
- Evidence Levels: CONFIRMED

**Documentation:**

Alias for field number 1

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "comp7.gui.game_control.comp7_shop_controller.ShopPageProductInfo"
}

**Additional Topics:** Store and Purchases, Equipment and Consumables, User Interface

### comp7.gui.game_control.comp7_shop_controller.ShopPageProductInfo.discountPrice

- Type: property
- Evidence Levels: CONFIRMED

**Documentation:**

Alias for field number 8

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "comp7.gui.game_control.comp7_shop_controller.ShopPageProductInfo"
}

**Additional Topics:** Store and Purchases, Equipment and Consumables, User Interface

### comp7.gui.game_control.comp7_shop_controller.ShopPageProductInfo.discounts

- Type: property
- Evidence Levels: CONFIRMED

**Documentation:**

Alias for field number 11

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "comp7.gui.game_control.comp7_shop_controller.ShopPageProductInfo"
}

**Additional Topics:** Store and Purchases, Equipment and Consumables, User Interface

### comp7.gui.game_control.comp7_shop_controller.ShopPageProductInfo.entitlements

- Type: property
- Evidence Levels: CONFIRMED

**Documentation:**

Alias for field number 5

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "comp7.gui.game_control.comp7_shop_controller.ShopPageProductInfo"
}

**Additional Topics:** Store and Purchases, Equipment and Consumables, User Interface

### comp7.gui.game_control.comp7_shop_controller.ShopPageProductInfo.limitedQuantity

- Type: property
- Evidence Levels: CONFIRMED

**Documentation:**

Alias for field number 9

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "comp7.gui.game_control.comp7_shop_controller.ShopPageProductInfo"
}

**Additional Topics:** Store and Purchases, Equipment and Consumables, User Interface

### comp7.gui.game_control.comp7_shop_controller.ShopPageProductInfo.limitsPurchaseAllowed

- Type: property
- Evidence Levels: CONFIRMED

**Documentation:**

Alias for field number 10

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "comp7.gui.game_control.comp7_shop_controller.ShopPageProductInfo"
}

**Additional Topics:** Store and Purchases

### comp7.gui.game_control.comp7_shop_controller.ShopPageProductInfo.originalPrice

- Type: property
- Evidence Levels: CONFIRMED

**Documentation:**

Alias for field number 7

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "comp7.gui.game_control.comp7_shop_controller.ShopPageProductInfo"
}

**Additional Topics:** Store and Purchases, Equipment and Consumables, User Interface

### comp7.gui.game_control.comp7_shop_controller.ShopPageProductInfo.purchasable

- Type: property
- Evidence Levels: CONFIRMED

**Documentation:**

Alias for field number 4

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "comp7.gui.game_control.comp7_shop_controller.ShopPageProductInfo"
}

**Additional Topics:** Store and Purchases, Equipment and Consumables, User Interface

### comp7.gui.game_control.comp7_shop_controller.ShopPageProductInfo.rank

- Type: property
- Evidence Levels: CONFIRMED

**Documentation:**

Alias for field number 2

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "comp7.gui.game_control.comp7_shop_controller.ShopPageProductInfo"
}

**Additional Topics:** Store and Purchases, Equipment and Consumables, User Interface

### comp7.gui.game_control.comp7_shop_controller.WotShopPrice

- Type: class
- Evidence Levels: CONFIRMED

**Documentation:**

WotShopPrice(currency, value)

**Attributes and Metadata (JSON):**

{
  "attribute_count": 14, 
  "attribute_names": [
    "_asdict", 
    "_fields", 
    "_make", 
    "_replace", 
    "currency", 
    "value"
  ], 
  "bases": [
    "__builtin__.tuple"
  ]
}

**Additional Topics:** Equipment and Consumables, User Interface, Progression and Economy, Store and Purchases

### comp7.gui.game_control.comp7_shop_controller.WotShopPrice._asdict

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (t)

**Attributes and Metadata (JSON):**

{
  "owner_class": "comp7.gui.game_control.comp7_shop_controller.WotShopPrice"
}

**Additional Topics:** Equipment and Consumables, User Interface, Store and Purchases

### comp7.gui.game_control.comp7_shop_controller.WotShopPrice._make

- Type: method
- Evidence Levels: CONFIRMED

**Documentation:**

Make a new WotShopPrice object from a sequence or iterable

**Attributes and Metadata (JSON):**

{
  "owner_class": "comp7.gui.game_control.comp7_shop_controller.WotShopPrice"
}

**Additional Topics:** Equipment and Consumables, User Interface, Store and Purchases

### comp7.gui.game_control.comp7_shop_controller.WotShopPrice._replace

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (_self, **kwds)

**Documentation:**

Return a new WotShopPrice object replacing specified fields with new values

**Attributes and Metadata (JSON):**

{
  "owner_class": "comp7.gui.game_control.comp7_shop_controller.WotShopPrice"
}

**Additional Topics:** Equipment and Consumables, User Interface, Store and Purchases

### comp7.gui.game_control.comp7_shop_controller.WotShopPrice.currency

- Type: property
- Evidence Levels: CONFIRMED

**Documentation:**

Alias for field number 0

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "comp7.gui.game_control.comp7_shop_controller.WotShopPrice"
}

**Additional Topics:** Equipment and Consumables, User Interface, Progression and Economy, Store and Purchases

### comp7.gui.game_control.comp7_shop_controller.WotShopPrice.value

- Type: property
- Evidence Levels: CONFIRMED

**Documentation:**

Alias for field number 1

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "comp7.gui.game_control.comp7_shop_controller.WotShopPrice"
}

**Additional Topics:** Equipment and Consumables, User Interface, Store and Purchases

### comp7.gui.game_control.comp7_shop_controller._logger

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
      "type": "logging.RootLogger"
    }, 
    {
      "name": "level", 
      "type": "__builtin__.int"
    }
  ], 
  "class": "BWLogging.BWLogger"
}

**Additional Topics:** Equipment and Consumables, User Interface, Logging and Diagnostics, Store and Purchases

### comp7.gui.game_control.comp7_shop_controller.findFirst

- Type: function
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "callable": true
}

**Additional Topics:** Equipment and Consumables, User Interface, Store and Purchases

### comp7.gui.game_control.comp7_shop_controller.namedtuple

- Type: function
- Evidence Levels: CONFIRMED
- Signature: (*args, **kwargs)

**Attributes and Metadata (JSON):**

{
  "callable": true
}

**Additional Topics:** Equipment and Consumables, User Interface, Store and Purchases

### comp7.gui.game_control.comp7_shop_controller.pushMessage

- Type: function
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "callable": true
}

**Additional Topics:** Equipment and Consumables, User Interface, Store and Purchases

### comp7.gui.game_control.comp7_shop_controller.viewitems

- Type: function
- Evidence Levels: CONFIRMED
- Signature: (obj, **kwargs)

**Attributes and Metadata (JSON):**

{
  "callable": true
}

**Additional Topics:** User Interface, Equipment and Consumables, Store and Purchases

### comp7.gui.game_control.comp7_shop_controller.wg_async

- Type: function
- Evidence Levels: CONFIRMED
- Signature: (func)

**Attributes and Metadata (JSON):**

{
  "callable": true
}

**Additional Topics:** Client-Server Communication, Equipment and Consumables, User Interface, Store and Purchases

### comp7.gui.game_control.comp7_shop_controller.wg_await

- Type: function
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "callable": true
}

**Additional Topics:** Equipment and Consumables, User Interface, Store and Purchases

## Relationships

- comp7.gui.game_control.comp7_shop_controller.IComp7ShopController - **INHERITS** -> skeletons.gui.game_control.IGameController (Runtime class __bases__)
- comp7.gui.game_control.comp7_shop_controller.IComp7ShopController - **DECLARES_METHOD** -> comp7.gui.game_control.comp7_shop_controller.IComp7ShopController.validateCachedProducts (Runtime class dictionary)
- comp7.gui.game_control.comp7_shop_controller.IComp7ShopController - **DECLARES_METHOD** -> comp7.gui.game_control.comp7_shop_controller.IComp7ShopController.buyProduct (Runtime class dictionary)
- comp7.gui.game_control.comp7_shop_controller.IComp7ShopController - **DECLARES_METHOD** -> comp7.gui.game_control.comp7_shop_controller.IComp7ShopController.hasNewProducts (Runtime class dictionary)
- comp7.gui.game_control.comp7_shop_controller.IComp7ShopController - **DECLARES_PROPERTY** -> comp7.gui.game_control.comp7_shop_controller.IComp7ShopController.isShopEnabled (Runtime property descriptor)
- comp7.gui.game_control.comp7_shop_controller.IComp7ShopController - **DECLARES_METHOD** -> comp7.gui.game_control.comp7_shop_controller.IComp7ShopController.getProducts (Runtime class dictionary)
- comp7.gui.game_control.comp7_shop_controller.IComp7ShopController - **DECLARES_METHOD** -> comp7.gui.game_control.comp7_shop_controller.IComp7ShopController.hasNewDiscounts (Runtime class dictionary)
- comp7.gui.game_control.comp7_shop_controller.AsyncReturn - **INHERITS** -> exceptions.StopIteration (Runtime class __bases__)
- comp7.gui.game_control.comp7_shop_controller.ResponseData - **INHERITS** -> __builtin__.tuple (Runtime class __bases__)
- comp7.gui.game_control.comp7_shop_controller.ResponseData - **DECLARES_PROPERTY** -> comp7.gui.game_control.comp7_shop_controller.ResponseData.status (Runtime property descriptor)
- comp7.gui.game_control.comp7_shop_controller.ResponseData - **DECLARES_PROPERTY** -> comp7.gui.game_control.comp7_shop_controller.ResponseData.accountLimits (Runtime property descriptor)
- comp7.gui.game_control.comp7_shop_controller.ResponseData - **DECLARES_METHOD** -> comp7.gui.game_control.comp7_shop_controller.ResponseData._make (Runtime class dictionary)
- comp7.gui.game_control.comp7_shop_controller.ResponseData - **DECLARES_METHOD** -> comp7.gui.game_control.comp7_shop_controller.ResponseData._replace (Runtime class dictionary)
- comp7.gui.game_control.comp7_shop_controller.ResponseData - **DECLARES_METHOD** -> comp7.gui.game_control.comp7_shop_controller.ResponseData._asdict (Runtime class dictionary)
- comp7.gui.game_control.comp7_shop_controller.ResponseData - **DECLARES_PROPERTY** -> comp7.gui.game_control.comp7_shop_controller.ResponseData.categories (Runtime property descriptor)
- comp7.gui.game_control.comp7_shop_controller.ResponseData - **DECLARES_PROPERTY** -> comp7.gui.game_control.comp7_shop_controller.ResponseData.products (Runtime property descriptor)
- comp7.gui.game_control.comp7_shop_controller - **EXPOSES_RUNTIME_INSTANCE** -> BWLogging.BWLogger (Instance found in module global namespace)
- comp7.gui.game_control.comp7_shop_controller.ShopPageProductInfo - **INHERITS** -> __builtin__.tuple (Runtime class __bases__)
- comp7.gui.game_control.comp7_shop_controller.ShopPageProductInfo - **DECLARES_PROPERTY** -> comp7.gui.game_control.comp7_shop_controller.ShopPageProductInfo.discountPrice (Runtime property descriptor)
- comp7.gui.game_control.comp7_shop_controller.ShopPageProductInfo - **DECLARES_PROPERTY** -> comp7.gui.game_control.comp7_shop_controller.ShopPageProductInfo.code (Runtime property descriptor)
- comp7.gui.game_control.comp7_shop_controller.ShopPageProductInfo - **DECLARES_PROPERTY** -> comp7.gui.game_control.comp7_shop_controller.ShopPageProductInfo.description (Runtime property descriptor)
- comp7.gui.game_control.comp7_shop_controller.ShopPageProductInfo - **DECLARES_METHOD** -> comp7.gui.game_control.comp7_shop_controller.ShopPageProductInfo._make (Runtime class dictionary)
- comp7.gui.game_control.comp7_shop_controller.ShopPageProductInfo - **DECLARES_PROPERTY** -> comp7.gui.game_control.comp7_shop_controller.ShopPageProductInfo.limitsPurchaseAllowed (Runtime property descriptor)
- comp7.gui.game_control.comp7_shop_controller.ShopPageProductInfo - **DECLARES_PROPERTY** -> comp7.gui.game_control.comp7_shop_controller.ShopPageProductInfo.rank (Runtime property descriptor)
- comp7.gui.game_control.comp7_shop_controller.ShopPageProductInfo - **DECLARES_METHOD** -> comp7.gui.game_control.comp7_shop_controller.ShopPageProductInfo._replace (Runtime class dictionary)
- comp7.gui.game_control.comp7_shop_controller.ShopPageProductInfo - **DECLARES_METHOD** -> comp7.gui.game_control.comp7_shop_controller.ShopPageProductInfo._asdict (Runtime class dictionary)
- comp7.gui.game_control.comp7_shop_controller.ShopPageProductInfo - **DECLARES_PROPERTY** -> comp7.gui.game_control.comp7_shop_controller.ShopPageProductInfo.originalPrice (Runtime property descriptor)
- comp7.gui.game_control.comp7_shop_controller.ShopPageProductInfo - **DECLARES_PROPERTY** -> comp7.gui.game_control.comp7_shop_controller.ShopPageProductInfo.currencyName (Runtime property descriptor)
- comp7.gui.game_control.comp7_shop_controller.ShopPageProductInfo - **DECLARES_PROPERTY** -> comp7.gui.game_control.comp7_shop_controller.ShopPageProductInfo.category (Runtime property descriptor)
- comp7.gui.game_control.comp7_shop_controller.ShopPageProductInfo - **DECLARES_PROPERTY** -> comp7.gui.game_control.comp7_shop_controller.ShopPageProductInfo.purchasable (Runtime property descriptor)
- comp7.gui.game_control.comp7_shop_controller.ShopPageProductInfo - **DECLARES_PROPERTY** -> comp7.gui.game_control.comp7_shop_controller.ShopPageProductInfo.discounts (Runtime property descriptor)
- comp7.gui.game_control.comp7_shop_controller.ShopPageProductInfo - **DECLARES_PROPERTY** -> comp7.gui.game_control.comp7_shop_controller.ShopPageProductInfo.limitedQuantity (Runtime property descriptor)
- comp7.gui.game_control.comp7_shop_controller.ShopPageProductInfo - **DECLARES_PROPERTY** -> comp7.gui.game_control.comp7_shop_controller.ShopPageProductInfo.entitlements (Runtime property descriptor)
- comp7.gui.game_control.comp7_shop_controller - **IMPORTS** -> gui.impl.backport (Runtime module namespace reference)
- comp7.gui.game_control.comp7_shop_controller.Comp7ShopController - **INHERITS** -> comp7.skeletons.gui.game_control.IComp7ShopController (Runtime class __bases__)
- comp7.gui.game_control.comp7_shop_controller.Comp7ShopController - **DECLARES_METHOD** -> comp7.gui.game_control.comp7_shop_controller.Comp7ShopController._Comp7ShopController__onNewMaxRank (Runtime class dictionary)
- comp7.gui.game_control.comp7_shop_controller.Comp7ShopController - **DECLARES_METHOD** -> comp7.gui.game_control.comp7_shop_controller.Comp7ShopController._Comp7ShopController__setStatus (Runtime class dictionary)
- comp7.gui.game_control.comp7_shop_controller.Comp7ShopController - **DECLARES_METHOD** -> comp7.gui.game_control.comp7_shop_controller.Comp7ShopController.validateCachedProducts (Runtime class dictionary)
- comp7.gui.game_control.comp7_shop_controller.Comp7ShopController - **DECLARES_METHOD** -> comp7.gui.game_control.comp7_shop_controller.Comp7ShopController._Comp7ShopController__isResponseReadyToProcess (Runtime class dictionary)
- comp7.gui.game_control.comp7_shop_controller.Comp7ShopController - **DECLARES_METHOD** -> comp7.gui.game_control.comp7_shop_controller.Comp7ShopController._Comp7ShopController__sendPurchaseErrorSystemMessage (Runtime class dictionary)
- comp7.gui.game_control.comp7_shop_controller.Comp7ShopController - **DECLARES_METHOD** -> comp7.gui.game_control.comp7_shop_controller.Comp7ShopController._Comp7ShopController__requestProducts (Runtime class dictionary)
- comp7.gui.game_control.comp7_shop_controller.Comp7ShopController - **DECLARES_METHOD** -> comp7.gui.game_control.comp7_shop_controller.Comp7ShopController.hasNewProducts (Runtime class dictionary)
- comp7.gui.game_control.comp7_shop_controller.Comp7ShopController - **DECLARES_METHOD** -> comp7.gui.game_control.comp7_shop_controller.Comp7ShopController.onDisconnected (Runtime class dictionary)
- comp7.gui.game_control.comp7_shop_controller.Comp7ShopController - **DECLARES_METHOD** -> comp7.gui.game_control.comp7_shop_controller.Comp7ShopController._Comp7ShopController__resetCache (Runtime class dictionary)
- comp7.gui.game_control.comp7_shop_controller.Comp7ShopController - **DECLARES_METHOD** -> comp7.gui.game_control.comp7_shop_controller.Comp7ShopController.onConnected (Runtime class dictionary)
- comp7.gui.game_control.comp7_shop_controller.Comp7ShopController - **DECLARES_METHOD** -> comp7.gui.game_control.comp7_shop_controller.Comp7ShopController._Comp7ShopController__convertProducts (Runtime class dictionary)
- comp7.gui.game_control.comp7_shop_controller.Comp7ShopController - **DECLARES_METHOD** -> comp7.gui.game_control.comp7_shop_controller.Comp7ShopController._Comp7ShopController__convertCategoriesToRanks (Runtime class dictionary)
- comp7.gui.game_control.comp7_shop_controller.Comp7ShopController - **DECLARES_PROPERTY** -> comp7.gui.game_control.comp7_shop_controller.Comp7ShopController.isShopEnabled (Runtime property descriptor)
- comp7.gui.game_control.comp7_shop_controller.Comp7ShopController - **DECLARES_METHOD** -> comp7.gui.game_control.comp7_shop_controller.Comp7ShopController._Comp7ShopController__processDiscounts (Runtime class dictionary)
- comp7.gui.game_control.comp7_shop_controller.Comp7ShopController - **DECLARES_METHOD** -> comp7.gui.game_control.comp7_shop_controller.Comp7ShopController.fini (Runtime class dictionary)
- comp7.gui.game_control.comp7_shop_controller.Comp7ShopController - **DECLARES_METHOD** -> comp7.gui.game_control.comp7_shop_controller.Comp7ShopController._Comp7ShopController__processShopResponse (Runtime class dictionary)
- comp7.gui.game_control.comp7_shop_controller.Comp7ShopController - **DECLARES_METHOD** -> comp7.gui.game_control.comp7_shop_controller.Comp7ShopController._Comp7ShopController__sendNewDiscountsForRankMessage (Runtime class dictionary)
- comp7.gui.game_control.comp7_shop_controller.Comp7ShopController - **DECLARES_METHOD** -> comp7.gui.game_control.comp7_shop_controller.Comp7ShopController.buyProduct (Runtime class dictionary)
- comp7.gui.game_control.comp7_shop_controller.Comp7ShopController - **DECLARES_METHOD** -> comp7.gui.game_control.comp7_shop_controller.Comp7ShopController.init (Runtime class dictionary)
- comp7.gui.game_control.comp7_shop_controller.Comp7ShopController - **DECLARES_METHOD** -> comp7.gui.game_control.comp7_shop_controller.Comp7ShopController._Comp7ShopController__onConfigChanged (Runtime class dictionary)
- comp7.gui.game_control.comp7_shop_controller.Comp7ShopController - **DECLARES_METHOD** -> comp7.gui.game_control.comp7_shop_controller.Comp7ShopController._Comp7ShopController__sendNewProductsForRankMessage (Runtime class dictionary)
- comp7.gui.game_control.comp7_shop_controller.Comp7ShopController - **DECLARES_METHOD** -> comp7.gui.game_control.comp7_shop_controller.Comp7ShopController.getProducts (Runtime class dictionary)
- comp7.gui.game_control.comp7_shop_controller.Comp7ShopController - **DECLARES_METHOD** -> comp7.gui.game_control.comp7_shop_controller.Comp7ShopController.hasNewDiscounts (Runtime class dictionary)
- comp7.gui.game_control.comp7_shop_controller.ResponseStatus - **INHERITS** -> enum.Enum (Runtime class __bases__)
- comp7.gui.game_control.comp7_shop_controller.ResponseStatus - **DECLARES_METHOD** -> comp7.gui.game_control.comp7_shop_controller.ResponseStatus._member_type_ (Runtime class dictionary)
- comp7.gui.game_control.comp7_shop_controller - **IMPORTS** -> logging (Runtime module namespace reference)
- comp7.gui.game_control.comp7_shop_controller.ShopControllerStatus - **INHERITS** -> enum.Enum (Runtime class __bases__)
- comp7.gui.game_control.comp7_shop_controller.ShopControllerStatus - **DECLARES_METHOD** -> comp7.gui.game_control.comp7_shop_controller.ShopControllerStatus._member_type_ (Runtime class dictionary)
- comp7.gui.game_control.comp7_shop_controller.IWotShopController - **INHERITS** -> gui.wgcg.wot_shop.controller.IShopController (Runtime class __bases__)
- comp7.gui.game_control.comp7_shop_controller - **IMPORTS** -> comp7.gui.impl.lobby.comp7_helpers.comp7_shared (Runtime module namespace reference)
- comp7.gui.game_control.comp7_shop_controller.Enum - **INHERITS** -> __builtin__.object (Runtime class __bases__)
- comp7.gui.game_control.comp7_shop_controller.Enum - **DECLARES_METHOD** -> comp7.gui.game_control.comp7_shop_controller.Enum._member_type_ (Runtime class dictionary)
- comp7.gui.game_control.comp7_shop_controller.Enum - **DECLARES_METHOD** -> comp7.gui.game_control.comp7_shop_controller.Enum._convert (Runtime class dictionary)
- comp7.gui.game_control.comp7_shop_controller.WotShopPrice - **INHERITS** -> __builtin__.tuple (Runtime class __bases__)
- comp7.gui.game_control.comp7_shop_controller.WotShopPrice - **DECLARES_METHOD** -> comp7.gui.game_control.comp7_shop_controller.WotShopPrice._replace (Runtime class dictionary)
- comp7.gui.game_control.comp7_shop_controller.WotShopPrice - **DECLARES_METHOD** -> comp7.gui.game_control.comp7_shop_controller.WotShopPrice._make (Runtime class dictionary)
- comp7.gui.game_control.comp7_shop_controller.WotShopPrice - **DECLARES_PROPERTY** -> comp7.gui.game_control.comp7_shop_controller.WotShopPrice.value (Runtime property descriptor)
- comp7.gui.game_control.comp7_shop_controller.WotShopPrice - **DECLARES_PROPERTY** -> comp7.gui.game_control.comp7_shop_controller.WotShopPrice.currency (Runtime property descriptor)
- comp7.gui.game_control.comp7_shop_controller.WotShopPrice - **DECLARES_METHOD** -> comp7.gui.game_control.comp7_shop_controller.WotShopPrice._asdict (Runtime class dictionary)
- comp7.gui.game_control.comp7_shop_controller.Rank - **INHERITS** -> enum.IntEnum (Runtime class __bases__)
- comp7.gui.game_control.comp7_shop_controller.Rank - **DECLARES_METHOD** -> comp7.gui.game_control.comp7_shop_controller.Rank._member_type_ (Runtime class dictionary)
- comp7.gui.game_control.comp7_shop_controller - **IMPORTS** -> helpers.dependency (Runtime module namespace reference)
- comp7.gui.game_control.comp7_shop_controller.IComp7Controller - **INHERITS** -> skeletons.gui.game_control.IGameController (Runtime class __bases__)
- comp7.gui.game_control.comp7_shop_controller.IComp7Controller - **INHERITS** -> skeletons.gui.game_control.ISeasonProvider (Runtime class __bases__)
- comp7.gui.game_control.comp7_shop_controller.IComp7Controller - **DECLARES_PROPERTY** -> comp7.gui.game_control.comp7_shop_controller.IComp7Controller.subModes (Runtime property descriptor)
- comp7.gui.game_control.comp7_shop_controller.IComp7Controller - **DECLARES_METHOD** -> comp7.gui.game_control.comp7_shop_controller.IComp7Controller.isVehicleBanEnabled (Runtime class dictionary)
- comp7.gui.game_control.comp7_shop_controller.IComp7Controller - **DECLARES_PROPERTY** -> comp7.gui.game_control.comp7_shop_controller.IComp7Controller.rating (Runtime property descriptor)
- comp7.gui.game_control.comp7_shop_controller.IComp7Controller - **DECLARES_METHOD** -> comp7.gui.game_control.comp7_shop_controller.IComp7Controller.isQualificationActive (Runtime class dictionary)
- comp7.gui.game_control.comp7_shop_controller.IComp7Controller - **DECLARES_METHOD** -> comp7.gui.game_control.comp7_shop_controller.IComp7Controller.getRatingForSeason (Runtime class dictionary)
- comp7.gui.game_control.comp7_shop_controller.IComp7Controller - **DECLARES_METHOD** -> comp7.gui.game_control.comp7_shop_controller.IComp7Controller.isEnabled (Runtime class dictionary)
- comp7.gui.game_control.comp7_shop_controller.IComp7Controller - **DECLARES_METHOD** -> comp7.gui.game_control.comp7_shop_controller.IComp7Controller.getRoleEquipmentKey (Runtime class dictionary)
- comp7.gui.game_control.comp7_shop_controller.IComp7Controller - **DECLARES_METHOD** -> comp7.gui.game_control.comp7_shop_controller.IComp7Controller.vehicleIsAvailableForBuy (Runtime class dictionary)
- comp7.gui.game_control.comp7_shop_controller.IComp7Controller - **DECLARES_METHOD** -> comp7.gui.game_control.comp7_shop_controller.IComp7Controller.getStatsSeasonsKeys (Runtime class dictionary)
- comp7.gui.game_control.comp7_shop_controller.IComp7Controller - **DECLARES_METHOD** -> comp7.gui.game_control.comp7_shop_controller.IComp7Controller.getMaxRankNumberForSeason (Runtime class dictionary)
- comp7.gui.game_control.comp7_shop_controller.IComp7Controller - **DECLARES_PROPERTY** -> comp7.gui.game_control.comp7_shop_controller.IComp7Controller.bans (Runtime property descriptor)
- comp7.gui.game_control.comp7_shop_controller.IComp7Controller - **DECLARES_METHOD** -> comp7.gui.game_control.comp7_shop_controller.IComp7Controller.isInPreannounceState (Runtime class dictionary)
- comp7.gui.game_control.comp7_shop_controller.IComp7Controller - **DECLARES_METHOD** -> comp7.gui.game_control.comp7_shop_controller.IComp7Controller.isQualificationSquadAllowed (Runtime class dictionary)
- comp7.gui.game_control.comp7_shop_controller.IComp7Controller - **DECLARES_METHOD** -> comp7.gui.game_control.comp7_shop_controller.IComp7Controller.getPreannouncedSeason (Runtime class dictionary)
- comp7.gui.game_control.comp7_shop_controller.IComp7Controller - **DECLARES_PROPERTY** -> comp7.gui.game_control.comp7_shop_controller.IComp7Controller.isElite (Runtime property descriptor)
- comp7.gui.game_control.comp7_shop_controller.IComp7Controller - **DECLARES_METHOD** -> comp7.gui.game_control.comp7_shop_controller.IComp7Controller.isQualificationResultsProcessing (Runtime class dictionary)
- comp7.gui.game_control.comp7_shop_controller.IComp7Controller - **DECLARES_PROPERTY** -> comp7.gui.game_control.comp7_shop_controller.IComp7Controller.qualificationState (Runtime property descriptor)
- comp7.gui.game_control.comp7_shop_controller.IComp7Controller - **DECLARES_METHOD** -> comp7.gui.game_control.comp7_shop_controller.IComp7Controller.isEliteForSeason (Runtime class dictionary)
- comp7.gui.game_control.comp7_shop_controller.IComp7Controller - **DECLARES_METHOD** -> comp7.gui.game_control.comp7_shop_controller.IComp7Controller.getYearlyRewards (Runtime class dictionary)
- comp7.gui.game_control.comp7_shop_controller.IComp7Controller - **DECLARES_METHOD** -> comp7.gui.game_control.comp7_shop_controller.IComp7Controller.getPlatoonMaxRankRestriction (Runtime class dictionary)
- comp7.gui.game_control.comp7_shop_controller.IComp7Controller - **DECLARES_METHOD** -> comp7.gui.game_control.comp7_shop_controller.IComp7Controller.getEquipmentStartLevel (Runtime class dictionary)
- comp7.gui.game_control.comp7_shop_controller.IComp7Controller - **DECLARES_PROPERTY** -> comp7.gui.game_control.comp7_shop_controller.IComp7Controller.progression (Runtime property descriptor)
- comp7.gui.game_control.comp7_shop_controller.IComp7Controller - **DECLARES_METHOD** -> comp7.gui.game_control.comp7_shop_controller.IComp7Controller.isModePrbActive (Runtime class dictionary)
- comp7.gui.game_control.comp7_shop_controller.IComp7Controller - **DECLARES_PROPERTY** -> comp7.gui.game_control.comp7_shop_controller.IComp7Controller.leaderboard (Runtime property descriptor)
- comp7.gui.game_control.comp7_shop_controller.IComp7Controller - **DECLARES_METHOD** -> comp7.gui.game_control.comp7_shop_controller.IComp7Controller.isBattleModifiersAvailable (Runtime class dictionary)
- comp7.gui.game_control.comp7_shop_controller.IComp7Controller - **DECLARES_PROPERTY** -> comp7.gui.game_control.comp7_shop_controller.IComp7Controller.qualificationBattlesStatuses (Runtime property descriptor)
- comp7.gui.game_control.comp7_shop_controller.IComp7Controller - **DECLARES_METHOD** -> comp7.gui.game_control.comp7_shop_controller.IComp7Controller.getCurrentSeason (Runtime class dictionary)
- comp7.gui.game_control.comp7_shop_controller.IComp7Controller - **DECLARES_METHOD** -> comp7.gui.game_control.comp7_shop_controller.IComp7Controller.updateEntitlementsCache (Runtime class dictionary)
- comp7.gui.game_control.comp7_shop_controller.IComp7Controller - **DECLARES_METHOD** -> comp7.gui.game_control.comp7_shop_controller.IComp7Controller.preannounceSeasonId (Runtime class dictionary)
- comp7.gui.game_control.comp7_shop_controller.IComp7Controller - **DECLARES_METHOD** -> comp7.gui.game_control.comp7_shop_controller.IComp7Controller.isSuperSquadEnabled (Runtime class dictionary)
- comp7.gui.game_control.comp7_shop_controller.IComp7Controller - **DECLARES_METHOD** -> comp7.gui.game_control.comp7_shop_controller.IComp7Controller.getPoiEquipmentOverrides (Runtime class dictionary)
- comp7.gui.game_control.comp7_shop_controller.IComp7Controller - **DECLARES_METHOD** -> comp7.gui.game_control.comp7_shop_controller.IComp7Controller.isTrainingEnabled (Runtime class dictionary)
- comp7.gui.game_control.comp7_shop_controller.IComp7Controller - **DECLARES_METHOD** -> comp7.gui.game_control.comp7_shop_controller.IComp7Controller.getReceivedSeasonPoints (Runtime class dictionary)
- comp7.gui.game_control.comp7_shop_controller.IComp7Controller - **DECLARES_PROPERTY** -> comp7.gui.game_control.comp7_shop_controller.IComp7Controller.qualificationBattlesNumber (Runtime property descriptor)
- comp7.gui.game_control.comp7_shop_controller.IComp7Controller - **DECLARES_METHOD** -> comp7.gui.game_control.comp7_shop_controller.IComp7Controller.getActualSeasonNumber (Runtime class dictionary)
- comp7.gui.game_control.comp7_shop_controller.IComp7Controller - **DECLARES_METHOD** -> comp7.gui.game_control.comp7_shop_controller.IComp7Controller.getRoleEquipmentOverrides (Runtime class dictionary)
- comp7.gui.game_control.comp7_shop_controller.IComp7Controller - **DECLARES_PROPERTY** -> comp7.gui.game_control.comp7_shop_controller.IComp7Controller.isOffline (Runtime property descriptor)
- comp7.gui.game_control.comp7_shop_controller.IComp7Controller - **DECLARES_METHOD** -> comp7.gui.game_control.comp7_shop_controller.IComp7Controller.getViewData (Runtime class dictionary)
- comp7.gui.game_control.comp7_shop_controller.IComp7Controller - **DECLARES_METHOD** -> comp7.gui.game_control.comp7_shop_controller.IComp7Controller.isFrozen (Runtime class dictionary)
- comp7.gui.game_control.comp7_shop_controller.IComp7Controller - **DECLARES_METHOD** -> comp7.gui.game_control.comp7_shop_controller.IComp7Controller.getMaxAvailableSeasonPoints (Runtime class dictionary)
- comp7.gui.game_control.comp7_shop_controller.IComp7Controller - **DECLARES_METHOD** -> comp7.gui.game_control.comp7_shop_controller.IComp7Controller.getRoleEquipment (Runtime class dictionary)
- comp7.gui.game_control.comp7_shop_controller.IComp7Controller - **DECLARES_PROPERTY** -> comp7.gui.game_control.comp7_shop_controller.IComp7Controller.banDuration (Runtime property descriptor)
- comp7.gui.game_control.comp7_shop_controller.IComp7Controller - **DECLARES_PROPERTY** -> comp7.gui.game_control.comp7_shop_controller.IComp7Controller.activityPoints (Runtime property descriptor)
- comp7.gui.game_control.comp7_shop_controller.IComp7Controller - **DECLARES_METHOD** -> comp7.gui.game_control.comp7_shop_controller.IComp7Controller.hasEnoughReadyToFightVehicles (Runtime class dictionary)
- comp7.gui.game_control.comp7_shop_controller.IComp7Controller - **DECLARES_METHOD** -> comp7.gui.game_control.comp7_shop_controller.IComp7Controller.isQualificationCalculationRating (Runtime class dictionary)
- comp7.gui.game_control.comp7_shop_controller.IComp7Controller - **DECLARES_PROPERTY** -> comp7.gui.game_control.comp7_shop_controller.IComp7Controller.battleModifiers (Runtime property descriptor)
- comp7.gui.game_control.comp7_shop_controller.IComp7Controller - **DECLARES_METHOD** -> comp7.gui.game_control.comp7_shop_controller.IComp7Controller.isQualificationPassedInSeason (Runtime class dictionary)
- comp7.gui.game_control.comp7_shop_controller.IComp7Controller - **DECLARES_METHOD** -> comp7.gui.game_control.comp7_shop_controller.IComp7Controller.getPlatoonRankRestriction (Runtime class dictionary)
- comp7.gui.game_control.comp7_shop_controller.IComp7Controller - **DECLARES_METHOD** -> comp7.gui.game_control.comp7_shop_controller.IComp7Controller.vehicleIsAvailableForRestore (Runtime class dictionary)
- comp7.gui.game_control.comp7_shop_controller.IComp7Controller - **DECLARES_PROPERTY** -> comp7.gui.game_control.comp7_shop_controller.IComp7Controller.vehicleCopiesInfo (Runtime property descriptor)
- comp7.gui.game_control.comp7_shop_controller.IComp7Controller - **DECLARES_PROPERTY** -> comp7.gui.game_control.comp7_shop_controller.IComp7Controller.remainingOfferTokensNotifications (Runtime property descriptor)
- comp7.gui.game_control.comp7_shop_controller.IComp7Controller - **DECLARES_METHOD** -> comp7.gui.game_control.comp7_shop_controller.IComp7Controller.tryToShowSeasonStatistics (Runtime class dictionary)
- comp7.gui.game_control.comp7_shop_controller.IComp7Controller - **DECLARES_METHOD** -> comp7.gui.game_control.comp7_shop_controller.IComp7Controller.isSuitableVehicle (Runtime class dictionary)
- comp7.gui.game_control.comp7_shop_controller.IComp7Controller - **DECLARES_METHOD** -> comp7.gui.game_control.comp7_shop_controller.IComp7Controller.hasActiveSeason (Runtime class dictionary)
- comp7.gui.game_control.comp7_shop_controller.IComp7Controller - **DECLARES_METHOD** -> comp7.gui.game_control.comp7_shop_controller.IComp7Controller.hasSuitableVehicles (Runtime class dictionary)
- comp7.gui.game_control.comp7_shop_controller.IComp7Controller - **DECLARES_METHOD** -> comp7.gui.game_control.comp7_shop_controller.IComp7Controller.getRanksConfig (Runtime class dictionary)
- comp7.gui.game_control.comp7_shop_controller.IComp7Controller - **DECLARES_METHOD** -> comp7.gui.game_control.comp7_shop_controller.IComp7Controller.hasPlayableVehicle (Runtime class dictionary)
- comp7.gui.game_control.comp7_shop_controller.IComp7Controller - **DECLARES_METHOD** -> comp7.gui.game_control.comp7_shop_controller.IComp7Controller.isAvailable (Runtime class dictionary)
- comp7.gui.game_control.comp7_shop_controller.IComp7Controller - **DECLARES_PROPERTY** -> comp7.gui.game_control.comp7_shop_controller.IComp7Controller.isBanned (Runtime property descriptor)
- comp7.gui.game_control.comp7_shop_controller - **IMPORTS** -> typing (Runtime module namespace reference)
- comp7.gui.game_control.comp7_shop_controller - **IMPORTS** -> Event (Runtime module namespace reference)