# gui.impl.lobby.lootbox_system.base.main_view

- **Source:** REPL
- **Source Status:** CONFIRMED
- **Topic:** User Interface
- **Identifier:** REPL://module/gui.impl.lobby.lootbox_system.base.main_view
- **Objects:** 120
- **Updated:** 2026-12-02 11:12:26

## Objects

### gui.impl.lobby.lootbox_system.base.main_view

- Type: module
- Evidence Levels: CONFIRMED

**Representation:**

scripts/client/gui/impl/lobby/lootbox_system/base/main_view.pyc

**Attributes and Metadata (JSON):**

{
  "attribute_count": 26, 
  "attribute_names": [
    "ILootBoxSystemController", 
    "LOOT_BOXES_INTRO_VIDEO_SHOWN", 
    "MainView", 
    "MainViewImpl", 
    "MainViewModel", 
    "MainViewPresenters", 
    "MainWindow", 
    "PresentersMap", 
    "R", 
    "SubViewID", 
    "TYPE_CHECKING", 
    "ViewID", 
    "Views", 
    "Waiting", 
    "WindowFlags", 
    "WindowImpl", 
    "dependency", 
    "deque", 
    "enterLootBoxesSoundState", 
    "exitLootBoxesSoundState"
  ]
}

**Additional Topics:** Equipment and Consumables, Platform and System Integration

### gui.impl.lobby.lootbox_system.base.main_view.ILootBoxSystemController

- Type: class
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "attribute_count": 33, 
  "attribute_names": [
    "eventNames", 
    "getActiveBoxes", 
    "getActiveEvents", 
    "getActiveTime", 
    "getBox", 
    "getBoxInfo", 
    "getBoxInfoByCategory", 
    "getBoxes", 
    "getBoxesCount", 
    "getBoxesCountToGuaranteed", 
    "getBoxesIDs", 
    "getBoxesInfo", 
    "getBoxesPriority", 
    "getPendingRerollRewards", 
    "getSetting", 
    "getStatistics", 
    "isActive", 
    "isAvailable", 
    "isEnabled", 
    "isEnoughMoneyForReroll", 
    "isLootBoxesAvailable", 
    "mainEntryPoint", 
    "onBoxesAvailabilityChanged", 
    "onBoxesConfigUpdated", 
    "onBoxesCountChanged", 
    "onBoxesInfoUpdated", 
    "onBoxesUpdated", 
    "onStatusChanged", 
    "resetStatistics", 
    "setSetting", 
    "useStats"
  ], 
  "bases": [
    "skeletons.gui.game_control.IGameController"
  ]
}

**Additional Topics:** Entities and Components, Equipment and Consumables, Platform and System Integration

### gui.impl.lobby.lootbox_system.base.main_view.ILootBoxSystemController.eventNames

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.impl.lobby.lootbox_system.base.main_view.ILootBoxSystemController"
}

**Additional Topics:** Entities and Components, Equipment and Consumables, Events and Handlers, Platform and System Integration

### gui.impl.lobby.lootbox_system.base.main_view.ILootBoxSystemController.getActiveBoxes

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.lootbox_system.base.main_view.ILootBoxSystemController"
}

**Additional Topics:** Entities and Components, Equipment and Consumables, Platform and System Integration

### gui.impl.lobby.lootbox_system.base.main_view.ILootBoxSystemController.getActiveEvents

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.lootbox_system.base.main_view.ILootBoxSystemController"
}

**Additional Topics:** Entities and Components, Equipment and Consumables, Events and Handlers, Platform and System Integration

### gui.impl.lobby.lootbox_system.base.main_view.ILootBoxSystemController.getActiveTime

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, eventName)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.lootbox_system.base.main_view.ILootBoxSystemController"
}

**Additional Topics:** Entities and Components, Equipment and Consumables, Platform and System Integration

### gui.impl.lobby.lootbox_system.base.main_view.ILootBoxSystemController.getBox

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, eventName, category)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.lootbox_system.base.main_view.ILootBoxSystemController"
}

**Additional Topics:** Entities and Components, Equipment and Consumables, Platform and System Integration

### gui.impl.lobby.lootbox_system.base.main_view.ILootBoxSystemController.getBoxInfo

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, boxID)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.lootbox_system.base.main_view.ILootBoxSystemController"
}

**Additional Topics:** Entities and Components, Equipment and Consumables, Platform and System Integration

### gui.impl.lobby.lootbox_system.base.main_view.ILootBoxSystemController.getBoxInfoByCategory

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, boxCategory)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.lootbox_system.base.main_view.ILootBoxSystemController"
}

**Additional Topics:** Entities and Components, Equipment and Consumables, Platform and System Integration

### gui.impl.lobby.lootbox_system.base.main_view.ILootBoxSystemController.getBoxes

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.lootbox_system.base.main_view.ILootBoxSystemController"
}

**Additional Topics:** Entities and Components, Equipment and Consumables, Platform and System Integration

### gui.impl.lobby.lootbox_system.base.main_view.ILootBoxSystemController.getBoxesCount

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.lootbox_system.base.main_view.ILootBoxSystemController"
}

**Additional Topics:** Entities and Components, Equipment and Consumables, Platform and System Integration

### gui.impl.lobby.lootbox_system.base.main_view.ILootBoxSystemController.getBoxesCountToGuaranteed

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, category)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.lootbox_system.base.main_view.ILootBoxSystemController"
}

**Additional Topics:** Entities and Components, Equipment and Consumables, Platform and System Integration

### gui.impl.lobby.lootbox_system.base.main_view.ILootBoxSystemController.getBoxesIDs

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, boxType)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.lootbox_system.base.main_view.ILootBoxSystemController"
}

**Additional Topics:** Entities and Components, Equipment and Consumables, Platform and System Integration

### gui.impl.lobby.lootbox_system.base.main_view.ILootBoxSystemController.getBoxesInfo

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.lootbox_system.base.main_view.ILootBoxSystemController"
}

**Additional Topics:** Entities and Components, Equipment and Consumables, Platform and System Integration

### gui.impl.lobby.lootbox_system.base.main_view.ILootBoxSystemController.getBoxesPriority

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, eventName)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.lootbox_system.base.main_view.ILootBoxSystemController"
}

**Additional Topics:** Entities and Components, Equipment and Consumables, Platform and System Integration

### gui.impl.lobby.lootbox_system.base.main_view.ILootBoxSystemController.getPendingRerollRewards

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, eventName, category)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.lootbox_system.base.main_view.ILootBoxSystemController"
}

**Additional Topics:** Entities and Components, Equipment and Consumables, Platform and System Integration, Progression and Economy

### gui.impl.lobby.lootbox_system.base.main_view.ILootBoxSystemController.getSetting

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, eventName, setting)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.lootbox_system.base.main_view.ILootBoxSystemController"
}

**Additional Topics:** Entities and Components, Equipment and Consumables, Platform and System Integration

### gui.impl.lobby.lootbox_system.base.main_view.ILootBoxSystemController.getStatistics

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.lootbox_system.base.main_view.ILootBoxSystemController"
}

**Additional Topics:** Statistics and Analytics, Entities and Components, Equipment and Consumables, Platform and System Integration

### gui.impl.lobby.lootbox_system.base.main_view.ILootBoxSystemController.isActive

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, eventName)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.lootbox_system.base.main_view.ILootBoxSystemController"
}

**Additional Topics:** Entities and Components, Equipment and Consumables, Platform and System Integration

### gui.impl.lobby.lootbox_system.base.main_view.ILootBoxSystemController.isAvailable

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, eventName)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.lootbox_system.base.main_view.ILootBoxSystemController"
}

