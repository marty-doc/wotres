# gui.selectable_reward.bonus_packers

- **Source:** REPL
- **Source Status:** CONFIRMED
- **Topic:** Equipment and Consumables
- **Identifier:** REPL://module/gui.selectable_reward.bonus_packers
- **Objects:** 55
- **Updated:** 2026-12-02 11:15:58

## Objects

### gui.selectable_reward.bonus_packers

- Type: module
- Evidence Levels: CONFIRMED

**Representation:**

scripts/client/gui/selectable_reward/bonus_packers.pyc

**Attributes and Metadata (JSON):**

{
  "attribute_count": 15, 
  "attribute_names": [
    "BACKPORT_TOOLTIP_CONTENT_ID", 
    "BaseBonusUIPacker", 
    "IOffersDataProvider", 
    "SelectableBonusPacker", 
    "TooltipData", 
    "dependency", 
    "first", 
    "getOfferTokenByGift", 
    "typing"
  ]
}

**Additional Topics:** User Interface, Progression and Economy

### gui.selectable_reward.bonus_packers.BACKPORT_TOOLTIP_CONTENT_ID

- Type: constant
- Evidence Levels: CONFIRMED

**Representation:**

61986

**Attributes and Metadata (JSON):**

{
  "value_type": "__builtin__.int"
}

**Additional Topics:** User Interface, Progression and Economy

### gui.selectable_reward.bonus_packers.BaseBonusUIPacker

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

**Additional Topics:** User Interface, Progression and Economy

### gui.selectable_reward.bonus_packers.BaseBonusUIPacker._getContentId

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (cls, bonus)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.selectable_reward.bonus_packers.BaseBonusUIPacker"
}

**Additional Topics:** User Interface, Progression and Economy

### gui.selectable_reward.bonus_packers.BaseBonusUIPacker._getToolTip

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (cls, bonus)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.selectable_reward.bonus_packers.BaseBonusUIPacker"
}

**Additional Topics:** User Interface, Progression and Economy

### gui.selectable_reward.bonus_packers.BaseBonusUIPacker._isCollectionItem

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (cls, collectionItemID)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.selectable_reward.bonus_packers.BaseBonusUIPacker"
}

**Additional Topics:** User Interface, Progression and Economy

### gui.selectable_reward.bonus_packers.BaseBonusUIPacker._pack

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (cls, bonus)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.selectable_reward.bonus_packers.BaseBonusUIPacker"
}

**Additional Topics:** User Interface, Progression and Economy

### gui.selectable_reward.bonus_packers.BaseBonusUIPacker._packCommon

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (cls, bonus, model)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.selectable_reward.bonus_packers.BaseBonusUIPacker"
}

**Additional Topics:** User Interface, Progression and Economy

### gui.selectable_reward.bonus_packers.BaseBonusUIPacker.asyncGetToolTip

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.selectable_reward.bonus_packers.BaseBonusUIPacker"
}

**Additional Topics:** Client-Server Communication, User Interface, Progression and Economy

### gui.selectable_reward.bonus_packers.BaseBonusUIPacker.asyncPack

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.selectable_reward.bonus_packers.BaseBonusUIPacker"
}

**Additional Topics:** Client-Server Communication, User Interface, Progression and Economy

### gui.selectable_reward.bonus_packers.BaseBonusUIPacker.getContentId

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (cls, bonus)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.selectable_reward.bonus_packers.BaseBonusUIPacker"
}

**Additional Topics:** User Interface, Progression and Economy

### gui.selectable_reward.bonus_packers.BaseBonusUIPacker.getToolTip

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (cls, bonus)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.selectable_reward.bonus_packers.BaseBonusUIPacker"
}

**Additional Topics:** User Interface, Progression and Economy

### gui.selectable_reward.bonus_packers.BaseBonusUIPacker.isAsync

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.selectable_reward.bonus_packers.BaseBonusUIPacker"
}

**Additional Topics:** Client-Server Communication, User Interface, Progression and Economy

### gui.selectable_reward.bonus_packers.BaseBonusUIPacker.pack

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (cls, bonus)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.selectable_reward.bonus_packers.BaseBonusUIPacker"
}

**Additional Topics:** User Interface, Progression and Economy

### gui.selectable_reward.bonus_packers.IOffersDataProvider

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

**Additional Topics:** User Interface, Progression and Economy, Store and Purchases

