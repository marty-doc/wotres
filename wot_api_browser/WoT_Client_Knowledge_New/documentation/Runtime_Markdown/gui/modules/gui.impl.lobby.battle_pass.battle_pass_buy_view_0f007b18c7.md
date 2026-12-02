# gui.impl.lobby.battle_pass.battle_pass_buy_view

- **Source:** REPL
- **Source Status:** CONFIRMED
- **Topic:** User Interface
- **Identifier:** REPL://module/gui.impl.lobby.battle_pass.battle_pass_buy_view
- **Objects:** 205
- **Updated:** 2026-12-02 11:10:37

## Objects

### gui.impl.lobby.battle_pass.battle_pass_buy_view

- Type: module
- Evidence Levels: CONFIRMED

**Representation:**

scripts/client/gui/impl/lobby/battle_pass/battle_pass_buy_view.pyc

**Attributes and Metadata (JSON):**

{
  "attribute_count": 26, 
  "attribute_names": [
    "BattlePassBuyViewModel", 
    "BattlePassBuyer", 
    "BattlePassEvent", 
    "BuyChapterModel", 
    "BuyPassPresenter", 
    "ChapterState", 
    "EVENT_BUS_SCOPE", 
    "IBattlePassController", 
    "IWalletController", 
    "R", 
    "ViewComponent", 
    "_logger", 
    "absolute_import", 
    "dependency", 
    "generatePackage", 
    "logging", 
    "packBonusModelAndTooltipData", 
    "replaceNoneKwargsModel", 
    "showBattlePass", 
    "showBuyBattlePassOverlay"
  ]
}

**Additional Topics:** Battle Logic, Equipment and Consumables

### gui.impl.lobby.battle_pass.battle_pass_buy_view.BattlePassBuyViewModel

- Type: class
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "attribute_count": 29, 
  "attribute_names": [
    "BUY_STATE", 
    "REWARDS_STATE", 
    "_initialize", 
    "getChapters", 
    "getChaptersType", 
    "getIsLogoBg", 
    "getIsShopOfferAvailable", 
    "getIsWalletAvailable", 
    "getPackageType", 
    "getRewardsType", 
    "getShopOfferDiscount", 
    "getState", 
    "onBuyClick", 
    "onChangePurchaseWithLevels", 
    "onCloseClick", 
    "onShopOfferClick", 
    "onShowRewardsClick", 
    "package", 
    "rewards", 
    "setChapters", 
    "setIsLogoBg", 
    "setIsShopOfferAvailable", 
    "setIsWalletAvailable", 
    "setShopOfferDiscount", 
    "setState"
  ], 
  "bases": [
    "frameworks.wulf.view.view_model.ViewModel"
  ]
}

**Additional Topics:** Battle Logic, Battle Modes and Scenarios, Equipment and Consumables

### gui.impl.lobby.battle_pass.battle_pass_buy_view.BattlePassBuyViewModel._initialize

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.battle_pass.battle_pass_buy_view.BattlePassBuyViewModel"
}

**Additional Topics:** Battle Logic, Battle Modes and Scenarios, Equipment and Consumables

### gui.impl.lobby.battle_pass.battle_pass_buy_view.BattlePassBuyViewModel.getChapters

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.battle_pass.battle_pass_buy_view.BattlePassBuyViewModel"
}

**Additional Topics:** Battle Logic, Battle Modes and Scenarios, Equipment and Consumables

### gui.impl.lobby.battle_pass.battle_pass_buy_view.BattlePassBuyViewModel.getChaptersType

- Type: method
- Evidence Levels: CONFIRMED
- Signature: ()

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.battle_pass.battle_pass_buy_view.BattlePassBuyViewModel"
}

**Additional Topics:** Battle Logic, Battle Modes and Scenarios, Equipment and Consumables

### gui.impl.lobby.battle_pass.battle_pass_buy_view.BattlePassBuyViewModel.getIsLogoBg

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.battle_pass.battle_pass_buy_view.BattlePassBuyViewModel"
}

**Additional Topics:** Battle Logic, Battle Modes and Scenarios, Equipment and Consumables

### gui.impl.lobby.battle_pass.battle_pass_buy_view.BattlePassBuyViewModel.getIsShopOfferAvailable

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.battle_pass.battle_pass_buy_view.BattlePassBuyViewModel"
}

**Additional Topics:** Store and Purchases, Battle Logic, Battle Modes and Scenarios, Equipment and Consumables

### gui.impl.lobby.battle_pass.battle_pass_buy_view.BattlePassBuyViewModel.getIsWalletAvailable

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.battle_pass.battle_pass_buy_view.BattlePassBuyViewModel"
}

**Additional Topics:** Battle Logic, Battle Modes and Scenarios, Equipment and Consumables

### gui.impl.lobby.battle_pass.battle_pass_buy_view.BattlePassBuyViewModel.getPackageType

- Type: method
- Evidence Levels: CONFIRMED
- Signature: ()

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.battle_pass.battle_pass_buy_view.BattlePassBuyViewModel"
}

**Additional Topics:** Battle Logic, Battle Modes and Scenarios, Equipment and Consumables, File System and Packages

### gui.impl.lobby.battle_pass.battle_pass_buy_view.BattlePassBuyViewModel.getRewardsType

- Type: method
- Evidence Levels: CONFIRMED
- Signature: ()

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.battle_pass.battle_pass_buy_view.BattlePassBuyViewModel"
}

**Additional Topics:** Battle Logic, Battle Modes and Scenarios, Equipment and Consumables, Progression and Economy

### gui.impl.lobby.battle_pass.battle_pass_buy_view.BattlePassBuyViewModel.getShopOfferDiscount

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.battle_pass.battle_pass_buy_view.BattlePassBuyViewModel"
}

**Additional Topics:** Store and Purchases, Battle Logic, Battle Modes and Scenarios, Equipment and Consumables

### gui.impl.lobby.battle_pass.battle_pass_buy_view.BattlePassBuyViewModel.getState

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.battle_pass.battle_pass_buy_view.BattlePassBuyViewModel"
}

**Additional Topics:** Battle Logic, Battle Modes and Scenarios, Equipment and Consumables

### gui.impl.lobby.battle_pass.battle_pass_buy_view.BattlePassBuyViewModel.package

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.impl.lobby.battle_pass.battle_pass_buy_view.BattlePassBuyViewModel"
}

**Additional Topics:** Battle Logic, Battle Modes and Scenarios, Equipment and Consumables, File System and Packages

### gui.impl.lobby.battle_pass.battle_pass_buy_view.BattlePassBuyViewModel.rewards

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.impl.lobby.battle_pass.battle_pass_buy_view.BattlePassBuyViewModel"
}

**Additional Topics:** Battle Logic, Battle Modes and Scenarios, Equipment and Consumables, Progression and Economy

### gui.impl.lobby.battle_pass.battle_pass_buy_view.BattlePassBuyViewModel.setChapters

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, value)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.battle_pass.battle_pass_buy_view.BattlePassBuyViewModel"
}

**Additional Topics:** Battle Logic, Battle Modes and Scenarios, Equipment and Consumables

### gui.impl.lobby.battle_pass.battle_pass_buy_view.BattlePassBuyViewModel.setIsLogoBg

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, value)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.battle_pass.battle_pass_buy_view.BattlePassBuyViewModel"
}

**Additional Topics:** Battle Logic, Battle Modes and Scenarios, Equipment and Consumables

### gui.impl.lobby.battle_pass.battle_pass_buy_view.BattlePassBuyViewModel.setIsShopOfferAvailable

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, value)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.battle_pass.battle_pass_buy_view.BattlePassBuyViewModel"
}

**Additional Topics:** Store and Purchases, Battle Logic, Battle Modes and Scenarios, Equipment and Consumables

### gui.impl.lobby.battle_pass.battle_pass_buy_view.BattlePassBuyViewModel.setIsWalletAvailable

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, value)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.battle_pass.battle_pass_buy_view.BattlePassBuyViewModel"
}

**Additional Topics:** Battle Logic, Battle Modes and Scenarios, Equipment and Consumables

### gui.impl.lobby.battle_pass.battle_pass_buy_view.BattlePassBuyViewModel.setShopOfferDiscount

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, value)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.battle_pass.battle_pass_buy_view.BattlePassBuyViewModel"
}

**Additional Topics:** Store and Purchases, Battle Logic, Battle Modes and Scenarios, Equipment and Consumables

### gui.impl.lobby.battle_pass.battle_pass_buy_view.BattlePassBuyViewModel.setState

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, value)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.battle_pass.battle_pass_buy_view.BattlePassBuyViewModel"
}

**Additional Topics:** Battle Logic, Battle Modes and Scenarios, Equipment and Consumables

### gui.impl.lobby.battle_pass.battle_pass_buy_view.BattlePassBuyer

- Type: class
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "attribute_count": 13, 
  "attribute_names": [
    "_BattlePassBuyer__battlePass", 
    "_BattlePassBuyer__buyBattlePass", 
    "_BattlePassBuyer__buyBattlePassLevels", 
    "_BattlePassBuyer__buyBattlePassWithLevels", 
    "_BattlePassBuyer__itemsCache", 
    "_BattlePassBuyer__soundEventChecker", 
    "buyBP", 
    "buyBPWithLevels", 
    "buyLevels"
  ], 
  "bases": [
    "__builtin__.object"
  ]
}

**Additional Topics:** Battle Logic, Equipment and Consumables

### gui.impl.lobby.battle_pass.battle_pass_buy_view.BattlePassBuyer._BattlePassBuyer__buyBattlePass

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (*args, **kwargs)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.battle_pass.battle_pass_buy_view.BattlePassBuyer"
}

**Additional Topics:** Battle Logic, Equipment and Consumables

### gui.impl.lobby.battle_pass.battle_pass_buy_view.BattlePassBuyer._BattlePassBuyer__buyBattlePassLevels

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (*args, **kwargs)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.battle_pass.battle_pass_buy_view.BattlePassBuyer"
}

**Additional Topics:** Battle Logic, Equipment and Consumables

### gui.impl.lobby.battle_pass.battle_pass_buy_view.BattlePassBuyer._BattlePassBuyer__buyBattlePassWithLevels

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (*args, **kwargs)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.battle_pass.battle_pass_buy_view.BattlePassBuyer"
}

**Additional Topics:** Battle Logic, Equipment and Consumables

### gui.impl.lobby.battle_pass.battle_pass_buy_view.BattlePassBuyer.buyBP

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (*kargs, **kwargs)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.battle_pass.battle_pass_buy_view.BattlePassBuyer"
}

**Additional Topics:** Battle Logic, Equipment and Consumables

### gui.impl.lobby.battle_pass.battle_pass_buy_view.BattlePassBuyer.buyBPWithLevels

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (*kargs, **kwargs)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.battle_pass.battle_pass_buy_view.BattlePassBuyer"
}

**Additional Topics:** Battle Logic, Equipment and Consumables

### gui.impl.lobby.battle_pass.battle_pass_buy_view.BattlePassBuyer.buyLevels

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (*kargs, **kwargs)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.battle_pass.battle_pass_buy_view.BattlePassBuyer"
}

**Additional Topics:** Battle Logic, Equipment and Consumables

### gui.impl.lobby.battle_pass.battle_pass_buy_view.BattlePassEvent

- Type: class
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "attribute_count": 8, 
  "attribute_names": [
    "AWARD_VIEW_CLOSE", 
    "BUYING_THINGS", 
    "ON_FINISH_BATTLE_PASS_PURCHASE", 
    "ON_PAUSE", 
    "ON_PREVIEW_PROGRESSION_STYLE_CLOSE", 
    "ON_PURCHASE_LEVELS"
  ], 
  "bases": [
    "gui.shared.events.HasCtxEvent"
  ]
}

**Additional Topics:** Battle Logic, Equipment and Consumables, Events and Handlers

### gui.impl.lobby.battle_pass.battle_pass_buy_view.BuyChapterModel

- Type: class
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "attribute_count": 11, 
  "attribute_names": [
    "_initialize", 
    "getChapterID", 
    "getHasStarterPack", 
    "getIsExtra", 
    "setChapterID", 
    "setHasStarterPack", 
    "setIsExtra"
  ], 
  "bases": [
    "frameworks.wulf.view.view_model.ViewModel"
  ]
}

**Additional Topics:** Battle Logic, Battle Modes and Scenarios, Equipment and Consumables

### gui.impl.lobby.battle_pass.battle_pass_buy_view.BuyChapterModel._initialize

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.battle_pass.battle_pass_buy_view.BuyChapterModel"
}

**Additional Topics:** Battle Logic, Battle Modes and Scenarios, Equipment and Consumables

### gui.impl.lobby.battle_pass.battle_pass_buy_view.BuyChapterModel.getChapterID

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.battle_pass.battle_pass_buy_view.BuyChapterModel"
}

**Additional Topics:** Battle Logic, Battle Modes and Scenarios, Equipment and Consumables

### gui.impl.lobby.battle_pass.battle_pass_buy_view.BuyChapterModel.getHasStarterPack

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.battle_pass.battle_pass_buy_view.BuyChapterModel"
}

**Additional Topics:** Battle Logic, Battle Modes and Scenarios, Equipment and Consumables

### gui.impl.lobby.battle_pass.battle_pass_buy_view.BuyChapterModel.getIsExtra

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.battle_pass.battle_pass_buy_view.BuyChapterModel"
}

**Additional Topics:** Battle Logic, Battle Modes and Scenarios, Equipment and Consumables

### gui.impl.lobby.battle_pass.battle_pass_buy_view.BuyChapterModel.setChapterID

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, value)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.battle_pass.battle_pass_buy_view.BuyChapterModel"
}

**Additional Topics:** Battle Logic, Battle Modes and Scenarios, Equipment and Consumables

### gui.impl.lobby.battle_pass.battle_pass_buy_view.BuyChapterModel.setHasStarterPack

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, value)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.battle_pass.battle_pass_buy_view.BuyChapterModel"
}

**Additional Topics:** Battle Logic, Battle Modes and Scenarios, Equipment and Consumables

### gui.impl.lobby.battle_pass.battle_pass_buy_view.BuyChapterModel.setIsExtra

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, value)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.battle_pass.battle_pass_buy_view.BuyChapterModel"
}

**Additional Topics:** Battle Logic, Battle Modes and Scenarios, Equipment and Consumables

### gui.impl.lobby.battle_pass.battle_pass_buy_view.BuyPassPresenter

