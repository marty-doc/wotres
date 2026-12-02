# gui.impl.lobby.battle_pass.main_view

- **Source:** REPL
- **Source Status:** CONFIRMED
- **Topic:** User Interface
- **Identifier:** REPL://module/gui.impl.lobby.battle_pass.main_view
- **Objects:** 350
- **Updated:** 2026-12-02 11:10:41

## Objects

### gui.impl.lobby.battle_pass.main_view

- Type: module
- Evidence Levels: CONFIRMED

**Representation:**

scripts/client/gui/impl/lobby/battle_pass/main_view.pyc

**Attributes and Metadata (JSON):**

{
  "attribute_count": 51, 
  "attribute_names": [
    "BATTLE_PASS_TASKS_SOUND_SPACE", 
    "BaseStateObserver", 
    "BattlePassWindow", 
    "BuyLevelsPresenter", 
    "BuyPassPresenter", 
    "ChapterChoicePresenter", 
    "Event", 
    "HolidayFinalPresenter", 
    "IBattlePassController", 
    "IRoutableView", 
    "MainView", 
    "MainViewModel", 
    "PostProgressionPresenter", 
    "ProgressionPresenter", 
    "R", 
    "StateEvent", 
    "SubstateRouter", 
    "TYPE_CHECKING", 
    "TankmenVoiceoverPresenter", 
    "ViewComponent", 
    "WindowFlags", 
    "WindowImpl", 
    "_BP", 
    "_BattlePassStatesObserver", 
    "_NO_CHAPTER_PRESENTERS", 
    "_PARENTS", 
    "_PRESENTERS", 
    "_UNTRACKED", 
    "_logger", 
    "absolute_import", 
    "createBackportTooltipDecorator", 
    "createTooltipContentDecorator", 
    "dependency", 
    "getBattlePassEnterSound", 
    "getBattlePassExitSound", 
    "getBattlePassExtraEnterSound", 
    "getBattlePassExtraExitSound", 
    "getChapterForTankmenScreen", 
    "getLobbyStateMachine", 
    "logging", 
    "safeCall", 
    "showHangar", 
    "switchBattlePassSoundFilter", 
    "switchOverlaySoundFilter", 
    "visitor"
  ]
}

**Additional Topics:** Battle Logic, Equipment and Consumables

### gui.impl.lobby.battle_pass.main_view.BATTLE_PASS_TASKS_SOUND_SPACE

- Type: runtime_instance
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "attribute_count": 10, 
  "attribute_names": [
    {
      "name": "name", 
      "type": "__builtin__.str"
    }, 
    {
      "name": "entranceStates", 
      "type": "__builtin__.dict"
    }, 
    {
      "name": "exitStates", 
      "type": "__builtin__.dict"
    }, 
    {
      "name": "persistentSounds", 
      "type": "__builtin__.tuple"
    }, 
    {
      "name": "stoppableSounds", 
      "type": "__builtin__.tuple"
    }, 
    {
      "name": "priorities", 
      "type": "__builtin__.tuple"
    }, 
    {
      "name": "autoStart", 
      "type": "__builtin__.bool"
    }, 
    {
      "name": "enterEvent", 
      "type": "__builtin__.str"
    }, 
    {
      "name": "exitEvent", 
      "type": "__builtin__.str"
    }, 
    {
      "name": "parentSpace", 
      "type": "__builtin__.NoneType"
    }
  ], 
  "class": "sound_gui_manager.CommonSoundSpaceSettings"
}

**Additional Topics:** Sound and Audio, Battle Logic, Equipment and Consumables

### gui.impl.lobby.battle_pass.main_view.BattlePassWindow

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

### gui.impl.lobby.battle_pass.main_view.BuyPassPresenter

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

### gui.impl.lobby.battle_pass.main_view.BuyPassPresenter._BuyPassPresenter__changeWithLevels

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, *args, **kwargs)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.battle_pass.main_view.BuyPassPresenter"
}

**Additional Topics:** Battle Logic, Equipment and Consumables

### gui.impl.lobby.battle_pass.main_view.BuyPassPresenter._BuyPassPresenter__clearTooltips

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.battle_pass.main_view.BuyPassPresenter"
}

**Additional Topics:** Battle Logic, Equipment and Consumables

### gui.impl.lobby.battle_pass.main_view.BuyPassPresenter._BuyPassPresenter__isShopOfferAvailable

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.battle_pass.main_view.BuyPassPresenter"
}

**Additional Topics:** Store and Purchases, Battle Logic, Equipment and Consumables

### gui.impl.lobby.battle_pass.main_view.BuyPassPresenter._BuyPassPresenter__onBattlePassSettingsChanged

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, *_)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.battle_pass.main_view.BuyPassPresenter"
}

**Additional Topics:** Battle Logic, Equipment and Consumables, Resources and Configuration, XML and Game Configuration

### gui.impl.lobby.battle_pass.main_view.BuyPassPresenter._BuyPassPresenter__onBuyBPCallback

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, result)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.battle_pass.main_view.BuyPassPresenter"
}

**Additional Topics:** Battle Logic, Client-Server Communication, Equipment and Consumables, Events and Handlers

### gui.impl.lobby.battle_pass.main_view.BuyPassPresenter._BuyPassPresenter__onBuyBattlePassClick

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, *_)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.battle_pass.main_view.BuyPassPresenter"
}

**Additional Topics:** Battle Logic, Equipment and Consumables

### gui.impl.lobby.battle_pass.main_view.BuyPassPresenter._BuyPassPresenter__onBuying

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, _)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.battle_pass.main_view.BuyPassPresenter"
}

**Additional Topics:** Battle Logic, Equipment and Consumables

### gui.impl.lobby.battle_pass.main_view.BuyPassPresenter._BuyPassPresenter__onFinishPurchase

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, _)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.battle_pass.main_view.BuyPassPresenter"
}

**Additional Topics:** Battle Logic, Equipment and Consumables, Store and Purchases

### gui.impl.lobby.battle_pass.main_view.BuyPassPresenter._BuyPassPresenter__onLevelUp

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.battle_pass.main_view.BuyPassPresenter"
}

**Additional Topics:** Battle Logic, Equipment and Consumables

### gui.impl.lobby.battle_pass.main_view.BuyPassPresenter._BuyPassPresenter__onShopOfferClick

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.battle_pass.main_view.BuyPassPresenter"
}

**Additional Topics:** Store and Purchases, Battle Logic, Equipment and Consumables

### gui.impl.lobby.battle_pass.main_view.BuyPassPresenter._BuyPassPresenter__onWalletChanged

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, _)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.battle_pass.main_view.BuyPassPresenter"
}

**Additional Topics:** Battle Logic, Equipment and Consumables

### gui.impl.lobby.battle_pass.main_view.BuyPassPresenter._BuyPassPresenter__setGeneralFields

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, *args, **kwargs)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.battle_pass.main_view.BuyPassPresenter"
}

**Additional Topics:** Battle Logic, Equipment and Consumables

### gui.impl.lobby.battle_pass.main_view.BuyPassPresenter._BuyPassPresenter__setMainChapters

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, *args, **kwargs)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.battle_pass.main_view.BuyPassPresenter"
}

**Additional Topics:** Battle Logic, Equipment and Consumables

### gui.impl.lobby.battle_pass.main_view.BuyPassPresenter._BuyPassPresenter__setPrevBuyState

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, *args, **kwargs)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.battle_pass.main_view.BuyPassPresenter"
}

**Additional Topics:** Battle Logic, Equipment and Consumables

### gui.impl.lobby.battle_pass.main_view.BuyPassPresenter._BuyPassPresenter__setSelectedPackage

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, *args, **kwargs)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.battle_pass.main_view.BuyPassPresenter"
}

**Additional Topics:** Battle Logic, Equipment and Consumables, File System and Packages, Resources and Configuration

### gui.impl.lobby.battle_pass.main_view.BuyPassPresenter._BuyPassPresenter__showBuy

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.battle_pass.main_view.BuyPassPresenter"
}

**Additional Topics:** Battle Logic, Equipment and Consumables

### gui.impl.lobby.battle_pass.main_view.BuyPassPresenter._BuyPassPresenter__showRewards

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.battle_pass.main_view.BuyPassPresenter"
}

**Additional Topics:** Battle Logic, Equipment and Consumables, Progression and Economy

### gui.impl.lobby.battle_pass.main_view.BuyPassPresenter._BuyPassPresenter__update

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.battle_pass.main_view.BuyPassPresenter"
}

**Additional Topics:** Battle Logic, Equipment and Consumables

### gui.impl.lobby.battle_pass.main_view.BuyPassPresenter._BuyPassPresenter__updateDetailRewards

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, *args, **kwargs)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.battle_pass.main_view.BuyPassPresenter"
}

**Additional Topics:** Battle Logic, Equipment and Consumables, Progression and Economy

### gui.impl.lobby.battle_pass.main_view.BuyPassPresenter._BuyPassPresenter__updateState

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.battle_pass.main_view.BuyPassPresenter"
}

**Additional Topics:** Battle Logic, Equipment and Consumables

### gui.impl.lobby.battle_pass.main_view.BuyPassPresenter._finalize

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.battle_pass.main_view.BuyPassPresenter"
}

**Additional Topics:** Battle Logic, Equipment and Consumables

### gui.impl.lobby.battle_pass.main_view.BuyPassPresenter._getEvents

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.battle_pass.main_view.BuyPassPresenter"
}

**Additional Topics:** Battle Logic, Equipment and Consumables, Events and Handlers

### gui.impl.lobby.battle_pass.main_view.BuyPassPresenter._getListeners

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.battle_pass.main_view.BuyPassPresenter"
}

**Additional Topics:** Battle Logic, Equipment and Consumables, Events and Handlers

### gui.impl.lobby.battle_pass.main_view.BuyPassPresenter._onLoading

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, *args, **kwargs)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.battle_pass.main_view.BuyPassPresenter"
}

**Additional Topics:** Battle Logic, Equipment and Consumables

### gui.impl.lobby.battle_pass.main_view.BuyPassPresenter.activate

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.battle_pass.main_view.BuyPassPresenter"
}

**Additional Topics:** Battle Logic, Equipment and Consumables

### gui.impl.lobby.battle_pass.main_view.BuyPassPresenter.deactivate

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.battle_pass.main_view.BuyPassPresenter"
}

**Additional Topics:** Battle Logic, Equipment and Consumables

### gui.impl.lobby.battle_pass.main_view.BuyPassPresenter.getTooltipData

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, event)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.battle_pass.main_view.BuyPassPresenter"
}

**Additional Topics:** Battle Logic, Equipment and Consumables

### gui.impl.lobby.battle_pass.main_view.BuyPassPresenter.onExtraChapterExpired

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.battle_pass.main_view.BuyPassPresenter"
}

**Additional Topics:** Battle Logic, Equipment and Consumables

### gui.impl.lobby.battle_pass.main_view.BuyPassPresenter.updateInitialData

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, **kwargs)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.battle_pass.main_view.BuyPassPresenter"
}

**Additional Topics:** Battle Logic, Equipment and Consumables

### gui.impl.lobby.battle_pass.main_view.BuyPassPresenter.viewModel

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.impl.lobby.battle_pass.main_view.BuyPassPresenter"
}

**Additional Topics:** Battle Logic, Battle Modes and Scenarios, Equipment and Consumables

### gui.impl.lobby.battle_pass.main_view.ChapterChoicePresenter

- Type: class
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "attribute_count": 42, 
  "attribute_names": [
    "_ChapterChoicePresenter__battlePass", 
    "_ChapterChoicePresenter__checkBPState", 
    "_ChapterChoicePresenter__chooseMainChapter", 
    "_ChapterChoicePresenter__fillChapterFinalReward", 
    "_ChapterChoicePresenter__fillFinalAttachmentsSet", 
    "_ChapterChoicePresenter__fillFinalStyle", 
    "_ChapterChoicePresenter__fillFinalTankmen", 
    "_ChapterChoicePresenter__fillFinalVehicle", 
    "_ChapterChoicePresenter__fillFinalVehicleStyle", 
    "_ChapterChoicePresenter__fillProgression", 
    "_ChapterChoicePresenter__fillVehicle", 
    "_ChapterChoicePresenter__getChapterRewardType", 
    "_ChapterChoicePresenter__getChapterRewardsCount", 
    "_ChapterChoicePresenter__itemsCache", 
    "_ChapterChoicePresenter__onPointsUpdated", 
    "_ChapterChoicePresenter__selectChapter", 
    "_ChapterChoicePresenter__setExpirations", 
    "_ChapterChoicePresenter__showAboutView", 
    "_ChapterChoicePresenter__showPointsInfoView", 
    "_ChapterChoicePresenter__showPreview", 
    "_ChapterChoicePresenter__showTankmen", 
    "_ChapterChoicePresenter__updateBoughtChapters", 
    "_ChapterChoicePresenter__updateChapters", 
    "_ChapterChoicePresenter__updateChaptersProgression", 
    "_ChapterChoicePresenter__updateFreePoints", 
    "_ChapterChoicePresenter__updateSelectedChapter", 
    "_abc_cache", 
    "_abc_negative_cache", 
    "_abc_negative_cache_version", 
    "_abc_registry", 
    "_fillModel", 
    "_getEvents", 
    "_onLoading", 
    "activate", 
    "deactivate", 
    "onExtraChapterExpired", 
    "updateInitialData", 
    "viewModel"
  ], 
  "bases": [
    "gui.impl.pub.view_component.ViewComponent"
  ]
}

**Additional Topics:** Battle Logic, Equipment and Consumables

### gui.impl.lobby.battle_pass.main_view.ChapterChoicePresenter._ChapterChoicePresenter__checkBPState

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, *_)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.battle_pass.main_view.ChapterChoicePresenter"
}

**Additional Topics:** Battle Logic, Equipment and Consumables

### gui.impl.lobby.battle_pass.main_view.ChapterChoicePresenter._ChapterChoicePresenter__chooseMainChapter

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, chapters)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.battle_pass.main_view.ChapterChoicePresenter"
}

**Additional Topics:** Battle Logic, Equipment and Consumables

### gui.impl.lobby.battle_pass.main_view.ChapterChoicePresenter._ChapterChoicePresenter__fillChapterFinalReward

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, chapterID, model)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.battle_pass.main_view.ChapterChoicePresenter"
}

**Additional Topics:** Battle Logic, Equipment and Consumables, Progression and Economy

### gui.impl.lobby.battle_pass.main_view.ChapterChoicePresenter._ChapterChoicePresenter__fillFinalAttachmentsSet

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, chapterID, model)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.battle_pass.main_view.ChapterChoicePresenter"
}

**Additional Topics:** Battle Logic, Equipment and Consumables

### gui.impl.lobby.battle_pass.main_view.ChapterChoicePresenter._ChapterChoicePresenter__fillFinalStyle

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, chapterID, model)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.battle_pass.main_view.ChapterChoicePresenter"
}

**Additional Topics:** Battle Logic, Vehicle Customization, Equipment and Consumables

### gui.impl.lobby.battle_pass.main_view.ChapterChoicePresenter._ChapterChoicePresenter__fillFinalTankmen

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, chapterID, model)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.battle_pass.main_view.ChapterChoicePresenter"
}

**Additional Topics:** Battle Logic, Equipment and Consumables, Vehicles

### gui.impl.lobby.battle_pass.main_view.ChapterChoicePresenter._ChapterChoicePresenter__fillFinalVehicle

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, chapterID, model)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.battle_pass.main_view.ChapterChoicePresenter"
}

**Additional Topics:** Battle Logic, Equipment and Consumables, Vehicles

### gui.impl.lobby.battle_pass.main_view.ChapterChoicePresenter._ChapterChoicePresenter__fillFinalVehicleStyle

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, chapterID, model)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.battle_pass.main_view.ChapterChoicePresenter"
}

**Additional Topics:** Battle Logic, Vehicle Customization, Equipment and Consumables, Vehicles

### gui.impl.lobby.battle_pass.main_view.ChapterChoicePresenter._ChapterChoicePresenter__fillProgression

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, chapterID, model)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.battle_pass.main_view.ChapterChoicePresenter"
}

**Additional Topics:** Battle Logic, Equipment and Consumables, Progression and Economy

### gui.impl.lobby.battle_pass.main_view.ChapterChoicePresenter._ChapterChoicePresenter__fillVehicle

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, vehicle, model)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.battle_pass.main_view.ChapterChoicePresenter"
}

**Additional Topics:** Battle Logic, Equipment and Consumables, Vehicles

### gui.impl.lobby.battle_pass.main_view.ChapterChoicePresenter._ChapterChoicePresenter__getChapterRewardType

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, chapterID)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.battle_pass.main_view.ChapterChoicePresenter"
}

**Additional Topics:** Battle Logic, Equipment and Consumables, Progression and Economy

### gui.impl.lobby.battle_pass.main_view.ChapterChoicePresenter._ChapterChoicePresenter__getChapterRewardsCount

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, chapterID)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.battle_pass.main_view.ChapterChoicePresenter"
}

**Additional Topics:** Battle Logic, Equipment and Consumables, Progression and Economy

### gui.impl.lobby.battle_pass.main_view.ChapterChoicePresenter._ChapterChoicePresenter__onPointsUpdated

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, *_)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.battle_pass.main_view.ChapterChoicePresenter"
}

**Additional Topics:** Battle Logic, Equipment and Consumables

### gui.impl.lobby.battle_pass.main_view.ChapterChoicePresenter._ChapterChoicePresenter__selectChapter

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, chapterID)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.battle_pass.main_view.ChapterChoicePresenter"
}

**Additional Topics:** Battle Logic, Equipment and Consumables

### gui.impl.lobby.battle_pass.main_view.ChapterChoicePresenter._ChapterChoicePresenter__setExpirations

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, chapterID, model)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.battle_pass.main_view.ChapterChoicePresenter"
}

**Additional Topics:** Battle Logic, Equipment and Consumables

### gui.impl.lobby.battle_pass.main_view.ChapterChoicePresenter._ChapterChoicePresenter__showAboutView

- Type: method
- Evidence Levels: CONFIRMED
- Signature: ()

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.battle_pass.main_view.ChapterChoicePresenter"
}

**Additional Topics:** Battle Logic, Equipment and Consumables

### gui.impl.lobby.battle_pass.main_view.ChapterChoicePresenter._ChapterChoicePresenter__showPointsInfoView

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.battle_pass.main_view.ChapterChoicePresenter"
}

**Additional Topics:** Battle Logic, Equipment and Consumables

### gui.impl.lobby.battle_pass.main_view.ChapterChoicePresenter._ChapterChoicePresenter__showPreview

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (*args)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.battle_pass.main_view.ChapterChoicePresenter"
}

**Additional Topics:** Battle Logic, Equipment and Consumables

### gui.impl.lobby.battle_pass.main_view.ChapterChoicePresenter._ChapterChoicePresenter__showTankmen

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, args)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.battle_pass.main_view.ChapterChoicePresenter"
}

**Additional Topics:** Battle Logic, Equipment and Consumables, Vehicles

### gui.impl.lobby.battle_pass.main_view.ChapterChoicePresenter._ChapterChoicePresenter__updateBoughtChapters

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.battle_pass.main_view.ChapterChoicePresenter"
}

**Additional Topics:** Battle Logic, Equipment and Consumables

### gui.impl.lobby.battle_pass.main_view.ChapterChoicePresenter._ChapterChoicePresenter__updateChapters

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, chapters)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.battle_pass.main_view.ChapterChoicePresenter"
}

**Additional Topics:** Battle Logic, Equipment and Consumables

### gui.impl.lobby.battle_pass.main_view.ChapterChoicePresenter._ChapterChoicePresenter__updateChaptersProgression

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, chapters)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.battle_pass.main_view.ChapterChoicePresenter"
}

**Additional Topics:** Battle Logic, Equipment and Consumables, Progression and Economy

### gui.impl.lobby.battle_pass.main_view.ChapterChoicePresenter._ChapterChoicePresenter__updateFreePoints

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, *args, **kwargs)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.battle_pass.main_view.ChapterChoicePresenter"
}

**Additional Topics:** Battle Logic, Equipment and Consumables

### gui.impl.lobby.battle_pass.main_view.ChapterChoicePresenter._ChapterChoicePresenter__updateSelectedChapter

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (*args)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.battle_pass.main_view.ChapterChoicePresenter"
}

**Additional Topics:** Battle Logic, Equipment and Consumables

### gui.impl.lobby.battle_pass.main_view.ChapterChoicePresenter._fillModel

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.battle_pass.main_view.ChapterChoicePresenter"
}

**Additional Topics:** Battle Logic, Battle Modes and Scenarios, Equipment and Consumables

### gui.impl.lobby.battle_pass.main_view.ChapterChoicePresenter._getEvents

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.battle_pass.main_view.ChapterChoicePresenter"
}

**Additional Topics:** Battle Logic, Equipment and Consumables, Events and Handlers

### gui.impl.lobby.battle_pass.main_view.ChapterChoicePresenter._onLoading

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, *args, **kwargs)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.battle_pass.main_view.ChapterChoicePresenter"
}

**Additional Topics:** Battle Logic, Equipment and Consumables

### gui.impl.lobby.battle_pass.main_view.ChapterChoicePresenter.activate

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.battle_pass.main_view.ChapterChoicePresenter"
}

**Additional Topics:** Battle Logic, Equipment and Consumables

### gui.impl.lobby.battle_pass.main_view.ChapterChoicePresenter.deactivate

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.battle_pass.main_view.ChapterChoicePresenter"
}

**Additional Topics:** Battle Logic, Equipment and Consumables

### gui.impl.lobby.battle_pass.main_view.ChapterChoicePresenter.onExtraChapterExpired

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.battle_pass.main_view.ChapterChoicePresenter"
}

**Additional Topics:** Battle Logic, Equipment and Consumables

### gui.impl.lobby.battle_pass.main_view.ChapterChoicePresenter.updateInitialData

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, **kwargs)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.battle_pass.main_view.ChapterChoicePresenter"
}

**Additional Topics:** Battle Logic, Equipment and Consumables

### gui.impl.lobby.battle_pass.main_view.ChapterChoicePresenter.viewModel

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.impl.lobby.battle_pass.main_view.ChapterChoicePresenter"
}

**Additional Topics:** Battle Logic, Battle Modes and Scenarios, Equipment and Consumables

### gui.impl.lobby.battle_pass.main_view.HolidayFinalPresenter

- Type: class
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "attribute_count": 33, 
  "attribute_names": [
    "_HolidayFinalPresenter__battlePass", 
    "_HolidayFinalPresenter__fillModel", 
    "_HolidayFinalPresenter__getFinalRewardType", 
    "_HolidayFinalPresenter__getRewards", 
    "_HolidayFinalPresenter__isTankmenReceived", 
    "_HolidayFinalPresenter__itemsCache", 
    "_HolidayFinalPresenter__onAwardViewClose", 
    "_HolidayFinalPresenter__onBattlePassSettingsChanged", 
    "_HolidayFinalPresenter__onPreview", 
    "_HolidayFinalPresenter__setChapter", 
    "_HolidayFinalPresenter__showHangar", 
    "_HolidayFinalPresenter__showRewards", 
    "_HolidayFinalPresenter__showTankmen", 
    "_HolidayFinalPresenter__takeAllRewards", 
    "_HolidayFinalPresenter__update", 
    "_HolidayFinalPresenter__updateDetailRewards", 
    "_HolidayFinalPresenter__updateRewardChoice", 
    "_HolidayFinalPresenter__updateState", 
    "_abc_cache", 
    "_abc_negative_cache", 
    "_abc_negative_cache_version", 
    "_abc_registry", 
    "_finalize", 
    "_getEvents", 
    "_getListeners", 
    "_onLoading", 
    "getTooltipData", 
    "updateInitialData", 
    "viewModel"
  ], 
  "bases": [
    "gui.impl.pub.view_component.ViewComponent"
  ]
}

**Additional Topics:** Battle Logic, Equipment and Consumables

### gui.impl.lobby.battle_pass.main_view.HolidayFinalPresenter._HolidayFinalPresenter__fillModel

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.battle_pass.main_view.HolidayFinalPresenter"
}

**Additional Topics:** Battle Logic, Battle Modes and Scenarios, Equipment and Consumables

### gui.impl.lobby.battle_pass.main_view.HolidayFinalPresenter._HolidayFinalPresenter__getFinalRewardType

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.battle_pass.main_view.HolidayFinalPresenter"
}

**Additional Topics:** Battle Logic, Equipment and Consumables, Progression and Economy

### gui.impl.lobby.battle_pass.main_view.HolidayFinalPresenter._HolidayFinalPresenter__getRewards

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.battle_pass.main_view.HolidayFinalPresenter"
}

**Additional Topics:** Battle Logic, Equipment and Consumables, Progression and Economy

### gui.impl.lobby.battle_pass.main_view.HolidayFinalPresenter._HolidayFinalPresenter__isTankmenReceived

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, shopPackages)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.battle_pass.main_view.HolidayFinalPresenter"
}

**Additional Topics:** Battle Logic, Equipment and Consumables, Vehicles

