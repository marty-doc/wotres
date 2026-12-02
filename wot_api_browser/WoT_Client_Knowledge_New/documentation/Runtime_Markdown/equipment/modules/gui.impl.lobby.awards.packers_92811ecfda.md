# gui.impl.lobby.awards.packers

- **Source:** REPL
- **Source Status:** CONFIRMED
- **Topic:** Equipment and Consumables
- **Identifier:** REPL://module/gui.impl.lobby.awards.packers
- **Objects:** 168
- **Updated:** 2026-12-02 11:10:31

## Objects

### gui.impl.lobby.awards.packers

- Type: module
- Evidence Levels: CONFIRMED

**Representation:**

scripts/client/gui/impl/lobby/awards/packers.pyc

**Attributes and Metadata (JSON):**

{
  "attribute_count": 53, 
  "attribute_names": [
    "AsyncBonusUIPacker", 
    "BACKPORT_TOOLTIP_CONTENT_ID", 
    "BaseBonusUIPacker", 
    "BonusUIPacker", 
    "Customization3Dand2DbonusUIPacker", 
    "CustomizationBonusUIPacker", 
    "IItemsCache", 
    "IOffersDataProvider", 
    "IPurchaseCache", 
    "MultiAwardVehiclesBonusUIPacker", 
    "OFFER_TOKEN_PREFIX", 
    "R", 
    "RentType", 
    "RentTypeEnum", 
    "RewardModel", 
    "SupportedTokenTypes", 
    "TOOLTIPS_CONSTANTS", 
    "TokenDataPrefetcher", 
    "TooltipData", 
    "VEH_COMP_R_ID", 
    "VEH_FOR_CHOOSE_ID", 
    "VehiclesBonusUIPacker", 
    "_AdditionalCustomizationBonusUIPacker", 
    "_GAMEPLAY_TO_UI_RENT_MAPPING", 
    "_LOCAL_FOLDER_NAME", 
    "_MultiProductAwardTokenBonusUIPacker", 
    "_TmanTemplateProductBonusPacker", 
    "_convertRentType", 
    "_getOffersTokenStateData", 
    "_logger", 
    "adisp_async", 
    "adisp_process", 
    "backport", 
    "createTooltipData", 
    "dependency", 
    "getAdditionalAwardsBonusPacker", 
    "getDefaultBonusPackersMap", 
    "getIconResourceName", 
    "getMultipleProductAwardsBonusPacker", 
    "getNationLessName", 
    "getRecruitInfo", 
    "getVehicleUIData", 
    "int2roman", 
    "logging", 
    "makeTooltip", 
    "tankmen", 
    "typing"
  ]
}

**Additional Topics:** User Interface

### gui.impl.lobby.awards.packers.AsyncBonusUIPacker

- Type: class
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "attribute_count": 4, 
  "attribute_names": [
    "requestData", 
    "requestToolTip"
  ], 
  "bases": [
    "gui.shared.missions.packers.bonus.BonusUIPacker"
  ]
}

**Additional Topics:** Client-Server Communication, User Interface

### gui.impl.lobby.awards.packers.AsyncBonusUIPacker.requestData

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (*args, **kwargs)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.awards.packers.AsyncBonusUIPacker"
}

**Additional Topics:** Client-Server Communication, User Interface, Missions and Objectives

### gui.impl.lobby.awards.packers.AsyncBonusUIPacker.requestToolTip

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (*args, **kwargs)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.awards.packers.AsyncBonusUIPacker"
}

**Additional Topics:** Client-Server Communication, User Interface, Missions and Objectives

### gui.impl.lobby.awards.packers.BACKPORT_TOOLTIP_CONTENT_ID

- Type: constant
- Evidence Levels: CONFIRMED

**Representation:**

61986

**Attributes and Metadata (JSON):**

{
  "value_type": "__builtin__.int"
}

**Additional Topics:** User Interface

### gui.impl.lobby.awards.packers.BaseBonusUIPacker

- Type: class
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "attribute_count": 16, 
  "attribute_names": [
    "_BaseBonusUIPacker__collections", 
    "_getContentId", 
    "_getToolTip", 
    "_isCollectionItem", 
    "_pack", 
    "_packCommon", 
    "asyncGetToolTip", 
    "asyncPack", 
    "getContentId", 
    "getToolTip", 
    "isAsync", 
    "pack"
  ], 
  "bases": [
    "__builtin__.object"
  ]
}

**Additional Topics:** User Interface

### gui.impl.lobby.awards.packers.BaseBonusUIPacker._getContentId

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (cls, bonus)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.awards.packers.BaseBonusUIPacker"
}

**Additional Topics:** User Interface

### gui.impl.lobby.awards.packers.BaseBonusUIPacker._getToolTip

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (cls, bonus)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.awards.packers.BaseBonusUIPacker"
}

**Additional Topics:** User Interface

### gui.impl.lobby.awards.packers.BaseBonusUIPacker._isCollectionItem

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (cls, collectionItemID)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.awards.packers.BaseBonusUIPacker"
}

**Additional Topics:** User Interface

### gui.impl.lobby.awards.packers.BaseBonusUIPacker._pack

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (cls, bonus)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.awards.packers.BaseBonusUIPacker"
}

**Additional Topics:** User Interface

### gui.impl.lobby.awards.packers.BaseBonusUIPacker._packCommon

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (cls, bonus, model)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.awards.packers.BaseBonusUIPacker"
}

**Additional Topics:** User Interface

### gui.impl.lobby.awards.packers.BaseBonusUIPacker.asyncGetToolTip

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.awards.packers.BaseBonusUIPacker"
}

**Additional Topics:** Client-Server Communication, User Interface

### gui.impl.lobby.awards.packers.BaseBonusUIPacker.asyncPack

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.awards.packers.BaseBonusUIPacker"
}

**Additional Topics:** Client-Server Communication, User Interface

### gui.impl.lobby.awards.packers.BaseBonusUIPacker.getContentId

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (cls, bonus)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.awards.packers.BaseBonusUIPacker"
}

**Additional Topics:** User Interface

### gui.impl.lobby.awards.packers.BaseBonusUIPacker.getToolTip

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (cls, bonus)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.awards.packers.BaseBonusUIPacker"
}

**Additional Topics:** User Interface

### gui.impl.lobby.awards.packers.BaseBonusUIPacker.isAsync

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.awards.packers.BaseBonusUIPacker"
}

**Additional Topics:** Client-Server Communication, User Interface

### gui.impl.lobby.awards.packers.BaseBonusUIPacker.pack

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (cls, bonus)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.awards.packers.BaseBonusUIPacker"
}

**Additional Topics:** User Interface

### gui.impl.lobby.awards.packers.BonusUIPacker

- Type: class
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "attribute_count": 10, 
  "attribute_names": [
    "_getBonusPacker", 
    "getContentId", 
    "getPackers", 
    "getToolTip", 
    "pack"
  ], 
  "bases": [
    "__builtin__.object"
  ]
}

**Additional Topics:** User Interface

### gui.impl.lobby.awards.packers.BonusUIPacker._getBonusPacker

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, bonusName)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.awards.packers.BonusUIPacker"
}

**Additional Topics:** User Interface

### gui.impl.lobby.awards.packers.BonusUIPacker.getContentId

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, bonus)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.awards.packers.BonusUIPacker"
}

**Additional Topics:** User Interface

### gui.impl.lobby.awards.packers.BonusUIPacker.getPackers

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.awards.packers.BonusUIPacker"
}

**Additional Topics:** User Interface

### gui.impl.lobby.awards.packers.BonusUIPacker.getToolTip

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, bonus)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.awards.packers.BonusUIPacker"
}

**Additional Topics:** User Interface

### gui.impl.lobby.awards.packers.BonusUIPacker.pack

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, bonus)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.awards.packers.BonusUIPacker"
}

**Additional Topics:** User Interface

### gui.impl.lobby.awards.packers.Customization3Dand2DbonusUIPacker

- Type: class
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "attribute_count": 4, 
  "attribute_names": [
    "_3D_STYLE_ICON_NAME", 
    "_packSingleBonus"
  ], 
  "bases": [
    "gui.shared.missions.packers.bonus.CustomizationBonusUIPacker"
  ]
}

**Additional Topics:** Vehicle Customization, User Interface, Hangar and Garage

### gui.impl.lobby.awards.packers.Customization3Dand2DbonusUIPacker._packSingleBonus

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (cls, bonus, item, label)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.awards.packers.Customization3Dand2DbonusUIPacker"
}

**Additional Topics:** Vehicle Customization, User Interface, Hangar and Garage

### gui.impl.lobby.awards.packers.CustomizationBonusUIPacker

- Type: class
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "attribute_count": 8, 
  "attribute_names": [
    "_getBonusModel", 
    "_getContentId", 
    "_getToolTip", 
    "_getToolTipData", 
    "_pack", 
    "_packSingleBonus"
  ], 
  "bases": [
    "gui.shared.missions.packers.bonus.BaseBonusUIPacker"
  ]
}

**Additional Topics:** Vehicle Customization, User Interface, Hangar and Garage

### gui.impl.lobby.awards.packers.CustomizationBonusUIPacker._getBonusModel

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (cls)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.awards.packers.CustomizationBonusUIPacker"
}

**Additional Topics:** Battle Modes and Scenarios, Vehicle Customization, User Interface, Hangar and Garage

### gui.impl.lobby.awards.packers.CustomizationBonusUIPacker._getContentId

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (cls, bonus)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.awards.packers.CustomizationBonusUIPacker"
}

**Additional Topics:** Vehicle Customization, User Interface, Hangar and Garage

### gui.impl.lobby.awards.packers.CustomizationBonusUIPacker._getToolTip

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (cls, bonus)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.awards.packers.CustomizationBonusUIPacker"
}

**Additional Topics:** Vehicle Customization, User Interface, Hangar and Garage

### gui.impl.lobby.awards.packers.CustomizationBonusUIPacker._getToolTipData

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (cls, itemCustomization)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.awards.packers.CustomizationBonusUIPacker"
}

**Additional Topics:** Vehicle Customization, User Interface, Hangar and Garage

### gui.impl.lobby.awards.packers.CustomizationBonusUIPacker._pack

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (cls, bonus)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.awards.packers.CustomizationBonusUIPacker"
}

**Additional Topics:** Vehicle Customization, User Interface, Hangar and Garage

### gui.impl.lobby.awards.packers.CustomizationBonusUIPacker._packSingleBonus

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (cls, bonus, item, label)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.awards.packers.CustomizationBonusUIPacker"
}

**Additional Topics:** Vehicle Customization, User Interface, Hangar and Garage

### gui.impl.lobby.awards.packers.IItemsCache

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

### gui.impl.lobby.awards.packers.IItemsCache.compatVehiclesCache

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.impl.lobby.awards.packers.IItemsCache"
}

**Additional Topics:** User Interface, Vehicles

### gui.impl.lobby.awards.packers.IItemsCache.fini

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.awards.packers.IItemsCache"
}

**Additional Topics:** User Interface

### gui.impl.lobby.awards.packers.IItemsCache.init

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.awards.packers.IItemsCache"
}

**Additional Topics:** User Interface

### gui.impl.lobby.awards.packers.IItemsCache.items

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.impl.lobby.awards.packers.IItemsCache"
}

**Additional Topics:** User Interface

### gui.impl.lobby.awards.packers.IItemsCache.onDisconnected

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.awards.packers.IItemsCache"
}

**Additional Topics:** User Interface

### gui.impl.lobby.awards.packers.IItemsCache.update

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.awards.packers.IItemsCache"
}

**Additional Topics:** User Interface

### gui.impl.lobby.awards.packers.IItemsCache.waitForSync

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.impl.lobby.awards.packers.IItemsCache"
}

