# comp7.gui.selectable_reward.common

- **Source:** REPL
- **Source Status:** CONFIRMED
- **Topic:** Equipment and Consumables
- **Identifier:** REPL://module/comp7.gui.selectable_reward.common
- **Objects:** 67
- **Updated:** 2026-12-02 10:58:26

## Objects

### comp7.gui.selectable_reward.common

- Type: module
- Evidence Levels: CONFIRMED

**Representation:**

comp7/scripts/client/comp7/gui/selectable_reward/common.pyc

**Attributes and Metadata (JSON):**

{
  "attribute_count": 20, 
  "attribute_names": [
    "COMP7_TOOLTIPS", 
    "Comp7SelectableRewardManager", 
    "Features", 
    "IOffersDataProvider", 
    "SelectableRewardManager", 
    "TooltipData", 
    "_logger", 
    "absolute_import", 
    "dependency", 
    "first", 
    "logging", 
    "typing", 
    "viewitems", 
    "viewvalues"
  ]
}

**Additional Topics:** User Interface, Progression and Economy

### comp7.gui.selectable_reward.common.COMP7_TOOLTIPS

- Type: class
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "attribute_count": 15, 
  "attribute_names": [
    "COMP7_BATTLE_RESULTS_RATING_POINTS", 
    "COMP7_CALENDAR_DAY_EXTENDED_INFO", 
    "COMP7_CALENDAR_DAY_INFO", 
    "COMP7_GIFT_TOKEN", 
    "COMP7_LOBBY_SET", 
    "COMP7_ROLE_SKILL_LOBBY_TOOLTIP", 
    "COMP7_SELECTABLE_REWARD", 
    "COMP7_SELECTOR_INFO", 
    "COMP7_SELECTOR_UNAVAILABLE_INFO", 
    "TOURNAMENT_COMP7_BATTLE_RESULTS_RATING_POINTS", 
    "TRAINING_COMP7_BATTLE_RESULTS_RATING_POINTS"
  ], 
  "bases": [
    "__builtin__.object"
  ]
}

**Additional Topics:** User Interface, Progression and Economy

### comp7.gui.selectable_reward.common.Comp7SelectableRewardManager

- Type: class
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "attribute_count": 9, 
  "attribute_names": [
    "_Comp7SelectableRewardManager__getTokenGiftCount", 
    "_FEATURE", 
    "_offersDataProvider", 
    "getBonusOfferToken", 
    "getGiftCount", 
    "getGiftCountPerToken", 
    "getTabTooltipData"
  ], 
  "bases": [
    "gui.selectable_reward.common.SelectableRewardManager"
  ]
}

**Additional Topics:** User Interface, Progression and Economy

### comp7.gui.selectable_reward.common.Comp7SelectableRewardManager._Comp7SelectableRewardManager__getTokenGiftCount

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (cls, token, count)

**Attributes and Metadata (JSON):**

{
  "owner_class": "comp7.gui.selectable_reward.common.Comp7SelectableRewardManager"
}

**Additional Topics:** User Interface, Progression and Economy

### comp7.gui.selectable_reward.common.Comp7SelectableRewardManager.getBonusOfferToken

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (cls, bonus)

**Attributes and Metadata (JSON):**

{
  "owner_class": "comp7.gui.selectable_reward.common.Comp7SelectableRewardManager"
}

**Additional Topics:** User Interface, Progression and Economy, Store and Purchases

### comp7.gui.selectable_reward.common.Comp7SelectableRewardManager.getGiftCount

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (cls, bonus)

**Attributes and Metadata (JSON):**

{
  "owner_class": "comp7.gui.selectable_reward.common.Comp7SelectableRewardManager"
}

**Additional Topics:** User Interface, Progression and Economy

### comp7.gui.selectable_reward.common.Comp7SelectableRewardManager.getGiftCountPerToken

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (cls, bonus)

**Attributes and Metadata (JSON):**

{
  "owner_class": "comp7.gui.selectable_reward.common.Comp7SelectableRewardManager"
}

**Additional Topics:** User Interface, Progression and Economy

### comp7.gui.selectable_reward.common.Comp7SelectableRewardManager.getTabTooltipData

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (cls, selectableBonus)

**Attributes and Metadata (JSON):**

{
  "owner_class": "comp7.gui.selectable_reward.common.Comp7SelectableRewardManager"
}

**Additional Topics:** User Interface, Progression and Economy

### comp7.gui.selectable_reward.common.Features

