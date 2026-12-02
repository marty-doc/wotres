# gui.shared.utils.requesters.ShopRequester

- **Source:** REPL
- **Source Status:** CONFIRMED
- **Topic:** Client-Server Communication
- **Identifier:** REPL://module/gui.shared.utils.requesters.ShopRequester
- **Objects:** 350
- **Updated:** 2026-12-02 11:17:28

## Objects

### gui.shared.utils.requesters.ShopRequester

- Type: module
- Evidence Levels: CONFIRMED

**Representation:**

scripts/client/gui/shared/utils/requesters/ShopRequester.pyc

**Attributes and Metadata (JSON):**

{
  "attribute_count": 53, 
  "attribute_names": [
    "ARENA_BONUS_TYPE", 
    "AbstractSyncDataRequester", 
    "BigWorld", 
    "CUSTOM_ROLE_SLOT_CHANGE_PRICE", 
    "Currency", 
    "DefaultShopRequester", 
    "GOODIE_RESOURCE_TYPE", 
    "GOODIE_TARGET_TYPE", 
    "GOODIE_VARIETY", 
    "GoodieData", 
    "IShopCommonStats", 
    "IShopRequester", 
    "ItemPrice", 
    "ItemsPrices", 
    "MONEY_UNDEFINED", 
    "Money", 
    "ShopCommonStats", 
    "ShopRequester", 
    "WIN_XP_FACTOR_MODE", 
    "_ConditionData", 
    "_DEFAULT_CLAN_CREATION_COST", 
    "_DEFAULT_CRYSTAL_EXCHANGE_RATE", 
    "_DEFAULT_EXCHANGE_RATE", 
    "_DEFAULT_SELL_PRICE_MODIF", 
    "_DEFAULT_SLOT_PRICE", 
    "_NamedGoodieData", 
    "_PREMIUM_CREW_IDX", 
    "_ResourceData", 
    "_TankmenRestoreConfig", 
    "_TargetData", 
    "_VehiclesRestoreConfig", 
    "_logger", 
    "absolute_import", 
    "getNextBerthPackPrice", 
    "getNextSlotPrice", 
    "getPostProgressionPrice", 
    "getPremiumCost", 
    "getPriceWithDiscount", 
    "iteritems", 
    "logging", 
    "map", 
    "namedtuple", 
    "range", 
    "typing", 
    "viewitems", 
    "viewvalues", 
    "weakref"
  ]
}

**Additional Topics:** Equipment and Consumables, User Interface, Missions and Objectives, Store and Purchases

### gui.shared.utils.requesters.ShopRequester.ARENA_BONUS_TYPE

- Type: class
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "attribute_count": 58, 
  "attribute_names": [
    "BATTLE_ROYALE_RANGE", 
    "BATTLE_ROYALE_REGULAR_RANGE", 
    "BATTLE_ROYALE_SOLO", 
    "BATTLE_ROYALE_SQUAD", 
    "BATTLE_ROYALE_SQUAD_RANGE", 
    "BATTLE_ROYALE_TRN_SOLO", 
    "BATTLE_ROYALE_TRN_SQUAD", 
    "BOB", 
    "CLAN", 
    "COMP7", 
    "COMP7_LIGHT", 
    "CYBERSPORT", 
    "EPIC_BATTLE", 
    "EPIC_BATTLE_TRAINING", 
    "EPIC_RANDOM", 
    "EPIC_RANDOM_TRAINING", 
    "EVENT_BATTLES", 
    "EVENT_BATTLES_2", 
    "EVENT_RANDOM", 
    "EXTERNAL_RANGE", 
    "FALLOUT_CLASSIC", 
    "FALLOUT_MULTITEAM", 
    "FALLOUT_RANGE", 
    "FORT_BATTLE_2", 
    "FUN_RANDOM", 
    "GLOBAL_MAP", 
    "GRINCH", 
    "LAST_STAND", 
    "LAST_STAND_HARD", 
    "LAST_STAND_MEDIUM", 
    "MAPBOX", 
    "MAPS_TRAINING", 
    "RANDOM_NP2", 
    "RANDOM_RANGE", 
    "RANGE", 
    "RANKED", 
    "REGULAR", 
    "RTS", 
    "RTS_1x1", 
    "RTS_BATTLES", 
    "RTS_BOOTCAMP", 
    "RTS_RANGE", 
    "SORTIE_2", 
    "STORY_MODE_ONBOARDING", 
    "STORY_MODE_REGULAR", 
    "TOURNAMENT", 
    "TOURNAMENT_CLAN", 
    "TOURNAMENT_COMP7", 
    "TOURNAMENT_EVENT", 
    "TOURNAMENT_RANGE", 
    "TOURNAMENT_REGULAR", 
    "TRAINING", 
    "TRAINING_COMP7", 
    "UNKNOWN", 
    "WEEKEND_BRAWL", 
    "WINBACK"
  ], 
  "bases": []
}

**Additional Topics:** Battle Logic, Equipment and Consumables, User Interface, Missions and Objectives

### gui.shared.utils.requesters.ShopRequester.AbstractSyncDataRequester

- Type: class
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "attribute_count": 6, 
  "attribute_names": [
    "_getDefaultDataValue", 
    "_preprocessValidData", 
    "getCacheValue", 
    "getCacheValueByPath"
  ], 
  "bases": [
    "gui.shared.utils.requesters.abstract.AbstractRequester"
  ]
}

**Additional Topics:** Equipment and Consumables, User Interface, Missions and Objectives, Store and Purchases

### gui.shared.utils.requesters.ShopRequester.AbstractSyncDataRequester._getDefaultDataValue

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.shared.utils.requesters.ShopRequester.AbstractSyncDataRequester"
}

**Additional Topics:** Equipment and Consumables, User Interface, Missions and Objectives, Store and Purchases

### gui.shared.utils.requesters.ShopRequester.AbstractSyncDataRequester._preprocessValidData

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, data)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.shared.utils.requesters.ShopRequester.AbstractSyncDataRequester"
}

**Additional Topics:** Equipment and Consumables, User Interface, Missions and Objectives, Platform and System Integration

### gui.shared.utils.requesters.ShopRequester.AbstractSyncDataRequester.getCacheValue

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.shared.utils.requesters.ShopRequester.AbstractSyncDataRequester"
}

**Additional Topics:** Equipment and Consumables, User Interface, Missions and Objectives, Store and Purchases

### gui.shared.utils.requesters.ShopRequester.AbstractSyncDataRequester.getCacheValueByPath

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.shared.utils.requesters.ShopRequester.AbstractSyncDataRequester"
}

**Additional Topics:** Equipment and Consumables, File System and Packages, User Interface, Missions and Objectives

### gui.shared.utils.requesters.ShopRequester.CUSTOM_ROLE_SLOT_CHANGE_PRICE

- Type: constant
- Evidence Levels: CONFIRMED

**Representation:**

customRoleSlotChangeCost

**Attributes and Metadata (JSON):**

{
  "value_type": "__builtin__.str"
}

**Additional Topics:** Equipment and Consumables, User Interface, Missions and Objectives, Store and Purchases

### gui.shared.utils.requesters.ShopRequester.Currency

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

**Additional Topics:** Equipment and Consumables, User Interface, Missions and Objectives, Progression and Economy

### gui.shared.utils.requesters.ShopRequester.Currency.convertExternal

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (cls, **kwargs)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.shared.utils.requesters.ShopRequester.Currency"
}

**Additional Topics:** Equipment and Consumables, User Interface, Localization and Text, Missions and Objectives

### gui.shared.utils.requesters.ShopRequester.Currency.currencyExternalName

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (cls, currencyName)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.shared.utils.requesters.ShopRequester.Currency"
}

**Additional Topics:** Equipment and Consumables, User Interface, Missions and Objectives, Progression and Economy

### gui.shared.utils.requesters.ShopRequester.Currency.currencyInternalName

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (cls, currencyName)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.shared.utils.requesters.ShopRequester.Currency"
}

**Additional Topics:** Equipment and Consumables, User Interface, Missions and Objectives, Progression and Economy

### gui.shared.utils.requesters.ShopRequester.DefaultShopRequester

- Type: class
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "attribute_count": 55, 
  "attribute_names": [
    "berthsPrices", 
    "camouflageCost", 
    "changeRoleCost", 
    "clanCreationCost", 
    "clear", 
    "dailyXPFactor", 
    "dropSkillsCost", 
    "exchangeRate", 
    "exchangeRateForShellsAndEqs", 
    "freeXPConversion", 
    "freeXPToTManXPRate", 
    "getBattlePassCost", 
    "getBattlePassLevelCost", 
    "getBoosterPrices", 
    "getBoosterPricesTuple", 
    "getCamouflagesHiddens", 
    "getCamouflagesPriceFactors", 
    "getEmblemsGroupHiddens", 
    "getEmblemsGroupPriceFactors", 
    "getGoodiesData", 
    "getHiddenBoosters", 
    "getHiddens", 
    "getInscriptionsGroupHiddens", 
    "getInscriptionsGroupPriceFactors", 
    "getItemPrice", 
    "getItemsData", 
    "getNotToBuyVehicles", 
    "getOperationPrices", 
    "getPaidModernizedRemovalCost", 
    "getPrices", 
    "getValue", 
    "getVehCamouflagePriceFactor", 
    "getVehicleRentPrices", 
    "getVehiclesForGold", 
    "getVehiclesSellPriceFactors", 
    "goodies", 
    "isEnabledBuyingGoldEqsForCredits", 
    "isEnabledBuyingGoldShellsForCredits", 
    "paidDeluxeRemovalCost", 
    "paidRemovalCost", 
    "paidTrophyBasicRemovalCost", 
    "paidTrophyUpgradedRemovalCost", 
    "playerEmblemCost", 
    "playerInscriptionCost", 
    "premiumCost", 
    "revision", 
    "sellPriceModif", 
    "slotsPrices", 
    "tankman", 
    "tankmanCost", 
    "update", 
    "winXPFactorMode"
  ], 
  "bases": [
    "gui.shared.utils.requesters.ShopRequester.ShopCommonStats"
  ]
}

**Additional Topics:** Equipment and Consumables, User Interface, Missions and Objectives, Store and Purchases

### gui.shared.utils.requesters.ShopRequester.DefaultShopRequester.berthsPrices

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.shared.utils.requesters.ShopRequester.DefaultShopRequester"
}

**Additional Topics:** Equipment and Consumables, User Interface, Missions and Objectives, Store and Purchases

### gui.shared.utils.requesters.ShopRequester.DefaultShopRequester.camouflageCost

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.shared.utils.requesters.ShopRequester.DefaultShopRequester"
}

**Additional Topics:** Vehicle Customization, Detection and Visibility, Equipment and Consumables, User Interface

### gui.shared.utils.requesters.ShopRequester.DefaultShopRequester.freeXPConversion

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.shared.utils.requesters.ShopRequester.DefaultShopRequester"
}

**Additional Topics:** Equipment and Consumables, User Interface, Missions and Objectives, Store and Purchases

### gui.shared.utils.requesters.ShopRequester.DefaultShopRequester.getItemPrice

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, intCD)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.shared.utils.requesters.ShopRequester.DefaultShopRequester"
}

**Additional Topics:** Equipment and Consumables, User Interface, Missions and Objectives, Store and Purchases

### gui.shared.utils.requesters.ShopRequester.DefaultShopRequester.getNotToBuyVehicles

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.shared.utils.requesters.ShopRequester.DefaultShopRequester"
}

**Additional Topics:** Equipment and Consumables, User Interface, Missions and Objectives, Store and Purchases

### gui.shared.utils.requesters.ShopRequester.DefaultShopRequester.getVehicleRentPrices

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.shared.utils.requesters.ShopRequester.DefaultShopRequester"
}

**Additional Topics:** Equipment and Consumables, User Interface, Missions and Objectives, Store and Purchases

### gui.shared.utils.requesters.ShopRequester.DefaultShopRequester.goodies

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.shared.utils.requesters.ShopRequester.DefaultShopRequester"
}

**Additional Topics:** Store and Purchases, Equipment and Consumables, User Interface, Missions and Objectives

### gui.shared.utils.requesters.ShopRequester.DefaultShopRequester.paidDeluxeRemovalCost

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.shared.utils.requesters.ShopRequester.DefaultShopRequester"
}

**Additional Topics:** Equipment and Consumables, User Interface, Missions and Objectives, Store and Purchases

### gui.shared.utils.requesters.ShopRequester.DefaultShopRequester.paidTrophyUpgradedRemovalCost

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.shared.utils.requesters.ShopRequester.DefaultShopRequester"
}

**Additional Topics:** Equipment and Consumables, User Interface, Missions and Objectives, Store and Purchases

### gui.shared.utils.requesters.ShopRequester.DefaultShopRequester.playerEmblemCost

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.shared.utils.requesters.ShopRequester.DefaultShopRequester"
}

**Additional Topics:** Equipment and Consumables, User Interface, Missions and Objectives, Store and Purchases

### gui.shared.utils.requesters.ShopRequester.GOODIE_RESOURCE_TYPE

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

**Additional Topics:** Store and Purchases, Equipment and Consumables, User Interface, Missions and Objectives

### gui.shared.utils.requesters.ShopRequester.GOODIE_TARGET_TYPE

- Type: class
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "attribute_count": 13, 
  "attribute_names": [
    "EPIC_POST_BATTLE", 
    "ON_BUY_GOLD_TANKMEN", 
    "ON_BUY_PET", 
    "ON_BUY_PREMIUM", 
    "ON_BUY_SLOT", 
    "ON_BUY_VEHICLE", 
    "ON_DEMOUNT_OPTIONAL_DEVICE", 
    "ON_DROP_SKILL", 
    "ON_EPIC_META", 
    "ON_POST_BATTLE", 
    "XP_TRANSFER"
  ], 
  "bases": []
}

**Additional Topics:** Store and Purchases, Equipment and Consumables, User Interface, Missions and Objectives

### gui.shared.utils.requesters.ShopRequester.GOODIE_VARIETY

- Type: class
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "attribute_count": 14, 
  "attribute_names": [
    "BOOSTER", 
    "BOOSTER_NAME", 
    "DEMOUNT_KIT", 
    "DEMOUNT_KIT_NAME", 
    "DISCOUNT", 
    "DISCOUNT_LIKE", 
    "DISCOUNT_NAME", 
    "MENTORING_LICENSE", 
    "MENTORING_LICENSE_NAME", 
    "NAME_TO_ID", 
    "RECERTIFICATION_FORM", 
    "RECERTIFICATION_FORM_NAME"
  ], 
  "bases": []
}

**Additional Topics:** Store and Purchases, Equipment and Consumables, User Interface, Missions and Objectives

### gui.shared.utils.requesters.ShopRequester.GoodieData

- Type: class
- Evidence Levels: CONFIRMED

**Documentation:**

GoodieData(variety, target, enabled, lifetime, useby, counter, autostart, condition, resource, expireAfter, roundToEndOfGameDay)

**Attributes and Metadata (JSON):**

{
  "attribute_count": 23, 
  "attribute_names": [
    "_asdict", 
    "_fields", 
    "_make", 
    "_replace", 
    "autostart", 
    "condition", 
    "counter", 
    "enabled", 
    "expireAfter", 
    "lifetime", 
    "resource", 
    "roundToEndOfGameDay", 
    "target", 
    "useby", 
    "variety"
  ], 
  "bases": [
    "__builtin__.tuple"
  ]
}

**Additional Topics:** Store and Purchases, Statistics and Analytics, Equipment and Consumables, User Interface

### gui.shared.utils.requesters.ShopRequester.GoodieData._asdict

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (t)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.shared.utils.requesters.ShopRequester.GoodieData"
}

**Additional Topics:** Store and Purchases, Equipment and Consumables, User Interface, Missions and Objectives

### gui.shared.utils.requesters.ShopRequester.GoodieData._make

- Type: method
- Evidence Levels: CONFIRMED

**Documentation:**

Make a new GoodieData object from a sequence or iterable

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.shared.utils.requesters.ShopRequester.GoodieData"
}

**Additional Topics:** Store and Purchases, Equipment and Consumables, User Interface, Missions and Objectives

### gui.shared.utils.requesters.ShopRequester.GoodieData._replace

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (_self, **kwds)

**Documentation:**

Return a new GoodieData object replacing specified fields with new values

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.shared.utils.requesters.ShopRequester.GoodieData"
}

**Additional Topics:** Store and Purchases, Equipment and Consumables, User Interface, Missions and Objectives

### gui.shared.utils.requesters.ShopRequester.GoodieData.autostart

- Type: property
- Evidence Levels: CONFIRMED

**Documentation:**

Alias for field number 6

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.shared.utils.requesters.ShopRequester.GoodieData"
}

**Additional Topics:** Store and Purchases, Equipment and Consumables, User Interface, Missions and Objectives

### gui.shared.utils.requesters.ShopRequester.GoodieData.condition

- Type: property
- Evidence Levels: CONFIRMED

**Documentation:**

Alias for field number 7

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.shared.utils.requesters.ShopRequester.GoodieData"
}

**Additional Topics:** Store and Purchases, Equipment and Consumables, User Interface, Missions and Objectives

### gui.shared.utils.requesters.ShopRequester.GoodieData.counter

- Type: property
- Evidence Levels: CONFIRMED

**Documentation:**

Alias for field number 5

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.shared.utils.requesters.ShopRequester.GoodieData"
}

**Additional Topics:** Store and Purchases, Statistics and Analytics, Equipment and Consumables, User Interface

### gui.shared.utils.requesters.ShopRequester.GoodieData.enabled

- Type: property
- Evidence Levels: CONFIRMED

**Documentation:**

Alias for field number 2

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.shared.utils.requesters.ShopRequester.GoodieData"
}

**Additional Topics:** Store and Purchases, Equipment and Consumables, User Interface, Missions and Objectives

### gui.shared.utils.requesters.ShopRequester.GoodieData.expireAfter

- Type: property
- Evidence Levels: CONFIRMED

**Documentation:**

Alias for field number 9

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.shared.utils.requesters.ShopRequester.GoodieData"
}

**Additional Topics:** Store and Purchases, Equipment and Consumables, User Interface, Missions and Objectives

### gui.shared.utils.requesters.ShopRequester.GoodieData.lifetime

- Type: property
- Evidence Levels: CONFIRMED

**Documentation:**

Alias for field number 3

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.shared.utils.requesters.ShopRequester.GoodieData"
}

**Additional Topics:** Store and Purchases, Equipment and Consumables, User Interface, Missions and Objectives

### gui.shared.utils.requesters.ShopRequester.GoodieData.resource

- Type: property
- Evidence Levels: CONFIRMED

**Documentation:**

Alias for field number 8

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.shared.utils.requesters.ShopRequester.GoodieData"
}

**Additional Topics:** Store and Purchases, Equipment and Consumables, User Interface, Missions and Objectives

### gui.shared.utils.requesters.ShopRequester.GoodieData.roundToEndOfGameDay

- Type: property
- Evidence Levels: CONFIRMED

**Documentation:**

Alias for field number 10

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.shared.utils.requesters.ShopRequester.GoodieData"
}

**Additional Topics:** Store and Purchases, Equipment and Consumables, User Interface, Missions and Objectives

### gui.shared.utils.requesters.ShopRequester.GoodieData.target

- Type: property
- Evidence Levels: CONFIRMED

**Documentation:**

Alias for field number 1

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.shared.utils.requesters.ShopRequester.GoodieData"
}

**Additional Topics:** Store and Purchases, Equipment and Consumables, User Interface, Missions and Objectives

### gui.shared.utils.requesters.ShopRequester.GoodieData.useby

- Type: property
- Evidence Levels: CONFIRMED

**Documentation:**

Alias for field number 4

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.shared.utils.requesters.ShopRequester.GoodieData"
}

**Additional Topics:** Store and Purchases, Equipment and Consumables, User Interface, Missions and Objectives

### gui.shared.utils.requesters.ShopRequester.GoodieData.variety

- Type: property
- Evidence Levels: CONFIRMED

**Documentation:**

Alias for field number 0

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.shared.utils.requesters.ShopRequester.GoodieData"
}

**Additional Topics:** Store and Purchases, Equipment and Consumables, User Interface, Missions and Objectives

### gui.shared.utils.requesters.ShopRequester.IShopCommonStats

- Type: class
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "attribute_count": 71, 
  "attribute_names": [
    "berthsPrices", 
    "boosters", 
    "camouflageCost", 
    "changeRoleCost", 
    "crystalExchangeRate", 
    "dailyXPFactor", 
    "demountKits", 
    "discounts", 
    "dropSkillsCost", 
    "exchangeRate", 
    "exchangeRateForShellsAndEqs", 
    "freeXPConversion", 
    "freeXPToTManXPRate", 
    "getAchievementReward", 
    "getBattlePassCost", 
    "getBattlePassLevelCost", 
    "getBoosterPrices", 
    "getBoosterPricesTuple", 
    "getCamouflageCost", 
    "getCamouflagesHiddens", 
    "getCamouflagesPriceFactors", 
    "getEmblemCost", 
    "getEmblemsGroupHiddens", 
    "getEmblemsGroupPriceFactors", 
    "getGoodieByID", 
    "getGoodiesByVariety", 
    "getGoodiesData", 
    "getHiddenBoosters", 
    "getHiddens", 
    "getInscriptionCost", 
    "getInscriptionsGroupHiddens", 
    "getInscriptionsGroupPriceFactors", 
    "getItem", 
    "getItemPrice", 
    "getItemsData", 
    "getNotToBuyVehicles", 
    "getOperationPrices", 
    "getPaidModernizedRemovalCost", 
    "getPremiumPacketCost", 
    "getPrices", 
    "getTankmanBerthPrice", 
    "getVehCamouflagePriceFactor", 
    "getVehicleRentPrices", 
    "getVehicleSlotsPrice", 
    "getVehiclesForGold", 
    "getVehiclesSellPriceFactors", 
    "goodies", 
    "isEnabledBuyingGoldEqsForCredits", 
    "isEnabledBuyingGoldShellsForCredits", 
    "mentoringLicenses", 
    "paidDeluxeRemovalCost", 
    "paidRemovalCost", 
    "paidTrophyBasicRemovalCost", 
    "paidTrophyUpgradedRemovalCost", 
    "playerEmblemCost", 
    "playerInscriptionCost", 
    "premiumCost", 
    "recertificationForms", 
    "revision", 
    "sellPriceModif", 
    "sellPriceModifiers", 
    "slotsPrices", 
    "tankman", 
    "tankmanCost", 
    "tankmenRestoreConfig", 
    "vehiclesRestoreConfig", 
    "winXPFactorMode"
  ], 
  "bases": [
    "__builtin__.object"
  ]
}

**Additional Topics:** Equipment and Consumables, User Interface, Missions and Objectives, Store and Purchases

### gui.shared.utils.requesters.ShopRequester.IShopCommonStats.berthsPrices

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.shared.utils.requesters.ShopRequester.IShopCommonStats"
}

**Additional Topics:** Equipment and Consumables, User Interface, Missions and Objectives, Store and Purchases

### gui.shared.utils.requesters.ShopRequester.IShopCommonStats.boosters

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.shared.utils.requesters.ShopRequester.IShopCommonStats"
}

**Additional Topics:** Equipment and Consumables, User Interface, Missions and Objectives, Store and Purchases

### gui.shared.utils.requesters.ShopRequester.IShopCommonStats.camouflageCost

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.shared.utils.requesters.ShopRequester.IShopCommonStats"
}

**Additional Topics:** Vehicle Customization, Detection and Visibility, Equipment and Consumables, User Interface

### gui.shared.utils.requesters.ShopRequester.IShopCommonStats.changeRoleCost

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.shared.utils.requesters.ShopRequester.IShopCommonStats"
}

**Additional Topics:** Equipment and Consumables, User Interface, Missions and Objectives, Store and Purchases

### gui.shared.utils.requesters.ShopRequester.IShopCommonStats.crystalExchangeRate

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.shared.utils.requesters.ShopRequester.IShopCommonStats"
}

**Additional Topics:** Equipment and Consumables, User Interface, Missions and Objectives, Store and Purchases

### gui.shared.utils.requesters.ShopRequester.IShopCommonStats.dailyXPFactor

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.shared.utils.requesters.ShopRequester.IShopCommonStats"
}

**Additional Topics:** Equipment and Consumables, User Interface, Missions and Objectives, Store and Purchases

### gui.shared.utils.requesters.ShopRequester.IShopCommonStats.demountKits

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.shared.utils.requesters.ShopRequester.IShopCommonStats"
}

**Additional Topics:** Equipment and Consumables, User Interface, Missions and Objectives, Store and Purchases

