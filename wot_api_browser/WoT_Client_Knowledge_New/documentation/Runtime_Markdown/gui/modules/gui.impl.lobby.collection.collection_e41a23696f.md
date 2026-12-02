# gui.impl.lobby.collection.collection

- **Source:** REPL
- **Source Status:** CONFIRMED
- **Topic:** User Interface
- **Identifier:** REPL://module/gui.impl.lobby.collection.collection
- **Objects:** 213
- **Updated:** 2026-12-02 11:11:05

## Objects

### gui.impl.lobby.collection.collection

- Type: module
- Evidence Levels: CONFIRMED

**Representation:**

scripts/client/gui/impl/lobby/collection/collection.pyc

**Attributes and Metadata (JSON):**

{
  "attribute_count": 53, 
  "attribute_names": [
    "ACHIEVEMENTS_SOUND_SPACE", 
    "BattlePassCoinTooltipView", 
    "CollectionItemTooltipView", 
    "CollectionView", 
    "CollectionViewModel", 
    "CollectionWindow", 
    "EVENT_BUS_SCOPE", 
    "Group", 
    "ICollectionsSystemController", 
    "ItemModel", 
    "ItemState", 
    "PageBackgroundsModel", 
    "R", 
    "RewardInfoModel", 
    "RewardState", 
    "Sub", 
    "TabModel", 
    "ViewComponent", 
    "ViewStatus", 
    "Waiting", 
    "WindowFlags", 
    "WindowImpl", 
    "_INITIAL_PAGE", 
    "_logger", 
    "composeBonuses", 
    "createBackportTooltipDecorator", 
    "dependency", 
    "events", 
    "g_eventBus", 
    "getCollectionsBonusPacker", 
    "getItemResKey", 
    "getShownNewItemsCount", 
    "isItemNew", 
    "isRewardNew", 
    "isTutorialCompleted", 
    "logging", 
    "makeImageID", 
    "packBonusModelAndTooltipData", 
    "replaceNoneKwargsModel", 
    "setCollectionRenewSeen", 
    "setCollectionTutorialCompleted", 
    "setItemShown", 
    "setRewardShown", 
    "setShownNewItemsCount", 
    "showCollectionItemPreviewWindow", 
    "showHangar", 
    "typing"
  ]
}

**Additional Topics:** Equipment and Consumables

### gui.impl.lobby.collection.collection.ACHIEVEMENTS_SOUND_SPACE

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

**Additional Topics:** Sound and Audio, Equipment and Consumables, Progression and Economy

### gui.impl.lobby.collection.collection.BattlePassCoinTooltipView

- Type: class
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "attribute_count": 10, 
  "attribute_names": [
    "_abc_cache", 
    "_abc_negative_cache", 
    "_abc_negative_cache_version", 
    "_abc_registry", 
    "viewModel"
  ], 
  "bases": [
    "gui.impl.pub.view_impl.ViewImpl"
  ]
}

**Additional Topics:** Battle Logic, Equipment and Consumables

### gui.impl.lobby.collection.collection.BattlePassCoinTooltipView.viewModel

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.impl.lobby.collection.collection.BattlePassCoinTooltipView"
}

**Additional Topics:** Battle Logic, Battle Modes and Scenarios, Equipment and Consumables

### gui.impl.lobby.collection.collection.CollectionItemTooltipView

- Type: class
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "attribute_count": 17, 
  "attribute_names": [
    "_CollectionItemTooltipView__collectionId", 
    "_CollectionItemTooltipView__collectionsSystem", 
    "_CollectionItemTooltipView__getDescription", 
    "_CollectionItemTooltipView__getImage", 
    "_CollectionItemTooltipView__isDetailed", 
    "_CollectionItemTooltipView__item", 
    "_abc_cache", 
    "_abc_negative_cache", 
    "_abc_negative_cache_version", 
    "_abc_registry", 
    "_onLoading", 
    "viewModel"
  ], 
  "bases": [
    "gui.impl.pub.view_impl.ViewImpl"
  ]
}

**Additional Topics:** Equipment and Consumables

### gui.impl.lobby.collection.collection.CollectionItemTooltipView._CollectionItemTooltipView__getDescription

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.collection.collection.CollectionItemTooltipView"
}

**Additional Topics:** Equipment and Consumables

### gui.impl.lobby.collection.collection.CollectionItemTooltipView._CollectionItemTooltipView__getImage

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.collection.collection.CollectionItemTooltipView"
}

**Additional Topics:** Equipment and Consumables

### gui.impl.lobby.collection.collection.CollectionItemTooltipView._onLoading

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, *args, **kwargs)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.collection.collection.CollectionItemTooltipView"
}

**Additional Topics:** Equipment and Consumables

### gui.impl.lobby.collection.collection.CollectionItemTooltipView.viewModel

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.impl.lobby.collection.collection.CollectionItemTooltipView"
}

**Additional Topics:** Battle Modes and Scenarios, Equipment and Consumables

### gui.impl.lobby.collection.collection.CollectionView

- Type: class
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "attribute_count": 47, 
  "attribute_names": [
    "_COMMON_SOUND_SPACE", 
    "_CollectionView__clearContent", 
    "_CollectionView__collectionsSystem", 
    "_CollectionView__fillItemModel", 
    "_CollectionView__fillItems", 
    "_CollectionView__fillPagesBackgrounds", 
    "_CollectionView__fillProgressInfo", 
    "_CollectionView__fillProgression", 
    "_CollectionView__fillRewardsInfo", 
    "_CollectionView__fillTabData", 
    "_CollectionView__fillTabModel", 
    "_CollectionView__fillTabs", 
    "_CollectionView__generateContentData", 
    "_CollectionView__getContent", 
    "_CollectionView__getItemState", 
    "_CollectionView__getRewardState", 
    "_CollectionView__hideWaiting", 
    "_CollectionView__onBalanceUpdated", 
    "_CollectionView__onClose", 
    "_CollectionView__onContentUpdated", 
    "_CollectionView__onFinishTutorial", 
    "_CollectionView__onOpenItemPreview", 
    "_CollectionView__onSetItemReceived", 
    "_CollectionView__onSetProgressItemsReceived", 
    "_CollectionView__onSetRewardReceived", 
    "_CollectionView__onSettingsChanged", 
    "_CollectionView__onTabSelected", 
    "_CollectionView__onViewLoaded", 
    "_CollectionView__showWaiting", 
    "_CollectionView__updateContentData", 
    "_CollectionView__updateCurrentNewItems", 
    "_abc_cache", 
    "_abc_negative_cache", 
    "_abc_negative_cache_version", 
    "_abc_registry", 
    "_finalize", 
    "_getEvents", 
    "_onLoaded", 
    "createToolTip", 
    "createToolTipContent", 
    "getContext", 
    "getTooltipData", 
    "viewModel"
  ], 
  "bases": [
    "gui.impl.pub.view_component.ViewComponent"
  ]
}

**Additional Topics:** Equipment and Consumables

### gui.impl.lobby.collection.collection.CollectionView._CollectionView__clearContent

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, *args, **kwargs)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.collection.collection.CollectionView"
}

**Additional Topics:** Equipment and Consumables

### gui.impl.lobby.collection.collection.CollectionView._CollectionView__fillItemModel

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, item, itemModel)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.collection.collection.CollectionView"
}

**Additional Topics:** Battle Modes and Scenarios, Equipment and Consumables

### gui.impl.lobby.collection.collection.CollectionView._CollectionView__fillItems

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, *args, **kwargs)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.collection.collection.CollectionView"
}

**Additional Topics:** Equipment and Consumables

### gui.impl.lobby.collection.collection.CollectionView._CollectionView__fillPagesBackgrounds

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, *args, **kwargs)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.collection.collection.CollectionView"
}

**Additional Topics:** Equipment and Consumables

### gui.impl.lobby.collection.collection.CollectionView._CollectionView__fillProgressInfo

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, *args, **kwargs)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.collection.collection.CollectionView"
}

**Additional Topics:** Equipment and Consumables

### gui.impl.lobby.collection.collection.CollectionView._CollectionView__fillProgression

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, *args, **kwargs)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.collection.collection.CollectionView"
}

**Additional Topics:** Equipment and Consumables, Progression and Economy

### gui.impl.lobby.collection.collection.CollectionView._CollectionView__fillRewardsInfo

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, *args, **kwargs)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.collection.collection.CollectionView"
}

**Additional Topics:** Equipment and Consumables, Progression and Economy

### gui.impl.lobby.collection.collection.CollectionView._CollectionView__fillTabData

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, *args, **kwargs)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.collection.collection.CollectionView"
}

**Additional Topics:** Equipment and Consumables

### gui.impl.lobby.collection.collection.CollectionView._CollectionView__fillTabModel

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, collectionId, tabModel)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.collection.collection.CollectionView"
}

**Additional Topics:** Battle Modes and Scenarios, Equipment and Consumables

### gui.impl.lobby.collection.collection.CollectionView._CollectionView__fillTabs

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.collection.collection.CollectionView"
}

**Additional Topics:** Equipment and Consumables

### gui.impl.lobby.collection.collection.CollectionView._CollectionView__generateContentData

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.collection.collection.CollectionView"
}

**Additional Topics:** Equipment and Consumables

### gui.impl.lobby.collection.collection.CollectionView._CollectionView__getContent

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, group, sub, name)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.collection.collection.CollectionView"
}

**Additional Topics:** Equipment and Consumables

### gui.impl.lobby.collection.collection.CollectionView._CollectionView__getItemState

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, itemId)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.collection.collection.CollectionView"
}

**Additional Topics:** Equipment and Consumables

### gui.impl.lobby.collection.collection.CollectionView._CollectionView__getRewardState

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, requiredCount)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.collection.collection.CollectionView"
}

**Additional Topics:** Equipment and Consumables, Progression and Economy

### gui.impl.lobby.collection.collection.CollectionView._CollectionView__hideWaiting

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.collection.collection.CollectionView"
}

**Additional Topics:** Equipment and Consumables

### gui.impl.lobby.collection.collection.CollectionView._CollectionView__onBalanceUpdated

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, *args, **kwargs)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.collection.collection.CollectionView"
}

**Additional Topics:** Equipment and Consumables

### gui.impl.lobby.collection.collection.CollectionView._CollectionView__onClose

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.collection.collection.CollectionView"
}

**Additional Topics:** Equipment and Consumables

### gui.impl.lobby.collection.collection.CollectionView._CollectionView__onContentUpdated

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, isOk, data)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.collection.collection.CollectionView"
}

**Additional Topics:** Equipment and Consumables

### gui.impl.lobby.collection.collection.CollectionView._CollectionView__onFinishTutorial

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, *args, **kwargs)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.collection.collection.CollectionView"
}

**Additional Topics:** Equipment and Consumables

### gui.impl.lobby.collection.collection.CollectionView._CollectionView__onOpenItemPreview

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, args)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.collection.collection.CollectionView"
}

**Additional Topics:** Equipment and Consumables

### gui.impl.lobby.collection.collection.CollectionView._CollectionView__onSetItemReceived

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, args)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.collection.collection.CollectionView"
}

**Additional Topics:** Equipment and Consumables

### gui.impl.lobby.collection.collection.CollectionView._CollectionView__onSetProgressItemsReceived

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.collection.collection.CollectionView"
}

**Additional Topics:** Equipment and Consumables

### gui.impl.lobby.collection.collection.CollectionView._CollectionView__onSetRewardReceived

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, args)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.collection.collection.CollectionView"
}