- Type: class
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "attribute_count": 12, 
  "attribute_names": [
    "COMP7", 
    "_member_map_", 
    "_member_names_", 
    "_member_type_", 
    "_value2member_map_"
  ], 
  "bases": [
    "enum.Enum"
  ]
}

**Additional Topics:** User Interface, Progression and Economy

### comp7.gui.selectable_reward.common.Features._member_type_

- Type: method
- Evidence Levels: CONFIRMED

**Documentation:**

The most base type

**Attributes and Metadata (JSON):**

{
  "owner_class": "comp7.gui.selectable_reward.common.Features"
}

**Additional Topics:** User Interface, Progression and Economy

### comp7.gui.selectable_reward.common.IOffersDataProvider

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

### comp7.gui.selectable_reward.common.IOffersDataProvider.fini

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "comp7.gui.selectable_reward.common.IOffersDataProvider"
}

**Additional Topics:** User Interface, Progression and Economy, Store and Purchases

### comp7.gui.selectable_reward.common.IOffersDataProvider.getAmountOfGiftsGenerated

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, tokenID, mainTokenCount)

**Attributes and Metadata (JSON):**

{
  "owner_class": "comp7.gui.selectable_reward.common.IOffersDataProvider"
}

**Additional Topics:** User Interface, Progression and Economy, Store and Purchases

### comp7.gui.selectable_reward.common.IOffersDataProvider.getAvailableOffers

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "comp7.gui.selectable_reward.common.IOffersDataProvider"
}

**Additional Topics:** User Interface, Progression and Economy, Store and Purchases

### comp7.gui.selectable_reward.common.IOffersDataProvider.getAvailableOffersByToken

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, token)

**Attributes and Metadata (JSON):**

{
  "owner_class": "comp7.gui.selectable_reward.common.IOffersDataProvider"
}

**Additional Topics:** User Interface, Progression and Economy, Store and Purchases

### comp7.gui.selectable_reward.common.IOffersDataProvider.getCdnResourcePath

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "comp7.gui.selectable_reward.common.IOffersDataProvider"
}

**Additional Topics:** File System and Packages, User Interface, Progression and Economy, Resources and Configuration

### comp7.gui.selectable_reward.common.IOffersDataProvider.getOffer

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, offerID)

**Attributes and Metadata (JSON):**

{
  "owner_class": "comp7.gui.selectable_reward.common.IOffersDataProvider"
}

**Additional Topics:** User Interface, Progression and Economy, Store and Purchases

### comp7.gui.selectable_reward.common.IOffersDataProvider.getOfferByToken

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, token)

**Attributes and Metadata (JSON):**

{
  "owner_class": "comp7.gui.selectable_reward.common.IOffersDataProvider"
}

**Additional Topics:** User Interface, Progression and Economy, Store and Purchases

### comp7.gui.selectable_reward.common.IOffersDataProvider.getReceivedGifts

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, offerID)

**Attributes and Metadata (JSON):**

{
  "owner_class": "comp7.gui.selectable_reward.common.IOffersDataProvider"
}

**Additional Topics:** User Interface, Progression and Economy, Store and Purchases

### comp7.gui.selectable_reward.common.IOffersDataProvider.getUnlockedOffers

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "comp7.gui.selectable_reward.common.IOffersDataProvider"
}

**Additional Topics:** User Interface, Progression and Economy, Store and Purchases

### comp7.gui.selectable_reward.common.IOffersDataProvider.iAvailableOffers

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "comp7.gui.selectable_reward.common.IOffersDataProvider"
}

**Additional Topics:** User Interface, Progression and Economy, Store and Purchases

### comp7.gui.selectable_reward.common.IOffersDataProvider.iUnlockedOffers

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "comp7.gui.selectable_reward.common.IOffersDataProvider"
}

**Additional Topics:** User Interface, Progression and Economy, Store and Purchases

### comp7.gui.selectable_reward.common.IOffersDataProvider.init

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "comp7.gui.selectable_reward.common.IOffersDataProvider"
}

**Additional Topics:** User Interface, Progression and Economy, Store and Purchases

### comp7.gui.selectable_reward.common.IOffersDataProvider.isBannerSeen

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, offerID)

**Attributes and Metadata (JSON):**

{
  "owner_class": "comp7.gui.selectable_reward.common.IOffersDataProvider"
}

**Additional Topics:** User Interface, Progression and Economy, Store and Purchases

