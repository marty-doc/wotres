# gui.shared.items_cache

- **Source:** REPL
- **Source Status:** CONFIRMED
- **Topic:** Equipment and Consumables
- **Identifier:** REPL://module/gui.shared.items_cache
- **Objects:** 350
- **Updated:** 2026-12-02 11:17:00

## Objects

### gui.shared.items_cache

- Type: module
- Evidence Levels: CONFIRMED

**Representation:**

scripts/client/gui/shared/items_cache.pyc

**Attributes and Metadata (JSON):**

{
  "attribute_count": 43, 
  "attribute_names": [
    "Achievements20Requester", 
    "AnonymizerRequester", 
    "BadgesRequester", 
    "BattlePassRequester", 
    "BattleRoyaleRequester", 
    "BlueprintsRequester", 
    "CACHE_SYNC_REASON", 
    "ChallengesRequester", 
    "CompatVehiclesCache", 
    "DossierRequester", 
    "EpicMetaGameRequester", 
    "GameRestrictionsRequester", 
    "GiftSystemRequester", 
    "GoodiesRequester", 
    "IFestivityFactory", 
    "IItemsCache", 
    "InventoryRequester", 
    "ItemsCache", 
    "ItemsRequester", 
    "LOG_DEBUG", 
    "PetRequesterRequester", 
    "RankedRequester", 
    "RecycleBinRequester", 
    "SafeEvent", 
    "SessionStatsRequester", 
    "ShopRequester", 
    "SoftException", 
    "StatsRequester", 
    "TokensRequester", 
    "VehicleRotationRequester", 
    "absolute_import", 
    "dependency", 
    "g_playerEvents", 
    "isSuitableForPM", 
    "range", 
    "wg_async", 
    "wg_await"
  ]
}

**Additional Topics:** User Interface

### gui.shared.items_cache.AnonymizerRequester

- Type: class
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "attribute_count": 5, 
  "attribute_names": [
    "_requestCache", 
    "contactsFeedback", 
    "isPlayerAnonymized"
  ], 
  "bases": [
    "gui.shared.utils.requesters.abstract.AbstractSyncDataRequester", 
    "skeletons.gui.shared.utils.requesters.IAnonymizerRequester"
  ]
}

**Additional Topics:** Client-Server Communication, User Interface, Missions and Objectives

### gui.shared.items_cache.AnonymizerRequester._requestCache

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.shared.items_cache.AnonymizerRequester"
}

**Additional Topics:** Client-Server Communication, User Interface, Missions and Objectives

### gui.shared.items_cache.AnonymizerRequester.contactsFeedback

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.shared.items_cache.AnonymizerRequester"
}

**Additional Topics:** Client-Server Communication, User Interface, Missions and Objectives, Social Features and Communication

### gui.shared.items_cache.AnonymizerRequester.isPlayerAnonymized

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.shared.items_cache.AnonymizerRequester"
}

**Additional Topics:** Client-Server Communication, User Interface, Missions and Objectives

### gui.shared.items_cache.BadgesRequester

- Type: class
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "attribute_count": 5, 
  "attribute_names": [
    "_requestCache", 
    "available", 
    "selected"
  ], 
  "bases": [
    "gui.shared.utils.requesters.abstract.AbstractSyncDataRequester", 
    "skeletons.gui.shared.utils.requesters.IBadgesRequester"
  ]
}

**Additional Topics:** Client-Server Communication, User Interface, Missions and Objectives

### gui.shared.items_cache.BadgesRequester._requestCache

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.shared.items_cache.BadgesRequester"
}

**Additional Topics:** Client-Server Communication, User Interface, Missions and Objectives

### gui.shared.items_cache.BadgesRequester.available

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.shared.items_cache.BadgesRequester"
}

**Additional Topics:** Client-Server Communication, User Interface, Missions and Objectives

### gui.shared.items_cache.BadgesRequester.selected

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.shared.items_cache.BadgesRequester"
}

**Additional Topics:** Client-Server Communication, User Interface, Missions and Objectives

### gui.shared.items_cache.BattlePassRequester

- Type: class
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "attribute_count": 12, 
  "attribute_names": [
    "_preprocessValidData", 
    "_requestCache", 
    "getActiveChapterID", 
    "getChapterStats", 
    "getCurrentLevelByChapterID", 
    "getNonChapterPoints", 
    "getPointsByChapterID", 
    "getPointsForVehicle", 
    "getSeasonID", 
    "getState"
  ], 
  "bases": [
    "gui.shared.utils.requesters.abstract.AbstractSyncDataRequester", 
    "skeletons.gui.shared.utils.requesters.IBattlePassRequester"
  ]
}

**Additional Topics:** Battle Logic, Client-Server Communication, User Interface, Missions and Objectives

### gui.shared.items_cache.BattlePassRequester._preprocessValidData

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, data)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.shared.items_cache.BattlePassRequester"
}

**Additional Topics:** Battle Logic, Client-Server Communication, User Interface, Missions and Objectives

### gui.shared.items_cache.BattlePassRequester._requestCache

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.shared.items_cache.BattlePassRequester"
}

**Additional Topics:** Battle Logic, Client-Server Communication, User Interface, Missions and Objectives

### gui.shared.items_cache.BattlePassRequester.getActiveChapterID

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.shared.items_cache.BattlePassRequester"
}

**Additional Topics:** Battle Logic, Client-Server Communication, User Interface, Missions and Objectives

### gui.shared.items_cache.BattlePassRequester.getChapterStats

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.shared.items_cache.BattlePassRequester"
}

**Additional Topics:** Battle Logic, Client-Server Communication, User Interface, Missions and Objectives

### gui.shared.items_cache.BattlePassRequester.getCurrentLevelByChapterID

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, chapterID)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.shared.items_cache.BattlePassRequester"
}

**Additional Topics:** Battle Logic, Client-Server Communication, User Interface, Missions and Objectives

### gui.shared.items_cache.BattlePassRequester.getNonChapterPoints

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.shared.items_cache.BattlePassRequester"
}

**Additional Topics:** Battle Logic, Client-Server Communication, User Interface, Missions and Objectives

### gui.shared.items_cache.BattlePassRequester.getPointsByChapterID

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, chapterID)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.shared.items_cache.BattlePassRequester"
}

**Additional Topics:** Battle Logic, Client-Server Communication, User Interface, Missions and Objectives

### gui.shared.items_cache.BattlePassRequester.getPointsForVehicle

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.shared.items_cache.BattlePassRequester"
}

**Additional Topics:** Battle Logic, Client-Server Communication, User Interface, Missions and Objectives

### gui.shared.items_cache.BattlePassRequester.getSeasonID

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.shared.items_cache.BattlePassRequester"
}

**Additional Topics:** Battle Logic, Client-Server Communication, User Interface, Missions and Objectives

### gui.shared.items_cache.BattlePassRequester.getState

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.shared.items_cache.BattlePassRequester"
}

**Additional Topics:** Battle Logic, Client-Server Communication, User Interface, Missions and Objectives

### gui.shared.items_cache.BattleRoyaleRequester

- Type: class
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "attribute_count": 10, 
  "attribute_names": [
    "_preprocessValidData", 
    "_requestCache", 
    "accTitle", 
    "battleCount", 
    "dailyBonusUsedVehicles", 
    "getStats", 
    "killCount", 
    "topCount"
  ], 
  "bases": [
    "gui.shared.utils.requesters.abstract.AbstractSyncDataRequester", 
    "skeletons.gui.shared.utils.requesters.IBattleRoyaleRequester"
  ]
}

**Additional Topics:** Battle Logic, Client-Server Communication, User Interface, Missions and Objectives

### gui.shared.items_cache.BattleRoyaleRequester._preprocessValidData

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, data)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.shared.items_cache.BattleRoyaleRequester"
}

**Additional Topics:** Battle Logic, Client-Server Communication, User Interface, Missions and Objectives

### gui.shared.items_cache.BattleRoyaleRequester._requestCache

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.shared.items_cache.BattleRoyaleRequester"
}

**Additional Topics:** Battle Logic, Client-Server Communication, User Interface, Missions and Objectives

### gui.shared.items_cache.BattleRoyaleRequester.accTitle

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.shared.items_cache.BattleRoyaleRequester"
}

**Additional Topics:** Battle Logic, Client-Server Communication, User Interface, Missions and Objectives

### gui.shared.items_cache.BattleRoyaleRequester.battleCount

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.shared.items_cache.BattleRoyaleRequester"
}

**Additional Topics:** Battle Logic, Client-Server Communication, User Interface, Missions and Objectives

### gui.shared.items_cache.BattleRoyaleRequester.dailyBonusUsedVehicles

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.shared.items_cache.BattleRoyaleRequester"
}

**Additional Topics:** Battle Logic, Client-Server Communication, User Interface, Missions and Objectives

### gui.shared.items_cache.BattleRoyaleRequester.getStats

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.shared.items_cache.BattleRoyaleRequester"
}

**Additional Topics:** Battle Logic, Client-Server Communication, User Interface, Missions and Objectives

### gui.shared.items_cache.BattleRoyaleRequester.killCount

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.shared.items_cache.BattleRoyaleRequester"
}

**Additional Topics:** Battle Logic, Client-Server Communication, User Interface, Missions and Objectives

### gui.shared.items_cache.BattleRoyaleRequester.topCount

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.shared.items_cache.BattleRoyaleRequester"
}

**Additional Topics:** Battle Logic, Client-Server Communication, User Interface, Missions and Objectives

### gui.shared.items_cache.BlueprintsRequester

- Type: class
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "attribute_count": 31, 
  "attribute_names": [
    "_BlueprintsRequester__bpfDecoder", 
    "_BlueprintsRequester__createLayoutData", 
    "_BlueprintsRequester__getAllyConversionCoefs", 
    "_BlueprintsRequester__itemsCache", 
    "_BlueprintsRequester__lobbyContext", 
    "_bpfConfig", 
    "_preprocessValidData", 
    "_requestCache", 
    "calculateCost", 
    "canConvertToVehicleFragment", 
    "clear", 
    "getAllNationalFragmentsData", 
    "getBlueprintCount", 
    "getBlueprintData", 
    "getBlueprintDiscount", 
    "getConvertibleFragmentCount", 
    "getFragmentDiscountAndCost", 
    "getIntelligenceCount", 
    "getLayout", 
    "getNationalAllianceFragments", 
    "getNationalFragments", 
    "getNationalRequiredOptions", 
    "getRequiredCountAndDiscount", 
    "getRequiredIntelligenceAndNational", 
    "hasBlueprintsOrFragments", 
    "hasUniversalFragments", 
    "isBlueprintsAvailable", 
    "isLastFragment"
  ], 
  "bases": [
    "gui.shared.utils.requesters.abstract.AbstractSyncDataRequester", 
    "skeletons.gui.shared.utils.requesters.IBlueprintsRequester"
  ]
}

**Additional Topics:** Client-Server Communication, User Interface, Missions and Objectives

### gui.shared.items_cache.BlueprintsRequester._BlueprintsRequester__bpfDecoder

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (cls, blueprintData)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.shared.items_cache.BlueprintsRequester"
}

**Additional Topics:** Client-Server Communication, User Interface, Missions and Objectives

### gui.shared.items_cache.BlueprintsRequester._BlueprintsRequester__createLayoutData

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, vehicleCD, vLevel, hasBlueprints)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.shared.items_cache.BlueprintsRequester"
}

**Additional Topics:** Client-Server Communication, User Interface, Missions and Objectives

### gui.shared.items_cache.BlueprintsRequester._BlueprintsRequester__getAllyConversionCoefs

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, vehicleCD, vehicleLevel)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.shared.items_cache.BlueprintsRequester"
}

**Additional Topics:** Client-Server Communication, User Interface, Missions and Objectives

### gui.shared.items_cache.BlueprintsRequester._bpfConfig

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.shared.items_cache.BlueprintsRequester"
}

**Additional Topics:** Client-Server Communication, User Interface, Missions and Objectives, Resources and Configuration

### gui.shared.items_cache.BlueprintsRequester._preprocessValidData

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, data)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.shared.items_cache.BlueprintsRequester"
}

**Additional Topics:** Client-Server Communication, User Interface, Missions and Objectives, Platform and System Integration

### gui.shared.items_cache.BlueprintsRequester._requestCache

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.shared.items_cache.BlueprintsRequester"
}

**Additional Topics:** Client-Server Communication, User Interface, Missions and Objectives

### gui.shared.items_cache.BlueprintsRequester.calculateCost

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, oldCost, discount)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.shared.items_cache.BlueprintsRequester"
}

**Additional Topics:** Client-Server Communication, User Interface, Missions and Objectives

### gui.shared.items_cache.BlueprintsRequester.canConvertToVehicleFragment

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, vehicleCD, vehicleLevel)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.shared.items_cache.BlueprintsRequester"
}

**Additional Topics:** Client-Server Communication, User Interface, Missions and Objectives, Vehicles

### gui.shared.items_cache.BlueprintsRequester.clear

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.shared.items_cache.BlueprintsRequester"
}

**Additional Topics:** Client-Server Communication, User Interface, Missions and Objectives

### gui.shared.items_cache.BlueprintsRequester.getAllNationalFragmentsData

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.shared.items_cache.BlueprintsRequester"
}

**Additional Topics:** Client-Server Communication, User Interface, Missions and Objectives

### gui.shared.items_cache.BlueprintsRequester.getBlueprintCount

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, vehicleCD, vLevel)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.shared.items_cache.BlueprintsRequester"
}

**Additional Topics:** Client-Server Communication, User Interface, Missions and Objectives

### gui.shared.items_cache.BlueprintsRequester.getBlueprintData

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, vehicleCD, vLevel)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.shared.items_cache.BlueprintsRequester"
}

**Additional Topics:** Client-Server Communication, User Interface, Missions and Objectives

### gui.shared.items_cache.BlueprintsRequester.getBlueprintDiscount

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.shared.items_cache.BlueprintsRequester"
}

**Additional Topics:** Client-Server Communication, User Interface, Missions and Objectives

### gui.shared.items_cache.BlueprintsRequester.getConvertibleFragmentCount

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, vehicleCD, vehicleLevel)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.shared.items_cache.BlueprintsRequester"
}

**Additional Topics:** Client-Server Communication, User Interface, Missions and Objectives

### gui.shared.items_cache.BlueprintsRequester.getFragmentDiscountAndCost

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, vehicleCD, vLevel, xpFullCost)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.shared.items_cache.BlueprintsRequester"
}

**Additional Topics:** Client-Server Communication, User Interface, Missions and Objectives

### gui.shared.items_cache.BlueprintsRequester.getIntelligenceCount

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.shared.items_cache.BlueprintsRequester"
}

**Additional Topics:** Client-Server Communication, User Interface, Missions and Objectives

### gui.shared.items_cache.BlueprintsRequester.getLayout

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, vehicleCD, vLevel)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.shared.items_cache.BlueprintsRequester"
}

**Additional Topics:** Client-Server Communication, User Interface, Missions and Objectives

### gui.shared.items_cache.BlueprintsRequester.getNationalAllianceFragments

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, fragmentCD, vehicleLevel)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.shared.items_cache.BlueprintsRequester"
}

**Additional Topics:** Client-Server Communication, User Interface, Missions and Objectives

### gui.shared.items_cache.BlueprintsRequester.getNationalFragments

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, fragmentCD)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.shared.items_cache.BlueprintsRequester"
}

**Additional Topics:** Client-Server Communication, User Interface, Missions and Objectives

### gui.shared.items_cache.BlueprintsRequester.getNationalRequiredOptions

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, fragmentCD, vehicleLevel)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.shared.items_cache.BlueprintsRequester"
}

**Additional Topics:** Client-Server Communication, User Interface, Missions and Objectives

### gui.shared.items_cache.BlueprintsRequester.getRequiredCountAndDiscount

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, vehicleCD, vLevel)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.shared.items_cache.BlueprintsRequester"
}

**Additional Topics:** Client-Server Communication, User Interface, Missions and Objectives

### gui.shared.items_cache.BlueprintsRequester.getRequiredIntelligenceAndNational

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, vehicleLevel)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.shared.items_cache.BlueprintsRequester"
}

**Additional Topics:** Client-Server Communication, User Interface, Missions and Objectives

### gui.shared.items_cache.BlueprintsRequester.hasBlueprintsOrFragments

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.shared.items_cache.BlueprintsRequester"
}

**Additional Topics:** Client-Server Communication, User Interface, Missions and Objectives

### gui.shared.items_cache.BlueprintsRequester.hasUniversalFragments

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.shared.items_cache.BlueprintsRequester"
}

**Additional Topics:** Client-Server Communication, User Interface, Missions and Objectives

### gui.shared.items_cache.BlueprintsRequester.isBlueprintsAvailable

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.shared.items_cache.BlueprintsRequester"
}

**Additional Topics:** Client-Server Communication, User Interface, Missions and Objectives

### gui.shared.items_cache.BlueprintsRequester.isLastFragment

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, totalCount, filledCount)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.shared.items_cache.BlueprintsRequester"
}

**Additional Topics:** Client-Server Communication, User Interface, Missions and Objectives

### gui.shared.items_cache.CACHE_SYNC_REASON

- Type: class
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "attribute_count": 10, 
  "attribute_names": [
    "CLIENT_UPDATE", 
    "DOSSIER_RESYNC", 
    "INVENTORY_RESYNC", 
    "SHOP_RESYNC", 
    "SHOW_GUI", 
    "STATS_RESYNC"
  ], 
  "bases": [
    "__builtin__.object"
  ]
}

**Additional Topics:** Client-Server Communication, User Interface

### gui.shared.items_cache.CompatVehiclesCache

- Type: class
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "attribute_count": 18, 
  "attribute_names": [
    "_COMPAT_TYPES", 
    "_CompatVehiclesCache__addCacheForVehicle", 
    "_CompatVehiclesCache__compatCache", 
    "_CompatVehiclesCache__fittedCache", 
    "_CompatVehiclesCache__invVehicles", 
    "_CompatVehiclesCache__invalidateCompatCache", 
    "_CompatVehiclesCache__invalidateFittedCache", 
    "_CompatVehiclesCache__removeCacheForVehicle", 
    "_FITTED_TYPES", 
    "clear", 
    "getCompatCache", 
    "getFittedCache", 
    "invalidateData", 
    "invalidateFullData"
  ], 
  "bases": [
    "__builtin__.object"
  ]
}

**Additional Topics:** User Interface, Vehicles

### gui.shared.items_cache.CompatVehiclesCache._CompatVehiclesCache__addCacheForVehicle

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, vehicle, collectItems)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.shared.items_cache.CompatVehiclesCache"
}

**Additional Topics:** User Interface, Vehicles

### gui.shared.items_cache.CompatVehiclesCache._CompatVehiclesCache__invalidateCompatCache

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, proxy, addedVehicle, removedVehicle)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.shared.items_cache.CompatVehiclesCache"
}

**Additional Topics:** User Interface, Security and Validation, Vehicles

### gui.shared.items_cache.CompatVehiclesCache._CompatVehiclesCache__invalidateFittedCache

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, proxy)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.shared.items_cache.CompatVehiclesCache"
}

**Additional Topics:** User Interface, Security and Validation, Vehicles

### gui.shared.items_cache.CompatVehiclesCache._CompatVehiclesCache__removeCacheForVehicle

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, vehicleIntCD, collectItems)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.shared.items_cache.CompatVehiclesCache"
}

**Additional Topics:** User Interface, Vehicles

### gui.shared.items_cache.CompatVehiclesCache.clear

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.shared.items_cache.CompatVehiclesCache"
}

**Additional Topics:** User Interface, Vehicles

### gui.shared.items_cache.CompatVehiclesCache.getCompatCache

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, proxy)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.shared.items_cache.CompatVehiclesCache"
}

**Additional Topics:** User Interface, Vehicles

### gui.shared.items_cache.CompatVehiclesCache.getFittedCache

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, proxy)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.shared.items_cache.CompatVehiclesCache"
}

**Additional Topics:** User Interface, Vehicles

### gui.shared.items_cache.CompatVehiclesCache.invalidateData

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, proxy, invalidItems)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.shared.items_cache.CompatVehiclesCache"
}

**Additional Topics:** User Interface, Security and Validation, Vehicles

### gui.shared.items_cache.CompatVehiclesCache.invalidateFullData

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, proxy)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.shared.items_cache.CompatVehiclesCache"
}

**Additional Topics:** User Interface, Security and Validation, Vehicles

### gui.shared.items_cache.DossierRequester