### gui.selectable_reward.bonus_packers.IOffersDataProvider.fini

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.selectable_reward.bonus_packers.IOffersDataProvider"
}

**Additional Topics:** User Interface, Progression and Economy, Store and Purchases

### gui.selectable_reward.bonus_packers.IOffersDataProvider.getAmountOfGiftsGenerated

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, tokenID, mainTokenCount)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.selectable_reward.bonus_packers.IOffersDataProvider"
}

**Additional Topics:** User Interface, Progression and Economy, Store and Purchases

### gui.selectable_reward.bonus_packers.IOffersDataProvider.getAvailableOffers

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.selectable_reward.bonus_packers.IOffersDataProvider"
}

**Additional Topics:** User Interface, Progression and Economy, Store and Purchases

### gui.selectable_reward.bonus_packers.IOffersDataProvider.getAvailableOffersByToken

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, token)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.selectable_reward.bonus_packers.IOffersDataProvider"
}

**Additional Topics:** User Interface, Progression and Economy, Store and Purchases

### gui.selectable_reward.bonus_packers.IOffersDataProvider.getCdnResourcePath

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.selectable_reward.bonus_packers.IOffersDataProvider"
}

**Additional Topics:** File System and Packages, User Interface, Progression and Economy, Resources and Configuration

### gui.selectable_reward.bonus_packers.IOffersDataProvider.getOffer

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, offerID)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.selectable_reward.bonus_packers.IOffersDataProvider"
}

**Additional Topics:** User Interface, Progression and Economy, Store and Purchases

### gui.selectable_reward.bonus_packers.IOffersDataProvider.getOfferByToken

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, token)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.selectable_reward.bonus_packers.IOffersDataProvider"
}

**Additional Topics:** User Interface, Progression and Economy, Store and Purchases

### gui.selectable_reward.bonus_packers.IOffersDataProvider.getReceivedGifts

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, offerID)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.selectable_reward.bonus_packers.IOffersDataProvider"
}

**Additional Topics:** User Interface, Progression and Economy, Store and Purchases

### gui.selectable_reward.bonus_packers.IOffersDataProvider.getUnlockedOffers

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.selectable_reward.bonus_packers.IOffersDataProvider"
}

**Additional Topics:** User Interface, Progression and Economy, Store and Purchases

### gui.selectable_reward.bonus_packers.IOffersDataProvider.iAvailableOffers

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.selectable_reward.bonus_packers.IOffersDataProvider"
}

**Additional Topics:** User Interface, Progression and Economy, Store and Purchases

### gui.selectable_reward.bonus_packers.IOffersDataProvider.iUnlockedOffers

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.selectable_reward.bonus_packers.IOffersDataProvider"
}

**Additional Topics:** User Interface, Progression and Economy, Store and Purchases

### gui.selectable_reward.bonus_packers.IOffersDataProvider.init

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.selectable_reward.bonus_packers.IOffersDataProvider"
}

**Additional Topics:** User Interface, Progression and Economy, Store and Purchases

### gui.selectable_reward.bonus_packers.IOffersDataProvider.isBannerSeen

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, offerID)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.selectable_reward.bonus_packers.IOffersDataProvider"
}

**Additional Topics:** User Interface, Progression and Economy, Store and Purchases

### gui.selectable_reward.bonus_packers.IOffersDataProvider.isCdnResourcesReady

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.selectable_reward.bonus_packers.IOffersDataProvider"
}

**Additional Topics:** Resources and Configuration, User Interface, Progression and Economy, Store and Purchases

### gui.selectable_reward.bonus_packers.IOffersDataProvider.isOfferAvailable

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, tokenID)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.selectable_reward.bonus_packers.IOffersDataProvider"
}

**Additional Topics:** User Interface, Progression and Economy, Store and Purchases

### gui.selectable_reward.bonus_packers.IOffersDataProvider.isOfferUnlocked

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, tokenID)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.selectable_reward.bonus_packers.IOffersDataProvider"
}

**Additional Topics:** User Interface, Progression and Economy, Store and Purchases

### gui.selectable_reward.bonus_packers.IOffersDataProvider.isSynced

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.selectable_reward.bonus_packers.IOffersDataProvider"
}

**Additional Topics:** Client-Server Communication, User Interface, Progression and Economy, Store and Purchases