### gui.shared.utils.requesters.ShopRequester.IShopCommonStats.discounts

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.shared.utils.requesters.ShopRequester.IShopCommonStats"
}

**Additional Topics:** Equipment and Consumables, User Interface, Missions and Objectives, Store and Purchases

### gui.shared.utils.requesters.ShopRequester.IShopCommonStats.dropSkillsCost

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.shared.utils.requesters.ShopRequester.IShopCommonStats"
}

**Additional Topics:** Crew and Skills, Equipment and Consumables, User Interface, Missions and Objectives

### gui.shared.utils.requesters.ShopRequester.IShopCommonStats.exchangeRate

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.shared.utils.requesters.ShopRequester.IShopCommonStats"
}

**Additional Topics:** Equipment and Consumables, User Interface, Missions and Objectives, Store and Purchases

### gui.shared.utils.requesters.ShopRequester.IShopCommonStats.exchangeRateForShellsAndEqs

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.shared.utils.requesters.ShopRequester.IShopCommonStats"
}

**Additional Topics:** Ballistics and Shells, Equipment and Consumables, User Interface, Missions and Objectives

### gui.shared.utils.requesters.ShopRequester.IShopCommonStats.freeXPConversion

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.shared.utils.requesters.ShopRequester.IShopCommonStats"
}

**Additional Topics:** Equipment and Consumables, User Interface, Missions and Objectives, Store and Purchases

### gui.shared.utils.requesters.ShopRequester.IShopCommonStats.freeXPToTManXPRate

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.shared.utils.requesters.ShopRequester.IShopCommonStats"
}

**Additional Topics:** Equipment and Consumables, User Interface, Missions and Objectives, Store and Purchases

### gui.shared.utils.requesters.ShopRequester.IShopCommonStats.getAchievementReward

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.shared.utils.requesters.ShopRequester.IShopCommonStats"
}

**Additional Topics:** Progression and Economy, Equipment and Consumables, User Interface, Missions and Objectives

### gui.shared.utils.requesters.ShopRequester.IShopCommonStats.getBattlePassCost

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.shared.utils.requesters.ShopRequester.IShopCommonStats"
}

**Additional Topics:** Battle Logic, Equipment and Consumables, User Interface, Missions and Objectives

### gui.shared.utils.requesters.ShopRequester.IShopCommonStats.getBattlePassLevelCost

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.shared.utils.requesters.ShopRequester.IShopCommonStats"
}

**Additional Topics:** Battle Logic, Equipment and Consumables, User Interface, Missions and Objectives

### gui.shared.utils.requesters.ShopRequester.IShopCommonStats.getBoosterPrices

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.shared.utils.requesters.ShopRequester.IShopCommonStats"
}

**Additional Topics:** Equipment and Consumables, User Interface, Missions and Objectives, Store and Purchases

### gui.shared.utils.requesters.ShopRequester.IShopCommonStats.getBoosterPricesTuple

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, boosterID)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.shared.utils.requesters.ShopRequester.IShopCommonStats"
}

**Additional Topics:** Equipment and Consumables, User Interface, Missions and Objectives, Store and Purchases

### gui.shared.utils.requesters.ShopRequester.IShopCommonStats.getCamouflageCost

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.shared.utils.requesters.ShopRequester.IShopCommonStats"
}

**Additional Topics:** Vehicle Customization, Detection and Visibility, Equipment and Consumables, User Interface

### gui.shared.utils.requesters.ShopRequester.IShopCommonStats.getCamouflagesHiddens

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, nationID)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.shared.utils.requesters.ShopRequester.IShopCommonStats"
}

**Additional Topics:** Vehicle Customization, Detection and Visibility, Equipment and Consumables, User Interface

### gui.shared.utils.requesters.ShopRequester.IShopCommonStats.getCamouflagesPriceFactors

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, nationID)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.shared.utils.requesters.ShopRequester.IShopCommonStats"
}

**Additional Topics:** Vehicle Customization, Detection and Visibility, Equipment and Consumables, User Interface

### gui.shared.utils.requesters.ShopRequester.IShopCommonStats.getEmblemCost

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.shared.utils.requesters.ShopRequester.IShopCommonStats"
}

**Additional Topics:** Equipment and Consumables, User Interface, Missions and Objectives, Store and Purchases

### gui.shared.utils.requesters.ShopRequester.IShopCommonStats.getEmblemsGroupHiddens

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.shared.utils.requesters.ShopRequester.IShopCommonStats"
}

**Additional Topics:** Equipment and Consumables, User Interface, Missions and Objectives, Store and Purchases

### gui.shared.utils.requesters.ShopRequester.IShopCommonStats.getEmblemsGroupPriceFactors

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.shared.utils.requesters.ShopRequester.IShopCommonStats"
}

**Additional Topics:** Equipment and Consumables, User Interface, Missions and Objectives, Store and Purchases

### gui.shared.utils.requesters.ShopRequester.IShopCommonStats.getGoodieByID

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, discountID)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.shared.utils.requesters.ShopRequester.IShopCommonStats"
}

**Additional Topics:** Store and Purchases, Equipment and Consumables, User Interface, Missions and Objectives

### gui.shared.utils.requesters.ShopRequester.IShopCommonStats.getGoodiesByVariety

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, variety)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.shared.utils.requesters.ShopRequester.IShopCommonStats"
}

**Additional Topics:** Store and Purchases, Equipment and Consumables, User Interface, Missions and Objectives

### gui.shared.utils.requesters.ShopRequester.IShopCommonStats.getGoodiesData

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.shared.utils.requesters.ShopRequester.IShopCommonStats"
}

**Additional Topics:** Store and Purchases, Equipment and Consumables, User Interface, Missions and Objectives

### gui.shared.utils.requesters.ShopRequester.IShopCommonStats.getHiddenBoosters

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.shared.utils.requesters.ShopRequester.IShopCommonStats"
}

**Additional Topics:** Equipment and Consumables, User Interface, Missions and Objectives, Store and Purchases

### gui.shared.utils.requesters.ShopRequester.IShopCommonStats.getHiddens

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.shared.utils.requesters.ShopRequester.IShopCommonStats"
}

**Additional Topics:** Equipment and Consumables, User Interface, Missions and Objectives, Store and Purchases

### gui.shared.utils.requesters.ShopRequester.IShopCommonStats.getInscriptionCost

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.shared.utils.requesters.ShopRequester.IShopCommonStats"
}

**Additional Topics:** Vehicle Customization, Equipment and Consumables, User Interface, Missions and Objectives

### gui.shared.utils.requesters.ShopRequester.IShopCommonStats.getInscriptionsGroupHiddens

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, nationID)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.shared.utils.requesters.ShopRequester.IShopCommonStats"
}

**Additional Topics:** Vehicle Customization, Equipment and Consumables, User Interface, Missions and Objectives

### gui.shared.utils.requesters.ShopRequester.IShopCommonStats.getInscriptionsGroupPriceFactors

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, nationID)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.shared.utils.requesters.ShopRequester.IShopCommonStats"
}

**Additional Topics:** Vehicle Customization, Equipment and Consumables, User Interface, Missions and Objectives

### gui.shared.utils.requesters.ShopRequester.IShopCommonStats.getItem

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, intCD)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.shared.utils.requesters.ShopRequester.IShopCommonStats"
}

**Additional Topics:** Equipment and Consumables, User Interface, Missions and Objectives, Store and Purchases

### gui.shared.utils.requesters.ShopRequester.IShopCommonStats.getItemPrice

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, intCD)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.shared.utils.requesters.ShopRequester.IShopCommonStats"
}

**Additional Topics:** Equipment and Consumables, User Interface, Missions and Objectives, Store and Purchases

### gui.shared.utils.requesters.ShopRequester.IShopCommonStats.getItemsData

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.shared.utils.requesters.ShopRequester.IShopCommonStats"
}

**Additional Topics:** Equipment and Consumables, User Interface, Missions and Objectives, Store and Purchases

### gui.shared.utils.requesters.ShopRequester.IShopCommonStats.getNotToBuyVehicles

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.shared.utils.requesters.ShopRequester.IShopCommonStats"
}

**Additional Topics:** Equipment and Consumables, User Interface, Missions and Objectives, Store and Purchases

### gui.shared.utils.requesters.ShopRequester.IShopCommonStats.getOperationPrices

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.shared.utils.requesters.ShopRequester.IShopCommonStats"
}

**Additional Topics:** Missions and Objectives, Equipment and Consumables, User Interface, Store and Purchases

### gui.shared.utils.requesters.ShopRequester.IShopCommonStats.getPaidModernizedRemovalCost

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, level)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.shared.utils.requesters.ShopRequester.IShopCommonStats"
}

**Additional Topics:** Battle Modes and Scenarios, Equipment and Consumables, User Interface, Missions and Objectives

### gui.shared.utils.requesters.ShopRequester.IShopCommonStats.getPremiumPacketCost

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, days)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.shared.utils.requesters.ShopRequester.IShopCommonStats"
}

**Additional Topics:** Store and Purchases, Equipment and Consumables, User Interface, Missions and Objectives

### gui.shared.utils.requesters.ShopRequester.IShopCommonStats.getPrices

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.shared.utils.requesters.ShopRequester.IShopCommonStats"
}

**Additional Topics:** Equipment and Consumables, User Interface, Missions and Objectives, Store and Purchases

### gui.shared.utils.requesters.ShopRequester.IShopCommonStats.getTankmanBerthPrice

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, berthsCount)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.shared.utils.requesters.ShopRequester.IShopCommonStats"
}

**Additional Topics:** Equipment and Consumables, User Interface, Missions and Objectives, Store and Purchases

### gui.shared.utils.requesters.ShopRequester.IShopCommonStats.getVehCamouflagePriceFactor

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, typeCompDescr)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.shared.utils.requesters.ShopRequester.IShopCommonStats"
}

**Additional Topics:** Vehicle Customization, Detection and Visibility, Equipment and Consumables, User Interface

### gui.shared.utils.requesters.ShopRequester.IShopCommonStats.getVehicleRentPrices

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.shared.utils.requesters.ShopRequester.IShopCommonStats"
}

**Additional Topics:** Equipment and Consumables, User Interface, Missions and Objectives, Store and Purchases

### gui.shared.utils.requesters.ShopRequester.IShopCommonStats.getVehicleSlotsPrice

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, currentSlotsCount)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.shared.utils.requesters.ShopRequester.IShopCommonStats"
}

**Additional Topics:** Equipment and Consumables, User Interface, Missions and Objectives, Store and Purchases

### gui.shared.utils.requesters.ShopRequester.IShopCommonStats.getVehiclesForGold

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.shared.utils.requesters.ShopRequester.IShopCommonStats"
}

**Additional Topics:** Equipment and Consumables, User Interface, Missions and Objectives, Store and Purchases

### gui.shared.utils.requesters.ShopRequester.IShopCommonStats.getVehiclesSellPriceFactors

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.shared.utils.requesters.ShopRequester.IShopCommonStats"
}

**Additional Topics:** Equipment and Consumables, User Interface, Missions and Objectives, Store and Purchases

### gui.shared.utils.requesters.ShopRequester.IShopCommonStats.goodies

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.shared.utils.requesters.ShopRequester.IShopCommonStats"
}

**Additional Topics:** Store and Purchases, Equipment and Consumables, User Interface, Missions and Objectives

### gui.shared.utils.requesters.ShopRequester.IShopCommonStats.isEnabledBuyingGoldEqsForCredits

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.shared.utils.requesters.ShopRequester.IShopCommonStats"
}

**Additional Topics:** Equipment and Consumables, User Interface, Missions and Objectives, Progression and Economy

### gui.shared.utils.requesters.ShopRequester.IShopCommonStats.isEnabledBuyingGoldShellsForCredits

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.shared.utils.requesters.ShopRequester.IShopCommonStats"
}

**Additional Topics:** Ballistics and Shells, Equipment and Consumables, User Interface, Missions and Objectives

### gui.shared.utils.requesters.ShopRequester.IShopCommonStats.mentoringLicenses

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.shared.utils.requesters.ShopRequester.IShopCommonStats"
}

**Additional Topics:** Equipment and Consumables, User Interface, Missions and Objectives, Store and Purchases

### gui.shared.utils.requesters.ShopRequester.IShopCommonStats.paidDeluxeRemovalCost

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.shared.utils.requesters.ShopRequester.IShopCommonStats"
}

**Additional Topics:** Equipment and Consumables, User Interface, Missions and Objectives, Store and Purchases

### gui.shared.utils.requesters.ShopRequester.IShopCommonStats.paidRemovalCost

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.shared.utils.requesters.ShopRequester.IShopCommonStats"
}

**Additional Topics:** Equipment and Consumables, User Interface, Missions and Objectives, Store and Purchases

### gui.shared.utils.requesters.ShopRequester.IShopCommonStats.paidTrophyBasicRemovalCost

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.shared.utils.requesters.ShopRequester.IShopCommonStats"
}

**Additional Topics:** Equipment and Consumables, User Interface, Missions and Objectives, Store and Purchases

### gui.shared.utils.requesters.ShopRequester.IShopCommonStats.paidTrophyUpgradedRemovalCost

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.shared.utils.requesters.ShopRequester.IShopCommonStats"
}

**Additional Topics:** Equipment and Consumables, User Interface, Missions and Objectives, Store and Purchases

### gui.shared.utils.requesters.ShopRequester.IShopCommonStats.playerEmblemCost

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.shared.utils.requesters.ShopRequester.IShopCommonStats"
}

**Additional Topics:** Equipment and Consumables, User Interface, Missions and Objectives, Store and Purchases

### gui.shared.utils.requesters.ShopRequester.IShopCommonStats.playerInscriptionCost

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.shared.utils.requesters.ShopRequester.IShopCommonStats"
}

**Additional Topics:** Vehicle Customization, Equipment and Consumables, User Interface, Missions and Objectives

### gui.shared.utils.requesters.ShopRequester.IShopCommonStats.premiumCost

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.shared.utils.requesters.ShopRequester.IShopCommonStats"
}

**Additional Topics:** Store and Purchases, Equipment and Consumables, User Interface, Missions and Objectives

### gui.shared.utils.requesters.ShopRequester.IShopCommonStats.recertificationForms

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.shared.utils.requesters.ShopRequester.IShopCommonStats"
}

**Additional Topics:** Equipment and Consumables, User Interface, Missions and Objectives, Store and Purchases

### gui.shared.utils.requesters.ShopRequester.IShopCommonStats.revision

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.shared.utils.requesters.ShopRequester.IShopCommonStats"
}

**Additional Topics:** Equipment and Consumables, User Interface, Missions and Objectives, Store and Purchases

### gui.shared.utils.requesters.ShopRequester.IShopCommonStats.sellPriceModif

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.shared.utils.requesters.ShopRequester.IShopCommonStats"
}

**Additional Topics:** Equipment and Consumables, User Interface, Missions and Objectives, Store and Purchases

### gui.shared.utils.requesters.ShopRequester.IShopCommonStats.sellPriceModifiers

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, compDescr)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.shared.utils.requesters.ShopRequester.IShopCommonStats"
}

**Additional Topics:** Equipment and Consumables, User Interface, Missions and Objectives, Store and Purchases

### gui.shared.utils.requesters.ShopRequester.IShopCommonStats.slotsPrices

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.shared.utils.requesters.ShopRequester.IShopCommonStats"
}

**Additional Topics:** Equipment and Consumables, User Interface, Missions and Objectives, Store and Purchases

### gui.shared.utils.requesters.ShopRequester.IShopCommonStats.tankman

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.shared.utils.requesters.ShopRequester.IShopCommonStats"
}

**Additional Topics:** Equipment and Consumables, User Interface, Missions and Objectives, Store and Purchases

### gui.shared.utils.requesters.ShopRequester.IShopCommonStats.tankmanCost

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.shared.utils.requesters.ShopRequester.IShopCommonStats"
}

**Additional Topics:** Equipment and Consumables, User Interface, Missions and Objectives, Store and Purchases

### gui.shared.utils.requesters.ShopRequester.IShopCommonStats.tankmenRestoreConfig

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.shared.utils.requesters.ShopRequester.IShopCommonStats"
}

**Additional Topics:** Store and Purchases, Equipment and Consumables, User Interface, Missions and Objectives

### gui.shared.utils.requesters.ShopRequester.IShopCommonStats.vehiclesRestoreConfig

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.shared.utils.requesters.ShopRequester.IShopCommonStats"
}

**Additional Topics:** Store and Purchases, Equipment and Consumables, User Interface, Missions and Objectives

### gui.shared.utils.requesters.ShopRequester.IShopCommonStats.winXPFactorMode

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.shared.utils.requesters.ShopRequester.IShopCommonStats"
}

**Additional Topics:** Battle Modes and Scenarios, Equipment and Consumables, User Interface, Missions and Objectives

### gui.shared.utils.requesters.ShopRequester.IShopRequester

- Type: class
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "attribute_count": 19, 
  "attribute_names": [
    "bestGoody", 
    "customRoleSlotChangeCost", 
    "defaults", 
    "getNotInShopProgressionLvlItems", 
    "getPersonalVehicleDiscountPrice", 
    "getPetCostWithDiscount", 
    "getPremiumCostWithDiscount", 
    "getTankmanCostItemPrices", 
    "getTankmanCostWithGoodyDiscount", 
    "getVehicleDiscountDescriptions", 
    "getVehicleSlotsItemPrice", 
    "isActionOnPremium", 
    "personalPremiumPacketsDiscounts", 
    "personalSlotDiscounts", 
    "personalTankmanDiscounts", 
    "personalVehicleDiscounts"
  ], 
  "bases": [
    "skeletons.gui.shared.utils.requesters.IShopCommonStats", 
    "skeletons.gui.shared.utils.requesters.IRequester"
  ]
}

**Additional Topics:** Equipment and Consumables, User Interface, Missions and Objectives, Store and Purchases

### gui.shared.utils.requesters.ShopRequester.IShopRequester.bestGoody

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, goodies)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.shared.utils.requesters.ShopRequester.IShopRequester"
}

**Additional Topics:** Equipment and Consumables, User Interface, Missions and Objectives, Store and Purchases

### gui.shared.utils.requesters.ShopRequester.IShopRequester.customRoleSlotChangeCost

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.shared.utils.requesters.ShopRequester.IShopRequester"
}

**Additional Topics:** Equipment and Consumables, User Interface, Missions and Objectives, Store and Purchases

### gui.shared.utils.requesters.ShopRequester.IShopRequester.getNotInShopProgressionLvlItems

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.shared.utils.requesters.ShopRequester.IShopRequester"
}

**Additional Topics:** Equipment and Consumables, User Interface, Missions and Objectives, Progression and Economy

### gui.shared.utils.requesters.ShopRequester.IShopRequester.getPersonalVehicleDiscountPrice

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, typeCompDescr)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.shared.utils.requesters.ShopRequester.IShopRequester"
}

**Additional Topics:** Equipment and Consumables, User Interface, Missions and Objectives, Store and Purchases

### gui.shared.utils.requesters.ShopRequester.IShopRequester.getPetCostWithDiscount

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, petPrice)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.shared.utils.requesters.ShopRequester.IShopRequester"
}

**Additional Topics:** Equipment and Consumables, User Interface, Missions and Objectives, Store and Purchases

### gui.shared.utils.requesters.ShopRequester.IShopRequester.getPremiumCostWithDiscount

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.shared.utils.requesters.ShopRequester.IShopRequester"
}

**Additional Topics:** Store and Purchases, Equipment and Consumables, User Interface, Missions and Objectives

### gui.shared.utils.requesters.ShopRequester.IShopRequester.getTankmanCostItemPrices

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, vehLevel)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.shared.utils.requesters.ShopRequester.IShopRequester"
}

**Additional Topics:** Equipment and Consumables, User Interface, Missions and Objectives, Store and Purchases

### gui.shared.utils.requesters.ShopRequester.IShopRequester.getTankmanCostWithGoodyDiscount

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, vehLevel)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.shared.utils.requesters.ShopRequester.IShopRequester"
}

**Additional Topics:** Equipment and Consumables, User Interface, Missions and Objectives, Store and Purchases

### gui.shared.utils.requesters.ShopRequester.IShopRequester.getVehicleDiscountDescriptions

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.shared.utils.requesters.ShopRequester.IShopRequester"
}

**Additional Topics:** Equipment and Consumables, User Interface, Missions and Objectives, Store and Purchases

### gui.shared.utils.requesters.ShopRequester.IShopRequester.getVehicleSlotsItemPrice

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, currentSlotsCount)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.shared.utils.requesters.ShopRequester.IShopRequester"
}

**Additional Topics:** Equipment and Consumables, User Interface, Missions and Objectives, Store and Purchases

### gui.shared.utils.requesters.ShopRequester.IShopRequester.isActionOnPremium

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.shared.utils.requesters.ShopRequester.IShopRequester"
}

**Additional Topics:** Store and Purchases, Equipment and Consumables, User Interface, Missions and Objectives

### gui.shared.utils.requesters.ShopRequester.IShopRequester.personalPremiumPacketsDiscounts

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.shared.utils.requesters.ShopRequester.IShopRequester"
}

**Additional Topics:** Store and Purchases, Equipment and Consumables, User Interface, Missions and Objectives

### gui.shared.utils.requesters.ShopRequester.IShopRequester.personalSlotDiscounts

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.shared.utils.requesters.ShopRequester.IShopRequester"
}

**Additional Topics:** Equipment and Consumables, User Interface, Missions and Objectives, Store and Purchases

### gui.shared.utils.requesters.ShopRequester.IShopRequester.personalTankmanDiscounts

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.shared.utils.requesters.ShopRequester.IShopRequester"
}

**Additional Topics:** Equipment and Consumables, User Interface, Missions and Objectives, Store and Purchases

### gui.shared.utils.requesters.ShopRequester.IShopRequester.personalVehicleDiscounts

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.shared.utils.requesters.ShopRequester.IShopRequester"
}

**Additional Topics:** Equipment and Consumables, User Interface, Missions and Objectives, Store and Purchases

### gui.shared.utils.requesters.ShopRequester.ItemPrice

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

**Additional Topics:** Equipment and Consumables, User Interface, Missions and Objectives, Store and Purchases

### gui.shared.utils.requesters.ShopRequester.ItemPrice.defPrice

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.shared.utils.requesters.ShopRequester.ItemPrice"
}

**Additional Topics:** Equipment and Consumables, User Interface, Missions and Objectives, Store and Purchases

### gui.shared.utils.requesters.ShopRequester.ItemPrice.getActionPrc

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.shared.utils.requesters.ShopRequester.ItemPrice"
}

**Additional Topics:** Equipment and Consumables, User Interface, Missions and Objectives, Store and Purchases

### gui.shared.utils.requesters.ShopRequester.ItemPrice.getActionPrcAsMoney

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.shared.utils.requesters.ShopRequester.ItemPrice"
}

**Additional Topics:** Equipment and Consumables, User Interface, Missions and Objectives, Store and Purchases

### gui.shared.utils.requesters.ShopRequester.ItemPrice.getCurrency

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.shared.utils.requesters.ShopRequester.ItemPrice"
}

**Additional Topics:** Equipment and Consumables, User Interface, Missions and Objectives, Progression and Economy

### gui.shared.utils.requesters.ShopRequester.ItemPrice.isActionPrice

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.shared.utils.requesters.ShopRequester.ItemPrice"
}

**Additional Topics:** Equipment and Consumables, User Interface, Missions and Objectives, Store and Purchases

### gui.shared.utils.requesters.ShopRequester.ItemPrice.isDefined

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.shared.utils.requesters.ShopRequester.ItemPrice"
}

**Additional Topics:** Equipment and Consumables, User Interface, Missions and Objectives, Store and Purchases

### gui.shared.utils.requesters.ShopRequester.ItemPrice.price

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.shared.utils.requesters.ShopRequester.ItemPrice"
}

**Additional Topics:** Equipment and Consumables, User Interface, Missions and Objectives, Store and Purchases

### gui.shared.utils.requesters.ShopRequester.ItemsPrices

- Type: class
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "attribute_count": 26, 
  "attribute_names": [
    "_tuplePrice", 
    "copy", 
    "get", 
    "getCrystalPrice", 
    "getPrice", 
    "getPrices", 
    "getSpecialItemPrices", 
    "hasPriceIn", 
    "intersect", 
    "items", 
    "override", 
    "tryGetPrice", 
    "update"
  ], 
  "bases": [
    "__builtin__.object"
  ]
}

**Additional Topics:** Equipment and Consumables, User Interface, Missions and Objectives, Store and Purchases

### gui.shared.utils.requesters.ShopRequester.ItemsPrices._tuplePrice

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (priceInfo)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.shared.utils.requesters.ShopRequester.ItemsPrices"
}