- Type: class
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "attribute_count": 9, 
  "attribute_names": [
    "_requestCache", 
    "closeUserDossier", 
    "getUserDossierRequester", 
    "getVehDossiersIterator", 
    "getVehicleDossier", 
    "onCenterIsLongDisconnected"
  ], 
  "bases": [
    "gui.shared.utils.requesters.abstract.AbstractSyncDataRequester", 
    "skeletons.gui.shared.utils.requesters.IDossierRequester"
  ]
}

**Additional Topics:** Client-Server Communication, User Interface, Missions and Objectives

### gui.shared.items_cache.DossierRequester._requestCache

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.shared.items_cache.DossierRequester"
}

**Additional Topics:** Client-Server Communication, User Interface, Missions and Objectives

### gui.shared.items_cache.DossierRequester.closeUserDossier

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, databaseID)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.shared.items_cache.DossierRequester"
}

**Additional Topics:** Client-Server Communication, User Interface, Missions and Objectives

### gui.shared.items_cache.DossierRequester.getUserDossierRequester

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, databaseID)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.shared.items_cache.DossierRequester"
}

**Additional Topics:** Client-Server Communication, User Interface, Missions and Objectives

### gui.shared.items_cache.DossierRequester.getVehDossiersIterator

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.shared.items_cache.DossierRequester"
}

**Additional Topics:** Client-Server Communication, User Interface, Missions and Objectives

### gui.shared.items_cache.DossierRequester.getVehicleDossier

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, vehTypeCompDescr)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.shared.items_cache.DossierRequester"
}

**Additional Topics:** Client-Server Communication, User Interface, Missions and Objectives, Vehicles

### gui.shared.items_cache.DossierRequester.onCenterIsLongDisconnected

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, isLongDisconnected)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.shared.items_cache.DossierRequester"
}

**Additional Topics:** Client-Server Communication, User Interface, Missions and Objectives

### gui.shared.items_cache.EpicMetaGameRequester

- Type: class
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "attribute_count": 11, 
  "attribute_names": [
    "_preprocessValidData", 
    "_requestCache", 
    "averageXP", 
    "battleCount", 
    "playerLevelInfo", 
    "seasonData", 
    "selectedSkills", 
    "skillLevels", 
    "skillPoints"
  ], 
  "bases": [
    "gui.shared.utils.requesters.abstract.AbstractSyncDataRequester", 
    "skeletons.gui.shared.utils.requesters.IEpicMetaGameRequester"
  ]
}

**Additional Topics:** Client-Server Communication, User Interface, Missions and Objectives

### gui.shared.items_cache.EpicMetaGameRequester._preprocessValidData

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, data)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.shared.items_cache.EpicMetaGameRequester"
}

**Additional Topics:** Client-Server Communication, User Interface, Missions and Objectives, Platform and System Integration

### gui.shared.items_cache.EpicMetaGameRequester._requestCache

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.shared.items_cache.EpicMetaGameRequester"
}

**Additional Topics:** Client-Server Communication, User Interface, Missions and Objectives

### gui.shared.items_cache.EpicMetaGameRequester.averageXP

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.shared.items_cache.EpicMetaGameRequester"
}

**Additional Topics:** Client-Server Communication, User Interface, Missions and Objectives

### gui.shared.items_cache.EpicMetaGameRequester.battleCount

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.shared.items_cache.EpicMetaGameRequester"
}

**Additional Topics:** Battle Logic, Client-Server Communication, User Interface, Missions and Objectives

### gui.shared.items_cache.EpicMetaGameRequester.playerLevelInfo

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.shared.items_cache.EpicMetaGameRequester"
}

**Additional Topics:** Client-Server Communication, User Interface, Missions and Objectives

### gui.shared.items_cache.EpicMetaGameRequester.seasonData

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.shared.items_cache.EpicMetaGameRequester"
}

**Additional Topics:** Client-Server Communication, User Interface, Missions and Objectives

### gui.shared.items_cache.EpicMetaGameRequester.selectedSkills

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, vehicleCD)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.shared.items_cache.EpicMetaGameRequester"
}

**Additional Topics:** Client-Server Communication, Crew and Skills, User Interface, Missions and Objectives

### gui.shared.items_cache.EpicMetaGameRequester.skillLevels

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.shared.items_cache.EpicMetaGameRequester"
}

**Additional Topics:** Client-Server Communication, Crew and Skills, User Interface, Missions and Objectives

### gui.shared.items_cache.EpicMetaGameRequester.skillPoints

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.shared.items_cache.EpicMetaGameRequester"
}

**Additional Topics:** Client-Server Communication, Crew and Skills, User Interface, Missions and Objectives

### gui.shared.items_cache.GiftSystemRequester

- Type: class
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "attribute_count": 4, 
  "attribute_names": [
    "_requestCache", 
    "isHistoryReady"
  ], 
  "bases": [
    "gui.shared.utils.requesters.abstract.AbstractSyncDataRequester", 
    "skeletons.gui.shared.utils.requesters.IGiftSystemRequester"
  ]
}

**Additional Topics:** Client-Server Communication, User Interface, Missions and Objectives, Platform and System Integration

### gui.shared.items_cache.GiftSystemRequester._requestCache

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.shared.items_cache.GiftSystemRequester"
}

**Additional Topics:** Client-Server Communication, User Interface, Missions and Objectives, Platform and System Integration

### gui.shared.items_cache.GiftSystemRequester.isHistoryReady

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.shared.items_cache.GiftSystemRequester"
}

**Additional Topics:** Client-Server Communication, User Interface, Missions and Objectives, Platform and System Integration

### gui.shared.items_cache.GoodiesRequester

- Type: class
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "attribute_count": 6, 
  "attribute_names": [
    "_preprocessValidData", 
    "_requestCache", 
    "getActiveClanReserves", 
    "goodies"
  ], 
  "bases": [
    "gui.shared.utils.requesters.abstract.AbstractSyncDataRequester", 
    "skeletons.gui.shared.utils.requesters.IGoodiesRequester"
  ]
}

**Additional Topics:** Client-Server Communication, User Interface, Missions and Objectives, Store and Purchases

### gui.shared.items_cache.GoodiesRequester._preprocessValidData

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, data)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.shared.items_cache.GoodiesRequester"
}

**Additional Topics:** Client-Server Communication, User Interface, Missions and Objectives, Platform and System Integration

### gui.shared.items_cache.GoodiesRequester._requestCache

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.shared.items_cache.GoodiesRequester"
}

**Additional Topics:** Client-Server Communication, User Interface, Missions and Objectives, Store and Purchases

### gui.shared.items_cache.GoodiesRequester.getActiveClanReserves

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.shared.items_cache.GoodiesRequester"
}

**Additional Topics:** Clans and Team Play, Client-Server Communication, User Interface, Missions and Objectives

### gui.shared.items_cache.GoodiesRequester.goodies

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.shared.items_cache.GoodiesRequester"
}

**Additional Topics:** Client-Server Communication, User Interface, Missions and Objectives, Store and Purchases

### gui.shared.items_cache.IItemsCache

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

### gui.shared.items_cache.IItemsCache.compatVehiclesCache

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.shared.items_cache.IItemsCache"
}

**Additional Topics:** User Interface, Vehicles

### gui.shared.items_cache.IItemsCache.fini

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.shared.items_cache.IItemsCache"
}

**Additional Topics:** User Interface

### gui.shared.items_cache.IItemsCache.init

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.shared.items_cache.IItemsCache"
}

**Additional Topics:** User Interface

### gui.shared.items_cache.IItemsCache.items

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.shared.items_cache.IItemsCache"
}

**Additional Topics:** User Interface

### gui.shared.items_cache.IItemsCache.onDisconnected

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.shared.items_cache.IItemsCache"
}

**Additional Topics:** User Interface

### gui.shared.items_cache.IItemsCache.update

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.shared.items_cache.IItemsCache"
}

**Additional Topics:** User Interface

### gui.shared.items_cache.IItemsCache.waitForSync

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.shared.items_cache.IItemsCache"
}

**Additional Topics:** Client-Server Communication, User Interface

### gui.shared.items_cache.InventoryRequester

- Type: class
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "attribute_count": 55, 
  "attribute_names": [
    "CUSTOMIZATION_PROGRESS_DATA", 
    "ITEM_DATA", 
    "OUTFIT_DATA", 
    "TMAN_DATA", 
    "VEH_DATA", 
    "_InventoryRequester__getC11nItemNoveltyDataForVehicle", 
    "_InventoryRequester__getCrewSkinsData", 
    "_InventoryRequester__getCustomizationsData", 
    "_InventoryRequester__getItemsData", 
    "_InventoryRequester__getMaker", 
    "_InventoryRequester__getNewCustomizationsItemsData", 
    "_InventoryRequester__getTankmanData", 
    "_InventoryRequester__getTankmenData", 
    "_InventoryRequester__getVehiclesData", 
    "_InventoryRequester__makeItem", 
    "_InventoryRequester__makeOutfit", 
    "_InventoryRequester__makeSimpleItem", 
    "_InventoryRequester__makeTankman", 
    "_InventoryRequester__makeVehicle", 
    "_InventoryRequester__updateC11nProgressionDataForItem", 
    "_requestCache", 
    "_response", 
    "clear", 
    "getC11nItemAppliedOnVehicleCount", 
    "getC11nItemAppliedVehicles", 
    "getC11nItemNoveltyData", 
    "getC11nItemsNoveltyCounters", 
    "getC11nProgressionData", 
    "getC11nProgressionDataForItem", 
    "getC11nProgressionDataForVehicle", 
    "getC11nSerialNumber", 
    "getDynSlotTypeID", 
    "getFreeSlots", 
    "getInstalledEnhancements", 
    "getInvIDsIterator", 
    "getInventoryEnhancements", 
    "getItemData", 
    "getItems", 
    "getItemsData", 
    "getIventoryVehiclesCDs", 
    "getOutfitData", 
    "getPreviousItem", 
    "getTankmanData", 
    "getVehExtData", 
    "getVehPostProgression", 
    "getVehPostProgressionFeaturesListByCD", 
    "getVehicleData", 
    "initC11nItemsNoveltyData", 
    "invalidateItem", 
    "updateC11nItemNoveltyData", 
    "updateC11nProgressionData", 
    "updateC11nProgressionDataForItem"
  ], 
  "bases": [
    "gui.shared.utils.requesters.abstract.AbstractSyncDataRequester", 
    "skeletons.gui.shared.utils.requesters.IInventoryRequester"
  ]
}

**Additional Topics:** Client-Server Communication, User Interface, Missions and Objectives

### gui.shared.items_cache.InventoryRequester.CUSTOMIZATION_PROGRESS_DATA

- Type: method
- Evidence Levels: CONFIRMED

**Documentation:**

CUSTOMIZATION_PROGRESS_DATA(currentLevel, currentProgressOnLevel, maxProgressOnLevel)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.shared.items_cache.InventoryRequester"
}

**Additional Topics:** Client-Server Communication, Vehicle Customization, User Interface, Hangar and Garage

### gui.shared.items_cache.InventoryRequester.ITEM_DATA

- Type: method
- Evidence Levels: CONFIRMED

**Documentation:**

ITEM_DATA(compDescr, descriptor, count)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.shared.items_cache.InventoryRequester"
}

**Additional Topics:** Client-Server Communication, User Interface, Missions and Objectives, Python API and Object Model

### gui.shared.items_cache.InventoryRequester.OUTFIT_DATA

- Type: method
- Evidence Levels: CONFIRMED

**Documentation:**

OUTFIT_DATA(compDescr, flags)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.shared.items_cache.InventoryRequester"
}

**Additional Topics:** Client-Server Communication, User Interface, Missions and Objectives

### gui.shared.items_cache.InventoryRequester.TMAN_DATA

- Type: method
- Evidence Levels: CONFIRMED

**Documentation:**

TMAN_DATA(compDescr, descriptor, vehicle, invID)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.shared.items_cache.InventoryRequester"
}

**Additional Topics:** Client-Server Communication, User Interface, Missions and Objectives, Python API and Object Model

### gui.shared.items_cache.InventoryRequester.VEH_DATA

- Type: method
- Evidence Levels: CONFIRMED

**Documentation:**

VEH_DATA(compDescr, descriptor, invID, crew)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.shared.items_cache.InventoryRequester"
}

**Additional Topics:** Client-Server Communication, Crew and Skills, User Interface, Missions and Objectives

### gui.shared.items_cache.InventoryRequester._InventoryRequester__getC11nItemNoveltyDataForVehicle

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, vehicleType)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.shared.items_cache.InventoryRequester"
}

**Additional Topics:** Client-Server Communication, User Interface, Missions and Objectives, Vehicles

### gui.shared.items_cache.InventoryRequester._InventoryRequester__getCrewSkinsData

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, idx)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.shared.items_cache.InventoryRequester"
}

**Additional Topics:** Client-Server Communication, Crew and Skills, User Interface, Missions and Objectives

### gui.shared.items_cache.InventoryRequester._InventoryRequester__getCustomizationsData

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, intCD)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.shared.items_cache.InventoryRequester"
}

**Additional Topics:** Client-Server Communication, Vehicle Customization, User Interface, Hangar and Garage

### gui.shared.items_cache.InventoryRequester._InventoryRequester__getItemsData

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.shared.items_cache.InventoryRequester"
}

**Additional Topics:** Client-Server Communication, User Interface, Missions and Objectives

### gui.shared.items_cache.InventoryRequester._InventoryRequester__getMaker

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, itemTypeID)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.shared.items_cache.InventoryRequester"
}

**Additional Topics:** Client-Server Communication, User Interface, Missions and Objectives

### gui.shared.items_cache.InventoryRequester._InventoryRequester__getNewCustomizationsItemsData

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, intCD)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.shared.items_cache.InventoryRequester"
}

**Additional Topics:** Client-Server Communication, Vehicle Customization, User Interface, Hangar and Garage

### gui.shared.items_cache.InventoryRequester._InventoryRequester__getTankmanData

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, tankmanItemsData, invID)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.shared.items_cache.InventoryRequester"
}

**Additional Topics:** Client-Server Communication, User Interface, Missions and Objectives, Vehicles

### gui.shared.items_cache.InventoryRequester._InventoryRequester__getTankmenData

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.shared.items_cache.InventoryRequester"
}

**Additional Topics:** Client-Server Communication, User Interface, Missions and Objectives, Vehicles

### gui.shared.items_cache.InventoryRequester._InventoryRequester__getVehiclesData

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.shared.items_cache.InventoryRequester"
}

**Additional Topics:** Client-Server Communication, User Interface, Missions and Objectives, Vehicles

### gui.shared.items_cache.InventoryRequester._InventoryRequester__makeItem

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, itemTypeID, invDataIdx)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.shared.items_cache.InventoryRequester"
}

**Additional Topics:** Client-Server Communication, User Interface, Missions and Objectives

### gui.shared.items_cache.InventoryRequester._InventoryRequester__makeOutfit

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, intCD, season)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.shared.items_cache.InventoryRequester"
}

**Additional Topics:** Client-Server Communication, User Interface, Missions and Objectives

### gui.shared.items_cache.InventoryRequester._InventoryRequester__makeSimpleItem

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, typeCompDescr)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.shared.items_cache.InventoryRequester"
}

**Additional Topics:** Client-Server Communication, User Interface, Missions and Objectives

### gui.shared.items_cache.InventoryRequester._InventoryRequester__makeTankman

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, tmanInvID)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.shared.items_cache.InventoryRequester"
}

**Additional Topics:** Client-Server Communication, User Interface, Missions and Objectives, Vehicles

### gui.shared.items_cache.InventoryRequester._InventoryRequester__makeVehicle

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, vehInvID)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.shared.items_cache.InventoryRequester"
}

**Additional Topics:** Client-Server Communication, User Interface, Missions and Objectives, Vehicles

### gui.shared.items_cache.InventoryRequester._InventoryRequester__updateC11nProgressionDataForItem

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, itemIntCD, itemData)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.shared.items_cache.InventoryRequester"
}

**Additional Topics:** Client-Server Communication, User Interface, Missions and Objectives, Progression and Economy

### gui.shared.items_cache.InventoryRequester._requestCache

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.shared.items_cache.InventoryRequester"
}

**Additional Topics:** Client-Server Communication, User Interface, Missions and Objectives

### gui.shared.items_cache.InventoryRequester._response

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.shared.items_cache.InventoryRequester"
}

**Additional Topics:** Client-Server Communication, User Interface, Missions and Objectives

### gui.shared.items_cache.InventoryRequester.clear

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.shared.items_cache.InventoryRequester"
}

**Additional Topics:** Client-Server Communication, User Interface, Missions and Objectives

### gui.shared.items_cache.InventoryRequester.getC11nItemAppliedOnVehicleCount

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, itemCD, vehicleIntCD)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.shared.items_cache.InventoryRequester"
}

**Additional Topics:** Client-Server Communication, User Interface, Missions and Objectives, Vehicles

### gui.shared.items_cache.InventoryRequester.getC11nItemAppliedVehicles

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, itemCD)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.shared.items_cache.InventoryRequester"
}

**Additional Topics:** Client-Server Communication, User Interface, Missions and Objectives, Vehicles

### gui.shared.items_cache.InventoryRequester.getC11nItemNoveltyData

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, itemIntCD)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.shared.items_cache.InventoryRequester"
}

**Additional Topics:** Client-Server Communication, User Interface, Missions and Objectives

### gui.shared.items_cache.InventoryRequester.getC11nItemsNoveltyCounters

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, vehicleType)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.shared.items_cache.InventoryRequester"
}

**Additional Topics:** Statistics and Analytics, Client-Server Communication, User Interface, Missions and Objectives

### gui.shared.items_cache.InventoryRequester.getC11nProgressionData

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, itemIntCD, vehicleIntCD)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.shared.items_cache.InventoryRequester"
}

**Additional Topics:** Client-Server Communication, User Interface, Missions and Objectives, Progression and Economy

### gui.shared.items_cache.InventoryRequester.getC11nProgressionDataForItem

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, itemIntCD)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.shared.items_cache.InventoryRequester"
}

**Additional Topics:** Client-Server Communication, User Interface, Missions and Objectives, Progression and Economy

### gui.shared.items_cache.InventoryRequester.getC11nProgressionDataForVehicle

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, vehicleIntCD)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.shared.items_cache.InventoryRequester"
}

**Additional Topics:** Client-Server Communication, User Interface, Missions and Objectives, Progression and Economy

### gui.shared.items_cache.InventoryRequester.getC11nSerialNumber

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, itemCD)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.shared.items_cache.InventoryRequester"
}

**Additional Topics:** Client-Server Communication, User Interface, Missions and Objectives

### gui.shared.items_cache.InventoryRequester.getDynSlotTypeID

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, vehIntCD)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.shared.items_cache.InventoryRequester"
}

**Additional Topics:** Client-Server Communication, User Interface, Missions and Objectives

### gui.shared.items_cache.InventoryRequester.getFreeSlots

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, vehiclesSlots)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.shared.items_cache.InventoryRequester"
}

**Additional Topics:** Client-Server Communication, User Interface, Missions and Objectives

### gui.shared.items_cache.InventoryRequester.getInstalledEnhancements

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.shared.items_cache.InventoryRequester"
}

**Additional Topics:** Client-Server Communication, User Interface, Missions and Objectives

### gui.shared.items_cache.InventoryRequester.getInvIDsIterator

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.shared.items_cache.InventoryRequester"
}

**Additional Topics:** Client-Server Communication, User Interface, Missions and Objectives

### gui.shared.items_cache.InventoryRequester.getInventoryEnhancements

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.shared.items_cache.InventoryRequester"
}

**Additional Topics:** Client-Server Communication, User Interface, Missions and Objectives

### gui.shared.items_cache.InventoryRequester.getItemData

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, typeCompDescr)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.shared.items_cache.InventoryRequester"
}

**Additional Topics:** Client-Server Communication, User Interface, Missions and Objectives

### gui.shared.items_cache.InventoryRequester.getItems

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.shared.items_cache.InventoryRequester"
}

**Additional Topics:** Client-Server Communication, User Interface, Missions and Objectives

### gui.shared.items_cache.InventoryRequester.getItemsData

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, itemTypeID)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.shared.items_cache.InventoryRequester"
}

**Additional Topics:** Client-Server Communication, User Interface, Missions and Objectives

### gui.shared.items_cache.InventoryRequester.getIventoryVehiclesCDs

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.shared.items_cache.InventoryRequester"
}

**Additional Topics:** Client-Server Communication, User Interface, Missions and Objectives, Vehicles

### gui.shared.items_cache.InventoryRequester.getOutfitData

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, intCD, season)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.shared.items_cache.InventoryRequester"
}

**Additional Topics:** Client-Server Communication, User Interface, Missions and Objectives