**Additional Topics:** Entities and Components, Equipment and Consumables, Platform and System Integration

### gui.impl.lobby.lootbox_system.base.main_view.ILootBoxSystemController.isEnabled

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, eventName)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.lootbox_system.base.main_view.ILootBoxSystemController"
}

**Additional Topics:** Entities and Components, Equipment and Consumables, Platform and System Integration

### gui.impl.lobby.lootbox_system.base.main_view.ILootBoxSystemController.isEnoughMoneyForReroll

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, box)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.lootbox_system.base.main_view.ILootBoxSystemController"
}

**Additional Topics:** Entities and Components, Equipment and Consumables, Platform and System Integration

### gui.impl.lobby.lootbox_system.base.main_view.ILootBoxSystemController.isLootBoxesAvailable

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.impl.lobby.lootbox_system.base.main_view.ILootBoxSystemController"
}

**Additional Topics:** Entities and Components, Equipment and Consumables, Platform and System Integration

### gui.impl.lobby.lootbox_system.base.main_view.ILootBoxSystemController.mainEntryPoint

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.impl.lobby.lootbox_system.base.main_view.ILootBoxSystemController"
}

**Additional Topics:** Entities and Components, Equipment and Consumables, Platform and System Integration

### gui.impl.lobby.lootbox_system.base.main_view.ILootBoxSystemController.resetStatistics

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, boxIDs)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.lootbox_system.base.main_view.ILootBoxSystemController"
}

**Additional Topics:** Statistics and Analytics, Entities and Components, Equipment and Consumables, Platform and System Integration

### gui.impl.lobby.lootbox_system.base.main_view.ILootBoxSystemController.setSetting

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, eventName, setting, value)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.lootbox_system.base.main_view.ILootBoxSystemController"
}

**Additional Topics:** Entities and Components, Equipment and Consumables, Platform and System Integration

### gui.impl.lobby.lootbox_system.base.main_view.ILootBoxSystemController.useStats

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, eventName)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.lootbox_system.base.main_view.ILootBoxSystemController"
}

**Additional Topics:** Entities and Components, Equipment and Consumables, Platform and System Integration

### gui.impl.lobby.lootbox_system.base.main_view.LOOT_BOXES_INTRO_VIDEO_SHOWN

- Type: constant
- Evidence Levels: CONFIRMED

**Representation:**

lootBoxesIntroVideoShown

**Attributes and Metadata (JSON):**

{
  "value_type": "__builtin__.str"
}

**Additional Topics:** Equipment and Consumables, Platform and System Integration

### gui.impl.lobby.lootbox_system.base.main_view.MainView

- Type: class
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "attribute_count": 24, 
  "attribute_names": [
    "_MainView__addSubview", 
    "_MainView__loadPendingSubviews", 
    "_MainView__lootBoxes", 
    "_MainView__onResourcesLoadCompleted", 
    "_MainView__showIntroIfNeeded", 
    "_abc_cache", 
    "_abc_negative_cache", 
    "_abc_negative_cache_version", 
    "_abc_registry", 
    "_finalize", 
    "_getDefaultSubViewID", 
    "_getEvents", 
    "_getPresentersMap", 
    "_onLoaded", 
    "_onLoading", 
    "createToolTip", 
    "createToolTipContent", 
    "currentSubview", 
    "switchToSubView", 
    "viewModel"
  ], 
  "bases": [
    "gui.impl.lobby.lootbox_system.base.common.MainViewImpl"
  ]
}

**Additional Topics:** Equipment and Consumables, Platform and System Integration

### gui.impl.lobby.lootbox_system.base.main_view.MainView._MainView__addSubview

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.lootbox_system.base.main_view.MainView"
}

**Additional Topics:** Equipment and Consumables, Platform and System Integration

### gui.impl.lobby.lootbox_system.base.main_view.MainView._MainView__loadPendingSubviews

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.lootbox_system.base.main_view.MainView"
}

**Additional Topics:** Equipment and Consumables, Platform and System Integration

### gui.impl.lobby.lootbox_system.base.main_view.MainView._MainView__onResourcesLoadCompleted

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.lootbox_system.base.main_view.MainView"
}

**Additional Topics:** Resources and Configuration, Equipment and Consumables, Platform and System Integration

### gui.impl.lobby.lootbox_system.base.main_view.MainView._MainView__showIntroIfNeeded

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.lootbox_system.base.main_view.MainView"
}

**Additional Topics:** Equipment and Consumables, Platform and System Integration

### gui.impl.lobby.lootbox_system.base.main_view.MainView._finalize

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.lootbox_system.base.main_view.MainView"
}

**Additional Topics:** Equipment and Consumables, Platform and System Integration

### gui.impl.lobby.lootbox_system.base.main_view.MainView._getDefaultSubViewID

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.lootbox_system.base.main_view.MainView"
}

**Additional Topics:** Equipment and Consumables, Platform and System Integration

### gui.impl.lobby.lootbox_system.base.main_view.MainView._getEvents

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.lootbox_system.base.main_view.MainView"
}

**Additional Topics:** Equipment and Consumables, Events and Handlers, Platform and System Integration

### gui.impl.lobby.lootbox_system.base.main_view.MainView._getPresentersMap

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.lootbox_system.base.main_view.MainView"
}

**Additional Topics:** Equipment and Consumables, Platform and System Integration

### gui.impl.lobby.lootbox_system.base.main_view.MainView._onLoaded

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, *args, **kwargs)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.lootbox_system.base.main_view.MainView"
}

**Additional Topics:** Equipment and Consumables, Platform and System Integration

### gui.impl.lobby.lootbox_system.base.main_view.MainView._onLoading

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, *args, **kwargs)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.lootbox_system.base.main_view.MainView"
}

**Additional Topics:** Equipment and Consumables, Platform and System Integration

### gui.impl.lobby.lootbox_system.base.main_view.MainView.createToolTip

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, event)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.lootbox_system.base.main_view.MainView"
}

**Additional Topics:** Equipment and Consumables, Platform and System Integration

### gui.impl.lobby.lootbox_system.base.main_view.MainView.createToolTipContent

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, event, contentID)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.lootbox_system.base.main_view.MainView"
}

**Additional Topics:** Equipment and Consumables, Platform and System Integration

### gui.impl.lobby.lootbox_system.base.main_view.MainView.currentSubview

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.impl.lobby.lootbox_system.base.main_view.MainView"
}

**Additional Topics:** Equipment and Consumables, Platform and System Integration

### gui.impl.lobby.lootbox_system.base.main_view.MainView.switchToSubView

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.lootbox_system.base.main_view.MainView"
}

**Additional Topics:** Equipment and Consumables, Platform and System Integration

### gui.impl.lobby.lootbox_system.base.main_view.MainView.viewModel

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.impl.lobby.lootbox_system.base.main_view.MainView"
}

**Additional Topics:** Battle Modes and Scenarios, Equipment and Consumables, Platform and System Integration

### gui.impl.lobby.lootbox_system.base.main_view.MainViewImpl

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
    "_getDefaultSubViewID", 
    "_getPresentersMap", 
    "switchToSubView"
  ], 
  "bases": [
    "gui.impl.pub.view_component.ViewComponent"
  ]
}

**Additional Topics:** Equipment and Consumables, Platform and System Integration

### gui.impl.lobby.lootbox_system.base.main_view.MainViewImpl._getDefaultSubViewID

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.lootbox_system.base.main_view.MainViewImpl"
}

**Additional Topics:** Equipment and Consumables, Platform and System Integration

### gui.impl.lobby.lootbox_system.base.main_view.MainViewImpl._getPresentersMap

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.lootbox_system.base.main_view.MainViewImpl"
}