**Additional Topics:** Equipment and Consumables, User Interface, Missions and Objectives, Store and Purchases

### gui.shared.utils.requesters.ShopRequester.ItemsPrices.copy

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.shared.utils.requesters.ShopRequester.ItemsPrices"
}

**Additional Topics:** Equipment and Consumables, User Interface, Missions and Objectives, Store and Purchases

### gui.shared.utils.requesters.ShopRequester.ItemsPrices.get

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.shared.utils.requesters.ShopRequester.ItemsPrices"
}

**Additional Topics:** Equipment and Consumables, User Interface, Missions and Objectives, Store and Purchases

### gui.shared.utils.requesters.ShopRequester.ItemsPrices.getCrystalPrice

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, descriptor)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.shared.utils.requesters.ShopRequester.ItemsPrices"
}

**Additional Topics:** Equipment and Consumables, User Interface, Missions and Objectives, Store and Purchases

### gui.shared.utils.requesters.ShopRequester.ItemsPrices.getPrice

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, descriptor, currencyCode)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.shared.utils.requesters.ShopRequester.ItemsPrices"
}

**Additional Topics:** Equipment and Consumables, User Interface, Missions and Objectives, Store and Purchases

### gui.shared.utils.requesters.ShopRequester.ItemsPrices.getPrices

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, descriptor)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.shared.utils.requesters.ShopRequester.ItemsPrices"
}

**Additional Topics:** Equipment and Consumables, User Interface, Missions and Objectives, Store and Purchases

### gui.shared.utils.requesters.ShopRequester.ItemsPrices.getSpecialItemPrices

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, currencyCode)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.shared.utils.requesters.ShopRequester.ItemsPrices"
}

**Additional Topics:** Equipment and Consumables, User Interface, Missions and Objectives, Store and Purchases

### gui.shared.utils.requesters.ShopRequester.ItemsPrices.hasPriceIn

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, descriptor, currencyCode)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.shared.utils.requesters.ShopRequester.ItemsPrices"
}

**Additional Topics:** Equipment and Consumables, User Interface, Missions and Objectives, Store and Purchases

### gui.shared.utils.requesters.ShopRequester.ItemsPrices.intersect

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, other)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.shared.utils.requesters.ShopRequester.ItemsPrices"
}

**Additional Topics:** Equipment and Consumables, User Interface, Missions and Objectives, Store and Purchases

### gui.shared.utils.requesters.ShopRequester.ItemsPrices.items

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.shared.utils.requesters.ShopRequester.ItemsPrices"
}

**Additional Topics:** Equipment and Consumables, User Interface, Missions and Objectives, Store and Purchases

### gui.shared.utils.requesters.ShopRequester.ItemsPrices.override

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.shared.utils.requesters.ShopRequester.ItemsPrices"
}

**Additional Topics:** Equipment and Consumables, User Interface, Missions and Objectives, Store and Purchases

### gui.shared.utils.requesters.ShopRequester.ItemsPrices.tryGetPrice

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.shared.utils.requesters.ShopRequester.ItemsPrices"
}

**Additional Topics:** Equipment and Consumables, User Interface, Missions and Objectives, Store and Purchases

### gui.shared.utils.requesters.ShopRequester.ItemsPrices.update

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, other)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.shared.utils.requesters.ShopRequester.ItemsPrices"
}

**Additional Topics:** Equipment and Consumables, User Interface, Missions and Objectives, Store and Purchases

### gui.shared.utils.requesters.ShopRequester.Money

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

**Additional Topics:** Equipment and Consumables, User Interface, Missions and Objectives, Store and Purchases

### gui.shared.utils.requesters.ShopRequester.Money._Money__convert

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, function, other)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.shared.utils.requesters.ShopRequester.Money"
}

**Additional Topics:** Equipment and Consumables, User Interface, Missions and Objectives, Store and Purchases

### gui.shared.utils.requesters.ShopRequester.Money._Money__getCurrenciesIterator

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.shared.utils.requesters.ShopRequester.Money"
}

**Additional Topics:** Equipment and Consumables, User Interface, Missions and Objectives, Store and Purchases

### gui.shared.utils.requesters.ShopRequester.Money._copy

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (cls, **values)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.shared.utils.requesters.ShopRequester.Money"
}

**Additional Topics:** Equipment and Consumables, User Interface, Missions and Objectives, Store and Purchases

### gui.shared.utils.requesters.ShopRequester.Money._setValue

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (cls, values, currency, value)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.shared.utils.requesters.ShopRequester.Money"
}

**Additional Topics:** Equipment and Consumables, User Interface, Missions and Objectives, Store and Purchases

### gui.shared.utils.requesters.ShopRequester.Money.apply

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, formatter)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.shared.utils.requesters.ShopRequester.Money"
}

**Additional Topics:** Equipment and Consumables, User Interface, Missions and Objectives, Store and Purchases

### gui.shared.utils.requesters.ShopRequester.Money.bpcoin

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.shared.utils.requesters.ShopRequester.Money"
}

**Additional Topics:** Equipment and Consumables, User Interface, Missions and Objectives, Store and Purchases

### gui.shared.utils.requesters.ShopRequester.Money.copy

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.shared.utils.requesters.ShopRequester.Money"
}

**Additional Topics:** Equipment and Consumables, User Interface, Missions and Objectives, Store and Purchases

### gui.shared.utils.requesters.ShopRequester.Money.credits

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.shared.utils.requesters.ShopRequester.Money"
}

**Additional Topics:** Equipment and Consumables, User Interface, Missions and Objectives, Progression and Economy

### gui.shared.utils.requesters.ShopRequester.Money.crystal

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.shared.utils.requesters.ShopRequester.Money"
}

**Additional Topics:** Equipment and Consumables, User Interface, Missions and Objectives, Store and Purchases

### gui.shared.utils.requesters.ShopRequester.Money.currencies

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.shared.utils.requesters.ShopRequester.Money"
}

**Additional Topics:** Equipment and Consumables, User Interface, Missions and Objectives, Store and Purchases

### gui.shared.utils.requesters.ShopRequester.Money.equipCoin

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.shared.utils.requesters.ShopRequester.Money"
}

**Additional Topics:** Equipment and Consumables, User Interface, Missions and Objectives, Store and Purchases

### gui.shared.utils.requesters.ShopRequester.Money.eventCoin

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.shared.utils.requesters.ShopRequester.Money"
}

**Additional Topics:** Equipment and Consumables, Events and Handlers, User Interface, Missions and Objectives

### gui.shared.utils.requesters.ShopRequester.Money.exchange

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.shared.utils.requesters.ShopRequester.Money"
}

**Additional Topics:** Equipment and Consumables, User Interface, Missions and Objectives, Store and Purchases

### gui.shared.utils.requesters.ShopRequester.Money.extractMoneyDict

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (cls, data)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.shared.utils.requesters.ShopRequester.Money"
}

**Additional Topics:** Equipment and Consumables, User Interface, Missions and Objectives, Store and Purchases

### gui.shared.utils.requesters.ShopRequester.Money.get

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.shared.utils.requesters.ShopRequester.Money"
}

**Additional Topics:** Equipment and Consumables, User Interface, Missions and Objectives, Store and Purchases

### gui.shared.utils.requesters.ShopRequester.Money.getCurrency

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.shared.utils.requesters.ShopRequester.Money"
}

**Additional Topics:** Equipment and Consumables, User Interface, Missions and Objectives, Progression and Economy

### gui.shared.utils.requesters.ShopRequester.Money.getNegative

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.shared.utils.requesters.ShopRequester.Money"
}

**Additional Topics:** Equipment and Consumables, User Interface, Missions and Objectives, Store and Purchases

### gui.shared.utils.requesters.ShopRequester.Money.getPositive

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.shared.utils.requesters.ShopRequester.Money"
}

**Additional Topics:** Equipment and Consumables, User Interface, Missions and Objectives, Store and Purchases

### gui.shared.utils.requesters.ShopRequester.Money.getSetCurrencies

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.shared.utils.requesters.ShopRequester.Money"
}

**Additional Topics:** Equipment and Consumables, User Interface, Missions and Objectives, Store and Purchases

### gui.shared.utils.requesters.ShopRequester.Money.getShortage

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, price)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.shared.utils.requesters.ShopRequester.Money"
}

**Additional Topics:** Equipment and Consumables, User Interface, Missions and Objectives, Store and Purchases

### gui.shared.utils.requesters.ShopRequester.Money.getSignValue

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, currency)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.shared.utils.requesters.ShopRequester.Money"
}

**Additional Topics:** Equipment and Consumables, User Interface, Missions and Objectives, Store and Purchases

### gui.shared.utils.requesters.ShopRequester.Money.gold

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.shared.utils.requesters.ShopRequester.Money"
}

**Additional Topics:** Equipment and Consumables, User Interface, Missions and Objectives, Store and Purchases

### gui.shared.utils.requesters.ShopRequester.Money.hasMoney

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (cls, data)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.shared.utils.requesters.ShopRequester.Money"
}

**Additional Topics:** Equipment and Consumables, User Interface, Missions and Objectives, Store and Purchases

### gui.shared.utils.requesters.ShopRequester.Money.isCompound

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.shared.utils.requesters.ShopRequester.Money"
}

**Additional Topics:** Equipment and Consumables, User Interface, Missions and Objectives, Store and Purchases

### gui.shared.utils.requesters.ShopRequester.Money.isCurrencyDefined

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, currency)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.shared.utils.requesters.ShopRequester.Money"
}

**Additional Topics:** Equipment and Consumables, User Interface, Missions and Objectives, Progression and Economy

### gui.shared.utils.requesters.ShopRequester.Money.isDefined

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.shared.utils.requesters.ShopRequester.Money"
}

**Additional Topics:** Equipment and Consumables, User Interface, Missions and Objectives, Store and Purchases

### gui.shared.utils.requesters.ShopRequester.Money.isSet

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, currency)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.shared.utils.requesters.ShopRequester.Money"
}

**Additional Topics:** Equipment and Consumables, User Interface, Missions and Objectives, Store and Purchases

### gui.shared.utils.requesters.ShopRequester.Money.items

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.shared.utils.requesters.ShopRequester.Money"
}

**Additional Topics:** Equipment and Consumables, User Interface, Missions and Objectives, Store and Purchases

### gui.shared.utils.requesters.ShopRequester.Money.iterallitems

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.shared.utils.requesters.ShopRequester.Money"
}

**Additional Topics:** Equipment and Consumables, User Interface, Missions and Objectives, Store and Purchases

### gui.shared.utils.requesters.ShopRequester.Money.iteritems

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.shared.utils.requesters.ShopRequester.Money"
}

**Additional Topics:** Equipment and Consumables, User Interface, Missions and Objectives, Store and Purchases

### gui.shared.utils.requesters.ShopRequester.Money.makeFrom

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (cls, currency, value)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.shared.utils.requesters.ShopRequester.Money"
}

**Additional Topics:** Equipment and Consumables, User Interface, Missions and Objectives, Store and Purchases

### gui.shared.utils.requesters.ShopRequester.Money.makeFromMoneyTuple

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (cls, moneyTuple)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.shared.utils.requesters.ShopRequester.Money"
}

**Additional Topics:** Equipment and Consumables, User Interface, Missions and Objectives, Store and Purchases

### gui.shared.utils.requesters.ShopRequester.Money.makeMoney

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (cls, data)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.shared.utils.requesters.ShopRequester.Money"
}

**Additional Topics:** Equipment and Consumables, User Interface, Missions and Objectives, Store and Purchases

### gui.shared.utils.requesters.ShopRequester.Money.replace

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, currency, value)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.shared.utils.requesters.ShopRequester.Money"
}

**Additional Topics:** Equipment and Consumables, User Interface, Missions and Objectives, Store and Purchases

### gui.shared.utils.requesters.ShopRequester.Money.replaceAll

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, values)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.shared.utils.requesters.ShopRequester.Money"
}

**Additional Topics:** Equipment and Consumables, User Interface, Missions and Objectives, Store and Purchases

### gui.shared.utils.requesters.ShopRequester.Money.toAbs

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.shared.utils.requesters.ShopRequester.Money"
}

**Additional Topics:** Equipment and Consumables, User Interface, Missions and Objectives, Store and Purchases

### gui.shared.utils.requesters.ShopRequester.Money.toDict

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.shared.utils.requesters.ShopRequester.Money"
}

**Additional Topics:** Equipment and Consumables, User Interface, Missions and Objectives, Store and Purchases

### gui.shared.utils.requesters.ShopRequester.Money.toDictsList

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.shared.utils.requesters.ShopRequester.Money"
}

**Additional Topics:** Equipment and Consumables, User Interface, Missions and Objectives, Store and Purchases

### gui.shared.utils.requesters.ShopRequester.Money.toMoneyTuple

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.shared.utils.requesters.ShopRequester.Money"
}

**Additional Topics:** Equipment and Consumables, User Interface, Missions and Objectives, Store and Purchases

### gui.shared.utils.requesters.ShopRequester.Money.toNonNegative

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.shared.utils.requesters.ShopRequester.Money"
}

**Additional Topics:** Equipment and Consumables, User Interface, Missions and Objectives, Store and Purchases

### gui.shared.utils.requesters.ShopRequester.Money.toSignDict

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.shared.utils.requesters.ShopRequester.Money"
}

**Additional Topics:** Equipment and Consumables, User Interface, Missions and Objectives, Store and Purchases

### gui.shared.utils.requesters.ShopRequester.ShopCommonStats

- Type: class
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "attribute_count": 74, 
  "attribute_names": [
    "_ShopCommonStats__getRestoreConfig", 
    "_getModernizedKey", 
    "berthsPrices", 
    "boosters", 
    "camouflageCost", 
    "changeRoleCost", 
    "clanCreationCost", 
    "crystalExchangeRate", 
    "dailyXPFactor", 
    "demountKits", 
    "discounts", 
    "dropSkillsCost", 
    "exchangeRate", 
    "exchangeRateForShellsAndEqs", 
    "freeXPConversion", 
    "freeXPToTManXPRate", 
    "getAchievementReward", 
    "getBattlePassCost", 
    "getBattlePassLevelCost", 
    "getBoosterPrices", 
    "getBoosterPricesTuple", 
    "getCamouflageCost", 
    "getCamouflagesHiddens", 
    "getCamouflagesPriceFactors", 
    "getEmblemCost", 
    "getEmblemsGroupHiddens", 
    "getEmblemsGroupPriceFactors", 
    "getGoodieByID", 
    "getGoodiesByVariety", 
    "getGoodiesData", 
    "getHiddenBoosters", 
    "getHiddens", 
    "getInscriptionCost", 
    "getInscriptionsGroupHiddens", 
    "getInscriptionsGroupPriceFactors", 
    "getItem", 
    "getItemPrice", 
    "getItemsData", 
    "getNotInShopProgressionLvlItems", 
    "getNotToBuyVehicles", 
    "getOperationPrices", 
    "getPaidModernizedRemovalCost", 
    "getPremiumPacketCost", 
    "getPrices", 
    "getTankmanBerthPrice", 
    "getValue", 
    "getVehCamouflagePriceFactor", 
    "getVehicleRentPrices", 
    "getVehicleSlotsPrice", 
    "getVehiclesForGold", 
    "getVehiclesSellPriceFactors", 
    "goodies", 
    "isEnabledBuyingGoldEqsForCredits", 
    "isEnabledBuyingGoldShellsForCredits", 
    "mentoringLicenses", 
    "paidDeluxeRemovalCost", 
    "paidRemovalCost", 
    "paidTrophyBasicRemovalCost", 
    "paidTrophyUpgradedRemovalCost", 
    "playerEmblemCost", 
    "playerInscriptionCost", 
    "premiumCost", 
    "recertificationForms", 
    "revision", 
    "sellPriceModif", 
    "sellPriceModifiers", 
    "slotsPrices", 
    "tankman", 
    "tankmanCost", 
    "tankmenRestoreConfig", 
    "vehiclesRestoreConfig", 
    "winXPFactorMode"
  ], 
  "bases": [
    "skeletons.gui.shared.utils.requesters.IShopCommonStats"
  ]
}

**Additional Topics:** Equipment and Consumables, User Interface, Missions and Objectives, Store and Purchases

### gui.shared.utils.requesters.ShopRequester.ShopCommonStats._ShopCommonStats__getRestoreConfig

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.shared.utils.requesters.ShopRequester.ShopCommonStats"
}

**Additional Topics:** Store and Purchases, Equipment and Consumables, User Interface, Missions and Objectives

### gui.shared.utils.requesters.ShopRequester.ShopCommonStats._getModernizedKey

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, level)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.shared.utils.requesters.ShopRequester.ShopCommonStats"
}

**Additional Topics:** Battle Modes and Scenarios, Equipment and Consumables, User Interface, Missions and Objectives

### gui.shared.utils.requesters.ShopRequester.ShopCommonStats.berthsPrices

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.shared.utils.requesters.ShopRequester.ShopCommonStats"
}

**Additional Topics:** Equipment and Consumables, User Interface, Missions and Objectives, Store and Purchases

### gui.shared.utils.requesters.ShopRequester.ShopCommonStats.boosters

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.shared.utils.requesters.ShopRequester.ShopCommonStats"
}

**Additional Topics:** Equipment and Consumables, User Interface, Missions and Objectives, Store and Purchases

### gui.shared.utils.requesters.ShopRequester.ShopCommonStats.camouflageCost

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.shared.utils.requesters.ShopRequester.ShopCommonStats"
}

**Additional Topics:** Vehicle Customization, Detection and Visibility, Equipment and Consumables, User Interface

### gui.shared.utils.requesters.ShopRequester.ShopCommonStats.changeRoleCost

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.shared.utils.requesters.ShopRequester.ShopCommonStats"
}

**Additional Topics:** Equipment and Consumables, User Interface, Missions and Objectives, Store and Purchases

### gui.shared.utils.requesters.ShopRequester.ShopCommonStats.clanCreationCost

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.shared.utils.requesters.ShopRequester.ShopCommonStats"
}

**Additional Topics:** Clans and Team Play, Equipment and Consumables, User Interface, Missions and Objectives

### gui.shared.utils.requesters.ShopRequester.ShopCommonStats.crystalExchangeRate

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.shared.utils.requesters.ShopRequester.ShopCommonStats"
}

**Additional Topics:** Equipment and Consumables, User Interface, Missions and Objectives, Store and Purchases

### gui.shared.utils.requesters.ShopRequester.ShopCommonStats.dailyXPFactor

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.shared.utils.requesters.ShopRequester.ShopCommonStats"
}

**Additional Topics:** Equipment and Consumables, User Interface, Missions and Objectives, Store and Purchases

### gui.shared.utils.requesters.ShopRequester.ShopCommonStats.demountKits

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.shared.utils.requesters.ShopRequester.ShopCommonStats"
}

**Additional Topics:** Equipment and Consumables, User Interface, Missions and Objectives, Store and Purchases

### gui.shared.utils.requesters.ShopRequester.ShopCommonStats.discounts

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.shared.utils.requesters.ShopRequester.ShopCommonStats"
}

**Additional Topics:** Equipment and Consumables, User Interface, Missions and Objectives, Store and Purchases

### gui.shared.utils.requesters.ShopRequester.ShopCommonStats.dropSkillsCost

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.shared.utils.requesters.ShopRequester.ShopCommonStats"
}

**Additional Topics:** Crew and Skills, Equipment and Consumables, User Interface, Missions and Objectives

### gui.shared.utils.requesters.ShopRequester.ShopCommonStats.exchangeRate

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.shared.utils.requesters.ShopRequester.ShopCommonStats"
}

**Additional Topics:** Equipment and Consumables, User Interface, Missions and Objectives, Store and Purchases

### gui.shared.utils.requesters.ShopRequester.ShopCommonStats.exchangeRateForShellsAndEqs

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.shared.utils.requesters.ShopRequester.ShopCommonStats"
}

**Additional Topics:** Ballistics and Shells, Equipment and Consumables, User Interface, Missions and Objectives

### gui.shared.utils.requesters.ShopRequester.ShopCommonStats.freeXPConversion

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.shared.utils.requesters.ShopRequester.ShopCommonStats"
}

**Additional Topics:** Equipment and Consumables, User Interface, Missions and Objectives, Store and Purchases

### gui.shared.utils.requesters.ShopRequester.ShopCommonStats.freeXPToTManXPRate

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.shared.utils.requesters.ShopRequester.ShopCommonStats"
}

**Additional Topics:** Equipment and Consumables, User Interface, Missions and Objectives, Store and Purchases

### gui.shared.utils.requesters.ShopRequester.ShopCommonStats.getAchievementReward

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.shared.utils.requesters.ShopRequester.ShopCommonStats"
}

**Additional Topics:** Progression and Economy, Equipment and Consumables, User Interface, Missions and Objectives

### gui.shared.utils.requesters.ShopRequester.ShopCommonStats.getBattlePassCost

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.shared.utils.requesters.ShopRequester.ShopCommonStats"
}

**Additional Topics:** Battle Logic, Equipment and Consumables, User Interface, Missions and Objectives

### gui.shared.utils.requesters.ShopRequester.ShopCommonStats.getBattlePassLevelCost

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.shared.utils.requesters.ShopRequester.ShopCommonStats"
}

**Additional Topics:** Battle Logic, Equipment and Consumables, User Interface, Missions and Objectives

### gui.shared.utils.requesters.ShopRequester.ShopCommonStats.getBoosterPrices

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.shared.utils.requesters.ShopRequester.ShopCommonStats"
}

**Additional Topics:** Equipment and Consumables, User Interface, Missions and Objectives, Store and Purchases

### gui.shared.utils.requesters.ShopRequester.ShopCommonStats.getBoosterPricesTuple

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, boosterID)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.shared.utils.requesters.ShopRequester.ShopCommonStats"
}

**Additional Topics:** Equipment and Consumables, User Interface, Missions and Objectives, Store and Purchases

### gui.shared.utils.requesters.ShopRequester.ShopCommonStats.getCamouflageCost

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.shared.utils.requesters.ShopRequester.ShopCommonStats"
}

**Additional Topics:** Vehicle Customization, Detection and Visibility, Equipment and Consumables, User Interface

### gui.shared.utils.requesters.ShopRequester.ShopCommonStats.getCamouflagesHiddens

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, nationID)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.shared.utils.requesters.ShopRequester.ShopCommonStats"
}

**Additional Topics:** Vehicle Customization, Detection and Visibility, Equipment and Consumables, User Interface

### gui.shared.utils.requesters.ShopRequester.ShopCommonStats.getCamouflagesPriceFactors

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, nationID)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.shared.utils.requesters.ShopRequester.ShopCommonStats"
}

**Additional Topics:** Vehicle Customization, Detection and Visibility, Equipment and Consumables, User Interface

### gui.shared.utils.requesters.ShopRequester.ShopCommonStats.getEmblemCost

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.shared.utils.requesters.ShopRequester.ShopCommonStats"
}

**Additional Topics:** Equipment and Consumables, User Interface, Missions and Objectives, Store and Purchases

### gui.shared.utils.requesters.ShopRequester.ShopCommonStats.getEmblemsGroupHiddens

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.shared.utils.requesters.ShopRequester.ShopCommonStats"
}

**Additional Topics:** Equipment and Consumables, User Interface, Missions and Objectives, Store and Purchases

### gui.shared.utils.requesters.ShopRequester.ShopCommonStats.getEmblemsGroupPriceFactors

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.shared.utils.requesters.ShopRequester.ShopCommonStats"
}

**Additional Topics:** Equipment and Consumables, User Interface, Missions and Objectives, Store and Purchases

### gui.shared.utils.requesters.ShopRequester.ShopCommonStats.getGoodieByID

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, discountID)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.shared.utils.requesters.ShopRequester.ShopCommonStats"
}

**Additional Topics:** Store and Purchases, Equipment and Consumables, User Interface, Missions and Objectives

### gui.shared.utils.requesters.ShopRequester.ShopCommonStats.getGoodiesByVariety

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, variety)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.shared.utils.requesters.ShopRequester.ShopCommonStats"
}

**Additional Topics:** Store and Purchases, Equipment and Consumables, User Interface, Missions and Objectives

### gui.shared.utils.requesters.ShopRequester.ShopCommonStats.getGoodiesData

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.shared.utils.requesters.ShopRequester.ShopCommonStats"
}

**Additional Topics:** Store and Purchases, Equipment and Consumables, User Interface, Missions and Objectives

### gui.shared.utils.requesters.ShopRequester.ShopCommonStats.getHiddenBoosters

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.shared.utils.requesters.ShopRequester.ShopCommonStats"
}