- Type: class
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "attribute_count": 40, 
  "attribute_names": [
    "_BuyPassPresenter__battlePass", 
    "_BuyPassPresenter__changeWithLevels", 
    "_BuyPassPresenter__clearTooltips", 
    "_BuyPassPresenter__isShopOfferAvailable", 
    "_BuyPassPresenter__onBattlePassSettingsChanged", 
    "_BuyPassPresenter__onBuyBPCallback", 
    "_BuyPassPresenter__onBuyBattlePassClick", 
    "_BuyPassPresenter__onBuying", 
    "_BuyPassPresenter__onFinishPurchase", 
    "_BuyPassPresenter__onLevelUp", 
    "_BuyPassPresenter__onShopOfferClick", 
    "_BuyPassPresenter__onWalletChanged", 
    "_BuyPassPresenter__setGeneralFields", 
    "_BuyPassPresenter__setMainChapters", 
    "_BuyPassPresenter__setPrevBuyState", 
    "_BuyPassPresenter__setSelectedPackage", 
    "_BuyPassPresenter__showBuy", 
    "_BuyPassPresenter__showRewards", 
    "_BuyPassPresenter__update", 
    "_BuyPassPresenter__updateDetailRewards", 
    "_BuyPassPresenter__updateState", 
    "_BuyPassPresenter__wallet", 
    "_abc_cache", 
    "_abc_negative_cache", 
    "_abc_negative_cache_version", 
    "_abc_registry", 
    "_finalize", 
    "_getEvents", 
    "_getListeners", 
    "_onLoading", 
    "activate", 
    "deactivate", 
    "getTooltipData", 
    "onExtraChapterExpired", 
    "updateInitialData", 
    "viewModel"
  ], 
  "bases": [
    "gui.impl.pub.view_component.ViewComponent"
  ]
}

**Additional Topics:** Battle Logic, Equipment and Consumables

### gui.impl.lobby.battle_pass.battle_pass_buy_view.BuyPassPresenter._BuyPassPresenter__changeWithLevels

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, *args, **kwargs)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.battle_pass.battle_pass_buy_view.BuyPassPresenter"
}

**Additional Topics:** Battle Logic, Equipment and Consumables

### gui.impl.lobby.battle_pass.battle_pass_buy_view.BuyPassPresenter._BuyPassPresenter__clearTooltips

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.battle_pass.battle_pass_buy_view.BuyPassPresenter"
}

**Additional Topics:** Battle Logic, Equipment and Consumables

### gui.impl.lobby.battle_pass.battle_pass_buy_view.BuyPassPresenter._BuyPassPresenter__isShopOfferAvailable

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.battle_pass.battle_pass_buy_view.BuyPassPresenter"
}

**Additional Topics:** Store and Purchases, Battle Logic, Equipment and Consumables

### gui.impl.lobby.battle_pass.battle_pass_buy_view.BuyPassPresenter._BuyPassPresenter__onBattlePassSettingsChanged

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, *_)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.battle_pass.battle_pass_buy_view.BuyPassPresenter"
}

**Additional Topics:** Battle Logic, Equipment and Consumables, Resources and Configuration, XML and Game Configuration

### gui.impl.lobby.battle_pass.battle_pass_buy_view.BuyPassPresenter._BuyPassPresenter__onBuyBPCallback

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, result)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.battle_pass.battle_pass_buy_view.BuyPassPresenter"
}

**Additional Topics:** Battle Logic, Client-Server Communication, Equipment and Consumables, Events and Handlers

### gui.impl.lobby.battle_pass.battle_pass_buy_view.BuyPassPresenter._BuyPassPresenter__onBuyBattlePassClick

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, *_)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.battle_pass.battle_pass_buy_view.BuyPassPresenter"
}

**Additional Topics:** Battle Logic, Equipment and Consumables

### gui.impl.lobby.battle_pass.battle_pass_buy_view.BuyPassPresenter._BuyPassPresenter__onBuying

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, _)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.battle_pass.battle_pass_buy_view.BuyPassPresenter"
}

**Additional Topics:** Battle Logic, Equipment and Consumables

### gui.impl.lobby.battle_pass.battle_pass_buy_view.BuyPassPresenter._BuyPassPresenter__onFinishPurchase

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, _)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.battle_pass.battle_pass_buy_view.BuyPassPresenter"
}

**Additional Topics:** Battle Logic, Equipment and Consumables, Store and Purchases

### gui.impl.lobby.battle_pass.battle_pass_buy_view.BuyPassPresenter._BuyPassPresenter__onLevelUp

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.battle_pass.battle_pass_buy_view.BuyPassPresenter"
}

**Additional Topics:** Battle Logic, Equipment and Consumables

### gui.impl.lobby.battle_pass.battle_pass_buy_view.BuyPassPresenter._BuyPassPresenter__onShopOfferClick

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.battle_pass.battle_pass_buy_view.BuyPassPresenter"
}

**Additional Topics:** Store and Purchases, Battle Logic, Equipment and Consumables

### gui.impl.lobby.battle_pass.battle_pass_buy_view.BuyPassPresenter._BuyPassPresenter__onWalletChanged

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, _)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.battle_pass.battle_pass_buy_view.BuyPassPresenter"
}

**Additional Topics:** Battle Logic, Equipment and Consumables

### gui.impl.lobby.battle_pass.battle_pass_buy_view.BuyPassPresenter._BuyPassPresenter__setGeneralFields

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, *args, **kwargs)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.battle_pass.battle_pass_buy_view.BuyPassPresenter"
}

**Additional Topics:** Battle Logic, Equipment and Consumables

### gui.impl.lobby.battle_pass.battle_pass_buy_view.BuyPassPresenter._BuyPassPresenter__setMainChapters

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, *args, **kwargs)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.battle_pass.battle_pass_buy_view.BuyPassPresenter"
}

**Additional Topics:** Battle Logic, Equipment and Consumables

### gui.impl.lobby.battle_pass.battle_pass_buy_view.BuyPassPresenter._BuyPassPresenter__setPrevBuyState

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, *args, **kwargs)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.battle_pass.battle_pass_buy_view.BuyPassPresenter"
}

**Additional Topics:** Battle Logic, Equipment and Consumables

### gui.impl.lobby.battle_pass.battle_pass_buy_view.BuyPassPresenter._BuyPassPresenter__setSelectedPackage

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, *args, **kwargs)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.battle_pass.battle_pass_buy_view.BuyPassPresenter"
}

**Additional Topics:** Battle Logic, Equipment and Consumables, File System and Packages, Resources and Configuration

### gui.impl.lobby.battle_pass.battle_pass_buy_view.BuyPassPresenter._BuyPassPresenter__showBuy

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.battle_pass.battle_pass_buy_view.BuyPassPresenter"
}

**Additional Topics:** Battle Logic, Equipment and Consumables

### gui.impl.lobby.battle_pass.battle_pass_buy_view.BuyPassPresenter._BuyPassPresenter__showRewards

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.battle_pass.battle_pass_buy_view.BuyPassPresenter"
}

**Additional Topics:** Battle Logic, Equipment and Consumables, Progression and Economy

### gui.impl.lobby.battle_pass.battle_pass_buy_view.BuyPassPresenter._BuyPassPresenter__update

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.battle_pass.battle_pass_buy_view.BuyPassPresenter"
}

**Additional Topics:** Battle Logic, Equipment and Consumables

### gui.impl.lobby.battle_pass.battle_pass_buy_view.BuyPassPresenter._BuyPassPresenter__updateDetailRewards

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, *args, **kwargs)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.battle_pass.battle_pass_buy_view.BuyPassPresenter"
}

**Additional Topics:** Battle Logic, Equipment and Consumables, Progression and Economy

### gui.impl.lobby.battle_pass.battle_pass_buy_view.BuyPassPresenter._BuyPassPresenter__updateState

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.battle_pass.battle_pass_buy_view.BuyPassPresenter"
}

**Additional Topics:** Battle Logic, Equipment and Consumables

### gui.impl.lobby.battle_pass.battle_pass_buy_view.BuyPassPresenter._finalize

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.battle_pass.battle_pass_buy_view.BuyPassPresenter"
}

**Additional Topics:** Battle Logic, Equipment and Consumables

### gui.impl.lobby.battle_pass.battle_pass_buy_view.BuyPassPresenter._getEvents

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.battle_pass.battle_pass_buy_view.BuyPassPresenter"
}

**Additional Topics:** Battle Logic, Equipment and Consumables, Events and Handlers

### gui.impl.lobby.battle_pass.battle_pass_buy_view.BuyPassPresenter._getListeners

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.battle_pass.battle_pass_buy_view.BuyPassPresenter"
}

**Additional Topics:** Battle Logic, Equipment and Consumables, Events and Handlers

### gui.impl.lobby.battle_pass.battle_pass_buy_view.BuyPassPresenter._onLoading

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, *args, **kwargs)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.battle_pass.battle_pass_buy_view.BuyPassPresenter"
}

**Additional Topics:** Battle Logic, Equipment and Consumables

### gui.impl.lobby.battle_pass.battle_pass_buy_view.BuyPassPresenter.activate

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.battle_pass.battle_pass_buy_view.BuyPassPresenter"
}

**Additional Topics:** Battle Logic, Equipment and Consumables

### gui.impl.lobby.battle_pass.battle_pass_buy_view.BuyPassPresenter.deactivate

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.battle_pass.battle_pass_buy_view.BuyPassPresenter"
}

**Additional Topics:** Battle Logic, Equipment and Consumables

### gui.impl.lobby.battle_pass.battle_pass_buy_view.BuyPassPresenter.getTooltipData

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, event)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.battle_pass.battle_pass_buy_view.BuyPassPresenter"
}

**Additional Topics:** Battle Logic, Equipment and Consumables

### gui.impl.lobby.battle_pass.battle_pass_buy_view.BuyPassPresenter.onExtraChapterExpired

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.battle_pass.battle_pass_buy_view.BuyPassPresenter"
}

**Additional Topics:** Battle Logic, Equipment and Consumables

### gui.impl.lobby.battle_pass.battle_pass_buy_view.BuyPassPresenter.updateInitialData

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, **kwargs)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.battle_pass.battle_pass_buy_view.BuyPassPresenter"
}

**Additional Topics:** Battle Logic, Equipment and Consumables

### gui.impl.lobby.battle_pass.battle_pass_buy_view.BuyPassPresenter.viewModel

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.impl.lobby.battle_pass.battle_pass_buy_view.BuyPassPresenter"
}

**Additional Topics:** Battle Logic, Battle Modes and Scenarios, Equipment and Consumables

### gui.impl.lobby.battle_pass.battle_pass_buy_view.ChapterState

- Type: class
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "attribute_count": 15, 
  "attribute_names": [
    "ACTIVE", 
    "COMPLETED", 
    "NOT_STARTED", 
    "PAUSED", 
    "_member_map_", 
    "_member_names_", 
    "_member_type_", 
    "_value2member_map_"
  ], 
  "bases": [
    "enum.Enum"
  ]
}

**Additional Topics:** Battle Logic, Equipment and Consumables

### gui.impl.lobby.battle_pass.battle_pass_buy_view.ChapterState._member_type_

- Type: method
- Evidence Levels: CONFIRMED

**Documentation:**

The most base type

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.battle_pass.battle_pass_buy_view.ChapterState"
}

**Additional Topics:** Battle Logic, Equipment and Consumables

### gui.impl.lobby.battle_pass.battle_pass_buy_view.EVENT_BUS_SCOPE

- Type: class
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "attribute_count": 11, 
  "attribute_names": [
    "ALL", 
    "BATTLE", 
    "DEFAULT", 
    "GLOBAL", 
    "LOBBY", 
    "STATS", 
    "STRONGHOLD"
  ], 
  "bases": [
    "__builtin__.object"
  ]
}

**Additional Topics:** Battle Logic, Equipment and Consumables, Events and Handlers

### gui.impl.lobby.battle_pass.battle_pass_buy_view.IBattlePassController

- Type: class
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "attribute_count": 114, 
  "attribute_names": [
    "activateChapter", 
    "canChooseAnyReward", 
    "getAwardsInterval", 
    "getBattlePassCost", 
    "getChapterConfig", 
    "getChapterExpiration", 
    "getChapterIDs", 
    "getChapterIndex", 
    "getChapterLevelInterval", 
    "getChapterRemainingTime", 
    "getChapterStarterPack", 
    "getChapterState", 
    "getChapterStyleProgress", 
    "getChapterToTankmenScreen", 
    "getCompletedCyclesCount", 
    "getCurrentChapterID", 
    "getCurrentCollectionId", 
    "getCurrentLevel", 
    "getCurrentLevelWithPostProgress", 
    "getExtraChapterIDs", 
    "getFinalOfferTime", 
    "getFinalOfferTimeLeft", 
    "getFreeFinalRewardTypes", 
    "getFreePoints", 
    "getFullChapterPoints", 
    "getHolidayChapterID", 
    "getLevelByPoints", 
    "getLevelInChapter", 
    "getLevelPoints", 
    "getLevelProgression", 
    "getLevelsConfig", 
    "getMainChapterIDs", 
    "getMaxLevelInChapter", 
    "getNotChosenRewardCount", 
    "getNotChosenRewardsIter", 
    "getPackedAwardsInterval", 
    "getPaidFinalRewardTypes", 
    "getPerBattlePoints", 
    "getPerBattleRoyalePoints", 
    "getPointsDiffForVehicle", 
    "getPointsInChapter", 
    "getPostProgressionChapterID", 
    "getProgressionByPoints", 
    "getRegularChapterIDs", 
    "getRewardLogic", 
    "getRewardTypes", 
    "getSeasonFinishTime", 
    "getSeasonID", 
    "getSeasonNum", 
    "getSeasonStartTime", 
    "getSeasonTimeLeft", 
    "getSingleAward", 
    "getSpecialTankmen", 
    "getSpecialVehicleCapBonus", 
    "getSpecialVehicles", 
    "getState", 
    "getStylesConfig", 
    "getSupportedArenaBonusTypes", 
    "getTankmenEntitlements", 
    "getTankmenScreenID", 
    "getTankmenScreens", 
    "getVehicleCapBonus", 
    "getVehicleProgression", 
    "getVisibleGameModes", 
    "hasActiveChapter", 
    "hasAnyOfferGiftToken", 
    "hasExtra", 
    "hasMaxPointsOnVehicle", 
    "isActive", 
    "isAllMainChaptersBought", 
    "isBought", 
    "isChapterActive", 
    "isChapterCompleted", 
    "isChapterExists", 
    "isChooseRewardEnabled", 
    "isCompleted", 
    "isDisabled", 
    "isEnabled", 
    "isExtraChapter", 
    "isFinalLevel", 
    "isGameModeEnabled", 
    "isHoliday", 
    "isNeedToTakeReward", 
    "isOfferEnabled", 
    "isPaused", 
    "isPostProgressionActive", 
    "isProgressionOnVehiclePossible", 
    "isRareLevel", 
    "isRegularProgressionCompleted", 
    "isSeasonFinished", 
    "isSeasonStarted", 
    "isSpecialVehicle", 
    "isValidBattleType", 
    "isVisible", 
    "isVoicedTankman", 
    "onBattlePassIsBought", 
    "onBattlePassSettingsChange", 
    "onChapterChanged", 
    "onEntitlementCacheUpdated", 
    "onExtraChapterExpired", 
    "onFinalRewardStateChange", 
    "onLevelUp", 
    "onOffersUpdated", 
    "onPointsUpdated", 
    "onRewardSelectChange", 
    "onSeasonStateChanged", 
    "onSelectTokenUpdated", 
    "onVehiclesPointsUpdated", 
    "replaceOfferByReward", 
    "takeAllRewards", 
    "takeRewardForLevel", 
    "tankmenCacheUpdate"
  ], 
  "bases": [
    "skeletons.gui.game_control.IGameController"
  ]
}