### gui.impl.lobby.battle_pass.main_view.HolidayFinalPresenter._HolidayFinalPresenter__onAwardViewClose

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, *_)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.battle_pass.main_view.HolidayFinalPresenter"
}

**Additional Topics:** Battle Logic, Equipment and Consumables

### gui.impl.lobby.battle_pass.main_view.HolidayFinalPresenter._HolidayFinalPresenter__onBattlePassSettingsChanged

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, *_)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.battle_pass.main_view.HolidayFinalPresenter"
}

**Additional Topics:** Battle Logic, Equipment and Consumables, Resources and Configuration, XML and Game Configuration

### gui.impl.lobby.battle_pass.main_view.HolidayFinalPresenter._HolidayFinalPresenter__onPreview

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.battle_pass.main_view.HolidayFinalPresenter"
}

**Additional Topics:** Battle Logic, Equipment and Consumables

### gui.impl.lobby.battle_pass.main_view.HolidayFinalPresenter._HolidayFinalPresenter__setChapter

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.battle_pass.main_view.HolidayFinalPresenter"
}

**Additional Topics:** Battle Logic, Equipment and Consumables

### gui.impl.lobby.battle_pass.main_view.HolidayFinalPresenter._HolidayFinalPresenter__showHangar

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.battle_pass.main_view.HolidayFinalPresenter"
}

**Additional Topics:** Battle Logic, Equipment and Consumables, Hangar and Garage

### gui.impl.lobby.battle_pass.main_view.HolidayFinalPresenter._HolidayFinalPresenter__showRewards

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.battle_pass.main_view.HolidayFinalPresenter"
}

**Additional Topics:** Battle Logic, Equipment and Consumables, Progression and Economy

### gui.impl.lobby.battle_pass.main_view.HolidayFinalPresenter._HolidayFinalPresenter__showTankmen

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.battle_pass.main_view.HolidayFinalPresenter"
}

**Additional Topics:** Battle Logic, Equipment and Consumables, Vehicles

### gui.impl.lobby.battle_pass.main_view.HolidayFinalPresenter._HolidayFinalPresenter__takeAllRewards

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.battle_pass.main_view.HolidayFinalPresenter"
}

**Additional Topics:** Battle Logic, Equipment and Consumables, Progression and Economy

### gui.impl.lobby.battle_pass.main_view.HolidayFinalPresenter._HolidayFinalPresenter__update

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.battle_pass.main_view.HolidayFinalPresenter"
}

**Additional Topics:** Battle Logic, Equipment and Consumables

### gui.impl.lobby.battle_pass.main_view.HolidayFinalPresenter._HolidayFinalPresenter__updateDetailRewards

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.battle_pass.main_view.HolidayFinalPresenter"
}

**Additional Topics:** Battle Logic, Equipment and Consumables, Progression and Economy

### gui.impl.lobby.battle_pass.main_view.HolidayFinalPresenter._HolidayFinalPresenter__updateRewardChoice

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, *args, **kwargs)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.battle_pass.main_view.HolidayFinalPresenter"
}

**Additional Topics:** Battle Logic, Equipment and Consumables, Progression and Economy

### gui.impl.lobby.battle_pass.main_view.HolidayFinalPresenter._HolidayFinalPresenter__updateState

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.battle_pass.main_view.HolidayFinalPresenter"
}

**Additional Topics:** Battle Logic, Equipment and Consumables

### gui.impl.lobby.battle_pass.main_view.HolidayFinalPresenter._finalize

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.battle_pass.main_view.HolidayFinalPresenter"
}

**Additional Topics:** Battle Logic, Equipment and Consumables

### gui.impl.lobby.battle_pass.main_view.HolidayFinalPresenter._getEvents

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.battle_pass.main_view.HolidayFinalPresenter"
}

**Additional Topics:** Battle Logic, Equipment and Consumables, Events and Handlers

### gui.impl.lobby.battle_pass.main_view.HolidayFinalPresenter._getListeners

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.battle_pass.main_view.HolidayFinalPresenter"
}

**Additional Topics:** Battle Logic, Equipment and Consumables, Events and Handlers

### gui.impl.lobby.battle_pass.main_view.HolidayFinalPresenter._onLoading

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, *args, **kwargs)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.battle_pass.main_view.HolidayFinalPresenter"
}

**Additional Topics:** Battle Logic, Equipment and Consumables

### gui.impl.lobby.battle_pass.main_view.HolidayFinalPresenter.getTooltipData

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, event)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.battle_pass.main_view.HolidayFinalPresenter"
}

**Additional Topics:** Battle Logic, Equipment and Consumables

### gui.impl.lobby.battle_pass.main_view.HolidayFinalPresenter.updateInitialData

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, **kwargs)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.battle_pass.main_view.HolidayFinalPresenter"
}

**Additional Topics:** Battle Logic, Equipment and Consumables

### gui.impl.lobby.battle_pass.main_view.HolidayFinalPresenter.viewModel

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.impl.lobby.battle_pass.main_view.HolidayFinalPresenter"
}

**Additional Topics:** Battle Logic, Battle Modes and Scenarios, Equipment and Consumables

### gui.impl.lobby.battle_pass.main_view.IBattlePassController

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

### gui.impl.lobby.battle_pass.main_view.IBattlePassController.activateChapter

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.battle_pass.main_view.IBattlePassController"
}

**Additional Topics:** Battle Logic, Entities and Components, Equipment and Consumables

### gui.impl.lobby.battle_pass.main_view.IBattlePassController.canChooseAnyReward

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.battle_pass.main_view.IBattlePassController"
}

**Additional Topics:** Battle Logic, Entities and Components, Equipment and Consumables, Progression and Economy

### gui.impl.lobby.battle_pass.main_view.IBattlePassController.getAwardsInterval

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.battle_pass.main_view.IBattlePassController"
}

**Additional Topics:** Battle Logic, Entities and Components, Equipment and Consumables

### gui.impl.lobby.battle_pass.main_view.IBattlePassController.getBattlePassCost

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, chapterID)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.battle_pass.main_view.IBattlePassController"
}

**Additional Topics:** Battle Logic, Entities and Components, Equipment and Consumables

### gui.impl.lobby.battle_pass.main_view.IBattlePassController.getChapterConfig

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.battle_pass.main_view.IBattlePassController"
}

**Additional Topics:** Battle Logic, Entities and Components, Equipment and Consumables, Resources and Configuration

### gui.impl.lobby.battle_pass.main_view.IBattlePassController.getChapterExpiration

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, chapterID)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.battle_pass.main_view.IBattlePassController"
}

**Additional Topics:** Battle Logic, Entities and Components, Equipment and Consumables

### gui.impl.lobby.battle_pass.main_view.IBattlePassController.getChapterIDs

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.battle_pass.main_view.IBattlePassController"
}

**Additional Topics:** Battle Logic, Entities and Components, Equipment and Consumables

### gui.impl.lobby.battle_pass.main_view.IBattlePassController.getChapterIndex

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, chapterID)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.battle_pass.main_view.IBattlePassController"
}

**Additional Topics:** Battle Logic, Entities and Components, Equipment and Consumables

### gui.impl.lobby.battle_pass.main_view.IBattlePassController.getChapterLevelInterval

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, chapterID)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.battle_pass.main_view.IBattlePassController"
}

**Additional Topics:** Battle Logic, Entities and Components, Equipment and Consumables

### gui.impl.lobby.battle_pass.main_view.IBattlePassController.getChapterRemainingTime

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, chapterID)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.battle_pass.main_view.IBattlePassController"
}

**Additional Topics:** Battle Logic, Entities and Components, Equipment and Consumables

### gui.impl.lobby.battle_pass.main_view.IBattlePassController.getChapterStarterPack

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, chapterID)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.battle_pass.main_view.IBattlePassController"
}

**Additional Topics:** Battle Logic, Entities and Components, Equipment and Consumables

### gui.impl.lobby.battle_pass.main_view.IBattlePassController.getChapterState

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, chapterID)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.battle_pass.main_view.IBattlePassController"
}

**Additional Topics:** Battle Logic, Entities and Components, Equipment and Consumables

### gui.impl.lobby.battle_pass.main_view.IBattlePassController.getChapterStyleProgress

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, chapter)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.battle_pass.main_view.IBattlePassController"
}

**Additional Topics:** Battle Logic, Vehicle Customization, Entities and Components, Equipment and Consumables

### gui.impl.lobby.battle_pass.main_view.IBattlePassController.getChapterToTankmenScreen

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.battle_pass.main_view.IBattlePassController"
}

### gui.impl.lobby.battle_pass.main_view.IBattlePassController.getCompletedCyclesCount

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, chapterID)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.battle_pass.main_view.IBattlePassController"
}

**Additional Topics:** Battle Logic, Entities and Components, Equipment and Consumables

### gui.impl.lobby.battle_pass.main_view.IBattlePassController.getCurrentChapterID

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.battle_pass.main_view.IBattlePassController"
}

**Additional Topics:** Battle Logic, Entities and Components, Equipment and Consumables

### gui.impl.lobby.battle_pass.main_view.IBattlePassController.getCurrentCollectionId

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.battle_pass.main_view.IBattlePassController"
}

**Additional Topics:** Battle Logic, Entities and Components, Equipment and Consumables

### gui.impl.lobby.battle_pass.main_view.IBattlePassController.getCurrentLevel

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.battle_pass.main_view.IBattlePassController"
}

**Additional Topics:** Battle Logic, Entities and Components, Equipment and Consumables

### gui.impl.lobby.battle_pass.main_view.IBattlePassController.getCurrentLevelWithPostProgress

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.battle_pass.main_view.IBattlePassController"
}

**Additional Topics:** Battle Logic, Entities and Components, Equipment and Consumables

### gui.impl.lobby.battle_pass.main_view.IBattlePassController.getExtraChapterIDs

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.battle_pass.main_view.IBattlePassController"
}

**Additional Topics:** Battle Logic, Entities and Components, Equipment and Consumables, Localization and Text

### gui.impl.lobby.battle_pass.main_view.IBattlePassController.getFinalOfferTime

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.battle_pass.main_view.IBattlePassController"
}

**Additional Topics:** Battle Logic, Entities and Components, Equipment and Consumables, Store and Purchases

### gui.impl.lobby.battle_pass.main_view.IBattlePassController.getFinalOfferTimeLeft

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.battle_pass.main_view.IBattlePassController"
}

**Additional Topics:** Battle Logic, Entities and Components, Equipment and Consumables, Store and Purchases

### gui.impl.lobby.battle_pass.main_view.IBattlePassController.getFreeFinalRewardTypes

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, chapterID)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.battle_pass.main_view.IBattlePassController"
}

**Additional Topics:** Battle Logic, Entities and Components, Equipment and Consumables, Progression and Economy

### gui.impl.lobby.battle_pass.main_view.IBattlePassController.getFreePoints

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.battle_pass.main_view.IBattlePassController"
}

**Additional Topics:** Battle Logic, Entities and Components, Equipment and Consumables

### gui.impl.lobby.battle_pass.main_view.IBattlePassController.getFullChapterPoints

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, chapterID)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.battle_pass.main_view.IBattlePassController"
}

**Additional Topics:** Battle Logic, Entities and Components, Equipment and Consumables

### gui.impl.lobby.battle_pass.main_view.IBattlePassController.getHolidayChapterID

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.battle_pass.main_view.IBattlePassController"
}

**Additional Topics:** Battle Logic, Entities and Components, Equipment and Consumables

### gui.impl.lobby.battle_pass.main_view.IBattlePassController.getLevelByPoints

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, chapterID, points)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.battle_pass.main_view.IBattlePassController"
}

**Additional Topics:** Battle Logic, Entities and Components, Equipment and Consumables

### gui.impl.lobby.battle_pass.main_view.IBattlePassController.getLevelInChapter

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, chapterID)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.battle_pass.main_view.IBattlePassController"
}

**Additional Topics:** Battle Logic, Entities and Components, Equipment and Consumables

### gui.impl.lobby.battle_pass.main_view.IBattlePassController.getLevelPoints

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, chapterID, level)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.battle_pass.main_view.IBattlePassController"
}

**Additional Topics:** Battle Logic, Entities and Components, Equipment and Consumables

### gui.impl.lobby.battle_pass.main_view.IBattlePassController.getLevelProgression

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, chapterID)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.battle_pass.main_view.IBattlePassController"
}

**Additional Topics:** Battle Logic, Entities and Components, Equipment and Consumables, Progression and Economy

### gui.impl.lobby.battle_pass.main_view.IBattlePassController.getLevelsConfig

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, chapterID)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.battle_pass.main_view.IBattlePassController"
}

**Additional Topics:** Battle Logic, Entities and Components, Equipment and Consumables, Resources and Configuration

### gui.impl.lobby.battle_pass.main_view.IBattlePassController.getMainChapterIDs

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.battle_pass.main_view.IBattlePassController"
}

**Additional Topics:** Battle Logic, Entities and Components, Equipment and Consumables

### gui.impl.lobby.battle_pass.main_view.IBattlePassController.getMaxLevelInChapter

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, chapterId)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.battle_pass.main_view.IBattlePassController"
}

**Additional Topics:** Battle Logic, Entities and Components, Equipment and Consumables

### gui.impl.lobby.battle_pass.main_view.IBattlePassController.getNotChosenRewardCount

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.battle_pass.main_view.IBattlePassController"
}

**Additional Topics:** Battle Logic, Entities and Components, Equipment and Consumables, Progression and Economy

### gui.impl.lobby.battle_pass.main_view.IBattlePassController.getNotChosenRewardsIter

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.battle_pass.main_view.IBattlePassController"
}

**Additional Topics:** Battle Logic, Entities and Components, Equipment and Consumables, Progression and Economy

### gui.impl.lobby.battle_pass.main_view.IBattlePassController.getPackedAwardsInterval

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.battle_pass.main_view.IBattlePassController"
}

**Additional Topics:** Battle Logic, Entities and Components, Equipment and Consumables

### gui.impl.lobby.battle_pass.main_view.IBattlePassController.getPaidFinalRewardTypes

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, chapterID)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.battle_pass.main_view.IBattlePassController"
}

**Additional Topics:** Battle Logic, Entities and Components, Equipment and Consumables, Progression and Economy

### gui.impl.lobby.battle_pass.main_view.IBattlePassController.getPerBattlePoints

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.battle_pass.main_view.IBattlePassController"
}

**Additional Topics:** Battle Logic, Entities and Components, Equipment and Consumables

### gui.impl.lobby.battle_pass.main_view.IBattlePassController.getPerBattleRoyalePoints

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.battle_pass.main_view.IBattlePassController"
}

**Additional Topics:** Battle Logic, Entities and Components, Equipment and Consumables

### gui.impl.lobby.battle_pass.main_view.IBattlePassController.getPointsDiffForVehicle

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.battle_pass.main_view.IBattlePassController"
}

**Additional Topics:** Battle Logic, Entities and Components, Equipment and Consumables, Vehicles

### gui.impl.lobby.battle_pass.main_view.IBattlePassController.getPointsInChapter

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, chapterID)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.battle_pass.main_view.IBattlePassController"
}

**Additional Topics:** Battle Logic, Entities and Components, Equipment and Consumables

### gui.impl.lobby.battle_pass.main_view.IBattlePassController.getPostProgressionChapterID

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.battle_pass.main_view.IBattlePassController"
}

**Additional Topics:** Battle Logic, Entities and Components, Equipment and Consumables, Progression and Economy

### gui.impl.lobby.battle_pass.main_view.IBattlePassController.getProgressionByPoints

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, chapterID, points, level)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.battle_pass.main_view.IBattlePassController"
}

**Additional Topics:** Battle Logic, Entities and Components, Equipment and Consumables, Progression and Economy

### gui.impl.lobby.battle_pass.main_view.IBattlePassController.getRegularChapterIDs

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.battle_pass.main_view.IBattlePassController"
}

**Additional Topics:** Battle Logic, Entities and Components, Equipment and Consumables

### gui.impl.lobby.battle_pass.main_view.IBattlePassController.getRewardLogic

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.battle_pass.main_view.IBattlePassController"
}

**Additional Topics:** Battle Logic, Entities and Components, Equipment and Consumables, Progression and Economy

### gui.impl.lobby.battle_pass.main_view.IBattlePassController.getRewardTypes

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, chapterID)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.battle_pass.main_view.IBattlePassController"
}

**Additional Topics:** Battle Logic, Entities and Components, Equipment and Consumables, Progression and Economy

### gui.impl.lobby.battle_pass.main_view.IBattlePassController.getSeasonFinishTime

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.battle_pass.main_view.IBattlePassController"
}

**Additional Topics:** Battle Logic, Entities and Components, Equipment and Consumables

### gui.impl.lobby.battle_pass.main_view.IBattlePassController.getSeasonID

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.battle_pass.main_view.IBattlePassController"
}

**Additional Topics:** Battle Logic, Entities and Components, Equipment and Consumables

### gui.impl.lobby.battle_pass.main_view.IBattlePassController.getSeasonNum

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.battle_pass.main_view.IBattlePassController"
}

**Additional Topics:** Battle Logic, Entities and Components, Equipment and Consumables

### gui.impl.lobby.battle_pass.main_view.IBattlePassController.getSeasonStartTime

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.battle_pass.main_view.IBattlePassController"
}

**Additional Topics:** Battle Logic, Entities and Components, Equipment and Consumables

### gui.impl.lobby.battle_pass.main_view.IBattlePassController.getSeasonTimeLeft

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.battle_pass.main_view.IBattlePassController"
}

**Additional Topics:** Battle Logic, Entities and Components, Equipment and Consumables

### gui.impl.lobby.battle_pass.main_view.IBattlePassController.getSingleAward

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.battle_pass.main_view.IBattlePassController"
}

**Additional Topics:** Battle Logic, Entities and Components, Equipment and Consumables

### gui.impl.lobby.battle_pass.main_view.IBattlePassController.getSpecialTankmen

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.battle_pass.main_view.IBattlePassController"
}

**Additional Topics:** Battle Logic, Entities and Components, Equipment and Consumables, Vehicles

### gui.impl.lobby.battle_pass.main_view.IBattlePassController.getSpecialVehicleCapBonus

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.battle_pass.main_view.IBattlePassController"
}

**Additional Topics:** Battle Logic, Entities and Components, Equipment and Consumables, Vehicles

### gui.impl.lobby.battle_pass.main_view.IBattlePassController.getSpecialVehicles

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.battle_pass.main_view.IBattlePassController"
}

**Additional Topics:** Battle Logic, Entities and Components, Equipment and Consumables, Vehicles

### gui.impl.lobby.battle_pass.main_view.IBattlePassController.getState

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.battle_pass.main_view.IBattlePassController"
}

**Additional Topics:** Battle Logic, Entities and Components, Equipment and Consumables

### gui.impl.lobby.battle_pass.main_view.IBattlePassController.getStylesConfig

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.battle_pass.main_view.IBattlePassController"
}

**Additional Topics:** Battle Logic, Vehicle Customization, Entities and Components, Equipment and Consumables

### gui.impl.lobby.battle_pass.main_view.IBattlePassController.getSupportedArenaBonusTypes

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.battle_pass.main_view.IBattlePassController"
}

**Additional Topics:** Battle Logic, Entities and Components, Equipment and Consumables

### gui.impl.lobby.battle_pass.main_view.IBattlePassController.getTankmenEntitlements

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.battle_pass.main_view.IBattlePassController"
}

**Additional Topics:** Battle Logic, Entities and Components, Equipment and Consumables, Vehicles

### gui.impl.lobby.battle_pass.main_view.IBattlePassController.getTankmenScreenID

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, chapterID)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.battle_pass.main_view.IBattlePassController"
}

### gui.impl.lobby.battle_pass.main_view.IBattlePassController.getTankmenScreens

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.battle_pass.main_view.IBattlePassController"
}

### gui.impl.lobby.battle_pass.main_view.IBattlePassController.getVehicleCapBonus

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, intCD)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.battle_pass.main_view.IBattlePassController"
}

**Additional Topics:** Battle Logic, Entities and Components, Equipment and Consumables, Vehicles

### gui.impl.lobby.battle_pass.main_view.IBattlePassController.getVehicleProgression

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, intCD)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.battle_pass.main_view.IBattlePassController"
}

**Additional Topics:** Battle Logic, Entities and Components, Equipment and Consumables, Progression and Economy

### gui.impl.lobby.battle_pass.main_view.IBattlePassController.getVisibleGameModes

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.battle_pass.main_view.IBattlePassController"
}

**Additional Topics:** Battle Modes and Scenarios, Battle Logic, Entities and Components, Equipment and Consumables

### gui.impl.lobby.battle_pass.main_view.IBattlePassController.hasActiveChapter

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.battle_pass.main_view.IBattlePassController"
}

**Additional Topics:** Battle Logic, Entities and Components, Equipment and Consumables

### gui.impl.lobby.battle_pass.main_view.IBattlePassController.hasAnyOfferGiftToken

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.battle_pass.main_view.IBattlePassController"
}

**Additional Topics:** Battle Logic, Entities and Components, Equipment and Consumables, Store and Purchases

### gui.impl.lobby.battle_pass.main_view.IBattlePassController.hasExtra

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.battle_pass.main_view.IBattlePassController"
}

**Additional Topics:** Battle Logic, Entities and Components, Equipment and Consumables

### gui.impl.lobby.battle_pass.main_view.IBattlePassController.hasMaxPointsOnVehicle

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, intCD)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.battle_pass.main_view.IBattlePassController"
}

**Additional Topics:** Battle Logic, Entities and Components, Equipment and Consumables, Vehicles

### gui.impl.lobby.battle_pass.main_view.IBattlePassController.isActive

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.battle_pass.main_view.IBattlePassController"
}

**Additional Topics:** Battle Logic, Entities and Components, Equipment and Consumables

### gui.impl.lobby.battle_pass.main_view.IBattlePassController.isAllMainChaptersBought

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.battle_pass.main_view.IBattlePassController"
}

**Additional Topics:** Battle Logic, Entities and Components, Equipment and Consumables

### gui.impl.lobby.battle_pass.main_view.IBattlePassController.isBought

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.battle_pass.main_view.IBattlePassController"
}

**Additional Topics:** Battle Logic, Entities and Components, Equipment and Consumables

### gui.impl.lobby.battle_pass.main_view.IBattlePassController.isChapterActive

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, chapterID)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.battle_pass.main_view.IBattlePassController"
}

**Additional Topics:** Battle Logic, Entities and Components, Equipment and Consumables

### gui.impl.lobby.battle_pass.main_view.IBattlePassController.isChapterCompleted

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, chapterID)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.battle_pass.main_view.IBattlePassController"
}

**Additional Topics:** Battle Logic, Entities and Components, Equipment and Consumables

### gui.impl.lobby.battle_pass.main_view.IBattlePassController.isChapterExists

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, chapterID)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.battle_pass.main_view.IBattlePassController"
}

**Additional Topics:** Battle Logic, Entities and Components, Equipment and Consumables

### gui.impl.lobby.battle_pass.main_view.IBattlePassController.isChooseRewardEnabled

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, awardType, chapterId, level)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.battle_pass.main_view.IBattlePassController"
}

**Additional Topics:** Battle Logic, Entities and Components, Equipment and Consumables, Progression and Economy

### gui.impl.lobby.battle_pass.main_view.IBattlePassController.isCompleted

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.battle_pass.main_view.IBattlePassController"
}

**Additional Topics:** Battle Logic, Entities and Components, Equipment and Consumables

### gui.impl.lobby.battle_pass.main_view.IBattlePassController.isDisabled

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.battle_pass.main_view.IBattlePassController"
}

**Additional Topics:** Battle Logic, Entities and Components, Equipment and Consumables

### gui.impl.lobby.battle_pass.main_view.IBattlePassController.isEnabled

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.battle_pass.main_view.IBattlePassController"
}

**Additional Topics:** Battle Logic, Entities and Components, Equipment and Consumables

### gui.impl.lobby.battle_pass.main_view.IBattlePassController.isExtraChapter

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, chapterID)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.battle_pass.main_view.IBattlePassController"
}

**Additional Topics:** Battle Logic, Entities and Components, Equipment and Consumables

### gui.impl.lobby.battle_pass.main_view.IBattlePassController.isFinalLevel

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, chapterID, level)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.battle_pass.main_view.IBattlePassController"
}

**Additional Topics:** Battle Logic, Entities and Components, Equipment and Consumables

### gui.impl.lobby.battle_pass.main_view.IBattlePassController.isGameModeEnabled

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, arenaBonusType)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.battle_pass.main_view.IBattlePassController"
}

**Additional Topics:** Battle Modes and Scenarios, Battle Logic, Entities and Components, Equipment and Consumables

### gui.impl.lobby.battle_pass.main_view.IBattlePassController.isHoliday

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.battle_pass.main_view.IBattlePassController"
}

**Additional Topics:** Battle Logic, Entities and Components, Equipment and Consumables

### gui.impl.lobby.battle_pass.main_view.IBattlePassController.isNeedToTakeReward

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, chapterId, awardType, level)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.battle_pass.main_view.IBattlePassController"
}

**Additional Topics:** Battle Logic, Entities and Components, Equipment and Consumables, Progression and Economy

