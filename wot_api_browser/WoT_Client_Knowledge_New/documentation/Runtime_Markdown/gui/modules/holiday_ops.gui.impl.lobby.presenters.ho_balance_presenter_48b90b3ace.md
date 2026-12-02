# holiday_ops.gui.impl.lobby.presenters.ho_balance_presenter

- **Source:** REPL
- **Source Status:** CONFIRMED
- **Topic:** User Interface
- **Identifier:** REPL://module/holiday_ops.gui.impl.lobby.presenters.ho_balance_presenter
- **Objects:** 289
- **Updated:** 2026-12-02 11:19:27

## Objects

### holiday_ops.gui.impl.lobby.presenters.ho_balance_presenter

- Type: module
- Evidence Levels: CONFIRMED

**Representation:**

holiday_ops/scripts/client/holiday_ops/gui/impl/lobby/presenters/ho_balance_presenter.pyc

**Attributes and Metadata (JSON):**

{
  "attribute_count": 47, 
  "attribute_names": [
    "CollectState", 
    "CollectorTooltipType", 
    "EVENT_BUS_SCOPE", 
    "GladeResourcesState", 
    "GladeState", 
    "HOBalancePresenter", 
    "HOCurrency", 
    "HOObjects", 
    "HOResourcesConvertPopover", 
    "HOWidgetTopMenu", 
    "HoResourceModel", 
    "HoResourcesBalanceModel", 
    "HolidayOpsNavigation", 
    "HolidayOpsObserver", 
    "IFriendServiceController", 
    "IHolidayOpsController", 
    "IHolidayOpsTriggerHintsController", 
    "ISettingsCore", 
    "IWalletController", 
    "LobbyStateMachine", 
    "NyResourceCollectorTooltip", 
    "R", 
    "RESOURCES_ORDER", 
    "ResourceTooltip", 
    "ResourcesEvent", 
    "SimpleNotifier", 
    "TriggerHintsStates", 
    "ViewComponent", 
    "ViewWithSidebarStateObserver", 
    "absolute_import", 
    "dependency", 
    "findFirst", 
    "g_playerEvents", 
    "getCollectingCooldownTime", 
    "getHOGeneralConfig", 
    "getLobbyStateMachine", 
    "isCollectingAvailable", 
    "isExtraCollectingAvailable", 
    "replaceNoneKwargsModel", 
    "time_utils", 
    "typing"
  ]
}

**Additional Topics:** Equipment and Consumables

### holiday_ops.gui.impl.lobby.presenters.ho_balance_presenter.CollectState

- Type: class
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "attribute_count": 16, 
  "attribute_names": [
    "AVAILABLE", 
    "AVAILABLEEXTRA", 
    "COLLECTED", 
    "FINISHED", 
    "UNAVAILABLE", 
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

### holiday_ops.gui.impl.lobby.presenters.ho_balance_presenter.CollectState._member_type_

- Type: method
- Evidence Levels: CONFIRMED

**Documentation:**

The most base type

**Attributes and Metadata (JSON):**

{
  "owner_class": "holiday_ops.gui.impl.lobby.presenters.ho_balance_presenter.CollectState"
}

**Additional Topics:** Equipment and Consumables

### holiday_ops.gui.impl.lobby.presenters.ho_balance_presenter.CollectorTooltipType

- Type: class
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "attribute_count": 16, 
  "attribute_names": [
    "AVAILABLE", 
    "AVAILABLEEXTRA", 
    "COLLECTED", 
    "FINISHED", 
    "UNAVAILABLE", 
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

### holiday_ops.gui.impl.lobby.presenters.ho_balance_presenter.CollectorTooltipType._member_type_

- Type: method
- Evidence Levels: CONFIRMED

**Documentation:**

The most base type

**Attributes and Metadata (JSON):**

{
  "owner_class": "holiday_ops.gui.impl.lobby.presenters.ho_balance_presenter.CollectorTooltipType"
}

**Additional Topics:** Equipment and Consumables

### holiday_ops.gui.impl.lobby.presenters.ho_balance_presenter.EVENT_BUS_SCOPE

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

### holiday_ops.gui.impl.lobby.presenters.ho_balance_presenter.GladeResourcesState

- Type: class
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "attribute_count": 5, 
  "attribute_names": [
    "STATE_ID", 
    "_Node__counter", 
    "_PARENT_CLS"
  ], 
  "bases": [
    "holiday_ops.gui.impl.lobby.states.GladeTabState"
  ]
}

**Additional Topics:** Resources and Configuration, Equipment and Consumables

### holiday_ops.gui.impl.lobby.presenters.ho_balance_presenter.GladeResourcesState._PARENT_CLS

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "holiday_ops.gui.impl.lobby.presenters.ho_balance_presenter.GladeResourcesState"
}

**Additional Topics:** Resources and Configuration, Equipment and Consumables

### holiday_ops.gui.impl.lobby.presenters.ho_balance_presenter.GladeState

- Type: class
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "attribute_count": 8, 
  "attribute_names": [
    "STATE_ID", 
    "_Node__counter", 
    "_PARENT_CLS", 
    "getObject", 
    "registerStates", 
    "registerTransitions"
  ], 
  "bases": [
    "gui.lobby_state_machine.states.LobbyState"
  ]
}

**Additional Topics:** Equipment and Consumables

### holiday_ops.gui.impl.lobby.presenters.ho_balance_presenter.GladeState._PARENT_CLS

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "holiday_ops.gui.impl.lobby.presenters.ho_balance_presenter.GladeState"
}

**Additional Topics:** Equipment and Consumables

### holiday_ops.gui.impl.lobby.presenters.ho_balance_presenter.GladeState.getObject

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "holiday_ops.gui.impl.lobby.presenters.ho_balance_presenter.GladeState"
}

**Additional Topics:** Equipment and Consumables

### holiday_ops.gui.impl.lobby.presenters.ho_balance_presenter.GladeState.registerStates

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "holiday_ops.gui.impl.lobby.presenters.ho_balance_presenter.GladeState"
}

**Additional Topics:** Equipment and Consumables

### holiday_ops.gui.impl.lobby.presenters.ho_balance_presenter.GladeState.registerTransitions

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "holiday_ops.gui.impl.lobby.presenters.ho_balance_presenter.GladeState"
}

**Additional Topics:** Equipment and Consumables

### holiday_ops.gui.impl.lobby.presenters.ho_balance_presenter.HOBalancePresenter

- Type: class
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "attribute_count": 41, 
  "attribute_names": [
    "_HOBalancePresenter__friendsService", 
    "_HOBalancePresenter__getCollectState", 
    "_HOBalancePresenter__isResourcesTabOpened", 
    "_HOBalancePresenter__onBalanceUpdated", 
    "_HOBalancePresenter__onCollectResources", 
    "_HOBalancePresenter__onCollectingUpdateLock", 
    "_HOBalancePresenter__onCollectingUpdateResource", 
    "_HOBalancePresenter__onDataUpdated", 
    "_HOBalancePresenter__onGoToResources", 
    "_HOBalancePresenter__onResourceCollected", 
    "_HOBalancePresenter__onServerSettingsChanged", 
    "_HOBalancePresenter__onSidebarSelected", 
    "_HOBalancePresenter__onTriggerHintsStateChanged", 
    "_HOBalancePresenter__onWalletChanged", 
    "_HOBalancePresenter__settingsCore", 
    "_HOBalancePresenter__stopNotification", 
    "_HOBalancePresenter__switchSubView", 
    "_HOBalancePresenter__triggerHintsController", 
    "_HOBalancePresenter__updateCollecting", 
    "_HOBalancePresenter__updatePanel", 
    "_HOBalancePresenter__updateResource", 
    "_HOBalancePresenter__updateResources", 
    "_HOBalancePresenter__wallet", 
    "_abc_cache", 
    "_abc_negative_cache", 
    "_abc_negative_cache_version", 
    "_abc_registry", 
    "_finalize", 
    "_friendsService", 
    "_getEvents", 
    "_getListeners", 
    "_hoController", 
    "_initialize", 
    "_onLoading", 
    "createPopOverContent", 
    "createToolTipContent", 
    "viewModel"
  ], 
  "bases": [
    "gui.impl.pub.view_component.ViewComponent"
  ]
}

**Additional Topics:** Equipment and Consumables

### holiday_ops.gui.impl.lobby.presenters.ho_balance_presenter.HOBalancePresenter._HOBalancePresenter__getCollectState

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "holiday_ops.gui.impl.lobby.presenters.ho_balance_presenter.HOBalancePresenter"
}

**Additional Topics:** Equipment and Consumables

### holiday_ops.gui.impl.lobby.presenters.ho_balance_presenter.HOBalancePresenter._HOBalancePresenter__isResourcesTabOpened

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "holiday_ops.gui.impl.lobby.presenters.ho_balance_presenter.HOBalancePresenter"
}

**Additional Topics:** Resources and Configuration, Equipment and Consumables

### holiday_ops.gui.impl.lobby.presenters.ho_balance_presenter.HOBalancePresenter._HOBalancePresenter__onBalanceUpdated

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "holiday_ops.gui.impl.lobby.presenters.ho_balance_presenter.HOBalancePresenter"
}

**Additional Topics:** Equipment and Consumables

### holiday_ops.gui.impl.lobby.presenters.ho_balance_presenter.HOBalancePresenter._HOBalancePresenter__onCollectResources

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "holiday_ops.gui.impl.lobby.presenters.ho_balance_presenter.HOBalancePresenter"
}

**Additional Topics:** Resources and Configuration, Equipment and Consumables

### holiday_ops.gui.impl.lobby.presenters.ho_balance_presenter.HOBalancePresenter._HOBalancePresenter__onCollectingUpdateLock

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, enable)

**Attributes and Metadata (JSON):**

{
  "owner_class": "holiday_ops.gui.impl.lobby.presenters.ho_balance_presenter.HOBalancePresenter"
}

**Additional Topics:** Equipment and Consumables

### holiday_ops.gui.impl.lobby.presenters.ho_balance_presenter.HOBalancePresenter._HOBalancePresenter__onCollectingUpdateResource

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, resourceID)

**Attributes and Metadata (JSON):**

{
  "owner_class": "holiday_ops.gui.impl.lobby.presenters.ho_balance_presenter.HOBalancePresenter"
}

**Additional Topics:** Equipment and Consumables, Resources and Configuration

### holiday_ops.gui.impl.lobby.presenters.ho_balance_presenter.HOBalancePresenter._HOBalancePresenter__onDataUpdated

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, *_)

**Attributes and Metadata (JSON):**

{
  "owner_class": "holiday_ops.gui.impl.lobby.presenters.ho_balance_presenter.HOBalancePresenter"
}

**Additional Topics:** Equipment and Consumables

### holiday_ops.gui.impl.lobby.presenters.ho_balance_presenter.HOBalancePresenter._HOBalancePresenter__onGoToResources

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "holiday_ops.gui.impl.lobby.presenters.ho_balance_presenter.HOBalancePresenter"
}

**Additional Topics:** Resources and Configuration, Equipment and Consumables

### holiday_ops.gui.impl.lobby.presenters.ho_balance_presenter.HOBalancePresenter._HOBalancePresenter__onResourceCollected

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, event)

**Attributes and Metadata (JSON):**

{
  "owner_class": "holiday_ops.gui.impl.lobby.presenters.ho_balance_presenter.HOBalancePresenter"
}

**Additional Topics:** Equipment and Consumables, Resources and Configuration

### holiday_ops.gui.impl.lobby.presenters.ho_balance_presenter.HOBalancePresenter._HOBalancePresenter__onServerSettingsChanged

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "holiday_ops.gui.impl.lobby.presenters.ho_balance_presenter.HOBalancePresenter"
}

**Additional Topics:** Client-Server Communication, Equipment and Consumables, Resources and Configuration, XML and Game Configuration

### holiday_ops.gui.impl.lobby.presenters.ho_balance_presenter.HOBalancePresenter._HOBalancePresenter__onSidebarSelected

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, tabName, menuName)

**Attributes and Metadata (JSON):**

{
  "owner_class": "holiday_ops.gui.impl.lobby.presenters.ho_balance_presenter.HOBalancePresenter"
}

**Additional Topics:** Equipment and Consumables

### holiday_ops.gui.impl.lobby.presenters.ho_balance_presenter.HOBalancePresenter._HOBalancePresenter__onTriggerHintsStateChanged

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "holiday_ops.gui.impl.lobby.presenters.ho_balance_presenter.HOBalancePresenter"
}

**Additional Topics:** Equipment and Consumables

### holiday_ops.gui.impl.lobby.presenters.ho_balance_presenter.HOBalancePresenter._HOBalancePresenter__onWalletChanged

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, _)

**Attributes and Metadata (JSON):**

{
  "owner_class": "holiday_ops.gui.impl.lobby.presenters.ho_balance_presenter.HOBalancePresenter"
}

**Additional Topics:** Equipment and Consumables

### holiday_ops.gui.impl.lobby.presenters.ho_balance_presenter.HOBalancePresenter._HOBalancePresenter__stopNotification

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "holiday_ops.gui.impl.lobby.presenters.ho_balance_presenter.HOBalancePresenter"
}

**Additional Topics:** Equipment and Consumables, Social Features and Communication

### holiday_ops.gui.impl.lobby.presenters.ho_balance_presenter.HOBalancePresenter._HOBalancePresenter__switchSubView

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, menuName)

**Attributes and Metadata (JSON):**

{
  "owner_class": "holiday_ops.gui.impl.lobby.presenters.ho_balance_presenter.HOBalancePresenter"
}

**Additional Topics:** Equipment and Consumables

### holiday_ops.gui.impl.lobby.presenters.ho_balance_presenter.HOBalancePresenter._HOBalancePresenter__updateCollecting

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, *args, **kwargs)

**Attributes and Metadata (JSON):**

{
  "owner_class": "holiday_ops.gui.impl.lobby.presenters.ho_balance_presenter.HOBalancePresenter"
}

**Additional Topics:** Equipment and Consumables

### holiday_ops.gui.impl.lobby.presenters.ho_balance_presenter.HOBalancePresenter._HOBalancePresenter__updatePanel

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "holiday_ops.gui.impl.lobby.presenters.ho_balance_presenter.HOBalancePresenter"
}

**Additional Topics:** Equipment and Consumables

### holiday_ops.gui.impl.lobby.presenters.ho_balance_presenter.HOBalancePresenter._HOBalancePresenter__updateResource

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, resourceID)

**Attributes and Metadata (JSON):**

{
  "owner_class": "holiday_ops.gui.impl.lobby.presenters.ho_balance_presenter.HOBalancePresenter"
}

**Additional Topics:** Equipment and Consumables, Resources and Configuration

### holiday_ops.gui.impl.lobby.presenters.ho_balance_presenter.HOBalancePresenter._HOBalancePresenter__updateResources

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "holiday_ops.gui.impl.lobby.presenters.ho_balance_presenter.HOBalancePresenter"
}

**Additional Topics:** Resources and Configuration, Equipment and Consumables

### holiday_ops.gui.impl.lobby.presenters.ho_balance_presenter.HOBalancePresenter._finalize

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "holiday_ops.gui.impl.lobby.presenters.ho_balance_presenter.HOBalancePresenter"
}

**Additional Topics:** Equipment and Consumables

### holiday_ops.gui.impl.lobby.presenters.ho_balance_presenter.HOBalancePresenter._getEvents

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "holiday_ops.gui.impl.lobby.presenters.ho_balance_presenter.HOBalancePresenter"
}

**Additional Topics:** Equipment and Consumables, Events and Handlers

### holiday_ops.gui.impl.lobby.presenters.ho_balance_presenter.HOBalancePresenter._getListeners

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "holiday_ops.gui.impl.lobby.presenters.ho_balance_presenter.HOBalancePresenter"
}

**Additional Topics:** Equipment and Consumables, Events and Handlers

### holiday_ops.gui.impl.lobby.presenters.ho_balance_presenter.HOBalancePresenter._initialize

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, *args, **kwargs)

**Attributes and Metadata (JSON):**

{
  "owner_class": "holiday_ops.gui.impl.lobby.presenters.ho_balance_presenter.HOBalancePresenter"
}

**Additional Topics:** Equipment and Consumables

### holiday_ops.gui.impl.lobby.presenters.ho_balance_presenter.HOBalancePresenter._onLoading

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, *args, **kwargs)

**Attributes and Metadata (JSON):**

{
  "owner_class": "holiday_ops.gui.impl.lobby.presenters.ho_balance_presenter.HOBalancePresenter"
}

**Additional Topics:** Equipment and Consumables

### holiday_ops.gui.impl.lobby.presenters.ho_balance_presenter.HOBalancePresenter.createPopOverContent

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, event)

**Attributes and Metadata (JSON):**

{
  "owner_class": "holiday_ops.gui.impl.lobby.presenters.ho_balance_presenter.HOBalancePresenter"
}

**Additional Topics:** Equipment and Consumables

### holiday_ops.gui.impl.lobby.presenters.ho_balance_presenter.HOBalancePresenter.createToolTipContent

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, event, contentID)

**Attributes and Metadata (JSON):**

{
  "owner_class": "holiday_ops.gui.impl.lobby.presenters.ho_balance_presenter.HOBalancePresenter"
}

**Additional Topics:** Equipment and Consumables

### holiday_ops.gui.impl.lobby.presenters.ho_balance_presenter.HOBalancePresenter.viewModel

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "holiday_ops.gui.impl.lobby.presenters.ho_balance_presenter.HOBalancePresenter"
}

**Additional Topics:** Battle Modes and Scenarios, Equipment and Consumables

### holiday_ops.gui.impl.lobby.presenters.ho_balance_presenter.HOCurrency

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

**Additional Topics:** Equipment and Consumables, Progression and Economy

### holiday_ops.gui.impl.lobby.presenters.ho_balance_presenter.HOObjects

- Type: class
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "attribute_count": 17, 
  "attribute_names": [
    "ALL", 
    "CELEBRITY", 
    "CELEBRITY_A", 
    "CELEBRITY_GROUP", 
    "CHALLENGE", 
    "FIELD_KITCHEN", 
    "GIFT_MACHINE", 
    "GIFT_MACHINE_SIDE", 
    "MARKETPLACE", 
    "RESOURCES", 
    "SACK_OWNER", 
    "SCULPTURE", 
    "TOWN", 
    "TREE", 
    "UPGRADABLE_GROUP"
  ], 
  "bases": [
    "shared_utils.CONST_CONTAINER"
  ]
}

**Additional Topics:** Equipment and Consumables

### holiday_ops.gui.impl.lobby.presenters.ho_balance_presenter.HOResourcesConvertPopover

- Type: class
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "attribute_count": 27, 
  "attribute_names": [
    "_HOResourcesConvertPopover__checkConvertResult", 
    "_HOResourcesConvertPopover__hoController", 
    "_HOResourcesConvertPopover__lootBoxes", 
    "_HOResourcesConvertPopover__onChangeResourcesType", 
    "_HOResourcesConvertPopover__onConvertClick", 
    "_HOResourcesConvertPopover__updateAvailableResources", 
    "_HOResourcesConvertPopover__updateBoxesAvailability", 
    "_HOResourcesConvertPopover__updateWallet", 
    "_HOResourcesConvertPopover__wallet", 
    "_abc_cache", 
    "_abc_negative_cache", 
    "_abc_negative_cache_version", 
    "_abc_registry", 
    "_convert", 
    "_finalize", 
    "_getEvents", 
    "_initialize", 
    "_onGoToQuests", 
    "_onGoToRewardKits", 
    "_onLoading", 
    "createToolTipContent", 
    "viewModel"
  ], 
  "bases": [
    "gui.impl.pub.view_impl.PopOverViewImpl"
  ]
}

**Additional Topics:** Resources and Configuration, Equipment and Consumables

### holiday_ops.gui.impl.lobby.presenters.ho_balance_presenter.HOResourcesConvertPopover._HOResourcesConvertPopover__checkConvertResult

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (result)

**Attributes and Metadata (JSON):**

{
  "owner_class": "holiday_ops.gui.impl.lobby.presenters.ho_balance_presenter.HOResourcesConvertPopover"
}

**Additional Topics:** Resources and Configuration, Equipment and Consumables

### holiday_ops.gui.impl.lobby.presenters.ho_balance_presenter.HOResourcesConvertPopover._HOResourcesConvertPopover__onChangeResourcesType

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, args)

**Attributes and Metadata (JSON):**

{
  "owner_class": "holiday_ops.gui.impl.lobby.presenters.ho_balance_presenter.HOResourcesConvertPopover"
}

**Additional Topics:** Resources and Configuration, Equipment and Consumables

### holiday_ops.gui.impl.lobby.presenters.ho_balance_presenter.HOResourcesConvertPopover._HOResourcesConvertPopover__onConvertClick

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, args)

**Attributes and Metadata (JSON):**

{
  "owner_class": "holiday_ops.gui.impl.lobby.presenters.ho_balance_presenter.HOResourcesConvertPopover"
}

**Additional Topics:** Resources and Configuration, Equipment and Consumables

### holiday_ops.gui.impl.lobby.presenters.ho_balance_presenter.HOResourcesConvertPopover._HOResourcesConvertPopover__updateAvailableResources

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, *args, **kwargs)

**Attributes and Metadata (JSON):**

{
  "owner_class": "holiday_ops.gui.impl.lobby.presenters.ho_balance_presenter.HOResourcesConvertPopover"
}

**Additional Topics:** Resources and Configuration, Equipment and Consumables

### holiday_ops.gui.impl.lobby.presenters.ho_balance_presenter.HOResourcesConvertPopover._HOResourcesConvertPopover__updateBoxesAvailability

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "holiday_ops.gui.impl.lobby.presenters.ho_balance_presenter.HOResourcesConvertPopover"
}

**Additional Topics:** Resources and Configuration, Equipment and Consumables

### holiday_ops.gui.impl.lobby.presenters.ho_balance_presenter.HOResourcesConvertPopover._HOResourcesConvertPopover__updateWallet

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, *args)

**Attributes and Metadata (JSON):**

{
  "owner_class": "holiday_ops.gui.impl.lobby.presenters.ho_balance_presenter.HOResourcesConvertPopover"
}

**Additional Topics:** Resources and Configuration, Equipment and Consumables

### holiday_ops.gui.impl.lobby.presenters.ho_balance_presenter.HOResourcesConvertPopover._convert

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (*kargs, **kwargs)

**Attributes and Metadata (JSON):**

{
  "owner_class": "holiday_ops.gui.impl.lobby.presenters.ho_balance_presenter.HOResourcesConvertPopover"
}

**Additional Topics:** Resources and Configuration, Equipment and Consumables

### holiday_ops.gui.impl.lobby.presenters.ho_balance_presenter.HOResourcesConvertPopover._finalize

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "holiday_ops.gui.impl.lobby.presenters.ho_balance_presenter.HOResourcesConvertPopover"
}

**Additional Topics:** Resources and Configuration, Equipment and Consumables

### holiday_ops.gui.impl.lobby.presenters.ho_balance_presenter.HOResourcesConvertPopover._getEvents

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "holiday_ops.gui.impl.lobby.presenters.ho_balance_presenter.HOResourcesConvertPopover"
}

**Additional Topics:** Resources and Configuration, Equipment and Consumables, Events and Handlers

### holiday_ops.gui.impl.lobby.presenters.ho_balance_presenter.HOResourcesConvertPopover._initialize

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, *args, **kwargs)

**Attributes and Metadata (JSON):**

{
  "owner_class": "holiday_ops.gui.impl.lobby.presenters.ho_balance_presenter.HOResourcesConvertPopover"
}

**Additional Topics:** Resources and Configuration, Equipment and Consumables

### holiday_ops.gui.impl.lobby.presenters.ho_balance_presenter.HOResourcesConvertPopover._onGoToQuests

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "holiday_ops.gui.impl.lobby.presenters.ho_balance_presenter.HOResourcesConvertPopover"
}

**Additional Topics:** Resources and Configuration, Equipment and Consumables, Missions and Objectives

### holiday_ops.gui.impl.lobby.presenters.ho_balance_presenter.HOResourcesConvertPopover._onGoToRewardKits

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "holiday_ops.gui.impl.lobby.presenters.ho_balance_presenter.HOResourcesConvertPopover"
}

**Additional Topics:** Resources and Configuration, Equipment and Consumables, Progression and Economy