**Additional Topics:** Equipment and Consumables, Progression and Economy

### gui.impl.lobby.collection.collection.CollectionView._CollectionView__onSettingsChanged

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.collection.collection.CollectionView"
}

**Additional Topics:** Equipment and Consumables, Resources and Configuration, XML and Game Configuration

### gui.impl.lobby.collection.collection.CollectionView._CollectionView__onTabSelected

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, args)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.collection.collection.CollectionView"
}

**Additional Topics:** Equipment and Consumables

### gui.impl.lobby.collection.collection.CollectionView._CollectionView__onViewLoaded

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, args)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.collection.collection.CollectionView"
}

**Additional Topics:** Equipment and Consumables

### gui.impl.lobby.collection.collection.CollectionView._CollectionView__showWaiting

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.collection.collection.CollectionView"
}

**Additional Topics:** Equipment and Consumables

### gui.impl.lobby.collection.collection.CollectionView._CollectionView__updateContentData

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.collection.collection.CollectionView"
}

**Additional Topics:** Equipment and Consumables

### gui.impl.lobby.collection.collection.CollectionView._CollectionView__updateCurrentNewItems

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, *args, **kwargs)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.collection.collection.CollectionView"
}

**Additional Topics:** Equipment and Consumables

### gui.impl.lobby.collection.collection.CollectionView._finalize

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.collection.collection.CollectionView"
}

**Additional Topics:** Equipment and Consumables

### gui.impl.lobby.collection.collection.CollectionView._getEvents

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.collection.collection.CollectionView"
}

**Additional Topics:** Equipment and Consumables, Events and Handlers

### gui.impl.lobby.collection.collection.CollectionView._onLoaded

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, *args, **kwargs)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.collection.collection.CollectionView"
}

**Additional Topics:** Equipment and Consumables

### gui.impl.lobby.collection.collection.CollectionView.createToolTip

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, event, *args, **kwargs)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.collection.collection.CollectionView"
}

**Additional Topics:** Equipment and Consumables

### gui.impl.lobby.collection.collection.CollectionView.createToolTipContent

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, event, contentID)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.collection.collection.CollectionView"
}

**Additional Topics:** Equipment and Consumables

### gui.impl.lobby.collection.collection.CollectionView.getContext

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.collection.collection.CollectionView"
}

**Additional Topics:** Equipment and Consumables, Localization and Text

### gui.impl.lobby.collection.collection.CollectionView.getTooltipData

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, event)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.collection.collection.CollectionView"
}

**Additional Topics:** Equipment and Consumables

### gui.impl.lobby.collection.collection.CollectionView.viewModel

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.impl.lobby.collection.collection.CollectionView"
}

**Additional Topics:** Battle Modes and Scenarios, Equipment and Consumables

### gui.impl.lobby.collection.collection.CollectionViewModel

- Type: class
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "attribute_count": 46, 
  "attribute_names": [
    "_initialize", 
    "getBackButtonText", 
    "getCurrentCollection", 
    "getGeneralBackground", 
    "getIsCompleted", 
    "getIsError", 
    "getIsTutorial", 
    "getItems", 
    "getItemsType", 
    "getMaxItemsCount", 
    "getPage", 
    "getPagesBackgrounds", 
    "getPagesBackgroundsType", 
    "getPrevReceivedItemsCount", 
    "getReceivedItemsCount", 
    "getRewardsInfo", 
    "getRewardsInfoType", 
    "getTabs", 
    "getTabsType", 
    "onClose", 
    "onFinishTutorial", 
    "onOpenItemPreview", 
    "onPageChanged", 
    "onSetItemReceived", 
    "onSetProgressItemsReceived", 
    "onSetRewardReceived", 
    "onTabSelected", 
    "onViewLoaded", 
    "setBackButtonText", 
    "setCurrentCollection", 
    "setGeneralBackground", 
    "setIsCompleted", 
    "setIsError", 
    "setIsTutorial", 
    "setItems", 
    "setMaxItemsCount", 
    "setPage", 
    "setPagesBackgrounds", 
    "setPrevReceivedItemsCount", 
    "setReceivedItemsCount", 
    "setRewardsInfo", 
    "setTabs"
  ], 
  "bases": [
    "frameworks.wulf.view.view_model.ViewModel"
  ]
}

**Additional Topics:** Battle Modes and Scenarios, Equipment and Consumables

### gui.impl.lobby.collection.collection.CollectionViewModel._initialize

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.collection.collection.CollectionViewModel"
}

**Additional Topics:** Battle Modes and Scenarios, Equipment and Consumables

### gui.impl.lobby.collection.collection.CollectionViewModel.getBackButtonText

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.collection.collection.CollectionViewModel"
}

**Additional Topics:** Battle Modes and Scenarios, Equipment and Consumables, Localization and Text

### gui.impl.lobby.collection.collection.CollectionViewModel.getCurrentCollection

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.collection.collection.CollectionViewModel"
}

**Additional Topics:** Battle Modes and Scenarios, Equipment and Consumables

### gui.impl.lobby.collection.collection.CollectionViewModel.getGeneralBackground

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.collection.collection.CollectionViewModel"
}

**Additional Topics:** Battle Modes and Scenarios, Equipment and Consumables

### gui.impl.lobby.collection.collection.CollectionViewModel.getIsCompleted

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.collection.collection.CollectionViewModel"
}

**Additional Topics:** Battle Modes and Scenarios, Equipment and Consumables

### gui.impl.lobby.collection.collection.CollectionViewModel.getIsError

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.collection.collection.CollectionViewModel"
}

**Additional Topics:** Battle Modes and Scenarios, Equipment and Consumables

### gui.impl.lobby.collection.collection.CollectionViewModel.getIsTutorial

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.collection.collection.CollectionViewModel"
}

**Additional Topics:** Battle Modes and Scenarios, Equipment and Consumables

### gui.impl.lobby.collection.collection.CollectionViewModel.getItems

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.collection.collection.CollectionViewModel"
}

**Additional Topics:** Battle Modes and Scenarios, Equipment and Consumables

### gui.impl.lobby.collection.collection.CollectionViewModel.getItemsType

- Type: method
- Evidence Levels: CONFIRMED
- Signature: ()

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.collection.collection.CollectionViewModel"
}

**Additional Topics:** Battle Modes and Scenarios, Equipment and Consumables

### gui.impl.lobby.collection.collection.CollectionViewModel.getMaxItemsCount

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.collection.collection.CollectionViewModel"
}

**Additional Topics:** Battle Modes and Scenarios, Equipment and Consumables

### gui.impl.lobby.collection.collection.CollectionViewModel.getPage

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.collection.collection.CollectionViewModel"
}

**Additional Topics:** Battle Modes and Scenarios, Equipment and Consumables

### gui.impl.lobby.collection.collection.CollectionViewModel.getPagesBackgrounds

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.collection.collection.CollectionViewModel"
}

**Additional Topics:** Battle Modes and Scenarios, Equipment and Consumables

### gui.impl.lobby.collection.collection.CollectionViewModel.getPagesBackgroundsType

- Type: method
- Evidence Levels: CONFIRMED
- Signature: ()

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.collection.collection.CollectionViewModel"
}

**Additional Topics:** Battle Modes and Scenarios, Equipment and Consumables

### gui.impl.lobby.collection.collection.CollectionViewModel.getPrevReceivedItemsCount

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.collection.collection.CollectionViewModel"
}

**Additional Topics:** Battle Modes and Scenarios, Equipment and Consumables

### gui.impl.lobby.collection.collection.CollectionViewModel.getReceivedItemsCount

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.collection.collection.CollectionViewModel"
}

**Additional Topics:** Battle Modes and Scenarios, Equipment and Consumables

### gui.impl.lobby.collection.collection.CollectionViewModel.getRewardsInfo

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.collection.collection.CollectionViewModel"
}

**Additional Topics:** Battle Modes and Scenarios, Equipment and Consumables, Progression and Economy

### gui.impl.lobby.collection.collection.CollectionViewModel.getRewardsInfoType

- Type: method
- Evidence Levels: CONFIRMED
- Signature: ()

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.collection.collection.CollectionViewModel"
}

**Additional Topics:** Battle Modes and Scenarios, Equipment and Consumables, Progression and Economy

### gui.impl.lobby.collection.collection.CollectionViewModel.getTabs

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.collection.collection.CollectionViewModel"
}

**Additional Topics:** Battle Modes and Scenarios, Equipment and Consumables

### gui.impl.lobby.collection.collection.CollectionViewModel.getTabsType

- Type: method
- Evidence Levels: CONFIRMED
- Signature: ()

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.collection.collection.CollectionViewModel"
}

**Additional Topics:** Battle Modes and Scenarios, Equipment and Consumables

### gui.impl.lobby.collection.collection.CollectionViewModel.setBackButtonText

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, value)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.collection.collection.CollectionViewModel"
}

**Additional Topics:** Battle Modes and Scenarios, Equipment and Consumables, Localization and Text

### gui.impl.lobby.collection.collection.CollectionViewModel.setCurrentCollection

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, value)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.collection.collection.CollectionViewModel"
}

**Additional Topics:** Battle Modes and Scenarios, Equipment and Consumables

### gui.impl.lobby.collection.collection.CollectionViewModel.setGeneralBackground

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, value)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.collection.collection.CollectionViewModel"
}

**Additional Topics:** Battle Modes and Scenarios, Equipment and Consumables

### gui.impl.lobby.collection.collection.CollectionViewModel.setIsCompleted

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, value)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.collection.collection.CollectionViewModel"
}

**Additional Topics:** Battle Modes and Scenarios, Equipment and Consumables

### gui.impl.lobby.collection.collection.CollectionViewModel.setIsError

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, value)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.collection.collection.CollectionViewModel"
}

**Additional Topics:** Battle Modes and Scenarios, Equipment and Consumables

### gui.impl.lobby.collection.collection.CollectionViewModel.setIsTutorial

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, value)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.collection.collection.CollectionViewModel"
}

**Additional Topics:** Battle Modes and Scenarios, Equipment and Consumables

### gui.impl.lobby.collection.collection.CollectionViewModel.setItems

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, value)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.collection.collection.CollectionViewModel"
}

**Additional Topics:** Battle Modes and Scenarios, Equipment and Consumables

### gui.impl.lobby.collection.collection.CollectionViewModel.setMaxItemsCount

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, value)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.collection.collection.CollectionViewModel"
}

**Additional Topics:** Battle Modes and Scenarios, Equipment and Consumables

### gui.impl.lobby.collection.collection.CollectionViewModel.setPage

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, value)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.collection.collection.CollectionViewModel"
}

**Additional Topics:** Battle Modes and Scenarios, Equipment and Consumables

### gui.impl.lobby.collection.collection.CollectionViewModel.setPagesBackgrounds

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, value)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.collection.collection.CollectionViewModel"
}

**Additional Topics:** Battle Modes and Scenarios, Equipment and Consumables

### gui.impl.lobby.collection.collection.CollectionViewModel.setPrevReceivedItemsCount

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, value)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.collection.collection.CollectionViewModel"
}

**Additional Topics:** Battle Modes and Scenarios, Equipment and Consumables

### gui.impl.lobby.collection.collection.CollectionViewModel.setReceivedItemsCount

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, value)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.collection.collection.CollectionViewModel"
}

**Additional Topics:** Battle Modes and Scenarios, Equipment and Consumables

### gui.impl.lobby.collection.collection.CollectionViewModel.setRewardsInfo

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, value)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.collection.collection.CollectionViewModel"
}