**Additional Topics:** Equipment and Consumables, Platform and System Integration

### gui.impl.lobby.lootbox_system.base.main_view.MainViewImpl.switchToSubView

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.lootbox_system.base.main_view.MainViewImpl"
}

**Additional Topics:** Equipment and Consumables, Platform and System Integration

### gui.impl.lobby.lootbox_system.base.main_view.MainViewModel

- Type: class
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "attribute_count": 15, 
  "attribute_names": [
    "_initialize", 
    "getHomeType", 
    "getMultipleBoxesRewardsType", 
    "getSingleBoxRewardsType", 
    "getSubViewIDs", 
    "getSubViewIDsType", 
    "home", 
    "multipleBoxesRewards", 
    "onResourcesLoadCompleted", 
    "setSubViewIDs", 
    "singleBoxRewards"
  ], 
  "bases": [
    "frameworks.wulf.view.view_model.ViewModel"
  ]
}

**Additional Topics:** Battle Modes and Scenarios, Equipment and Consumables, Platform and System Integration

### gui.impl.lobby.lootbox_system.base.main_view.MainViewModel._initialize

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.lootbox_system.base.main_view.MainViewModel"
}

**Additional Topics:** Battle Modes and Scenarios, Equipment and Consumables, Platform and System Integration

### gui.impl.lobby.lootbox_system.base.main_view.MainViewModel.getHomeType

- Type: method
- Evidence Levels: CONFIRMED
- Signature: ()

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.lootbox_system.base.main_view.MainViewModel"
}

**Additional Topics:** Battle Modes and Scenarios, Equipment and Consumables, Platform and System Integration

### gui.impl.lobby.lootbox_system.base.main_view.MainViewModel.getMultipleBoxesRewardsType

- Type: method
- Evidence Levels: CONFIRMED
- Signature: ()

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.lootbox_system.base.main_view.MainViewModel"
}

**Additional Topics:** Battle Modes and Scenarios, Equipment and Consumables, Platform and System Integration, Progression and Economy

### gui.impl.lobby.lootbox_system.base.main_view.MainViewModel.getSingleBoxRewardsType

- Type: method
- Evidence Levels: CONFIRMED
- Signature: ()

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.lootbox_system.base.main_view.MainViewModel"
}

**Additional Topics:** Battle Modes and Scenarios, Equipment and Consumables, Platform and System Integration, Progression and Economy

### gui.impl.lobby.lootbox_system.base.main_view.MainViewModel.getSubViewIDs

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.lootbox_system.base.main_view.MainViewModel"
}

**Additional Topics:** Battle Modes and Scenarios, Equipment and Consumables, Platform and System Integration

### gui.impl.lobby.lootbox_system.base.main_view.MainViewModel.getSubViewIDsType

- Type: method
- Evidence Levels: CONFIRMED
- Signature: ()

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.lootbox_system.base.main_view.MainViewModel"
}

**Additional Topics:** Battle Modes and Scenarios, Equipment and Consumables, Platform and System Integration

### gui.impl.lobby.lootbox_system.base.main_view.MainViewModel.home

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.impl.lobby.lootbox_system.base.main_view.MainViewModel"
}

**Additional Topics:** Battle Modes and Scenarios, Equipment and Consumables, Platform and System Integration

### gui.impl.lobby.lootbox_system.base.main_view.MainViewModel.multipleBoxesRewards

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.impl.lobby.lootbox_system.base.main_view.MainViewModel"
}

**Additional Topics:** Battle Modes and Scenarios, Equipment and Consumables, Platform and System Integration, Progression and Economy

### gui.impl.lobby.lootbox_system.base.main_view.MainViewModel.setSubViewIDs

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, value)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.lootbox_system.base.main_view.MainViewModel"
}

**Additional Topics:** Battle Modes and Scenarios, Equipment and Consumables, Platform and System Integration

### gui.impl.lobby.lootbox_system.base.main_view.MainViewModel.singleBoxRewards

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.impl.lobby.lootbox_system.base.main_view.MainViewModel"
}

**Additional Topics:** Battle Modes and Scenarios, Equipment and Consumables, Platform and System Integration, Progression and Economy

### gui.impl.lobby.lootbox_system.base.main_view.MainViewPresenters

- Type: class
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "attribute_count": 6, 
  "attribute_names": [
    "_loadHome", 
    "_loadMultipleBoxesRewards", 
    "_loadSingleBoxRewards", 
    "_makeLoadersMap"
  ], 
  "bases": [
    "gui.impl.lobby.lootbox_system.base.common.PresentersMap"
  ]
}

**Additional Topics:** Equipment and Consumables, Platform and System Integration

### gui.impl.lobby.lootbox_system.base.main_view.MainViewPresenters._loadHome

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.lootbox_system.base.main_view.MainViewPresenters"
}

**Additional Topics:** Equipment and Consumables, Platform and System Integration

### gui.impl.lobby.lootbox_system.base.main_view.MainViewPresenters._loadMultipleBoxesRewards

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.lootbox_system.base.main_view.MainViewPresenters"
}

**Additional Topics:** Equipment and Consumables, Platform and System Integration, Progression and Economy

### gui.impl.lobby.lootbox_system.base.main_view.MainViewPresenters._loadSingleBoxRewards

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.lootbox_system.base.main_view.MainViewPresenters"
}

**Additional Topics:** Equipment and Consumables, Platform and System Integration, Progression and Economy

### gui.impl.lobby.lootbox_system.base.main_view.MainViewPresenters._makeLoadersMap

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.lootbox_system.base.main_view.MainViewPresenters"
}

**Additional Topics:** Crew and Skills, Equipment and Consumables, Platform and System Integration

### gui.impl.lobby.lootbox_system.base.main_view.MainWindow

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

### gui.impl.lobby.lootbox_system.base.main_view.PresentersMap

- Type: class
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "attribute_count": 11, 
  "attribute_names": [
    "_PresentersMap__tryToLoadPresenter", 
    "_makeLoadersMap", 
    "clear", 
    "get", 
    "itervalues"
  ], 
  "bases": [
    "__builtin__.object"
  ]
}

**Additional Topics:** Equipment and Consumables, Platform and System Integration

### gui.impl.lobby.lootbox_system.base.main_view.PresentersMap._PresentersMap__tryToLoadPresenter

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, subViewID)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.lootbox_system.base.main_view.PresentersMap"
}

**Additional Topics:** Equipment and Consumables, Platform and System Integration

### gui.impl.lobby.lootbox_system.base.main_view.PresentersMap._makeLoadersMap

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.lootbox_system.base.main_view.PresentersMap"
}

**Additional Topics:** Crew and Skills, Equipment and Consumables, Platform and System Integration

### gui.impl.lobby.lootbox_system.base.main_view.PresentersMap.clear

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.lootbox_system.base.main_view.PresentersMap"
}

**Additional Topics:** Equipment and Consumables, Platform and System Integration

### gui.impl.lobby.lootbox_system.base.main_view.PresentersMap.get

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.lootbox_system.base.main_view.PresentersMap"
}

**Additional Topics:** Equipment and Consumables, Platform and System Integration

### gui.impl.lobby.lootbox_system.base.main_view.PresentersMap.itervalues

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.lootbox_system.base.main_view.PresentersMap"
}

**Additional Topics:** Equipment and Consumables, Platform and System Integration

### gui.impl.lobby.lootbox_system.base.main_view.R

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

**Additional Topics:** XML and Game Configuration, Equipment and Consumables, Platform and System Integration, Resources and Configuration

### gui.impl.lobby.lootbox_system.base.main_view.SubViewID