### holiday_ops.gui.impl.lobby.presenters.ho_balance_presenter.HOResourcesConvertPopover._onLoading

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, *args, **kwargs)

**Attributes and Metadata (JSON):**

{
  "owner_class": "holiday_ops.gui.impl.lobby.presenters.ho_balance_presenter.HOResourcesConvertPopover"
}

**Additional Topics:** Resources and Configuration, Equipment and Consumables

### holiday_ops.gui.impl.lobby.presenters.ho_balance_presenter.HOResourcesConvertPopover.createToolTipContent

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, event, contentID)

**Attributes and Metadata (JSON):**

{
  "owner_class": "holiday_ops.gui.impl.lobby.presenters.ho_balance_presenter.HOResourcesConvertPopover"
}

**Additional Topics:** Resources and Configuration, Equipment and Consumables

### holiday_ops.gui.impl.lobby.presenters.ho_balance_presenter.HOResourcesConvertPopover.viewModel

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "holiday_ops.gui.impl.lobby.presenters.ho_balance_presenter.HOResourcesConvertPopover"
}

**Additional Topics:** Resources and Configuration, Battle Modes and Scenarios, Equipment and Consumables

### holiday_ops.gui.impl.lobby.presenters.ho_balance_presenter.HOWidgetTopMenu

- Type: class
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "attribute_count": 14, 
  "attribute_names": [
    "ALL_FRIEND_HANGAR", 
    "ALL_PLAYER_HANGAR", 
    "CHALLENGE", 
    "FRIENDS", 
    "FRIEND_CHALLENGE", 
    "FRIEND_GLADE", 
    "GIFT_MACHINE", 
    "GLADE", 
    "MARKETPLACE", 
    "REWARDS"
  ], 
  "bases": [
    "__builtin__.object"
  ]
}

**Additional Topics:** Equipment and Consumables

### holiday_ops.gui.impl.lobby.presenters.ho_balance_presenter.HoResourceModel

- Type: class
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "attribute_count": 9, 
  "attribute_names": [
    "_initialize", 
    "getType", 
    "getValue", 
    "setType", 
    "setValue"
  ], 
  "bases": [
    "frameworks.wulf.view.view_model.ViewModel"
  ]
}

**Additional Topics:** Battle Modes and Scenarios, Equipment and Consumables, Resources and Configuration

### holiday_ops.gui.impl.lobby.presenters.ho_balance_presenter.HoResourceModel._initialize

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "holiday_ops.gui.impl.lobby.presenters.ho_balance_presenter.HoResourceModel"
}

**Additional Topics:** Battle Modes and Scenarios, Equipment and Consumables, Resources and Configuration

### holiday_ops.gui.impl.lobby.presenters.ho_balance_presenter.HoResourceModel.getType

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "holiday_ops.gui.impl.lobby.presenters.ho_balance_presenter.HoResourceModel"
}

**Additional Topics:** Battle Modes and Scenarios, Equipment and Consumables, Resources and Configuration

### holiday_ops.gui.impl.lobby.presenters.ho_balance_presenter.HoResourceModel.getValue

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "holiday_ops.gui.impl.lobby.presenters.ho_balance_presenter.HoResourceModel"
}

**Additional Topics:** Battle Modes and Scenarios, Equipment and Consumables, Resources and Configuration

### holiday_ops.gui.impl.lobby.presenters.ho_balance_presenter.HoResourceModel.setType

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, value)

**Attributes and Metadata (JSON):**

{
  "owner_class": "holiday_ops.gui.impl.lobby.presenters.ho_balance_presenter.HoResourceModel"
}

**Additional Topics:** Battle Modes and Scenarios, Equipment and Consumables, Resources and Configuration

### holiday_ops.gui.impl.lobby.presenters.ho_balance_presenter.HoResourceModel.setValue

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, value)

**Attributes and Metadata (JSON):**

{
  "owner_class": "holiday_ops.gui.impl.lobby.presenters.ho_balance_presenter.HoResourceModel"
}

**Additional Topics:** Battle Modes and Scenarios, Equipment and Consumables, Resources and Configuration

### holiday_ops.gui.impl.lobby.presenters.ho_balance_presenter.HoResourcesBalanceModel

- Type: class
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "attribute_count": 23, 
  "attribute_names": [
    "_initialize", 
    "getCollectCooldown", 
    "getCollectState", 
    "getIsFriendHangar", 
    "getIsHintVisible", 
    "getIsResourcesTabOpen", 
    "getIsWalletAvailable", 
    "getResources", 
    "getResourcesType", 
    "onCollectResources", 
    "onGoToResources", 
    "pollCollectCooldown", 
    "setCollectCooldown", 
    "setCollectState", 
    "setIsFriendHangar", 
    "setIsHintVisible", 
    "setIsResourcesTabOpen", 
    "setIsWalletAvailable", 
    "setResources"
  ], 
  "bases": [
    "frameworks.wulf.view.view_model.ViewModel"
  ]
}

**Additional Topics:** Resources and Configuration, Battle Modes and Scenarios, Equipment and Consumables

### holiday_ops.gui.impl.lobby.presenters.ho_balance_presenter.HoResourcesBalanceModel._initialize

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "holiday_ops.gui.impl.lobby.presenters.ho_balance_presenter.HoResourcesBalanceModel"
}

**Additional Topics:** Resources and Configuration, Battle Modes and Scenarios, Equipment and Consumables

### holiday_ops.gui.impl.lobby.presenters.ho_balance_presenter.HoResourcesBalanceModel.getCollectCooldown

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "holiday_ops.gui.impl.lobby.presenters.ho_balance_presenter.HoResourcesBalanceModel"
}

**Additional Topics:** Resources and Configuration, Battle Modes and Scenarios, Equipment and Consumables

### holiday_ops.gui.impl.lobby.presenters.ho_balance_presenter.HoResourcesBalanceModel.getCollectState

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "holiday_ops.gui.impl.lobby.presenters.ho_balance_presenter.HoResourcesBalanceModel"
}

**Additional Topics:** Resources and Configuration, Battle Modes and Scenarios, Equipment and Consumables

### holiday_ops.gui.impl.lobby.presenters.ho_balance_presenter.HoResourcesBalanceModel.getIsFriendHangar

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "holiday_ops.gui.impl.lobby.presenters.ho_balance_presenter.HoResourcesBalanceModel"
}

**Additional Topics:** Resources and Configuration, Battle Modes and Scenarios, Equipment and Consumables, Hangar and Garage

### holiday_ops.gui.impl.lobby.presenters.ho_balance_presenter.HoResourcesBalanceModel.getIsHintVisible

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "holiday_ops.gui.impl.lobby.presenters.ho_balance_presenter.HoResourcesBalanceModel"
}

**Additional Topics:** Resources and Configuration, Battle Modes and Scenarios, Equipment and Consumables

### holiday_ops.gui.impl.lobby.presenters.ho_balance_presenter.HoResourcesBalanceModel.getIsResourcesTabOpen

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "holiday_ops.gui.impl.lobby.presenters.ho_balance_presenter.HoResourcesBalanceModel"
}

**Additional Topics:** Resources and Configuration, Battle Modes and Scenarios, Equipment and Consumables

### holiday_ops.gui.impl.lobby.presenters.ho_balance_presenter.HoResourcesBalanceModel.getIsWalletAvailable

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "holiday_ops.gui.impl.lobby.presenters.ho_balance_presenter.HoResourcesBalanceModel"
}

**Additional Topics:** Resources and Configuration, Battle Modes and Scenarios, Equipment and Consumables

### holiday_ops.gui.impl.lobby.presenters.ho_balance_presenter.HoResourcesBalanceModel.getResources

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "holiday_ops.gui.impl.lobby.presenters.ho_balance_presenter.HoResourcesBalanceModel"
}

**Additional Topics:** Resources and Configuration, Battle Modes and Scenarios, Equipment and Consumables

### holiday_ops.gui.impl.lobby.presenters.ho_balance_presenter.HoResourcesBalanceModel.getResourcesType

- Type: method
- Evidence Levels: CONFIRMED
- Signature: ()

**Attributes and Metadata (JSON):**

{
  "owner_class": "holiday_ops.gui.impl.lobby.presenters.ho_balance_presenter.HoResourcesBalanceModel"
}

**Additional Topics:** Resources and Configuration, Battle Modes and Scenarios, Equipment and Consumables

### holiday_ops.gui.impl.lobby.presenters.ho_balance_presenter.HoResourcesBalanceModel.setCollectCooldown

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, value)

**Attributes and Metadata (JSON):**

{
  "owner_class": "holiday_ops.gui.impl.lobby.presenters.ho_balance_presenter.HoResourcesBalanceModel"
}

**Additional Topics:** Resources and Configuration, Battle Modes and Scenarios, Equipment and Consumables

### holiday_ops.gui.impl.lobby.presenters.ho_balance_presenter.HoResourcesBalanceModel.setCollectState

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, value)

**Attributes and Metadata (JSON):**

{
  "owner_class": "holiday_ops.gui.impl.lobby.presenters.ho_balance_presenter.HoResourcesBalanceModel"
}

**Additional Topics:** Resources and Configuration, Battle Modes and Scenarios, Equipment and Consumables

### holiday_ops.gui.impl.lobby.presenters.ho_balance_presenter.HoResourcesBalanceModel.setIsFriendHangar

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, value)

**Attributes and Metadata (JSON):**

{
  "owner_class": "holiday_ops.gui.impl.lobby.presenters.ho_balance_presenter.HoResourcesBalanceModel"
}

**Additional Topics:** Resources and Configuration, Battle Modes and Scenarios, Equipment and Consumables, Hangar and Garage

### holiday_ops.gui.impl.lobby.presenters.ho_balance_presenter.HoResourcesBalanceModel.setIsHintVisible

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, value)

**Attributes and Metadata (JSON):**

{
  "owner_class": "holiday_ops.gui.impl.lobby.presenters.ho_balance_presenter.HoResourcesBalanceModel"
}

**Additional Topics:** Resources and Configuration, Battle Modes and Scenarios, Equipment and Consumables

### holiday_ops.gui.impl.lobby.presenters.ho_balance_presenter.HoResourcesBalanceModel.setIsResourcesTabOpen

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, value)

**Attributes and Metadata (JSON):**

{
  "owner_class": "holiday_ops.gui.impl.lobby.presenters.ho_balance_presenter.HoResourcesBalanceModel"
}

**Additional Topics:** Resources and Configuration, Battle Modes and Scenarios, Equipment and Consumables

### holiday_ops.gui.impl.lobby.presenters.ho_balance_presenter.HoResourcesBalanceModel.setIsWalletAvailable

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, value)

**Attributes and Metadata (JSON):**

{
  "owner_class": "holiday_ops.gui.impl.lobby.presenters.ho_balance_presenter.HoResourcesBalanceModel"
}

**Additional Topics:** Resources and Configuration, Battle Modes and Scenarios, Equipment and Consumables

### holiday_ops.gui.impl.lobby.presenters.ho_balance_presenter.HoResourcesBalanceModel.setResources

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, value)

**Attributes and Metadata (JSON):**

{
  "owner_class": "holiday_ops.gui.impl.lobby.presenters.ho_balance_presenter.HoResourcesBalanceModel"
}

**Additional Topics:** Resources and Configuration, Battle Modes and Scenarios, Equipment and Consumables

### holiday_ops.gui.impl.lobby.presenters.ho_balance_presenter.HolidayOpsNavigation

- Type: class
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "attribute_count": 13, 
  "attribute_names": [
    "_navigationState", 
    "clear", 
    "closeMainViewInProcess", 
    "getCurrentMenuName", 
    "getCurrentObject", 
    "getNavigationState", 
    "onVSEObjectChanged", 
    "setCurrentMenuName", 
    "setObject"
  ], 
  "bases": [
    "__builtin__.object"
  ]
}

**Additional Topics:** Equipment and Consumables

### holiday_ops.gui.impl.lobby.presenters.ho_balance_presenter.HolidayOpsNavigation.clear

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (cls)

**Attributes and Metadata (JSON):**

{
  "owner_class": "holiday_ops.gui.impl.lobby.presenters.ho_balance_presenter.HolidayOpsNavigation"
}

**Additional Topics:** Equipment and Consumables

### holiday_ops.gui.impl.lobby.presenters.ho_balance_presenter.HolidayOpsNavigation.closeMainViewInProcess

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (cls, isClose)

**Attributes and Metadata (JSON):**

{
  "owner_class": "holiday_ops.gui.impl.lobby.presenters.ho_balance_presenter.HolidayOpsNavigation"
}

**Additional Topics:** Equipment and Consumables, Platform and System Integration

### holiday_ops.gui.impl.lobby.presenters.ho_balance_presenter.HolidayOpsNavigation.getCurrentMenuName

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (cls)

**Attributes and Metadata (JSON):**

{
  "owner_class": "holiday_ops.gui.impl.lobby.presenters.ho_balance_presenter.HolidayOpsNavigation"
}

**Additional Topics:** Equipment and Consumables

### holiday_ops.gui.impl.lobby.presenters.ho_balance_presenter.HolidayOpsNavigation.getCurrentObject

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (cls)

**Attributes and Metadata (JSON):**

{
  "owner_class": "holiday_ops.gui.impl.lobby.presenters.ho_balance_presenter.HolidayOpsNavigation"
}

**Additional Topics:** Equipment and Consumables

### holiday_ops.gui.impl.lobby.presenters.ho_balance_presenter.HolidayOpsNavigation.getNavigationState

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (cls)

**Attributes and Metadata (JSON):**

{
  "owner_class": "holiday_ops.gui.impl.lobby.presenters.ho_balance_presenter.HolidayOpsNavigation"
}

**Additional Topics:** Equipment and Consumables

### holiday_ops.gui.impl.lobby.presenters.ho_balance_presenter.HolidayOpsNavigation.onVSEObjectChanged

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "holiday_ops.gui.impl.lobby.presenters.ho_balance_presenter.HolidayOpsNavigation"
}

**Additional Topics:** Equipment and Consumables

### holiday_ops.gui.impl.lobby.presenters.ho_balance_presenter.HolidayOpsNavigation.setCurrentMenuName

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (cls, name)

**Attributes and Metadata (JSON):**

{
  "owner_class": "holiday_ops.gui.impl.lobby.presenters.ho_balance_presenter.HolidayOpsNavigation"
}

**Additional Topics:** Equipment and Consumables

### holiday_ops.gui.impl.lobby.presenters.ho_balance_presenter.HolidayOpsNavigation.setObject

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (cls, name)

**Attributes and Metadata (JSON):**

{
  "owner_class": "holiday_ops.gui.impl.lobby.presenters.ho_balance_presenter.HolidayOpsNavigation"
}

**Additional Topics:** Equipment and Consumables

### holiday_ops.gui.impl.lobby.presenters.ho_balance_presenter.HolidayOpsObserver

- Type: class
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "attribute_count": 9, 
  "attribute_names": [
    "clear", 
    "isObservingState", 
    "onEnterState", 
    "onExitState"
  ], 
  "bases": [
    "frameworks_common.state_machine.observers.BaseStateObserver"
  ]
}

**Additional Topics:** Client-Server Communication, Equipment and Consumables, Events and Handlers

### holiday_ops.gui.impl.lobby.presenters.ho_balance_presenter.HolidayOpsObserver.clear

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "holiday_ops.gui.impl.lobby.presenters.ho_balance_presenter.HolidayOpsObserver"
}

**Additional Topics:** Client-Server Communication, Equipment and Consumables, Events and Handlers

### holiday_ops.gui.impl.lobby.presenters.ho_balance_presenter.HolidayOpsObserver.isObservingState

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, state)

**Attributes and Metadata (JSON):**

{
  "owner_class": "holiday_ops.gui.impl.lobby.presenters.ho_balance_presenter.HolidayOpsObserver"
}

**Additional Topics:** Client-Server Communication, Equipment and Consumables, Events and Handlers

### holiday_ops.gui.impl.lobby.presenters.ho_balance_presenter.HolidayOpsObserver.onEnterState

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, state, event)

**Attributes and Metadata (JSON):**

{
  "owner_class": "holiday_ops.gui.impl.lobby.presenters.ho_balance_presenter.HolidayOpsObserver"
}

**Additional Topics:** Client-Server Communication, Equipment and Consumables, Events and Handlers

### holiday_ops.gui.impl.lobby.presenters.ho_balance_presenter.HolidayOpsObserver.onExitState

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, state, event)

**Attributes and Metadata (JSON):**

{
  "owner_class": "holiday_ops.gui.impl.lobby.presenters.ho_balance_presenter.HolidayOpsObserver"
}

**Additional Topics:** Client-Server Communication, Equipment and Consumables, Events and Handlers

### holiday_ops.gui.impl.lobby.presenters.ho_balance_presenter.IFriendServiceController

- Type: class
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "attribute_count": 27, 
  "attribute_names": [
    "addBestFriend", 
    "bestFriendList", 
    "collectFriendResources", 
    "deleteBestFriend", 
    "enterFriendHangar", 
    "friendHangarSpaId", 
    "friendList", 
    "getBestFriendsResourceData", 
    "getFriendCollectingCooldownTime", 
    "getFriendName", 
    "getFriendState", 
    "getFriendTokens", 
    "hasBeenUpdatedOnce", 
    "isFriendOnline", 
    "isInFriendHangar", 
    "isServiceEnabled", 
    "leaveFriendHangar", 
    "maxBestFriendsCount", 
    "onBestFriendsUpdated", 
    "onFriendHangarEnter", 
    "onFriendHangarExit", 
    "onFriendServiceStateChanged", 
    "onSwitchFriendCollectingState", 
    "preLeaveFriendHangar", 
    "updateFriendList"
  ], 
  "bases": [
    "skeletons.gui.game_control.IGameController"
  ]
}

**Additional Topics:** Entities and Components, Equipment and Consumables, Social Features and Communication

### holiday_ops.gui.impl.lobby.presenters.ho_balance_presenter.IFriendServiceController.addBestFriend

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, spaId)

**Attributes and Metadata (JSON):**

{
  "owner_class": "holiday_ops.gui.impl.lobby.presenters.ho_balance_presenter.IFriendServiceController"
}

**Additional Topics:** Entities and Components, Equipment and Consumables, Social Features and Communication

### holiday_ops.gui.impl.lobby.presenters.ho_balance_presenter.IFriendServiceController.bestFriendList

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "holiday_ops.gui.impl.lobby.presenters.ho_balance_presenter.IFriendServiceController"
}

**Additional Topics:** Entities and Components, Equipment and Consumables, Social Features and Communication

### holiday_ops.gui.impl.lobby.presenters.ho_balance_presenter.IFriendServiceController.collectFriendResources

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "holiday_ops.gui.impl.lobby.presenters.ho_balance_presenter.IFriendServiceController"
}

**Additional Topics:** Resources and Configuration, Entities and Components, Equipment and Consumables, Social Features and Communication

### holiday_ops.gui.impl.lobby.presenters.ho_balance_presenter.IFriendServiceController.deleteBestFriend

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, spaId)

**Attributes and Metadata (JSON):**

{
  "owner_class": "holiday_ops.gui.impl.lobby.presenters.ho_balance_presenter.IFriendServiceController"
}

**Additional Topics:** Entities and Components, Equipment and Consumables, Social Features and Communication

### holiday_ops.gui.impl.lobby.presenters.ho_balance_presenter.IFriendServiceController.enterFriendHangar

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (*args, **kwargs)

**Attributes and Metadata (JSON):**

{
  "owner_class": "holiday_ops.gui.impl.lobby.presenters.ho_balance_presenter.IFriendServiceController"
}

**Additional Topics:** Entities and Components, Equipment and Consumables, Hangar and Garage, Social Features and Communication

### holiday_ops.gui.impl.lobby.presenters.ho_balance_presenter.IFriendServiceController.friendHangarSpaId

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "holiday_ops.gui.impl.lobby.presenters.ho_balance_presenter.IFriendServiceController"
}

**Additional Topics:** Entities and Components, Equipment and Consumables, Hangar and Garage, Social Features and Communication

### holiday_ops.gui.impl.lobby.presenters.ho_balance_presenter.IFriendServiceController.friendList

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "holiday_ops.gui.impl.lobby.presenters.ho_balance_presenter.IFriendServiceController"
}

**Additional Topics:** Entities and Components, Equipment and Consumables, Social Features and Communication

### holiday_ops.gui.impl.lobby.presenters.ho_balance_presenter.IFriendServiceController.getBestFriendsResourceData

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "holiday_ops.gui.impl.lobby.presenters.ho_balance_presenter.IFriendServiceController"
}

**Additional Topics:** Entities and Components, Equipment and Consumables, Resources and Configuration, Social Features and Communication

### holiday_ops.gui.impl.lobby.presenters.ho_balance_presenter.IFriendServiceController.getFriendCollectingCooldownTime

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "holiday_ops.gui.impl.lobby.presenters.ho_balance_presenter.IFriendServiceController"
}

**Additional Topics:** Entities and Components, Equipment and Consumables, Social Features and Communication

### holiday_ops.gui.impl.lobby.presenters.ho_balance_presenter.IFriendServiceController.getFriendName

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, spaId)

**Attributes and Metadata (JSON):**

{
  "owner_class": "holiday_ops.gui.impl.lobby.presenters.ho_balance_presenter.IFriendServiceController"
}

**Additional Topics:** Entities and Components, Equipment and Consumables, Social Features and Communication

### holiday_ops.gui.impl.lobby.presenters.ho_balance_presenter.IFriendServiceController.getFriendState

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "holiday_ops.gui.impl.lobby.presenters.ho_balance_presenter.IFriendServiceController"
}

**Additional Topics:** Entities and Components, Equipment and Consumables, Social Features and Communication

### holiday_ops.gui.impl.lobby.presenters.ho_balance_presenter.IFriendServiceController.getFriendTokens

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "holiday_ops.gui.impl.lobby.presenters.ho_balance_presenter.IFriendServiceController"
}

**Additional Topics:** Entities and Components, Equipment and Consumables, Social Features and Communication

### holiday_ops.gui.impl.lobby.presenters.ho_balance_presenter.IFriendServiceController.hasBeenUpdatedOnce

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "holiday_ops.gui.impl.lobby.presenters.ho_balance_presenter.IFriendServiceController"
}

**Additional Topics:** Entities and Components, Equipment and Consumables, Social Features and Communication

### holiday_ops.gui.impl.lobby.presenters.ho_balance_presenter.IFriendServiceController.isFriendOnline

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, spaId)

**Attributes and Metadata (JSON):**

{
  "owner_class": "holiday_ops.gui.impl.lobby.presenters.ho_balance_presenter.IFriendServiceController"
}

**Additional Topics:** Entities and Components, Equipment and Consumables, Social Features and Communication

### holiday_ops.gui.impl.lobby.presenters.ho_balance_presenter.IFriendServiceController.isInFriendHangar

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "holiday_ops.gui.impl.lobby.presenters.ho_balance_presenter.IFriendServiceController"
}

**Additional Topics:** Entities and Components, Equipment and Consumables, Hangar and Garage, Social Features and Communication

### holiday_ops.gui.impl.lobby.presenters.ho_balance_presenter.IFriendServiceController.isServiceEnabled

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "holiday_ops.gui.impl.lobby.presenters.ho_balance_presenter.IFriendServiceController"
}

**Additional Topics:** Entities and Components, Equipment and Consumables, Social Features and Communication

### holiday_ops.gui.impl.lobby.presenters.ho_balance_presenter.IFriendServiceController.leaveFriendHangar

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "holiday_ops.gui.impl.lobby.presenters.ho_balance_presenter.IFriendServiceController"
}

**Additional Topics:** Entities and Components, Equipment and Consumables, Hangar and Garage, Social Features and Communication

### holiday_ops.gui.impl.lobby.presenters.ho_balance_presenter.IFriendServiceController.maxBestFriendsCount

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "holiday_ops.gui.impl.lobby.presenters.ho_balance_presenter.IFriendServiceController"
}

**Additional Topics:** Entities and Components, Equipment and Consumables, Social Features and Communication

### holiday_ops.gui.impl.lobby.presenters.ho_balance_presenter.IFriendServiceController.preLeaveFriendHangar

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "holiday_ops.gui.impl.lobby.presenters.ho_balance_presenter.IFriendServiceController"
}

