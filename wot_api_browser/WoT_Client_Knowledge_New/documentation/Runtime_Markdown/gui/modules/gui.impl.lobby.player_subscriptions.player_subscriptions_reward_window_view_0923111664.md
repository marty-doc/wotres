# gui.impl.lobby.player_subscriptions.player_subscriptions_reward_window_view

- **Source:** REPL
- **Source Status:** CONFIRMED
- **Topic:** User Interface
- **Identifier:** REPL://module/gui.impl.lobby.player_subscriptions.player_subscriptions_reward_window_view
- **Objects:** 110
- **Updated:** 2026-12-02 11:13:10

## Objects

### gui.impl.lobby.player_subscriptions.player_subscriptions_reward_window_view

- Type: module
- Evidence Levels: CONFIRMED

**Representation:**

scripts/client/gui/impl/lobby/player_subscriptions/player_subscriptions_reward_window_view.pyc

**Attributes and Metadata (JSON):**

{
  "attribute_count": 32, 
  "attribute_names": [
    "AdditionalRewardsTooltip", 
    "BASE_EVENT_NAME", 
    "BackportTooltipWindow", 
    "Currency", 
    "DecoratedTooltipWindow", 
    "IOffersDataProvider", 
    "MAIN_REWARD_PREFIX", 
    "MainRewardModel", 
    "OFFER_TOKEN_PREFIX", 
    "PSTokenBonusUIPacker", 
    "PlayerSubscriptionRewardWindowView", 
    "R", 
    "TmanTemplateBonusPacker", 
    "TokenBonusUIPacker", 
    "ViewImpl", 
    "_logger", 
    "absolute_import", 
    "backport", 
    "dependency", 
    "getDefaultBonusPackersMap", 
    "getMissionInfoData", 
    "getTutorialBonuses", 
    "logging", 
    "showOfferGiftsWindow", 
    "splitBonuses", 
    "typing"
  ]
}

### gui.impl.lobby.player_subscriptions.player_subscriptions_reward_window_view.AdditionalRewardsTooltip

- Type: class
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "attribute_count": 15, 
  "attribute_names": [
    "_abc_cache", 
    "_abc_negative_cache", 
    "_abc_negative_cache_version", 
    "_abc_registry", 
    "_fillBonusesArray", 
    "_getHeader", 
    "_getHeaderCount", 
    "_getHeaderWithCount", 
    "_onLoading", 
    "viewModel"
  ], 
  "bases": [
    "gui.impl.pub.view_impl.ViewImpl"
  ]
}

### gui.impl.lobby.player_subscriptions.player_subscriptions_reward_window_view.AdditionalRewardsTooltip._fillBonusesArray

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (bonusModels, array)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.player_subscriptions.player_subscriptions_reward_window_view.AdditionalRewardsTooltip"
}

### gui.impl.lobby.player_subscriptions.player_subscriptions_reward_window_view.AdditionalRewardsTooltip._getHeader

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (cls)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.player_subscriptions.player_subscriptions_reward_window_view.AdditionalRewardsTooltip"
}

### gui.impl.lobby.player_subscriptions.player_subscriptions_reward_window_view.AdditionalRewardsTooltip._getHeaderCount

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (cls)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.player_subscriptions.player_subscriptions_reward_window_view.AdditionalRewardsTooltip"
}

### gui.impl.lobby.player_subscriptions.player_subscriptions_reward_window_view.AdditionalRewardsTooltip._getHeaderWithCount

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (cls)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.player_subscriptions.player_subscriptions_reward_window_view.AdditionalRewardsTooltip"
}

### gui.impl.lobby.player_subscriptions.player_subscriptions_reward_window_view.AdditionalRewardsTooltip._onLoading

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.player_subscriptions.player_subscriptions_reward_window_view.AdditionalRewardsTooltip"
}

### gui.impl.lobby.player_subscriptions.player_subscriptions_reward_window_view.AdditionalRewardsTooltip.viewModel

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.impl.lobby.player_subscriptions.player_subscriptions_reward_window_view.AdditionalRewardsTooltip"
}

### gui.impl.lobby.player_subscriptions.player_subscriptions_reward_window_view.BASE_EVENT_NAME

- Type: constant
- Evidence Levels: CONFIRMED

**Representation:**

base

**Attributes and Metadata (JSON):**

{
  "value_type": "__builtin__.str"
}

### gui.impl.lobby.player_subscriptions.player_subscriptions_reward_window_view.BackportTooltipWindow

- Type: class
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "attribute_count": 4, 
  "attribute_names": [], 
  "bases": [
    "gui.impl.pub.window_impl.WindowImpl"
  ]
}

### gui.impl.lobby.player_subscriptions.player_subscriptions_reward_window_view.Currency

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

**Additional Topics:** Progression and Economy

### gui.impl.lobby.player_subscriptions.player_subscriptions_reward_window_view.Currency.convertExternal

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (cls, **kwargs)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.player_subscriptions.player_subscriptions_reward_window_view.Currency"
}

**Additional Topics:** Progression and Economy

### gui.impl.lobby.player_subscriptions.player_subscriptions_reward_window_view.Currency.currencyExternalName

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (cls, currencyName)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.player_subscriptions.player_subscriptions_reward_window_view.Currency"
}

**Additional Topics:** Progression and Economy

### gui.impl.lobby.player_subscriptions.player_subscriptions_reward_window_view.Currency.currencyInternalName

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (cls, currencyName)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.player_subscriptions.player_subscriptions_reward_window_view.Currency"
}

**Additional Topics:** Progression and Economy

### gui.impl.lobby.player_subscriptions.player_subscriptions_reward_window_view.DecoratedTooltipWindow

- Type: class
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "attribute_count": 8, 
  "attribute_names": [
    "_onReady", 
    "_posX", 
    "_posY", 
    "move"
  ], 
  "bases": [
    "gui.impl.pub.window_impl.WindowImpl"
  ]
}

### gui.impl.lobby.player_subscriptions.player_subscriptions_reward_window_view.DecoratedTooltipWindow._onReady

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.player_subscriptions.player_subscriptions_reward_window_view.DecoratedTooltipWindow"
}

### gui.impl.lobby.player_subscriptions.player_subscriptions_reward_window_view.DecoratedTooltipWindow.move

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.player_subscriptions.player_subscriptions_reward_window_view.DecoratedTooltipWindow"
}

### gui.impl.lobby.player_subscriptions.player_subscriptions_reward_window_view.IOffersDataProvider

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

### gui.impl.lobby.player_subscriptions.player_subscriptions_reward_window_view.IOffersDataProvider.fini

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.player_subscriptions.player_subscriptions_reward_window_view.IOffersDataProvider"
}

### gui.impl.lobby.player_subscriptions.player_subscriptions_reward_window_view.IOffersDataProvider.getAmountOfGiftsGenerated

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, tokenID, mainTokenCount)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.player_subscriptions.player_subscriptions_reward_window_view.IOffersDataProvider"
}

### gui.impl.lobby.player_subscriptions.player_subscriptions_reward_window_view.IOffersDataProvider.getAvailableOffers

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.player_subscriptions.player_subscriptions_reward_window_view.IOffersDataProvider"
}

### gui.impl.lobby.player_subscriptions.player_subscriptions_reward_window_view.IOffersDataProvider.getAvailableOffersByToken

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, token)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.player_subscriptions.player_subscriptions_reward_window_view.IOffersDataProvider"
}

### gui.impl.lobby.player_subscriptions.player_subscriptions_reward_window_view.IOffersDataProvider.getCdnResourcePath

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.player_subscriptions.player_subscriptions_reward_window_view.IOffersDataProvider"
}

### gui.impl.lobby.player_subscriptions.player_subscriptions_reward_window_view.IOffersDataProvider.getOffer

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, offerID)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.player_subscriptions.player_subscriptions_reward_window_view.IOffersDataProvider"
}

### gui.impl.lobby.player_subscriptions.player_subscriptions_reward_window_view.IOffersDataProvider.getOfferByToken

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, token)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.player_subscriptions.player_subscriptions_reward_window_view.IOffersDataProvider"
}