- Type: class
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "attribute_count": 21, 
  "attribute_names": [
    "HOME", 
    "MULTIPLE_BOXES_REWARDS", 
    "SINGLE_BOX_REWARDS", 
    "_member_map_", 
    "_member_names_", 
    "_member_type_", 
    "_value2member_map_"
  ], 
  "bases": [
    "enum.IntEnum"
  ]
}

**Additional Topics:** Equipment and Consumables, Platform and System Integration

### gui.impl.lobby.lootbox_system.base.main_view.SubViewID._member_type_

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
  "owner_class": "gui.impl.lobby.lootbox_system.base.main_view.SubViewID"
}

**Additional Topics:** Equipment and Consumables, Localization and Text, Platform and System Integration

### gui.impl.lobby.lootbox_system.base.main_view.TYPE_CHECKING

- Type: constant
- Evidence Levels: CONFIRMED

**Representation:**

False

**Attributes and Metadata (JSON):**

{
  "value_type": "__builtin__.bool"
}

**Additional Topics:** Equipment and Consumables, Platform and System Integration

### gui.impl.lobby.lootbox_system.base.main_view.ViewID

- Type: class
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "attribute_count": 17, 
  "attribute_names": [
    "AUTOOPEN", 
    "INFO", 
    "INTRO", 
    "MAIN", 
    "SHOP", 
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

**Additional Topics:** Equipment and Consumables, Platform and System Integration

### gui.impl.lobby.lootbox_system.base.main_view.ViewID._member_type_

- Type: method
- Evidence Levels: CONFIRMED

**Documentation:**

str(object='') -> string

Return a nice string representation of the object.
If the argument is a string, the return value is the same object.

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.lootbox_system.base.main_view.ViewID"
}

**Additional Topics:** Equipment and Consumables, Platform and System Integration

### gui.impl.lobby.lootbox_system.base.main_view.Views

- Type: runtime_instance
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "attribute_count": 1, 
  "attribute_names": [
    {
      "name": "_ViewsResolver__loaders", 
      "type": "__builtin__.dict"
    }
  ], 
  "class": "gui.lootbox_system.base.common._ViewsResolver"
}

**Additional Topics:** Equipment and Consumables, Platform and System Integration

### gui.impl.lobby.lootbox_system.base.main_view.Waiting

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

**Additional Topics:** Equipment and Consumables, Platform and System Integration

### gui.impl.lobby.lootbox_system.base.main_view.Waiting._Waiting__getWaiting

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (cls)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.lootbox_system.base.main_view.Waiting"
}

**Additional Topics:** Equipment and Consumables, Platform and System Integration

### gui.impl.lobby.lootbox_system.base.main_view.Waiting.cancelCallback

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (cls)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.lootbox_system.base.main_view.Waiting"
}

**Additional Topics:** Client-Server Communication, Equipment and Consumables, Events and Handlers, Platform and System Integration

### gui.impl.lobby.lootbox_system.base.main_view.Waiting.close

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (cls)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.lootbox_system.base.main_view.Waiting"
}

**Additional Topics:** Equipment and Consumables, Platform and System Integration

### gui.impl.lobby.lootbox_system.base.main_view.Waiting.getSuspendedWaiting

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (cls, msg)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.lootbox_system.base.main_view.Waiting"
}

**Additional Topics:** Equipment and Consumables, Platform and System Integration

### gui.impl.lobby.lootbox_system.base.main_view.Waiting.getWaiting

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (cls, msg)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.lootbox_system.base.main_view.Waiting"
}

**Additional Topics:** Equipment and Consumables, Platform and System Integration

### gui.impl.lobby.lootbox_system.base.main_view.Waiting.getWaitingView

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (cls, overlapsUI)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.lootbox_system.base.main_view.Waiting"
}

**Additional Topics:** Equipment and Consumables, Platform and System Integration

### gui.impl.lobby.lootbox_system.base.main_view.Waiting.hide

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (cls, message)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.lootbox_system.base.main_view.Waiting"
}

**Additional Topics:** Equipment and Consumables, Platform and System Integration

### gui.impl.lobby.lootbox_system.base.main_view.Waiting.isOpened

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (cls, msg)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.lootbox_system.base.main_view.Waiting"
}

**Additional Topics:** Equipment and Consumables, Platform and System Integration

### gui.impl.lobby.lootbox_system.base.main_view.Waiting.isResumeLocked

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (cls)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.lootbox_system.base.main_view.Waiting"
}

**Additional Topics:** Equipment and Consumables, Platform and System Integration

### gui.impl.lobby.lootbox_system.base.main_view.Waiting.isSuspended

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (cls)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.lootbox_system.base.main_view.Waiting"
}

**Additional Topics:** Equipment and Consumables, Platform and System Integration

### gui.impl.lobby.lootbox_system.base.main_view.Waiting.isVisible

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (cls)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.lootbox_system.base.main_view.Waiting"
}

**Additional Topics:** Equipment and Consumables, Platform and System Integration

### gui.impl.lobby.lootbox_system.base.main_view.Waiting.resume

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.lootbox_system.base.main_view.Waiting"
}

**Additional Topics:** Equipment and Consumables, Platform and System Integration

### gui.impl.lobby.lootbox_system.base.main_view.Waiting.rollback

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (cls)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.lootbox_system.base.main_view.Waiting"
}

**Additional Topics:** Equipment and Consumables, Platform and System Integration

### gui.impl.lobby.lootbox_system.base.main_view.Waiting.show

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.lootbox_system.base.main_view.Waiting"
}

**Additional Topics:** Equipment and Consumables, Platform and System Integration

### gui.impl.lobby.lootbox_system.base.main_view.Waiting.snapshort

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (cls)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.lootbox_system.base.main_view.Waiting"
}

**Additional Topics:** Equipment and Consumables, Platform and System Integration

### gui.impl.lobby.lootbox_system.base.main_view.Waiting.suspend

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.lootbox_system.base.main_view.Waiting"
}

**Additional Topics:** Equipment and Consumables, Platform and System Integration

### gui.impl.lobby.lootbox_system.base.main_view.WindowFlags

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

### gui.impl.lobby.lootbox_system.base.main_view.WindowImpl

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

### gui.impl.lobby.lootbox_system.base.main_view.WindowImpl._onClosed

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.lootbox_system.base.main_view.WindowImpl"
}

### gui.impl.lobby.lootbox_system.base.main_view.WindowImpl._onDecoratorReady

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.lootbox_system.base.main_view.WindowImpl"
}

### gui.impl.lobby.lootbox_system.base.main_view.WindowImpl._onDecoratorReleased

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.lootbox_system.base.main_view.WindowImpl"
}

### gui.impl.lobby.lootbox_system.base.main_view.WindowImpl._onMinimize

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.lootbox_system.base.main_view.WindowImpl"
}

### gui.impl.lobby.lootbox_system.base.main_view.WindowImpl.area

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.impl.lobby.lootbox_system.base.main_view.WindowImpl"
}

### gui.impl.lobby.lootbox_system.base.main_view.WindowImpl.cascade

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.lootbox_system.base.main_view.WindowImpl"
}

### gui.impl.lobby.lootbox_system.base.main_view.WindowImpl.center

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.lootbox_system.base.main_view.WindowImpl"
}

### gui.impl.lobby.lootbox_system.base.main_view.WindowImpl.move

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.lootbox_system.base.main_view.WindowImpl"
}

### gui.impl.lobby.lootbox_system.base.main_view.WindowImpl.windowModel

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.impl.lobby.lootbox_system.base.main_view.WindowImpl"
}

### gui.impl.lobby.lootbox_system.base.main_view.deque

- Type: class
- Evidence Levels: CONFIRMED