**Additional Topics:** Entities and Components, Equipment and Consumables, Hangar and Garage, Social Features and Communication

### holiday_ops.gui.impl.lobby.presenters.ho_balance_presenter.IFriendServiceController.updateFriendList

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (*args, **kwargs)

**Attributes and Metadata (JSON):**

{
  "owner_class": "holiday_ops.gui.impl.lobby.presenters.ho_balance_presenter.IFriendServiceController"
}

**Additional Topics:** Entities and Components, Equipment and Consumables, Social Features and Communication

### holiday_ops.gui.impl.lobby.presenters.ho_balance_presenter.IHolidayOpsController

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

**Additional Topics:** Entities and Components, Equipment and Consumables

### holiday_ops.gui.impl.lobby.presenters.ho_balance_presenter.IHolidayOpsController.checkForNewToys

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "holiday_ops.gui.impl.lobby.presenters.ho_balance_presenter.IHolidayOpsController"
}

**Additional Topics:** Entities and Components, Equipment and Consumables

### holiday_ops.gui.impl.lobby.presenters.ho_balance_presenter.IHolidayOpsController.checkForNewToysByType

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, objectType)

**Attributes and Metadata (JSON):**

{
  "owner_class": "holiday_ops.gui.impl.lobby.presenters.ho_balance_presenter.IHolidayOpsController"
}

**Additional Topics:** Entities and Components, Equipment and Consumables

### holiday_ops.gui.impl.lobby.presenters.ho_balance_presenter.IHolidayOpsController.checkForNewToysInSlot

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, slot)

**Attributes and Metadata (JSON):**

{
  "owner_class": "holiday_ops.gui.impl.lobby.presenters.ho_balance_presenter.IHolidayOpsController"
}

**Additional Topics:** Entities and Components, Equipment and Consumables

### holiday_ops.gui.impl.lobby.presenters.ho_balance_presenter.IHolidayOpsController.chooseXPBonus

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, choiceID)

**Attributes and Metadata (JSON):**

{
  "owner_class": "holiday_ops.gui.impl.lobby.presenters.ho_balance_presenter.IHolidayOpsController"
}

**Additional Topics:** Entities and Components, Equipment and Consumables

### holiday_ops.gui.impl.lobby.presenters.ho_balance_presenter.IHolidayOpsController.convertResources

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "holiday_ops.gui.impl.lobby.presenters.ho_balance_presenter.IHolidayOpsController"
}

**Additional Topics:** Resources and Configuration, Entities and Components, Equipment and Consumables

### holiday_ops.gui.impl.lobby.presenters.ho_balance_presenter.IHolidayOpsController.currencies

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "holiday_ops.gui.impl.lobby.presenters.ho_balance_presenter.IHolidayOpsController"
}

**Additional Topics:** Entities and Components, Equipment and Consumables

### holiday_ops.gui.impl.lobby.presenters.ho_balance_presenter.IHolidayOpsController.customizationObjects

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "holiday_ops.gui.impl.lobby.presenters.ho_balance_presenter.IHolidayOpsController"
}

**Additional Topics:** Vehicle Customization, Entities and Components, Equipment and Consumables, Hangar and Garage

### holiday_ops.gui.impl.lobby.presenters.ho_balance_presenter.IHolidayOpsController.getAllCollectedToysId

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "holiday_ops.gui.impl.lobby.presenters.ho_balance_presenter.IHolidayOpsController"
}

**Additional Topics:** Entities and Components, Equipment and Consumables

### holiday_ops.gui.impl.lobby.presenters.ho_balance_presenter.IHolidayOpsController.getEnvironmentState

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "holiday_ops.gui.impl.lobby.presenters.ho_balance_presenter.IHolidayOpsController"
}

**Additional Topics:** Entities and Components, Equipment and Consumables, Maps and Environment

### holiday_ops.gui.impl.lobby.presenters.ho_balance_presenter.IHolidayOpsController.getFirstNonReceivedMarketPlaceCollectionData

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "holiday_ops.gui.impl.lobby.presenters.ho_balance_presenter.IHolidayOpsController"
}

**Additional Topics:** Entities and Components, Equipment and Consumables

### holiday_ops.gui.impl.lobby.presenters.ho_balance_presenter.IHolidayOpsController.getFriendsResourcesFinishVisited

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, spaId)

**Attributes and Metadata (JSON):**

{
  "owner_class": "holiday_ops.gui.impl.lobby.presenters.ho_balance_presenter.IHolidayOpsController"
}

**Additional Topics:** Resources and Configuration, Entities and Components, Equipment and Consumables, Social Features and Communication

### holiday_ops.gui.impl.lobby.presenters.ho_balance_presenter.IHolidayOpsController.getHangToyEffectEnabled

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "holiday_ops.gui.impl.lobby.presenters.ho_balance_presenter.IHolidayOpsController"
}

**Additional Topics:** Visual Effects, Entities and Components, Equipment and Consumables

### holiday_ops.gui.impl.lobby.presenters.ho_balance_presenter.IHolidayOpsController.getHangarEdgeColor

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "holiday_ops.gui.impl.lobby.presenters.ho_balance_presenter.IHolidayOpsController"
}

**Additional Topics:** Entities and Components, Equipment and Consumables, Hangar and Garage

### holiday_ops.gui.impl.lobby.presenters.ho_balance_presenter.IHolidayOpsController.getHangarNameMask

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "holiday_ops.gui.impl.lobby.presenters.ho_balance_presenter.IHolidayOpsController"
}

**Additional Topics:** Entities and Components, Equipment and Consumables, Hangar and Garage

### holiday_ops.gui.impl.lobby.presenters.ho_balance_presenter.IHolidayOpsController.getInstalledToyInSlot

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, slotID)

**Attributes and Metadata (JSON):**

{
  "owner_class": "holiday_ops.gui.impl.lobby.presenters.ho_balance_presenter.IHolidayOpsController"
}

**Additional Topics:** Entities and Components, Equipment and Consumables

### holiday_ops.gui.impl.lobby.presenters.ho_balance_presenter.IHolidayOpsController.getIsPiggyOpenAnimationTriggered

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "holiday_ops.gui.impl.lobby.presenters.ho_balance_presenter.IHolidayOpsController"
}

**Additional Topics:** Animation, Entities and Components, Equipment and Consumables

### holiday_ops.gui.impl.lobby.presenters.ho_balance_presenter.IHolidayOpsController.getIsResourcesFinishVisited

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "holiday_ops.gui.impl.lobby.presenters.ho_balance_presenter.IHolidayOpsController"
}

**Additional Topics:** Resources and Configuration, Entities and Components, Equipment and Consumables

### holiday_ops.gui.impl.lobby.presenters.ho_balance_presenter.IHolidayOpsController.getLastViewedTab

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, menuName)

**Attributes and Metadata (JSON):**

{
  "owner_class": "holiday_ops.gui.impl.lobby.presenters.ho_balance_presenter.IHolidayOpsController"
}

**Additional Topics:** Entities and Components, Equipment and Consumables

### holiday_ops.gui.impl.lobby.presenters.ho_balance_presenter.IHolidayOpsController.getLevel

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, level)

**Attributes and Metadata (JSON):**

{
  "owner_class": "holiday_ops.gui.impl.lobby.presenters.ho_balance_presenter.IHolidayOpsController"
}

**Additional Topics:** Entities and Components, Equipment and Consumables

### holiday_ops.gui.impl.lobby.presenters.ho_balance_presenter.IHolidayOpsController.getNumberOfSlotsByType

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, slotType)

**Attributes and Metadata (JSON):**

{
  "owner_class": "holiday_ops.gui.impl.lobby.presenters.ho_balance_presenter.IHolidayOpsController"
}

**Additional Topics:** Entities and Components, Equipment and Consumables

### holiday_ops.gui.impl.lobby.presenters.ho_balance_presenter.IHolidayOpsController.getPiggyTokensCount

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "holiday_ops.gui.impl.lobby.presenters.ho_balance_presenter.IHolidayOpsController"
}

**Additional Topics:** Entities and Components, Equipment and Consumables

### holiday_ops.gui.impl.lobby.presenters.ho_balance_presenter.IHolidayOpsController.getResourceTypeFrom

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "holiday_ops.gui.impl.lobby.presenters.ho_balance_presenter.IHolidayOpsController"
}

**Additional Topics:** Entities and Components, Equipment and Consumables, Resources and Configuration

### holiday_ops.gui.impl.lobby.presenters.ho_balance_presenter.IHolidayOpsController.getResourceTypeTo

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "holiday_ops.gui.impl.lobby.presenters.ho_balance_presenter.IHolidayOpsController"
}

**Additional Topics:** Entities and Components, Equipment and Consumables, Resources and Configuration

### holiday_ops.gui.impl.lobby.presenters.ho_balance_presenter.IHolidayOpsController.getSlotDescrs

- Type: method
- Evidence Levels: CONFIRMED
- Signature: ()

**Attributes and Metadata (JSON):**

{
  "owner_class": "holiday_ops.gui.impl.lobby.presenters.ho_balance_presenter.IHolidayOpsController"
}

**Additional Topics:** Entities and Components, Equipment and Consumables

### holiday_ops.gui.impl.lobby.presenters.ho_balance_presenter.IHolidayOpsController.getTokenCount

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, token)

**Attributes and Metadata (JSON):**

{
  "owner_class": "holiday_ops.gui.impl.lobby.presenters.ho_balance_presenter.IHolidayOpsController"
}

**Additional Topics:** Entities and Components, Equipment and Consumables

### holiday_ops.gui.impl.lobby.presenters.ho_balance_presenter.IHolidayOpsController.getToyDescr

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (toyID)

**Attributes and Metadata (JSON):**

{
  "owner_class": "holiday_ops.gui.impl.lobby.presenters.ho_balance_presenter.IHolidayOpsController"
}

**Additional Topics:** Entities and Components, Equipment and Consumables

### holiday_ops.gui.impl.lobby.presenters.ho_balance_presenter.IHolidayOpsController.getToysBySlot

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, slotID)

**Attributes and Metadata (JSON):**

{
  "owner_class": "holiday_ops.gui.impl.lobby.presenters.ho_balance_presenter.IHolidayOpsController"
}

**Additional Topics:** Entities and Components, Equipment and Consumables

### holiday_ops.gui.impl.lobby.presenters.ho_balance_presenter.IHolidayOpsController.hangToy

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (*args, **kwargs)

**Attributes and Metadata (JSON):**

{
  "owner_class": "holiday_ops.gui.impl.lobby.presenters.ho_balance_presenter.IHolidayOpsController"
}

**Additional Topics:** Entities and Components, Equipment and Consumables

### holiday_ops.gui.impl.lobby.presenters.ho_balance_presenter.IHolidayOpsController.isDogObtainTokenReceived

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "holiday_ops.gui.impl.lobby.presenters.ho_balance_presenter.IHolidayOpsController"
}

**Additional Topics:** Entities and Components, Equipment and Consumables

### holiday_ops.gui.impl.lobby.presenters.ho_balance_presenter.IHolidayOpsController.isEnabled

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "holiday_ops.gui.impl.lobby.presenters.ho_balance_presenter.IHolidayOpsController"
}

**Additional Topics:** Entities and Components, Equipment and Consumables

### holiday_ops.gui.impl.lobby.presenters.ho_balance_presenter.IHolidayOpsController.isFinished

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "holiday_ops.gui.impl.lobby.presenters.ho_balance_presenter.IHolidayOpsController"
}

**Additional Topics:** Entities and Components, Equipment and Consumables

### holiday_ops.gui.impl.lobby.presenters.ho_balance_presenter.IHolidayOpsController.isMaxAtmosphereLevel

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "holiday_ops.gui.impl.lobby.presenters.ho_balance_presenter.IHolidayOpsController"
}

**Additional Topics:** Entities and Components, Equipment and Consumables

### holiday_ops.gui.impl.lobby.presenters.ho_balance_presenter.IHolidayOpsController.isRestoringSlots

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "holiday_ops.gui.impl.lobby.presenters.ho_balance_presenter.IHolidayOpsController"
}

**Additional Topics:** Entities and Components, Equipment and Consumables

### holiday_ops.gui.impl.lobby.presenters.ho_balance_presenter.IHolidayOpsController.isSackOwnerTokenReceived

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "holiday_ops.gui.impl.lobby.presenters.ho_balance_presenter.IHolidayOpsController"
}

**Additional Topics:** Entities and Components, Equipment and Consumables

### holiday_ops.gui.impl.lobby.presenters.ho_balance_presenter.IHolidayOpsController.isSacksMarkerShown

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "holiday_ops.gui.impl.lobby.presenters.ho_balance_presenter.IHolidayOpsController"
}

**Additional Topics:** Entities and Components, Equipment and Consumables, Battle Interface and HUD

### holiday_ops.gui.impl.lobby.presenters.ho_balance_presenter.IHolidayOpsController.isSuspended

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "holiday_ops.gui.impl.lobby.presenters.ho_balance_presenter.IHolidayOpsController"
}

**Additional Topics:** Entities and Components, Equipment and Consumables

### holiday_ops.gui.impl.lobby.presenters.ho_balance_presenter.IHolidayOpsController.isTokenReceived

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, token)

**Attributes and Metadata (JSON):**

{
  "owner_class": "holiday_ops.gui.impl.lobby.presenters.ho_balance_presenter.IHolidayOpsController"
}

**Additional Topics:** Entities and Components, Equipment and Consumables

### holiday_ops.gui.impl.lobby.presenters.ho_balance_presenter.IHolidayOpsController.prepareNotifications

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, tokens)

**Attributes and Metadata (JSON):**

{
  "owner_class": "holiday_ops.gui.impl.lobby.presenters.ho_balance_presenter.IHolidayOpsController"
}

**Additional Topics:** Entities and Components, Equipment and Consumables, Social Features and Communication

### holiday_ops.gui.impl.lobby.presenters.ho_balance_presenter.IHolidayOpsController.requester

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "holiday_ops.gui.impl.lobby.presenters.ho_balance_presenter.IHolidayOpsController"
}

**Additional Topics:** Client-Server Communication, Entities and Components, Equipment and Consumables, Missions and Objectives

### holiday_ops.gui.impl.lobby.presenters.ho_balance_presenter.IHolidayOpsController.resourceCollecting

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "holiday_ops.gui.impl.lobby.presenters.ho_balance_presenter.IHolidayOpsController"
}

**Additional Topics:** Entities and Components, Equipment and Consumables, Resources and Configuration

### holiday_ops.gui.impl.lobby.presenters.ho_balance_presenter.IHolidayOpsController.sacksHelper

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "holiday_ops.gui.impl.lobby.presenters.ho_balance_presenter.IHolidayOpsController"
}

**Additional Topics:** Entities and Components, Equipment and Consumables

### holiday_ops.gui.impl.lobby.presenters.ho_balance_presenter.IHolidayOpsController.sendSeenToys

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, slotID)

**Attributes and Metadata (JSON):**

{
  "owner_class": "holiday_ops.gui.impl.lobby.presenters.ho_balance_presenter.IHolidayOpsController"
}

**Additional Topics:** Entities and Components, Equipment and Consumables

### holiday_ops.gui.impl.lobby.presenters.ho_balance_presenter.IHolidayOpsController.serverSettings

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "holiday_ops.gui.impl.lobby.presenters.ho_balance_presenter.IHolidayOpsController"
}

**Additional Topics:** Client-Server Communication, Entities and Components, Equipment and Consumables, Resources and Configuration

### holiday_ops.gui.impl.lobby.presenters.ho_balance_presenter.IHolidayOpsController.setCustomizationObjectLevelUp

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "holiday_ops.gui.impl.lobby.presenters.ho_balance_presenter.IHolidayOpsController"
}

**Additional Topics:** Vehicle Customization, Entities and Components, Equipment and Consumables, Hangar and Garage

### holiday_ops.gui.impl.lobby.presenters.ho_balance_presenter.IHolidayOpsController.setFriendsResourcesFinishVisited

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, spaId)

**Attributes and Metadata (JSON):**

{
  "owner_class": "holiday_ops.gui.impl.lobby.presenters.ho_balance_presenter.IHolidayOpsController"
}

**Additional Topics:** Resources and Configuration, Entities and Components, Equipment and Consumables, Social Features and Communication

### holiday_ops.gui.impl.lobby.presenters.ho_balance_presenter.IHolidayOpsController.setHangToyEffectEnabled

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, value)

**Attributes and Metadata (JSON):**

{
  "owner_class": "holiday_ops.gui.impl.lobby.presenters.ho_balance_presenter.IHolidayOpsController"
}

**Additional Topics:** Visual Effects, Entities and Components, Equipment and Consumables

### holiday_ops.gui.impl.lobby.presenters.ho_balance_presenter.IHolidayOpsController.setIsPiggyOpenAnimationTriggered

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, isTriggered)

**Attributes and Metadata (JSON):**

{
  "owner_class": "holiday_ops.gui.impl.lobby.presenters.ho_balance_presenter.IHolidayOpsController"
}

**Additional Topics:** Animation, Entities and Components, Equipment and Consumables

### holiday_ops.gui.impl.lobby.presenters.ho_balance_presenter.IHolidayOpsController.setIsResourcesFinishVisited

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, isVisited)

**Attributes and Metadata (JSON):**

{
  "owner_class": "holiday_ops.gui.impl.lobby.presenters.ho_balance_presenter.IHolidayOpsController"
}

**Additional Topics:** Resources and Configuration, Entities and Components, Equipment and Consumables

### holiday_ops.gui.impl.lobby.presenters.ho_balance_presenter.IHolidayOpsController.setIsSacksMarker

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, state)

**Attributes and Metadata (JSON):**

{
  "owner_class": "holiday_ops.gui.impl.lobby.presenters.ho_balance_presenter.IHolidayOpsController"
}

**Additional Topics:** Entities and Components, Equipment and Consumables, Battle Interface and HUD

### holiday_ops.gui.impl.lobby.presenters.ho_balance_presenter.IHolidayOpsController.setLastViewedTab

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, menuName, tabName, isReset)

**Attributes and Metadata (JSON):**

{
  "owner_class": "holiday_ops.gui.impl.lobby.presenters.ho_balance_presenter.IHolidayOpsController"
}

**Additional Topics:** Entities and Components, Equipment and Consumables

### holiday_ops.gui.impl.lobby.presenters.ho_balance_presenter.IHolidayOpsController.setPiggyTokensCount

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, amount)

**Attributes and Metadata (JSON):**

{
  "owner_class": "holiday_ops.gui.impl.lobby.presenters.ho_balance_presenter.IHolidayOpsController"
}

**Additional Topics:** Entities and Components, Equipment and Consumables

### holiday_ops.gui.impl.lobby.presenters.ho_balance_presenter.IHolidayOpsController.setResourceTypeFrom

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, resource)

**Attributes and Metadata (JSON):**

{
  "owner_class": "holiday_ops.gui.impl.lobby.presenters.ho_balance_presenter.IHolidayOpsController"
}

**Additional Topics:** Entities and Components, Equipment and Consumables, Resources and Configuration

### holiday_ops.gui.impl.lobby.presenters.ho_balance_presenter.IHolidayOpsController.setResourceTypeTo

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, resource)

**Attributes and Metadata (JSON):**

{
  "owner_class": "holiday_ops.gui.impl.lobby.presenters.ho_balance_presenter.IHolidayOpsController"
}

**Additional Topics:** Entities and Components, Equipment and Consumables, Resources and Configuration

### holiday_ops.gui.impl.lobby.presenters.ho_balance_presenter.IHolidayOpsController.setSomethingVisited

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "holiday_ops.gui.impl.lobby.presenters.ho_balance_presenter.IHolidayOpsController"
}

**Additional Topics:** Entities and Components, Equipment and Consumables

### holiday_ops.gui.impl.lobby.presenters.ho_balance_presenter.IHolidayOpsController.setWidgetLevelUpAnimationEnd

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "holiday_ops.gui.impl.lobby.presenters.ho_balance_presenter.IHolidayOpsController"
}

**Additional Topics:** Animation, Entities and Components, Equipment and Consumables

### holiday_ops.gui.impl.lobby.presenters.ho_balance_presenter.IHolidayOpsController.showStateMessage

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "holiday_ops.gui.impl.lobby.presenters.ho_balance_presenter.IHolidayOpsController"
}

**Additional Topics:** Entities and Components, Equipment and Consumables

### holiday_ops.gui.impl.lobby.presenters.ho_balance_presenter.IHolidayOpsController.surpriseBannerHelper

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "holiday_ops.gui.impl.lobby.presenters.ho_balance_presenter.IHolidayOpsController"
}

**Additional Topics:** Entities and Components, Equipment and Consumables

### holiday_ops.gui.impl.lobby.presenters.ho_balance_presenter.IHolidayOpsTriggerHintsController

- Type: class
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "attribute_count": 10, 
  "attribute_names": [
    "checkForGuestARequirements", 
    "checkForMarketplaceRequirements", 
    "checkForTournamentRequirements", 
    "getActiveMenuTabs", 
    "hide", 
    "onStateChanged", 
    "setActiveSidebarTabs", 
    "triggerHintsState"
  ], 
  "bases": [
    "skeletons.gui.game_control.IGameController"
  ]
}

**Additional Topics:** Entities and Components, Equipment and Consumables

### holiday_ops.gui.impl.lobby.presenters.ho_balance_presenter.IHolidayOpsTriggerHintsController.checkForGuestARequirements

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "holiday_ops.gui.impl.lobby.presenters.ho_balance_presenter.IHolidayOpsTriggerHintsController"
}

**Additional Topics:** Entities and Components, Equipment and Consumables

### holiday_ops.gui.impl.lobby.presenters.ho_balance_presenter.IHolidayOpsTriggerHintsController.checkForMarketplaceRequirements

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "holiday_ops.gui.impl.lobby.presenters.ho_balance_presenter.IHolidayOpsTriggerHintsController"
}

**Additional Topics:** Entities and Components, Equipment and Consumables

### holiday_ops.gui.impl.lobby.presenters.ho_balance_presenter.IHolidayOpsTriggerHintsController.checkForTournamentRequirements

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "holiday_ops.gui.impl.lobby.presenters.ho_balance_presenter.IHolidayOpsTriggerHintsController"
}

**Additional Topics:** Clans and Team Play, Entities and Components, Equipment and Consumables

### holiday_ops.gui.impl.lobby.presenters.ho_balance_presenter.IHolidayOpsTriggerHintsController.getActiveMenuTabs

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, tabName)

**Attributes and Metadata (JSON):**

{
  "owner_class": "holiday_ops.gui.impl.lobby.presenters.ho_balance_presenter.IHolidayOpsTriggerHintsController"
}

**Additional Topics:** Entities and Components, Equipment and Consumables

### holiday_ops.gui.impl.lobby.presenters.ho_balance_presenter.IHolidayOpsTriggerHintsController.hide

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "holiday_ops.gui.impl.lobby.presenters.ho_balance_presenter.IHolidayOpsTriggerHintsController"
}

**Additional Topics:** Entities and Components, Equipment and Consumables

### holiday_ops.gui.impl.lobby.presenters.ho_balance_presenter.IHolidayOpsTriggerHintsController.setActiveSidebarTabs

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, model, menuName, tabName)

**Attributes and Metadata (JSON):**

{
  "owner_class": "holiday_ops.gui.impl.lobby.presenters.ho_balance_presenter.IHolidayOpsTriggerHintsController"
}

**Additional Topics:** Entities and Components, Equipment and Consumables

### holiday_ops.gui.impl.lobby.presenters.ho_balance_presenter.IHolidayOpsTriggerHintsController.triggerHintsState

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "holiday_ops.gui.impl.lobby.presenters.ho_balance_presenter.IHolidayOpsTriggerHintsController"
}

**Additional Topics:** Entities and Components, Equipment and Consumables

### holiday_ops.gui.impl.lobby.presenters.ho_balance_presenter.ISettingsCore

- Type: class
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "attribute_count": 29, 
  "attribute_names": [
    "applySetting", 
    "applySettings", 
    "applyStorages", 
    "clear", 
    "clearStorages", 
    "confirmChanges", 
    "fini", 
    "getApplyMethod", 
    "getSetting", 
    "init", 
    "interfaceScale", 
    "isReady", 
    "isSettingChanged", 
    "onOnceOnlyHintsChanged", 
    "onSettingsApplied", 
    "onSettingsChanged", 
    "onSettingsReady", 
    "options", 
    "packSettings", 
    "previewSetting", 
    "revertSettings", 
    "serverSettings", 
    "setOverrideSettings", 
    "storages", 
    "unsetOverrideSettings"
  ], 
  "bases": [
    "__builtin__.object"
  ]
}