### gui.impl.lobby.player_subscriptions.player_subscriptions_reward_window_view.IOffersDataProvider.getReceivedGifts

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, offerID)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.player_subscriptions.player_subscriptions_reward_window_view.IOffersDataProvider"
}

### gui.impl.lobby.player_subscriptions.player_subscriptions_reward_window_view.IOffersDataProvider.getUnlockedOffers

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.player_subscriptions.player_subscriptions_reward_window_view.IOffersDataProvider"
}

### gui.impl.lobby.player_subscriptions.player_subscriptions_reward_window_view.IOffersDataProvider.iAvailableOffers

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.player_subscriptions.player_subscriptions_reward_window_view.IOffersDataProvider"
}

### gui.impl.lobby.player_subscriptions.player_subscriptions_reward_window_view.IOffersDataProvider.iUnlockedOffers

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.player_subscriptions.player_subscriptions_reward_window_view.IOffersDataProvider"
}

### gui.impl.lobby.player_subscriptions.player_subscriptions_reward_window_view.IOffersDataProvider.init

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.player_subscriptions.player_subscriptions_reward_window_view.IOffersDataProvider"
}

### gui.impl.lobby.player_subscriptions.player_subscriptions_reward_window_view.IOffersDataProvider.isBannerSeen

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, offerID)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.player_subscriptions.player_subscriptions_reward_window_view.IOffersDataProvider"
}

### gui.impl.lobby.player_subscriptions.player_subscriptions_reward_window_view.IOffersDataProvider.isCdnResourcesReady

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.player_subscriptions.player_subscriptions_reward_window_view.IOffersDataProvider"
}

**Additional Topics:** Resources and Configuration

### gui.impl.lobby.player_subscriptions.player_subscriptions_reward_window_view.IOffersDataProvider.isOfferAvailable

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, tokenID)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.player_subscriptions.player_subscriptions_reward_window_view.IOffersDataProvider"
}

### gui.impl.lobby.player_subscriptions.player_subscriptions_reward_window_view.IOffersDataProvider.isOfferUnlocked

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, tokenID)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.player_subscriptions.player_subscriptions_reward_window_view.IOffersDataProvider"
}

### gui.impl.lobby.player_subscriptions.player_subscriptions_reward_window_view.IOffersDataProvider.isSynced

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.impl.lobby.player_subscriptions.player_subscriptions_reward_window_view.IOffersDataProvider"
}

### gui.impl.lobby.player_subscriptions.player_subscriptions_reward_window_view.IOffersDataProvider.start

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.player_subscriptions.player_subscriptions_reward_window_view.IOffersDataProvider"
}

### gui.impl.lobby.player_subscriptions.player_subscriptions_reward_window_view.IOffersDataProvider.stop

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.player_subscriptions.player_subscriptions_reward_window_view.IOffersDataProvider"
}

### gui.impl.lobby.player_subscriptions.player_subscriptions_reward_window_view.IOffersDataProvider.update

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, diff)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.player_subscriptions.player_subscriptions_reward_window_view.IOffersDataProvider"
}

### gui.impl.lobby.player_subscriptions.player_subscriptions_reward_window_view.MAIN_REWARD_PREFIX

- Type: constant
- Evidence Levels: CONFIRMED

**Representation:**

mainReward_

**Attributes and Metadata (JSON):**

{
  "value_type": "__builtin__.str"
}

### gui.impl.lobby.player_subscriptions.player_subscriptions_reward_window_view.MainRewardModel

- Type: class
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "attribute_count": 9, 
  "attribute_names": [
    "_initialize", 
    "getDescription", 
    "getImage", 
    "setDescription", 
    "setImage"
  ], 
  "bases": [
    "frameworks.wulf.view.view_model.ViewModel"
  ]
}

### gui.impl.lobby.player_subscriptions.player_subscriptions_reward_window_view.MainRewardModel._initialize

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.player_subscriptions.player_subscriptions_reward_window_view.MainRewardModel"
}

### gui.impl.lobby.player_subscriptions.player_subscriptions_reward_window_view.MainRewardModel.getDescription

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.player_subscriptions.player_subscriptions_reward_window_view.MainRewardModel"
}

### gui.impl.lobby.player_subscriptions.player_subscriptions_reward_window_view.MainRewardModel.getImage

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.player_subscriptions.player_subscriptions_reward_window_view.MainRewardModel"
}

### gui.impl.lobby.player_subscriptions.player_subscriptions_reward_window_view.MainRewardModel.setDescription

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, value)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.player_subscriptions.player_subscriptions_reward_window_view.MainRewardModel"
}

### gui.impl.lobby.player_subscriptions.player_subscriptions_reward_window_view.MainRewardModel.setImage

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, value)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.player_subscriptions.player_subscriptions_reward_window_view.MainRewardModel"
}

### gui.impl.lobby.player_subscriptions.player_subscriptions_reward_window_view.OFFER_TOKEN_PREFIX

- Type: constant
- Evidence Levels: CONFIRMED

**Representation:**

offer:

**Attributes and Metadata (JSON):**

{
  "value_type": "__builtin__.str"
}

### gui.impl.lobby.player_subscriptions.player_subscriptions_reward_window_view.PSTokenBonusUIPacker

- Type: class
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "attribute_count": 3, 
  "attribute_names": [
    "_PSTokenBonusUIPacker__packBattleBonusX5Token"
  ], 
  "bases": [
    "gui.shared.missions.packers.bonus.TokenBonusUIPacker"
  ]
}

### gui.impl.lobby.player_subscriptions.player_subscriptions_reward_window_view.PSTokenBonusUIPacker._PSTokenBonusUIPacker__packBattleBonusX5Token

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (cls, model, bonus, *args)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.player_subscriptions.player_subscriptions_reward_window_view.PSTokenBonusUIPacker"
}

### gui.impl.lobby.player_subscriptions.player_subscriptions_reward_window_view.PlayerSubscriptionRewardWindowView

- Type: class
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "attribute_count": 24, 
  "attribute_names": [
    "_BONUSES_ORDER", 
    "_PlayerSubscriptionRewardWindowView__getOffer", 
    "_PlayerSubscriptionRewardWindowView__getPackerMap", 
    "_PlayerSubscriptionRewardWindowView__keySortOrder", 
    "_PlayerSubscriptionRewardWindowView__onChoseButtonClick", 
    "_PlayerSubscriptionRewardWindowView__onCloseButtonClick", 
    "_abc_cache", 
    "_abc_negative_cache", 
    "_abc_negative_cache_version", 
    "_abc_registry", 
    "_getBonuses", 
    "_getEvents", 
    "_initRewardsList", 
    "_initialize", 
    "_offersProvider", 
    "_setMainRewards", 
    "_setTitles", 
    "createToolTip", 
    "viewModel"
  ], 
  "bases": [
    "gui.impl.pub.view_impl.ViewImpl"
  ]
}

### gui.impl.lobby.player_subscriptions.player_subscriptions_reward_window_view.PlayerSubscriptionRewardWindowView._PlayerSubscriptionRewardWindowView__getOffer

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.player_subscriptions.player_subscriptions_reward_window_view.PlayerSubscriptionRewardWindowView"
}

### gui.impl.lobby.player_subscriptions.player_subscriptions_reward_window_view.PlayerSubscriptionRewardWindowView._PlayerSubscriptionRewardWindowView__getPackerMap

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.player_subscriptions.player_subscriptions_reward_window_view.PlayerSubscriptionRewardWindowView"
}

### gui.impl.lobby.player_subscriptions.player_subscriptions_reward_window_view.PlayerSubscriptionRewardWindowView._PlayerSubscriptionRewardWindowView__keySortOrder

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, bonus)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.player_subscriptions.player_subscriptions_reward_window_view.PlayerSubscriptionRewardWindowView"
}

### gui.impl.lobby.player_subscriptions.player_subscriptions_reward_window_view.PlayerSubscriptionRewardWindowView._PlayerSubscriptionRewardWindowView__onChoseButtonClick

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.player_subscriptions.player_subscriptions_reward_window_view.PlayerSubscriptionRewardWindowView"
}