### gui.impl.lobby.battle_pass.main_view.IBattlePassController.isOfferEnabled

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.battle_pass.main_view.IBattlePassController"
}

**Additional Topics:** Battle Logic, Entities and Components, Equipment and Consumables, Store and Purchases

### gui.impl.lobby.battle_pass.main_view.IBattlePassController.isPaused

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.battle_pass.main_view.IBattlePassController"
}

**Additional Topics:** Battle Logic, Entities and Components, Equipment and Consumables

### gui.impl.lobby.battle_pass.main_view.IBattlePassController.isPostProgressionActive

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.battle_pass.main_view.IBattlePassController"
}

**Additional Topics:** Battle Logic, Entities and Components, Equipment and Consumables, Progression and Economy

### gui.impl.lobby.battle_pass.main_view.IBattlePassController.isProgressionOnVehiclePossible

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, intCD)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.battle_pass.main_view.IBattlePassController"
}

**Additional Topics:** Battle Logic, Entities and Components, Equipment and Consumables, Progression and Economy

### gui.impl.lobby.battle_pass.main_view.IBattlePassController.isRareLevel

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, chapterID, level)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.battle_pass.main_view.IBattlePassController"
}

**Additional Topics:** Battle Logic, Entities and Components, Equipment and Consumables

### gui.impl.lobby.battle_pass.main_view.IBattlePassController.isRegularProgressionCompleted

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.battle_pass.main_view.IBattlePassController"
}

**Additional Topics:** Battle Logic, Entities and Components, Equipment and Consumables, Progression and Economy

### gui.impl.lobby.battle_pass.main_view.IBattlePassController.isSeasonFinished

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.battle_pass.main_view.IBattlePassController"
}

**Additional Topics:** Battle Logic, Entities and Components, Equipment and Consumables

### gui.impl.lobby.battle_pass.main_view.IBattlePassController.isSeasonStarted

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.battle_pass.main_view.IBattlePassController"
}

**Additional Topics:** Battle Logic, Entities and Components, Equipment and Consumables

### gui.impl.lobby.battle_pass.main_view.IBattlePassController.isSpecialVehicle

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, intCD)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.battle_pass.main_view.IBattlePassController"
}

**Additional Topics:** Battle Logic, Entities and Components, Equipment and Consumables, Vehicles

### gui.impl.lobby.battle_pass.main_view.IBattlePassController.isValidBattleType

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, prbEntity)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.battle_pass.main_view.IBattlePassController"
}

**Additional Topics:** Battle Logic, Entities and Components, Equipment and Consumables

### gui.impl.lobby.battle_pass.main_view.IBattlePassController.isVisible

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.battle_pass.main_view.IBattlePassController"
}

**Additional Topics:** Battle Logic, Entities and Components, Equipment and Consumables

### gui.impl.lobby.battle_pass.main_view.IBattlePassController.isVoicedTankman

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, tankmanGroupName)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.battle_pass.main_view.IBattlePassController"
}

**Additional Topics:** Sound and Audio, Battle Logic, Entities and Components, Equipment and Consumables

### gui.impl.lobby.battle_pass.main_view.IBattlePassController.replaceOfferByReward

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, bonuses)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.battle_pass.main_view.IBattlePassController"
}

**Additional Topics:** Battle Logic, Entities and Components, Equipment and Consumables, Progression and Economy

### gui.impl.lobby.battle_pass.main_view.IBattlePassController.takeAllRewards

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.battle_pass.main_view.IBattlePassController"
}

**Additional Topics:** Battle Logic, Entities and Components, Equipment and Consumables, Progression and Economy

### gui.impl.lobby.battle_pass.main_view.IBattlePassController.takeRewardForLevel

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, chapterID, level)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.battle_pass.main_view.IBattlePassController"
}

**Additional Topics:** Battle Logic, Entities and Components, Equipment and Consumables, Progression and Economy

### gui.impl.lobby.battle_pass.main_view.IBattlePassController.tankmenCacheUpdate

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.battle_pass.main_view.IBattlePassController"
}

**Additional Topics:** Battle Logic, Entities and Components, Equipment and Consumables, Vehicles

### gui.impl.lobby.battle_pass.main_view.IRoutableView

- Type: class
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "attribute_count": 5, 
  "attribute_names": [
    "getRouterModel"
  ], 
  "bases": [
    "__builtin__.object"
  ]
}

**Additional Topics:** Battle Logic, Equipment and Consumables

### gui.impl.lobby.battle_pass.main_view.IRoutableView.getRouterModel

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.battle_pass.main_view.IRoutableView"
}

**Additional Topics:** Battle Logic, Battle Modes and Scenarios, Equipment and Consumables

### gui.impl.lobby.battle_pass.main_view.MainView

- Type: class
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "attribute_count": 27, 
  "attribute_names": [
    "_MainView__battlePass", 
    "_MainView__isExtraChapterPresenter", 
    "_MainView__onExtraChapterExpired", 
    "_MainView__onSettingsChanged", 
    "_MainView__playEnterSounds", 
    "_MainView__playExitSounds", 
    "_MainView__playSwitchSounds", 
    "_MainView__safeCallOnActivePresenter", 
    "_MainView__switchSubView", 
    "_abc_cache", 
    "_abc_negative_cache", 
    "_abc_negative_cache_version", 
    "_abc_registry", 
    "_finalize", 
    "_getEvents", 
    "_onLoading", 
    "createToolTip", 
    "createToolTipContent", 
    "getRouterModel", 
    "getTooltipData", 
    "selectedChapter", 
    "updateSelectedChapter", 
    "viewModel"
  ], 
  "bases": [
    "gui.impl.pub.view_component.ViewComponent", 
    "gui.lobby_state_machine.routable_view.IRoutableView"
  ]
}

**Additional Topics:** Battle Logic, Equipment and Consumables

### gui.impl.lobby.battle_pass.main_view.MainView._MainView__isExtraChapterPresenter

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.battle_pass.main_view.MainView"
}

**Additional Topics:** Battle Logic, Equipment and Consumables

### gui.impl.lobby.battle_pass.main_view.MainView._MainView__onExtraChapterExpired

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.battle_pass.main_view.MainView"
}

**Additional Topics:** Battle Logic, Equipment and Consumables

### gui.impl.lobby.battle_pass.main_view.MainView._MainView__onSettingsChanged

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, *_)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.battle_pass.main_view.MainView"
}

**Additional Topics:** Battle Logic, Equipment and Consumables, Resources and Configuration, XML and Game Configuration

### gui.impl.lobby.battle_pass.main_view.MainView._MainView__playEnterSounds

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.battle_pass.main_view.MainView"
}

**Additional Topics:** Sound and Audio, Battle Logic, Equipment and Consumables

### gui.impl.lobby.battle_pass.main_view.MainView._MainView__playExitSounds

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.battle_pass.main_view.MainView"
}

**Additional Topics:** Sound and Audio, Battle Logic, Equipment and Consumables

### gui.impl.lobby.battle_pass.main_view.MainView._MainView__playSwitchSounds

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, originalPresenterID, previousChapter)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.battle_pass.main_view.MainView"
}

**Additional Topics:** Sound and Audio, Battle Logic, Equipment and Consumables

### gui.impl.lobby.battle_pass.main_view.MainView._MainView__safeCallOnActivePresenter

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, methodName, *args, **kwargs)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.battle_pass.main_view.MainView"
}

**Additional Topics:** Battle Logic, Client-Server Communication, Equipment and Consumables

### gui.impl.lobby.battle_pass.main_view.MainView._MainView__switchSubView

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, presenterID, **kwargs)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.battle_pass.main_view.MainView"
}

**Additional Topics:** Battle Logic, Equipment and Consumables

### gui.impl.lobby.battle_pass.main_view.MainView._finalize

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.battle_pass.main_view.MainView"
}

**Additional Topics:** Battle Logic, Equipment and Consumables

### gui.impl.lobby.battle_pass.main_view.MainView._getEvents

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.battle_pass.main_view.MainView"
}

**Additional Topics:** Battle Logic, Equipment and Consumables, Events and Handlers

### gui.impl.lobby.battle_pass.main_view.MainView._onLoading

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, *args, **kwargs)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.battle_pass.main_view.MainView"
}

**Additional Topics:** Battle Logic, Equipment and Consumables

### gui.impl.lobby.battle_pass.main_view.MainView.createToolTip

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, event)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.battle_pass.main_view.MainView"
}

**Additional Topics:** Battle Logic, Equipment and Consumables

### gui.impl.lobby.battle_pass.main_view.MainView.createToolTipContent

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, event, contentID)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.battle_pass.main_view.MainView"
}

**Additional Topics:** Battle Logic, Equipment and Consumables

### gui.impl.lobby.battle_pass.main_view.MainView.getRouterModel

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.battle_pass.main_view.MainView"
}

**Additional Topics:** Battle Logic, Battle Modes and Scenarios, Equipment and Consumables

### gui.impl.lobby.battle_pass.main_view.MainView.getTooltipData

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, event)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.battle_pass.main_view.MainView"
}

**Additional Topics:** Battle Logic, Equipment and Consumables

### gui.impl.lobby.battle_pass.main_view.MainView.selectedChapter

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.impl.lobby.battle_pass.main_view.MainView"
}

**Additional Topics:** Battle Logic, Equipment and Consumables

### gui.impl.lobby.battle_pass.main_view.MainView.updateSelectedChapter

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, chapterID)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.battle_pass.main_view.MainView"
}

**Additional Topics:** Battle Logic, Equipment and Consumables

### gui.impl.lobby.battle_pass.main_view.MainView.viewModel

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.impl.lobby.battle_pass.main_view.MainView"
}

**Additional Topics:** Battle Logic, Battle Modes and Scenarios, Equipment and Consumables

### gui.impl.lobby.battle_pass.main_view.MainViewModel

- Type: class
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "attribute_count": 7, 
  "attribute_names": [
    "_initialize", 
    "getRouterType", 
    "router"
  ], 
  "bases": [
    "frameworks.wulf.view.view_model.ViewModel"
  ]
}

**Additional Topics:** Battle Logic, Battle Modes and Scenarios, Equipment and Consumables

### gui.impl.lobby.battle_pass.main_view.MainViewModel._initialize

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.battle_pass.main_view.MainViewModel"
}

**Additional Topics:** Battle Logic, Battle Modes and Scenarios, Equipment and Consumables

### gui.impl.lobby.battle_pass.main_view.MainViewModel.getRouterType

- Type: method
- Evidence Levels: CONFIRMED
- Signature: ()

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.battle_pass.main_view.MainViewModel"
}

**Additional Topics:** Battle Logic, Battle Modes and Scenarios, Equipment and Consumables

### gui.impl.lobby.battle_pass.main_view.MainViewModel.router

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.impl.lobby.battle_pass.main_view.MainViewModel"
}

**Additional Topics:** Battle Logic, Battle Modes and Scenarios, Equipment and Consumables

### gui.impl.lobby.battle_pass.main_view.ProgressionPresenter

- Type: class
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "attribute_count": 87, 
  "attribute_names": [
    "ANIMATIONS", 
    "ANIMATION_PURCHASE_LEVELS", 
    "_ProgressionPresenter__battlePass", 
    "_ProgressionPresenter__collectionsSystem", 
    "_ProgressionPresenter__getFinalTankman", 
    "_ProgressionPresenter__getRewardLevelState", 
    "_ProgressionPresenter__gui", 
    "_ProgressionPresenter__itemsCache", 
    "_ProgressionPresenter__loadUrl", 
    "_ProgressionPresenter__lootBoxes", 
    "_ProgressionPresenter__onAboutClick", 
    "_ProgressionPresenter__onAwardViewClose", 
    "_ProgressionPresenter__onBPTalerUpdated", 
    "_ProgressionPresenter__onBattlePassBought", 
    "_ProgressionPresenter__onBattlePassSettingsChange", 
    "_ProgressionPresenter__onChapterActivate", 
    "_ProgressionPresenter__onChapterChanged", 
    "_ProgressionPresenter__onCollectionsUpdated", 
    "_ProgressionPresenter__onFinalRewardPreview", 
    "_ProgressionPresenter__onGoToChapter", 
    "_ProgressionPresenter__onOffersUpdated", 
    "_ProgressionPresenter__onOpenShopClick", 
    "_ProgressionPresenter__onPointsInfoClick", 
    "_ProgressionPresenter__onPointsUpdated", 
    "_ProgressionPresenter__onProgressiveStylePreview", 
    "_ProgressionPresenter__onPurchaseLevels", 
    "_ProgressionPresenter__onRewardSelectChange", 
    "_ProgressionPresenter__onSelectTokenUpdated", 
    "_ProgressionPresenter__onStyleBonusPreview", 
    "_ProgressionPresenter__onTakeAllClick", 
    "_ProgressionPresenter__onTakeClick", 
    "_ProgressionPresenter__onTicketsCountUpdated", 
    "_ProgressionPresenter__onTicketsUpdated", 
    "_ProgressionPresenter__openCollection", 
    "_ProgressionPresenter__resetBuyAnimation", 
    "_ProgressionPresenter__resetLevelAnimations", 
    "_ProgressionPresenter__resetReplaceRewardAnimations", 
    "_ProgressionPresenter__resetRewardSelectButtons", 
    "_ProgressionPresenter__resetRewardsInterval", 
    "_ProgressionPresenter__setAttachmentSetWidget", 
    "_ProgressionPresenter__setAwards", 
    "_ProgressionPresenter__setBattlePassIntroShown", 
    "_ProgressionPresenter__setCharacterModel", 
    "_ProgressionPresenter__setCharacterWidget", 
    "_ProgressionPresenter__setExpirations", 
    "_ProgressionPresenter__setFinalRewardsWidget", 
    "_ProgressionPresenter__setProgressiveStyleWidget", 
    "_ProgressionPresenter__setRewardTypes", 
    "_ProgressionPresenter__setShowBuyAnimations", 
    "_ProgressionPresenter__setStyleTaken", 
    "_ProgressionPresenter__setStyleWidget", 
    "_ProgressionPresenter__settingsCore", 
    "_ProgressionPresenter__showCoinsShop", 
    "_ProgressionPresenter__showPointsShop", 
    "_ProgressionPresenter__showTankmen", 
    "_ProgressionPresenter__showTickets", 
    "_ProgressionPresenter__stopVoiceovers", 
    "_ProgressionPresenter__takeAllRewards", 
    "_ProgressionPresenter__updateActionType", 
    "_ProgressionPresenter__updateBalance", 
    "_ProgressionPresenter__updateData", 
    "_ProgressionPresenter__updateLevelState", 
    "_ProgressionPresenter__updateProgressData", 
    "_ProgressionPresenter__updateRewardSelectButton", 
    "_ProgressionPresenter__updateRewardSelectButtons", 
    "_ProgressionPresenter__updateWalletAvailability", 
    "_ProgressionPresenter__wallet", 
    "_abc_cache", 
    "_abc_negative_cache", 
    "_abc_negative_cache_version", 
    "_abc_registry", 
    "_finalize", 
    "_getCallbacks", 
    "_getEvents", 
    "_getListeners", 
    "_onLoaded", 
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

**Additional Topics:** Battle Logic, Equipment and Consumables, Progression and Economy

### gui.impl.lobby.battle_pass.main_view.ProgressionPresenter._ProgressionPresenter__getFinalTankman

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, awardType)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.battle_pass.main_view.ProgressionPresenter"
}

**Additional Topics:** Battle Logic, Equipment and Consumables, Progression and Economy, Vehicles

### gui.impl.lobby.battle_pass.main_view.ProgressionPresenter._ProgressionPresenter__getRewardLevelState

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, awardType, level)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.battle_pass.main_view.ProgressionPresenter"
}

**Additional Topics:** Progression and Economy, Battle Logic, Equipment and Consumables

### gui.impl.lobby.battle_pass.main_view.ProgressionPresenter._ProgressionPresenter__loadUrl

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (url)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.battle_pass.main_view.ProgressionPresenter"
}

**Additional Topics:** Battle Logic, Equipment and Consumables, Progression and Economy

### gui.impl.lobby.battle_pass.main_view.ProgressionPresenter._ProgressionPresenter__onAboutClick

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.battle_pass.main_view.ProgressionPresenter"
}

**Additional Topics:** Battle Logic, Equipment and Consumables, Progression and Economy

### gui.impl.lobby.battle_pass.main_view.ProgressionPresenter._ProgressionPresenter__onAwardViewClose

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, *_)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.battle_pass.main_view.ProgressionPresenter"
}

**Additional Topics:** Battle Logic, Equipment and Consumables, Progression and Economy

### gui.impl.lobby.battle_pass.main_view.ProgressionPresenter._ProgressionPresenter__onBPTalerUpdated

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, *data)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.battle_pass.main_view.ProgressionPresenter"
}

**Additional Topics:** Battle Logic, Equipment and Consumables, Progression and Economy

### gui.impl.lobby.battle_pass.main_view.ProgressionPresenter._ProgressionPresenter__onBattlePassBought

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.battle_pass.main_view.ProgressionPresenter"
}

**Additional Topics:** Battle Logic, Equipment and Consumables, Progression and Economy

### gui.impl.lobby.battle_pass.main_view.ProgressionPresenter._ProgressionPresenter__onBattlePassSettingsChange

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, *_)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.battle_pass.main_view.ProgressionPresenter"
}

**Additional Topics:** Battle Logic, Equipment and Consumables, Progression and Economy, Resources and Configuration

### gui.impl.lobby.battle_pass.main_view.ProgressionPresenter._ProgressionPresenter__onChapterActivate

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.battle_pass.main_view.ProgressionPresenter"
}

**Additional Topics:** Battle Logic, Equipment and Consumables, Progression and Economy

### gui.impl.lobby.battle_pass.main_view.ProgressionPresenter._ProgressionPresenter__onChapterChanged

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.battle_pass.main_view.ProgressionPresenter"
}

**Additional Topics:** Battle Logic, Equipment and Consumables, Progression and Economy

### gui.impl.lobby.battle_pass.main_view.ProgressionPresenter._ProgressionPresenter__onCollectionsUpdated

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, *_)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.battle_pass.main_view.ProgressionPresenter"
}

**Additional Topics:** Battle Logic, Equipment and Consumables, Progression and Economy

### gui.impl.lobby.battle_pass.main_view.ProgressionPresenter._ProgressionPresenter__onFinalRewardPreview

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.battle_pass.main_view.ProgressionPresenter"
}

**Additional Topics:** Progression and Economy, Battle Logic, Equipment and Consumables

### gui.impl.lobby.battle_pass.main_view.ProgressionPresenter._ProgressionPresenter__onGoToChapter

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, args)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.battle_pass.main_view.ProgressionPresenter"
}

**Additional Topics:** Battle Logic, Equipment and Consumables, Progression and Economy

### gui.impl.lobby.battle_pass.main_view.ProgressionPresenter._ProgressionPresenter__onOffersUpdated

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, *args, **kwargs)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.battle_pass.main_view.ProgressionPresenter"
}

**Additional Topics:** Battle Logic, Equipment and Consumables, Progression and Economy, Store and Purchases

### gui.impl.lobby.battle_pass.main_view.ProgressionPresenter._ProgressionPresenter__onOpenShopClick

- Type: method
- Evidence Levels: CONFIRMED
- Signature: ()

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.battle_pass.main_view.ProgressionPresenter"
}

**Additional Topics:** Battle Logic, Equipment and Consumables, Progression and Economy, Store and Purchases

### gui.impl.lobby.battle_pass.main_view.ProgressionPresenter._ProgressionPresenter__onPointsInfoClick

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.battle_pass.main_view.ProgressionPresenter"
}

**Additional Topics:** Battle Logic, Equipment and Consumables, Progression and Economy

### gui.impl.lobby.battle_pass.main_view.ProgressionPresenter._ProgressionPresenter__onPointsUpdated

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.battle_pass.main_view.ProgressionPresenter"
}

**Additional Topics:** Battle Logic, Equipment and Consumables, Progression and Economy

### gui.impl.lobby.battle_pass.main_view.ProgressionPresenter._ProgressionPresenter__onProgressiveStylePreview

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, args)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.battle_pass.main_view.ProgressionPresenter"
}

**Additional Topics:** Battle Logic, Vehicle Customization, Equipment and Consumables, Progression and Economy

### gui.impl.lobby.battle_pass.main_view.ProgressionPresenter._ProgressionPresenter__onPurchaseLevels

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, _)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.battle_pass.main_view.ProgressionPresenter"
}

**Additional Topics:** Battle Logic, Equipment and Consumables, Progression and Economy, Store and Purchases

### gui.impl.lobby.battle_pass.main_view.ProgressionPresenter._ProgressionPresenter__onRewardSelectChange

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.battle_pass.main_view.ProgressionPresenter"
}

**Additional Topics:** Progression and Economy, Battle Logic, Equipment and Consumables

### gui.impl.lobby.battle_pass.main_view.ProgressionPresenter._ProgressionPresenter__onSelectTokenUpdated

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.battle_pass.main_view.ProgressionPresenter"
}

**Additional Topics:** Battle Logic, Equipment and Consumables, Progression and Economy

### gui.impl.lobby.battle_pass.main_view.ProgressionPresenter._ProgressionPresenter__onStyleBonusPreview

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (*args)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.battle_pass.main_view.ProgressionPresenter"
}

**Additional Topics:** Battle Logic, Vehicle Customization, Equipment and Consumables, Progression and Economy

### gui.impl.lobby.battle_pass.main_view.ProgressionPresenter._ProgressionPresenter__onTakeAllClick

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.battle_pass.main_view.ProgressionPresenter"
}

**Additional Topics:** Battle Logic, Equipment and Consumables, Progression and Economy

### gui.impl.lobby.battle_pass.main_view.ProgressionPresenter._ProgressionPresenter__onTakeClick

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, args)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.battle_pass.main_view.ProgressionPresenter"
}

**Additional Topics:** Battle Logic, Equipment and Consumables, Progression and Economy

### gui.impl.lobby.battle_pass.main_view.ProgressionPresenter._ProgressionPresenter__onTicketsCountUpdated

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.battle_pass.main_view.ProgressionPresenter"
}

**Additional Topics:** Battle Logic, Equipment and Consumables, Progression and Economy, Timers and Scheduling

### gui.impl.lobby.battle_pass.main_view.ProgressionPresenter._ProgressionPresenter__onTicketsUpdated

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.battle_pass.main_view.ProgressionPresenter"
}

**Additional Topics:** Battle Logic, Equipment and Consumables, Progression and Economy, Timers and Scheduling

### gui.impl.lobby.battle_pass.main_view.ProgressionPresenter._ProgressionPresenter__openCollection

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.battle_pass.main_view.ProgressionPresenter"
}

**Additional Topics:** Battle Logic, Equipment and Consumables, Progression and Economy

### gui.impl.lobby.battle_pass.main_view.ProgressionPresenter._ProgressionPresenter__resetBuyAnimation

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, *args, **kwargs)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.battle_pass.main_view.ProgressionPresenter"
}

**Additional Topics:** Animation, Battle Logic, Equipment and Consumables, Progression and Economy

### gui.impl.lobby.battle_pass.main_view.ProgressionPresenter._ProgressionPresenter__resetLevelAnimations

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, *args, **kwargs)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.battle_pass.main_view.ProgressionPresenter"
}

**Additional Topics:** Animation, Battle Logic, Equipment and Consumables, Progression and Economy

### gui.impl.lobby.battle_pass.main_view.ProgressionPresenter._ProgressionPresenter__resetReplaceRewardAnimations

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, *args, **kwargs)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.battle_pass.main_view.ProgressionPresenter"
}

**Additional Topics:** Progression and Economy, Animation, Battle Logic, Equipment and Consumables

### gui.impl.lobby.battle_pass.main_view.ProgressionPresenter._ProgressionPresenter__resetRewardSelectButtons

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, model, fromLevel)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.battle_pass.main_view.ProgressionPresenter"
}

**Additional Topics:** Progression and Economy, Battle Logic, Equipment and Consumables

### gui.impl.lobby.battle_pass.main_view.ProgressionPresenter._ProgressionPresenter__resetRewardsInterval

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.battle_pass.main_view.ProgressionPresenter"
}

**Additional Topics:** Progression and Economy, Battle Logic, Equipment and Consumables

### gui.impl.lobby.battle_pass.main_view.ProgressionPresenter._ProgressionPresenter__setAttachmentSetWidget

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, model, attachmentsSetName)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.battle_pass.main_view.ProgressionPresenter"
}

### gui.impl.lobby.battle_pass.main_view.ProgressionPresenter._ProgressionPresenter__setAwards

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, model)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.battle_pass.main_view.ProgressionPresenter"
}

**Additional Topics:** Battle Logic, Equipment and Consumables, Progression and Economy

### gui.impl.lobby.battle_pass.main_view.ProgressionPresenter._ProgressionPresenter__setBattlePassIntroShown

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.battle_pass.main_view.ProgressionPresenter"
}

**Additional Topics:** Battle Logic, Equipment and Consumables, Progression and Economy