**Additional Topics:** Client-Server Communication, User Interface

### gui.impl.lobby.awards.packers.IOffersDataProvider

- Type: class
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "attribute_count": 25, 
  "attribute_names": [
    "fini", 
    "getAmountOfGiftsGenerated", 
    "getAvailableOffers", 
    "getAvailableOffersByToken", 
    "getCdnResourcePath", 
    "getOffer", 
    "getOfferByToken", 
    "getReceivedGifts", 
    "getUnlockedOffers", 
    "iAvailableOffers", 
    "iUnlockedOffers", 
    "init", 
    "isBannerSeen", 
    "isCdnResourcesReady", 
    "isOfferAvailable", 
    "isOfferUnlocked", 
    "isSynced", 
    "onOffersUpdated", 
    "start", 
    "stop", 
    "update"
  ], 
  "bases": [
    "__builtin__.object"
  ]
}

**Additional Topics:** User Interface, Store and Purchases

### gui.impl.lobby.awards.packers.IOffersDataProvider.fini

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.awards.packers.IOffersDataProvider"
}

**Additional Topics:** User Interface, Store and Purchases

### gui.impl.lobby.awards.packers.IOffersDataProvider.getAmountOfGiftsGenerated

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, tokenID, mainTokenCount)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.awards.packers.IOffersDataProvider"
}

**Additional Topics:** User Interface, Store and Purchases

### gui.impl.lobby.awards.packers.IOffersDataProvider.getAvailableOffers

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.awards.packers.IOffersDataProvider"
}

**Additional Topics:** User Interface, Store and Purchases

### gui.impl.lobby.awards.packers.IOffersDataProvider.getAvailableOffersByToken

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, token)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.awards.packers.IOffersDataProvider"
}

**Additional Topics:** User Interface, Store and Purchases

### gui.impl.lobby.awards.packers.IOffersDataProvider.getCdnResourcePath

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.awards.packers.IOffersDataProvider"
}

**Additional Topics:** File System and Packages, User Interface, Resources and Configuration, Store and Purchases

### gui.impl.lobby.awards.packers.IOffersDataProvider.getOffer

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, offerID)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.awards.packers.IOffersDataProvider"
}

**Additional Topics:** User Interface, Store and Purchases

### gui.impl.lobby.awards.packers.IOffersDataProvider.getOfferByToken

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, token)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.awards.packers.IOffersDataProvider"
}

**Additional Topics:** User Interface, Store and Purchases

### gui.impl.lobby.awards.packers.IOffersDataProvider.getReceivedGifts

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, offerID)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.awards.packers.IOffersDataProvider"
}

**Additional Topics:** User Interface, Store and Purchases

### gui.impl.lobby.awards.packers.IOffersDataProvider.getUnlockedOffers

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.awards.packers.IOffersDataProvider"
}

**Additional Topics:** User Interface, Store and Purchases

### gui.impl.lobby.awards.packers.IOffersDataProvider.iAvailableOffers

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.awards.packers.IOffersDataProvider"
}

**Additional Topics:** User Interface, Store and Purchases

### gui.impl.lobby.awards.packers.IOffersDataProvider.iUnlockedOffers

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.awards.packers.IOffersDataProvider"
}

**Additional Topics:** User Interface, Store and Purchases

### gui.impl.lobby.awards.packers.IOffersDataProvider.init

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.awards.packers.IOffersDataProvider"
}

**Additional Topics:** User Interface, Store and Purchases

### gui.impl.lobby.awards.packers.IOffersDataProvider.isBannerSeen

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, offerID)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.awards.packers.IOffersDataProvider"
}

**Additional Topics:** User Interface, Store and Purchases

### gui.impl.lobby.awards.packers.IOffersDataProvider.isCdnResourcesReady

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.awards.packers.IOffersDataProvider"
}

**Additional Topics:** Resources and Configuration, User Interface, Store and Purchases

### gui.impl.lobby.awards.packers.IOffersDataProvider.isOfferAvailable

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, tokenID)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.awards.packers.IOffersDataProvider"
}

**Additional Topics:** User Interface, Store and Purchases

### gui.impl.lobby.awards.packers.IOffersDataProvider.isOfferUnlocked

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, tokenID)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.awards.packers.IOffersDataProvider"
}

**Additional Topics:** User Interface, Store and Purchases

### gui.impl.lobby.awards.packers.IOffersDataProvider.isSynced

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.impl.lobby.awards.packers.IOffersDataProvider"
}

**Additional Topics:** Client-Server Communication, User Interface, Store and Purchases

### gui.impl.lobby.awards.packers.IOffersDataProvider.start

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.awards.packers.IOffersDataProvider"
}

**Additional Topics:** User Interface, Store and Purchases

### gui.impl.lobby.awards.packers.IOffersDataProvider.stop

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.awards.packers.IOffersDataProvider"
}

**Additional Topics:** User Interface, Store and Purchases

### gui.impl.lobby.awards.packers.IOffersDataProvider.update

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, diff)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.awards.packers.IOffersDataProvider"
}

**Additional Topics:** User Interface, Store and Purchases

### gui.impl.lobby.awards.packers.IPurchaseCache

- Type: class
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "attribute_count": 10, 
  "attribute_names": [
    "canBeRequestedFromProduct", 
    "fini", 
    "getCachedPurchase", 
    "getProductCode", 
    "init", 
    "requestPurchaseByID"
  ], 
  "bases": [
    "__builtin__.object"
  ]
}

**Additional Topics:** User Interface, Store and Purchases

### gui.impl.lobby.awards.packers.IPurchaseCache.canBeRequestedFromProduct

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, data)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.awards.packers.IPurchaseCache"
}

**Additional Topics:** Store and Purchases, Client-Server Communication, User Interface, Missions and Objectives

### gui.impl.lobby.awards.packers.IPurchaseCache.fini

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.awards.packers.IPurchaseCache"
}

**Additional Topics:** User Interface, Store and Purchases

### gui.impl.lobby.awards.packers.IPurchaseCache.getCachedPurchase

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, pId)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.awards.packers.IPurchaseCache"
}

**Additional Topics:** User Interface, Store and Purchases

### gui.impl.lobby.awards.packers.IPurchaseCache.getProductCode

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, pId)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.awards.packers.IPurchaseCache"
}

**Additional Topics:** Store and Purchases, User Interface

### gui.impl.lobby.awards.packers.IPurchaseCache.init

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.awards.packers.IPurchaseCache"
}

**Additional Topics:** User Interface, Store and Purchases

### gui.impl.lobby.awards.packers.IPurchaseCache.requestPurchaseByID

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (*args, **kwargs)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.awards.packers.IPurchaseCache"
}

**Additional Topics:** Client-Server Communication, User Interface, Missions and Objectives, Store and Purchases

### gui.impl.lobby.awards.packers.MultiAwardVehiclesBonusUIPacker

- Type: class
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "attribute_count": 9, 
  "attribute_names": [
    "_MultiAwardVehiclesBonusUIPacker__convertCompensationTooltip", 
    "_SPECIAL_ALIAS", 
    "_getContentId", 
    "_getVehicleCompensationTooltipContent", 
    "_packCompensationTooltip", 
    "_packTooltip", 
    "_packVehicleBonusModel"
  ], 
  "bases": [
    "gui.shared.missions.packers.bonus.VehiclesBonusUIPacker"
  ]
}

**Additional Topics:** User Interface, Vehicles

### gui.impl.lobby.awards.packers.MultiAwardVehiclesBonusUIPacker._MultiAwardVehiclesBonusUIPacker__convertCompensationTooltip

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (cls, bonusComp, vehicle, tooltipData)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.awards.packers.MultiAwardVehiclesBonusUIPacker"
}

**Additional Topics:** User Interface, Vehicles

### gui.impl.lobby.awards.packers.MultiAwardVehiclesBonusUIPacker._getContentId

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (cls, bonus)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.awards.packers.MultiAwardVehiclesBonusUIPacker"
}

**Additional Topics:** User Interface, Vehicles

### gui.impl.lobby.awards.packers.MultiAwardVehiclesBonusUIPacker._getVehicleCompensationTooltipContent

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (cls)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.awards.packers.MultiAwardVehiclesBonusUIPacker"
}

**Additional Topics:** User Interface, Vehicles

### gui.impl.lobby.awards.packers.MultiAwardVehiclesBonusUIPacker._packCompensationTooltip

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (cls, bonusComp, vehicle)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.awards.packers.MultiAwardVehiclesBonusUIPacker"
}

**Additional Topics:** User Interface, Vehicles

### gui.impl.lobby.awards.packers.MultiAwardVehiclesBonusUIPacker._packTooltip

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (cls, bonus, vehicle, vehInfo)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.awards.packers.MultiAwardVehiclesBonusUIPacker"
}

**Additional Topics:** User Interface, Vehicles

### gui.impl.lobby.awards.packers.MultiAwardVehiclesBonusUIPacker._packVehicleBonusModel

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (cls, bonus, vInfo, isRent, vehicle)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.awards.packers.MultiAwardVehiclesBonusUIPacker"
}

**Additional Topics:** Battle Modes and Scenarios, User Interface, Vehicles

### gui.impl.lobby.awards.packers.OFFER_TOKEN_PREFIX

- Type: constant
- Evidence Levels: CONFIRMED

**Representation:**

offer:

**Attributes and Metadata (JSON):**

{
  "value_type": "__builtin__.str"
}

**Additional Topics:** User Interface, Store and Purchases

### gui.impl.lobby.awards.packers.R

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

**Additional Topics:** XML and Game Configuration, User Interface, Resources and Configuration

### gui.impl.lobby.awards.packers.RentType

- Type: class
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "attribute_count": 12, 
  "attribute_names": [
    "BATTLES_RENT", 
    "NO_RENT", 
    "SEASON_CYCLE_RENT", 
    "SEASON_RENT", 
    "TELECOM_RENT", 
    "TIME_RENT", 
    "WINS_RENT", 
    "WOTPLUS_RENT"
  ], 
  "bases": [
    "__builtin__.object"
  ]
}

**Additional Topics:** User Interface

### gui.impl.lobby.awards.packers.RentTypeEnum

- Type: class
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "attribute_count": 22, 
  "attribute_names": [
    "BATTLES", 
    "DAYS", 
    "NONE", 
    "WINS", 
    "_member_map_", 
    "_member_names_", 
    "_member_type_", 
    "_value2member_map_"
  ], 
  "bases": [
    "enum.IntEnum"
  ]
}

**Additional Topics:** User Interface

### gui.impl.lobby.awards.packers.RentTypeEnum._member_type_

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
  "owner_class": "gui.impl.lobby.awards.packers.RentTypeEnum"
}

**Additional Topics:** User Interface, Localization and Text

### gui.impl.lobby.awards.packers.RewardModel

- Type: class
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "attribute_count": 29, 
  "attribute_names": [
    "_initialize", 
    "getIcon", 
    "getIconBig", 
    "getIconSmall", 
    "getIsFromStorage", 
    "getIsVehicleOnChoice", 
    "getItem", 
    "getItemID", 
    "getUserName", 
    "getVehicleLevel", 
    "getVehicleRentType", 
    "getVehicleRentValue", 
    "getVehicleType", 
    "setIcon", 
    "setIconBig", 
    "setIconSmall", 
    "setIsFromStorage", 
    "setIsVehicleOnChoice", 
    "setItem", 
    "setItemID", 
    "setUserName", 
    "setVehicleLevel", 
    "setVehicleRentType", 
    "setVehicleRentValue", 
    "setVehicleType"
  ], 
  "bases": [
    "gui.impl.gen.view_models.common.missions.bonuses.item_bonus_model.ItemBonusModel"
  ]
}