**Additional Topics:** Battle Modes and Scenarios, Equipment and Consumables, Progression and Economy

### gui.impl.lobby.collection.collection.CollectionViewModel.setTabs

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, value)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.collection.collection.CollectionViewModel"
}

**Additional Topics:** Battle Modes and Scenarios, Equipment and Consumables

### gui.impl.lobby.collection.collection.CollectionWindow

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

**Additional Topics:** Equipment and Consumables

### gui.impl.lobby.collection.collection.EVENT_BUS_SCOPE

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

**Additional Topics:** Equipment and Consumables, Events and Handlers

### gui.impl.lobby.collection.collection.Group

- Type: class
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "attribute_count": 14, 
  "attribute_names": [
    "BG", 
    "ITEM", 
    "_member_map_", 
    "_member_names_", 
    "_member_type_", 
    "_value2member_map_"
  ], 
  "bases": [
    "__builtin__.str", 
    "enum.Enum"
  ]
}

**Additional Topics:** Equipment and Consumables

### gui.impl.lobby.collection.collection.Group._member_type_

- Type: method
- Evidence Levels: CONFIRMED

**Documentation:**

str(object='') -> string

Return a nice string representation of the object.
If the argument is a string, the return value is the same object.

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.collection.collection.Group"
}

**Additional Topics:** Equipment and Consumables

### gui.impl.lobby.collection.collection.ICollectionsSystemController

- Type: class
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "attribute_count": 23, 
  "attribute_names": [
    "cache", 
    "getCollection", 
    "getCollectionByName", 
    "getCollectionIDs", 
    "getCollectionItem", 
    "getCollections", 
    "getLinkedCollections", 
    "getMaxItemCount", 
    "getMaxProgressItemCount", 
    "getNewCollectionItemCount", 
    "getNewLinkedCollectionsItemCount", 
    "getReceivedItemCount", 
    "getReceivedProgressItemCount", 
    "isCollectionCompleted", 
    "isEnabled", 
    "isItemReceived", 
    "isRelatedEventActive", 
    "isRewardReceived", 
    "onAvailabilityChanged", 
    "onBalanceUpdated", 
    "onServerSettingsChanged"
  ], 
  "bases": [
    "skeletons.gui.game_control.IGameController"
  ]
}

**Additional Topics:** Entities and Components, Equipment and Consumables, Platform and System Integration

### gui.impl.lobby.collection.collection.ICollectionsSystemController.cache

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.impl.lobby.collection.collection.ICollectionsSystemController"
}

**Additional Topics:** Entities and Components, Equipment and Consumables, Platform and System Integration

### gui.impl.lobby.collection.collection.ICollectionsSystemController.getCollection

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, collectionId)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.collection.collection.ICollectionsSystemController"
}

**Additional Topics:** Entities and Components, Equipment and Consumables, Platform and System Integration

### gui.impl.lobby.collection.collection.ICollectionsSystemController.getCollectionByName

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, collectionName)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.collection.collection.ICollectionsSystemController"
}

**Additional Topics:** Entities and Components, Equipment and Consumables, Platform and System Integration

### gui.impl.lobby.collection.collection.ICollectionsSystemController.getCollectionIDs

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.collection.collection.ICollectionsSystemController"
}

**Additional Topics:** Entities and Components, Equipment and Consumables, Platform and System Integration

### gui.impl.lobby.collection.collection.ICollectionsSystemController.getCollectionItem

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, collectionId, itemId)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.collection.collection.ICollectionsSystemController"
}

**Additional Topics:** Entities and Components, Equipment and Consumables, Platform and System Integration

### gui.impl.lobby.collection.collection.ICollectionsSystemController.getCollections

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.collection.collection.ICollectionsSystemController"
}

**Additional Topics:** Entities and Components, Equipment and Consumables, Platform and System Integration

### gui.impl.lobby.collection.collection.ICollectionsSystemController.getLinkedCollections

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, collectionId)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.collection.collection.ICollectionsSystemController"
}

**Additional Topics:** Entities and Components, Equipment and Consumables, Platform and System Integration

### gui.impl.lobby.collection.collection.ICollectionsSystemController.getMaxItemCount

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, collectionId)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.collection.collection.ICollectionsSystemController"
}

**Additional Topics:** Entities and Components, Equipment and Consumables, Platform and System Integration

### gui.impl.lobby.collection.collection.ICollectionsSystemController.getMaxProgressItemCount

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, collectionId)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.collection.collection.ICollectionsSystemController"
}

**Additional Topics:** Entities and Components, Equipment and Consumables, Platform and System Integration

### gui.impl.lobby.collection.collection.ICollectionsSystemController.getNewCollectionItemCount

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, collectionId)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.collection.collection.ICollectionsSystemController"
}

**Additional Topics:** Entities and Components, Equipment and Consumables, Platform and System Integration

### gui.impl.lobby.collection.collection.ICollectionsSystemController.getNewLinkedCollectionsItemCount

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, collectionId)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.collection.collection.ICollectionsSystemController"
}

**Additional Topics:** Entities and Components, Equipment and Consumables, Platform and System Integration

### gui.impl.lobby.collection.collection.ICollectionsSystemController.getReceivedItemCount

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, collectionId)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.collection.collection.ICollectionsSystemController"
}

**Additional Topics:** Entities and Components, Equipment and Consumables, Platform and System Integration

### gui.impl.lobby.collection.collection.ICollectionsSystemController.getReceivedProgressItemCount

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, collectionId)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.collection.collection.ICollectionsSystemController"
}

**Additional Topics:** Entities and Components, Equipment and Consumables, Platform and System Integration

### gui.impl.lobby.collection.collection.ICollectionsSystemController.isCollectionCompleted

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, collectionId)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.collection.collection.ICollectionsSystemController"
}

**Additional Topics:** Entities and Components, Equipment and Consumables, Platform and System Integration

### gui.impl.lobby.collection.collection.ICollectionsSystemController.isEnabled

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.collection.collection.ICollectionsSystemController"
}

**Additional Topics:** Entities and Components, Equipment and Consumables, Platform and System Integration

### gui.impl.lobby.collection.collection.ICollectionsSystemController.isItemReceived

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, collectionId, itemId)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.collection.collection.ICollectionsSystemController"
}

**Additional Topics:** Entities and Components, Equipment and Consumables, Platform and System Integration

### gui.impl.lobby.collection.collection.ICollectionsSystemController.isRelatedEventActive

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, collectionId)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.collection.collection.ICollectionsSystemController"
}

**Additional Topics:** Entities and Components, Equipment and Consumables, Events and Handlers, Platform and System Integration

### gui.impl.lobby.collection.collection.ICollectionsSystemController.isRewardReceived

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, collectionId, requiredCount)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.collection.collection.ICollectionsSystemController"
}

**Additional Topics:** Entities and Components, Equipment and Consumables, Platform and System Integration, Progression and Economy

### gui.impl.lobby.collection.collection.ItemModel

- Type: class
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "attribute_count": 13, 
  "attribute_names": [
    "_initialize", 
    "getItemId", 
    "getReceivedImagePath", 
    "getState", 
    "getUnreceivedImagePath", 
    "setItemId", 
    "setReceivedImagePath", 
    "setState", 
    "setUnreceivedImagePath"
  ], 
  "bases": [
    "frameworks.wulf.view.view_model.ViewModel"
  ]
}

**Additional Topics:** Battle Modes and Scenarios, Equipment and Consumables

### gui.impl.lobby.collection.collection.ItemModel._initialize

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.collection.collection.ItemModel"
}

**Additional Topics:** Battle Modes and Scenarios, Equipment and Consumables

### gui.impl.lobby.collection.collection.ItemModel.getItemId

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.collection.collection.ItemModel"
}

**Additional Topics:** Battle Modes and Scenarios, Equipment and Consumables

### gui.impl.lobby.collection.collection.ItemModel.getReceivedImagePath

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.collection.collection.ItemModel"
}

**Additional Topics:** Battle Modes and Scenarios, Equipment and Consumables, File System and Packages

### gui.impl.lobby.collection.collection.ItemModel.getState

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.collection.collection.ItemModel"
}

**Additional Topics:** Battle Modes and Scenarios, Equipment and Consumables

### gui.impl.lobby.collection.collection.ItemModel.getUnreceivedImagePath

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.collection.collection.ItemModel"
}

**Additional Topics:** Battle Modes and Scenarios, Equipment and Consumables, File System and Packages

### gui.impl.lobby.collection.collection.ItemModel.setItemId

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, value)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.collection.collection.ItemModel"
}

**Additional Topics:** Battle Modes and Scenarios, Equipment and Consumables

### gui.impl.lobby.collection.collection.ItemModel.setReceivedImagePath

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, value)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.collection.collection.ItemModel"
}

**Additional Topics:** Battle Modes and Scenarios, Equipment and Consumables, File System and Packages

### gui.impl.lobby.collection.collection.ItemModel.setState

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, value)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.collection.collection.ItemModel"
}

**Additional Topics:** Battle Modes and Scenarios, Equipment and Consumables

### gui.impl.lobby.collection.collection.ItemModel.setUnreceivedImagePath

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, value)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.collection.collection.ItemModel"
}

**Additional Topics:** Battle Modes and Scenarios, Equipment and Consumables, File System and Packages

### gui.impl.lobby.collection.collection.ItemState

- Type: class
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "attribute_count": 14, 
  "attribute_names": [
    "NEW", 
    "RECEIVED", 
    "UNRECEIVED", 
    "_member_map_", 
    "_member_names_", 
    "_member_type_", 
    "_value2member_map_"
  ], 
  "bases": [
    "enum.Enum"
  ]
}

**Additional Topics:** Equipment and Consumables

### gui.impl.lobby.collection.collection.ItemState._member_type_

- Type: method
- Evidence Levels: CONFIRMED

**Documentation:**

The most base type

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.collection.collection.ItemState"
}

**Additional Topics:** Equipment and Consumables

### gui.impl.lobby.collection.collection.PageBackgroundsModel

- Type: class
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "attribute_count": 9, 
  "attribute_names": [
    "_initialize", 
    "getLogicalCircuit", 
    "getMain", 
    "setLogicalCircuit", 
    "setMain"
  ], 
  "bases": [
    "frameworks.wulf.view.view_model.ViewModel"
  ]
}

**Additional Topics:** Battle Modes and Scenarios, Equipment and Consumables

### gui.impl.lobby.collection.collection.PageBackgroundsModel._initialize

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.collection.collection.PageBackgroundsModel"
}

**Additional Topics:** Battle Modes and Scenarios, Equipment and Consumables

### gui.impl.lobby.collection.collection.PageBackgroundsModel.getLogicalCircuit

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.collection.collection.PageBackgroundsModel"
}

**Additional Topics:** Battle Modes and Scenarios, Equipment and Consumables

### gui.impl.lobby.collection.collection.PageBackgroundsModel.getMain

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.collection.collection.PageBackgroundsModel"
}

**Additional Topics:** Battle Modes and Scenarios, Equipment and Consumables

### gui.impl.lobby.collection.collection.PageBackgroundsModel.setLogicalCircuit

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, value)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.collection.collection.PageBackgroundsModel"
}

**Additional Topics:** Battle Modes and Scenarios, Equipment and Consumables

### gui.impl.lobby.collection.collection.PageBackgroundsModel.setMain

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, value)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.collection.collection.PageBackgroundsModel"
}

**Additional Topics:** Battle Modes and Scenarios, Equipment and Consumables

### gui.impl.lobby.collection.collection.R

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