### gui.impl.lobby.battle_pass.main_view.ProgressionPresenter._ProgressionPresenter__setCharacterModel

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, model, character)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.battle_pass.main_view.ProgressionPresenter"
}

**Additional Topics:** Battle Logic, Battle Modes and Scenarios, Equipment and Consumables, Progression and Economy

### gui.impl.lobby.battle_pass.main_view.ProgressionPresenter._ProgressionPresenter__setCharacterWidget

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.battle_pass.main_view.ProgressionPresenter"
}

### gui.impl.lobby.battle_pass.main_view.ProgressionPresenter._ProgressionPresenter__setExpirations

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, *args, **kwargs)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.battle_pass.main_view.ProgressionPresenter"
}

**Additional Topics:** Battle Logic, Equipment and Consumables, Progression and Economy

### gui.impl.lobby.battle_pass.main_view.ProgressionPresenter._ProgressionPresenter__setFinalRewardsWidget

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, model)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.battle_pass.main_view.ProgressionPresenter"
}

**Additional Topics:** Progression and Economy

### gui.impl.lobby.battle_pass.main_view.ProgressionPresenter._ProgressionPresenter__setProgressiveStyleWidget

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, model)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.battle_pass.main_view.ProgressionPresenter"
}

### gui.impl.lobby.battle_pass.main_view.ProgressionPresenter._ProgressionPresenter__setRewardTypes

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, model)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.battle_pass.main_view.ProgressionPresenter"
}

**Additional Topics:** Progression and Economy, Battle Logic, Equipment and Consumables

### gui.impl.lobby.battle_pass.main_view.ProgressionPresenter._ProgressionPresenter__setShowBuyAnimations

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, *args, **kwargs)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.battle_pass.main_view.ProgressionPresenter"
}

**Additional Topics:** Animation, Battle Logic, Equipment and Consumables, Progression and Economy

### gui.impl.lobby.battle_pass.main_view.ProgressionPresenter._ProgressionPresenter__setStyleTaken

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, model)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.battle_pass.main_view.ProgressionPresenter"
}

**Additional Topics:** Battle Logic, Vehicle Customization, Equipment and Consumables, Progression and Economy

### gui.impl.lobby.battle_pass.main_view.ProgressionPresenter._ProgressionPresenter__setStyleWidget

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, model, style)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.battle_pass.main_view.ProgressionPresenter"
}

### gui.impl.lobby.battle_pass.main_view.ProgressionPresenter._ProgressionPresenter__showCoinsShop

- Type: method
- Evidence Levels: CONFIRMED
- Signature: ()

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.battle_pass.main_view.ProgressionPresenter"
}

**Additional Topics:** Battle Logic, Equipment and Consumables, Progression and Economy, Store and Purchases

### gui.impl.lobby.battle_pass.main_view.ProgressionPresenter._ProgressionPresenter__showPointsShop

- Type: method
- Evidence Levels: CONFIRMED
- Signature: ()

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.battle_pass.main_view.ProgressionPresenter"
}

**Additional Topics:** Battle Logic, Equipment and Consumables, Progression and Economy, Store and Purchases

### gui.impl.lobby.battle_pass.main_view.ProgressionPresenter._ProgressionPresenter__showTankmen

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.battle_pass.main_view.ProgressionPresenter"
}

**Additional Topics:** Battle Logic, Equipment and Consumables, Progression and Economy, Vehicles

### gui.impl.lobby.battle_pass.main_view.ProgressionPresenter._ProgressionPresenter__showTickets

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.battle_pass.main_view.ProgressionPresenter"
}

**Additional Topics:** Battle Logic, Equipment and Consumables, Progression and Economy, Timers and Scheduling

### gui.impl.lobby.battle_pass.main_view.ProgressionPresenter._ProgressionPresenter__stopVoiceovers

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.battle_pass.main_view.ProgressionPresenter"
}

**Additional Topics:** Sound and Audio, Battle Logic, Equipment and Consumables, Progression and Economy

### gui.impl.lobby.battle_pass.main_view.ProgressionPresenter._ProgressionPresenter__takeAllRewards

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.battle_pass.main_view.ProgressionPresenter"
}

**Additional Topics:** Progression and Economy, Battle Logic, Equipment and Consumables

### gui.impl.lobby.battle_pass.main_view.ProgressionPresenter._ProgressionPresenter__updateActionType

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, *_)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.battle_pass.main_view.ProgressionPresenter"
}

**Additional Topics:** Battle Logic, Equipment and Consumables, Progression and Economy

### gui.impl.lobby.battle_pass.main_view.ProgressionPresenter._ProgressionPresenter__updateBalance

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, *args, **kwargs)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.battle_pass.main_view.ProgressionPresenter"
}

**Additional Topics:** Battle Logic, Equipment and Consumables, Progression and Economy

### gui.impl.lobby.battle_pass.main_view.ProgressionPresenter._ProgressionPresenter__updateData

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, *args, **kwargs)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.battle_pass.main_view.ProgressionPresenter"
}

**Additional Topics:** Battle Logic, Equipment and Consumables, Progression and Economy

### gui.impl.lobby.battle_pass.main_view.ProgressionPresenter._ProgressionPresenter__updateLevelState

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, model)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.battle_pass.main_view.ProgressionPresenter"
}

**Additional Topics:** Battle Logic, Equipment and Consumables, Progression and Economy

### gui.impl.lobby.battle_pass.main_view.ProgressionPresenter._ProgressionPresenter__updateProgressData

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, *args, **kwargs)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.battle_pass.main_view.ProgressionPresenter"
}

**Additional Topics:** Battle Logic, Equipment and Consumables, Progression and Economy

### gui.impl.lobby.battle_pass.main_view.ProgressionPresenter._ProgressionPresenter__updateRewardSelectButton

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, *args, **kwargs)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.battle_pass.main_view.ProgressionPresenter"
}

**Additional Topics:** Progression and Economy, Battle Logic, Equipment and Consumables

### gui.impl.lobby.battle_pass.main_view.ProgressionPresenter._ProgressionPresenter__updateRewardSelectButtons

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, *args, **kwargs)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.battle_pass.main_view.ProgressionPresenter"
}

**Additional Topics:** Progression and Economy, Battle Logic, Equipment and Consumables

### gui.impl.lobby.battle_pass.main_view.ProgressionPresenter._ProgressionPresenter__updateWalletAvailability

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, *args, **kwargs)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.battle_pass.main_view.ProgressionPresenter"
}

**Additional Topics:** Battle Logic, Equipment and Consumables, Progression and Economy

### gui.impl.lobby.battle_pass.main_view.ProgressionPresenter._finalize

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.battle_pass.main_view.ProgressionPresenter"
}

**Additional Topics:** Battle Logic, Equipment and Consumables, Progression and Economy

### gui.impl.lobby.battle_pass.main_view.ProgressionPresenter._getCallbacks

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.battle_pass.main_view.ProgressionPresenter"
}

**Additional Topics:** Battle Logic, Client-Server Communication, Equipment and Consumables, Events and Handlers

### gui.impl.lobby.battle_pass.main_view.ProgressionPresenter._getEvents

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.battle_pass.main_view.ProgressionPresenter"
}

**Additional Topics:** Battle Logic, Equipment and Consumables, Events and Handlers, Progression and Economy

### gui.impl.lobby.battle_pass.main_view.ProgressionPresenter._getListeners

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.battle_pass.main_view.ProgressionPresenter"
}

**Additional Topics:** Battle Logic, Equipment and Consumables, Events and Handlers, Progression and Economy

### gui.impl.lobby.battle_pass.main_view.ProgressionPresenter._onLoaded

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, *args, **kwargs)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.battle_pass.main_view.ProgressionPresenter"
}

**Additional Topics:** Battle Logic, Equipment and Consumables, Progression and Economy

### gui.impl.lobby.battle_pass.main_view.ProgressionPresenter._onLoading

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, *args, **kwargs)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.battle_pass.main_view.ProgressionPresenter"
}

**Additional Topics:** Battle Logic, Equipment and Consumables, Progression and Economy

### gui.impl.lobby.battle_pass.main_view.ProgressionPresenter.activate

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.battle_pass.main_view.ProgressionPresenter"
}

**Additional Topics:** Battle Logic, Equipment and Consumables, Progression and Economy

### gui.impl.lobby.battle_pass.main_view.ProgressionPresenter.deactivate

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.battle_pass.main_view.ProgressionPresenter"
}

**Additional Topics:** Battle Logic, Equipment and Consumables, Progression and Economy

### gui.impl.lobby.battle_pass.main_view.ProgressionPresenter.getTooltipData

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, event)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.battle_pass.main_view.ProgressionPresenter"
}

**Additional Topics:** Battle Logic, Equipment and Consumables, Progression and Economy

### gui.impl.lobby.battle_pass.main_view.ProgressionPresenter.onExtraChapterExpired

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.battle_pass.main_view.ProgressionPresenter"
}

**Additional Topics:** Battle Logic, Equipment and Consumables, Progression and Economy

### gui.impl.lobby.battle_pass.main_view.ProgressionPresenter.updateInitialData

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, **kwargs)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.battle_pass.main_view.ProgressionPresenter"
}

**Additional Topics:** Battle Logic, Equipment and Consumables, Progression and Economy

### gui.impl.lobby.battle_pass.main_view.ProgressionPresenter.viewModel

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.impl.lobby.battle_pass.main_view.ProgressionPresenter"
}

**Additional Topics:** Battle Logic, Battle Modes and Scenarios, Equipment and Consumables, Progression and Economy

### gui.impl.lobby.battle_pass.main_view.R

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

### gui.impl.lobby.battle_pass.main_view.StateEvent

- Type: class
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "attribute_count": 7, 
  "attribute_names": [
    "_StateEvent__arguments", 
    "getArgument"
  ], 
  "bases": [
    "__builtin__.object"
  ]
}

**Additional Topics:** Battle Logic, Equipment and Consumables, Events and Handlers

### gui.impl.lobby.battle_pass.main_view.StateEvent.getArgument

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.battle_pass.main_view.StateEvent"
}

**Additional Topics:** Battle Logic, Equipment and Consumables, Events and Handlers

### gui.impl.lobby.battle_pass.main_view.SubstateRouter

- Type: class
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "attribute_count": 9, 
  "attribute_names": [
    "fini", 
    "init", 
    "isObservingState", 
    "onEnterState"
  ], 
  "bases": [
    "frameworks_common.state_machine.observers.BaseStateObserver"
  ]
}

**Additional Topics:** Battle Logic, Equipment and Consumables

### gui.impl.lobby.battle_pass.main_view.SubstateRouter.fini

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.battle_pass.main_view.SubstateRouter"
}

**Additional Topics:** Battle Logic, Equipment and Consumables

### gui.impl.lobby.battle_pass.main_view.SubstateRouter.init

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.battle_pass.main_view.SubstateRouter"
}

**Additional Topics:** Battle Logic, Equipment and Consumables

### gui.impl.lobby.battle_pass.main_view.SubstateRouter.isObservingState

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, state)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.battle_pass.main_view.SubstateRouter"
}

**Additional Topics:** Battle Logic, Equipment and Consumables

### gui.impl.lobby.battle_pass.main_view.SubstateRouter.onEnterState

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, state, event)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.battle_pass.main_view.SubstateRouter"
}

**Additional Topics:** Battle Logic, Equipment and Consumables

### gui.impl.lobby.battle_pass.main_view.TYPE_CHECKING

- Type: constant
- Evidence Levels: CONFIRMED

**Representation:**

False

**Attributes and Metadata (JSON):**

{
  "value_type": "__builtin__.bool"
}

**Additional Topics:** Battle Logic, Equipment and Consumables

### gui.impl.lobby.battle_pass.main_view.TankmenVoiceoverPresenter

- Type: class
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "attribute_count": 33, 
  "attribute_names": [
    "_TankmenVoiceoverPresenter__activateSounds", 
    "_TankmenVoiceoverPresenter__battlePass", 
    "_TankmenVoiceoverPresenter__deactivateSounds", 
    "_TankmenVoiceoverPresenter__fillModel", 
    "_TankmenVoiceoverPresenter__fillTankmanModel", 
    "_TankmenVoiceoverPresenter__fillTankmen", 
    "_TankmenVoiceoverPresenter__fillTankmenProgressionInfo", 
    "_TankmenVoiceoverPresenter__fillTankmenStateForModel", 
    "_TankmenVoiceoverPresenter__getCount", 
    "_TankmenVoiceoverPresenter__getStateForProgressionTankmanModel", 
    "_TankmenVoiceoverPresenter__getStateForShopTankmanModel", 
    "_TankmenVoiceoverPresenter__getTankmanInfo", 
    "_TankmenVoiceoverPresenter__getTankmenByPriority", 
    "_TankmenVoiceoverPresenter__getTankmenForView", 
    "_TankmenVoiceoverPresenter__onBattlePassChange", 
    "_TankmenVoiceoverPresenter__showShop", 
    "_abc_cache", 
    "_abc_negative_cache", 
    "_abc_negative_cache_version", 
    "_abc_registry", 
    "_finalize", 
    "_getEvents", 
    "_getStopSound", 
    "_onLoading", 
    "activate", 
    "createToolTipContent", 
    "deactivate", 
    "updateInitialData", 
    "viewModel"
  ], 
  "bases": [
    "gui.impl.pub.view_component.ViewComponent"
  ]
}

**Additional Topics:** Sound and Audio, Battle Logic, Equipment and Consumables, Vehicles

### gui.impl.lobby.battle_pass.main_view.TankmenVoiceoverPresenter._TankmenVoiceoverPresenter__deactivateSounds

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.battle_pass.main_view.TankmenVoiceoverPresenter"
}

**Additional Topics:** Sound and Audio, Battle Logic, Equipment and Consumables, Vehicles

### gui.impl.lobby.battle_pass.main_view.TankmenVoiceoverPresenter._TankmenVoiceoverPresenter__getCount

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, tankman)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.battle_pass.main_view.TankmenVoiceoverPresenter"
}

**Additional Topics:** Sound and Audio, Battle Logic, Equipment and Consumables, Vehicles

### gui.impl.lobby.battle_pass.main_view.TankmenVoiceoverPresenter._finalize

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.battle_pass.main_view.TankmenVoiceoverPresenter"
}

**Additional Topics:** Sound and Audio, Battle Logic, Equipment and Consumables, Vehicles

### gui.impl.lobby.battle_pass.main_view.TankmenVoiceoverPresenter.activate

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.battle_pass.main_view.TankmenVoiceoverPresenter"
}

**Additional Topics:** Sound and Audio, Battle Logic, Equipment and Consumables, Vehicles

### gui.impl.lobby.battle_pass.main_view.ViewComponent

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

### gui.impl.lobby.battle_pass.main_view.ViewComponent._ViewComponent__constructChildFromFactory

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, resId, *args, **kwargs)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.battle_pass.main_view.ViewComponent"
}

### gui.impl.lobby.battle_pass.main_view.ViewComponent._ViewComponent__onChildEnabledChanged

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, uid)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.battle_pass.main_view.ViewComponent"
}

### gui.impl.lobby.battle_pass.main_view.ViewComponent._constructChild

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.battle_pass.main_view.ViewComponent"
}

### gui.impl.lobby.battle_pass.main_view.ViewComponent._finalize

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.battle_pass.main_view.ViewComponent"
}

### gui.impl.lobby.battle_pass.main_view.ViewComponent._getChild

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, posId)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.battle_pass.main_view.ViewComponent"
}

### gui.impl.lobby.battle_pass.main_view.ViewComponent._getChildComponents

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.battle_pass.main_view.ViewComponent"
}

### gui.impl.lobby.battle_pass.main_view.ViewComponent._getRoot

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.battle_pass.main_view.ViewComponent"
}

### gui.impl.lobby.battle_pass.main_view.ViewComponent._initChildren

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.battle_pass.main_view.ViewComponent"
}

### gui.impl.lobby.battle_pass.main_view.ViewComponent._onLoading

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, *args, **kwargs)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.battle_pass.main_view.ViewComponent"
}

### gui.impl.lobby.battle_pass.main_view.ViewComponent._prepareChild

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, uid, child)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.battle_pass.main_view.ViewComponent"
}

### gui.impl.lobby.battle_pass.main_view.ViewComponent._prepareChildren

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.battle_pass.main_view.ViewComponent"
}

### gui.impl.lobby.battle_pass.main_view.ViewComponent._registerChild

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, posId, child)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.battle_pass.main_view.ViewComponent"
}

### gui.impl.lobby.battle_pass.main_view.ViewComponent._removeChildren

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.battle_pass.main_view.ViewComponent"
}

### gui.impl.lobby.battle_pass.main_view.ViewComponent._setChild

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, posId, child)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.battle_pass.main_view.ViewComponent"
}

### gui.impl.lobby.battle_pass.main_view.ViewComponent._unregisterChild

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, uid, destroy)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.battle_pass.main_view.ViewComponent"
}

### gui.impl.lobby.battle_pass.main_view.ViewComponent.dependencies

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.impl.lobby.battle_pass.main_view.ViewComponent"
}

### gui.impl.lobby.battle_pass.main_view.ViewComponent.dependents

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.impl.lobby.battle_pass.main_view.ViewComponent"
}

### gui.impl.lobby.battle_pass.main_view.ViewComponent.getChildByPosId

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, posId)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.battle_pass.main_view.ViewComponent"
}

### gui.impl.lobby.battle_pass.main_view.ViewComponent.isEnabled

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.battle_pass.main_view.ViewComponent"
}

### gui.impl.lobby.battle_pass.main_view.ViewComponent.prepare

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.battle_pass.main_view.ViewComponent"
}

### gui.impl.lobby.battle_pass.main_view.ViewComponent.setEnabled

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, value)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.battle_pass.main_view.ViewComponent"
}

### gui.impl.lobby.battle_pass.main_view.WindowFlags

- Type: class
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "attribute_count": 22, 
  "attribute_names": [
    "APP_MODAL", 
    "CONTEXT_MENU", 
    "DIALOG", 
    "DROP_DOWN", 
    "GLOBAL_WINDOW", 
    "MAIN_WINDOW", 
    "POP_OVER", 
    "SERVICE_WINDOW", 
    "SURFACE", 
    "TOOLTIP", 
    "UNDEFINED", 
    "WAITING", 
    "WINDOW", 
    "WINDOW_FULLSCREEN", 
    "WINDOW_MAXIMIZED", 
    "WINDOW_MINIMIZED", 
    "WINDOW_MODAL", 
    "WINDOW_MODALITY_MASK", 
    "WINDOW_STATE_MASK", 
    "WINDOW_TYPE_MASK"
  ], 
  "bases": [
    "shared_utils.CONST_CONTAINER"
  ]
}

### gui.impl.lobby.battle_pass.main_view.WindowImpl

- Type: class
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "attribute_count": 14, 
  "attribute_names": [
    "_onClosed", 
    "_onDecoratorReady", 
    "_onDecoratorReleased", 
    "_onMinimize", 
    "area", 
    "cascade", 
    "center", 
    "gui", 
    "move", 
    "windowModel"
  ], 
  "bases": [
    "frameworks.wulf.windows_system.window.Window"
  ]
}

### gui.impl.lobby.battle_pass.main_view.WindowImpl._onClosed

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.battle_pass.main_view.WindowImpl"
}

### gui.impl.lobby.battle_pass.main_view.WindowImpl._onDecoratorReady

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.battle_pass.main_view.WindowImpl"
}

### gui.impl.lobby.battle_pass.main_view.WindowImpl._onDecoratorReleased

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.battle_pass.main_view.WindowImpl"
}

### gui.impl.lobby.battle_pass.main_view.WindowImpl._onMinimize

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.battle_pass.main_view.WindowImpl"
}

### gui.impl.lobby.battle_pass.main_view.WindowImpl.area

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.impl.lobby.battle_pass.main_view.WindowImpl"
}

### gui.impl.lobby.battle_pass.main_view.WindowImpl.cascade

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.battle_pass.main_view.WindowImpl"
}

### gui.impl.lobby.battle_pass.main_view.WindowImpl.center

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.battle_pass.main_view.WindowImpl"
}

### gui.impl.lobby.battle_pass.main_view.WindowImpl.move

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.battle_pass.main_view.WindowImpl"
}

### gui.impl.lobby.battle_pass.main_view.WindowImpl.windowModel

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.impl.lobby.battle_pass.main_view.WindowImpl"
}

### gui.impl.lobby.battle_pass.main_view._BP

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

### gui.impl.lobby.battle_pass.main_view._BattlePassStatesObserver

- Type: class
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "attribute_count": 8, 
  "attribute_names": [
    "clear", 
    "isObservingState", 
    "onEnterState"
  ], 
  "bases": [
    "frameworks_common.state_machine.observers.BaseStateObserver"
  ]
}

**Additional Topics:** Battle Logic, Client-Server Communication, Equipment and Consumables, Events and Handlers

### gui.impl.lobby.battle_pass.main_view._BattlePassStatesObserver.clear

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.battle_pass.main_view._BattlePassStatesObserver"
}

**Additional Topics:** Battle Logic, Client-Server Communication, Equipment and Consumables, Events and Handlers

### gui.impl.lobby.battle_pass.main_view._BattlePassStatesObserver.isObservingState

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, state)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.battle_pass.main_view._BattlePassStatesObserver"
}

**Additional Topics:** Battle Logic, Client-Server Communication, Equipment and Consumables, Events and Handlers

### gui.impl.lobby.battle_pass.main_view._BattlePassStatesObserver.onEnterState

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, state, event)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.battle_pass.main_view._BattlePassStatesObserver"
}

**Additional Topics:** Battle Logic, Client-Server Communication, Equipment and Consumables, Events and Handlers

### gui.impl.lobby.battle_pass.main_view._logger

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

### gui.impl.lobby.battle_pass.main_view.createTooltipContentDecorator

- Type: function
- Evidence Levels: CONFIRMED
- Signature: ()

**Attributes and Metadata (JSON):**

{
  "callable": true
}

**Additional Topics:** Battle Logic, Equipment and Consumables, Python API and Object Model

### gui.impl.lobby.battle_pass.main_view.getBattlePassEnterSound

- Type: function
- Evidence Levels: CONFIRMED
- Signature: (*args, **kwargs)

**Attributes and Metadata (JSON):**

{
  "callable": true
}

**Additional Topics:** Sound and Audio, Battle Logic, Equipment and Consumables

### gui.impl.lobby.battle_pass.main_view.getBattlePassExitSound

- Type: function
- Evidence Levels: CONFIRMED
- Signature: (*args, **kwargs)

**Attributes and Metadata (JSON):**

{
  "callable": true
}

**Additional Topics:** Sound and Audio, Battle Logic, Equipment and Consumables

### gui.impl.lobby.battle_pass.main_view.getBattlePassExtraEnterSound

- Type: function
- Evidence Levels: CONFIRMED
- Signature: (chapterID)

**Attributes and Metadata (JSON):**

{
  "callable": true
}

**Additional Topics:** Sound and Audio, Battle Logic, Equipment and Consumables

### gui.impl.lobby.battle_pass.main_view.getBattlePassExtraExitSound

- Type: function
- Evidence Levels: CONFIRMED
- Signature: (chapterID)

**Attributes and Metadata (JSON):**

{
  "callable": true
}

**Additional Topics:** Sound and Audio, Battle Logic, Equipment and Consumables

### gui.impl.lobby.battle_pass.main_view.getChapterForTankmenScreen

- Type: function
- Evidence Levels: CONFIRMED
- Signature: (*args, **kwargs)

**Attributes and Metadata (JSON):**

{
  "callable": true
}

### gui.impl.lobby.battle_pass.main_view.getLobbyStateMachine

- Type: function
- Evidence Levels: CONFIRMED
- Signature: ()

**Attributes and Metadata (JSON):**

{
  "callable": true
}

**Additional Topics:** Battle Logic, Equipment and Consumables

### gui.impl.lobby.battle_pass.main_view.safeCall

- Type: function
- Evidence Levels: CONFIRMED
- Signature: (function, *args, **kwargs)

**Attributes and Metadata (JSON):**

{
  "callable": true
}

**Additional Topics:** Battle Logic, Client-Server Communication, Equipment and Consumables

### gui.impl.lobby.battle_pass.main_view.showHangar

- Type: function
- Evidence Levels: CONFIRMED
- Signature: ()

**Attributes and Metadata (JSON):**

{
  "callable": true
}

**Additional Topics:** Battle Logic, Equipment and Consumables, Hangar and Garage

### gui.impl.lobby.battle_pass.main_view.switchOverlaySoundFilter

- Type: function
- Evidence Levels: CONFIRMED
- Signature: (on=True)

**Attributes and Metadata (JSON):**

{
  "callable": true
}

**Additional Topics:** Sound and Audio, Battle Logic, Equipment and Consumables

## Relationships