### gui.shared.items_cache.InventoryRequester.getPreviousItem

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, itemTypeID, invDataIdx)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.shared.items_cache.InventoryRequester"
}

**Additional Topics:** Client-Server Communication, User Interface, Missions and Objectives

### gui.shared.items_cache.InventoryRequester.getTankmanData

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, tmanInvID)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.shared.items_cache.InventoryRequester"
}

**Additional Topics:** Client-Server Communication, User Interface, Missions and Objectives, Vehicles

### gui.shared.items_cache.InventoryRequester.getVehExtData

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, vehIntCD)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.shared.items_cache.InventoryRequester"
}

**Additional Topics:** Client-Server Communication, User Interface, Missions and Objectives

### gui.shared.items_cache.InventoryRequester.getVehPostProgression

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, vehIntCD)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.shared.items_cache.InventoryRequester"
}

**Additional Topics:** Client-Server Communication, User Interface, Missions and Objectives, Progression and Economy

### gui.shared.items_cache.InventoryRequester.getVehPostProgressionFeaturesListByCD

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, vehIntCD)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.shared.items_cache.InventoryRequester"
}

**Additional Topics:** Client-Server Communication, User Interface, Missions and Objectives, Progression and Economy

### gui.shared.items_cache.InventoryRequester.getVehicleData

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, vehInvID)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.shared.items_cache.InventoryRequester"
}

**Additional Topics:** Client-Server Communication, User Interface, Missions and Objectives, Vehicles

### gui.shared.items_cache.InventoryRequester.initC11nItemsNoveltyData

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.shared.items_cache.InventoryRequester"
}

**Additional Topics:** Client-Server Communication, User Interface, Missions and Objectives

### gui.shared.items_cache.InventoryRequester.invalidateItem

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, itemTypeID, invIdx)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.shared.items_cache.InventoryRequester"
}

**Additional Topics:** Client-Server Communication, User Interface, Missions and Objectives, Security and Validation

### gui.shared.items_cache.InventoryRequester.updateC11nItemNoveltyData

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, itemIntCD)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.shared.items_cache.InventoryRequester"
}

**Additional Topics:** Client-Server Communication, User Interface, Missions and Objectives

### gui.shared.items_cache.InventoryRequester.updateC11nProgressionData

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.shared.items_cache.InventoryRequester"
}

**Additional Topics:** Client-Server Communication, User Interface, Missions and Objectives, Progression and Economy

### gui.shared.items_cache.InventoryRequester.updateC11nProgressionDataForItem

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, itemIntCD)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.shared.items_cache.InventoryRequester"
}

**Additional Topics:** Client-Server Communication, User Interface, Missions and Objectives, Progression and Economy

### gui.shared.items_cache.ItemsCache

- Type: class
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "attribute_count": 20, 
  "attribute_names": [
    "_ItemsCache__invalidateData", 
    "_ItemsCache__invalidateFullData", 
    "_ItemsCache__pe_onDossiersResync", 
    "_ItemsCache__pe_onInventoryResync", 
    "_ItemsCache__pe_onStatsResync", 
    "_onCenterIsLongDisconnected", 
    "_onResync", 
    "clear", 
    "compatVehiclesCache", 
    "fini", 
    "init", 
    "isSynced", 
    "items", 
    "onDisconnected", 
    "request", 
    "update", 
    "waitForSync"
  ], 
  "bases": [
    "skeletons.gui.shared.IItemsCache"
  ]
}

**Additional Topics:** User Interface

### gui.shared.items_cache.ItemsCache._ItemsCache__invalidateData

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (*args, **kwargs)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.shared.items_cache.ItemsCache"
}

**Additional Topics:** User Interface, Security and Validation

### gui.shared.items_cache.ItemsCache._ItemsCache__invalidateFullData

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (*args, **kwargs)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.shared.items_cache.ItemsCache"
}

**Additional Topics:** User Interface, Security and Validation

### gui.shared.items_cache.ItemsCache._ItemsCache__pe_onDossiersResync

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, *args)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.shared.items_cache.ItemsCache"
}

**Additional Topics:** Client-Server Communication, User Interface

### gui.shared.items_cache.ItemsCache._ItemsCache__pe_onInventoryResync

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, *args)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.shared.items_cache.ItemsCache"
}

**Additional Topics:** Client-Server Communication, User Interface

### gui.shared.items_cache.ItemsCache._ItemsCache__pe_onStatsResync

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, *args)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.shared.items_cache.ItemsCache"
}

**Additional Topics:** Client-Server Communication, User Interface

### gui.shared.items_cache.ItemsCache._onResync

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, reason)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.shared.items_cache.ItemsCache"
}

**Additional Topics:** Client-Server Communication, User Interface

### gui.shared.items_cache.ItemsCache.clear

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.shared.items_cache.ItemsCache"
}

**Additional Topics:** User Interface

### gui.shared.items_cache.ItemsCache.fini

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.shared.items_cache.ItemsCache"
}

**Additional Topics:** User Interface

### gui.shared.items_cache.ItemsCache.isSynced

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.shared.items_cache.ItemsCache"
}

**Additional Topics:** Client-Server Communication, User Interface

### gui.shared.items_cache.ItemsCache.items

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.shared.items_cache.ItemsCache"
}

**Additional Topics:** User Interface

### gui.shared.items_cache.ItemsCache.onDisconnected

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.shared.items_cache.ItemsCache"
}

**Additional Topics:** User Interface

### gui.shared.items_cache.ItemsCache.request

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.shared.items_cache.ItemsCache"
}

**Additional Topics:** Client-Server Communication, User Interface, Missions and Objectives

### gui.shared.items_cache.ItemsCache.update

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (*args, **kwargs)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.shared.items_cache.ItemsCache"
}

**Additional Topics:** User Interface

### gui.shared.items_cache.ItemsCache.waitForSync

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.shared.items_cache.ItemsCache"
}

**Additional Topics:** Client-Server Communication, User Interface

### gui.shared.items_cache.LOG_DEBUG

- Type: function
- Evidence Levels: CONFIRMED
- Signature: (*args, **kwargs)

**Attributes and Metadata (JSON):**

{
  "callable": true
}

**Additional Topics:** User Interface, Logging and Diagnostics

### gui.shared.items_cache.PetRequesterRequester

- Type: class
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "attribute_count": 18, 
  "attribute_names": [
    "_PetRequesterRequester__getSynergyStorage", 
    "_preprocessValidData", 
    "_requestCache", 
    "dataKey", 
    "getActiveBonus", 
    "getActiveEventID", 
    "getActivePetID", 
    "getAppliedBonusCount", 
    "getBonuses", 
    "getFirstClickedSynergyPets", 
    "getSelectedName", 
    "getStateBehavior", 
    "getSynergyLevel", 
    "getSynergyPoints", 
    "getUnlockedPetIDs", 
    "isPetUnlocked"
  ], 
  "bases": [
    "gui.shared.utils.requesters.abstract.AbstractSyncDataRequester", 
    "skeletons.gui.shared.utils.requesters.IPetSystemRequester"
  ]
}

**Additional Topics:** Client-Server Communication, User Interface, Missions and Objectives

### gui.shared.items_cache.PetRequesterRequester._PetRequesterRequester__getSynergyStorage

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, petID)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.shared.items_cache.PetRequesterRequester"
}

**Additional Topics:** Client-Server Communication, User Interface, Missions and Objectives

### gui.shared.items_cache.PetRequesterRequester._preprocessValidData

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, data)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.shared.items_cache.PetRequesterRequester"
}

**Additional Topics:** Client-Server Communication, User Interface, Missions and Objectives, Platform and System Integration

### gui.shared.items_cache.PetRequesterRequester._requestCache

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.shared.items_cache.PetRequesterRequester"
}

**Additional Topics:** Client-Server Communication, User Interface, Missions and Objectives

### gui.shared.items_cache.PetRequesterRequester.getActiveBonus

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.shared.items_cache.PetRequesterRequester"
}

**Additional Topics:** Client-Server Communication, User Interface, Missions and Objectives

### gui.shared.items_cache.PetRequesterRequester.getActiveEventID

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.shared.items_cache.PetRequesterRequester"
}

**Additional Topics:** Client-Server Communication, Events and Handlers, User Interface, Missions and Objectives

### gui.shared.items_cache.PetRequesterRequester.getActivePetID

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.shared.items_cache.PetRequesterRequester"
}

**Additional Topics:** Client-Server Communication, User Interface, Missions and Objectives

### gui.shared.items_cache.PetRequesterRequester.getAppliedBonusCount

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.shared.items_cache.PetRequesterRequester"
}

**Additional Topics:** Client-Server Communication, User Interface, Missions and Objectives

### gui.shared.items_cache.PetRequesterRequester.getBonuses

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.shared.items_cache.PetRequesterRequester"
}

**Additional Topics:** Client-Server Communication, User Interface, Missions and Objectives

### gui.shared.items_cache.PetRequesterRequester.getFirstClickedSynergyPets

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.shared.items_cache.PetRequesterRequester"
}

**Additional Topics:** Client-Server Communication, User Interface, Missions and Objectives

### gui.shared.items_cache.PetRequesterRequester.getSelectedName

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, petID)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.shared.items_cache.PetRequesterRequester"
}

**Additional Topics:** Client-Server Communication, User Interface, Missions and Objectives

### gui.shared.items_cache.PetRequesterRequester.getStateBehavior

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.shared.items_cache.PetRequesterRequester"
}

**Additional Topics:** Client-Server Communication, User Interface, Missions and Objectives

### gui.shared.items_cache.PetRequesterRequester.getSynergyLevel

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, petID)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.shared.items_cache.PetRequesterRequester"
}

**Additional Topics:** Client-Server Communication, User Interface, Missions and Objectives

### gui.shared.items_cache.PetRequesterRequester.getSynergyPoints

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, petID)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.shared.items_cache.PetRequesterRequester"
}

**Additional Topics:** Client-Server Communication, User Interface, Missions and Objectives

### gui.shared.items_cache.PetRequesterRequester.getUnlockedPetIDs

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.shared.items_cache.PetRequesterRequester"
}

**Additional Topics:** Client-Server Communication, User Interface, Missions and Objectives

### gui.shared.items_cache.PetRequesterRequester.isPetUnlocked

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, petID)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.shared.items_cache.PetRequesterRequester"
}

**Additional Topics:** Client-Server Communication, User Interface, Missions and Objectives

### gui.shared.items_cache.RankedRequester

- Type: class
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "attribute_count": 14, 
  "attribute_names": [
    "_preprocessValidData", 
    "_requestCache", 
    "accRank", 
    "dailyBonusBattles", 
    "divisionsStats", 
    "maxRank", 
    "persistentBonusBattles", 
    "season", 
    "seasonEfficiencyStamp", 
    "seasonStepsCount", 
    "shields", 
    "stepsCount"
  ], 
  "bases": [
    "gui.shared.utils.requesters.abstract.AbstractSyncDataRequester", 
    "skeletons.gui.shared.utils.requesters.IRankedRequester"
  ]
}

**Additional Topics:** Battle Modes and Scenarios, Client-Server Communication, User Interface, Missions and Objectives

### gui.shared.items_cache.RankedRequester._preprocessValidData

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, data)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.shared.items_cache.RankedRequester"
}

**Additional Topics:** Battle Modes and Scenarios, Client-Server Communication, User Interface, Missions and Objectives

### gui.shared.items_cache.RankedRequester._requestCache

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.shared.items_cache.RankedRequester"
}

**Additional Topics:** Battle Modes and Scenarios, Client-Server Communication, User Interface, Missions and Objectives

### gui.shared.items_cache.RankedRequester.accRank

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.shared.items_cache.RankedRequester"
}

**Additional Topics:** Battle Modes and Scenarios, Client-Server Communication, User Interface, Missions and Objectives

### gui.shared.items_cache.RankedRequester.dailyBonusBattles

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.shared.items_cache.RankedRequester"
}

**Additional Topics:** Battle Logic, Battle Modes and Scenarios, Client-Server Communication, User Interface

### gui.shared.items_cache.RankedRequester.divisionsStats

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.shared.items_cache.RankedRequester"
}

**Additional Topics:** Battle Modes and Scenarios, Client-Server Communication, User Interface, Missions and Objectives

### gui.shared.items_cache.RankedRequester.maxRank

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.shared.items_cache.RankedRequester"
}

**Additional Topics:** Battle Modes and Scenarios, Client-Server Communication, User Interface, Missions and Objectives

### gui.shared.items_cache.RankedRequester.persistentBonusBattles

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.shared.items_cache.RankedRequester"
}

**Additional Topics:** Battle Logic, Battle Modes and Scenarios, Client-Server Communication, User Interface

### gui.shared.items_cache.RankedRequester.season

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.shared.items_cache.RankedRequester"
}

**Additional Topics:** Battle Modes and Scenarios, Client-Server Communication, User Interface, Missions and Objectives

### gui.shared.items_cache.RankedRequester.seasonEfficiencyStamp

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.shared.items_cache.RankedRequester"
}

**Additional Topics:** Battle Modes and Scenarios, Client-Server Communication, User Interface, Missions and Objectives

### gui.shared.items_cache.RankedRequester.seasonStepsCount

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.shared.items_cache.RankedRequester"
}

**Additional Topics:** Battle Modes and Scenarios, Client-Server Communication, User Interface, Missions and Objectives

### gui.shared.items_cache.RankedRequester.shields

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.shared.items_cache.RankedRequester"
}

**Additional Topics:** Battle Modes and Scenarios, Client-Server Communication, User Interface, Missions and Objectives

### gui.shared.items_cache.RankedRequester.stepsCount

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.shared.items_cache.RankedRequester"
}

**Additional Topics:** Battle Modes and Scenarios, Client-Server Communication, User Interface, Missions and Objectives

### gui.shared.items_cache.SessionStatsRequester

- Type: class
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "attribute_count": 10, 
  "attribute_names": [
    "_SessionStatsRequester__getStats", 
    "_SessionStatsRequester__getWtr", 
    "_requestCache", 
    "getAccountStats", 
    "getAccountWtr", 
    "getStatsVehList", 
    "getVehiclesStats", 
    "settingsCore"
  ], 
  "bases": [
    "gui.shared.utils.requesters.abstract.AbstractSyncDataRequester", 
    "skeletons.gui.shared.utils.requesters.ISessionStatsRequester"
  ]
}

**Additional Topics:** Client-Server Communication, User Interface, Missions and Objectives

### gui.shared.items_cache.SessionStatsRequester._SessionStatsRequester__getStats

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.shared.items_cache.SessionStatsRequester"
}

**Additional Topics:** Client-Server Communication, User Interface, Missions and Objectives

### gui.shared.items_cache.SessionStatsRequester._SessionStatsRequester__getWtr

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.shared.items_cache.SessionStatsRequester"
}

**Additional Topics:** Client-Server Communication, User Interface, Missions and Objectives

### gui.shared.items_cache.SessionStatsRequester._requestCache

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.shared.items_cache.SessionStatsRequester"
}

**Additional Topics:** Client-Server Communication, User Interface, Missions and Objectives

### gui.shared.items_cache.SessionStatsRequester.getAccountStats

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, arenaType)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.shared.items_cache.SessionStatsRequester"
}

**Additional Topics:** Client-Server Communication, User Interface, Missions and Objectives

### gui.shared.items_cache.SessionStatsRequester.getAccountWtr

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.shared.items_cache.SessionStatsRequester"
}

**Additional Topics:** Client-Server Communication, User Interface, Missions and Objectives

### gui.shared.items_cache.SessionStatsRequester.getStatsVehList

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, arenaType)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.shared.items_cache.SessionStatsRequester"
}

**Additional Topics:** Client-Server Communication, User Interface, Missions and Objectives

### gui.shared.items_cache.SessionStatsRequester.getVehiclesStats

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, arenaType, vehId)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.shared.items_cache.SessionStatsRequester"
}

**Additional Topics:** Client-Server Communication, User Interface, Missions and Objectives, Vehicles

### gui.shared.items_cache.ShopRequester

- Type: class
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "attribute_count": 28, 
  "attribute_names": [
    "_ShopRequester__applyGoodyToStudyCost", 
    "_ShopRequester__getDiscountsDescriptionsByTarget", 
    "_ShopRequester__getPriceWithDiscount", 
    "_ShopRequester__personalDiscountsByTarget", 
    "_preprocessValidData", 
    "_requestCache", 
    "_response", 
    "bestGoody", 
    "clear", 
    "customRoleSlotChangeCost", 
    "getPersonalVehicleDiscountPrice", 
    "getPetCostWithDiscount", 
    "getPremiumCostWithDiscount", 
    "getTankmanCostItemPrices", 
    "getTankmanCostWithGoodyDiscount", 
    "getValue", 
    "getVehicleDiscountDescriptions", 
    "getVehicleSlotsItemPrice", 
    "getVehicleSlotsPrice", 
    "isActionOnPremium", 
    "personalPetDiscounts", 
    "personalPremiumPacketsDiscounts", 
    "personalSlotDiscounts", 
    "personalTankmanDiscounts", 
    "personalVehicleDiscounts"
  ], 
  "bases": [
    "gui.shared.utils.requesters.abstract.AbstractSyncDataRequester", 
    "gui.shared.utils.requesters.ShopRequester.ShopCommonStats", 
    "skeletons.gui.shared.utils.requesters.IShopRequester"
  ]
}

**Additional Topics:** Client-Server Communication, User Interface, Missions and Objectives, Store and Purchases

### gui.shared.items_cache.ShopRequester._ShopRequester__applyGoodyToStudyCost

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, prices, goody)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.shared.items_cache.ShopRequester"
}

**Additional Topics:** Client-Server Communication, User Interface, Missions and Objectives, Store and Purchases

### gui.shared.items_cache.ShopRequester._ShopRequester__getDiscountsDescriptionsByTarget

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, targetType)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.shared.items_cache.ShopRequester"
}

**Additional Topics:** Client-Server Communication, User Interface, Missions and Objectives, Store and Purchases

### gui.shared.items_cache.ShopRequester._ShopRequester__getPriceWithDiscount

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (price, resourceData)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.shared.items_cache.ShopRequester"
}

**Additional Topics:** Client-Server Communication, User Interface, Missions and Objectives, Store and Purchases

### gui.shared.items_cache.ShopRequester._ShopRequester__personalDiscountsByTarget

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, targetType)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.shared.items_cache.ShopRequester"
}

**Additional Topics:** Client-Server Communication, User Interface, Missions and Objectives, Store and Purchases

### gui.shared.items_cache.ShopRequester._preprocessValidData

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, data)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.shared.items_cache.ShopRequester"
}

**Additional Topics:** Client-Server Communication, User Interface, Missions and Objectives, Platform and System Integration

### gui.shared.items_cache.ShopRequester._requestCache

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.shared.items_cache.ShopRequester"
}

**Additional Topics:** Client-Server Communication, User Interface, Missions and Objectives, Store and Purchases

### gui.shared.items_cache.ShopRequester._response

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.shared.items_cache.ShopRequester"
}

**Additional Topics:** Client-Server Communication, User Interface, Missions and Objectives, Store and Purchases

### gui.shared.items_cache.ShopRequester.bestGoody

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, goodies)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.shared.items_cache.ShopRequester"
}

**Additional Topics:** Client-Server Communication, User Interface, Missions and Objectives, Store and Purchases

### gui.shared.items_cache.ShopRequester.clear

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.shared.items_cache.ShopRequester"
}

**Additional Topics:** Client-Server Communication, User Interface, Missions and Objectives, Store and Purchases

### gui.shared.items_cache.ShopRequester.customRoleSlotChangeCost

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.shared.items_cache.ShopRequester"
}

**Additional Topics:** Client-Server Communication, User Interface, Missions and Objectives, Store and Purchases

### gui.shared.items_cache.ShopRequester.getPersonalVehicleDiscountPrice

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, typeCompDescr)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.shared.items_cache.ShopRequester"
}

**Additional Topics:** Client-Server Communication, User Interface, Missions and Objectives, Store and Purchases

### gui.shared.items_cache.ShopRequester.getPetCostWithDiscount

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, petPrice)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.shared.items_cache.ShopRequester"
}

**Additional Topics:** Client-Server Communication, User Interface, Missions and Objectives, Store and Purchases

### gui.shared.items_cache.ShopRequester.getPremiumCostWithDiscount

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.shared.items_cache.ShopRequester"
}

**Additional Topics:** Store and Purchases, Client-Server Communication, User Interface, Missions and Objectives

### gui.shared.items_cache.ShopRequester.getTankmanCostItemPrices

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, vehLevel)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.shared.items_cache.ShopRequester"
}

**Additional Topics:** Client-Server Communication, User Interface, Missions and Objectives, Store and Purchases