**Additional Topics:** XML and Game Configuration, Equipment and Consumables, Resources and Configuration

### gui.impl.lobby.collection.collection.RewardInfoModel

- Type: class
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "attribute_count": 12, 
  "attribute_names": [
    "_initialize", 
    "getRequiredItemsCount", 
    "getRewards", 
    "getRewardsType", 
    "getState", 
    "setRequiredItemsCount", 
    "setRewards", 
    "setState"
  ], 
  "bases": [
    "frameworks.wulf.view.view_model.ViewModel"
  ]
}

**Additional Topics:** Battle Modes and Scenarios, Equipment and Consumables, Progression and Economy

### gui.impl.lobby.collection.collection.RewardInfoModel._initialize

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.collection.collection.RewardInfoModel"
}

**Additional Topics:** Battle Modes and Scenarios, Equipment and Consumables, Progression and Economy

### gui.impl.lobby.collection.collection.RewardInfoModel.getRequiredItemsCount

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.collection.collection.RewardInfoModel"
}

**Additional Topics:** Battle Modes and Scenarios, Equipment and Consumables, Progression and Economy

### gui.impl.lobby.collection.collection.RewardInfoModel.getRewards

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.collection.collection.RewardInfoModel"
}

**Additional Topics:** Battle Modes and Scenarios, Equipment and Consumables, Progression and Economy

### gui.impl.lobby.collection.collection.RewardInfoModel.getRewardsType

- Type: method
- Evidence Levels: CONFIRMED
- Signature: ()

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.collection.collection.RewardInfoModel"
}

**Additional Topics:** Battle Modes and Scenarios, Equipment and Consumables, Progression and Economy

### gui.impl.lobby.collection.collection.RewardInfoModel.getState

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.collection.collection.RewardInfoModel"
}

**Additional Topics:** Battle Modes and Scenarios, Equipment and Consumables, Progression and Economy

### gui.impl.lobby.collection.collection.RewardInfoModel.setRequiredItemsCount

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, value)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.collection.collection.RewardInfoModel"
}

**Additional Topics:** Battle Modes and Scenarios, Equipment and Consumables, Progression and Economy

### gui.impl.lobby.collection.collection.RewardInfoModel.setRewards

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, value)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.collection.collection.RewardInfoModel"
}

**Additional Topics:** Battle Modes and Scenarios, Equipment and Consumables, Progression and Economy

### gui.impl.lobby.collection.collection.RewardInfoModel.setState

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, value)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.collection.collection.RewardInfoModel"
}

**Additional Topics:** Battle Modes and Scenarios, Equipment and Consumables, Progression and Economy

### gui.impl.lobby.collection.collection.RewardState

- Type: class
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "attribute_count": 14, 
  "attribute_names": [
    "JUSTRECEIVED", 
    "RECEIVED", 
    "UNRECEIVED", 
    "_member_map_", 
    "_member_names_", 
    "_member_type_", 
    "_value2member_map_"
  ], 
  "bases": [
    "enum.Enum"
  ]
}

**Additional Topics:** Equipment and Consumables, Progression and Economy

### gui.impl.lobby.collection.collection.RewardState._member_type_

- Type: method
- Evidence Levels: CONFIRMED

**Documentation:**

The most base type

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.collection.collection.RewardState"
}

**Additional Topics:** Equipment and Consumables, Progression and Economy

### gui.impl.lobby.collection.collection.Sub

- Type: class
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "attribute_count": 23, 
  "attribute_names": [
    "BP_10", 
    "BP_11", 
    "BP_12", 
    "ICON", 
    "LARGE", 
    "LARGEST", 
    "MEDIUM", 
    "RECEIVED", 
    "SMALL", 
    "SMALLEST", 
    "UNRECEIVED", 
    "_member_map_", 
    "_member_names_", 
    "_member_type_", 
    "_value2member_map_"
  ], 
  "bases": [
    "__builtin__.str", 
    "enum.Enum"
  ]
}

**Additional Topics:** Equipment and Consumables

### gui.impl.lobby.collection.collection.Sub._member_type_

- Type: method
- Evidence Levels: CONFIRMED

**Documentation:**

str(object='') -> string

Return a nice string representation of the object.
If the argument is a string, the return value is the same object.

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.collection.collection.Sub"
}

**Additional Topics:** Equipment and Consumables

### gui.impl.lobby.collection.collection.TabModel

- Type: class
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "attribute_count": 9, 
  "attribute_names": [
    "_initialize", 
    "getCollectionName", 
    "getHasNewItems", 
    "setCollectionName", 
    "setHasNewItems"
  ], 
  "bases": [
    "frameworks.wulf.view.view_model.ViewModel"
  ]
}

**Additional Topics:** Battle Modes and Scenarios, Equipment and Consumables

### gui.impl.lobby.collection.collection.TabModel._initialize

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.collection.collection.TabModel"
}

**Additional Topics:** Battle Modes and Scenarios, Equipment and Consumables

### gui.impl.lobby.collection.collection.TabModel.getCollectionName

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.collection.collection.TabModel"
}

**Additional Topics:** Battle Modes and Scenarios, Equipment and Consumables

### gui.impl.lobby.collection.collection.TabModel.getHasNewItems

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.collection.collection.TabModel"
}

**Additional Topics:** Battle Modes and Scenarios, Equipment and Consumables

### gui.impl.lobby.collection.collection.TabModel.setCollectionName

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, value)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.collection.collection.TabModel"
}

**Additional Topics:** Battle Modes and Scenarios, Equipment and Consumables

### gui.impl.lobby.collection.collection.TabModel.setHasNewItems

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, value)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.collection.collection.TabModel"
}

**Additional Topics:** Battle Modes and Scenarios, Equipment and Consumables

### gui.impl.lobby.collection.collection.ViewComponent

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

### gui.impl.lobby.collection.collection.ViewComponent._ViewComponent__constructChildFromFactory

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, resId, *args, **kwargs)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.collection.collection.ViewComponent"
}

### gui.impl.lobby.collection.collection.ViewComponent._ViewComponent__onChildEnabledChanged

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, uid)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.collection.collection.ViewComponent"
}

### gui.impl.lobby.collection.collection.ViewComponent._constructChild

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.collection.collection.ViewComponent"
}

### gui.impl.lobby.collection.collection.ViewComponent._finalize

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.collection.collection.ViewComponent"
}

### gui.impl.lobby.collection.collection.ViewComponent._getChild

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, posId)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.collection.collection.ViewComponent"
}

### gui.impl.lobby.collection.collection.ViewComponent._getChildComponents

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.collection.collection.ViewComponent"
}

### gui.impl.lobby.collection.collection.ViewComponent._getRoot

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.collection.collection.ViewComponent"
}

### gui.impl.lobby.collection.collection.ViewComponent._initChildren

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.collection.collection.ViewComponent"
}

### gui.impl.lobby.collection.collection.ViewComponent._onLoading

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, *args, **kwargs)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.collection.collection.ViewComponent"
}

### gui.impl.lobby.collection.collection.ViewComponent._prepareChild

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, uid, child)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.collection.collection.ViewComponent"
}

### gui.impl.lobby.collection.collection.ViewComponent._prepareChildren

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.collection.collection.ViewComponent"
}

### gui.impl.lobby.collection.collection.ViewComponent._registerChild

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, posId, child)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.collection.collection.ViewComponent"
}

### gui.impl.lobby.collection.collection.ViewComponent._removeChildren

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.collection.collection.ViewComponent"
}

### gui.impl.lobby.collection.collection.ViewComponent._setChild

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, posId, child)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.collection.collection.ViewComponent"
}

### gui.impl.lobby.collection.collection.ViewComponent._unregisterChild

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, uid, destroy)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.collection.collection.ViewComponent"
}

### gui.impl.lobby.collection.collection.ViewComponent.dependencies

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.impl.lobby.collection.collection.ViewComponent"
}

### gui.impl.lobby.collection.collection.ViewComponent.dependents

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.impl.lobby.collection.collection.ViewComponent"
}

### gui.impl.lobby.collection.collection.ViewComponent.getChildByPosId

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, posId)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.collection.collection.ViewComponent"
}

### gui.impl.lobby.collection.collection.ViewComponent.isEnabled

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.collection.collection.ViewComponent"
}

### gui.impl.lobby.collection.collection.ViewComponent.prepare

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.collection.collection.ViewComponent"
}

### gui.impl.lobby.collection.collection.ViewComponent.setEnabled

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, value)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.collection.collection.ViewComponent"
}

### gui.impl.lobby.collection.collection.ViewStatus

- Type: class
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "attribute_count": 8, 
  "attribute_names": [
    "CREATED", 
    "DESTROYED", 
    "DESTROYING", 
    "LOADED", 
    "LOADING", 
    "UNDEFINED"
  ], 
  "bases": [
    "shared_utils.CONST_CONTAINER"
  ]
}

**Additional Topics:** Equipment and Consumables

### gui.impl.lobby.collection.collection.Waiting

- Type: class
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "attribute_count": 21, 
  "attribute_names": [
    "_Waiting__appLoader", 
    "_Waiting__getWaiting", 
    "cancelCallback", 
    "close", 
    "getSuspendedWaiting", 
    "getWaiting", 
    "getWaitingView", 
    "hide", 
    "isOpened", 
    "isResumeLocked", 
    "isSuspended", 
    "isVisible", 
    "resume", 
    "rollback", 
    "show", 
    "snapshort", 
    "suspend"
  ], 
  "bases": [
    "__builtin__.object"
  ]
}

**Additional Topics:** Equipment and Consumables

### gui.impl.lobby.collection.collection.Waiting._Waiting__getWaiting

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (cls)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.collection.collection.Waiting"
}

**Additional Topics:** Equipment and Consumables

### gui.impl.lobby.collection.collection.Waiting.cancelCallback

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (cls)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.collection.collection.Waiting"
}

**Additional Topics:** Client-Server Communication, Equipment and Consumables, Events and Handlers

### gui.impl.lobby.collection.collection.Waiting.close

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (cls)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.collection.collection.Waiting"
}

**Additional Topics:** Equipment and Consumables

### gui.impl.lobby.collection.collection.Waiting.getSuspendedWaiting

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (cls, msg)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.collection.collection.Waiting"
}

**Additional Topics:** Equipment and Consumables

### gui.impl.lobby.collection.collection.Waiting.getWaiting

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (cls, msg)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.collection.collection.Waiting"
}

**Additional Topics:** Equipment and Consumables

### gui.impl.lobby.collection.collection.Waiting.getWaitingView

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (cls, overlapsUI)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.collection.collection.Waiting"
}

**Additional Topics:** Equipment and Consumables

### gui.impl.lobby.collection.collection.Waiting.hide

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (cls, message)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.collection.collection.Waiting"
}

**Additional Topics:** Equipment and Consumables

### gui.impl.lobby.collection.collection.Waiting.isOpened

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (cls, msg)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.collection.collection.Waiting"
}

**Additional Topics:** Equipment and Consumables

### gui.impl.lobby.collection.collection.Waiting.isResumeLocked

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (cls)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.collection.collection.Waiting"
}

**Additional Topics:** Equipment and Consumables

### gui.impl.lobby.collection.collection.Waiting.isSuspended

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (cls)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.collection.collection.Waiting"
}

**Additional Topics:** Equipment and Consumables

### gui.impl.lobby.collection.collection.Waiting.isVisible

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (cls)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.collection.collection.Waiting"
}

**Additional Topics:** Equipment and Consumables

### gui.impl.lobby.collection.collection.Waiting.resume

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.collection.collection.Waiting"
}