**Additional Topics:** Battle Modes and Scenarios, User Interface, Progression and Economy

### gui.impl.lobby.awards.packers.RewardModel._initialize

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.awards.packers.RewardModel"
}

**Additional Topics:** Battle Modes and Scenarios, User Interface, Progression and Economy

### gui.impl.lobby.awards.packers.RewardModel.getIcon

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.awards.packers.RewardModel"
}

**Additional Topics:** Battle Modes and Scenarios, User Interface, Progression and Economy

### gui.impl.lobby.awards.packers.RewardModel.getIconBig

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.awards.packers.RewardModel"
}

**Additional Topics:** Battle Modes and Scenarios, User Interface, Progression and Economy

### gui.impl.lobby.awards.packers.RewardModel.getIconSmall

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.awards.packers.RewardModel"
}

**Additional Topics:** Battle Modes and Scenarios, User Interface, Progression and Economy

### gui.impl.lobby.awards.packers.RewardModel.getIsFromStorage

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.awards.packers.RewardModel"
}

**Additional Topics:** Battle Modes and Scenarios, User Interface, Progression and Economy

### gui.impl.lobby.awards.packers.RewardModel.getIsVehicleOnChoice

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.awards.packers.RewardModel"
}

**Additional Topics:** Battle Modes and Scenarios, User Interface, Progression and Economy, Vehicles

### gui.impl.lobby.awards.packers.RewardModel.getItem

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.awards.packers.RewardModel"
}

**Additional Topics:** Battle Modes and Scenarios, User Interface, Progression and Economy

### gui.impl.lobby.awards.packers.RewardModel.getItemID

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.awards.packers.RewardModel"
}

**Additional Topics:** Battle Modes and Scenarios, User Interface, Progression and Economy

### gui.impl.lobby.awards.packers.RewardModel.getUserName

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.awards.packers.RewardModel"
}

**Additional Topics:** Battle Modes and Scenarios, User Interface, Progression and Economy

### gui.impl.lobby.awards.packers.RewardModel.getVehicleLevel

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.awards.packers.RewardModel"
}

**Additional Topics:** Battle Modes and Scenarios, User Interface, Progression and Economy, Vehicles

### gui.impl.lobby.awards.packers.RewardModel.getVehicleRentType

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.awards.packers.RewardModel"
}

**Additional Topics:** Battle Modes and Scenarios, User Interface, Progression and Economy, Vehicles

### gui.impl.lobby.awards.packers.RewardModel.getVehicleRentValue

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.awards.packers.RewardModel"
}

**Additional Topics:** Battle Modes and Scenarios, User Interface, Progression and Economy, Vehicles

### gui.impl.lobby.awards.packers.RewardModel.getVehicleType

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.awards.packers.RewardModel"
}

**Additional Topics:** Battle Modes and Scenarios, User Interface, Progression and Economy, Vehicles

### gui.impl.lobby.awards.packers.RewardModel.setIcon

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, value)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.awards.packers.RewardModel"
}

**Additional Topics:** Battle Modes and Scenarios, User Interface, Progression and Economy

### gui.impl.lobby.awards.packers.RewardModel.setIconBig

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, value)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.awards.packers.RewardModel"
}

**Additional Topics:** Battle Modes and Scenarios, User Interface, Progression and Economy

### gui.impl.lobby.awards.packers.RewardModel.setIconSmall

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, value)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.awards.packers.RewardModel"
}

**Additional Topics:** Battle Modes and Scenarios, User Interface, Progression and Economy

### gui.impl.lobby.awards.packers.RewardModel.setIsFromStorage

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, value)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.awards.packers.RewardModel"
}

**Additional Topics:** Battle Modes and Scenarios, User Interface, Progression and Economy

### gui.impl.lobby.awards.packers.RewardModel.setIsVehicleOnChoice

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, value)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.awards.packers.RewardModel"
}

**Additional Topics:** Battle Modes and Scenarios, User Interface, Progression and Economy, Vehicles

### gui.impl.lobby.awards.packers.RewardModel.setItem

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, value)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.awards.packers.RewardModel"
}

**Additional Topics:** Battle Modes and Scenarios, User Interface, Progression and Economy

### gui.impl.lobby.awards.packers.RewardModel.setItemID

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, value)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.awards.packers.RewardModel"
}

**Additional Topics:** Battle Modes and Scenarios, User Interface, Progression and Economy

### gui.impl.lobby.awards.packers.RewardModel.setUserName

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, value)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.awards.packers.RewardModel"
}

**Additional Topics:** Battle Modes and Scenarios, User Interface, Progression and Economy

### gui.impl.lobby.awards.packers.RewardModel.setVehicleLevel

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, value)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.awards.packers.RewardModel"
}

**Additional Topics:** Battle Modes and Scenarios, User Interface, Progression and Economy, Vehicles

### gui.impl.lobby.awards.packers.RewardModel.setVehicleRentType

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, value)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.awards.packers.RewardModel"
}

**Additional Topics:** Battle Modes and Scenarios, User Interface, Progression and Economy, Vehicles

### gui.impl.lobby.awards.packers.RewardModel.setVehicleRentValue

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, value)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.awards.packers.RewardModel"
}

**Additional Topics:** Battle Modes and Scenarios, User Interface, Progression and Economy, Vehicles

### gui.impl.lobby.awards.packers.RewardModel.setVehicleType

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, value)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.awards.packers.RewardModel"
}

**Additional Topics:** Battle Modes and Scenarios, User Interface, Progression and Economy, Vehicles

### gui.impl.lobby.awards.packers.SupportedTokenTypes

- Type: class
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "attribute_count": 5, 
  "attribute_names": [
    "BATTLE_TOKEN", 
    "PROGRESSION_XP_TOKEN", 
    "TOKENS"
  ], 
  "bases": [
    "shared_utils.CONST_CONTAINER"
  ]
}

**Additional Topics:** User Interface

### gui.impl.lobby.awards.packers.TOOLTIPS_CONSTANTS