**Additional Topics:** Equipment and Consumables, User Interface, Missions and Objectives, Store and Purchases

### gui.shared.utils.requesters.ShopRequester.ShopCommonStats.getHiddens

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.shared.utils.requesters.ShopRequester.ShopCommonStats"
}

**Additional Topics:** Equipment and Consumables, User Interface, Missions and Objectives, Store and Purchases

### gui.shared.utils.requesters.ShopRequester.ShopCommonStats.getInscriptionCost

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.shared.utils.requesters.ShopRequester.ShopCommonStats"
}

**Additional Topics:** Vehicle Customization, Equipment and Consumables, User Interface, Missions and Objectives

### gui.shared.utils.requesters.ShopRequester.ShopCommonStats.getInscriptionsGroupHiddens

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, nationID)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.shared.utils.requesters.ShopRequester.ShopCommonStats"
}

**Additional Topics:** Vehicle Customization, Equipment and Consumables, User Interface, Missions and Objectives

### gui.shared.utils.requesters.ShopRequester.ShopCommonStats.getInscriptionsGroupPriceFactors

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, nationID)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.shared.utils.requesters.ShopRequester.ShopCommonStats"
}

**Additional Topics:** Vehicle Customization, Equipment and Consumables, User Interface, Missions and Objectives

### gui.shared.utils.requesters.ShopRequester.ShopCommonStats.getItem

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, intCD)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.shared.utils.requesters.ShopRequester.ShopCommonStats"
}

**Additional Topics:** Equipment and Consumables, User Interface, Missions and Objectives, Store and Purchases

### gui.shared.utils.requesters.ShopRequester.ShopCommonStats.getItemPrice

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, intCD)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.shared.utils.requesters.ShopRequester.ShopCommonStats"
}

**Additional Topics:** Equipment and Consumables, User Interface, Missions and Objectives, Store and Purchases

### gui.shared.utils.requesters.ShopRequester.ShopCommonStats.getItemsData

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.shared.utils.requesters.ShopRequester.ShopCommonStats"
}

**Additional Topics:** Equipment and Consumables, User Interface, Missions and Objectives, Store and Purchases

### gui.shared.utils.requesters.ShopRequester.ShopCommonStats.getNotInShopProgressionLvlItems

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.shared.utils.requesters.ShopRequester.ShopCommonStats"
}

**Additional Topics:** Equipment and Consumables, User Interface, Missions and Objectives, Progression and Economy

### gui.shared.utils.requesters.ShopRequester.ShopCommonStats.getNotToBuyVehicles

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.shared.utils.requesters.ShopRequester.ShopCommonStats"
}

**Additional Topics:** Equipment and Consumables, User Interface, Missions and Objectives, Store and Purchases

### gui.shared.utils.requesters.ShopRequester.ShopCommonStats.getOperationPrices

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.shared.utils.requesters.ShopRequester.ShopCommonStats"
}

**Additional Topics:** Missions and Objectives, Equipment and Consumables, User Interface, Store and Purchases

### gui.shared.utils.requesters.ShopRequester.ShopCommonStats.getPaidModernizedRemovalCost

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, level)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.shared.utils.requesters.ShopRequester.ShopCommonStats"
}

**Additional Topics:** Battle Modes and Scenarios, Equipment and Consumables, User Interface, Missions and Objectives

### gui.shared.utils.requesters.ShopRequester.ShopCommonStats.getPremiumPacketCost

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, days)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.shared.utils.requesters.ShopRequester.ShopCommonStats"
}

**Additional Topics:** Store and Purchases, Equipment and Consumables, User Interface, Missions and Objectives

### gui.shared.utils.requesters.ShopRequester.ShopCommonStats.getPrices

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.shared.utils.requesters.ShopRequester.ShopCommonStats"
}

**Additional Topics:** Equipment and Consumables, User Interface, Missions and Objectives, Store and Purchases

### gui.shared.utils.requesters.ShopRequester.ShopCommonStats.getTankmanBerthPrice

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, berthsCount)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.shared.utils.requesters.ShopRequester.ShopCommonStats"
}

**Additional Topics:** Equipment and Consumables, User Interface, Missions and Objectives, Store and Purchases

### gui.shared.utils.requesters.ShopRequester.ShopCommonStats.getValue

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.shared.utils.requesters.ShopRequester.ShopCommonStats"
}

**Additional Topics:** Equipment and Consumables, User Interface, Missions and Objectives, Store and Purchases

### gui.shared.utils.requesters.ShopRequester.ShopCommonStats.getVehCamouflagePriceFactor

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, typeCompDescr)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.shared.utils.requesters.ShopRequester.ShopCommonStats"
}

**Additional Topics:** Vehicle Customization, Detection and Visibility, Equipment and Consumables, User Interface

### gui.shared.utils.requesters.ShopRequester.ShopCommonStats.getVehicleRentPrices

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.shared.utils.requesters.ShopRequester.ShopCommonStats"
}

**Additional Topics:** Equipment and Consumables, User Interface, Missions and Objectives, Store and Purchases

### gui.shared.utils.requesters.ShopRequester.ShopCommonStats.getVehicleSlotsPrice

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, currentSlotsCount)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.shared.utils.requesters.ShopRequester.ShopCommonStats"
}

**Additional Topics:** Equipment and Consumables, User Interface, Missions and Objectives, Store and Purchases

### gui.shared.utils.requesters.ShopRequester.ShopCommonStats.getVehiclesForGold

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.shared.utils.requesters.ShopRequester.ShopCommonStats"
}

**Additional Topics:** Equipment and Consumables, User Interface, Missions and Objectives, Store and Purchases

### gui.shared.utils.requesters.ShopRequester.ShopCommonStats.getVehiclesSellPriceFactors

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.shared.utils.requesters.ShopRequester.ShopCommonStats"
}

**Additional Topics:** Equipment and Consumables, User Interface, Missions and Objectives, Store and Purchases

### gui.shared.utils.requesters.ShopRequester.ShopCommonStats.goodies

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.shared.utils.requesters.ShopRequester.ShopCommonStats"
}

**Additional Topics:** Store and Purchases, Equipment and Consumables, User Interface, Missions and Objectives

### gui.shared.utils.requesters.ShopRequester.ShopCommonStats.isEnabledBuyingGoldEqsForCredits

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.shared.utils.requesters.ShopRequester.ShopCommonStats"
}

**Additional Topics:** Equipment and Consumables, User Interface, Missions and Objectives, Progression and Economy

### gui.shared.utils.requesters.ShopRequester.ShopCommonStats.isEnabledBuyingGoldShellsForCredits

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.shared.utils.requesters.ShopRequester.ShopCommonStats"
}

**Additional Topics:** Ballistics and Shells, Equipment and Consumables, User Interface, Missions and Objectives

### gui.shared.utils.requesters.ShopRequester.ShopCommonStats.mentoringLicenses

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.shared.utils.requesters.ShopRequester.ShopCommonStats"
}

**Additional Topics:** Equipment and Consumables, User Interface, Missions and Objectives, Store and Purchases

### gui.shared.utils.requesters.ShopRequester.ShopCommonStats.paidDeluxeRemovalCost

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.shared.utils.requesters.ShopRequester.ShopCommonStats"
}

**Additional Topics:** Equipment and Consumables, User Interface, Missions and Objectives, Store and Purchases

### gui.shared.utils.requesters.ShopRequester.ShopCommonStats.paidRemovalCost

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.shared.utils.requesters.ShopRequester.ShopCommonStats"
}

**Additional Topics:** Equipment and Consumables, User Interface, Missions and Objectives, Store and Purchases

### gui.shared.utils.requesters.ShopRequester.ShopCommonStats.paidTrophyBasicRemovalCost

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.shared.utils.requesters.ShopRequester.ShopCommonStats"
}

**Additional Topics:** Equipment and Consumables, User Interface, Missions and Objectives, Store and Purchases

### gui.shared.utils.requesters.ShopRequester.ShopCommonStats.paidTrophyUpgradedRemovalCost

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.shared.utils.requesters.ShopRequester.ShopCommonStats"
}

**Additional Topics:** Equipment and Consumables, User Interface, Missions and Objectives, Store and Purchases

### gui.shared.utils.requesters.ShopRequester.ShopCommonStats.playerEmblemCost

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.shared.utils.requesters.ShopRequester.ShopCommonStats"
}

**Additional Topics:** Equipment and Consumables, User Interface, Missions and Objectives, Store and Purchases

### gui.shared.utils.requesters.ShopRequester.ShopCommonStats.playerInscriptionCost

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.shared.utils.requesters.ShopRequester.ShopCommonStats"
}

**Additional Topics:** Vehicle Customization, Equipment and Consumables, User Interface, Missions and Objectives

### gui.shared.utils.requesters.ShopRequester.ShopCommonStats.premiumCost

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.shared.utils.requesters.ShopRequester.ShopCommonStats"
}

**Additional Topics:** Store and Purchases, Equipment and Consumables, User Interface, Missions and Objectives

### gui.shared.utils.requesters.ShopRequester.ShopCommonStats.recertificationForms

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.shared.utils.requesters.ShopRequester.ShopCommonStats"
}

**Additional Topics:** Equipment and Consumables, User Interface, Missions and Objectives, Store and Purchases

### gui.shared.utils.requesters.ShopRequester.ShopCommonStats.revision

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.shared.utils.requesters.ShopRequester.ShopCommonStats"
}

**Additional Topics:** Equipment and Consumables, User Interface, Missions and Objectives, Store and Purchases

### gui.shared.utils.requesters.ShopRequester.ShopCommonStats.sellPriceModif

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.shared.utils.requesters.ShopRequester.ShopCommonStats"
}

**Additional Topics:** Equipment and Consumables, User Interface, Missions and Objectives, Store and Purchases

### gui.shared.utils.requesters.ShopRequester.ShopCommonStats.sellPriceModifiers

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, compDescr)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.shared.utils.requesters.ShopRequester.ShopCommonStats"
}

**Additional Topics:** Equipment and Consumables, User Interface, Missions and Objectives, Store and Purchases

### gui.shared.utils.requesters.ShopRequester.ShopCommonStats.slotsPrices

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.shared.utils.requesters.ShopRequester.ShopCommonStats"
}

**Additional Topics:** Equipment and Consumables, User Interface, Missions and Objectives, Store and Purchases

### gui.shared.utils.requesters.ShopRequester.ShopCommonStats.tankman

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.shared.utils.requesters.ShopRequester.ShopCommonStats"
}

**Additional Topics:** Equipment and Consumables, User Interface, Missions and Objectives, Store and Purchases

### gui.shared.utils.requesters.ShopRequester.ShopCommonStats.tankmanCost

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.shared.utils.requesters.ShopRequester.ShopCommonStats"
}

**Additional Topics:** Equipment and Consumables, User Interface, Missions and Objectives, Store and Purchases

### gui.shared.utils.requesters.ShopRequester.ShopCommonStats.tankmenRestoreConfig

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.shared.utils.requesters.ShopRequester.ShopCommonStats"
}

**Additional Topics:** Store and Purchases, Equipment and Consumables, User Interface, Missions and Objectives

### gui.shared.utils.requesters.ShopRequester.ShopCommonStats.vehiclesRestoreConfig

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.shared.utils.requesters.ShopRequester.ShopCommonStats"
}

**Additional Topics:** Store and Purchases, Equipment and Consumables, User Interface, Missions and Objectives

### gui.shared.utils.requesters.ShopRequester.ShopCommonStats.winXPFactorMode

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.shared.utils.requesters.ShopRequester.ShopCommonStats"
}

**Additional Topics:** Battle Modes and Scenarios, Equipment and Consumables, User Interface, Missions and Objectives

### gui.shared.utils.requesters.ShopRequester.ShopRequester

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

**Additional Topics:** Equipment and Consumables, User Interface, Missions and Objectives, Store and Purchases

### gui.shared.utils.requesters.ShopRequester.ShopRequester._ShopRequester__applyGoodyToStudyCost

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, prices, goody)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.shared.utils.requesters.ShopRequester.ShopRequester"
}

**Additional Topics:** Equipment and Consumables, User Interface, Missions and Objectives, Store and Purchases

### gui.shared.utils.requesters.ShopRequester.ShopRequester._ShopRequester__getDiscountsDescriptionsByTarget

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, targetType)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.shared.utils.requesters.ShopRequester.ShopRequester"
}

**Additional Topics:** Equipment and Consumables, User Interface, Missions and Objectives, Store and Purchases

### gui.shared.utils.requesters.ShopRequester.ShopRequester._ShopRequester__getPriceWithDiscount

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (price, resourceData)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.shared.utils.requesters.ShopRequester.ShopRequester"
}

**Additional Topics:** Equipment and Consumables, User Interface, Missions and Objectives, Store and Purchases

### gui.shared.utils.requesters.ShopRequester.ShopRequester._ShopRequester__personalDiscountsByTarget

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, targetType)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.shared.utils.requesters.ShopRequester.ShopRequester"
}

**Additional Topics:** Equipment and Consumables, User Interface, Missions and Objectives, Store and Purchases

### gui.shared.utils.requesters.ShopRequester.ShopRequester._preprocessValidData

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, data)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.shared.utils.requesters.ShopRequester.ShopRequester"
}

**Additional Topics:** Equipment and Consumables, User Interface, Missions and Objectives, Platform and System Integration

### gui.shared.utils.requesters.ShopRequester.ShopRequester._requestCache

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.shared.utils.requesters.ShopRequester.ShopRequester"
}

**Additional Topics:** Equipment and Consumables, User Interface, Missions and Objectives, Store and Purchases

### gui.shared.utils.requesters.ShopRequester.ShopRequester._response

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.shared.utils.requesters.ShopRequester.ShopRequester"
}

**Additional Topics:** Equipment and Consumables, User Interface, Missions and Objectives, Store and Purchases

### gui.shared.utils.requesters.ShopRequester.ShopRequester.bestGoody

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, goodies)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.shared.utils.requesters.ShopRequester.ShopRequester"
}

**Additional Topics:** Equipment and Consumables, User Interface, Missions and Objectives, Store and Purchases

### gui.shared.utils.requesters.ShopRequester.ShopRequester.clear

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.shared.utils.requesters.ShopRequester.ShopRequester"
}

**Additional Topics:** Equipment and Consumables, User Interface, Missions and Objectives, Store and Purchases

### gui.shared.utils.requesters.ShopRequester.ShopRequester.customRoleSlotChangeCost

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.shared.utils.requesters.ShopRequester.ShopRequester"
}

**Additional Topics:** Equipment and Consumables, User Interface, Missions and Objectives, Store and Purchases

### gui.shared.utils.requesters.ShopRequester.ShopRequester.getPersonalVehicleDiscountPrice

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, typeCompDescr)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.shared.utils.requesters.ShopRequester.ShopRequester"
}

**Additional Topics:** Equipment and Consumables, User Interface, Missions and Objectives, Store and Purchases

### gui.shared.utils.requesters.ShopRequester.ShopRequester.getPetCostWithDiscount

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, petPrice)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.shared.utils.requesters.ShopRequester.ShopRequester"
}

**Additional Topics:** Equipment and Consumables, User Interface, Missions and Objectives, Store and Purchases

### gui.shared.utils.requesters.ShopRequester.ShopRequester.getPremiumCostWithDiscount

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.shared.utils.requesters.ShopRequester.ShopRequester"
}

**Additional Topics:** Store and Purchases, Equipment and Consumables, User Interface, Missions and Objectives

### gui.shared.utils.requesters.ShopRequester.ShopRequester.getTankmanCostItemPrices

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, vehLevel)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.shared.utils.requesters.ShopRequester.ShopRequester"
}

**Additional Topics:** Equipment and Consumables, User Interface, Missions and Objectives, Store and Purchases

### gui.shared.utils.requesters.ShopRequester.ShopRequester.getTankmanCostWithGoodyDiscount

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, vehLevel)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.shared.utils.requesters.ShopRequester.ShopRequester"
}

**Additional Topics:** Equipment and Consumables, User Interface, Missions and Objectives, Store and Purchases

### gui.shared.utils.requesters.ShopRequester.ShopRequester.getValue

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.shared.utils.requesters.ShopRequester.ShopRequester"
}

**Additional Topics:** Equipment and Consumables, User Interface, Missions and Objectives, Store and Purchases

### gui.shared.utils.requesters.ShopRequester.ShopRequester.getVehicleDiscountDescriptions

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.shared.utils.requesters.ShopRequester.ShopRequester"
}

**Additional Topics:** Equipment and Consumables, User Interface, Missions and Objectives, Store and Purchases

### gui.shared.utils.requesters.ShopRequester.ShopRequester.getVehicleSlotsItemPrice

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, currentSlotsCount)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.shared.utils.requesters.ShopRequester.ShopRequester"
}

**Additional Topics:** Equipment and Consumables, User Interface, Missions and Objectives, Store and Purchases

### gui.shared.utils.requesters.ShopRequester.ShopRequester.getVehicleSlotsPrice

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, currentSlotsCount)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.shared.utils.requesters.ShopRequester.ShopRequester"
}

**Additional Topics:** Equipment and Consumables, User Interface, Missions and Objectives, Store and Purchases

### gui.shared.utils.requesters.ShopRequester.ShopRequester.isActionOnPremium

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.shared.utils.requesters.ShopRequester.ShopRequester"
}

**Additional Topics:** Store and Purchases, Equipment and Consumables, User Interface, Missions and Objectives

### gui.shared.utils.requesters.ShopRequester.ShopRequester.personalPetDiscounts

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.shared.utils.requesters.ShopRequester.ShopRequester"
}

**Additional Topics:** Equipment and Consumables, User Interface, Missions and Objectives, Store and Purchases

### gui.shared.utils.requesters.ShopRequester.ShopRequester.personalPremiumPacketsDiscounts

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.shared.utils.requesters.ShopRequester.ShopRequester"
}

**Additional Topics:** Store and Purchases, Equipment and Consumables, User Interface, Missions and Objectives

### gui.shared.utils.requesters.ShopRequester.ShopRequester.personalSlotDiscounts

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.shared.utils.requesters.ShopRequester.ShopRequester"
}

**Additional Topics:** Equipment and Consumables, User Interface, Missions and Objectives, Store and Purchases

### gui.shared.utils.requesters.ShopRequester.ShopRequester.personalTankmanDiscounts

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.shared.utils.requesters.ShopRequester.ShopRequester"
}

**Additional Topics:** Equipment and Consumables, User Interface, Missions and Objectives, Store and Purchases

### gui.shared.utils.requesters.ShopRequester.ShopRequester.personalVehicleDiscounts

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.shared.utils.requesters.ShopRequester.ShopRequester"
}

**Additional Topics:** Equipment and Consumables, User Interface, Missions and Objectives, Store and Purchases

### gui.shared.utils.requesters.ShopRequester.WIN_XP_FACTOR_MODE

- Type: class
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "attribute_count": 4, 
  "attribute_names": [
    "ALWAYS", 
    "DAILY"
  ], 
  "bases": []
}

**Additional Topics:** Battle Modes and Scenarios, Equipment and Consumables, User Interface, Missions and Objectives

### gui.shared.utils.requesters.ShopRequester._ConditionData

- Type: class
- Evidence Levels: CONFIRMED

**Documentation:**

_ConditionData(conditionType, value)

**Attributes and Metadata (JSON):**

{
  "attribute_count": 14, 
  "attribute_names": [
    "_asdict", 
    "_fields", 
    "_make", 
    "_replace", 
    "conditionType", 
    "value"
  ], 
  "bases": [
    "__builtin__.tuple"
  ]
}

**Additional Topics:** Equipment and Consumables, User Interface, Missions and Objectives, Store and Purchases

### gui.shared.utils.requesters.ShopRequester._ConditionData._asdict

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (t)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.shared.utils.requesters.ShopRequester._ConditionData"
}

**Additional Topics:** Equipment and Consumables, User Interface, Missions and Objectives, Store and Purchases

### gui.shared.utils.requesters.ShopRequester._ConditionData._make

- Type: method
- Evidence Levels: CONFIRMED

**Documentation:**

Make a new _ConditionData object from a sequence or iterable

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.shared.utils.requesters.ShopRequester._ConditionData"
}

**Additional Topics:** Equipment and Consumables, User Interface, Missions and Objectives, Store and Purchases

### gui.shared.utils.requesters.ShopRequester._ConditionData._replace

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (_self, **kwds)

**Documentation:**

Return a new _ConditionData object replacing specified fields with new values

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.shared.utils.requesters.ShopRequester._ConditionData"
}

**Additional Topics:** Equipment and Consumables, User Interface, Missions and Objectives, Store and Purchases

### gui.shared.utils.requesters.ShopRequester._ConditionData.conditionType

- Type: property
- Evidence Levels: CONFIRMED

**Documentation:**

Alias for field number 0

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.shared.utils.requesters.ShopRequester._ConditionData"
}

**Additional Topics:** Equipment and Consumables, User Interface, Missions and Objectives, Store and Purchases

### gui.shared.utils.requesters.ShopRequester._ConditionData.value

- Type: property
- Evidence Levels: CONFIRMED

**Documentation:**

Alias for field number 1

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.shared.utils.requesters.ShopRequester._ConditionData"
}

**Additional Topics:** Equipment and Consumables, User Interface, Missions and Objectives, Store and Purchases

### gui.shared.utils.requesters.ShopRequester._DEFAULT_CLAN_CREATION_COST

- Type: constant
- Evidence Levels: CONFIRMED

**Representation:**

2500

**Attributes and Metadata (JSON):**

{
  "value_type": "__builtin__.int"
}

**Additional Topics:** Clans and Team Play, Equipment and Consumables, User Interface, Missions and Objectives

### gui.shared.utils.requesters.ShopRequester._DEFAULT_CRYSTAL_EXCHANGE_RATE

- Type: constant
- Evidence Levels: CONFIRMED

**Representation:**

200

**Attributes and Metadata (JSON):**

{
  "value_type": "__builtin__.int"
}

**Additional Topics:** Equipment and Consumables, User Interface, Missions and Objectives, Store and Purchases

### gui.shared.utils.requesters.ShopRequester._DEFAULT_EXCHANGE_RATE

- Type: constant
- Evidence Levels: CONFIRMED

**Representation:**

400

**Attributes and Metadata (JSON):**

{
  "value_type": "__builtin__.int"
}

**Additional Topics:** Equipment and Consumables, User Interface, Missions and Objectives, Store and Purchases

### gui.shared.utils.requesters.ShopRequester._DEFAULT_SELL_PRICE_MODIF

- Type: constant
- Evidence Levels: CONFIRMED

**Representation:**

0.5

**Attributes and Metadata (JSON):**

{
  "value_type": "__builtin__.float"
}

**Additional Topics:** Equipment and Consumables, User Interface, Missions and Objectives, Store and Purchases

### gui.shared.utils.requesters.ShopRequester._NamedGoodieData

- Type: class
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "attribute_count": 5, 
  "attribute_names": [
    "getTargetValue"
  ], 
  "bases": [
    "goodies.goodie_helpers.GoodieData"
  ]
}

**Additional Topics:** Store and Purchases, Equipment and Consumables, User Interface, Missions and Objectives

### gui.shared.utils.requesters.ShopRequester._NamedGoodieData.getTargetValue

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.shared.utils.requesters.ShopRequester._NamedGoodieData"
}

**Additional Topics:** Store and Purchases, Equipment and Consumables, User Interface, Missions and Objectives

### gui.shared.utils.requesters.ShopRequester._PREMIUM_CREW_IDX

- Type: constant
- Evidence Levels: CONFIRMED

**Representation:**

2

**Attributes and Metadata (JSON):**

{
  "value_type": "__builtin__.int"
}

**Additional Topics:** Store and Purchases, Crew and Skills, Equipment and Consumables, User Interface

### gui.shared.utils.requesters.ShopRequester._ResourceData

- Type: class
- Evidence Levels: CONFIRMED

**Documentation:**

_ResourceData(resourceType, value, isPercentage)

**Attributes and Metadata (JSON):**

{
  "attribute_count": 15, 
  "attribute_names": [
    "_asdict", 
    "_fields", 
    "_make", 
    "_replace", 
    "isPercentage", 
    "resourceType", 
    "value"
  ], 
  "bases": [
    "__builtin__.tuple"
  ]
}

**Additional Topics:** Equipment and Consumables, User Interface, Missions and Objectives, Resources and Configuration

### gui.shared.utils.requesters.ShopRequester._ResourceData._asdict

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (t)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.shared.utils.requesters.ShopRequester._ResourceData"
}

**Additional Topics:** Equipment and Consumables, User Interface, Missions and Objectives, Resources and Configuration