### gui.shared.items_cache.ShopRequester.getTankmanCostWithGoodyDiscount

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, vehLevel)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.shared.items_cache.ShopRequester"
}

**Additional Topics:** Client-Server Communication, User Interface, Missions and Objectives, Store and Purchases

### gui.shared.items_cache.ShopRequester.getValue

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.shared.items_cache.ShopRequester"
}

**Additional Topics:** Client-Server Communication, User Interface, Missions and Objectives, Store and Purchases

### gui.shared.items_cache.ShopRequester.getVehicleDiscountDescriptions

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.shared.items_cache.ShopRequester"
}

**Additional Topics:** Client-Server Communication, User Interface, Missions and Objectives, Store and Purchases

### gui.shared.items_cache.ShopRequester.getVehicleSlotsItemPrice

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, currentSlotsCount)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.shared.items_cache.ShopRequester"
}

**Additional Topics:** Client-Server Communication, User Interface, Missions and Objectives, Store and Purchases

### gui.shared.items_cache.ShopRequester.getVehicleSlotsPrice

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, currentSlotsCount)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.shared.items_cache.ShopRequester"
}

**Additional Topics:** Client-Server Communication, User Interface, Missions and Objectives, Store and Purchases

### gui.shared.items_cache.ShopRequester.isActionOnPremium

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.shared.items_cache.ShopRequester"
}

**Additional Topics:** Store and Purchases, Client-Server Communication, User Interface, Missions and Objectives

### gui.shared.items_cache.ShopRequester.personalPetDiscounts

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.shared.items_cache.ShopRequester"
}

**Additional Topics:** Client-Server Communication, User Interface, Missions and Objectives, Store and Purchases

### gui.shared.items_cache.ShopRequester.personalPremiumPacketsDiscounts

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.shared.items_cache.ShopRequester"
}

**Additional Topics:** Store and Purchases, Client-Server Communication, User Interface, Missions and Objectives

### gui.shared.items_cache.ShopRequester.personalSlotDiscounts

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.shared.items_cache.ShopRequester"
}

**Additional Topics:** Client-Server Communication, User Interface, Missions and Objectives, Store and Purchases

### gui.shared.items_cache.ShopRequester.personalTankmanDiscounts

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.shared.items_cache.ShopRequester"
}

**Additional Topics:** Client-Server Communication, User Interface, Missions and Objectives, Store and Purchases

### gui.shared.items_cache.ShopRequester.personalVehicleDiscounts

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.shared.items_cache.ShopRequester"
}

**Additional Topics:** Client-Server Communication, User Interface, Missions and Objectives, Store and Purchases

### gui.shared.items_cache.SoftException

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

**Additional Topics:** User Interface, Logging and Diagnostics

### gui.shared.items_cache.StatsRequester

- Type: class
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "attribute_count": 82, 
  "attribute_names": [
    "SPA", 
    "_preprocessValidData", 
    "_requestCache", 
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
    "getDailyTimeLimits", 
    "getDynamicMoney", 
    "getMapsBlackList", 
    "getMaxResearchedLevel", 
    "getMaxResearchedLevelByNations", 
    "getMoneyExt", 
    "getPlayTimeLimits", 
    "getTelecomBundleId", 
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
    "isSubscriptionEnabled", 
    "isTeamKiller", 
    "lobbyContext", 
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
    "vehiclesXPs", 
    "wallet", 
    "wotPlusController"
  ], 
  "bases": [
    "gui.shared.utils.requesters.abstract.AbstractSyncDataRequester", 
    "skeletons.gui.shared.utils.requesters.IStatsRequester"
  ]
}

**Additional Topics:** Client-Server Communication, User Interface, Missions and Objectives

### gui.shared.items_cache.StatsRequester.SPA

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.shared.items_cache.StatsRequester"
}

**Additional Topics:** Client-Server Communication, User Interface, Missions and Objectives

### gui.shared.items_cache.StatsRequester._preprocessValidData

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, data)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.shared.items_cache.StatsRequester"
}

**Additional Topics:** Client-Server Communication, User Interface, Missions and Objectives, Platform and System Integration

### gui.shared.items_cache.StatsRequester._requestCache

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.shared.items_cache.StatsRequester"
}

**Additional Topics:** Client-Server Communication, User Interface, Missions and Objectives

### gui.shared.items_cache.StatsRequester.accountDossier

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.shared.items_cache.StatsRequester"
}

**Additional Topics:** Client-Server Communication, User Interface, Missions and Objectives

### gui.shared.items_cache.StatsRequester.activePremiumExpiryTime

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.shared.items_cache.StatsRequester"
}

**Additional Topics:** Client-Server Communication, User Interface, Missions and Objectives, Store and Purchases

### gui.shared.items_cache.StatsRequester.activePremiumType

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.shared.items_cache.StatsRequester"
}

**Additional Topics:** Client-Server Communication, User Interface, Missions and Objectives, Store and Purchases

### gui.shared.items_cache.StatsRequester.actualBpcoin

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.shared.items_cache.StatsRequester"
}

**Additional Topics:** Client-Server Communication, User Interface, Missions and Objectives

### gui.shared.items_cache.StatsRequester.actualCredits

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.shared.items_cache.StatsRequester"
}

**Additional Topics:** Client-Server Communication, User Interface, Missions and Objectives, Progression and Economy

### gui.shared.items_cache.StatsRequester.actualCrystal

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.shared.items_cache.StatsRequester"
}

**Additional Topics:** Client-Server Communication, User Interface, Missions and Objectives

### gui.shared.items_cache.StatsRequester.actualEquipCoin

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.shared.items_cache.StatsRequester"
}

**Additional Topics:** Client-Server Communication, User Interface, Missions and Objectives

### gui.shared.items_cache.StatsRequester.actualEventCoin

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.shared.items_cache.StatsRequester"
}

**Additional Topics:** Client-Server Communication, Events and Handlers, User Interface, Missions and Objectives

### gui.shared.items_cache.StatsRequester.actualFreeXP

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.shared.items_cache.StatsRequester"
}

**Additional Topics:** Client-Server Communication, User Interface, Missions and Objectives

### gui.shared.items_cache.StatsRequester.actualGold

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.shared.items_cache.StatsRequester"
}

**Additional Topics:** Client-Server Communication, User Interface, Missions and Objectives

### gui.shared.items_cache.StatsRequester.actualMoney

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.shared.items_cache.StatsRequester"
}

**Additional Topics:** Client-Server Communication, User Interface, Missions and Objectives

### gui.shared.items_cache.StatsRequester.additionalXPCache

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.shared.items_cache.StatsRequester"
}

**Additional Topics:** Client-Server Communication, User Interface, Missions and Objectives

### gui.shared.items_cache.StatsRequester.applyAdditionalWoTPlusXPCount

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.shared.items_cache.StatsRequester"
}

**Additional Topics:** Client-Server Communication, User Interface, Missions and Objectives

### gui.shared.items_cache.StatsRequester.applyAdditionalXPCount

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.shared.items_cache.StatsRequester"
}

**Additional Topics:** Client-Server Communication, User Interface, Missions and Objectives

### gui.shared.items_cache.StatsRequester.attributes

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.shared.items_cache.StatsRequester"
}

**Additional Topics:** Client-Server Communication, User Interface, Missions and Objectives, XML and Game Configuration

### gui.shared.items_cache.StatsRequester.bpcoin

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.shared.items_cache.StatsRequester"
}

**Additional Topics:** Client-Server Communication, User Interface, Missions and Objectives

### gui.shared.items_cache.StatsRequester.clanDBID

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.shared.items_cache.StatsRequester"
}

**Additional Topics:** Clans and Team Play, Client-Server Communication, User Interface, Missions and Objectives

### gui.shared.items_cache.StatsRequester.clanInfo

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.shared.items_cache.StatsRequester"
}

**Additional Topics:** Clans and Team Play, Client-Server Communication, User Interface, Missions and Objectives

### gui.shared.items_cache.StatsRequester.credits

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.shared.items_cache.StatsRequester"
}

**Additional Topics:** Client-Server Communication, User Interface, Missions and Objectives, Progression and Economy

### gui.shared.items_cache.StatsRequester.crystal

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.shared.items_cache.StatsRequester"
}

**Additional Topics:** Client-Server Communication, User Interface, Missions and Objectives

### gui.shared.items_cache.StatsRequester.dailyAppliedAdditionalXP

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.shared.items_cache.StatsRequester"
}

**Additional Topics:** Client-Server Communication, User Interface, Missions and Objectives

### gui.shared.items_cache.StatsRequester.dailyPlayHours

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.shared.items_cache.StatsRequester"
}

**Additional Topics:** Client-Server Communication, User Interface, Missions and Objectives

### gui.shared.items_cache.StatsRequester.denunciationsLeft

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.shared.items_cache.StatsRequester"
}

**Additional Topics:** Client-Server Communication, User Interface, Missions and Objectives

### gui.shared.items_cache.StatsRequester.dummySessionStats

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.shared.items_cache.StatsRequester"
}

**Additional Topics:** Client-Server Communication, User Interface, Missions and Objectives

### gui.shared.items_cache.StatsRequester.dynamicCurrencies

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.shared.items_cache.StatsRequester"
}

**Additional Topics:** Client-Server Communication, User Interface, Missions and Objectives

### gui.shared.items_cache.StatsRequester.eliteVehicles

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.shared.items_cache.StatsRequester"
}

**Additional Topics:** Client-Server Communication, User Interface, Missions and Objectives, Vehicles

### gui.shared.items_cache.StatsRequester.entitlements

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.shared.items_cache.StatsRequester"
}

**Additional Topics:** Client-Server Communication, User Interface, Missions and Objectives

### gui.shared.items_cache.StatsRequester.equipCoin

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.shared.items_cache.StatsRequester"
}

**Additional Topics:** Client-Server Communication, User Interface, Missions and Objectives

### gui.shared.items_cache.StatsRequester.eventCoin

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.shared.items_cache.StatsRequester"
}

**Additional Topics:** Client-Server Communication, Events and Handlers, User Interface, Missions and Objectives

### gui.shared.items_cache.StatsRequester.freeTankmenLeft

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.shared.items_cache.StatsRequester"
}

**Additional Topics:** Client-Server Communication, User Interface, Missions and Objectives, Vehicles

### gui.shared.items_cache.StatsRequester.freeVehiclesLeft

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.shared.items_cache.StatsRequester"
}

**Additional Topics:** Client-Server Communication, User Interface, Missions and Objectives, Vehicles

### gui.shared.items_cache.StatsRequester.freeXP

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.shared.items_cache.StatsRequester"
}

**Additional Topics:** Client-Server Communication, User Interface, Missions and Objectives

### gui.shared.items_cache.StatsRequester.getABGroup

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, feature)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.shared.items_cache.StatsRequester"
}

**Additional Topics:** Client-Server Communication, User Interface, Missions and Objectives

### gui.shared.items_cache.StatsRequester.getDailyTimeLimits

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.shared.items_cache.StatsRequester"
}

**Additional Topics:** Client-Server Communication, User Interface, Missions and Objectives

### gui.shared.items_cache.StatsRequester.getDynamicMoney

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.shared.items_cache.StatsRequester"
}

**Additional Topics:** Client-Server Communication, User Interface, Missions and Objectives

### gui.shared.items_cache.StatsRequester.getMapsBlackList

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.shared.items_cache.StatsRequester"
}

**Additional Topics:** Client-Server Communication, User Interface, Missions and Objectives

### gui.shared.items_cache.StatsRequester.getMaxResearchedLevel

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, nationID)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.shared.items_cache.StatsRequester"
}

**Additional Topics:** Client-Server Communication, User Interface, Missions and Objectives, Progression and Economy

### gui.shared.items_cache.StatsRequester.getMaxResearchedLevelByNations

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.shared.items_cache.StatsRequester"
}

**Additional Topics:** Client-Server Communication, User Interface, Missions and Objectives, Progression and Economy

### gui.shared.items_cache.StatsRequester.getMoneyExt

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, vehCD)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.shared.items_cache.StatsRequester"
}

**Additional Topics:** Client-Server Communication, User Interface, Missions and Objectives

### gui.shared.items_cache.StatsRequester.getPlayTimeLimits

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.shared.items_cache.StatsRequester"
}

**Additional Topics:** Client-Server Communication, User Interface, Missions and Objectives

### gui.shared.items_cache.StatsRequester.getTelecomBundleId

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.shared.items_cache.StatsRequester"
}

**Additional Topics:** Client-Server Communication, User Interface, Missions and Objectives, Store and Purchases

### gui.shared.items_cache.StatsRequester.getWeeklyTimeLimits

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.shared.items_cache.StatsRequester"
}

**Additional Topics:** Client-Server Communication, User Interface, Missions and Objectives

### gui.shared.items_cache.StatsRequester.getWeeklyVehicleCrystals

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, vehCD)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.shared.items_cache.StatsRequester"
}

**Additional Topics:** Client-Server Communication, User Interface, Missions and Objectives, Vehicles

### gui.shared.items_cache.StatsRequester.globalRating

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.shared.items_cache.StatsRequester"
}

**Additional Topics:** Client-Server Communication, User Interface, Missions and Objectives

### gui.shared.items_cache.StatsRequester.globalVehicleLocks

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.shared.items_cache.StatsRequester"
}

**Additional Topics:** Client-Server Communication, User Interface, Missions and Objectives, Vehicles

### gui.shared.items_cache.StatsRequester.gold

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.shared.items_cache.StatsRequester"
}

**Additional Topics:** Client-Server Communication, User Interface, Missions and Objectives

### gui.shared.items_cache.StatsRequester.initialUnlocks

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.shared.items_cache.StatsRequester"
}

**Additional Topics:** Client-Server Communication, User Interface, Missions and Objectives

### gui.shared.items_cache.StatsRequester.isActivePremium

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, checkPremiumType)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.shared.items_cache.StatsRequester"
}

**Additional Topics:** Client-Server Communication, User Interface, Missions and Objectives, Store and Purchases

### gui.shared.items_cache.StatsRequester.isAnonymousRestricted

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.shared.items_cache.StatsRequester"
}

**Additional Topics:** Client-Server Communication, User Interface, Missions and Objectives

### gui.shared.items_cache.StatsRequester.isEmergencyModeEnabled

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.shared.items_cache.StatsRequester"
}

**Additional Topics:** Battle Modes and Scenarios, Client-Server Communication, User Interface, Missions and Objectives

### gui.shared.items_cache.StatsRequester.isPremium

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.shared.items_cache.StatsRequester"
}

**Additional Topics:** Client-Server Communication, User Interface, Missions and Objectives, Store and Purchases

### gui.shared.items_cache.StatsRequester.isResourcesConsumptionAllowed

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.shared.items_cache.StatsRequester"
}

**Additional Topics:** Resources and Configuration, Client-Server Communication, User Interface, Missions and Objectives

### gui.shared.items_cache.StatsRequester.isSsrPlayEnabled

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.shared.items_cache.StatsRequester"
}

**Additional Topics:** Client-Server Communication, User Interface, Missions and Objectives

### gui.shared.items_cache.StatsRequester.isSubscriptionEnabled

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.shared.items_cache.StatsRequester"
}

**Additional Topics:** Client-Server Communication, User Interface, Missions and Objectives

### gui.shared.items_cache.StatsRequester.isTeamKiller

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.shared.items_cache.StatsRequester"
}

**Additional Topics:** Client-Server Communication, User Interface, Missions and Objectives

### gui.shared.items_cache.StatsRequester.luiVersion

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.shared.items_cache.StatsRequester"
}

**Additional Topics:** Client-Server Communication, User Interface, Missions and Objectives

### gui.shared.items_cache.StatsRequester.money

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.shared.items_cache.StatsRequester"
}

**Additional Topics:** Client-Server Communication, User Interface, Missions and Objectives

### gui.shared.items_cache.StatsRequester.multipliedRankedVehicles

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.shared.items_cache.StatsRequester"
}

**Additional Topics:** Battle Modes and Scenarios, Client-Server Communication, User Interface, Missions and Objectives

### gui.shared.items_cache.StatsRequester.multipliedVehicles

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.shared.items_cache.StatsRequester"
}

**Additional Topics:** Client-Server Communication, User Interface, Missions and Objectives, Vehicles

### gui.shared.items_cache.StatsRequester.oldVehInvIDs

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.shared.items_cache.StatsRequester"
}

**Additional Topics:** Client-Server Communication, User Interface, Missions and Objectives

### gui.shared.items_cache.StatsRequester.piggyBank

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.shared.items_cache.StatsRequester"
}

**Additional Topics:** Client-Server Communication, User Interface, Missions and Objectives

### gui.shared.items_cache.StatsRequester.playLimits

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.shared.items_cache.StatsRequester"
}

**Additional Topics:** Client-Server Communication, User Interface, Missions and Objectives

### gui.shared.items_cache.StatsRequester.postProgressionXP

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.shared.items_cache.StatsRequester"
}

**Additional Topics:** Client-Server Communication, User Interface, Missions and Objectives, Progression and Economy

### gui.shared.items_cache.StatsRequester.premiumInfo

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.shared.items_cache.StatsRequester"
}

**Additional Topics:** Client-Server Communication, User Interface, Missions and Objectives, Store and Purchases

### gui.shared.items_cache.StatsRequester.prestigeMilestonesAchieved

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.shared.items_cache.StatsRequester"
}

**Additional Topics:** Client-Server Communication, User Interface, Missions and Objectives

### gui.shared.items_cache.StatsRequester.restrictions

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.shared.items_cache.StatsRequester"
}

**Additional Topics:** Client-Server Communication, User Interface, Missions and Objectives

### gui.shared.items_cache.StatsRequester.tankmenBerthsCount

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.shared.items_cache.StatsRequester"
}

**Additional Topics:** Client-Server Communication, User Interface, Missions and Objectives, Vehicles

### gui.shared.items_cache.StatsRequester.todayPlayHours

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.shared.items_cache.StatsRequester"
}

**Additional Topics:** Client-Server Communication, User Interface, Missions and Objectives

### gui.shared.items_cache.StatsRequester.totalPremiumExpiryTime

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.shared.items_cache.StatsRequester"
}

**Additional Topics:** Client-Server Communication, User Interface, Missions and Objectives, Store and Purchases

### gui.shared.items_cache.StatsRequester.unlocks

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.shared.items_cache.StatsRequester"
}

**Additional Topics:** Client-Server Communication, User Interface, Missions and Objectives

### gui.shared.items_cache.StatsRequester.vehicleSellsLeft

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.shared.items_cache.StatsRequester"
}

**Additional Topics:** Client-Server Communication, User Interface, Missions and Objectives, Vehicles

### gui.shared.items_cache.StatsRequester.vehicleSlots

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.shared.items_cache.StatsRequester"
}

**Additional Topics:** Client-Server Communication, User Interface, Missions and Objectives, Vehicles

### gui.shared.items_cache.StatsRequester.vehicleTypeLocks

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.shared.items_cache.StatsRequester"
}

**Additional Topics:** Client-Server Communication, User Interface, Missions and Objectives, Vehicles

### gui.shared.items_cache.StatsRequester.vehiclesXPs

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.shared.items_cache.StatsRequester"
}

**Additional Topics:** Client-Server Communication, User Interface, Missions and Objectives, Vehicles

### gui.shared.items_cache.TokensRequester

- Type: class
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "attribute_count": 34, 
  "attribute_names": [
    "_TokensRequester__clearLootBoxes", 
    "_TokensRequester__createLootBoxes", 
    "_TokensRequester__requestTokensCache", 
    "_TokensRequester__updateLootBoxes", 
    "_preprocessValidData", 
    "_requestCache", 
    "clear", 
    "getAttemptsAfterGuaranteedRewards", 
    "getAttemptsAfterRewardsWithBonusProbability", 
    "getFreeLootBoxes", 
    "getLastViewedProgress", 
    "getLootBoxByID", 
    "getLootBoxByTokenID", 
    "getLootBoxRerollHistory", 
    "getLootBoxes", 
    "getLootBoxesCountByType", 
    "getLootBoxesStats", 
    "getRerollState", 
    "getToken", 
    "getTokenCount", 
    "getTokenExpiryTime", 
    "getTokenInfo", 
    "getTokens", 
    "getTokensByPrefixAndPostfix", 
    "hasTokenCountChanged", 
    "isTokenAvailable", 
    "itemsFactory", 
    "lobbyContext", 
    "markTokenProgressAsViewed", 
    "onDisconnected", 
    "updateAllLootBoxes"
  ], 
  "bases": [
    "gui.shared.utils.requesters.abstract.AbstractSyncDataRequester", 
    "skeletons.gui.shared.utils.requesters.ITokensRequester"
  ]
}