### gui.selectable_reward.bonus_packers.IOffersDataProvider.start

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.selectable_reward.bonus_packers.IOffersDataProvider"
}

**Additional Topics:** User Interface, Progression and Economy, Store and Purchases

### gui.selectable_reward.bonus_packers.IOffersDataProvider.stop

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.selectable_reward.bonus_packers.IOffersDataProvider"
}

**Additional Topics:** User Interface, Progression and Economy, Store and Purchases

### gui.selectable_reward.bonus_packers.IOffersDataProvider.update

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, diff)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.selectable_reward.bonus_packers.IOffersDataProvider"
}

**Additional Topics:** User Interface, Progression and Economy, Store and Purchases

### gui.selectable_reward.bonus_packers.SelectableBonusPacker

- Type: class
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "attribute_count": 11, 
  "attribute_names": [
    "_SelectableBonusPacker__getBonusOffer", 
    "_SelectableBonusPacker__offersProvider", 
    "_getContentId", 
    "_getToolTip", 
    "_getTooltipSpecialAlias", 
    "_makeRewardItemModel", 
    "_pack", 
    "_packSingleBonus", 
    "getValue"
  ], 
  "bases": [
    "gui.shared.missions.packers.bonus.BaseBonusUIPacker"
  ]
}

**Additional Topics:** User Interface, Progression and Economy

### gui.selectable_reward.bonus_packers.SelectableBonusPacker._SelectableBonusPacker__getBonusOffer

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (cls, bonus)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.selectable_reward.bonus_packers.SelectableBonusPacker"
}

**Additional Topics:** User Interface, Progression and Economy, Store and Purchases

### gui.selectable_reward.bonus_packers.SelectableBonusPacker._getContentId

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (cls, bonus)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.selectable_reward.bonus_packers.SelectableBonusPacker"
}

**Additional Topics:** User Interface, Progression and Economy

### gui.selectable_reward.bonus_packers.SelectableBonusPacker._getToolTip

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (cls, bonus)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.selectable_reward.bonus_packers.SelectableBonusPacker"
}

**Additional Topics:** User Interface, Progression and Economy

### gui.selectable_reward.bonus_packers.SelectableBonusPacker._getTooltipSpecialAlias

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (cls)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.selectable_reward.bonus_packers.SelectableBonusPacker"
}

**Additional Topics:** User Interface, Progression and Economy

### gui.selectable_reward.bonus_packers.SelectableBonusPacker._makeRewardItemModel

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (cls)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.selectable_reward.bonus_packers.SelectableBonusPacker"
}

**Additional Topics:** Battle Modes and Scenarios, User Interface, Progression and Economy

### gui.selectable_reward.bonus_packers.SelectableBonusPacker._pack

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (cls, bonus)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.selectable_reward.bonus_packers.SelectableBonusPacker"
}

**Additional Topics:** User Interface, Progression and Economy

### gui.selectable_reward.bonus_packers.SelectableBonusPacker._packSingleBonus

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (cls, bonus)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.selectable_reward.bonus_packers.SelectableBonusPacker"
}

**Additional Topics:** User Interface, Progression and Economy

### gui.selectable_reward.bonus_packers.SelectableBonusPacker.getValue

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (cls, bonus)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.selectable_reward.bonus_packers.SelectableBonusPacker"
}

**Additional Topics:** User Interface, Progression and Economy

### gui.selectable_reward.bonus_packers.TooltipData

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

**Additional Topics:** User Interface, Progression and Economy

### gui.selectable_reward.bonus_packers.TooltipData._asdict

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (t)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.selectable_reward.bonus_packers.TooltipData"
}

**Additional Topics:** User Interface, Progression and Economy

### gui.selectable_reward.bonus_packers.TooltipData._make

- Type: method
- Evidence Levels: CONFIRMED

**Documentation:**

Make a new TooltipData object from a sequence or iterable

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.selectable_reward.bonus_packers.TooltipData"
}

**Additional Topics:** User Interface, Progression and Economy

### gui.selectable_reward.bonus_packers.TooltipData._replace

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (_self, **kwds)

**Documentation:**

Return a new TooltipData object replacing specified fields with new values

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.selectable_reward.bonus_packers.TooltipData"
}

**Additional Topics:** User Interface, Progression and Economy

### gui.selectable_reward.bonus_packers.TooltipData.isSpecial

