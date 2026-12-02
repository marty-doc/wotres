# holiday_ops.processor

- **Source:** REPL
- **Source Status:** CONFIRMED
- **Topic:** Equipment and Consumables
- **Identifier:** REPL://module/holiday_ops.processor
- **Objects:** 272
- **Updated:** 2026-12-02 11:19:52

## Objects

### holiday_ops.processor

- Type: module
- Evidence Levels: CONFIRMED

**Representation:**

holiday_ops/scripts/client/holiday_ops/processor.pyc

**Attributes and Metadata (JSON):**

{
  "attribute_count": 78, 
  "attribute_names": [
    "AccountCommands", 
    "ApplyHOCoinProcessor", 
    "ApplyVehicleDiscountProcessor", 
    "BaseFestivityProcessor", 
    "BigWorld", 
    "BuyCelebrityQuestProcessor", 
    "BuyCoinsCountValidator", 
    "BuyHOCoinProcessor", 
    "BuyMarketplaceItemProcessor", 
    "BuyMasteryRewardProcessor", 
    "BuyObjectLevel", 
    "BuySackProcessor", 
    "CollectingResourcesProcessor", 
    "CommandsProcessor", 
    "ConvertResourcesProcessor", 
    "CurrentHOConstants", 
    "GUI_ITEM_TYPE", 
    "GeneralConfig", 
    "HOCurrency", 
    "HOLootBoxOpenProcessor", 
    "HOQuestAchievesFormatter", 
    "HO_CURRENCY_IDX_TO_NAME", 
    "HO_CURRENCY_NAME_TO_IDX", 
    "HangToyProcessor", 
    "ICustomizationService", 
    "IFestivityFactory", 
    "IHolidayOpsController", 
    "IItemsCache", 
    "ISystemMessages", 
    "NOTIFICATION_RARITY_RANGE", 
    "NotificationPriorityLevel", 
    "PiggyBankRewardsProcessor", 
    "Processor", 
    "R", 
    "Rarity", 
    "ResourceEnoughValidator", 
    "ResourceTypeValidator", 
    "SCH_CLIENT_MSG_TYPE", 
    "SM_TYPE", 
    "SackLevelValidator", 
    "SetHangarNameProcessor", 
    "SyncValidator", 
    "SystemMessages", 
    "TOY_USUAL_TYPES", 
    "ToyHangValidator", 
    "_BuyProcessor", 
    "_logger", 
    "absolute_import", 
    "backport", 
    "bonusChecker", 
    "calcMarketplaceItemDiscount", 
    "dependency", 
    "getCoinPrice", 
    "getHOMarketplaceConfig", 
    "getMergedBonusesFromDicts", 
    "getNextCollectingDescr", 
    "getObjectByType", 
    "ho_account_commands", 
    "holiday_ops", 
    "isExtraCollectingAvailable", 
    "logging", 
    "makeError", 
    "makeI18nError", 
    "makeSuccess", 
    "plugins", 
    "pushHOAttached3DRewardsMessage", 
    "showDiscountDialog", 
    "showFullscreenConfirmDialog", 
    "showResourcesConvertDialog", 
    "typing", 
    "viewitems", 
    "viewvalues"
  ]
}

**Additional Topics:** Platform and System Integration

### holiday_ops.processor.ApplyHOCoinProcessor

- Type: class
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "attribute_count": 3, 
  "attribute_names": [
    "_errorHandler"
  ], 
  "bases": [
    "holiday_ops.processor.HOLootBoxOpenProcessor"
  ]
}

**Additional Topics:** Platform and System Integration

### holiday_ops.processor.ApplyHOCoinProcessor._errorHandler

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "holiday_ops.processor.ApplyHOCoinProcessor"
}

**Additional Topics:** Events and Handlers, Platform and System Integration

### holiday_ops.processor.ApplyVehicleDiscountProcessor

- Type: class
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "attribute_count": 7, 
  "attribute_names": [
    "_CUSTOM_ERRORS_MAP", 
    "_errorHandler", 
    "_festivityFactory", 
    "_request"
  ], 
  "bases": [
    "gui.shared.gui_items.processors.Processor"
  ]
}

**Additional Topics:** Platform and System Integration, Vehicles

### holiday_ops.processor.ApplyVehicleDiscountProcessor._errorHandler

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "holiday_ops.processor.ApplyVehicleDiscountProcessor"
}

**Additional Topics:** Events and Handlers, Platform and System Integration, Vehicles

### holiday_ops.processor.ApplyVehicleDiscountProcessor._request

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, callback)

**Attributes and Metadata (JSON):**

{
  "owner_class": "holiday_ops.processor.ApplyVehicleDiscountProcessor"
}

**Additional Topics:** Client-Server Communication, Missions and Objectives, Platform and System Integration, Vehicles

### holiday_ops.processor.BaseFestivityProcessor

- Type: class
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "attribute_count": 7, 
  "attribute_names": [
    "_perform", 
    "setCommandProxy"
  ], 
  "bases": [
    "__builtin__.object"
  ]
}

**Additional Topics:** Platform and System Integration

### holiday_ops.processor.BaseFestivityProcessor._perform

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "holiday_ops.processor.BaseFestivityProcessor"
}

**Additional Topics:** Platform and System Integration

### holiday_ops.processor.BaseFestivityProcessor.setCommandProxy

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, account)

**Attributes and Metadata (JSON):**

{
  "owner_class": "holiday_ops.processor.BaseFestivityProcessor"
}

**Additional Topics:** Platform and System Integration

### holiday_ops.processor.BuyCelebrityQuestProcessor

- Type: class
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "attribute_count": 6, 
  "attribute_names": [
    "_festivityFactory", 
    "_request", 
    "_successHandler"
  ], 
  "bases": [
    "holiday_ops.processor._BuyProcessor"
  ]
}

**Additional Topics:** Missions and Objectives, Platform and System Integration

### holiday_ops.processor.BuyCelebrityQuestProcessor._request

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, callback)

**Attributes and Metadata (JSON):**

{
  "owner_class": "holiday_ops.processor.BuyCelebrityQuestProcessor"
}

**Additional Topics:** Client-Server Communication, Missions and Objectives, Platform and System Integration

### holiday_ops.processor.BuyCelebrityQuestProcessor._successHandler

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "holiday_ops.processor.BuyCelebrityQuestProcessor"
}

**Additional Topics:** Events and Handlers, Missions and Objectives, Platform and System Integration

### holiday_ops.processor.BuyCoinsCountValidator

- Type: class
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "attribute_count": 4, 
  "attribute_names": [
    "_validate"
  ], 
  "bases": [
    "gui.shared.gui_items.processors.plugins.SyncValidator"
  ]
}

**Additional Topics:** Platform and System Integration

### holiday_ops.processor.BuyCoinsCountValidator._validate

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "holiday_ops.processor.BuyCoinsCountValidator"
}

**Additional Topics:** Platform and System Integration, Security and Validation

### holiday_ops.processor.BuyHOCoinProcessor

- Type: class
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "attribute_count": 8, 
  "attribute_names": [
    "_errorHandler", 
    "_festivityFactory", 
    "_request", 
    "_successHandler", 
    "_systemMessages"
  ], 
  "bases": [
    "holiday_ops.processor._BuyProcessor"
  ]
}

**Additional Topics:** Platform and System Integration

### holiday_ops.processor.BuyHOCoinProcessor._errorHandler

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "holiday_ops.processor.BuyHOCoinProcessor"
}

**Additional Topics:** Events and Handlers, Platform and System Integration

### holiday_ops.processor.BuyHOCoinProcessor._request

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, callback)

**Attributes and Metadata (JSON):**

{
  "owner_class": "holiday_ops.processor.BuyHOCoinProcessor"
}

**Additional Topics:** Client-Server Communication, Missions and Objectives, Platform and System Integration

### holiday_ops.processor.BuyHOCoinProcessor._successHandler

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "holiday_ops.processor.BuyHOCoinProcessor"
}

**Additional Topics:** Events and Handlers, Platform and System Integration

### holiday_ops.processor.BuyMarketplaceItemProcessor

- Type: class
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "attribute_count": 9, 
  "attribute_names": [
    "_BuyMarketplaceItemProcessor__systemMessages", 
    "_errorHandler", 
    "_festivityFactory", 
    "_itemsCache", 
    "_request", 
    "_successHandler"
  ], 
  "bases": [
    "holiday_ops.processor._BuyProcessor"
  ]
}

**Additional Topics:** Platform and System Integration

### holiday_ops.processor.BuyMarketplaceItemProcessor._errorHandler

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "holiday_ops.processor.BuyMarketplaceItemProcessor"
}

**Additional Topics:** Events and Handlers, Platform and System Integration

### holiday_ops.processor.BuyMarketplaceItemProcessor._request

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, callback)

**Attributes and Metadata (JSON):**

{
  "owner_class": "holiday_ops.processor.BuyMarketplaceItemProcessor"
}

**Additional Topics:** Client-Server Communication, Missions and Objectives, Platform and System Integration

### holiday_ops.processor.BuyMarketplaceItemProcessor._successHandler

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "holiday_ops.processor.BuyMarketplaceItemProcessor"
}

**Additional Topics:** Events and Handlers, Platform and System Integration

### holiday_ops.processor.BuyMasteryRewardProcessor

- Type: class
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "attribute_count": 4, 
  "attribute_names": [
    "_festivityFactory", 
    "_request"
  ], 
  "bases": [
    "holiday_ops.processor._BuyProcessor"
  ]
}

**Additional Topics:** Platform and System Integration, Progression and Economy

### holiday_ops.processor.BuyMasteryRewardProcessor._request

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, callback)

**Attributes and Metadata (JSON):**

{
  "owner_class": "holiday_ops.processor.BuyMasteryRewardProcessor"
}

**Additional Topics:** Client-Server Communication, Missions and Objectives, Platform and System Integration, Progression and Economy

### holiday_ops.processor.BuyObjectLevel

- Type: class
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "attribute_count": 7, 
  "attribute_names": [
    "_errorHandler", 
    "_festivityFactory", 
    "_request", 
    "_successHandler"
  ], 
  "bases": [
    "gui.shared.gui_items.processors.Processor"
  ]
}

**Additional Topics:** Platform and System Integration

### holiday_ops.processor.BuyObjectLevel._errorHandler

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "holiday_ops.processor.BuyObjectLevel"
}

**Additional Topics:** Events and Handlers, Platform and System Integration

### holiday_ops.processor.BuyObjectLevel._request

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, callback)

**Attributes and Metadata (JSON):**

{
  "owner_class": "holiday_ops.processor.BuyObjectLevel"
}

**Additional Topics:** Client-Server Communication, Missions and Objectives, Platform and System Integration

### holiday_ops.processor.BuyObjectLevel._successHandler

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "holiday_ops.processor.BuyObjectLevel"
}

**Additional Topics:** Events and Handlers, Platform and System Integration

### holiday_ops.processor.BuySackProcessor

- Type: class
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "attribute_count": 6, 
  "attribute_names": [
    "_festivityFactory", 
    "_request", 
    "_successHandler"
  ], 
  "bases": [
    "holiday_ops.processor._BuyProcessor"
  ]
}

**Additional Topics:** Platform and System Integration

### holiday_ops.processor.BuySackProcessor._request

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, callback)

**Attributes and Metadata (JSON):**

{
  "owner_class": "holiday_ops.processor.BuySackProcessor"
}

**Additional Topics:** Client-Server Communication, Missions and Objectives, Platform and System Integration

### holiday_ops.processor.BuySackProcessor._successHandler

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "holiday_ops.processor.BuySackProcessor"
}

**Additional Topics:** Events and Handlers, Platform and System Integration

### holiday_ops.processor.CollectingResourcesProcessor

- Type: class
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "attribute_count": 8, 
  "attribute_names": [
    "_CollectingResourcesProcessor__systemMessages", 
    "_errorHandler", 
    "_festivityFactory", 
    "_request", 
    "_successHandler"
  ], 
  "bases": [
    "gui.shared.gui_items.processors.Processor"
  ]
}

**Additional Topics:** Resources and Configuration, Platform and System Integration

### holiday_ops.processor.CollectingResourcesProcessor._errorHandler

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "holiday_ops.processor.CollectingResourcesProcessor"
}

**Additional Topics:** Resources and Configuration, Events and Handlers, Platform and System Integration

### holiday_ops.processor.CollectingResourcesProcessor._request

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, callback)

**Attributes and Metadata (JSON):**

{
  "owner_class": "holiday_ops.processor.CollectingResourcesProcessor"
}

**Additional Topics:** Resources and Configuration, Client-Server Communication, Missions and Objectives, Platform and System Integration

### holiday_ops.processor.CollectingResourcesProcessor._successHandler

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "holiday_ops.processor.CollectingResourcesProcessor"
}

**Additional Topics:** Resources and Configuration, Events and Handlers, Platform and System Integration

### holiday_ops.processor.CommandsProcessor

- Type: class
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "attribute_count": 18, 
  "attribute_names": [
    "addResource", 
    "addToys", 
    "applyVariadicDiscount", 
    "buyCelebrityQuest", 
    "buyMarketplaceItem", 
    "buyMasteryReward", 
    "buyNyCoins", 
    "buyObjectLevel", 
    "buySack", 
    "chooseXPBonus", 
    "collectResources", 
    "convertResources", 
    "getNYPiggyBankRewards", 
    "hangToy", 
    "sendSeen", 
    "setHangarName"
  ], 
  "bases": [
    "festivity.base.BaseFestivityProcessor"
  ]
}

**Additional Topics:** Platform and System Integration

### holiday_ops.processor.CommandsProcessor.addResource

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, count, resType)

**Attributes and Metadata (JSON):**

{
  "owner_class": "holiday_ops.processor.CommandsProcessor"
}

**Additional Topics:** Platform and System Integration, Resources and Configuration

### holiday_ops.processor.CommandsProcessor.addToys

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "holiday_ops.processor.CommandsProcessor"
}

**Additional Topics:** Platform and System Integration

### holiday_ops.processor.CommandsProcessor.applyVariadicDiscount

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "holiday_ops.processor.CommandsProcessor"
}

**Additional Topics:** Platform and System Integration

### holiday_ops.processor.CommandsProcessor.buyCelebrityQuest

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "holiday_ops.processor.CommandsProcessor"
}

**Additional Topics:** Missions and Objectives, Platform and System Integration

### holiday_ops.processor.CommandsProcessor.buyMarketplaceItem

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "holiday_ops.processor.CommandsProcessor"
}

**Additional Topics:** Platform and System Integration

### holiday_ops.processor.CommandsProcessor.buyMasteryReward

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "holiday_ops.processor.CommandsProcessor"
}

**Additional Topics:** Platform and System Integration, Progression and Economy

### holiday_ops.processor.CommandsProcessor.buyNyCoins

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "holiday_ops.processor.CommandsProcessor"
}

**Additional Topics:** Platform and System Integration

### holiday_ops.processor.CommandsProcessor.buyObjectLevel

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "holiday_ops.processor.CommandsProcessor"
}

**Additional Topics:** Platform and System Integration

### holiday_ops.processor.CommandsProcessor.buySack

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "holiday_ops.processor.CommandsProcessor"
}

**Additional Topics:** Platform and System Integration

### holiday_ops.processor.CommandsProcessor.chooseXPBonus

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, choiceID)

**Attributes and Metadata (JSON):**