**Additional Topics:** Client-Server Communication, User Interface, Missions and Objectives

### gui.shared.items_cache.TokensRequester._TokensRequester__clearLootBoxes

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.shared.items_cache.TokensRequester"
}

**Additional Topics:** Client-Server Communication, User Interface, Missions and Objectives

### gui.shared.items_cache.TokensRequester._TokensRequester__createLootBoxes

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, data)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.shared.items_cache.TokensRequester"
}

**Additional Topics:** Client-Server Communication, User Interface, Missions and Objectives

### gui.shared.items_cache.TokensRequester._TokensRequester__requestTokensCache

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.shared.items_cache.TokensRequester"
}

**Additional Topics:** Client-Server Communication, User Interface, Missions and Objectives

### gui.shared.items_cache.TokensRequester._TokensRequester__updateLootBoxes

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, tokensCache, rerollHistory)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.shared.items_cache.TokensRequester"
}

**Additional Topics:** Client-Server Communication, User Interface, Missions and Objectives

### gui.shared.items_cache.TokensRequester._preprocessValidData

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, data)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.shared.items_cache.TokensRequester"
}

**Additional Topics:** Client-Server Communication, User Interface, Missions and Objectives, Platform and System Integration

### gui.shared.items_cache.TokensRequester._requestCache

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (*args, **kwargs)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.shared.items_cache.TokensRequester"
}

**Additional Topics:** Client-Server Communication, User Interface, Missions and Objectives

### gui.shared.items_cache.TokensRequester.clear

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.shared.items_cache.TokensRequester"
}

**Additional Topics:** Client-Server Communication, User Interface, Missions and Objectives

### gui.shared.items_cache.TokensRequester.getAttemptsAfterGuaranteedRewards

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, box)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.shared.items_cache.TokensRequester"
}

**Additional Topics:** Client-Server Communication, User Interface, Missions and Objectives, Progression and Economy

### gui.shared.items_cache.TokensRequester.getAttemptsAfterRewardsWithBonusProbability

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, box)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.shared.items_cache.TokensRequester"
}

**Additional Topics:** Client-Server Communication, User Interface, Missions and Objectives, Progression and Economy

### gui.shared.items_cache.TokensRequester.getFreeLootBoxes

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.shared.items_cache.TokensRequester"
}

**Additional Topics:** Client-Server Communication, User Interface, Missions and Objectives

### gui.shared.items_cache.TokensRequester.getLastViewedProgress

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, tokenId)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.shared.items_cache.TokensRequester"
}

**Additional Topics:** User Interface, Client-Server Communication, Missions and Objectives

### gui.shared.items_cache.TokensRequester.getLootBoxByID

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, boxID)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.shared.items_cache.TokensRequester"
}

**Additional Topics:** Client-Server Communication, User Interface, Missions and Objectives

### gui.shared.items_cache.TokensRequester.getLootBoxByTokenID

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, tokenID)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.shared.items_cache.TokensRequester"
}

**Additional Topics:** Client-Server Communication, User Interface, Missions and Objectives

### gui.shared.items_cache.TokensRequester.getLootBoxRerollHistory

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.shared.items_cache.TokensRequester"
}

**Additional Topics:** Client-Server Communication, User Interface, Missions and Objectives

### gui.shared.items_cache.TokensRequester.getLootBoxes

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.shared.items_cache.TokensRequester"
}

**Additional Topics:** Client-Server Communication, User Interface, Missions and Objectives

### gui.shared.items_cache.TokensRequester.getLootBoxesCountByType

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.shared.items_cache.TokensRequester"
}

**Additional Topics:** Client-Server Communication, User Interface, Missions and Objectives

### gui.shared.items_cache.TokensRequester.getLootBoxesStats

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.shared.items_cache.TokensRequester"
}

**Additional Topics:** Client-Server Communication, User Interface, Missions and Objectives

### gui.shared.items_cache.TokensRequester.getRerollState

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, boxID)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.shared.items_cache.TokensRequester"
}

**Additional Topics:** Client-Server Communication, User Interface, Missions and Objectives

### gui.shared.items_cache.TokensRequester.getToken

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, tokenID)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.shared.items_cache.TokensRequester"
}

**Additional Topics:** Client-Server Communication, User Interface, Missions and Objectives

### gui.shared.items_cache.TokensRequester.getTokenCount

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, tokenID)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.shared.items_cache.TokensRequester"
}

**Additional Topics:** Client-Server Communication, User Interface, Missions and Objectives

### gui.shared.items_cache.TokensRequester.getTokenExpiryTime

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, tokenID)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.shared.items_cache.TokensRequester"
}

**Additional Topics:** Client-Server Communication, User Interface, Missions and Objectives

### gui.shared.items_cache.TokensRequester.getTokenInfo

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, tokenID)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.shared.items_cache.TokensRequester"
}

**Additional Topics:** Client-Server Communication, User Interface, Missions and Objectives

### gui.shared.items_cache.TokensRequester.getTokens

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.shared.items_cache.TokensRequester"
}

**Additional Topics:** Client-Server Communication, User Interface, Missions and Objectives

### gui.shared.items_cache.TokensRequester.getTokensByPrefixAndPostfix

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.shared.items_cache.TokensRequester"
}

**Additional Topics:** Client-Server Communication, User Interface, Missions and Objectives

### gui.shared.items_cache.TokensRequester.hasTokenCountChanged

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, tokenId)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.shared.items_cache.TokensRequester"
}

**Additional Topics:** Client-Server Communication, User Interface, Missions and Objectives

### gui.shared.items_cache.TokensRequester.isTokenAvailable

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, tokenID)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.shared.items_cache.TokensRequester"
}

**Additional Topics:** Client-Server Communication, User Interface, Missions and Objectives

### gui.shared.items_cache.TokensRequester.markTokenProgressAsViewed

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, tokenId)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.shared.items_cache.TokensRequester"
}

**Additional Topics:** User Interface, Client-Server Communication, Missions and Objectives

### gui.shared.items_cache.TokensRequester.onDisconnected

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.shared.items_cache.TokensRequester"
}

**Additional Topics:** Client-Server Communication, User Interface, Missions and Objectives

### gui.shared.items_cache.TokensRequester.updateAllLootBoxes

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, data)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.shared.items_cache.TokensRequester"
}

**Additional Topics:** Client-Server Communication, User Interface, Missions and Objectives

### gui.shared.items_cache.VehicleRotationRequester

- Type: class
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "attribute_count": 9, 
  "attribute_names": [
    "_groupLocks", 
    "_requestCache", 
    "getBattlesCount", 
    "getGroupNum", 
    "isGroupLocked", 
    "isInfinite", 
    "unlockedBy"
  ], 
  "bases": [
    "gui.shared.utils.requesters.abstract.AbstractSyncDataRequester", 
    "skeletons.gui.shared.utils.requesters.IVehicleRotationRequester"
  ]
}

**Additional Topics:** Client-Server Communication, User Interface, Missions and Objectives, Vehicles

### gui.shared.items_cache.VehicleRotationRequester._groupLocks

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.shared.items_cache.VehicleRotationRequester"
}

**Additional Topics:** Client-Server Communication, User Interface, Missions and Objectives, Vehicles

### gui.shared.items_cache.VehicleRotationRequester._requestCache

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.shared.items_cache.VehicleRotationRequester"
}

**Additional Topics:** Client-Server Communication, User Interface, Missions and Objectives, Vehicles

### gui.shared.items_cache.VehicleRotationRequester.getBattlesCount

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, groupNum)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.shared.items_cache.VehicleRotationRequester"
}

**Additional Topics:** Battle Logic, Client-Server Communication, User Interface, Missions and Objectives

### gui.shared.items_cache.VehicleRotationRequester.getGroupNum

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, vehIntCD)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.shared.items_cache.VehicleRotationRequester"
}

**Additional Topics:** Client-Server Communication, User Interface, Missions and Objectives, Vehicles

### gui.shared.items_cache.VehicleRotationRequester.isGroupLocked

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, groupNum)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.shared.items_cache.VehicleRotationRequester"
}

**Additional Topics:** Client-Server Communication, User Interface, Missions and Objectives, Vehicles

### gui.shared.items_cache.VehicleRotationRequester.isInfinite

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, groupNum)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.shared.items_cache.VehicleRotationRequester"
}

**Additional Topics:** Client-Server Communication, User Interface, Missions and Objectives, Vehicles

### gui.shared.items_cache.VehicleRotationRequester.unlockedBy

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, groupNum)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.shared.items_cache.VehicleRotationRequester"
}

**Additional Topics:** Client-Server Communication, User Interface, Missions and Objectives, Vehicles

### gui.shared.items_cache.wg_await

- Type: function
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "callable": true
}

**Additional Topics:** User Interface

## Relationships