**Additional Topics:** Equipment and Consumables, Resources and Configuration, XML and Game Configuration

### holiday_ops.gui.impl.lobby.presenters.ho_balance_presenter.ISettingsCore.applySetting

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, key, value)

**Attributes and Metadata (JSON):**

{
  "owner_class": "holiday_ops.gui.impl.lobby.presenters.ho_balance_presenter.ISettingsCore"
}

**Additional Topics:** Equipment and Consumables, Resources and Configuration, XML and Game Configuration

### holiday_ops.gui.impl.lobby.presenters.ho_balance_presenter.ISettingsCore.applySettings

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, diff)

**Attributes and Metadata (JSON):**

{
  "owner_class": "holiday_ops.gui.impl.lobby.presenters.ho_balance_presenter.ISettingsCore"
}

**Additional Topics:** Equipment and Consumables, Resources and Configuration, XML and Game Configuration

### holiday_ops.gui.impl.lobby.presenters.ho_balance_presenter.ISettingsCore.applyStorages

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "holiday_ops.gui.impl.lobby.presenters.ho_balance_presenter.ISettingsCore"
}

**Additional Topics:** Equipment and Consumables, Resources and Configuration, XML and Game Configuration

### holiday_ops.gui.impl.lobby.presenters.ho_balance_presenter.ISettingsCore.clear

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "holiday_ops.gui.impl.lobby.presenters.ho_balance_presenter.ISettingsCore"
}

**Additional Topics:** Equipment and Consumables, Resources and Configuration, XML and Game Configuration

### holiday_ops.gui.impl.lobby.presenters.ho_balance_presenter.ISettingsCore.clearStorages

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "holiday_ops.gui.impl.lobby.presenters.ho_balance_presenter.ISettingsCore"
}

**Additional Topics:** Equipment and Consumables, Resources and Configuration, XML and Game Configuration

### holiday_ops.gui.impl.lobby.presenters.ho_balance_presenter.ISettingsCore.confirmChanges

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, confirmators)

**Attributes and Metadata (JSON):**

{
  "owner_class": "holiday_ops.gui.impl.lobby.presenters.ho_balance_presenter.ISettingsCore"
}

**Additional Topics:** Equipment and Consumables, Resources and Configuration, XML and Game Configuration

### holiday_ops.gui.impl.lobby.presenters.ho_balance_presenter.ISettingsCore.fini

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "holiday_ops.gui.impl.lobby.presenters.ho_balance_presenter.ISettingsCore"
}

**Additional Topics:** Equipment and Consumables, Resources and Configuration, XML and Game Configuration

### holiday_ops.gui.impl.lobby.presenters.ho_balance_presenter.ISettingsCore.getApplyMethod

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, diff)

**Attributes and Metadata (JSON):**

{
  "owner_class": "holiday_ops.gui.impl.lobby.presenters.ho_balance_presenter.ISettingsCore"
}

**Additional Topics:** Equipment and Consumables, Resources and Configuration, XML and Game Configuration

### holiday_ops.gui.impl.lobby.presenters.ho_balance_presenter.ISettingsCore.getSetting

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, name)

**Attributes and Metadata (JSON):**

{
  "owner_class": "holiday_ops.gui.impl.lobby.presenters.ho_balance_presenter.ISettingsCore"
}

**Additional Topics:** Equipment and Consumables, Resources and Configuration, XML and Game Configuration

### holiday_ops.gui.impl.lobby.presenters.ho_balance_presenter.ISettingsCore.init

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "holiday_ops.gui.impl.lobby.presenters.ho_balance_presenter.ISettingsCore"
}

**Additional Topics:** Equipment and Consumables, Resources and Configuration, XML and Game Configuration

### holiday_ops.gui.impl.lobby.presenters.ho_balance_presenter.ISettingsCore.interfaceScale

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "holiday_ops.gui.impl.lobby.presenters.ho_balance_presenter.ISettingsCore"
}

**Additional Topics:** Equipment and Consumables, Resources and Configuration, XML and Game Configuration

### holiday_ops.gui.impl.lobby.presenters.ho_balance_presenter.ISettingsCore.isReady

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "holiday_ops.gui.impl.lobby.presenters.ho_balance_presenter.ISettingsCore"
}

**Additional Topics:** Equipment and Consumables, Resources and Configuration, XML and Game Configuration

### holiday_ops.gui.impl.lobby.presenters.ho_balance_presenter.ISettingsCore.isSettingChanged

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, name, value)

**Attributes and Metadata (JSON):**

{
  "owner_class": "holiday_ops.gui.impl.lobby.presenters.ho_balance_presenter.ISettingsCore"
}

**Additional Topics:** Equipment and Consumables, Resources and Configuration, XML and Game Configuration

### holiday_ops.gui.impl.lobby.presenters.ho_balance_presenter.ISettingsCore.options

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "holiday_ops.gui.impl.lobby.presenters.ho_balance_presenter.ISettingsCore"
}

**Additional Topics:** Equipment and Consumables, Resources and Configuration, XML and Game Configuration

### holiday_ops.gui.impl.lobby.presenters.ho_balance_presenter.ISettingsCore.packSettings

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, names)

**Attributes and Metadata (JSON):**

{
  "owner_class": "holiday_ops.gui.impl.lobby.presenters.ho_balance_presenter.ISettingsCore"
}

**Additional Topics:** Equipment and Consumables, Resources and Configuration, XML and Game Configuration

### holiday_ops.gui.impl.lobby.presenters.ho_balance_presenter.ISettingsCore.previewSetting

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, name, value)

**Attributes and Metadata (JSON):**

{
  "owner_class": "holiday_ops.gui.impl.lobby.presenters.ho_balance_presenter.ISettingsCore"
}

**Additional Topics:** Equipment and Consumables, Resources and Configuration, XML and Game Configuration

### holiday_ops.gui.impl.lobby.presenters.ho_balance_presenter.ISettingsCore.revertSettings

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "holiday_ops.gui.impl.lobby.presenters.ho_balance_presenter.ISettingsCore"
}

**Additional Topics:** Equipment and Consumables, Resources and Configuration, XML and Game Configuration

### holiday_ops.gui.impl.lobby.presenters.ho_balance_presenter.ISettingsCore.serverSettings

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "holiday_ops.gui.impl.lobby.presenters.ho_balance_presenter.ISettingsCore"
}

**Additional Topics:** Client-Server Communication, Equipment and Consumables, Resources and Configuration, XML and Game Configuration

### holiday_ops.gui.impl.lobby.presenters.ho_balance_presenter.ISettingsCore.setOverrideSettings

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, overrideDict, disableStorages)

**Attributes and Metadata (JSON):**

{
  "owner_class": "holiday_ops.gui.impl.lobby.presenters.ho_balance_presenter.ISettingsCore"
}

**Additional Topics:** Equipment and Consumables, Resources and Configuration, XML and Game Configuration

### holiday_ops.gui.impl.lobby.presenters.ho_balance_presenter.ISettingsCore.storages

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "holiday_ops.gui.impl.lobby.presenters.ho_balance_presenter.ISettingsCore"
}

**Additional Topics:** Equipment and Consumables, Resources and Configuration, XML and Game Configuration

### holiday_ops.gui.impl.lobby.presenters.ho_balance_presenter.ISettingsCore.unsetOverrideSettings

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "holiday_ops.gui.impl.lobby.presenters.ho_balance_presenter.ISettingsCore"
}

**Additional Topics:** Equipment and Consumables, Resources and Configuration, XML and Game Configuration

### holiday_ops.gui.impl.lobby.presenters.ho_balance_presenter.IWalletController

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

**Additional Topics:** Entities and Components, Equipment and Consumables

### holiday_ops.gui.impl.lobby.presenters.ho_balance_presenter.IWalletController.componentsStatuses

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "holiday_ops.gui.impl.lobby.presenters.ho_balance_presenter.IWalletController"
}

**Additional Topics:** Entities and Components, Equipment and Consumables

### holiday_ops.gui.impl.lobby.presenters.ho_balance_presenter.IWalletController.isAvailable

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "holiday_ops.gui.impl.lobby.presenters.ho_balance_presenter.IWalletController"
}

**Additional Topics:** Entities and Components, Equipment and Consumables

### holiday_ops.gui.impl.lobby.presenters.ho_balance_presenter.IWalletController.isNotAvailable

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "holiday_ops.gui.impl.lobby.presenters.ho_balance_presenter.IWalletController"
}

**Additional Topics:** Entities and Components, Equipment and Consumables

### holiday_ops.gui.impl.lobby.presenters.ho_balance_presenter.IWalletController.isSyncing

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "holiday_ops.gui.impl.lobby.presenters.ho_balance_presenter.IWalletController"
}

**Additional Topics:** Client-Server Communication, Entities and Components, Equipment and Consumables

### holiday_ops.gui.impl.lobby.presenters.ho_balance_presenter.IWalletController.status

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "holiday_ops.gui.impl.lobby.presenters.ho_balance_presenter.IWalletController"
}

**Additional Topics:** Entities and Components, Equipment and Consumables

### holiday_ops.gui.impl.lobby.presenters.ho_balance_presenter.LobbyStateMachine

- Type: class
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "attribute_count": 34, 
  "attribute_names": [
    "_LobbyStateMachine__findPreviousVisibleState", 
    "_LobbyStateMachine__findRelevantTransition", 
    "_LobbyStateMachine__getBackNavigationTargetAndParams", 
    "_LobbyStateMachine__sortNavigationQueue", 
    "_LobbyStateMachine__updateVisibleRoute", 
    "_Node__counter", 
    "_getListeners", 
    "_process", 
    "addHistoryRemovableStateSelector", 
    "addNavigationTransitionFromParent", 
    "addState", 
    "addStateConfigurator", 
    "addTransitionConfigurator", 
    "backNavigationDescription", 
    "configure", 
    "findOwningSubtree", 
    "getEmptyStateInSubtreeOf", 
    "getNonEmptyEnteredStates", 
    "getRelatedView", 
    "getStateByCls", 
    "getStateByID", 
    "getStateByViewKey", 
    "getStateFromView", 
    "getUntrackedStateFor", 
    "post", 
    "removeSubtreePrefix", 
    "start", 
    "stop", 
    "visibleRouteInfo", 
    "visibleState"
  ], 
  "bases": [
    "frameworks_common.state_machine.machine.StateMachine", 
    "helpers.events_handler.EventsHandler"
  ]
}

**Additional Topics:** Equipment and Consumables

### holiday_ops.gui.impl.lobby.presenters.ho_balance_presenter.LobbyStateMachine._LobbyStateMachine__findPreviousVisibleState

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, state)

**Attributes and Metadata (JSON):**

{
  "owner_class": "holiday_ops.gui.impl.lobby.presenters.ho_balance_presenter.LobbyStateMachine"
}

**Additional Topics:** Equipment and Consumables

### holiday_ops.gui.impl.lobby.presenters.ho_balance_presenter.LobbyStateMachine._LobbyStateMachine__findRelevantTransition

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, transitions)

**Attributes and Metadata (JSON):**

{
  "owner_class": "holiday_ops.gui.impl.lobby.presenters.ho_balance_presenter.LobbyStateMachine"
}

**Additional Topics:** Equipment and Consumables

### holiday_ops.gui.impl.lobby.presenters.ho_balance_presenter.LobbyStateMachine._LobbyStateMachine__getBackNavigationTargetAndParams

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "holiday_ops.gui.impl.lobby.presenters.ho_balance_presenter.LobbyStateMachine"
}

**Additional Topics:** Equipment and Consumables

### holiday_ops.gui.impl.lobby.presenters.ho_balance_presenter.LobbyStateMachine._LobbyStateMachine__sortNavigationQueue

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "holiday_ops.gui.impl.lobby.presenters.ho_balance_presenter.LobbyStateMachine"
}

**Additional Topics:** Equipment and Consumables, Matchmaker and Matchmaking

### holiday_ops.gui.impl.lobby.presenters.ho_balance_presenter.LobbyStateMachine._LobbyStateMachine__updateVisibleRoute

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "holiday_ops.gui.impl.lobby.presenters.ho_balance_presenter.LobbyStateMachine"
}

**Additional Topics:** Equipment and Consumables

### holiday_ops.gui.impl.lobby.presenters.ho_balance_presenter.LobbyStateMachine._getListeners

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "holiday_ops.gui.impl.lobby.presenters.ho_balance_presenter.LobbyStateMachine"
}

**Additional Topics:** Equipment and Consumables, Events and Handlers

### holiday_ops.gui.impl.lobby.presenters.ho_balance_presenter.LobbyStateMachine._process

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, transitions, event)

**Attributes and Metadata (JSON):**

{
  "owner_class": "holiday_ops.gui.impl.lobby.presenters.ho_balance_presenter.LobbyStateMachine"
}

**Additional Topics:** Equipment and Consumables, Platform and System Integration

### holiday_ops.gui.impl.lobby.presenters.ho_balance_presenter.LobbyStateMachine.addHistoryRemovableStateSelector

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, selector)

**Attributes and Metadata (JSON):**

{
  "owner_class": "holiday_ops.gui.impl.lobby.presenters.ho_balance_presenter.LobbyStateMachine"
}

**Additional Topics:** Equipment and Consumables

### holiday_ops.gui.impl.lobby.presenters.ho_balance_presenter.LobbyStateMachine.addNavigationTransitionFromParent

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "holiday_ops.gui.impl.lobby.presenters.ho_balance_presenter.LobbyStateMachine"
}

**Additional Topics:** Equipment and Consumables

### holiday_ops.gui.impl.lobby.presenters.ho_balance_presenter.LobbyStateMachine.addState

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, state)

**Attributes and Metadata (JSON):**

{
  "owner_class": "holiday_ops.gui.impl.lobby.presenters.ho_balance_presenter.LobbyStateMachine"
}

**Additional Topics:** Equipment and Consumables

### holiday_ops.gui.impl.lobby.presenters.ho_balance_presenter.LobbyStateMachine.addStateConfigurator

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, fn)

**Attributes and Metadata (JSON):**

{
  "owner_class": "holiday_ops.gui.impl.lobby.presenters.ho_balance_presenter.LobbyStateMachine"
}

**Additional Topics:** Equipment and Consumables, Resources and Configuration

### holiday_ops.gui.impl.lobby.presenters.ho_balance_presenter.LobbyStateMachine.addTransitionConfigurator

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, fn)

**Attributes and Metadata (JSON):**

{
  "owner_class": "holiday_ops.gui.impl.lobby.presenters.ho_balance_presenter.LobbyStateMachine"
}

**Additional Topics:** Equipment and Consumables, Resources and Configuration

### holiday_ops.gui.impl.lobby.presenters.ho_balance_presenter.LobbyStateMachine.backNavigationDescription

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "holiday_ops.gui.impl.lobby.presenters.ho_balance_presenter.LobbyStateMachine"
}

**Additional Topics:** Equipment and Consumables

### holiday_ops.gui.impl.lobby.presenters.ho_balance_presenter.LobbyStateMachine.configure

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, *args, **kwargs)

**Attributes and Metadata (JSON):**

{
  "owner_class": "holiday_ops.gui.impl.lobby.presenters.ho_balance_presenter.LobbyStateMachine"
}

**Additional Topics:** Equipment and Consumables, Resources and Configuration

### holiday_ops.gui.impl.lobby.presenters.ho_balance_presenter.LobbyStateMachine.findOwningSubtree

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, state)

**Attributes and Metadata (JSON):**

{
  "owner_class": "holiday_ops.gui.impl.lobby.presenters.ho_balance_presenter.LobbyStateMachine"
}

**Additional Topics:** Equipment and Consumables

### holiday_ops.gui.impl.lobby.presenters.ho_balance_presenter.LobbyStateMachine.getEmptyStateInSubtreeOf

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, state)

**Attributes and Metadata (JSON):**

{
  "owner_class": "holiday_ops.gui.impl.lobby.presenters.ho_balance_presenter.LobbyStateMachine"
}

**Additional Topics:** Equipment and Consumables

### holiday_ops.gui.impl.lobby.presenters.ho_balance_presenter.LobbyStateMachine.getNonEmptyEnteredStates

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "holiday_ops.gui.impl.lobby.presenters.ho_balance_presenter.LobbyStateMachine"
}

**Additional Topics:** Equipment and Consumables

### holiday_ops.gui.impl.lobby.presenters.ho_balance_presenter.LobbyStateMachine.getRelatedView

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, state)

**Attributes and Metadata (JSON):**

{
  "owner_class": "holiday_ops.gui.impl.lobby.presenters.ho_balance_presenter.LobbyStateMachine"
}

**Additional Topics:** Equipment and Consumables

### holiday_ops.gui.impl.lobby.presenters.ho_balance_presenter.LobbyStateMachine.getStateByCls

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, cls)

**Attributes and Metadata (JSON):**

{
  "owner_class": "holiday_ops.gui.impl.lobby.presenters.ho_balance_presenter.LobbyStateMachine"
}

**Additional Topics:** Equipment and Consumables

### holiday_ops.gui.impl.lobby.presenters.ho_balance_presenter.LobbyStateMachine.getStateByID

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, stateID)

**Attributes and Metadata (JSON):**

{
  "owner_class": "holiday_ops.gui.impl.lobby.presenters.ho_balance_presenter.LobbyStateMachine"
}

**Additional Topics:** Equipment and Consumables

### holiday_ops.gui.impl.lobby.presenters.ho_balance_presenter.LobbyStateMachine.getStateByViewKey

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (*args, **kwargs)

**Attributes and Metadata (JSON):**

{
  "owner_class": "holiday_ops.gui.impl.lobby.presenters.ho_balance_presenter.LobbyStateMachine"
}

**Additional Topics:** Equipment and Consumables

### holiday_ops.gui.impl.lobby.presenters.ho_balance_presenter.LobbyStateMachine.getStateFromView

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, view)

**Attributes and Metadata (JSON):**

{
  "owner_class": "holiday_ops.gui.impl.lobby.presenters.ho_balance_presenter.LobbyStateMachine"
}

**Additional Topics:** Equipment and Consumables

### holiday_ops.gui.impl.lobby.presenters.ho_balance_presenter.LobbyStateMachine.getUntrackedStateFor

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, scope, layer)

**Attributes and Metadata (JSON):**

{
  "owner_class": "holiday_ops.gui.impl.lobby.presenters.ho_balance_presenter.LobbyStateMachine"
}

**Additional Topics:** Equipment and Consumables, Vehicle Physics and Movement

### holiday_ops.gui.impl.lobby.presenters.ho_balance_presenter.LobbyStateMachine.post

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, event)

**Attributes and Metadata (JSON):**

{
  "owner_class": "holiday_ops.gui.impl.lobby.presenters.ho_balance_presenter.LobbyStateMachine"
}

**Additional Topics:** Equipment and Consumables

### holiday_ops.gui.impl.lobby.presenters.ho_balance_presenter.LobbyStateMachine.removeSubtreePrefix

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, stateID)

**Attributes and Metadata (JSON):**

{
  "owner_class": "holiday_ops.gui.impl.lobby.presenters.ho_balance_presenter.LobbyStateMachine"
}

**Additional Topics:** Equipment and Consumables

### holiday_ops.gui.impl.lobby.presenters.ho_balance_presenter.LobbyStateMachine.start

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "holiday_ops.gui.impl.lobby.presenters.ho_balance_presenter.LobbyStateMachine"
}

**Additional Topics:** Equipment and Consumables

### holiday_ops.gui.impl.lobby.presenters.ho_balance_presenter.LobbyStateMachine.stop

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "holiday_ops.gui.impl.lobby.presenters.ho_balance_presenter.LobbyStateMachine"
}

**Additional Topics:** Equipment and Consumables

### holiday_ops.gui.impl.lobby.presenters.ho_balance_presenter.LobbyStateMachine.visibleRouteInfo

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "holiday_ops.gui.impl.lobby.presenters.ho_balance_presenter.LobbyStateMachine"
}

**Additional Topics:** Equipment and Consumables

### holiday_ops.gui.impl.lobby.presenters.ho_balance_presenter.LobbyStateMachine.visibleState

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "holiday_ops.gui.impl.lobby.presenters.ho_balance_presenter.LobbyStateMachine"
}

**Additional Topics:** Equipment and Consumables

### holiday_ops.gui.impl.lobby.presenters.ho_balance_presenter.NyResourceCollectorTooltip

- Type: class
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "attribute_count": 12, 
  "attribute_names": [
    "_NyResourceCollectorTooltip__itemsCache", 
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

**Additional Topics:** Equipment and Consumables, Resources and Configuration

### holiday_ops.gui.impl.lobby.presenters.ho_balance_presenter.NyResourceCollectorTooltip._onLoading

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, collectorTooltipType, *args, **kwargs)

**Attributes and Metadata (JSON):**

{
  "owner_class": "holiday_ops.gui.impl.lobby.presenters.ho_balance_presenter.NyResourceCollectorTooltip"
}

**Additional Topics:** Equipment and Consumables, Resources and Configuration

### holiday_ops.gui.impl.lobby.presenters.ho_balance_presenter.NyResourceCollectorTooltip.viewModel

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "holiday_ops.gui.impl.lobby.presenters.ho_balance_presenter.NyResourceCollectorTooltip"
}

**Additional Topics:** Battle Modes and Scenarios, Equipment and Consumables, Resources and Configuration

### holiday_ops.gui.impl.lobby.presenters.ho_balance_presenter.R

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

### holiday_ops.gui.impl.lobby.presenters.ho_balance_presenter.ResourceTooltip

- Type: class
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "attribute_count": 11, 
  "attribute_names": [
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

**Additional Topics:** Equipment and Consumables, Resources and Configuration

### holiday_ops.gui.impl.lobby.presenters.ho_balance_presenter.ResourceTooltip._onLoading

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, resourceType, *args, **kwargs)

**Attributes and Metadata (JSON):**

{
  "owner_class": "holiday_ops.gui.impl.lobby.presenters.ho_balance_presenter.ResourceTooltip"
}

**Additional Topics:** Equipment and Consumables, Resources and Configuration

### holiday_ops.gui.impl.lobby.presenters.ho_balance_presenter.ResourceTooltip.viewModel

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "holiday_ops.gui.impl.lobby.presenters.ho_balance_presenter.ResourceTooltip"
}

**Additional Topics:** Battle Modes and Scenarios, Equipment and Consumables, Resources and Configuration

### holiday_ops.gui.impl.lobby.presenters.ho_balance_presenter.ResourcesEvent

- Type: class
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "attribute_count": 4, 
  "attribute_names": [
    "FRIEND_RESOURCE_COLLECTED", 
    "RESOURCE_COLLECTED"
  ], 
  "bases": [
    "gui.shared.events.HasCtxEvent"
  ]
}

**Additional Topics:** Resources and Configuration, Equipment and Consumables, Events and Handlers

### holiday_ops.gui.impl.lobby.presenters.ho_balance_presenter.SimpleNotifier

- Type: class
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "attribute_count": 3, 
  "attribute_names": [
    "_getNextNotificationDelta"
  ], 
  "bases": [
    "gui.shared.utils.scheduled_notifications._Notifier"
  ]
}

**Additional Topics:** Equipment and Consumables

### holiday_ops.gui.impl.lobby.presenters.ho_balance_presenter.SimpleNotifier._getNextNotificationDelta

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, delta)

**Attributes and Metadata (JSON):**

{
  "owner_class": "holiday_ops.gui.impl.lobby.presenters.ho_balance_presenter.SimpleNotifier"
}

**Additional Topics:** Equipment and Consumables, Social Features and Communication

### holiday_ops.gui.impl.lobby.presenters.ho_balance_presenter.TriggerHintsStates

- Type: class
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "attribute_count": 24, 
  "attribute_names": [
    "DECORATION_ZONES", 
    "GUESTA", 
    "MARKETPLACE", 
    "NONE", 
    "RESOURCES", 
    "TOURNAMENT", 
    "_member_map_", 
    "_member_names_", 
    "_member_type_", 
    "_value2member_map_"
  ], 
  "bases": [
    "enum.IntEnum"
  ]
}