- Type: class
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "attribute_count": 419, 
  "attribute_names": [
    "ACCOUNT_COMPLETION", 
    "ACCOUNT_COMPLETION_SET", 
    "ACHIEVEMENT", 
    "ACHIEVEMENTS_SET", 
    "ACHIEVEMENT_ATTR", 
    "ACHIEVEMENT_UI", 
    "ACTION_PRICE", 
    "ACTION_SLOT_PRICE", 
    "ADDITIONAL_AWARDS", 
    "ADDITIONAL_REWARDS", 
    "ADVENT_CALENDAR_CUSTOMIZATION_ITEM", 
    "ADVENT_CALENDAR_SET", 
    "ADVENT_CALENDAR_TANKMAN_NOT_RECRUITED", 
    "AMMUNITION_EMPTY_SLOT", 
    "ARMOR_INSPECTOR_SHELL", 
    "AWARD_BATTLE_BOOSTER", 
    "AWARD_DEMOUNT_KIT", 
    "AWARD_MODULE", 
    "AWARD_SHELL", 
    "AWARD_VEHICLE", 
    "BADGE", 
    "BADGES_SET", 
    "BADGES_SUFFIX_ITEM", 
    "BADGES_SUFFIX_ITEM_UI", 
    "BADGES_SUFFIX_RANKED_ITEM", 
    "BADGES_SUFFIX_RANKED_ITEM_UI", 
    "BADGE_LOYAL_SERVICE", 
    "BASE_VEHICLE_PARAMETERS", 
    "BATTLE_BLOCK_TOOLTIPS", 
    "BATTLE_BOOSTER_BLOCK", 
    "BATTLE_BOOSTER_COMPARE", 
    "BATTLE_CONSUMABLE", 
    "BATTLE_OPT_DEVICE", 
    "BATTLE_OPT_DEVICE_UI", 
    "BATTLE_PASS_GIFT_TOKEN", 
    "BATTLE_PASS_GIFT_TOKEN_UI", 
    "BATTLE_PASS_POINTS", 
    "BATTLE_PASS_SET", 
    "BATTLE_PASS_VEHICLE_POINTS", 
    "BATTLE_ROYALE_BATTLE_PROGRESSION", 
    "BATTLE_ROYALE_COMPLETED_QUESTS_INFO", 
    "BATTLE_ROYALE_MODULES", 
    "BATTLE_ROYALE_MODULES_HANGAR", 
    "BATTLE_ROYALE_SELECTOR_CALENDAR_INFO", 
    "BATTLE_ROYALE_TANKMAN", 
    "BATTLE_STATS_ACHIEVS", 
    "BATTLE_STATS_MARKS_ON_GUN_ACHIEVEMENT", 
    "BLOCKS_DEFAULT_UI", 
    "BLUEPRINTS_SET", 
    "BLUEPRINT_CONVERT_INFO", 
    "BLUEPRINT_EMPTY_SLOT_INFO", 
    "BLUEPRINT_EMPTY_SLOT_UI", 
    "BLUEPRINT_FRAGMENT_INFO", 
    "BLUEPRINT_FRAGMENT_UI", 
    "BLUEPRINT_INFO", 
    "BLUEPRINT_RANDOM_INFO", 
    "BLUEPRINT_RANDOM_NATIONAL_INFO", 
    "BLUEPRINT_UI", 
    "BOOSTER", 
    "BOOSTERS_BOOSTER_INFO", 
    "BOOSTERS_BOOSTER_INFO_UI", 
    "BOOSTERS_QUESTS", 
    "BOOSTERS_SET", 
    "BPCOIN_INFO", 
    "BRCOIN_INFO_FULL_SCREEN", 
    "CAROUSEL_VEHICLE", 
    "CLAN_COMMON_INFO", 
    "CLAN_COMMON_INFO_UI", 
    "CLAN_INFO", 
    "CLAN_INFO_UI", 
    "CLAN_PROFILE_FORT_BUILDING", 
    "CLAN_PROFILE_FORT_BUILDING_UI", 
    "CLAN_PROFILE_REQUEST_ACCPETED", 
    "CLAN_PROFILE_REQUEST_DECLINED", 
    "CLAN_PROFILE_REQUEST_EXPIRED", 
    "CLAN_RESERVE_INFO", 
    "COLLECTION_ITEM", 
    "COLUMN_FIELDS_UI", 
    "COMMANDER_BONUS", 
    "COMMON_SET", 
    "COMPARE_MODULE", 
    "COMPARE_SHELL", 
    "COMPARE_SLOT_MODULE", 
    "COMPLEX", 
    "COMPLEX_UI", 
    "CONTACT", 
    "CONTACT_UI", 
    "CONTEXT_VEHICLE_MODULE", 
    "CREDITS_INFO", 
    "CREDITS_INFO_FULL_SCREEN", 
    "CREDITS_INFO_SIMPLE", 
    "CREDITS_STATS", 
    "CREDITS_STATS_FULL_SCREEN", 
    "CREW_BOOK", 
    "CREW_BOOK_SET", 
    "CREW_BUNDLE_SET", 
    "CREW_PERK_ALT_GF", 
    "CREW_PERK_GF", 
    "CREW_SKILL_UNTRAINED", 
    "CREW_SKIN", 
    "CREW_SKIN_SET", 
    "CRYSTAL_INFO", 
    "CRYSTAL_INFO_FULL_SCREEN", 
    "CRYSTAL_INFO_SIMPLE", 
    "CUSTOMIZATION_ITEM_UI", 
    "CUSTOMIZATION_SET", 
    "CYBER_SPORT_SELECTED_VEHICLE", 
    "CYBER_SPORT_SET", 
    "CYBER_SPORT_SLOT", 
    "CYBER_SPORT_SLOT_SELECTED", 
    "CYBER_SPORT_TEAM", 
    "CYBER_SPORT_UNIT_LEVEL", 
    "CYBER_SPORT_VEHICLE_NOT_READY", 
    "DEFAULT", 
    "DEFAULT_BATTLE_BOOSTER", 
    "DEFAULT_CREW_MEMBER", 
    "DEFAULT_MODULE", 
    "DEFAULT_SHELL", 
    "DEMOUNT_KIT_SET", 
    "DEVELOPMENT_SET", 
    "DIRECT_MODULE", 
    "DOG_TAGS_INFO", 
    "DOG_TAGS_INFO_UI", 
    "EASY_TANK_EQUIP_VEHICLE_ADVANCED_PARAMETERS", 
    "EFFICIENCY_PARAM", 
    "ELEN_SET", 
    "EMPTY_SKILL_GF", 
    "ENVIRONMENT", 
    "ENVIRONMENT_UI", 
    "EPIC_AWARD_BATTLE_BOOSTER", 
    "EPIC_BATTLE_CALENDAR_INFO", 
    "EPIC_BATTLE_COMPLETED_QUESTS_INFO", 
    "EPIC_BATTLE_INSTRUCTION_TOOLTIP", 
    "EPIC_BATTLE_RECERTIFICATION_FORM_TOOLTIP", 
    "EPIC_BATTLE_SELECTOR_INFO", 
    "EPIC_BATTLE_WIDGET_INFO", 
    "EPIC_QUESTS_PREVIEW", 
    "EPIC_RANK_UNLOCK_INFO", 
    "EPIC_SKILL_INFO", 
    "EPIC_SKILL_SLOT_INFO", 
    "EPIC_SKILL_SLOT_SETUP_INFO", 
    "EQUIPMENT_UI", 
    "EQUIP_COIN_INFO", 
    "EQUIP_COIN_INFO_FULL_SCREEN", 
    "EVENT_BOARDS_BADGE", 
    "EVENT_BOARDS_BADGES_GROUP", 
    "EVENT_COIN_INFO", 
    "EVENT_QUESTS_PREVIEW", 
    "EXCHANGE_RATE_DISCOUNT_INFO", 
    "EXCHANGE_RATE_LIMITED_DISCOUNT_INFO", 
    "EXTENDED_AWARD_VEHICLE", 
    "FINAL_STSTS_UI", 
    "FORT_CONSUMABLE_ORDER", 
    "FORT_DIVISION", 
    "FORT_DIVISION_UI", 
    "FORT_POPOVER_DEFRESPROGRESS", 
    "FORT_POPOVER_DEFRESPROGRESS_UI", 
    "FORT_SORTIE", 
    "FORT_SORTIE_SERVER_LIMIT", 
    "FORT_SORTIE_SERVER_LIMIT_UI", 
    "FORT_SORTIE_SET", 
    "FORT_SORTIE_SLOT", 
    "FORT_SORTIE_TIME_LIMIT", 
    "FORT_SORTIE_TIME_LIMIT_UI", 
    "FORT_SORTIE_UI", 
    "FORT_WRONG_TIME", 
    "FREEXP_INFO", 
    "FREEXP_INFO_FULL_SCREEN", 
    "FREEXP_INFO_SIMPLE", 
    "FREE_SHEET", 
    "FREE_SHEET_NOT_ENOUGH", 
    "FREE_SHEET_RETURN", 
    "FREE_SHEET_USED", 
    "FRONTLINE_BATTLE_ABILITY", 
    "FRONTLINE_BATTLE_SET", 
    "FRONTLINE_COUPON", 
    "FRONTLINE_LOBBY_SET", 
    "FRONTLINE_PRICE_DISCOUNT", 
    "FRONTLINE_RANDOM_RESERVE", 
    "FRONTLINE_RANK", 
    "GF_TEST_TOOLTIP", 
    "GLOBAL_RATING", 
    "GOLD_ALTERNATIVE_INFO", 
    "GOLD_ALTERNATIVE_STATS", 
    "GOLD_INFO", 
    "GOLD_INFO_FULL_SCREEN", 
    "GOLD_INFO_SIMPLE", 
    "GOLD_STATS", 
    "GOLD_STATS_FULL_SCREEN", 
    "HANGAR_CARD_MODULE", 
    "HANGAR_CAROUSEL_VEHICLE", 
    "HANGAR_MODULE", 
    "HANGAR_SHELL", 
    "HANGAR_SLOT_MODULE", 
    "HANGAR_SLOT_SPEC", 
    "HANGAR_TUTORIAL_AMMUNITION", 
    "HANGAR_TUTORIAL_AMMUNITION_UI", 
    "HANGAR_TUTORIAL_CUSTOMIZATION_TYPES", 
    "HANGAR_TUTORIAL_CUSTOMIZATION_TYPES_UI", 
    "HANGAR_TUTORIAL_EQUPMENT", 
    "HANGAR_TUTORIAL_EQUPMENT_UI", 
    "HANGAR_TUTORIAL_PERSONAL_CASE_ADDITIONAL", 
    "HANGAR_TUTORIAL_PERSONAL_CASE_ADDITIONAL_UI", 
    "HANGAR_TUTORIAL_PERSONAL_CASE_FREE_SKILLS", 
    "HANGAR_TUTORIAL_PERSONAL_CASE_FREE_SKILLS_UI", 
    "HANGAR_TUTORIAL_PERSONAL_CASE_PERKS", 
    "HANGAR_TUTORIAL_PERSONAL_CASE_PERKS_UI", 
    "HANGAR_TUTORIAL_PERSONAL_CASE_SKILLS", 
    "HANGAR_TUTORIAL_PERSONAL_CASE_SKILLS_UI", 
    "HEADER_BUTTON_INFO", 
    "HISTORICAL_VEHICLE", 
    "IGR_INFO", 
    "IGR_INFO_UI", 
    "INBLOCKS_DEFAULT_UI", 
    "INVENTORY_BATTLE_BOOSTER", 
    "INVENTORY_MODULE", 
    "INVENTORY_SHELL", 
    "INVENTORY_VEHICLE", 
    "LADDER", 
    "LADDER_REGULATIONS", 
    "LADDER_REGULATIONS_UI", 
    "LADDER_UI", 
    "MAP", 
    "MAPBOX_CALENDAR", 
    "MAPBOX_CALENDAR_DAY", 
    "MAPBOX_LOBBY_SET", 
    "MAPBOX_PROGRESSION_PREVIEW", 
    "MAPBOX_SELECTOR_INFO", 
    "MAP_SMALL", 
    "MAP_SMALL_UI", 
    "MAP_UI", 
    "MARATHON_QUESTS_PREVIEW", 
    "MARATHON_SET", 
    "MARKS_ON_GUN_ACHIEVEMENT", 
    "MARKS_ON_GUN_UI", 
    "MARK_OF_MASTERY", 
    "MARK_OF_MASTERY_UI", 
    "MENTOR_ASSIGNMENT", 
    "MENTOR_LICENSE", 
    "MISSIONS_TOKEN", 
    "MISSIONS_TOKEN_UI", 
    "MISSION_VEHICLE", 
    "MISSION_VEHICLE_TYPE", 
    "NATION_CHANGE_BATTLE_BOOSTER", 
    "NATION_CHANGE_HANGAR_MODULE", 
    "NATION_CHANGE_HANGAR_SHELL", 
    "NOT_ENOUGH_MONEY", 
    "OLD_RESERVE_MODULE", 
    "OPERATION", 
    "OPERATIONS_CHAIN_DETAILS", 
    "OPERATION_POSTPONED", 
    "OPTDEV_SLOT_STATE_ACTIVE_SELECTED", 
    "OPTDEV_SLOT_STATE_EMPTY", 
    "OPTDEV_SLOT_STATE_EMPTY_SELECTED", 
    "OPT_DEVICE_EMPTY_SLOT", 
    "PACK_RENT_VEHICLES", 
    "PERSONAL_MISSIONS_MAP_REGION", 
    "PERSONAL_MISSIONS_POINTS", 
    "PERSONAL_MISSIONS_TANKMODULE", 
    "PERSONAL_MISSIONS_TANKWOMAN", 
    "PERSONAL_MISSION_INFO", 
    "PERSONAL_MISSION_OPERATION_DISABLED", 
    "PERSONAL_MISSION_SET", 
    "PERSONAL_QUESTS_PREVIEW", 
    "PERSONAL_RESERVES_WIDGET", 
    "PREVIEW_MODULE", 
    "PRICE_DISCOUNT", 
    "PRIVATE_QUESTS_CHAIN", 
    "PRIVATE_QUESTS_FALLOUT_TILE", 
    "PRIVATE_QUESTS_FEMALE_TANKMAN_AWARD", 
    "PRIVATE_QUESTS_TILE", 
    "PRIVATE_QUESTS_TOKENS_AWARD", 
    "PRIVATE_QUESTS_UI", 
    "QUESTS_PREVIEW", 
    "QUESTS_SET", 
    "QUESTS_VEHICLE_BONUSES", 
    "RANKED_BATTLES_BONUS", 
    "RANKED_BATTLES_EFFICIENCY", 
    "RANKED_BATTLES_LEAGUE", 
    "RANKED_BATTLES_POSITION", 
    "RANKED_BATTLES_RANK", 
    "RANKED_BATTLES_SELECTABLE_REWARD", 
    "RANKED_BATTLES_YEAR_REWARD", 
    "RANKED_CALENDAR_DAY_INFO", 
    "RANKED_CALENDAR_DAY_INFO_EXTENDED", 
    "RANKED_DIVISION_INFO", 
    "RANKED_QUESTS_PREVIEW", 
    "RANKED_SELECTOR_INFO", 
    "RANKED_SET", 
    "RANKED_STEP", 
    "RANKED_UNAVAILABLE_INFO", 
    "REFERRAL_AWARDS", 
    "REFERRAL_BADGE", 
    "REFERRAL_PROGRAM_SET", 
    "REF_SYS_DIRECTS_UI", 
    "REF_SYS_RESERVES_UI", 
    "RESEARCH_BUTTON", 
    "RESERVE_MODULE", 
    "ROYALE_BATTLE_SET", 
    "ROYALE_LOBBY_SET"
  ], 
  "bases": [
    "__builtin__.object"
  ]
}

**Additional Topics:** User Interface

### gui.impl.lobby.awards.packers.TokenDataPrefetcher

- Type: class
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "attribute_count": 5, 
  "attribute_names": [
    "_TokenDataPrefetcher__purchaseCache", 
    "getImageData", 
    "prefetch"
  ], 
  "bases": [
    "gui.impl.lobby.awards.prefetch._IPrefetcher"
  ]
}

**Additional Topics:** User Interface

### gui.impl.lobby.awards.packers.TokenDataPrefetcher.getImageData

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (*args, **kwargs)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.awards.packers.TokenDataPrefetcher"
}

**Additional Topics:** User Interface

### gui.impl.lobby.awards.packers.TokenDataPrefetcher.prefetch

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (*args, **kwargs)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.awards.packers.TokenDataPrefetcher"
}

**Additional Topics:** User Interface

### gui.impl.lobby.awards.packers.TooltipData

- Type: class
- Evidence Levels: CONFIRMED

**Documentation:**

TooltipData(tooltip, isSpecial, specialAlias, specialArgs, isWulfTooltip)

**Attributes and Metadata (JSON):**

{
  "attribute_count": 17, 
  "attribute_names": [
    "_asdict", 
    "_fields", 
    "_make", 
    "_replace", 
    "isSpecial", 
    "isWulfTooltip", 
    "specialAlias", 
    "specialArgs", 
    "tooltip"
  ], 
  "bases": [
    "__builtin__.tuple"
  ]
}

**Additional Topics:** User Interface