- Type: property
- Evidence Levels: CONFIRMED

**Documentation:**

Alias for field number 1

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.selectable_reward.bonus_packers.TooltipData"
}

**Additional Topics:** User Interface, Progression and Economy

### gui.selectable_reward.bonus_packers.TooltipData.isWulfTooltip

- Type: property
- Evidence Levels: CONFIRMED

**Documentation:**

Alias for field number 4

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.selectable_reward.bonus_packers.TooltipData"
}

**Additional Topics:** User Interface, Progression and Economy

### gui.selectable_reward.bonus_packers.TooltipData.specialAlias

- Type: property
- Evidence Levels: CONFIRMED

**Documentation:**

Alias for field number 2

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.selectable_reward.bonus_packers.TooltipData"
}

**Additional Topics:** User Interface, Progression and Economy

### gui.selectable_reward.bonus_packers.TooltipData.specialArgs

- Type: property
- Evidence Levels: CONFIRMED

**Documentation:**

Alias for field number 3

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.selectable_reward.bonus_packers.TooltipData"
}

**Additional Topics:** User Interface, Progression and Economy

### gui.selectable_reward.bonus_packers.TooltipData.tooltip

- Type: property
- Evidence Levels: CONFIRMED

**Documentation:**

Alias for field number 0

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.selectable_reward.bonus_packers.TooltipData"
}

**Additional Topics:** User Interface, Progression and Economy

### gui.selectable_reward.bonus_packers.first

- Type: function
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "callable": true
}

**Additional Topics:** User Interface, Progression and Economy

### gui.selectable_reward.bonus_packers.getOfferTokenByGift

- Type: function
- Evidence Levels: CONFIRMED
- Signature: (tokenID)

**Attributes and Metadata (JSON):**

{
  "callable": true
}

**Additional Topics:** User Interface, Progression and Economy, Store and Purchases

## Relationships