**Additional Topics:** Equipment and Consumables

### holiday_ops.gui.impl.lobby.presenters.ho_balance_presenter.TriggerHintsStates._member_type_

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
  "owner_class": "holiday_ops.gui.impl.lobby.presenters.ho_balance_presenter.TriggerHintsStates"
}

**Additional Topics:** Equipment and Consumables, Localization and Text

### holiday_ops.gui.impl.lobby.presenters.ho_balance_presenter.ViewComponent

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

### holiday_ops.gui.impl.lobby.presenters.ho_balance_presenter.ViewComponent._ViewComponent__constructChildFromFactory

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, resId, *args, **kwargs)

**Attributes and Metadata (JSON):**

{
  "owner_class": "holiday_ops.gui.impl.lobby.presenters.ho_balance_presenter.ViewComponent"
}

### holiday_ops.gui.impl.lobby.presenters.ho_balance_presenter.ViewComponent._ViewComponent__onChildEnabledChanged

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, uid)

**Attributes and Metadata (JSON):**

{
  "owner_class": "holiday_ops.gui.impl.lobby.presenters.ho_balance_presenter.ViewComponent"
}

### holiday_ops.gui.impl.lobby.presenters.ho_balance_presenter.ViewComponent._constructChild

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "holiday_ops.gui.impl.lobby.presenters.ho_balance_presenter.ViewComponent"
}

### holiday_ops.gui.impl.lobby.presenters.ho_balance_presenter.ViewComponent._finalize

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "holiday_ops.gui.impl.lobby.presenters.ho_balance_presenter.ViewComponent"
}

### holiday_ops.gui.impl.lobby.presenters.ho_balance_presenter.ViewComponent._getChild

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, posId)

**Attributes and Metadata (JSON):**

{
  "owner_class": "holiday_ops.gui.impl.lobby.presenters.ho_balance_presenter.ViewComponent"
}

### holiday_ops.gui.impl.lobby.presenters.ho_balance_presenter.ViewComponent._getChildComponents

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "holiday_ops.gui.impl.lobby.presenters.ho_balance_presenter.ViewComponent"
}

### holiday_ops.gui.impl.lobby.presenters.ho_balance_presenter.ViewComponent._getRoot

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "holiday_ops.gui.impl.lobby.presenters.ho_balance_presenter.ViewComponent"
}

### holiday_ops.gui.impl.lobby.presenters.ho_balance_presenter.ViewComponent._initChildren

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "holiday_ops.gui.impl.lobby.presenters.ho_balance_presenter.ViewComponent"
}

### holiday_ops.gui.impl.lobby.presenters.ho_balance_presenter.ViewComponent._onLoading

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, *args, **kwargs)

**Attributes and Metadata (JSON):**

{
  "owner_class": "holiday_ops.gui.impl.lobby.presenters.ho_balance_presenter.ViewComponent"
}

### holiday_ops.gui.impl.lobby.presenters.ho_balance_presenter.ViewComponent._prepareChild

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, uid, child)

**Attributes and Metadata (JSON):**

{
  "owner_class": "holiday_ops.gui.impl.lobby.presenters.ho_balance_presenter.ViewComponent"
}

### holiday_ops.gui.impl.lobby.presenters.ho_balance_presenter.ViewComponent._prepareChildren

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "holiday_ops.gui.impl.lobby.presenters.ho_balance_presenter.ViewComponent"
}

### holiday_ops.gui.impl.lobby.presenters.ho_balance_presenter.ViewComponent._registerChild

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, posId, child)

**Attributes and Metadata (JSON):**

{
  "owner_class": "holiday_ops.gui.impl.lobby.presenters.ho_balance_presenter.ViewComponent"
}

### holiday_ops.gui.impl.lobby.presenters.ho_balance_presenter.ViewComponent._removeChildren

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "holiday_ops.gui.impl.lobby.presenters.ho_balance_presenter.ViewComponent"
}

### holiday_ops.gui.impl.lobby.presenters.ho_balance_presenter.ViewComponent._setChild

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, posId, child)

**Attributes and Metadata (JSON):**

{
  "owner_class": "holiday_ops.gui.impl.lobby.presenters.ho_balance_presenter.ViewComponent"
}

### holiday_ops.gui.impl.lobby.presenters.ho_balance_presenter.ViewComponent._unregisterChild

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, uid, destroy)

**Attributes and Metadata (JSON):**

{
  "owner_class": "holiday_ops.gui.impl.lobby.presenters.ho_balance_presenter.ViewComponent"
}

### holiday_ops.gui.impl.lobby.presenters.ho_balance_presenter.ViewComponent.dependencies

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "holiday_ops.gui.impl.lobby.presenters.ho_balance_presenter.ViewComponent"
}

### holiday_ops.gui.impl.lobby.presenters.ho_balance_presenter.ViewComponent.dependents

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "holiday_ops.gui.impl.lobby.presenters.ho_balance_presenter.ViewComponent"
}

### holiday_ops.gui.impl.lobby.presenters.ho_balance_presenter.ViewComponent.getChildByPosId

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, posId)

**Attributes and Metadata (JSON):**

{
  "owner_class": "holiday_ops.gui.impl.lobby.presenters.ho_balance_presenter.ViewComponent"
}

### holiday_ops.gui.impl.lobby.presenters.ho_balance_presenter.ViewComponent.isEnabled

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "holiday_ops.gui.impl.lobby.presenters.ho_balance_presenter.ViewComponent"
}

### holiday_ops.gui.impl.lobby.presenters.ho_balance_presenter.ViewComponent.prepare

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "holiday_ops.gui.impl.lobby.presenters.ho_balance_presenter.ViewComponent"
}

### holiday_ops.gui.impl.lobby.presenters.ho_balance_presenter.ViewComponent.setEnabled

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, value)

**Attributes and Metadata (JSON):**

{
  "owner_class": "holiday_ops.gui.impl.lobby.presenters.ho_balance_presenter.ViewComponent"
}

### holiday_ops.gui.impl.lobby.presenters.ho_balance_presenter.ViewWithSidebarStateObserver

- Type: class
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "attribute_count": 9, 
  "attribute_names": [
    "clear", 
    "isObservingState", 
    "onEnterState", 
    "onExitState"
  ], 
  "bases": [
    "frameworks_common.state_machine.observers.BaseStateObserver"
  ]
}

**Additional Topics:** Client-Server Communication, Equipment and Consumables, Events and Handlers

### holiday_ops.gui.impl.lobby.presenters.ho_balance_presenter.ViewWithSidebarStateObserver.clear

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "holiday_ops.gui.impl.lobby.presenters.ho_balance_presenter.ViewWithSidebarStateObserver"
}

**Additional Topics:** Client-Server Communication, Equipment and Consumables, Events and Handlers

### holiday_ops.gui.impl.lobby.presenters.ho_balance_presenter.ViewWithSidebarStateObserver.isObservingState

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, state)

**Attributes and Metadata (JSON):**

{
  "owner_class": "holiday_ops.gui.impl.lobby.presenters.ho_balance_presenter.ViewWithSidebarStateObserver"
}

**Additional Topics:** Client-Server Communication, Equipment and Consumables, Events and Handlers

### holiday_ops.gui.impl.lobby.presenters.ho_balance_presenter.ViewWithSidebarStateObserver.onEnterState

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, state, _)

**Attributes and Metadata (JSON):**

{
  "owner_class": "holiday_ops.gui.impl.lobby.presenters.ho_balance_presenter.ViewWithSidebarStateObserver"
}

**Additional Topics:** Client-Server Communication, Equipment and Consumables, Events and Handlers

### holiday_ops.gui.impl.lobby.presenters.ho_balance_presenter.ViewWithSidebarStateObserver.onExitState

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, state, _)

**Attributes and Metadata (JSON):**

{
  "owner_class": "holiday_ops.gui.impl.lobby.presenters.ho_balance_presenter.ViewWithSidebarStateObserver"
}

**Additional Topics:** Client-Server Communication, Equipment and Consumables, Events and Handlers

### holiday_ops.gui.impl.lobby.presenters.ho_balance_presenter.findFirst

- Type: function
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "callable": true
}

**Additional Topics:** Equipment and Consumables

### holiday_ops.gui.impl.lobby.presenters.ho_balance_presenter.g_playerEvents

- Type: runtime_instance
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "attribute_count": 83, 
  "attribute_names": [
    {
      "name": "onPlayerEntityChangeCanceled", 
      "type": "Event.SafeEvent"
    }, 
    {
      "name": "onAccountGlobalRatingChanged", 
      "type": "Event.SafeEvent"
    }, 
    {
      "name": "onServerStatsReceived", 
      "type": "Event.SafeEvent"
    }, 
    {
      "name": "onVehicleLockChanged", 
      "type": "Event.SafeEvent"
    }, 
    {
      "name": "onEmptyBattleHintsQueue", 
      "type": "Event.SafeEvent"
    }, 
    {
      "name": "onPrebattleJoined", 
      "type": "Event.SafeEvent"
    }, 
    {
      "name": "onPrebattleRosterReceived", 
      "type": "Event.SafeEvent"
    }, 
    {
      "name": "onDisconnected", 
      "type": "Event.SafeEvent"
    }, 
    {
      "name": "onObservedByEnemy", 
      "type": "Event.SafeEvent"
    }, 
    {
      "name": "onAccountComponentsSynced", 
      "type": "Event.SafeEvent"
    }, 
    {
      "name": "onPrebattleLeft", 
      "type": "Event.SafeEvent"
    }, 
    {
      "name": "onAccountBecomePlayer", 
      "type": "Event.SafeEvent"
    }, 
    {
      "name": "onHideBattleHint", 
      "type": "Event.SafeEvent"
    }, 
    {
      "name": "onArenaJoinFailure", 
      "type": "Event.SafeEvent"
    }, 
    {
      "name": "onInventoryResync", 
      "type": "Event.SafeEvent"
    }, 
    {
      "name": "onNotification", 
      "type": "Event.SafeEvent"
    }, 
    {
      "name": "onKickedFromArena", 
      "type": "Event.SafeEvent"
    }, 
    {
      "name": "onCollectPrebattleInvites", 
      "type": "Event.SafeEvent"
    }, 
    {
      "name": "onPrebattleJoinFailure", 
      "type": "Event.SafeEvent"
    }, 
    {
      "name": "onAvatarObserverVehicleChanged", 
      "type": "Event.SafeEvent"
    }, 
    {
      "name": "onPrebattleInvitationAccepted", 
      "type": "Event.SafeEvent"
    }, 
    {
      "name": "onKickedFromUnitsQueue", 
      "type": "Event.SafeEvent"
    }, 
    {
      "name": "onLoadingMilestoneReached", 
      "type": "Event.SafeEvent"
    }, 
    {
      "name": "onAvatarReady", 
      "type": "Event.SafeEvent"
    }, 
    {
      "name": "onAvatarBecomeNonPlayer", 
      "type": "Event.SafeEvent"
    }, 
    {
      "name": "onVehicleBecomeElite", 
      "type": "Event.SafeEvent"
    }, 
    {
      "name": "onAccountShowGUI", 
      "type": "Event.SafeEvent"
    }, 
    {
      "name": "onShowBattleHint", 
      "type": "Event.SafeEvent"
    }, 
    {
      "name": "onPrebattleInvitationsError", 
      "type": "Event.SafeEvent"
    }, 
    {
      "name": "onTracerReceived", 
      "type": "Event.SafeEvent"
    }, 
    {
      "name": "onOffersResync", 
      "type": "Event.SafeEvent"
    }, 
    {
      "name": "onUILoggingStarted", 
      "type": "Event.SafeEvent"
    }, 
    {
      "name": "onEnqueued", 
      "type": "Event.SafeEvent"
    }, 
    {
      "name": "onPrebattleInvitesStatus", 
      "type": "Event.SafeEvent"
    }, 
    {
      "name": "onPlatformBlueprintsConvertSaleLimits", 
      "type": "Event.SafeEvent"
    }, 
    {
      "name": "onEventNotificationsChanged", 
      "type": "Event.SafeEvent"
    }, 
    {
      "name": "onAvatarVehicleLeaveWorld", 
      "type": "Event.SafeEvent"
    }, 
    {
      "name": "onGuiCacheSyncCompleted", 
      "type": "Event.SafeEvent"
    }, 
    {
      "name": "onKickWhileLoginReceived", 
      "type": "Event.SafeEvent"
    }, 
    {
      "name": "onShopResyncStarted", 
      "type": "Event.SafeEvent"
    }, 
    {
      "name": "crosshairPanelInitialized", 
      "type": "Event.SafeEvent"
    }, 
    {
      "name": "onStatsResync", 
      "type": "Event.SafeEvent"
    }, 
    {
      "name": "onSightPointerEnemySpotted", 
      "type": "Event.SafeEvent"
    }, 
    {
      "name": "onTeamChanged", 
      "type": "Event.SafeEvent"
    }, 
    {
      "name": "onKickedFromPrebattle", 
      "type": "Event.SafeEvent"
    }, 
    {
      "name": "onLoginQueueNumberReceived", 
      "type": "Event.SafeEvent"
    }, 
    {
      "name": "onPlayerEntityChanging", 
      "type": "Event.SafeEvent"
    }, 
    {
      "name": "onPrebattlesListReceived", 
      "type": "Event.SafeEvent"
    }, 
    {
      "name": "onEnqueueFailure", 
      "type": "Event.SafeEvent"
    }, 
    {
      "name": "onIGRTypeChanged", 
      "type": "Event.SafeEvent"
    }, 
    {
      "name": "onAccountBecomeNonPlayer", 
      "type": "Event.SafeEvent"
    }, 
    {
      "name": "onArenaPeriodChange", 
      "type": "Event.SafeEvent"
    }, 
    {
      "name": "onRenewableSubscriptionStatusChanged", 
      "type": "Event.SafeEvent"
    }, 
    {
      "name": "onPrebattleInvitesChanged", 
      "type": "Event.SafeEvent"
    }, 
    {
      "name": "onRoundFinished", 
      "type": "Event.SafeEvent"
    }, 
    {
      "name": "onVehicleEntityCreated", 
      "type": "Event.SafeEvent"
    }, 
    {
      "name": "onDossiersResync", 
      "type": "Event.SafeEvent"
    }, 
    {
      "name": "onPrbDispatcherCreated", 
      "type": "Event.SafeEvent"
    }, 
    {
      "name": "isPlayerEntityChanging", 
      "type": "__builtin__.bool"
    }, 
    {
      "name": "onClientUpdated", 
      "type": "Event.SafeEvent"
    }, 
    {
      "name": "onCenterIsLongDisconnected", 
      "type": "Event.SafeEvent"
    }, 
    {
      "name": "onQueueInfoReceived", 
      "type": "Event.SafeEvent"
    }, 
    {
      "name": "onDequeued", 
      "type": "Event.SafeEvent"
    }, 
    {
      "name": "onArenaListReceived", 
      "type": "Event.SafeEvent"
    }, 
    {
      "name": "onEventsDataChanged", 
      "type": "Event.SafeEvent"
    }, 
    {
      "name": "onConfigModelUpdated", 
      "type": "Event.SafeEvent"
    }, 
    {
      "name": "onArenaCreated", 
      "type": "Event.SafeEvent"
    }, 
    {
      "name": "onPMLocksChanged", 
      "type": "Event.SafeEvent"
    }, 
    {
      "name": "onPrebattleAutoInvitesChanged", 
      "type": "Event.SafeEvent"
    }, 
    {
      "name": "onWeeklyQuestsInfoChange", 
      "type": "Event.SafeEvent"
    }, 
    {
      "name": "onClanMembersListChanged", 
      "type": "Event.SafeEvent"
    }, 
    {
      "name": "onDailyQuestsInfoChange", 
      "type": "Event.SafeEvent"
    }, 
    {
      "name": "onBattleResultsReceived", 
      "type": "Event.SafeEvent"
    }, 
    {
      "name": "onServerReplayEntering", 
      "type": "Event.SafeEvent"
    }, 
    {
      "name": "onShopResync", 
      "type": "Event.SafeEvent"
    }, 
    {
      "name": "onShowDevelopmentInfo", 
      "type": "Event.SafeEvent"
    }, 
    {
      "name": "onUpdateSpecBattlesWindow", 
      "type": "Event.SafeEvent"
    }, 
    {
      "name": "onServerReplayExiting", 
      "type": "Event.SafeEvent"
    }, 
    {
      "name": "onAvatarBecomePlayer", 
      "type": "Event.SafeEvent"
    }, 
    {
      "name": "onKickedFromQueue", 
      "type": "Event.SafeEvent"
    }, 
    {
      "name": "onClientSynchronize", 
      "type": "Event.SafeEvent"
    }, 
    {
      "name": "onPeripheryRoutingGroupReceived", 
      "type": "Event.SafeEvent"
    }, 
    {
      "name": "onPrebattleInvitationsChanged", 
      "type": "Event.SafeEvent"
    }
  ], 
  "class": "PlayerEvents._PlayerEvents"
}

**Additional Topics:** Equipment and Consumables, Events and Handlers

### holiday_ops.gui.impl.lobby.presenters.ho_balance_presenter.getCollectingCooldownTime

- Type: function
- Evidence Levels: CONFIRMED
- Signature: (*args, **kwargs)

**Attributes and Metadata (JSON):**

{
  "callable": true
}

**Additional Topics:** Equipment and Consumables

### holiday_ops.gui.impl.lobby.presenters.ho_balance_presenter.getHOGeneralConfig

- Type: function
- Evidence Levels: CONFIRMED
- Signature: (*args, **kwargs)

**Attributes and Metadata (JSON):**

{
  "callable": true
}

**Additional Topics:** Equipment and Consumables, Resources and Configuration

### holiday_ops.gui.impl.lobby.presenters.ho_balance_presenter.getLobbyStateMachine

- Type: function
- Evidence Levels: CONFIRMED
- Signature: ()

**Attributes and Metadata (JSON):**

{
  "callable": true
}

**Additional Topics:** Equipment and Consumables

### holiday_ops.gui.impl.lobby.presenters.ho_balance_presenter.isCollectingAvailable

- Type: function
- Evidence Levels: CONFIRMED
- Signature: (*args, **kwargs)

**Attributes and Metadata (JSON):**

{
  "callable": true
}

**Additional Topics:** Equipment and Consumables

### holiday_ops.gui.impl.lobby.presenters.ho_balance_presenter.isExtraCollectingAvailable

- Type: function
- Evidence Levels: CONFIRMED
- Signature: (*args, **kwargs)

**Attributes and Metadata (JSON):**

{
  "callable": true
}

**Additional Topics:** Equipment and Consumables

### holiday_ops.gui.impl.lobby.presenters.ho_balance_presenter.replaceNoneKwargsModel

- Type: function
- Evidence Levels: CONFIRMED
- Signature: (func)

**Attributes and Metadata (JSON):**

{
  "callable": true
}

**Additional Topics:** Battle Modes and Scenarios, Equipment and Consumables

## Relationships