**Documentation:**

deque([iterable[, maxlen]]) --> deque object

Build an ordered collection with optimized access from its endpoints.

**Attributes and Metadata (JSON):**

{
  "attribute_count": 34, 
  "attribute_names": [
    "append", 
    "appendleft", 
    "clear", 
    "count", 
    "extend", 
    "extendleft", 
    "maxlen", 
    "pop", 
    "popleft", 
    "remove", 
    "reverse", 
    "rotate"
  ], 
  "bases": [
    "__builtin__.object"
  ]
}

**Additional Topics:** Equipment and Consumables, Platform and System Integration

### gui.impl.lobby.lootbox_system.base.main_view.deque.append

- Type: method
- Evidence Levels: CONFIRMED

**Documentation:**

Add an element to the right side of the deque.

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.lootbox_system.base.main_view.deque"
}

**Additional Topics:** Equipment and Consumables, Platform and System Integration

### gui.impl.lobby.lootbox_system.base.main_view.deque.appendleft

- Type: method
- Evidence Levels: CONFIRMED

**Documentation:**

Add an element to the left side of the deque.

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.lootbox_system.base.main_view.deque"
}

**Additional Topics:** Equipment and Consumables, Platform and System Integration

### gui.impl.lobby.lootbox_system.base.main_view.deque.clear

- Type: method
- Evidence Levels: CONFIRMED

**Documentation:**

Remove all elements from the deque.

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.lootbox_system.base.main_view.deque"
}

**Additional Topics:** Equipment and Consumables, Platform and System Integration

### gui.impl.lobby.lootbox_system.base.main_view.deque.count

- Type: method
- Evidence Levels: CONFIRMED

**Documentation:**

D.count(value) -> integer -- return number of occurrences of value

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.lootbox_system.base.main_view.deque"
}

**Additional Topics:** Equipment and Consumables, Platform and System Integration

### gui.impl.lobby.lootbox_system.base.main_view.deque.extend

- Type: method
- Evidence Levels: CONFIRMED

**Documentation:**

Extend the right side of the deque with elements from the iterable

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.lootbox_system.base.main_view.deque"
}

**Additional Topics:** Equipment and Consumables, Platform and System Integration

### gui.impl.lobby.lootbox_system.base.main_view.deque.extendleft

- Type: method
- Evidence Levels: CONFIRMED

**Documentation:**

Extend the left side of the deque with elements from the iterable

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.lootbox_system.base.main_view.deque"
}

**Additional Topics:** Equipment and Consumables, Platform and System Integration

### gui.impl.lobby.lootbox_system.base.main_view.deque.pop

- Type: method
- Evidence Levels: CONFIRMED

**Documentation:**

Remove and return the rightmost element.

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.lootbox_system.base.main_view.deque"
}

**Additional Topics:** Equipment and Consumables, Platform and System Integration

### gui.impl.lobby.lootbox_system.base.main_view.deque.popleft

- Type: method
- Evidence Levels: CONFIRMED

**Documentation:**

Remove and return the leftmost element.

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.lootbox_system.base.main_view.deque"
}

**Additional Topics:** Equipment and Consumables, Platform and System Integration

### gui.impl.lobby.lootbox_system.base.main_view.deque.remove

- Type: method
- Evidence Levels: CONFIRMED

**Documentation:**

D.remove(value) -- remove first occurrence of value.

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.lootbox_system.base.main_view.deque"
}

**Additional Topics:** Equipment and Consumables, Platform and System Integration

### gui.impl.lobby.lootbox_system.base.main_view.deque.reverse

- Type: method
- Evidence Levels: CONFIRMED

**Documentation:**

D.reverse() -- reverse *IN PLACE*

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.lootbox_system.base.main_view.deque"
}

**Additional Topics:** Equipment and Consumables, Platform and System Integration

### gui.impl.lobby.lootbox_system.base.main_view.deque.rotate

- Type: method
- Evidence Levels: CONFIRMED

**Documentation:**

Rotate the deque n steps to the right (default n=1).  If n is negative, rotates left.

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.lootbox_system.base.main_view.deque"
}

**Additional Topics:** Equipment and Consumables, Platform and System Integration

### gui.impl.lobby.lootbox_system.base.main_view.enterLootBoxesSoundState

- Type: function
- Evidence Levels: CONFIRMED
- Signature: (eventName)

**Attributes and Metadata (JSON):**

{
  "callable": true
}

**Additional Topics:** Sound and Audio, Equipment and Consumables, Platform and System Integration

### gui.impl.lobby.lootbox_system.base.main_view.exitLootBoxesSoundState

- Type: function
- Evidence Levels: CONFIRMED
- Signature: (eventName)

**Attributes and Metadata (JSON):**

{
  "callable": true
}

**Additional Topics:** Sound and Audio, Equipment and Consumables, Platform and System Integration

## Relationships