### gui.impl.lobby.player_subscriptions.player_subscriptions_reward_window_view.PlayerSubscriptionRewardWindowView._PlayerSubscriptionRewardWindowView__onCloseButtonClick

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.player_subscriptions.player_subscriptions_reward_window_view.PlayerSubscriptionRewardWindowView"
}

### gui.impl.lobby.player_subscriptions.player_subscriptions_reward_window_view.PlayerSubscriptionRewardWindowView._getBonuses

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.player_subscriptions.player_subscriptions_reward_window_view.PlayerSubscriptionRewardWindowView"
}

### gui.impl.lobby.player_subscriptions.player_subscriptions_reward_window_view.PlayerSubscriptionRewardWindowView._getEvents

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.player_subscriptions.player_subscriptions_reward_window_view.PlayerSubscriptionRewardWindowView"
}

### gui.impl.lobby.player_subscriptions.player_subscriptions_reward_window_view.PlayerSubscriptionRewardWindowView._initRewardsList

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.player_subscriptions.player_subscriptions_reward_window_view.PlayerSubscriptionRewardWindowView"
}

### gui.impl.lobby.player_subscriptions.player_subscriptions_reward_window_view.PlayerSubscriptionRewardWindowView._initialize

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, *args, **kwargs)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.player_subscriptions.player_subscriptions_reward_window_view.PlayerSubscriptionRewardWindowView"
}

### gui.impl.lobby.player_subscriptions.player_subscriptions_reward_window_view.PlayerSubscriptionRewardWindowView._setMainRewards

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.player_subscriptions.player_subscriptions_reward_window_view.PlayerSubscriptionRewardWindowView"
}

### gui.impl.lobby.player_subscriptions.player_subscriptions_reward_window_view.PlayerSubscriptionRewardWindowView._setTitles

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.player_subscriptions.player_subscriptions_reward_window_view.PlayerSubscriptionRewardWindowView"
}

### gui.impl.lobby.player_subscriptions.player_subscriptions_reward_window_view.PlayerSubscriptionRewardWindowView.createToolTip

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, event)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.player_subscriptions.player_subscriptions_reward_window_view.PlayerSubscriptionRewardWindowView"
}

### gui.impl.lobby.player_subscriptions.player_subscriptions_reward_window_view.PlayerSubscriptionRewardWindowView.viewModel

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.impl.lobby.player_subscriptions.player_subscriptions_reward_window_view.PlayerSubscriptionRewardWindowView"
}

### gui.impl.lobby.player_subscriptions.player_subscriptions_reward_window_view.R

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

**Additional Topics:** XML and Game Configuration

### gui.impl.lobby.player_subscriptions.player_subscriptions_reward_window_view.TmanTemplateBonusPacker

- Type: class
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "attribute_count": 7, 
  "attribute_names": [
    "_TmanTemplateBonusPacker__getBonusImageName", 
    "_getContentId", 
    "_getToolTip", 
    "_pack", 
    "_packTmanTemplateToken"
  ], 
  "bases": [
    "gui.battle_pass.battle_pass_bonuses_packers._BattlePassFinalBonusPacker"
  ]
}

### gui.impl.lobby.player_subscriptions.player_subscriptions_reward_window_view.TmanTemplateBonusPacker._TmanTemplateBonusPacker__getBonusImageName

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (cls, recruitInfo)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.player_subscriptions.player_subscriptions_reward_window_view.TmanTemplateBonusPacker"
}

### gui.impl.lobby.player_subscriptions.player_subscriptions_reward_window_view.TmanTemplateBonusPacker._getContentId

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (cls, bonus)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.player_subscriptions.player_subscriptions_reward_window_view.TmanTemplateBonusPacker"
}

### gui.impl.lobby.player_subscriptions.player_subscriptions_reward_window_view.TmanTemplateBonusPacker._getToolTip

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (cls, bonus)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.player_subscriptions.player_subscriptions_reward_window_view.TmanTemplateBonusPacker"
}

### gui.impl.lobby.player_subscriptions.player_subscriptions_reward_window_view.TmanTemplateBonusPacker._pack

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (cls, bonus)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.player_subscriptions.player_subscriptions_reward_window_view.TmanTemplateBonusPacker"
}

### gui.impl.lobby.player_subscriptions.player_subscriptions_reward_window_view.TmanTemplateBonusPacker._packTmanTemplateToken

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (cls, tokenID, bonus)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.player_subscriptions.player_subscriptions_reward_window_view.TmanTemplateBonusPacker"
}

### gui.impl.lobby.player_subscriptions.player_subscriptions_reward_window_view.TokenBonusUIPacker

- Type: class
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "attribute_count": 27, 
  "attribute_names": [
    "_BATTLE_BONUS_X5_TOKEN_SOURCE", 
    "_CREW_BONUS_X3_TOKEN_SOURCE", 
    "_GOLD_MISSION_TOKEN_SOURCE", 
    "_PM_POINTS_TOKEN_SOURCE", 
    "_RANKED_TOKEN_SOURCE", 
    "_TokenBonusUIPacker__getBonusFactorTooltip", 
    "_TokenBonusUIPacker__getComplexToolTip", 
    "_TokenBonusUIPacker__getExchangeRateTooltip", 
    "_TokenBonusUIPacker__getGoldMissionTooltip", 
    "_TokenBonusUIPacker__getPMPointsTooltip", 
    "_TokenBonusUIPacker__getRankedPointToolTip", 
    "_TokenBonusUIPacker__packBonusQuestToken", 
    "_TokenBonusUIPacker__packComplexToken", 
    "_TokenBonusUIPacker__packExchangeRateToken", 
    "_TokenBonusUIPacker__packGoldMissionToken", 
    "_TokenBonusUIPacker__packRankedToken", 
    "_eventsCache", 
    "_getContentId", 
    "_getTokenBonusPackers", 
    "_getTokenBonusType", 
    "_getToolTip", 
    "_getTooltipsPackers", 
    "_isTokenForTooltipValid", 
    "_pack", 
    "_packToken"
  ], 
  "bases": [
    "gui.shared.missions.packers.bonus.BaseBonusUIPacker"
  ]
}

### gui.impl.lobby.player_subscriptions.player_subscriptions_reward_window_view.TokenBonusUIPacker._TokenBonusUIPacker__getBonusFactorTooltip

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (name)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.player_subscriptions.player_subscriptions_reward_window_view.TokenBonusUIPacker"
}

### gui.impl.lobby.player_subscriptions.player_subscriptions_reward_window_view.TokenBonusUIPacker._TokenBonusUIPacker__getComplexToolTip

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (cls, complexToken, *_)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.player_subscriptions.player_subscriptions_reward_window_view.TokenBonusUIPacker"
}

### gui.impl.lobby.player_subscriptions.player_subscriptions_reward_window_view.TokenBonusUIPacker._TokenBonusUIPacker__getExchangeRateTooltip

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (cls, _, token)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.player_subscriptions.player_subscriptions_reward_window_view.TokenBonusUIPacker"
}

### gui.impl.lobby.player_subscriptions.player_subscriptions_reward_window_view.TokenBonusUIPacker._TokenBonusUIPacker__getGoldMissionTooltip

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (cls, complexToken, token)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.player_subscriptions.player_subscriptions_reward_window_view.TokenBonusUIPacker"
}

### gui.impl.lobby.player_subscriptions.player_subscriptions_reward_window_view.TokenBonusUIPacker._TokenBonusUIPacker__getPMPointsTooltip

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (cls, *_)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.player_subscriptions.player_subscriptions_reward_window_view.TokenBonusUIPacker"
}

### gui.impl.lobby.player_subscriptions.player_subscriptions_reward_window_view.TokenBonusUIPacker._TokenBonusUIPacker__getRankedPointToolTip

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (cls, *_)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.player_subscriptions.player_subscriptions_reward_window_view.TokenBonusUIPacker"
}