**Additional Topics:** Battle Logic, Entities and Components, Equipment and Consumables

### gui.impl.lobby.battle_pass.battle_pass_buy_view.IBattlePassController.activateChapter

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.battle_pass.battle_pass_buy_view.IBattlePassController"
}

**Additional Topics:** Battle Logic, Entities and Components, Equipment and Consumables

### gui.impl.lobby.battle_pass.battle_pass_buy_view.IBattlePassController.canChooseAnyReward

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.battle_pass.battle_pass_buy_view.IBattlePassController"
}

**Additional Topics:** Battle Logic, Entities and Components, Equipment and Consumables, Progression and Economy

### gui.impl.lobby.battle_pass.battle_pass_buy_view.IBattlePassController.getAwardsInterval

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.battle_pass.battle_pass_buy_view.IBattlePassController"
}

**Additional Topics:** Battle Logic, Entities and Components, Equipment and Consumables

### gui.impl.lobby.battle_pass.battle_pass_buy_view.IBattlePassController.getBattlePassCost

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, chapterID)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.battle_pass.battle_pass_buy_view.IBattlePassController"
}

**Additional Topics:** Battle Logic, Entities and Components, Equipment and Consumables

### gui.impl.lobby.battle_pass.battle_pass_buy_view.IBattlePassController.getChapterConfig

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.battle_pass.battle_pass_buy_view.IBattlePassController"
}

**Additional Topics:** Battle Logic, Entities and Components, Equipment and Consumables, Resources and Configuration

### gui.impl.lobby.battle_pass.battle_pass_buy_view.IBattlePassController.getChapterExpiration

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, chapterID)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.battle_pass.battle_pass_buy_view.IBattlePassController"
}

**Additional Topics:** Battle Logic, Entities and Components, Equipment and Consumables

### gui.impl.lobby.battle_pass.battle_pass_buy_view.IBattlePassController.getChapterIDs

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.battle_pass.battle_pass_buy_view.IBattlePassController"
}

**Additional Topics:** Battle Logic, Entities and Components, Equipment and Consumables

### gui.impl.lobby.battle_pass.battle_pass_buy_view.IBattlePassController.getChapterIndex

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, chapterID)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.battle_pass.battle_pass_buy_view.IBattlePassController"
}

**Additional Topics:** Battle Logic, Entities and Components, Equipment and Consumables

### gui.impl.lobby.battle_pass.battle_pass_buy_view.IBattlePassController.getChapterLevelInterval

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, chapterID)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.battle_pass.battle_pass_buy_view.IBattlePassController"
}

**Additional Topics:** Battle Logic, Entities and Components, Equipment and Consumables

### gui.impl.lobby.battle_pass.battle_pass_buy_view.IBattlePassController.getChapterRemainingTime

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, chapterID)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.battle_pass.battle_pass_buy_view.IBattlePassController"
}

**Additional Topics:** Battle Logic, Entities and Components, Equipment and Consumables

### gui.impl.lobby.battle_pass.battle_pass_buy_view.IBattlePassController.getChapterStarterPack

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, chapterID)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.battle_pass.battle_pass_buy_view.IBattlePassController"
}

**Additional Topics:** Battle Logic, Entities and Components, Equipment and Consumables

### gui.impl.lobby.battle_pass.battle_pass_buy_view.IBattlePassController.getChapterState

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, chapterID)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.battle_pass.battle_pass_buy_view.IBattlePassController"
}

**Additional Topics:** Battle Logic, Entities and Components, Equipment and Consumables

### gui.impl.lobby.battle_pass.battle_pass_buy_view.IBattlePassController.getChapterStyleProgress

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, chapter)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.battle_pass.battle_pass_buy_view.IBattlePassController"
}

**Additional Topics:** Battle Logic, Vehicle Customization, Entities and Components, Equipment and Consumables

### gui.impl.lobby.battle_pass.battle_pass_buy_view.IBattlePassController.getChapterToTankmenScreen

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.battle_pass.battle_pass_buy_view.IBattlePassController"
}

### gui.impl.lobby.battle_pass.battle_pass_buy_view.IBattlePassController.getCompletedCyclesCount

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, chapterID)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.battle_pass.battle_pass_buy_view.IBattlePassController"
}

**Additional Topics:** Battle Logic, Entities and Components, Equipment and Consumables

### gui.impl.lobby.battle_pass.battle_pass_buy_view.IBattlePassController.getCurrentChapterID

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.battle_pass.battle_pass_buy_view.IBattlePassController"
}

**Additional Topics:** Battle Logic, Entities and Components, Equipment and Consumables

### gui.impl.lobby.battle_pass.battle_pass_buy_view.IBattlePassController.getCurrentCollectionId

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.battle_pass.battle_pass_buy_view.IBattlePassController"
}

**Additional Topics:** Battle Logic, Entities and Components, Equipment and Consumables

### gui.impl.lobby.battle_pass.battle_pass_buy_view.IBattlePassController.getCurrentLevel

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.battle_pass.battle_pass_buy_view.IBattlePassController"
}

**Additional Topics:** Battle Logic, Entities and Components, Equipment and Consumables

### gui.impl.lobby.battle_pass.battle_pass_buy_view.IBattlePassController.getCurrentLevelWithPostProgress

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.battle_pass.battle_pass_buy_view.IBattlePassController"
}

**Additional Topics:** Battle Logic, Entities and Components, Equipment and Consumables

### gui.impl.lobby.battle_pass.battle_pass_buy_view.IBattlePassController.getExtraChapterIDs

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.battle_pass.battle_pass_buy_view.IBattlePassController"
}

**Additional Topics:** Battle Logic, Entities and Components, Equipment and Consumables, Localization and Text

### gui.impl.lobby.battle_pass.battle_pass_buy_view.IBattlePassController.getFinalOfferTime

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.battle_pass.battle_pass_buy_view.IBattlePassController"
}

**Additional Topics:** Battle Logic, Entities and Components, Equipment and Consumables, Store and Purchases

### gui.impl.lobby.battle_pass.battle_pass_buy_view.IBattlePassController.getFinalOfferTimeLeft

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.battle_pass.battle_pass_buy_view.IBattlePassController"
}

**Additional Topics:** Battle Logic, Entities and Components, Equipment and Consumables, Store and Purchases

### gui.impl.lobby.battle_pass.battle_pass_buy_view.IBattlePassController.getFreeFinalRewardTypes

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, chapterID)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.battle_pass.battle_pass_buy_view.IBattlePassController"
}

**Additional Topics:** Battle Logic, Entities and Components, Equipment and Consumables, Progression and Economy

### gui.impl.lobby.battle_pass.battle_pass_buy_view.IBattlePassController.getFreePoints

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.battle_pass.battle_pass_buy_view.IBattlePassController"
}

**Additional Topics:** Battle Logic, Entities and Components, Equipment and Consumables

### gui.impl.lobby.battle_pass.battle_pass_buy_view.IBattlePassController.getFullChapterPoints

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, chapterID)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.battle_pass.battle_pass_buy_view.IBattlePassController"
}

**Additional Topics:** Battle Logic, Entities and Components, Equipment and Consumables

### gui.impl.lobby.battle_pass.battle_pass_buy_view.IBattlePassController.getHolidayChapterID

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.battle_pass.battle_pass_buy_view.IBattlePassController"
}

**Additional Topics:** Battle Logic, Entities and Components, Equipment and Consumables

### gui.impl.lobby.battle_pass.battle_pass_buy_view.IBattlePassController.getLevelByPoints

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, chapterID, points)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.battle_pass.battle_pass_buy_view.IBattlePassController"
}

**Additional Topics:** Battle Logic, Entities and Components, Equipment and Consumables

### gui.impl.lobby.battle_pass.battle_pass_buy_view.IBattlePassController.getLevelInChapter

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, chapterID)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.battle_pass.battle_pass_buy_view.IBattlePassController"
}

**Additional Topics:** Battle Logic, Entities and Components, Equipment and Consumables

### gui.impl.lobby.battle_pass.battle_pass_buy_view.IBattlePassController.getLevelPoints

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, chapterID, level)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.battle_pass.battle_pass_buy_view.IBattlePassController"
}

**Additional Topics:** Battle Logic, Entities and Components, Equipment and Consumables

### gui.impl.lobby.battle_pass.battle_pass_buy_view.IBattlePassController.getLevelProgression

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, chapterID)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.battle_pass.battle_pass_buy_view.IBattlePassController"
}

**Additional Topics:** Battle Logic, Entities and Components, Equipment and Consumables, Progression and Economy

### gui.impl.lobby.battle_pass.battle_pass_buy_view.IBattlePassController.getLevelsConfig

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, chapterID)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.battle_pass.battle_pass_buy_view.IBattlePassController"
}

**Additional Topics:** Battle Logic, Entities and Components, Equipment and Consumables, Resources and Configuration

### gui.impl.lobby.battle_pass.battle_pass_buy_view.IBattlePassController.getMainChapterIDs

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.battle_pass.battle_pass_buy_view.IBattlePassController"
}

**Additional Topics:** Battle Logic, Entities and Components, Equipment and Consumables

### gui.impl.lobby.battle_pass.battle_pass_buy_view.IBattlePassController.getMaxLevelInChapter

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, chapterId)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.battle_pass.battle_pass_buy_view.IBattlePassController"
}

**Additional Topics:** Battle Logic, Entities and Components, Equipment and Consumables

### gui.impl.lobby.battle_pass.battle_pass_buy_view.IBattlePassController.getNotChosenRewardCount

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.battle_pass.battle_pass_buy_view.IBattlePassController"
}

**Additional Topics:** Battle Logic, Entities and Components, Equipment and Consumables, Progression and Economy

### gui.impl.lobby.battle_pass.battle_pass_buy_view.IBattlePassController.getNotChosenRewardsIter

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.battle_pass.battle_pass_buy_view.IBattlePassController"
}

**Additional Topics:** Battle Logic, Entities and Components, Equipment and Consumables, Progression and Economy

### gui.impl.lobby.battle_pass.battle_pass_buy_view.IBattlePassController.getPackedAwardsInterval

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.battle_pass.battle_pass_buy_view.IBattlePassController"
}

**Additional Topics:** Battle Logic, Entities and Components, Equipment and Consumables

### gui.impl.lobby.battle_pass.battle_pass_buy_view.IBattlePassController.getPaidFinalRewardTypes

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, chapterID)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.battle_pass.battle_pass_buy_view.IBattlePassController"
}

**Additional Topics:** Battle Logic, Entities and Components, Equipment and Consumables, Progression and Economy

### gui.impl.lobby.battle_pass.battle_pass_buy_view.IBattlePassController.getPerBattlePoints

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.battle_pass.battle_pass_buy_view.IBattlePassController"
}

**Additional Topics:** Battle Logic, Entities and Components, Equipment and Consumables

### gui.impl.lobby.battle_pass.battle_pass_buy_view.IBattlePassController.getPerBattleRoyalePoints

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.battle_pass.battle_pass_buy_view.IBattlePassController"
}

**Additional Topics:** Battle Logic, Entities and Components, Equipment and Consumables

### gui.impl.lobby.battle_pass.battle_pass_buy_view.IBattlePassController.getPointsDiffForVehicle

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.battle_pass.battle_pass_buy_view.IBattlePassController"
}

**Additional Topics:** Battle Logic, Entities and Components, Equipment and Consumables, Vehicles

### gui.impl.lobby.battle_pass.battle_pass_buy_view.IBattlePassController.getPointsInChapter

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, chapterID)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.battle_pass.battle_pass_buy_view.IBattlePassController"
}

**Additional Topics:** Battle Logic, Entities and Components, Equipment and Consumables

### gui.impl.lobby.battle_pass.battle_pass_buy_view.IBattlePassController.getPostProgressionChapterID

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.battle_pass.battle_pass_buy_view.IBattlePassController"
}

**Additional Topics:** Battle Logic, Entities and Components, Equipment and Consumables, Progression and Economy

### gui.impl.lobby.battle_pass.battle_pass_buy_view.IBattlePassController.getProgressionByPoints

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, chapterID, points, level)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.battle_pass.battle_pass_buy_view.IBattlePassController"
}

**Additional Topics:** Battle Logic, Entities and Components, Equipment and Consumables, Progression and Economy

### gui.impl.lobby.battle_pass.battle_pass_buy_view.IBattlePassController.getRegularChapterIDs

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.battle_pass.battle_pass_buy_view.IBattlePassController"
}

**Additional Topics:** Battle Logic, Entities and Components, Equipment and Consumables

### gui.impl.lobby.battle_pass.battle_pass_buy_view.IBattlePassController.getRewardLogic

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.battle_pass.battle_pass_buy_view.IBattlePassController"
}

**Additional Topics:** Battle Logic, Entities and Components, Equipment and Consumables, Progression and Economy

### gui.impl.lobby.battle_pass.battle_pass_buy_view.IBattlePassController.getRewardTypes

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, chapterID)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.battle_pass.battle_pass_buy_view.IBattlePassController"
}

**Additional Topics:** Battle Logic, Entities and Components, Equipment and Consumables, Progression and Economy

### gui.impl.lobby.battle_pass.battle_pass_buy_view.IBattlePassController.getSeasonFinishTime

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.battle_pass.battle_pass_buy_view.IBattlePassController"
}

**Additional Topics:** Battle Logic, Entities and Components, Equipment and Consumables

### gui.impl.lobby.battle_pass.battle_pass_buy_view.IBattlePassController.getSeasonID

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.battle_pass.battle_pass_buy_view.IBattlePassController"
}

**Additional Topics:** Battle Logic, Entities and Components, Equipment and Consumables

### gui.impl.lobby.battle_pass.battle_pass_buy_view.IBattlePassController.getSeasonNum

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.battle_pass.battle_pass_buy_view.IBattlePassController"
}

**Additional Topics:** Battle Logic, Entities and Components, Equipment and Consumables