- gui.impl.lobby.battle_pass.main_view.SubstateRouter - **INHERITS** -> frameworks_common.state_machine.observers.BaseStateObserver (Runtime class __bases__)
- gui.impl.lobby.battle_pass.main_view.SubstateRouter - **DECLARES_METHOD** -> gui.impl.lobby.battle_pass.main_view.SubstateRouter.fini (Runtime class dictionary)
- gui.impl.lobby.battle_pass.main_view.SubstateRouter - **DECLARES_METHOD** -> gui.impl.lobby.battle_pass.main_view.SubstateRouter.onEnterState (Runtime class dictionary)
- gui.impl.lobby.battle_pass.main_view.SubstateRouter - **DECLARES_METHOD** -> gui.impl.lobby.battle_pass.main_view.SubstateRouter.isObservingState (Runtime class dictionary)
- gui.impl.lobby.battle_pass.main_view.SubstateRouter - **DECLARES_METHOD** -> gui.impl.lobby.battle_pass.main_view.SubstateRouter.init (Runtime class dictionary)
- gui.impl.lobby.battle_pass.main_view._BattlePassStatesObserver - **INHERITS** -> frameworks_common.state_machine.observers.BaseStateObserver (Runtime class __bases__)
- gui.impl.lobby.battle_pass.main_view._BattlePassStatesObserver - **DECLARES_METHOD** -> gui.impl.lobby.battle_pass.main_view._BattlePassStatesObserver.isObservingState (Runtime class dictionary)
- gui.impl.lobby.battle_pass.main_view._BattlePassStatesObserver - **DECLARES_METHOD** -> gui.impl.lobby.battle_pass.main_view._BattlePassStatesObserver.clear (Runtime class dictionary)
- gui.impl.lobby.battle_pass.main_view._BattlePassStatesObserver - **DECLARES_METHOD** -> gui.impl.lobby.battle_pass.main_view._BattlePassStatesObserver.onEnterState (Runtime class dictionary)
- gui.impl.lobby.battle_pass.main_view.IBattlePassController - **INHERITS** -> skeletons.gui.game_control.IGameController (Runtime class __bases__)
- gui.impl.lobby.battle_pass.main_view.IBattlePassController - **DECLARES_METHOD** -> gui.impl.lobby.battle_pass.main_view.IBattlePassController.getVisibleGameModes (Runtime class dictionary)
- gui.impl.lobby.battle_pass.main_view.IBattlePassController - **DECLARES_METHOD** -> gui.impl.lobby.battle_pass.main_view.IBattlePassController.isChooseRewardEnabled (Runtime class dictionary)
- gui.impl.lobby.battle_pass.main_view.IBattlePassController - **DECLARES_METHOD** -> gui.impl.lobby.battle_pass.main_view.IBattlePassController.isDisabled (Runtime class dictionary)
- gui.impl.lobby.battle_pass.main_view.IBattlePassController - **DECLARES_METHOD** -> gui.impl.lobby.battle_pass.main_view.IBattlePassController.isAllMainChaptersBought (Runtime class dictionary)
- gui.impl.lobby.battle_pass.main_view.IBattlePassController - **DECLARES_METHOD** -> gui.impl.lobby.battle_pass.main_view.IBattlePassController.getExtraChapterIDs (Runtime class dictionary)
- gui.impl.lobby.battle_pass.main_view.IBattlePassController - **DECLARES_METHOD** -> gui.impl.lobby.battle_pass.main_view.IBattlePassController.getMainChapterIDs (Runtime class dictionary)
- gui.impl.lobby.battle_pass.main_view.IBattlePassController - **DECLARES_METHOD** -> gui.impl.lobby.battle_pass.main_view.IBattlePassController.hasExtra (Runtime class dictionary)
- gui.impl.lobby.battle_pass.main_view.IBattlePassController - **DECLARES_METHOD** -> gui.impl.lobby.battle_pass.main_view.IBattlePassController.getCurrentLevel (Runtime class dictionary)
- gui.impl.lobby.battle_pass.main_view.IBattlePassController - **DECLARES_METHOD** -> gui.impl.lobby.battle_pass.main_view.IBattlePassController.getSeasonID (Runtime class dictionary)
- gui.impl.lobby.battle_pass.main_view.IBattlePassController - **DECLARES_METHOD** -> gui.impl.lobby.battle_pass.main_view.IBattlePassController.getBattlePassCost (Runtime class dictionary)
- gui.impl.lobby.battle_pass.main_view.IBattlePassController - **DECLARES_METHOD** -> gui.impl.lobby.battle_pass.main_view.IBattlePassController.isVoicedTankman (Runtime class dictionary)
- gui.impl.lobby.battle_pass.main_view.IBattlePassController - **DECLARES_METHOD** -> gui.impl.lobby.battle_pass.main_view.IBattlePassController.isGameModeEnabled (Runtime class dictionary)
- gui.impl.lobby.battle_pass.main_view.IBattlePassController - **DECLARES_METHOD** -> gui.impl.lobby.battle_pass.main_view.IBattlePassController.getFinalOfferTime (Runtime class dictionary)
- gui.impl.lobby.battle_pass.main_view.IBattlePassController - **DECLARES_METHOD** -> gui.impl.lobby.battle_pass.main_view.IBattlePassController.getChapterIDs (Runtime class dictionary)
- gui.impl.lobby.battle_pass.main_view.IBattlePassController - **DECLARES_METHOD** -> gui.impl.lobby.battle_pass.main_view.IBattlePassController.getChapterRemainingTime (Runtime class dictionary)
- gui.impl.lobby.battle_pass.main_view.IBattlePassController - **DECLARES_METHOD** -> gui.impl.lobby.battle_pass.main_view.IBattlePassController.isEnabled (Runtime class dictionary)
- gui.impl.lobby.battle_pass.main_view.IBattlePassController - **DECLARES_METHOD** -> gui.impl.lobby.battle_pass.main_view.IBattlePassController.takeRewardForLevel (Runtime class dictionary)
- gui.impl.lobby.battle_pass.main_view.IBattlePassController - **DECLARES_METHOD** -> gui.impl.lobby.battle_pass.main_view.IBattlePassController.getSeasonStartTime (Runtime class dictionary)
- gui.impl.lobby.battle_pass.main_view.IBattlePassController - **DECLARES_METHOD** -> gui.impl.lobby.battle_pass.main_view.IBattlePassController.activateChapter (Runtime class dictionary)
- gui.impl.lobby.battle_pass.main_view.IBattlePassController - **DECLARES_METHOD** -> gui.impl.lobby.battle_pass.main_view.IBattlePassController.getStylesConfig (Runtime class dictionary)
- gui.impl.lobby.battle_pass.main_view.IBattlePassController - **DECLARES_METHOD** -> gui.impl.lobby.battle_pass.main_view.IBattlePassController.isSeasonFinished (Runtime class dictionary)
- gui.impl.lobby.battle_pass.main_view.IBattlePassController - **DECLARES_METHOD** -> gui.impl.lobby.battle_pass.main_view.IBattlePassController.getTankmenScreens (Runtime class dictionary)
- gui.impl.lobby.battle_pass.main_view.IBattlePassController - **DECLARES_METHOD** -> gui.impl.lobby.battle_pass.main_view.IBattlePassController.getHolidayChapterID (Runtime class dictionary)
- gui.impl.lobby.battle_pass.main_view.IBattlePassController - **DECLARES_METHOD** -> gui.impl.lobby.battle_pass.main_view.IBattlePassController.getMaxLevelInChapter (Runtime class dictionary)
- gui.impl.lobby.battle_pass.main_view.IBattlePassController - **DECLARES_METHOD** -> gui.impl.lobby.battle_pass.main_view.IBattlePassController.getLevelByPoints (Runtime class dictionary)
- gui.impl.lobby.battle_pass.main_view.IBattlePassController - **DECLARES_METHOD** -> gui.impl.lobby.battle_pass.main_view.IBattlePassController.isProgressionOnVehiclePossible (Runtime class dictionary)
- gui.impl.lobby.battle_pass.main_view.IBattlePassController - **DECLARES_METHOD** -> gui.impl.lobby.battle_pass.main_view.IBattlePassController.getSpecialVehicleCapBonus (Runtime class dictionary)
- gui.impl.lobby.battle_pass.main_view.IBattlePassController - **DECLARES_METHOD** -> gui.impl.lobby.battle_pass.main_view.IBattlePassController.getPointsInChapter (Runtime class dictionary)
- gui.impl.lobby.battle_pass.main_view.IBattlePassController - **DECLARES_METHOD** -> gui.impl.lobby.battle_pass.main_view.IBattlePassController.getTankmenEntitlements (Runtime class dictionary)
- gui.impl.lobby.battle_pass.main_view.IBattlePassController - **DECLARES_METHOD** -> gui.impl.lobby.battle_pass.main_view.IBattlePassController.getRegularChapterIDs (Runtime class dictionary)
- gui.impl.lobby.battle_pass.main_view.IBattlePassController - **DECLARES_METHOD** -> gui.impl.lobby.battle_pass.main_view.IBattlePassController.getRewardLogic (Runtime class dictionary)
- gui.impl.lobby.battle_pass.main_view.IBattlePassController - **DECLARES_METHOD** -> gui.impl.lobby.battle_pass.main_view.IBattlePassController.getChapterState (Runtime class dictionary)
- gui.impl.lobby.battle_pass.main_view.IBattlePassController - **DECLARES_METHOD** -> gui.impl.lobby.battle_pass.main_view.IBattlePassController.getPackedAwardsInterval (Runtime class dictionary)
- gui.impl.lobby.battle_pass.main_view.IBattlePassController - **DECLARES_METHOD** -> gui.impl.lobby.battle_pass.main_view.IBattlePassController.takeAllRewards (Runtime class dictionary)
- gui.impl.lobby.battle_pass.main_view.IBattlePassController - **DECLARES_METHOD** -> gui.impl.lobby.battle_pass.main_view.IBattlePassController.isChapterCompleted (Runtime class dictionary)
- gui.impl.lobby.battle_pass.main_view.IBattlePassController - **DECLARES_METHOD** -> gui.impl.lobby.battle_pass.main_view.IBattlePassController.getFreeFinalRewardTypes (Runtime class dictionary)
- gui.impl.lobby.battle_pass.main_view.IBattlePassController - **DECLARES_METHOD** -> gui.impl.lobby.battle_pass.main_view.IBattlePassController.getSeasonFinishTime (Runtime class dictionary)
- gui.impl.lobby.battle_pass.main_view.IBattlePassController - **DECLARES_METHOD** -> gui.impl.lobby.battle_pass.main_view.IBattlePassController.getChapterExpiration (Runtime class dictionary)
- gui.impl.lobby.battle_pass.main_view.IBattlePassController - **DECLARES_METHOD** -> gui.impl.lobby.battle_pass.main_view.IBattlePassController.getCompletedCyclesCount (Runtime class dictionary)
- gui.impl.lobby.battle_pass.main_view.IBattlePassController - **DECLARES_METHOD** -> gui.impl.lobby.battle_pass.main_view.IBattlePassController.getNotChosenRewardsIter (Runtime class dictionary)
- gui.impl.lobby.battle_pass.main_view.IBattlePassController - **DECLARES_METHOD** -> gui.impl.lobby.battle_pass.main_view.IBattlePassController.getLevelsConfig (Runtime class dictionary)
- gui.impl.lobby.battle_pass.main_view.IBattlePassController - **DECLARES_METHOD** -> gui.impl.lobby.battle_pass.main_view.IBattlePassController.isOfferEnabled (Runtime class dictionary)
- gui.impl.lobby.battle_pass.main_view.IBattlePassController - **DECLARES_METHOD** -> gui.impl.lobby.battle_pass.main_view.IBattlePassController.getSeasonNum (Runtime class dictionary)
- gui.impl.lobby.battle_pass.main_view.IBattlePassController - **DECLARES_METHOD** -> gui.impl.lobby.battle_pass.main_view.IBattlePassController.getChapterIndex (Runtime class dictionary)
- gui.impl.lobby.battle_pass.main_view.IBattlePassController - **DECLARES_METHOD** -> gui.impl.lobby.battle_pass.main_view.IBattlePassController.getVehicleProgression (Runtime class dictionary)
- gui.impl.lobby.battle_pass.main_view.IBattlePassController - **DECLARES_METHOD** -> gui.impl.lobby.battle_pass.main_view.IBattlePassController.getPointsDiffForVehicle (Runtime class dictionary)
- gui.impl.lobby.battle_pass.main_view.IBattlePassController - **DECLARES_METHOD** -> gui.impl.lobby.battle_pass.main_view.IBattlePassController.getSupportedArenaBonusTypes (Runtime class dictionary)
- gui.impl.lobby.battle_pass.main_view.IBattlePassController - **DECLARES_METHOD** -> gui.impl.lobby.battle_pass.main_view.IBattlePassController.isPaused (Runtime class dictionary)
- gui.impl.lobby.battle_pass.main_view.IBattlePassController - **DECLARES_METHOD** -> gui.impl.lobby.battle_pass.main_view.IBattlePassController.replaceOfferByReward (Runtime class dictionary)
- gui.impl.lobby.battle_pass.main_view.IBattlePassController - **DECLARES_METHOD** -> gui.impl.lobby.battle_pass.main_view.IBattlePassController.canChooseAnyReward (Runtime class dictionary)
- gui.impl.lobby.battle_pass.main_view.IBattlePassController - **DECLARES_METHOD** -> gui.impl.lobby.battle_pass.main_view.IBattlePassController.getPerBattleRoyalePoints (Runtime class dictionary)
- gui.impl.lobby.battle_pass.main_view.IBattlePassController - **DECLARES_METHOD** -> gui.impl.lobby.battle_pass.main_view.IBattlePassController.getSeasonTimeLeft (Runtime class dictionary)
- gui.impl.lobby.battle_pass.main_view.IBattlePassController - **DECLARES_METHOD** -> gui.impl.lobby.battle_pass.main_view.IBattlePassController.hasMaxPointsOnVehicle (Runtime class dictionary)
- gui.impl.lobby.battle_pass.main_view.IBattlePassController - **DECLARES_METHOD** -> gui.impl.lobby.battle_pass.main_view.IBattlePassController.getFreePoints (Runtime class dictionary)
- gui.impl.lobby.battle_pass.main_view.IBattlePassController - **DECLARES_METHOD** -> gui.impl.lobby.battle_pass.main_view.IBattlePassController.isRareLevel (Runtime class dictionary)
- gui.impl.lobby.battle_pass.main_view.IBattlePassController - **DECLARES_METHOD** -> gui.impl.lobby.battle_pass.main_view.IBattlePassController.getState (Runtime class dictionary)
- gui.impl.lobby.battle_pass.main_view.IBattlePassController - **DECLARES_METHOD** -> gui.impl.lobby.battle_pass.main_view.IBattlePassController.isChapterExists (Runtime class dictionary)
- gui.impl.lobby.battle_pass.main_view.IBattlePassController - **DECLARES_METHOD** -> gui.impl.lobby.battle_pass.main_view.IBattlePassController.getFullChapterPoints (Runtime class dictionary)
- gui.impl.lobby.battle_pass.main_view.IBattlePassController - **DECLARES_METHOD** -> gui.impl.lobby.battle_pass.main_view.IBattlePassController.getLevelProgression (Runtime class dictionary)
- gui.impl.lobby.battle_pass.main_view.IBattlePassController - **DECLARES_METHOD** -> gui.impl.lobby.battle_pass.main_view.IBattlePassController.getProgressionByPoints (Runtime class dictionary)
- gui.impl.lobby.battle_pass.main_view.IBattlePassController - **DECLARES_METHOD** -> gui.impl.lobby.battle_pass.main_view.IBattlePassController.getLevelPoints (Runtime class dictionary)
- gui.impl.lobby.battle_pass.main_view.IBattlePassController - **DECLARES_METHOD** -> gui.impl.lobby.battle_pass.main_view.IBattlePassController.isFinalLevel (Runtime class dictionary)
- gui.impl.lobby.battle_pass.main_view.IBattlePassController - **DECLARES_METHOD** -> gui.impl.lobby.battle_pass.main_view.IBattlePassController.isPostProgressionActive (Runtime class dictionary)
- gui.impl.lobby.battle_pass.main_view.IBattlePassController - **DECLARES_METHOD** -> gui.impl.lobby.battle_pass.main_view.IBattlePassController.getSpecialVehicles (Runtime class dictionary)
- gui.impl.lobby.battle_pass.main_view.IBattlePassController - **DECLARES_METHOD** -> gui.impl.lobby.battle_pass.main_view.IBattlePassController.isSeasonStarted (Runtime class dictionary)
- gui.impl.lobby.battle_pass.main_view.IBattlePassController - **DECLARES_METHOD** -> gui.impl.lobby.battle_pass.main_view.IBattlePassController.getChapterStarterPack (Runtime class dictionary)
- gui.impl.lobby.battle_pass.main_view.IBattlePassController - **DECLARES_METHOD** -> gui.impl.lobby.battle_pass.main_view.IBattlePassController.getChapterConfig (Runtime class dictionary)
- gui.impl.lobby.battle_pass.main_view.IBattlePassController - **DECLARES_METHOD** -> gui.impl.lobby.battle_pass.main_view.IBattlePassController.tankmenCacheUpdate (Runtime class dictionary)
- gui.impl.lobby.battle_pass.main_view.IBattlePassController - **DECLARES_METHOD** -> gui.impl.lobby.battle_pass.main_view.IBattlePassController.getSingleAward (Runtime class dictionary)
- gui.impl.lobby.battle_pass.main_view.IBattlePassController - **DECLARES_METHOD** -> gui.impl.lobby.battle_pass.main_view.IBattlePassController.getCurrentCollectionId (Runtime class dictionary)
- gui.impl.lobby.battle_pass.main_view.IBattlePassController - **DECLARES_METHOD** -> gui.impl.lobby.battle_pass.main_view.IBattlePassController.isCompleted (Runtime class dictionary)
- gui.impl.lobby.battle_pass.main_view.IBattlePassController - **DECLARES_METHOD** -> gui.impl.lobby.battle_pass.main_view.IBattlePassController.isNeedToTakeReward (Runtime class dictionary)
- gui.impl.lobby.battle_pass.main_view.IBattlePassController - **DECLARES_METHOD** -> gui.impl.lobby.battle_pass.main_view.IBattlePassController.getCurrentChapterID (Runtime class dictionary)
- gui.impl.lobby.battle_pass.main_view.IBattlePassController - **DECLARES_METHOD** -> gui.impl.lobby.battle_pass.main_view.IBattlePassController.getChapterLevelInterval (Runtime class dictionary)
- gui.impl.lobby.battle_pass.main_view.IBattlePassController - **DECLARES_METHOD** -> gui.impl.lobby.battle_pass.main_view.IBattlePassController.getCurrentLevelWithPostProgress (Runtime class dictionary)
- gui.impl.lobby.battle_pass.main_view.IBattlePassController - **DECLARES_METHOD** -> gui.impl.lobby.battle_pass.main_view.IBattlePassController.isValidBattleType (Runtime class dictionary)
- gui.impl.lobby.battle_pass.main_view.IBattlePassController - **DECLARES_METHOD** -> gui.impl.lobby.battle_pass.main_view.IBattlePassController.getPostProgressionChapterID (Runtime class dictionary)
- gui.impl.lobby.battle_pass.main_view.IBattlePassController - **DECLARES_METHOD** -> gui.impl.lobby.battle_pass.main_view.IBattlePassController.getVehicleCapBonus (Runtime class dictionary)
- gui.impl.lobby.battle_pass.main_view.IBattlePassController - **DECLARES_METHOD** -> gui.impl.lobby.battle_pass.main_view.IBattlePassController.getFinalOfferTimeLeft (Runtime class dictionary)
- gui.impl.lobby.battle_pass.main_view.IBattlePassController - **DECLARES_METHOD** -> gui.impl.lobby.battle_pass.main_view.IBattlePassController.isHoliday (Runtime class dictionary)
- gui.impl.lobby.battle_pass.main_view.IBattlePassController - **DECLARES_METHOD** -> gui.impl.lobby.battle_pass.main_view.IBattlePassController.isSpecialVehicle (Runtime class dictionary)
- gui.impl.lobby.battle_pass.main_view.IBattlePassController - **DECLARES_METHOD** -> gui.impl.lobby.battle_pass.main_view.IBattlePassController.hasActiveChapter (Runtime class dictionary)
- gui.impl.lobby.battle_pass.main_view.IBattlePassController - **DECLARES_METHOD** -> gui.impl.lobby.battle_pass.main_view.IBattlePassController.isRegularProgressionCompleted (Runtime class dictionary)
- gui.impl.lobby.battle_pass.main_view.IBattlePassController - **DECLARES_METHOD** -> gui.impl.lobby.battle_pass.main_view.IBattlePassController.getNotChosenRewardCount (Runtime class dictionary)
- gui.impl.lobby.battle_pass.main_view.IBattlePassController - **DECLARES_METHOD** -> gui.impl.lobby.battle_pass.main_view.IBattlePassController.hasAnyOfferGiftToken (Runtime class dictionary)
- gui.impl.lobby.battle_pass.main_view.IBattlePassController - **DECLARES_METHOD** -> gui.impl.lobby.battle_pass.main_view.IBattlePassController.isExtraChapter (Runtime class dictionary)
- gui.impl.lobby.battle_pass.main_view.IBattlePassController - **DECLARES_METHOD** -> gui.impl.lobby.battle_pass.main_view.IBattlePassController.getPaidFinalRewardTypes (Runtime class dictionary)
- gui.impl.lobby.battle_pass.main_view.IBattlePassController - **DECLARES_METHOD** -> gui.impl.lobby.battle_pass.main_view.IBattlePassController.isActive (Runtime class dictionary)
- gui.impl.lobby.battle_pass.main_view.IBattlePassController - **DECLARES_METHOD** -> gui.impl.lobby.battle_pass.main_view.IBattlePassController.getChapterStyleProgress (Runtime class dictionary)
- gui.impl.lobby.battle_pass.main_view.IBattlePassController - **DECLARES_METHOD** -> gui.impl.lobby.battle_pass.main_view.IBattlePassController.isBought (Runtime class dictionary)
- gui.impl.lobby.battle_pass.main_view.IBattlePassController - **DECLARES_METHOD** -> gui.impl.lobby.battle_pass.main_view.IBattlePassController.getPerBattlePoints (Runtime class dictionary)
- gui.impl.lobby.battle_pass.main_view.IBattlePassController - **DECLARES_METHOD** -> gui.impl.lobby.battle_pass.main_view.IBattlePassController.isChapterActive (Runtime class dictionary)
- gui.impl.lobby.battle_pass.main_view.IBattlePassController - **DECLARES_METHOD** -> gui.impl.lobby.battle_pass.main_view.IBattlePassController.getTankmenScreenID (Runtime class dictionary)
- gui.impl.lobby.battle_pass.main_view.IBattlePassController - **DECLARES_METHOD** -> gui.impl.lobby.battle_pass.main_view.IBattlePassController.getLevelInChapter (Runtime class dictionary)
- gui.impl.lobby.battle_pass.main_view.IBattlePassController - **DECLARES_METHOD** -> gui.impl.lobby.battle_pass.main_view.IBattlePassController.getSpecialTankmen (Runtime class dictionary)
- gui.impl.lobby.battle_pass.main_view.IBattlePassController - **DECLARES_METHOD** -> gui.impl.lobby.battle_pass.main_view.IBattlePassController.getChapterToTankmenScreen (Runtime class dictionary)
- gui.impl.lobby.battle_pass.main_view.IBattlePassController - **DECLARES_METHOD** -> gui.impl.lobby.battle_pass.main_view.IBattlePassController.isVisible (Runtime class dictionary)
- gui.impl.lobby.battle_pass.main_view.IBattlePassController - **DECLARES_METHOD** -> gui.impl.lobby.battle_pass.main_view.IBattlePassController.getAwardsInterval (Runtime class dictionary)
- gui.impl.lobby.battle_pass.main_view.IBattlePassController - **DECLARES_METHOD** -> gui.impl.lobby.battle_pass.main_view.IBattlePassController.getRewardTypes (Runtime class dictionary)
- gui.impl.lobby.battle_pass.main_view - **IMPORTS** -> frameworks_common.state_machine.visitor (Runtime module namespace reference)
- gui.impl.lobby.battle_pass.main_view.ViewComponent - **INHERITS** -> gui.impl.pub.view_impl.ViewImpl (Runtime class __bases__)
- gui.impl.lobby.battle_pass.main_view.ViewComponent - **DECLARES_METHOD** -> gui.impl.lobby.battle_pass.main_view.ViewComponent.setEnabled (Runtime class dictionary)
- gui.impl.lobby.battle_pass.main_view.ViewComponent - **DECLARES_METHOD** -> gui.impl.lobby.battle_pass.main_view.ViewComponent._ViewComponent__constructChildFromFactory (Runtime class dictionary)
- gui.impl.lobby.battle_pass.main_view.ViewComponent - **DECLARES_METHOD** -> gui.impl.lobby.battle_pass.main_view.ViewComponent._finalize (Runtime class dictionary)
- gui.impl.lobby.battle_pass.main_view.ViewComponent - **DECLARES_METHOD** -> gui.impl.lobby.battle_pass.main_view.ViewComponent._initChildren (Runtime class dictionary)
- gui.impl.lobby.battle_pass.main_view.ViewComponent - **DECLARES_METHOD** -> gui.impl.lobby.battle_pass.main_view.ViewComponent._prepareChild (Runtime class dictionary)
- gui.impl.lobby.battle_pass.main_view.ViewComponent - **DECLARES_PROPERTY** -> gui.impl.lobby.battle_pass.main_view.ViewComponent.dependencies (Runtime property descriptor)
- gui.impl.lobby.battle_pass.main_view.ViewComponent - **DECLARES_METHOD** -> gui.impl.lobby.battle_pass.main_view.ViewComponent.getChildByPosId (Runtime class dictionary)
- gui.impl.lobby.battle_pass.main_view.ViewComponent - **DECLARES_METHOD** -> gui.impl.lobby.battle_pass.main_view.ViewComponent._setChild (Runtime class dictionary)
- gui.impl.lobby.battle_pass.main_view.ViewComponent - **DECLARES_METHOD** -> gui.impl.lobby.battle_pass.main_view.ViewComponent._registerChild (Runtime class dictionary)
- gui.impl.lobby.battle_pass.main_view.ViewComponent - **DECLARES_METHOD** -> gui.impl.lobby.battle_pass.main_view.ViewComponent._constructChild (Runtime class dictionary)
- gui.impl.lobby.battle_pass.main_view.ViewComponent - **DECLARES_METHOD** -> gui.impl.lobby.battle_pass.main_view.ViewComponent.prepare (Runtime class dictionary)
- gui.impl.lobby.battle_pass.main_view.ViewComponent - **DECLARES_METHOD** -> gui.impl.lobby.battle_pass.main_view.ViewComponent._onLoading (Runtime class dictionary)
- gui.impl.lobby.battle_pass.main_view.ViewComponent - **DECLARES_METHOD** -> gui.impl.lobby.battle_pass.main_view.ViewComponent._prepareChildren (Runtime class dictionary)
- gui.impl.lobby.battle_pass.main_view.ViewComponent - **DECLARES_METHOD** -> gui.impl.lobby.battle_pass.main_view.ViewComponent._removeChildren (Runtime class dictionary)
- gui.impl.lobby.battle_pass.main_view.ViewComponent - **DECLARES_METHOD** -> gui.impl.lobby.battle_pass.main_view.ViewComponent._getChildComponents (Runtime class dictionary)
- gui.impl.lobby.battle_pass.main_view.ViewComponent - **DECLARES_METHOD** -> gui.impl.lobby.battle_pass.main_view.ViewComponent._unregisterChild (Runtime class dictionary)
- gui.impl.lobby.battle_pass.main_view.ViewComponent - **DECLARES_METHOD** -> gui.impl.lobby.battle_pass.main_view.ViewComponent._getRoot (Runtime class dictionary)
- gui.impl.lobby.battle_pass.main_view.ViewComponent - **DECLARES_PROPERTY** -> gui.impl.lobby.battle_pass.main_view.ViewComponent.dependents (Runtime property descriptor)
- gui.impl.lobby.battle_pass.main_view.ViewComponent - **DECLARES_METHOD** -> gui.impl.lobby.battle_pass.main_view.ViewComponent._getChild (Runtime class dictionary)
- gui.impl.lobby.battle_pass.main_view.ViewComponent - **DECLARES_METHOD** -> gui.impl.lobby.battle_pass.main_view.ViewComponent.isEnabled (Runtime class dictionary)
- gui.impl.lobby.battle_pass.main_view.ViewComponent - **DECLARES_METHOD** -> gui.impl.lobby.battle_pass.main_view.ViewComponent._ViewComponent__onChildEnabledChanged (Runtime class dictionary)
- gui.impl.lobby.battle_pass.main_view.IRoutableView - **INHERITS** -> __builtin__.object (Runtime class __bases__)
- gui.impl.lobby.battle_pass.main_view.IRoutableView - **DECLARES_METHOD** -> gui.impl.lobby.battle_pass.main_view.IRoutableView.getRouterModel (Runtime class dictionary)
- gui.impl.lobby.battle_pass.main_view.StateEvent - **INHERITS** -> __builtin__.object (Runtime class __bases__)
- gui.impl.lobby.battle_pass.main_view.StateEvent - **DECLARES_METHOD** -> gui.impl.lobby.battle_pass.main_view.StateEvent.getArgument (Runtime class dictionary)
- gui.impl.lobby.battle_pass.main_view.ChapterChoicePresenter - **INHERITS** -> gui.impl.pub.view_component.ViewComponent (Runtime class __bases__)
- gui.impl.lobby.battle_pass.main_view.ChapterChoicePresenter - **DECLARES_METHOD** -> gui.impl.lobby.battle_pass.main_view.ChapterChoicePresenter.activate (Runtime class dictionary)
- gui.impl.lobby.battle_pass.main_view.ChapterChoicePresenter - **DECLARES_METHOD** -> gui.impl.lobby.battle_pass.main_view.ChapterChoicePresenter._ChapterChoicePresenter__showPreview (Runtime class dictionary)
- gui.impl.lobby.battle_pass.main_view.ChapterChoicePresenter - **DECLARES_METHOD** -> gui.impl.lobby.battle_pass.main_view.ChapterChoicePresenter._ChapterChoicePresenter__updateSelectedChapter (Runtime class dictionary)
- gui.impl.lobby.battle_pass.main_view.ChapterChoicePresenter - **DECLARES_PROPERTY** -> gui.impl.lobby.battle_pass.main_view.ChapterChoicePresenter.viewModel (Runtime property descriptor)
- gui.impl.lobby.battle_pass.main_view.ChapterChoicePresenter - **DECLARES_METHOD** -> gui.impl.lobby.battle_pass.main_view.ChapterChoicePresenter.updateInitialData (Runtime class dictionary)
- gui.impl.lobby.battle_pass.main_view.ChapterChoicePresenter - **DECLARES_METHOD** -> gui.impl.lobby.battle_pass.main_view.ChapterChoicePresenter._ChapterChoicePresenter__fillChapterFinalReward (Runtime class dictionary)
- gui.impl.lobby.battle_pass.main_view.ChapterChoicePresenter - **DECLARES_METHOD** -> gui.impl.lobby.battle_pass.main_view.ChapterChoicePresenter._ChapterChoicePresenter__showAboutView (Runtime class dictionary)
- gui.impl.lobby.battle_pass.main_view.ChapterChoicePresenter - **DECLARES_METHOD** -> gui.impl.lobby.battle_pass.main_view.ChapterChoicePresenter._ChapterChoicePresenter__showTankmen (Runtime class dictionary)
- gui.impl.lobby.battle_pass.main_view.ChapterChoicePresenter - **DECLARES_METHOD** -> gui.impl.lobby.battle_pass.main_view.ChapterChoicePresenter._ChapterChoicePresenter__fillVehicle (Runtime class dictionary)
- gui.impl.lobby.battle_pass.main_view.ChapterChoicePresenter - **DECLARES_METHOD** -> gui.impl.lobby.battle_pass.main_view.ChapterChoicePresenter._ChapterChoicePresenter__setExpirations (Runtime class dictionary)
- gui.impl.lobby.battle_pass.main_view.ChapterChoicePresenter - **DECLARES_METHOD** -> gui.impl.lobby.battle_pass.main_view.ChapterChoicePresenter.deactivate (Runtime class dictionary)
- gui.impl.lobby.battle_pass.main_view.ChapterChoicePresenter - **DECLARES_METHOD** -> gui.impl.lobby.battle_pass.main_view.ChapterChoicePresenter._ChapterChoicePresenter__selectChapter (Runtime class dictionary)
- gui.impl.lobby.battle_pass.main_view.ChapterChoicePresenter - **DECLARES_METHOD** -> gui.impl.lobby.battle_pass.main_view.ChapterChoicePresenter._ChapterChoicePresenter__getChapterRewardType (Runtime class dictionary)
- gui.impl.lobby.battle_pass.main_view.ChapterChoicePresenter - **DECLARES_METHOD** -> gui.impl.lobby.battle_pass.main_view.ChapterChoicePresenter._ChapterChoicePresenter__fillFinalVehicle (Runtime class dictionary)
- gui.impl.lobby.battle_pass.main_view.ChapterChoicePresenter - **DECLARES_METHOD** -> gui.impl.lobby.battle_pass.main_view.ChapterChoicePresenter._ChapterChoicePresenter__showPointsInfoView (Runtime class dictionary)
- gui.impl.lobby.battle_pass.main_view.ChapterChoicePresenter - **DECLARES_METHOD** -> gui.impl.lobby.battle_pass.main_view.ChapterChoicePresenter._ChapterChoicePresenter__getChapterRewardsCount (Runtime class dictionary)
- gui.impl.lobby.battle_pass.main_view.ChapterChoicePresenter - **DECLARES_METHOD** -> gui.impl.lobby.battle_pass.main_view.ChapterChoicePresenter._ChapterChoicePresenter__updateBoughtChapters (Runtime class dictionary)
- gui.impl.lobby.battle_pass.main_view.ChapterChoicePresenter - **DECLARES_METHOD** -> gui.impl.lobby.battle_pass.main_view.ChapterChoicePresenter._ChapterChoicePresenter__fillFinalVehicleStyle (Runtime class dictionary)
- gui.impl.lobby.battle_pass.main_view.ChapterChoicePresenter - **DECLARES_METHOD** -> gui.impl.lobby.battle_pass.main_view.ChapterChoicePresenter._ChapterChoicePresenter__fillFinalTankmen (Runtime class dictionary)
- gui.impl.lobby.battle_pass.main_view.ChapterChoicePresenter - **DECLARES_METHOD** -> gui.impl.lobby.battle_pass.main_view.ChapterChoicePresenter._getEvents (Runtime class dictionary)
- gui.impl.lobby.battle_pass.main_view.ChapterChoicePresenter - **DECLARES_METHOD** -> gui.impl.lobby.battle_pass.main_view.ChapterChoicePresenter._fillModel (Runtime class dictionary)
- gui.impl.lobby.battle_pass.main_view.ChapterChoicePresenter - **DECLARES_METHOD** -> gui.impl.lobby.battle_pass.main_view.ChapterChoicePresenter._ChapterChoicePresenter__fillFinalStyle (Runtime class dictionary)
- gui.impl.lobby.battle_pass.main_view.ChapterChoicePresenter - **DECLARES_METHOD** -> gui.impl.lobby.battle_pass.main_view.ChapterChoicePresenter.onExtraChapterExpired (Runtime class dictionary)
- gui.impl.lobby.battle_pass.main_view.ChapterChoicePresenter - **DECLARES_METHOD** -> gui.impl.lobby.battle_pass.main_view.ChapterChoicePresenter._ChapterChoicePresenter__chooseMainChapter (Runtime class dictionary)
- gui.impl.lobby.battle_pass.main_view.ChapterChoicePresenter - **DECLARES_METHOD** -> gui.impl.lobby.battle_pass.main_view.ChapterChoicePresenter._ChapterChoicePresenter__updateChapters (Runtime class dictionary)
- gui.impl.lobby.battle_pass.main_view.ChapterChoicePresenter - **DECLARES_METHOD** -> gui.impl.lobby.battle_pass.main_view.ChapterChoicePresenter._onLoading (Runtime class dictionary)
- gui.impl.lobby.battle_pass.main_view.ChapterChoicePresenter - **DECLARES_METHOD** -> gui.impl.lobby.battle_pass.main_view.ChapterChoicePresenter._ChapterChoicePresenter__fillFinalAttachmentsSet (Runtime class dictionary)
- gui.impl.lobby.battle_pass.main_view.ChapterChoicePresenter - **DECLARES_METHOD** -> gui.impl.lobby.battle_pass.main_view.ChapterChoicePresenter._ChapterChoicePresenter__checkBPState (Runtime class dictionary)
- gui.impl.lobby.battle_pass.main_view.ChapterChoicePresenter - **DECLARES_METHOD** -> gui.impl.lobby.battle_pass.main_view.ChapterChoicePresenter._ChapterChoicePresenter__updateChaptersProgression (Runtime class dictionary)
- gui.impl.lobby.battle_pass.main_view.ChapterChoicePresenter - **DECLARES_METHOD** -> gui.impl.lobby.battle_pass.main_view.ChapterChoicePresenter._ChapterChoicePresenter__onPointsUpdated (Runtime class dictionary)
- gui.impl.lobby.battle_pass.main_view.ChapterChoicePresenter - **DECLARES_METHOD** -> gui.impl.lobby.battle_pass.main_view.ChapterChoicePresenter._ChapterChoicePresenter__updateFreePoints (Runtime class dictionary)
- gui.impl.lobby.battle_pass.main_view.ChapterChoicePresenter - **DECLARES_METHOD** -> gui.impl.lobby.battle_pass.main_view.ChapterChoicePresenter._ChapterChoicePresenter__fillProgression (Runtime class dictionary)
- gui.impl.lobby.battle_pass.main_view.MainViewModel - **INHERITS** -> frameworks.wulf.view.view_model.ViewModel (Runtime class __bases__)
- gui.impl.lobby.battle_pass.main_view.MainViewModel - **DECLARES_METHOD** -> gui.impl.lobby.battle_pass.main_view.MainViewModel.getRouterType (Runtime class dictionary)
- gui.impl.lobby.battle_pass.main_view.MainViewModel - **DECLARES_PROPERTY** -> gui.impl.lobby.battle_pass.main_view.MainViewModel.router (Runtime property descriptor)
- gui.impl.lobby.battle_pass.main_view.MainViewModel - **DECLARES_METHOD** -> gui.impl.lobby.battle_pass.main_view.MainViewModel._initialize (Runtime class dictionary)
- gui.impl.lobby.battle_pass.main_view.WindowImpl - **INHERITS** -> frameworks.wulf.windows_system.window.Window (Runtime class __bases__)
- gui.impl.lobby.battle_pass.main_view.WindowImpl - **DECLARES_METHOD** -> gui.impl.lobby.battle_pass.main_view.WindowImpl._onClosed (Runtime class dictionary)
- gui.impl.lobby.battle_pass.main_view.WindowImpl - **DECLARES_METHOD** -> gui.impl.lobby.battle_pass.main_view.WindowImpl._onMinimize (Runtime class dictionary)
- gui.impl.lobby.battle_pass.main_view.WindowImpl - **DECLARES_METHOD** -> gui.impl.lobby.battle_pass.main_view.WindowImpl.center (Runtime class dictionary)
- gui.impl.lobby.battle_pass.main_view.WindowImpl - **DECLARES_PROPERTY** -> gui.impl.lobby.battle_pass.main_view.WindowImpl.area (Runtime property descriptor)
- gui.impl.lobby.battle_pass.main_view.WindowImpl - **DECLARES_METHOD** -> gui.impl.lobby.battle_pass.main_view.WindowImpl.move (Runtime class dictionary)
- gui.impl.lobby.battle_pass.main_view.WindowImpl - **DECLARES_METHOD** -> gui.impl.lobby.battle_pass.main_view.WindowImpl.cascade (Runtime class dictionary)
- gui.impl.lobby.battle_pass.main_view.WindowImpl - **DECLARES_METHOD** -> gui.impl.lobby.battle_pass.main_view.WindowImpl._onDecoratorReleased (Runtime class dictionary)
- gui.impl.lobby.battle_pass.main_view.WindowImpl - **DECLARES_PROPERTY** -> gui.impl.lobby.battle_pass.main_view.WindowImpl.windowModel (Runtime property descriptor)
- gui.impl.lobby.battle_pass.main_view.WindowImpl - **DECLARES_METHOD** -> gui.impl.lobby.battle_pass.main_view.WindowImpl._onDecoratorReady (Runtime class dictionary)
- gui.impl.lobby.battle_pass.main_view.WindowFlags - **INHERITS** -> shared_utils.CONST_CONTAINER (Runtime class __bases__)
- gui.impl.lobby.battle_pass.main_view.MainView - **INHERITS** -> gui.impl.pub.view_component.ViewComponent (Runtime class __bases__)
- gui.impl.lobby.battle_pass.main_view.MainView - **INHERITS** -> gui.lobby_state_machine.routable_view.IRoutableView (Runtime class __bases__)
- gui.impl.lobby.battle_pass.main_view.MainView - **DECLARES_METHOD** -> gui.impl.lobby.battle_pass.main_view.MainView.getTooltipData (Runtime class dictionary)
- gui.impl.lobby.battle_pass.main_view.MainView - **DECLARES_METHOD** -> gui.impl.lobby.battle_pass.main_view.MainView._finalize (Runtime class dictionary)
- gui.impl.lobby.battle_pass.main_view.MainView - **DECLARES_METHOD** -> gui.impl.lobby.battle_pass.main_view.MainView._MainView__playExitSounds (Runtime class dictionary)
- gui.impl.lobby.battle_pass.main_view.MainView - **DECLARES_PROPERTY** -> gui.impl.lobby.battle_pass.main_view.MainView.viewModel (Runtime property descriptor)
- gui.impl.lobby.battle_pass.main_view.MainView - **DECLARES_METHOD** -> gui.impl.lobby.battle_pass.main_view.MainView._MainView__playEnterSounds (Runtime class dictionary)
- gui.impl.lobby.battle_pass.main_view.MainView - **DECLARES_METHOD** -> gui.impl.lobby.battle_pass.main_view.MainView._MainView__safeCallOnActivePresenter (Runtime class dictionary)
- gui.impl.lobby.battle_pass.main_view.MainView - **DECLARES_METHOD** -> gui.impl.lobby.battle_pass.main_view.MainView._getEvents (Runtime class dictionary)
- gui.impl.lobby.battle_pass.main_view.MainView - **DECLARES_METHOD** -> gui.impl.lobby.battle_pass.main_view.MainView.updateSelectedChapter (Runtime class dictionary)
- gui.impl.lobby.battle_pass.main_view.MainView - **DECLARES_METHOD** -> gui.impl.lobby.battle_pass.main_view.MainView.getRouterModel (Runtime class dictionary)
- gui.impl.lobby.battle_pass.main_view.MainView - **DECLARES_METHOD** -> gui.impl.lobby.battle_pass.main_view.MainView._onLoading (Runtime class dictionary)
- gui.impl.lobby.battle_pass.main_view.MainView - **DECLARES_METHOD** -> gui.impl.lobby.battle_pass.main_view.MainView.createToolTip (Runtime class dictionary)
- gui.impl.lobby.battle_pass.main_view.MainView - **DECLARES_METHOD** -> gui.impl.lobby.battle_pass.main_view.MainView.createToolTipContent (Runtime class dictionary)
- gui.impl.lobby.battle_pass.main_view.MainView - **DECLARES_METHOD** -> gui.impl.lobby.battle_pass.main_view.MainView._MainView__onExtraChapterExpired (Runtime class dictionary)
- gui.impl.lobby.battle_pass.main_view.MainView - **DECLARES_METHOD** -> gui.impl.lobby.battle_pass.main_view.MainView._MainView__isExtraChapterPresenter (Runtime class dictionary)
- gui.impl.lobby.battle_pass.main_view.MainView - **DECLARES_METHOD** -> gui.impl.lobby.battle_pass.main_view.MainView._MainView__onSettingsChanged (Runtime class dictionary)
- gui.impl.lobby.battle_pass.main_view.MainView - **DECLARES_METHOD** -> gui.impl.lobby.battle_pass.main_view.MainView._MainView__playSwitchSounds (Runtime class dictionary)
- gui.impl.lobby.battle_pass.main_view.MainView - **DECLARES_METHOD** -> gui.impl.lobby.battle_pass.main_view.MainView._MainView__switchSubView (Runtime class dictionary)
- gui.impl.lobby.battle_pass.main_view.MainView - **DECLARES_PROPERTY** -> gui.impl.lobby.battle_pass.main_view.MainView.selectedChapter (Runtime property descriptor)
- gui.impl.lobby.battle_pass.main_view.HolidayFinalPresenter - **INHERITS** -> gui.impl.pub.view_component.ViewComponent (Runtime class __bases__)
- gui.impl.lobby.battle_pass.main_view.HolidayFinalPresenter - **DECLARES_METHOD** -> gui.impl.lobby.battle_pass.main_view.HolidayFinalPresenter._getListeners (Runtime class dictionary)
- gui.impl.lobby.battle_pass.main_view.HolidayFinalPresenter - **DECLARES_PROPERTY** -> gui.impl.lobby.battle_pass.main_view.HolidayFinalPresenter.viewModel (Runtime property descriptor)
- gui.impl.lobby.battle_pass.main_view.HolidayFinalPresenter - **DECLARES_METHOD** -> gui.impl.lobby.battle_pass.main_view.HolidayFinalPresenter._finalize (Runtime class dictionary)
- gui.impl.lobby.battle_pass.main_view.HolidayFinalPresenter - **DECLARES_METHOD** -> gui.impl.lobby.battle_pass.main_view.HolidayFinalPresenter._HolidayFinalPresenter__isTankmenReceived (Runtime class dictionary)
- gui.impl.lobby.battle_pass.main_view.HolidayFinalPresenter - **DECLARES_METHOD** -> gui.impl.lobby.battle_pass.main_view.HolidayFinalPresenter._HolidayFinalPresenter__updateDetailRewards (Runtime class dictionary)
- gui.impl.lobby.battle_pass.main_view.HolidayFinalPresenter - **DECLARES_METHOD** -> gui.impl.lobby.battle_pass.main_view.HolidayFinalPresenter.getTooltipData (Runtime class dictionary)
- gui.impl.lobby.battle_pass.main_view.HolidayFinalPresenter - **DECLARES_METHOD** -> gui.impl.lobby.battle_pass.main_view.HolidayFinalPresenter.updateInitialData (Runtime class dictionary)
- gui.impl.lobby.battle_pass.main_view.HolidayFinalPresenter - **DECLARES_METHOD** -> gui.impl.lobby.battle_pass.main_view.HolidayFinalPresenter._HolidayFinalPresenter__updateRewardChoice (Runtime class dictionary)
- gui.impl.lobby.battle_pass.main_view.HolidayFinalPresenter - **DECLARES_METHOD** -> gui.impl.lobby.battle_pass.main_view.HolidayFinalPresenter._HolidayFinalPresenter__showRewards (Runtime class dictionary)
- gui.impl.lobby.battle_pass.main_view.HolidayFinalPresenter - **DECLARES_METHOD** -> gui.impl.lobby.battle_pass.main_view.HolidayFinalPresenter._getEvents (Runtime class dictionary)
- gui.impl.lobby.battle_pass.main_view.HolidayFinalPresenter - **DECLARES_METHOD** -> gui.impl.lobby.battle_pass.main_view.HolidayFinalPresenter._HolidayFinalPresenter__onPreview (Runtime class dictionary)
- gui.impl.lobby.battle_pass.main_view.HolidayFinalPresenter - **DECLARES_METHOD** -> gui.impl.lobby.battle_pass.main_view.HolidayFinalPresenter._HolidayFinalPresenter__showHangar (Runtime class dictionary)
- gui.impl.lobby.battle_pass.main_view.HolidayFinalPresenter - **DECLARES_METHOD** -> gui.impl.lobby.battle_pass.main_view.HolidayFinalPresenter._HolidayFinalPresenter__getFinalRewardType (Runtime class dictionary)
- gui.impl.lobby.battle_pass.main_view.HolidayFinalPresenter - **DECLARES_METHOD** -> gui.impl.lobby.battle_pass.main_view.HolidayFinalPresenter._HolidayFinalPresenter__update (Runtime class dictionary)
- gui.impl.lobby.battle_pass.main_view.HolidayFinalPresenter - **DECLARES_METHOD** -> gui.impl.lobby.battle_pass.main_view.HolidayFinalPresenter._HolidayFinalPresenter__setChapter (Runtime class dictionary)
- gui.impl.lobby.battle_pass.main_view.HolidayFinalPresenter - **DECLARES_METHOD** -> gui.impl.lobby.battle_pass.main_view.HolidayFinalPresenter._onLoading (Runtime class dictionary)
- gui.impl.lobby.battle_pass.main_view.HolidayFinalPresenter - **DECLARES_METHOD** -> gui.impl.lobby.battle_pass.main_view.HolidayFinalPresenter._HolidayFinalPresenter__takeAllRewards (Runtime class dictionary)
- gui.impl.lobby.battle_pass.main_view.HolidayFinalPresenter - **DECLARES_METHOD** -> gui.impl.lobby.battle_pass.main_view.HolidayFinalPresenter._HolidayFinalPresenter__updateState (Runtime class dictionary)
- gui.impl.lobby.battle_pass.main_view.HolidayFinalPresenter - **DECLARES_METHOD** -> gui.impl.lobby.battle_pass.main_view.HolidayFinalPresenter._HolidayFinalPresenter__getRewards (Runtime class dictionary)
- gui.impl.lobby.battle_pass.main_view.HolidayFinalPresenter - **DECLARES_METHOD** -> gui.impl.lobby.battle_pass.main_view.HolidayFinalPresenter._HolidayFinalPresenter__showTankmen (Runtime class dictionary)
- gui.impl.lobby.battle_pass.main_view.HolidayFinalPresenter - **DECLARES_METHOD** -> gui.impl.lobby.battle_pass.main_view.HolidayFinalPresenter._HolidayFinalPresenter__onAwardViewClose (Runtime class dictionary)
- gui.impl.lobby.battle_pass.main_view.HolidayFinalPresenter - **DECLARES_METHOD** -> gui.impl.lobby.battle_pass.main_view.HolidayFinalPresenter._HolidayFinalPresenter__onBattlePassSettingsChanged (Runtime class dictionary)
- gui.impl.lobby.battle_pass.main_view.HolidayFinalPresenter - **DECLARES_METHOD** -> gui.impl.lobby.battle_pass.main_view.HolidayFinalPresenter._HolidayFinalPresenter__fillModel (Runtime class dictionary)
- gui.impl.lobby.battle_pass.main_view.BattlePassWindow - **INHERITS** -> gui.impl.pub.window_impl.WindowImpl (Runtime class __bases__)
- gui.impl.lobby.battle_pass.main_view - **IMPORTS** -> logging (Runtime module namespace reference)
- gui.impl.lobby.battle_pass.main_view - **EXPOSES_RUNTIME_INSTANCE** -> sound_gui_manager.CommonSoundSpaceSettings (Instance found in module global namespace)
- gui.impl.lobby.battle_pass.main_view - **EXPOSES_RUNTIME_INSTANCE** -> BWLogging.BWLogger (Instance found in module global namespace)
- gui.impl.lobby.battle_pass.main_view.ProgressionPresenter - **INHERITS** -> gui.impl.pub.view_component.ViewComponent (Runtime class __bases__)
- gui.impl.lobby.battle_pass.main_view.ProgressionPresenter - **DECLARES_METHOD** -> gui.impl.lobby.battle_pass.main_view.ProgressionPresenter._ProgressionPresenter__setStyleTaken (Runtime class dictionary)
- gui.impl.lobby.battle_pass.main_view.ProgressionPresenter - **DECLARES_METHOD** -> gui.impl.lobby.battle_pass.main_view.ProgressionPresenter._ProgressionPresenter__onBPTalerUpdated (Runtime class dictionary)
- gui.impl.lobby.battle_pass.main_view.ProgressionPresenter - **DECLARES_METHOD** -> gui.impl.lobby.battle_pass.main_view.ProgressionPresenter._ProgressionPresenter__onOpenShopClick (Runtime class dictionary)
- gui.impl.lobby.battle_pass.main_view.ProgressionPresenter - **DECLARES_METHOD** -> gui.impl.lobby.battle_pass.main_view.ProgressionPresenter._getCallbacks (Runtime class dictionary)
- gui.impl.lobby.battle_pass.main_view.ProgressionPresenter - **DECLARES_METHOD** -> gui.impl.lobby.battle_pass.main_view.ProgressionPresenter._ProgressionPresenter__onGoToChapter (Runtime class dictionary)
- gui.impl.lobby.battle_pass.main_view.ProgressionPresenter - **DECLARES_PROPERTY** -> gui.impl.lobby.battle_pass.main_view.ProgressionPresenter.viewModel (Runtime property descriptor)
- gui.impl.lobby.battle_pass.main_view.ProgressionPresenter - **DECLARES_METHOD** -> gui.impl.lobby.battle_pass.main_view.ProgressionPresenter.updateInitialData (Runtime class dictionary)
- gui.impl.lobby.battle_pass.main_view.ProgressionPresenter - **DECLARES_METHOD** -> gui.impl.lobby.battle_pass.main_view.ProgressionPresenter._ProgressionPresenter__onSelectTokenUpdated (Runtime class dictionary)
- gui.impl.lobby.battle_pass.main_view.ProgressionPresenter - **DECLARES_METHOD** -> gui.impl.lobby.battle_pass.main_view.ProgressionPresenter._ProgressionPresenter__onAwardViewClose (Runtime class dictionary)
- gui.impl.lobby.battle_pass.main_view.ProgressionPresenter - **DECLARES_METHOD** -> gui.impl.lobby.battle_pass.main_view.ProgressionPresenter._ProgressionPresenter__onCollectionsUpdated (Runtime class dictionary)
- gui.impl.lobby.battle_pass.main_view.ProgressionPresenter - **DECLARES_METHOD** -> gui.impl.lobby.battle_pass.main_view.ProgressionPresenter.activate (Runtime class dictionary)
- gui.impl.lobby.battle_pass.main_view.ProgressionPresenter - **DECLARES_METHOD** -> gui.impl.lobby.battle_pass.main_view.ProgressionPresenter._ProgressionPresenter__setProgressiveStyleWidget (Runtime class dictionary)
- gui.impl.lobby.battle_pass.main_view.ProgressionPresenter - **DECLARES_METHOD** -> gui.impl.lobby.battle_pass.main_view.ProgressionPresenter._ProgressionPresenter__updateRewardSelectButton (Runtime class dictionary)
- gui.impl.lobby.battle_pass.main_view.ProgressionPresenter - **DECLARES_METHOD** -> gui.impl.lobby.battle_pass.main_view.ProgressionPresenter._ProgressionPresenter__resetRewardsInterval (Runtime class dictionary)
- gui.impl.lobby.battle_pass.main_view.ProgressionPresenter - **DECLARES_METHOD** -> gui.impl.lobby.battle_pass.main_view.ProgressionPresenter._ProgressionPresenter__onTicketsCountUpdated (Runtime class dictionary)
- gui.impl.lobby.battle_pass.main_view.ProgressionPresenter - **DECLARES_METHOD** -> gui.impl.lobby.battle_pass.main_view.ProgressionPresenter.onExtraChapterExpired (Runtime class dictionary)
- gui.impl.lobby.battle_pass.main_view.ProgressionPresenter - **DECLARES_METHOD** -> gui.impl.lobby.battle_pass.main_view.ProgressionPresenter._ProgressionPresenter__openCollection (Runtime class dictionary)
- gui.impl.lobby.battle_pass.main_view.ProgressionPresenter - **DECLARES_METHOD** -> gui.impl.lobby.battle_pass.main_view.ProgressionPresenter._ProgressionPresenter__setBattlePassIntroShown (Runtime class dictionary)
- gui.impl.lobby.battle_pass.main_view.ProgressionPresenter - **DECLARES_METHOD** -> gui.impl.lobby.battle_pass.main_view.ProgressionPresenter._ProgressionPresenter__updateRewardSelectButtons (Runtime class dictionary)
- gui.impl.lobby.battle_pass.main_view.ProgressionPresenter - **DECLARES_METHOD** -> gui.impl.lobby.battle_pass.main_view.ProgressionPresenter._ProgressionPresenter__setAwards (Runtime class dictionary)
- gui.impl.lobby.battle_pass.main_view.ProgressionPresenter - **DECLARES_METHOD** -> gui.impl.lobby.battle_pass.main_view.ProgressionPresenter._ProgressionPresenter__onOffersUpdated (Runtime class dictionary)
- gui.impl.lobby.battle_pass.main_view.ProgressionPresenter - **DECLARES_METHOD** -> gui.impl.lobby.battle_pass.main_view.ProgressionPresenter._ProgressionPresenter__onTakeClick (Runtime class dictionary)
- gui.impl.lobby.battle_pass.main_view.ProgressionPresenter - **DECLARES_METHOD** -> gui.impl.lobby.battle_pass.main_view.ProgressionPresenter._ProgressionPresenter__updateProgressData (Runtime class dictionary)
- gui.impl.lobby.battle_pass.main_view.ProgressionPresenter - **DECLARES_METHOD** -> gui.impl.lobby.battle_pass.main_view.ProgressionPresenter._onLoaded (Runtime class dictionary)
- gui.impl.lobby.battle_pass.main_view.ProgressionPresenter - **DECLARES_METHOD** -> gui.impl.lobby.battle_pass.main_view.ProgressionPresenter.getTooltipData (Runtime class dictionary)
- gui.impl.lobby.battle_pass.main_view.ProgressionPresenter - **DECLARES_METHOD** -> gui.impl.lobby.battle_pass.main_view.ProgressionPresenter._finalize (Runtime class dictionary)
- gui.impl.lobby.battle_pass.main_view.ProgressionPresenter - **DECLARES_METHOD** -> gui.impl.lobby.battle_pass.main_view.ProgressionPresenter._ProgressionPresenter__setStyleWidget (Runtime class dictionary)
- gui.impl.lobby.battle_pass.main_view.ProgressionPresenter - **DECLARES_METHOD** -> gui.impl.lobby.battle_pass.main_view.ProgressionPresenter._ProgressionPresenter__onRewardSelectChange (Runtime class dictionary)
- gui.impl.lobby.battle_pass.main_view.ProgressionPresenter - **DECLARES_METHOD** -> gui.impl.lobby.battle_pass.main_view.ProgressionPresenter._ProgressionPresenter__onTicketsUpdated (Runtime class dictionary)
- gui.impl.lobby.battle_pass.main_view.ProgressionPresenter - **DECLARES_METHOD** -> gui.impl.lobby.battle_pass.main_view.ProgressionPresenter._ProgressionPresenter__setExpirations (Runtime class dictionary)
- gui.impl.lobby.battle_pass.main_view.ProgressionPresenter - **DECLARES_METHOD** -> gui.impl.lobby.battle_pass.main_view.ProgressionPresenter._ProgressionPresenter__showCoinsShop (Runtime class dictionary)
- gui.impl.lobby.battle_pass.main_view.ProgressionPresenter - **DECLARES_METHOD** -> gui.impl.lobby.battle_pass.main_view.ProgressionPresenter._ProgressionPresenter__setRewardTypes (Runtime class dictionary)
- gui.impl.lobby.battle_pass.main_view.ProgressionPresenter - **DECLARES_METHOD** -> gui.impl.lobby.battle_pass.main_view.ProgressionPresenter._ProgressionPresenter__takeAllRewards (Runtime class dictionary)
- gui.impl.lobby.battle_pass.main_view.ProgressionPresenter - **DECLARES_METHOD** -> gui.impl.lobby.battle_pass.main_view.ProgressionPresenter._ProgressionPresenter__onPointsUpdated (Runtime class dictionary)
- gui.impl.lobby.battle_pass.main_view.ProgressionPresenter - **DECLARES_METHOD** -> gui.impl.lobby.battle_pass.main_view.ProgressionPresenter._ProgressionPresenter__resetRewardSelectButtons (Runtime class dictionary)
- gui.impl.lobby.battle_pass.main_view.ProgressionPresenter - **DECLARES_METHOD** -> gui.impl.lobby.battle_pass.main_view.ProgressionPresenter._ProgressionPresenter__updateActionType (Runtime class dictionary)
- gui.impl.lobby.battle_pass.main_view.ProgressionPresenter - **DECLARES_METHOD** -> gui.impl.lobby.battle_pass.main_view.ProgressionPresenter._getListeners (Runtime class dictionary)
- gui.impl.lobby.battle_pass.main_view.ProgressionPresenter - **DECLARES_METHOD** -> gui.impl.lobby.battle_pass.main_view.ProgressionPresenter._ProgressionPresenter__onChapterActivate (Runtime class dictionary)
- gui.impl.lobby.battle_pass.main_view.ProgressionPresenter - **DECLARES_METHOD** -> gui.impl.lobby.battle_pass.main_view.ProgressionPresenter._ProgressionPresenter__onPurchaseLevels (Runtime class dictionary)
- gui.impl.lobby.battle_pass.main_view.ProgressionPresenter - **DECLARES_METHOD** -> gui.impl.lobby.battle_pass.main_view.ProgressionPresenter._ProgressionPresenter__setFinalRewardsWidget (Runtime class dictionary)
- gui.impl.lobby.battle_pass.main_view.ProgressionPresenter - **DECLARES_METHOD** -> gui.impl.lobby.battle_pass.main_view.ProgressionPresenter._ProgressionPresenter__onProgressiveStylePreview (Runtime class dictionary)
- gui.impl.lobby.battle_pass.main_view.ProgressionPresenter - **DECLARES_METHOD** -> gui.impl.lobby.battle_pass.main_view.ProgressionPresenter._ProgressionPresenter__setCharacterWidget (Runtime class dictionary)
- gui.impl.lobby.battle_pass.main_view.ProgressionPresenter - **DECLARES_METHOD** -> gui.impl.lobby.battle_pass.main_view.ProgressionPresenter._ProgressionPresenter__loadUrl (Runtime class dictionary)
- gui.impl.lobby.battle_pass.main_view.ProgressionPresenter - **DECLARES_METHOD** -> gui.impl.lobby.battle_pass.main_view.ProgressionPresenter._ProgressionPresenter__setShowBuyAnimations (Runtime class dictionary)
- gui.impl.lobby.battle_pass.main_view.ProgressionPresenter - **DECLARES_METHOD** -> gui.impl.lobby.battle_pass.main_view.ProgressionPresenter._ProgressionPresenter__getRewardLevelState (Runtime class dictionary)
- gui.impl.lobby.battle_pass.main_view.ProgressionPresenter - **DECLARES_METHOD** -> gui.impl.lobby.battle_pass.main_view.ProgressionPresenter._ProgressionPresenter__updateData (Runtime class dictionary)
- gui.impl.lobby.battle_pass.main_view.ProgressionPresenter - **DECLARES_METHOD** -> gui.impl.lobby.battle_pass.main_view.ProgressionPresenter.deactivate (Runtime class dictionary)
- gui.impl.lobby.battle_pass.main_view.ProgressionPresenter - **DECLARES_METHOD** -> gui.impl.lobby.battle_pass.main_view.ProgressionPresenter._ProgressionPresenter__showPointsShop (Runtime class dictionary)
- gui.impl.lobby.battle_pass.main_view.ProgressionPresenter - **DECLARES_METHOD** -> gui.impl.lobby.battle_pass.main_view.ProgressionPresenter._ProgressionPresenter__onChapterChanged (Runtime class dictionary)
- gui.impl.lobby.battle_pass.main_view.ProgressionPresenter - **DECLARES_METHOD** -> gui.impl.lobby.battle_pass.main_view.ProgressionPresenter._ProgressionPresenter__updateWalletAvailability (Runtime class dictionary)
- gui.impl.lobby.battle_pass.main_view.ProgressionPresenter - **DECLARES_METHOD** -> gui.impl.lobby.battle_pass.main_view.ProgressionPresenter._ProgressionPresenter__showTickets (Runtime class dictionary)
- gui.impl.lobby.battle_pass.main_view.ProgressionPresenter - **DECLARES_METHOD** -> gui.impl.lobby.battle_pass.main_view.ProgressionPresenter._ProgressionPresenter__resetReplaceRewardAnimations (Runtime class dictionary)
- gui.impl.lobby.battle_pass.main_view.ProgressionPresenter - **DECLARES_METHOD** -> gui.impl.lobby.battle_pass.main_view.ProgressionPresenter._ProgressionPresenter__onPointsInfoClick (Runtime class dictionary)
- gui.impl.lobby.battle_pass.main_view.ProgressionPresenter - **DECLARES_METHOD** -> gui.impl.lobby.battle_pass.main_view.ProgressionPresenter._ProgressionPresenter__onStyleBonusPreview (Runtime class dictionary)
- gui.impl.lobby.battle_pass.main_view.ProgressionPresenter - **DECLARES_METHOD** -> gui.impl.lobby.battle_pass.main_view.ProgressionPresenter._ProgressionPresenter__setCharacterModel (Runtime class dictionary)
- gui.impl.lobby.battle_pass.main_view.ProgressionPresenter - **DECLARES_METHOD** -> gui.impl.lobby.battle_pass.main_view.ProgressionPresenter._ProgressionPresenter__showTankmen (Runtime class dictionary)
- gui.impl.lobby.battle_pass.main_view.ProgressionPresenter - **DECLARES_METHOD** -> gui.impl.lobby.battle_pass.main_view.ProgressionPresenter._ProgressionPresenter__onBattlePassSettingsChange (Runtime class dictionary)
- gui.impl.lobby.battle_pass.main_view.ProgressionPresenter - **DECLARES_METHOD** -> gui.impl.lobby.battle_pass.main_view.ProgressionPresenter._ProgressionPresenter__onFinalRewardPreview (Runtime class dictionary)
- gui.impl.lobby.battle_pass.main_view.ProgressionPresenter - **DECLARES_METHOD** -> gui.impl.lobby.battle_pass.main_view.ProgressionPresenter._getEvents (Runtime class dictionary)
- gui.impl.lobby.battle_pass.main_view.ProgressionPresenter - **DECLARES_METHOD** -> gui.impl.lobby.battle_pass.main_view.ProgressionPresenter._ProgressionPresenter__onAboutClick (Runtime class dictionary)
- gui.impl.lobby.battle_pass.main_view.ProgressionPresenter - **DECLARES_METHOD** -> gui.impl.lobby.battle_pass.main_view.ProgressionPresenter._ProgressionPresenter__stopVoiceovers (Runtime class dictionary)
- gui.impl.lobby.battle_pass.main_view.ProgressionPresenter - **DECLARES_METHOD** -> gui.impl.lobby.battle_pass.main_view.ProgressionPresenter._onLoading (Runtime class dictionary)
- gui.impl.lobby.battle_pass.main_view.ProgressionPresenter - **DECLARES_METHOD** -> gui.impl.lobby.battle_pass.main_view.ProgressionPresenter._ProgressionPresenter__getFinalTankman (Runtime class dictionary)
- gui.impl.lobby.battle_pass.main_view.ProgressionPresenter - **DECLARES_METHOD** -> gui.impl.lobby.battle_pass.main_view.ProgressionPresenter._ProgressionPresenter__updateBalance (Runtime class dictionary)
- gui.impl.lobby.battle_pass.main_view.ProgressionPresenter - **DECLARES_METHOD** -> gui.impl.lobby.battle_pass.main_view.ProgressionPresenter._ProgressionPresenter__onBattlePassBought (Runtime class dictionary)
- gui.impl.lobby.battle_pass.main_view.ProgressionPresenter - **DECLARES_METHOD** -> gui.impl.lobby.battle_pass.main_view.ProgressionPresenter._ProgressionPresenter__resetLevelAnimations (Runtime class dictionary)
- gui.impl.lobby.battle_pass.main_view.ProgressionPresenter - **DECLARES_METHOD** -> gui.impl.lobby.battle_pass.main_view.ProgressionPresenter._ProgressionPresenter__updateLevelState (Runtime class dictionary)
- gui.impl.lobby.battle_pass.main_view.ProgressionPresenter - **DECLARES_METHOD** -> gui.impl.lobby.battle_pass.main_view.ProgressionPresenter._ProgressionPresenter__resetBuyAnimation (Runtime class dictionary)
- gui.impl.lobby.battle_pass.main_view.ProgressionPresenter - **DECLARES_METHOD** -> gui.impl.lobby.battle_pass.main_view.ProgressionPresenter._ProgressionPresenter__setAttachmentSetWidget (Runtime class dictionary)
- gui.impl.lobby.battle_pass.main_view.ProgressionPresenter - **DECLARES_METHOD** -> gui.impl.lobby.battle_pass.main_view.ProgressionPresenter._ProgressionPresenter__onTakeAllClick (Runtime class dictionary)
- gui.impl.lobby.battle_pass.main_view.BuyPassPresenter - **INHERITS** -> gui.impl.pub.view_component.ViewComponent (Runtime class __bases__)
- gui.impl.lobby.battle_pass.main_view.BuyPassPresenter - **DECLARES_METHOD** -> gui.impl.lobby.battle_pass.main_view.BuyPassPresenter._getListeners (Runtime class dictionary)
- gui.impl.lobby.battle_pass.main_view.BuyPassPresenter - **DECLARES_METHOD** -> gui.impl.lobby.battle_pass.main_view.BuyPassPresenter.activate (Runtime class dictionary)
- gui.impl.lobby.battle_pass.main_view.BuyPassPresenter - **DECLARES_METHOD** -> gui.impl.lobby.battle_pass.main_view.BuyPassPresenter._BuyPassPresenter__setPrevBuyState (Runtime class dictionary)
- gui.impl.lobby.battle_pass.main_view.BuyPassPresenter - **DECLARES_METHOD** -> gui.impl.lobby.battle_pass.main_view.BuyPassPresenter._BuyPassPresenter__showBuy (Runtime class dictionary)
- gui.impl.lobby.battle_pass.main_view.BuyPassPresenter - **DECLARES_PROPERTY** -> gui.impl.lobby.battle_pass.main_view.BuyPassPresenter.viewModel (Runtime property descriptor)
- gui.impl.lobby.battle_pass.main_view.BuyPassPresenter - **DECLARES_METHOD** -> gui.impl.lobby.battle_pass.main_view.BuyPassPresenter.updateInitialData (Runtime class dictionary)
- gui.impl.lobby.battle_pass.main_view.BuyPassPresenter - **DECLARES_METHOD** -> gui.impl.lobby.battle_pass.main_view.BuyPassPresenter._BuyPassPresenter__onBuyBPCallback (Runtime class dictionary)
- gui.impl.lobby.battle_pass.main_view.BuyPassPresenter - **DECLARES_METHOD** -> gui.impl.lobby.battle_pass.main_view.BuyPassPresenter._BuyPassPresenter__clearTooltips (Runtime class dictionary)
- gui.impl.lobby.battle_pass.main_view.BuyPassPresenter - **DECLARES_METHOD** -> gui.impl.lobby.battle_pass.main_view.BuyPassPresenter._BuyPassPresenter__update (Runtime class dictionary)
- gui.impl.lobby.battle_pass.main_view.BuyPassPresenter - **DECLARES_METHOD** -> gui.impl.lobby.battle_pass.main_view.BuyPassPresenter._BuyPassPresenter__setSelectedPackage (Runtime class dictionary)
- gui.impl.lobby.battle_pass.main_view.BuyPassPresenter - **DECLARES_METHOD** -> gui.impl.lobby.battle_pass.main_view.BuyPassPresenter.onExtraChapterExpired (Runtime class dictionary)
- gui.impl.lobby.battle_pass.main_view.BuyPassPresenter - **DECLARES_METHOD** -> gui.impl.lobby.battle_pass.main_view.BuyPassPresenter.deactivate (Runtime class dictionary)
- gui.impl.lobby.battle_pass.main_view.BuyPassPresenter - **DECLARES_METHOD** -> gui.impl.lobby.battle_pass.main_view.BuyPassPresenter._BuyPassPresenter__setGeneralFields (Runtime class dictionary)
- gui.impl.lobby.battle_pass.main_view.BuyPassPresenter - **DECLARES_METHOD** -> gui.impl.lobby.battle_pass.main_view.BuyPassPresenter._BuyPassPresenter__onWalletChanged (Runtime class dictionary)
- gui.impl.lobby.battle_pass.main_view.BuyPassPresenter - **DECLARES_METHOD** -> gui.impl.lobby.battle_pass.main_view.BuyPassPresenter._BuyPassPresenter__updateState (Runtime class dictionary)
- gui.impl.lobby.battle_pass.main_view.BuyPassPresenter - **DECLARES_METHOD** -> gui.impl.lobby.battle_pass.main_view.BuyPassPresenter._BuyPassPresenter__onBuyBattlePassClick (Runtime class dictionary)
- gui.impl.lobby.battle_pass.main_view.BuyPassPresenter - **DECLARES_METHOD** -> gui.impl.lobby.battle_pass.main_view.BuyPassPresenter._BuyPassPresenter__onBuying (Runtime class dictionary)
- gui.impl.lobby.battle_pass.main_view.BuyPassPresenter - **DECLARES_METHOD** -> gui.impl.lobby.battle_pass.main_view.BuyPassPresenter.getTooltipData (Runtime class dictionary)
- gui.impl.lobby.battle_pass.main_view.BuyPassPresenter - **DECLARES_METHOD** -> gui.impl.lobby.battle_pass.main_view.BuyPassPresenter._finalize (Runtime class dictionary)
- gui.impl.lobby.battle_pass.main_view.BuyPassPresenter - **DECLARES_METHOD** -> gui.impl.lobby.battle_pass.main_view.BuyPassPresenter._BuyPassPresenter__onBattlePassSettingsChanged (Runtime class dictionary)
- gui.impl.lobby.battle_pass.main_view.BuyPassPresenter - **DECLARES_METHOD** -> gui.impl.lobby.battle_pass.main_view.BuyPassPresenter._BuyPassPresenter__showRewards (Runtime class dictionary)
- gui.impl.lobby.battle_pass.main_view.BuyPassPresenter - **DECLARES_METHOD** -> gui.impl.lobby.battle_pass.main_view.BuyPassPresenter._getEvents (Runtime class dictionary)
- gui.impl.lobby.battle_pass.main_view.BuyPassPresenter - **DECLARES_METHOD** -> gui.impl.lobby.battle_pass.main_view.BuyPassPresenter._BuyPassPresenter__onShopOfferClick (Runtime class dictionary)
- gui.impl.lobby.battle_pass.main_view.BuyPassPresenter - **DECLARES_METHOD** -> gui.impl.lobby.battle_pass.main_view.BuyPassPresenter._BuyPassPresenter__onLevelUp (Runtime class dictionary)
- gui.impl.lobby.battle_pass.main_view.BuyPassPresenter - **DECLARES_METHOD** -> gui.impl.lobby.battle_pass.main_view.BuyPassPresenter._BuyPassPresenter__isShopOfferAvailable (Runtime class dictionary)
- gui.impl.lobby.battle_pass.main_view.BuyPassPresenter - **DECLARES_METHOD** -> gui.impl.lobby.battle_pass.main_view.BuyPassPresenter._onLoading (Runtime class dictionary)
- gui.impl.lobby.battle_pass.main_view.BuyPassPresenter - **DECLARES_METHOD** -> gui.impl.lobby.battle_pass.main_view.BuyPassPresenter._BuyPassPresenter__setMainChapters (Runtime class dictionary)
- gui.impl.lobby.battle_pass.main_view.BuyPassPresenter - **DECLARES_METHOD** -> gui.impl.lobby.battle_pass.main_view.BuyPassPresenter._BuyPassPresenter__onFinishPurchase (Runtime class dictionary)
- gui.impl.lobby.battle_pass.main_view.BuyPassPresenter - **DECLARES_METHOD** -> gui.impl.lobby.battle_pass.main_view.BuyPassPresenter._BuyPassPresenter__updateDetailRewards (Runtime class dictionary)
- gui.impl.lobby.battle_pass.main_view.BuyPassPresenter - **DECLARES_METHOD** -> gui.impl.lobby.battle_pass.main_view.BuyPassPresenter._BuyPassPresenter__changeWithLevels (Runtime class dictionary)
- gui.impl.lobby.battle_pass.main_view.TankmenVoiceoverPresenter - **INHERITS** -> gui.impl.pub.view_component.ViewComponent (Runtime class __bases__)
- gui.impl.lobby.battle_pass.main_view.TankmenVoiceoverPresenter - **DECLARES_METHOD** -> gui.impl.lobby.battle_pass.main_view.TankmenVoiceoverPresenter.activate (Runtime class dictionary)
- gui.impl.lobby.battle_pass.main_view.TankmenVoiceoverPresenter - **DECLARES_METHOD** -> gui.impl.lobby.battle_pass.main_view.TankmenVoiceoverPresenter._finalize (Runtime class dictionary)
- gui.impl.lobby.battle_pass.main_view.TankmenVoiceoverPresenter - **DECLARES_METHOD** -> gui.impl.lobby.battle_pass.main_view.TankmenVoiceoverPresenter._TankmenVoiceoverPresenter__deactivateSounds (Runtime class dictionary)
- gui.impl.lobby.battle_pass.main_view.TankmenVoiceoverPresenter - **DECLARES_METHOD** -> gui.impl.lobby.battle_pass.main_view.TankmenVoiceoverPresenter._TankmenVoiceoverPresenter__getCount (Runtime class dictionary)
- gui.impl.lobby.battle_pass.main_view.TankmenVoiceoverPresenter - **DECLARES_METHOD** -> gui.impl.lobby.battle_pass.main_view.TankmenVoiceoverPresenter._TankmenVoiceoverPresenter__getTankmenForView (Runtime class dictionary)
- gui.impl.lobby.battle_pass.main_view.TankmenVoiceoverPresenter - **DECLARES_PROPERTY** -> gui.impl.lobby.battle_pass.main_view.TankmenVoiceoverPresenter.viewModel (Runtime property descriptor)
- gui.impl.lobby.battle_pass.main_view.TankmenVoiceoverPresenter - **DECLARES_METHOD** -> gui.impl.lobby.battle_pass.main_view.TankmenVoiceoverPresenter.updateInitialData (Runtime class dictionary)
- gui.impl.lobby.battle_pass.main_view.TankmenVoiceoverPresenter - **DECLARES_METHOD** -> gui.impl.lobby.battle_pass.main_view.TankmenVoiceoverPresenter._TankmenVoiceoverPresenter__getStateForShopTankmanModel (Runtime class dictionary)
- gui.impl.lobby.battle_pass.main_view.TankmenVoiceoverPresenter - **DECLARES_METHOD** -> gui.impl.lobby.battle_pass.main_view.TankmenVoiceoverPresenter._TankmenVoiceoverPresenter__getTankmenByPriority (Runtime class dictionary)
- gui.impl.lobby.battle_pass.main_view.TankmenVoiceoverPresenter - **DECLARES_METHOD** -> gui.impl.lobby.battle_pass.main_view.TankmenVoiceoverPresenter._TankmenVoiceoverPresenter__onBattlePassChange (Runtime class dictionary)
- gui.impl.lobby.battle_pass.main_view.TankmenVoiceoverPresenter - **DECLARES_METHOD** -> gui.impl.lobby.battle_pass.main_view.TankmenVoiceoverPresenter._getEvents (Runtime class dictionary)
- gui.impl.lobby.battle_pass.main_view.TankmenVoiceoverPresenter - **DECLARES_METHOD** -> gui.impl.lobby.battle_pass.main_view.TankmenVoiceoverPresenter._TankmenVoiceoverPresenter__getTankmanInfo (Runtime class dictionary)
- gui.impl.lobby.battle_pass.main_view.TankmenVoiceoverPresenter - **DECLARES_METHOD** -> gui.impl.lobby.battle_pass.main_view.TankmenVoiceoverPresenter._getStopSound (Runtime class dictionary)
- gui.impl.lobby.battle_pass.main_view.TankmenVoiceoverPresenter - **DECLARES_METHOD** -> gui.impl.lobby.battle_pass.main_view.TankmenVoiceoverPresenter._TankmenVoiceoverPresenter__getStateForProgressionTankmanModel (Runtime class dictionary)
- gui.impl.lobby.battle_pass.main_view.TankmenVoiceoverPresenter - **DECLARES_METHOD** -> gui.impl.lobby.battle_pass.main_view.TankmenVoiceoverPresenter._onLoading (Runtime class dictionary)
- gui.impl.lobby.battle_pass.main_view.TankmenVoiceoverPresenter - **DECLARES_METHOD** -> gui.impl.lobby.battle_pass.main_view.TankmenVoiceoverPresenter._TankmenVoiceoverPresenter__fillTankmanModel (Runtime class dictionary)
- gui.impl.lobby.battle_pass.main_view.TankmenVoiceoverPresenter - **DECLARES_METHOD** -> gui.impl.lobby.battle_pass.main_view.TankmenVoiceoverPresenter.deactivate (Runtime class dictionary)
- gui.impl.lobby.battle_pass.main_view.TankmenVoiceoverPresenter - **DECLARES_METHOD** -> gui.impl.lobby.battle_pass.main_view.TankmenVoiceoverPresenter._TankmenVoiceoverPresenter__fillModel (Runtime class dictionary)
- gui.impl.lobby.battle_pass.main_view.TankmenVoiceoverPresenter - **DECLARES_METHOD** -> gui.impl.lobby.battle_pass.main_view.TankmenVoiceoverPresenter.createToolTipContent (Runtime class dictionary)
- gui.impl.lobby.battle_pass.main_view.TankmenVoiceoverPresenter - **DECLARES_METHOD** -> gui.impl.lobby.battle_pass.main_view.TankmenVoiceoverPresenter._TankmenVoiceoverPresenter__fillTankmenStateForModel (Runtime class dictionary)
- gui.impl.lobby.battle_pass.main_view.TankmenVoiceoverPresenter - **DECLARES_METHOD** -> gui.impl.lobby.battle_pass.main_view.TankmenVoiceoverPresenter._TankmenVoiceoverPresenter__fillTankmenProgressionInfo (Runtime class dictionary)
- gui.impl.lobby.battle_pass.main_view.TankmenVoiceoverPresenter - **DECLARES_METHOD** -> gui.impl.lobby.battle_pass.main_view.TankmenVoiceoverPresenter._TankmenVoiceoverPresenter__showShop (Runtime class dictionary)
- gui.impl.lobby.battle_pass.main_view.TankmenVoiceoverPresenter - **DECLARES_METHOD** -> gui.impl.lobby.battle_pass.main_view.TankmenVoiceoverPresenter._TankmenVoiceoverPresenter__activateSounds (Runtime class dictionary)
- gui.impl.lobby.battle_pass.main_view.TankmenVoiceoverPresenter - **DECLARES_METHOD** -> gui.impl.lobby.battle_pass.main_view.TankmenVoiceoverPresenter._TankmenVoiceoverPresenter__fillTankmen (Runtime class dictionary)
- gui.impl.lobby.battle_pass.main_view.BaseStateObserver - **INHERITS** -> __builtin__.object (Runtime class __bases__)
- gui.impl.lobby.battle_pass.main_view.BaseStateObserver - **DECLARES_METHOD** -> gui.impl.lobby.battle_pass.main_view.BaseStateObserver.onStateChanged (Runtime class dictionary)
- gui.impl.lobby.battle_pass.main_view.BaseStateObserver - **DECLARES_METHOD** -> gui.impl.lobby.battle_pass.main_view.BaseStateObserver.onExitState (Runtime class dictionary)
- gui.impl.lobby.battle_pass.main_view.BaseStateObserver - **DECLARES_METHOD** -> gui.impl.lobby.battle_pass.main_view.BaseStateObserver.isObservingState (Runtime class dictionary)
- gui.impl.lobby.battle_pass.main_view.BaseStateObserver - **DECLARES_METHOD** -> gui.impl.lobby.battle_pass.main_view.BaseStateObserver.clear (Runtime class dictionary)
- gui.impl.lobby.battle_pass.main_view.BaseStateObserver - **DECLARES_METHOD** -> gui.impl.lobby.battle_pass.main_view.BaseStateObserver.onEnterState (Runtime class dictionary)
- gui.impl.lobby.battle_pass.main_view.BuyLevelsPresenter - **INHERITS** -> gui.impl.pub.view_component.ViewComponent (Runtime class __bases__)
- gui.impl.lobby.battle_pass.main_view.BuyLevelsPresenter - **DECLARES_METHOD** -> gui.impl.lobby.battle_pass.main_view.BuyLevelsPresenter._getListeners (Runtime class dictionary)
- gui.impl.lobby.battle_pass.main_view.BuyLevelsPresenter - **DECLARES_METHOD** -> gui.impl.lobby.battle_pass.main_view.BuyLevelsPresenter.activate (Runtime class dictionary)
- gui.impl.lobby.battle_pass.main_view.BuyLevelsPresenter - **DECLARES_METHOD** -> gui.impl.lobby.battle_pass.main_view.BuyLevelsPresenter._finalize (Runtime class dictionary)
- gui.impl.lobby.battle_pass.main_view.BuyLevelsPresenter - **DECLARES_METHOD** -> gui.impl.lobby.battle_pass.main_view.BuyLevelsPresenter._BuyLevelsPresenter__onLevelUp (Runtime class dictionary)
- gui.impl.lobby.battle_pass.main_view.BuyLevelsPresenter - **DECLARES_METHOD** -> gui.impl.lobby.battle_pass.main_view.BuyLevelsPresenter._BuyLevelsPresenter__onAwardViewClose (Runtime class dictionary)
- gui.impl.lobby.battle_pass.main_view.BuyLevelsPresenter - **DECLARES_PROPERTY** -> gui.impl.lobby.battle_pass.main_view.BuyLevelsPresenter.viewModel (Runtime property descriptor)
- gui.impl.lobby.battle_pass.main_view.BuyLevelsPresenter - **DECLARES_METHOD** -> gui.impl.lobby.battle_pass.main_view.BuyLevelsPresenter.updateInitialData (Runtime class dictionary)
- gui.impl.lobby.battle_pass.main_view.BuyLevelsPresenter - **DECLARES_METHOD** -> gui.impl.lobby.battle_pass.main_view.BuyLevelsPresenter._BuyLevelsPresenter__onChangeSelectedLevels (Runtime class dictionary)
- gui.impl.lobby.battle_pass.main_view.BuyLevelsPresenter - **DECLARES_METHOD** -> gui.impl.lobby.battle_pass.main_view.BuyLevelsPresenter._BuyLevelsPresenter__onBuying (Runtime class dictionary)
- gui.impl.lobby.battle_pass.main_view.BuyLevelsPresenter - **DECLARES_METHOD** -> gui.impl.lobby.battle_pass.main_view.BuyLevelsPresenter._BuyLevelsPresenter__onWalletChanged (Runtime class dictionary)
- gui.impl.lobby.battle_pass.main_view.BuyLevelsPresenter - **DECLARES_METHOD** -> gui.impl.lobby.battle_pass.main_view.BuyLevelsPresenter._BuyLevelsPresenter__onBuyLevelsCallback (Runtime class dictionary)
- gui.impl.lobby.battle_pass.main_view.BuyLevelsPresenter - **DECLARES_METHOD** -> gui.impl.lobby.battle_pass.main_view.BuyLevelsPresenter._BuyLevelsPresenter__updateState (Runtime class dictionary)
- gui.impl.lobby.battle_pass.main_view.BuyLevelsPresenter - **DECLARES_METHOD** -> gui.impl.lobby.battle_pass.main_view.BuyLevelsPresenter._BuyLevelsPresenter__fillModel (Runtime class dictionary)
- gui.impl.lobby.battle_pass.main_view.BuyLevelsPresenter - **DECLARES_METHOD** -> gui.impl.lobby.battle_pass.main_view.BuyLevelsPresenter.onExtraChapterExpired (Runtime class dictionary)
- gui.impl.lobby.battle_pass.main_view.BuyLevelsPresenter - **DECLARES_METHOD** -> gui.impl.lobby.battle_pass.main_view.BuyLevelsPresenter._onLoading (Runtime class dictionary)
- gui.impl.lobby.battle_pass.main_view.BuyLevelsPresenter - **DECLARES_METHOD** -> gui.impl.lobby.battle_pass.main_view.BuyLevelsPresenter._BuyLevelsPresenter__onPurchase (Runtime class dictionary)
- gui.impl.lobby.battle_pass.main_view.BuyLevelsPresenter - **DECLARES_METHOD** -> gui.impl.lobby.battle_pass.main_view.BuyLevelsPresenter.deactivate (Runtime class dictionary)
- gui.impl.lobby.battle_pass.main_view.BuyLevelsPresenter - **DECLARES_METHOD** -> gui.impl.lobby.battle_pass.main_view.BuyLevelsPresenter.getTooltipData (Runtime class dictionary)
- gui.impl.lobby.battle_pass.main_view.BuyLevelsPresenter - **DECLARES_METHOD** -> gui.impl.lobby.battle_pass.main_view.BuyLevelsPresenter._BuyLevelsPresenter__notifyPurchaseAborted (Runtime class dictionary)
- gui.impl.lobby.battle_pass.main_view.BuyLevelsPresenter - **DECLARES_METHOD** -> gui.impl.lobby.battle_pass.main_view.BuyLevelsPresenter._getEvents (Runtime class dictionary)
- gui.impl.lobby.battle_pass.main_view.BuyLevelsPresenter - **DECLARES_METHOD** -> gui.impl.lobby.battle_pass.main_view.BuyLevelsPresenter._BuyLevelsPresenter__onSettingsChanged (Runtime class dictionary)
- gui.impl.lobby.battle_pass.main_view.BuyLevelsPresenter - **DECLARES_METHOD** -> gui.impl.lobby.battle_pass.main_view.BuyLevelsPresenter._BuyLevelsPresenter__clearTooltips (Runtime class dictionary)
- gui.impl.lobby.battle_pass.main_view.PostProgressionPresenter - **INHERITS** -> gui.impl.pub.view_component.ViewComponent (Runtime class __bases__)
- gui.impl.lobby.battle_pass.main_view.PostProgressionPresenter - **DECLARES_METHOD** -> gui.impl.lobby.battle_pass.main_view.PostProgressionPresenter.activate (Runtime class dictionary)
- gui.impl.lobby.battle_pass.main_view.PostProgressionPresenter - **DECLARES_METHOD** -> gui.impl.lobby.battle_pass.main_view.PostProgressionPresenter._getCallbacks (Runtime class dictionary)
- gui.impl.lobby.battle_pass.main_view.PostProgressionPresenter - **DECLARES_METHOD** -> gui.impl.lobby.battle_pass.main_view.PostProgressionPresenter._PostProgressionPresenter__showCoinsShop (Runtime class dictionary)
- gui.impl.lobby.battle_pass.main_view.PostProgressionPresenter - **DECLARES_METHOD** -> gui.impl.lobby.battle_pass.main_view.PostProgressionPresenter.getTooltipData (Runtime class dictionary)
- gui.impl.lobby.battle_pass.main_view.PostProgressionPresenter - **DECLARES_METHOD** -> gui.impl.lobby.battle_pass.main_view.PostProgressionPresenter.updateInitialData (Runtime class dictionary)
- gui.impl.lobby.battle_pass.main_view.PostProgressionPresenter - **DECLARES_METHOD** -> gui.impl.lobby.battle_pass.main_view.PostProgressionPresenter._PostProgressionPresenter__updatePostProgressionData (Runtime class dictionary)
- gui.impl.lobby.battle_pass.main_view.PostProgressionPresenter - **DECLARES_METHOD** -> gui.impl.lobby.battle_pass.main_view.PostProgressionPresenter._PostProgressionPresenter__onProgressAchieved (Runtime class dictionary)
- gui.impl.lobby.battle_pass.main_view.PostProgressionPresenter - **DECLARES_METHOD** -> gui.impl.lobby.battle_pass.main_view.PostProgressionPresenter._PostProgressionPresenter__onCycleCompleted (Runtime class dictionary)
- gui.impl.lobby.battle_pass.main_view.PostProgressionPresenter - **DECLARES_METHOD** -> gui.impl.lobby.battle_pass.main_view.PostProgressionPresenter._PostProgressionPresenter__showPointsInfo (Runtime class dictionary)
- gui.impl.lobby.battle_pass.main_view.PostProgressionPresenter - **DECLARES_METHOD** -> gui.impl.lobby.battle_pass.main_view.PostProgressionPresenter._PostProgressionPresenter__onPointsUpdated (Runtime class dictionary)
- gui.impl.lobby.battle_pass.main_view.PostProgressionPresenter - **DECLARES_METHOD** -> gui.impl.lobby.battle_pass.main_view.PostProgressionPresenter._PostProgressionPresenter__getPostProgressionStatus (Runtime class dictionary)
- gui.impl.lobby.battle_pass.main_view.PostProgressionPresenter - **DECLARES_METHOD** -> gui.impl.lobby.battle_pass.main_view.PostProgressionPresenter.onExtraChapterExpired (Runtime class dictionary)
- gui.impl.lobby.battle_pass.main_view.PostProgressionPresenter - **DECLARES_METHOD** -> gui.impl.lobby.battle_pass.main_view.PostProgressionPresenter.deactivate (Runtime class dictionary)
- gui.impl.lobby.battle_pass.main_view.PostProgressionPresenter - **DECLARES_METHOD** -> gui.impl.lobby.battle_pass.main_view.PostProgressionPresenter._PostProgressionPresenter__getTankmenScreenID (Runtime class dictionary)
- gui.impl.lobby.battle_pass.main_view.PostProgressionPresenter - **DECLARES_METHOD** -> gui.impl.lobby.battle_pass.main_view.PostProgressionPresenter._PostProgressionPresenter__saveLastCycle (Runtime class dictionary)
- gui.impl.lobby.battle_pass.main_view.PostProgressionPresenter - **DECLARES_METHOD** -> gui.impl.lobby.battle_pass.main_view.PostProgressionPresenter._PostProgressionPresenter__updateBalance (Runtime class dictionary)
- gui.impl.lobby.battle_pass.main_view.PostProgressionPresenter - **DECLARES_METHOD** -> gui.impl.lobby.battle_pass.main_view.PostProgressionPresenter._PostProgressionPresenter__showTankmen (Runtime class dictionary)
- gui.impl.lobby.battle_pass.main_view.PostProgressionPresenter - **DECLARES_METHOD** -> gui.impl.lobby.battle_pass.main_view.PostProgressionPresenter._PostProgressionPresenter__showTalers (Runtime class dictionary)
- gui.impl.lobby.battle_pass.main_view.PostProgressionPresenter - **DECLARES_METHOD** -> gui.impl.lobby.battle_pass.main_view.PostProgressionPresenter._PostProgressionPresenter__showTickets (Runtime class dictionary)
- gui.impl.lobby.battle_pass.main_view.PostProgressionPresenter - **DECLARES_METHOD** -> gui.impl.lobby.battle_pass.main_view.PostProgressionPresenter._PostProgressionPresenter__claimRewards (Runtime class dictionary)
- gui.impl.lobby.battle_pass.main_view.PostProgressionPresenter - **DECLARES_METHOD** -> gui.impl.lobby.battle_pass.main_view.PostProgressionPresenter._PostProgressionPresenter__updateProgression (Runtime class dictionary)
- gui.impl.lobby.battle_pass.main_view.PostProgressionPresenter - **DECLARES_METHOD** -> gui.impl.lobby.battle_pass.main_view.PostProgressionPresenter._PostProgressionPresenter__openCollection (Runtime class dictionary)
- gui.impl.lobby.battle_pass.main_view.PostProgressionPresenter - **DECLARES_PROPERTY** -> gui.impl.lobby.battle_pass.main_view.PostProgressionPresenter.viewModel (Runtime property descriptor)
- gui.impl.lobby.battle_pass.main_view.PostProgressionPresenter - **DECLARES_METHOD** -> gui.impl.lobby.battle_pass.main_view.PostProgressionPresenter._finalize (Runtime class dictionary)
- gui.impl.lobby.battle_pass.main_view.PostProgressionPresenter - **DECLARES_METHOD** -> gui.impl.lobby.battle_pass.main_view.PostProgressionPresenter._PostProgressionPresenter__getChapterStatus (Runtime class dictionary)
- gui.impl.lobby.battle_pass.main_view.PostProgressionPresenter - **DECLARES_METHOD** -> gui.impl.lobby.battle_pass.main_view.PostProgressionPresenter._PostProgressionPresenter__saveLastProgress (Runtime class dictionary)
- gui.impl.lobby.battle_pass.main_view.PostProgressionPresenter - **DECLARES_METHOD** -> gui.impl.lobby.battle_pass.main_view.PostProgressionPresenter._PostProgressionPresenter__onBPTalerUpdated (Runtime class dictionary)
- gui.impl.lobby.battle_pass.main_view.PostProgressionPresenter - **DECLARES_METHOD** -> gui.impl.lobby.battle_pass.main_view.PostProgressionPresenter._PostProgressionPresenter__updateCollections (Runtime class dictionary)
- gui.impl.lobby.battle_pass.main_view.PostProgressionPresenter - **DECLARES_METHOD** -> gui.impl.lobby.battle_pass.main_view.PostProgressionPresenter._getEvents (Runtime class dictionary)
- gui.impl.lobby.battle_pass.main_view.PostProgressionPresenter - **DECLARES_METHOD** -> gui.impl.lobby.battle_pass.main_view.PostProgressionPresenter._PostProgressionPresenter__updateTicketInfo (Runtime class dictionary)
- gui.impl.lobby.battle_pass.main_view.PostProgressionPresenter - **DECLARES_METHOD** -> gui.impl.lobby.battle_pass.main_view.PostProgressionPresenter._PostProgressionPresenter__updateRewardChoice (Runtime class dictionary)
- gui.impl.lobby.battle_pass.main_view.PostProgressionPresenter - **DECLARES_METHOD** -> gui.impl.lobby.battle_pass.main_view.PostProgressionPresenter._PostProgressionPresenter__checkBattlePassState (Runtime class dictionary)
- gui.impl.lobby.battle_pass.main_view.PostProgressionPresenter - **DECLARES_METHOD** -> gui.impl.lobby.battle_pass.main_view.PostProgressionPresenter._PostProgressionPresenter__getLevelModel (Runtime class dictionary)
- gui.impl.lobby.battle_pass.main_view.PostProgressionPresenter - **DECLARES_METHOD** -> gui.impl.lobby.battle_pass.main_view.PostProgressionPresenter._onLoading (Runtime class dictionary)
- gui.impl.lobby.battle_pass.main_view.PostProgressionPresenter - **DECLARES_METHOD** -> gui.impl.lobby.battle_pass.main_view.PostProgressionPresenter._PostProgressionPresenter__onBattlePassBought (Runtime class dictionary)
- gui.impl.lobby.battle_pass.main_view.PostProgressionPresenter - **DECLARES_METHOD** -> gui.impl.lobby.battle_pass.main_view.PostProgressionPresenter._PostProgressionPresenter__fillModel (Runtime class dictionary)
- gui.impl.lobby.battle_pass.main_view.PostProgressionPresenter - **DECLARES_METHOD** -> gui.impl.lobby.battle_pass.main_view.PostProgressionPresenter._PostProgressionPresenter__showInfoPage (Runtime class dictionary)
- gui.impl.lobby.battle_pass.main_view.PostProgressionPresenter - **DECLARES_METHOD** -> gui.impl.lobby.battle_pass.main_view.PostProgressionPresenter._PostProgressionPresenter__updateChapters (Runtime class dictionary)
- gui.impl.lobby.battle_pass.main_view - **IMPORTS** -> helpers.dependency (Runtime module namespace reference)
- gui.impl.lobby.battle_pass.main_view - **IMPORTS** -> Event (Runtime module namespace reference)