### gui.impl.lobby.player_subscriptions.player_subscriptions_reward_window_view.TokenBonusUIPacker._TokenBonusUIPacker__packBonusQuestToken

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (cls, name)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.player_subscriptions.player_subscriptions_reward_window_view.TokenBonusUIPacker"
}

### gui.impl.lobby.player_subscriptions.player_subscriptions_reward_window_view.TokenBonusUIPacker._TokenBonusUIPacker__packComplexToken

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (cls, model, bonus, complexToken, token)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.player_subscriptions.player_subscriptions_reward_window_view.TokenBonusUIPacker"
}

### gui.impl.lobby.player_subscriptions.player_subscriptions_reward_window_view.TokenBonusUIPacker._TokenBonusUIPacker__packExchangeRateToken

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (cls, model, bonus, _, token)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.player_subscriptions.player_subscriptions_reward_window_view.TokenBonusUIPacker"
}

### gui.impl.lobby.player_subscriptions.player_subscriptions_reward_window_view.TokenBonusUIPacker._TokenBonusUIPacker__packGoldMissionToken

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (cls, model, bonus, *args)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.player_subscriptions.player_subscriptions_reward_window_view.TokenBonusUIPacker"
}

### gui.impl.lobby.player_subscriptions.player_subscriptions_reward_window_view.TokenBonusUIPacker._TokenBonusUIPacker__packRankedToken

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (cls, model, bonus, *args)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.player_subscriptions.player_subscriptions_reward_window_view.TokenBonusUIPacker"
}

### gui.impl.lobby.player_subscriptions.player_subscriptions_reward_window_view.TokenBonusUIPacker._getContentId

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (cls, bonus)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.player_subscriptions.player_subscriptions_reward_window_view.TokenBonusUIPacker"
}

### gui.impl.lobby.player_subscriptions.player_subscriptions_reward_window_view.TokenBonusUIPacker._getTokenBonusPackers

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (cls)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.player_subscriptions.player_subscriptions_reward_window_view.TokenBonusUIPacker"
}

### gui.impl.lobby.player_subscriptions.player_subscriptions_reward_window_view.TokenBonusUIPacker._getTokenBonusType

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (cls, tokenID, complexToken)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.player_subscriptions.player_subscriptions_reward_window_view.TokenBonusUIPacker"
}

### gui.impl.lobby.player_subscriptions.player_subscriptions_reward_window_view.TokenBonusUIPacker._getToolTip

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (cls, bonus)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.player_subscriptions.player_subscriptions_reward_window_view.TokenBonusUIPacker"
}

### gui.impl.lobby.player_subscriptions.player_subscriptions_reward_window_view.TokenBonusUIPacker._getTooltipsPackers

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (cls)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.player_subscriptions.player_subscriptions_reward_window_view.TokenBonusUIPacker"
}

### gui.impl.lobby.player_subscriptions.player_subscriptions_reward_window_view.TokenBonusUIPacker._isTokenForTooltipValid

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (cls, tokenID)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.player_subscriptions.player_subscriptions_reward_window_view.TokenBonusUIPacker"
}

### gui.impl.lobby.player_subscriptions.player_subscriptions_reward_window_view.TokenBonusUIPacker._pack

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (cls, bonus)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.player_subscriptions.player_subscriptions_reward_window_view.TokenBonusUIPacker"
}

### gui.impl.lobby.player_subscriptions.player_subscriptions_reward_window_view.TokenBonusUIPacker._packToken

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (cls, bonusPacker, bonus, *args)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.player_subscriptions.player_subscriptions_reward_window_view.TokenBonusUIPacker"
}

### gui.impl.lobby.player_subscriptions.player_subscriptions_reward_window_view.ViewImpl

- Type: class
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "attribute_count": 23, 
  "attribute_names": [
    "_ViewImpl__createAdvancedTooltipContentWindow", 
    "_ViewImpl__createBackportPopOverContent", 
    "_ViewImpl__createSpecialTooltipContentWindow", 
    "_abc_cache", 
    "_abc_negative_cache", 
    "_abc_negative_cache_version", 
    "_abc_registry", 
    "_finalize", 
    "_getPopOverLayer", 
    "_onLoading", 
    "createContextMenu", 
    "createContextMenuContent", 
    "createPopOver", 
    "createPopOverContent", 
    "createToolTip", 
    "createToolTipContent", 
    "gui", 
    "prepareBackportPopOverArgs", 
    "prepareBackportTooltipArgs"
  ], 
  "bases": [
    "frameworks.wulf.view.view.View", 
    "helpers.events_handler.EventsHandler", 
    "py2to3.patched_typing.Generic"
  ]
}

### gui.impl.lobby.player_subscriptions.player_subscriptions_reward_window_view.ViewImpl._ViewImpl__createAdvancedTooltipContentWindow

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, event, parentWindow)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.player_subscriptions.player_subscriptions_reward_window_view.ViewImpl"
}

### gui.impl.lobby.player_subscriptions.player_subscriptions_reward_window_view.ViewImpl._ViewImpl__createBackportPopOverContent

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, event)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.player_subscriptions.player_subscriptions_reward_window_view.ViewImpl"
}

### gui.impl.lobby.player_subscriptions.player_subscriptions_reward_window_view.ViewImpl._ViewImpl__createSpecialTooltipContentWindow

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, event, parentWindow)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.player_subscriptions.player_subscriptions_reward_window_view.ViewImpl"
}

### gui.impl.lobby.player_subscriptions.player_subscriptions_reward_window_view.ViewImpl._finalize

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.player_subscriptions.player_subscriptions_reward_window_view.ViewImpl"
}

### gui.impl.lobby.player_subscriptions.player_subscriptions_reward_window_view.ViewImpl._getPopOverLayer

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.player_subscriptions.player_subscriptions_reward_window_view.ViewImpl"
}

### gui.impl.lobby.player_subscriptions.player_subscriptions_reward_window_view.ViewImpl._onLoading

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, *args, **kwargs)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.player_subscriptions.player_subscriptions_reward_window_view.ViewImpl"
}

### gui.impl.lobby.player_subscriptions.player_subscriptions_reward_window_view.ViewImpl.createContextMenu

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, event)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.player_subscriptions.player_subscriptions_reward_window_view.ViewImpl"
}

### gui.impl.lobby.player_subscriptions.player_subscriptions_reward_window_view.ViewImpl.createContextMenuContent

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, event)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.player_subscriptions.player_subscriptions_reward_window_view.ViewImpl"
}

### gui.impl.lobby.player_subscriptions.player_subscriptions_reward_window_view.ViewImpl.createPopOver

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, event)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.player_subscriptions.player_subscriptions_reward_window_view.ViewImpl"
}

### gui.impl.lobby.player_subscriptions.player_subscriptions_reward_window_view.ViewImpl.createPopOverContent

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, event)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.player_subscriptions.player_subscriptions_reward_window_view.ViewImpl"
}

### gui.impl.lobby.player_subscriptions.player_subscriptions_reward_window_view.ViewImpl.createToolTip

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, event)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.player_subscriptions.player_subscriptions_reward_window_view.ViewImpl"
}

### gui.impl.lobby.player_subscriptions.player_subscriptions_reward_window_view.ViewImpl.createToolTipContent

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, event, contentID)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.player_subscriptions.player_subscriptions_reward_window_view.ViewImpl"
}

### gui.impl.lobby.player_subscriptions.player_subscriptions_reward_window_view.ViewImpl.prepareBackportPopOverArgs

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, args)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.player_subscriptions.player_subscriptions_reward_window_view.ViewImpl"
}

### gui.impl.lobby.player_subscriptions.player_subscriptions_reward_window_view.ViewImpl.prepareBackportTooltipArgs

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, args)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.player_subscriptions.player_subscriptions_reward_window_view.ViewImpl"
}

### gui.impl.lobby.player_subscriptions.player_subscriptions_reward_window_view._logger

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

### gui.impl.lobby.player_subscriptions.player_subscriptions_reward_window_view.getDefaultBonusPackersMap

- Type: function
- Evidence Levels: CONFIRMED
- Signature: ()