**Additional Topics:** Equipment and Consumables

### gui.impl.lobby.collection.collection.Waiting.rollback

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (cls)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.collection.collection.Waiting"
}

**Additional Topics:** Equipment and Consumables

### gui.impl.lobby.collection.collection.Waiting.show

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.collection.collection.Waiting"
}

**Additional Topics:** Equipment and Consumables

### gui.impl.lobby.collection.collection.Waiting.snapshort

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (cls)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.collection.collection.Waiting"
}

**Additional Topics:** Equipment and Consumables

### gui.impl.lobby.collection.collection.Waiting.suspend

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.collection.collection.Waiting"
}

**Additional Topics:** Equipment and Consumables

### gui.impl.lobby.collection.collection.WindowFlags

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

**Additional Topics:** Equipment and Consumables

### gui.impl.lobby.collection.collection.WindowImpl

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

**Additional Topics:** Equipment and Consumables

### gui.impl.lobby.collection.collection.WindowImpl._onClosed

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.collection.collection.WindowImpl"
}

**Additional Topics:** Equipment and Consumables

### gui.impl.lobby.collection.collection.WindowImpl._onDecoratorReady

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.collection.collection.WindowImpl"
}

**Additional Topics:** Equipment and Consumables, Python API and Object Model

### gui.impl.lobby.collection.collection.WindowImpl._onDecoratorReleased

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.collection.collection.WindowImpl"
}

**Additional Topics:** Equipment and Consumables, Python API and Object Model

### gui.impl.lobby.collection.collection.WindowImpl._onMinimize

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.collection.collection.WindowImpl"
}

**Additional Topics:** Equipment and Consumables

### gui.impl.lobby.collection.collection.WindowImpl.area

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.impl.lobby.collection.collection.WindowImpl"
}

**Additional Topics:** Equipment and Consumables

### gui.impl.lobby.collection.collection.WindowImpl.cascade

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.collection.collection.WindowImpl"
}

**Additional Topics:** Equipment and Consumables

### gui.impl.lobby.collection.collection.WindowImpl.center

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.collection.collection.WindowImpl"
}

**Additional Topics:** Equipment and Consumables

### gui.impl.lobby.collection.collection.WindowImpl.move

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.collection.collection.WindowImpl"
}

**Additional Topics:** Equipment and Consumables

### gui.impl.lobby.collection.collection.WindowImpl.windowModel

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.impl.lobby.collection.collection.WindowImpl"
}

**Additional Topics:** Battle Modes and Scenarios, Equipment and Consumables

### gui.impl.lobby.collection.collection._INITIAL_PAGE

- Type: constant
- Evidence Levels: CONFIRMED

**Representation:**

-1

**Attributes and Metadata (JSON):**

{
  "value_type": "__builtin__.int"
}

**Additional Topics:** Equipment and Consumables

### gui.impl.lobby.collection.collection._logger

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

**Additional Topics:** Equipment and Consumables, Logging and Diagnostics

### gui.impl.lobby.collection.collection.composeBonuses

- Type: function
- Evidence Levels: CONFIRMED
- Signature: (bonuses)

**Attributes and Metadata (JSON):**

{
  "callable": true
}

**Additional Topics:** Equipment and Consumables

### gui.impl.lobby.collection.collection.createBackportTooltipDecorator

- Type: function
- Evidence Levels: CONFIRMED
- Signature: ()

**Attributes and Metadata (JSON):**

{
  "callable": true
}

**Additional Topics:** Equipment and Consumables, Python API and Object Model

### gui.impl.lobby.collection.collection.getCollectionsBonusPacker

- Type: function
- Evidence Levels: CONFIRMED
- Signature: ()

**Attributes and Metadata (JSON):**

{
  "callable": true
}

**Additional Topics:** Equipment and Consumables

### gui.impl.lobby.collection.collection.getItemResKey

- Type: function
- Evidence Levels: CONFIRMED
- Signature: (collectionId, item)

**Attributes and Metadata (JSON):**

{
  "callable": true
}

**Additional Topics:** Equipment and Consumables

### gui.impl.lobby.collection.collection.getShownNewItemsCount

- Type: function
- Evidence Levels: CONFIRMED
- Signature: (collectionId)

**Attributes and Metadata (JSON):**

{
  "callable": true
}

**Additional Topics:** Equipment and Consumables

### gui.impl.lobby.collection.collection.isItemNew

- Type: function
- Evidence Levels: CONFIRMED
- Signature: (collectionId, itemId)

**Attributes and Metadata (JSON):**

{
  "callable": true
}

**Additional Topics:** Equipment and Consumables

### gui.impl.lobby.collection.collection.isRewardNew

- Type: function
- Evidence Levels: CONFIRMED
- Signature: (collectionId, requiredCount)

**Attributes and Metadata (JSON):**

{
  "callable": true
}

**Additional Topics:** Equipment and Consumables, Progression and Economy

### gui.impl.lobby.collection.collection.isTutorialCompleted

- Type: function
- Evidence Levels: CONFIRMED
- Signature: (collectionId)

**Attributes and Metadata (JSON):**

{
  "callable": true
}

**Additional Topics:** Equipment and Consumables

### gui.impl.lobby.collection.collection.makeImageID

- Type: function
- Evidence Levels: CONFIRMED
- Signature: (group, sub, name)

**Attributes and Metadata (JSON):**

{
  "callable": true
}

**Additional Topics:** Equipment and Consumables

### gui.impl.lobby.collection.collection.packBonusModelAndTooltipData

- Type: function
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "callable": true
}

**Additional Topics:** Battle Modes and Scenarios, Equipment and Consumables

### gui.impl.lobby.collection.collection.replaceNoneKwargsModel

- Type: function
- Evidence Levels: CONFIRMED
- Signature: (func)

**Attributes and Metadata (JSON):**

{
  "callable": true
}

**Additional Topics:** Battle Modes and Scenarios, Equipment and Consumables

### gui.impl.lobby.collection.collection.setCollectionRenewSeen

- Type: function
- Evidence Levels: CONFIRMED
- Signature: (collectionID)

**Attributes and Metadata (JSON):**

{
  "callable": true
}

**Additional Topics:** Equipment and Consumables

### gui.impl.lobby.collection.collection.setCollectionTutorialCompleted

- Type: function
- Evidence Levels: CONFIRMED
- Signature: (collectionId)

**Attributes and Metadata (JSON):**

{
  "callable": true
}

**Additional Topics:** Equipment and Consumables

### gui.impl.lobby.collection.collection.setItemShown

- Type: function
- Evidence Levels: CONFIRMED
- Signature: (collectionId, itemId)

**Attributes and Metadata (JSON):**

{
  "callable": true
}

**Additional Topics:** Equipment and Consumables

### gui.impl.lobby.collection.collection.setRewardShown

- Type: function
- Evidence Levels: CONFIRMED
- Signature: (collectionId, requiredCount)

**Attributes and Metadata (JSON):**

{
  "callable": true
}

**Additional Topics:** Equipment and Consumables, Progression and Economy

### gui.impl.lobby.collection.collection.setShownNewItemsCount

- Type: function
- Evidence Levels: CONFIRMED
- Signature: (collectionId, itemCount)

**Attributes and Metadata (JSON):**

{
  "callable": true
}

**Additional Topics:** Equipment and Consumables

### gui.impl.lobby.collection.collection.showCollectionItemPreviewWindow

- Type: function
- Evidence Levels: CONFIRMED
- Signature: (*args, **kwargs)

**Attributes and Metadata (JSON):**

{
  "callable": true
}

### gui.impl.lobby.collection.collection.showHangar

- Type: function
- Evidence Levels: CONFIRMED
- Signature: ()

**Attributes and Metadata (JSON):**

{
  "callable": true
}

**Additional Topics:** Equipment and Consumables, Hangar and Garage

## Relationships