{
  "owner_class": "holiday_ops.processor.CommandsProcessor"
}

**Additional Topics:** Platform and System Integration

### holiday_ops.processor.CommandsProcessor.collectResources

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "holiday_ops.processor.CommandsProcessor"
}

**Additional Topics:** Resources and Configuration, Platform and System Integration

### holiday_ops.processor.CommandsProcessor.convertResources

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "holiday_ops.processor.CommandsProcessor"
}

**Additional Topics:** Resources and Configuration, Platform and System Integration

### holiday_ops.processor.CommandsProcessor.getNYPiggyBankRewards

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "holiday_ops.processor.CommandsProcessor"
}

**Additional Topics:** Platform and System Integration, Progression and Economy

### holiday_ops.processor.CommandsProcessor.hangToy

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "holiday_ops.processor.CommandsProcessor"
}

**Additional Topics:** Platform and System Integration

### holiday_ops.processor.CommandsProcessor.sendSeen

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, slotID)

**Attributes and Metadata (JSON):**

{
  "owner_class": "holiday_ops.processor.CommandsProcessor"
}

**Additional Topics:** Platform and System Integration

### holiday_ops.processor.CommandsProcessor.setHangarName

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "holiday_ops.processor.CommandsProcessor"
}

**Additional Topics:** Hangar and Garage, Platform and System Integration

### holiday_ops.processor.ConvertResourcesProcessor

- Type: class
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "attribute_count": 8, 
  "attribute_names": [
    "_ConvertResourcesProcessor__systemMessages", 
    "_errorHandler", 
    "_festivityFactory", 
    "_request", 
    "_successHandler"
  ], 
  "bases": [
    "gui.shared.gui_items.processors.Processor"
  ]
}

**Additional Topics:** Resources and Configuration, Platform and System Integration

### holiday_ops.processor.ConvertResourcesProcessor._errorHandler

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "holiday_ops.processor.ConvertResourcesProcessor"
}

**Additional Topics:** Resources and Configuration, Events and Handlers, Platform and System Integration

### holiday_ops.processor.ConvertResourcesProcessor._request

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, callback)

**Attributes and Metadata (JSON):**

{
  "owner_class": "holiday_ops.processor.ConvertResourcesProcessor"
}

**Additional Topics:** Resources and Configuration, Client-Server Communication, Missions and Objectives, Platform and System Integration

### holiday_ops.processor.ConvertResourcesProcessor._successHandler

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "holiday_ops.processor.ConvertResourcesProcessor"
}

**Additional Topics:** Resources and Configuration, Events and Handlers, Platform and System Integration

### holiday_ops.processor.CurrentHOConstants

- Type: class
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "attribute_count": 9, 
  "attribute_names": [
    "ARCHIVE_PDATA_KEY", 
    "ARCHIVE_YEAR_KEY", 
    "PDATA_KEY", 
    "TOYS", 
    "TOY_BONUS"
  ], 
  "bases": [
    "__builtin__.object"
  ]
}

**Additional Topics:** Platform and System Integration

### holiday_ops.processor.GUI_ITEM_TYPE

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

**Additional Topics:** Platform and System Integration

### holiday_ops.processor.GeneralConfig

- Type: class
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "attribute_count": 26, 
  "attribute_names": [
    "calculateAtmosphereLevel", 
    "calculateInitialValueByReceived", 
    "calculateLevelByPoints", 
    "calculateReceivedValueByInitial", 
    "getAtmosphereLevelLimits", 
    "getAtmosphereProgress", 
    "getEventEndTime", 
    "getEventStartTime", 
    "getFriendServiceEnabled", 
    "getFriendServiceRequestDelay", 
    "getHangarNameRerollToken", 
    "getHangarNameSetToken", 
    "getMaxLevelLimit", 
    "getMaxNameDescriptionID", 
    "getMaxNameTitleID", 
    "getRandomNameIDs", 
    "getResourceConverterCoefficients", 
    "getSurpriseToken", 
    "getTokenExpiryTime", 
    "makeHangarNameMask", 
    "parseHangarNameMask"
  ], 
  "bases": [
    "__builtin__.object"
  ]
}

**Additional Topics:** Platform and System Integration, Resources and Configuration

### holiday_ops.processor.GeneralConfig.calculateAtmosphereLevel

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, atmPoints)

**Attributes and Metadata (JSON):**

{
  "owner_class": "holiday_ops.processor.GeneralConfig"
}

**Additional Topics:** Platform and System Integration, Resources and Configuration

### holiday_ops.processor.GeneralConfig.calculateInitialValueByReceived

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, receivedValue)

**Attributes and Metadata (JSON):**

{
  "owner_class": "holiday_ops.processor.GeneralConfig"
}

**Additional Topics:** Platform and System Integration, Resources and Configuration

### holiday_ops.processor.GeneralConfig.calculateLevelByPoints

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, totalPoints)

**Attributes and Metadata (JSON):**

{
  "owner_class": "holiday_ops.processor.GeneralConfig"
}

**Additional Topics:** Platform and System Integration, Resources and Configuration

### holiday_ops.processor.GeneralConfig.calculateReceivedValueByInitial

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, initialValue)

**Attributes and Metadata (JSON):**

{
  "owner_class": "holiday_ops.processor.GeneralConfig"
}

**Additional Topics:** Platform and System Integration, Resources and Configuration

### holiday_ops.processor.GeneralConfig.getAtmosphereLevelLimits

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "holiday_ops.processor.GeneralConfig"
}

**Additional Topics:** Platform and System Integration, Resources and Configuration

### holiday_ops.processor.GeneralConfig.getAtmosphereProgress

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, totalPoints)

**Attributes and Metadata (JSON):**

{
  "owner_class": "holiday_ops.processor.GeneralConfig"
}

**Additional Topics:** Platform and System Integration, Resources and Configuration

### holiday_ops.processor.GeneralConfig.getEventEndTime

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "holiday_ops.processor.GeneralConfig"
}

**Additional Topics:** Events and Handlers, Platform and System Integration, Resources and Configuration

### holiday_ops.processor.GeneralConfig.getEventStartTime

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "holiday_ops.processor.GeneralConfig"
}

**Additional Topics:** Events and Handlers, Platform and System Integration, Resources and Configuration

### holiday_ops.processor.GeneralConfig.getFriendServiceEnabled

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "holiday_ops.processor.GeneralConfig"
}

**Additional Topics:** Platform and System Integration, Resources and Configuration, Social Features and Communication

### holiday_ops.processor.GeneralConfig.getFriendServiceRequestDelay

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "holiday_ops.processor.GeneralConfig"
}

**Additional Topics:** Client-Server Communication, Missions and Objectives, Platform and System Integration, Resources and Configuration

### holiday_ops.processor.GeneralConfig.getHangarNameRerollToken

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "holiday_ops.processor.GeneralConfig"
}

**Additional Topics:** Hangar and Garage, Platform and System Integration, Resources and Configuration

### holiday_ops.processor.GeneralConfig.getHangarNameSetToken

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "holiday_ops.processor.GeneralConfig"
}

**Additional Topics:** Hangar and Garage, Platform and System Integration, Resources and Configuration

### holiday_ops.processor.GeneralConfig.getMaxLevelLimit

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "holiday_ops.processor.GeneralConfig"
}

**Additional Topics:** Platform and System Integration, Resources and Configuration

### holiday_ops.processor.GeneralConfig.getMaxNameDescriptionID

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "holiday_ops.processor.GeneralConfig"
}

**Additional Topics:** Platform and System Integration, Resources and Configuration

### holiday_ops.processor.GeneralConfig.getMaxNameTitleID

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "holiday_ops.processor.GeneralConfig"
}

**Additional Topics:** Platform and System Integration, Resources and Configuration

### holiday_ops.processor.GeneralConfig.getRandomNameIDs

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "holiday_ops.processor.GeneralConfig"
}

**Additional Topics:** Platform and System Integration, Resources and Configuration

### holiday_ops.processor.GeneralConfig.getResourceConverterCoefficients

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "holiday_ops.processor.GeneralConfig"
}

**Additional Topics:** Resources and Configuration, Platform and System Integration

### holiday_ops.processor.GeneralConfig.getSurpriseToken

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "holiday_ops.processor.GeneralConfig"
}

**Additional Topics:** Platform and System Integration, Resources and Configuration

### holiday_ops.processor.GeneralConfig.getTokenExpiryTime

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "holiday_ops.processor.GeneralConfig"
}

**Additional Topics:** Platform and System Integration, Resources and Configuration

### holiday_ops.processor.GeneralConfig.makeHangarNameMask

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (titleID, descriptionID)

**Attributes and Metadata (JSON):**

{
  "owner_class": "holiday_ops.processor.GeneralConfig"
}

**Additional Topics:** Hangar and Garage, Platform and System Integration, Resources and Configuration

### holiday_ops.processor.GeneralConfig.parseHangarNameMask

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (hangarNameMask)

**Attributes and Metadata (JSON):**

{
  "owner_class": "holiday_ops.processor.GeneralConfig"
}

**Additional Topics:** Hangar and Garage, Platform and System Integration, Resources and Configuration

### holiday_ops.processor.HOCurrency

- Type: class
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "attribute_count": 9, 
  "attribute_names": [
    "ALL", 
    "AMBER", 
    "CRYSTAL", 
    "EMERALD", 
    "IRON"
  ], 
  "bases": [
    "__builtin__.object"
  ]
}

**Additional Topics:** Platform and System Integration, Progression and Economy

### holiday_ops.processor.HOLootBoxOpenProcessor

- Type: class
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "attribute_count": 10, 
  "attribute_names": [
    "_HOLootBoxOpenProcessor__customizationService", 
    "_HOLootBoxOpenProcessor__hoController", 
    "_HOLootBoxOpenProcessor__systemMessages", 
    "_errorHandler", 
    "_getAttachments", 
    "_request", 
    "_successHandler"
  ], 
  "bases": [
    "gui.shared.gui_items.processors.Processor"
  ]
}

**Additional Topics:** Platform and System Integration

### holiday_ops.processor.HOLootBoxOpenProcessor._errorHandler

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "holiday_ops.processor.HOLootBoxOpenProcessor"
}

**Additional Topics:** Events and Handlers, Platform and System Integration

### holiday_ops.processor.HOLootBoxOpenProcessor._getAttachments

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (ctx)

**Attributes and Metadata (JSON):**

{
  "owner_class": "holiday_ops.processor.HOLootBoxOpenProcessor"
}

**Additional Topics:** Platform and System Integration

### holiday_ops.processor.HOLootBoxOpenProcessor._request

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, callback)

**Attributes and Metadata (JSON):**

{
  "owner_class": "holiday_ops.processor.HOLootBoxOpenProcessor"
}

**Additional Topics:** Client-Server Communication, Missions and Objectives, Platform and System Integration

### holiday_ops.processor.HOLootBoxOpenProcessor._successHandler

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "holiday_ops.processor.HOLootBoxOpenProcessor"
}

**Additional Topics:** Events and Handlers, Platform and System Integration

### holiday_ops.processor.HOQuestAchievesFormatter

- Type: class
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "attribute_count": 4, 
  "attribute_names": [
    "_processHOTokens", 
    "getFormattedAchieves"
  ], 
  "bases": [
    "messenger.formatters.service_channel.QuestAchievesFormatter"
  ]
}

**Additional Topics:** Missions and Objectives, Platform and System Integration

### holiday_ops.processor.HOQuestAchievesFormatter._processHOTokens

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (cls, tokens)

**Attributes and Metadata (JSON):**

{
  "owner_class": "holiday_ops.processor.HOQuestAchievesFormatter"
}

**Additional Topics:** Missions and Objectives, Platform and System Integration

### holiday_ops.processor.HOQuestAchievesFormatter.getFormattedAchieves

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "holiday_ops.processor.HOQuestAchievesFormatter"
}

**Additional Topics:** Missions and Objectives, Platform and System Integration

### holiday_ops.processor.HangToyProcessor

- Type: class
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "attribute_count": 6, 
  "attribute_names": [
    "_errorHandler", 
    "_festivityFactory", 
    "_request"
  ], 
  "bases": [
    "gui.shared.gui_items.processors.Processor"
  ]
}

**Additional Topics:** Platform and System Integration

### holiday_ops.processor.HangToyProcessor._errorHandler

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "holiday_ops.processor.HangToyProcessor"
}

**Additional Topics:** Events and Handlers, Platform and System Integration

### holiday_ops.processor.HangToyProcessor._request

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, callback)

**Attributes and Metadata (JSON):**

{
  "owner_class": "holiday_ops.processor.HangToyProcessor"
}

**Additional Topics:** Client-Server Communication, Missions and Objectives, Platform and System Integration

### holiday_ops.processor.ICustomizationService

- Type: class
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "attribute_count": 57, 
  "attribute_names": [
    "buyItems", 
    "changeStyleProgressionLevelPreview", 
    "closeCustomization", 
    "createCtx", 
    "destroyCtx", 
    "fini", 
    "getAnchorParams", 
    "getCamouflages", 
    "getCtx", 
    "getCurrentOutfit", 
    "getCurrentProgressionStyleLevel", 
    "getCurrentStyle", 
    "getCustomOutfit", 
    "getEmptyOutfit", 
    "getEmptyOutfitWithNationalEmblems", 
    "getHightlighter", 
    "getItemByCD", 
    "getItemByID", 
    "getItemCDByQuestID", 
    "getItems", 
    "getPaints", 
    "getPointForRegionLeaderLine", 
    "getQuestsForProgressionItem", 
    "getSelectionMode", 
    "getStyleItemByQuestID", 
    "getStyles", 
    "getTypedItemsByCDs", 
    "highlightRegions", 
    "init", 
    "isOver3dScene", 
    "isProgressionQuests", 
    "isRegionSelected", 
    "isStyleInstalled", 
    "lastAppliedSeason", 
    "onCustomizationHelperRecreated", 
    "onOutfitChanged", 
    "onRegionHighlighted", 
    "onVisibilityChanged", 
    "removeAdditionalProgressionData", 
    "resetHighlighting", 
    "resumeHighlighter", 
    "saveLastWrittenDataFromCtx", 
    "selectRegions", 
    "sellItem", 
    "setDOFenabled", 
    "setDOFparams", 
    "setSelectHighlighting", 
    "setSelectingRegionEnabled", 
    "showCustomization", 
    "startHighlighter", 
    "stopHighlighter", 
    "suspendHighlighter", 
    "tryOnOutfit"
  ], 
  "bases": [
    "__builtin__.object"
  ]
}

**Additional Topics:** Vehicle Customization, Hangar and Garage, Platform and System Integration

### holiday_ops.processor.ICustomizationService.buyItems

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "holiday_ops.processor.ICustomizationService"
}

**Additional Topics:** Vehicle Customization, Hangar and Garage, Platform and System Integration

### holiday_ops.processor.ICustomizationService.changeStyleProgressionLevelPreview

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, level)

**Attributes and Metadata (JSON):**

{
  "owner_class": "holiday_ops.processor.ICustomizationService"
}

**Additional Topics:** Vehicle Customization, User Interface, Hangar and Garage, Platform and System Integration

### holiday_ops.processor.ICustomizationService.closeCustomization

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "holiday_ops.processor.ICustomizationService"
}

**Additional Topics:** Vehicle Customization, Hangar and Garage, Platform and System Integration