### gui.shared.utils.requesters.ShopRequester._ResourceData._make

- Type: method
- Evidence Levels: CONFIRMED

**Documentation:**

Make a new _ResourceData object from a sequence or iterable

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.shared.utils.requesters.ShopRequester._ResourceData"
}

**Additional Topics:** Equipment and Consumables, User Interface, Missions and Objectives, Resources and Configuration

### gui.shared.utils.requesters.ShopRequester._ResourceData._replace

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (_self, **kwds)

**Documentation:**

Return a new _ResourceData object replacing specified fields with new values

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.shared.utils.requesters.ShopRequester._ResourceData"
}

**Additional Topics:** Equipment and Consumables, User Interface, Missions and Objectives, Resources and Configuration

### gui.shared.utils.requesters.ShopRequester._ResourceData.isPercentage

- Type: property
- Evidence Levels: CONFIRMED

**Documentation:**

Alias for field number 2

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.shared.utils.requesters.ShopRequester._ResourceData"
}

**Additional Topics:** Equipment and Consumables, User Interface, Missions and Objectives, Resources and Configuration

### gui.shared.utils.requesters.ShopRequester._ResourceData.resourceType

- Type: property
- Evidence Levels: CONFIRMED

**Documentation:**

Alias for field number 0

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.shared.utils.requesters.ShopRequester._ResourceData"
}

**Additional Topics:** Equipment and Consumables, User Interface, Missions and Objectives, Resources and Configuration

### gui.shared.utils.requesters.ShopRequester._ResourceData.value

- Type: property
- Evidence Levels: CONFIRMED

**Documentation:**

Alias for field number 1

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.shared.utils.requesters.ShopRequester._ResourceData"
}

**Additional Topics:** Equipment and Consumables, User Interface, Missions and Objectives, Resources and Configuration

### gui.shared.utils.requesters.ShopRequester._TankmenRestoreConfig

- Type: class
- Evidence Levels: CONFIRMED

**Documentation:**

_TankmenRestoreConfig(freeDuration, billableDuration, cost, limit)

**Attributes and Metadata (JSON):**

{
  "attribute_count": 16, 
  "attribute_names": [
    "_asdict", 
    "_fields", 
    "_make", 
    "_replace", 
    "billableDuration", 
    "cost", 
    "freeDuration", 
    "limit"
  ], 
  "bases": [
    "__builtin__.tuple"
  ]
}

**Additional Topics:** Store and Purchases, Equipment and Consumables, User Interface, Missions and Objectives

### gui.shared.utils.requesters.ShopRequester._TankmenRestoreConfig._asdict

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (t)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.shared.utils.requesters.ShopRequester._TankmenRestoreConfig"
}

**Additional Topics:** Store and Purchases, Equipment and Consumables, User Interface, Missions and Objectives

### gui.shared.utils.requesters.ShopRequester._TankmenRestoreConfig._make

- Type: method
- Evidence Levels: CONFIRMED

**Documentation:**

Make a new _TankmenRestoreConfig object from a sequence or iterable

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.shared.utils.requesters.ShopRequester._TankmenRestoreConfig"
}

**Additional Topics:** Store and Purchases, Equipment and Consumables, User Interface, Missions and Objectives

### gui.shared.utils.requesters.ShopRequester._TankmenRestoreConfig._replace

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (_self, **kwds)

**Documentation:**

Return a new _TankmenRestoreConfig object replacing specified fields with new values

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.shared.utils.requesters.ShopRequester._TankmenRestoreConfig"
}

**Additional Topics:** Store and Purchases, Equipment and Consumables, User Interface, Missions and Objectives

### gui.shared.utils.requesters.ShopRequester._TankmenRestoreConfig.billableDuration

- Type: property
- Evidence Levels: CONFIRMED

**Documentation:**

Alias for field number 1

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.shared.utils.requesters.ShopRequester._TankmenRestoreConfig"
}

**Additional Topics:** Store and Purchases, Equipment and Consumables, User Interface, Missions and Objectives

### gui.shared.utils.requesters.ShopRequester._TankmenRestoreConfig.cost

- Type: property
- Evidence Levels: CONFIRMED

**Documentation:**

Alias for field number 2

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.shared.utils.requesters.ShopRequester._TankmenRestoreConfig"
}

**Additional Topics:** Store and Purchases, Equipment and Consumables, User Interface, Missions and Objectives

### gui.shared.utils.requesters.ShopRequester._TankmenRestoreConfig.freeDuration

- Type: property
- Evidence Levels: CONFIRMED

**Documentation:**

Alias for field number 0

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.shared.utils.requesters.ShopRequester._TankmenRestoreConfig"
}

**Additional Topics:** Store and Purchases, Equipment and Consumables, User Interface, Missions and Objectives

### gui.shared.utils.requesters.ShopRequester._TankmenRestoreConfig.limit

- Type: property
- Evidence Levels: CONFIRMED

**Documentation:**

Alias for field number 3

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.shared.utils.requesters.ShopRequester._TankmenRestoreConfig"
}

**Additional Topics:** Store and Purchases, Equipment and Consumables, User Interface, Missions and Objectives

### gui.shared.utils.requesters.ShopRequester._TargetData

- Type: class
- Evidence Levels: CONFIRMED

**Documentation:**

_TargetData(targetType, targetValue, limit)

**Attributes and Metadata (JSON):**

{
  "attribute_count": 15, 
  "attribute_names": [
    "_asdict", 
    "_fields", 
    "_make", 
    "_replace", 
    "limit", 
    "targetType", 
    "targetValue"
  ], 
  "bases": [
    "__builtin__.tuple"
  ]
}

**Additional Topics:** Equipment and Consumables, User Interface, Missions and Objectives, Store and Purchases

### gui.shared.utils.requesters.ShopRequester._TargetData._asdict

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (t)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.shared.utils.requesters.ShopRequester._TargetData"
}

**Additional Topics:** Equipment and Consumables, User Interface, Missions and Objectives, Store and Purchases

### gui.shared.utils.requesters.ShopRequester._TargetData._make

- Type: method
- Evidence Levels: CONFIRMED

**Documentation:**

Make a new _TargetData object from a sequence or iterable

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.shared.utils.requesters.ShopRequester._TargetData"
}

**Additional Topics:** Equipment and Consumables, User Interface, Missions and Objectives, Store and Purchases

### gui.shared.utils.requesters.ShopRequester._TargetData._replace

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (_self, **kwds)

**Documentation:**

Return a new _TargetData object replacing specified fields with new values

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.shared.utils.requesters.ShopRequester._TargetData"
}

**Additional Topics:** Equipment and Consumables, User Interface, Missions and Objectives, Store and Purchases

### gui.shared.utils.requesters.ShopRequester._TargetData.limit

- Type: property
- Evidence Levels: CONFIRMED

**Documentation:**

Alias for field number 2

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.shared.utils.requesters.ShopRequester._TargetData"
}

**Additional Topics:** Equipment and Consumables, User Interface, Missions and Objectives, Store and Purchases

### gui.shared.utils.requesters.ShopRequester._TargetData.targetType

- Type: property
- Evidence Levels: CONFIRMED

**Documentation:**

Alias for field number 0

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.shared.utils.requesters.ShopRequester._TargetData"
}

**Additional Topics:** Equipment and Consumables, User Interface, Missions and Objectives, Store and Purchases

### gui.shared.utils.requesters.ShopRequester._TargetData.targetValue

- Type: property
- Evidence Levels: CONFIRMED

**Documentation:**

Alias for field number 1

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.shared.utils.requesters.ShopRequester._TargetData"
}

**Additional Topics:** Equipment and Consumables, User Interface, Missions and Objectives, Store and Purchases

### gui.shared.utils.requesters.ShopRequester._VehiclesRestoreConfig

- Type: class
- Evidence Levels: CONFIRMED

**Documentation:**

_VehiclesRestoreConfig(restoreDuration, restoreCooldown, restorePriceModif)

**Attributes and Metadata (JSON):**

{
  "attribute_count": 15, 
  "attribute_names": [
    "_asdict", 
    "_fields", 
    "_make", 
    "_replace", 
    "restoreCooldown", 
    "restoreDuration", 
    "restorePriceModif"
  ], 
  "bases": [
    "__builtin__.tuple"
  ]
}

**Additional Topics:** Store and Purchases, Equipment and Consumables, User Interface, Missions and Objectives

### gui.shared.utils.requesters.ShopRequester._VehiclesRestoreConfig._asdict

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (t)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.shared.utils.requesters.ShopRequester._VehiclesRestoreConfig"
}

**Additional Topics:** Store and Purchases, Equipment and Consumables, User Interface, Missions and Objectives

### gui.shared.utils.requesters.ShopRequester._VehiclesRestoreConfig._make

- Type: method
- Evidence Levels: CONFIRMED

**Documentation:**

Make a new _VehiclesRestoreConfig object from a sequence or iterable

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.shared.utils.requesters.ShopRequester._VehiclesRestoreConfig"
}

**Additional Topics:** Store and Purchases, Equipment and Consumables, User Interface, Missions and Objectives

### gui.shared.utils.requesters.ShopRequester._VehiclesRestoreConfig._replace

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (_self, **kwds)

**Documentation:**

Return a new _VehiclesRestoreConfig object replacing specified fields with new values

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.shared.utils.requesters.ShopRequester._VehiclesRestoreConfig"
}

**Additional Topics:** Store and Purchases, Equipment and Consumables, User Interface, Missions and Objectives

### gui.shared.utils.requesters.ShopRequester._VehiclesRestoreConfig.restoreCooldown

- Type: property
- Evidence Levels: CONFIRMED

**Documentation:**

Alias for field number 1

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.shared.utils.requesters.ShopRequester._VehiclesRestoreConfig"
}

**Additional Topics:** Store and Purchases, Equipment and Consumables, User Interface, Missions and Objectives

### gui.shared.utils.requesters.ShopRequester._VehiclesRestoreConfig.restoreDuration

- Type: property
- Evidence Levels: CONFIRMED

**Documentation:**

Alias for field number 0

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.shared.utils.requesters.ShopRequester._VehiclesRestoreConfig"
}

**Additional Topics:** Store and Purchases, Equipment and Consumables, User Interface, Missions and Objectives

### gui.shared.utils.requesters.ShopRequester._VehiclesRestoreConfig.restorePriceModif

- Type: property
- Evidence Levels: CONFIRMED

**Documentation:**

Alias for field number 2

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.shared.utils.requesters.ShopRequester._VehiclesRestoreConfig"
}

**Additional Topics:** Store and Purchases, Equipment and Consumables, User Interface, Missions and Objectives

### gui.shared.utils.requesters.ShopRequester._logger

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

**Additional Topics:** Equipment and Consumables, User Interface, Logging and Diagnostics, Missions and Objectives

### gui.shared.utils.requesters.ShopRequester.getNextBerthPackPrice

- Type: function
- Evidence Levels: CONFIRMED
- Signature: (berths, berthsPrices)

**Attributes and Metadata (JSON):**

{
  "callable": true
}

**Additional Topics:** Equipment and Consumables, User Interface, Missions and Objectives, Store and Purchases

### gui.shared.utils.requesters.ShopRequester.getNextSlotPrice

- Type: function
- Evidence Levels: CONFIRMED
- Signature: (slots, slotsPrices)

**Attributes and Metadata (JSON):**

{
  "callable": true
}

**Additional Topics:** Equipment and Consumables, User Interface, Missions and Objectives, Store and Purchases

### gui.shared.utils.requesters.ShopRequester.getPostProgressionPrice

- Type: function
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "callable": true
}

**Additional Topics:** Equipment and Consumables, User Interface, Missions and Objectives, Progression and Economy

### gui.shared.utils.requesters.ShopRequester.getPremiumCost

- Type: function
- Evidence Levels: CONFIRMED
- Signature: (premiumCosts, goodie)

**Attributes and Metadata (JSON):**

{
  "callable": true
}

**Additional Topics:** Store and Purchases, Equipment and Consumables, User Interface, Missions and Objectives

### gui.shared.utils.requesters.ShopRequester.getPriceWithDiscount

- Type: function
- Evidence Levels: CONFIRMED
- Signature: (price, resourceData)

**Attributes and Metadata (JSON):**

{
  "callable": true
}

**Additional Topics:** Equipment and Consumables, User Interface, Missions and Objectives, Store and Purchases

### gui.shared.utils.requesters.ShopRequester.iteritems

- Type: function
- Evidence Levels: CONFIRMED
- Signature: (obj, **kwargs)

**Attributes and Metadata (JSON):**

{
  "callable": true
}

**Additional Topics:** Equipment and Consumables, User Interface, Missions and Objectives, Store and Purchases

### gui.shared.utils.requesters.ShopRequester.map

- Type: class
- Evidence Levels: CONFIRMED

**Documentation:**

imap(func, *iterables) --> imap object

Make an iterator that computes the function using arguments from
each of the iterables.  Like map() except that it returns
an iterator instead of a list and that it stops when the shortest
iterable is exhausted instead of filling in None for shorter
iterables.

**Attributes and Metadata (JSON):**

{
  "attribute_count": 5, 
  "attribute_names": [
    "next"
  ], 
  "bases": [
    "__builtin__.object"
  ]
}

**Additional Topics:** Equipment and Consumables, User Interface, Maps and Environment, Missions and Objectives

### gui.shared.utils.requesters.ShopRequester.map.next

- Type: method
- Evidence Levels: CONFIRMED

**Documentation:**

x.next() -> the next value, or raise StopIteration

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.shared.utils.requesters.ShopRequester.map"
}

**Additional Topics:** Equipment and Consumables, User Interface, Maps and Environment, Missions and Objectives

### gui.shared.utils.requesters.ShopRequester.namedtuple

- Type: function
- Evidence Levels: CONFIRMED
- Signature: (*args, **kwargs)

**Attributes and Metadata (JSON):**

{
  "callable": true
}

**Additional Topics:** Equipment and Consumables, User Interface, Missions and Objectives, Store and Purchases

### gui.shared.utils.requesters.ShopRequester.range

- Type: class
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "attribute_count": 21, 
  "attribute_names": [
    "_abc_cache", 
    "_abc_negative_cache", 
    "_abc_negative_cache_version", 
    "_abc_registry", 
    "_newrange__getitem_slice", 
    "count", 
    "index", 
    "start", 
    "step", 
    "stop"
  ], 
  "bases": [
    "_abcoll.Sequence"
  ]
}

**Additional Topics:** Equipment and Consumables, User Interface, Missions and Objectives, Store and Purchases

### gui.shared.utils.requesters.ShopRequester.range._newrange__getitem_slice

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, slce)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.shared.utils.requesters.ShopRequester.range"
}

**Additional Topics:** Equipment and Consumables, User Interface, Missions and Objectives, Store and Purchases

### gui.shared.utils.requesters.ShopRequester.range.count

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, value)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.shared.utils.requesters.ShopRequester.range"
}

**Additional Topics:** Equipment and Consumables, User Interface, Missions and Objectives, Store and Purchases

### gui.shared.utils.requesters.ShopRequester.range.index

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, value)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.shared.utils.requesters.ShopRequester.range"
}

**Additional Topics:** Equipment and Consumables, User Interface, Missions and Objectives, Store and Purchases

### gui.shared.utils.requesters.ShopRequester.range.start

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.shared.utils.requesters.ShopRequester.range"
}

**Additional Topics:** Equipment and Consumables, User Interface, Missions and Objectives, Store and Purchases

### gui.shared.utils.requesters.ShopRequester.range.step

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.shared.utils.requesters.ShopRequester.range"
}

**Additional Topics:** Equipment and Consumables, User Interface, Missions and Objectives, Store and Purchases

### gui.shared.utils.requesters.ShopRequester.range.stop

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.shared.utils.requesters.ShopRequester.range"
}

**Additional Topics:** Equipment and Consumables, User Interface, Missions and Objectives, Store and Purchases

### gui.shared.utils.requesters.ShopRequester.viewitems

- Type: function
- Evidence Levels: CONFIRMED
- Signature: (obj, **kwargs)

**Attributes and Metadata (JSON):**

{
  "callable": true
}

**Additional Topics:** User Interface, Equipment and Consumables, Missions and Objectives, Store and Purchases

### gui.shared.utils.requesters.ShopRequester.viewvalues

- Type: function
- Evidence Levels: CONFIRMED
- Signature: (obj, **kwargs)

**Attributes and Metadata (JSON):**

{
  "callable": true
}

**Additional Topics:** User Interface, Equipment and Consumables, Missions and Objectives, Store and Purchases

## Relationships