### gui.impl.lobby.battle_pass.battle_pass_buy_view.IBattlePassController.getSeasonStartTime

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.battle_pass.battle_pass_buy_view.IBattlePassController"
}

**Additional Topics:** Battle Logic, Entities and Components, Equipment and Consumables

### gui.impl.lobby.battle_pass.battle_pass_buy_view.IBattlePassController.getSeasonTimeLeft

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.battle_pass.battle_pass_buy_view.IBattlePassController"
}

**Additional Topics:** Battle Logic, Entities and Components, Equipment and Consumables

### gui.impl.lobby.battle_pass.battle_pass_buy_view.IBattlePassController.getSingleAward

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.battle_pass.battle_pass_buy_view.IBattlePassController"
}

**Additional Topics:** Battle Logic, Entities and Components, Equipment and Consumables

### gui.impl.lobby.battle_pass.battle_pass_buy_view.IBattlePassController.getSpecialTankmen

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.battle_pass.battle_pass_buy_view.IBattlePassController"
}

**Additional Topics:** Battle Logic, Entities and Components, Equipment and Consumables, Vehicles

### gui.impl.lobby.battle_pass.battle_pass_buy_view.IBattlePassController.getSpecialVehicleCapBonus

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.battle_pass.battle_pass_buy_view.IBattlePassController"
}

**Additional Topics:** Battle Logic, Entities and Components, Equipment and Consumables, Vehicles

### gui.impl.lobby.battle_pass.battle_pass_buy_view.IBattlePassController.getSpecialVehicles

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.battle_pass.battle_pass_buy_view.IBattlePassController"
}

**Additional Topics:** Battle Logic, Entities and Components, Equipment and Consumables, Vehicles

### gui.impl.lobby.battle_pass.battle_pass_buy_view.IBattlePassController.getState

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.battle_pass.battle_pass_buy_view.IBattlePassController"
}

**Additional Topics:** Battle Logic, Entities and Components, Equipment and Consumables

### gui.impl.lobby.battle_pass.battle_pass_buy_view.IBattlePassController.getStylesConfig

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.battle_pass.battle_pass_buy_view.IBattlePassController"
}

**Additional Topics:** Battle Logic, Vehicle Customization, Entities and Components, Equipment and Consumables

### gui.impl.lobby.battle_pass.battle_pass_buy_view.IBattlePassController.getSupportedArenaBonusTypes

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.battle_pass.battle_pass_buy_view.IBattlePassController"
}

**Additional Topics:** Battle Logic, Entities and Components, Equipment and Consumables

### gui.impl.lobby.battle_pass.battle_pass_buy_view.IBattlePassController.getTankmenEntitlements

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.battle_pass.battle_pass_buy_view.IBattlePassController"
}

**Additional Topics:** Battle Logic, Entities and Components, Equipment and Consumables, Vehicles

### gui.impl.lobby.battle_pass.battle_pass_buy_view.IBattlePassController.getTankmenScreenID

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, chapterID)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.battle_pass.battle_pass_buy_view.IBattlePassController"
}

### gui.impl.lobby.battle_pass.battle_pass_buy_view.IBattlePassController.getTankmenScreens

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.battle_pass.battle_pass_buy_view.IBattlePassController"
}

### gui.impl.lobby.battle_pass.battle_pass_buy_view.IBattlePassController.getVehicleCapBonus

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, intCD)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.battle_pass.battle_pass_buy_view.IBattlePassController"
}

**Additional Topics:** Battle Logic, Entities and Components, Equipment and Consumables, Vehicles

### gui.impl.lobby.battle_pass.battle_pass_buy_view.IBattlePassController.getVehicleProgression

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, intCD)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.battle_pass.battle_pass_buy_view.IBattlePassController"
}

**Additional Topics:** Battle Logic, Entities and Components, Equipment and Consumables, Progression and Economy

### gui.impl.lobby.battle_pass.battle_pass_buy_view.IBattlePassController.getVisibleGameModes

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.battle_pass.battle_pass_buy_view.IBattlePassController"
}

**Additional Topics:** Battle Modes and Scenarios, Battle Logic, Entities and Components, Equipment and Consumables

### gui.impl.lobby.battle_pass.battle_pass_buy_view.IBattlePassController.hasActiveChapter

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.battle_pass.battle_pass_buy_view.IBattlePassController"
}

**Additional Topics:** Battle Logic, Entities and Components, Equipment and Consumables

### gui.impl.lobby.battle_pass.battle_pass_buy_view.IBattlePassController.hasAnyOfferGiftToken

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.battle_pass.battle_pass_buy_view.IBattlePassController"
}

**Additional Topics:** Battle Logic, Entities and Components, Equipment and Consumables, Store and Purchases

### gui.impl.lobby.battle_pass.battle_pass_buy_view.IBattlePassController.hasExtra

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.battle_pass.battle_pass_buy_view.IBattlePassController"
}

**Additional Topics:** Battle Logic, Entities and Components, Equipment and Consumables

### gui.impl.lobby.battle_pass.battle_pass_buy_view.IBattlePassController.hasMaxPointsOnVehicle

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, intCD)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.battle_pass.battle_pass_buy_view.IBattlePassController"
}

**Additional Topics:** Battle Logic, Entities and Components, Equipment and Consumables, Vehicles

### gui.impl.lobby.battle_pass.battle_pass_buy_view.IBattlePassController.isActive

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.battle_pass.battle_pass_buy_view.IBattlePassController"
}

**Additional Topics:** Battle Logic, Entities and Components, Equipment and Consumables

### gui.impl.lobby.battle_pass.battle_pass_buy_view.IBattlePassController.isAllMainChaptersBought

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.battle_pass.battle_pass_buy_view.IBattlePassController"
}

**Additional Topics:** Battle Logic, Entities and Components, Equipment and Consumables

### gui.impl.lobby.battle_pass.battle_pass_buy_view.IBattlePassController.isBought

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.battle_pass.battle_pass_buy_view.IBattlePassController"
}

**Additional Topics:** Battle Logic, Entities and Components, Equipment and Consumables

### gui.impl.lobby.battle_pass.battle_pass_buy_view.IBattlePassController.isChapterActive

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, chapterID)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.battle_pass.battle_pass_buy_view.IBattlePassController"
}

**Additional Topics:** Battle Logic, Entities and Components, Equipment and Consumables

### gui.impl.lobby.battle_pass.battle_pass_buy_view.IBattlePassController.isChapterCompleted

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, chapterID)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.battle_pass.battle_pass_buy_view.IBattlePassController"
}

**Additional Topics:** Battle Logic, Entities and Components, Equipment and Consumables

### gui.impl.lobby.battle_pass.battle_pass_buy_view.IBattlePassController.isChapterExists

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, chapterID)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.battle_pass.battle_pass_buy_view.IBattlePassController"
}

**Additional Topics:** Battle Logic, Entities and Components, Equipment and Consumables

### gui.impl.lobby.battle_pass.battle_pass_buy_view.IBattlePassController.isChooseRewardEnabled

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, awardType, chapterId, level)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.battle_pass.battle_pass_buy_view.IBattlePassController"
}

**Additional Topics:** Battle Logic, Entities and Components, Equipment and Consumables, Progression and Economy

### gui.impl.lobby.battle_pass.battle_pass_buy_view.IBattlePassController.isCompleted

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.battle_pass.battle_pass_buy_view.IBattlePassController"
}

**Additional Topics:** Battle Logic, Entities and Components, Equipment and Consumables

### gui.impl.lobby.battle_pass.battle_pass_buy_view.IBattlePassController.isDisabled

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.battle_pass.battle_pass_buy_view.IBattlePassController"
}

**Additional Topics:** Battle Logic, Entities and Components, Equipment and Consumables

### gui.impl.lobby.battle_pass.battle_pass_buy_view.IBattlePassController.isEnabled

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.battle_pass.battle_pass_buy_view.IBattlePassController"
}

**Additional Topics:** Battle Logic, Entities and Components, Equipment and Consumables

### gui.impl.lobby.battle_pass.battle_pass_buy_view.IBattlePassController.isExtraChapter

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, chapterID)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.battle_pass.battle_pass_buy_view.IBattlePassController"
}

**Additional Topics:** Battle Logic, Entities and Components, Equipment and Consumables

### gui.impl.lobby.battle_pass.battle_pass_buy_view.IBattlePassController.isFinalLevel

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, chapterID, level)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.battle_pass.battle_pass_buy_view.IBattlePassController"
}

**Additional Topics:** Battle Logic, Entities and Components, Equipment and Consumables

### gui.impl.lobby.battle_pass.battle_pass_buy_view.IBattlePassController.isGameModeEnabled

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, arenaBonusType)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.battle_pass.battle_pass_buy_view.IBattlePassController"
}

**Additional Topics:** Battle Modes and Scenarios, Battle Logic, Entities and Components, Equipment and Consumables

### gui.impl.lobby.battle_pass.battle_pass_buy_view.IBattlePassController.isHoliday

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.battle_pass.battle_pass_buy_view.IBattlePassController"
}

**Additional Topics:** Battle Logic, Entities and Components, Equipment and Consumables

### gui.impl.lobby.battle_pass.battle_pass_buy_view.IBattlePassController.isNeedToTakeReward

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, chapterId, awardType, level)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.battle_pass.battle_pass_buy_view.IBattlePassController"
}

**Additional Topics:** Battle Logic, Entities and Components, Equipment and Consumables, Progression and Economy

### gui.impl.lobby.battle_pass.battle_pass_buy_view.IBattlePassController.isOfferEnabled

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.battle_pass.battle_pass_buy_view.IBattlePassController"
}

**Additional Topics:** Battle Logic, Entities and Components, Equipment and Consumables, Store and Purchases

### gui.impl.lobby.battle_pass.battle_pass_buy_view.IBattlePassController.isPaused

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.battle_pass.battle_pass_buy_view.IBattlePassController"
}

**Additional Topics:** Battle Logic, Entities and Components, Equipment and Consumables

### gui.impl.lobby.battle_pass.battle_pass_buy_view.IBattlePassController.isPostProgressionActive

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.battle_pass.battle_pass_buy_view.IBattlePassController"
}

**Additional Topics:** Battle Logic, Entities and Components, Equipment and Consumables, Progression and Economy

### gui.impl.lobby.battle_pass.battle_pass_buy_view.IBattlePassController.isProgressionOnVehiclePossible

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, intCD)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.battle_pass.battle_pass_buy_view.IBattlePassController"
}

**Additional Topics:** Battle Logic, Entities and Components, Equipment and Consumables, Progression and Economy

### gui.impl.lobby.battle_pass.battle_pass_buy_view.IBattlePassController.isRareLevel

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, chapterID, level)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.battle_pass.battle_pass_buy_view.IBattlePassController"
}

**Additional Topics:** Battle Logic, Entities and Components, Equipment and Consumables

### gui.impl.lobby.battle_pass.battle_pass_buy_view.IBattlePassController.isRegularProgressionCompleted

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.battle_pass.battle_pass_buy_view.IBattlePassController"
}

**Additional Topics:** Battle Logic, Entities and Components, Equipment and Consumables, Progression and Economy

### gui.impl.lobby.battle_pass.battle_pass_buy_view.IBattlePassController.isSeasonFinished

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.battle_pass.battle_pass_buy_view.IBattlePassController"
}

**Additional Topics:** Battle Logic, Entities and Components, Equipment and Consumables

### gui.impl.lobby.battle_pass.battle_pass_buy_view.IBattlePassController.isSeasonStarted

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.battle_pass.battle_pass_buy_view.IBattlePassController"
}

**Additional Topics:** Battle Logic, Entities and Components, Equipment and Consumables

### gui.impl.lobby.battle_pass.battle_pass_buy_view.IBattlePassController.isSpecialVehicle

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, intCD)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.battle_pass.battle_pass_buy_view.IBattlePassController"
}

**Additional Topics:** Battle Logic, Entities and Components, Equipment and Consumables, Vehicles

### gui.impl.lobby.battle_pass.battle_pass_buy_view.IBattlePassController.isValidBattleType

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, prbEntity)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.battle_pass.battle_pass_buy_view.IBattlePassController"
}

**Additional Topics:** Battle Logic, Entities and Components, Equipment and Consumables

### gui.impl.lobby.battle_pass.battle_pass_buy_view.IBattlePassController.isVisible

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.battle_pass.battle_pass_buy_view.IBattlePassController"
}

**Additional Topics:** Battle Logic, Entities and Components, Equipment and Consumables

### gui.impl.lobby.battle_pass.battle_pass_buy_view.IBattlePassController.isVoicedTankman

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, tankmanGroupName)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.battle_pass.battle_pass_buy_view.IBattlePassController"
}

**Additional Topics:** Sound and Audio, Battle Logic, Entities and Components, Equipment and Consumables

### gui.impl.lobby.battle_pass.battle_pass_buy_view.IBattlePassController.replaceOfferByReward

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, bonuses)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.battle_pass.battle_pass_buy_view.IBattlePassController"
}

**Additional Topics:** Battle Logic, Entities and Components, Equipment and Consumables, Progression and Economy

### gui.impl.lobby.battle_pass.battle_pass_buy_view.IBattlePassController.takeAllRewards

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.battle_pass.battle_pass_buy_view.IBattlePassController"
}

**Additional Topics:** Battle Logic, Entities and Components, Equipment and Consumables, Progression and Economy

### gui.impl.lobby.battle_pass.battle_pass_buy_view.IBattlePassController.takeRewardForLevel

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, chapterID, level)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.battle_pass.battle_pass_buy_view.IBattlePassController"
}

**Additional Topics:** Battle Logic, Entities and Components, Equipment and Consumables, Progression and Economy

### gui.impl.lobby.battle_pass.battle_pass_buy_view.IBattlePassController.tankmenCacheUpdate

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.battle_pass.battle_pass_buy_view.IBattlePassController"
}

**Additional Topics:** Battle Logic, Entities and Components, Equipment and Consumables, Vehicles

### gui.impl.lobby.battle_pass.battle_pass_buy_view.IWalletController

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

**Additional Topics:** Battle Logic, Entities and Components, Equipment and Consumables

### gui.impl.lobby.battle_pass.battle_pass_buy_view.IWalletController.componentsStatuses

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.impl.lobby.battle_pass.battle_pass_buy_view.IWalletController"
}

**Additional Topics:** Entities and Components

### gui.impl.lobby.battle_pass.battle_pass_buy_view.IWalletController.isAvailable

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.impl.lobby.battle_pass.battle_pass_buy_view.IWalletController"
}

**Additional Topics:** Battle Logic, Entities and Components, Equipment and Consumables

### gui.impl.lobby.battle_pass.battle_pass_buy_view.IWalletController.isNotAvailable

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.impl.lobby.battle_pass.battle_pass_buy_view.IWalletController"
}