### gui.impl.lobby.awards.packers.TooltipData._asdict

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (t)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.awards.packers.TooltipData"
}

**Additional Topics:** User Interface

### gui.impl.lobby.awards.packers.TooltipData._make

- Type: method
- Evidence Levels: CONFIRMED

**Documentation:**

Make a new TooltipData object from a sequence or iterable

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.awards.packers.TooltipData"
}

**Additional Topics:** User Interface

### gui.impl.lobby.awards.packers.TooltipData._replace

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (_self, **kwds)

**Documentation:**

Return a new TooltipData object replacing specified fields with new values

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.awards.packers.TooltipData"
}

**Additional Topics:** User Interface

### gui.impl.lobby.awards.packers.TooltipData.isSpecial

- Type: property
- Evidence Levels: CONFIRMED

**Documentation:**

Alias for field number 1

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.impl.lobby.awards.packers.TooltipData"
}

**Additional Topics:** User Interface

### gui.impl.lobby.awards.packers.TooltipData.isWulfTooltip

- Type: property
- Evidence Levels: CONFIRMED

**Documentation:**

Alias for field number 4

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.impl.lobby.awards.packers.TooltipData"
}

**Additional Topics:** User Interface

### gui.impl.lobby.awards.packers.TooltipData.specialAlias

- Type: property
- Evidence Levels: CONFIRMED

**Documentation:**

Alias for field number 2

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.impl.lobby.awards.packers.TooltipData"
}

**Additional Topics:** User Interface

### gui.impl.lobby.awards.packers.TooltipData.specialArgs

- Type: property
- Evidence Levels: CONFIRMED

**Documentation:**

Alias for field number 3

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.impl.lobby.awards.packers.TooltipData"
}

**Additional Topics:** User Interface

### gui.impl.lobby.awards.packers.TooltipData.tooltip

- Type: property
- Evidence Levels: CONFIRMED

**Documentation:**

Alias for field number 0

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.impl.lobby.awards.packers.TooltipData"
}

**Additional Topics:** User Interface

### gui.impl.lobby.awards.packers.VEH_COMP_R_ID

- Type: constant
- Evidence Levels: CONFIRMED

**Representation:**

61990

**Attributes and Metadata (JSON):**

{
  "value_type": "__builtin__.int"
}

**Additional Topics:** User Interface

### gui.impl.lobby.awards.packers.VEH_FOR_CHOOSE_ID

- Type: constant
- Evidence Levels: CONFIRMED

**Representation:**

66980

**Attributes and Metadata (JSON):**

{
  "value_type": "__builtin__.int"
}

**Additional Topics:** User Interface

### gui.impl.lobby.awards.packers.VehiclesBonusUIPacker

- Type: class
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "attribute_count": 16, 
  "attribute_names": [
    "_SPECIAL_ALIAS", 
    "_createUIName", 
    "_getCompensation", 
    "_getContentId", 
    "_getLabel", 
    "_getRentExpiryTime", 
    "_getToolTip", 
    "_pack", 
    "_packCompensationTooltip", 
    "_packTooltip", 
    "_packTooltips", 
    "_packVehicle", 
    "_packVehicleBonusModel", 
    "_packVehicles"
  ], 
  "bases": [
    "gui.shared.missions.packers.bonus.BaseBonusUIPacker"
  ]
}

**Additional Topics:** User Interface, Vehicles

### gui.impl.lobby.awards.packers.VehiclesBonusUIPacker._createUIName

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (cls, bonus, isRent)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.awards.packers.VehiclesBonusUIPacker"
}

**Additional Topics:** User Interface, Vehicles

### gui.impl.lobby.awards.packers.VehiclesBonusUIPacker._getCompensation

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (cls, vehicle, bonus)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.awards.packers.VehiclesBonusUIPacker"
}

**Additional Topics:** User Interface, Vehicles

### gui.impl.lobby.awards.packers.VehiclesBonusUIPacker._getContentId

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (cls, bonus)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.awards.packers.VehiclesBonusUIPacker"
}

**Additional Topics:** User Interface, Vehicles

### gui.impl.lobby.awards.packers.VehiclesBonusUIPacker._getLabel

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (cls, vehicle)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.awards.packers.VehiclesBonusUIPacker"
}

**Additional Topics:** User Interface, Vehicles

### gui.impl.lobby.awards.packers.VehiclesBonusUIPacker._getRentExpiryTime

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (rentDays)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.awards.packers.VehiclesBonusUIPacker"
}

**Additional Topics:** User Interface, Vehicles

### gui.impl.lobby.awards.packers.VehiclesBonusUIPacker._getToolTip

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (cls, bonus)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.awards.packers.VehiclesBonusUIPacker"
}

**Additional Topics:** User Interface, Vehicles

### gui.impl.lobby.awards.packers.VehiclesBonusUIPacker._pack

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (cls, bonus)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.awards.packers.VehiclesBonusUIPacker"
}

**Additional Topics:** User Interface, Vehicles

### gui.impl.lobby.awards.packers.VehiclesBonusUIPacker._packCompensationTooltip

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (cls, bonusComp, vehicle)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.awards.packers.VehiclesBonusUIPacker"
}

**Additional Topics:** User Interface, Vehicles

### gui.impl.lobby.awards.packers.VehiclesBonusUIPacker._packTooltip

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (cls, bonus, vehicle, vehInfo)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.awards.packers.VehiclesBonusUIPacker"
}

**Additional Topics:** User Interface, Vehicles

### gui.impl.lobby.awards.packers.VehiclesBonusUIPacker._packTooltips

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (cls, bonus, vehicles)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.awards.packers.VehiclesBonusUIPacker"
}

**Additional Topics:** User Interface, Vehicles

### gui.impl.lobby.awards.packers.VehiclesBonusUIPacker._packVehicle

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (cls, bonus, vehInfo, vehicle)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.awards.packers.VehiclesBonusUIPacker"
}

**Additional Topics:** User Interface, Vehicles

### gui.impl.lobby.awards.packers.VehiclesBonusUIPacker._packVehicleBonusModel

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (cls, bonus, vehInfo, isRent, vehicle)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.awards.packers.VehiclesBonusUIPacker"
}

**Additional Topics:** Battle Modes and Scenarios, User Interface, Vehicles

### gui.impl.lobby.awards.packers.VehiclesBonusUIPacker._packVehicles

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (cls, bonus, vehicles)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.awards.packers.VehiclesBonusUIPacker"
}

**Additional Topics:** User Interface, Vehicles

### gui.impl.lobby.awards.packers._AdditionalCustomizationBonusUIPacker

- Type: class
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "attribute_count": 3, 
  "attribute_names": [
    "_packSingleBonus"
  ], 
  "bases": [
    "gui.shared.missions.packers.bonus.CustomizationBonusUIPacker"
  ]
}

**Additional Topics:** Vehicle Customization, User Interface, Hangar and Garage

### gui.impl.lobby.awards.packers._AdditionalCustomizationBonusUIPacker._packSingleBonus

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (cls, bonus, item, label)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.awards.packers._AdditionalCustomizationBonusUIPacker"
}

**Additional Topics:** Vehicle Customization, User Interface, Hangar and Garage

### gui.impl.lobby.awards.packers._LOCAL_FOLDER_NAME

- Type: constant
- Evidence Levels: CONFIRMED

**Representation:**

multiple_awards

**Attributes and Metadata (JSON):**

{
  "value_type": "__builtin__.str"
}

**Additional Topics:** User Interface

### gui.impl.lobby.awards.packers._MultiProductAwardTokenBonusUIPacker

- Type: class
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "attribute_count": 10, 
  "attribute_names": [
    "_MultiProductAwardTokenBonusUIPacker__itemsCache", 
    "_MultiProductAwardTokenBonusUIPacker__offersProvider", 
    "_MultiProductAwardTokenBonusUIPacker__purchaseCache", 
    "_getContentId", 
    "asyncGetToolTip", 
    "asyncPack", 
    "isAsync"
  ], 
  "bases": [
    "gui.shared.missions.packers.bonus.BaseBonusUIPacker"
  ]
}

**Additional Topics:** User Interface, Store and Purchases

### gui.impl.lobby.awards.packers._MultiProductAwardTokenBonusUIPacker._getContentId

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (cls, bonus)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.awards.packers._MultiProductAwardTokenBonusUIPacker"
}

**Additional Topics:** User Interface, Store and Purchases

### gui.impl.lobby.awards.packers._MultiProductAwardTokenBonusUIPacker.asyncGetToolTip

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (*args, **kwargs)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.awards.packers._MultiProductAwardTokenBonusUIPacker"
}

**Additional Topics:** Client-Server Communication, User Interface, Store and Purchases

### gui.impl.lobby.awards.packers._MultiProductAwardTokenBonusUIPacker.asyncPack

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (*args, **kwargs)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.awards.packers._MultiProductAwardTokenBonusUIPacker"
}

**Additional Topics:** Client-Server Communication, User Interface, Store and Purchases

### gui.impl.lobby.awards.packers._MultiProductAwardTokenBonusUIPacker.isAsync

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.awards.packers._MultiProductAwardTokenBonusUIPacker"
}

**Additional Topics:** Client-Server Communication, User Interface, Store and Purchases

### gui.impl.lobby.awards.packers._TmanTemplateProductBonusPacker

- Type: class
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "attribute_count": 12, 
  "attribute_names": [
    "_TmanTemplateProductBonusPacker__getBonusImageName", 
    "_TmanTemplateProductBonusPacker__isBigImageUsed", 
    "_getContentId", 
    "_getProductToken", 
    "_packTmanLocalTemplateToken", 
    "_packTmanTemplateToken", 
    "asyncGetToolTip", 
    "asyncPack", 
    "isAsync"
  ], 
  "bases": [
    "gui.shared.missions.packers.bonus.BaseBonusUIPacker"
  ]
}

**Additional Topics:** User Interface, Store and Purchases

### gui.impl.lobby.awards.packers._TmanTemplateProductBonusPacker._TmanTemplateProductBonusPacker__getBonusImageName

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (cls, recruitInfo)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.awards.packers._TmanTemplateProductBonusPacker"
}

**Additional Topics:** User Interface, Store and Purchases

### gui.impl.lobby.awards.packers._TmanTemplateProductBonusPacker._getContentId

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (cls, bonus)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.awards.packers._TmanTemplateProductBonusPacker"
}

**Additional Topics:** User Interface, Store and Purchases

### gui.impl.lobby.awards.packers._TmanTemplateProductBonusPacker._getProductToken

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (cls, tokenName)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.awards.packers._TmanTemplateProductBonusPacker"
}

**Additional Topics:** User Interface, Store and Purchases

### gui.impl.lobby.awards.packers._TmanTemplateProductBonusPacker._packTmanLocalTemplateToken

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (cls, tokenID)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.awards.packers._TmanTemplateProductBonusPacker"
}

**Additional Topics:** User Interface, Store and Purchases

### gui.impl.lobby.awards.packers._TmanTemplateProductBonusPacker._packTmanTemplateToken

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (*args, **kwargs)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.awards.packers._TmanTemplateProductBonusPacker"
}

**Additional Topics:** User Interface, Store and Purchases

### gui.impl.lobby.awards.packers._TmanTemplateProductBonusPacker.asyncGetToolTip

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (*args, **kwargs)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.awards.packers._TmanTemplateProductBonusPacker"
}

**Additional Topics:** Client-Server Communication, User Interface, Store and Purchases

### gui.impl.lobby.awards.packers._TmanTemplateProductBonusPacker.asyncPack

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (*args, **kwargs)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.awards.packers._TmanTemplateProductBonusPacker"
}

**Additional Topics:** Client-Server Communication, User Interface, Store and Purchases