### comp7.gui.selectable_reward.common.IOffersDataProvider.isCdnResourcesReady

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "comp7.gui.selectable_reward.common.IOffersDataProvider"
}

**Additional Topics:** Resources and Configuration, User Interface, Progression and Economy, Store and Purchases

### comp7.gui.selectable_reward.common.IOffersDataProvider.isOfferAvailable

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, tokenID)

**Attributes and Metadata (JSON):**

{
  "owner_class": "comp7.gui.selectable_reward.common.IOffersDataProvider"
}

**Additional Topics:** User Interface, Progression and Economy, Store and Purchases

### comp7.gui.selectable_reward.common.IOffersDataProvider.isOfferUnlocked

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, tokenID)

**Attributes and Metadata (JSON):**

{
  "owner_class": "comp7.gui.selectable_reward.common.IOffersDataProvider"
}

**Additional Topics:** User Interface, Progression and Economy, Store and Purchases

### comp7.gui.selectable_reward.common.IOffersDataProvider.isSynced

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "comp7.gui.selectable_reward.common.IOffersDataProvider"
}

**Additional Topics:** Client-Server Communication, User Interface, Progression and Economy, Store and Purchases

### comp7.gui.selectable_reward.common.IOffersDataProvider.start

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "comp7.gui.selectable_reward.common.IOffersDataProvider"
}

**Additional Topics:** User Interface, Progression and Economy, Store and Purchases

### comp7.gui.selectable_reward.common.IOffersDataProvider.stop

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "comp7.gui.selectable_reward.common.IOffersDataProvider"
}

**Additional Topics:** User Interface, Progression and Economy, Store and Purchases

### comp7.gui.selectable_reward.common.IOffersDataProvider.update

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, diff)

**Attributes and Metadata (JSON):**

{
  "owner_class": "comp7.gui.selectable_reward.common.IOffersDataProvider"
}

**Additional Topics:** User Interface, Progression and Economy, Store and Purchases

### comp7.gui.selectable_reward.common.SelectableRewardManager

- Type: class
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "attribute_count": 29, 
  "attribute_names": [
    "_FEATURE", 
    "_MULTIPLE_GIFT_PROCESSOR", 
    "_SINGLE_GIFT_PROCESSOR", 
    "_SelectableRewardManager__isAvailableBonus", 
    "_SelectableRewardManager__itemsCache", 
    "_SelectableRewardManager__offersDataProvider", 
    "_getBonusOffer", 
    "_getBonusOfferToken", 
    "_getFeatureTokens", 
    "_getGiftTokenFromOffer", 
    "_iterAvailableTokens", 
    "_packTokenData", 
    "chooseReward", 
    "chooseRewards", 
    "defaultGiftExtractor", 
    "getAvailableSelectableBonuses", 
    "getBonusOptions", 
    "getBonusReceivedOptions", 
    "getRemainedChoices", 
    "getRemainedChoicesForFeature", 
    "getSelectableBonuses", 
    "getTabTooltipData", 
    "giftBonusesExtractor", 
    "giftRawBonusesExtractor", 
    "isFeatureReward"
  ], 
  "bases": [
    "__builtin__.object"
  ]
}

**Additional Topics:** User Interface, Progression and Economy

### comp7.gui.selectable_reward.common.SelectableRewardManager._MULTIPLE_GIFT_PROCESSOR

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "comp7.gui.selectable_reward.common.SelectableRewardManager"
}

**Additional Topics:** User Interface, Platform and System Integration, Progression and Economy

### comp7.gui.selectable_reward.common.SelectableRewardManager._SINGLE_GIFT_PROCESSOR

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "comp7.gui.selectable_reward.common.SelectableRewardManager"
}

**Additional Topics:** User Interface, Platform and System Integration, Progression and Economy

### comp7.gui.selectable_reward.common.SelectableRewardManager._SelectableRewardManager__isAvailableBonus

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (cls, condition, tokenID)

**Attributes and Metadata (JSON):**

{
  "owner_class": "comp7.gui.selectable_reward.common.SelectableRewardManager"
}

**Additional Topics:** User Interface, Progression and Economy

### comp7.gui.selectable_reward.common.SelectableRewardManager._getBonusOffer

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (cls, bonus)

**Attributes and Metadata (JSON):**

{
  "owner_class": "comp7.gui.selectable_reward.common.SelectableRewardManager"
}

**Additional Topics:** User Interface, Progression and Economy, Store and Purchases

### comp7.gui.selectable_reward.common.SelectableRewardManager._getBonusOfferToken

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (cls, bonus)