- holiday_ops.gui.impl.lobby.presenters.ho_balance_presenter.IHolidayOpsController - **INHERITS** -> skeletons.gui.game_control.IFestivityController (Runtime class __bases__)
- holiday_ops.gui.impl.lobby.presenters.ho_balance_presenter.IHolidayOpsController - **DECLARES_METHOD** -> holiday_ops.gui.impl.lobby.presenters.ho_balance_presenter.IHolidayOpsController.setLastViewedTab (Runtime class dictionary)
- holiday_ops.gui.impl.lobby.presenters.ho_balance_presenter.IHolidayOpsController - **DECLARES_METHOD** -> holiday_ops.gui.impl.lobby.presenters.ho_balance_presenter.IHolidayOpsController.setWidgetLevelUpAnimationEnd (Runtime class dictionary)
- holiday_ops.gui.impl.lobby.presenters.ho_balance_presenter.IHolidayOpsController - **DECLARES_PROPERTY** -> holiday_ops.gui.impl.lobby.presenters.ho_balance_presenter.IHolidayOpsController.customizationObjects (Runtime property descriptor)
- holiday_ops.gui.impl.lobby.presenters.ho_balance_presenter.IHolidayOpsController - **DECLARES_METHOD** -> holiday_ops.gui.impl.lobby.presenters.ho_balance_presenter.IHolidayOpsController.isSacksMarkerShown (Runtime class dictionary)
- holiday_ops.gui.impl.lobby.presenters.ho_balance_presenter.IHolidayOpsController - **DECLARES_METHOD** -> holiday_ops.gui.impl.lobby.presenters.ho_balance_presenter.IHolidayOpsController.sendSeenToys (Runtime class dictionary)
- holiday_ops.gui.impl.lobby.presenters.ho_balance_presenter.IHolidayOpsController - **DECLARES_METHOD** -> holiday_ops.gui.impl.lobby.presenters.ho_balance_presenter.IHolidayOpsController.isEnabled (Runtime class dictionary)
- holiday_ops.gui.impl.lobby.presenters.ho_balance_presenter.IHolidayOpsController - **DECLARES_METHOD** -> holiday_ops.gui.impl.lobby.presenters.ho_balance_presenter.IHolidayOpsController.isSuspended (Runtime class dictionary)
- holiday_ops.gui.impl.lobby.presenters.ho_balance_presenter.IHolidayOpsController - **DECLARES_METHOD** -> holiday_ops.gui.impl.lobby.presenters.ho_balance_presenter.IHolidayOpsController.setCustomizationObjectLevelUp (Runtime class dictionary)
- holiday_ops.gui.impl.lobby.presenters.ho_balance_presenter.IHolidayOpsController - **DECLARES_METHOD** -> holiday_ops.gui.impl.lobby.presenters.ho_balance_presenter.IHolidayOpsController.getSlotDescrs (Runtime class dictionary)
- holiday_ops.gui.impl.lobby.presenters.ho_balance_presenter.IHolidayOpsController - **DECLARES_METHOD** -> holiday_ops.gui.impl.lobby.presenters.ho_balance_presenter.IHolidayOpsController.getHangToyEffectEnabled (Runtime class dictionary)
- holiday_ops.gui.impl.lobby.presenters.ho_balance_presenter.IHolidayOpsController - **DECLARES_PROPERTY** -> holiday_ops.gui.impl.lobby.presenters.ho_balance_presenter.IHolidayOpsController.resourceCollecting (Runtime property descriptor)
- holiday_ops.gui.impl.lobby.presenters.ho_balance_presenter.IHolidayOpsController - **DECLARES_METHOD** -> holiday_ops.gui.impl.lobby.presenters.ho_balance_presenter.IHolidayOpsController.setPiggyTokensCount (Runtime class dictionary)
- holiday_ops.gui.impl.lobby.presenters.ho_balance_presenter.IHolidayOpsController - **DECLARES_METHOD** -> holiday_ops.gui.impl.lobby.presenters.ho_balance_presenter.IHolidayOpsController.isRestoringSlots (Runtime class dictionary)
- holiday_ops.gui.impl.lobby.presenters.ho_balance_presenter.IHolidayOpsController - **DECLARES_METHOD** -> holiday_ops.gui.impl.lobby.presenters.ho_balance_presenter.IHolidayOpsController.showStateMessage (Runtime class dictionary)
- holiday_ops.gui.impl.lobby.presenters.ho_balance_presenter.IHolidayOpsController - **DECLARES_METHOD** -> holiday_ops.gui.impl.lobby.presenters.ho_balance_presenter.IHolidayOpsController.getFirstNonReceivedMarketPlaceCollectionData (Runtime class dictionary)
- holiday_ops.gui.impl.lobby.presenters.ho_balance_presenter.IHolidayOpsController - **DECLARES_METHOD** -> holiday_ops.gui.impl.lobby.presenters.ho_balance_presenter.IHolidayOpsController.getHangarEdgeColor (Runtime class dictionary)
- holiday_ops.gui.impl.lobby.presenters.ho_balance_presenter.IHolidayOpsController - **DECLARES_PROPERTY** -> holiday_ops.gui.impl.lobby.presenters.ho_balance_presenter.IHolidayOpsController.sacksHelper (Runtime property descriptor)
- holiday_ops.gui.impl.lobby.presenters.ho_balance_presenter.IHolidayOpsController - **DECLARES_METHOD** -> holiday_ops.gui.impl.lobby.presenters.ho_balance_presenter.IHolidayOpsController.setFriendsResourcesFinishVisited (Runtime class dictionary)
- holiday_ops.gui.impl.lobby.presenters.ho_balance_presenter.IHolidayOpsController - **DECLARES_METHOD** -> holiday_ops.gui.impl.lobby.presenters.ho_balance_presenter.IHolidayOpsController.checkForNewToys (Runtime class dictionary)
- holiday_ops.gui.impl.lobby.presenters.ho_balance_presenter.IHolidayOpsController - **DECLARES_METHOD** -> holiday_ops.gui.impl.lobby.presenters.ho_balance_presenter.IHolidayOpsController.getAllCollectedToysId (Runtime class dictionary)
- holiday_ops.gui.impl.lobby.presenters.ho_balance_presenter.IHolidayOpsController - **DECLARES_METHOD** -> holiday_ops.gui.impl.lobby.presenters.ho_balance_presenter.IHolidayOpsController.getToyDescr (Runtime class dictionary)
- holiday_ops.gui.impl.lobby.presenters.ho_balance_presenter.IHolidayOpsController - **DECLARES_METHOD** -> holiday_ops.gui.impl.lobby.presenters.ho_balance_presenter.IHolidayOpsController.getNumberOfSlotsByType (Runtime class dictionary)
- holiday_ops.gui.impl.lobby.presenters.ho_balance_presenter.IHolidayOpsController - **DECLARES_METHOD** -> holiday_ops.gui.impl.lobby.presenters.ho_balance_presenter.IHolidayOpsController.setIsPiggyOpenAnimationTriggered (Runtime class dictionary)
- holiday_ops.gui.impl.lobby.presenters.ho_balance_presenter.IHolidayOpsController - **DECLARES_METHOD** -> holiday_ops.gui.impl.lobby.presenters.ho_balance_presenter.IHolidayOpsController.setResourceTypeFrom (Runtime class dictionary)
- holiday_ops.gui.impl.lobby.presenters.ho_balance_presenter.IHolidayOpsController - **DECLARES_METHOD** -> holiday_ops.gui.impl.lobby.presenters.ho_balance_presenter.IHolidayOpsController.setIsResourcesFinishVisited (Runtime class dictionary)
- holiday_ops.gui.impl.lobby.presenters.ho_balance_presenter.IHolidayOpsController - **DECLARES_METHOD** -> holiday_ops.gui.impl.lobby.presenters.ho_balance_presenter.IHolidayOpsController.chooseXPBonus (Runtime class dictionary)
- holiday_ops.gui.impl.lobby.presenters.ho_balance_presenter.IHolidayOpsController - **DECLARES_METHOD** -> holiday_ops.gui.impl.lobby.presenters.ho_balance_presenter.IHolidayOpsController.getInstalledToyInSlot (Runtime class dictionary)
- holiday_ops.gui.impl.lobby.presenters.ho_balance_presenter.IHolidayOpsController - **DECLARES_METHOD** -> holiday_ops.gui.impl.lobby.presenters.ho_balance_presenter.IHolidayOpsController.getResourceTypeFrom (Runtime class dictionary)
- holiday_ops.gui.impl.lobby.presenters.ho_balance_presenter.IHolidayOpsController - **DECLARES_METHOD** -> holiday_ops.gui.impl.lobby.presenters.ho_balance_presenter.IHolidayOpsController.setSomethingVisited (Runtime class dictionary)
- holiday_ops.gui.impl.lobby.presenters.ho_balance_presenter.IHolidayOpsController - **DECLARES_METHOD** -> holiday_ops.gui.impl.lobby.presenters.ho_balance_presenter.IHolidayOpsController.isMaxAtmosphereLevel (Runtime class dictionary)
- holiday_ops.gui.impl.lobby.presenters.ho_balance_presenter.IHolidayOpsController - **DECLARES_METHOD** -> holiday_ops.gui.impl.lobby.presenters.ho_balance_presenter.IHolidayOpsController.getTokenCount (Runtime class dictionary)
- holiday_ops.gui.impl.lobby.presenters.ho_balance_presenter.IHolidayOpsController - **DECLARES_METHOD** -> holiday_ops.gui.impl.lobby.presenters.ho_balance_presenter.IHolidayOpsController.setHangToyEffectEnabled (Runtime class dictionary)
- holiday_ops.gui.impl.lobby.presenters.ho_balance_presenter.IHolidayOpsController - **DECLARES_METHOD** -> holiday_ops.gui.impl.lobby.presenters.ho_balance_presenter.IHolidayOpsController.getEnvironmentState (Runtime class dictionary)
- holiday_ops.gui.impl.lobby.presenters.ho_balance_presenter.IHolidayOpsController - **DECLARES_METHOD** -> holiday_ops.gui.impl.lobby.presenters.ho_balance_presenter.IHolidayOpsController.getResourceTypeTo (Runtime class dictionary)
- holiday_ops.gui.impl.lobby.presenters.ho_balance_presenter.IHolidayOpsController - **DECLARES_PROPERTY** -> holiday_ops.gui.impl.lobby.presenters.ho_balance_presenter.IHolidayOpsController.surpriseBannerHelper (Runtime property descriptor)
- holiday_ops.gui.impl.lobby.presenters.ho_balance_presenter.IHolidayOpsController - **DECLARES_PROPERTY** -> holiday_ops.gui.impl.lobby.presenters.ho_balance_presenter.IHolidayOpsController.serverSettings (Runtime property descriptor)
- holiday_ops.gui.impl.lobby.presenters.ho_balance_presenter.IHolidayOpsController - **DECLARES_METHOD** -> holiday_ops.gui.impl.lobby.presenters.ho_balance_presenter.IHolidayOpsController.getHangarNameMask (Runtime class dictionary)
- holiday_ops.gui.impl.lobby.presenters.ho_balance_presenter.IHolidayOpsController - **DECLARES_METHOD** -> holiday_ops.gui.impl.lobby.presenters.ho_balance_presenter.IHolidayOpsController.getLevel (Runtime class dictionary)
- holiday_ops.gui.impl.lobby.presenters.ho_balance_presenter.IHolidayOpsController - **DECLARES_METHOD** -> holiday_ops.gui.impl.lobby.presenters.ho_balance_presenter.IHolidayOpsController.setIsSacksMarker (Runtime class dictionary)
- holiday_ops.gui.impl.lobby.presenters.ho_balance_presenter.IHolidayOpsController - **DECLARES_METHOD** -> holiday_ops.gui.impl.lobby.presenters.ho_balance_presenter.IHolidayOpsController.isFinished (Runtime class dictionary)
- holiday_ops.gui.impl.lobby.presenters.ho_balance_presenter.IHolidayOpsController - **DECLARES_METHOD** -> holiday_ops.gui.impl.lobby.presenters.ho_balance_presenter.IHolidayOpsController.getIsResourcesFinishVisited (Runtime class dictionary)
- holiday_ops.gui.impl.lobby.presenters.ho_balance_presenter.IHolidayOpsController - **DECLARES_PROPERTY** -> holiday_ops.gui.impl.lobby.presenters.ho_balance_presenter.IHolidayOpsController.currencies (Runtime property descriptor)
- holiday_ops.gui.impl.lobby.presenters.ho_balance_presenter.IHolidayOpsController - **DECLARES_METHOD** -> holiday_ops.gui.impl.lobby.presenters.ho_balance_presenter.IHolidayOpsController.getToysBySlot (Runtime class dictionary)
- holiday_ops.gui.impl.lobby.presenters.ho_balance_presenter.IHolidayOpsController - **DECLARES_METHOD** -> holiday_ops.gui.impl.lobby.presenters.ho_balance_presenter.IHolidayOpsController.isSackOwnerTokenReceived (Runtime class dictionary)
- holiday_ops.gui.impl.lobby.presenters.ho_balance_presenter.IHolidayOpsController - **DECLARES_METHOD** -> holiday_ops.gui.impl.lobby.presenters.ho_balance_presenter.IHolidayOpsController.checkForNewToysByType (Runtime class dictionary)
- holiday_ops.gui.impl.lobby.presenters.ho_balance_presenter.IHolidayOpsController - **DECLARES_METHOD** -> holiday_ops.gui.impl.lobby.presenters.ho_balance_presenter.IHolidayOpsController.prepareNotifications (Runtime class dictionary)
- holiday_ops.gui.impl.lobby.presenters.ho_balance_presenter.IHolidayOpsController - **DECLARES_METHOD** -> holiday_ops.gui.impl.lobby.presenters.ho_balance_presenter.IHolidayOpsController.isTokenReceived (Runtime class dictionary)
- holiday_ops.gui.impl.lobby.presenters.ho_balance_presenter.IHolidayOpsController - **DECLARES_METHOD** -> holiday_ops.gui.impl.lobby.presenters.ho_balance_presenter.IHolidayOpsController.isDogObtainTokenReceived (Runtime class dictionary)
- holiday_ops.gui.impl.lobby.presenters.ho_balance_presenter.IHolidayOpsController - **DECLARES_PROPERTY** -> holiday_ops.gui.impl.lobby.presenters.ho_balance_presenter.IHolidayOpsController.requester (Runtime property descriptor)
- holiday_ops.gui.impl.lobby.presenters.ho_balance_presenter.IHolidayOpsController - **DECLARES_METHOD** -> holiday_ops.gui.impl.lobby.presenters.ho_balance_presenter.IHolidayOpsController.convertResources (Runtime class dictionary)
- holiday_ops.gui.impl.lobby.presenters.ho_balance_presenter.IHolidayOpsController - **DECLARES_METHOD** -> holiday_ops.gui.impl.lobby.presenters.ho_balance_presenter.IHolidayOpsController.getLastViewedTab (Runtime class dictionary)
- holiday_ops.gui.impl.lobby.presenters.ho_balance_presenter.IHolidayOpsController - **DECLARES_METHOD** -> holiday_ops.gui.impl.lobby.presenters.ho_balance_presenter.IHolidayOpsController.hangToy (Runtime class dictionary)
- holiday_ops.gui.impl.lobby.presenters.ho_balance_presenter.IHolidayOpsController - **DECLARES_METHOD** -> holiday_ops.gui.impl.lobby.presenters.ho_balance_presenter.IHolidayOpsController.getPiggyTokensCount (Runtime class dictionary)
- holiday_ops.gui.impl.lobby.presenters.ho_balance_presenter.IHolidayOpsController - **DECLARES_METHOD** -> holiday_ops.gui.impl.lobby.presenters.ho_balance_presenter.IHolidayOpsController.getFriendsResourcesFinishVisited (Runtime class dictionary)
- holiday_ops.gui.impl.lobby.presenters.ho_balance_presenter.IHolidayOpsController - **DECLARES_METHOD** -> holiday_ops.gui.impl.lobby.presenters.ho_balance_presenter.IHolidayOpsController.getIsPiggyOpenAnimationTriggered (Runtime class dictionary)
- holiday_ops.gui.impl.lobby.presenters.ho_balance_presenter.IHolidayOpsController - **DECLARES_METHOD** -> holiday_ops.gui.impl.lobby.presenters.ho_balance_presenter.IHolidayOpsController.setResourceTypeTo (Runtime class dictionary)
- holiday_ops.gui.impl.lobby.presenters.ho_balance_presenter.IHolidayOpsController - **DECLARES_METHOD** -> holiday_ops.gui.impl.lobby.presenters.ho_balance_presenter.IHolidayOpsController.checkForNewToysInSlot (Runtime class dictionary)
- holiday_ops.gui.impl.lobby.presenters.ho_balance_presenter.TriggerHintsStates - **INHERITS** -> enum.IntEnum (Runtime class __bases__)
- holiday_ops.gui.impl.lobby.presenters.ho_balance_presenter.TriggerHintsStates - **DECLARES_METHOD** -> holiday_ops.gui.impl.lobby.presenters.ho_balance_presenter.TriggerHintsStates._member_type_ (Runtime class dictionary)
- holiday_ops.gui.impl.lobby.presenters.ho_balance_presenter.GladeState - **INHERITS** -> gui.lobby_state_machine.states.LobbyState (Runtime class __bases__)
- holiday_ops.gui.impl.lobby.presenters.ho_balance_presenter.GladeState - **DECLARES_METHOD** -> holiday_ops.gui.impl.lobby.presenters.ho_balance_presenter.GladeState.getObject (Runtime class dictionary)
- holiday_ops.gui.impl.lobby.presenters.ho_balance_presenter.GladeState - **DECLARES_METHOD** -> holiday_ops.gui.impl.lobby.presenters.ho_balance_presenter.GladeState.registerStates (Runtime class dictionary)
- holiday_ops.gui.impl.lobby.presenters.ho_balance_presenter.GladeState - **DECLARES_METHOD** -> holiday_ops.gui.impl.lobby.presenters.ho_balance_presenter.GladeState.registerTransitions (Runtime class dictionary)
- holiday_ops.gui.impl.lobby.presenters.ho_balance_presenter.GladeState - **DECLARES_METHOD** -> holiday_ops.gui.impl.lobby.presenters.ho_balance_presenter.GladeState._PARENT_CLS (Runtime class dictionary)
- holiday_ops.gui.impl.lobby.presenters.ho_balance_presenter.SimpleNotifier - **INHERITS** -> gui.shared.utils.scheduled_notifications._Notifier (Runtime class __bases__)
- holiday_ops.gui.impl.lobby.presenters.ho_balance_presenter.SimpleNotifier - **DECLARES_METHOD** -> holiday_ops.gui.impl.lobby.presenters.ho_balance_presenter.SimpleNotifier._getNextNotificationDelta (Runtime class dictionary)
- holiday_ops.gui.impl.lobby.presenters.ho_balance_presenter.ResourcesEvent - **INHERITS** -> gui.shared.events.HasCtxEvent (Runtime class __bases__)
- holiday_ops.gui.impl.lobby.presenters.ho_balance_presenter.EVENT_BUS_SCOPE - **INHERITS** -> __builtin__.object (Runtime class __bases__)
- holiday_ops.gui.impl.lobby.presenters.ho_balance_presenter - **IMPORTS** -> helpers.time_utils (Runtime module namespace reference)
- holiday_ops.gui.impl.lobby.presenters.ho_balance_presenter.CollectState - **INHERITS** -> enum.Enum (Runtime class __bases__)
- holiday_ops.gui.impl.lobby.presenters.ho_balance_presenter.CollectState - **DECLARES_METHOD** -> holiday_ops.gui.impl.lobby.presenters.ho_balance_presenter.CollectState._member_type_ (Runtime class dictionary)
- holiday_ops.gui.impl.lobby.presenters.ho_balance_presenter.ResourceTooltip - **INHERITS** -> gui.impl.pub.view_impl.ViewImpl (Runtime class __bases__)
- holiday_ops.gui.impl.lobby.presenters.ho_balance_presenter.ResourceTooltip - **DECLARES_METHOD** -> holiday_ops.gui.impl.lobby.presenters.ho_balance_presenter.ResourceTooltip._onLoading (Runtime class dictionary)
- holiday_ops.gui.impl.lobby.presenters.ho_balance_presenter.ResourceTooltip - **DECLARES_PROPERTY** -> holiday_ops.gui.impl.lobby.presenters.ho_balance_presenter.ResourceTooltip.viewModel (Runtime property descriptor)
- holiday_ops.gui.impl.lobby.presenters.ho_balance_presenter.HOCurrency - **INHERITS** -> __builtin__.object (Runtime class __bases__)
- holiday_ops.gui.impl.lobby.presenters.ho_balance_presenter.ViewComponent - **INHERITS** -> gui.impl.pub.view_impl.ViewImpl (Runtime class __bases__)
- holiday_ops.gui.impl.lobby.presenters.ho_balance_presenter.ViewComponent - **DECLARES_METHOD** -> holiday_ops.gui.impl.lobby.presenters.ho_balance_presenter.ViewComponent.setEnabled (Runtime class dictionary)
- holiday_ops.gui.impl.lobby.presenters.ho_balance_presenter.ViewComponent - **DECLARES_METHOD** -> holiday_ops.gui.impl.lobby.presenters.ho_balance_presenter.ViewComponent._ViewComponent__constructChildFromFactory (Runtime class dictionary)
- holiday_ops.gui.impl.lobby.presenters.ho_balance_presenter.ViewComponent - **DECLARES_METHOD** -> holiday_ops.gui.impl.lobby.presenters.ho_balance_presenter.ViewComponent._finalize (Runtime class dictionary)
- holiday_ops.gui.impl.lobby.presenters.ho_balance_presenter.ViewComponent - **DECLARES_METHOD** -> holiday_ops.gui.impl.lobby.presenters.ho_balance_presenter.ViewComponent._initChildren (Runtime class dictionary)
- holiday_ops.gui.impl.lobby.presenters.ho_balance_presenter.ViewComponent - **DECLARES_METHOD** -> holiday_ops.gui.impl.lobby.presenters.ho_balance_presenter.ViewComponent._prepareChild (Runtime class dictionary)
- holiday_ops.gui.impl.lobby.presenters.ho_balance_presenter.ViewComponent - **DECLARES_PROPERTY** -> holiday_ops.gui.impl.lobby.presenters.ho_balance_presenter.ViewComponent.dependencies (Runtime property descriptor)
- holiday_ops.gui.impl.lobby.presenters.ho_balance_presenter.ViewComponent - **DECLARES_METHOD** -> holiday_ops.gui.impl.lobby.presenters.ho_balance_presenter.ViewComponent.getChildByPosId (Runtime class dictionary)
- holiday_ops.gui.impl.lobby.presenters.ho_balance_presenter.ViewComponent - **DECLARES_METHOD** -> holiday_ops.gui.impl.lobby.presenters.ho_balance_presenter.ViewComponent._setChild (Runtime class dictionary)
- holiday_ops.gui.impl.lobby.presenters.ho_balance_presenter.ViewComponent - **DECLARES_METHOD** -> holiday_ops.gui.impl.lobby.presenters.ho_balance_presenter.ViewComponent._registerChild (Runtime class dictionary)
- holiday_ops.gui.impl.lobby.presenters.ho_balance_presenter.ViewComponent - **DECLARES_METHOD** -> holiday_ops.gui.impl.lobby.presenters.ho_balance_presenter.ViewComponent._constructChild (Runtime class dictionary)
- holiday_ops.gui.impl.lobby.presenters.ho_balance_presenter.ViewComponent - **DECLARES_METHOD** -> holiday_ops.gui.impl.lobby.presenters.ho_balance_presenter.ViewComponent.prepare (Runtime class dictionary)
- holiday_ops.gui.impl.lobby.presenters.ho_balance_presenter.ViewComponent - **DECLARES_METHOD** -> holiday_ops.gui.impl.lobby.presenters.ho_balance_presenter.ViewComponent._onLoading (Runtime class dictionary)
- holiday_ops.gui.impl.lobby.presenters.ho_balance_presenter.ViewComponent - **DECLARES_METHOD** -> holiday_ops.gui.impl.lobby.presenters.ho_balance_presenter.ViewComponent._prepareChildren (Runtime class dictionary)
- holiday_ops.gui.impl.lobby.presenters.ho_balance_presenter.ViewComponent - **DECLARES_METHOD** -> holiday_ops.gui.impl.lobby.presenters.ho_balance_presenter.ViewComponent._removeChildren (Runtime class dictionary)
- holiday_ops.gui.impl.lobby.presenters.ho_balance_presenter.ViewComponent - **DECLARES_METHOD** -> holiday_ops.gui.impl.lobby.presenters.ho_balance_presenter.ViewComponent._getChildComponents (Runtime class dictionary)
- holiday_ops.gui.impl.lobby.presenters.ho_balance_presenter.ViewComponent - **DECLARES_METHOD** -> holiday_ops.gui.impl.lobby.presenters.ho_balance_presenter.ViewComponent._unregisterChild (Runtime class dictionary)
- holiday_ops.gui.impl.lobby.presenters.ho_balance_presenter.ViewComponent - **DECLARES_METHOD** -> holiday_ops.gui.impl.lobby.presenters.ho_balance_presenter.ViewComponent._getRoot (Runtime class dictionary)
- holiday_ops.gui.impl.lobby.presenters.ho_balance_presenter.ViewComponent - **DECLARES_PROPERTY** -> holiday_ops.gui.impl.lobby.presenters.ho_balance_presenter.ViewComponent.dependents (Runtime property descriptor)
- holiday_ops.gui.impl.lobby.presenters.ho_balance_presenter.ViewComponent - **DECLARES_METHOD** -> holiday_ops.gui.impl.lobby.presenters.ho_balance_presenter.ViewComponent._getChild (Runtime class dictionary)
- holiday_ops.gui.impl.lobby.presenters.ho_balance_presenter.ViewComponent - **DECLARES_METHOD** -> holiday_ops.gui.impl.lobby.presenters.ho_balance_presenter.ViewComponent.isEnabled (Runtime class dictionary)
- holiday_ops.gui.impl.lobby.presenters.ho_balance_presenter.ViewComponent - **DECLARES_METHOD** -> holiday_ops.gui.impl.lobby.presenters.ho_balance_presenter.ViewComponent._ViewComponent__onChildEnabledChanged (Runtime class dictionary)
- holiday_ops.gui.impl.lobby.presenters.ho_balance_presenter.ViewWithSidebarStateObserver - **INHERITS** -> frameworks_common.state_machine.observers.BaseStateObserver (Runtime class __bases__)
- holiday_ops.gui.impl.lobby.presenters.ho_balance_presenter.ViewWithSidebarStateObserver - **DECLARES_METHOD** -> holiday_ops.gui.impl.lobby.presenters.ho_balance_presenter.ViewWithSidebarStateObserver.onExitState (Runtime class dictionary)
- holiday_ops.gui.impl.lobby.presenters.ho_balance_presenter.ViewWithSidebarStateObserver - **DECLARES_METHOD** -> holiday_ops.gui.impl.lobby.presenters.ho_balance_presenter.ViewWithSidebarStateObserver.isObservingState (Runtime class dictionary)
- holiday_ops.gui.impl.lobby.presenters.ho_balance_presenter.ViewWithSidebarStateObserver - **DECLARES_METHOD** -> holiday_ops.gui.impl.lobby.presenters.ho_balance_presenter.ViewWithSidebarStateObserver.clear (Runtime class dictionary)
- holiday_ops.gui.impl.lobby.presenters.ho_balance_presenter.ViewWithSidebarStateObserver - **DECLARES_METHOD** -> holiday_ops.gui.impl.lobby.presenters.ho_balance_presenter.ViewWithSidebarStateObserver.onEnterState (Runtime class dictionary)
- holiday_ops.gui.impl.lobby.presenters.ho_balance_presenter.NyResourceCollectorTooltip - **INHERITS** -> gui.impl.pub.view_impl.ViewImpl (Runtime class __bases__)
- holiday_ops.gui.impl.lobby.presenters.ho_balance_presenter.NyResourceCollectorTooltip - **DECLARES_METHOD** -> holiday_ops.gui.impl.lobby.presenters.ho_balance_presenter.NyResourceCollectorTooltip._onLoading (Runtime class dictionary)
- holiday_ops.gui.impl.lobby.presenters.ho_balance_presenter.NyResourceCollectorTooltip - **DECLARES_PROPERTY** -> holiday_ops.gui.impl.lobby.presenters.ho_balance_presenter.NyResourceCollectorTooltip.viewModel (Runtime property descriptor)
- holiday_ops.gui.impl.lobby.presenters.ho_balance_presenter.ISettingsCore - **INHERITS** -> __builtin__.object (Runtime class __bases__)
- holiday_ops.gui.impl.lobby.presenters.ho_balance_presenter.ISettingsCore - **DECLARES_METHOD** -> holiday_ops.gui.impl.lobby.presenters.ho_balance_presenter.ISettingsCore.clearStorages (Runtime class dictionary)
- holiday_ops.gui.impl.lobby.presenters.ho_balance_presenter.ISettingsCore - **DECLARES_PROPERTY** -> holiday_ops.gui.impl.lobby.presenters.ho_balance_presenter.ISettingsCore.isReady (Runtime property descriptor)
- holiday_ops.gui.impl.lobby.presenters.ho_balance_presenter.ISettingsCore - **DECLARES_METHOD** -> holiday_ops.gui.impl.lobby.presenters.ho_balance_presenter.ISettingsCore.setOverrideSettings (Runtime class dictionary)
- holiday_ops.gui.impl.lobby.presenters.ho_balance_presenter.ISettingsCore - **DECLARES_METHOD** -> holiday_ops.gui.impl.lobby.presenters.ho_balance_presenter.ISettingsCore.revertSettings (Runtime class dictionary)
- holiday_ops.gui.impl.lobby.presenters.ho_balance_presenter.ISettingsCore - **DECLARES_METHOD** -> holiday_ops.gui.impl.lobby.presenters.ho_balance_presenter.ISettingsCore.applySetting (Runtime class dictionary)
- holiday_ops.gui.impl.lobby.presenters.ho_balance_presenter.ISettingsCore - **DECLARES_METHOD** -> holiday_ops.gui.impl.lobby.presenters.ho_balance_presenter.ISettingsCore.fini (Runtime class dictionary)
- holiday_ops.gui.impl.lobby.presenters.ho_balance_presenter.ISettingsCore - **DECLARES_METHOD** -> holiday_ops.gui.impl.lobby.presenters.ho_balance_presenter.ISettingsCore.applyStorages (Runtime class dictionary)
- holiday_ops.gui.impl.lobby.presenters.ho_balance_presenter.ISettingsCore - **DECLARES_PROPERTY** -> holiday_ops.gui.impl.lobby.presenters.ho_balance_presenter.ISettingsCore.interfaceScale (Runtime property descriptor)
- holiday_ops.gui.impl.lobby.presenters.ho_balance_presenter.ISettingsCore - **DECLARES_METHOD** -> holiday_ops.gui.impl.lobby.presenters.ho_balance_presenter.ISettingsCore.packSettings (Runtime class dictionary)
- holiday_ops.gui.impl.lobby.presenters.ho_balance_presenter.ISettingsCore - **DECLARES_METHOD** -> holiday_ops.gui.impl.lobby.presenters.ho_balance_presenter.ISettingsCore.isSettingChanged (Runtime class dictionary)
- holiday_ops.gui.impl.lobby.presenters.ho_balance_presenter.ISettingsCore - **DECLARES_METHOD** -> holiday_ops.gui.impl.lobby.presenters.ho_balance_presenter.ISettingsCore.clear (Runtime class dictionary)
- holiday_ops.gui.impl.lobby.presenters.ho_balance_presenter.ISettingsCore - **DECLARES_PROPERTY** -> holiday_ops.gui.impl.lobby.presenters.ho_balance_presenter.ISettingsCore.serverSettings (Runtime property descriptor)
- holiday_ops.gui.impl.lobby.presenters.ho_balance_presenter.ISettingsCore - **DECLARES_METHOD** -> holiday_ops.gui.impl.lobby.presenters.ho_balance_presenter.ISettingsCore.init (Runtime class dictionary)
- holiday_ops.gui.impl.lobby.presenters.ho_balance_presenter.ISettingsCore - **DECLARES_METHOD** -> holiday_ops.gui.impl.lobby.presenters.ho_balance_presenter.ISettingsCore.previewSetting (Runtime class dictionary)
- holiday_ops.gui.impl.lobby.presenters.ho_balance_presenter.ISettingsCore - **DECLARES_METHOD** -> holiday_ops.gui.impl.lobby.presenters.ho_balance_presenter.ISettingsCore.unsetOverrideSettings (Runtime class dictionary)
- holiday_ops.gui.impl.lobby.presenters.ho_balance_presenter.ISettingsCore - **DECLARES_METHOD** -> holiday_ops.gui.impl.lobby.presenters.ho_balance_presenter.ISettingsCore.getSetting (Runtime class dictionary)
- holiday_ops.gui.impl.lobby.presenters.ho_balance_presenter.ISettingsCore - **DECLARES_METHOD** -> holiday_ops.gui.impl.lobby.presenters.ho_balance_presenter.ISettingsCore.getApplyMethod (Runtime class dictionary)
- holiday_ops.gui.impl.lobby.presenters.ho_balance_presenter.ISettingsCore - **DECLARES_PROPERTY** -> holiday_ops.gui.impl.lobby.presenters.ho_balance_presenter.ISettingsCore.storages (Runtime property descriptor)
- holiday_ops.gui.impl.lobby.presenters.ho_balance_presenter.ISettingsCore - **DECLARES_PROPERTY** -> holiday_ops.gui.impl.lobby.presenters.ho_balance_presenter.ISettingsCore.options (Runtime property descriptor)
- holiday_ops.gui.impl.lobby.presenters.ho_balance_presenter.ISettingsCore - **DECLARES_METHOD** -> holiday_ops.gui.impl.lobby.presenters.ho_balance_presenter.ISettingsCore.applySettings (Runtime class dictionary)
- holiday_ops.gui.impl.lobby.presenters.ho_balance_presenter.ISettingsCore - **DECLARES_METHOD** -> holiday_ops.gui.impl.lobby.presenters.ho_balance_presenter.ISettingsCore.confirmChanges (Runtime class dictionary)
- holiday_ops.gui.impl.lobby.presenters.ho_balance_presenter.IHolidayOpsTriggerHintsController - **INHERITS** -> skeletons.gui.game_control.IGameController (Runtime class __bases__)
- holiday_ops.gui.impl.lobby.presenters.ho_balance_presenter.IHolidayOpsTriggerHintsController - **DECLARES_METHOD** -> holiday_ops.gui.impl.lobby.presenters.ho_balance_presenter.IHolidayOpsTriggerHintsController.checkForMarketplaceRequirements (Runtime class dictionary)
- holiday_ops.gui.impl.lobby.presenters.ho_balance_presenter.IHolidayOpsTriggerHintsController - **DECLARES_METHOD** -> holiday_ops.gui.impl.lobby.presenters.ho_balance_presenter.IHolidayOpsTriggerHintsController.checkForTournamentRequirements (Runtime class dictionary)
- holiday_ops.gui.impl.lobby.presenters.ho_balance_presenter.IHolidayOpsTriggerHintsController - **DECLARES_METHOD** -> holiday_ops.gui.impl.lobby.presenters.ho_balance_presenter.IHolidayOpsTriggerHintsController.hide (Runtime class dictionary)
- holiday_ops.gui.impl.lobby.presenters.ho_balance_presenter.IHolidayOpsTriggerHintsController - **DECLARES_METHOD** -> holiday_ops.gui.impl.lobby.presenters.ho_balance_presenter.IHolidayOpsTriggerHintsController.checkForGuestARequirements (Runtime class dictionary)
- holiday_ops.gui.impl.lobby.presenters.ho_balance_presenter.IHolidayOpsTriggerHintsController - **DECLARES_METHOD** -> holiday_ops.gui.impl.lobby.presenters.ho_balance_presenter.IHolidayOpsTriggerHintsController.setActiveSidebarTabs (Runtime class dictionary)
- holiday_ops.gui.impl.lobby.presenters.ho_balance_presenter.IHolidayOpsTriggerHintsController - **DECLARES_PROPERTY** -> holiday_ops.gui.impl.lobby.presenters.ho_balance_presenter.IHolidayOpsTriggerHintsController.triggerHintsState (Runtime property descriptor)
- holiday_ops.gui.impl.lobby.presenters.ho_balance_presenter.IHolidayOpsTriggerHintsController - **DECLARES_METHOD** -> holiday_ops.gui.impl.lobby.presenters.ho_balance_presenter.IHolidayOpsTriggerHintsController.getActiveMenuTabs (Runtime class dictionary)
- holiday_ops.gui.impl.lobby.presenters.ho_balance_presenter.HoResourcesBalanceModel - **INHERITS** -> frameworks.wulf.view.view_model.ViewModel (Runtime class __bases__)
- holiday_ops.gui.impl.lobby.presenters.ho_balance_presenter.HoResourcesBalanceModel - **DECLARES_METHOD** -> holiday_ops.gui.impl.lobby.presenters.ho_balance_presenter.HoResourcesBalanceModel.getResourcesType (Runtime class dictionary)
- holiday_ops.gui.impl.lobby.presenters.ho_balance_presenter.HoResourcesBalanceModel - **DECLARES_METHOD** -> holiday_ops.gui.impl.lobby.presenters.ho_balance_presenter.HoResourcesBalanceModel.getIsFriendHangar (Runtime class dictionary)
- holiday_ops.gui.impl.lobby.presenters.ho_balance_presenter.HoResourcesBalanceModel - **DECLARES_METHOD** -> holiday_ops.gui.impl.lobby.presenters.ho_balance_presenter.HoResourcesBalanceModel.getCollectState (Runtime class dictionary)
- holiday_ops.gui.impl.lobby.presenters.ho_balance_presenter.HoResourcesBalanceModel - **DECLARES_METHOD** -> holiday_ops.gui.impl.lobby.presenters.ho_balance_presenter.HoResourcesBalanceModel.setCollectState (Runtime class dictionary)
- holiday_ops.gui.impl.lobby.presenters.ho_balance_presenter.HoResourcesBalanceModel - **DECLARES_METHOD** -> holiday_ops.gui.impl.lobby.presenters.ho_balance_presenter.HoResourcesBalanceModel.setCollectCooldown (Runtime class dictionary)
- holiday_ops.gui.impl.lobby.presenters.ho_balance_presenter.HoResourcesBalanceModel - **DECLARES_METHOD** -> holiday_ops.gui.impl.lobby.presenters.ho_balance_presenter.HoResourcesBalanceModel.setResources (Runtime class dictionary)
- holiday_ops.gui.impl.lobby.presenters.ho_balance_presenter.HoResourcesBalanceModel - **DECLARES_METHOD** -> holiday_ops.gui.impl.lobby.presenters.ho_balance_presenter.HoResourcesBalanceModel.getCollectCooldown (Runtime class dictionary)
- holiday_ops.gui.impl.lobby.presenters.ho_balance_presenter.HoResourcesBalanceModel - **DECLARES_METHOD** -> holiday_ops.gui.impl.lobby.presenters.ho_balance_presenter.HoResourcesBalanceModel.setIsWalletAvailable (Runtime class dictionary)
- holiday_ops.gui.impl.lobby.presenters.ho_balance_presenter.HoResourcesBalanceModel - **DECLARES_METHOD** -> holiday_ops.gui.impl.lobby.presenters.ho_balance_presenter.HoResourcesBalanceModel.getIsResourcesTabOpen (Runtime class dictionary)
- holiday_ops.gui.impl.lobby.presenters.ho_balance_presenter.HoResourcesBalanceModel - **DECLARES_METHOD** -> holiday_ops.gui.impl.lobby.presenters.ho_balance_presenter.HoResourcesBalanceModel.setIsFriendHangar (Runtime class dictionary)
- holiday_ops.gui.impl.lobby.presenters.ho_balance_presenter.HoResourcesBalanceModel - **DECLARES_METHOD** -> holiday_ops.gui.impl.lobby.presenters.ho_balance_presenter.HoResourcesBalanceModel._initialize (Runtime class dictionary)
- holiday_ops.gui.impl.lobby.presenters.ho_balance_presenter.HoResourcesBalanceModel - **DECLARES_METHOD** -> holiday_ops.gui.impl.lobby.presenters.ho_balance_presenter.HoResourcesBalanceModel.getIsWalletAvailable (Runtime class dictionary)
- holiday_ops.gui.impl.lobby.presenters.ho_balance_presenter.HoResourcesBalanceModel - **DECLARES_METHOD** -> holiday_ops.gui.impl.lobby.presenters.ho_balance_presenter.HoResourcesBalanceModel.getIsHintVisible (Runtime class dictionary)
- holiday_ops.gui.impl.lobby.presenters.ho_balance_presenter.HoResourcesBalanceModel - **DECLARES_METHOD** -> holiday_ops.gui.impl.lobby.presenters.ho_balance_presenter.HoResourcesBalanceModel.setIsResourcesTabOpen (Runtime class dictionary)
- holiday_ops.gui.impl.lobby.presenters.ho_balance_presenter.HoResourcesBalanceModel - **DECLARES_METHOD** -> holiday_ops.gui.impl.lobby.presenters.ho_balance_presenter.HoResourcesBalanceModel.setIsHintVisible (Runtime class dictionary)
- holiday_ops.gui.impl.lobby.presenters.ho_balance_presenter.HoResourcesBalanceModel - **DECLARES_METHOD** -> holiday_ops.gui.impl.lobby.presenters.ho_balance_presenter.HoResourcesBalanceModel.getResources (Runtime class dictionary)
- holiday_ops.gui.impl.lobby.presenters.ho_balance_presenter - **IMPORTS** -> helpers.dependency (Runtime module namespace reference)
- holiday_ops.gui.impl.lobby.presenters.ho_balance_presenter.HOResourcesConvertPopover - **INHERITS** -> gui.impl.pub.view_impl.PopOverViewImpl (Runtime class __bases__)
- holiday_ops.gui.impl.lobby.presenters.ho_balance_presenter.HOResourcesConvertPopover - **DECLARES_METHOD** -> holiday_ops.gui.impl.lobby.presenters.ho_balance_presenter.HOResourcesConvertPopover._finalize (Runtime class dictionary)
- holiday_ops.gui.impl.lobby.presenters.ho_balance_presenter.HOResourcesConvertPopover - **DECLARES_METHOD** -> holiday_ops.gui.impl.lobby.presenters.ho_balance_presenter.HOResourcesConvertPopover._HOResourcesConvertPopover__checkConvertResult (Runtime class dictionary)
- holiday_ops.gui.impl.lobby.presenters.ho_balance_presenter.HOResourcesConvertPopover - **DECLARES_METHOD** -> holiday_ops.gui.impl.lobby.presenters.ho_balance_presenter.HOResourcesConvertPopover._HOResourcesConvertPopover__updateAvailableResources (Runtime class dictionary)
- holiday_ops.gui.impl.lobby.presenters.ho_balance_presenter.HOResourcesConvertPopover - **DECLARES_METHOD** -> holiday_ops.gui.impl.lobby.presenters.ho_balance_presenter.HOResourcesConvertPopover._HOResourcesConvertPopover__onConvertClick (Runtime class dictionary)
- holiday_ops.gui.impl.lobby.presenters.ho_balance_presenter.HOResourcesConvertPopover - **DECLARES_PROPERTY** -> holiday_ops.gui.impl.lobby.presenters.ho_balance_presenter.HOResourcesConvertPopover.viewModel (Runtime property descriptor)
- holiday_ops.gui.impl.lobby.presenters.ho_balance_presenter.HOResourcesConvertPopover - **DECLARES_METHOD** -> holiday_ops.gui.impl.lobby.presenters.ho_balance_presenter.HOResourcesConvertPopover._onGoToRewardKits (Runtime class dictionary)
- holiday_ops.gui.impl.lobby.presenters.ho_balance_presenter.HOResourcesConvertPopover - **DECLARES_METHOD** -> holiday_ops.gui.impl.lobby.presenters.ho_balance_presenter.HOResourcesConvertPopover._getEvents (Runtime class dictionary)
- holiday_ops.gui.impl.lobby.presenters.ho_balance_presenter.HOResourcesConvertPopover - **DECLARES_METHOD** -> holiday_ops.gui.impl.lobby.presenters.ho_balance_presenter.HOResourcesConvertPopover._onGoToQuests (Runtime class dictionary)
- holiday_ops.gui.impl.lobby.presenters.ho_balance_presenter.HOResourcesConvertPopover - **DECLARES_METHOD** -> holiday_ops.gui.impl.lobby.presenters.ho_balance_presenter.HOResourcesConvertPopover._convert (Runtime class dictionary)
- holiday_ops.gui.impl.lobby.presenters.ho_balance_presenter.HOResourcesConvertPopover - **DECLARES_METHOD** -> holiday_ops.gui.impl.lobby.presenters.ho_balance_presenter.HOResourcesConvertPopover._HOResourcesConvertPopover__updateWallet (Runtime class dictionary)
- holiday_ops.gui.impl.lobby.presenters.ho_balance_presenter.HOResourcesConvertPopover - **DECLARES_METHOD** -> holiday_ops.gui.impl.lobby.presenters.ho_balance_presenter.HOResourcesConvertPopover._onLoading (Runtime class dictionary)
- holiday_ops.gui.impl.lobby.presenters.ho_balance_presenter.HOResourcesConvertPopover - **DECLARES_METHOD** -> holiday_ops.gui.impl.lobby.presenters.ho_balance_presenter.HOResourcesConvertPopover._initialize (Runtime class dictionary)
- holiday_ops.gui.impl.lobby.presenters.ho_balance_presenter.HOResourcesConvertPopover - **DECLARES_METHOD** -> holiday_ops.gui.impl.lobby.presenters.ho_balance_presenter.HOResourcesConvertPopover.createToolTipContent (Runtime class dictionary)
- holiday_ops.gui.impl.lobby.presenters.ho_balance_presenter.HOResourcesConvertPopover - **DECLARES_METHOD** -> holiday_ops.gui.impl.lobby.presenters.ho_balance_presenter.HOResourcesConvertPopover._HOResourcesConvertPopover__onChangeResourcesType (Runtime class dictionary)
- holiday_ops.gui.impl.lobby.presenters.ho_balance_presenter.HOResourcesConvertPopover - **DECLARES_METHOD** -> holiday_ops.gui.impl.lobby.presenters.ho_balance_presenter.HOResourcesConvertPopover._HOResourcesConvertPopover__updateBoxesAvailability (Runtime class dictionary)
- holiday_ops.gui.impl.lobby.presenters.ho_balance_presenter.HolidayOpsObserver - **INHERITS** -> frameworks_common.state_machine.observers.BaseStateObserver (Runtime class __bases__)
- holiday_ops.gui.impl.lobby.presenters.ho_balance_presenter.HolidayOpsObserver - **DECLARES_METHOD** -> holiday_ops.gui.impl.lobby.presenters.ho_balance_presenter.HolidayOpsObserver.onExitState (Runtime class dictionary)
- holiday_ops.gui.impl.lobby.presenters.ho_balance_presenter.HolidayOpsObserver - **DECLARES_METHOD** -> holiday_ops.gui.impl.lobby.presenters.ho_balance_presenter.HolidayOpsObserver.isObservingState (Runtime class dictionary)
- holiday_ops.gui.impl.lobby.presenters.ho_balance_presenter.HolidayOpsObserver - **DECLARES_METHOD** -> holiday_ops.gui.impl.lobby.presenters.ho_balance_presenter.HolidayOpsObserver.clear (Runtime class dictionary)
- holiday_ops.gui.impl.lobby.presenters.ho_balance_presenter.HolidayOpsObserver - **DECLARES_METHOD** -> holiday_ops.gui.impl.lobby.presenters.ho_balance_presenter.HolidayOpsObserver.onEnterState (Runtime class dictionary)
- holiday_ops.gui.impl.lobby.presenters.ho_balance_presenter.HOWidgetTopMenu - **INHERITS** -> __builtin__.object (Runtime class __bases__)
- holiday_ops.gui.impl.lobby.presenters.ho_balance_presenter.HOObjects - **INHERITS** -> shared_utils.CONST_CONTAINER (Runtime class __bases__)
- holiday_ops.gui.impl.lobby.presenters.ho_balance_presenter.HoResourceModel - **INHERITS** -> frameworks.wulf.view.view_model.ViewModel (Runtime class __bases__)
- holiday_ops.gui.impl.lobby.presenters.ho_balance_presenter.HoResourceModel - **DECLARES_METHOD** -> holiday_ops.gui.impl.lobby.presenters.ho_balance_presenter.HoResourceModel.setValue (Runtime class dictionary)
- holiday_ops.gui.impl.lobby.presenters.ho_balance_presenter.HoResourceModel - **DECLARES_METHOD** -> holiday_ops.gui.impl.lobby.presenters.ho_balance_presenter.HoResourceModel._initialize (Runtime class dictionary)
- holiday_ops.gui.impl.lobby.presenters.ho_balance_presenter.HoResourceModel - **DECLARES_METHOD** -> holiday_ops.gui.impl.lobby.presenters.ho_balance_presenter.HoResourceModel.getType (Runtime class dictionary)
- holiday_ops.gui.impl.lobby.presenters.ho_balance_presenter.HoResourceModel - **DECLARES_METHOD** -> holiday_ops.gui.impl.lobby.presenters.ho_balance_presenter.HoResourceModel.getValue (Runtime class dictionary)
- holiday_ops.gui.impl.lobby.presenters.ho_balance_presenter.HoResourceModel - **DECLARES_METHOD** -> holiday_ops.gui.impl.lobby.presenters.ho_balance_presenter.HoResourceModel.setType (Runtime class dictionary)
- holiday_ops.gui.impl.lobby.presenters.ho_balance_presenter.HolidayOpsNavigation - **INHERITS** -> __builtin__.object (Runtime class __bases__)
- holiday_ops.gui.impl.lobby.presenters.ho_balance_presenter.HolidayOpsNavigation - **DECLARES_METHOD** -> holiday_ops.gui.impl.lobby.presenters.ho_balance_presenter.HolidayOpsNavigation.onVSEObjectChanged (Runtime class dictionary)
- holiday_ops.gui.impl.lobby.presenters.ho_balance_presenter.HolidayOpsNavigation - **DECLARES_METHOD** -> holiday_ops.gui.impl.lobby.presenters.ho_balance_presenter.HolidayOpsNavigation.setObject (Runtime class dictionary)
- holiday_ops.gui.impl.lobby.presenters.ho_balance_presenter.HolidayOpsNavigation - **DECLARES_METHOD** -> holiday_ops.gui.impl.lobby.presenters.ho_balance_presenter.HolidayOpsNavigation.clear (Runtime class dictionary)
- holiday_ops.gui.impl.lobby.presenters.ho_balance_presenter.HolidayOpsNavigation - **DECLARES_METHOD** -> holiday_ops.gui.impl.lobby.presenters.ho_balance_presenter.HolidayOpsNavigation.getCurrentObject (Runtime class dictionary)
- holiday_ops.gui.impl.lobby.presenters.ho_balance_presenter.HolidayOpsNavigation - **DECLARES_METHOD** -> holiday_ops.gui.impl.lobby.presenters.ho_balance_presenter.HolidayOpsNavigation.closeMainViewInProcess (Runtime class dictionary)
- holiday_ops.gui.impl.lobby.presenters.ho_balance_presenter.HolidayOpsNavigation - **DECLARES_METHOD** -> holiday_ops.gui.impl.lobby.presenters.ho_balance_presenter.HolidayOpsNavigation.getCurrentMenuName (Runtime class dictionary)
- holiday_ops.gui.impl.lobby.presenters.ho_balance_presenter.HolidayOpsNavigation - **DECLARES_METHOD** -> holiday_ops.gui.impl.lobby.presenters.ho_balance_presenter.HolidayOpsNavigation.getNavigationState (Runtime class dictionary)
- holiday_ops.gui.impl.lobby.presenters.ho_balance_presenter.HolidayOpsNavigation - **DECLARES_METHOD** -> holiday_ops.gui.impl.lobby.presenters.ho_balance_presenter.HolidayOpsNavigation.setCurrentMenuName (Runtime class dictionary)
- holiday_ops.gui.impl.lobby.presenters.ho_balance_presenter.LobbyStateMachine - **INHERITS** -> frameworks_common.state_machine.machine.StateMachine (Runtime class __bases__)
- holiday_ops.gui.impl.lobby.presenters.ho_balance_presenter.LobbyStateMachine - **INHERITS** -> helpers.events_handler.EventsHandler (Runtime class __bases__)
- holiday_ops.gui.impl.lobby.presenters.ho_balance_presenter.LobbyStateMachine - **DECLARES_METHOD** -> holiday_ops.gui.impl.lobby.presenters.ho_balance_presenter.LobbyStateMachine._LobbyStateMachine__getBackNavigationTargetAndParams (Runtime class dictionary)
- holiday_ops.gui.impl.lobby.presenters.ho_balance_presenter.LobbyStateMachine - **DECLARES_METHOD** -> holiday_ops.gui.impl.lobby.presenters.ho_balance_presenter.LobbyStateMachine._getListeners (Runtime class dictionary)
- holiday_ops.gui.impl.lobby.presenters.ho_balance_presenter.LobbyStateMachine - **DECLARES_METHOD** -> holiday_ops.gui.impl.lobby.presenters.ho_balance_presenter.LobbyStateMachine.addNavigationTransitionFromParent (Runtime class dictionary)
- holiday_ops.gui.impl.lobby.presenters.ho_balance_presenter.LobbyStateMachine - **DECLARES_METHOD** -> holiday_ops.gui.impl.lobby.presenters.ho_balance_presenter.LobbyStateMachine.configure (Runtime class dictionary)
- holiday_ops.gui.impl.lobby.presenters.ho_balance_presenter.LobbyStateMachine - **DECLARES_METHOD** -> holiday_ops.gui.impl.lobby.presenters.ho_balance_presenter.LobbyStateMachine.getNonEmptyEnteredStates (Runtime class dictionary)
- holiday_ops.gui.impl.lobby.presenters.ho_balance_presenter.LobbyStateMachine - **DECLARES_METHOD** -> holiday_ops.gui.impl.lobby.presenters.ho_balance_presenter.LobbyStateMachine.findOwningSubtree (Runtime class dictionary)
- holiday_ops.gui.impl.lobby.presenters.ho_balance_presenter.LobbyStateMachine - **DECLARES_METHOD** -> holiday_ops.gui.impl.lobby.presenters.ho_balance_presenter.LobbyStateMachine.getStateFromView (Runtime class dictionary)
- holiday_ops.gui.impl.lobby.presenters.ho_balance_presenter.LobbyStateMachine - **DECLARES_METHOD** -> holiday_ops.gui.impl.lobby.presenters.ho_balance_presenter.LobbyStateMachine._LobbyStateMachine__sortNavigationQueue (Runtime class dictionary)
- holiday_ops.gui.impl.lobby.presenters.ho_balance_presenter.LobbyStateMachine - **DECLARES_METHOD** -> holiday_ops.gui.impl.lobby.presenters.ho_balance_presenter.LobbyStateMachine.stop (Runtime class dictionary)
- holiday_ops.gui.impl.lobby.presenters.ho_balance_presenter.LobbyStateMachine - **DECLARES_METHOD** -> holiday_ops.gui.impl.lobby.presenters.ho_balance_presenter.LobbyStateMachine.removeSubtreePrefix (Runtime class dictionary)
- holiday_ops.gui.impl.lobby.presenters.ho_balance_presenter.LobbyStateMachine - **DECLARES_METHOD** -> holiday_ops.gui.impl.lobby.presenters.ho_balance_presenter.LobbyStateMachine._LobbyStateMachine__findPreviousVisibleState (Runtime class dictionary)
- holiday_ops.gui.impl.lobby.presenters.ho_balance_presenter.LobbyStateMachine - **DECLARES_PROPERTY** -> holiday_ops.gui.impl.lobby.presenters.ho_balance_presenter.LobbyStateMachine.visibleState (Runtime property descriptor)
- holiday_ops.gui.impl.lobby.presenters.ho_balance_presenter.LobbyStateMachine - **DECLARES_METHOD** -> holiday_ops.gui.impl.lobby.presenters.ho_balance_presenter.LobbyStateMachine._process (Runtime class dictionary)
- holiday_ops.gui.impl.lobby.presenters.ho_balance_presenter.LobbyStateMachine - **DECLARES_METHOD** -> holiday_ops.gui.impl.lobby.presenters.ho_balance_presenter.LobbyStateMachine.getStateByViewKey (Runtime class dictionary)
- holiday_ops.gui.impl.lobby.presenters.ho_balance_presenter.LobbyStateMachine - **DECLARES_METHOD** -> holiday_ops.gui.impl.lobby.presenters.ho_balance_presenter.LobbyStateMachine.getRelatedView (Runtime class dictionary)
- holiday_ops.gui.impl.lobby.presenters.ho_balance_presenter.LobbyStateMachine - **DECLARES_METHOD** -> holiday_ops.gui.impl.lobby.presenters.ho_balance_presenter.LobbyStateMachine._LobbyStateMachine__updateVisibleRoute (Runtime class dictionary)
- holiday_ops.gui.impl.lobby.presenters.ho_balance_presenter.LobbyStateMachine - **DECLARES_METHOD** -> holiday_ops.gui.impl.lobby.presenters.ho_balance_presenter.LobbyStateMachine.post (Runtime class dictionary)
- holiday_ops.gui.impl.lobby.presenters.ho_balance_presenter.LobbyStateMachine - **DECLARES_PROPERTY** -> holiday_ops.gui.impl.lobby.presenters.ho_balance_presenter.LobbyStateMachine.visibleRouteInfo (Runtime property descriptor)
- holiday_ops.gui.impl.lobby.presenters.ho_balance_presenter.LobbyStateMachine - **DECLARES_METHOD** -> holiday_ops.gui.impl.lobby.presenters.ho_balance_presenter.LobbyStateMachine.addHistoryRemovableStateSelector (Runtime class dictionary)
- holiday_ops.gui.impl.lobby.presenters.ho_balance_presenter.LobbyStateMachine - **DECLARES_METHOD** -> holiday_ops.gui.impl.lobby.presenters.ho_balance_presenter.LobbyStateMachine.getStateByCls (Runtime class dictionary)
- holiday_ops.gui.impl.lobby.presenters.ho_balance_presenter.LobbyStateMachine - **DECLARES_PROPERTY** -> holiday_ops.gui.impl.lobby.presenters.ho_balance_presenter.LobbyStateMachine.backNavigationDescription (Runtime property descriptor)
- holiday_ops.gui.impl.lobby.presenters.ho_balance_presenter.LobbyStateMachine - **DECLARES_METHOD** -> holiday_ops.gui.impl.lobby.presenters.ho_balance_presenter.LobbyStateMachine.getStateByID (Runtime class dictionary)
- holiday_ops.gui.impl.lobby.presenters.ho_balance_presenter.LobbyStateMachine - **DECLARES_METHOD** -> holiday_ops.gui.impl.lobby.presenters.ho_balance_presenter.LobbyStateMachine.addState (Runtime class dictionary)
- holiday_ops.gui.impl.lobby.presenters.ho_balance_presenter.LobbyStateMachine - **DECLARES_METHOD** -> holiday_ops.gui.impl.lobby.presenters.ho_balance_presenter.LobbyStateMachine.start (Runtime class dictionary)
- holiday_ops.gui.impl.lobby.presenters.ho_balance_presenter.LobbyStateMachine - **DECLARES_METHOD** -> holiday_ops.gui.impl.lobby.presenters.ho_balance_presenter.LobbyStateMachine.getEmptyStateInSubtreeOf (Runtime class dictionary)
- holiday_ops.gui.impl.lobby.presenters.ho_balance_presenter.LobbyStateMachine - **DECLARES_METHOD** -> holiday_ops.gui.impl.lobby.presenters.ho_balance_presenter.LobbyStateMachine._LobbyStateMachine__findRelevantTransition (Runtime class dictionary)
- holiday_ops.gui.impl.lobby.presenters.ho_balance_presenter.LobbyStateMachine - **DECLARES_METHOD** -> holiday_ops.gui.impl.lobby.presenters.ho_balance_presenter.LobbyStateMachine.getUntrackedStateFor (Runtime class dictionary)
- holiday_ops.gui.impl.lobby.presenters.ho_balance_presenter.LobbyStateMachine - **DECLARES_METHOD** -> holiday_ops.gui.impl.lobby.presenters.ho_balance_presenter.LobbyStateMachine.addStateConfigurator (Runtime class dictionary)
- holiday_ops.gui.impl.lobby.presenters.ho_balance_presenter.LobbyStateMachine - **DECLARES_METHOD** -> holiday_ops.gui.impl.lobby.presenters.ho_balance_presenter.LobbyStateMachine.addTransitionConfigurator (Runtime class dictionary)
- holiday_ops.gui.impl.lobby.presenters.ho_balance_presenter.GladeResourcesState - **INHERITS** -> holiday_ops.gui.impl.lobby.states.GladeTabState (Runtime class __bases__)
- holiday_ops.gui.impl.lobby.presenters.ho_balance_presenter.GladeResourcesState - **DECLARES_METHOD** -> holiday_ops.gui.impl.lobby.presenters.ho_balance_presenter.GladeResourcesState._PARENT_CLS (Runtime class dictionary)
- holiday_ops.gui.impl.lobby.presenters.ho_balance_presenter.IFriendServiceController - **INHERITS** -> skeletons.gui.game_control.IGameController (Runtime class __bases__)
- holiday_ops.gui.impl.lobby.presenters.ho_balance_presenter.IFriendServiceController - **DECLARES_PROPERTY** -> holiday_ops.gui.impl.lobby.presenters.ho_balance_presenter.IFriendServiceController.isServiceEnabled (Runtime property descriptor)
- holiday_ops.gui.impl.lobby.presenters.ho_balance_presenter.IFriendServiceController - **DECLARES_METHOD** -> holiday_ops.gui.impl.lobby.presenters.ho_balance_presenter.IFriendServiceController.leaveFriendHangar (Runtime class dictionary)
- holiday_ops.gui.impl.lobby.presenters.ho_balance_presenter.IFriendServiceController - **DECLARES_PROPERTY** -> holiday_ops.gui.impl.lobby.presenters.ho_balance_presenter.IFriendServiceController.isInFriendHangar (Runtime property descriptor)
- holiday_ops.gui.impl.lobby.presenters.ho_balance_presenter.IFriendServiceController - **DECLARES_METHOD** -> holiday_ops.gui.impl.lobby.presenters.ho_balance_presenter.IFriendServiceController.getFriendCollectingCooldownTime (Runtime class dictionary)
- holiday_ops.gui.impl.lobby.presenters.ho_balance_presenter.IFriendServiceController - **DECLARES_PROPERTY** -> holiday_ops.gui.impl.lobby.presenters.ho_balance_presenter.IFriendServiceController.friendList (Runtime property descriptor)
- holiday_ops.gui.impl.lobby.presenters.ho_balance_presenter.IFriendServiceController - **DECLARES_METHOD** -> holiday_ops.gui.impl.lobby.presenters.ho_balance_presenter.IFriendServiceController.getBestFriendsResourceData (Runtime class dictionary)
- holiday_ops.gui.impl.lobby.presenters.ho_balance_presenter.IFriendServiceController - **DECLARES_METHOD** -> holiday_ops.gui.impl.lobby.presenters.ho_balance_presenter.IFriendServiceController.preLeaveFriendHangar (Runtime class dictionary)
- holiday_ops.gui.impl.lobby.presenters.ho_balance_presenter.IFriendServiceController - **DECLARES_METHOD** -> holiday_ops.gui.impl.lobby.presenters.ho_balance_presenter.IFriendServiceController.collectFriendResources (Runtime class dictionary)
- holiday_ops.gui.impl.lobby.presenters.ho_balance_presenter.IFriendServiceController - **DECLARES_PROPERTY** -> holiday_ops.gui.impl.lobby.presenters.ho_balance_presenter.IFriendServiceController.bestFriendList (Runtime property descriptor)
- holiday_ops.gui.impl.lobby.presenters.ho_balance_presenter.IFriendServiceController - **DECLARES_METHOD** -> holiday_ops.gui.impl.lobby.presenters.ho_balance_presenter.IFriendServiceController.getFriendState (Runtime class dictionary)
- holiday_ops.gui.impl.lobby.presenters.ho_balance_presenter.IFriendServiceController - **DECLARES_METHOD** -> holiday_ops.gui.impl.lobby.presenters.ho_balance_presenter.IFriendServiceController.enterFriendHangar (Runtime class dictionary)
- holiday_ops.gui.impl.lobby.presenters.ho_balance_presenter.IFriendServiceController - **DECLARES_METHOD** -> holiday_ops.gui.impl.lobby.presenters.ho_balance_presenter.IFriendServiceController.deleteBestFriend (Runtime class dictionary)
- holiday_ops.gui.impl.lobby.presenters.ho_balance_presenter.IFriendServiceController - **DECLARES_METHOD** -> holiday_ops.gui.impl.lobby.presenters.ho_balance_presenter.IFriendServiceController.getFriendName (Runtime class dictionary)
- holiday_ops.gui.impl.lobby.presenters.ho_balance_presenter.IFriendServiceController - **DECLARES_METHOD** -> holiday_ops.gui.impl.lobby.presenters.ho_balance_presenter.IFriendServiceController.getFriendTokens (Runtime class dictionary)
- holiday_ops.gui.impl.lobby.presenters.ho_balance_presenter.IFriendServiceController - **DECLARES_METHOD** -> holiday_ops.gui.impl.lobby.presenters.ho_balance_presenter.IFriendServiceController.addBestFriend (Runtime class dictionary)
- holiday_ops.gui.impl.lobby.presenters.ho_balance_presenter.IFriendServiceController - **DECLARES_METHOD** -> holiday_ops.gui.impl.lobby.presenters.ho_balance_presenter.IFriendServiceController.isFriendOnline (Runtime class dictionary)
- holiday_ops.gui.impl.lobby.presenters.ho_balance_presenter.IFriendServiceController - **DECLARES_METHOD** -> holiday_ops.gui.impl.lobby.presenters.ho_balance_presenter.IFriendServiceController.updateFriendList (Runtime class dictionary)
- holiday_ops.gui.impl.lobby.presenters.ho_balance_presenter.IFriendServiceController - **DECLARES_PROPERTY** -> holiday_ops.gui.impl.lobby.presenters.ho_balance_presenter.IFriendServiceController.friendHangarSpaId (Runtime property descriptor)
- holiday_ops.gui.impl.lobby.presenters.ho_balance_presenter.IFriendServiceController - **DECLARES_PROPERTY** -> holiday_ops.gui.impl.lobby.presenters.ho_balance_presenter.IFriendServiceController.hasBeenUpdatedOnce (Runtime property descriptor)
- holiday_ops.gui.impl.lobby.presenters.ho_balance_presenter.IFriendServiceController - **DECLARES_PROPERTY** -> holiday_ops.gui.impl.lobby.presenters.ho_balance_presenter.IFriendServiceController.maxBestFriendsCount (Runtime property descriptor)
- holiday_ops.gui.impl.lobby.presenters.ho_balance_presenter - **IMPORTS** -> typing (Runtime module namespace reference)
- holiday_ops.gui.impl.lobby.presenters.ho_balance_presenter - **EXPOSES_RUNTIME_INSTANCE** -> PlayerEvents._PlayerEvents (Instance found in module global namespace)
- holiday_ops.gui.impl.lobby.presenters.ho_balance_presenter.IWalletController - **INHERITS** -> skeletons.gui.game_control.IGameController (Runtime class __bases__)
- holiday_ops.gui.impl.lobby.presenters.ho_balance_presenter.IWalletController - **DECLARES_PROPERTY** -> holiday_ops.gui.impl.lobby.presenters.ho_balance_presenter.IWalletController.status (Runtime property descriptor)
- holiday_ops.gui.impl.lobby.presenters.ho_balance_presenter.IWalletController - **DECLARES_PROPERTY** -> holiday_ops.gui.impl.lobby.presenters.ho_balance_presenter.IWalletController.componentsStatuses (Runtime property descriptor)
- holiday_ops.gui.impl.lobby.presenters.ho_balance_presenter.IWalletController - **DECLARES_PROPERTY** -> holiday_ops.gui.impl.lobby.presenters.ho_balance_presenter.IWalletController.isAvailable (Runtime property descriptor)
- holiday_ops.gui.impl.lobby.presenters.ho_balance_presenter.IWalletController - **DECLARES_PROPERTY** -> holiday_ops.gui.impl.lobby.presenters.ho_balance_presenter.IWalletController.isNotAvailable (Runtime property descriptor)
- holiday_ops.gui.impl.lobby.presenters.ho_balance_presenter.IWalletController - **DECLARES_PROPERTY** -> holiday_ops.gui.impl.lobby.presenters.ho_balance_presenter.IWalletController.isSyncing (Runtime property descriptor)
- holiday_ops.gui.impl.lobby.presenters.ho_balance_presenter.HOBalancePresenter - **INHERITS** -> gui.impl.pub.view_component.ViewComponent (Runtime class __bases__)
- holiday_ops.gui.impl.lobby.presenters.ho_balance_presenter.HOBalancePresenter - **DECLARES_METHOD** -> holiday_ops.gui.impl.lobby.presenters.ho_balance_presenter.HOBalancePresenter._getListeners (Runtime class dictionary)
- holiday_ops.gui.impl.lobby.presenters.ho_balance_presenter.HOBalancePresenter - **DECLARES_METHOD** -> holiday_ops.gui.impl.lobby.presenters.ho_balance_presenter.HOBalancePresenter._HOBalancePresenter__getCollectState (Runtime class dictionary)
- holiday_ops.gui.impl.lobby.presenters.ho_balance_presenter.HOBalancePresenter - **DECLARES_METHOD** -> holiday_ops.gui.impl.lobby.presenters.ho_balance_presenter.HOBalancePresenter._HOBalancePresenter__onDataUpdated (Runtime class dictionary)
- holiday_ops.gui.impl.lobby.presenters.ho_balance_presenter.HOBalancePresenter - **DECLARES_METHOD** -> holiday_ops.gui.impl.lobby.presenters.ho_balance_presenter.HOBalancePresenter._HOBalancePresenter__onCollectingUpdateLock (Runtime class dictionary)
- holiday_ops.gui.impl.lobby.presenters.ho_balance_presenter.HOBalancePresenter - **DECLARES_METHOD** -> holiday_ops.gui.impl.lobby.presenters.ho_balance_presenter.HOBalancePresenter._HOBalancePresenter__onSidebarSelected (Runtime class dictionary)
- holiday_ops.gui.impl.lobby.presenters.ho_balance_presenter.HOBalancePresenter - **DECLARES_PROPERTY** -> holiday_ops.gui.impl.lobby.presenters.ho_balance_presenter.HOBalancePresenter.viewModel (Runtime property descriptor)
- holiday_ops.gui.impl.lobby.presenters.ho_balance_presenter.HOBalancePresenter - **DECLARES_METHOD** -> holiday_ops.gui.impl.lobby.presenters.ho_balance_presenter.HOBalancePresenter._HOBalancePresenter__stopNotification (Runtime class dictionary)
- holiday_ops.gui.impl.lobby.presenters.ho_balance_presenter.HOBalancePresenter - **DECLARES_METHOD** -> holiday_ops.gui.impl.lobby.presenters.ho_balance_presenter.HOBalancePresenter._HOBalancePresenter__onCollectingUpdateResource (Runtime class dictionary)
- holiday_ops.gui.impl.lobby.presenters.ho_balance_presenter.HOBalancePresenter - **DECLARES_METHOD** -> holiday_ops.gui.impl.lobby.presenters.ho_balance_presenter.HOBalancePresenter.createToolTipContent (Runtime class dictionary)
- holiday_ops.gui.impl.lobby.presenters.ho_balance_presenter.HOBalancePresenter - **DECLARES_METHOD** -> holiday_ops.gui.impl.lobby.presenters.ho_balance_presenter.HOBalancePresenter._HOBalancePresenter__switchSubView (Runtime class dictionary)
- holiday_ops.gui.impl.lobby.presenters.ho_balance_presenter.HOBalancePresenter - **DECLARES_METHOD** -> holiday_ops.gui.impl.lobby.presenters.ho_balance_presenter.HOBalancePresenter._HOBalancePresenter__onServerSettingsChanged (Runtime class dictionary)
- holiday_ops.gui.impl.lobby.presenters.ho_balance_presenter.HOBalancePresenter - **DECLARES_METHOD** -> holiday_ops.gui.impl.lobby.presenters.ho_balance_presenter.HOBalancePresenter._HOBalancePresenter__onCollectResources (Runtime class dictionary)
- holiday_ops.gui.impl.lobby.presenters.ho_balance_presenter.HOBalancePresenter - **DECLARES_METHOD** -> holiday_ops.gui.impl.lobby.presenters.ho_balance_presenter.HOBalancePresenter._HOBalancePresenter__onResourceCollected (Runtime class dictionary)
- holiday_ops.gui.impl.lobby.presenters.ho_balance_presenter.HOBalancePresenter - **DECLARES_METHOD** -> holiday_ops.gui.impl.lobby.presenters.ho_balance_presenter.HOBalancePresenter.createPopOverContent (Runtime class dictionary)
- holiday_ops.gui.impl.lobby.presenters.ho_balance_presenter.HOBalancePresenter - **DECLARES_PROPERTY** -> holiday_ops.gui.impl.lobby.presenters.ho_balance_presenter.HOBalancePresenter._HOBalancePresenter__isResourcesTabOpened (Runtime property descriptor)
- holiday_ops.gui.impl.lobby.presenters.ho_balance_presenter.HOBalancePresenter - **DECLARES_METHOD** -> holiday_ops.gui.impl.lobby.presenters.ho_balance_presenter.HOBalancePresenter._HOBalancePresenter__updatePanel (Runtime class dictionary)
- holiday_ops.gui.impl.lobby.presenters.ho_balance_presenter.HOBalancePresenter - **DECLARES_METHOD** -> holiday_ops.gui.impl.lobby.presenters.ho_balance_presenter.HOBalancePresenter._finalize (Runtime class dictionary)
- holiday_ops.gui.impl.lobby.presenters.ho_balance_presenter.HOBalancePresenter - **DECLARES_METHOD** -> holiday_ops.gui.impl.lobby.presenters.ho_balance_presenter.HOBalancePresenter._HOBalancePresenter__onBalanceUpdated (Runtime class dictionary)
- holiday_ops.gui.impl.lobby.presenters.ho_balance_presenter.HOBalancePresenter - **DECLARES_METHOD** -> holiday_ops.gui.impl.lobby.presenters.ho_balance_presenter.HOBalancePresenter._HOBalancePresenter__updateCollecting (Runtime class dictionary)
- holiday_ops.gui.impl.lobby.presenters.ho_balance_presenter.HOBalancePresenter - **DECLARES_METHOD** -> holiday_ops.gui.impl.lobby.presenters.ho_balance_presenter.HOBalancePresenter._HOBalancePresenter__onGoToResources (Runtime class dictionary)
- holiday_ops.gui.impl.lobby.presenters.ho_balance_presenter.HOBalancePresenter - **DECLARES_METHOD** -> holiday_ops.gui.impl.lobby.presenters.ho_balance_presenter.HOBalancePresenter._getEvents (Runtime class dictionary)
- holiday_ops.gui.impl.lobby.presenters.ho_balance_presenter.HOBalancePresenter - **DECLARES_METHOD** -> holiday_ops.gui.impl.lobby.presenters.ho_balance_presenter.HOBalancePresenter._HOBalancePresenter__onWalletChanged (Runtime class dictionary)
- holiday_ops.gui.impl.lobby.presenters.ho_balance_presenter.HOBalancePresenter - **DECLARES_METHOD** -> holiday_ops.gui.impl.lobby.presenters.ho_balance_presenter.HOBalancePresenter._HOBalancePresenter__onTriggerHintsStateChanged (Runtime class dictionary)
- holiday_ops.gui.impl.lobby.presenters.ho_balance_presenter.HOBalancePresenter - **DECLARES_METHOD** -> holiday_ops.gui.impl.lobby.presenters.ho_balance_presenter.HOBalancePresenter._onLoading (Runtime class dictionary)
- holiday_ops.gui.impl.lobby.presenters.ho_balance_presenter.HOBalancePresenter - **DECLARES_METHOD** -> holiday_ops.gui.impl.lobby.presenters.ho_balance_presenter.HOBalancePresenter._initialize (Runtime class dictionary)
- holiday_ops.gui.impl.lobby.presenters.ho_balance_presenter.HOBalancePresenter - **DECLARES_METHOD** -> holiday_ops.gui.impl.lobby.presenters.ho_balance_presenter.HOBalancePresenter._HOBalancePresenter__updateResource (Runtime class dictionary)
- holiday_ops.gui.impl.lobby.presenters.ho_balance_presenter.HOBalancePresenter - **DECLARES_METHOD** -> holiday_ops.gui.impl.lobby.presenters.ho_balance_presenter.HOBalancePresenter._HOBalancePresenter__updateResources (Runtime class dictionary)
- holiday_ops.gui.impl.lobby.presenters.ho_balance_presenter.CollectorTooltipType - **INHERITS** -> enum.Enum (Runtime class __bases__)
- holiday_ops.gui.impl.lobby.presenters.ho_balance_presenter.CollectorTooltipType - **DECLARES_METHOD** -> holiday_ops.gui.impl.lobby.presenters.ho_balance_presenter.CollectorTooltipType._member_type_ (Runtime class dictionary)