- gui.shared.items_cache.SessionStatsRequester - **INHERITS** -> gui.shared.utils.requesters.abstract.AbstractSyncDataRequester (Runtime class __bases__)
- gui.shared.items_cache.SessionStatsRequester - **INHERITS** -> skeletons.gui.shared.utils.requesters.ISessionStatsRequester (Runtime class __bases__)
- gui.shared.items_cache.SessionStatsRequester - **DECLARES_METHOD** -> gui.shared.items_cache.SessionStatsRequester.getStatsVehList (Runtime class dictionary)
- gui.shared.items_cache.SessionStatsRequester - **DECLARES_METHOD** -> gui.shared.items_cache.SessionStatsRequester.getVehiclesStats (Runtime class dictionary)
- gui.shared.items_cache.SessionStatsRequester - **DECLARES_METHOD** -> gui.shared.items_cache.SessionStatsRequester._requestCache (Runtime class dictionary)
- gui.shared.items_cache.SessionStatsRequester - **DECLARES_METHOD** -> gui.shared.items_cache.SessionStatsRequester._SessionStatsRequester__getWtr (Runtime class dictionary)
- gui.shared.items_cache.SessionStatsRequester - **DECLARES_METHOD** -> gui.shared.items_cache.SessionStatsRequester.getAccountStats (Runtime class dictionary)
- gui.shared.items_cache.SessionStatsRequester - **DECLARES_METHOD** -> gui.shared.items_cache.SessionStatsRequester.getAccountWtr (Runtime class dictionary)
- gui.shared.items_cache.SessionStatsRequester - **DECLARES_METHOD** -> gui.shared.items_cache.SessionStatsRequester._SessionStatsRequester__getStats (Runtime class dictionary)
- gui.shared.items_cache.AnonymizerRequester - **INHERITS** -> gui.shared.utils.requesters.abstract.AbstractSyncDataRequester (Runtime class __bases__)
- gui.shared.items_cache.AnonymizerRequester - **INHERITS** -> skeletons.gui.shared.utils.requesters.IAnonymizerRequester (Runtime class __bases__)
- gui.shared.items_cache.AnonymizerRequester - **DECLARES_METHOD** -> gui.shared.items_cache.AnonymizerRequester._requestCache (Runtime class dictionary)
- gui.shared.items_cache.AnonymizerRequester - **DECLARES_PROPERTY** -> gui.shared.items_cache.AnonymizerRequester.isPlayerAnonymized (Runtime property descriptor)
- gui.shared.items_cache.AnonymizerRequester - **DECLARES_PROPERTY** -> gui.shared.items_cache.AnonymizerRequester.contactsFeedback (Runtime property descriptor)
- gui.shared.items_cache.RankedRequester - **INHERITS** -> gui.shared.utils.requesters.abstract.AbstractSyncDataRequester (Runtime class __bases__)
- gui.shared.items_cache.RankedRequester - **INHERITS** -> skeletons.gui.shared.utils.requesters.IRankedRequester (Runtime class __bases__)
- gui.shared.items_cache.RankedRequester - **DECLARES_PROPERTY** -> gui.shared.items_cache.RankedRequester.seasonStepsCount (Runtime property descriptor)
- gui.shared.items_cache.RankedRequester - **DECLARES_METHOD** -> gui.shared.items_cache.RankedRequester._requestCache (Runtime class dictionary)
- gui.shared.items_cache.RankedRequester - **DECLARES_PROPERTY** -> gui.shared.items_cache.RankedRequester.seasonEfficiencyStamp (Runtime property descriptor)
- gui.shared.items_cache.RankedRequester - **DECLARES_PROPERTY** -> gui.shared.items_cache.RankedRequester.season (Runtime property descriptor)
- gui.shared.items_cache.RankedRequester - **DECLARES_PROPERTY** -> gui.shared.items_cache.RankedRequester.maxRank (Runtime property descriptor)
- gui.shared.items_cache.RankedRequester - **DECLARES_PROPERTY** -> gui.shared.items_cache.RankedRequester.dailyBonusBattles (Runtime property descriptor)
- gui.shared.items_cache.RankedRequester - **DECLARES_PROPERTY** -> gui.shared.items_cache.RankedRequester.accRank (Runtime property descriptor)
- gui.shared.items_cache.RankedRequester - **DECLARES_PROPERTY** -> gui.shared.items_cache.RankedRequester.divisionsStats (Runtime property descriptor)
- gui.shared.items_cache.RankedRequester - **DECLARES_METHOD** -> gui.shared.items_cache.RankedRequester._preprocessValidData (Runtime class dictionary)
- gui.shared.items_cache.RankedRequester - **DECLARES_PROPERTY** -> gui.shared.items_cache.RankedRequester.persistentBonusBattles (Runtime property descriptor)
- gui.shared.items_cache.RankedRequester - **DECLARES_PROPERTY** -> gui.shared.items_cache.RankedRequester.stepsCount (Runtime property descriptor)
- gui.shared.items_cache.RankedRequester - **DECLARES_PROPERTY** -> gui.shared.items_cache.RankedRequester.shields (Runtime property descriptor)
- gui.shared.items_cache.TokensRequester - **INHERITS** -> gui.shared.utils.requesters.abstract.AbstractSyncDataRequester (Runtime class __bases__)
- gui.shared.items_cache.TokensRequester - **INHERITS** -> skeletons.gui.shared.utils.requesters.ITokensRequester (Runtime class __bases__)
- gui.shared.items_cache.TokensRequester - **DECLARES_METHOD** -> gui.shared.items_cache.TokensRequester.isTokenAvailable (Runtime class dictionary)
- gui.shared.items_cache.TokensRequester - **DECLARES_METHOD** -> gui.shared.items_cache.TokensRequester.getFreeLootBoxes (Runtime class dictionary)
- gui.shared.items_cache.TokensRequester - **DECLARES_METHOD** -> gui.shared.items_cache.TokensRequester._TokensRequester__requestTokensCache (Runtime class dictionary)
- gui.shared.items_cache.TokensRequester - **DECLARES_METHOD** -> gui.shared.items_cache.TokensRequester.getLootBoxesCountByType (Runtime class dictionary)
- gui.shared.items_cache.TokensRequester - **DECLARES_METHOD** -> gui.shared.items_cache.TokensRequester.getTokenCount (Runtime class dictionary)
- gui.shared.items_cache.TokensRequester - **DECLARES_METHOD** -> gui.shared.items_cache.TokensRequester.getTokenExpiryTime (Runtime class dictionary)
- gui.shared.items_cache.TokensRequester - **DECLARES_METHOD** -> gui.shared.items_cache.TokensRequester._requestCache (Runtime class dictionary)
- gui.shared.items_cache.TokensRequester - **DECLARES_METHOD** -> gui.shared.items_cache.TokensRequester.getAttemptsAfterRewardsWithBonusProbability (Runtime class dictionary)
- gui.shared.items_cache.TokensRequester - **DECLARES_METHOD** -> gui.shared.items_cache.TokensRequester._TokensRequester__createLootBoxes (Runtime class dictionary)
- gui.shared.items_cache.TokensRequester - **DECLARES_METHOD** -> gui.shared.items_cache.TokensRequester.getAttemptsAfterGuaranteedRewards (Runtime class dictionary)
- gui.shared.items_cache.TokensRequester - **DECLARES_METHOD** -> gui.shared.items_cache.TokensRequester.getTokens (Runtime class dictionary)
- gui.shared.items_cache.TokensRequester - **DECLARES_METHOD** -> gui.shared.items_cache.TokensRequester._TokensRequester__updateLootBoxes (Runtime class dictionary)
- gui.shared.items_cache.TokensRequester - **DECLARES_METHOD** -> gui.shared.items_cache.TokensRequester.getRerollState (Runtime class dictionary)
- gui.shared.items_cache.TokensRequester - **DECLARES_METHOD** -> gui.shared.items_cache.TokensRequester.hasTokenCountChanged (Runtime class dictionary)
- gui.shared.items_cache.TokensRequester - **DECLARES_METHOD** -> gui.shared.items_cache.TokensRequester.getLootBoxByTokenID (Runtime class dictionary)
- gui.shared.items_cache.TokensRequester - **DECLARES_METHOD** -> gui.shared.items_cache.TokensRequester.onDisconnected (Runtime class dictionary)
- gui.shared.items_cache.TokensRequester - **DECLARES_METHOD** -> gui.shared.items_cache.TokensRequester.getToken (Runtime class dictionary)
- gui.shared.items_cache.TokensRequester - **DECLARES_METHOD** -> gui.shared.items_cache.TokensRequester.getLootBoxByID (Runtime class dictionary)
- gui.shared.items_cache.TokensRequester - **DECLARES_METHOD** -> gui.shared.items_cache.TokensRequester._TokensRequester__clearLootBoxes (Runtime class dictionary)
- gui.shared.items_cache.TokensRequester - **DECLARES_METHOD** -> gui.shared.items_cache.TokensRequester.getTokensByPrefixAndPostfix (Runtime class dictionary)
- gui.shared.items_cache.TokensRequester - **DECLARES_METHOD** -> gui.shared.items_cache.TokensRequester.clear (Runtime class dictionary)
- gui.shared.items_cache.TokensRequester - **DECLARES_METHOD** -> gui.shared.items_cache.TokensRequester.getLootBoxes (Runtime class dictionary)
- gui.shared.items_cache.TokensRequester - **DECLARES_METHOD** -> gui.shared.items_cache.TokensRequester.updateAllLootBoxes (Runtime class dictionary)
- gui.shared.items_cache.TokensRequester - **DECLARES_METHOD** -> gui.shared.items_cache.TokensRequester.markTokenProgressAsViewed (Runtime class dictionary)
- gui.shared.items_cache.TokensRequester - **DECLARES_METHOD** -> gui.shared.items_cache.TokensRequester.getTokenInfo (Runtime class dictionary)
- gui.shared.items_cache.TokensRequester - **DECLARES_METHOD** -> gui.shared.items_cache.TokensRequester.getLastViewedProgress (Runtime class dictionary)
- gui.shared.items_cache.TokensRequester - **DECLARES_METHOD** -> gui.shared.items_cache.TokensRequester._preprocessValidData (Runtime class dictionary)
- gui.shared.items_cache.TokensRequester - **DECLARES_METHOD** -> gui.shared.items_cache.TokensRequester.getLootBoxRerollHistory (Runtime class dictionary)
- gui.shared.items_cache.TokensRequester - **DECLARES_METHOD** -> gui.shared.items_cache.TokensRequester.getLootBoxesStats (Runtime class dictionary)
- gui.shared.items_cache.DossierRequester - **INHERITS** -> gui.shared.utils.requesters.abstract.AbstractSyncDataRequester (Runtime class __bases__)
- gui.shared.items_cache.DossierRequester - **INHERITS** -> skeletons.gui.shared.utils.requesters.IDossierRequester (Runtime class __bases__)
- gui.shared.items_cache.DossierRequester - **DECLARES_METHOD** -> gui.shared.items_cache.DossierRequester.onCenterIsLongDisconnected (Runtime class dictionary)
- gui.shared.items_cache.DossierRequester - **DECLARES_METHOD** -> gui.shared.items_cache.DossierRequester._requestCache (Runtime class dictionary)
- gui.shared.items_cache.DossierRequester - **DECLARES_METHOD** -> gui.shared.items_cache.DossierRequester.closeUserDossier (Runtime class dictionary)
- gui.shared.items_cache.DossierRequester - **DECLARES_METHOD** -> gui.shared.items_cache.DossierRequester.getVehicleDossier (Runtime class dictionary)
- gui.shared.items_cache.DossierRequester - **DECLARES_METHOD** -> gui.shared.items_cache.DossierRequester.getUserDossierRequester (Runtime class dictionary)
- gui.shared.items_cache.DossierRequester - **DECLARES_METHOD** -> gui.shared.items_cache.DossierRequester.getVehDossiersIterator (Runtime class dictionary)
- gui.shared.items_cache.BlueprintsRequester - **INHERITS** -> gui.shared.utils.requesters.abstract.AbstractSyncDataRequester (Runtime class __bases__)
- gui.shared.items_cache.BlueprintsRequester - **INHERITS** -> skeletons.gui.shared.utils.requesters.IBlueprintsRequester (Runtime class __bases__)
- gui.shared.items_cache.BlueprintsRequester - **DECLARES_METHOD** -> gui.shared.items_cache.BlueprintsRequester.getBlueprintDiscount (Runtime class dictionary)
- gui.shared.items_cache.BlueprintsRequester - **DECLARES_METHOD** -> gui.shared.items_cache.BlueprintsRequester.isLastFragment (Runtime class dictionary)
- gui.shared.items_cache.BlueprintsRequester - **DECLARES_METHOD** -> gui.shared.items_cache.BlueprintsRequester.getConvertibleFragmentCount (Runtime class dictionary)
- gui.shared.items_cache.BlueprintsRequester - **DECLARES_METHOD** -> gui.shared.items_cache.BlueprintsRequester.canConvertToVehicleFragment (Runtime class dictionary)
- gui.shared.items_cache.BlueprintsRequester - **DECLARES_METHOD** -> gui.shared.items_cache.BlueprintsRequester.getNationalAllianceFragments (Runtime class dictionary)
- gui.shared.items_cache.BlueprintsRequester - **DECLARES_METHOD** -> gui.shared.items_cache.BlueprintsRequester.hasBlueprintsOrFragments (Runtime class dictionary)
- gui.shared.items_cache.BlueprintsRequester - **DECLARES_METHOD** -> gui.shared.items_cache.BlueprintsRequester.getRequiredCountAndDiscount (Runtime class dictionary)
- gui.shared.items_cache.BlueprintsRequester - **DECLARES_METHOD** -> gui.shared.items_cache.BlueprintsRequester.getIntelligenceCount (Runtime class dictionary)
- gui.shared.items_cache.BlueprintsRequester - **DECLARES_METHOD** -> gui.shared.items_cache.BlueprintsRequester.getNationalRequiredOptions (Runtime class dictionary)
- gui.shared.items_cache.BlueprintsRequester - **DECLARES_METHOD** -> gui.shared.items_cache.BlueprintsRequester.getRequiredIntelligenceAndNational (Runtime class dictionary)
- gui.shared.items_cache.BlueprintsRequester - **DECLARES_METHOD** -> gui.shared.items_cache.BlueprintsRequester._BlueprintsRequester__getAllyConversionCoefs (Runtime class dictionary)
- gui.shared.items_cache.BlueprintsRequester - **DECLARES_METHOD** -> gui.shared.items_cache.BlueprintsRequester.getFragmentDiscountAndCost (Runtime class dictionary)
- gui.shared.items_cache.BlueprintsRequester - **DECLARES_PROPERTY** -> gui.shared.items_cache.BlueprintsRequester._bpfConfig (Runtime property descriptor)
- gui.shared.items_cache.BlueprintsRequester - **DECLARES_METHOD** -> gui.shared.items_cache.BlueprintsRequester.getLayout (Runtime class dictionary)
- gui.shared.items_cache.BlueprintsRequester - **DECLARES_METHOD** -> gui.shared.items_cache.BlueprintsRequester._requestCache (Runtime class dictionary)
- gui.shared.items_cache.BlueprintsRequester - **DECLARES_METHOD** -> gui.shared.items_cache.BlueprintsRequester.clear (Runtime class dictionary)
- gui.shared.items_cache.BlueprintsRequester - **DECLARES_METHOD** -> gui.shared.items_cache.BlueprintsRequester.getBlueprintCount (Runtime class dictionary)
- gui.shared.items_cache.BlueprintsRequester - **DECLARES_METHOD** -> gui.shared.items_cache.BlueprintsRequester.getNationalFragments (Runtime class dictionary)
- gui.shared.items_cache.BlueprintsRequester - **DECLARES_METHOD** -> gui.shared.items_cache.BlueprintsRequester.calculateCost (Runtime class dictionary)
- gui.shared.items_cache.BlueprintsRequester - **DECLARES_METHOD** -> gui.shared.items_cache.BlueprintsRequester.getAllNationalFragmentsData (Runtime class dictionary)
- gui.shared.items_cache.BlueprintsRequester - **DECLARES_METHOD** -> gui.shared.items_cache.BlueprintsRequester.getBlueprintData (Runtime class dictionary)
- gui.shared.items_cache.BlueprintsRequester - **DECLARES_METHOD** -> gui.shared.items_cache.BlueprintsRequester._BlueprintsRequester__bpfDecoder (Runtime class dictionary)
- gui.shared.items_cache.BlueprintsRequester - **DECLARES_METHOD** -> gui.shared.items_cache.BlueprintsRequester._preprocessValidData (Runtime class dictionary)
- gui.shared.items_cache.BlueprintsRequester - **DECLARES_METHOD** -> gui.shared.items_cache.BlueprintsRequester.isBlueprintsAvailable (Runtime class dictionary)
- gui.shared.items_cache.BlueprintsRequester - **DECLARES_METHOD** -> gui.shared.items_cache.BlueprintsRequester._BlueprintsRequester__createLayoutData (Runtime class dictionary)
- gui.shared.items_cache.BlueprintsRequester - **DECLARES_METHOD** -> gui.shared.items_cache.BlueprintsRequester.hasUniversalFragments (Runtime class dictionary)
- gui.shared.items_cache.StatsRequester - **INHERITS** -> gui.shared.utils.requesters.abstract.AbstractSyncDataRequester (Runtime class __bases__)
- gui.shared.items_cache.StatsRequester - **INHERITS** -> skeletons.gui.shared.utils.requesters.IStatsRequester (Runtime class __bases__)
- gui.shared.items_cache.StatsRequester - **DECLARES_PROPERTY** -> gui.shared.items_cache.StatsRequester.isSsrPlayEnabled (Runtime property descriptor)
- gui.shared.items_cache.StatsRequester - **DECLARES_METHOD** -> gui.shared.items_cache.StatsRequester.getDynamicMoney (Runtime class dictionary)
- gui.shared.items_cache.StatsRequester - **DECLARES_PROPERTY** -> gui.shared.items_cache.StatsRequester.gold (Runtime property descriptor)
- gui.shared.items_cache.StatsRequester - **DECLARES_PROPERTY** -> gui.shared.items_cache.StatsRequester.actualBpcoin (Runtime property descriptor)
- gui.shared.items_cache.StatsRequester - **DECLARES_METHOD** -> gui.shared.items_cache.StatsRequester.getABGroup (Runtime class dictionary)
- gui.shared.items_cache.StatsRequester - **DECLARES_PROPERTY** -> gui.shared.items_cache.StatsRequester.money (Runtime property descriptor)
- gui.shared.items_cache.StatsRequester - **DECLARES_PROPERTY** -> gui.shared.items_cache.StatsRequester.freeVehiclesLeft (Runtime property descriptor)
- gui.shared.items_cache.StatsRequester - **DECLARES_PROPERTY** -> gui.shared.items_cache.StatsRequester.dynamicCurrencies (Runtime property descriptor)
- gui.shared.items_cache.StatsRequester - **DECLARES_METHOD** -> gui.shared.items_cache.StatsRequester.getMoneyExt (Runtime class dictionary)
- gui.shared.items_cache.StatsRequester - **DECLARES_PROPERTY** -> gui.shared.items_cache.StatsRequester.attributes (Runtime property descriptor)
- gui.shared.items_cache.StatsRequester - **DECLARES_PROPERTY** -> gui.shared.items_cache.StatsRequester.premiumInfo (Runtime property descriptor)
- gui.shared.items_cache.StatsRequester - **DECLARES_PROPERTY** -> gui.shared.items_cache.StatsRequester.equipCoin (Runtime property descriptor)
- gui.shared.items_cache.StatsRequester - **DECLARES_PROPERTY** -> gui.shared.items_cache.StatsRequester.vehicleSlots (Runtime property descriptor)
- gui.shared.items_cache.StatsRequester - **DECLARES_METHOD** -> gui.shared.items_cache.StatsRequester._requestCache (Runtime class dictionary)
- gui.shared.items_cache.StatsRequester - **DECLARES_PROPERTY** -> gui.shared.items_cache.StatsRequester.isAnonymousRestricted (Runtime property descriptor)
- gui.shared.items_cache.StatsRequester - **DECLARES_PROPERTY** -> gui.shared.items_cache.StatsRequester.vehiclesXPs (Runtime property descriptor)
- gui.shared.items_cache.StatsRequester - **DECLARES_PROPERTY** -> gui.shared.items_cache.StatsRequester.vehicleSellsLeft (Runtime property descriptor)
- gui.shared.items_cache.StatsRequester - **DECLARES_PROPERTY** -> gui.shared.items_cache.StatsRequester.SPA (Runtime property descriptor)
- gui.shared.items_cache.StatsRequester - **DECLARES_METHOD** -> gui.shared.items_cache.StatsRequester.getWeeklyVehicleCrystals (Runtime class dictionary)
- gui.shared.items_cache.StatsRequester - **DECLARES_PROPERTY** -> gui.shared.items_cache.StatsRequester.luiVersion (Runtime property descriptor)
- gui.shared.items_cache.StatsRequester - **DECLARES_PROPERTY** -> gui.shared.items_cache.StatsRequester.actualEquipCoin (Runtime property descriptor)
- gui.shared.items_cache.StatsRequester - **DECLARES_PROPERTY** -> gui.shared.items_cache.StatsRequester.freeXP (Runtime property descriptor)
- gui.shared.items_cache.StatsRequester - **DECLARES_PROPERTY** -> gui.shared.items_cache.StatsRequester.bpcoin (Runtime property descriptor)
- gui.shared.items_cache.StatsRequester - **DECLARES_PROPERTY** -> gui.shared.items_cache.StatsRequester.dailyPlayHours (Runtime property descriptor)
- gui.shared.items_cache.StatsRequester - **DECLARES_PROPERTY** -> gui.shared.items_cache.StatsRequester.globalRating (Runtime property descriptor)
- gui.shared.items_cache.StatsRequester - **DECLARES_PROPERTY** -> gui.shared.items_cache.StatsRequester.actualCredits (Runtime property descriptor)
- gui.shared.items_cache.StatsRequester - **DECLARES_METHOD** -> gui.shared.items_cache.StatsRequester.getPlayTimeLimits (Runtime class dictionary)
- gui.shared.items_cache.StatsRequester - **DECLARES_PROPERTY** -> gui.shared.items_cache.StatsRequester.todayPlayHours (Runtime property descriptor)
- gui.shared.items_cache.StatsRequester - **DECLARES_PROPERTY** -> gui.shared.items_cache.StatsRequester.accountDossier (Runtime property descriptor)
- gui.shared.items_cache.StatsRequester - **DECLARES_PROPERTY** -> gui.shared.items_cache.StatsRequester.multipliedVehicles (Runtime property descriptor)
- gui.shared.items_cache.StatsRequester - **DECLARES_METHOD** -> gui.shared.items_cache.StatsRequester.getWeeklyTimeLimits (Runtime class dictionary)
- gui.shared.items_cache.StatsRequester - **DECLARES_PROPERTY** -> gui.shared.items_cache.StatsRequester.eliteVehicles (Runtime property descriptor)
- gui.shared.items_cache.StatsRequester - **DECLARES_PROPERTY** -> gui.shared.items_cache.StatsRequester.playLimits (Runtime property descriptor)
- gui.shared.items_cache.StatsRequester - **DECLARES_PROPERTY** -> gui.shared.items_cache.StatsRequester.additionalXPCache (Runtime property descriptor)
- gui.shared.items_cache.StatsRequester - **DECLARES_PROPERTY** -> gui.shared.items_cache.StatsRequester.tankmenBerthsCount (Runtime property descriptor)
- gui.shared.items_cache.StatsRequester - **DECLARES_PROPERTY** -> gui.shared.items_cache.StatsRequester.globalVehicleLocks (Runtime property descriptor)
- gui.shared.items_cache.StatsRequester - **DECLARES_PROPERTY** -> gui.shared.items_cache.StatsRequester.denunciationsLeft (Runtime property descriptor)
- gui.shared.items_cache.StatsRequester - **DECLARES_PROPERTY** -> gui.shared.items_cache.StatsRequester.freeTankmenLeft (Runtime property descriptor)
- gui.shared.items_cache.StatsRequester - **DECLARES_PROPERTY** -> gui.shared.items_cache.StatsRequester.dailyAppliedAdditionalXP (Runtime property descriptor)
- gui.shared.items_cache.StatsRequester - **DECLARES_PROPERTY** -> gui.shared.items_cache.StatsRequester.actualCrystal (Runtime property descriptor)
- gui.shared.items_cache.StatsRequester - **DECLARES_METHOD** -> gui.shared.items_cache.StatsRequester.getDailyTimeLimits (Runtime class dictionary)
- gui.shared.items_cache.StatsRequester - **DECLARES_PROPERTY** -> gui.shared.items_cache.StatsRequester.isSubscriptionEnabled (Runtime property descriptor)
- gui.shared.items_cache.StatsRequester - **DECLARES_PROPERTY** -> gui.shared.items_cache.StatsRequester.applyAdditionalWoTPlusXPCount (Runtime property descriptor)
- gui.shared.items_cache.StatsRequester - **DECLARES_PROPERTY** -> gui.shared.items_cache.StatsRequester.activePremiumType (Runtime property descriptor)
- gui.shared.items_cache.StatsRequester - **DECLARES_METHOD** -> gui.shared.items_cache.StatsRequester.isActivePremium (Runtime class dictionary)
- gui.shared.items_cache.StatsRequester - **DECLARES_METHOD** -> gui.shared.items_cache.StatsRequester.getTelecomBundleId (Runtime class dictionary)
- gui.shared.items_cache.StatsRequester - **DECLARES_PROPERTY** -> gui.shared.items_cache.StatsRequester.crystal (Runtime property descriptor)
- gui.shared.items_cache.StatsRequester - **DECLARES_PROPERTY** -> gui.shared.items_cache.StatsRequester.dummySessionStats (Runtime property descriptor)
- gui.shared.items_cache.StatsRequester - **DECLARES_PROPERTY** -> gui.shared.items_cache.StatsRequester.actualMoney (Runtime property descriptor)
- gui.shared.items_cache.StatsRequester - **DECLARES_PROPERTY** -> gui.shared.items_cache.StatsRequester.vehicleTypeLocks (Runtime property descriptor)
- gui.shared.items_cache.StatsRequester - **DECLARES_PROPERTY** -> gui.shared.items_cache.StatsRequester.isResourcesConsumptionAllowed (Runtime property descriptor)
- gui.shared.items_cache.StatsRequester - **DECLARES_PROPERTY** -> gui.shared.items_cache.StatsRequester.activePremiumExpiryTime (Runtime property descriptor)
- gui.shared.items_cache.StatsRequester - **DECLARES_PROPERTY** -> gui.shared.items_cache.StatsRequester.oldVehInvIDs (Runtime property descriptor)
- gui.shared.items_cache.StatsRequester - **DECLARES_PROPERTY** -> gui.shared.items_cache.StatsRequester.actualGold (Runtime property descriptor)
- gui.shared.items_cache.StatsRequester - **DECLARES_PROPERTY** -> gui.shared.items_cache.StatsRequester.entitlements (Runtime property descriptor)
- gui.shared.items_cache.StatsRequester - **DECLARES_PROPERTY** -> gui.shared.items_cache.StatsRequester.isPremium (Runtime property descriptor)
- gui.shared.items_cache.StatsRequester - **DECLARES_PROPERTY** -> gui.shared.items_cache.StatsRequester.clanInfo (Runtime property descriptor)
- gui.shared.items_cache.StatsRequester - **DECLARES_METHOD** -> gui.shared.items_cache.StatsRequester.getMapsBlackList (Runtime class dictionary)
- gui.shared.items_cache.StatsRequester - **DECLARES_PROPERTY** -> gui.shared.items_cache.StatsRequester.postProgressionXP (Runtime property descriptor)
- gui.shared.items_cache.StatsRequester - **DECLARES_PROPERTY** -> gui.shared.items_cache.StatsRequester.credits (Runtime property descriptor)
- gui.shared.items_cache.StatsRequester - **DECLARES_PROPERTY** -> gui.shared.items_cache.StatsRequester.piggyBank (Runtime property descriptor)
- gui.shared.items_cache.StatsRequester - **DECLARES_PROPERTY** -> gui.shared.items_cache.StatsRequester.clanDBID (Runtime property descriptor)
- gui.shared.items_cache.StatsRequester - **DECLARES_METHOD** -> gui.shared.items_cache.StatsRequester.getMaxResearchedLevelByNations (Runtime class dictionary)
- gui.shared.items_cache.StatsRequester - **DECLARES_PROPERTY** -> gui.shared.items_cache.StatsRequester.unlocks (Runtime property descriptor)
- gui.shared.items_cache.StatsRequester - **DECLARES_PROPERTY** -> gui.shared.items_cache.StatsRequester.isTeamKiller (Runtime property descriptor)
- gui.shared.items_cache.StatsRequester - **DECLARES_PROPERTY** -> gui.shared.items_cache.StatsRequester.restrictions (Runtime property descriptor)
- gui.shared.items_cache.StatsRequester - **DECLARES_PROPERTY** -> gui.shared.items_cache.StatsRequester.isEmergencyModeEnabled (Runtime property descriptor)
- gui.shared.items_cache.StatsRequester - **DECLARES_PROPERTY** -> gui.shared.items_cache.StatsRequester.eventCoin (Runtime property descriptor)
- gui.shared.items_cache.StatsRequester - **DECLARES_PROPERTY** -> gui.shared.items_cache.StatsRequester.prestigeMilestonesAchieved (Runtime property descriptor)
- gui.shared.items_cache.StatsRequester - **DECLARES_PROPERTY** -> gui.shared.items_cache.StatsRequester.multipliedRankedVehicles (Runtime property descriptor)
- gui.shared.items_cache.StatsRequester - **DECLARES_PROPERTY** -> gui.shared.items_cache.StatsRequester.totalPremiumExpiryTime (Runtime property descriptor)
- gui.shared.items_cache.StatsRequester - **DECLARES_PROPERTY** -> gui.shared.items_cache.StatsRequester.actualEventCoin (Runtime property descriptor)
- gui.shared.items_cache.StatsRequester - **DECLARES_METHOD** -> gui.shared.items_cache.StatsRequester.getMaxResearchedLevel (Runtime class dictionary)
- gui.shared.items_cache.StatsRequester - **DECLARES_PROPERTY** -> gui.shared.items_cache.StatsRequester.actualFreeXP (Runtime property descriptor)
- gui.shared.items_cache.StatsRequester - **DECLARES_METHOD** -> gui.shared.items_cache.StatsRequester._preprocessValidData (Runtime class dictionary)
- gui.shared.items_cache.StatsRequester - **DECLARES_PROPERTY** -> gui.shared.items_cache.StatsRequester.initialUnlocks (Runtime property descriptor)
- gui.shared.items_cache.StatsRequester - **DECLARES_PROPERTY** -> gui.shared.items_cache.StatsRequester.applyAdditionalXPCount (Runtime property descriptor)
- gui.shared.items_cache.CACHE_SYNC_REASON - **INHERITS** -> __builtin__.object (Runtime class __bases__)
- gui.shared.items_cache - **IMPORTS** -> gui.shared.utils.requesters.ItemsRequester (Runtime module namespace reference)
- gui.shared.items_cache.GoodiesRequester - **INHERITS** -> gui.shared.utils.requesters.abstract.AbstractSyncDataRequester (Runtime class __bases__)
- gui.shared.items_cache.GoodiesRequester - **INHERITS** -> skeletons.gui.shared.utils.requesters.IGoodiesRequester (Runtime class __bases__)
- gui.shared.items_cache.GoodiesRequester - **DECLARES_METHOD** -> gui.shared.items_cache.GoodiesRequester.getActiveClanReserves (Runtime class dictionary)
- gui.shared.items_cache.GoodiesRequester - **DECLARES_METHOD** -> gui.shared.items_cache.GoodiesRequester._requestCache (Runtime class dictionary)
- gui.shared.items_cache.GoodiesRequester - **DECLARES_PROPERTY** -> gui.shared.items_cache.GoodiesRequester.goodies (Runtime property descriptor)
- gui.shared.items_cache.GoodiesRequester - **DECLARES_METHOD** -> gui.shared.items_cache.GoodiesRequester._preprocessValidData (Runtime class dictionary)
- gui.shared.items_cache.EpicMetaGameRequester - **INHERITS** -> gui.shared.utils.requesters.abstract.AbstractSyncDataRequester (Runtime class __bases__)
- gui.shared.items_cache.EpicMetaGameRequester - **INHERITS** -> skeletons.gui.shared.utils.requesters.IEpicMetaGameRequester (Runtime class __bases__)
- gui.shared.items_cache.EpicMetaGameRequester - **DECLARES_PROPERTY** -> gui.shared.items_cache.EpicMetaGameRequester.playerLevelInfo (Runtime property descriptor)
- gui.shared.items_cache.EpicMetaGameRequester - **DECLARES_PROPERTY** -> gui.shared.items_cache.EpicMetaGameRequester.averageXP (Runtime property descriptor)
- gui.shared.items_cache.EpicMetaGameRequester - **DECLARES_PROPERTY** -> gui.shared.items_cache.EpicMetaGameRequester.seasonData (Runtime property descriptor)
- gui.shared.items_cache.EpicMetaGameRequester - **DECLARES_PROPERTY** -> gui.shared.items_cache.EpicMetaGameRequester.skillLevels (Runtime property descriptor)
- gui.shared.items_cache.EpicMetaGameRequester - **DECLARES_PROPERTY** -> gui.shared.items_cache.EpicMetaGameRequester.battleCount (Runtime property descriptor)
- gui.shared.items_cache.EpicMetaGameRequester - **DECLARES_PROPERTY** -> gui.shared.items_cache.EpicMetaGameRequester.skillPoints (Runtime property descriptor)
- gui.shared.items_cache.EpicMetaGameRequester - **DECLARES_METHOD** -> gui.shared.items_cache.EpicMetaGameRequester._preprocessValidData (Runtime class dictionary)
- gui.shared.items_cache.EpicMetaGameRequester - **DECLARES_METHOD** -> gui.shared.items_cache.EpicMetaGameRequester.selectedSkills (Runtime class dictionary)
- gui.shared.items_cache.EpicMetaGameRequester - **DECLARES_METHOD** -> gui.shared.items_cache.EpicMetaGameRequester._requestCache (Runtime class dictionary)
- gui.shared.items_cache.InventoryRequester - **INHERITS** -> gui.shared.utils.requesters.abstract.AbstractSyncDataRequester (Runtime class __bases__)
- gui.shared.items_cache.InventoryRequester - **INHERITS** -> skeletons.gui.shared.utils.requesters.IInventoryRequester (Runtime class __bases__)
- gui.shared.items_cache.InventoryRequester - **DECLARES_METHOD** -> gui.shared.items_cache.InventoryRequester.getPreviousItem (Runtime class dictionary)
- gui.shared.items_cache.InventoryRequester - **DECLARES_METHOD** -> gui.shared.items_cache.InventoryRequester._InventoryRequester__updateC11nProgressionDataForItem (Runtime class dictionary)
- gui.shared.items_cache.InventoryRequester - **DECLARES_METHOD** -> gui.shared.items_cache.InventoryRequester._InventoryRequester__makeSimpleItem (Runtime class dictionary)
- gui.shared.items_cache.InventoryRequester - **DECLARES_METHOD** -> gui.shared.items_cache.InventoryRequester.updateC11nProgressionData (Runtime class dictionary)
- gui.shared.items_cache.InventoryRequester - **DECLARES_METHOD** -> gui.shared.items_cache.InventoryRequester.getVehPostProgressionFeaturesListByCD (Runtime class dictionary)
- gui.shared.items_cache.InventoryRequester - **DECLARES_METHOD** -> gui.shared.items_cache.InventoryRequester.TMAN_DATA (Runtime class dictionary)
- gui.shared.items_cache.InventoryRequester - **DECLARES_METHOD** -> gui.shared.items_cache.InventoryRequester.getIventoryVehiclesCDs (Runtime class dictionary)
- gui.shared.items_cache.InventoryRequester - **DECLARES_METHOD** -> gui.shared.items_cache.InventoryRequester.CUSTOMIZATION_PROGRESS_DATA (Runtime class dictionary)
- gui.shared.items_cache.InventoryRequester - **DECLARES_METHOD** -> gui.shared.items_cache.InventoryRequester._requestCache (Runtime class dictionary)
- gui.shared.items_cache.InventoryRequester - **DECLARES_METHOD** -> gui.shared.items_cache.InventoryRequester._InventoryRequester__makeOutfit (Runtime class dictionary)
- gui.shared.items_cache.InventoryRequester - **DECLARES_METHOD** -> gui.shared.items_cache.InventoryRequester._InventoryRequester__getMaker (Runtime class dictionary)
- gui.shared.items_cache.InventoryRequester - **DECLARES_METHOD** -> gui.shared.items_cache.InventoryRequester._InventoryRequester__getNewCustomizationsItemsData (Runtime class dictionary)
- gui.shared.items_cache.InventoryRequester - **DECLARES_METHOD** -> gui.shared.items_cache.InventoryRequester.getC11nProgressionData (Runtime class dictionary)
- gui.shared.items_cache.InventoryRequester - **DECLARES_METHOD** -> gui.shared.items_cache.InventoryRequester.getC11nItemAppliedVehicles (Runtime class dictionary)
- gui.shared.items_cache.InventoryRequester - **DECLARES_METHOD** -> gui.shared.items_cache.InventoryRequester.getTankmanData (Runtime class dictionary)
- gui.shared.items_cache.InventoryRequester - **DECLARES_METHOD** -> gui.shared.items_cache.InventoryRequester._InventoryRequester__getItemsData (Runtime class dictionary)
- gui.shared.items_cache.InventoryRequester - **DECLARES_METHOD** -> gui.shared.items_cache.InventoryRequester._response (Runtime class dictionary)
- gui.shared.items_cache.InventoryRequester - **DECLARES_METHOD** -> gui.shared.items_cache.InventoryRequester._InventoryRequester__getTankmanData (Runtime class dictionary)
- gui.shared.items_cache.InventoryRequester - **DECLARES_METHOD** -> gui.shared.items_cache.InventoryRequester._InventoryRequester__makeItem (Runtime class dictionary)
- gui.shared.items_cache.InventoryRequester - **DECLARES_METHOD** -> gui.shared.items_cache.InventoryRequester._InventoryRequester__getC11nItemNoveltyDataForVehicle (Runtime class dictionary)
- gui.shared.items_cache.InventoryRequester - **DECLARES_METHOD** -> gui.shared.items_cache.InventoryRequester.getVehExtData (Runtime class dictionary)
- gui.shared.items_cache.InventoryRequester - **DECLARES_METHOD** -> gui.shared.items_cache.InventoryRequester._InventoryRequester__getTankmenData (Runtime class dictionary)
- gui.shared.items_cache.InventoryRequester - **DECLARES_METHOD** -> gui.shared.items_cache.InventoryRequester.getC11nItemAppliedOnVehicleCount (Runtime class dictionary)
- gui.shared.items_cache.InventoryRequester - **DECLARES_METHOD** -> gui.shared.items_cache.InventoryRequester.getItemData (Runtime class dictionary)
- gui.shared.items_cache.InventoryRequester - **DECLARES_METHOD** -> gui.shared.items_cache.InventoryRequester.getItems (Runtime class dictionary)
- gui.shared.items_cache.InventoryRequester - **DECLARES_METHOD** -> gui.shared.items_cache.InventoryRequester.getVehPostProgression (Runtime class dictionary)
- gui.shared.items_cache.InventoryRequester - **DECLARES_METHOD** -> gui.shared.items_cache.InventoryRequester.getC11nSerialNumber (Runtime class dictionary)
- gui.shared.items_cache.InventoryRequester - **DECLARES_METHOD** -> gui.shared.items_cache.InventoryRequester.VEH_DATA (Runtime class dictionary)
- gui.shared.items_cache.InventoryRequester - **DECLARES_METHOD** -> gui.shared.items_cache.InventoryRequester.getFreeSlots (Runtime class dictionary)
- gui.shared.items_cache.InventoryRequester - **DECLARES_METHOD** -> gui.shared.items_cache.InventoryRequester.getDynSlotTypeID (Runtime class dictionary)
- gui.shared.items_cache.InventoryRequester - **DECLARES_METHOD** -> gui.shared.items_cache.InventoryRequester._InventoryRequester__getVehiclesData (Runtime class dictionary)
- gui.shared.items_cache.InventoryRequester - **DECLARES_METHOD** -> gui.shared.items_cache.InventoryRequester._InventoryRequester__makeVehicle (Runtime class dictionary)
- gui.shared.items_cache.InventoryRequester - **DECLARES_METHOD** -> gui.shared.items_cache.InventoryRequester.getOutfitData (Runtime class dictionary)
- gui.shared.items_cache.InventoryRequester - **DECLARES_METHOD** -> gui.shared.items_cache.InventoryRequester.ITEM_DATA (Runtime class dictionary)
- gui.shared.items_cache.InventoryRequester - **DECLARES_METHOD** -> gui.shared.items_cache.InventoryRequester.initC11nItemsNoveltyData (Runtime class dictionary)
- gui.shared.items_cache.InventoryRequester - **DECLARES_METHOD** -> gui.shared.items_cache.InventoryRequester.OUTFIT_DATA (Runtime class dictionary)
- gui.shared.items_cache.InventoryRequester - **DECLARES_METHOD** -> gui.shared.items_cache.InventoryRequester.getC11nProgressionDataForItem (Runtime class dictionary)
- gui.shared.items_cache.InventoryRequester - **DECLARES_METHOD** -> gui.shared.items_cache.InventoryRequester._InventoryRequester__getCustomizationsData (Runtime class dictionary)
- gui.shared.items_cache.InventoryRequester - **DECLARES_METHOD** -> gui.shared.items_cache.InventoryRequester.getInstalledEnhancements (Runtime class dictionary)
- gui.shared.items_cache.InventoryRequester - **DECLARES_METHOD** -> gui.shared.items_cache.InventoryRequester.invalidateItem (Runtime class dictionary)
- gui.shared.items_cache.InventoryRequester - **DECLARES_METHOD** -> gui.shared.items_cache.InventoryRequester.getInvIDsIterator (Runtime class dictionary)
- gui.shared.items_cache.InventoryRequester - **DECLARES_METHOD** -> gui.shared.items_cache.InventoryRequester._InventoryRequester__makeTankman (Runtime class dictionary)
- gui.shared.items_cache.InventoryRequester - **DECLARES_METHOD** -> gui.shared.items_cache.InventoryRequester.getC11nProgressionDataForVehicle (Runtime class dictionary)
- gui.shared.items_cache.InventoryRequester - **DECLARES_METHOD** -> gui.shared.items_cache.InventoryRequester.clear (Runtime class dictionary)
- gui.shared.items_cache.InventoryRequester - **DECLARES_METHOD** -> gui.shared.items_cache.InventoryRequester.updateC11nProgressionDataForItem (Runtime class dictionary)
- gui.shared.items_cache.InventoryRequester - **DECLARES_METHOD** -> gui.shared.items_cache.InventoryRequester.getItemsData (Runtime class dictionary)
- gui.shared.items_cache.InventoryRequester - **DECLARES_METHOD** -> gui.shared.items_cache.InventoryRequester.getC11nItemsNoveltyCounters (Runtime class dictionary)
- gui.shared.items_cache.InventoryRequester - **DECLARES_METHOD** -> gui.shared.items_cache.InventoryRequester.getInventoryEnhancements (Runtime class dictionary)
- gui.shared.items_cache.InventoryRequester - **DECLARES_METHOD** -> gui.shared.items_cache.InventoryRequester.getC11nItemNoveltyData (Runtime class dictionary)
- gui.shared.items_cache.InventoryRequester - **DECLARES_METHOD** -> gui.shared.items_cache.InventoryRequester.getVehicleData (Runtime class dictionary)
- gui.shared.items_cache.InventoryRequester - **DECLARES_METHOD** -> gui.shared.items_cache.InventoryRequester.updateC11nItemNoveltyData (Runtime class dictionary)
- gui.shared.items_cache.InventoryRequester - **DECLARES_METHOD** -> gui.shared.items_cache.InventoryRequester._InventoryRequester__getCrewSkinsData (Runtime class dictionary)
- gui.shared.items_cache.IItemsCache - **INHERITS** -> skeletons.gui.shared.utils.requesters.IRequester (Runtime class __bases__)
- gui.shared.items_cache.IItemsCache - **DECLARES_PROPERTY** -> gui.shared.items_cache.IItemsCache.waitForSync (Runtime property descriptor)
- gui.shared.items_cache.IItemsCache - **DECLARES_PROPERTY** -> gui.shared.items_cache.IItemsCache.items (Runtime property descriptor)
- gui.shared.items_cache.IItemsCache - **DECLARES_PROPERTY** -> gui.shared.items_cache.IItemsCache.compatVehiclesCache (Runtime property descriptor)
- gui.shared.items_cache.IItemsCache - **DECLARES_METHOD** -> gui.shared.items_cache.IItemsCache.update (Runtime class dictionary)
- gui.shared.items_cache.IItemsCache - **DECLARES_METHOD** -> gui.shared.items_cache.IItemsCache.fini (Runtime class dictionary)
- gui.shared.items_cache.IItemsCache - **DECLARES_METHOD** -> gui.shared.items_cache.IItemsCache.init (Runtime class dictionary)
- gui.shared.items_cache.IItemsCache - **DECLARES_METHOD** -> gui.shared.items_cache.IItemsCache.onDisconnected (Runtime class dictionary)
- gui.shared.items_cache.PetRequesterRequester - **INHERITS** -> gui.shared.utils.requesters.abstract.AbstractSyncDataRequester (Runtime class __bases__)
- gui.shared.items_cache.PetRequesterRequester - **INHERITS** -> skeletons.gui.shared.utils.requesters.IPetSystemRequester (Runtime class __bases__)
- gui.shared.items_cache.PetRequesterRequester - **DECLARES_METHOD** -> gui.shared.items_cache.PetRequesterRequester.getActiveEventID (Runtime class dictionary)
- gui.shared.items_cache.PetRequesterRequester - **DECLARES_METHOD** -> gui.shared.items_cache.PetRequesterRequester.getSynergyPoints (Runtime class dictionary)
- gui.shared.items_cache.PetRequesterRequester - **DECLARES_METHOD** -> gui.shared.items_cache.PetRequesterRequester.isPetUnlocked (Runtime class dictionary)
- gui.shared.items_cache.PetRequesterRequester - **DECLARES_METHOD** -> gui.shared.items_cache.PetRequesterRequester.getAppliedBonusCount (Runtime class dictionary)
- gui.shared.items_cache.PetRequesterRequester - **DECLARES_METHOD** -> gui.shared.items_cache.PetRequesterRequester.getUnlockedPetIDs (Runtime class dictionary)
- gui.shared.items_cache.PetRequesterRequester - **DECLARES_METHOD** -> gui.shared.items_cache.PetRequesterRequester.getStateBehavior (Runtime class dictionary)
- gui.shared.items_cache.PetRequesterRequester - **DECLARES_METHOD** -> gui.shared.items_cache.PetRequesterRequester.getBonuses (Runtime class dictionary)
- gui.shared.items_cache.PetRequesterRequester - **DECLARES_METHOD** -> gui.shared.items_cache.PetRequesterRequester.getActivePetID (Runtime class dictionary)
- gui.shared.items_cache.PetRequesterRequester - **DECLARES_METHOD** -> gui.shared.items_cache.PetRequesterRequester._requestCache (Runtime class dictionary)
- gui.shared.items_cache.PetRequesterRequester - **DECLARES_METHOD** -> gui.shared.items_cache.PetRequesterRequester.getFirstClickedSynergyPets (Runtime class dictionary)
- gui.shared.items_cache.PetRequesterRequester - **DECLARES_METHOD** -> gui.shared.items_cache.PetRequesterRequester.getSynergyLevel (Runtime class dictionary)
- gui.shared.items_cache.PetRequesterRequester - **DECLARES_METHOD** -> gui.shared.items_cache.PetRequesterRequester.getSelectedName (Runtime class dictionary)
- gui.shared.items_cache.PetRequesterRequester - **DECLARES_METHOD** -> gui.shared.items_cache.PetRequesterRequester._PetRequesterRequester__getSynergyStorage (Runtime class dictionary)
- gui.shared.items_cache.PetRequesterRequester - **DECLARES_METHOD** -> gui.shared.items_cache.PetRequesterRequester._preprocessValidData (Runtime class dictionary)
- gui.shared.items_cache.PetRequesterRequester - **DECLARES_METHOD** -> gui.shared.items_cache.PetRequesterRequester.getActiveBonus (Runtime class dictionary)
- gui.shared.items_cache.BattleRoyaleRequester - **INHERITS** -> gui.shared.utils.requesters.abstract.AbstractSyncDataRequester (Runtime class __bases__)
- gui.shared.items_cache.BattleRoyaleRequester - **INHERITS** -> skeletons.gui.shared.utils.requesters.IBattleRoyaleRequester (Runtime class __bases__)
- gui.shared.items_cache.BattleRoyaleRequester - **DECLARES_METHOD** -> gui.shared.items_cache.BattleRoyaleRequester._requestCache (Runtime class dictionary)
- gui.shared.items_cache.BattleRoyaleRequester - **DECLARES_PROPERTY** -> gui.shared.items_cache.BattleRoyaleRequester.battleCount (Runtime property descriptor)
- gui.shared.items_cache.BattleRoyaleRequester - **DECLARES_METHOD** -> gui.shared.items_cache.BattleRoyaleRequester.getStats (Runtime class dictionary)
- gui.shared.items_cache.BattleRoyaleRequester - **DECLARES_PROPERTY** -> gui.shared.items_cache.BattleRoyaleRequester.topCount (Runtime property descriptor)
- gui.shared.items_cache.BattleRoyaleRequester - **DECLARES_METHOD** -> gui.shared.items_cache.BattleRoyaleRequester._preprocessValidData (Runtime class dictionary)
- gui.shared.items_cache.BattleRoyaleRequester - **DECLARES_PROPERTY** -> gui.shared.items_cache.BattleRoyaleRequester.dailyBonusUsedVehicles (Runtime property descriptor)
- gui.shared.items_cache.BattleRoyaleRequester - **DECLARES_PROPERTY** -> gui.shared.items_cache.BattleRoyaleRequester.killCount (Runtime property descriptor)
- gui.shared.items_cache.BattleRoyaleRequester - **DECLARES_PROPERTY** -> gui.shared.items_cache.BattleRoyaleRequester.accTitle (Runtime property descriptor)
- gui.shared.items_cache.VehicleRotationRequester - **INHERITS** -> gui.shared.utils.requesters.abstract.AbstractSyncDataRequester (Runtime class __bases__)
- gui.shared.items_cache.VehicleRotationRequester - **INHERITS** -> skeletons.gui.shared.utils.requesters.IVehicleRotationRequester (Runtime class __bases__)
- gui.shared.items_cache.VehicleRotationRequester - **DECLARES_METHOD** -> gui.shared.items_cache.VehicleRotationRequester.isInfinite (Runtime class dictionary)
- gui.shared.items_cache.VehicleRotationRequester - **DECLARES_PROPERTY** -> gui.shared.items_cache.VehicleRotationRequester._groupLocks (Runtime property descriptor)
- gui.shared.items_cache.VehicleRotationRequester - **DECLARES_METHOD** -> gui.shared.items_cache.VehicleRotationRequester._requestCache (Runtime class dictionary)
- gui.shared.items_cache.VehicleRotationRequester - **DECLARES_METHOD** -> gui.shared.items_cache.VehicleRotationRequester.getGroupNum (Runtime class dictionary)
- gui.shared.items_cache.VehicleRotationRequester - **DECLARES_METHOD** -> gui.shared.items_cache.VehicleRotationRequester.isGroupLocked (Runtime class dictionary)
- gui.shared.items_cache.VehicleRotationRequester - **DECLARES_METHOD** -> gui.shared.items_cache.VehicleRotationRequester.getBattlesCount (Runtime class dictionary)
- gui.shared.items_cache.VehicleRotationRequester - **DECLARES_METHOD** -> gui.shared.items_cache.VehicleRotationRequester.unlockedBy (Runtime class dictionary)
- gui.shared.items_cache.BattlePassRequester - **INHERITS** -> gui.shared.utils.requesters.abstract.AbstractSyncDataRequester (Runtime class __bases__)
- gui.shared.items_cache.BattlePassRequester - **INHERITS** -> skeletons.gui.shared.utils.requesters.IBattlePassRequester (Runtime class __bases__)
- gui.shared.items_cache.BattlePassRequester - **DECLARES_METHOD** -> gui.shared.items_cache.BattlePassRequester.getState (Runtime class dictionary)
- gui.shared.items_cache.BattlePassRequester - **DECLARES_METHOD** -> gui.shared.items_cache.BattlePassRequester.getActiveChapterID (Runtime class dictionary)
- gui.shared.items_cache.BattlePassRequester - **DECLARES_METHOD** -> gui.shared.items_cache.BattlePassRequester._requestCache (Runtime class dictionary)
- gui.shared.items_cache.BattlePassRequester - **DECLARES_METHOD** -> gui.shared.items_cache.BattlePassRequester.getChapterStats (Runtime class dictionary)
- gui.shared.items_cache.BattlePassRequester - **DECLARES_METHOD** -> gui.shared.items_cache.BattlePassRequester.getCurrentLevelByChapterID (Runtime class dictionary)
- gui.shared.items_cache.BattlePassRequester - **DECLARES_METHOD** -> gui.shared.items_cache.BattlePassRequester.getPointsByChapterID (Runtime class dictionary)
- gui.shared.items_cache.BattlePassRequester - **DECLARES_METHOD** -> gui.shared.items_cache.BattlePassRequester.getNonChapterPoints (Runtime class dictionary)
- gui.shared.items_cache.BattlePassRequester - **DECLARES_METHOD** -> gui.shared.items_cache.BattlePassRequester.getPointsForVehicle (Runtime class dictionary)
- gui.shared.items_cache.BattlePassRequester - **DECLARES_METHOD** -> gui.shared.items_cache.BattlePassRequester.getSeasonID (Runtime class dictionary)
- gui.shared.items_cache.BattlePassRequester - **DECLARES_METHOD** -> gui.shared.items_cache.BattlePassRequester._preprocessValidData (Runtime class dictionary)
- gui.shared.items_cache.CompatVehiclesCache - **INHERITS** -> __builtin__.object (Runtime class __bases__)
- gui.shared.items_cache.CompatVehiclesCache - **DECLARES_METHOD** -> gui.shared.items_cache.CompatVehiclesCache._CompatVehiclesCache__addCacheForVehicle (Runtime class dictionary)
- gui.shared.items_cache.CompatVehiclesCache - **DECLARES_METHOD** -> gui.shared.items_cache.CompatVehiclesCache.clear (Runtime class dictionary)
- gui.shared.items_cache.CompatVehiclesCache - **DECLARES_METHOD** -> gui.shared.items_cache.CompatVehiclesCache.getFittedCache (Runtime class dictionary)
- gui.shared.items_cache.CompatVehiclesCache - **DECLARES_METHOD** -> gui.shared.items_cache.CompatVehiclesCache.invalidateFullData (Runtime class dictionary)
- gui.shared.items_cache.CompatVehiclesCache - **DECLARES_METHOD** -> gui.shared.items_cache.CompatVehiclesCache._CompatVehiclesCache__invalidateFittedCache (Runtime class dictionary)
- gui.shared.items_cache.CompatVehiclesCache - **DECLARES_METHOD** -> gui.shared.items_cache.CompatVehiclesCache._CompatVehiclesCache__removeCacheForVehicle (Runtime class dictionary)
- gui.shared.items_cache.CompatVehiclesCache - **DECLARES_METHOD** -> gui.shared.items_cache.CompatVehiclesCache.getCompatCache (Runtime class dictionary)
- gui.shared.items_cache.CompatVehiclesCache - **DECLARES_METHOD** -> gui.shared.items_cache.CompatVehiclesCache._CompatVehiclesCache__invalidateCompatCache (Runtime class dictionary)
- gui.shared.items_cache.CompatVehiclesCache - **DECLARES_METHOD** -> gui.shared.items_cache.CompatVehiclesCache.invalidateData (Runtime class dictionary)
- gui.shared.items_cache.SoftException - **INHERITS** -> exceptions.Exception (Runtime class __bases__)
- gui.shared.items_cache.GiftSystemRequester - **INHERITS** -> gui.shared.utils.requesters.abstract.AbstractSyncDataRequester (Runtime class __bases__)
- gui.shared.items_cache.GiftSystemRequester - **INHERITS** -> skeletons.gui.shared.utils.requesters.IGiftSystemRequester (Runtime class __bases__)
- gui.shared.items_cache.GiftSystemRequester - **DECLARES_PROPERTY** -> gui.shared.items_cache.GiftSystemRequester.isHistoryReady (Runtime property descriptor)
- gui.shared.items_cache.GiftSystemRequester - **DECLARES_METHOD** -> gui.shared.items_cache.GiftSystemRequester._requestCache (Runtime class dictionary)
- gui.shared.items_cache.ShopRequester - **INHERITS** -> gui.shared.utils.requesters.abstract.AbstractSyncDataRequester (Runtime class __bases__)
- gui.shared.items_cache.ShopRequester - **INHERITS** -> gui.shared.utils.requesters.ShopRequester.ShopCommonStats (Runtime class __bases__)
- gui.shared.items_cache.ShopRequester - **INHERITS** -> skeletons.gui.shared.utils.requesters.IShopRequester (Runtime class __bases__)
- gui.shared.items_cache.ShopRequester - **DECLARES_METHOD** -> gui.shared.items_cache.ShopRequester.isActionOnPremium (Runtime class dictionary)
- gui.shared.items_cache.ShopRequester - **DECLARES_METHOD** -> gui.shared.items_cache.ShopRequester._ShopRequester__applyGoodyToStudyCost (Runtime class dictionary)
- gui.shared.items_cache.ShopRequester - **DECLARES_PROPERTY** -> gui.shared.items_cache.ShopRequester.personalSlotDiscounts (Runtime property descriptor)
- gui.shared.items_cache.ShopRequester - **DECLARES_METHOD** -> gui.shared.items_cache.ShopRequester._ShopRequester__personalDiscountsByTarget (Runtime class dictionary)
- gui.shared.items_cache.ShopRequester - **DECLARES_PROPERTY** -> gui.shared.items_cache.ShopRequester.personalTankmanDiscounts (Runtime property descriptor)
- gui.shared.items_cache.ShopRequester - **DECLARES_METHOD** -> gui.shared.items_cache.ShopRequester.getTankmanCostWithGoodyDiscount (Runtime class dictionary)
- gui.shared.items_cache.ShopRequester - **DECLARES_METHOD** -> gui.shared.items_cache.ShopRequester.getVehicleSlotsItemPrice (Runtime class dictionary)
- gui.shared.items_cache.ShopRequester - **DECLARES_METHOD** -> gui.shared.items_cache.ShopRequester.getVehicleSlotsPrice (Runtime class dictionary)
- gui.shared.items_cache.ShopRequester - **DECLARES_METHOD** -> gui.shared.items_cache.ShopRequester._ShopRequester__getPriceWithDiscount (Runtime class dictionary)
- gui.shared.items_cache.ShopRequester - **DECLARES_METHOD** -> gui.shared.items_cache.ShopRequester._ShopRequester__getDiscountsDescriptionsByTarget (Runtime class dictionary)
- gui.shared.items_cache.ShopRequester - **DECLARES_METHOD** -> gui.shared.items_cache.ShopRequester.customRoleSlotChangeCost (Runtime class dictionary)
- gui.shared.items_cache.ShopRequester - **DECLARES_METHOD** -> gui.shared.items_cache.ShopRequester._requestCache (Runtime class dictionary)
- gui.shared.items_cache.ShopRequester - **DECLARES_PROPERTY** -> gui.shared.items_cache.ShopRequester.personalPremiumPacketsDiscounts (Runtime property descriptor)
- gui.shared.items_cache.ShopRequester - **DECLARES_METHOD** -> gui.shared.items_cache.ShopRequester.clear (Runtime class dictionary)
- gui.shared.items_cache.ShopRequester - **DECLARES_METHOD** -> gui.shared.items_cache.ShopRequester.getPremiumCostWithDiscount (Runtime class dictionary)
- gui.shared.items_cache.ShopRequester - **DECLARES_METHOD** -> gui.shared.items_cache.ShopRequester.getPetCostWithDiscount (Runtime class dictionary)
- gui.shared.items_cache.ShopRequester - **DECLARES_PROPERTY** -> gui.shared.items_cache.ShopRequester.personalVehicleDiscounts (Runtime property descriptor)
- gui.shared.items_cache.ShopRequester - **DECLARES_METHOD** -> gui.shared.items_cache.ShopRequester.getValue (Runtime class dictionary)
- gui.shared.items_cache.ShopRequester - **DECLARES_METHOD** -> gui.shared.items_cache.ShopRequester.getTankmanCostItemPrices (Runtime class dictionary)
- gui.shared.items_cache.ShopRequester - **DECLARES_PROPERTY** -> gui.shared.items_cache.ShopRequester.personalPetDiscounts (Runtime property descriptor)
- gui.shared.items_cache.ShopRequester - **DECLARES_METHOD** -> gui.shared.items_cache.ShopRequester.getVehicleDiscountDescriptions (Runtime class dictionary)
- gui.shared.items_cache.ShopRequester - **DECLARES_METHOD** -> gui.shared.items_cache.ShopRequester._preprocessValidData (Runtime class dictionary)
- gui.shared.items_cache.ShopRequester - **DECLARES_METHOD** -> gui.shared.items_cache.ShopRequester.bestGoody (Runtime class dictionary)
- gui.shared.items_cache.ShopRequester - **DECLARES_METHOD** -> gui.shared.items_cache.ShopRequester._response (Runtime class dictionary)
- gui.shared.items_cache.ShopRequester - **DECLARES_METHOD** -> gui.shared.items_cache.ShopRequester.getPersonalVehicleDiscountPrice (Runtime class dictionary)
- gui.shared.items_cache.BadgesRequester - **INHERITS** -> gui.shared.utils.requesters.abstract.AbstractSyncDataRequester (Runtime class __bases__)
- gui.shared.items_cache.BadgesRequester - **INHERITS** -> skeletons.gui.shared.utils.requesters.IBadgesRequester (Runtime class __bases__)
- gui.shared.items_cache.BadgesRequester - **DECLARES_PROPERTY** -> gui.shared.items_cache.BadgesRequester.available (Runtime property descriptor)
- gui.shared.items_cache.BadgesRequester - **DECLARES_METHOD** -> gui.shared.items_cache.BadgesRequester._requestCache (Runtime class dictionary)
- gui.shared.items_cache.BadgesRequester - **DECLARES_PROPERTY** -> gui.shared.items_cache.BadgesRequester.selected (Runtime property descriptor)
- gui.shared.items_cache.ItemsCache - **INHERITS** -> skeletons.gui.shared.IItemsCache (Runtime class __bases__)
- gui.shared.items_cache.ItemsCache - **DECLARES_PROPERTY** -> gui.shared.items_cache.ItemsCache.waitForSync (Runtime property descriptor)
- gui.shared.items_cache.ItemsCache - **DECLARES_METHOD** -> gui.shared.items_cache.ItemsCache._ItemsCache__pe_onStatsResync (Runtime class dictionary)
- gui.shared.items_cache.ItemsCache - **DECLARES_METHOD** -> gui.shared.items_cache.ItemsCache.update (Runtime class dictionary)
- gui.shared.items_cache.ItemsCache - **DECLARES_METHOD** -> gui.shared.items_cache.ItemsCache.fini (Runtime class dictionary)
- gui.shared.items_cache.ItemsCache - **DECLARES_METHOD** -> gui.shared.items_cache.ItemsCache.onDisconnected (Runtime class dictionary)
- gui.shared.items_cache.ItemsCache - **DECLARES_METHOD** -> gui.shared.items_cache.ItemsCache._ItemsCache__invalidateFullData (Runtime class dictionary)
- gui.shared.items_cache.ItemsCache - **DECLARES_METHOD** -> gui.shared.items_cache.ItemsCache._ItemsCache__pe_onInventoryResync (Runtime class dictionary)
- gui.shared.items_cache.ItemsCache - **DECLARES_METHOD** -> gui.shared.items_cache.ItemsCache._ItemsCache__invalidateData (Runtime class dictionary)
- gui.shared.items_cache.ItemsCache - **DECLARES_METHOD** -> gui.shared.items_cache.ItemsCache._onResync (Runtime class dictionary)
- gui.shared.items_cache.ItemsCache - **DECLARES_PROPERTY** -> gui.shared.items_cache.ItemsCache.items (Runtime property descriptor)
- gui.shared.items_cache.ItemsCache - **DECLARES_METHOD** -> gui.shared.items_cache.ItemsCache.clear (Runtime class dictionary)
- gui.shared.items_cache.ItemsCache - **DECLARES_METHOD** -> gui.shared.items_cache.ItemsCache.request (Runtime class dictionary)
- gui.shared.items_cache.ItemsCache - **DECLARES_METHOD** -> gui.shared.items_cache.ItemsCache._ItemsCache__pe_onDossiersResync (Runtime class dictionary)
- gui.shared.items_cache.ItemsCache - **DECLARES_METHOD** -> gui.shared.items_cache.ItemsCache.isSynced (Runtime class dictionary)
- gui.shared.items_cache.ItemsCache - **DECLARES_METHOD** -> gui.shared.items_cache.ItemsCache.init (Runtime class dictionary)
- gui.shared.items_cache.ItemsCache - **DECLARES_PROPERTY** -> gui.shared.items_cache.ItemsCache.compatVehiclesCache (Runtime property descriptor)
- gui.shared.items_cache.ItemsCache - **DECLARES_METHOD** -> gui.shared.items_cache.ItemsCache._onCenterIsLongDisconnected (Runtime class dictionary)
- gui.shared.items_cache - **IMPORTS** -> helpers.dependency (Runtime module namespace reference)
- gui.shared.items_cache.range - **INHERITS** -> _abcoll.Sequence (Runtime class __bases__)
- gui.shared.items_cache.range - **DECLARES_METHOD** -> gui.shared.items_cache.range.count (Runtime class dictionary)
- gui.shared.items_cache.range - **DECLARES_METHOD** -> gui.shared.items_cache.range.index (Runtime class dictionary)
- gui.shared.items_cache.range - **DECLARES_PROPERTY** -> gui.shared.items_cache.range.stop (Runtime property descriptor)
- gui.shared.items_cache.range - **DECLARES_PROPERTY** -> gui.shared.items_cache.range.start (Runtime property descriptor)
- gui.shared.items_cache.range - **DECLARES_PROPERTY** -> gui.shared.items_cache.range.step (Runtime property descriptor)
- gui.shared.items_cache.range - **DECLARES_METHOD** -> gui.shared.items_cache.range._newrange__getitem_slice (Runtime class dictionary)
- gui.shared.items_cache.ChallengesRequester - **INHERITS** -> gui.shared.utils.requesters.abstract.AbstractSyncDataRequester (Runtime class __bases__)
- gui.shared.items_cache.ChallengesRequester - **INHERITS** -> skeletons.gui.shared.utils.requesters.IChallengesRequester (Runtime class __bases__)
- gui.shared.items_cache.ChallengesRequester - **DECLARES_METHOD** -> gui.shared.items_cache.ChallengesRequester._requestCache (Runtime class dictionary)
- gui.shared.items_cache.ChallengesRequester - **DECLARES_METHOD** -> gui.shared.items_cache.ChallengesRequester._preprocessValidData (Runtime class dictionary)
- gui.shared.items_cache.ChallengesRequester - **DECLARES_METHOD** -> gui.shared.items_cache.ChallengesRequester.getUsedFreeRestarts (Runtime class dictionary)
- gui.shared.items_cache.GameRestrictionsRequester - **INHERITS** -> gui.shared.utils.requesters.abstract.AbstractSyncDataRequester (Runtime class __bases__)
- gui.shared.items_cache.GameRestrictionsRequester - **INHERITS** -> skeletons.gui.shared.utils.requesters.IGameRestrictionsRequester (Runtime class __bases__)
- gui.shared.items_cache.GameRestrictionsRequester - **DECLARES_PROPERTY** -> gui.shared.items_cache.GameRestrictionsRequester.hasSessionLimit (Runtime property descriptor)
- gui.shared.items_cache.GameRestrictionsRequester - **DECLARES_PROPERTY** -> gui.shared.items_cache.GameRestrictionsRequester.session (Runtime property descriptor)
- gui.shared.items_cache.GameRestrictionsRequester - **DECLARES_METHOD** -> gui.shared.items_cache.GameRestrictionsRequester._requestCache (Runtime class dictionary)
- gui.shared.items_cache.GameRestrictionsRequester - **DECLARES_PROPERTY** -> gui.shared.items_cache.GameRestrictionsRequester.settings (Runtime property descriptor)
- gui.shared.items_cache.GameRestrictionsRequester - **DECLARES_PROPERTY** -> gui.shared.items_cache.GameRestrictionsRequester.privateChat (Runtime property descriptor)
- gui.shared.items_cache.GameRestrictionsRequester - **DECLARES_METHOD** -> gui.shared.items_cache.GameRestrictionsRequester.getKickAt (Runtime class dictionary)
- gui.shared.items_cache.Achievements20Requester - **INHERITS** -> gui.shared.utils.requesters.abstract.AbstractSyncDataRequester (Runtime class __bases__)
- gui.shared.items_cache.Achievements20Requester - **INHERITS** -> skeletons.gui.shared.utils.requesters.IAchievements20Requester (Runtime class __bases__)
- gui.shared.items_cache.Achievements20Requester - **DECLARES_METHOD** -> gui.shared.items_cache.Achievements20Requester.getLayoutState (Runtime class dictionary)
- gui.shared.items_cache.Achievements20Requester - **DECLARES_METHOD** -> gui.shared.items_cache.Achievements20Requester._requestCache (Runtime class dictionary)
- gui.shared.items_cache.Achievements20Requester - **DECLARES_METHOD** -> gui.shared.items_cache.Achievements20Requester.getAchievementBitmask (Runtime class dictionary)
- gui.shared.items_cache.Achievements20Requester - **DECLARES_METHOD** -> gui.shared.items_cache.Achievements20Requester._preprocessValidData (Runtime class dictionary)
- gui.shared.items_cache.Achievements20Requester - **DECLARES_METHOD** -> gui.shared.items_cache.Achievements20Requester.getLayoutLength (Runtime class dictionary)
- gui.shared.items_cache.Achievements20Requester - **DECLARES_METHOD** -> gui.shared.items_cache.Achievements20Requester.getLayout (Runtime class dictionary)
- gui.shared.items_cache - **EXPOSES_RUNTIME_INSTANCE** -> PlayerEvents._PlayerEvents (Instance found in module global namespace)
- gui.shared.items_cache.SafeEvent - **INHERITS** -> Event.Event (Runtime class __bases__)
- gui.shared.items_cache.RecycleBinRequester - **INHERITS** -> gui.shared.utils.requesters.abstract.AbstractSyncDataRequester (Runtime class __bases__)
- gui.shared.items_cache.RecycleBinRequester - **INHERITS** -> skeletons.gui.shared.utils.requesters.IRecycleBinRequester (Runtime class __bases__)
- gui.shared.items_cache.RecycleBinRequester - **DECLARES_PROPERTY** -> gui.shared.items_cache.RecycleBinRequester.vehiclesBuffer (Runtime property descriptor)
- gui.shared.items_cache.RecycleBinRequester - **DECLARES_METHOD** -> gui.shared.items_cache.RecycleBinRequester._requestCache (Runtime class dictionary)
- gui.shared.items_cache.RecycleBinRequester - **DECLARES_METHOD** -> gui.shared.items_cache.RecycleBinRequester.getTankmen (Runtime class dictionary)
- gui.shared.items_cache.RecycleBinRequester - **DECLARES_METHOD** -> gui.shared.items_cache.RecycleBinRequester.getVehiclesIntCDs (Runtime class dictionary)
- gui.shared.items_cache.RecycleBinRequester - **DECLARES_METHOD** -> gui.shared.items_cache.RecycleBinRequester.getTankman (Runtime class dictionary)
- gui.shared.items_cache.RecycleBinRequester - **DECLARES_PROPERTY** -> gui.shared.items_cache.RecycleBinRequester.recycleBin (Runtime property descriptor)
- gui.shared.items_cache.RecycleBinRequester - **DECLARES_METHOD** -> gui.shared.items_cache.RecycleBinRequester.getVehicleRestoreInfo (Runtime class dictionary)
- gui.shared.items_cache.IFestivityFactory - **INHERITS** -> __builtin__.object (Runtime class __bases__)
- gui.shared.items_cache.IFestivityFactory - **DECLARES_METHOD** -> gui.shared.items_cache.IFestivityFactory.getProcessor (Runtime class dictionary)
- gui.shared.items_cache.IFestivityFactory - **DECLARES_METHOD** -> gui.shared.items_cache.IFestivityFactory.getController (Runtime class dictionary)
- gui.shared.items_cache.IFestivityFactory - **DECLARES_METHOD** -> gui.shared.items_cache.IFestivityFactory.getRequester (Runtime class dictionary)