**Attributes and Metadata (JSON):**

{
  "owner_class": "comp7.gui.selectable_reward.common.SelectableRewardManager"
}

**Additional Topics:** User Interface, Progression and Economy, Store and Purchases

### comp7.gui.selectable_reward.common.SelectableRewardManager._getFeatureTokens

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (cls)

**Attributes and Metadata (JSON):**

{
  "owner_class": "comp7.gui.selectable_reward.common.SelectableRewardManager"
}

**Additional Topics:** User Interface, Progression and Economy

### comp7.gui.selectable_reward.common.SelectableRewardManager._getGiftTokenFromOffer

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (offerToken)

**Attributes and Metadata (JSON):**

{
  "owner_class": "comp7.gui.selectable_reward.common.SelectableRewardManager"
}

**Additional Topics:** User Interface, Progression and Economy, Store and Purchases

### comp7.gui.selectable_reward.common.SelectableRewardManager._iterAvailableTokens

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (cls)

**Attributes and Metadata (JSON):**

{
  "owner_class": "comp7.gui.selectable_reward.common.SelectableRewardManager"
}

**Additional Topics:** User Interface, Progression and Economy

### comp7.gui.selectable_reward.common.SelectableRewardManager._packTokenData

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (cls, token)

**Attributes and Metadata (JSON):**

{
  "owner_class": "comp7.gui.selectable_reward.common.SelectableRewardManager"
}

**Additional Topics:** User Interface, Progression and Economy

### comp7.gui.selectable_reward.common.SelectableRewardManager.chooseReward

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (*args, **kwargs)

**Attributes and Metadata (JSON):**

{
  "owner_class": "comp7.gui.selectable_reward.common.SelectableRewardManager"
}

**Additional Topics:** User Interface, Progression and Economy

### comp7.gui.selectable_reward.common.SelectableRewardManager.chooseRewards

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (*args, **kwargs)

**Attributes and Metadata (JSON):**

{
  "owner_class": "comp7.gui.selectable_reward.common.SelectableRewardManager"
}

**Additional Topics:** User Interface, Progression and Economy

### comp7.gui.selectable_reward.common.SelectableRewardManager.defaultGiftExtractor

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (gift, count)

**Attributes and Metadata (JSON):**

{
  "owner_class": "comp7.gui.selectable_reward.common.SelectableRewardManager"
}

**Additional Topics:** User Interface, Localization and Text, Progression and Economy

### comp7.gui.selectable_reward.common.SelectableRewardManager.getAvailableSelectableBonuses

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "comp7.gui.selectable_reward.common.SelectableRewardManager"
}

**Additional Topics:** User Interface, Progression and Economy

### comp7.gui.selectable_reward.common.SelectableRewardManager.getBonusOptions

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (cls, bonus)

**Attributes and Metadata (JSON):**

{
  "owner_class": "comp7.gui.selectable_reward.common.SelectableRewardManager"
}

**Additional Topics:** User Interface, Progression and Economy

### comp7.gui.selectable_reward.common.SelectableRewardManager.getBonusReceivedOptions

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "comp7.gui.selectable_reward.common.SelectableRewardManager"
}

**Additional Topics:** User Interface, Progression and Economy

### comp7.gui.selectable_reward.common.SelectableRewardManager.getRemainedChoices

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (cls, bonus)

**Attributes and Metadata (JSON):**

{
  "owner_class": "comp7.gui.selectable_reward.common.SelectableRewardManager"
}

**Additional Topics:** User Interface, Progression and Economy

### comp7.gui.selectable_reward.common.SelectableRewardManager.getRemainedChoicesForFeature

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (cls)

**Attributes and Metadata (JSON):**

{
  "owner_class": "comp7.gui.selectable_reward.common.SelectableRewardManager"
}

**Additional Topics:** User Interface, Progression and Economy

### comp7.gui.selectable_reward.common.SelectableRewardManager.getSelectableBonuses

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "comp7.gui.selectable_reward.common.SelectableRewardManager"
}

**Additional Topics:** User Interface, Progression and Economy

### comp7.gui.selectable_reward.common.SelectableRewardManager.getTabTooltipData

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (cls, selectableBonus)

**Attributes and Metadata (JSON):**

{
  "owner_class": "comp7.gui.selectable_reward.common.SelectableRewardManager"
}

**Additional Topics:** User Interface, Progression and Economy

### comp7.gui.selectable_reward.common.SelectableRewardManager.giftBonusesExtractor

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (gift, *_)