- gui.shared.utils.requesters.ShopRequester.ShopCommonStats - **INHERITS** -> skeletons.gui.shared.utils.requesters.IShopCommonStats (Runtime class __bases__)
- gui.shared.utils.requesters.ShopRequester.ShopCommonStats - **DECLARES_PROPERTY** -> gui.shared.utils.requesters.ShopRequester.ShopCommonStats.camouflageCost (Runtime property descriptor)
- gui.shared.utils.requesters.ShopRequester.ShopCommonStats - **DECLARES_PROPERTY** -> gui.shared.utils.requesters.ShopRequester.ShopCommonStats.berthsPrices (Runtime property descriptor)
- gui.shared.utils.requesters.ShopRequester.ShopCommonStats - **DECLARES_PROPERTY** -> gui.shared.utils.requesters.ShopRequester.ShopCommonStats.paidTrophyUpgradedRemovalCost (Runtime property descriptor)
- gui.shared.utils.requesters.ShopRequester.ShopCommonStats - **DECLARES_METHOD** -> gui.shared.utils.requesters.ShopRequester.ShopCommonStats.getNotInShopProgressionLvlItems (Runtime class dictionary)
- gui.shared.utils.requesters.ShopRequester.ShopCommonStats - **DECLARES_METHOD** -> gui.shared.utils.requesters.ShopRequester.ShopCommonStats.getPremiumPacketCost (Runtime class dictionary)
- gui.shared.utils.requesters.ShopRequester.ShopCommonStats - **DECLARES_PROPERTY** -> gui.shared.utils.requesters.ShopRequester.ShopCommonStats.freeXPConversion (Runtime property descriptor)
- gui.shared.utils.requesters.ShopRequester.ShopCommonStats - **DECLARES_METHOD** -> gui.shared.utils.requesters.ShopRequester.ShopCommonStats.getVehicleSlotsPrice (Runtime class dictionary)
- gui.shared.utils.requesters.ShopRequester.ShopCommonStats - **DECLARES_METHOD** -> gui.shared.utils.requesters.ShopRequester.ShopCommonStats.getBattlePassCost (Runtime class dictionary)
- gui.shared.utils.requesters.ShopRequester.ShopCommonStats - **DECLARES_METHOD** -> gui.shared.utils.requesters.ShopRequester.ShopCommonStats.getBoosterPricesTuple (Runtime class dictionary)
- gui.shared.utils.requesters.ShopRequester.ShopCommonStats - **DECLARES_PROPERTY** -> gui.shared.utils.requesters.ShopRequester.ShopCommonStats.premiumCost (Runtime property descriptor)
- gui.shared.utils.requesters.ShopRequester.ShopCommonStats - **DECLARES_METHOD** -> gui.shared.utils.requesters.ShopRequester.ShopCommonStats.getGoodiesByVariety (Runtime class dictionary)
- gui.shared.utils.requesters.ShopRequester.ShopCommonStats - **DECLARES_PROPERTY** -> gui.shared.utils.requesters.ShopRequester.ShopCommonStats.winXPFactorMode (Runtime property descriptor)
- gui.shared.utils.requesters.ShopRequester.ShopCommonStats - **DECLARES_METHOD** -> gui.shared.utils.requesters.ShopRequester.ShopCommonStats.getBoosterPrices (Runtime class dictionary)
- gui.shared.utils.requesters.ShopRequester.ShopCommonStats - **DECLARES_PROPERTY** -> gui.shared.utils.requesters.ShopRequester.ShopCommonStats.sellPriceModif (Runtime property descriptor)
- gui.shared.utils.requesters.ShopRequester.ShopCommonStats - **DECLARES_PROPERTY** -> gui.shared.utils.requesters.ShopRequester.ShopCommonStats.tankmanCost (Runtime property descriptor)
- gui.shared.utils.requesters.ShopRequester.ShopCommonStats - **DECLARES_METHOD** -> gui.shared.utils.requesters.ShopRequester.ShopCommonStats.getVehCamouflagePriceFactor (Runtime class dictionary)
- gui.shared.utils.requesters.ShopRequester.ShopCommonStats - **DECLARES_PROPERTY** -> gui.shared.utils.requesters.ShopRequester.ShopCommonStats.tankman (Runtime property descriptor)
- gui.shared.utils.requesters.ShopRequester.ShopCommonStats - **DECLARES_METHOD** -> gui.shared.utils.requesters.ShopRequester.ShopCommonStats.getBattlePassLevelCost (Runtime class dictionary)
- gui.shared.utils.requesters.ShopRequester.ShopCommonStats - **DECLARES_PROPERTY** -> gui.shared.utils.requesters.ShopRequester.ShopCommonStats.changeRoleCost (Runtime property descriptor)
- gui.shared.utils.requesters.ShopRequester.ShopCommonStats - **DECLARES_PROPERTY** -> gui.shared.utils.requesters.ShopRequester.ShopCommonStats.exchangeRate (Runtime property descriptor)
- gui.shared.utils.requesters.ShopRequester.ShopCommonStats - **DECLARES_METHOD** -> gui.shared.utils.requesters.ShopRequester.ShopCommonStats.getCamouflagesHiddens (Runtime class dictionary)
- gui.shared.utils.requesters.ShopRequester.ShopCommonStats - **DECLARES_METHOD** -> gui.shared.utils.requesters.ShopRequester.ShopCommonStats.getCamouflagesPriceFactors (Runtime class dictionary)
- gui.shared.utils.requesters.ShopRequester.ShopCommonStats - **DECLARES_PROPERTY** -> gui.shared.utils.requesters.ShopRequester.ShopCommonStats.paidRemovalCost (Runtime property descriptor)
- gui.shared.utils.requesters.ShopRequester.ShopCommonStats - **DECLARES_PROPERTY** -> gui.shared.utils.requesters.ShopRequester.ShopCommonStats.dailyXPFactor (Runtime property descriptor)
- gui.shared.utils.requesters.ShopRequester.ShopCommonStats - **DECLARES_PROPERTY** -> gui.shared.utils.requesters.ShopRequester.ShopCommonStats.paidDeluxeRemovalCost (Runtime property descriptor)
- gui.shared.utils.requesters.ShopRequester.ShopCommonStats - **DECLARES_METHOD** -> gui.shared.utils.requesters.ShopRequester.ShopCommonStats._ShopCommonStats__getRestoreConfig (Runtime class dictionary)
- gui.shared.utils.requesters.ShopRequester.ShopCommonStats - **DECLARES_METHOD** -> gui.shared.utils.requesters.ShopRequester.ShopCommonStats._getModernizedKey (Runtime class dictionary)
- gui.shared.utils.requesters.ShopRequester.ShopCommonStats - **DECLARES_PROPERTY** -> gui.shared.utils.requesters.ShopRequester.ShopCommonStats.isEnabledBuyingGoldShellsForCredits (Runtime property descriptor)
- gui.shared.utils.requesters.ShopRequester.ShopCommonStats - **DECLARES_PROPERTY** -> gui.shared.utils.requesters.ShopRequester.ShopCommonStats.slotsPrices (Runtime property descriptor)
- gui.shared.utils.requesters.ShopRequester.ShopCommonStats - **DECLARES_PROPERTY** -> gui.shared.utils.requesters.ShopRequester.ShopCommonStats.mentoringLicenses (Runtime property descriptor)
- gui.shared.utils.requesters.ShopRequester.ShopCommonStats - **DECLARES_METHOD** -> gui.shared.utils.requesters.ShopRequester.ShopCommonStats.getValue (Runtime class dictionary)
- gui.shared.utils.requesters.ShopRequester.ShopCommonStats - **DECLARES_PROPERTY** -> gui.shared.utils.requesters.ShopRequester.ShopCommonStats.clanCreationCost (Runtime property descriptor)
- gui.shared.utils.requesters.ShopRequester.ShopCommonStats - **DECLARES_PROPERTY** -> gui.shared.utils.requesters.ShopRequester.ShopCommonStats.dropSkillsCost (Runtime property descriptor)
- gui.shared.utils.requesters.ShopRequester.ShopCommonStats - **DECLARES_METHOD** -> gui.shared.utils.requesters.ShopRequester.ShopCommonStats.getHiddenBoosters (Runtime class dictionary)
- gui.shared.utils.requesters.ShopRequester.ShopCommonStats - **DECLARES_PROPERTY** -> gui.shared.utils.requesters.ShopRequester.ShopCommonStats.isEnabledBuyingGoldEqsForCredits (Runtime property descriptor)
- gui.shared.utils.requesters.ShopRequester.ShopCommonStats - **DECLARES_METHOD** -> gui.shared.utils.requesters.ShopRequester.ShopCommonStats.getPaidModernizedRemovalCost (Runtime class dictionary)
- gui.shared.utils.requesters.ShopRequester.ShopCommonStats - **DECLARES_METHOD** -> gui.shared.utils.requesters.ShopRequester.ShopCommonStats.getAchievementReward (Runtime class dictionary)
- gui.shared.utils.requesters.ShopRequester.ShopCommonStats - **DECLARES_PROPERTY** -> gui.shared.utils.requesters.ShopRequester.ShopCommonStats.recertificationForms (Runtime property descriptor)
- gui.shared.utils.requesters.ShopRequester.ShopCommonStats - **DECLARES_PROPERTY** -> gui.shared.utils.requesters.ShopRequester.ShopCommonStats.playerEmblemCost (Runtime property descriptor)
- gui.shared.utils.requesters.ShopRequester.ShopCommonStats - **DECLARES_PROPERTY** -> gui.shared.utils.requesters.ShopRequester.ShopCommonStats.goodies (Runtime property descriptor)
- gui.shared.utils.requesters.ShopRequester.ShopCommonStats - **DECLARES_METHOD** -> gui.shared.utils.requesters.ShopRequester.ShopCommonStats.getItemPrice (Runtime class dictionary)
- gui.shared.utils.requesters.ShopRequester.ShopCommonStats - **DECLARES_METHOD** -> gui.shared.utils.requesters.ShopRequester.ShopCommonStats.getVehicleRentPrices (Runtime class dictionary)
- gui.shared.utils.requesters.ShopRequester.ShopCommonStats - **DECLARES_METHOD** -> gui.shared.utils.requesters.ShopRequester.ShopCommonStats.getTankmanBerthPrice (Runtime class dictionary)
- gui.shared.utils.requesters.ShopRequester.ShopCommonStats - **DECLARES_METHOD** -> gui.shared.utils.requesters.ShopRequester.ShopCommonStats.getNotToBuyVehicles (Runtime class dictionary)
- gui.shared.utils.requesters.ShopRequester.ShopCommonStats - **DECLARES_METHOD** -> gui.shared.utils.requesters.ShopRequester.ShopCommonStats.getGoodieByID (Runtime class dictionary)
- gui.shared.utils.requesters.ShopRequester.ShopCommonStats - **DECLARES_PROPERTY** -> gui.shared.utils.requesters.ShopRequester.ShopCommonStats.crystalExchangeRate (Runtime property descriptor)
- gui.shared.utils.requesters.ShopRequester.ShopCommonStats - **DECLARES_METHOD** -> gui.shared.utils.requesters.ShopRequester.ShopCommonStats.getPrices (Runtime class dictionary)
- gui.shared.utils.requesters.ShopRequester.ShopCommonStats - **DECLARES_METHOD** -> gui.shared.utils.requesters.ShopRequester.ShopCommonStats.getInscriptionsGroupHiddens (Runtime class dictionary)
- gui.shared.utils.requesters.ShopRequester.ShopCommonStats - **DECLARES_PROPERTY** -> gui.shared.utils.requesters.ShopRequester.ShopCommonStats.discounts (Runtime property descriptor)
- gui.shared.utils.requesters.ShopRequester.ShopCommonStats - **DECLARES_METHOD** -> gui.shared.utils.requesters.ShopRequester.ShopCommonStats.getVehiclesSellPriceFactors (Runtime class dictionary)
- gui.shared.utils.requesters.ShopRequester.ShopCommonStats - **DECLARES_METHOD** -> gui.shared.utils.requesters.ShopRequester.ShopCommonStats.getInscriptionsGroupPriceFactors (Runtime class dictionary)
- gui.shared.utils.requesters.ShopRequester.ShopCommonStats - **DECLARES_PROPERTY** -> gui.shared.utils.requesters.ShopRequester.ShopCommonStats.exchangeRateForShellsAndEqs (Runtime property descriptor)
- gui.shared.utils.requesters.ShopRequester.ShopCommonStats - **DECLARES_PROPERTY** -> gui.shared.utils.requesters.ShopRequester.ShopCommonStats.revision (Runtime property descriptor)
- gui.shared.utils.requesters.ShopRequester.ShopCommonStats - **DECLARES_PROPERTY** -> gui.shared.utils.requesters.ShopRequester.ShopCommonStats.demountKits (Runtime property descriptor)
- gui.shared.utils.requesters.ShopRequester.ShopCommonStats - **DECLARES_PROPERTY** -> gui.shared.utils.requesters.ShopRequester.ShopCommonStats.freeXPToTManXPRate (Runtime property descriptor)
- gui.shared.utils.requesters.ShopRequester.ShopCommonStats - **DECLARES_METHOD** -> gui.shared.utils.requesters.ShopRequester.ShopCommonStats.getEmblemsGroupPriceFactors (Runtime class dictionary)
- gui.shared.utils.requesters.ShopRequester.ShopCommonStats - **DECLARES_METHOD** -> gui.shared.utils.requesters.ShopRequester.ShopCommonStats.getCamouflageCost (Runtime class dictionary)
- gui.shared.utils.requesters.ShopRequester.ShopCommonStats - **DECLARES_METHOD** -> gui.shared.utils.requesters.ShopRequester.ShopCommonStats.getHiddens (Runtime class dictionary)
- gui.shared.utils.requesters.ShopRequester.ShopCommonStats - **DECLARES_METHOD** -> gui.shared.utils.requesters.ShopRequester.ShopCommonStats.getOperationPrices (Runtime class dictionary)
- gui.shared.utils.requesters.ShopRequester.ShopCommonStats - **DECLARES_METHOD** -> gui.shared.utils.requesters.ShopRequester.ShopCommonStats.sellPriceModifiers (Runtime class dictionary)
- gui.shared.utils.requesters.ShopRequester.ShopCommonStats - **DECLARES_METHOD** -> gui.shared.utils.requesters.ShopRequester.ShopCommonStats.getEmblemCost (Runtime class dictionary)
- gui.shared.utils.requesters.ShopRequester.ShopCommonStats - **DECLARES_METHOD** -> gui.shared.utils.requesters.ShopRequester.ShopCommonStats.getItem (Runtime class dictionary)
- gui.shared.utils.requesters.ShopRequester.ShopCommonStats - **DECLARES_PROPERTY** -> gui.shared.utils.requesters.ShopRequester.ShopCommonStats.paidTrophyBasicRemovalCost (Runtime property descriptor)
- gui.shared.utils.requesters.ShopRequester.ShopCommonStats - **DECLARES_METHOD** -> gui.shared.utils.requesters.ShopRequester.ShopCommonStats.getVehiclesForGold (Runtime class dictionary)
- gui.shared.utils.requesters.ShopRequester.ShopCommonStats - **DECLARES_METHOD** -> gui.shared.utils.requesters.ShopRequester.ShopCommonStats.getInscriptionCost (Runtime class dictionary)
- gui.shared.utils.requesters.ShopRequester.ShopCommonStats - **DECLARES_METHOD** -> gui.shared.utils.requesters.ShopRequester.ShopCommonStats.getGoodiesData (Runtime class dictionary)
- gui.shared.utils.requesters.ShopRequester.ShopCommonStats - **DECLARES_METHOD** -> gui.shared.utils.requesters.ShopRequester.ShopCommonStats.getEmblemsGroupHiddens (Runtime class dictionary)
- gui.shared.utils.requesters.ShopRequester.ShopCommonStats - **DECLARES_PROPERTY** -> gui.shared.utils.requesters.ShopRequester.ShopCommonStats.vehiclesRestoreConfig (Runtime property descriptor)
- gui.shared.utils.requesters.ShopRequester.ShopCommonStats - **DECLARES_PROPERTY** -> gui.shared.utils.requesters.ShopRequester.ShopCommonStats.boosters (Runtime property descriptor)
- gui.shared.utils.requesters.ShopRequester.ShopCommonStats - **DECLARES_METHOD** -> gui.shared.utils.requesters.ShopRequester.ShopCommonStats.getItemsData (Runtime class dictionary)
- gui.shared.utils.requesters.ShopRequester.ShopCommonStats - **DECLARES_PROPERTY** -> gui.shared.utils.requesters.ShopRequester.ShopCommonStats.tankmenRestoreConfig (Runtime property descriptor)
- gui.shared.utils.requesters.ShopRequester.ShopCommonStats - **DECLARES_PROPERTY** -> gui.shared.utils.requesters.ShopRequester.ShopCommonStats.playerInscriptionCost (Runtime property descriptor)
- gui.shared.utils.requesters.ShopRequester.ItemsPrices - **INHERITS** -> __builtin__.object (Runtime class __bases__)
- gui.shared.utils.requesters.ShopRequester.ItemsPrices - **DECLARES_METHOD** -> gui.shared.utils.requesters.ShopRequester.ItemsPrices._tuplePrice (Runtime class dictionary)
- gui.shared.utils.requesters.ShopRequester.ItemsPrices - **DECLARES_METHOD** -> gui.shared.utils.requesters.ShopRequester.ItemsPrices.get (Runtime class dictionary)
- gui.shared.utils.requesters.ShopRequester.ItemsPrices - **DECLARES_METHOD** -> gui.shared.utils.requesters.ShopRequester.ItemsPrices.update (Runtime class dictionary)
- gui.shared.utils.requesters.ShopRequester.ItemsPrices - **DECLARES_METHOD** -> gui.shared.utils.requesters.ShopRequester.ItemsPrices.hasPriceIn (Runtime class dictionary)
- gui.shared.utils.requesters.ShopRequester.ItemsPrices - **DECLARES_METHOD** -> gui.shared.utils.requesters.ShopRequester.ItemsPrices.tryGetPrice (Runtime class dictionary)
- gui.shared.utils.requesters.ShopRequester.ItemsPrices - **DECLARES_METHOD** -> gui.shared.utils.requesters.ShopRequester.ItemsPrices.copy (Runtime class dictionary)
- gui.shared.utils.requesters.ShopRequester.ItemsPrices - **DECLARES_METHOD** -> gui.shared.utils.requesters.ShopRequester.ItemsPrices.getPrices (Runtime class dictionary)
- gui.shared.utils.requesters.ShopRequester.ItemsPrices - **DECLARES_METHOD** -> gui.shared.utils.requesters.ShopRequester.ItemsPrices.items (Runtime class dictionary)
- gui.shared.utils.requesters.ShopRequester.ItemsPrices - **DECLARES_METHOD** -> gui.shared.utils.requesters.ShopRequester.ItemsPrices.getCrystalPrice (Runtime class dictionary)
- gui.shared.utils.requesters.ShopRequester.ItemsPrices - **DECLARES_METHOD** -> gui.shared.utils.requesters.ShopRequester.ItemsPrices.getSpecialItemPrices (Runtime class dictionary)
- gui.shared.utils.requesters.ShopRequester.ItemsPrices - **DECLARES_METHOD** -> gui.shared.utils.requesters.ShopRequester.ItemsPrices.intersect (Runtime class dictionary)
- gui.shared.utils.requesters.ShopRequester.ItemsPrices - **DECLARES_METHOD** -> gui.shared.utils.requesters.ShopRequester.ItemsPrices.override (Runtime class dictionary)
- gui.shared.utils.requesters.ShopRequester.ItemsPrices - **DECLARES_METHOD** -> gui.shared.utils.requesters.ShopRequester.ItemsPrices.getPrice (Runtime class dictionary)
- gui.shared.utils.requesters.ShopRequester._VehiclesRestoreConfig - **INHERITS** -> __builtin__.tuple (Runtime class __bases__)
- gui.shared.utils.requesters.ShopRequester._VehiclesRestoreConfig - **DECLARES_PROPERTY** -> gui.shared.utils.requesters.ShopRequester._VehiclesRestoreConfig.restoreDuration (Runtime property descriptor)
- gui.shared.utils.requesters.ShopRequester._VehiclesRestoreConfig - **DECLARES_METHOD** -> gui.shared.utils.requesters.ShopRequester._VehiclesRestoreConfig._make (Runtime class dictionary)
- gui.shared.utils.requesters.ShopRequester._VehiclesRestoreConfig - **DECLARES_METHOD** -> gui.shared.utils.requesters.ShopRequester._VehiclesRestoreConfig._replace (Runtime class dictionary)
- gui.shared.utils.requesters.ShopRequester._VehiclesRestoreConfig - **DECLARES_METHOD** -> gui.shared.utils.requesters.ShopRequester._VehiclesRestoreConfig._asdict (Runtime class dictionary)
- gui.shared.utils.requesters.ShopRequester._VehiclesRestoreConfig - **DECLARES_PROPERTY** -> gui.shared.utils.requesters.ShopRequester._VehiclesRestoreConfig.restoreCooldown (Runtime property descriptor)
- gui.shared.utils.requesters.ShopRequester._VehiclesRestoreConfig - **DECLARES_PROPERTY** -> gui.shared.utils.requesters.ShopRequester._VehiclesRestoreConfig.restorePriceModif (Runtime property descriptor)
- gui.shared.utils.requesters.ShopRequester.GoodieData - **INHERITS** -> __builtin__.tuple (Runtime class __bases__)
- gui.shared.utils.requesters.ShopRequester.GoodieData - **DECLARES_PROPERTY** -> gui.shared.utils.requesters.ShopRequester.GoodieData.roundToEndOfGameDay (Runtime property descriptor)
- gui.shared.utils.requesters.ShopRequester.GoodieData - **DECLARES_PROPERTY** -> gui.shared.utils.requesters.ShopRequester.GoodieData.autostart (Runtime property descriptor)
- gui.shared.utils.requesters.ShopRequester.GoodieData - **DECLARES_METHOD** -> gui.shared.utils.requesters.ShopRequester.GoodieData._make (Runtime class dictionary)
- gui.shared.utils.requesters.ShopRequester.GoodieData - **DECLARES_METHOD** -> gui.shared.utils.requesters.ShopRequester.GoodieData._replace (Runtime class dictionary)
- gui.shared.utils.requesters.ShopRequester.GoodieData - **DECLARES_METHOD** -> gui.shared.utils.requesters.ShopRequester.GoodieData._asdict (Runtime class dictionary)
- gui.shared.utils.requesters.ShopRequester.GoodieData - **DECLARES_PROPERTY** -> gui.shared.utils.requesters.ShopRequester.GoodieData.lifetime (Runtime property descriptor)
- gui.shared.utils.requesters.ShopRequester.GoodieData - **DECLARES_PROPERTY** -> gui.shared.utils.requesters.ShopRequester.GoodieData.condition (Runtime property descriptor)
- gui.shared.utils.requesters.ShopRequester.GoodieData - **DECLARES_PROPERTY** -> gui.shared.utils.requesters.ShopRequester.GoodieData.target (Runtime property descriptor)
- gui.shared.utils.requesters.ShopRequester.GoodieData - **DECLARES_PROPERTY** -> gui.shared.utils.requesters.ShopRequester.GoodieData.resource (Runtime property descriptor)
- gui.shared.utils.requesters.ShopRequester.GoodieData - **DECLARES_PROPERTY** -> gui.shared.utils.requesters.ShopRequester.GoodieData.variety (Runtime property descriptor)
- gui.shared.utils.requesters.ShopRequester.GoodieData - **DECLARES_PROPERTY** -> gui.shared.utils.requesters.ShopRequester.GoodieData.counter (Runtime property descriptor)
- gui.shared.utils.requesters.ShopRequester.GoodieData - **DECLARES_PROPERTY** -> gui.shared.utils.requesters.ShopRequester.GoodieData.enabled (Runtime property descriptor)
- gui.shared.utils.requesters.ShopRequester.GoodieData - **DECLARES_PROPERTY** -> gui.shared.utils.requesters.ShopRequester.GoodieData.expireAfter (Runtime property descriptor)
- gui.shared.utils.requesters.ShopRequester.GoodieData - **DECLARES_PROPERTY** -> gui.shared.utils.requesters.ShopRequester.GoodieData.useby (Runtime property descriptor)
- gui.shared.utils.requesters.ShopRequester.ItemPrice - **INHERITS** -> __builtin__.object (Runtime class __bases__)
- gui.shared.utils.requesters.ShopRequester.ItemPrice - **DECLARES_PROPERTY** -> gui.shared.utils.requesters.ShopRequester.ItemPrice.price (Runtime property descriptor)
- gui.shared.utils.requesters.ShopRequester.ItemPrice - **DECLARES_METHOD** -> gui.shared.utils.requesters.ShopRequester.ItemPrice.getCurrency (Runtime class dictionary)
- gui.shared.utils.requesters.ShopRequester.ItemPrice - **DECLARES_METHOD** -> gui.shared.utils.requesters.ShopRequester.ItemPrice.isDefined (Runtime class dictionary)
- gui.shared.utils.requesters.ShopRequester.ItemPrice - **DECLARES_PROPERTY** -> gui.shared.utils.requesters.ShopRequester.ItemPrice.defPrice (Runtime property descriptor)
- gui.shared.utils.requesters.ShopRequester.ItemPrice - **DECLARES_METHOD** -> gui.shared.utils.requesters.ShopRequester.ItemPrice.getActionPrcAsMoney (Runtime class dictionary)
- gui.shared.utils.requesters.ShopRequester.ItemPrice - **DECLARES_METHOD** -> gui.shared.utils.requesters.ShopRequester.ItemPrice.getActionPrc (Runtime class dictionary)
- gui.shared.utils.requesters.ShopRequester.ItemPrice - **DECLARES_METHOD** -> gui.shared.utils.requesters.ShopRequester.ItemPrice.isActionPrice (Runtime class dictionary)
- gui.shared.utils.requesters.ShopRequester._TankmenRestoreConfig - **INHERITS** -> __builtin__.tuple (Runtime class __bases__)
- gui.shared.utils.requesters.ShopRequester._TankmenRestoreConfig - **DECLARES_PROPERTY** -> gui.shared.utils.requesters.ShopRequester._TankmenRestoreConfig.billableDuration (Runtime property descriptor)
- gui.shared.utils.requesters.ShopRequester._TankmenRestoreConfig - **DECLARES_METHOD** -> gui.shared.utils.requesters.ShopRequester._TankmenRestoreConfig._make (Runtime class dictionary)
- gui.shared.utils.requesters.ShopRequester._TankmenRestoreConfig - **DECLARES_METHOD** -> gui.shared.utils.requesters.ShopRequester._TankmenRestoreConfig._replace (Runtime class dictionary)
- gui.shared.utils.requesters.ShopRequester._TankmenRestoreConfig - **DECLARES_PROPERTY** -> gui.shared.utils.requesters.ShopRequester._TankmenRestoreConfig.cost (Runtime property descriptor)
- gui.shared.utils.requesters.ShopRequester._TankmenRestoreConfig - **DECLARES_METHOD** -> gui.shared.utils.requesters.ShopRequester._TankmenRestoreConfig._asdict (Runtime class dictionary)
- gui.shared.utils.requesters.ShopRequester._TankmenRestoreConfig - **DECLARES_PROPERTY** -> gui.shared.utils.requesters.ShopRequester._TankmenRestoreConfig.limit (Runtime property descriptor)
- gui.shared.utils.requesters.ShopRequester._TankmenRestoreConfig - **DECLARES_PROPERTY** -> gui.shared.utils.requesters.ShopRequester._TankmenRestoreConfig.freeDuration (Runtime property descriptor)
- gui.shared.utils.requesters.ShopRequester._ConditionData - **INHERITS** -> __builtin__.tuple (Runtime class __bases__)
- gui.shared.utils.requesters.ShopRequester._ConditionData - **DECLARES_METHOD** -> gui.shared.utils.requesters.ShopRequester._ConditionData._make (Runtime class dictionary)
- gui.shared.utils.requesters.ShopRequester._ConditionData - **DECLARES_PROPERTY** -> gui.shared.utils.requesters.ShopRequester._ConditionData.conditionType (Runtime property descriptor)
- gui.shared.utils.requesters.ShopRequester._ConditionData - **DECLARES_PROPERTY** -> gui.shared.utils.requesters.ShopRequester._ConditionData.value (Runtime property descriptor)
- gui.shared.utils.requesters.ShopRequester._ConditionData - **DECLARES_METHOD** -> gui.shared.utils.requesters.ShopRequester._ConditionData._replace (Runtime class dictionary)
- gui.shared.utils.requesters.ShopRequester._ConditionData - **DECLARES_METHOD** -> gui.shared.utils.requesters.ShopRequester._ConditionData._asdict (Runtime class dictionary)
- gui.shared.utils.requesters.ShopRequester.range - **INHERITS** -> _abcoll.Sequence (Runtime class __bases__)
- gui.shared.utils.requesters.ShopRequester.range - **DECLARES_METHOD** -> gui.shared.utils.requesters.ShopRequester.range.count (Runtime class dictionary)
- gui.shared.utils.requesters.ShopRequester.range - **DECLARES_METHOD** -> gui.shared.utils.requesters.ShopRequester.range.index (Runtime class dictionary)
- gui.shared.utils.requesters.ShopRequester.range - **DECLARES_PROPERTY** -> gui.shared.utils.requesters.ShopRequester.range.stop (Runtime property descriptor)
- gui.shared.utils.requesters.ShopRequester.range - **DECLARES_PROPERTY** -> gui.shared.utils.requesters.ShopRequester.range.start (Runtime property descriptor)
- gui.shared.utils.requesters.ShopRequester.range - **DECLARES_PROPERTY** -> gui.shared.utils.requesters.ShopRequester.range.step (Runtime property descriptor)
- gui.shared.utils.requesters.ShopRequester.range - **DECLARES_METHOD** -> gui.shared.utils.requesters.ShopRequester.range._newrange__getitem_slice (Runtime class dictionary)
- gui.shared.utils.requesters.ShopRequester.ShopRequester - **INHERITS** -> gui.shared.utils.requesters.abstract.AbstractSyncDataRequester (Runtime class __bases__)
- gui.shared.utils.requesters.ShopRequester.ShopRequester - **INHERITS** -> gui.shared.utils.requesters.ShopRequester.ShopCommonStats (Runtime class __bases__)
- gui.shared.utils.requesters.ShopRequester.ShopRequester - **INHERITS** -> skeletons.gui.shared.utils.requesters.IShopRequester (Runtime class __bases__)
- gui.shared.utils.requesters.ShopRequester.ShopRequester - **DECLARES_METHOD** -> gui.shared.utils.requesters.ShopRequester.ShopRequester.isActionOnPremium (Runtime class dictionary)
- gui.shared.utils.requesters.ShopRequester.ShopRequester - **DECLARES_METHOD** -> gui.shared.utils.requesters.ShopRequester.ShopRequester._ShopRequester__applyGoodyToStudyCost (Runtime class dictionary)
- gui.shared.utils.requesters.ShopRequester.ShopRequester - **DECLARES_PROPERTY** -> gui.shared.utils.requesters.ShopRequester.ShopRequester.personalSlotDiscounts (Runtime property descriptor)
- gui.shared.utils.requesters.ShopRequester.ShopRequester - **DECLARES_METHOD** -> gui.shared.utils.requesters.ShopRequester.ShopRequester._ShopRequester__personalDiscountsByTarget (Runtime class dictionary)
- gui.shared.utils.requesters.ShopRequester.ShopRequester - **DECLARES_PROPERTY** -> gui.shared.utils.requesters.ShopRequester.ShopRequester.personalTankmanDiscounts (Runtime property descriptor)
- gui.shared.utils.requesters.ShopRequester.ShopRequester - **DECLARES_METHOD** -> gui.shared.utils.requesters.ShopRequester.ShopRequester.getTankmanCostWithGoodyDiscount (Runtime class dictionary)
- gui.shared.utils.requesters.ShopRequester.ShopRequester - **DECLARES_METHOD** -> gui.shared.utils.requesters.ShopRequester.ShopRequester.getVehicleSlotsItemPrice (Runtime class dictionary)
- gui.shared.utils.requesters.ShopRequester.ShopRequester - **DECLARES_METHOD** -> gui.shared.utils.requesters.ShopRequester.ShopRequester.getVehicleSlotsPrice (Runtime class dictionary)
- gui.shared.utils.requesters.ShopRequester.ShopRequester - **DECLARES_METHOD** -> gui.shared.utils.requesters.ShopRequester.ShopRequester._ShopRequester__getPriceWithDiscount (Runtime class dictionary)
- gui.shared.utils.requesters.ShopRequester.ShopRequester - **DECLARES_METHOD** -> gui.shared.utils.requesters.ShopRequester.ShopRequester._ShopRequester__getDiscountsDescriptionsByTarget (Runtime class dictionary)
- gui.shared.utils.requesters.ShopRequester.ShopRequester - **DECLARES_METHOD** -> gui.shared.utils.requesters.ShopRequester.ShopRequester.customRoleSlotChangeCost (Runtime class dictionary)
- gui.shared.utils.requesters.ShopRequester.ShopRequester - **DECLARES_METHOD** -> gui.shared.utils.requesters.ShopRequester.ShopRequester._requestCache (Runtime class dictionary)
- gui.shared.utils.requesters.ShopRequester.ShopRequester - **DECLARES_PROPERTY** -> gui.shared.utils.requesters.ShopRequester.ShopRequester.personalPremiumPacketsDiscounts (Runtime property descriptor)
- gui.shared.utils.requesters.ShopRequester.ShopRequester - **DECLARES_METHOD** -> gui.shared.utils.requesters.ShopRequester.ShopRequester.clear (Runtime class dictionary)
- gui.shared.utils.requesters.ShopRequester.ShopRequester - **DECLARES_METHOD** -> gui.shared.utils.requesters.ShopRequester.ShopRequester.getPremiumCostWithDiscount (Runtime class dictionary)
- gui.shared.utils.requesters.ShopRequester.ShopRequester - **DECLARES_METHOD** -> gui.shared.utils.requesters.ShopRequester.ShopRequester.getPetCostWithDiscount (Runtime class dictionary)
- gui.shared.utils.requesters.ShopRequester.ShopRequester - **DECLARES_PROPERTY** -> gui.shared.utils.requesters.ShopRequester.ShopRequester.personalVehicleDiscounts (Runtime property descriptor)
- gui.shared.utils.requesters.ShopRequester.ShopRequester - **DECLARES_METHOD** -> gui.shared.utils.requesters.ShopRequester.ShopRequester.getValue (Runtime class dictionary)
- gui.shared.utils.requesters.ShopRequester.ShopRequester - **DECLARES_METHOD** -> gui.shared.utils.requesters.ShopRequester.ShopRequester.getTankmanCostItemPrices (Runtime class dictionary)
- gui.shared.utils.requesters.ShopRequester.ShopRequester - **DECLARES_PROPERTY** -> gui.shared.utils.requesters.ShopRequester.ShopRequester.personalPetDiscounts (Runtime property descriptor)
- gui.shared.utils.requesters.ShopRequester.ShopRequester - **DECLARES_METHOD** -> gui.shared.utils.requesters.ShopRequester.ShopRequester.getVehicleDiscountDescriptions (Runtime class dictionary)
- gui.shared.utils.requesters.ShopRequester.ShopRequester - **DECLARES_METHOD** -> gui.shared.utils.requesters.ShopRequester.ShopRequester._preprocessValidData (Runtime class dictionary)
- gui.shared.utils.requesters.ShopRequester.ShopRequester - **DECLARES_METHOD** -> gui.shared.utils.requesters.ShopRequester.ShopRequester.bestGoody (Runtime class dictionary)
- gui.shared.utils.requesters.ShopRequester.ShopRequester - **DECLARES_METHOD** -> gui.shared.utils.requesters.ShopRequester.ShopRequester._response (Runtime class dictionary)
- gui.shared.utils.requesters.ShopRequester.ShopRequester - **DECLARES_METHOD** -> gui.shared.utils.requesters.ShopRequester.ShopRequester.getPersonalVehicleDiscountPrice (Runtime class dictionary)
- gui.shared.utils.requesters.ShopRequester - **EXPOSES_RUNTIME_INSTANCE** -> BWLogging.BWLogger (Instance found in module global namespace)
- gui.shared.utils.requesters.ShopRequester._TargetData - **INHERITS** -> __builtin__.tuple (Runtime class __bases__)
- gui.shared.utils.requesters.ShopRequester._TargetData - **DECLARES_PROPERTY** -> gui.shared.utils.requesters.ShopRequester._TargetData.targetType (Runtime property descriptor)
- gui.shared.utils.requesters.ShopRequester._TargetData - **DECLARES_METHOD** -> gui.shared.utils.requesters.ShopRequester._TargetData._make (Runtime class dictionary)
- gui.shared.utils.requesters.ShopRequester._TargetData - **DECLARES_PROPERTY** -> gui.shared.utils.requesters.ShopRequester._TargetData.limit (Runtime property descriptor)
- gui.shared.utils.requesters.ShopRequester._TargetData - **DECLARES_METHOD** -> gui.shared.utils.requesters.ShopRequester._TargetData._replace (Runtime class dictionary)
- gui.shared.utils.requesters.ShopRequester._TargetData - **DECLARES_METHOD** -> gui.shared.utils.requesters.ShopRequester._TargetData._asdict (Runtime class dictionary)
- gui.shared.utils.requesters.ShopRequester._TargetData - **DECLARES_PROPERTY** -> gui.shared.utils.requesters.ShopRequester._TargetData.targetValue (Runtime property descriptor)
- gui.shared.utils.requesters.ShopRequester - **IMPORTS** -> typing (Runtime module namespace reference)
- gui.shared.utils.requesters.ShopRequester.IShopRequester - **INHERITS** -> skeletons.gui.shared.utils.requesters.IShopCommonStats (Runtime class __bases__)
- gui.shared.utils.requesters.ShopRequester.IShopRequester - **INHERITS** -> skeletons.gui.shared.utils.requesters.IRequester (Runtime class __bases__)
- gui.shared.utils.requesters.ShopRequester.IShopRequester - **DECLARES_METHOD** -> gui.shared.utils.requesters.ShopRequester.IShopRequester.isActionOnPremium (Runtime class dictionary)
- gui.shared.utils.requesters.ShopRequester.IShopRequester - **DECLARES_METHOD** -> gui.shared.utils.requesters.ShopRequester.IShopRequester.bestGoody (Runtime class dictionary)
- gui.shared.utils.requesters.ShopRequester.IShopRequester - **DECLARES_PROPERTY** -> gui.shared.utils.requesters.ShopRequester.IShopRequester.personalSlotDiscounts (Runtime property descriptor)
- gui.shared.utils.requesters.ShopRequester.IShopRequester - **DECLARES_PROPERTY** -> gui.shared.utils.requesters.ShopRequester.IShopRequester.personalTankmanDiscounts (Runtime property descriptor)
- gui.shared.utils.requesters.ShopRequester.IShopRequester - **DECLARES_METHOD** -> gui.shared.utils.requesters.ShopRequester.IShopRequester.getNotInShopProgressionLvlItems (Runtime class dictionary)
- gui.shared.utils.requesters.ShopRequester.IShopRequester - **DECLARES_METHOD** -> gui.shared.utils.requesters.ShopRequester.IShopRequester.getTankmanCostWithGoodyDiscount (Runtime class dictionary)
- gui.shared.utils.requesters.ShopRequester.IShopRequester - **DECLARES_METHOD** -> gui.shared.utils.requesters.ShopRequester.IShopRequester.getVehicleSlotsItemPrice (Runtime class dictionary)
- gui.shared.utils.requesters.ShopRequester.IShopRequester - **DECLARES_METHOD** -> gui.shared.utils.requesters.ShopRequester.IShopRequester.getPetCostWithDiscount (Runtime class dictionary)
- gui.shared.utils.requesters.ShopRequester.IShopRequester - **DECLARES_METHOD** -> gui.shared.utils.requesters.ShopRequester.IShopRequester.getVehicleDiscountDescriptions (Runtime class dictionary)
- gui.shared.utils.requesters.ShopRequester.IShopRequester - **DECLARES_METHOD** -> gui.shared.utils.requesters.ShopRequester.IShopRequester.customRoleSlotChangeCost (Runtime class dictionary)
- gui.shared.utils.requesters.ShopRequester.IShopRequester - **DECLARES_PROPERTY** -> gui.shared.utils.requesters.ShopRequester.IShopRequester.personalPremiumPacketsDiscounts (Runtime property descriptor)
- gui.shared.utils.requesters.ShopRequester.IShopRequester - **DECLARES_METHOD** -> gui.shared.utils.requesters.ShopRequester.IShopRequester.getPremiumCostWithDiscount (Runtime class dictionary)
- gui.shared.utils.requesters.ShopRequester.IShopRequester - **DECLARES_METHOD** -> gui.shared.utils.requesters.ShopRequester.IShopRequester.getPersonalVehicleDiscountPrice (Runtime class dictionary)
- gui.shared.utils.requesters.ShopRequester.IShopRequester - **DECLARES_PROPERTY** -> gui.shared.utils.requesters.ShopRequester.IShopRequester.personalVehicleDiscounts (Runtime property descriptor)
- gui.shared.utils.requesters.ShopRequester.IShopRequester - **DECLARES_METHOD** -> gui.shared.utils.requesters.ShopRequester.IShopRequester.getTankmanCostItemPrices (Runtime class dictionary)
- gui.shared.utils.requesters.ShopRequester - **IMPORTS** -> BigWorld (Runtime module namespace reference)
- gui.shared.utils.requesters.ShopRequester.map - **INHERITS** -> __builtin__.object (Runtime class __bases__)
- gui.shared.utils.requesters.ShopRequester.map - **DECLARES_METHOD** -> gui.shared.utils.requesters.ShopRequester.map.next (Runtime class dictionary)
- gui.shared.utils.requesters.ShopRequester._ResourceData - **INHERITS** -> __builtin__.tuple (Runtime class __bases__)
- gui.shared.utils.requesters.ShopRequester._ResourceData - **DECLARES_PROPERTY** -> gui.shared.utils.requesters.ShopRequester._ResourceData.isPercentage (Runtime property descriptor)
- gui.shared.utils.requesters.ShopRequester._ResourceData - **DECLARES_METHOD** -> gui.shared.utils.requesters.ShopRequester._ResourceData._replace (Runtime class dictionary)
- gui.shared.utils.requesters.ShopRequester._ResourceData - **DECLARES_PROPERTY** -> gui.shared.utils.requesters.ShopRequester._ResourceData.resourceType (Runtime property descriptor)
- gui.shared.utils.requesters.ShopRequester._ResourceData - **DECLARES_PROPERTY** -> gui.shared.utils.requesters.ShopRequester._ResourceData.value (Runtime property descriptor)
- gui.shared.utils.requesters.ShopRequester._ResourceData - **DECLARES_METHOD** -> gui.shared.utils.requesters.ShopRequester._ResourceData._make (Runtime class dictionary)
- gui.shared.utils.requesters.ShopRequester._ResourceData - **DECLARES_METHOD** -> gui.shared.utils.requesters.ShopRequester._ResourceData._asdict (Runtime class dictionary)
- gui.shared.utils.requesters.ShopRequester._NamedGoodieData - **INHERITS** -> goodies.goodie_helpers.GoodieData (Runtime class __bases__)
- gui.shared.utils.requesters.ShopRequester._NamedGoodieData - **DECLARES_METHOD** -> gui.shared.utils.requesters.ShopRequester._NamedGoodieData.getTargetValue (Runtime class dictionary)
- gui.shared.utils.requesters.ShopRequester - **IMPORTS** -> logging (Runtime module namespace reference)
- gui.shared.utils.requesters.ShopRequester.Money - **INHERITS** -> __builtin__.object (Runtime class __bases__)
- gui.shared.utils.requesters.ShopRequester.Money - **DECLARES_PROPERTY** -> gui.shared.utils.requesters.ShopRequester.Money.gold (Runtime property descriptor)
- gui.shared.utils.requesters.ShopRequester.Money - **DECLARES_METHOD** -> gui.shared.utils.requesters.ShopRequester.Money.getShortage (Runtime class dictionary)
- gui.shared.utils.requesters.ShopRequester.Money - **DECLARES_METHOD** -> gui.shared.utils.requesters.ShopRequester.Money.replace (Runtime class dictionary)
- gui.shared.utils.requesters.ShopRequester.Money - **DECLARES_METHOD** -> gui.shared.utils.requesters.ShopRequester.Money._setValue (Runtime class dictionary)
- gui.shared.utils.requesters.ShopRequester.Money - **DECLARES_METHOD** -> gui.shared.utils.requesters.ShopRequester.Money.apply (Runtime class dictionary)
- gui.shared.utils.requesters.ShopRequester.Money - **DECLARES_PROPERTY** -> gui.shared.utils.requesters.ShopRequester.Money.eventCoin (Runtime property descriptor)
- gui.shared.utils.requesters.ShopRequester.Money - **DECLARES_PROPERTY** -> gui.shared.utils.requesters.ShopRequester.Money.equipCoin (Runtime property descriptor)
- gui.shared.utils.requesters.ShopRequester.Money - **DECLARES_METHOD** -> gui.shared.utils.requesters.ShopRequester.Money.iterallitems (Runtime class dictionary)
- gui.shared.utils.requesters.ShopRequester.Money - **DECLARES_METHOD** -> gui.shared.utils.requesters.ShopRequester.Money.getNegative (Runtime class dictionary)
- gui.shared.utils.requesters.ShopRequester.Money - **DECLARES_METHOD** -> gui.shared.utils.requesters.ShopRequester.Money.toMoneyTuple (Runtime class dictionary)
- gui.shared.utils.requesters.ShopRequester.Money - **DECLARES_METHOD** -> gui.shared.utils.requesters.ShopRequester.Money.hasMoney (Runtime class dictionary)
- gui.shared.utils.requesters.ShopRequester.Money - **DECLARES_METHOD** -> gui.shared.utils.requesters.ShopRequester.Money.get (Runtime class dictionary)
- gui.shared.utils.requesters.ShopRequester.Money - **DECLARES_PROPERTY** -> gui.shared.utils.requesters.ShopRequester.Money.bpcoin (Runtime property descriptor)
- gui.shared.utils.requesters.ShopRequester.Money - **DECLARES_METHOD** -> gui.shared.utils.requesters.ShopRequester.Money.replaceAll (Runtime class dictionary)
- gui.shared.utils.requesters.ShopRequester.Money - **DECLARES_METHOD** -> gui.shared.utils.requesters.ShopRequester.Money.iteritems (Runtime class dictionary)
- gui.shared.utils.requesters.ShopRequester.Money - **DECLARES_METHOD** -> gui.shared.utils.requesters.ShopRequester.Money.copy (Runtime class dictionary)
- gui.shared.utils.requesters.ShopRequester.Money - **DECLARES_PROPERTY** -> gui.shared.utils.requesters.ShopRequester.Money.crystal (Runtime property descriptor)
- gui.shared.utils.requesters.ShopRequester.Money - **DECLARES_METHOD** -> gui.shared.utils.requesters.ShopRequester.Money._Money__getCurrenciesIterator (Runtime class dictionary)
- gui.shared.utils.requesters.ShopRequester.Money - **DECLARES_METHOD** -> gui.shared.utils.requesters.ShopRequester.Money.getPositive (Runtime class dictionary)
- gui.shared.utils.requesters.ShopRequester.Money - **DECLARES_METHOD** -> gui.shared.utils.requesters.ShopRequester.Money.toAbs (Runtime class dictionary)
- gui.shared.utils.requesters.ShopRequester.Money - **DECLARES_METHOD** -> gui.shared.utils.requesters.ShopRequester.Money.getCurrency (Runtime class dictionary)
- gui.shared.utils.requesters.ShopRequester.Money - **DECLARES_METHOD** -> gui.shared.utils.requesters.ShopRequester.Money.isDefined (Runtime class dictionary)
- gui.shared.utils.requesters.ShopRequester.Money - **DECLARES_METHOD** -> gui.shared.utils.requesters.ShopRequester.Money.makeFromMoneyTuple (Runtime class dictionary)
- gui.shared.utils.requesters.ShopRequester.Money - **DECLARES_METHOD** -> gui.shared.utils.requesters.ShopRequester.Money.makeMoney (Runtime class dictionary)
- gui.shared.utils.requesters.ShopRequester.Money - **DECLARES_METHOD** -> gui.shared.utils.requesters.ShopRequester.Money.isCompound (Runtime class dictionary)
- gui.shared.utils.requesters.ShopRequester.Money - **DECLARES_METHOD** -> gui.shared.utils.requesters.ShopRequester.Money.extractMoneyDict (Runtime class dictionary)
- gui.shared.utils.requesters.ShopRequester.Money - **DECLARES_METHOD** -> gui.shared.utils.requesters.ShopRequester.Money._Money__convert (Runtime class dictionary)
- gui.shared.utils.requesters.ShopRequester.Money - **DECLARES_METHOD** -> gui.shared.utils.requesters.ShopRequester.Money.isSet (Runtime class dictionary)
- gui.shared.utils.requesters.ShopRequester.Money - **DECLARES_PROPERTY** -> gui.shared.utils.requesters.ShopRequester.Money.currencies (Runtime property descriptor)
- gui.shared.utils.requesters.ShopRequester.Money - **DECLARES_METHOD** -> gui.shared.utils.requesters.ShopRequester.Money.exchange (Runtime class dictionary)
- gui.shared.utils.requesters.ShopRequester.Money - **DECLARES_METHOD** -> gui.shared.utils.requesters.ShopRequester.Money.makeFrom (Runtime class dictionary)
- gui.shared.utils.requesters.ShopRequester.Money - **DECLARES_METHOD** -> gui.shared.utils.requesters.ShopRequester.Money.isCurrencyDefined (Runtime class dictionary)
- gui.shared.utils.requesters.ShopRequester.Money - **DECLARES_METHOD** -> gui.shared.utils.requesters.ShopRequester.Money._copy (Runtime class dictionary)
- gui.shared.utils.requesters.ShopRequester.Money - **DECLARES_METHOD** -> gui.shared.utils.requesters.ShopRequester.Money.toNonNegative (Runtime class dictionary)
- gui.shared.utils.requesters.ShopRequester.Money - **DECLARES_METHOD** -> gui.shared.utils.requesters.ShopRequester.Money.toDictsList (Runtime class dictionary)
- gui.shared.utils.requesters.ShopRequester.Money - **DECLARES_METHOD** -> gui.shared.utils.requesters.ShopRequester.Money.toSignDict (Runtime class dictionary)
- gui.shared.utils.requesters.ShopRequester.Money - **DECLARES_METHOD** -> gui.shared.utils.requesters.ShopRequester.Money.getSetCurrencies (Runtime class dictionary)
- gui.shared.utils.requesters.ShopRequester.Money - **DECLARES_PROPERTY** -> gui.shared.utils.requesters.ShopRequester.Money.credits (Runtime property descriptor)
- gui.shared.utils.requesters.ShopRequester.Money - **DECLARES_METHOD** -> gui.shared.utils.requesters.ShopRequester.Money.items (Runtime class dictionary)
- gui.shared.utils.requesters.ShopRequester.Money - **DECLARES_METHOD** -> gui.shared.utils.requesters.ShopRequester.Money.toDict (Runtime class dictionary)
- gui.shared.utils.requesters.ShopRequester.Money - **DECLARES_METHOD** -> gui.shared.utils.requesters.ShopRequester.Money.getSignValue (Runtime class dictionary)
- gui.shared.utils.requesters.ShopRequester.AbstractSyncDataRequester - **INHERITS** -> gui.shared.utils.requesters.abstract.AbstractRequester (Runtime class __bases__)
- gui.shared.utils.requesters.ShopRequester.AbstractSyncDataRequester - **DECLARES_METHOD** -> gui.shared.utils.requesters.ShopRequester.AbstractSyncDataRequester.getCacheValue (Runtime class dictionary)
- gui.shared.utils.requesters.ShopRequester.AbstractSyncDataRequester - **DECLARES_METHOD** -> gui.shared.utils.requesters.ShopRequester.AbstractSyncDataRequester.getCacheValueByPath (Runtime class dictionary)
- gui.shared.utils.requesters.ShopRequester.AbstractSyncDataRequester - **DECLARES_METHOD** -> gui.shared.utils.requesters.ShopRequester.AbstractSyncDataRequester._preprocessValidData (Runtime class dictionary)
- gui.shared.utils.requesters.ShopRequester.AbstractSyncDataRequester - **DECLARES_METHOD** -> gui.shared.utils.requesters.ShopRequester.AbstractSyncDataRequester._getDefaultDataValue (Runtime class dictionary)
- gui.shared.utils.requesters.ShopRequester - **IMPORTS** -> weakref (Runtime module namespace reference)
- gui.shared.utils.requesters.ShopRequester.Currency - **INHERITS** -> shared_utils.CONST_CONTAINER (Runtime class __bases__)
- gui.shared.utils.requesters.ShopRequester.Currency - **DECLARES_METHOD** -> gui.shared.utils.requesters.ShopRequester.Currency.currencyExternalName (Runtime class dictionary)
- gui.shared.utils.requesters.ShopRequester.Currency - **DECLARES_METHOD** -> gui.shared.utils.requesters.ShopRequester.Currency.currencyInternalName (Runtime class dictionary)
- gui.shared.utils.requesters.ShopRequester.Currency - **DECLARES_METHOD** -> gui.shared.utils.requesters.ShopRequester.Currency.convertExternal (Runtime class dictionary)
- gui.shared.utils.requesters.ShopRequester.IShopCommonStats - **INHERITS** -> __builtin__.object (Runtime class __bases__)
- gui.shared.utils.requesters.ShopRequester.IShopCommonStats - **DECLARES_PROPERTY** -> gui.shared.utils.requesters.ShopRequester.IShopCommonStats.camouflageCost (Runtime property descriptor)
- gui.shared.utils.requesters.ShopRequester.IShopCommonStats - **DECLARES_PROPERTY** -> gui.shared.utils.requesters.ShopRequester.IShopCommonStats.berthsPrices (Runtime property descriptor)
- gui.shared.utils.requesters.ShopRequester.IShopCommonStats - **DECLARES_PROPERTY** -> gui.shared.utils.requesters.ShopRequester.IShopCommonStats.paidTrophyUpgradedRemovalCost (Runtime property descriptor)
- gui.shared.utils.requesters.ShopRequester.IShopCommonStats - **DECLARES_METHOD** -> gui.shared.utils.requesters.ShopRequester.IShopCommonStats.getPremiumPacketCost (Runtime class dictionary)
- gui.shared.utils.requesters.ShopRequester.IShopCommonStats - **DECLARES_PROPERTY** -> gui.shared.utils.requesters.ShopRequester.IShopCommonStats.freeXPConversion (Runtime property descriptor)
- gui.shared.utils.requesters.ShopRequester.IShopCommonStats - **DECLARES_METHOD** -> gui.shared.utils.requesters.ShopRequester.IShopCommonStats.getVehicleSlotsPrice (Runtime class dictionary)
- gui.shared.utils.requesters.ShopRequester.IShopCommonStats - **DECLARES_METHOD** -> gui.shared.utils.requesters.ShopRequester.IShopCommonStats.getBattlePassCost (Runtime class dictionary)
- gui.shared.utils.requesters.ShopRequester.IShopCommonStats - **DECLARES_METHOD** -> gui.shared.utils.requesters.ShopRequester.IShopCommonStats.getBoosterPricesTuple (Runtime class dictionary)
- gui.shared.utils.requesters.ShopRequester.IShopCommonStats - **DECLARES_PROPERTY** -> gui.shared.utils.requesters.ShopRequester.IShopCommonStats.premiumCost (Runtime property descriptor)
- gui.shared.utils.requesters.ShopRequester.IShopCommonStats - **DECLARES_METHOD** -> gui.shared.utils.requesters.ShopRequester.IShopCommonStats.getGoodiesByVariety (Runtime class dictionary)
- gui.shared.utils.requesters.ShopRequester.IShopCommonStats - **DECLARES_PROPERTY** -> gui.shared.utils.requesters.ShopRequester.IShopCommonStats.winXPFactorMode (Runtime property descriptor)
- gui.shared.utils.requesters.ShopRequester.IShopCommonStats - **DECLARES_METHOD** -> gui.shared.utils.requesters.ShopRequester.IShopCommonStats.getBoosterPrices (Runtime class dictionary)
- gui.shared.utils.requesters.ShopRequester.IShopCommonStats - **DECLARES_PROPERTY** -> gui.shared.utils.requesters.ShopRequester.IShopCommonStats.sellPriceModif (Runtime property descriptor)
- gui.shared.utils.requesters.ShopRequester.IShopCommonStats - **DECLARES_PROPERTY** -> gui.shared.utils.requesters.ShopRequester.IShopCommonStats.tankmanCost (Runtime property descriptor)
- gui.shared.utils.requesters.ShopRequester.IShopCommonStats - **DECLARES_METHOD** -> gui.shared.utils.requesters.ShopRequester.IShopCommonStats.getVehCamouflagePriceFactor (Runtime class dictionary)
- gui.shared.utils.requesters.ShopRequester.IShopCommonStats - **DECLARES_PROPERTY** -> gui.shared.utils.requesters.ShopRequester.IShopCommonStats.tankman (Runtime property descriptor)
- gui.shared.utils.requesters.ShopRequester.IShopCommonStats - **DECLARES_METHOD** -> gui.shared.utils.requesters.ShopRequester.IShopCommonStats.getBattlePassLevelCost (Runtime class dictionary)
- gui.shared.utils.requesters.ShopRequester.IShopCommonStats - **DECLARES_PROPERTY** -> gui.shared.utils.requesters.ShopRequester.IShopCommonStats.exchangeRate (Runtime property descriptor)
- gui.shared.utils.requesters.ShopRequester.IShopCommonStats - **DECLARES_METHOD** -> gui.shared.utils.requesters.ShopRequester.IShopCommonStats.getCamouflagesHiddens (Runtime class dictionary)
- gui.shared.utils.requesters.ShopRequester.IShopCommonStats - **DECLARES_METHOD** -> gui.shared.utils.requesters.ShopRequester.IShopCommonStats.getCamouflagesPriceFactors (Runtime class dictionary)
- gui.shared.utils.requesters.ShopRequester.IShopCommonStats - **DECLARES_PROPERTY** -> gui.shared.utils.requesters.ShopRequester.IShopCommonStats.paidRemovalCost (Runtime property descriptor)
- gui.shared.utils.requesters.ShopRequester.IShopCommonStats - **DECLARES_PROPERTY** -> gui.shared.utils.requesters.ShopRequester.IShopCommonStats.dailyXPFactor (Runtime property descriptor)
- gui.shared.utils.requesters.ShopRequester.IShopCommonStats - **DECLARES_PROPERTY** -> gui.shared.utils.requesters.ShopRequester.IShopCommonStats.paidDeluxeRemovalCost (Runtime property descriptor)
- gui.shared.utils.requesters.ShopRequester.IShopCommonStats - **DECLARES_PROPERTY** -> gui.shared.utils.requesters.ShopRequester.IShopCommonStats.changeRoleCost (Runtime property descriptor)
- gui.shared.utils.requesters.ShopRequester.IShopCommonStats - **DECLARES_PROPERTY** -> gui.shared.utils.requesters.ShopRequester.IShopCommonStats.isEnabledBuyingGoldShellsForCredits (Runtime property descriptor)
- gui.shared.utils.requesters.ShopRequester.IShopCommonStats - **DECLARES_PROPERTY** -> gui.shared.utils.requesters.ShopRequester.IShopCommonStats.slotsPrices (Runtime property descriptor)
- gui.shared.utils.requesters.ShopRequester.IShopCommonStats - **DECLARES_PROPERTY** -> gui.shared.utils.requesters.ShopRequester.IShopCommonStats.mentoringLicenses (Runtime property descriptor)
- gui.shared.utils.requesters.ShopRequester.IShopCommonStats - **DECLARES_PROPERTY** -> gui.shared.utils.requesters.ShopRequester.IShopCommonStats.dropSkillsCost (Runtime property descriptor)
- gui.shared.utils.requesters.ShopRequester.IShopCommonStats - **DECLARES_METHOD** -> gui.shared.utils.requesters.ShopRequester.IShopCommonStats.getHiddenBoosters (Runtime class dictionary)
- gui.shared.utils.requesters.ShopRequester.IShopCommonStats - **DECLARES_PROPERTY** -> gui.shared.utils.requesters.ShopRequester.IShopCommonStats.isEnabledBuyingGoldEqsForCredits (Runtime property descriptor)
- gui.shared.utils.requesters.ShopRequester.IShopCommonStats - **DECLARES_METHOD** -> gui.shared.utils.requesters.ShopRequester.IShopCommonStats.getPaidModernizedRemovalCost (Runtime class dictionary)
- gui.shared.utils.requesters.ShopRequester.IShopCommonStats - **DECLARES_METHOD** -> gui.shared.utils.requesters.ShopRequester.IShopCommonStats.getAchievementReward (Runtime class dictionary)
- gui.shared.utils.requesters.ShopRequester.IShopCommonStats - **DECLARES_PROPERTY** -> gui.shared.utils.requesters.ShopRequester.IShopCommonStats.recertificationForms (Runtime property descriptor)
- gui.shared.utils.requesters.ShopRequester.IShopCommonStats - **DECLARES_PROPERTY** -> gui.shared.utils.requesters.ShopRequester.IShopCommonStats.playerEmblemCost (Runtime property descriptor)
- gui.shared.utils.requesters.ShopRequester.IShopCommonStats - **DECLARES_PROPERTY** -> gui.shared.utils.requesters.ShopRequester.IShopCommonStats.goodies (Runtime property descriptor)
- gui.shared.utils.requesters.ShopRequester.IShopCommonStats - **DECLARES_METHOD** -> gui.shared.utils.requesters.ShopRequester.IShopCommonStats.getItemPrice (Runtime class dictionary)
- gui.shared.utils.requesters.ShopRequester.IShopCommonStats - **DECLARES_METHOD** -> gui.shared.utils.requesters.ShopRequester.IShopCommonStats.getVehicleRentPrices (Runtime class dictionary)
- gui.shared.utils.requesters.ShopRequester.IShopCommonStats - **DECLARES_METHOD** -> gui.shared.utils.requesters.ShopRequester.IShopCommonStats.getTankmanBerthPrice (Runtime class dictionary)
- gui.shared.utils.requesters.ShopRequester.IShopCommonStats - **DECLARES_METHOD** -> gui.shared.utils.requesters.ShopRequester.IShopCommonStats.getNotToBuyVehicles (Runtime class dictionary)
- gui.shared.utils.requesters.ShopRequester.IShopCommonStats - **DECLARES_METHOD** -> gui.shared.utils.requesters.ShopRequester.IShopCommonStats.getGoodieByID (Runtime class dictionary)
- gui.shared.utils.requesters.ShopRequester.IShopCommonStats - **DECLARES_PROPERTY** -> gui.shared.utils.requesters.ShopRequester.IShopCommonStats.crystalExchangeRate (Runtime property descriptor)
- gui.shared.utils.requesters.ShopRequester.IShopCommonStats - **DECLARES_METHOD** -> gui.shared.utils.requesters.ShopRequester.IShopCommonStats.getPrices (Runtime class dictionary)
- gui.shared.utils.requesters.ShopRequester.IShopCommonStats - **DECLARES_METHOD** -> gui.shared.utils.requesters.ShopRequester.IShopCommonStats.getInscriptionsGroupHiddens (Runtime class dictionary)
- gui.shared.utils.requesters.ShopRequester.IShopCommonStats - **DECLARES_PROPERTY** -> gui.shared.utils.requesters.ShopRequester.IShopCommonStats.discounts (Runtime property descriptor)
- gui.shared.utils.requesters.ShopRequester.IShopCommonStats - **DECLARES_METHOD** -> gui.shared.utils.requesters.ShopRequester.IShopCommonStats.getVehiclesSellPriceFactors (Runtime class dictionary)
- gui.shared.utils.requesters.ShopRequester.IShopCommonStats - **DECLARES_METHOD** -> gui.shared.utils.requesters.ShopRequester.IShopCommonStats.getInscriptionsGroupPriceFactors (Runtime class dictionary)
- gui.shared.utils.requesters.ShopRequester.IShopCommonStats - **DECLARES_PROPERTY** -> gui.shared.utils.requesters.ShopRequester.IShopCommonStats.exchangeRateForShellsAndEqs (Runtime property descriptor)
- gui.shared.utils.requesters.ShopRequester.IShopCommonStats - **DECLARES_PROPERTY** -> gui.shared.utils.requesters.ShopRequester.IShopCommonStats.revision (Runtime property descriptor)
- gui.shared.utils.requesters.ShopRequester.IShopCommonStats - **DECLARES_PROPERTY** -> gui.shared.utils.requesters.ShopRequester.IShopCommonStats.demountKits (Runtime property descriptor)
- gui.shared.utils.requesters.ShopRequester.IShopCommonStats - **DECLARES_PROPERTY** -> gui.shared.utils.requesters.ShopRequester.IShopCommonStats.freeXPToTManXPRate (Runtime property descriptor)
- gui.shared.utils.requesters.ShopRequester.IShopCommonStats - **DECLARES_METHOD** -> gui.shared.utils.requesters.ShopRequester.IShopCommonStats.getEmblemsGroupPriceFactors (Runtime class dictionary)
- gui.shared.utils.requesters.ShopRequester.IShopCommonStats - **DECLARES_METHOD** -> gui.shared.utils.requesters.ShopRequester.IShopCommonStats.getCamouflageCost (Runtime class dictionary)
- gui.shared.utils.requesters.ShopRequester.IShopCommonStats - **DECLARES_METHOD** -> gui.shared.utils.requesters.ShopRequester.IShopCommonStats.getHiddens (Runtime class dictionary)
- gui.shared.utils.requesters.ShopRequester.IShopCommonStats - **DECLARES_METHOD** -> gui.shared.utils.requesters.ShopRequester.IShopCommonStats.getOperationPrices (Runtime class dictionary)
- gui.shared.utils.requesters.ShopRequester.IShopCommonStats - **DECLARES_METHOD** -> gui.shared.utils.requesters.ShopRequester.IShopCommonStats.sellPriceModifiers (Runtime class dictionary)
- gui.shared.utils.requesters.ShopRequester.IShopCommonStats - **DECLARES_METHOD** -> gui.shared.utils.requesters.ShopRequester.IShopCommonStats.getEmblemCost (Runtime class dictionary)
- gui.shared.utils.requesters.ShopRequester.IShopCommonStats - **DECLARES_METHOD** -> gui.shared.utils.requesters.ShopRequester.IShopCommonStats.getItem (Runtime class dictionary)
- gui.shared.utils.requesters.ShopRequester.IShopCommonStats - **DECLARES_PROPERTY** -> gui.shared.utils.requesters.ShopRequester.IShopCommonStats.paidTrophyBasicRemovalCost (Runtime property descriptor)
- gui.shared.utils.requesters.ShopRequester.IShopCommonStats - **DECLARES_METHOD** -> gui.shared.utils.requesters.ShopRequester.IShopCommonStats.getVehiclesForGold (Runtime class dictionary)
- gui.shared.utils.requesters.ShopRequester.IShopCommonStats - **DECLARES_METHOD** -> gui.shared.utils.requesters.ShopRequester.IShopCommonStats.getInscriptionCost (Runtime class dictionary)
- gui.shared.utils.requesters.ShopRequester.IShopCommonStats - **DECLARES_METHOD** -> gui.shared.utils.requesters.ShopRequester.IShopCommonStats.getGoodiesData (Runtime class dictionary)
- gui.shared.utils.requesters.ShopRequester.IShopCommonStats - **DECLARES_METHOD** -> gui.shared.utils.requesters.ShopRequester.IShopCommonStats.getEmblemsGroupHiddens (Runtime class dictionary)
- gui.shared.utils.requesters.ShopRequester.IShopCommonStats - **DECLARES_PROPERTY** -> gui.shared.utils.requesters.ShopRequester.IShopCommonStats.vehiclesRestoreConfig (Runtime property descriptor)
- gui.shared.utils.requesters.ShopRequester.IShopCommonStats - **DECLARES_PROPERTY** -> gui.shared.utils.requesters.ShopRequester.IShopCommonStats.boosters (Runtime property descriptor)
- gui.shared.utils.requesters.ShopRequester.IShopCommonStats - **DECLARES_METHOD** -> gui.shared.utils.requesters.ShopRequester.IShopCommonStats.getItemsData (Runtime class dictionary)
- gui.shared.utils.requesters.ShopRequester.IShopCommonStats - **DECLARES_PROPERTY** -> gui.shared.utils.requesters.ShopRequester.IShopCommonStats.tankmenRestoreConfig (Runtime property descriptor)
- gui.shared.utils.requesters.ShopRequester.IShopCommonStats - **DECLARES_PROPERTY** -> gui.shared.utils.requesters.ShopRequester.IShopCommonStats.playerInscriptionCost (Runtime property descriptor)
- gui.shared.utils.requesters.ShopRequester.DefaultShopRequester - **INHERITS** -> gui.shared.utils.requesters.ShopRequester.ShopCommonStats (Runtime class __bases__)
- gui.shared.utils.requesters.ShopRequester.DefaultShopRequester - **DECLARES_PROPERTY** -> gui.shared.utils.requesters.ShopRequester.DefaultShopRequester.camouflageCost (Runtime property descriptor)
- gui.shared.utils.requesters.ShopRequester.DefaultShopRequester - **DECLARES_PROPERTY** -> gui.shared.utils.requesters.ShopRequester.DefaultShopRequester.goodies (Runtime property descriptor)
- gui.shared.utils.requesters.ShopRequester.DefaultShopRequester - **DECLARES_METHOD** -> gui.shared.utils.requesters.ShopRequester.DefaultShopRequester.getItemPrice (Runtime class dictionary)
- gui.shared.utils.requesters.ShopRequester.DefaultShopRequester - **DECLARES_PROPERTY** -> gui.shared.utils.requesters.ShopRequester.DefaultShopRequester.paidDeluxeRemovalCost (Runtime property descriptor)
- gui.shared.utils.requesters.ShopRequester.DefaultShopRequester - **DECLARES_PROPERTY** -> gui.shared.utils.requesters.ShopRequester.DefaultShopRequester.berthsPrices (Runtime property descriptor)
- gui.shared.utils.requesters.ShopRequester.DefaultShopRequester - **DECLARES_PROPERTY** -> gui.shared.utils.requesters.ShopRequester.DefaultShopRequester.paidTrophyUpgradedRemovalCost (Runtime property descriptor)
- gui.shared.utils.requesters.ShopRequester.DefaultShopRequester - **DECLARES_METHOD** -> gui.shared.utils.requesters.ShopRequester.DefaultShopRequester.getVehicleRentPrices (Runtime class dictionary)
- gui.shared.utils.requesters.ShopRequester.DefaultShopRequester - **DECLARES_PROPERTY** -> gui.shared.utils.requesters.ShopRequester.DefaultShopRequester.freeXPConversion (Runtime property descriptor)
- gui.shared.utils.requesters.ShopRequester.DefaultShopRequester - **DECLARES_METHOD** -> gui.shared.utils.requesters.ShopRequester.DefaultShopRequester.getNotToBuyVehicles (Runtime class dictionary)
- gui.shared.utils.requesters.ShopRequester.DefaultShopRequester - **DECLARES_PROPERTY** -> gui.shared.utils.requesters.ShopRequester.DefaultShopRequester.playerEmblemCost (Runtime property descriptor)
- gui.shared.utils.requesters.ShopRequester.DefaultShopRequester - **DECLARES_METHOD** -> gui.shared.utils.requesters.ShopRequester.DefaultShopRequester.getBattlePassCost (Runtime class dictionary)
- gui.shared.utils.requesters.ShopRequester.DefaultShopRequester - **DECLARES_METHOD** -> gui.shared.utils.requesters.ShopRequester.DefaultShopRequester.getBoosterPricesTuple (Runtime class dictionary)
- gui.shared.utils.requesters.ShopRequester.DefaultShopRequester - **DECLARES_PROPERTY** -> gui.shared.utils.requesters.ShopRequester.DefaultShopRequester.premiumCost (Runtime property descriptor)
- gui.shared.utils.requesters.ShopRequester.DefaultShopRequester - **DECLARES_METHOD** -> gui.shared.utils.requesters.ShopRequester.DefaultShopRequester.getPrices (Runtime class dictionary)
- gui.shared.utils.requesters.ShopRequester.DefaultShopRequester - **DECLARES_PROPERTY** -> gui.shared.utils.requesters.ShopRequester.DefaultShopRequester.winXPFactorMode (Runtime property descriptor)
- gui.shared.utils.requesters.ShopRequester.DefaultShopRequester - **DECLARES_METHOD** -> gui.shared.utils.requesters.ShopRequester.DefaultShopRequester.getBoosterPrices (Runtime class dictionary)
- gui.shared.utils.requesters.ShopRequester.DefaultShopRequester - **DECLARES_METHOD** -> gui.shared.utils.requesters.ShopRequester.DefaultShopRequester.getInscriptionsGroupHiddens (Runtime class dictionary)
- gui.shared.utils.requesters.ShopRequester.DefaultShopRequester - **DECLARES_PROPERTY** -> gui.shared.utils.requesters.ShopRequester.DefaultShopRequester.sellPriceModif (Runtime property descriptor)
- gui.shared.utils.requesters.ShopRequester.DefaultShopRequester - **DECLARES_METHOD** -> gui.shared.utils.requesters.ShopRequester.DefaultShopRequester.getVehiclesSellPriceFactors (Runtime class dictionary)
- gui.shared.utils.requesters.ShopRequester.DefaultShopRequester - **DECLARES_METHOD** -> gui.shared.utils.requesters.ShopRequester.DefaultShopRequester.getInscriptionsGroupPriceFactors (Runtime class dictionary)
- gui.shared.utils.requesters.ShopRequester.DefaultShopRequester - **DECLARES_PROPERTY** -> gui.shared.utils.requesters.ShopRequester.DefaultShopRequester.tankmanCost (Runtime property descriptor)
- gui.shared.utils.requesters.ShopRequester.DefaultShopRequester - **DECLARES_METHOD** -> gui.shared.utils.requesters.ShopRequester.DefaultShopRequester.getVehCamouflagePriceFactor (Runtime class dictionary)
- gui.shared.utils.requesters.ShopRequester.DefaultShopRequester - **DECLARES_PROPERTY** -> gui.shared.utils.requesters.ShopRequester.DefaultShopRequester.tankman (Runtime property descriptor)
- gui.shared.utils.requesters.ShopRequester.DefaultShopRequester - **DECLARES_METHOD** -> gui.shared.utils.requesters.ShopRequester.DefaultShopRequester.getBattlePassLevelCost (Runtime class dictionary)
- gui.shared.utils.requesters.ShopRequester.DefaultShopRequester - **DECLARES_PROPERTY** -> gui.shared.utils.requesters.ShopRequester.DefaultShopRequester.revision (Runtime property descriptor)
- gui.shared.utils.requesters.ShopRequester.DefaultShopRequester - **DECLARES_METHOD** -> gui.shared.utils.requesters.ShopRequester.DefaultShopRequester.getOperationPrices (Runtime class dictionary)
- gui.shared.utils.requesters.ShopRequester.DefaultShopRequester - **DECLARES_METHOD** -> gui.shared.utils.requesters.ShopRequester.DefaultShopRequester.getEmblemsGroupPriceFactors (Runtime class dictionary)
- gui.shared.utils.requesters.ShopRequester.DefaultShopRequester - **DECLARES_PROPERTY** -> gui.shared.utils.requesters.ShopRequester.DefaultShopRequester.freeXPToTManXPRate (Runtime property descriptor)
- gui.shared.utils.requesters.ShopRequester.DefaultShopRequester - **DECLARES_PROPERTY** -> gui.shared.utils.requesters.ShopRequester.DefaultShopRequester.exchangeRate (Runtime property descriptor)
- gui.shared.utils.requesters.ShopRequester.DefaultShopRequester - **DECLARES_METHOD** -> gui.shared.utils.requesters.ShopRequester.DefaultShopRequester.getCamouflagesHiddens (Runtime class dictionary)
- gui.shared.utils.requesters.ShopRequester.DefaultShopRequester - **DECLARES_METHOD** -> gui.shared.utils.requesters.ShopRequester.DefaultShopRequester.update (Runtime class dictionary)
- gui.shared.utils.requesters.ShopRequester.DefaultShopRequester - **DECLARES_METHOD** -> gui.shared.utils.requesters.ShopRequester.DefaultShopRequester.getCamouflagesPriceFactors (Runtime class dictionary)
- gui.shared.utils.requesters.ShopRequester.DefaultShopRequester - **DECLARES_PROPERTY** -> gui.shared.utils.requesters.ShopRequester.DefaultShopRequester.exchangeRateForShellsAndEqs (Runtime property descriptor)
- gui.shared.utils.requesters.ShopRequester.DefaultShopRequester - **DECLARES_PROPERTY** -> gui.shared.utils.requesters.ShopRequester.DefaultShopRequester.paidRemovalCost (Runtime property descriptor)
- gui.shared.utils.requesters.ShopRequester.DefaultShopRequester - **DECLARES_PROPERTY** -> gui.shared.utils.requesters.ShopRequester.DefaultShopRequester.dailyXPFactor (Runtime property descriptor)
- gui.shared.utils.requesters.ShopRequester.DefaultShopRequester - **DECLARES_PROPERTY** -> gui.shared.utils.requesters.ShopRequester.DefaultShopRequester.paidTrophyBasicRemovalCost (Runtime property descriptor)
- gui.shared.utils.requesters.ShopRequester.DefaultShopRequester - **DECLARES_METHOD** -> gui.shared.utils.requesters.ShopRequester.DefaultShopRequester.getHiddens (Runtime class dictionary)
- gui.shared.utils.requesters.ShopRequester.DefaultShopRequester - **DECLARES_METHOD** -> gui.shared.utils.requesters.ShopRequester.DefaultShopRequester.getVehiclesForGold (Runtime class dictionary)
- gui.shared.utils.requesters.ShopRequester.DefaultShopRequester - **DECLARES_PROPERTY** -> gui.shared.utils.requesters.ShopRequester.DefaultShopRequester.changeRoleCost (Runtime property descriptor)
- gui.shared.utils.requesters.ShopRequester.DefaultShopRequester - **DECLARES_PROPERTY** -> gui.shared.utils.requesters.ShopRequester.DefaultShopRequester.isEnabledBuyingGoldShellsForCredits (Runtime property descriptor)
- gui.shared.utils.requesters.ShopRequester.DefaultShopRequester - **DECLARES_METHOD** -> gui.shared.utils.requesters.ShopRequester.DefaultShopRequester.clear (Runtime class dictionary)
- gui.shared.utils.requesters.ShopRequester.DefaultShopRequester - **DECLARES_METHOD** -> gui.shared.utils.requesters.ShopRequester.DefaultShopRequester.getGoodiesData (Runtime class dictionary)
- gui.shared.utils.requesters.ShopRequester.DefaultShopRequester - **DECLARES_METHOD** -> gui.shared.utils.requesters.ShopRequester.DefaultShopRequester.getEmblemsGroupHiddens (Runtime class dictionary)
- gui.shared.utils.requesters.ShopRequester.DefaultShopRequester - **DECLARES_PROPERTY** -> gui.shared.utils.requesters.ShopRequester.DefaultShopRequester.slotsPrices (Runtime property descriptor)
- gui.shared.utils.requesters.ShopRequester.DefaultShopRequester - **DECLARES_METHOD** -> gui.shared.utils.requesters.ShopRequester.DefaultShopRequester.getValue (Runtime class dictionary)
- gui.shared.utils.requesters.ShopRequester.DefaultShopRequester - **DECLARES_METHOD** -> gui.shared.utils.requesters.ShopRequester.DefaultShopRequester.getItemsData (Runtime class dictionary)
- gui.shared.utils.requesters.ShopRequester.DefaultShopRequester - **DECLARES_PROPERTY** -> gui.shared.utils.requesters.ShopRequester.DefaultShopRequester.clanCreationCost (Runtime property descriptor)
- gui.shared.utils.requesters.ShopRequester.DefaultShopRequester - **DECLARES_PROPERTY** -> gui.shared.utils.requesters.ShopRequester.DefaultShopRequester.dropSkillsCost (Runtime property descriptor)
- gui.shared.utils.requesters.ShopRequester.DefaultShopRequester - **DECLARES_METHOD** -> gui.shared.utils.requesters.ShopRequester.DefaultShopRequester.getHiddenBoosters (Runtime class dictionary)
- gui.shared.utils.requesters.ShopRequester.DefaultShopRequester - **DECLARES_PROPERTY** -> gui.shared.utils.requesters.ShopRequester.DefaultShopRequester.isEnabledBuyingGoldEqsForCredits (Runtime property descriptor)
- gui.shared.utils.requesters.ShopRequester.DefaultShopRequester - **DECLARES_METHOD** -> gui.shared.utils.requesters.ShopRequester.DefaultShopRequester.getPaidModernizedRemovalCost (Runtime class dictionary)
- gui.shared.utils.requesters.ShopRequester.DefaultShopRequester - **DECLARES_PROPERTY** -> gui.shared.utils.requesters.ShopRequester.DefaultShopRequester.playerInscriptionCost (Runtime property descriptor)