### gui.impl.lobby.awards.packers._TmanTemplateProductBonusPacker.isAsync

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.awards.packers._TmanTemplateProductBonusPacker"
}

**Additional Topics:** Client-Server Communication, User Interface, Store and Purchases

### gui.impl.lobby.awards.packers._convertRentType

- Type: function
- Evidence Levels: CONFIRMED
- Signature: (gpRentType)

**Attributes and Metadata (JSON):**

{
  "callable": true
}

**Additional Topics:** User Interface

### gui.impl.lobby.awards.packers._getOffersTokenStateData

- Type: function
- Evidence Levels: CONFIRMED
- Signature: (offers)

**Attributes and Metadata (JSON):**

{
  "callable": true
}

**Additional Topics:** User Interface, Store and Purchases

### gui.impl.lobby.awards.packers._logger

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

**Additional Topics:** User Interface, Logging and Diagnostics

### gui.impl.lobby.awards.packers.adisp_async

- Type: function
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "callable": true
}

**Additional Topics:** Client-Server Communication, User Interface

### gui.impl.lobby.awards.packers.adisp_process

- Type: function
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "callable": true
}

**Additional Topics:** User Interface, Platform and System Integration

### gui.impl.lobby.awards.packers.createTooltipData

- Type: function
- Evidence Levels: CONFIRMED
- Signature: (tooltip=, isSpecial=False, specialAlias=, specialArgs=, isWulfTooltip=False)

**Attributes and Metadata (JSON):**

{
  "callable": true
}

**Additional Topics:** User Interface

### gui.impl.lobby.awards.packers.getAdditionalAwardsBonusPacker

- Type: function
- Evidence Levels: CONFIRMED
- Signature: ()

**Attributes and Metadata (JSON):**

{
  "callable": true
}

**Additional Topics:** User Interface

### gui.impl.lobby.awards.packers.getDefaultBonusPackersMap

- Type: function
- Evidence Levels: CONFIRMED
- Signature: ()

**Attributes and Metadata (JSON):**

{
  "callable": true
}

**Additional Topics:** User Interface

### gui.impl.lobby.awards.packers.getIconResourceName

- Type: function
- Evidence Levels: CONFIRMED
- Signature: (vehicleName)

**Attributes and Metadata (JSON):**

{
  "callable": true
}

**Additional Topics:** User Interface, Resources and Configuration

### gui.impl.lobby.awards.packers.getMultipleProductAwardsBonusPacker

- Type: function
- Evidence Levels: CONFIRMED
- Signature: (productCode)

**Attributes and Metadata (JSON):**

{
  "callable": true
}

**Additional Topics:** User Interface, Store and Purchases

### gui.impl.lobby.awards.packers.getNationLessName

- Type: function
- Evidence Levels: CONFIRMED
- Signature: (vehicleName)

**Attributes and Metadata (JSON):**

{
  "callable": true
}

**Additional Topics:** User Interface

### gui.impl.lobby.awards.packers.getRecruitInfo

- Type: function
- Evidence Levels: CONFIRMED
- Signature: (recruitID)

**Attributes and Metadata (JSON):**

{
  "callable": true
}

**Additional Topics:** User Interface

### gui.impl.lobby.awards.packers.getVehicleUIData

- Type: function
- Evidence Levels: CONFIRMED
- Signature: (vehicle)

**Attributes and Metadata (JSON):**

{
  "callable": true
}

**Additional Topics:** User Interface, Vehicles

### gui.impl.lobby.awards.packers.int2roman

- Type: function
- Evidence Levels: CONFIRMED
- Signature: (number)

**Attributes and Metadata (JSON):**

{
  "callable": true
}

**Additional Topics:** User Interface

### gui.impl.lobby.awards.packers.makeTooltip

- Type: function
- Evidence Levels: CONFIRMED
- Signature: (header=, body=, note=, attention=)

**Attributes and Metadata (JSON):**

{
  "callable": true
}

**Additional Topics:** User Interface

## Relationships