**Attributes and Metadata (JSON):**

{
  "owner_class": "comp7.gui.selectable_reward.common.SelectableRewardManager"
}

**Additional Topics:** User Interface, Progression and Economy

### comp7.gui.selectable_reward.common.SelectableRewardManager.giftRawBonusesExtractor

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (gift, *_)

**Attributes and Metadata (JSON):**

{
  "owner_class": "comp7.gui.selectable_reward.common.SelectableRewardManager"
}

**Additional Topics:** User Interface, Progression and Economy

### comp7.gui.selectable_reward.common.SelectableRewardManager.isFeatureReward

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (cls, tokenID)

**Attributes and Metadata (JSON):**

{
  "owner_class": "comp7.gui.selectable_reward.common.SelectableRewardManager"
}

**Additional Topics:** User Interface, Progression and Economy

### comp7.gui.selectable_reward.common.TooltipData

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

### comp7.gui.selectable_reward.common.TooltipData._asdict

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (t)

**Attributes and Metadata (JSON):**

{
  "owner_class": "comp7.gui.selectable_reward.common.TooltipData"
}

**Additional Topics:** User Interface, Progression and Economy

### comp7.gui.selectable_reward.common.TooltipData._make

- Type: method
- Evidence Levels: CONFIRMED

**Documentation:**

Make a new TooltipData object from a sequence or iterable

**Attributes and Metadata (JSON):**

{
  "owner_class": "comp7.gui.selectable_reward.common.TooltipData"
}

**Additional Topics:** User Interface, Progression and Economy

### comp7.gui.selectable_reward.common.TooltipData._replace

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (_self, **kwds)

**Documentation:**

Return a new TooltipData object replacing specified fields with new values

**Attributes and Metadata (JSON):**

{
  "owner_class": "comp7.gui.selectable_reward.common.TooltipData"
}

**Additional Topics:** User Interface, Progression and Economy

### comp7.gui.selectable_reward.common.TooltipData.isSpecial

- Type: property
- Evidence Levels: CONFIRMED

**Documentation:**

Alias for field number 1

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "comp7.gui.selectable_reward.common.TooltipData"
}

**Additional Topics:** User Interface, Progression and Economy

### comp7.gui.selectable_reward.common.TooltipData.isWulfTooltip

- Type: property
- Evidence Levels: CONFIRMED

**Documentation:**

Alias for field number 4

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "comp7.gui.selectable_reward.common.TooltipData"
}

**Additional Topics:** User Interface, Progression and Economy

### comp7.gui.selectable_reward.common.TooltipData.specialAlias

- Type: property
- Evidence Levels: CONFIRMED

**Documentation:**

Alias for field number 2

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "comp7.gui.selectable_reward.common.TooltipData"
}

**Additional Topics:** User Interface, Progression and Economy

### comp7.gui.selectable_reward.common.TooltipData.specialArgs

- Type: property
- Evidence Levels: CONFIRMED

**Documentation:**

Alias for field number 3

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "comp7.gui.selectable_reward.common.TooltipData"
}

**Additional Topics:** User Interface, Progression and Economy

### comp7.gui.selectable_reward.common.TooltipData.tooltip

- Type: property
- Evidence Levels: CONFIRMED

**Documentation:**

Alias for field number 0

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "comp7.gui.selectable_reward.common.TooltipData"
}

**Additional Topics:** User Interface, Progression and Economy

### comp7.gui.selectable_reward.common._logger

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

**Additional Topics:** User Interface, Logging and Diagnostics, Progression and Economy

### comp7.gui.selectable_reward.common.first

- Type: function
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "callable": true
}

**Additional Topics:** User Interface, Progression and Economy

### comp7.gui.selectable_reward.common.viewitems

- Type: function
- Evidence Levels: CONFIRMED
- Signature: (obj, **kwargs)

**Attributes and Metadata (JSON):**

{
  "callable": true
}

**Additional Topics:** User Interface, Progression and Economy

### comp7.gui.selectable_reward.common.viewvalues

- Type: function
- Evidence Levels: CONFIRMED
- Signature: (obj, **kwargs)

**Attributes and Metadata (JSON):**

{
  "callable": true
}

**Additional Topics:** User Interface, Progression and Economy

## Relationships