- gui.impl.lobby.collection.collection.CollectionItemTooltipView - **INHERITS** -> gui.impl.pub.view_impl.ViewImpl (Runtime class __bases__)
- gui.impl.lobby.collection.collection.CollectionItemTooltipView - **DECLARES_METHOD** -> gui.impl.lobby.collection.collection.CollectionItemTooltipView._CollectionItemTooltipView__getDescription (Runtime class dictionary)
- gui.impl.lobby.collection.collection.CollectionItemTooltipView - **DECLARES_METHOD** -> gui.impl.lobby.collection.collection.CollectionItemTooltipView._onLoading (Runtime class dictionary)
- gui.impl.lobby.collection.collection.CollectionItemTooltipView - **DECLARES_PROPERTY** -> gui.impl.lobby.collection.collection.CollectionItemTooltipView.viewModel (Runtime property descriptor)
- gui.impl.lobby.collection.collection.CollectionItemTooltipView - **DECLARES_METHOD** -> gui.impl.lobby.collection.collection.CollectionItemTooltipView._CollectionItemTooltipView__getImage (Runtime class dictionary)
- gui.impl.lobby.collection.collection.Group - **INHERITS** -> __builtin__.str (Runtime class __bases__)
- gui.impl.lobby.collection.collection.Group - **INHERITS** -> enum.Enum (Runtime class __bases__)
- gui.impl.lobby.collection.collection.Group - **DECLARES_METHOD** -> gui.impl.lobby.collection.collection.Group._member_type_ (Runtime class dictionary)
- gui.impl.lobby.collection.collection.Sub - **INHERITS** -> __builtin__.str (Runtime class __bases__)
- gui.impl.lobby.collection.collection.Sub - **INHERITS** -> enum.Enum (Runtime class __bases__)
- gui.impl.lobby.collection.collection.Sub - **DECLARES_METHOD** -> gui.impl.lobby.collection.collection.Sub._member_type_ (Runtime class dictionary)
- gui.impl.lobby.collection.collection.PageBackgroundsModel - **INHERITS** -> frameworks.wulf.view.view_model.ViewModel (Runtime class __bases__)
- gui.impl.lobby.collection.collection.PageBackgroundsModel - **DECLARES_METHOD** -> gui.impl.lobby.collection.collection.PageBackgroundsModel.getMain (Runtime class dictionary)
- gui.impl.lobby.collection.collection.PageBackgroundsModel - **DECLARES_METHOD** -> gui.impl.lobby.collection.collection.PageBackgroundsModel._initialize (Runtime class dictionary)
- gui.impl.lobby.collection.collection.PageBackgroundsModel - **DECLARES_METHOD** -> gui.impl.lobby.collection.collection.PageBackgroundsModel.getLogicalCircuit (Runtime class dictionary)
- gui.impl.lobby.collection.collection.PageBackgroundsModel - **DECLARES_METHOD** -> gui.impl.lobby.collection.collection.PageBackgroundsModel.setLogicalCircuit (Runtime class dictionary)
- gui.impl.lobby.collection.collection.PageBackgroundsModel - **DECLARES_METHOD** -> gui.impl.lobby.collection.collection.PageBackgroundsModel.setMain (Runtime class dictionary)
- gui.impl.lobby.collection.collection.EVENT_BUS_SCOPE - **INHERITS** -> __builtin__.object (Runtime class __bases__)
- gui.impl.lobby.collection.collection.Waiting - **INHERITS** -> __builtin__.object (Runtime class __bases__)
- gui.impl.lobby.collection.collection.Waiting - **DECLARES_METHOD** -> gui.impl.lobby.collection.collection.Waiting.cancelCallback (Runtime class dictionary)
- gui.impl.lobby.collection.collection.Waiting - **DECLARES_METHOD** -> gui.impl.lobby.collection.collection.Waiting.isOpened (Runtime class dictionary)
- gui.impl.lobby.collection.collection.Waiting - **DECLARES_METHOD** -> gui.impl.lobby.collection.collection.Waiting.rollback (Runtime class dictionary)
- gui.impl.lobby.collection.collection.Waiting - **DECLARES_METHOD** -> gui.impl.lobby.collection.collection.Waiting.show (Runtime class dictionary)
- gui.impl.lobby.collection.collection.Waiting - **DECLARES_METHOD** -> gui.impl.lobby.collection.collection.Waiting.isResumeLocked (Runtime class dictionary)
- gui.impl.lobby.collection.collection.Waiting - **DECLARES_METHOD** -> gui.impl.lobby.collection.collection.Waiting.snapshort (Runtime class dictionary)
- gui.impl.lobby.collection.collection.Waiting - **DECLARES_METHOD** -> gui.impl.lobby.collection.collection.Waiting.close (Runtime class dictionary)
- gui.impl.lobby.collection.collection.Waiting - **DECLARES_METHOD** -> gui.impl.lobby.collection.collection.Waiting.hide (Runtime class dictionary)
- gui.impl.lobby.collection.collection.Waiting - **DECLARES_METHOD** -> gui.impl.lobby.collection.collection.Waiting.getSuspendedWaiting (Runtime class dictionary)
- gui.impl.lobby.collection.collection.Waiting - **DECLARES_METHOD** -> gui.impl.lobby.collection.collection.Waiting.resume (Runtime class dictionary)
- gui.impl.lobby.collection.collection.Waiting - **DECLARES_METHOD** -> gui.impl.lobby.collection.collection.Waiting.isSuspended (Runtime class dictionary)
- gui.impl.lobby.collection.collection.Waiting - **DECLARES_METHOD** -> gui.impl.lobby.collection.collection.Waiting.isVisible (Runtime class dictionary)
- gui.impl.lobby.collection.collection.Waiting - **DECLARES_METHOD** -> gui.impl.lobby.collection.collection.Waiting.suspend (Runtime class dictionary)
- gui.impl.lobby.collection.collection.Waiting - **DECLARES_METHOD** -> gui.impl.lobby.collection.collection.Waiting.getWaiting (Runtime class dictionary)
- gui.impl.lobby.collection.collection.Waiting - **DECLARES_METHOD** -> gui.impl.lobby.collection.collection.Waiting.getWaitingView (Runtime class dictionary)
- gui.impl.lobby.collection.collection.Waiting - **DECLARES_METHOD** -> gui.impl.lobby.collection.collection.Waiting._Waiting__getWaiting (Runtime class dictionary)
- gui.impl.lobby.collection.collection.WindowImpl - **INHERITS** -> frameworks.wulf.windows_system.window.Window (Runtime class __bases__)
- gui.impl.lobby.collection.collection.WindowImpl - **DECLARES_METHOD** -> gui.impl.lobby.collection.collection.WindowImpl._onClosed (Runtime class dictionary)
- gui.impl.lobby.collection.collection.WindowImpl - **DECLARES_METHOD** -> gui.impl.lobby.collection.collection.WindowImpl._onMinimize (Runtime class dictionary)
- gui.impl.lobby.collection.collection.WindowImpl - **DECLARES_METHOD** -> gui.impl.lobby.collection.collection.WindowImpl.center (Runtime class dictionary)
- gui.impl.lobby.collection.collection.WindowImpl - **DECLARES_PROPERTY** -> gui.impl.lobby.collection.collection.WindowImpl.area (Runtime property descriptor)
- gui.impl.lobby.collection.collection.WindowImpl - **DECLARES_METHOD** -> gui.impl.lobby.collection.collection.WindowImpl.move (Runtime class dictionary)
- gui.impl.lobby.collection.collection.WindowImpl - **DECLARES_METHOD** -> gui.impl.lobby.collection.collection.WindowImpl.cascade (Runtime class dictionary)
- gui.impl.lobby.collection.collection.WindowImpl - **DECLARES_METHOD** -> gui.impl.lobby.collection.collection.WindowImpl._onDecoratorReleased (Runtime class dictionary)
- gui.impl.lobby.collection.collection.WindowImpl - **DECLARES_PROPERTY** -> gui.impl.lobby.collection.collection.WindowImpl.windowModel (Runtime property descriptor)
- gui.impl.lobby.collection.collection.WindowImpl - **DECLARES_METHOD** -> gui.impl.lobby.collection.collection.WindowImpl._onDecoratorReady (Runtime class dictionary)
- gui.impl.lobby.collection.collection.ItemState - **INHERITS** -> enum.Enum (Runtime class __bases__)
- gui.impl.lobby.collection.collection.ItemState - **DECLARES_METHOD** -> gui.impl.lobby.collection.collection.ItemState._member_type_ (Runtime class dictionary)
- gui.impl.lobby.collection.collection.ViewComponent - **INHERITS** -> gui.impl.pub.view_impl.ViewImpl (Runtime class __bases__)
- gui.impl.lobby.collection.collection.ViewComponent - **DECLARES_METHOD** -> gui.impl.lobby.collection.collection.ViewComponent.setEnabled (Runtime class dictionary)
- gui.impl.lobby.collection.collection.ViewComponent - **DECLARES_METHOD** -> gui.impl.lobby.collection.collection.ViewComponent._ViewComponent__constructChildFromFactory (Runtime class dictionary)
- gui.impl.lobby.collection.collection.ViewComponent - **DECLARES_METHOD** -> gui.impl.lobby.collection.collection.ViewComponent._finalize (Runtime class dictionary)
- gui.impl.lobby.collection.collection.ViewComponent - **DECLARES_METHOD** -> gui.impl.lobby.collection.collection.ViewComponent._initChildren (Runtime class dictionary)
- gui.impl.lobby.collection.collection.ViewComponent - **DECLARES_METHOD** -> gui.impl.lobby.collection.collection.ViewComponent._prepareChild (Runtime class dictionary)
- gui.impl.lobby.collection.collection.ViewComponent - **DECLARES_PROPERTY** -> gui.impl.lobby.collection.collection.ViewComponent.dependencies (Runtime property descriptor)
- gui.impl.lobby.collection.collection.ViewComponent - **DECLARES_METHOD** -> gui.impl.lobby.collection.collection.ViewComponent.getChildByPosId (Runtime class dictionary)
- gui.impl.lobby.collection.collection.ViewComponent - **DECLARES_METHOD** -> gui.impl.lobby.collection.collection.ViewComponent._setChild (Runtime class dictionary)
- gui.impl.lobby.collection.collection.ViewComponent - **DECLARES_METHOD** -> gui.impl.lobby.collection.collection.ViewComponent._registerChild (Runtime class dictionary)
- gui.impl.lobby.collection.collection.ViewComponent - **DECLARES_METHOD** -> gui.impl.lobby.collection.collection.ViewComponent._constructChild (Runtime class dictionary)
- gui.impl.lobby.collection.collection.ViewComponent - **DECLARES_METHOD** -> gui.impl.lobby.collection.collection.ViewComponent.prepare (Runtime class dictionary)
- gui.impl.lobby.collection.collection.ViewComponent - **DECLARES_METHOD** -> gui.impl.lobby.collection.collection.ViewComponent._onLoading (Runtime class dictionary)
- gui.impl.lobby.collection.collection.ViewComponent - **DECLARES_METHOD** -> gui.impl.lobby.collection.collection.ViewComponent._prepareChildren (Runtime class dictionary)
- gui.impl.lobby.collection.collection.ViewComponent - **DECLARES_METHOD** -> gui.impl.lobby.collection.collection.ViewComponent._removeChildren (Runtime class dictionary)
- gui.impl.lobby.collection.collection.ViewComponent - **DECLARES_METHOD** -> gui.impl.lobby.collection.collection.ViewComponent._getChildComponents (Runtime class dictionary)
- gui.impl.lobby.collection.collection.ViewComponent - **DECLARES_METHOD** -> gui.impl.lobby.collection.collection.ViewComponent._unregisterChild (Runtime class dictionary)
- gui.impl.lobby.collection.collection.ViewComponent - **DECLARES_METHOD** -> gui.impl.lobby.collection.collection.ViewComponent._getRoot (Runtime class dictionary)
- gui.impl.lobby.collection.collection.ViewComponent - **DECLARES_PROPERTY** -> gui.impl.lobby.collection.collection.ViewComponent.dependents (Runtime property descriptor)
- gui.impl.lobby.collection.collection.ViewComponent - **DECLARES_METHOD** -> gui.impl.lobby.collection.collection.ViewComponent._getChild (Runtime class dictionary)
- gui.impl.lobby.collection.collection.ViewComponent - **DECLARES_METHOD** -> gui.impl.lobby.collection.collection.ViewComponent.isEnabled (Runtime class dictionary)
- gui.impl.lobby.collection.collection.ViewComponent - **DECLARES_METHOD** -> gui.impl.lobby.collection.collection.ViewComponent._ViewComponent__onChildEnabledChanged (Runtime class dictionary)
- gui.impl.lobby.collection.collection.ICollectionsSystemController - **INHERITS** -> skeletons.gui.game_control.IGameController (Runtime class __bases__)
- gui.impl.lobby.collection.collection.ICollectionsSystemController - **DECLARES_METHOD** -> gui.impl.lobby.collection.collection.ICollectionsSystemController.getCollectionIDs (Runtime class dictionary)
- gui.impl.lobby.collection.collection.ICollectionsSystemController - **DECLARES_METHOD** -> gui.impl.lobby.collection.collection.ICollectionsSystemController.getNewCollectionItemCount (Runtime class dictionary)
- gui.impl.lobby.collection.collection.ICollectionsSystemController - **DECLARES_METHOD** -> gui.impl.lobby.collection.collection.ICollectionsSystemController.getCollectionItem (Runtime class dictionary)
- gui.impl.lobby.collection.collection.ICollectionsSystemController - **DECLARES_METHOD** -> gui.impl.lobby.collection.collection.ICollectionsSystemController.isItemReceived (Runtime class dictionary)
- gui.impl.lobby.collection.collection.ICollectionsSystemController - **DECLARES_METHOD** -> gui.impl.lobby.collection.collection.ICollectionsSystemController.getCollection (Runtime class dictionary)
- gui.impl.lobby.collection.collection.ICollectionsSystemController - **DECLARES_METHOD** -> gui.impl.lobby.collection.collection.ICollectionsSystemController.getLinkedCollections (Runtime class dictionary)
- gui.impl.lobby.collection.collection.ICollectionsSystemController - **DECLARES_METHOD** -> gui.impl.lobby.collection.collection.ICollectionsSystemController.getMaxProgressItemCount (Runtime class dictionary)
- gui.impl.lobby.collection.collection.ICollectionsSystemController - **DECLARES_METHOD** -> gui.impl.lobby.collection.collection.ICollectionsSystemController.getCollectionByName (Runtime class dictionary)
- gui.impl.lobby.collection.collection.ICollectionsSystemController - **DECLARES_METHOD** -> gui.impl.lobby.collection.collection.ICollectionsSystemController.getNewLinkedCollectionsItemCount (Runtime class dictionary)
- gui.impl.lobby.collection.collection.ICollectionsSystemController - **DECLARES_METHOD** -> gui.impl.lobby.collection.collection.ICollectionsSystemController.isRelatedEventActive (Runtime class dictionary)
- gui.impl.lobby.collection.collection.ICollectionsSystemController - **DECLARES_METHOD** -> gui.impl.lobby.collection.collection.ICollectionsSystemController.isEnabled (Runtime class dictionary)
- gui.impl.lobby.collection.collection.ICollectionsSystemController - **DECLARES_PROPERTY** -> gui.impl.lobby.collection.collection.ICollectionsSystemController.cache (Runtime property descriptor)
- gui.impl.lobby.collection.collection.ICollectionsSystemController - **DECLARES_METHOD** -> gui.impl.lobby.collection.collection.ICollectionsSystemController.isRewardReceived (Runtime class dictionary)
- gui.impl.lobby.collection.collection.ICollectionsSystemController - **DECLARES_METHOD** -> gui.impl.lobby.collection.collection.ICollectionsSystemController.isCollectionCompleted (Runtime class dictionary)
- gui.impl.lobby.collection.collection.ICollectionsSystemController - **DECLARES_METHOD** -> gui.impl.lobby.collection.collection.ICollectionsSystemController.getMaxItemCount (Runtime class dictionary)
- gui.impl.lobby.collection.collection.ICollectionsSystemController - **DECLARES_METHOD** -> gui.impl.lobby.collection.collection.ICollectionsSystemController.getReceivedItemCount (Runtime class dictionary)
- gui.impl.lobby.collection.collection.ICollectionsSystemController - **DECLARES_METHOD** -> gui.impl.lobby.collection.collection.ICollectionsSystemController.getCollections (Runtime class dictionary)
- gui.impl.lobby.collection.collection.ICollectionsSystemController - **DECLARES_METHOD** -> gui.impl.lobby.collection.collection.ICollectionsSystemController.getReceivedProgressItemCount (Runtime class dictionary)
- gui.impl.lobby.collection.collection.CollectionWindow - **INHERITS** -> gui.impl.pub.window_impl.WindowImpl (Runtime class __bases__)
- gui.impl.lobby.collection.collection.RewardState - **INHERITS** -> enum.Enum (Runtime class __bases__)
- gui.impl.lobby.collection.collection.RewardState - **DECLARES_METHOD** -> gui.impl.lobby.collection.collection.RewardState._member_type_ (Runtime class dictionary)
- gui.impl.lobby.collection.collection.CollectionView - **INHERITS** -> gui.impl.pub.view_component.ViewComponent (Runtime class __bases__)
- gui.impl.lobby.collection.collection.CollectionView - **DECLARES_METHOD** -> gui.impl.lobby.collection.collection.CollectionView._CollectionView__getRewardState (Runtime class dictionary)
- gui.impl.lobby.collection.collection.CollectionView - **DECLARES_METHOD** -> gui.impl.lobby.collection.collection.CollectionView._CollectionView__onClose (Runtime class dictionary)
- gui.impl.lobby.collection.collection.CollectionView - **DECLARES_METHOD** -> gui.impl.lobby.collection.collection.CollectionView._CollectionView__onSetItemReceived (Runtime class dictionary)
- gui.impl.lobby.collection.collection.CollectionView - **DECLARES_METHOD** -> gui.impl.lobby.collection.collection.CollectionView.getTooltipData (Runtime class dictionary)
- gui.impl.lobby.collection.collection.CollectionView - **DECLARES_METHOD** -> gui.impl.lobby.collection.collection.CollectionView.getContext (Runtime class dictionary)
- gui.impl.lobby.collection.collection.CollectionView - **DECLARES_METHOD** -> gui.impl.lobby.collection.collection.CollectionView._CollectionView__onContentUpdated (Runtime class dictionary)
- gui.impl.lobby.collection.collection.CollectionView - **DECLARES_METHOD** -> gui.impl.lobby.collection.collection.CollectionView._CollectionView__fillItemModel (Runtime class dictionary)
- gui.impl.lobby.collection.collection.CollectionView - **DECLARES_METHOD** -> gui.impl.lobby.collection.collection.CollectionView._CollectionView__fillPagesBackgrounds (Runtime class dictionary)
- gui.impl.lobby.collection.collection.CollectionView - **DECLARES_METHOD** -> gui.impl.lobby.collection.collection.CollectionView._CollectionView__fillTabs (Runtime class dictionary)
- gui.impl.lobby.collection.collection.CollectionView - **DECLARES_METHOD** -> gui.impl.lobby.collection.collection.CollectionView._CollectionView__updateContentData (Runtime class dictionary)
- gui.impl.lobby.collection.collection.CollectionView - **DECLARES_METHOD** -> gui.impl.lobby.collection.collection.CollectionView._CollectionView__fillItems (Runtime class dictionary)
- gui.impl.lobby.collection.collection.CollectionView - **DECLARES_METHOD** -> gui.impl.lobby.collection.collection.CollectionView._CollectionView__fillRewardsInfo (Runtime class dictionary)
- gui.impl.lobby.collection.collection.CollectionView - **DECLARES_METHOD** -> gui.impl.lobby.collection.collection.CollectionView._CollectionView__onFinishTutorial (Runtime class dictionary)
- gui.impl.lobby.collection.collection.CollectionView - **DECLARES_METHOD** -> gui.impl.lobby.collection.collection.CollectionView._CollectionView__onBalanceUpdated (Runtime class dictionary)
- gui.impl.lobby.collection.collection.CollectionView - **DECLARES_METHOD** -> gui.impl.lobby.collection.collection.CollectionView.createToolTip (Runtime class dictionary)
- gui.impl.lobby.collection.collection.CollectionView - **DECLARES_METHOD** -> gui.impl.lobby.collection.collection.CollectionView._CollectionView__fillProgression (Runtime class dictionary)
- gui.impl.lobby.collection.collection.CollectionView - **DECLARES_METHOD** -> gui.impl.lobby.collection.collection.CollectionView._CollectionView__onSettingsChanged (Runtime class dictionary)
- gui.impl.lobby.collection.collection.CollectionView - **DECLARES_METHOD** -> gui.impl.lobby.collection.collection.CollectionView._CollectionView__clearContent (Runtime class dictionary)
- gui.impl.lobby.collection.collection.CollectionView - **DECLARES_METHOD** -> gui.impl.lobby.collection.collection.CollectionView._CollectionView__fillTabData (Runtime class dictionary)
- gui.impl.lobby.collection.collection.CollectionView - **DECLARES_METHOD** -> gui.impl.lobby.collection.collection.CollectionView.createToolTipContent (Runtime class dictionary)
- gui.impl.lobby.collection.collection.CollectionView - **DECLARES_METHOD** -> gui.impl.lobby.collection.collection.CollectionView._CollectionView__onSetProgressItemsReceived (Runtime class dictionary)
- gui.impl.lobby.collection.collection.CollectionView - **DECLARES_METHOD** -> gui.impl.lobby.collection.collection.CollectionView._onLoaded (Runtime class dictionary)
- gui.impl.lobby.collection.collection.CollectionView - **DECLARES_METHOD** -> gui.impl.lobby.collection.collection.CollectionView._CollectionView__onTabSelected (Runtime class dictionary)
- gui.impl.lobby.collection.collection.CollectionView - **DECLARES_PROPERTY** -> gui.impl.lobby.collection.collection.CollectionView.viewModel (Runtime property descriptor)
- gui.impl.lobby.collection.collection.CollectionView - **DECLARES_METHOD** -> gui.impl.lobby.collection.collection.CollectionView._finalize (Runtime class dictionary)
- gui.impl.lobby.collection.collection.CollectionView - **DECLARES_METHOD** -> gui.impl.lobby.collection.collection.CollectionView._CollectionView__onOpenItemPreview (Runtime class dictionary)
- gui.impl.lobby.collection.collection.CollectionView - **DECLARES_METHOD** -> gui.impl.lobby.collection.collection.CollectionView._CollectionView__getItemState (Runtime class dictionary)
- gui.impl.lobby.collection.collection.CollectionView - **DECLARES_METHOD** -> gui.impl.lobby.collection.collection.CollectionView._CollectionView__showWaiting (Runtime class dictionary)
- gui.impl.lobby.collection.collection.CollectionView - **DECLARES_METHOD** -> gui.impl.lobby.collection.collection.CollectionView._getEvents (Runtime class dictionary)
- gui.impl.lobby.collection.collection.CollectionView - **DECLARES_METHOD** -> gui.impl.lobby.collection.collection.CollectionView._CollectionView__hideWaiting (Runtime class dictionary)
- gui.impl.lobby.collection.collection.CollectionView - **DECLARES_METHOD** -> gui.impl.lobby.collection.collection.CollectionView._CollectionView__onViewLoaded (Runtime class dictionary)
- gui.impl.lobby.collection.collection.CollectionView - **DECLARES_METHOD** -> gui.impl.lobby.collection.collection.CollectionView._CollectionView__updateCurrentNewItems (Runtime class dictionary)
- gui.impl.lobby.collection.collection.CollectionView - **DECLARES_METHOD** -> gui.impl.lobby.collection.collection.CollectionView._CollectionView__getContent (Runtime class dictionary)
- gui.impl.lobby.collection.collection.CollectionView - **DECLARES_METHOD** -> gui.impl.lobby.collection.collection.CollectionView._CollectionView__onSetRewardReceived (Runtime class dictionary)
- gui.impl.lobby.collection.collection.CollectionView - **DECLARES_METHOD** -> gui.impl.lobby.collection.collection.CollectionView._CollectionView__fillProgressInfo (Runtime class dictionary)
- gui.impl.lobby.collection.collection.CollectionView - **DECLARES_METHOD** -> gui.impl.lobby.collection.collection.CollectionView._CollectionView__fillTabModel (Runtime class dictionary)
- gui.impl.lobby.collection.collection.CollectionView - **DECLARES_METHOD** -> gui.impl.lobby.collection.collection.CollectionView._CollectionView__generateContentData (Runtime class dictionary)
- gui.impl.lobby.collection.collection - **EXPOSES_RUNTIME_INSTANCE** -> BWLogging.BWLogger (Instance found in module global namespace)
- gui.impl.lobby.collection.collection - **IMPORTS** -> typing (Runtime module namespace reference)
- gui.impl.lobby.collection.collection.WindowFlags - **INHERITS** -> shared_utils.CONST_CONTAINER (Runtime class __bases__)
- gui.impl.lobby.collection.collection.RewardInfoModel - **INHERITS** -> frameworks.wulf.view.view_model.ViewModel (Runtime class __bases__)
- gui.impl.lobby.collection.collection.RewardInfoModel - **DECLARES_METHOD** -> gui.impl.lobby.collection.collection.RewardInfoModel.getRewards (Runtime class dictionary)
- gui.impl.lobby.collection.collection.RewardInfoModel - **DECLARES_METHOD** -> gui.impl.lobby.collection.collection.RewardInfoModel.getState (Runtime class dictionary)
- gui.impl.lobby.collection.collection.RewardInfoModel - **DECLARES_METHOD** -> gui.impl.lobby.collection.collection.RewardInfoModel._initialize (Runtime class dictionary)
- gui.impl.lobby.collection.collection.RewardInfoModel - **DECLARES_METHOD** -> gui.impl.lobby.collection.collection.RewardInfoModel.setRewards (Runtime class dictionary)
- gui.impl.lobby.collection.collection.RewardInfoModel - **DECLARES_METHOD** -> gui.impl.lobby.collection.collection.RewardInfoModel.setRequiredItemsCount (Runtime class dictionary)
- gui.impl.lobby.collection.collection.RewardInfoModel - **DECLARES_METHOD** -> gui.impl.lobby.collection.collection.RewardInfoModel.getRequiredItemsCount (Runtime class dictionary)
- gui.impl.lobby.collection.collection.RewardInfoModel - **DECLARES_METHOD** -> gui.impl.lobby.collection.collection.RewardInfoModel.getRewardsType (Runtime class dictionary)
- gui.impl.lobby.collection.collection.RewardInfoModel - **DECLARES_METHOD** -> gui.impl.lobby.collection.collection.RewardInfoModel.setState (Runtime class dictionary)
- gui.impl.lobby.collection.collection.TabModel - **INHERITS** -> frameworks.wulf.view.view_model.ViewModel (Runtime class __bases__)
- gui.impl.lobby.collection.collection.TabModel - **DECLARES_METHOD** -> gui.impl.lobby.collection.collection.TabModel._initialize (Runtime class dictionary)
- gui.impl.lobby.collection.collection.TabModel - **DECLARES_METHOD** -> gui.impl.lobby.collection.collection.TabModel.getHasNewItems (Runtime class dictionary)
- gui.impl.lobby.collection.collection.TabModel - **DECLARES_METHOD** -> gui.impl.lobby.collection.collection.TabModel.getCollectionName (Runtime class dictionary)
- gui.impl.lobby.collection.collection.TabModel - **DECLARES_METHOD** -> gui.impl.lobby.collection.collection.TabModel.setHasNewItems (Runtime class dictionary)
- gui.impl.lobby.collection.collection.TabModel - **DECLARES_METHOD** -> gui.impl.lobby.collection.collection.TabModel.setCollectionName (Runtime class dictionary)
- gui.impl.lobby.collection.collection.CollectionViewModel - **INHERITS** -> frameworks.wulf.view.view_model.ViewModel (Runtime class __bases__)
- gui.impl.lobby.collection.collection.CollectionViewModel - **DECLARES_METHOD** -> gui.impl.lobby.collection.collection.CollectionViewModel.setGeneralBackground (Runtime class dictionary)
- gui.impl.lobby.collection.collection.CollectionViewModel - **DECLARES_METHOD** -> gui.impl.lobby.collection.collection.CollectionViewModel.setIsTutorial (Runtime class dictionary)
- gui.impl.lobby.collection.collection.CollectionViewModel - **DECLARES_METHOD** -> gui.impl.lobby.collection.collection.CollectionViewModel.getMaxItemsCount (Runtime class dictionary)
- gui.impl.lobby.collection.collection.CollectionViewModel - **DECLARES_METHOD** -> gui.impl.lobby.collection.collection.CollectionViewModel.setPrevReceivedItemsCount (Runtime class dictionary)
- gui.impl.lobby.collection.collection.CollectionViewModel - **DECLARES_METHOD** -> gui.impl.lobby.collection.collection.CollectionViewModel.getPagesBackgrounds (Runtime class dictionary)
- gui.impl.lobby.collection.collection.CollectionViewModel - **DECLARES_METHOD** -> gui.impl.lobby.collection.collection.CollectionViewModel.getIsCompleted (Runtime class dictionary)
- gui.impl.lobby.collection.collection.CollectionViewModel - **DECLARES_METHOD** -> gui.impl.lobby.collection.collection.CollectionViewModel.getIsTutorial (Runtime class dictionary)
- gui.impl.lobby.collection.collection.CollectionViewModel - **DECLARES_METHOD** -> gui.impl.lobby.collection.collection.CollectionViewModel.setMaxItemsCount (Runtime class dictionary)
- gui.impl.lobby.collection.collection.CollectionViewModel - **DECLARES_METHOD** -> gui.impl.lobby.collection.collection.CollectionViewModel.getIsError (Runtime class dictionary)
- gui.impl.lobby.collection.collection.CollectionViewModel - **DECLARES_METHOD** -> gui.impl.lobby.collection.collection.CollectionViewModel.getPrevReceivedItemsCount (Runtime class dictionary)
- gui.impl.lobby.collection.collection.CollectionViewModel - **DECLARES_METHOD** -> gui.impl.lobby.collection.collection.CollectionViewModel.setReceivedItemsCount (Runtime class dictionary)
- gui.impl.lobby.collection.collection.CollectionViewModel - **DECLARES_METHOD** -> gui.impl.lobby.collection.collection.CollectionViewModel.getPagesBackgroundsType (Runtime class dictionary)
- gui.impl.lobby.collection.collection.CollectionViewModel - **DECLARES_METHOD** -> gui.impl.lobby.collection.collection.CollectionViewModel.getReceivedItemsCount (Runtime class dictionary)
- gui.impl.lobby.collection.collection.CollectionViewModel - **DECLARES_METHOD** -> gui.impl.lobby.collection.collection.CollectionViewModel.getTabs (Runtime class dictionary)
- gui.impl.lobby.collection.collection.CollectionViewModel - **DECLARES_METHOD** -> gui.impl.lobby.collection.collection.CollectionViewModel.setItems (Runtime class dictionary)
- gui.impl.lobby.collection.collection.CollectionViewModel - **DECLARES_METHOD** -> gui.impl.lobby.collection.collection.CollectionViewModel.getItems (Runtime class dictionary)
- gui.impl.lobby.collection.collection.CollectionViewModel - **DECLARES_METHOD** -> gui.impl.lobby.collection.collection.CollectionViewModel.getPage (Runtime class dictionary)
- gui.impl.lobby.collection.collection.CollectionViewModel - **DECLARES_METHOD** -> gui.impl.lobby.collection.collection.CollectionViewModel.setPagesBackgrounds (Runtime class dictionary)
- gui.impl.lobby.collection.collection.CollectionViewModel - **DECLARES_METHOD** -> gui.impl.lobby.collection.collection.CollectionViewModel.getRewardsInfo (Runtime class dictionary)
- gui.impl.lobby.collection.collection.CollectionViewModel - **DECLARES_METHOD** -> gui.impl.lobby.collection.collection.CollectionViewModel.getItemsType (Runtime class dictionary)
- gui.impl.lobby.collection.collection.CollectionViewModel - **DECLARES_METHOD** -> gui.impl.lobby.collection.collection.CollectionViewModel.setRewardsInfo (Runtime class dictionary)
- gui.impl.lobby.collection.collection.CollectionViewModel - **DECLARES_METHOD** -> gui.impl.lobby.collection.collection.CollectionViewModel.setPage (Runtime class dictionary)
- gui.impl.lobby.collection.collection.CollectionViewModel - **DECLARES_METHOD** -> gui.impl.lobby.collection.collection.CollectionViewModel.setCurrentCollection (Runtime class dictionary)
- gui.impl.lobby.collection.collection.CollectionViewModel - **DECLARES_METHOD** -> gui.impl.lobby.collection.collection.CollectionViewModel.getBackButtonText (Runtime class dictionary)
- gui.impl.lobby.collection.collection.CollectionViewModel - **DECLARES_METHOD** -> gui.impl.lobby.collection.collection.CollectionViewModel.setIsCompleted (Runtime class dictionary)
- gui.impl.lobby.collection.collection.CollectionViewModel - **DECLARES_METHOD** -> gui.impl.lobby.collection.collection.CollectionViewModel.getRewardsInfoType (Runtime class dictionary)
- gui.impl.lobby.collection.collection.CollectionViewModel - **DECLARES_METHOD** -> gui.impl.lobby.collection.collection.CollectionViewModel._initialize (Runtime class dictionary)
- gui.impl.lobby.collection.collection.CollectionViewModel - **DECLARES_METHOD** -> gui.impl.lobby.collection.collection.CollectionViewModel.getTabsType (Runtime class dictionary)
- gui.impl.lobby.collection.collection.CollectionViewModel - **DECLARES_METHOD** -> gui.impl.lobby.collection.collection.CollectionViewModel.setIsError (Runtime class dictionary)
- gui.impl.lobby.collection.collection.CollectionViewModel - **DECLARES_METHOD** -> gui.impl.lobby.collection.collection.CollectionViewModel.getGeneralBackground (Runtime class dictionary)
- gui.impl.lobby.collection.collection.CollectionViewModel - **DECLARES_METHOD** -> gui.impl.lobby.collection.collection.CollectionViewModel.getCurrentCollection (Runtime class dictionary)
- gui.impl.lobby.collection.collection.CollectionViewModel - **DECLARES_METHOD** -> gui.impl.lobby.collection.collection.CollectionViewModel.setTabs (Runtime class dictionary)
- gui.impl.lobby.collection.collection.CollectionViewModel - **DECLARES_METHOD** -> gui.impl.lobby.collection.collection.CollectionViewModel.setBackButtonText (Runtime class dictionary)
- gui.impl.lobby.collection.collection - **EXPOSES_RUNTIME_INSTANCE** -> sound_gui_manager.CommonSoundSpaceSettings (Instance found in module global namespace)
- gui.impl.lobby.collection.collection.BattlePassCoinTooltipView - **INHERITS** -> gui.impl.pub.view_impl.ViewImpl (Runtime class __bases__)
- gui.impl.lobby.collection.collection.BattlePassCoinTooltipView - **DECLARES_PROPERTY** -> gui.impl.lobby.collection.collection.BattlePassCoinTooltipView.viewModel (Runtime property descriptor)
- gui.impl.lobby.collection.collection - **IMPORTS** -> logging (Runtime module namespace reference)
- gui.impl.lobby.collection.collection.ViewStatus - **INHERITS** -> shared_utils.CONST_CONTAINER (Runtime class __bases__)
- gui.impl.lobby.collection.collection - **IMPORTS** -> gui.shared.events (Runtime module namespace reference)
- gui.impl.lobby.collection.collection - **IMPORTS** -> helpers.dependency (Runtime module namespace reference)
- gui.impl.lobby.collection.collection.ItemModel - **INHERITS** -> frameworks.wulf.view.view_model.ViewModel (Runtime class __bases__)
- gui.impl.lobby.collection.collection.ItemModel - **DECLARES_METHOD** -> gui.impl.lobby.collection.collection.ItemModel.getItemId (Runtime class dictionary)
- gui.impl.lobby.collection.collection.ItemModel - **DECLARES_METHOD** -> gui.impl.lobby.collection.collection.ItemModel.setReceivedImagePath (Runtime class dictionary)
- gui.impl.lobby.collection.collection.ItemModel - **DECLARES_METHOD** -> gui.impl.lobby.collection.collection.ItemModel._initialize (Runtime class dictionary)
- gui.impl.lobby.collection.collection.ItemModel - **DECLARES_METHOD** -> gui.impl.lobby.collection.collection.ItemModel.setItemId (Runtime class dictionary)
- gui.impl.lobby.collection.collection.ItemModel - **DECLARES_METHOD** -> gui.impl.lobby.collection.collection.ItemModel.setUnreceivedImagePath (Runtime class dictionary)
- gui.impl.lobby.collection.collection.ItemModel - **DECLARES_METHOD** -> gui.impl.lobby.collection.collection.ItemModel.getState (Runtime class dictionary)
- gui.impl.lobby.collection.collection.ItemModel - **DECLARES_METHOD** -> gui.impl.lobby.collection.collection.ItemModel.getReceivedImagePath (Runtime class dictionary)
- gui.impl.lobby.collection.collection.ItemModel - **DECLARES_METHOD** -> gui.impl.lobby.collection.collection.ItemModel.getUnreceivedImagePath (Runtime class dictionary)
- gui.impl.lobby.collection.collection.ItemModel - **DECLARES_METHOD** -> gui.impl.lobby.collection.collection.ItemModel.setState (Runtime class dictionary)