- gui.impl.lobby.lootbox_system.base.main_view.deque - **INHERITS** -> __builtin__.object (Runtime class __bases__)
- gui.impl.lobby.lootbox_system.base.main_view.deque - **DECLARES_METHOD** -> gui.impl.lobby.lootbox_system.base.main_view.deque.extend (Runtime class dictionary)
- gui.impl.lobby.lootbox_system.base.main_view.deque - **DECLARES_METHOD** -> gui.impl.lobby.lootbox_system.base.main_view.deque.appendleft (Runtime class dictionary)
- gui.impl.lobby.lootbox_system.base.main_view.deque - **DECLARES_METHOD** -> gui.impl.lobby.lootbox_system.base.main_view.deque.popleft (Runtime class dictionary)
- gui.impl.lobby.lootbox_system.base.main_view.deque - **DECLARES_METHOD** -> gui.impl.lobby.lootbox_system.base.main_view.deque.pop (Runtime class dictionary)
- gui.impl.lobby.lootbox_system.base.main_view.deque - **DECLARES_METHOD** -> gui.impl.lobby.lootbox_system.base.main_view.deque.remove (Runtime class dictionary)
- gui.impl.lobby.lootbox_system.base.main_view.deque - **DECLARES_METHOD** -> gui.impl.lobby.lootbox_system.base.main_view.deque.append (Runtime class dictionary)
- gui.impl.lobby.lootbox_system.base.main_view.deque - **DECLARES_METHOD** -> gui.impl.lobby.lootbox_system.base.main_view.deque.reverse (Runtime class dictionary)
- gui.impl.lobby.lootbox_system.base.main_view.deque - **DECLARES_METHOD** -> gui.impl.lobby.lootbox_system.base.main_view.deque.count (Runtime class dictionary)
- gui.impl.lobby.lootbox_system.base.main_view.deque - **DECLARES_METHOD** -> gui.impl.lobby.lootbox_system.base.main_view.deque.rotate (Runtime class dictionary)
- gui.impl.lobby.lootbox_system.base.main_view.deque - **DECLARES_METHOD** -> gui.impl.lobby.lootbox_system.base.main_view.deque.clear (Runtime class dictionary)
- gui.impl.lobby.lootbox_system.base.main_view.deque - **DECLARES_METHOD** -> gui.impl.lobby.lootbox_system.base.main_view.deque.extendleft (Runtime class dictionary)
- gui.impl.lobby.lootbox_system.base.main_view.PresentersMap - **INHERITS** -> __builtin__.object (Runtime class __bases__)
- gui.impl.lobby.lootbox_system.base.main_view.PresentersMap - **DECLARES_METHOD** -> gui.impl.lobby.lootbox_system.base.main_view.PresentersMap.get (Runtime class dictionary)
- gui.impl.lobby.lootbox_system.base.main_view.PresentersMap - **DECLARES_METHOD** -> gui.impl.lobby.lootbox_system.base.main_view.PresentersMap.clear (Runtime class dictionary)
- gui.impl.lobby.lootbox_system.base.main_view.PresentersMap - **DECLARES_METHOD** -> gui.impl.lobby.lootbox_system.base.main_view.PresentersMap._PresentersMap__tryToLoadPresenter (Runtime class dictionary)
- gui.impl.lobby.lootbox_system.base.main_view.PresentersMap - **DECLARES_METHOD** -> gui.impl.lobby.lootbox_system.base.main_view.PresentersMap._makeLoadersMap (Runtime class dictionary)
- gui.impl.lobby.lootbox_system.base.main_view.PresentersMap - **DECLARES_METHOD** -> gui.impl.lobby.lootbox_system.base.main_view.PresentersMap.itervalues (Runtime class dictionary)
- gui.impl.lobby.lootbox_system.base.main_view.WindowFlags - **INHERITS** -> shared_utils.CONST_CONTAINER (Runtime class __bases__)
- gui.impl.lobby.lootbox_system.base.main_view.MainViewModel - **INHERITS** -> frameworks.wulf.view.view_model.ViewModel (Runtime class __bases__)
- gui.impl.lobby.lootbox_system.base.main_view.MainViewModel - **DECLARES_METHOD** -> gui.impl.lobby.lootbox_system.base.main_view.MainViewModel.setSubViewIDs (Runtime class dictionary)
- gui.impl.lobby.lootbox_system.base.main_view.MainViewModel - **DECLARES_PROPERTY** -> gui.impl.lobby.lootbox_system.base.main_view.MainViewModel.multipleBoxesRewards (Runtime property descriptor)
- gui.impl.lobby.lootbox_system.base.main_view.MainViewModel - **DECLARES_METHOD** -> gui.impl.lobby.lootbox_system.base.main_view.MainViewModel._initialize (Runtime class dictionary)
- gui.impl.lobby.lootbox_system.base.main_view.MainViewModel - **DECLARES_METHOD** -> gui.impl.lobby.lootbox_system.base.main_view.MainViewModel.getSubViewIDsType (Runtime class dictionary)
- gui.impl.lobby.lootbox_system.base.main_view.MainViewModel - **DECLARES_METHOD** -> gui.impl.lobby.lootbox_system.base.main_view.MainViewModel.getSingleBoxRewardsType (Runtime class dictionary)
- gui.impl.lobby.lootbox_system.base.main_view.MainViewModel - **DECLARES_PROPERTY** -> gui.impl.lobby.lootbox_system.base.main_view.MainViewModel.singleBoxRewards (Runtime property descriptor)
- gui.impl.lobby.lootbox_system.base.main_view.MainViewModel - **DECLARES_PROPERTY** -> gui.impl.lobby.lootbox_system.base.main_view.MainViewModel.home (Runtime property descriptor)
- gui.impl.lobby.lootbox_system.base.main_view.MainViewModel - **DECLARES_METHOD** -> gui.impl.lobby.lootbox_system.base.main_view.MainViewModel.getMultipleBoxesRewardsType (Runtime class dictionary)
- gui.impl.lobby.lootbox_system.base.main_view.MainViewModel - **DECLARES_METHOD** -> gui.impl.lobby.lootbox_system.base.main_view.MainViewModel.getSubViewIDs (Runtime class dictionary)
- gui.impl.lobby.lootbox_system.base.main_view.MainViewModel - **DECLARES_METHOD** -> gui.impl.lobby.lootbox_system.base.main_view.MainViewModel.getHomeType (Runtime class dictionary)
- gui.impl.lobby.lootbox_system.base.main_view.WindowImpl - **INHERITS** -> frameworks.wulf.windows_system.window.Window (Runtime class __bases__)
- gui.impl.lobby.lootbox_system.base.main_view.WindowImpl - **DECLARES_METHOD** -> gui.impl.lobby.lootbox_system.base.main_view.WindowImpl._onClosed (Runtime class dictionary)
- gui.impl.lobby.lootbox_system.base.main_view.WindowImpl - **DECLARES_METHOD** -> gui.impl.lobby.lootbox_system.base.main_view.WindowImpl._onMinimize (Runtime class dictionary)
- gui.impl.lobby.lootbox_system.base.main_view.WindowImpl - **DECLARES_METHOD** -> gui.impl.lobby.lootbox_system.base.main_view.WindowImpl.center (Runtime class dictionary)
- gui.impl.lobby.lootbox_system.base.main_view.WindowImpl - **DECLARES_PROPERTY** -> gui.impl.lobby.lootbox_system.base.main_view.WindowImpl.area (Runtime property descriptor)
- gui.impl.lobby.lootbox_system.base.main_view.WindowImpl - **DECLARES_METHOD** -> gui.impl.lobby.lootbox_system.base.main_view.WindowImpl.move (Runtime class dictionary)
- gui.impl.lobby.lootbox_system.base.main_view.WindowImpl - **DECLARES_METHOD** -> gui.impl.lobby.lootbox_system.base.main_view.WindowImpl.cascade (Runtime class dictionary)
- gui.impl.lobby.lootbox_system.base.main_view.WindowImpl - **DECLARES_METHOD** -> gui.impl.lobby.lootbox_system.base.main_view.WindowImpl._onDecoratorReleased (Runtime class dictionary)
- gui.impl.lobby.lootbox_system.base.main_view.WindowImpl - **DECLARES_PROPERTY** -> gui.impl.lobby.lootbox_system.base.main_view.WindowImpl.windowModel (Runtime property descriptor)
- gui.impl.lobby.lootbox_system.base.main_view.WindowImpl - **DECLARES_METHOD** -> gui.impl.lobby.lootbox_system.base.main_view.WindowImpl._onDecoratorReady (Runtime class dictionary)
- gui.impl.lobby.lootbox_system.base.main_view.MainViewImpl - **INHERITS** -> gui.impl.pub.view_component.ViewComponent (Runtime class __bases__)
- gui.impl.lobby.lootbox_system.base.main_view.MainViewImpl - **DECLARES_METHOD** -> gui.impl.lobby.lootbox_system.base.main_view.MainViewImpl._getPresentersMap (Runtime class dictionary)
- gui.impl.lobby.lootbox_system.base.main_view.MainViewImpl - **DECLARES_METHOD** -> gui.impl.lobby.lootbox_system.base.main_view.MainViewImpl.switchToSubView (Runtime class dictionary)
- gui.impl.lobby.lootbox_system.base.main_view.MainViewImpl - **DECLARES_METHOD** -> gui.impl.lobby.lootbox_system.base.main_view.MainViewImpl._getDefaultSubViewID (Runtime class dictionary)
- gui.impl.lobby.lootbox_system.base.main_view.MainView - **INHERITS** -> gui.impl.lobby.lootbox_system.base.common.MainViewImpl (Runtime class __bases__)
- gui.impl.lobby.lootbox_system.base.main_view.MainView - **DECLARES_METHOD** -> gui.impl.lobby.lootbox_system.base.main_view.MainView._getPresentersMap (Runtime class dictionary)
- gui.impl.lobby.lootbox_system.base.main_view.MainView - **DECLARES_METHOD** -> gui.impl.lobby.lootbox_system.base.main_view.MainView._finalize (Runtime class dictionary)
- gui.impl.lobby.lootbox_system.base.main_view.MainView - **DECLARES_METHOD** -> gui.impl.lobby.lootbox_system.base.main_view.MainView._MainView__showIntroIfNeeded (Runtime class dictionary)
- gui.impl.lobby.lootbox_system.base.main_view.MainView - **DECLARES_PROPERTY** -> gui.impl.lobby.lootbox_system.base.main_view.MainView.viewModel (Runtime property descriptor)
- gui.impl.lobby.lootbox_system.base.main_view.MainView - **DECLARES_METHOD** -> gui.impl.lobby.lootbox_system.base.main_view.MainView._getEvents (Runtime class dictionary)
- gui.impl.lobby.lootbox_system.base.main_view.MainView - **DECLARES_METHOD** -> gui.impl.lobby.lootbox_system.base.main_view.MainView._getDefaultSubViewID (Runtime class dictionary)
- gui.impl.lobby.lootbox_system.base.main_view.MainView - **DECLARES_METHOD** -> gui.impl.lobby.lootbox_system.base.main_view.MainView.switchToSubView (Runtime class dictionary)
- gui.impl.lobby.lootbox_system.base.main_view.MainView - **DECLARES_METHOD** -> gui.impl.lobby.lootbox_system.base.main_view.MainView._onLoading (Runtime class dictionary)
- gui.impl.lobby.lootbox_system.base.main_view.MainView - **DECLARES_METHOD** -> gui.impl.lobby.lootbox_system.base.main_view.MainView._MainView__addSubview (Runtime class dictionary)
- gui.impl.lobby.lootbox_system.base.main_view.MainView - **DECLARES_METHOD** -> gui.impl.lobby.lootbox_system.base.main_view.MainView.createToolTip (Runtime class dictionary)
- gui.impl.lobby.lootbox_system.base.main_view.MainView - **DECLARES_METHOD** -> gui.impl.lobby.lootbox_system.base.main_view.MainView.createToolTipContent (Runtime class dictionary)
- gui.impl.lobby.lootbox_system.base.main_view.MainView - **DECLARES_METHOD** -> gui.impl.lobby.lootbox_system.base.main_view.MainView._MainView__loadPendingSubviews (Runtime class dictionary)
- gui.impl.lobby.lootbox_system.base.main_view.MainView - **DECLARES_PROPERTY** -> gui.impl.lobby.lootbox_system.base.main_view.MainView.currentSubview (Runtime property descriptor)
- gui.impl.lobby.lootbox_system.base.main_view.MainView - **DECLARES_METHOD** -> gui.impl.lobby.lootbox_system.base.main_view.MainView._MainView__onResourcesLoadCompleted (Runtime class dictionary)
- gui.impl.lobby.lootbox_system.base.main_view.MainView - **DECLARES_METHOD** -> gui.impl.lobby.lootbox_system.base.main_view.MainView._onLoaded (Runtime class dictionary)
- gui.impl.lobby.lootbox_system.base.main_view.MainWindow - **INHERITS** -> gui.impl.pub.window_impl.WindowImpl (Runtime class __bases__)
- gui.impl.lobby.lootbox_system.base.main_view.SubViewID - **INHERITS** -> enum.IntEnum (Runtime class __bases__)
- gui.impl.lobby.lootbox_system.base.main_view.SubViewID - **DECLARES_METHOD** -> gui.impl.lobby.lootbox_system.base.main_view.SubViewID._member_type_ (Runtime class dictionary)
- gui.impl.lobby.lootbox_system.base.main_view.ILootBoxSystemController - **INHERITS** -> skeletons.gui.game_control.IGameController (Runtime class __bases__)
- gui.impl.lobby.lootbox_system.base.main_view.ILootBoxSystemController - **DECLARES_METHOD** -> gui.impl.lobby.lootbox_system.base.main_view.ILootBoxSystemController.useStats (Runtime class dictionary)
- gui.impl.lobby.lootbox_system.base.main_view.ILootBoxSystemController - **DECLARES_METHOD** -> gui.impl.lobby.lootbox_system.base.main_view.ILootBoxSystemController.getActiveEvents (Runtime class dictionary)
- gui.impl.lobby.lootbox_system.base.main_view.ILootBoxSystemController - **DECLARES_PROPERTY** -> gui.impl.lobby.lootbox_system.base.main_view.ILootBoxSystemController.eventNames (Runtime property descriptor)
- gui.impl.lobby.lootbox_system.base.main_view.ILootBoxSystemController - **DECLARES_PROPERTY** -> gui.impl.lobby.lootbox_system.base.main_view.ILootBoxSystemController.isLootBoxesAvailable (Runtime property descriptor)
- gui.impl.lobby.lootbox_system.base.main_view.ILootBoxSystemController - **DECLARES_METHOD** -> gui.impl.lobby.lootbox_system.base.main_view.ILootBoxSystemController.getBoxesInfo (Runtime class dictionary)
- gui.impl.lobby.lootbox_system.base.main_view.ILootBoxSystemController - **DECLARES_METHOD** -> gui.impl.lobby.lootbox_system.base.main_view.ILootBoxSystemController.setSetting (Runtime class dictionary)
- gui.impl.lobby.lootbox_system.base.main_view.ILootBoxSystemController - **DECLARES_METHOD** -> gui.impl.lobby.lootbox_system.base.main_view.ILootBoxSystemController.getBoxesIDs (Runtime class dictionary)
- gui.impl.lobby.lootbox_system.base.main_view.ILootBoxSystemController - **DECLARES_METHOD** -> gui.impl.lobby.lootbox_system.base.main_view.ILootBoxSystemController.getBoxesCountToGuaranteed (Runtime class dictionary)
- gui.impl.lobby.lootbox_system.base.main_view.ILootBoxSystemController - **DECLARES_METHOD** -> gui.impl.lobby.lootbox_system.base.main_view.ILootBoxSystemController.getPendingRerollRewards (Runtime class dictionary)
- gui.impl.lobby.lootbox_system.base.main_view.ILootBoxSystemController - **DECLARES_METHOD** -> gui.impl.lobby.lootbox_system.base.main_view.ILootBoxSystemController.getBoxInfo (Runtime class dictionary)
- gui.impl.lobby.lootbox_system.base.main_view.ILootBoxSystemController - **DECLARES_METHOD** -> gui.impl.lobby.lootbox_system.base.main_view.ILootBoxSystemController.getSetting (Runtime class dictionary)
- gui.impl.lobby.lootbox_system.base.main_view.ILootBoxSystemController - **DECLARES_METHOD** -> gui.impl.lobby.lootbox_system.base.main_view.ILootBoxSystemController.getBoxes (Runtime class dictionary)
- gui.impl.lobby.lootbox_system.base.main_view.ILootBoxSystemController - **DECLARES_METHOD** -> gui.impl.lobby.lootbox_system.base.main_view.ILootBoxSystemController.getBoxesCount (Runtime class dictionary)
- gui.impl.lobby.lootbox_system.base.main_view.ILootBoxSystemController - **DECLARES_METHOD** -> gui.impl.lobby.lootbox_system.base.main_view.ILootBoxSystemController.getActiveTime (Runtime class dictionary)
- gui.impl.lobby.lootbox_system.base.main_view.ILootBoxSystemController - **DECLARES_METHOD** -> gui.impl.lobby.lootbox_system.base.main_view.ILootBoxSystemController.getStatistics (Runtime class dictionary)
- gui.impl.lobby.lootbox_system.base.main_view.ILootBoxSystemController - **DECLARES_METHOD** -> gui.impl.lobby.lootbox_system.base.main_view.ILootBoxSystemController.isEnoughMoneyForReroll (Runtime class dictionary)
- gui.impl.lobby.lootbox_system.base.main_view.ILootBoxSystemController - **DECLARES_METHOD** -> gui.impl.lobby.lootbox_system.base.main_view.ILootBoxSystemController.getActiveBoxes (Runtime class dictionary)
- gui.impl.lobby.lootbox_system.base.main_view.ILootBoxSystemController - **DECLARES_METHOD** -> gui.impl.lobby.lootbox_system.base.main_view.ILootBoxSystemController.isActive (Runtime class dictionary)
- gui.impl.lobby.lootbox_system.base.main_view.ILootBoxSystemController - **DECLARES_PROPERTY** -> gui.impl.lobby.lootbox_system.base.main_view.ILootBoxSystemController.mainEntryPoint (Runtime property descriptor)
- gui.impl.lobby.lootbox_system.base.main_view.ILootBoxSystemController - **DECLARES_METHOD** -> gui.impl.lobby.lootbox_system.base.main_view.ILootBoxSystemController.getBoxInfoByCategory (Runtime class dictionary)
- gui.impl.lobby.lootbox_system.base.main_view.ILootBoxSystemController - **DECLARES_METHOD** -> gui.impl.lobby.lootbox_system.base.main_view.ILootBoxSystemController.getBox (Runtime class dictionary)
- gui.impl.lobby.lootbox_system.base.main_view.ILootBoxSystemController - **DECLARES_METHOD** -> gui.impl.lobby.lootbox_system.base.main_view.ILootBoxSystemController.isAvailable (Runtime class dictionary)
- gui.impl.lobby.lootbox_system.base.main_view.ILootBoxSystemController - **DECLARES_METHOD** -> gui.impl.lobby.lootbox_system.base.main_view.ILootBoxSystemController.resetStatistics (Runtime class dictionary)
- gui.impl.lobby.lootbox_system.base.main_view.ILootBoxSystemController - **DECLARES_METHOD** -> gui.impl.lobby.lootbox_system.base.main_view.ILootBoxSystemController.isEnabled (Runtime class dictionary)
- gui.impl.lobby.lootbox_system.base.main_view.ILootBoxSystemController - **DECLARES_METHOD** -> gui.impl.lobby.lootbox_system.base.main_view.ILootBoxSystemController.getBoxesPriority (Runtime class dictionary)
- gui.impl.lobby.lootbox_system.base.main_view - **EXPOSES_RUNTIME_INSTANCE** -> gui.lootbox_system.base.common._ViewsResolver (Instance found in module global namespace)
- gui.impl.lobby.lootbox_system.base.main_view.MainViewPresenters - **INHERITS** -> gui.impl.lobby.lootbox_system.base.common.PresentersMap (Runtime class __bases__)
- gui.impl.lobby.lootbox_system.base.main_view.MainViewPresenters - **DECLARES_METHOD** -> gui.impl.lobby.lootbox_system.base.main_view.MainViewPresenters._loadHome (Runtime class dictionary)
- gui.impl.lobby.lootbox_system.base.main_view.MainViewPresenters - **DECLARES_METHOD** -> gui.impl.lobby.lootbox_system.base.main_view.MainViewPresenters._makeLoadersMap (Runtime class dictionary)
- gui.impl.lobby.lootbox_system.base.main_view.MainViewPresenters - **DECLARES_METHOD** -> gui.impl.lobby.lootbox_system.base.main_view.MainViewPresenters._loadSingleBoxRewards (Runtime class dictionary)
- gui.impl.lobby.lootbox_system.base.main_view.MainViewPresenters - **DECLARES_METHOD** -> gui.impl.lobby.lootbox_system.base.main_view.MainViewPresenters._loadMultipleBoxesRewards (Runtime class dictionary)
- gui.impl.lobby.lootbox_system.base.main_view.Waiting - **INHERITS** -> __builtin__.object (Runtime class __bases__)
- gui.impl.lobby.lootbox_system.base.main_view.Waiting - **DECLARES_METHOD** -> gui.impl.lobby.lootbox_system.base.main_view.Waiting.cancelCallback (Runtime class dictionary)
- gui.impl.lobby.lootbox_system.base.main_view.Waiting - **DECLARES_METHOD** -> gui.impl.lobby.lootbox_system.base.main_view.Waiting.isOpened (Runtime class dictionary)
- gui.impl.lobby.lootbox_system.base.main_view.Waiting - **DECLARES_METHOD** -> gui.impl.lobby.lootbox_system.base.main_view.Waiting.rollback (Runtime class dictionary)
- gui.impl.lobby.lootbox_system.base.main_view.Waiting - **DECLARES_METHOD** -> gui.impl.lobby.lootbox_system.base.main_view.Waiting.show (Runtime class dictionary)
- gui.impl.lobby.lootbox_system.base.main_view.Waiting - **DECLARES_METHOD** -> gui.impl.lobby.lootbox_system.base.main_view.Waiting.isResumeLocked (Runtime class dictionary)
- gui.impl.lobby.lootbox_system.base.main_view.Waiting - **DECLARES_METHOD** -> gui.impl.lobby.lootbox_system.base.main_view.Waiting.snapshort (Runtime class dictionary)
- gui.impl.lobby.lootbox_system.base.main_view.Waiting - **DECLARES_METHOD** -> gui.impl.lobby.lootbox_system.base.main_view.Waiting.close (Runtime class dictionary)
- gui.impl.lobby.lootbox_system.base.main_view.Waiting - **DECLARES_METHOD** -> gui.impl.lobby.lootbox_system.base.main_view.Waiting.hide (Runtime class dictionary)
- gui.impl.lobby.lootbox_system.base.main_view.Waiting - **DECLARES_METHOD** -> gui.impl.lobby.lootbox_system.base.main_view.Waiting.getSuspendedWaiting (Runtime class dictionary)
- gui.impl.lobby.lootbox_system.base.main_view.Waiting - **DECLARES_METHOD** -> gui.impl.lobby.lootbox_system.base.main_view.Waiting.resume (Runtime class dictionary)
- gui.impl.lobby.lootbox_system.base.main_view.Waiting - **DECLARES_METHOD** -> gui.impl.lobby.lootbox_system.base.main_view.Waiting.isSuspended (Runtime class dictionary)
- gui.impl.lobby.lootbox_system.base.main_view.Waiting - **DECLARES_METHOD** -> gui.impl.lobby.lootbox_system.base.main_view.Waiting.isVisible (Runtime class dictionary)
- gui.impl.lobby.lootbox_system.base.main_view.Waiting - **DECLARES_METHOD** -> gui.impl.lobby.lootbox_system.base.main_view.Waiting.suspend (Runtime class dictionary)
- gui.impl.lobby.lootbox_system.base.main_view.Waiting - **DECLARES_METHOD** -> gui.impl.lobby.lootbox_system.base.main_view.Waiting.getWaiting (Runtime class dictionary)
- gui.impl.lobby.lootbox_system.base.main_view.Waiting - **DECLARES_METHOD** -> gui.impl.lobby.lootbox_system.base.main_view.Waiting.getWaitingView (Runtime class dictionary)
- gui.impl.lobby.lootbox_system.base.main_view.Waiting - **DECLARES_METHOD** -> gui.impl.lobby.lootbox_system.base.main_view.Waiting._Waiting__getWaiting (Runtime class dictionary)
- gui.impl.lobby.lootbox_system.base.main_view - **IMPORTS** -> helpers.dependency (Runtime module namespace reference)
- gui.impl.lobby.lootbox_system.base.main_view.ViewID - **INHERITS** -> __builtin__.str (Runtime class __bases__)
- gui.impl.lobby.lootbox_system.base.main_view.ViewID - **INHERITS** -> enum.Enum (Runtime class __bases__)
- gui.impl.lobby.lootbox_system.base.main_view.ViewID - **DECLARES_METHOD** -> gui.impl.lobby.lootbox_system.base.main_view.ViewID._member_type_ (Runtime class dictionary)