- comp7.gui.selectable_reward.common - **IMPORTS** -> logging (Runtime module namespace reference)
- comp7.gui.selectable_reward.common.Features - **INHERITS** -> enum.Enum (Runtime class __bases__)
- comp7.gui.selectable_reward.common.Features - **DECLARES_METHOD** -> comp7.gui.selectable_reward.common.Features._member_type_ (Runtime class dictionary)
- comp7.gui.selectable_reward.common.Comp7SelectableRewardManager - **INHERITS** -> gui.selectable_reward.common.SelectableRewardManager (Runtime class __bases__)
- comp7.gui.selectable_reward.common.Comp7SelectableRewardManager - **DECLARES_METHOD** -> comp7.gui.selectable_reward.common.Comp7SelectableRewardManager.getBonusOfferToken (Runtime class dictionary)
- comp7.gui.selectable_reward.common.Comp7SelectableRewardManager - **DECLARES_METHOD** -> comp7.gui.selectable_reward.common.Comp7SelectableRewardManager.getGiftCount (Runtime class dictionary)
- comp7.gui.selectable_reward.common.Comp7SelectableRewardManager - **DECLARES_METHOD** -> comp7.gui.selectable_reward.common.Comp7SelectableRewardManager.getTabTooltipData (Runtime class dictionary)
- comp7.gui.selectable_reward.common.Comp7SelectableRewardManager - **DECLARES_METHOD** -> comp7.gui.selectable_reward.common.Comp7SelectableRewardManager.getGiftCountPerToken (Runtime class dictionary)
- comp7.gui.selectable_reward.common.Comp7SelectableRewardManager - **DECLARES_METHOD** -> comp7.gui.selectable_reward.common.Comp7SelectableRewardManager._Comp7SelectableRewardManager__getTokenGiftCount (Runtime class dictionary)
- comp7.gui.selectable_reward.common.TooltipData - **INHERITS** -> __builtin__.tuple (Runtime class __bases__)
- comp7.gui.selectable_reward.common.TooltipData - **DECLARES_METHOD** -> comp7.gui.selectable_reward.common.TooltipData._make (Runtime class dictionary)
- comp7.gui.selectable_reward.common.TooltipData - **DECLARES_PROPERTY** -> comp7.gui.selectable_reward.common.TooltipData.specialArgs (Runtime property descriptor)
- comp7.gui.selectable_reward.common.TooltipData - **DECLARES_METHOD** -> comp7.gui.selectable_reward.common.TooltipData._asdict (Runtime class dictionary)
- comp7.gui.selectable_reward.common.TooltipData - **DECLARES_PROPERTY** -> comp7.gui.selectable_reward.common.TooltipData.isSpecial (Runtime property descriptor)
- comp7.gui.selectable_reward.common.TooltipData - **DECLARES_METHOD** -> comp7.gui.selectable_reward.common.TooltipData._replace (Runtime class dictionary)
- comp7.gui.selectable_reward.common.TooltipData - **DECLARES_PROPERTY** -> comp7.gui.selectable_reward.common.TooltipData.isWulfTooltip (Runtime property descriptor)
- comp7.gui.selectable_reward.common.TooltipData - **DECLARES_PROPERTY** -> comp7.gui.selectable_reward.common.TooltipData.specialAlias (Runtime property descriptor)
- comp7.gui.selectable_reward.common.TooltipData - **DECLARES_PROPERTY** -> comp7.gui.selectable_reward.common.TooltipData.tooltip (Runtime property descriptor)
- comp7.gui.selectable_reward.common.IOffersDataProvider - **INHERITS** -> __builtin__.object (Runtime class __bases__)
- comp7.gui.selectable_reward.common.IOffersDataProvider - **DECLARES_METHOD** -> comp7.gui.selectable_reward.common.IOffersDataProvider.isBannerSeen (Runtime class dictionary)
- comp7.gui.selectable_reward.common.IOffersDataProvider - **DECLARES_METHOD** -> comp7.gui.selectable_reward.common.IOffersDataProvider.getCdnResourcePath (Runtime class dictionary)
- comp7.gui.selectable_reward.common.IOffersDataProvider - **DECLARES_METHOD** -> comp7.gui.selectable_reward.common.IOffersDataProvider.stop (Runtime class dictionary)
- comp7.gui.selectable_reward.common.IOffersDataProvider - **DECLARES_METHOD** -> comp7.gui.selectable_reward.common.IOffersDataProvider.getAmountOfGiftsGenerated (Runtime class dictionary)
- comp7.gui.selectable_reward.common.IOffersDataProvider - **DECLARES_METHOD** -> comp7.gui.selectable_reward.common.IOffersDataProvider.update (Runtime class dictionary)
- comp7.gui.selectable_reward.common.IOffersDataProvider - **DECLARES_METHOD** -> comp7.gui.selectable_reward.common.IOffersDataProvider.fini (Runtime class dictionary)
- comp7.gui.selectable_reward.common.IOffersDataProvider - **DECLARES_METHOD** -> comp7.gui.selectable_reward.common.IOffersDataProvider.isCdnResourcesReady (Runtime class dictionary)
- comp7.gui.selectable_reward.common.IOffersDataProvider - **DECLARES_METHOD** -> comp7.gui.selectable_reward.common.IOffersDataProvider.getOffer (Runtime class dictionary)
- comp7.gui.selectable_reward.common.IOffersDataProvider - **DECLARES_METHOD** -> comp7.gui.selectable_reward.common.IOffersDataProvider.iUnlockedOffers (Runtime class dictionary)
- comp7.gui.selectable_reward.common.IOffersDataProvider - **DECLARES_METHOD** -> comp7.gui.selectable_reward.common.IOffersDataProvider.getAvailableOffers (Runtime class dictionary)
- comp7.gui.selectable_reward.common.IOffersDataProvider - **DECLARES_METHOD** -> comp7.gui.selectable_reward.common.IOffersDataProvider.getAvailableOffersByToken (Runtime class dictionary)
- comp7.gui.selectable_reward.common.IOffersDataProvider - **DECLARES_METHOD** -> comp7.gui.selectable_reward.common.IOffersDataProvider.isOfferAvailable (Runtime class dictionary)
- comp7.gui.selectable_reward.common.IOffersDataProvider - **DECLARES_METHOD** -> comp7.gui.selectable_reward.common.IOffersDataProvider.init (Runtime class dictionary)
- comp7.gui.selectable_reward.common.IOffersDataProvider - **DECLARES_PROPERTY** -> comp7.gui.selectable_reward.common.IOffersDataProvider.isSynced (Runtime property descriptor)
- comp7.gui.selectable_reward.common.IOffersDataProvider - **DECLARES_METHOD** -> comp7.gui.selectable_reward.common.IOffersDataProvider.start (Runtime class dictionary)
- comp7.gui.selectable_reward.common.IOffersDataProvider - **DECLARES_METHOD** -> comp7.gui.selectable_reward.common.IOffersDataProvider.getReceivedGifts (Runtime class dictionary)
- comp7.gui.selectable_reward.common.IOffersDataProvider - **DECLARES_METHOD** -> comp7.gui.selectable_reward.common.IOffersDataProvider.isOfferUnlocked (Runtime class dictionary)
- comp7.gui.selectable_reward.common.IOffersDataProvider - **DECLARES_METHOD** -> comp7.gui.selectable_reward.common.IOffersDataProvider.iAvailableOffers (Runtime class dictionary)
- comp7.gui.selectable_reward.common.IOffersDataProvider - **DECLARES_METHOD** -> comp7.gui.selectable_reward.common.IOffersDataProvider.getOfferByToken (Runtime class dictionary)
- comp7.gui.selectable_reward.common.IOffersDataProvider - **DECLARES_METHOD** -> comp7.gui.selectable_reward.common.IOffersDataProvider.getUnlockedOffers (Runtime class dictionary)
- comp7.gui.selectable_reward.common - **IMPORTS** -> helpers.dependency (Runtime module namespace reference)
- comp7.gui.selectable_reward.common - **EXPOSES_RUNTIME_INSTANCE** -> BWLogging.BWLogger (Instance found in module global namespace)
- comp7.gui.selectable_reward.common.COMP7_TOOLTIPS - **INHERITS** -> __builtin__.object (Runtime class __bases__)
- comp7.gui.selectable_reward.common - **IMPORTS** -> typing (Runtime module namespace reference)
- comp7.gui.selectable_reward.common.SelectableRewardManager - **INHERITS** -> __builtin__.object (Runtime class __bases__)
- comp7.gui.selectable_reward.common.SelectableRewardManager - **DECLARES_METHOD** -> comp7.gui.selectable_reward.common.SelectableRewardManager.getRemainedChoices (Runtime class dictionary)
- comp7.gui.selectable_reward.common.SelectableRewardManager - **DECLARES_METHOD** -> comp7.gui.selectable_reward.common.SelectableRewardManager.getBonusReceivedOptions (Runtime class dictionary)
- comp7.gui.selectable_reward.common.SelectableRewardManager - **DECLARES_METHOD** -> comp7.gui.selectable_reward.common.SelectableRewardManager._SINGLE_GIFT_PROCESSOR (Runtime class dictionary)
- comp7.gui.selectable_reward.common.SelectableRewardManager - **DECLARES_METHOD** -> comp7.gui.selectable_reward.common.SelectableRewardManager.isFeatureReward (Runtime class dictionary)
- comp7.gui.selectable_reward.common.SelectableRewardManager - **DECLARES_METHOD** -> comp7.gui.selectable_reward.common.SelectableRewardManager.giftRawBonusesExtractor (Runtime class dictionary)
- comp7.gui.selectable_reward.common.SelectableRewardManager - **DECLARES_METHOD** -> comp7.gui.selectable_reward.common.SelectableRewardManager.getBonusOptions (Runtime class dictionary)
- comp7.gui.selectable_reward.common.SelectableRewardManager - **DECLARES_METHOD** -> comp7.gui.selectable_reward.common.SelectableRewardManager.getAvailableSelectableBonuses (Runtime class dictionary)
- comp7.gui.selectable_reward.common.SelectableRewardManager - **DECLARES_METHOD** -> comp7.gui.selectable_reward.common.SelectableRewardManager._getBonusOfferToken (Runtime class dictionary)
- comp7.gui.selectable_reward.common.SelectableRewardManager - **DECLARES_METHOD** -> comp7.gui.selectable_reward.common.SelectableRewardManager.chooseRewards (Runtime class dictionary)
- comp7.gui.selectable_reward.common.SelectableRewardManager - **DECLARES_METHOD** -> comp7.gui.selectable_reward.common.SelectableRewardManager.getTabTooltipData (Runtime class dictionary)
- comp7.gui.selectable_reward.common.SelectableRewardManager - **DECLARES_METHOD** -> comp7.gui.selectable_reward.common.SelectableRewardManager._iterAvailableTokens (Runtime class dictionary)
- comp7.gui.selectable_reward.common.SelectableRewardManager - **DECLARES_METHOD** -> comp7.gui.selectable_reward.common.SelectableRewardManager._packTokenData (Runtime class dictionary)
- comp7.gui.selectable_reward.common.SelectableRewardManager - **DECLARES_METHOD** -> comp7.gui.selectable_reward.common.SelectableRewardManager._getFeatureTokens (Runtime class dictionary)
- comp7.gui.selectable_reward.common.SelectableRewardManager - **DECLARES_METHOD** -> comp7.gui.selectable_reward.common.SelectableRewardManager.getRemainedChoicesForFeature (Runtime class dictionary)
- comp7.gui.selectable_reward.common.SelectableRewardManager - **DECLARES_METHOD** -> comp7.gui.selectable_reward.common.SelectableRewardManager._SelectableRewardManager__isAvailableBonus (Runtime class dictionary)
- comp7.gui.selectable_reward.common.SelectableRewardManager - **DECLARES_METHOD** -> comp7.gui.selectable_reward.common.SelectableRewardManager.defaultGiftExtractor (Runtime class dictionary)
- comp7.gui.selectable_reward.common.SelectableRewardManager - **DECLARES_METHOD** -> comp7.gui.selectable_reward.common.SelectableRewardManager._getGiftTokenFromOffer (Runtime class dictionary)
- comp7.gui.selectable_reward.common.SelectableRewardManager - **DECLARES_METHOD** -> comp7.gui.selectable_reward.common.SelectableRewardManager._MULTIPLE_GIFT_PROCESSOR (Runtime class dictionary)
- comp7.gui.selectable_reward.common.SelectableRewardManager - **DECLARES_METHOD** -> comp7.gui.selectable_reward.common.SelectableRewardManager.chooseReward (Runtime class dictionary)
- comp7.gui.selectable_reward.common.SelectableRewardManager - **DECLARES_METHOD** -> comp7.gui.selectable_reward.common.SelectableRewardManager._getBonusOffer (Runtime class dictionary)
- comp7.gui.selectable_reward.common.SelectableRewardManager - **DECLARES_METHOD** -> comp7.gui.selectable_reward.common.SelectableRewardManager.getSelectableBonuses (Runtime class dictionary)
- comp7.gui.selectable_reward.common.SelectableRewardManager - **DECLARES_METHOD** -> comp7.gui.selectable_reward.common.SelectableRewardManager.giftBonusesExtractor (Runtime class dictionary)