### holiday_ops.processor.ICustomizationService.createCtx

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "holiday_ops.processor.ICustomizationService"
}

**Additional Topics:** Vehicle Customization, Hangar and Garage, Platform and System Integration

### holiday_ops.processor.ICustomizationService.destroyCtx

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "holiday_ops.processor.ICustomizationService"
}

**Additional Topics:** Vehicle Customization, Damage and Destruction, Hangar and Garage, Platform and System Integration

### holiday_ops.processor.ICustomizationService.fini

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "holiday_ops.processor.ICustomizationService"
}

**Additional Topics:** Vehicle Customization, Hangar and Garage, Platform and System Integration

### holiday_ops.processor.ICustomizationService.getAnchorParams

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, areaId, slotId, regionId)

**Attributes and Metadata (JSON):**

{
  "owner_class": "holiday_ops.processor.ICustomizationService"
}

**Additional Topics:** Vehicle Customization, Hangar and Garage, Platform and System Integration

### holiday_ops.processor.ICustomizationService.getCamouflages

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "holiday_ops.processor.ICustomizationService"
}

**Additional Topics:** Vehicle Customization

### holiday_ops.processor.ICustomizationService.getCtx

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "holiday_ops.processor.ICustomizationService"
}

**Additional Topics:** Vehicle Customization, Hangar and Garage, Platform and System Integration

### holiday_ops.processor.ICustomizationService.getCurrentOutfit

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, season)

**Attributes and Metadata (JSON):**

{
  "owner_class": "holiday_ops.processor.ICustomizationService"
}

**Additional Topics:** Vehicle Customization, Hangar and Garage, Platform and System Integration

### holiday_ops.processor.ICustomizationService.getCurrentProgressionStyleLevel

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "holiday_ops.processor.ICustomizationService"
}

**Additional Topics:** Vehicle Customization, Hangar and Garage, Platform and System Integration, Progression and Economy

### holiday_ops.processor.ICustomizationService.getCurrentStyle

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "holiday_ops.processor.ICustomizationService"
}

**Additional Topics:** Vehicle Customization, Hangar and Garage, Platform and System Integration

### holiday_ops.processor.ICustomizationService.getCustomOutfit

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, season)

**Attributes and Metadata (JSON):**

{
  "owner_class": "holiday_ops.processor.ICustomizationService"
}

**Additional Topics:** Vehicle Customization, Hangar and Garage, Platform and System Integration

### holiday_ops.processor.ICustomizationService.getEmptyOutfit

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "holiday_ops.processor.ICustomizationService"
}

**Additional Topics:** Vehicle Customization, Hangar and Garage, Platform and System Integration

### holiday_ops.processor.ICustomizationService.getEmptyOutfitWithNationalEmblems

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, vehicleCD)

**Attributes and Metadata (JSON):**

{
  "owner_class": "holiday_ops.processor.ICustomizationService"
}

**Additional Topics:** Vehicle Customization, Hangar and Garage, Platform and System Integration

### holiday_ops.processor.ICustomizationService.getHightlighter

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "holiday_ops.processor.ICustomizationService"
}

**Additional Topics:** Vehicle Customization, Hangar and Garage, Platform and System Integration

### holiday_ops.processor.ICustomizationService.getItemByCD

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, itemCD)

**Attributes and Metadata (JSON):**

{
  "owner_class": "holiday_ops.processor.ICustomizationService"
}

**Additional Topics:** Vehicle Customization, Hangar and Garage, Platform and System Integration

### holiday_ops.processor.ICustomizationService.getItemByID

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, itemTypeID, itemID)

**Attributes and Metadata (JSON):**

{
  "owner_class": "holiday_ops.processor.ICustomizationService"
}

**Additional Topics:** Vehicle Customization, Hangar and Garage, Platform and System Integration

### holiday_ops.processor.ICustomizationService.getItemCDByQuestID

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, eventID)

**Attributes and Metadata (JSON):**

{
  "owner_class": "holiday_ops.processor.ICustomizationService"
}

**Additional Topics:** Vehicle Customization, Hangar and Garage, Missions and Objectives, Platform and System Integration

### holiday_ops.processor.ICustomizationService.getItems

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "holiday_ops.processor.ICustomizationService"
}

**Additional Topics:** Vehicle Customization, Hangar and Garage, Platform and System Integration

### holiday_ops.processor.ICustomizationService.getPaints

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "holiday_ops.processor.ICustomizationService"
}

**Additional Topics:** Vehicle Customization, Hangar and Garage, Platform and System Integration

### holiday_ops.processor.ICustomizationService.getPointForRegionLeaderLine

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, areaId)

**Attributes and Metadata (JSON):**

{
  "owner_class": "holiday_ops.processor.ICustomizationService"
}

**Additional Topics:** Vehicle Customization, Hangar and Garage, Platform and System Integration

### holiday_ops.processor.ICustomizationService.getQuestsForProgressionItem

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, itemCD)

**Attributes and Metadata (JSON):**

{
  "owner_class": "holiday_ops.processor.ICustomizationService"
}

**Additional Topics:** Vehicle Customization, Hangar and Garage, Missions and Objectives, Platform and System Integration

### holiday_ops.processor.ICustomizationService.getSelectionMode

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "holiday_ops.processor.ICustomizationService"
}

**Additional Topics:** Battle Modes and Scenarios, Vehicle Customization, Hangar and Garage, Platform and System Integration

### holiday_ops.processor.ICustomizationService.getStyleItemByQuestID

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, eventID)

**Attributes and Metadata (JSON):**

{
  "owner_class": "holiday_ops.processor.ICustomizationService"
}

**Additional Topics:** Vehicle Customization, Hangar and Garage, Missions and Objectives, Platform and System Integration

### holiday_ops.processor.ICustomizationService.getStyles

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "holiday_ops.processor.ICustomizationService"
}

**Additional Topics:** Vehicle Customization, Hangar and Garage, Platform and System Integration

### holiday_ops.processor.ICustomizationService.getTypedItemsByCDs

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, itemTypeID, itemCDs)

**Attributes and Metadata (JSON):**

{
  "owner_class": "holiday_ops.processor.ICustomizationService"
}

**Additional Topics:** Vehicle Customization, Hangar and Garage, Platform and System Integration

### holiday_ops.processor.ICustomizationService.highlightRegions

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, regionsMask)

**Attributes and Metadata (JSON):**

{
  "owner_class": "holiday_ops.processor.ICustomizationService"
}

**Additional Topics:** Vehicle Customization, Hangar and Garage, Platform and System Integration

### holiday_ops.processor.ICustomizationService.init

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "holiday_ops.processor.ICustomizationService"
}

**Additional Topics:** Vehicle Customization, Hangar and Garage, Platform and System Integration

### holiday_ops.processor.ICustomizationService.isOver3dScene

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "holiday_ops.processor.ICustomizationService"
}

**Additional Topics:** Vehicle Customization, Hangar and Garage, Platform and System Integration

### holiday_ops.processor.ICustomizationService.isProgressionQuests

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, eventID)

**Attributes and Metadata (JSON):**

{
  "owner_class": "holiday_ops.processor.ICustomizationService"
}

**Additional Topics:** Vehicle Customization, Hangar and Garage, Missions and Objectives, Platform and System Integration

### holiday_ops.processor.ICustomizationService.isRegionSelected

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "holiday_ops.processor.ICustomizationService"
}

**Additional Topics:** Vehicle Customization, Hangar and Garage, Platform and System Integration

### holiday_ops.processor.ICustomizationService.isStyleInstalled

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "holiday_ops.processor.ICustomizationService"
}

**Additional Topics:** Vehicle Customization, Hangar and Garage, Platform and System Integration

### holiday_ops.processor.ICustomizationService.lastAppliedSeason

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "holiday_ops.processor.ICustomizationService"
}

**Additional Topics:** Vehicle Customization, Hangar and Garage, Platform and System Integration

### holiday_ops.processor.ICustomizationService.removeAdditionalProgressionData

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (outfit, style, vehCD, season)

**Attributes and Metadata (JSON):**

{
  "owner_class": "holiday_ops.processor.ICustomizationService"
}

**Additional Topics:** Vehicle Customization, Hangar and Garage, Platform and System Integration, Progression and Economy

### holiday_ops.processor.ICustomizationService.resetHighlighting

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "holiday_ops.processor.ICustomizationService"
}

**Additional Topics:** Vehicle Customization, Hangar and Garage, Platform and System Integration, Graphics and Rendering

### holiday_ops.processor.ICustomizationService.resumeHighlighter

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "holiday_ops.processor.ICustomizationService"
}

**Additional Topics:** Vehicle Customization, Hangar and Garage, Platform and System Integration

### holiday_ops.processor.ICustomizationService.saveLastWrittenDataFromCtx

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "holiday_ops.processor.ICustomizationService"
}

**Additional Topics:** Vehicle Customization, Hangar and Garage, Platform and System Integration

### holiday_ops.processor.ICustomizationService.selectRegions

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, regionsMask)

**Attributes and Metadata (JSON):**

{
  "owner_class": "holiday_ops.processor.ICustomizationService"
}

**Additional Topics:** Vehicle Customization, Hangar and Garage, Platform and System Integration

### holiday_ops.processor.ICustomizationService.sellItem

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "holiday_ops.processor.ICustomizationService"
}

**Additional Topics:** Vehicle Customization, Hangar and Garage, Platform and System Integration

### holiday_ops.processor.ICustomizationService.setDOFenabled

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, enable)

**Attributes and Metadata (JSON):**

{
  "owner_class": "holiday_ops.processor.ICustomizationService"
}

**Additional Topics:** Vehicle Customization, Hangar and Garage, Platform and System Integration

### holiday_ops.processor.ICustomizationService.setDOFparams

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, params)

**Attributes and Metadata (JSON):**

{
  "owner_class": "holiday_ops.processor.ICustomizationService"
}

**Additional Topics:** Vehicle Customization, Hangar and Garage, Platform and System Integration

### holiday_ops.processor.ICustomizationService.setSelectHighlighting

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, value)

**Attributes and Metadata (JSON):**

{
  "owner_class": "holiday_ops.processor.ICustomizationService"
}

**Additional Topics:** Vehicle Customization, Hangar and Garage, Platform and System Integration, Graphics and Rendering

### holiday_ops.processor.ICustomizationService.setSelectingRegionEnabled

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, enable)

**Attributes and Metadata (JSON):**

{
  "owner_class": "holiday_ops.processor.ICustomizationService"
}

**Additional Topics:** Vehicle Customization, Hangar and Garage, Platform and System Integration

### holiday_ops.processor.ICustomizationService.showCustomization

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "holiday_ops.processor.ICustomizationService"
}

**Additional Topics:** Vehicle Customization, Hangar and Garage, Platform and System Integration

### holiday_ops.processor.ICustomizationService.startHighlighter

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, mode)

**Attributes and Metadata (JSON):**

{
  "owner_class": "holiday_ops.processor.ICustomizationService"
}

**Additional Topics:** Vehicle Customization, Hangar and Garage, Platform and System Integration

### holiday_ops.processor.ICustomizationService.stopHighlighter

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "holiday_ops.processor.ICustomizationService"
}

**Additional Topics:** Vehicle Customization, Hangar and Garage, Platform and System Integration

### holiday_ops.processor.ICustomizationService.suspendHighlighter

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "holiday_ops.processor.ICustomizationService"
}

**Additional Topics:** Vehicle Customization, Hangar and Garage, Platform and System Integration

### holiday_ops.processor.ICustomizationService.tryOnOutfit

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, outfit)

**Attributes and Metadata (JSON):**

{
  "owner_class": "holiday_ops.processor.ICustomizationService"
}

**Additional Topics:** Vehicle Customization, Hangar and Garage, Platform and System Integration

### holiday_ops.processor.IFestivityFactory

- Type: class
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "attribute_count": 7, 
  "attribute_names": [
    "getController", 
    "getProcessor", 
    "getRequester"
  ], 
  "bases": [
    "__builtin__.object"
  ]
}

**Additional Topics:** Platform and System Integration

### holiday_ops.processor.IFestivityFactory.getController

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "holiday_ops.processor.IFestivityFactory"
}

**Additional Topics:** Entities and Components, Platform and System Integration

### holiday_ops.processor.IFestivityFactory.getProcessor

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "holiday_ops.processor.IFestivityFactory"
}

**Additional Topics:** Platform and System Integration

### holiday_ops.processor.IFestivityFactory.getRequester

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "holiday_ops.processor.IFestivityFactory"
}

**Additional Topics:** Client-Server Communication, Missions and Objectives, Platform and System Integration

### holiday_ops.processor.IHolidayOpsController

- Type: class
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "attribute_count": 69, 
  "attribute_names": [
    "checkForNewToys", 
    "checkForNewToysByType", 
    "checkForNewToysInSlot", 
    "chooseXPBonus", 
    "convertResources", 
    "currencies", 
    "customizationObjects", 
    "getAllCollectedToysId", 
    "getEnvironmentState", 
    "getFirstNonReceivedMarketPlaceCollectionData", 
    "getFriendsResourcesFinishVisited", 
    "getHangToyEffectEnabled", 
    "getHangarEdgeColor", 
    "getHangarNameMask", 
    "getInstalledToyInSlot", 
    "getIsPiggyOpenAnimationTriggered", 
    "getIsResourcesFinishVisited", 
    "getLastViewedTab", 
    "getLevel", 
    "getNumberOfSlotsByType", 
    "getPiggyTokensCount", 
    "getResourceTypeFrom", 
    "getResourceTypeTo", 
    "getSlotDescrs", 
    "getTokenCount", 
    "getToyDescr", 
    "getToysBySlot", 
    "hangToy", 
    "isDogObtainTokenReceived", 
    "isEnabled", 
    "isFinished", 
    "isMaxAtmosphereLevel", 
    "isRestoringSlots", 
    "isSackOwnerTokenReceived", 
    "isSacksMarkerShown", 
    "isSuspended", 
    "isTokenReceived", 
    "onBoughtToy", 
    "onCustomizationObjectLevelUp", 
    "onDataUpdated", 
    "onLevelsUpdated", 
    "onSacksMarkerShow", 
    "onServerSettingsChanged", 
    "onStateChanged", 
    "onStateInitialized", 
    "onUpdateSlots", 
    "onWidgetLevelUpAnimationEnd", 
    "prepareNotifications", 
    "requester", 
    "resourceCollecting", 
    "sacksHelper", 
    "sendSeenToys", 
    "serverSettings", 
    "setCustomizationObjectLevelUp", 
    "setFriendsResourcesFinishVisited", 
    "setHangToyEffectEnabled", 
    "setIsPiggyOpenAnimationTriggered", 
    "setIsResourcesFinishVisited", 
    "setIsSacksMarker", 
    "setLastViewedTab", 
    "setPiggyTokensCount", 
    "setResourceTypeFrom", 
    "setResourceTypeTo", 
    "setSomethingVisited", 
    "setWidgetLevelUpAnimationEnd", 
    "showStateMessage", 
    "surpriseBannerHelper"
  ], 
  "bases": [
    "skeletons.gui.game_control.IFestivityController"
  ]
}

**Additional Topics:** Entities and Components, Platform and System Integration

### holiday_ops.processor.IHolidayOpsController.checkForNewToys

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "holiday_ops.processor.IHolidayOpsController"
}

**Additional Topics:** Entities and Components, Platform and System Integration