- gui.impl.lobby.awards.packers.CustomizationBonusUIPacker - **INHERITS** -> gui.shared.missions.packers.bonus.BaseBonusUIPacker (Runtime class __bases__)
- gui.impl.lobby.awards.packers.CustomizationBonusUIPacker - **DECLARES_METHOD** -> gui.impl.lobby.awards.packers.CustomizationBonusUIPacker._getToolTip (Runtime class dictionary)
- gui.impl.lobby.awards.packers.CustomizationBonusUIPacker - **DECLARES_METHOD** -> gui.impl.lobby.awards.packers.CustomizationBonusUIPacker._getToolTipData (Runtime class dictionary)
- gui.impl.lobby.awards.packers.CustomizationBonusUIPacker - **DECLARES_METHOD** -> gui.impl.lobby.awards.packers.CustomizationBonusUIPacker._packSingleBonus (Runtime class dictionary)
- gui.impl.lobby.awards.packers.CustomizationBonusUIPacker - **DECLARES_METHOD** -> gui.impl.lobby.awards.packers.CustomizationBonusUIPacker._getContentId (Runtime class dictionary)
- gui.impl.lobby.awards.packers.CustomizationBonusUIPacker - **DECLARES_METHOD** -> gui.impl.lobby.awards.packers.CustomizationBonusUIPacker._getBonusModel (Runtime class dictionary)
- gui.impl.lobby.awards.packers.CustomizationBonusUIPacker - **DECLARES_METHOD** -> gui.impl.lobby.awards.packers.CustomizationBonusUIPacker._pack (Runtime class dictionary)
- gui.impl.lobby.awards.packers.TOOLTIPS_CONSTANTS - **INHERITS** -> __builtin__.object (Runtime class __bases__)
- gui.impl.lobby.awards.packers.VehiclesBonusUIPacker - **INHERITS** -> gui.shared.missions.packers.bonus.BaseBonusUIPacker (Runtime class __bases__)
- gui.impl.lobby.awards.packers.VehiclesBonusUIPacker - **DECLARES_METHOD** -> gui.impl.lobby.awards.packers.VehiclesBonusUIPacker._getToolTip (Runtime class dictionary)
- gui.impl.lobby.awards.packers.VehiclesBonusUIPacker - **DECLARES_METHOD** -> gui.impl.lobby.awards.packers.VehiclesBonusUIPacker._packVehicle (Runtime class dictionary)
- gui.impl.lobby.awards.packers.VehiclesBonusUIPacker - **DECLARES_METHOD** -> gui.impl.lobby.awards.packers.VehiclesBonusUIPacker._packTooltip (Runtime class dictionary)
- gui.impl.lobby.awards.packers.VehiclesBonusUIPacker - **DECLARES_METHOD** -> gui.impl.lobby.awards.packers.VehiclesBonusUIPacker._packVehicles (Runtime class dictionary)
- gui.impl.lobby.awards.packers.VehiclesBonusUIPacker - **DECLARES_METHOD** -> gui.impl.lobby.awards.packers.VehiclesBonusUIPacker._getCompensation (Runtime class dictionary)
- gui.impl.lobby.awards.packers.VehiclesBonusUIPacker - **DECLARES_METHOD** -> gui.impl.lobby.awards.packers.VehiclesBonusUIPacker._packTooltips (Runtime class dictionary)
- gui.impl.lobby.awards.packers.VehiclesBonusUIPacker - **DECLARES_METHOD** -> gui.impl.lobby.awards.packers.VehiclesBonusUIPacker._createUIName (Runtime class dictionary)
- gui.impl.lobby.awards.packers.VehiclesBonusUIPacker - **DECLARES_METHOD** -> gui.impl.lobby.awards.packers.VehiclesBonusUIPacker._getRentExpiryTime (Runtime class dictionary)
- gui.impl.lobby.awards.packers.VehiclesBonusUIPacker - **DECLARES_METHOD** -> gui.impl.lobby.awards.packers.VehiclesBonusUIPacker._packVehicleBonusModel (Runtime class dictionary)
- gui.impl.lobby.awards.packers.VehiclesBonusUIPacker - **DECLARES_METHOD** -> gui.impl.lobby.awards.packers.VehiclesBonusUIPacker._getLabel (Runtime class dictionary)
- gui.impl.lobby.awards.packers.VehiclesBonusUIPacker - **DECLARES_METHOD** -> gui.impl.lobby.awards.packers.VehiclesBonusUIPacker._getContentId (Runtime class dictionary)
- gui.impl.lobby.awards.packers.VehiclesBonusUIPacker - **DECLARES_METHOD** -> gui.impl.lobby.awards.packers.VehiclesBonusUIPacker._packCompensationTooltip (Runtime class dictionary)
- gui.impl.lobby.awards.packers.VehiclesBonusUIPacker - **DECLARES_METHOD** -> gui.impl.lobby.awards.packers.VehiclesBonusUIPacker._pack (Runtime class dictionary)
- gui.impl.lobby.awards.packers._TmanTemplateProductBonusPacker - **INHERITS** -> gui.shared.missions.packers.bonus.BaseBonusUIPacker (Runtime class __bases__)
- gui.impl.lobby.awards.packers._TmanTemplateProductBonusPacker - **DECLARES_METHOD** -> gui.impl.lobby.awards.packers._TmanTemplateProductBonusPacker._packTmanLocalTemplateToken (Runtime class dictionary)
- gui.impl.lobby.awards.packers._TmanTemplateProductBonusPacker - **DECLARES_METHOD** -> gui.impl.lobby.awards.packers._TmanTemplateProductBonusPacker.asyncGetToolTip (Runtime class dictionary)
- gui.impl.lobby.awards.packers._TmanTemplateProductBonusPacker - **DECLARES_METHOD** -> gui.impl.lobby.awards.packers._TmanTemplateProductBonusPacker.asyncPack (Runtime class dictionary)
- gui.impl.lobby.awards.packers._TmanTemplateProductBonusPacker - **DECLARES_METHOD** -> gui.impl.lobby.awards.packers._TmanTemplateProductBonusPacker._packTmanTemplateToken (Runtime class dictionary)
- gui.impl.lobby.awards.packers._TmanTemplateProductBonusPacker - **DECLARES_METHOD** -> gui.impl.lobby.awards.packers._TmanTemplateProductBonusPacker._TmanTemplateProductBonusPacker__getBonusImageName (Runtime class dictionary)
- gui.impl.lobby.awards.packers._TmanTemplateProductBonusPacker - **DECLARES_METHOD** -> gui.impl.lobby.awards.packers._TmanTemplateProductBonusPacker._getProductToken (Runtime class dictionary)
- gui.impl.lobby.awards.packers._TmanTemplateProductBonusPacker - **DECLARES_METHOD** -> gui.impl.lobby.awards.packers._TmanTemplateProductBonusPacker.isAsync (Runtime class dictionary)
- gui.impl.lobby.awards.packers._TmanTemplateProductBonusPacker - **DECLARES_METHOD** -> gui.impl.lobby.awards.packers._TmanTemplateProductBonusPacker._getContentId (Runtime class dictionary)
- gui.impl.lobby.awards.packers._MultiProductAwardTokenBonusUIPacker - **INHERITS** -> gui.shared.missions.packers.bonus.BaseBonusUIPacker (Runtime class __bases__)
- gui.impl.lobby.awards.packers._MultiProductAwardTokenBonusUIPacker - **DECLARES_METHOD** -> gui.impl.lobby.awards.packers._MultiProductAwardTokenBonusUIPacker.asyncGetToolTip (Runtime class dictionary)
- gui.impl.lobby.awards.packers._MultiProductAwardTokenBonusUIPacker - **DECLARES_METHOD** -> gui.impl.lobby.awards.packers._MultiProductAwardTokenBonusUIPacker.asyncPack (Runtime class dictionary)
- gui.impl.lobby.awards.packers._MultiProductAwardTokenBonusUIPacker - **DECLARES_METHOD** -> gui.impl.lobby.awards.packers._MultiProductAwardTokenBonusUIPacker.isAsync (Runtime class dictionary)
- gui.impl.lobby.awards.packers._MultiProductAwardTokenBonusUIPacker - **DECLARES_METHOD** -> gui.impl.lobby.awards.packers._MultiProductAwardTokenBonusUIPacker._getContentId (Runtime class dictionary)
- gui.impl.lobby.awards.packers - **IMPORTS** -> gui.impl.backport (Runtime module namespace reference)
- gui.impl.lobby.awards.packers.SupportedTokenTypes - **INHERITS** -> shared_utils.CONST_CONTAINER (Runtime class __bases__)
- gui.impl.lobby.awards.packers._AdditionalCustomizationBonusUIPacker - **INHERITS** -> gui.shared.missions.packers.bonus.CustomizationBonusUIPacker (Runtime class __bases__)
- gui.impl.lobby.awards.packers._AdditionalCustomizationBonusUIPacker - **DECLARES_METHOD** -> gui.impl.lobby.awards.packers._AdditionalCustomizationBonusUIPacker._packSingleBonus (Runtime class dictionary)
- gui.impl.lobby.awards.packers.TokenDataPrefetcher - **INHERITS** -> gui.impl.lobby.awards.prefetch._IPrefetcher (Runtime class __bases__)
- gui.impl.lobby.awards.packers.TokenDataPrefetcher - **DECLARES_METHOD** -> gui.impl.lobby.awards.packers.TokenDataPrefetcher.prefetch (Runtime class dictionary)
- gui.impl.lobby.awards.packers.TokenDataPrefetcher - **DECLARES_METHOD** -> gui.impl.lobby.awards.packers.TokenDataPrefetcher.getImageData (Runtime class dictionary)
- gui.impl.lobby.awards.packers - **IMPORTS** -> items.tankmen (Runtime module namespace reference)
- gui.impl.lobby.awards.packers - **EXPOSES_RUNTIME_INSTANCE** -> BWLogging.BWLogger (Instance found in module global namespace)
- gui.impl.lobby.awards.packers - **IMPORTS** -> typing (Runtime module namespace reference)
- gui.impl.lobby.awards.packers.MultiAwardVehiclesBonusUIPacker - **INHERITS** -> gui.shared.missions.packers.bonus.VehiclesBonusUIPacker (Runtime class __bases__)
- gui.impl.lobby.awards.packers.MultiAwardVehiclesBonusUIPacker - **DECLARES_METHOD** -> gui.impl.lobby.awards.packers.MultiAwardVehiclesBonusUIPacker._MultiAwardVehiclesBonusUIPacker__convertCompensationTooltip (Runtime class dictionary)
- gui.impl.lobby.awards.packers.MultiAwardVehiclesBonusUIPacker - **DECLARES_METHOD** -> gui.impl.lobby.awards.packers.MultiAwardVehiclesBonusUIPacker._getVehicleCompensationTooltipContent (Runtime class dictionary)
- gui.impl.lobby.awards.packers.MultiAwardVehiclesBonusUIPacker - **DECLARES_METHOD** -> gui.impl.lobby.awards.packers.MultiAwardVehiclesBonusUIPacker._packVehicleBonusModel (Runtime class dictionary)
- gui.impl.lobby.awards.packers.MultiAwardVehiclesBonusUIPacker - **DECLARES_METHOD** -> gui.impl.lobby.awards.packers.MultiAwardVehiclesBonusUIPacker._getContentId (Runtime class dictionary)
- gui.impl.lobby.awards.packers.MultiAwardVehiclesBonusUIPacker - **DECLARES_METHOD** -> gui.impl.lobby.awards.packers.MultiAwardVehiclesBonusUIPacker._packCompensationTooltip (Runtime class dictionary)
- gui.impl.lobby.awards.packers.MultiAwardVehiclesBonusUIPacker - **DECLARES_METHOD** -> gui.impl.lobby.awards.packers.MultiAwardVehiclesBonusUIPacker._packTooltip (Runtime class dictionary)
- gui.impl.lobby.awards.packers - **IMPORTS** -> helpers.dependency (Runtime module namespace reference)
- gui.impl.lobby.awards.packers.AsyncBonusUIPacker - **INHERITS** -> gui.shared.missions.packers.bonus.BonusUIPacker (Runtime class __bases__)
- gui.impl.lobby.awards.packers.AsyncBonusUIPacker - **DECLARES_METHOD** -> gui.impl.lobby.awards.packers.AsyncBonusUIPacker.requestData (Runtime class dictionary)
- gui.impl.lobby.awards.packers.AsyncBonusUIPacker - **DECLARES_METHOD** -> gui.impl.lobby.awards.packers.AsyncBonusUIPacker.requestToolTip (Runtime class dictionary)
- gui.impl.lobby.awards.packers.RewardModel - **INHERITS** -> gui.impl.gen.view_models.common.missions.bonuses.item_bonus_model.ItemBonusModel (Runtime class __bases__)
- gui.impl.lobby.awards.packers.RewardModel - **DECLARES_METHOD** -> gui.impl.lobby.awards.packers.RewardModel.getIconSmall (Runtime class dictionary)
- gui.impl.lobby.awards.packers.RewardModel - **DECLARES_METHOD** -> gui.impl.lobby.awards.packers.RewardModel.getVehicleLevel (Runtime class dictionary)
- gui.impl.lobby.awards.packers.RewardModel - **DECLARES_METHOD** -> gui.impl.lobby.awards.packers.RewardModel.setUserName (Runtime class dictionary)
- gui.impl.lobby.awards.packers.RewardModel - **DECLARES_METHOD** -> gui.impl.lobby.awards.packers.RewardModel.setVehicleType (Runtime class dictionary)
- gui.impl.lobby.awards.packers.RewardModel - **DECLARES_METHOD** -> gui.impl.lobby.awards.packers.RewardModel.getIsFromStorage (Runtime class dictionary)
- gui.impl.lobby.awards.packers.RewardModel - **DECLARES_METHOD** -> gui.impl.lobby.awards.packers.RewardModel.getVehicleRentValue (Runtime class dictionary)
- gui.impl.lobby.awards.packers.RewardModel - **DECLARES_METHOD** -> gui.impl.lobby.awards.packers.RewardModel.setIsVehicleOnChoice (Runtime class dictionary)
- gui.impl.lobby.awards.packers.RewardModel - **DECLARES_METHOD** -> gui.impl.lobby.awards.packers.RewardModel.setIsFromStorage (Runtime class dictionary)
- gui.impl.lobby.awards.packers.RewardModel - **DECLARES_METHOD** -> gui.impl.lobby.awards.packers.RewardModel.getItem (Runtime class dictionary)
- gui.impl.lobby.awards.packers.RewardModel - **DECLARES_METHOD** -> gui.impl.lobby.awards.packers.RewardModel.setVehicleLevel (Runtime class dictionary)
- gui.impl.lobby.awards.packers.RewardModel - **DECLARES_METHOD** -> gui.impl.lobby.awards.packers.RewardModel.getUserName (Runtime class dictionary)
- gui.impl.lobby.awards.packers.RewardModel - **DECLARES_METHOD** -> gui.impl.lobby.awards.packers.RewardModel.getIconBig (Runtime class dictionary)
- gui.impl.lobby.awards.packers.RewardModel - **DECLARES_METHOD** -> gui.impl.lobby.awards.packers.RewardModel.getItemID (Runtime class dictionary)
- gui.impl.lobby.awards.packers.RewardModel - **DECLARES_METHOD** -> gui.impl.lobby.awards.packers.RewardModel.setIconSmall (Runtime class dictionary)
- gui.impl.lobby.awards.packers.RewardModel - **DECLARES_METHOD** -> gui.impl.lobby.awards.packers.RewardModel.getIsVehicleOnChoice (Runtime class dictionary)
- gui.impl.lobby.awards.packers.RewardModel - **DECLARES_METHOD** -> gui.impl.lobby.awards.packers.RewardModel.getIcon (Runtime class dictionary)
- gui.impl.lobby.awards.packers.RewardModel - **DECLARES_METHOD** -> gui.impl.lobby.awards.packers.RewardModel._initialize (Runtime class dictionary)
- gui.impl.lobby.awards.packers.RewardModel - **DECLARES_METHOD** -> gui.impl.lobby.awards.packers.RewardModel.setItem (Runtime class dictionary)
- gui.impl.lobby.awards.packers.RewardModel - **DECLARES_METHOD** -> gui.impl.lobby.awards.packers.RewardModel.setItemID (Runtime class dictionary)
- gui.impl.lobby.awards.packers.RewardModel - **DECLARES_METHOD** -> gui.impl.lobby.awards.packers.RewardModel.setVehicleRentValue (Runtime class dictionary)
- gui.impl.lobby.awards.packers.RewardModel - **DECLARES_METHOD** -> gui.impl.lobby.awards.packers.RewardModel.getVehicleType (Runtime class dictionary)
- gui.impl.lobby.awards.packers.RewardModel - **DECLARES_METHOD** -> gui.impl.lobby.awards.packers.RewardModel.setVehicleRentType (Runtime class dictionary)
- gui.impl.lobby.awards.packers.RewardModel - **DECLARES_METHOD** -> gui.impl.lobby.awards.packers.RewardModel.setIcon (Runtime class dictionary)
- gui.impl.lobby.awards.packers.RewardModel - **DECLARES_METHOD** -> gui.impl.lobby.awards.packers.RewardModel.setIconBig (Runtime class dictionary)
- gui.impl.lobby.awards.packers.RewardModel - **DECLARES_METHOD** -> gui.impl.lobby.awards.packers.RewardModel.getVehicleRentType (Runtime class dictionary)
- gui.impl.lobby.awards.packers.IOffersDataProvider - **INHERITS** -> __builtin__.object (Runtime class __bases__)
- gui.impl.lobby.awards.packers.IOffersDataProvider - **DECLARES_METHOD** -> gui.impl.lobby.awards.packers.IOffersDataProvider.isBannerSeen (Runtime class dictionary)
- gui.impl.lobby.awards.packers.IOffersDataProvider - **DECLARES_METHOD** -> gui.impl.lobby.awards.packers.IOffersDataProvider.getCdnResourcePath (Runtime class dictionary)
- gui.impl.lobby.awards.packers.IOffersDataProvider - **DECLARES_METHOD** -> gui.impl.lobby.awards.packers.IOffersDataProvider.stop (Runtime class dictionary)
- gui.impl.lobby.awards.packers.IOffersDataProvider - **DECLARES_METHOD** -> gui.impl.lobby.awards.packers.IOffersDataProvider.getAmountOfGiftsGenerated (Runtime class dictionary)
- gui.impl.lobby.awards.packers.IOffersDataProvider - **DECLARES_METHOD** -> gui.impl.lobby.awards.packers.IOffersDataProvider.update (Runtime class dictionary)
- gui.impl.lobby.awards.packers.IOffersDataProvider - **DECLARES_METHOD** -> gui.impl.lobby.awards.packers.IOffersDataProvider.fini (Runtime class dictionary)
- gui.impl.lobby.awards.packers.IOffersDataProvider - **DECLARES_METHOD** -> gui.impl.lobby.awards.packers.IOffersDataProvider.isCdnResourcesReady (Runtime class dictionary)
- gui.impl.lobby.awards.packers.IOffersDataProvider - **DECLARES_METHOD** -> gui.impl.lobby.awards.packers.IOffersDataProvider.getOffer (Runtime class dictionary)
- gui.impl.lobby.awards.packers.IOffersDataProvider - **DECLARES_METHOD** -> gui.impl.lobby.awards.packers.IOffersDataProvider.iUnlockedOffers (Runtime class dictionary)
- gui.impl.lobby.awards.packers.IOffersDataProvider - **DECLARES_METHOD** -> gui.impl.lobby.awards.packers.IOffersDataProvider.getAvailableOffers (Runtime class dictionary)
- gui.impl.lobby.awards.packers.IOffersDataProvider - **DECLARES_METHOD** -> gui.impl.lobby.awards.packers.IOffersDataProvider.getAvailableOffersByToken (Runtime class dictionary)
- gui.impl.lobby.awards.packers.IOffersDataProvider - **DECLARES_METHOD** -> gui.impl.lobby.awards.packers.IOffersDataProvider.isOfferAvailable (Runtime class dictionary)
- gui.impl.lobby.awards.packers.IOffersDataProvider - **DECLARES_METHOD** -> gui.impl.lobby.awards.packers.IOffersDataProvider.init (Runtime class dictionary)
- gui.impl.lobby.awards.packers.IOffersDataProvider - **DECLARES_PROPERTY** -> gui.impl.lobby.awards.packers.IOffersDataProvider.isSynced (Runtime property descriptor)
- gui.impl.lobby.awards.packers.IOffersDataProvider - **DECLARES_METHOD** -> gui.impl.lobby.awards.packers.IOffersDataProvider.start (Runtime class dictionary)
- gui.impl.lobby.awards.packers.IOffersDataProvider - **DECLARES_METHOD** -> gui.impl.lobby.awards.packers.IOffersDataProvider.getReceivedGifts (Runtime class dictionary)
- gui.impl.lobby.awards.packers.IOffersDataProvider - **DECLARES_METHOD** -> gui.impl.lobby.awards.packers.IOffersDataProvider.isOfferUnlocked (Runtime class dictionary)
- gui.impl.lobby.awards.packers.IOffersDataProvider - **DECLARES_METHOD** -> gui.impl.lobby.awards.packers.IOffersDataProvider.iAvailableOffers (Runtime class dictionary)
- gui.impl.lobby.awards.packers.IOffersDataProvider - **DECLARES_METHOD** -> gui.impl.lobby.awards.packers.IOffersDataProvider.getOfferByToken (Runtime class dictionary)
- gui.impl.lobby.awards.packers.IOffersDataProvider - **DECLARES_METHOD** -> gui.impl.lobby.awards.packers.IOffersDataProvider.getUnlockedOffers (Runtime class dictionary)
- gui.impl.lobby.awards.packers.Customization3Dand2DbonusUIPacker - **INHERITS** -> gui.shared.missions.packers.bonus.CustomizationBonusUIPacker (Runtime class __bases__)
- gui.impl.lobby.awards.packers.Customization3Dand2DbonusUIPacker - **DECLARES_METHOD** -> gui.impl.lobby.awards.packers.Customization3Dand2DbonusUIPacker._packSingleBonus (Runtime class dictionary)
- gui.impl.lobby.awards.packers.IItemsCache - **INHERITS** -> skeletons.gui.shared.utils.requesters.IRequester (Runtime class __bases__)
- gui.impl.lobby.awards.packers.IItemsCache - **DECLARES_PROPERTY** -> gui.impl.lobby.awards.packers.IItemsCache.waitForSync (Runtime property descriptor)
- gui.impl.lobby.awards.packers.IItemsCache - **DECLARES_PROPERTY** -> gui.impl.lobby.awards.packers.IItemsCache.items (Runtime property descriptor)
- gui.impl.lobby.awards.packers.IItemsCache - **DECLARES_PROPERTY** -> gui.impl.lobby.awards.packers.IItemsCache.compatVehiclesCache (Runtime property descriptor)
- gui.impl.lobby.awards.packers.IItemsCache - **DECLARES_METHOD** -> gui.impl.lobby.awards.packers.IItemsCache.update (Runtime class dictionary)
- gui.impl.lobby.awards.packers.IItemsCache - **DECLARES_METHOD** -> gui.impl.lobby.awards.packers.IItemsCache.fini (Runtime class dictionary)
- gui.impl.lobby.awards.packers.IItemsCache - **DECLARES_METHOD** -> gui.impl.lobby.awards.packers.IItemsCache.init (Runtime class dictionary)
- gui.impl.lobby.awards.packers.IItemsCache - **DECLARES_METHOD** -> gui.impl.lobby.awards.packers.IItemsCache.onDisconnected (Runtime class dictionary)
- gui.impl.lobby.awards.packers - **IMPORTS** -> logging (Runtime module namespace reference)
- gui.impl.lobby.awards.packers.TooltipData - **INHERITS** -> __builtin__.tuple (Runtime class __bases__)
- gui.impl.lobby.awards.packers.TooltipData - **DECLARES_METHOD** -> gui.impl.lobby.awards.packers.TooltipData._make (Runtime class dictionary)
- gui.impl.lobby.awards.packers.TooltipData - **DECLARES_PROPERTY** -> gui.impl.lobby.awards.packers.TooltipData.specialArgs (Runtime property descriptor)
- gui.impl.lobby.awards.packers.TooltipData - **DECLARES_METHOD** -> gui.impl.lobby.awards.packers.TooltipData._asdict (Runtime class dictionary)
- gui.impl.lobby.awards.packers.TooltipData - **DECLARES_PROPERTY** -> gui.impl.lobby.awards.packers.TooltipData.isSpecial (Runtime property descriptor)
- gui.impl.lobby.awards.packers.TooltipData - **DECLARES_METHOD** -> gui.impl.lobby.awards.packers.TooltipData._replace (Runtime class dictionary)
- gui.impl.lobby.awards.packers.TooltipData - **DECLARES_PROPERTY** -> gui.impl.lobby.awards.packers.TooltipData.isWulfTooltip (Runtime property descriptor)
- gui.impl.lobby.awards.packers.TooltipData - **DECLARES_PROPERTY** -> gui.impl.lobby.awards.packers.TooltipData.specialAlias (Runtime property descriptor)
- gui.impl.lobby.awards.packers.TooltipData - **DECLARES_PROPERTY** -> gui.impl.lobby.awards.packers.TooltipData.tooltip (Runtime property descriptor)
- gui.impl.lobby.awards.packers.IPurchaseCache - **INHERITS** -> __builtin__.object (Runtime class __bases__)
- gui.impl.lobby.awards.packers.IPurchaseCache - **DECLARES_METHOD** -> gui.impl.lobby.awards.packers.IPurchaseCache.fini (Runtime class dictionary)
- gui.impl.lobby.awards.packers.IPurchaseCache - **DECLARES_METHOD** -> gui.impl.lobby.awards.packers.IPurchaseCache.getProductCode (Runtime class dictionary)
- gui.impl.lobby.awards.packers.IPurchaseCache - **DECLARES_METHOD** -> gui.impl.lobby.awards.packers.IPurchaseCache.init (Runtime class dictionary)
- gui.impl.lobby.awards.packers.IPurchaseCache - **DECLARES_METHOD** -> gui.impl.lobby.awards.packers.IPurchaseCache.canBeRequestedFromProduct (Runtime class dictionary)
- gui.impl.lobby.awards.packers.IPurchaseCache - **DECLARES_METHOD** -> gui.impl.lobby.awards.packers.IPurchaseCache.getCachedPurchase (Runtime class dictionary)
- gui.impl.lobby.awards.packers.IPurchaseCache - **DECLARES_METHOD** -> gui.impl.lobby.awards.packers.IPurchaseCache.requestPurchaseByID (Runtime class dictionary)
- gui.impl.lobby.awards.packers.RentType - **INHERITS** -> __builtin__.object (Runtime class __bases__)
- gui.impl.lobby.awards.packers.BaseBonusUIPacker - **INHERITS** -> __builtin__.object (Runtime class __bases__)
- gui.impl.lobby.awards.packers.BaseBonusUIPacker - **DECLARES_METHOD** -> gui.impl.lobby.awards.packers.BaseBonusUIPacker._getToolTip (Runtime class dictionary)
- gui.impl.lobby.awards.packers.BaseBonusUIPacker - **DECLARES_METHOD** -> gui.impl.lobby.awards.packers.BaseBonusUIPacker.asyncGetToolTip (Runtime class dictionary)
- gui.impl.lobby.awards.packers.BaseBonusUIPacker - **DECLARES_METHOD** -> gui.impl.lobby.awards.packers.BaseBonusUIPacker.getToolTip (Runtime class dictionary)
- gui.impl.lobby.awards.packers.BaseBonusUIPacker - **DECLARES_METHOD** -> gui.impl.lobby.awards.packers.BaseBonusUIPacker.asyncPack (Runtime class dictionary)
- gui.impl.lobby.awards.packers.BaseBonusUIPacker - **DECLARES_METHOD** -> gui.impl.lobby.awards.packers.BaseBonusUIPacker._packCommon (Runtime class dictionary)
- gui.impl.lobby.awards.packers.BaseBonusUIPacker - **DECLARES_METHOD** -> gui.impl.lobby.awards.packers.BaseBonusUIPacker.isAsync (Runtime class dictionary)
- gui.impl.lobby.awards.packers.BaseBonusUIPacker - **DECLARES_METHOD** -> gui.impl.lobby.awards.packers.BaseBonusUIPacker._isCollectionItem (Runtime class dictionary)
- gui.impl.lobby.awards.packers.BaseBonusUIPacker - **DECLARES_METHOD** -> gui.impl.lobby.awards.packers.BaseBonusUIPacker.getContentId (Runtime class dictionary)
- gui.impl.lobby.awards.packers.BaseBonusUIPacker - **DECLARES_METHOD** -> gui.impl.lobby.awards.packers.BaseBonusUIPacker._getContentId (Runtime class dictionary)
- gui.impl.lobby.awards.packers.BaseBonusUIPacker - **DECLARES_METHOD** -> gui.impl.lobby.awards.packers.BaseBonusUIPacker._pack (Runtime class dictionary)
- gui.impl.lobby.awards.packers.BaseBonusUIPacker - **DECLARES_METHOD** -> gui.impl.lobby.awards.packers.BaseBonusUIPacker.pack (Runtime class dictionary)
- gui.impl.lobby.awards.packers.BonusUIPacker - **INHERITS** -> __builtin__.object (Runtime class __bases__)
- gui.impl.lobby.awards.packers.BonusUIPacker - **DECLARES_METHOD** -> gui.impl.lobby.awards.packers.BonusUIPacker._getBonusPacker (Runtime class dictionary)
- gui.impl.lobby.awards.packers.BonusUIPacker - **DECLARES_METHOD** -> gui.impl.lobby.awards.packers.BonusUIPacker.getToolTip (Runtime class dictionary)
- gui.impl.lobby.awards.packers.BonusUIPacker - **DECLARES_METHOD** -> gui.impl.lobby.awards.packers.BonusUIPacker.getContentId (Runtime class dictionary)
- gui.impl.lobby.awards.packers.BonusUIPacker - **DECLARES_METHOD** -> gui.impl.lobby.awards.packers.BonusUIPacker.getPackers (Runtime class dictionary)
- gui.impl.lobby.awards.packers.BonusUIPacker - **DECLARES_METHOD** -> gui.impl.lobby.awards.packers.BonusUIPacker.pack (Runtime class dictionary)
- gui.impl.lobby.awards.packers.RentTypeEnum - **INHERITS** -> enum.IntEnum (Runtime class __bases__)
- gui.impl.lobby.awards.packers.RentTypeEnum - **DECLARES_METHOD** -> gui.impl.lobby.awards.packers.RentTypeEnum._member_type_ (Runtime class dictionary)