**Attributes and Metadata (JSON):**

{
  "callable": true
}

### gui.impl.lobby.player_subscriptions.player_subscriptions_reward_window_view.getMissionInfoData

- Type: function
- Evidence Levels: CONFIRMED
- Signature: (event)

**Attributes and Metadata (JSON):**

{
  "callable": true
}

### gui.impl.lobby.player_subscriptions.player_subscriptions_reward_window_view.getTutorialBonuses

- Type: function
- Evidence Levels: CONFIRMED
- Signature: (name, value)

**Attributes and Metadata (JSON):**

{
  "callable": true
}

### gui.impl.lobby.player_subscriptions.player_subscriptions_reward_window_view.showOfferGiftsWindow

- Type: function
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "callable": true
}

### gui.impl.lobby.player_subscriptions.player_subscriptions_reward_window_view.splitBonuses

- Type: function
- Evidence Levels: CONFIRMED
- Signature: (bonuses)

**Attributes and Metadata (JSON):**

{
  "callable": true
}

## Relationships

- gui.impl.lobby.player_subscriptions.player_subscriptions_reward_window_view.BackportTooltipWindow - **INHERITS** -> gui.impl.pub.window_impl.WindowImpl (Runtime class __bases__)
- gui.impl.lobby.player_subscriptions.player_subscriptions_reward_window_view - **EXPOSES_RUNTIME_INSTANCE** -> BWLogging.BWLogger (Instance found in module global namespace)
- gui.impl.lobby.player_subscriptions.player_subscriptions_reward_window_view.IOffersDataProvider - **INHERITS** -> __builtin__.object (Runtime class __bases__)
- gui.impl.lobby.player_subscriptions.player_subscriptions_reward_window_view.IOffersDataProvider - **DECLARES_METHOD** -> gui.impl.lobby.player_subscriptions.player_subscriptions_reward_window_view.IOffersDataProvider.isBannerSeen (Runtime class dictionary)
- gui.impl.lobby.player_subscriptions.player_subscriptions_reward_window_view.IOffersDataProvider - **DECLARES_METHOD** -> gui.impl.lobby.player_subscriptions.player_subscriptions_reward_window_view.IOffersDataProvider.getCdnResourcePath (Runtime class dictionary)
- gui.impl.lobby.player_subscriptions.player_subscriptions_reward_window_view.IOffersDataProvider - **DECLARES_METHOD** -> gui.impl.lobby.player_subscriptions.player_subscriptions_reward_window_view.IOffersDataProvider.stop (Runtime class dictionary)
- gui.impl.lobby.player_subscriptions.player_subscriptions_reward_window_view.IOffersDataProvider - **DECLARES_METHOD** -> gui.impl.lobby.player_subscriptions.player_subscriptions_reward_window_view.IOffersDataProvider.getAmountOfGiftsGenerated (Runtime class dictionary)
- gui.impl.lobby.player_subscriptions.player_subscriptions_reward_window_view.IOffersDataProvider - **DECLARES_METHOD** -> gui.impl.lobby.player_subscriptions.player_subscriptions_reward_window_view.IOffersDataProvider.update (Runtime class dictionary)
- gui.impl.lobby.player_subscriptions.player_subscriptions_reward_window_view.IOffersDataProvider - **DECLARES_METHOD** -> gui.impl.lobby.player_subscriptions.player_subscriptions_reward_window_view.IOffersDataProvider.fini (Runtime class dictionary)
- gui.impl.lobby.player_subscriptions.player_subscriptions_reward_window_view.IOffersDataProvider - **DECLARES_METHOD** -> gui.impl.lobby.player_subscriptions.player_subscriptions_reward_window_view.IOffersDataProvider.isCdnResourcesReady (Runtime class dictionary)
- gui.impl.lobby.player_subscriptions.player_subscriptions_reward_window_view.IOffersDataProvider - **DECLARES_METHOD** -> gui.impl.lobby.player_subscriptions.player_subscriptions_reward_window_view.IOffersDataProvider.getOffer (Runtime class dictionary)
- gui.impl.lobby.player_subscriptions.player_subscriptions_reward_window_view.IOffersDataProvider - **DECLARES_METHOD** -> gui.impl.lobby.player_subscriptions.player_subscriptions_reward_window_view.IOffersDataProvider.iUnlockedOffers (Runtime class dictionary)
- gui.impl.lobby.player_subscriptions.player_subscriptions_reward_window_view.IOffersDataProvider - **DECLARES_METHOD** -> gui.impl.lobby.player_subscriptions.player_subscriptions_reward_window_view.IOffersDataProvider.getAvailableOffers (Runtime class dictionary)
- gui.impl.lobby.player_subscriptions.player_subscriptions_reward_window_view.IOffersDataProvider - **DECLARES_METHOD** -> gui.impl.lobby.player_subscriptions.player_subscriptions_reward_window_view.IOffersDataProvider.getAvailableOffersByToken (Runtime class dictionary)
- gui.impl.lobby.player_subscriptions.player_subscriptions_reward_window_view.IOffersDataProvider - **DECLARES_METHOD** -> gui.impl.lobby.player_subscriptions.player_subscriptions_reward_window_view.IOffersDataProvider.isOfferAvailable (Runtime class dictionary)
- gui.impl.lobby.player_subscriptions.player_subscriptions_reward_window_view.IOffersDataProvider - **DECLARES_METHOD** -> gui.impl.lobby.player_subscriptions.player_subscriptions_reward_window_view.IOffersDataProvider.init (Runtime class dictionary)
- gui.impl.lobby.player_subscriptions.player_subscriptions_reward_window_view.IOffersDataProvider - **DECLARES_PROPERTY** -> gui.impl.lobby.player_subscriptions.player_subscriptions_reward_window_view.IOffersDataProvider.isSynced (Runtime property descriptor)
- gui.impl.lobby.player_subscriptions.player_subscriptions_reward_window_view.IOffersDataProvider - **DECLARES_METHOD** -> gui.impl.lobby.player_subscriptions.player_subscriptions_reward_window_view.IOffersDataProvider.start (Runtime class dictionary)
- gui.impl.lobby.player_subscriptions.player_subscriptions_reward_window_view.IOffersDataProvider - **DECLARES_METHOD** -> gui.impl.lobby.player_subscriptions.player_subscriptions_reward_window_view.IOffersDataProvider.getReceivedGifts (Runtime class dictionary)
- gui.impl.lobby.player_subscriptions.player_subscriptions_reward_window_view.IOffersDataProvider - **DECLARES_METHOD** -> gui.impl.lobby.player_subscriptions.player_subscriptions_reward_window_view.IOffersDataProvider.isOfferUnlocked (Runtime class dictionary)
- gui.impl.lobby.player_subscriptions.player_subscriptions_reward_window_view.IOffersDataProvider - **DECLARES_METHOD** -> gui.impl.lobby.player_subscriptions.player_subscriptions_reward_window_view.IOffersDataProvider.iAvailableOffers (Runtime class dictionary)
- gui.impl.lobby.player_subscriptions.player_subscriptions_reward_window_view.IOffersDataProvider - **DECLARES_METHOD** -> gui.impl.lobby.player_subscriptions.player_subscriptions_reward_window_view.IOffersDataProvider.getOfferByToken (Runtime class dictionary)
- gui.impl.lobby.player_subscriptions.player_subscriptions_reward_window_view.IOffersDataProvider - **DECLARES_METHOD** -> gui.impl.lobby.player_subscriptions.player_subscriptions_reward_window_view.IOffersDataProvider.getUnlockedOffers (Runtime class dictionary)
- gui.impl.lobby.player_subscriptions.player_subscriptions_reward_window_view - **IMPORTS** -> gui.impl.backport (Runtime module namespace reference)
- gui.impl.lobby.player_subscriptions.player_subscriptions_reward_window_view.AdditionalRewardsTooltip - **INHERITS** -> gui.impl.pub.view_impl.ViewImpl (Runtime class __bases__)
- gui.impl.lobby.player_subscriptions.player_subscriptions_reward_window_view.AdditionalRewardsTooltip - **DECLARES_METHOD** -> gui.impl.lobby.player_subscriptions.player_subscriptions_reward_window_view.AdditionalRewardsTooltip._getHeaderWithCount (Runtime class dictionary)
- gui.impl.lobby.player_subscriptions.player_subscriptions_reward_window_view.AdditionalRewardsTooltip - **DECLARES_METHOD** -> gui.impl.lobby.player_subscriptions.player_subscriptions_reward_window_view.AdditionalRewardsTooltip._onLoading (Runtime class dictionary)
- gui.impl.lobby.player_subscriptions.player_subscriptions_reward_window_view.AdditionalRewardsTooltip - **DECLARES_METHOD** -> gui.impl.lobby.player_subscriptions.player_subscriptions_reward_window_view.AdditionalRewardsTooltip._getHeaderCount (Runtime class dictionary)
- gui.impl.lobby.player_subscriptions.player_subscriptions_reward_window_view.AdditionalRewardsTooltip - **DECLARES_PROPERTY** -> gui.impl.lobby.player_subscriptions.player_subscriptions_reward_window_view.AdditionalRewardsTooltip.viewModel (Runtime property descriptor)
- gui.impl.lobby.player_subscriptions.player_subscriptions_reward_window_view.AdditionalRewardsTooltip - **DECLARES_METHOD** -> gui.impl.lobby.player_subscriptions.player_subscriptions_reward_window_view.AdditionalRewardsTooltip._getHeader (Runtime class dictionary)
- gui.impl.lobby.player_subscriptions.player_subscriptions_reward_window_view.AdditionalRewardsTooltip - **DECLARES_METHOD** -> gui.impl.lobby.player_subscriptions.player_subscriptions_reward_window_view.AdditionalRewardsTooltip._fillBonusesArray (Runtime class dictionary)
- gui.impl.lobby.player_subscriptions.player_subscriptions_reward_window_view.TokenBonusUIPacker - **INHERITS** -> gui.shared.missions.packers.bonus.BaseBonusUIPacker (Runtime class __bases__)
- gui.impl.lobby.player_subscriptions.player_subscriptions_reward_window_view.TokenBonusUIPacker - **DECLARES_METHOD** -> gui.impl.lobby.player_subscriptions.player_subscriptions_reward_window_view.TokenBonusUIPacker._TokenBonusUIPacker__getGoldMissionTooltip (Runtime class dictionary)
- gui.impl.lobby.player_subscriptions.player_subscriptions_reward_window_view.TokenBonusUIPacker - **DECLARES_METHOD** -> gui.impl.lobby.player_subscriptions.player_subscriptions_reward_window_view.TokenBonusUIPacker._getToolTip (Runtime class dictionary)
- gui.impl.lobby.player_subscriptions.player_subscriptions_reward_window_view.TokenBonusUIPacker - **DECLARES_METHOD** -> gui.impl.lobby.player_subscriptions.player_subscriptions_reward_window_view.TokenBonusUIPacker._getTokenBonusType (Runtime class dictionary)
- gui.impl.lobby.player_subscriptions.player_subscriptions_reward_window_view.TokenBonusUIPacker - **DECLARES_METHOD** -> gui.impl.lobby.player_subscriptions.player_subscriptions_reward_window_view.TokenBonusUIPacker._getTooltipsPackers (Runtime class dictionary)
- gui.impl.lobby.player_subscriptions.player_subscriptions_reward_window_view.TokenBonusUIPacker - **DECLARES_METHOD** -> gui.impl.lobby.player_subscriptions.player_subscriptions_reward_window_view.TokenBonusUIPacker._getTokenBonusPackers (Runtime class dictionary)
- gui.impl.lobby.player_subscriptions.player_subscriptions_reward_window_view.TokenBonusUIPacker - **DECLARES_METHOD** -> gui.impl.lobby.player_subscriptions.player_subscriptions_reward_window_view.TokenBonusUIPacker._TokenBonusUIPacker__getBonusFactorTooltip (Runtime class dictionary)
- gui.impl.lobby.player_subscriptions.player_subscriptions_reward_window_view.TokenBonusUIPacker - **DECLARES_METHOD** -> gui.impl.lobby.player_subscriptions.player_subscriptions_reward_window_view.TokenBonusUIPacker._TokenBonusUIPacker__packComplexToken (Runtime class dictionary)
- gui.impl.lobby.player_subscriptions.player_subscriptions_reward_window_view.TokenBonusUIPacker - **DECLARES_METHOD** -> gui.impl.lobby.player_subscriptions.player_subscriptions_reward_window_view.TokenBonusUIPacker._getContentId (Runtime class dictionary)
- gui.impl.lobby.player_subscriptions.player_subscriptions_reward_window_view.TokenBonusUIPacker - **DECLARES_METHOD** -> gui.impl.lobby.player_subscriptions.player_subscriptions_reward_window_view.TokenBonusUIPacker._pack (Runtime class dictionary)
- gui.impl.lobby.player_subscriptions.player_subscriptions_reward_window_view.TokenBonusUIPacker - **DECLARES_METHOD** -> gui.impl.lobby.player_subscriptions.player_subscriptions_reward_window_view.TokenBonusUIPacker._TokenBonusUIPacker__getPMPointsTooltip (Runtime class dictionary)
- gui.impl.lobby.player_subscriptions.player_subscriptions_reward_window_view.TokenBonusUIPacker - **DECLARES_METHOD** -> gui.impl.lobby.player_subscriptions.player_subscriptions_reward_window_view.TokenBonusUIPacker._TokenBonusUIPacker__packGoldMissionToken (Runtime class dictionary)
- gui.impl.lobby.player_subscriptions.player_subscriptions_reward_window_view.TokenBonusUIPacker - **DECLARES_METHOD** -> gui.impl.lobby.player_subscriptions.player_subscriptions_reward_window_view.TokenBonusUIPacker._TokenBonusUIPacker__packRankedToken (Runtime class dictionary)
- gui.impl.lobby.player_subscriptions.player_subscriptions_reward_window_view.TokenBonusUIPacker - **DECLARES_METHOD** -> gui.impl.lobby.player_subscriptions.player_subscriptions_reward_window_view.TokenBonusUIPacker._isTokenForTooltipValid (Runtime class dictionary)
- gui.impl.lobby.player_subscriptions.player_subscriptions_reward_window_view.TokenBonusUIPacker - **DECLARES_METHOD** -> gui.impl.lobby.player_subscriptions.player_subscriptions_reward_window_view.TokenBonusUIPacker._packToken (Runtime class dictionary)
- gui.impl.lobby.player_subscriptions.player_subscriptions_reward_window_view.TokenBonusUIPacker - **DECLARES_METHOD** -> gui.impl.lobby.player_subscriptions.player_subscriptions_reward_window_view.TokenBonusUIPacker._TokenBonusUIPacker__packBonusQuestToken (Runtime class dictionary)
- gui.impl.lobby.player_subscriptions.player_subscriptions_reward_window_view.TokenBonusUIPacker - **DECLARES_METHOD** -> gui.impl.lobby.player_subscriptions.player_subscriptions_reward_window_view.TokenBonusUIPacker._TokenBonusUIPacker__getComplexToolTip (Runtime class dictionary)
- gui.impl.lobby.player_subscriptions.player_subscriptions_reward_window_view.TokenBonusUIPacker - **DECLARES_METHOD** -> gui.impl.lobby.player_subscriptions.player_subscriptions_reward_window_view.TokenBonusUIPacker._TokenBonusUIPacker__getRankedPointToolTip (Runtime class dictionary)
- gui.impl.lobby.player_subscriptions.player_subscriptions_reward_window_view.TokenBonusUIPacker - **DECLARES_METHOD** -> gui.impl.lobby.player_subscriptions.player_subscriptions_reward_window_view.TokenBonusUIPacker._TokenBonusUIPacker__packExchangeRateToken (Runtime class dictionary)
- gui.impl.lobby.player_subscriptions.player_subscriptions_reward_window_view.TokenBonusUIPacker - **DECLARES_METHOD** -> gui.impl.lobby.player_subscriptions.player_subscriptions_reward_window_view.TokenBonusUIPacker._TokenBonusUIPacker__getExchangeRateTooltip (Runtime class dictionary)
- gui.impl.lobby.player_subscriptions.player_subscriptions_reward_window_view.PSTokenBonusUIPacker - **INHERITS** -> gui.shared.missions.packers.bonus.TokenBonusUIPacker (Runtime class __bases__)
- gui.impl.lobby.player_subscriptions.player_subscriptions_reward_window_view.PSTokenBonusUIPacker - **DECLARES_METHOD** -> gui.impl.lobby.player_subscriptions.player_subscriptions_reward_window_view.PSTokenBonusUIPacker._PSTokenBonusUIPacker__packBattleBonusX5Token (Runtime class dictionary)
- gui.impl.lobby.player_subscriptions.player_subscriptions_reward_window_view.MainRewardModel - **INHERITS** -> frameworks.wulf.view.view_model.ViewModel (Runtime class __bases__)
- gui.impl.lobby.player_subscriptions.player_subscriptions_reward_window_view.MainRewardModel - **DECLARES_METHOD** -> gui.impl.lobby.player_subscriptions.player_subscriptions_reward_window_view.MainRewardModel.setDescription (Runtime class dictionary)
- gui.impl.lobby.player_subscriptions.player_subscriptions_reward_window_view.MainRewardModel - **DECLARES_METHOD** -> gui.impl.lobby.player_subscriptions.player_subscriptions_reward_window_view.MainRewardModel.setImage (Runtime class dictionary)
- gui.impl.lobby.player_subscriptions.player_subscriptions_reward_window_view.MainRewardModel - **DECLARES_METHOD** -> gui.impl.lobby.player_subscriptions.player_subscriptions_reward_window_view.MainRewardModel._initialize (Runtime class dictionary)
- gui.impl.lobby.player_subscriptions.player_subscriptions_reward_window_view.MainRewardModel - **DECLARES_METHOD** -> gui.impl.lobby.player_subscriptions.player_subscriptions_reward_window_view.MainRewardModel.getDescription (Runtime class dictionary)
- gui.impl.lobby.player_subscriptions.player_subscriptions_reward_window_view.MainRewardModel - **DECLARES_METHOD** -> gui.impl.lobby.player_subscriptions.player_subscriptions_reward_window_view.MainRewardModel.getImage (Runtime class dictionary)
- gui.impl.lobby.player_subscriptions.player_subscriptions_reward_window_view - **IMPORTS** -> logging (Runtime module namespace reference)
- gui.impl.lobby.player_subscriptions.player_subscriptions_reward_window_view - **IMPORTS** -> helpers.dependency (Runtime module namespace reference)
- gui.impl.lobby.player_subscriptions.player_subscriptions_reward_window_view.PlayerSubscriptionRewardWindowView - **INHERITS** -> gui.impl.pub.view_impl.ViewImpl (Runtime class __bases__)
- gui.impl.lobby.player_subscriptions.player_subscriptions_reward_window_view.PlayerSubscriptionRewardWindowView - **DECLARES_PROPERTY** -> gui.impl.lobby.player_subscriptions.player_subscriptions_reward_window_view.PlayerSubscriptionRewardWindowView.viewModel (Runtime property descriptor)
- gui.impl.lobby.player_subscriptions.player_subscriptions_reward_window_view.PlayerSubscriptionRewardWindowView - **DECLARES_METHOD** -> gui.impl.lobby.player_subscriptions.player_subscriptions_reward_window_view.PlayerSubscriptionRewardWindowView._PlayerSubscriptionRewardWindowView__onCloseButtonClick (Runtime class dictionary)
- gui.impl.lobby.player_subscriptions.player_subscriptions_reward_window_view.PlayerSubscriptionRewardWindowView - **DECLARES_METHOD** -> gui.impl.lobby.player_subscriptions.player_subscriptions_reward_window_view.PlayerSubscriptionRewardWindowView._PlayerSubscriptionRewardWindowView__keySortOrder (Runtime class dictionary)
- gui.impl.lobby.player_subscriptions.player_subscriptions_reward_window_view.PlayerSubscriptionRewardWindowView - **DECLARES_METHOD** -> gui.impl.lobby.player_subscriptions.player_subscriptions_reward_window_view.PlayerSubscriptionRewardWindowView._setTitles (Runtime class dictionary)
- gui.impl.lobby.player_subscriptions.player_subscriptions_reward_window_view.PlayerSubscriptionRewardWindowView - **DECLARES_METHOD** -> gui.impl.lobby.player_subscriptions.player_subscriptions_reward_window_view.PlayerSubscriptionRewardWindowView._getEvents (Runtime class dictionary)
- gui.impl.lobby.player_subscriptions.player_subscriptions_reward_window_view.PlayerSubscriptionRewardWindowView - **DECLARES_METHOD** -> gui.impl.lobby.player_subscriptions.player_subscriptions_reward_window_view.PlayerSubscriptionRewardWindowView._PlayerSubscriptionRewardWindowView__onChoseButtonClick (Runtime class dictionary)
- gui.impl.lobby.player_subscriptions.player_subscriptions_reward_window_view.PlayerSubscriptionRewardWindowView - **DECLARES_METHOD** -> gui.impl.lobby.player_subscriptions.player_subscriptions_reward_window_view.PlayerSubscriptionRewardWindowView.createToolTip (Runtime class dictionary)
- gui.impl.lobby.player_subscriptions.player_subscriptions_reward_window_view.PlayerSubscriptionRewardWindowView - **DECLARES_METHOD** -> gui.impl.lobby.player_subscriptions.player_subscriptions_reward_window_view.PlayerSubscriptionRewardWindowView._initialize (Runtime class dictionary)
- gui.impl.lobby.player_subscriptions.player_subscriptions_reward_window_view.PlayerSubscriptionRewardWindowView - **DECLARES_METHOD** -> gui.impl.lobby.player_subscriptions.player_subscriptions_reward_window_view.PlayerSubscriptionRewardWindowView._PlayerSubscriptionRewardWindowView__getOffer (Runtime class dictionary)
- gui.impl.lobby.player_subscriptions.player_subscriptions_reward_window_view.PlayerSubscriptionRewardWindowView - **DECLARES_METHOD** -> gui.impl.lobby.player_subscriptions.player_subscriptions_reward_window_view.PlayerSubscriptionRewardWindowView._initRewardsList (Runtime class dictionary)
- gui.impl.lobby.player_subscriptions.player_subscriptions_reward_window_view.PlayerSubscriptionRewardWindowView - **DECLARES_METHOD** -> gui.impl.lobby.player_subscriptions.player_subscriptions_reward_window_view.PlayerSubscriptionRewardWindowView._setMainRewards (Runtime class dictionary)
- gui.impl.lobby.player_subscriptions.player_subscriptions_reward_window_view.PlayerSubscriptionRewardWindowView - **DECLARES_METHOD** -> gui.impl.lobby.player_subscriptions.player_subscriptions_reward_window_view.PlayerSubscriptionRewardWindowView._getBonuses (Runtime class dictionary)
- gui.impl.lobby.player_subscriptions.player_subscriptions_reward_window_view.PlayerSubscriptionRewardWindowView - **DECLARES_METHOD** -> gui.impl.lobby.player_subscriptions.player_subscriptions_reward_window_view.PlayerSubscriptionRewardWindowView._PlayerSubscriptionRewardWindowView__getPackerMap (Runtime class dictionary)
- gui.impl.lobby.player_subscriptions.player_subscriptions_reward_window_view.DecoratedTooltipWindow - **INHERITS** -> gui.impl.pub.window_impl.WindowImpl (Runtime class __bases__)
- gui.impl.lobby.player_subscriptions.player_subscriptions_reward_window_view.DecoratedTooltipWindow - **DECLARES_METHOD** -> gui.impl.lobby.player_subscriptions.player_subscriptions_reward_window_view.DecoratedTooltipWindow.move (Runtime class dictionary)
- gui.impl.lobby.player_subscriptions.player_subscriptions_reward_window_view.DecoratedTooltipWindow - **DECLARES_METHOD** -> gui.impl.lobby.player_subscriptions.player_subscriptions_reward_window_view.DecoratedTooltipWindow._onReady (Runtime class dictionary)
- gui.impl.lobby.player_subscriptions.player_subscriptions_reward_window_view.Currency - **INHERITS** -> shared_utils.CONST_CONTAINER (Runtime class __bases__)
- gui.impl.lobby.player_subscriptions.player_subscriptions_reward_window_view.Currency - **DECLARES_METHOD** -> gui.impl.lobby.player_subscriptions.player_subscriptions_reward_window_view.Currency.currencyExternalName (Runtime class dictionary)
- gui.impl.lobby.player_subscriptions.player_subscriptions_reward_window_view.Currency - **DECLARES_METHOD** -> gui.impl.lobby.player_subscriptions.player_subscriptions_reward_window_view.Currency.currencyInternalName (Runtime class dictionary)
- gui.impl.lobby.player_subscriptions.player_subscriptions_reward_window_view.Currency - **DECLARES_METHOD** -> gui.impl.lobby.player_subscriptions.player_subscriptions_reward_window_view.Currency.convertExternal (Runtime class dictionary)
- gui.impl.lobby.player_subscriptions.player_subscriptions_reward_window_view - **IMPORTS** -> typing (Runtime module namespace reference)
- gui.impl.lobby.player_subscriptions.player_subscriptions_reward_window_view.ViewImpl - **INHERITS** -> frameworks.wulf.view.view.View (Runtime class __bases__)
- gui.impl.lobby.player_subscriptions.player_subscriptions_reward_window_view.ViewImpl - **INHERITS** -> helpers.events_handler.EventsHandler (Runtime class __bases__)
- gui.impl.lobby.player_subscriptions.player_subscriptions_reward_window_view.ViewImpl - **INHERITS** -> py2to3.patched_typing.Generic (Runtime class __bases__)
- gui.impl.lobby.player_subscriptions.player_subscriptions_reward_window_view.ViewImpl - **DECLARES_METHOD** -> gui.impl.lobby.player_subscriptions.player_subscriptions_reward_window_view.ViewImpl._finalize (Runtime class dictionary)
- gui.impl.lobby.player_subscriptions.player_subscriptions_reward_window_view.ViewImpl - **DECLARES_METHOD** -> gui.impl.lobby.player_subscriptions.player_subscriptions_reward_window_view.ViewImpl._ViewImpl__createAdvancedTooltipContentWindow (Runtime class dictionary)
- gui.impl.lobby.player_subscriptions.player_subscriptions_reward_window_view.ViewImpl - **DECLARES_METHOD** -> gui.impl.lobby.player_subscriptions.player_subscriptions_reward_window_view.ViewImpl.prepareBackportPopOverArgs (Runtime class dictionary)
- gui.impl.lobby.player_subscriptions.player_subscriptions_reward_window_view.ViewImpl - **DECLARES_METHOD** -> gui.impl.lobby.player_subscriptions.player_subscriptions_reward_window_view.ViewImpl.createPopOver (Runtime class dictionary)
- gui.impl.lobby.player_subscriptions.player_subscriptions_reward_window_view.ViewImpl - **DECLARES_METHOD** -> gui.impl.lobby.player_subscriptions.player_subscriptions_reward_window_view.ViewImpl._ViewImpl__createSpecialTooltipContentWindow (Runtime class dictionary)
- gui.impl.lobby.player_subscriptions.player_subscriptions_reward_window_view.ViewImpl - **DECLARES_METHOD** -> gui.impl.lobby.player_subscriptions.player_subscriptions_reward_window_view.ViewImpl.createContextMenu (Runtime class dictionary)
- gui.impl.lobby.player_subscriptions.player_subscriptions_reward_window_view.ViewImpl - **DECLARES_METHOD** -> gui.impl.lobby.player_subscriptions.player_subscriptions_reward_window_view.ViewImpl.createPopOverContent (Runtime class dictionary)
- gui.impl.lobby.player_subscriptions.player_subscriptions_reward_window_view.ViewImpl - **DECLARES_METHOD** -> gui.impl.lobby.player_subscriptions.player_subscriptions_reward_window_view.ViewImpl.prepareBackportTooltipArgs (Runtime class dictionary)
- gui.impl.lobby.player_subscriptions.player_subscriptions_reward_window_view.ViewImpl - **DECLARES_METHOD** -> gui.impl.lobby.player_subscriptions.player_subscriptions_reward_window_view.ViewImpl._onLoading (Runtime class dictionary)
- gui.impl.lobby.player_subscriptions.player_subscriptions_reward_window_view.ViewImpl - **DECLARES_METHOD** -> gui.impl.lobby.player_subscriptions.player_subscriptions_reward_window_view.ViewImpl.createContextMenuContent (Runtime class dictionary)
- gui.impl.lobby.player_subscriptions.player_subscriptions_reward_window_view.ViewImpl - **DECLARES_METHOD** -> gui.impl.lobby.player_subscriptions.player_subscriptions_reward_window_view.ViewImpl.createToolTip (Runtime class dictionary)
- gui.impl.lobby.player_subscriptions.player_subscriptions_reward_window_view.ViewImpl - **DECLARES_METHOD** -> gui.impl.lobby.player_subscriptions.player_subscriptions_reward_window_view.ViewImpl._getPopOverLayer (Runtime class dictionary)
- gui.impl.lobby.player_subscriptions.player_subscriptions_reward_window_view.ViewImpl - **DECLARES_METHOD** -> gui.impl.lobby.player_subscriptions.player_subscriptions_reward_window_view.ViewImpl.createToolTipContent (Runtime class dictionary)
- gui.impl.lobby.player_subscriptions.player_subscriptions_reward_window_view.ViewImpl - **DECLARES_METHOD** -> gui.impl.lobby.player_subscriptions.player_subscriptions_reward_window_view.ViewImpl._ViewImpl__createBackportPopOverContent (Runtime class dictionary)
- gui.impl.lobby.player_subscriptions.player_subscriptions_reward_window_view.TmanTemplateBonusPacker - **INHERITS** -> gui.battle_pass.battle_pass_bonuses_packers._BattlePassFinalBonusPacker (Runtime class __bases__)
- gui.impl.lobby.player_subscriptions.player_subscriptions_reward_window_view.TmanTemplateBonusPacker - **DECLARES_METHOD** -> gui.impl.lobby.player_subscriptions.player_subscriptions_reward_window_view.TmanTemplateBonusPacker._getToolTip (Runtime class dictionary)
- gui.impl.lobby.player_subscriptions.player_subscriptions_reward_window_view.TmanTemplateBonusPacker - **DECLARES_METHOD** -> gui.impl.lobby.player_subscriptions.player_subscriptions_reward_window_view.TmanTemplateBonusPacker._packTmanTemplateToken (Runtime class dictionary)
- gui.impl.lobby.player_subscriptions.player_subscriptions_reward_window_view.TmanTemplateBonusPacker - **DECLARES_METHOD** -> gui.impl.lobby.player_subscriptions.player_subscriptions_reward_window_view.TmanTemplateBonusPacker._getContentId (Runtime class dictionary)
- gui.impl.lobby.player_subscriptions.player_subscriptions_reward_window_view.TmanTemplateBonusPacker - **DECLARES_METHOD** -> gui.impl.lobby.player_subscriptions.player_subscriptions_reward_window_view.TmanTemplateBonusPacker._TmanTemplateBonusPacker__getBonusImageName (Runtime class dictionary)
- gui.impl.lobby.player_subscriptions.player_subscriptions_reward_window_view.TmanTemplateBonusPacker - **DECLARES_METHOD** -> gui.impl.lobby.player_subscriptions.player_subscriptions_reward_window_view.TmanTemplateBonusPacker._pack (Runtime class dictionary)