### holiday_ops.processor.IHolidayOpsController.checkForNewToysByType

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, objectType)

**Attributes and Metadata (JSON):**

{
  "owner_class": "holiday_ops.processor.IHolidayOpsController"
}

**Additional Topics:** Entities and Components, Platform and System Integration

### holiday_ops.processor.IHolidayOpsController.checkForNewToysInSlot

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, slot)

**Attributes and Metadata (JSON):**

{
  "owner_class": "holiday_ops.processor.IHolidayOpsController"
}

**Additional Topics:** Entities and Components, Platform and System Integration

### holiday_ops.processor.IHolidayOpsController.chooseXPBonus

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, choiceID)

**Attributes and Metadata (JSON):**

{
  "owner_class": "holiday_ops.processor.IHolidayOpsController"
}

**Additional Topics:** Entities and Components, Platform and System Integration

### holiday_ops.processor.IHolidayOpsController.convertResources

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "holiday_ops.processor.IHolidayOpsController"
}

**Additional Topics:** Resources and Configuration, Entities and Components, Platform and System Integration

### holiday_ops.processor.IHolidayOpsController.currencies

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "holiday_ops.processor.IHolidayOpsController"
}

**Additional Topics:** Entities and Components, Platform and System Integration

### holiday_ops.processor.IHolidayOpsController.customizationObjects

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "holiday_ops.processor.IHolidayOpsController"
}

**Additional Topics:** Vehicle Customization, Entities and Components, Hangar and Garage, Platform and System Integration

### holiday_ops.processor.IHolidayOpsController.getAllCollectedToysId

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "holiday_ops.processor.IHolidayOpsController"
}

**Additional Topics:** Entities and Components, Platform and System Integration

### holiday_ops.processor.IHolidayOpsController.getEnvironmentState

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "holiday_ops.processor.IHolidayOpsController"
}

**Additional Topics:** Entities and Components, Maps and Environment, Platform and System Integration

### holiday_ops.processor.IHolidayOpsController.getFirstNonReceivedMarketPlaceCollectionData

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "holiday_ops.processor.IHolidayOpsController"
}

**Additional Topics:** Entities and Components, Platform and System Integration

### holiday_ops.processor.IHolidayOpsController.getFriendsResourcesFinishVisited

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, spaId)

**Attributes and Metadata (JSON):**

{
  "owner_class": "holiday_ops.processor.IHolidayOpsController"
}

**Additional Topics:** Resources and Configuration, Entities and Components, Platform and System Integration, Social Features and Communication

### holiday_ops.processor.IHolidayOpsController.getHangToyEffectEnabled

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "holiday_ops.processor.IHolidayOpsController"
}

**Additional Topics:** Visual Effects, Entities and Components, Platform and System Integration

### holiday_ops.processor.IHolidayOpsController.getHangarEdgeColor

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "holiday_ops.processor.IHolidayOpsController"
}

**Additional Topics:** Entities and Components, Hangar and Garage, Platform and System Integration

### holiday_ops.processor.IHolidayOpsController.getHangarNameMask

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "holiday_ops.processor.IHolidayOpsController"
}

**Additional Topics:** Entities and Components, Hangar and Garage, Platform and System Integration

### holiday_ops.processor.IHolidayOpsController.getInstalledToyInSlot

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, slotID)

**Attributes and Metadata (JSON):**

{
  "owner_class": "holiday_ops.processor.IHolidayOpsController"
}

**Additional Topics:** Entities and Components, Platform and System Integration

### holiday_ops.processor.IHolidayOpsController.getIsPiggyOpenAnimationTriggered

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "holiday_ops.processor.IHolidayOpsController"
}

**Additional Topics:** Animation, Entities and Components, Platform and System Integration

### holiday_ops.processor.IHolidayOpsController.getIsResourcesFinishVisited

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "holiday_ops.processor.IHolidayOpsController"
}

**Additional Topics:** Resources and Configuration, Entities and Components, Platform and System Integration

### holiday_ops.processor.IHolidayOpsController.getLastViewedTab

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, menuName)

**Attributes and Metadata (JSON):**

{
  "owner_class": "holiday_ops.processor.IHolidayOpsController"
}

**Additional Topics:** Entities and Components, User Interface, Platform and System Integration

### holiday_ops.processor.IHolidayOpsController.getLevel

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, level)

**Attributes and Metadata (JSON):**

{
  "owner_class": "holiday_ops.processor.IHolidayOpsController"
}

**Additional Topics:** Entities and Components, Platform and System Integration

### holiday_ops.processor.IHolidayOpsController.getNumberOfSlotsByType

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, slotType)

**Attributes and Metadata (JSON):**

{
  "owner_class": "holiday_ops.processor.IHolidayOpsController"
}

**Additional Topics:** Entities and Components, Platform and System Integration

### holiday_ops.processor.IHolidayOpsController.getPiggyTokensCount

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "holiday_ops.processor.IHolidayOpsController"
}

**Additional Topics:** Entities and Components, Platform and System Integration

### holiday_ops.processor.IHolidayOpsController.getResourceTypeFrom

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "holiday_ops.processor.IHolidayOpsController"
}

**Additional Topics:** Entities and Components, Platform and System Integration, Resources and Configuration

### holiday_ops.processor.IHolidayOpsController.getResourceTypeTo

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "holiday_ops.processor.IHolidayOpsController"
}

**Additional Topics:** Entities and Components, Platform and System Integration, Resources and Configuration

### holiday_ops.processor.IHolidayOpsController.getSlotDescrs

- Type: method
- Evidence Levels: CONFIRMED
- Signature: ()

**Attributes and Metadata (JSON):**

{
  "owner_class": "holiday_ops.processor.IHolidayOpsController"
}

**Additional Topics:** Entities and Components, Platform and System Integration

### holiday_ops.processor.IHolidayOpsController.getTokenCount

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, token)

**Attributes and Metadata (JSON):**

{
  "owner_class": "holiday_ops.processor.IHolidayOpsController"
}

**Additional Topics:** Entities and Components, Platform and System Integration

### holiday_ops.processor.IHolidayOpsController.getToyDescr

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (toyID)

**Attributes and Metadata (JSON):**

{
  "owner_class": "holiday_ops.processor.IHolidayOpsController"
}

**Additional Topics:** Entities and Components, Platform and System Integration

### holiday_ops.processor.IHolidayOpsController.getToysBySlot

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, slotID)

**Attributes and Metadata (JSON):**

{
  "owner_class": "holiday_ops.processor.IHolidayOpsController"
}

**Additional Topics:** Entities and Components, Platform and System Integration

### holiday_ops.processor.IHolidayOpsController.hangToy

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (*args, **kwargs)

**Attributes and Metadata (JSON):**

{
  "owner_class": "holiday_ops.processor.IHolidayOpsController"
}

**Additional Topics:** Entities and Components, Platform and System Integration

### holiday_ops.processor.IHolidayOpsController.isDogObtainTokenReceived

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "holiday_ops.processor.IHolidayOpsController"
}

**Additional Topics:** Entities and Components, Platform and System Integration

### holiday_ops.processor.IHolidayOpsController.isEnabled

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "holiday_ops.processor.IHolidayOpsController"
}

**Additional Topics:** Entities and Components, Platform and System Integration

### holiday_ops.processor.IHolidayOpsController.isFinished

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "holiday_ops.processor.IHolidayOpsController"
}

**Additional Topics:** Entities and Components, Platform and System Integration

### holiday_ops.processor.IHolidayOpsController.isMaxAtmosphereLevel

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "holiday_ops.processor.IHolidayOpsController"
}

**Additional Topics:** Entities and Components, Platform and System Integration

### holiday_ops.processor.IHolidayOpsController.isRestoringSlots

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "holiday_ops.processor.IHolidayOpsController"
}

**Additional Topics:** Entities and Components, Platform and System Integration

### holiday_ops.processor.IHolidayOpsController.isSackOwnerTokenReceived

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "holiday_ops.processor.IHolidayOpsController"
}

**Additional Topics:** Entities and Components, Platform and System Integration

### holiday_ops.processor.IHolidayOpsController.isSacksMarkerShown

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "holiday_ops.processor.IHolidayOpsController"
}

**Additional Topics:** Entities and Components, Battle Interface and HUD, Platform and System Integration

### holiday_ops.processor.IHolidayOpsController.isSuspended

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "holiday_ops.processor.IHolidayOpsController"
}

**Additional Topics:** Entities and Components, Platform and System Integration

### holiday_ops.processor.IHolidayOpsController.isTokenReceived

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, token)

**Attributes and Metadata (JSON):**

{
  "owner_class": "holiday_ops.processor.IHolidayOpsController"
}

**Additional Topics:** Entities and Components, Platform and System Integration

### holiday_ops.processor.IHolidayOpsController.prepareNotifications

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, tokens)

**Attributes and Metadata (JSON):**

{
  "owner_class": "holiday_ops.processor.IHolidayOpsController"
}

**Additional Topics:** Entities and Components, Platform and System Integration, Social Features and Communication

### holiday_ops.processor.IHolidayOpsController.requester

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "holiday_ops.processor.IHolidayOpsController"
}

**Additional Topics:** Client-Server Communication, Entities and Components, Missions and Objectives, Platform and System Integration

### holiday_ops.processor.IHolidayOpsController.resourceCollecting

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "holiday_ops.processor.IHolidayOpsController"
}

**Additional Topics:** Entities and Components, Platform and System Integration, Resources and Configuration

### holiday_ops.processor.IHolidayOpsController.sacksHelper

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "holiday_ops.processor.IHolidayOpsController"
}

**Additional Topics:** Entities and Components, Platform and System Integration

### holiday_ops.processor.IHolidayOpsController.sendSeenToys

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, slotID)

**Attributes and Metadata (JSON):**

{
  "owner_class": "holiday_ops.processor.IHolidayOpsController"
}

**Additional Topics:** Entities and Components, Platform and System Integration

### holiday_ops.processor.IHolidayOpsController.serverSettings

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "holiday_ops.processor.IHolidayOpsController"
}

**Additional Topics:** Client-Server Communication, Entities and Components, Platform and System Integration, Resources and Configuration

### holiday_ops.processor.IHolidayOpsController.setCustomizationObjectLevelUp

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "holiday_ops.processor.IHolidayOpsController"
}

**Additional Topics:** Vehicle Customization, Entities and Components, Hangar and Garage, Platform and System Integration

### holiday_ops.processor.IHolidayOpsController.setFriendsResourcesFinishVisited

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, spaId)

**Attributes and Metadata (JSON):**

{
  "owner_class": "holiday_ops.processor.IHolidayOpsController"
}

**Additional Topics:** Resources and Configuration, Entities and Components, Platform and System Integration, Social Features and Communication

### holiday_ops.processor.IHolidayOpsController.setHangToyEffectEnabled

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, value)

**Attributes and Metadata (JSON):**

{
  "owner_class": "holiday_ops.processor.IHolidayOpsController"
}

**Additional Topics:** Visual Effects, Entities and Components, Platform and System Integration

### holiday_ops.processor.IHolidayOpsController.setIsPiggyOpenAnimationTriggered

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, isTriggered)

**Attributes and Metadata (JSON):**

{
  "owner_class": "holiday_ops.processor.IHolidayOpsController"
}

**Additional Topics:** Animation, Entities and Components, Platform and System Integration

### holiday_ops.processor.IHolidayOpsController.setIsResourcesFinishVisited

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, isVisited)

**Attributes and Metadata (JSON):**

{
  "owner_class": "holiday_ops.processor.IHolidayOpsController"
}

**Additional Topics:** Resources and Configuration, Entities and Components, Platform and System Integration

### holiday_ops.processor.IHolidayOpsController.setIsSacksMarker

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, state)

**Attributes and Metadata (JSON):**

{
  "owner_class": "holiday_ops.processor.IHolidayOpsController"
}

**Additional Topics:** Entities and Components, Battle Interface and HUD, Platform and System Integration

### holiday_ops.processor.IHolidayOpsController.setLastViewedTab

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, menuName, tabName, isReset)

**Attributes and Metadata (JSON):**

{
  "owner_class": "holiday_ops.processor.IHolidayOpsController"
}

**Additional Topics:** Entities and Components, User Interface, Platform and System Integration

### holiday_ops.processor.IHolidayOpsController.setPiggyTokensCount

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, amount)

**Attributes and Metadata (JSON):**

{
  "owner_class": "holiday_ops.processor.IHolidayOpsController"
}

**Additional Topics:** Entities and Components, Platform and System Integration

### holiday_ops.processor.IHolidayOpsController.setResourceTypeFrom

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, resource)

**Attributes and Metadata (JSON):**

{
  "owner_class": "holiday_ops.processor.IHolidayOpsController"
}

**Additional Topics:** Entities and Components, Platform and System Integration, Resources and Configuration

### holiday_ops.processor.IHolidayOpsController.setResourceTypeTo

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, resource)

**Attributes and Metadata (JSON):**

{
  "owner_class": "holiday_ops.processor.IHolidayOpsController"
}

**Additional Topics:** Entities and Components, Platform and System Integration, Resources and Configuration

### holiday_ops.processor.IHolidayOpsController.setSomethingVisited

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "holiday_ops.processor.IHolidayOpsController"
}

**Additional Topics:** Entities and Components, Platform and System Integration

### holiday_ops.processor.IHolidayOpsController.setWidgetLevelUpAnimationEnd

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "holiday_ops.processor.IHolidayOpsController"
}

**Additional Topics:** Animation, Entities and Components, User Interface, Platform and System Integration

### holiday_ops.processor.IHolidayOpsController.showStateMessage

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "holiday_ops.processor.IHolidayOpsController"
}

**Additional Topics:** Entities and Components, Platform and System Integration

### holiday_ops.processor.IHolidayOpsController.surpriseBannerHelper

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "holiday_ops.processor.IHolidayOpsController"
}

**Additional Topics:** Entities and Components, Platform and System Integration

### holiday_ops.processor.IItemsCache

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

**Additional Topics:** Platform and System Integration

### holiday_ops.processor.IItemsCache.compatVehiclesCache

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "holiday_ops.processor.IItemsCache"
}

**Additional Topics:** Platform and System Integration, Vehicles

### holiday_ops.processor.IItemsCache.fini

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "holiday_ops.processor.IItemsCache"
}

**Additional Topics:** Platform and System Integration

### holiday_ops.processor.IItemsCache.init

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "holiday_ops.processor.IItemsCache"
}

**Additional Topics:** Platform and System Integration

### holiday_ops.processor.IItemsCache.items

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "holiday_ops.processor.IItemsCache"
}

**Additional Topics:** Platform and System Integration

### holiday_ops.processor.IItemsCache.onDisconnected

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "holiday_ops.processor.IItemsCache"
}

**Additional Topics:** Platform and System Integration

### holiday_ops.processor.IItemsCache.update

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "holiday_ops.processor.IItemsCache"
}

**Additional Topics:** Platform and System Integration

### holiday_ops.processor.IItemsCache.waitForSync

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "holiday_ops.processor.IItemsCache"
}

**Additional Topics:** Client-Server Communication, Platform and System Integration

### holiday_ops.processor.ISystemMessages

- Type: class
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "attribute_count": 9, 
  "attribute_names": [
    "destroy", 
    "init", 
    "proto", 
    "pushI18nMessage", 
    "pushMessage"
  ], 
  "bases": [
    "__builtin__.object"
  ]
}