- gui.selectable_reward.bonus_packers.TooltipData - **INHERITS** -> __builtin__.tuple (Runtime class __bases__)
- gui.selectable_reward.bonus_packers.TooltipData - **DECLARES_METHOD** -> gui.selectable_reward.bonus_packers.TooltipData._make (Runtime class dictionary)
- gui.selectable_reward.bonus_packers.TooltipData - **DECLARES_PROPERTY** -> gui.selectable_reward.bonus_packers.TooltipData.specialArgs (Runtime property descriptor)
- gui.selectable_reward.bonus_packers.TooltipData - **DECLARES_METHOD** -> gui.selectable_reward.bonus_packers.TooltipData._asdict (Runtime class dictionary)
- gui.selectable_reward.bonus_packers.TooltipData - **DECLARES_PROPERTY** -> gui.selectable_reward.bonus_packers.TooltipData.isSpecial (Runtime property descriptor)
- gui.selectable_reward.bonus_packers.TooltipData - **DECLARES_METHOD** -> gui.selectable_reward.bonus_packers.TooltipData._replace (Runtime class dictionary)
- gui.selectable_reward.bonus_packers.TooltipData - **DECLARES_PROPERTY** -> gui.selectable_reward.bonus_packers.TooltipData.isWulfTooltip (Runtime property descriptor)
- gui.selectable_reward.bonus_packers.TooltipData - **DECLARES_PROPERTY** -> gui.selectable_reward.bonus_packers.TooltipData.specialAlias (Runtime property descriptor)
- gui.selectable_reward.bonus_packers.TooltipData - **DECLARES_PROPERTY** -> gui.selectable_reward.bonus_packers.TooltipData.tooltip (Runtime property descriptor)
- gui.selectable_reward.bonus_packers.IOffersDataProvider - **INHERITS** -> __builtin__.object (Runtime class __bases__)
- gui.selectable_reward.bonus_packers.IOffersDataProvider - **DECLARES_METHOD** -> gui.selectable_reward.bonus_packers.IOffersDataProvider.isBannerSeen (Runtime class dictionary)
- gui.selectable_reward.bonus_packers.IOffersDataProvider - **DECLARES_METHOD** -> gui.selectable_reward.bonus_packers.IOffersDataProvider.getCdnResourcePath (Runtime class dictionary)
- gui.selectable_reward.bonus_packers.IOffersDataProvider - **DECLARES_METHOD** -> gui.selectable_reward.bonus_packers.IOffersDataProvider.stop (Runtime class dictionary)
- gui.selectable_reward.bonus_packers.IOffersDataProvider - **DECLARES_METHOD** -> gui.selectable_reward.bonus_packers.IOffersDataProvider.getAmountOfGiftsGenerated (Runtime class dictionary)
- gui.selectable_reward.bonus_packers.IOffersDataProvider - **DECLARES_METHOD** -> gui.selectable_reward.bonus_packers.IOffersDataProvider.update (Runtime class dictionary)
- gui.selectable_reward.bonus_packers.IOffersDataProvider - **DECLARES_METHOD** -> gui.selectable_reward.bonus_packers.IOffersDataProvider.fini (Runtime class dictionary)
- gui.selectable_reward.bonus_packers.IOffersDataProvider - **DECLARES_METHOD** -> gui.selectable_reward.bonus_packers.IOffersDataProvider.isCdnResourcesReady (Runtime class dictionary)
- gui.selectable_reward.bonus_packers.IOffersDataProvider - **DECLARES_METHOD** -> gui.selectable_reward.bonus_packers.IOffersDataProvider.getOffer (Runtime class dictionary)
- gui.selectable_reward.bonus_packers.IOffersDataProvider - **DECLARES_METHOD** -> gui.selectable_reward.bonus_packers.IOffersDataProvider.iUnlockedOffers (Runtime class dictionary)
- gui.selectable_reward.bonus_packers.IOffersDataProvider - **DECLARES_METHOD** -> gui.selectable_reward.bonus_packers.IOffersDataProvider.getAvailableOffers (Runtime class dictionary)
- gui.selectable_reward.bonus_packers.IOffersDataProvider - **DECLARES_METHOD** -> gui.selectable_reward.bonus_packers.IOffersDataProvider.getAvailableOffersByToken (Runtime class dictionary)
- gui.selectable_reward.bonus_packers.IOffersDataProvider - **DECLARES_METHOD** -> gui.selectable_reward.bonus_packers.IOffersDataProvider.isOfferAvailable (Runtime class dictionary)
- gui.selectable_reward.bonus_packers.IOffersDataProvider - **DECLARES_METHOD** -> gui.selectable_reward.bonus_packers.IOffersDataProvider.init (Runtime class dictionary)
- gui.selectable_reward.bonus_packers.IOffersDataProvider - **DECLARES_PROPERTY** -> gui.selectable_reward.bonus_packers.IOffersDataProvider.isSynced (Runtime property descriptor)
- gui.selectable_reward.bonus_packers.IOffersDataProvider - **DECLARES_METHOD** -> gui.selectable_reward.bonus_packers.IOffersDataProvider.start (Runtime class dictionary)
- gui.selectable_reward.bonus_packers.IOffersDataProvider - **DECLARES_METHOD** -> gui.selectable_reward.bonus_packers.IOffersDataProvider.getReceivedGifts (Runtime class dictionary)
- gui.selectable_reward.bonus_packers.IOffersDataProvider - **DECLARES_METHOD** -> gui.selectable_reward.bonus_packers.IOffersDataProvider.isOfferUnlocked (Runtime class dictionary)
- gui.selectable_reward.bonus_packers.IOffersDataProvider - **DECLARES_METHOD** -> gui.selectable_reward.bonus_packers.IOffersDataProvider.iAvailableOffers (Runtime class dictionary)
- gui.selectable_reward.bonus_packers.IOffersDataProvider - **DECLARES_METHOD** -> gui.selectable_reward.bonus_packers.IOffersDataProvider.getOfferByToken (Runtime class dictionary)
- gui.selectable_reward.bonus_packers.IOffersDataProvider - **DECLARES_METHOD** -> gui.selectable_reward.bonus_packers.IOffersDataProvider.getUnlockedOffers (Runtime class dictionary)
- gui.selectable_reward.bonus_packers - **IMPORTS** -> helpers.dependency (Runtime module namespace reference)
- gui.selectable_reward.bonus_packers.SelectableBonusPacker - **INHERITS** -> gui.shared.missions.packers.bonus.BaseBonusUIPacker (Runtime class __bases__)
- gui.selectable_reward.bonus_packers.SelectableBonusPacker - **DECLARES_METHOD** -> gui.selectable_reward.bonus_packers.SelectableBonusPacker._makeRewardItemModel (Runtime class dictionary)
- gui.selectable_reward.bonus_packers.SelectableBonusPacker - **DECLARES_METHOD** -> gui.selectable_reward.bonus_packers.SelectableBonusPacker._getToolTip (Runtime class dictionary)
- gui.selectable_reward.bonus_packers.SelectableBonusPacker - **DECLARES_METHOD** -> gui.selectable_reward.bonus_packers.SelectableBonusPacker._packSingleBonus (Runtime class dictionary)
- gui.selectable_reward.bonus_packers.SelectableBonusPacker - **DECLARES_METHOD** -> gui.selectable_reward.bonus_packers.SelectableBonusPacker.getValue (Runtime class dictionary)
- gui.selectable_reward.bonus_packers.SelectableBonusPacker - **DECLARES_METHOD** -> gui.selectable_reward.bonus_packers.SelectableBonusPacker._getTooltipSpecialAlias (Runtime class dictionary)
- gui.selectable_reward.bonus_packers.SelectableBonusPacker - **DECLARES_METHOD** -> gui.selectable_reward.bonus_packers.SelectableBonusPacker._getContentId (Runtime class dictionary)
- gui.selectable_reward.bonus_packers.SelectableBonusPacker - **DECLARES_METHOD** -> gui.selectable_reward.bonus_packers.SelectableBonusPacker._SelectableBonusPacker__getBonusOffer (Runtime class dictionary)
- gui.selectable_reward.bonus_packers.SelectableBonusPacker - **DECLARES_METHOD** -> gui.selectable_reward.bonus_packers.SelectableBonusPacker._pack (Runtime class dictionary)
- gui.selectable_reward.bonus_packers.BaseBonusUIPacker - **INHERITS** -> __builtin__.object (Runtime class __bases__)
- gui.selectable_reward.bonus_packers.BaseBonusUIPacker - **DECLARES_METHOD** -> gui.selectable_reward.bonus_packers.BaseBonusUIPacker._getToolTip (Runtime class dictionary)
- gui.selectable_reward.bonus_packers.BaseBonusUIPacker - **DECLARES_METHOD** -> gui.selectable_reward.bonus_packers.BaseBonusUIPacker.asyncGetToolTip (Runtime class dictionary)
- gui.selectable_reward.bonus_packers.BaseBonusUIPacker - **DECLARES_METHOD** -> gui.selectable_reward.bonus_packers.BaseBonusUIPacker.getToolTip (Runtime class dictionary)
- gui.selectable_reward.bonus_packers.BaseBonusUIPacker - **DECLARES_METHOD** -> gui.selectable_reward.bonus_packers.BaseBonusUIPacker.asyncPack (Runtime class dictionary)
- gui.selectable_reward.bonus_packers.BaseBonusUIPacker - **DECLARES_METHOD** -> gui.selectable_reward.bonus_packers.BaseBonusUIPacker._packCommon (Runtime class dictionary)
- gui.selectable_reward.bonus_packers.BaseBonusUIPacker - **DECLARES_METHOD** -> gui.selectable_reward.bonus_packers.BaseBonusUIPacker.isAsync (Runtime class dictionary)
- gui.selectable_reward.bonus_packers.BaseBonusUIPacker - **DECLARES_METHOD** -> gui.selectable_reward.bonus_packers.BaseBonusUIPacker._isCollectionItem (Runtime class dictionary)
- gui.selectable_reward.bonus_packers.BaseBonusUIPacker - **DECLARES_METHOD** -> gui.selectable_reward.bonus_packers.BaseBonusUIPacker.getContentId (Runtime class dictionary)
- gui.selectable_reward.bonus_packers.BaseBonusUIPacker - **DECLARES_METHOD** -> gui.selectable_reward.bonus_packers.BaseBonusUIPacker._getContentId (Runtime class dictionary)
- gui.selectable_reward.bonus_packers.BaseBonusUIPacker - **DECLARES_METHOD** -> gui.selectable_reward.bonus_packers.BaseBonusUIPacker._pack (Runtime class dictionary)
- gui.selectable_reward.bonus_packers.BaseBonusUIPacker - **DECLARES_METHOD** -> gui.selectable_reward.bonus_packers.BaseBonusUIPacker.pack (Runtime class dictionary)
- gui.selectable_reward.bonus_packers - **IMPORTS** -> typing (Runtime module namespace reference)