**Additional Topics:** Battle Logic, Entities and Components, Equipment and Consumables

### gui.impl.lobby.battle_pass.battle_pass_buy_view.IWalletController.isSyncing

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.impl.lobby.battle_pass.battle_pass_buy_view.IWalletController"
}

**Additional Topics:** Battle Logic, Client-Server Communication, Entities and Components, Equipment and Consumables

### gui.impl.lobby.battle_pass.battle_pass_buy_view.IWalletController.status

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.impl.lobby.battle_pass.battle_pass_buy_view.IWalletController"
}

**Additional Topics:** Battle Logic, Entities and Components, Equipment and Consumables

### gui.impl.lobby.battle_pass.battle_pass_buy_view.R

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

**Additional Topics:** XML and Game Configuration, Battle Logic, Equipment and Consumables, Resources and Configuration

### gui.impl.lobby.battle_pass.battle_pass_buy_view.ViewComponent

- Type: class
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "attribute_count": 30, 
  "attribute_names": [
    "_ViewComponent__constructChildFromFactory", 
    "_ViewComponent__onChildEnabledChanged", 
    "_abc_cache", 
    "_abc_negative_cache", 
    "_abc_negative_cache_version", 
    "_abc_registry", 
    "_constructChild", 
    "_finalize", 
    "_getChild", 
    "_getChildComponents", 
    "_getRoot", 
    "_initChildren", 
    "_onLoading", 
    "_prepareChild", 
    "_prepareChildren", 
    "_registerChild", 
    "_removeChildren", 
    "_setChild", 
    "_unregisterChild", 
    "dependencies", 
    "dependents", 
    "getChildByPosId", 
    "isEnabled", 
    "prepare", 
    "setEnabled"
  ], 
  "bases": [
    "gui.impl.pub.view_impl.ViewImpl"
  ]
}

### gui.impl.lobby.battle_pass.battle_pass_buy_view.ViewComponent._ViewComponent__constructChildFromFactory

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, resId, *args, **kwargs)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.battle_pass.battle_pass_buy_view.ViewComponent"
}

### gui.impl.lobby.battle_pass.battle_pass_buy_view.ViewComponent._ViewComponent__onChildEnabledChanged

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, uid)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.battle_pass.battle_pass_buy_view.ViewComponent"
}

### gui.impl.lobby.battle_pass.battle_pass_buy_view.ViewComponent._constructChild

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.battle_pass.battle_pass_buy_view.ViewComponent"
}

### gui.impl.lobby.battle_pass.battle_pass_buy_view.ViewComponent._finalize

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.battle_pass.battle_pass_buy_view.ViewComponent"
}

### gui.impl.lobby.battle_pass.battle_pass_buy_view.ViewComponent._getChild

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, posId)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.battle_pass.battle_pass_buy_view.ViewComponent"
}

### gui.impl.lobby.battle_pass.battle_pass_buy_view.ViewComponent._getChildComponents

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.battle_pass.battle_pass_buy_view.ViewComponent"
}

### gui.impl.lobby.battle_pass.battle_pass_buy_view.ViewComponent._getRoot

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.battle_pass.battle_pass_buy_view.ViewComponent"
}

### gui.impl.lobby.battle_pass.battle_pass_buy_view.ViewComponent._initChildren

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.battle_pass.battle_pass_buy_view.ViewComponent"
}

### gui.impl.lobby.battle_pass.battle_pass_buy_view.ViewComponent._onLoading

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, *args, **kwargs)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.battle_pass.battle_pass_buy_view.ViewComponent"
}

### gui.impl.lobby.battle_pass.battle_pass_buy_view.ViewComponent._prepareChild

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, uid, child)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.battle_pass.battle_pass_buy_view.ViewComponent"
}

### gui.impl.lobby.battle_pass.battle_pass_buy_view.ViewComponent._prepareChildren

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.battle_pass.battle_pass_buy_view.ViewComponent"
}

### gui.impl.lobby.battle_pass.battle_pass_buy_view.ViewComponent._registerChild

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, posId, child)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.battle_pass.battle_pass_buy_view.ViewComponent"
}

### gui.impl.lobby.battle_pass.battle_pass_buy_view.ViewComponent._removeChildren

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.battle_pass.battle_pass_buy_view.ViewComponent"
}

### gui.impl.lobby.battle_pass.battle_pass_buy_view.ViewComponent._setChild

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, posId, child)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.battle_pass.battle_pass_buy_view.ViewComponent"
}

### gui.impl.lobby.battle_pass.battle_pass_buy_view.ViewComponent._unregisterChild

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, uid, destroy)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.battle_pass.battle_pass_buy_view.ViewComponent"
}

### gui.impl.lobby.battle_pass.battle_pass_buy_view.ViewComponent.dependencies

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.impl.lobby.battle_pass.battle_pass_buy_view.ViewComponent"
}

### gui.impl.lobby.battle_pass.battle_pass_buy_view.ViewComponent.dependents

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.impl.lobby.battle_pass.battle_pass_buy_view.ViewComponent"
}

### gui.impl.lobby.battle_pass.battle_pass_buy_view.ViewComponent.getChildByPosId

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, posId)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.battle_pass.battle_pass_buy_view.ViewComponent"
}

### gui.impl.lobby.battle_pass.battle_pass_buy_view.ViewComponent.isEnabled

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.battle_pass.battle_pass_buy_view.ViewComponent"
}

### gui.impl.lobby.battle_pass.battle_pass_buy_view.ViewComponent.prepare

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.battle_pass.battle_pass_buy_view.ViewComponent"
}

### gui.impl.lobby.battle_pass.battle_pass_buy_view.ViewComponent.setEnabled

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, value)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.battle_pass.battle_pass_buy_view.ViewComponent"
}

### gui.impl.lobby.battle_pass.battle_pass_buy_view._logger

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

**Additional Topics:** Battle Logic, Equipment and Consumables, Logging and Diagnostics

### gui.impl.lobby.battle_pass.battle_pass_buy_view.generatePackage

- Type: function
- Evidence Levels: CONFIRMED
- Signature: (chapterID)

**Attributes and Metadata (JSON):**

{
  "callable": true
}

**Additional Topics:** Battle Logic, Equipment and Consumables, File System and Packages, Resources and Configuration

### gui.impl.lobby.battle_pass.battle_pass_buy_view.packBonusModelAndTooltipData

- Type: function
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "callable": true
}

**Additional Topics:** Battle Logic, Battle Modes and Scenarios, Equipment and Consumables

### gui.impl.lobby.battle_pass.battle_pass_buy_view.replaceNoneKwargsModel

- Type: function
- Evidence Levels: CONFIRMED
- Signature: (func)

**Attributes and Metadata (JSON):**

{
  "callable": true
}

**Additional Topics:** Battle Logic, Battle Modes and Scenarios, Equipment and Consumables

### gui.impl.lobby.battle_pass.battle_pass_buy_view.showBattlePass

- Type: function
- Evidence Levels: CONFIRMED
- Signature: (*args, **kwargs)

**Attributes and Metadata (JSON):**

{
  "callable": true
}

**Additional Topics:** Battle Logic, Equipment and Consumables

### gui.impl.lobby.battle_pass.battle_pass_buy_view.showBuyBattlePassOverlay

- Type: function
- Evidence Levels: CONFIRMED
- Signature: (*args, **kwargs)

**Attributes and Metadata (JSON):**

{
  "callable": true
}

**Additional Topics:** Battle Logic, Equipment and Consumables

## Relationships