**Additional Topics:** Platform and System Integration

### holiday_ops.processor.ISystemMessages.destroy

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "holiday_ops.processor.ISystemMessages"
}

**Additional Topics:** Platform and System Integration, Damage and Destruction

### holiday_ops.processor.ISystemMessages.init

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "holiday_ops.processor.ISystemMessages"
}

**Additional Topics:** Platform and System Integration

### holiday_ops.processor.ISystemMessages.proto

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "holiday_ops.processor.ISystemMessages"
}

**Additional Topics:** Platform and System Integration

### holiday_ops.processor.ISystemMessages.pushI18nMessage

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, key, *args, **kwargs)

**Attributes and Metadata (JSON):**

{
  "owner_class": "holiday_ops.processor.ISystemMessages"
}

**Additional Topics:** Platform and System Integration

### holiday_ops.processor.ISystemMessages.pushMessage

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "holiday_ops.processor.ISystemMessages"
}

**Additional Topics:** Platform and System Integration

### holiday_ops.processor.NotificationPriorityLevel

- Type: class
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "attribute_count": 10, 
  "attribute_names": [
    "HIGH", 
    "LOW", 
    "MEDIUM", 
    "NC_MAPPING", 
    "RANGE", 
    "convertFromNC"
  ], 
  "bases": [
    "__builtin__.object"
  ]
}

**Additional Topics:** Platform and System Integration, Social Features and Communication

### holiday_ops.processor.NotificationPriorityLevel.convertFromNC

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (cls, priority)

**Attributes and Metadata (JSON):**

{
  "owner_class": "holiday_ops.processor.NotificationPriorityLevel"
}

**Additional Topics:** Platform and System Integration, Social Features and Communication

### holiday_ops.processor.PiggyBankRewardsProcessor

- Type: class
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "attribute_count": 5, 
  "attribute_names": [
    "_PiggyBankRewardsProcessor__festivityFactory", 
    "_errorHandler", 
    "_request"
  ], 
  "bases": [
    "gui.shared.gui_items.processors.Processor"
  ]
}

**Additional Topics:** Platform and System Integration, Progression and Economy

### holiday_ops.processor.PiggyBankRewardsProcessor._errorHandler

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "holiday_ops.processor.PiggyBankRewardsProcessor"
}

**Additional Topics:** Events and Handlers, Platform and System Integration, Progression and Economy

### holiday_ops.processor.PiggyBankRewardsProcessor._request

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, callback)

**Attributes and Metadata (JSON):**

{
  "owner_class": "holiday_ops.processor.PiggyBankRewardsProcessor"
}

**Additional Topics:** Client-Server Communication, Missions and Objectives, Platform and System Integration, Progression and Economy

### holiday_ops.processor.Processor

- Type: class
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "attribute_count": 19, 
  "attribute_names": [
    "PLUGIN_RES_CODE", 
    "_Processor__confirm", 
    "_Processor__validate", 
    "_errorHandler", 
    "_getResCodeHandler", 
    "_lockedVehicleHandler", 
    "_request", 
    "_response", 
    "_successHandler", 
    "addPlugin", 
    "addPlugins", 
    "getPluginsByType", 
    "itemsCache", 
    "request"
  ], 
  "bases": [
    "__builtin__.object"
  ]
}

**Additional Topics:** Platform and System Integration

### holiday_ops.processor.Processor._Processor__confirm

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (*args, **kwargs)

**Attributes and Metadata (JSON):**

{
  "owner_class": "holiday_ops.processor.Processor"
}

**Additional Topics:** Platform and System Integration

### holiday_ops.processor.Processor._Processor__validate

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (*args, **kwargs)

**Attributes and Metadata (JSON):**

{
  "owner_class": "holiday_ops.processor.Processor"
}

**Additional Topics:** Platform and System Integration, Security and Validation

### holiday_ops.processor.Processor._errorHandler

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "holiday_ops.processor.Processor"
}

**Additional Topics:** Events and Handlers, Platform and System Integration

### holiday_ops.processor.Processor._getResCodeHandler

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, code, baseHandler)

**Attributes and Metadata (JSON):**

{
  "owner_class": "holiday_ops.processor.Processor"
}

**Additional Topics:** Events and Handlers, Platform and System Integration

### holiday_ops.processor.Processor._lockedVehicleHandler

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "holiday_ops.processor.Processor"
}

**Additional Topics:** Events and Handlers, Platform and System Integration, Vehicles

### holiday_ops.processor.Processor._request

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, callback)

**Attributes and Metadata (JSON):**

{
  "owner_class": "holiday_ops.processor.Processor"
}

**Additional Topics:** Client-Server Communication, Missions and Objectives, Platform and System Integration

### holiday_ops.processor.Processor._response

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "holiday_ops.processor.Processor"
}

**Additional Topics:** Client-Server Communication, Platform and System Integration

### holiday_ops.processor.Processor._successHandler

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "holiday_ops.processor.Processor"
}

**Additional Topics:** Events and Handlers, Platform and System Integration

### holiday_ops.processor.Processor.addPlugin

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, plugin)

**Attributes and Metadata (JSON):**

{
  "owner_class": "holiday_ops.processor.Processor"
}

**Additional Topics:** Platform and System Integration

### holiday_ops.processor.Processor.addPlugins

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, plugins)

**Attributes and Metadata (JSON):**

{
  "owner_class": "holiday_ops.processor.Processor"
}

**Additional Topics:** Platform and System Integration

### holiday_ops.processor.Processor.getPluginsByType

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, pluginType)

**Attributes and Metadata (JSON):**

{
  "owner_class": "holiday_ops.processor.Processor"
}

**Additional Topics:** Platform and System Integration

### holiday_ops.processor.Processor.request

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (*args, **kwargs)

**Attributes and Metadata (JSON):**

{
  "owner_class": "holiday_ops.processor.Processor"
}

**Additional Topics:** Client-Server Communication, Missions and Objectives, Platform and System Integration

### holiday_ops.processor.R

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

**Additional Topics:** XML and Game Configuration, Platform and System Integration, Resources and Configuration

### holiday_ops.processor.Rarity

- Type: class
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "attribute_count": 11, 
  "attribute_names": [
    "ALL", 
    "EPIC", 
    "FILTERABLE", 
    "LEGENDARY", 
    "RARE", 
    "UI_EFFECT", 
    "UNKNOWN"
  ], 
  "bases": [
    "__builtin__.object"
  ]
}

**Additional Topics:** Platform and System Integration

### holiday_ops.processor.ResourceEnoughValidator

- Type: class
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "attribute_count": 4, 
  "attribute_names": [
    "_validate"
  ], 
  "bases": [
    "gui.shared.gui_items.processors.plugins.SyncValidator"
  ]
}

**Additional Topics:** Platform and System Integration, Resources and Configuration

### holiday_ops.processor.ResourceEnoughValidator._validate

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (*args, **kwargs)

**Attributes and Metadata (JSON):**

{
  "owner_class": "holiday_ops.processor.ResourceEnoughValidator"
}

**Additional Topics:** Platform and System Integration, Resources and Configuration, Security and Validation

### holiday_ops.processor.ResourceTypeValidator

- Type: class
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "attribute_count": 4, 
  "attribute_names": [
    "_validate"
  ], 
  "bases": [
    "gui.shared.gui_items.processors.plugins.SyncValidator"
  ]
}

**Additional Topics:** Platform and System Integration, Resources and Configuration

### holiday_ops.processor.ResourceTypeValidator._validate

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "holiday_ops.processor.ResourceTypeValidator"
}

**Additional Topics:** Platform and System Integration, Resources and Configuration, Security and Validation

### holiday_ops.processor.SCH_CLIENT_MSG_TYPE

- Type: class
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "attribute_count": 12, 
  "attribute_names": [
    "HO_COLLECTING_MESSAGE", 
    "HO_COLLECTION_REWARD_MESSAGE", 
    "HO_CURRENCY_FINANCIAL_OPERATION_MESSAGE", 
    "HO_EVENT_BUTTON_MESSAGE", 
    "HO_GUEST_QUEST_COMPLETED_MESSAGE", 
    "HO_RESOURCES_CONVERTED_MESSAGE", 
    "HO_SACK_BOUGHT_MESSAGE", 
    "MASTERY_PURCHASED_MESSAGE", 
    "SACK_BUNDLE_REWARDS_MESSAGE", 
    "_extra_attrs"
  ], 
  "bases": [
    "messenger.m_constants.SCH_CLIENT_MSG_TYPE", 
    "constants_utils.ConstInjector"
  ]
}

**Additional Topics:** Client-Server Communication, Platform and System Integration

### holiday_ops.processor.SackLevelValidator

- Type: class
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "attribute_count": 4, 
  "attribute_names": [
    "_validate"
  ], 
  "bases": [
    "gui.shared.gui_items.processors.plugins.SyncValidator"
  ]
}

**Additional Topics:** Platform and System Integration

### holiday_ops.processor.SackLevelValidator._validate

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "holiday_ops.processor.SackLevelValidator"
}

**Additional Topics:** Platform and System Integration, Security and Validation

### holiday_ops.processor.SetHangarNameProcessor

- Type: class
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "attribute_count": 5, 
  "attribute_names": [
    "_SetHangarNameProcessor__festivityFactory", 
    "_request"
  ], 
  "bases": [
    "gui.shared.gui_items.processors.Processor"
  ]
}

**Additional Topics:** Hangar and Garage, Platform and System Integration

### holiday_ops.processor.SetHangarNameProcessor._request

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, callback)

**Attributes and Metadata (JSON):**

{
  "owner_class": "holiday_ops.processor.SetHangarNameProcessor"
}

**Additional Topics:** Client-Server Communication, Hangar and Garage, Missions and Objectives, Platform and System Integration

### holiday_ops.processor.SyncValidator

- Type: class
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "attribute_count": 5, 
  "attribute_names": [
    "_validate", 
    "validate"
  ], 
  "bases": [
    "gui.shared.gui_items.processors.plugins.ProcessorPlugin"
  ]
}

**Additional Topics:** Client-Server Communication, Platform and System Integration

### holiday_ops.processor.SyncValidator._validate

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "holiday_ops.processor.SyncValidator"
}

**Additional Topics:** Client-Server Communication, Platform and System Integration, Security and Validation

### holiday_ops.processor.SyncValidator.validate

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "holiday_ops.processor.SyncValidator"
}

**Additional Topics:** Client-Server Communication, Platform and System Integration, Security and Validation

### holiday_ops.processor.ToyHangValidator

- Type: class
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "attribute_count": 4, 
  "attribute_names": [
    "_validate"
  ], 
  "bases": [
    "gui.shared.gui_items.processors.plugins.SyncValidator"
  ]
}

**Additional Topics:** Platform and System Integration

### holiday_ops.processor.ToyHangValidator._validate

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (*args, **kwargs)

**Attributes and Metadata (JSON):**

{
  "owner_class": "holiday_ops.processor.ToyHangValidator"
}

**Additional Topics:** Platform and System Integration, Security and Validation

### holiday_ops.processor._BuyProcessor

- Type: class
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "attribute_count": 3, 
  "attribute_names": [
    "_errorHandler"
  ], 
  "bases": [
    "gui.shared.gui_items.processors.Processor"
  ]
}

**Additional Topics:** Platform and System Integration

### holiday_ops.processor._BuyProcessor._errorHandler

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "holiday_ops.processor._BuyProcessor"
}

**Additional Topics:** Events and Handlers, Platform and System Integration

### holiday_ops.processor._logger

- Type: runtime_instance
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "attribute_count": 7, 
  "attribute_names": [
    {
      "name": "disabled", 
      "type": "__builtin__.int"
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
      "type": "__builtin__.NoneType"
    }, 
    {
      "name": "level", 
      "type": "__builtin__.int"
    }
  ], 
  "class": "logging.RootLogger"
}

**Additional Topics:** Logging and Diagnostics, Platform and System Integration

### holiday_ops.processor.bonusChecker

- Type: function
- Evidence Levels: CONFIRMED
- Signature: (*args, **kwargs)

**Attributes and Metadata (JSON):**

{
  "callable": true
}

**Additional Topics:** Platform and System Integration

### holiday_ops.processor.calcMarketplaceItemDiscount

- Type: function
- Evidence Levels: CONFIRMED
- Signature: (*args, **kwargs)

**Attributes and Metadata (JSON):**

{
  "callable": true
}

**Additional Topics:** Platform and System Integration

### holiday_ops.processor.getCoinPrice

- Type: function
- Evidence Levels: CONFIRMED
- Signature: ()

**Attributes and Metadata (JSON):**

{
  "callable": true
}

**Additional Topics:** Platform and System Integration

### holiday_ops.processor.getHOMarketplaceConfig

- Type: function
- Evidence Levels: CONFIRMED
- Signature: (*args, **kwargs)

**Attributes and Metadata (JSON):**

{
  "callable": true
}

**Additional Topics:** Platform and System Integration, Resources and Configuration

### holiday_ops.processor.getMergedBonusesFromDicts

- Type: function
- Evidence Levels: CONFIRMED
- Signature: (bonusesList)

**Attributes and Metadata (JSON):**

{
  "callable": true
}

**Additional Topics:** Platform and System Integration

### holiday_ops.processor.getNextCollectingDescr

- Type: function
- Evidence Levels: CONFIRMED
- Signature: (*args, **kwargs)

**Attributes and Metadata (JSON):**

{
  "callable": true
}

**Additional Topics:** Platform and System Integration

### holiday_ops.processor.getObjectByType

- Type: function
- Evidence Levels: CONFIRMED
- Signature: (slotType)

**Attributes and Metadata (JSON):**

{
  "callable": true
}

**Additional Topics:** Platform and System Integration

### holiday_ops.processor.isExtraCollectingAvailable

- Type: function
- Evidence Levels: CONFIRMED
- Signature: (*args, **kwargs)

**Attributes and Metadata (JSON):**

{
  "callable": true
}

**Additional Topics:** Platform and System Integration

### holiday_ops.processor.makeError

- Type: function
- Evidence Levels: CONFIRMED
- Signature: (userMsg=, msgType=Error, auxData=, msgData=, msgPriority=)

**Attributes and Metadata (JSON):**

{
  "callable": true
}

**Additional Topics:** Platform and System Integration

### holiday_ops.processor.makeI18nError

- Type: function
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "callable": true
}

**Additional Topics:** Platform and System Integration

### holiday_ops.processor.makeSuccess

- Type: function
- Evidence Levels: CONFIRMED
- Signature: (userMsg=, msgType=Information, auxData=, msgData=, msgPriority=)

**Attributes and Metadata (JSON):**

{
  "callable": true
}

**Additional Topics:** Platform and System Integration

### holiday_ops.processor.pushHOAttached3DRewardsMessage

- Type: function
- Evidence Levels: CONFIRMED
- Signature: (data)

**Attributes and Metadata (JSON):**

{
  "callable": true
}

**Additional Topics:** Platform and System Integration, Progression and Economy

### holiday_ops.processor.showDiscountDialog

- Type: function
- Evidence Levels: CONFIRMED
- Signature: (*args, **kwargs)

**Attributes and Metadata (JSON):**

{
  "callable": true
}

**Additional Topics:** User Interface, Platform and System Integration

### holiday_ops.processor.showFullscreenConfirmDialog

- Type: function
- Evidence Levels: CONFIRMED
- Signature: (*args, **kwargs)

**Attributes and Metadata (JSON):**

{
  "callable": true
}

**Additional Topics:** User Interface, Platform and System Integration

### holiday_ops.processor.showResourcesConvertDialog

- Type: function
- Evidence Levels: CONFIRMED
- Signature: (*args, **kwargs)

**Attributes and Metadata (JSON):**

{
  "callable": true
}

**Additional Topics:** Resources and Configuration, User Interface, Platform and System Integration

### holiday_ops.processor.viewitems

- Type: function
- Evidence Levels: CONFIRMED
- Signature: (obj, **kwargs)

**Attributes and Metadata (JSON):**

{
  "callable": true
}

**Additional Topics:** User Interface, Platform and System Integration

### holiday_ops.processor.viewvalues

- Type: function
- Evidence Levels: CONFIRMED
- Signature: (obj, **kwargs)

**Attributes and Metadata (JSON):**

{
  "callable": true
}

**Additional Topics:** User Interface, Platform and System Integration

## Relationships

- holiday_ops.processor.SCH_CLIENT_MSG_TYPE - **INHERITS** -> messenger.m_constants.SCH_CLIENT_MSG_TYPE (Runtime class __bases__)
- holiday_ops.processor.SCH_CLIENT_MSG_TYPE - **INHERITS** -> constants_utils.ConstInjector (Runtime class __bases__)
- holiday_ops.processor.BaseFestivityProcessor - **INHERITS** -> __builtin__.object (Runtime class __bases__)
- holiday_ops.processor.BaseFestivityProcessor - **DECLARES_METHOD** -> holiday_ops.processor.BaseFestivityProcessor._perform (Runtime class dictionary)
- holiday_ops.processor.BaseFestivityProcessor - **DECLARES_METHOD** -> holiday_ops.processor.BaseFestivityProcessor.setCommandProxy (Runtime class dictionary)
- holiday_ops.processor.CommandsProcessor - **INHERITS** -> festivity.base.BaseFestivityProcessor (Runtime class __bases__)
- holiday_ops.processor.CommandsProcessor - **DECLARES_METHOD** -> holiday_ops.processor.CommandsProcessor.buyObjectLevel (Runtime class dictionary)
- holiday_ops.processor.CommandsProcessor - **DECLARES_METHOD** -> holiday_ops.processor.CommandsProcessor.chooseXPBonus (Runtime class dictionary)
- holiday_ops.processor.CommandsProcessor - **DECLARES_METHOD** -> holiday_ops.processor.CommandsProcessor.buyMasteryReward (Runtime class dictionary)
- holiday_ops.processor.CommandsProcessor - **DECLARES_METHOD** -> holiday_ops.processor.CommandsProcessor.getNYPiggyBankRewards (Runtime class dictionary)
- holiday_ops.processor.CommandsProcessor - **DECLARES_METHOD** -> holiday_ops.processor.CommandsProcessor.buyNyCoins (Runtime class dictionary)
- holiday_ops.processor.CommandsProcessor - **DECLARES_METHOD** -> holiday_ops.processor.CommandsProcessor.convertResources (Runtime class dictionary)
- holiday_ops.processor.CommandsProcessor - **DECLARES_METHOD** -> holiday_ops.processor.CommandsProcessor.hangToy (Runtime class dictionary)
- holiday_ops.processor.CommandsProcessor - **DECLARES_METHOD** -> holiday_ops.processor.CommandsProcessor.buyCelebrityQuest (Runtime class dictionary)
- holiday_ops.processor.CommandsProcessor - **DECLARES_METHOD** -> holiday_ops.processor.CommandsProcessor.buySack (Runtime class dictionary)
- holiday_ops.processor.CommandsProcessor - **DECLARES_METHOD** -> holiday_ops.processor.CommandsProcessor.addResource (Runtime class dictionary)
- holiday_ops.processor.CommandsProcessor - **DECLARES_METHOD** -> holiday_ops.processor.CommandsProcessor.sendSeen (Runtime class dictionary)
- holiday_ops.processor.CommandsProcessor - **DECLARES_METHOD** -> holiday_ops.processor.CommandsProcessor.addToys (Runtime class dictionary)
- holiday_ops.processor.CommandsProcessor - **DECLARES_METHOD** -> holiday_ops.processor.CommandsProcessor.applyVariadicDiscount (Runtime class dictionary)
- holiday_ops.processor.CommandsProcessor - **DECLARES_METHOD** -> holiday_ops.processor.CommandsProcessor.buyMarketplaceItem (Runtime class dictionary)
- holiday_ops.processor.CommandsProcessor - **DECLARES_METHOD** -> holiday_ops.processor.CommandsProcessor.collectResources (Runtime class dictionary)
- holiday_ops.processor.CommandsProcessor - **DECLARES_METHOD** -> holiday_ops.processor.CommandsProcessor.setHangarName (Runtime class dictionary)
- holiday_ops.processor.PiggyBankRewardsProcessor - **INHERITS** -> gui.shared.gui_items.processors.Processor (Runtime class __bases__)
- holiday_ops.processor.PiggyBankRewardsProcessor - **DECLARES_METHOD** -> holiday_ops.processor.PiggyBankRewardsProcessor._request (Runtime class dictionary)
- holiday_ops.processor.PiggyBankRewardsProcessor - **DECLARES_METHOD** -> holiday_ops.processor.PiggyBankRewardsProcessor._errorHandler (Runtime class dictionary)
- holiday_ops.processor.CurrentHOConstants - **INHERITS** -> __builtin__.object (Runtime class __bases__)
- holiday_ops.processor.SyncValidator - **INHERITS** -> gui.shared.gui_items.processors.plugins.ProcessorPlugin (Runtime class __bases__)
- holiday_ops.processor.SyncValidator - **DECLARES_METHOD** -> holiday_ops.processor.SyncValidator._validate (Runtime class dictionary)
- holiday_ops.processor.SyncValidator - **DECLARES_METHOD** -> holiday_ops.processor.SyncValidator.validate (Runtime class dictionary)
- holiday_ops.processor.HOLootBoxOpenProcessor - **INHERITS** -> gui.shared.gui_items.processors.Processor (Runtime class __bases__)
- holiday_ops.processor.HOLootBoxOpenProcessor - **DECLARES_METHOD** -> holiday_ops.processor.HOLootBoxOpenProcessor._successHandler (Runtime class dictionary)
- holiday_ops.processor.HOLootBoxOpenProcessor - **DECLARES_METHOD** -> holiday_ops.processor.HOLootBoxOpenProcessor._request (Runtime class dictionary)
- holiday_ops.processor.HOLootBoxOpenProcessor - **DECLARES_METHOD** -> holiday_ops.processor.HOLootBoxOpenProcessor._getAttachments (Runtime class dictionary)
- holiday_ops.processor.HOLootBoxOpenProcessor - **DECLARES_METHOD** -> holiday_ops.processor.HOLootBoxOpenProcessor._errorHandler (Runtime class dictionary)
- holiday_ops.processor - **IMPORTS** -> gui.impl.backport (Runtime module namespace reference)
- holiday_ops.processor.ISystemMessages - **INHERITS** -> __builtin__.object (Runtime class __bases__)
- holiday_ops.processor.ISystemMessages - **DECLARES_METHOD** -> holiday_ops.processor.ISystemMessages.init (Runtime class dictionary)
- holiday_ops.processor.ISystemMessages - **DECLARES_PROPERTY** -> holiday_ops.processor.ISystemMessages.proto (Runtime property descriptor)
- holiday_ops.processor.ISystemMessages - **DECLARES_METHOD** -> holiday_ops.processor.ISystemMessages.destroy (Runtime class dictionary)
- holiday_ops.processor.ISystemMessages - **DECLARES_METHOD** -> holiday_ops.processor.ISystemMessages.pushMessage (Runtime class dictionary)
- holiday_ops.processor.ISystemMessages - **DECLARES_METHOD** -> holiday_ops.processor.ISystemMessages.pushI18nMessage (Runtime class dictionary)
- holiday_ops.processor - **IMPORTS** -> gui.shared.gui_items.processors.plugins (Runtime module namespace reference)
- holiday_ops.processor.BuyObjectLevel - **INHERITS** -> gui.shared.gui_items.processors.Processor (Runtime class __bases__)
- holiday_ops.processor.BuyObjectLevel - **DECLARES_METHOD** -> holiday_ops.processor.BuyObjectLevel._successHandler (Runtime class dictionary)
- holiday_ops.processor.BuyObjectLevel - **DECLARES_METHOD** -> holiday_ops.processor.BuyObjectLevel._request (Runtime class dictionary)
- holiday_ops.processor.BuyObjectLevel - **DECLARES_METHOD** -> holiday_ops.processor.BuyObjectLevel._errorHandler (Runtime class dictionary)
- holiday_ops.processor.BuySackProcessor - **INHERITS** -> holiday_ops.processor._BuyProcessor (Runtime class __bases__)
- holiday_ops.processor.BuySackProcessor - **DECLARES_METHOD** -> holiday_ops.processor.BuySackProcessor._successHandler (Runtime class dictionary)
- holiday_ops.processor.BuySackProcessor - **DECLARES_METHOD** -> holiday_ops.processor.BuySackProcessor._request (Runtime class dictionary)
- holiday_ops.processor.HangToyProcessor - **INHERITS** -> gui.shared.gui_items.processors.Processor (Runtime class __bases__)
- holiday_ops.processor.HangToyProcessor - **DECLARES_METHOD** -> holiday_ops.processor.HangToyProcessor._request (Runtime class dictionary)
- holiday_ops.processor.HangToyProcessor - **DECLARES_METHOD** -> holiday_ops.processor.HangToyProcessor._errorHandler (Runtime class dictionary)
- holiday_ops.processor - **EXPOSES_RUNTIME_INSTANCE** -> logging.RootLogger (Instance found in module global namespace)
- holiday_ops.processor.ToyHangValidator - **INHERITS** -> gui.shared.gui_items.processors.plugins.SyncValidator (Runtime class __bases__)
- holiday_ops.processor.ToyHangValidator - **DECLARES_METHOD** -> holiday_ops.processor.ToyHangValidator._validate (Runtime class dictionary)
- holiday_ops.processor.NotificationPriorityLevel - **INHERITS** -> __builtin__.object (Runtime class __bases__)
- holiday_ops.processor.NotificationPriorityLevel - **DECLARES_METHOD** -> holiday_ops.processor.NotificationPriorityLevel.convertFromNC (Runtime class dictionary)
- holiday_ops.processor.HOQuestAchievesFormatter - **INHERITS** -> messenger.formatters.service_channel.QuestAchievesFormatter (Runtime class __bases__)
- holiday_ops.processor.HOQuestAchievesFormatter - **DECLARES_METHOD** -> holiday_ops.processor.HOQuestAchievesFormatter._processHOTokens (Runtime class dictionary)
- holiday_ops.processor.HOQuestAchievesFormatter - **DECLARES_METHOD** -> holiday_ops.processor.HOQuestAchievesFormatter.getFormattedAchieves (Runtime class dictionary)
- holiday_ops.processor._BuyProcessor - **INHERITS** -> gui.shared.gui_items.processors.Processor (Runtime class __bases__)
- holiday_ops.processor._BuyProcessor - **DECLARES_METHOD** -> holiday_ops.processor._BuyProcessor._errorHandler (Runtime class dictionary)
- holiday_ops.processor - **IMPORTS** -> holiday_ops_common.ho_account_commands (Runtime module namespace reference)
- holiday_ops.processor - **IMPORTS** -> BigWorld (Runtime module namespace reference)
- holiday_ops.processor.ConvertResourcesProcessor - **INHERITS** -> gui.shared.gui_items.processors.Processor (Runtime class __bases__)
- holiday_ops.processor.ConvertResourcesProcessor - **DECLARES_METHOD** -> holiday_ops.processor.ConvertResourcesProcessor._successHandler (Runtime class dictionary)
- holiday_ops.processor.ConvertResourcesProcessor - **DECLARES_METHOD** -> holiday_ops.processor.ConvertResourcesProcessor._request (Runtime class dictionary)
- holiday_ops.processor.ConvertResourcesProcessor - **DECLARES_METHOD** -> holiday_ops.processor.ConvertResourcesProcessor._errorHandler (Runtime class dictionary)
- holiday_ops.processor.ResourceTypeValidator - **INHERITS** -> gui.shared.gui_items.processors.plugins.SyncValidator (Runtime class __bases__)
- holiday_ops.processor.ResourceTypeValidator - **DECLARES_METHOD** -> holiday_ops.processor.ResourceTypeValidator._validate (Runtime class dictionary)
- holiday_ops.processor.ICustomizationService - **INHERITS** -> __builtin__.object (Runtime class __bases__)
- holiday_ops.processor.ICustomizationService - **DECLARES_METHOD** -> holiday_ops.processor.ICustomizationService.buyItems (Runtime class dictionary)
- holiday_ops.processor.ICustomizationService - **DECLARES_METHOD** -> holiday_ops.processor.ICustomizationService.getTypedItemsByCDs (Runtime class dictionary)
- holiday_ops.processor.ICustomizationService - **DECLARES_METHOD** -> holiday_ops.processor.ICustomizationService.saveLastWrittenDataFromCtx (Runtime class dictionary)
- holiday_ops.processor.ICustomizationService - **DECLARES_METHOD** -> holiday_ops.processor.ICustomizationService.changeStyleProgressionLevelPreview (Runtime class dictionary)
- holiday_ops.processor.ICustomizationService - **DECLARES_METHOD** -> holiday_ops.processor.ICustomizationService.setDOFenabled (Runtime class dictionary)
- holiday_ops.processor.ICustomizationService - **DECLARES_METHOD** -> holiday_ops.processor.ICustomizationService.fini (Runtime class dictionary)
- holiday_ops.processor.ICustomizationService - **DECLARES_METHOD** -> holiday_ops.processor.ICustomizationService.getCurrentStyle (Runtime class dictionary)
- holiday_ops.processor.ICustomizationService - **DECLARES_METHOD** -> holiday_ops.processor.ICustomizationService.createCtx (Runtime class dictionary)
- holiday_ops.processor.ICustomizationService - **DECLARES_METHOD** -> holiday_ops.processor.ICustomizationService.isStyleInstalled (Runtime class dictionary)
- holiday_ops.processor.ICustomizationService - **DECLARES_METHOD** -> holiday_ops.processor.ICustomizationService.destroyCtx (Runtime class dictionary)
- holiday_ops.processor.ICustomizationService - **DECLARES_METHOD** -> holiday_ops.processor.ICustomizationService.getCamouflages (Runtime class dictionary)
- holiday_ops.processor.ICustomizationService - **DECLARES_METHOD** -> holiday_ops.processor.ICustomizationService.resetHighlighting (Runtime class dictionary)
- holiday_ops.processor.ICustomizationService - **DECLARES_METHOD** -> holiday_ops.processor.ICustomizationService.closeCustomization (Runtime class dictionary)
- holiday_ops.processor.ICustomizationService - **DECLARES_METHOD** -> holiday_ops.processor.ICustomizationService.getCustomOutfit (Runtime class dictionary)
- holiday_ops.processor.ICustomizationService - **DECLARES_METHOD** -> holiday_ops.processor.ICustomizationService.getStyles (Runtime class dictionary)
- holiday_ops.processor.ICustomizationService - **DECLARES_METHOD** -> holiday_ops.processor.ICustomizationService.getCurrentProgressionStyleLevel (Runtime class dictionary)
- holiday_ops.processor.ICustomizationService - **DECLARES_METHOD** -> holiday_ops.processor.ICustomizationService.setSelectingRegionEnabled (Runtime class dictionary)
- holiday_ops.processor.ICustomizationService - **DECLARES_METHOD** -> holiday_ops.processor.ICustomizationService.getStyleItemByQuestID (Runtime class dictionary)
- holiday_ops.processor.ICustomizationService - **DECLARES_METHOD** -> holiday_ops.processor.ICustomizationService.init (Runtime class dictionary)
- holiday_ops.processor.ICustomizationService - **DECLARES_METHOD** -> holiday_ops.processor.ICustomizationService.setSelectHighlighting (Runtime class dictionary)
- holiday_ops.processor.ICustomizationService - **DECLARES_METHOD** -> holiday_ops.processor.ICustomizationService.showCustomization (Runtime class dictionary)
- holiday_ops.processor.ICustomizationService - **DECLARES_METHOD** -> holiday_ops.processor.ICustomizationService.getPaints (Runtime class dictionary)
- holiday_ops.processor.ICustomizationService - **DECLARES_METHOD** -> holiday_ops.processor.ICustomizationService.getItemCDByQuestID (Runtime class dictionary)
- holiday_ops.processor.ICustomizationService - **DECLARES_METHOD** -> holiday_ops.processor.ICustomizationService.isProgressionQuests (Runtime class dictionary)
- holiday_ops.processor.ICustomizationService - **DECLARES_METHOD** -> holiday_ops.processor.ICustomizationService.selectRegions (Runtime class dictionary)
- holiday_ops.processor.ICustomizationService - **DECLARES_METHOD** -> holiday_ops.processor.ICustomizationService.tryOnOutfit (Runtime class dictionary)
- holiday_ops.processor.ICustomizationService - **DECLARES_METHOD** -> holiday_ops.processor.ICustomizationService.getItems (Runtime class dictionary)
- holiday_ops.processor.ICustomizationService - **DECLARES_METHOD** -> holiday_ops.processor.ICustomizationService.getQuestsForProgressionItem (Runtime class dictionary)
- holiday_ops.processor.ICustomizationService - **DECLARES_METHOD** -> holiday_ops.processor.ICustomizationService.stopHighlighter (Runtime class dictionary)
- holiday_ops.processor.ICustomizationService - **DECLARES_PROPERTY** -> holiday_ops.processor.ICustomizationService.isOver3dScene (Runtime property descriptor)
- holiday_ops.processor.ICustomizationService - **DECLARES_METHOD** -> holiday_ops.processor.ICustomizationService.getHightlighter (Runtime class dictionary)
- holiday_ops.processor.ICustomizationService - **DECLARES_METHOD** -> holiday_ops.processor.ICustomizationService.getEmptyOutfit (Runtime class dictionary)
- holiday_ops.processor.ICustomizationService - **DECLARES_METHOD** -> holiday_ops.processor.ICustomizationService.getAnchorParams (Runtime class dictionary)
- holiday_ops.processor.ICustomizationService - **DECLARES_METHOD** -> holiday_ops.processor.ICustomizationService.resumeHighlighter (Runtime class dictionary)
- holiday_ops.processor.ICustomizationService - **DECLARES_METHOD** -> holiday_ops.processor.ICustomizationService.removeAdditionalProgressionData (Runtime class dictionary)
- holiday_ops.processor.ICustomizationService - **DECLARES_METHOD** -> holiday_ops.processor.ICustomizationService.startHighlighter (Runtime class dictionary)
- holiday_ops.processor.ICustomizationService - **DECLARES_METHOD** -> holiday_ops.processor.ICustomizationService.getSelectionMode (Runtime class dictionary)
- holiday_ops.processor.ICustomizationService - **DECLARES_METHOD** -> holiday_ops.processor.ICustomizationService.setDOFparams (Runtime class dictionary)
- holiday_ops.processor.ICustomizationService - **DECLARES_METHOD** -> holiday_ops.processor.ICustomizationService.getEmptyOutfitWithNationalEmblems (Runtime class dictionary)
- holiday_ops.processor.ICustomizationService - **DECLARES_PROPERTY** -> holiday_ops.processor.ICustomizationService.lastAppliedSeason (Runtime property descriptor)
- holiday_ops.processor.ICustomizationService - **DECLARES_METHOD** -> holiday_ops.processor.ICustomizationService.getItemByID (Runtime class dictionary)
- holiday_ops.processor.ICustomizationService - **DECLARES_METHOD** -> holiday_ops.processor.ICustomizationService.isRegionSelected (Runtime class dictionary)
- holiday_ops.processor.ICustomizationService - **DECLARES_METHOD** -> holiday_ops.processor.ICustomizationService.getPointForRegionLeaderLine (Runtime class dictionary)
- holiday_ops.processor.ICustomizationService - **DECLARES_METHOD** -> holiday_ops.processor.ICustomizationService.suspendHighlighter (Runtime class dictionary)
- holiday_ops.processor.ICustomizationService - **DECLARES_METHOD** -> holiday_ops.processor.ICustomizationService.getCtx (Runtime class dictionary)
- holiday_ops.processor.ICustomizationService - **DECLARES_METHOD** -> holiday_ops.processor.ICustomizationService.getCurrentOutfit (Runtime class dictionary)
- holiday_ops.processor.ICustomizationService - **DECLARES_METHOD** -> holiday_ops.processor.ICustomizationService.highlightRegions (Runtime class dictionary)
- holiday_ops.processor.ICustomizationService - **DECLARES_METHOD** -> holiday_ops.processor.ICustomizationService.getItemByCD (Runtime class dictionary)
- holiday_ops.processor.ICustomizationService - **DECLARES_METHOD** -> holiday_ops.processor.ICustomizationService.sellItem (Runtime class dictionary)
- holiday_ops.processor.ApplyVehicleDiscountProcessor - **INHERITS** -> gui.shared.gui_items.processors.Processor (Runtime class __bases__)
- holiday_ops.processor.ApplyVehicleDiscountProcessor - **DECLARES_METHOD** -> holiday_ops.processor.ApplyVehicleDiscountProcessor._request (Runtime class dictionary)
- holiday_ops.processor.ApplyVehicleDiscountProcessor - **DECLARES_METHOD** -> holiday_ops.processor.ApplyVehicleDiscountProcessor._errorHandler (Runtime class dictionary)
- holiday_ops.processor - **IMPORTS** -> typing (Runtime module namespace reference)
- holiday_ops.processor.Rarity - **INHERITS** -> __builtin__.object (Runtime class __bases__)
- holiday_ops.processor - **IMPORTS** -> AccountCommands (Runtime module namespace reference)
- holiday_ops.processor - **IMPORTS** -> holiday_ops_common.items.holiday_ops (Runtime module namespace reference)
- holiday_ops.processor.CollectingResourcesProcessor - **INHERITS** -> gui.shared.gui_items.processors.Processor (Runtime class __bases__)
- holiday_ops.processor.CollectingResourcesProcessor - **DECLARES_METHOD** -> holiday_ops.processor.CollectingResourcesProcessor._successHandler (Runtime class dictionary)
- holiday_ops.processor.CollectingResourcesProcessor - **DECLARES_METHOD** -> holiday_ops.processor.CollectingResourcesProcessor._request (Runtime class dictionary)
- holiday_ops.processor.CollectingResourcesProcessor - **DECLARES_METHOD** -> holiday_ops.processor.CollectingResourcesProcessor._errorHandler (Runtime class dictionary)
- holiday_ops.processor.HOCurrency - **INHERITS** -> __builtin__.object (Runtime class __bases__)
- holiday_ops.processor.BuyMasteryRewardProcessor - **INHERITS** -> holiday_ops.processor._BuyProcessor (Runtime class __bases__)
- holiday_ops.processor.BuyMasteryRewardProcessor - **DECLARES_METHOD** -> holiday_ops.processor.BuyMasteryRewardProcessor._request (Runtime class dictionary)
- holiday_ops.processor.Processor - **INHERITS** -> __builtin__.object (Runtime class __bases__)
- holiday_ops.processor.Processor - **DECLARES_METHOD** -> holiday_ops.processor.Processor.getPluginsByType (Runtime class dictionary)
- holiday_ops.processor.Processor - **DECLARES_METHOD** -> holiday_ops.processor.Processor._Processor__validate (Runtime class dictionary)
- holiday_ops.processor.Processor - **DECLARES_METHOD** -> holiday_ops.processor.Processor._request (Runtime class dictionary)
- holiday_ops.processor.Processor - **DECLARES_METHOD** -> holiday_ops.processor.Processor._lockedVehicleHandler (Runtime class dictionary)
- holiday_ops.processor.Processor - **DECLARES_METHOD** -> holiday_ops.processor.Processor.addPlugin (Runtime class dictionary)
- holiday_ops.processor.Processor - **DECLARES_METHOD** -> holiday_ops.processor.Processor._successHandler (Runtime class dictionary)
- holiday_ops.processor.Processor - **DECLARES_METHOD** -> holiday_ops.processor.Processor._errorHandler (Runtime class dictionary)
- holiday_ops.processor.Processor - **DECLARES_METHOD** -> holiday_ops.processor.Processor.request (Runtime class dictionary)
- holiday_ops.processor.Processor - **DECLARES_METHOD** -> holiday_ops.processor.Processor.addPlugins (Runtime class dictionary)
- holiday_ops.processor.Processor - **DECLARES_METHOD** -> holiday_ops.processor.Processor._Processor__confirm (Runtime class dictionary)
- holiday_ops.processor.Processor - **DECLARES_METHOD** -> holiday_ops.processor.Processor._getResCodeHandler (Runtime class dictionary)
- holiday_ops.processor.Processor - **DECLARES_METHOD** -> holiday_ops.processor.Processor._response (Runtime class dictionary)
- holiday_ops.processor.ResourceEnoughValidator - **INHERITS** -> gui.shared.gui_items.processors.plugins.SyncValidator (Runtime class __bases__)
- holiday_ops.processor.ResourceEnoughValidator - **DECLARES_METHOD** -> holiday_ops.processor.ResourceEnoughValidator._validate (Runtime class dictionary)
- holiday_ops.processor - **IMPORTS** -> logging (Runtime module namespace reference)
- holiday_ops.processor.GUI_ITEM_TYPE - **INHERITS** -> shared_utils.CONST_CONTAINER (Runtime class __bases__)
- holiday_ops.processor.BuyHOCoinProcessor - **INHERITS** -> holiday_ops.processor._BuyProcessor (Runtime class __bases__)
- holiday_ops.processor.BuyHOCoinProcessor - **DECLARES_METHOD** -> holiday_ops.processor.BuyHOCoinProcessor._successHandler (Runtime class dictionary)
- holiday_ops.processor.BuyHOCoinProcessor - **DECLARES_METHOD** -> holiday_ops.processor.BuyHOCoinProcessor._request (Runtime class dictionary)
- holiday_ops.processor.BuyHOCoinProcessor - **DECLARES_METHOD** -> holiday_ops.processor.BuyHOCoinProcessor._errorHandler (Runtime class dictionary)
- holiday_ops.processor.IHolidayOpsController - **INHERITS** -> skeletons.gui.game_control.IFestivityController (Runtime class __bases__)
- holiday_ops.processor.IHolidayOpsController - **DECLARES_METHOD** -> holiday_ops.processor.IHolidayOpsController.setLastViewedTab (Runtime class dictionary)
- holiday_ops.processor.IHolidayOpsController - **DECLARES_METHOD** -> holiday_ops.processor.IHolidayOpsController.setWidgetLevelUpAnimationEnd (Runtime class dictionary)
- holiday_ops.processor.IHolidayOpsController - **DECLARES_PROPERTY** -> holiday_ops.processor.IHolidayOpsController.customizationObjects (Runtime property descriptor)
- holiday_ops.processor.IHolidayOpsController - **DECLARES_METHOD** -> holiday_ops.processor.IHolidayOpsController.isSacksMarkerShown (Runtime class dictionary)
- holiday_ops.processor.IHolidayOpsController - **DECLARES_METHOD** -> holiday_ops.processor.IHolidayOpsController.sendSeenToys (Runtime class dictionary)
- holiday_ops.processor.IHolidayOpsController - **DECLARES_METHOD** -> holiday_ops.processor.IHolidayOpsController.isEnabled (Runtime class dictionary)
- holiday_ops.processor.IHolidayOpsController - **DECLARES_METHOD** -> holiday_ops.processor.IHolidayOpsController.isSuspended (Runtime class dictionary)
- holiday_ops.processor.IHolidayOpsController - **DECLARES_METHOD** -> holiday_ops.processor.IHolidayOpsController.setCustomizationObjectLevelUp (Runtime class dictionary)
- holiday_ops.processor.IHolidayOpsController - **DECLARES_METHOD** -> holiday_ops.processor.IHolidayOpsController.getSlotDescrs (Runtime class dictionary)
- holiday_ops.processor.IHolidayOpsController - **DECLARES_METHOD** -> holiday_ops.processor.IHolidayOpsController.getHangToyEffectEnabled (Runtime class dictionary)
- holiday_ops.processor.IHolidayOpsController - **DECLARES_PROPERTY** -> holiday_ops.processor.IHolidayOpsController.resourceCollecting (Runtime property descriptor)
- holiday_ops.processor.IHolidayOpsController - **DECLARES_METHOD** -> holiday_ops.processor.IHolidayOpsController.setPiggyTokensCount (Runtime class dictionary)
- holiday_ops.processor.IHolidayOpsController - **DECLARES_METHOD** -> holiday_ops.processor.IHolidayOpsController.isRestoringSlots (Runtime class dictionary)
- holiday_ops.processor.IHolidayOpsController - **DECLARES_METHOD** -> holiday_ops.processor.IHolidayOpsController.showStateMessage (Runtime class dictionary)
- holiday_ops.processor.IHolidayOpsController - **DECLARES_METHOD** -> holiday_ops.processor.IHolidayOpsController.getFirstNonReceivedMarketPlaceCollectionData (Runtime class dictionary)
- holiday_ops.processor.IHolidayOpsController - **DECLARES_METHOD** -> holiday_ops.processor.IHolidayOpsController.getHangarEdgeColor (Runtime class dictionary)
- holiday_ops.processor.IHolidayOpsController - **DECLARES_PROPERTY** -> holiday_ops.processor.IHolidayOpsController.sacksHelper (Runtime property descriptor)
- holiday_ops.processor.IHolidayOpsController - **DECLARES_METHOD** -> holiday_ops.processor.IHolidayOpsController.setFriendsResourcesFinishVisited (Runtime class dictionary)
- holiday_ops.processor.IHolidayOpsController - **DECLARES_METHOD** -> holiday_ops.processor.IHolidayOpsController.checkForNewToys (Runtime class dictionary)
- holiday_ops.processor.IHolidayOpsController - **DECLARES_METHOD** -> holiday_ops.processor.IHolidayOpsController.getAllCollectedToysId (Runtime class dictionary)
- holiday_ops.processor.IHolidayOpsController - **DECLARES_METHOD** -> holiday_ops.processor.IHolidayOpsController.getToyDescr (Runtime class dictionary)
- holiday_ops.processor.IHolidayOpsController - **DECLARES_METHOD** -> holiday_ops.processor.IHolidayOpsController.getNumberOfSlotsByType (Runtime class dictionary)
- holiday_ops.processor.IHolidayOpsController - **DECLARES_METHOD** -> holiday_ops.processor.IHolidayOpsController.setIsPiggyOpenAnimationTriggered (Runtime class dictionary)
- holiday_ops.processor.IHolidayOpsController - **DECLARES_METHOD** -> holiday_ops.processor.IHolidayOpsController.setResourceTypeFrom (Runtime class dictionary)
- holiday_ops.processor.IHolidayOpsController - **DECLARES_METHOD** -> holiday_ops.processor.IHolidayOpsController.setIsResourcesFinishVisited (Runtime class dictionary)
- holiday_ops.processor.IHolidayOpsController - **DECLARES_METHOD** -> holiday_ops.processor.IHolidayOpsController.chooseXPBonus (Runtime class dictionary)
- holiday_ops.processor.IHolidayOpsController - **DECLARES_METHOD** -> holiday_ops.processor.IHolidayOpsController.getInstalledToyInSlot (Runtime class dictionary)
- holiday_ops.processor.IHolidayOpsController - **DECLARES_METHOD** -> holiday_ops.processor.IHolidayOpsController.getResourceTypeFrom (Runtime class dictionary)
- holiday_ops.processor.IHolidayOpsController - **DECLARES_METHOD** -> holiday_ops.processor.IHolidayOpsController.setSomethingVisited (Runtime class dictionary)
- holiday_ops.processor.IHolidayOpsController - **DECLARES_METHOD** -> holiday_ops.processor.IHolidayOpsController.isMaxAtmosphereLevel (Runtime class dictionary)
- holiday_ops.processor.IHolidayOpsController - **DECLARES_METHOD** -> holiday_ops.processor.IHolidayOpsController.getTokenCount (Runtime class dictionary)
- holiday_ops.processor.IHolidayOpsController - **DECLARES_METHOD** -> holiday_ops.processor.IHolidayOpsController.setHangToyEffectEnabled (Runtime class dictionary)
- holiday_ops.processor.IHolidayOpsController - **DECLARES_METHOD** -> holiday_ops.processor.IHolidayOpsController.getEnvironmentState (Runtime class dictionary)
- holiday_ops.processor.IHolidayOpsController - **DECLARES_METHOD** -> holiday_ops.processor.IHolidayOpsController.getResourceTypeTo (Runtime class dictionary)
- holiday_ops.processor.IHolidayOpsController - **DECLARES_PROPERTY** -> holiday_ops.processor.IHolidayOpsController.surpriseBannerHelper (Runtime property descriptor)
- holiday_ops.processor.IHolidayOpsController - **DECLARES_PROPERTY** -> holiday_ops.processor.IHolidayOpsController.serverSettings (Runtime property descriptor)
- holiday_ops.processor.IHolidayOpsController - **DECLARES_METHOD** -> holiday_ops.processor.IHolidayOpsController.getHangarNameMask (Runtime class dictionary)
- holiday_ops.processor.IHolidayOpsController - **DECLARES_METHOD** -> holiday_ops.processor.IHolidayOpsController.getLevel (Runtime class dictionary)
- holiday_ops.processor.IHolidayOpsController - **DECLARES_METHOD** -> holiday_ops.processor.IHolidayOpsController.setIsSacksMarker (Runtime class dictionary)
- holiday_ops.processor.IHolidayOpsController - **DECLARES_METHOD** -> holiday_ops.processor.IHolidayOpsController.isFinished (Runtime class dictionary)
- holiday_ops.processor.IHolidayOpsController - **DECLARES_METHOD** -> holiday_ops.processor.IHolidayOpsController.getIsResourcesFinishVisited (Runtime class dictionary)
- holiday_ops.processor.IHolidayOpsController - **DECLARES_PROPERTY** -> holiday_ops.processor.IHolidayOpsController.currencies (Runtime property descriptor)
- holiday_ops.processor.IHolidayOpsController - **DECLARES_METHOD** -> holiday_ops.processor.IHolidayOpsController.getToysBySlot (Runtime class dictionary)
- holiday_ops.processor.IHolidayOpsController - **DECLARES_METHOD** -> holiday_ops.processor.IHolidayOpsController.isSackOwnerTokenReceived (Runtime class dictionary)
- holiday_ops.processor.IHolidayOpsController - **DECLARES_METHOD** -> holiday_ops.processor.IHolidayOpsController.checkForNewToysByType (Runtime class dictionary)
- holiday_ops.processor.IHolidayOpsController - **DECLARES_METHOD** -> holiday_ops.processor.IHolidayOpsController.prepareNotifications (Runtime class dictionary)
- holiday_ops.processor.IHolidayOpsController - **DECLARES_METHOD** -> holiday_ops.processor.IHolidayOpsController.isTokenReceived (Runtime class dictionary)
- holiday_ops.processor.IHolidayOpsController - **DECLARES_METHOD** -> holiday_ops.processor.IHolidayOpsController.isDogObtainTokenReceived (Runtime class dictionary)
- holiday_ops.processor.IHolidayOpsController - **DECLARES_PROPERTY** -> holiday_ops.processor.IHolidayOpsController.requester (Runtime property descriptor)
- holiday_ops.processor.IHolidayOpsController - **DECLARES_METHOD** -> holiday_ops.processor.IHolidayOpsController.convertResources (Runtime class dictionary)
- holiday_ops.processor.IHolidayOpsController - **DECLARES_METHOD** -> holiday_ops.processor.IHolidayOpsController.getLastViewedTab (Runtime class dictionary)
- holiday_ops.processor.IHolidayOpsController - **DECLARES_METHOD** -> holiday_ops.processor.IHolidayOpsController.hangToy (Runtime class dictionary)
- holiday_ops.processor.IHolidayOpsController - **DECLARES_METHOD** -> holiday_ops.processor.IHolidayOpsController.getPiggyTokensCount (Runtime class dictionary)
- holiday_ops.processor.IHolidayOpsController - **DECLARES_METHOD** -> holiday_ops.processor.IHolidayOpsController.getFriendsResourcesFinishVisited (Runtime class dictionary)
- holiday_ops.processor.IHolidayOpsController - **DECLARES_METHOD** -> holiday_ops.processor.IHolidayOpsController.getIsPiggyOpenAnimationTriggered (Runtime class dictionary)
- holiday_ops.processor.IHolidayOpsController - **DECLARES_METHOD** -> holiday_ops.processor.IHolidayOpsController.setResourceTypeTo (Runtime class dictionary)
- holiday_ops.processor.IHolidayOpsController - **DECLARES_METHOD** -> holiday_ops.processor.IHolidayOpsController.checkForNewToysInSlot (Runtime class dictionary)
- holiday_ops.processor - **IMPORTS** -> helpers.dependency (Runtime module namespace reference)
- holiday_ops.processor.SetHangarNameProcessor - **INHERITS** -> gui.shared.gui_items.processors.Processor (Runtime class __bases__)
- holiday_ops.processor.SetHangarNameProcessor - **DECLARES_METHOD** -> holiday_ops.processor.SetHangarNameProcessor._request (Runtime class dictionary)
- holiday_ops.processor.BuyMarketplaceItemProcessor - **INHERITS** -> holiday_ops.processor._BuyProcessor (Runtime class __bases__)
- holiday_ops.processor.BuyMarketplaceItemProcessor - **DECLARES_METHOD** -> holiday_ops.processor.BuyMarketplaceItemProcessor._successHandler (Runtime class dictionary)
- holiday_ops.processor.BuyMarketplaceItemProcessor - **DECLARES_METHOD** -> holiday_ops.processor.BuyMarketplaceItemProcessor._request (Runtime class dictionary)
- holiday_ops.processor.BuyMarketplaceItemProcessor - **DECLARES_METHOD** -> holiday_ops.processor.BuyMarketplaceItemProcessor._errorHandler (Runtime class dictionary)
- holiday_ops.processor.IFestivityFactory - **INHERITS** -> __builtin__.object (Runtime class __bases__)
- holiday_ops.processor.IFestivityFactory - **DECLARES_METHOD** -> holiday_ops.processor.IFestivityFactory.getProcessor (Runtime class dictionary)
- holiday_ops.processor.IFestivityFactory - **DECLARES_METHOD** -> holiday_ops.processor.IFestivityFactory.getController (Runtime class dictionary)
- holiday_ops.processor.IFestivityFactory - **DECLARES_METHOD** -> holiday_ops.processor.IFestivityFactory.getRequester (Runtime class dictionary)
- holiday_ops.processor.ApplyHOCoinProcessor - **INHERITS** -> holiday_ops.processor.HOLootBoxOpenProcessor (Runtime class __bases__)
- holiday_ops.processor.ApplyHOCoinProcessor - **DECLARES_METHOD** -> holiday_ops.processor.ApplyHOCoinProcessor._errorHandler (Runtime class dictionary)
- holiday_ops.processor.IItemsCache - **INHERITS** -> skeletons.gui.shared.utils.requesters.IRequester (Runtime class __bases__)
- holiday_ops.processor.IItemsCache - **DECLARES_PROPERTY** -> holiday_ops.processor.IItemsCache.waitForSync (Runtime property descriptor)
- holiday_ops.processor.IItemsCache - **DECLARES_PROPERTY** -> holiday_ops.processor.IItemsCache.items (Runtime property descriptor)
- holiday_ops.processor.IItemsCache - **DECLARES_PROPERTY** -> holiday_ops.processor.IItemsCache.compatVehiclesCache (Runtime property descriptor)
- holiday_ops.processor.IItemsCache - **DECLARES_METHOD** -> holiday_ops.processor.IItemsCache.update (Runtime class dictionary)
- holiday_ops.processor.IItemsCache - **DECLARES_METHOD** -> holiday_ops.processor.IItemsCache.fini (Runtime class dictionary)
- holiday_ops.processor.IItemsCache - **DECLARES_METHOD** -> holiday_ops.processor.IItemsCache.init (Runtime class dictionary)
- holiday_ops.processor.IItemsCache - **DECLARES_METHOD** -> holiday_ops.processor.IItemsCache.onDisconnected (Runtime class dictionary)
- holiday_ops.processor.BuyCelebrityQuestProcessor - **INHERITS** -> holiday_ops.processor._BuyProcessor (Runtime class __bases__)
- holiday_ops.processor.BuyCelebrityQuestProcessor - **DECLARES_METHOD** -> holiday_ops.processor.BuyCelebrityQuestProcessor._successHandler (Runtime class dictionary)
- holiday_ops.processor.BuyCelebrityQuestProcessor - **DECLARES_METHOD** -> holiday_ops.processor.BuyCelebrityQuestProcessor._request (Runtime class dictionary)
- holiday_ops.processor.SackLevelValidator - **INHERITS** -> gui.shared.gui_items.processors.plugins.SyncValidator (Runtime class __bases__)
- holiday_ops.processor.SackLevelValidator - **DECLARES_METHOD** -> holiday_ops.processor.SackLevelValidator._validate (Runtime class dictionary)
- holiday_ops.processor.BuyCoinsCountValidator - **INHERITS** -> gui.shared.gui_items.processors.plugins.SyncValidator (Runtime class __bases__)
- holiday_ops.processor.BuyCoinsCountValidator - **DECLARES_METHOD** -> holiday_ops.processor.BuyCoinsCountValidator._validate (Runtime class dictionary)
- holiday_ops.processor - **IMPORTS** -> gui.SystemMessages (Runtime module namespace reference)
- holiday_ops.processor.GeneralConfig - **INHERITS** -> __builtin__.object (Runtime class __bases__)
- holiday_ops.processor.GeneralConfig - **DECLARES_METHOD** -> holiday_ops.processor.GeneralConfig.calculateAtmosphereLevel (Runtime class dictionary)
- holiday_ops.processor.GeneralConfig - **DECLARES_METHOD** -> holiday_ops.processor.GeneralConfig.getMaxNameDescriptionID (Runtime class dictionary)
- holiday_ops.processor.GeneralConfig - **DECLARES_METHOD** -> holiday_ops.processor.GeneralConfig.getSurpriseToken (Runtime class dictionary)
- holiday_ops.processor.GeneralConfig - **DECLARES_METHOD** -> holiday_ops.processor.GeneralConfig.calculateReceivedValueByInitial (Runtime class dictionary)
- holiday_ops.processor.GeneralConfig - **DECLARES_METHOD** -> holiday_ops.processor.GeneralConfig.getEventEndTime (Runtime class dictionary)
- holiday_ops.processor.GeneralConfig - **DECLARES_METHOD** -> holiday_ops.processor.GeneralConfig.makeHangarNameMask (Runtime class dictionary)
- holiday_ops.processor.GeneralConfig - **DECLARES_METHOD** -> holiday_ops.processor.GeneralConfig.getRandomNameIDs (Runtime class dictionary)
- holiday_ops.processor.GeneralConfig - **DECLARES_METHOD** -> holiday_ops.processor.GeneralConfig.getMaxLevelLimit (Runtime class dictionary)
- holiday_ops.processor.GeneralConfig - **DECLARES_METHOD** -> holiday_ops.processor.GeneralConfig.getAtmosphereProgress (Runtime class dictionary)
- holiday_ops.processor.GeneralConfig - **DECLARES_METHOD** -> holiday_ops.processor.GeneralConfig.getMaxNameTitleID (Runtime class dictionary)
- holiday_ops.processor.GeneralConfig - **DECLARES_METHOD** -> holiday_ops.processor.GeneralConfig.getTokenExpiryTime (Runtime class dictionary)
- holiday_ops.processor.GeneralConfig - **DECLARES_METHOD** -> holiday_ops.processor.GeneralConfig.getEventStartTime (Runtime class dictionary)
- holiday_ops.processor.GeneralConfig - **DECLARES_METHOD** -> holiday_ops.processor.GeneralConfig.calculateInitialValueByReceived (Runtime class dictionary)
- holiday_ops.processor.GeneralConfig - **DECLARES_METHOD** -> holiday_ops.processor.GeneralConfig.parseHangarNameMask (Runtime class dictionary)
- holiday_ops.processor.GeneralConfig - **DECLARES_METHOD** -> holiday_ops.processor.GeneralConfig.getFriendServiceEnabled (Runtime class dictionary)
- holiday_ops.processor.GeneralConfig - **DECLARES_METHOD** -> holiday_ops.processor.GeneralConfig.getResourceConverterCoefficients (Runtime class dictionary)
- holiday_ops.processor.GeneralConfig - **DECLARES_METHOD** -> holiday_ops.processor.GeneralConfig.getHangarNameRerollToken (Runtime class dictionary)
- holiday_ops.processor.GeneralConfig - **DECLARES_METHOD** -> holiday_ops.processor.GeneralConfig.getFriendServiceRequestDelay (Runtime class dictionary)
- holiday_ops.processor.GeneralConfig - **DECLARES_METHOD** -> holiday_ops.processor.GeneralConfig.getHangarNameSetToken (Runtime class dictionary)
- holiday_ops.processor.GeneralConfig - **DECLARES_METHOD** -> holiday_ops.processor.GeneralConfig.getAtmosphereLevelLimits (Runtime class dictionary)
- holiday_ops.processor.GeneralConfig - **DECLARES_METHOD** -> holiday_ops.processor.GeneralConfig.calculateLevelByPoints (Runtime class dictionary)