- gui.impl.lobby.battle_pass.battle_pass_buy_view.IBattlePassController - **INHERITS** -> skeletons.gui.game_control.IGameController (Runtime class __bases__)
- gui.impl.lobby.battle_pass.battle_pass_buy_view.IBattlePassController - **DECLARES_METHOD** -> gui.impl.lobby.battle_pass.battle_pass_buy_view.IBattlePassController.getVisibleGameModes (Runtime class dictionary)
- gui.impl.lobby.battle_pass.battle_pass_buy_view.IBattlePassController - **DECLARES_METHOD** -> gui.impl.lobby.battle_pass.battle_pass_buy_view.IBattlePassController.isChooseRewardEnabled (Runtime class dictionary)
- gui.impl.lobby.battle_pass.battle_pass_buy_view.IBattlePassController - **DECLARES_METHOD** -> gui.impl.lobby.battle_pass.battle_pass_buy_view.IBattlePassController.isDisabled (Runtime class dictionary)
- gui.impl.lobby.battle_pass.battle_pass_buy_view.IBattlePassController - **DECLARES_METHOD** -> gui.impl.lobby.battle_pass.battle_pass_buy_view.IBattlePassController.isAllMainChaptersBought (Runtime class dictionary)
- gui.impl.lobby.battle_pass.battle_pass_buy_view.IBattlePassController - **DECLARES_METHOD** -> gui.impl.lobby.battle_pass.battle_pass_buy_view.IBattlePassController.getExtraChapterIDs (Runtime class dictionary)
- gui.impl.lobby.battle_pass.battle_pass_buy_view.IBattlePassController - **DECLARES_METHOD** -> gui.impl.lobby.battle_pass.battle_pass_buy_view.IBattlePassController.getMainChapterIDs (Runtime class dictionary)
- gui.impl.lobby.battle_pass.battle_pass_buy_view.IBattlePassController - **DECLARES_METHOD** -> gui.impl.lobby.battle_pass.battle_pass_buy_view.IBattlePassController.hasExtra (Runtime class dictionary)
- gui.impl.lobby.battle_pass.battle_pass_buy_view.IBattlePassController - **DECLARES_METHOD** -> gui.impl.lobby.battle_pass.battle_pass_buy_view.IBattlePassController.getCurrentLevel (Runtime class dictionary)
- gui.impl.lobby.battle_pass.battle_pass_buy_view.IBattlePassController - **DECLARES_METHOD** -> gui.impl.lobby.battle_pass.battle_pass_buy_view.IBattlePassController.getSeasonID (Runtime class dictionary)
- gui.impl.lobby.battle_pass.battle_pass_buy_view.IBattlePassController - **DECLARES_METHOD** -> gui.impl.lobby.battle_pass.battle_pass_buy_view.IBattlePassController.getBattlePassCost (Runtime class dictionary)
- gui.impl.lobby.battle_pass.battle_pass_buy_view.IBattlePassController - **DECLARES_METHOD** -> gui.impl.lobby.battle_pass.battle_pass_buy_view.IBattlePassController.isVoicedTankman (Runtime class dictionary)
- gui.impl.lobby.battle_pass.battle_pass_buy_view.IBattlePassController - **DECLARES_METHOD** -> gui.impl.lobby.battle_pass.battle_pass_buy_view.IBattlePassController.isGameModeEnabled (Runtime class dictionary)
- gui.impl.lobby.battle_pass.battle_pass_buy_view.IBattlePassController - **DECLARES_METHOD** -> gui.impl.lobby.battle_pass.battle_pass_buy_view.IBattlePassController.getFinalOfferTime (Runtime class dictionary)
- gui.impl.lobby.battle_pass.battle_pass_buy_view.IBattlePassController - **DECLARES_METHOD** -> gui.impl.lobby.battle_pass.battle_pass_buy_view.IBattlePassController.getChapterIDs (Runtime class dictionary)
- gui.impl.lobby.battle_pass.battle_pass_buy_view.IBattlePassController - **DECLARES_METHOD** -> gui.impl.lobby.battle_pass.battle_pass_buy_view.IBattlePassController.getChapterRemainingTime (Runtime class dictionary)
- gui.impl.lobby.battle_pass.battle_pass_buy_view.IBattlePassController - **DECLARES_METHOD** -> gui.impl.lobby.battle_pass.battle_pass_buy_view.IBattlePassController.isEnabled (Runtime class dictionary)
- gui.impl.lobby.battle_pass.battle_pass_buy_view.IBattlePassController - **DECLARES_METHOD** -> gui.impl.lobby.battle_pass.battle_pass_buy_view.IBattlePassController.takeRewardForLevel (Runtime class dictionary)
- gui.impl.lobby.battle_pass.battle_pass_buy_view.IBattlePassController - **DECLARES_METHOD** -> gui.impl.lobby.battle_pass.battle_pass_buy_view.IBattlePassController.getSeasonStartTime (Runtime class dictionary)
- gui.impl.lobby.battle_pass.battle_pass_buy_view.IBattlePassController - **DECLARES_METHOD** -> gui.impl.lobby.battle_pass.battle_pass_buy_view.IBattlePassController.activateChapter (Runtime class dictionary)
- gui.impl.lobby.battle_pass.battle_pass_buy_view.IBattlePassController - **DECLARES_METHOD** -> gui.impl.lobby.battle_pass.battle_pass_buy_view.IBattlePassController.getStylesConfig (Runtime class dictionary)
- gui.impl.lobby.battle_pass.battle_pass_buy_view.IBattlePassController - **DECLARES_METHOD** -> gui.impl.lobby.battle_pass.battle_pass_buy_view.IBattlePassController.isSeasonFinished (Runtime class dictionary)
- gui.impl.lobby.battle_pass.battle_pass_buy_view.IBattlePassController - **DECLARES_METHOD** -> gui.impl.lobby.battle_pass.battle_pass_buy_view.IBattlePassController.getTankmenScreens (Runtime class dictionary)
- gui.impl.lobby.battle_pass.battle_pass_buy_view.IBattlePassController - **DECLARES_METHOD** -> gui.impl.lobby.battle_pass.battle_pass_buy_view.IBattlePassController.getHolidayChapterID (Runtime class dictionary)
- gui.impl.lobby.battle_pass.battle_pass_buy_view.IBattlePassController - **DECLARES_METHOD** -> gui.impl.lobby.battle_pass.battle_pass_buy_view.IBattlePassController.getMaxLevelInChapter (Runtime class dictionary)
- gui.impl.lobby.battle_pass.battle_pass_buy_view.IBattlePassController - **DECLARES_METHOD** -> gui.impl.lobby.battle_pass.battle_pass_buy_view.IBattlePassController.getLevelByPoints (Runtime class dictionary)
- gui.impl.lobby.battle_pass.battle_pass_buy_view.IBattlePassController - **DECLARES_METHOD** -> gui.impl.lobby.battle_pass.battle_pass_buy_view.IBattlePassController.isProgressionOnVehiclePossible (Runtime class dictionary)
- gui.impl.lobby.battle_pass.battle_pass_buy_view.IBattlePassController - **DECLARES_METHOD** -> gui.impl.lobby.battle_pass.battle_pass_buy_view.IBattlePassController.getSpecialVehicleCapBonus (Runtime class dictionary)
- gui.impl.lobby.battle_pass.battle_pass_buy_view.IBattlePassController - **DECLARES_METHOD** -> gui.impl.lobby.battle_pass.battle_pass_buy_view.IBattlePassController.getPointsInChapter (Runtime class dictionary)
- gui.impl.lobby.battle_pass.battle_pass_buy_view.IBattlePassController - **DECLARES_METHOD** -> gui.impl.lobby.battle_pass.battle_pass_buy_view.IBattlePassController.getTankmenEntitlements (Runtime class dictionary)
- gui.impl.lobby.battle_pass.battle_pass_buy_view.IBattlePassController - **DECLARES_METHOD** -> gui.impl.lobby.battle_pass.battle_pass_buy_view.IBattlePassController.getRegularChapterIDs (Runtime class dictionary)
- gui.impl.lobby.battle_pass.battle_pass_buy_view.IBattlePassController - **DECLARES_METHOD** -> gui.impl.lobby.battle_pass.battle_pass_buy_view.IBattlePassController.getRewardLogic (Runtime class dictionary)
- gui.impl.lobby.battle_pass.battle_pass_buy_view.IBattlePassController - **DECLARES_METHOD** -> gui.impl.lobby.battle_pass.battle_pass_buy_view.IBattlePassController.getChapterState (Runtime class dictionary)
- gui.impl.lobby.battle_pass.battle_pass_buy_view.IBattlePassController - **DECLARES_METHOD** -> gui.impl.lobby.battle_pass.battle_pass_buy_view.IBattlePassController.getPackedAwardsInterval (Runtime class dictionary)
- gui.impl.lobby.battle_pass.battle_pass_buy_view.IBattlePassController - **DECLARES_METHOD** -> gui.impl.lobby.battle_pass.battle_pass_buy_view.IBattlePassController.takeAllRewards (Runtime class dictionary)
- gui.impl.lobby.battle_pass.battle_pass_buy_view.IBattlePassController - **DECLARES_METHOD** -> gui.impl.lobby.battle_pass.battle_pass_buy_view.IBattlePassController.isChapterCompleted (Runtime class dictionary)
- gui.impl.lobby.battle_pass.battle_pass_buy_view.IBattlePassController - **DECLARES_METHOD** -> gui.impl.lobby.battle_pass.battle_pass_buy_view.IBattlePassController.getFreeFinalRewardTypes (Runtime class dictionary)
- gui.impl.lobby.battle_pass.battle_pass_buy_view.IBattlePassController - **DECLARES_METHOD** -> gui.impl.lobby.battle_pass.battle_pass_buy_view.IBattlePassController.getSeasonFinishTime (Runtime class dictionary)
- gui.impl.lobby.battle_pass.battle_pass_buy_view.IBattlePassController - **DECLARES_METHOD** -> gui.impl.lobby.battle_pass.battle_pass_buy_view.IBattlePassController.getChapterExpiration (Runtime class dictionary)
- gui.impl.lobby.battle_pass.battle_pass_buy_view.IBattlePassController - **DECLARES_METHOD** -> gui.impl.lobby.battle_pass.battle_pass_buy_view.IBattlePassController.getCompletedCyclesCount (Runtime class dictionary)
- gui.impl.lobby.battle_pass.battle_pass_buy_view.IBattlePassController - **DECLARES_METHOD** -> gui.impl.lobby.battle_pass.battle_pass_buy_view.IBattlePassController.getNotChosenRewardsIter (Runtime class dictionary)
- gui.impl.lobby.battle_pass.battle_pass_buy_view.IBattlePassController - **DECLARES_METHOD** -> gui.impl.lobby.battle_pass.battle_pass_buy_view.IBattlePassController.getLevelsConfig (Runtime class dictionary)
- gui.impl.lobby.battle_pass.battle_pass_buy_view.IBattlePassController - **DECLARES_METHOD** -> gui.impl.lobby.battle_pass.battle_pass_buy_view.IBattlePassController.isOfferEnabled (Runtime class dictionary)
- gui.impl.lobby.battle_pass.battle_pass_buy_view.IBattlePassController - **DECLARES_METHOD** -> gui.impl.lobby.battle_pass.battle_pass_buy_view.IBattlePassController.getSeasonNum (Runtime class dictionary)
- gui.impl.lobby.battle_pass.battle_pass_buy_view.IBattlePassController - **DECLARES_METHOD** -> gui.impl.lobby.battle_pass.battle_pass_buy_view.IBattlePassController.getChapterIndex (Runtime class dictionary)
- gui.impl.lobby.battle_pass.battle_pass_buy_view.IBattlePassController - **DECLARES_METHOD** -> gui.impl.lobby.battle_pass.battle_pass_buy_view.IBattlePassController.getVehicleProgression (Runtime class dictionary)
- gui.impl.lobby.battle_pass.battle_pass_buy_view.IBattlePassController - **DECLARES_METHOD** -> gui.impl.lobby.battle_pass.battle_pass_buy_view.IBattlePassController.getPointsDiffForVehicle (Runtime class dictionary)
- gui.impl.lobby.battle_pass.battle_pass_buy_view.IBattlePassController - **DECLARES_METHOD** -> gui.impl.lobby.battle_pass.battle_pass_buy_view.IBattlePassController.getSupportedArenaBonusTypes (Runtime class dictionary)
- gui.impl.lobby.battle_pass.battle_pass_buy_view.IBattlePassController - **DECLARES_METHOD** -> gui.impl.lobby.battle_pass.battle_pass_buy_view.IBattlePassController.isPaused (Runtime class dictionary)
- gui.impl.lobby.battle_pass.battle_pass_buy_view.IBattlePassController - **DECLARES_METHOD** -> gui.impl.lobby.battle_pass.battle_pass_buy_view.IBattlePassController.replaceOfferByReward (Runtime class dictionary)
- gui.impl.lobby.battle_pass.battle_pass_buy_view.IBattlePassController - **DECLARES_METHOD** -> gui.impl.lobby.battle_pass.battle_pass_buy_view.IBattlePassController.canChooseAnyReward (Runtime class dictionary)
- gui.impl.lobby.battle_pass.battle_pass_buy_view.IBattlePassController - **DECLARES_METHOD** -> gui.impl.lobby.battle_pass.battle_pass_buy_view.IBattlePassController.getPerBattleRoyalePoints (Runtime class dictionary)
- gui.impl.lobby.battle_pass.battle_pass_buy_view.IBattlePassController - **DECLARES_METHOD** -> gui.impl.lobby.battle_pass.battle_pass_buy_view.IBattlePassController.getSeasonTimeLeft (Runtime class dictionary)
- gui.impl.lobby.battle_pass.battle_pass_buy_view.IBattlePassController - **DECLARES_METHOD** -> gui.impl.lobby.battle_pass.battle_pass_buy_view.IBattlePassController.hasMaxPointsOnVehicle (Runtime class dictionary)
- gui.impl.lobby.battle_pass.battle_pass_buy_view.IBattlePassController - **DECLARES_METHOD** -> gui.impl.lobby.battle_pass.battle_pass_buy_view.IBattlePassController.getFreePoints (Runtime class dictionary)
- gui.impl.lobby.battle_pass.battle_pass_buy_view.IBattlePassController - **DECLARES_METHOD** -> gui.impl.lobby.battle_pass.battle_pass_buy_view.IBattlePassController.isRareLevel (Runtime class dictionary)
- gui.impl.lobby.battle_pass.battle_pass_buy_view.IBattlePassController - **DECLARES_METHOD** -> gui.impl.lobby.battle_pass.battle_pass_buy_view.IBattlePassController.getState (Runtime class dictionary)
- gui.impl.lobby.battle_pass.battle_pass_buy_view.IBattlePassController - **DECLARES_METHOD** -> gui.impl.lobby.battle_pass.battle_pass_buy_view.IBattlePassController.isChapterExists (Runtime class dictionary)
- gui.impl.lobby.battle_pass.battle_pass_buy_view.IBattlePassController - **DECLARES_METHOD** -> gui.impl.lobby.battle_pass.battle_pass_buy_view.IBattlePassController.getFullChapterPoints (Runtime class dictionary)
- gui.impl.lobby.battle_pass.battle_pass_buy_view.IBattlePassController - **DECLARES_METHOD** -> gui.impl.lobby.battle_pass.battle_pass_buy_view.IBattlePassController.getLevelProgression (Runtime class dictionary)
- gui.impl.lobby.battle_pass.battle_pass_buy_view.IBattlePassController - **DECLARES_METHOD** -> gui.impl.lobby.battle_pass.battle_pass_buy_view.IBattlePassController.getProgressionByPoints (Runtime class dictionary)
- gui.impl.lobby.battle_pass.battle_pass_buy_view.IBattlePassController - **DECLARES_METHOD** -> gui.impl.lobby.battle_pass.battle_pass_buy_view.IBattlePassController.getLevelPoints (Runtime class dictionary)
- gui.impl.lobby.battle_pass.battle_pass_buy_view.IBattlePassController - **DECLARES_METHOD** -> gui.impl.lobby.battle_pass.battle_pass_buy_view.IBattlePassController.isFinalLevel (Runtime class dictionary)
- gui.impl.lobby.battle_pass.battle_pass_buy_view.IBattlePassController - **DECLARES_METHOD** -> gui.impl.lobby.battle_pass.battle_pass_buy_view.IBattlePassController.isPostProgressionActive (Runtime class dictionary)
- gui.impl.lobby.battle_pass.battle_pass_buy_view.IBattlePassController - **DECLARES_METHOD** -> gui.impl.lobby.battle_pass.battle_pass_buy_view.IBattlePassController.getSpecialVehicles (Runtime class dictionary)
- gui.impl.lobby.battle_pass.battle_pass_buy_view.IBattlePassController - **DECLARES_METHOD** -> gui.impl.lobby.battle_pass.battle_pass_buy_view.IBattlePassController.isSeasonStarted (Runtime class dictionary)
- gui.impl.lobby.battle_pass.battle_pass_buy_view.IBattlePassController - **DECLARES_METHOD** -> gui.impl.lobby.battle_pass.battle_pass_buy_view.IBattlePassController.getChapterStarterPack (Runtime class dictionary)
- gui.impl.lobby.battle_pass.battle_pass_buy_view.IBattlePassController - **DECLARES_METHOD** -> gui.impl.lobby.battle_pass.battle_pass_buy_view.IBattlePassController.getChapterConfig (Runtime class dictionary)
- gui.impl.lobby.battle_pass.battle_pass_buy_view.IBattlePassController - **DECLARES_METHOD** -> gui.impl.lobby.battle_pass.battle_pass_buy_view.IBattlePassController.tankmenCacheUpdate (Runtime class dictionary)
- gui.impl.lobby.battle_pass.battle_pass_buy_view.IBattlePassController - **DECLARES_METHOD** -> gui.impl.lobby.battle_pass.battle_pass_buy_view.IBattlePassController.getSingleAward (Runtime class dictionary)
- gui.impl.lobby.battle_pass.battle_pass_buy_view.IBattlePassController - **DECLARES_METHOD** -> gui.impl.lobby.battle_pass.battle_pass_buy_view.IBattlePassController.getCurrentCollectionId (Runtime class dictionary)
- gui.impl.lobby.battle_pass.battle_pass_buy_view.IBattlePassController - **DECLARES_METHOD** -> gui.impl.lobby.battle_pass.battle_pass_buy_view.IBattlePassController.isCompleted (Runtime class dictionary)
- gui.impl.lobby.battle_pass.battle_pass_buy_view.IBattlePassController - **DECLARES_METHOD** -> gui.impl.lobby.battle_pass.battle_pass_buy_view.IBattlePassController.isNeedToTakeReward (Runtime class dictionary)
- gui.impl.lobby.battle_pass.battle_pass_buy_view.IBattlePassController - **DECLARES_METHOD** -> gui.impl.lobby.battle_pass.battle_pass_buy_view.IBattlePassController.getCurrentChapterID (Runtime class dictionary)
- gui.impl.lobby.battle_pass.battle_pass_buy_view.IBattlePassController - **DECLARES_METHOD** -> gui.impl.lobby.battle_pass.battle_pass_buy_view.IBattlePassController.getChapterLevelInterval (Runtime class dictionary)
- gui.impl.lobby.battle_pass.battle_pass_buy_view.IBattlePassController - **DECLARES_METHOD** -> gui.impl.lobby.battle_pass.battle_pass_buy_view.IBattlePassController.getCurrentLevelWithPostProgress (Runtime class dictionary)
- gui.impl.lobby.battle_pass.battle_pass_buy_view.IBattlePassController - **DECLARES_METHOD** -> gui.impl.lobby.battle_pass.battle_pass_buy_view.IBattlePassController.isValidBattleType (Runtime class dictionary)
- gui.impl.lobby.battle_pass.battle_pass_buy_view.IBattlePassController - **DECLARES_METHOD** -> gui.impl.lobby.battle_pass.battle_pass_buy_view.IBattlePassController.getPostProgressionChapterID (Runtime class dictionary)
- gui.impl.lobby.battle_pass.battle_pass_buy_view.IBattlePassController - **DECLARES_METHOD** -> gui.impl.lobby.battle_pass.battle_pass_buy_view.IBattlePassController.getVehicleCapBonus (Runtime class dictionary)
- gui.impl.lobby.battle_pass.battle_pass_buy_view.IBattlePassController - **DECLARES_METHOD** -> gui.impl.lobby.battle_pass.battle_pass_buy_view.IBattlePassController.getFinalOfferTimeLeft (Runtime class dictionary)
- gui.impl.lobby.battle_pass.battle_pass_buy_view.IBattlePassController - **DECLARES_METHOD** -> gui.impl.lobby.battle_pass.battle_pass_buy_view.IBattlePassController.isHoliday (Runtime class dictionary)
- gui.impl.lobby.battle_pass.battle_pass_buy_view.IBattlePassController - **DECLARES_METHOD** -> gui.impl.lobby.battle_pass.battle_pass_buy_view.IBattlePassController.isSpecialVehicle (Runtime class dictionary)
- gui.impl.lobby.battle_pass.battle_pass_buy_view.IBattlePassController - **DECLARES_METHOD** -> gui.impl.lobby.battle_pass.battle_pass_buy_view.IBattlePassController.hasActiveChapter (Runtime class dictionary)
- gui.impl.lobby.battle_pass.battle_pass_buy_view.IBattlePassController - **DECLARES_METHOD** -> gui.impl.lobby.battle_pass.battle_pass_buy_view.IBattlePassController.isRegularProgressionCompleted (Runtime class dictionary)
- gui.impl.lobby.battle_pass.battle_pass_buy_view.IBattlePassController - **DECLARES_METHOD** -> gui.impl.lobby.battle_pass.battle_pass_buy_view.IBattlePassController.getNotChosenRewardCount (Runtime class dictionary)
- gui.impl.lobby.battle_pass.battle_pass_buy_view.IBattlePassController - **DECLARES_METHOD** -> gui.impl.lobby.battle_pass.battle_pass_buy_view.IBattlePassController.hasAnyOfferGiftToken (Runtime class dictionary)
- gui.impl.lobby.battle_pass.battle_pass_buy_view.IBattlePassController - **DECLARES_METHOD** -> gui.impl.lobby.battle_pass.battle_pass_buy_view.IBattlePassController.isExtraChapter (Runtime class dictionary)
- gui.impl.lobby.battle_pass.battle_pass_buy_view.IBattlePassController - **DECLARES_METHOD** -> gui.impl.lobby.battle_pass.battle_pass_buy_view.IBattlePassController.getPaidFinalRewardTypes (Runtime class dictionary)
- gui.impl.lobby.battle_pass.battle_pass_buy_view.IBattlePassController - **DECLARES_METHOD** -> gui.impl.lobby.battle_pass.battle_pass_buy_view.IBattlePassController.isActive (Runtime class dictionary)
- gui.impl.lobby.battle_pass.battle_pass_buy_view.IBattlePassController - **DECLARES_METHOD** -> gui.impl.lobby.battle_pass.battle_pass_buy_view.IBattlePassController.getChapterStyleProgress (Runtime class dictionary)
- gui.impl.lobby.battle_pass.battle_pass_buy_view.IBattlePassController - **DECLARES_METHOD** -> gui.impl.lobby.battle_pass.battle_pass_buy_view.IBattlePassController.isBought (Runtime class dictionary)
- gui.impl.lobby.battle_pass.battle_pass_buy_view.IBattlePassController - **DECLARES_METHOD** -> gui.impl.lobby.battle_pass.battle_pass_buy_view.IBattlePassController.getPerBattlePoints (Runtime class dictionary)
- gui.impl.lobby.battle_pass.battle_pass_buy_view.IBattlePassController - **DECLARES_METHOD** -> gui.impl.lobby.battle_pass.battle_pass_buy_view.IBattlePassController.isChapterActive (Runtime class dictionary)
- gui.impl.lobby.battle_pass.battle_pass_buy_view.IBattlePassController - **DECLARES_METHOD** -> gui.impl.lobby.battle_pass.battle_pass_buy_view.IBattlePassController.getTankmenScreenID (Runtime class dictionary)
- gui.impl.lobby.battle_pass.battle_pass_buy_view.IBattlePassController - **DECLARES_METHOD** -> gui.impl.lobby.battle_pass.battle_pass_buy_view.IBattlePassController.getLevelInChapter (Runtime class dictionary)
- gui.impl.lobby.battle_pass.battle_pass_buy_view.IBattlePassController - **DECLARES_METHOD** -> gui.impl.lobby.battle_pass.battle_pass_buy_view.IBattlePassController.getSpecialTankmen (Runtime class dictionary)
- gui.impl.lobby.battle_pass.battle_pass_buy_view.IBattlePassController - **DECLARES_METHOD** -> gui.impl.lobby.battle_pass.battle_pass_buy_view.IBattlePassController.getChapterToTankmenScreen (Runtime class dictionary)
- gui.impl.lobby.battle_pass.battle_pass_buy_view.IBattlePassController - **DECLARES_METHOD** -> gui.impl.lobby.battle_pass.battle_pass_buy_view.IBattlePassController.isVisible (Runtime class dictionary)
- gui.impl.lobby.battle_pass.battle_pass_buy_view.IBattlePassController - **DECLARES_METHOD** -> gui.impl.lobby.battle_pass.battle_pass_buy_view.IBattlePassController.getAwardsInterval (Runtime class dictionary)
- gui.impl.lobby.battle_pass.battle_pass_buy_view.IBattlePassController - **DECLARES_METHOD** -> gui.impl.lobby.battle_pass.battle_pass_buy_view.IBattlePassController.getRewardTypes (Runtime class dictionary)
- gui.impl.lobby.battle_pass.battle_pass_buy_view.BuyChapterModel - **INHERITS** -> frameworks.wulf.view.view_model.ViewModel (Runtime class __bases__)
- gui.impl.lobby.battle_pass.battle_pass_buy_view.BuyChapterModel - **DECLARES_METHOD** -> gui.impl.lobby.battle_pass.battle_pass_buy_view.BuyChapterModel.setIsExtra (Runtime class dictionary)
- gui.impl.lobby.battle_pass.battle_pass_buy_view.BuyChapterModel - **DECLARES_METHOD** -> gui.impl.lobby.battle_pass.battle_pass_buy_view.BuyChapterModel._initialize (Runtime class dictionary)
- gui.impl.lobby.battle_pass.battle_pass_buy_view.BuyChapterModel - **DECLARES_METHOD** -> gui.impl.lobby.battle_pass.battle_pass_buy_view.BuyChapterModel.getIsExtra (Runtime class dictionary)
- gui.impl.lobby.battle_pass.battle_pass_buy_view.BuyChapterModel - **DECLARES_METHOD** -> gui.impl.lobby.battle_pass.battle_pass_buy_view.BuyChapterModel.getHasStarterPack (Runtime class dictionary)
- gui.impl.lobby.battle_pass.battle_pass_buy_view.BuyChapterModel - **DECLARES_METHOD** -> gui.impl.lobby.battle_pass.battle_pass_buy_view.BuyChapterModel.getChapterID (Runtime class dictionary)
- gui.impl.lobby.battle_pass.battle_pass_buy_view.BuyChapterModel - **DECLARES_METHOD** -> gui.impl.lobby.battle_pass.battle_pass_buy_view.BuyChapterModel.setHasStarterPack (Runtime class dictionary)
- gui.impl.lobby.battle_pass.battle_pass_buy_view.BuyChapterModel - **DECLARES_METHOD** -> gui.impl.lobby.battle_pass.battle_pass_buy_view.BuyChapterModel.setChapterID (Runtime class dictionary)
- gui.impl.lobby.battle_pass.battle_pass_buy_view - **EXPOSES_RUNTIME_INSTANCE** -> BWLogging.BWLogger (Instance found in module global namespace)
- gui.impl.lobby.battle_pass.battle_pass_buy_view.ChapterState - **INHERITS** -> enum.Enum (Runtime class __bases__)
- gui.impl.lobby.battle_pass.battle_pass_buy_view.ChapterState - **DECLARES_METHOD** -> gui.impl.lobby.battle_pass.battle_pass_buy_view.ChapterState._member_type_ (Runtime class dictionary)
- gui.impl.lobby.battle_pass.battle_pass_buy_view.ViewComponent - **INHERITS** -> gui.impl.pub.view_impl.ViewImpl (Runtime class __bases__)
- gui.impl.lobby.battle_pass.battle_pass_buy_view.ViewComponent - **DECLARES_METHOD** -> gui.impl.lobby.battle_pass.battle_pass_buy_view.ViewComponent.setEnabled (Runtime class dictionary)
- gui.impl.lobby.battle_pass.battle_pass_buy_view.ViewComponent - **DECLARES_METHOD** -> gui.impl.lobby.battle_pass.battle_pass_buy_view.ViewComponent._ViewComponent__constructChildFromFactory (Runtime class dictionary)
- gui.impl.lobby.battle_pass.battle_pass_buy_view.ViewComponent - **DECLARES_METHOD** -> gui.impl.lobby.battle_pass.battle_pass_buy_view.ViewComponent._finalize (Runtime class dictionary)
- gui.impl.lobby.battle_pass.battle_pass_buy_view.ViewComponent - **DECLARES_METHOD** -> gui.impl.lobby.battle_pass.battle_pass_buy_view.ViewComponent._initChildren (Runtime class dictionary)
- gui.impl.lobby.battle_pass.battle_pass_buy_view.ViewComponent - **DECLARES_METHOD** -> gui.impl.lobby.battle_pass.battle_pass_buy_view.ViewComponent._prepareChild (Runtime class dictionary)
- gui.impl.lobby.battle_pass.battle_pass_buy_view.ViewComponent - **DECLARES_PROPERTY** -> gui.impl.lobby.battle_pass.battle_pass_buy_view.ViewComponent.dependencies (Runtime property descriptor)
- gui.impl.lobby.battle_pass.battle_pass_buy_view.ViewComponent - **DECLARES_METHOD** -> gui.impl.lobby.battle_pass.battle_pass_buy_view.ViewComponent.getChildByPosId (Runtime class dictionary)
- gui.impl.lobby.battle_pass.battle_pass_buy_view.ViewComponent - **DECLARES_METHOD** -> gui.impl.lobby.battle_pass.battle_pass_buy_view.ViewComponent._setChild (Runtime class dictionary)
- gui.impl.lobby.battle_pass.battle_pass_buy_view.ViewComponent - **DECLARES_METHOD** -> gui.impl.lobby.battle_pass.battle_pass_buy_view.ViewComponent._registerChild (Runtime class dictionary)
- gui.impl.lobby.battle_pass.battle_pass_buy_view.ViewComponent - **DECLARES_METHOD** -> gui.impl.lobby.battle_pass.battle_pass_buy_view.ViewComponent._constructChild (Runtime class dictionary)
- gui.impl.lobby.battle_pass.battle_pass_buy_view.ViewComponent - **DECLARES_METHOD** -> gui.impl.lobby.battle_pass.battle_pass_buy_view.ViewComponent.prepare (Runtime class dictionary)
- gui.impl.lobby.battle_pass.battle_pass_buy_view.ViewComponent - **DECLARES_METHOD** -> gui.impl.lobby.battle_pass.battle_pass_buy_view.ViewComponent._onLoading (Runtime class dictionary)
- gui.impl.lobby.battle_pass.battle_pass_buy_view.ViewComponent - **DECLARES_METHOD** -> gui.impl.lobby.battle_pass.battle_pass_buy_view.ViewComponent._prepareChildren (Runtime class dictionary)
- gui.impl.lobby.battle_pass.battle_pass_buy_view.ViewComponent - **DECLARES_METHOD** -> gui.impl.lobby.battle_pass.battle_pass_buy_view.ViewComponent._removeChildren (Runtime class dictionary)
- gui.impl.lobby.battle_pass.battle_pass_buy_view.ViewComponent - **DECLARES_METHOD** -> gui.impl.lobby.battle_pass.battle_pass_buy_view.ViewComponent._getChildComponents (Runtime class dictionary)
- gui.impl.lobby.battle_pass.battle_pass_buy_view.ViewComponent - **DECLARES_METHOD** -> gui.impl.lobby.battle_pass.battle_pass_buy_view.ViewComponent._unregisterChild (Runtime class dictionary)
- gui.impl.lobby.battle_pass.battle_pass_buy_view.ViewComponent - **DECLARES_METHOD** -> gui.impl.lobby.battle_pass.battle_pass_buy_view.ViewComponent._getRoot (Runtime class dictionary)
- gui.impl.lobby.battle_pass.battle_pass_buy_view.ViewComponent - **DECLARES_PROPERTY** -> gui.impl.lobby.battle_pass.battle_pass_buy_view.ViewComponent.dependents (Runtime property descriptor)
- gui.impl.lobby.battle_pass.battle_pass_buy_view.ViewComponent - **DECLARES_METHOD** -> gui.impl.lobby.battle_pass.battle_pass_buy_view.ViewComponent._getChild (Runtime class dictionary)
- gui.impl.lobby.battle_pass.battle_pass_buy_view.ViewComponent - **DECLARES_METHOD** -> gui.impl.lobby.battle_pass.battle_pass_buy_view.ViewComponent.isEnabled (Runtime class dictionary)
- gui.impl.lobby.battle_pass.battle_pass_buy_view.ViewComponent - **DECLARES_METHOD** -> gui.impl.lobby.battle_pass.battle_pass_buy_view.ViewComponent._ViewComponent__onChildEnabledChanged (Runtime class dictionary)
- gui.impl.lobby.battle_pass.battle_pass_buy_view.BattlePassBuyViewModel - **INHERITS** -> frameworks.wulf.view.view_model.ViewModel (Runtime class __bases__)
- gui.impl.lobby.battle_pass.battle_pass_buy_view.BattlePassBuyViewModel - **DECLARES_METHOD** -> gui.impl.lobby.battle_pass.battle_pass_buy_view.BattlePassBuyViewModel.getState (Runtime class dictionary)
- gui.impl.lobby.battle_pass.battle_pass_buy_view.BattlePassBuyViewModel - **DECLARES_METHOD** -> gui.impl.lobby.battle_pass.battle_pass_buy_view.BattlePassBuyViewModel.getChaptersType (Runtime class dictionary)
- gui.impl.lobby.battle_pass.battle_pass_buy_view.BattlePassBuyViewModel - **DECLARES_METHOD** -> gui.impl.lobby.battle_pass.battle_pass_buy_view.BattlePassBuyViewModel.setIsShopOfferAvailable (Runtime class dictionary)
- gui.impl.lobby.battle_pass.battle_pass_buy_view.BattlePassBuyViewModel - **DECLARES_METHOD** -> gui.impl.lobby.battle_pass.battle_pass_buy_view.BattlePassBuyViewModel.getShopOfferDiscount (Runtime class dictionary)
- gui.impl.lobby.battle_pass.battle_pass_buy_view.BattlePassBuyViewModel - **DECLARES_METHOD** -> gui.impl.lobby.battle_pass.battle_pass_buy_view.BattlePassBuyViewModel.getIsShopOfferAvailable (Runtime class dictionary)
- gui.impl.lobby.battle_pass.battle_pass_buy_view.BattlePassBuyViewModel - **DECLARES_METHOD** -> gui.impl.lobby.battle_pass.battle_pass_buy_view.BattlePassBuyViewModel.getIsLogoBg (Runtime class dictionary)
- gui.impl.lobby.battle_pass.battle_pass_buy_view.BattlePassBuyViewModel - **DECLARES_METHOD** -> gui.impl.lobby.battle_pass.battle_pass_buy_view.BattlePassBuyViewModel.setIsLogoBg (Runtime class dictionary)
- gui.impl.lobby.battle_pass.battle_pass_buy_view.BattlePassBuyViewModel - **DECLARES_METHOD** -> gui.impl.lobby.battle_pass.battle_pass_buy_view.BattlePassBuyViewModel.getPackageType (Runtime class dictionary)
- gui.impl.lobby.battle_pass.battle_pass_buy_view.BattlePassBuyViewModel - **DECLARES_METHOD** -> gui.impl.lobby.battle_pass.battle_pass_buy_view.BattlePassBuyViewModel.setState (Runtime class dictionary)
- gui.impl.lobby.battle_pass.battle_pass_buy_view.BattlePassBuyViewModel - **DECLARES_METHOD** -> gui.impl.lobby.battle_pass.battle_pass_buy_view.BattlePassBuyViewModel.getChapters (Runtime class dictionary)
- gui.impl.lobby.battle_pass.battle_pass_buy_view.BattlePassBuyViewModel - **DECLARES_METHOD** -> gui.impl.lobby.battle_pass.battle_pass_buy_view.BattlePassBuyViewModel.setIsWalletAvailable (Runtime class dictionary)
- gui.impl.lobby.battle_pass.battle_pass_buy_view.BattlePassBuyViewModel - **DECLARES_PROPERTY** -> gui.impl.lobby.battle_pass.battle_pass_buy_view.BattlePassBuyViewModel.package (Runtime property descriptor)
- gui.impl.lobby.battle_pass.battle_pass_buy_view.BattlePassBuyViewModel - **DECLARES_METHOD** -> gui.impl.lobby.battle_pass.battle_pass_buy_view.BattlePassBuyViewModel._initialize (Runtime class dictionary)
- gui.impl.lobby.battle_pass.battle_pass_buy_view.BattlePassBuyViewModel - **DECLARES_METHOD** -> gui.impl.lobby.battle_pass.battle_pass_buy_view.BattlePassBuyViewModel.setShopOfferDiscount (Runtime class dictionary)
- gui.impl.lobby.battle_pass.battle_pass_buy_view.BattlePassBuyViewModel - **DECLARES_METHOD** -> gui.impl.lobby.battle_pass.battle_pass_buy_view.BattlePassBuyViewModel.setChapters (Runtime class dictionary)
- gui.impl.lobby.battle_pass.battle_pass_buy_view.BattlePassBuyViewModel - **DECLARES_METHOD** -> gui.impl.lobby.battle_pass.battle_pass_buy_view.BattlePassBuyViewModel.getIsWalletAvailable (Runtime class dictionary)
- gui.impl.lobby.battle_pass.battle_pass_buy_view.BattlePassBuyViewModel - **DECLARES_PROPERTY** -> gui.impl.lobby.battle_pass.battle_pass_buy_view.BattlePassBuyViewModel.rewards (Runtime property descriptor)
- gui.impl.lobby.battle_pass.battle_pass_buy_view.BattlePassBuyViewModel - **DECLARES_METHOD** -> gui.impl.lobby.battle_pass.battle_pass_buy_view.BattlePassBuyViewModel.getRewardsType (Runtime class dictionary)
- gui.impl.lobby.battle_pass.battle_pass_buy_view - **IMPORTS** -> logging (Runtime module namespace reference)
- gui.impl.lobby.battle_pass.battle_pass_buy_view.BattlePassBuyer - **INHERITS** -> __builtin__.object (Runtime class __bases__)
- gui.impl.lobby.battle_pass.battle_pass_buy_view.BattlePassBuyer - **DECLARES_METHOD** -> gui.impl.lobby.battle_pass.battle_pass_buy_view.BattlePassBuyer.buyBPWithLevels (Runtime class dictionary)
- gui.impl.lobby.battle_pass.battle_pass_buy_view.BattlePassBuyer - **DECLARES_METHOD** -> gui.impl.lobby.battle_pass.battle_pass_buy_view.BattlePassBuyer._BattlePassBuyer__buyBattlePassWithLevels (Runtime class dictionary)
- gui.impl.lobby.battle_pass.battle_pass_buy_view.BattlePassBuyer - **DECLARES_METHOD** -> gui.impl.lobby.battle_pass.battle_pass_buy_view.BattlePassBuyer._BattlePassBuyer__buyBattlePass (Runtime class dictionary)
- gui.impl.lobby.battle_pass.battle_pass_buy_view.BattlePassBuyer - **DECLARES_METHOD** -> gui.impl.lobby.battle_pass.battle_pass_buy_view.BattlePassBuyer._BattlePassBuyer__buyBattlePassLevels (Runtime class dictionary)
- gui.impl.lobby.battle_pass.battle_pass_buy_view.BattlePassBuyer - **DECLARES_METHOD** -> gui.impl.lobby.battle_pass.battle_pass_buy_view.BattlePassBuyer.buyBP (Runtime class dictionary)
- gui.impl.lobby.battle_pass.battle_pass_buy_view.BattlePassBuyer - **DECLARES_METHOD** -> gui.impl.lobby.battle_pass.battle_pass_buy_view.BattlePassBuyer.buyLevels (Runtime class dictionary)
- gui.impl.lobby.battle_pass.battle_pass_buy_view.BattlePassEvent - **INHERITS** -> gui.shared.events.HasCtxEvent (Runtime class __bases__)
- gui.impl.lobby.battle_pass.battle_pass_buy_view - **IMPORTS** -> helpers.dependency (Runtime module namespace reference)
- gui.impl.lobby.battle_pass.battle_pass_buy_view.IWalletController - **INHERITS** -> skeletons.gui.game_control.IGameController (Runtime class __bases__)
- gui.impl.lobby.battle_pass.battle_pass_buy_view.IWalletController - **DECLARES_PROPERTY** -> gui.impl.lobby.battle_pass.battle_pass_buy_view.IWalletController.status (Runtime property descriptor)
- gui.impl.lobby.battle_pass.battle_pass_buy_view.IWalletController - **DECLARES_PROPERTY** -> gui.impl.lobby.battle_pass.battle_pass_buy_view.IWalletController.componentsStatuses (Runtime property descriptor)
- gui.impl.lobby.battle_pass.battle_pass_buy_view.IWalletController - **DECLARES_PROPERTY** -> gui.impl.lobby.battle_pass.battle_pass_buy_view.IWalletController.isAvailable (Runtime property descriptor)
- gui.impl.lobby.battle_pass.battle_pass_buy_view.IWalletController - **DECLARES_PROPERTY** -> gui.impl.lobby.battle_pass.battle_pass_buy_view.IWalletController.isNotAvailable (Runtime property descriptor)
- gui.impl.lobby.battle_pass.battle_pass_buy_view.IWalletController - **DECLARES_PROPERTY** -> gui.impl.lobby.battle_pass.battle_pass_buy_view.IWalletController.isSyncing (Runtime property descriptor)
- gui.impl.lobby.battle_pass.battle_pass_buy_view.EVENT_BUS_SCOPE - **INHERITS** -> __builtin__.object (Runtime class __bases__)
- gui.impl.lobby.battle_pass.battle_pass_buy_view.BuyPassPresenter - **INHERITS** -> gui.impl.pub.view_component.ViewComponent (Runtime class __bases__)
- gui.impl.lobby.battle_pass.battle_pass_buy_view.BuyPassPresenter - **DECLARES_METHOD** -> gui.impl.lobby.battle_pass.battle_pass_buy_view.BuyPassPresenter._getListeners (Runtime class dictionary)
- gui.impl.lobby.battle_pass.battle_pass_buy_view.BuyPassPresenter - **DECLARES_METHOD** -> gui.impl.lobby.battle_pass.battle_pass_buy_view.BuyPassPresenter.activate (Runtime class dictionary)
- gui.impl.lobby.battle_pass.battle_pass_buy_view.BuyPassPresenter - **DECLARES_METHOD** -> gui.impl.lobby.battle_pass.battle_pass_buy_view.BuyPassPresenter._BuyPassPresenter__setPrevBuyState (Runtime class dictionary)
- gui.impl.lobby.battle_pass.battle_pass_buy_view.BuyPassPresenter - **DECLARES_METHOD** -> gui.impl.lobby.battle_pass.battle_pass_buy_view.BuyPassPresenter._BuyPassPresenter__showBuy (Runtime class dictionary)
- gui.impl.lobby.battle_pass.battle_pass_buy_view.BuyPassPresenter - **DECLARES_PROPERTY** -> gui.impl.lobby.battle_pass.battle_pass_buy_view.BuyPassPresenter.viewModel (Runtime property descriptor)
- gui.impl.lobby.battle_pass.battle_pass_buy_view.BuyPassPresenter - **DECLARES_METHOD** -> gui.impl.lobby.battle_pass.battle_pass_buy_view.BuyPassPresenter.updateInitialData (Runtime class dictionary)
- gui.impl.lobby.battle_pass.battle_pass_buy_view.BuyPassPresenter - **DECLARES_METHOD** -> gui.impl.lobby.battle_pass.battle_pass_buy_view.BuyPassPresenter._BuyPassPresenter__onBuyBPCallback (Runtime class dictionary)
- gui.impl.lobby.battle_pass.battle_pass_buy_view.BuyPassPresenter - **DECLARES_METHOD** -> gui.impl.lobby.battle_pass.battle_pass_buy_view.BuyPassPresenter._BuyPassPresenter__clearTooltips (Runtime class dictionary)
- gui.impl.lobby.battle_pass.battle_pass_buy_view.BuyPassPresenter - **DECLARES_METHOD** -> gui.impl.lobby.battle_pass.battle_pass_buy_view.BuyPassPresenter._BuyPassPresenter__update (Runtime class dictionary)
- gui.impl.lobby.battle_pass.battle_pass_buy_view.BuyPassPresenter - **DECLARES_METHOD** -> gui.impl.lobby.battle_pass.battle_pass_buy_view.BuyPassPresenter._BuyPassPresenter__setSelectedPackage (Runtime class dictionary)
- gui.impl.lobby.battle_pass.battle_pass_buy_view.BuyPassPresenter - **DECLARES_METHOD** -> gui.impl.lobby.battle_pass.battle_pass_buy_view.BuyPassPresenter.onExtraChapterExpired (Runtime class dictionary)
- gui.impl.lobby.battle_pass.battle_pass_buy_view.BuyPassPresenter - **DECLARES_METHOD** -> gui.impl.lobby.battle_pass.battle_pass_buy_view.BuyPassPresenter.deactivate (Runtime class dictionary)
- gui.impl.lobby.battle_pass.battle_pass_buy_view.BuyPassPresenter - **DECLARES_METHOD** -> gui.impl.lobby.battle_pass.battle_pass_buy_view.BuyPassPresenter._BuyPassPresenter__setGeneralFields (Runtime class dictionary)
- gui.impl.lobby.battle_pass.battle_pass_buy_view.BuyPassPresenter - **DECLARES_METHOD** -> gui.impl.lobby.battle_pass.battle_pass_buy_view.BuyPassPresenter._BuyPassPresenter__onWalletChanged (Runtime class dictionary)
- gui.impl.lobby.battle_pass.battle_pass_buy_view.BuyPassPresenter - **DECLARES_METHOD** -> gui.impl.lobby.battle_pass.battle_pass_buy_view.BuyPassPresenter._BuyPassPresenter__updateState (Runtime class dictionary)
- gui.impl.lobby.battle_pass.battle_pass_buy_view.BuyPassPresenter - **DECLARES_METHOD** -> gui.impl.lobby.battle_pass.battle_pass_buy_view.BuyPassPresenter._BuyPassPresenter__onBuyBattlePassClick (Runtime class dictionary)
- gui.impl.lobby.battle_pass.battle_pass_buy_view.BuyPassPresenter - **DECLARES_METHOD** -> gui.impl.lobby.battle_pass.battle_pass_buy_view.BuyPassPresenter._BuyPassPresenter__onBuying (Runtime class dictionary)
- gui.impl.lobby.battle_pass.battle_pass_buy_view.BuyPassPresenter - **DECLARES_METHOD** -> gui.impl.lobby.battle_pass.battle_pass_buy_view.BuyPassPresenter.getTooltipData (Runtime class dictionary)
- gui.impl.lobby.battle_pass.battle_pass_buy_view.BuyPassPresenter - **DECLARES_METHOD** -> gui.impl.lobby.battle_pass.battle_pass_buy_view.BuyPassPresenter._finalize (Runtime class dictionary)
- gui.impl.lobby.battle_pass.battle_pass_buy_view.BuyPassPresenter - **DECLARES_METHOD** -> gui.impl.lobby.battle_pass.battle_pass_buy_view.BuyPassPresenter._BuyPassPresenter__onBattlePassSettingsChanged (Runtime class dictionary)
- gui.impl.lobby.battle_pass.battle_pass_buy_view.BuyPassPresenter - **DECLARES_METHOD** -> gui.impl.lobby.battle_pass.battle_pass_buy_view.BuyPassPresenter._BuyPassPresenter__showRewards (Runtime class dictionary)
- gui.impl.lobby.battle_pass.battle_pass_buy_view.BuyPassPresenter - **DECLARES_METHOD** -> gui.impl.lobby.battle_pass.battle_pass_buy_view.BuyPassPresenter._getEvents (Runtime class dictionary)
- gui.impl.lobby.battle_pass.battle_pass_buy_view.BuyPassPresenter - **DECLARES_METHOD** -> gui.impl.lobby.battle_pass.battle_pass_buy_view.BuyPassPresenter._BuyPassPresenter__onShopOfferClick (Runtime class dictionary)
- gui.impl.lobby.battle_pass.battle_pass_buy_view.BuyPassPresenter - **DECLARES_METHOD** -> gui.impl.lobby.battle_pass.battle_pass_buy_view.BuyPassPresenter._BuyPassPresenter__onLevelUp (Runtime class dictionary)
- gui.impl.lobby.battle_pass.battle_pass_buy_view.BuyPassPresenter - **DECLARES_METHOD** -> gui.impl.lobby.battle_pass.battle_pass_buy_view.BuyPassPresenter._BuyPassPresenter__isShopOfferAvailable (Runtime class dictionary)
- gui.impl.lobby.battle_pass.battle_pass_buy_view.BuyPassPresenter - **DECLARES_METHOD** -> gui.impl.lobby.battle_pass.battle_pass_buy_view.BuyPassPresenter._onLoading (Runtime class dictionary)
- gui.impl.lobby.battle_pass.battle_pass_buy_view.BuyPassPresenter - **DECLARES_METHOD** -> gui.impl.lobby.battle_pass.battle_pass_buy_view.BuyPassPresenter._BuyPassPresenter__setMainChapters (Runtime class dictionary)
- gui.impl.lobby.battle_pass.battle_pass_buy_view.BuyPassPresenter - **DECLARES_METHOD** -> gui.impl.lobby.battle_pass.battle_pass_buy_view.BuyPassPresenter._BuyPassPresenter__onFinishPurchase (Runtime class dictionary)
- gui.impl.lobby.battle_pass.battle_pass_buy_view.BuyPassPresenter - **DECLARES_METHOD** -> gui.impl.lobby.battle_pass.battle_pass_buy_view.BuyPassPresenter._BuyPassPresenter__updateDetailRewards (Runtime class dictionary)
- gui.impl.lobby.battle_pass.battle_pass_buy_view.BuyPassPresenter - **DECLARES_METHOD** -> gui.impl.lobby.battle_pass.battle_pass_buy_view.BuyPassPresenter._BuyPassPresenter__changeWithLevels (Runtime class dictionary)