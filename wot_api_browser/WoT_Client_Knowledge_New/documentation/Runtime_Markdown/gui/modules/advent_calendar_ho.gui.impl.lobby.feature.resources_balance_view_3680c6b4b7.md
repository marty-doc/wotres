# advent_calendar_ho.gui.impl.lobby.feature.resources_balance_view

- **Source:** REPL
- **Source Status:** CONFIRMED
- **Topic:** User Interface
- **Identifier:** REPL://module/advent_calendar_ho.gui.impl.lobby.feature.resources_balance_view
- **Objects:** 172
- **Updated:** 2026-12-02 10:57:24

## Objects

### advent_calendar_ho.gui.impl.lobby.feature.resources_balance_view

- Type: module
- Evidence Levels: CONFIRMED

**Representation:**

advent_calendar_ho/scripts/client/advent_calendar_ho/gui/impl/lobby/feature/resources_balance_view.pyc

**Attributes and Metadata (JSON):**

{
  "attribute_count": 35, 
  "attribute_names": [
    "CollectState", 
    "CollectorTooltipType", 
    "ConvertResourcesProcessor", 
    "GladeResourcesState", 
    "HOResourcesConvertPopover", 
    "HoResourceModel", 
    "HoResourcesBalanceModel", 
    "IHolidayOpsController", 
    "IWalletController", 
    "NyResourceCollectorTooltip", 
    "R", 
    "RESOURCES_ORDER", 
    "ResourceBalancePanel", 
    "ResourceTooltip", 
    "ResourcesConvertPopover", 
    "SimpleNotifier", 
    "ViewComponent", 
    "WindowLayer", 
    "absolute_import", 
    "decorators", 
    "dependency", 
    "getCollectingCooldownTime", 
    "getHOGeneralConfig", 
    "isCollectingAvailable", 
    "isExtraCollectingAvailable", 
    "partial", 
    "replaceNoneKwargsModel", 
    "showResourcesConvertDialog", 
    "time_utils"
  ]
}

**Additional Topics:** Resources and Configuration, Equipment and Consumables

### advent_calendar_ho.gui.impl.lobby.feature.resources_balance_view.CollectState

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

**Additional Topics:** Resources and Configuration, Equipment and Consumables

### advent_calendar_ho.gui.impl.lobby.feature.resources_balance_view.CollectState._member_type_

- Type: method
- Evidence Levels: CONFIRMED

**Documentation:**

The most base type

**Attributes and Metadata (JSON):**

{
  "owner_class": "advent_calendar_ho.gui.impl.lobby.feature.resources_balance_view.CollectState"
}

**Additional Topics:** Resources and Configuration, Equipment and Consumables

### advent_calendar_ho.gui.impl.lobby.feature.resources_balance_view.CollectorTooltipType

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

**Additional Topics:** Resources and Configuration, Equipment and Consumables

### advent_calendar_ho.gui.impl.lobby.feature.resources_balance_view.CollectorTooltipType._member_type_

- Type: method
- Evidence Levels: CONFIRMED

**Documentation:**

The most base type

**Attributes and Metadata (JSON):**

{
  "owner_class": "advent_calendar_ho.gui.impl.lobby.feature.resources_balance_view.CollectorTooltipType"
}

**Additional Topics:** Resources and Configuration, Equipment and Consumables

### advent_calendar_ho.gui.impl.lobby.feature.resources_balance_view.ConvertResourcesProcessor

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

**Additional Topics:** Resources and Configuration, Equipment and Consumables, Platform and System Integration

### advent_calendar_ho.gui.impl.lobby.feature.resources_balance_view.ConvertResourcesProcessor._errorHandler

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "advent_calendar_ho.gui.impl.lobby.feature.resources_balance_view.ConvertResourcesProcessor"
}

**Additional Topics:** Resources and Configuration, Equipment and Consumables, Events and Handlers, Platform and System Integration

### advent_calendar_ho.gui.impl.lobby.feature.resources_balance_view.ConvertResourcesProcessor._request

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, callback)

**Attributes and Metadata (JSON):**

{
  "owner_class": "advent_calendar_ho.gui.impl.lobby.feature.resources_balance_view.ConvertResourcesProcessor"
}

**Additional Topics:** Resources and Configuration, Client-Server Communication, Equipment and Consumables, Missions and Objectives

### advent_calendar_ho.gui.impl.lobby.feature.resources_balance_view.ConvertResourcesProcessor._successHandler

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "advent_calendar_ho.gui.impl.lobby.feature.resources_balance_view.ConvertResourcesProcessor"
}

**Additional Topics:** Resources and Configuration, Equipment and Consumables, Events and Handlers, Platform and System Integration

### advent_calendar_ho.gui.impl.lobby.feature.resources_balance_view.GladeResourcesState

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

### advent_calendar_ho.gui.impl.lobby.feature.resources_balance_view.GladeResourcesState._PARENT_CLS

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "advent_calendar_ho.gui.impl.lobby.feature.resources_balance_view.GladeResourcesState"
}

**Additional Topics:** Resources and Configuration, Equipment and Consumables

### advent_calendar_ho.gui.impl.lobby.feature.resources_balance_view.HOResourcesConvertPopover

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

### advent_calendar_ho.gui.impl.lobby.feature.resources_balance_view.HOResourcesConvertPopover._HOResourcesConvertPopover__checkConvertResult

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (result)

**Attributes and Metadata (JSON):**

{
  "owner_class": "advent_calendar_ho.gui.impl.lobby.feature.resources_balance_view.HOResourcesConvertPopover"
}

**Additional Topics:** Resources and Configuration, Equipment and Consumables

### advent_calendar_ho.gui.impl.lobby.feature.resources_balance_view.HOResourcesConvertPopover._HOResourcesConvertPopover__onChangeResourcesType

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, args)

**Attributes and Metadata (JSON):**

{
  "owner_class": "advent_calendar_ho.gui.impl.lobby.feature.resources_balance_view.HOResourcesConvertPopover"
}

**Additional Topics:** Resources and Configuration, Equipment and Consumables

### advent_calendar_ho.gui.impl.lobby.feature.resources_balance_view.HOResourcesConvertPopover._HOResourcesConvertPopover__onConvertClick

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, args)

**Attributes and Metadata (JSON):**

{
  "owner_class": "advent_calendar_ho.gui.impl.lobby.feature.resources_balance_view.HOResourcesConvertPopover"
}

**Additional Topics:** Resources and Configuration, Equipment and Consumables

### advent_calendar_ho.gui.impl.lobby.feature.resources_balance_view.HOResourcesConvertPopover._HOResourcesConvertPopover__updateAvailableResources

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, *args, **kwargs)

**Attributes and Metadata (JSON):**

{
  "owner_class": "advent_calendar_ho.gui.impl.lobby.feature.resources_balance_view.HOResourcesConvertPopover"
}

**Additional Topics:** Resources and Configuration, Equipment and Consumables

### advent_calendar_ho.gui.impl.lobby.feature.resources_balance_view.HOResourcesConvertPopover._HOResourcesConvertPopover__updateBoxesAvailability

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "advent_calendar_ho.gui.impl.lobby.feature.resources_balance_view.HOResourcesConvertPopover"
}

**Additional Topics:** Resources and Configuration, Equipment and Consumables

### advent_calendar_ho.gui.impl.lobby.feature.resources_balance_view.HOResourcesConvertPopover._HOResourcesConvertPopover__updateWallet

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, *args)

**Attributes and Metadata (JSON):**

{
  "owner_class": "advent_calendar_ho.gui.impl.lobby.feature.resources_balance_view.HOResourcesConvertPopover"
}

**Additional Topics:** Resources and Configuration, Equipment and Consumables

### advent_calendar_ho.gui.impl.lobby.feature.resources_balance_view.HOResourcesConvertPopover._convert

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (*kargs, **kwargs)

**Attributes and Metadata (JSON):**

{
  "owner_class": "advent_calendar_ho.gui.impl.lobby.feature.resources_balance_view.HOResourcesConvertPopover"
}

**Additional Topics:** Resources and Configuration, Equipment and Consumables

### advent_calendar_ho.gui.impl.lobby.feature.resources_balance_view.HOResourcesConvertPopover._finalize

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "advent_calendar_ho.gui.impl.lobby.feature.resources_balance_view.HOResourcesConvertPopover"
}

**Additional Topics:** Resources and Configuration, Equipment and Consumables

### advent_calendar_ho.gui.impl.lobby.feature.resources_balance_view.HOResourcesConvertPopover._getEvents

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "advent_calendar_ho.gui.impl.lobby.feature.resources_balance_view.HOResourcesConvertPopover"
}

**Additional Topics:** Resources and Configuration, Equipment and Consumables, Events and Handlers

### advent_calendar_ho.gui.impl.lobby.feature.resources_balance_view.HOResourcesConvertPopover._initialize

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, *args, **kwargs)

**Attributes and Metadata (JSON):**

{
  "owner_class": "advent_calendar_ho.gui.impl.lobby.feature.resources_balance_view.HOResourcesConvertPopover"
}

**Additional Topics:** Resources and Configuration, Equipment and Consumables

### advent_calendar_ho.gui.impl.lobby.feature.resources_balance_view.HOResourcesConvertPopover._onGoToQuests

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "advent_calendar_ho.gui.impl.lobby.feature.resources_balance_view.HOResourcesConvertPopover"
}

**Additional Topics:** Resources and Configuration, Equipment and Consumables, Missions and Objectives

### advent_calendar_ho.gui.impl.lobby.feature.resources_balance_view.HOResourcesConvertPopover._onGoToRewardKits

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "advent_calendar_ho.gui.impl.lobby.feature.resources_balance_view.HOResourcesConvertPopover"
}

**Additional Topics:** Resources and Configuration, Equipment and Consumables, Progression and Economy

### advent_calendar_ho.gui.impl.lobby.feature.resources_balance_view.HOResourcesConvertPopover._onLoading

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, *args, **kwargs)

**Attributes and Metadata (JSON):**

{
  "owner_class": "advent_calendar_ho.gui.impl.lobby.feature.resources_balance_view.HOResourcesConvertPopover"
}

**Additional Topics:** Resources and Configuration, Equipment and Consumables

### advent_calendar_ho.gui.impl.lobby.feature.resources_balance_view.HOResourcesConvertPopover.createToolTipContent

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, event, contentID)

**Attributes and Metadata (JSON):**

{
  "owner_class": "advent_calendar_ho.gui.impl.lobby.feature.resources_balance_view.HOResourcesConvertPopover"
}

**Additional Topics:** Resources and Configuration, Equipment and Consumables

### advent_calendar_ho.gui.impl.lobby.feature.resources_balance_view.HOResourcesConvertPopover.viewModel

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "advent_calendar_ho.gui.impl.lobby.feature.resources_balance_view.HOResourcesConvertPopover"
}

**Additional Topics:** Resources and Configuration, Battle Modes and Scenarios, Equipment and Consumables

### advent_calendar_ho.gui.impl.lobby.feature.resources_balance_view.HoResourceModel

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

**Additional Topics:** Resources and Configuration, Battle Modes and Scenarios, Equipment and Consumables

### advent_calendar_ho.gui.impl.lobby.feature.resources_balance_view.HoResourceModel._initialize

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "advent_calendar_ho.gui.impl.lobby.feature.resources_balance_view.HoResourceModel"
}

**Additional Topics:** Resources and Configuration, Battle Modes and Scenarios, Equipment and Consumables

### advent_calendar_ho.gui.impl.lobby.feature.resources_balance_view.HoResourceModel.getType

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "advent_calendar_ho.gui.impl.lobby.feature.resources_balance_view.HoResourceModel"
}

**Additional Topics:** Resources and Configuration, Battle Modes and Scenarios, Equipment and Consumables

### advent_calendar_ho.gui.impl.lobby.feature.resources_balance_view.HoResourceModel.getValue

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "advent_calendar_ho.gui.impl.lobby.feature.resources_balance_view.HoResourceModel"
}

**Additional Topics:** Resources and Configuration, Battle Modes and Scenarios, Equipment and Consumables

### advent_calendar_ho.gui.impl.lobby.feature.resources_balance_view.HoResourceModel.setType

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, value)

**Attributes and Metadata (JSON):**

{
  "owner_class": "advent_calendar_ho.gui.impl.lobby.feature.resources_balance_view.HoResourceModel"
}

**Additional Topics:** Resources and Configuration, Battle Modes and Scenarios, Equipment and Consumables

### advent_calendar_ho.gui.impl.lobby.feature.resources_balance_view.HoResourceModel.setValue

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, value)

**Attributes and Metadata (JSON):**

{
  "owner_class": "advent_calendar_ho.gui.impl.lobby.feature.resources_balance_view.HoResourceModel"
}

**Additional Topics:** Resources and Configuration, Battle Modes and Scenarios, Equipment and Consumables

### advent_calendar_ho.gui.impl.lobby.feature.resources_balance_view.HoResourcesBalanceModel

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

### advent_calendar_ho.gui.impl.lobby.feature.resources_balance_view.HoResourcesBalanceModel._initialize

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "advent_calendar_ho.gui.impl.lobby.feature.resources_balance_view.HoResourcesBalanceModel"
}

**Additional Topics:** Resources and Configuration, Battle Modes and Scenarios, Equipment and Consumables

### advent_calendar_ho.gui.impl.lobby.feature.resources_balance_view.HoResourcesBalanceModel.getCollectCooldown

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "advent_calendar_ho.gui.impl.lobby.feature.resources_balance_view.HoResourcesBalanceModel"
}

**Additional Topics:** Resources and Configuration, Battle Modes and Scenarios, Equipment and Consumables

### advent_calendar_ho.gui.impl.lobby.feature.resources_balance_view.HoResourcesBalanceModel.getCollectState

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "advent_calendar_ho.gui.impl.lobby.feature.resources_balance_view.HoResourcesBalanceModel"
}

**Additional Topics:** Resources and Configuration, Battle Modes and Scenarios, Equipment and Consumables

### advent_calendar_ho.gui.impl.lobby.feature.resources_balance_view.HoResourcesBalanceModel.getIsFriendHangar

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "advent_calendar_ho.gui.impl.lobby.feature.resources_balance_view.HoResourcesBalanceModel"
}

**Additional Topics:** Resources and Configuration, Battle Modes and Scenarios, Equipment and Consumables, Hangar and Garage

### advent_calendar_ho.gui.impl.lobby.feature.resources_balance_view.HoResourcesBalanceModel.getIsHintVisible

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "advent_calendar_ho.gui.impl.lobby.feature.resources_balance_view.HoResourcesBalanceModel"
}

**Additional Topics:** Resources and Configuration, Battle Modes and Scenarios, Equipment and Consumables

### advent_calendar_ho.gui.impl.lobby.feature.resources_balance_view.HoResourcesBalanceModel.getIsResourcesTabOpen

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "advent_calendar_ho.gui.impl.lobby.feature.resources_balance_view.HoResourcesBalanceModel"
}

**Additional Topics:** Resources and Configuration, Battle Modes and Scenarios, Equipment and Consumables

### advent_calendar_ho.gui.impl.lobby.feature.resources_balance_view.HoResourcesBalanceModel.getIsWalletAvailable

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "advent_calendar_ho.gui.impl.lobby.feature.resources_balance_view.HoResourcesBalanceModel"
}

**Additional Topics:** Resources and Configuration, Battle Modes and Scenarios, Equipment and Consumables

### advent_calendar_ho.gui.impl.lobby.feature.resources_balance_view.HoResourcesBalanceModel.getResources

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "advent_calendar_ho.gui.impl.lobby.feature.resources_balance_view.HoResourcesBalanceModel"
}

**Additional Topics:** Resources and Configuration, Battle Modes and Scenarios, Equipment and Consumables

### advent_calendar_ho.gui.impl.lobby.feature.resources_balance_view.HoResourcesBalanceModel.getResourcesType

- Type: method
- Evidence Levels: CONFIRMED
- Signature: ()

**Attributes and Metadata (JSON):**

{
  "owner_class": "advent_calendar_ho.gui.impl.lobby.feature.resources_balance_view.HoResourcesBalanceModel"
}

**Additional Topics:** Resources and Configuration, Battle Modes and Scenarios, Equipment and Consumables

### advent_calendar_ho.gui.impl.lobby.feature.resources_balance_view.HoResourcesBalanceModel.setCollectCooldown

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, value)

**Attributes and Metadata (JSON):**

{
  "owner_class": "advent_calendar_ho.gui.impl.lobby.feature.resources_balance_view.HoResourcesBalanceModel"
}

**Additional Topics:** Resources and Configuration, Battle Modes and Scenarios, Equipment and Consumables

### advent_calendar_ho.gui.impl.lobby.feature.resources_balance_view.HoResourcesBalanceModel.setCollectState

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, value)

**Attributes and Metadata (JSON):**

{
  "owner_class": "advent_calendar_ho.gui.impl.lobby.feature.resources_balance_view.HoResourcesBalanceModel"
}

**Additional Topics:** Resources and Configuration, Battle Modes and Scenarios, Equipment and Consumables

### advent_calendar_ho.gui.impl.lobby.feature.resources_balance_view.HoResourcesBalanceModel.setIsFriendHangar

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, value)

**Attributes and Metadata (JSON):**

{
  "owner_class": "advent_calendar_ho.gui.impl.lobby.feature.resources_balance_view.HoResourcesBalanceModel"
}

**Additional Topics:** Resources and Configuration, Battle Modes and Scenarios, Equipment and Consumables, Hangar and Garage

### advent_calendar_ho.gui.impl.lobby.feature.resources_balance_view.HoResourcesBalanceModel.setIsHintVisible

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, value)

**Attributes and Metadata (JSON):**

{
  "owner_class": "advent_calendar_ho.gui.impl.lobby.feature.resources_balance_view.HoResourcesBalanceModel"
}

**Additional Topics:** Resources and Configuration, Battle Modes and Scenarios, Equipment and Consumables

### advent_calendar_ho.gui.impl.lobby.feature.resources_balance_view.HoResourcesBalanceModel.setIsResourcesTabOpen

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, value)

**Attributes and Metadata (JSON):**

{
  "owner_class": "advent_calendar_ho.gui.impl.lobby.feature.resources_balance_view.HoResourcesBalanceModel"
}

**Additional Topics:** Resources and Configuration, Battle Modes and Scenarios, Equipment and Consumables

### advent_calendar_ho.gui.impl.lobby.feature.resources_balance_view.HoResourcesBalanceModel.setIsWalletAvailable

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, value)

**Attributes and Metadata (JSON):**

{
  "owner_class": "advent_calendar_ho.gui.impl.lobby.feature.resources_balance_view.HoResourcesBalanceModel"
}

**Additional Topics:** Resources and Configuration, Battle Modes and Scenarios, Equipment and Consumables

### advent_calendar_ho.gui.impl.lobby.feature.resources_balance_view.HoResourcesBalanceModel.setResources

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, value)

**Attributes and Metadata (JSON):**

{
  "owner_class": "advent_calendar_ho.gui.impl.lobby.feature.resources_balance_view.HoResourcesBalanceModel"
}

**Additional Topics:** Resources and Configuration, Battle Modes and Scenarios, Equipment and Consumables

### advent_calendar_ho.gui.impl.lobby.feature.resources_balance_view.IHolidayOpsController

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

**Additional Topics:** Resources and Configuration, Entities and Components, Equipment and Consumables

### advent_calendar_ho.gui.impl.lobby.feature.resources_balance_view.IHolidayOpsController.checkForNewToys

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "advent_calendar_ho.gui.impl.lobby.feature.resources_balance_view.IHolidayOpsController"
}

**Additional Topics:** Resources and Configuration, Entities and Components, Equipment and Consumables

### advent_calendar_ho.gui.impl.lobby.feature.resources_balance_view.IHolidayOpsController.checkForNewToysByType

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, objectType)

**Attributes and Metadata (JSON):**

{
  "owner_class": "advent_calendar_ho.gui.impl.lobby.feature.resources_balance_view.IHolidayOpsController"
}

**Additional Topics:** Resources and Configuration, Entities and Components, Equipment and Consumables

### advent_calendar_ho.gui.impl.lobby.feature.resources_balance_view.IHolidayOpsController.checkForNewToysInSlot

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, slot)

**Attributes and Metadata (JSON):**

{
  "owner_class": "advent_calendar_ho.gui.impl.lobby.feature.resources_balance_view.IHolidayOpsController"
}

**Additional Topics:** Resources and Configuration, Entities and Components, Equipment and Consumables

### advent_calendar_ho.gui.impl.lobby.feature.resources_balance_view.IHolidayOpsController.chooseXPBonus

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, choiceID)

**Attributes and Metadata (JSON):**

{
  "owner_class": "advent_calendar_ho.gui.impl.lobby.feature.resources_balance_view.IHolidayOpsController"
}

**Additional Topics:** Resources and Configuration, Entities and Components, Equipment and Consumables

### advent_calendar_ho.gui.impl.lobby.feature.resources_balance_view.IHolidayOpsController.convertResources

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "advent_calendar_ho.gui.impl.lobby.feature.resources_balance_view.IHolidayOpsController"
}

**Additional Topics:** Resources and Configuration, Entities and Components, Equipment and Consumables

### advent_calendar_ho.gui.impl.lobby.feature.resources_balance_view.IHolidayOpsController.currencies

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "advent_calendar_ho.gui.impl.lobby.feature.resources_balance_view.IHolidayOpsController"
}

**Additional Topics:** Resources and Configuration, Entities and Components, Equipment and Consumables

### advent_calendar_ho.gui.impl.lobby.feature.resources_balance_view.IHolidayOpsController.customizationObjects

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "advent_calendar_ho.gui.impl.lobby.feature.resources_balance_view.IHolidayOpsController"
}

**Additional Topics:** Resources and Configuration, Vehicle Customization, Entities and Components, Equipment and Consumables

### advent_calendar_ho.gui.impl.lobby.feature.resources_balance_view.IHolidayOpsController.getAllCollectedToysId

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "advent_calendar_ho.gui.impl.lobby.feature.resources_balance_view.IHolidayOpsController"
}

**Additional Topics:** Resources and Configuration, Entities and Components, Equipment and Consumables

### advent_calendar_ho.gui.impl.lobby.feature.resources_balance_view.IHolidayOpsController.getEnvironmentState

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "advent_calendar_ho.gui.impl.lobby.feature.resources_balance_view.IHolidayOpsController"
}

**Additional Topics:** Resources and Configuration, Entities and Components, Equipment and Consumables, Maps and Environment

### advent_calendar_ho.gui.impl.lobby.feature.resources_balance_view.IHolidayOpsController.getFirstNonReceivedMarketPlaceCollectionData

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "advent_calendar_ho.gui.impl.lobby.feature.resources_balance_view.IHolidayOpsController"
}

**Additional Topics:** Resources and Configuration, Entities and Components, Equipment and Consumables

### advent_calendar_ho.gui.impl.lobby.feature.resources_balance_view.IHolidayOpsController.getFriendsResourcesFinishVisited

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, spaId)

**Attributes and Metadata (JSON):**

{
  "owner_class": "advent_calendar_ho.gui.impl.lobby.feature.resources_balance_view.IHolidayOpsController"
}

**Additional Topics:** Resources and Configuration, Entities and Components, Equipment and Consumables, Social Features and Communication

### advent_calendar_ho.gui.impl.lobby.feature.resources_balance_view.IHolidayOpsController.getHangToyEffectEnabled

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "advent_calendar_ho.gui.impl.lobby.feature.resources_balance_view.IHolidayOpsController"
}

**Additional Topics:** Resources and Configuration, Visual Effects, Entities and Components, Equipment and Consumables

### advent_calendar_ho.gui.impl.lobby.feature.resources_balance_view.IHolidayOpsController.getHangarEdgeColor

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "advent_calendar_ho.gui.impl.lobby.feature.resources_balance_view.IHolidayOpsController"
}

**Additional Topics:** Resources and Configuration, Entities and Components, Equipment and Consumables, Hangar and Garage

### advent_calendar_ho.gui.impl.lobby.feature.resources_balance_view.IHolidayOpsController.getHangarNameMask

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "advent_calendar_ho.gui.impl.lobby.feature.resources_balance_view.IHolidayOpsController"
}

**Additional Topics:** Resources and Configuration, Entities and Components, Equipment and Consumables, Hangar and Garage

### advent_calendar_ho.gui.impl.lobby.feature.resources_balance_view.IHolidayOpsController.getInstalledToyInSlot

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, slotID)

**Attributes and Metadata (JSON):**

{
  "owner_class": "advent_calendar_ho.gui.impl.lobby.feature.resources_balance_view.IHolidayOpsController"
}

**Additional Topics:** Resources and Configuration, Entities and Components, Equipment and Consumables

### advent_calendar_ho.gui.impl.lobby.feature.resources_balance_view.IHolidayOpsController.getIsPiggyOpenAnimationTriggered

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "advent_calendar_ho.gui.impl.lobby.feature.resources_balance_view.IHolidayOpsController"
}

**Additional Topics:** Resources and Configuration, Animation, Entities and Components, Equipment and Consumables

### advent_calendar_ho.gui.impl.lobby.feature.resources_balance_view.IHolidayOpsController.getIsResourcesFinishVisited

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "advent_calendar_ho.gui.impl.lobby.feature.resources_balance_view.IHolidayOpsController"
}

**Additional Topics:** Resources and Configuration, Entities and Components, Equipment and Consumables

### advent_calendar_ho.gui.impl.lobby.feature.resources_balance_view.IHolidayOpsController.getLastViewedTab

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, menuName)

**Attributes and Metadata (JSON):**

{
  "owner_class": "advent_calendar_ho.gui.impl.lobby.feature.resources_balance_view.IHolidayOpsController"
}

**Additional Topics:** Resources and Configuration, Entities and Components, Equipment and Consumables

### advent_calendar_ho.gui.impl.lobby.feature.resources_balance_view.IHolidayOpsController.getLevel

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, level)

**Attributes and Metadata (JSON):**

{
  "owner_class": "advent_calendar_ho.gui.impl.lobby.feature.resources_balance_view.IHolidayOpsController"
}

**Additional Topics:** Resources and Configuration, Entities and Components, Equipment and Consumables

### advent_calendar_ho.gui.impl.lobby.feature.resources_balance_view.IHolidayOpsController.getNumberOfSlotsByType

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, slotType)

**Attributes and Metadata (JSON):**

{
  "owner_class": "advent_calendar_ho.gui.impl.lobby.feature.resources_balance_view.IHolidayOpsController"
}

**Additional Topics:** Resources and Configuration, Entities and Components, Equipment and Consumables

### advent_calendar_ho.gui.impl.lobby.feature.resources_balance_view.IHolidayOpsController.getPiggyTokensCount

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "advent_calendar_ho.gui.impl.lobby.feature.resources_balance_view.IHolidayOpsController"
}

**Additional Topics:** Resources and Configuration, Entities and Components, Equipment and Consumables

### advent_calendar_ho.gui.impl.lobby.feature.resources_balance_view.IHolidayOpsController.getResourceTypeFrom

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "advent_calendar_ho.gui.impl.lobby.feature.resources_balance_view.IHolidayOpsController"
}

**Additional Topics:** Resources and Configuration, Entities and Components, Equipment and Consumables

### advent_calendar_ho.gui.impl.lobby.feature.resources_balance_view.IHolidayOpsController.getResourceTypeTo

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "advent_calendar_ho.gui.impl.lobby.feature.resources_balance_view.IHolidayOpsController"
}

**Additional Topics:** Resources and Configuration, Entities and Components, Equipment and Consumables

### advent_calendar_ho.gui.impl.lobby.feature.resources_balance_view.IHolidayOpsController.getSlotDescrs

- Type: method
- Evidence Levels: CONFIRMED
- Signature: ()

**Attributes and Metadata (JSON):**

{
  "owner_class": "advent_calendar_ho.gui.impl.lobby.feature.resources_balance_view.IHolidayOpsController"
}

**Additional Topics:** Resources and Configuration, Entities and Components, Equipment and Consumables

### advent_calendar_ho.gui.impl.lobby.feature.resources_balance_view.IHolidayOpsController.getTokenCount

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, token)

**Attributes and Metadata (JSON):**

{
  "owner_class": "advent_calendar_ho.gui.impl.lobby.feature.resources_balance_view.IHolidayOpsController"
}

**Additional Topics:** Resources and Configuration, Entities and Components, Equipment and Consumables

### advent_calendar_ho.gui.impl.lobby.feature.resources_balance_view.IHolidayOpsController.getToyDescr

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (toyID)

**Attributes and Metadata (JSON):**

{
  "owner_class": "advent_calendar_ho.gui.impl.lobby.feature.resources_balance_view.IHolidayOpsController"
}

**Additional Topics:** Resources and Configuration, Entities and Components, Equipment and Consumables

### advent_calendar_ho.gui.impl.lobby.feature.resources_balance_view.IHolidayOpsController.getToysBySlot

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, slotID)

**Attributes and Metadata (JSON):**

{
  "owner_class": "advent_calendar_ho.gui.impl.lobby.feature.resources_balance_view.IHolidayOpsController"
}

**Additional Topics:** Resources and Configuration, Entities and Components, Equipment and Consumables

### advent_calendar_ho.gui.impl.lobby.feature.resources_balance_view.IHolidayOpsController.hangToy

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (*args, **kwargs)

**Attributes and Metadata (JSON):**

{
  "owner_class": "advent_calendar_ho.gui.impl.lobby.feature.resources_balance_view.IHolidayOpsController"
}

**Additional Topics:** Resources and Configuration, Entities and Components, Equipment and Consumables

### advent_calendar_ho.gui.impl.lobby.feature.resources_balance_view.IHolidayOpsController.isDogObtainTokenReceived

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "advent_calendar_ho.gui.impl.lobby.feature.resources_balance_view.IHolidayOpsController"
}

**Additional Topics:** Resources and Configuration, Entities and Components, Equipment and Consumables

### advent_calendar_ho.gui.impl.lobby.feature.resources_balance_view.IHolidayOpsController.isEnabled

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "advent_calendar_ho.gui.impl.lobby.feature.resources_balance_view.IHolidayOpsController"
}

**Additional Topics:** Resources and Configuration, Entities and Components, Equipment and Consumables

### advent_calendar_ho.gui.impl.lobby.feature.resources_balance_view.IHolidayOpsController.isFinished

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "advent_calendar_ho.gui.impl.lobby.feature.resources_balance_view.IHolidayOpsController"
}

**Additional Topics:** Resources and Configuration, Entities and Components, Equipment and Consumables

### advent_calendar_ho.gui.impl.lobby.feature.resources_balance_view.IHolidayOpsController.isMaxAtmosphereLevel

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "advent_calendar_ho.gui.impl.lobby.feature.resources_balance_view.IHolidayOpsController"
}

**Additional Topics:** Resources and Configuration, Entities and Components, Equipment and Consumables

### advent_calendar_ho.gui.impl.lobby.feature.resources_balance_view.IHolidayOpsController.isRestoringSlots

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "advent_calendar_ho.gui.impl.lobby.feature.resources_balance_view.IHolidayOpsController"
}

**Additional Topics:** Resources and Configuration, Entities and Components, Equipment and Consumables

### advent_calendar_ho.gui.impl.lobby.feature.resources_balance_view.IHolidayOpsController.isSackOwnerTokenReceived

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "advent_calendar_ho.gui.impl.lobby.feature.resources_balance_view.IHolidayOpsController"
}

**Additional Topics:** Resources and Configuration, Entities and Components, Equipment and Consumables

### advent_calendar_ho.gui.impl.lobby.feature.resources_balance_view.IHolidayOpsController.isSacksMarkerShown

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "advent_calendar_ho.gui.impl.lobby.feature.resources_balance_view.IHolidayOpsController"
}

**Additional Topics:** Resources and Configuration, Entities and Components, Equipment and Consumables, Battle Interface and HUD

### advent_calendar_ho.gui.impl.lobby.feature.resources_balance_view.IHolidayOpsController.isSuspended

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "advent_calendar_ho.gui.impl.lobby.feature.resources_balance_view.IHolidayOpsController"
}

**Additional Topics:** Resources and Configuration, Entities and Components, Equipment and Consumables

### advent_calendar_ho.gui.impl.lobby.feature.resources_balance_view.IHolidayOpsController.isTokenReceived

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, token)

**Attributes and Metadata (JSON):**

{
  "owner_class": "advent_calendar_ho.gui.impl.lobby.feature.resources_balance_view.IHolidayOpsController"
}

**Additional Topics:** Resources and Configuration, Entities and Components, Equipment and Consumables

### advent_calendar_ho.gui.impl.lobby.feature.resources_balance_view.IHolidayOpsController.prepareNotifications

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, tokens)

**Attributes and Metadata (JSON):**

{
  "owner_class": "advent_calendar_ho.gui.impl.lobby.feature.resources_balance_view.IHolidayOpsController"
}

**Additional Topics:** Resources and Configuration, Entities and Components, Equipment and Consumables, Social Features and Communication

### advent_calendar_ho.gui.impl.lobby.feature.resources_balance_view.IHolidayOpsController.requester

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "advent_calendar_ho.gui.impl.lobby.feature.resources_balance_view.IHolidayOpsController"
}

**Additional Topics:** Resources and Configuration, Client-Server Communication, Entities and Components, Equipment and Consumables

### advent_calendar_ho.gui.impl.lobby.feature.resources_balance_view.IHolidayOpsController.resourceCollecting

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "advent_calendar_ho.gui.impl.lobby.feature.resources_balance_view.IHolidayOpsController"
}

**Additional Topics:** Resources and Configuration, Entities and Components, Equipment and Consumables

### advent_calendar_ho.gui.impl.lobby.feature.resources_balance_view.IHolidayOpsController.sacksHelper

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "advent_calendar_ho.gui.impl.lobby.feature.resources_balance_view.IHolidayOpsController"
}

**Additional Topics:** Resources and Configuration, Entities and Components, Equipment and Consumables

### advent_calendar_ho.gui.impl.lobby.feature.resources_balance_view.IHolidayOpsController.sendSeenToys

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, slotID)

**Attributes and Metadata (JSON):**

{
  "owner_class": "advent_calendar_ho.gui.impl.lobby.feature.resources_balance_view.IHolidayOpsController"
}

**Additional Topics:** Resources and Configuration, Entities and Components, Equipment and Consumables

### advent_calendar_ho.gui.impl.lobby.feature.resources_balance_view.IHolidayOpsController.serverSettings

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "advent_calendar_ho.gui.impl.lobby.feature.resources_balance_view.IHolidayOpsController"
}

**Additional Topics:** Resources and Configuration

### advent_calendar_ho.gui.impl.lobby.feature.resources_balance_view.IHolidayOpsController.setCustomizationObjectLevelUp

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "advent_calendar_ho.gui.impl.lobby.feature.resources_balance_view.IHolidayOpsController"
}

**Additional Topics:** Resources and Configuration, Vehicle Customization, Entities and Components, Equipment and Consumables

### advent_calendar_ho.gui.impl.lobby.feature.resources_balance_view.IHolidayOpsController.setFriendsResourcesFinishVisited

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, spaId)

**Attributes and Metadata (JSON):**

{
  "owner_class": "advent_calendar_ho.gui.impl.lobby.feature.resources_balance_view.IHolidayOpsController"
}

**Additional Topics:** Resources and Configuration, Entities and Components, Equipment and Consumables, Social Features and Communication

### advent_calendar_ho.gui.impl.lobby.feature.resources_balance_view.IHolidayOpsController.setHangToyEffectEnabled

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, value)

**Attributes and Metadata (JSON):**

{
  "owner_class": "advent_calendar_ho.gui.impl.lobby.feature.resources_balance_view.IHolidayOpsController"
}

**Additional Topics:** Resources and Configuration, Visual Effects, Entities and Components, Equipment and Consumables

### advent_calendar_ho.gui.impl.lobby.feature.resources_balance_view.IHolidayOpsController.setIsPiggyOpenAnimationTriggered

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, isTriggered)

**Attributes and Metadata (JSON):**

{
  "owner_class": "advent_calendar_ho.gui.impl.lobby.feature.resources_balance_view.IHolidayOpsController"
}

**Additional Topics:** Resources and Configuration, Animation, Entities and Components, Equipment and Consumables

### advent_calendar_ho.gui.impl.lobby.feature.resources_balance_view.IHolidayOpsController.setIsResourcesFinishVisited

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, isVisited)

**Attributes and Metadata (JSON):**

{
  "owner_class": "advent_calendar_ho.gui.impl.lobby.feature.resources_balance_view.IHolidayOpsController"
}

**Additional Topics:** Resources and Configuration, Entities and Components, Equipment and Consumables

### advent_calendar_ho.gui.impl.lobby.feature.resources_balance_view.IHolidayOpsController.setIsSacksMarker

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, state)

**Attributes and Metadata (JSON):**

{
  "owner_class": "advent_calendar_ho.gui.impl.lobby.feature.resources_balance_view.IHolidayOpsController"
}

**Additional Topics:** Resources and Configuration, Entities and Components, Equipment and Consumables, Battle Interface and HUD

### advent_calendar_ho.gui.impl.lobby.feature.resources_balance_view.IHolidayOpsController.setLastViewedTab

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, menuName, tabName, isReset)

**Attributes and Metadata (JSON):**

{
  "owner_class": "advent_calendar_ho.gui.impl.lobby.feature.resources_balance_view.IHolidayOpsController"
}

**Additional Topics:** Resources and Configuration, Entities and Components, Equipment and Consumables

### advent_calendar_ho.gui.impl.lobby.feature.resources_balance_view.IHolidayOpsController.setPiggyTokensCount

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, amount)

**Attributes and Metadata (JSON):**

{
  "owner_class": "advent_calendar_ho.gui.impl.lobby.feature.resources_balance_view.IHolidayOpsController"
}

**Additional Topics:** Resources and Configuration, Entities and Components, Equipment and Consumables

### advent_calendar_ho.gui.impl.lobby.feature.resources_balance_view.IHolidayOpsController.setResourceTypeFrom

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, resource)

**Attributes and Metadata (JSON):**

{
  "owner_class": "advent_calendar_ho.gui.impl.lobby.feature.resources_balance_view.IHolidayOpsController"
}

**Additional Topics:** Resources and Configuration, Entities and Components, Equipment and Consumables

### advent_calendar_ho.gui.impl.lobby.feature.resources_balance_view.IHolidayOpsController.setResourceTypeTo

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, resource)

**Attributes and Metadata (JSON):**

{
  "owner_class": "advent_calendar_ho.gui.impl.lobby.feature.resources_balance_view.IHolidayOpsController"
}

**Additional Topics:** Resources and Configuration, Entities and Components, Equipment and Consumables

### advent_calendar_ho.gui.impl.lobby.feature.resources_balance_view.IHolidayOpsController.setSomethingVisited

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "advent_calendar_ho.gui.impl.lobby.feature.resources_balance_view.IHolidayOpsController"
}

**Additional Topics:** Resources and Configuration, Entities and Components, Equipment and Consumables

### advent_calendar_ho.gui.impl.lobby.feature.resources_balance_view.IHolidayOpsController.setWidgetLevelUpAnimationEnd

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "advent_calendar_ho.gui.impl.lobby.feature.resources_balance_view.IHolidayOpsController"
}

**Additional Topics:** Resources and Configuration

### advent_calendar_ho.gui.impl.lobby.feature.resources_balance_view.IHolidayOpsController.showStateMessage

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "advent_calendar_ho.gui.impl.lobby.feature.resources_balance_view.IHolidayOpsController"
}

**Additional Topics:** Resources and Configuration, Entities and Components, Equipment and Consumables

### advent_calendar_ho.gui.impl.lobby.feature.resources_balance_view.IHolidayOpsController.surpriseBannerHelper

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "advent_calendar_ho.gui.impl.lobby.feature.resources_balance_view.IHolidayOpsController"
}

**Additional Topics:** Resources and Configuration, Entities and Components, Equipment and Consumables

### advent_calendar_ho.gui.impl.lobby.feature.resources_balance_view.IWalletController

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

**Additional Topics:** Resources and Configuration, Entities and Components, Equipment and Consumables

### advent_calendar_ho.gui.impl.lobby.feature.resources_balance_view.IWalletController.componentsStatuses

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "advent_calendar_ho.gui.impl.lobby.feature.resources_balance_view.IWalletController"
}

**Additional Topics:** Entities and Components, Resources and Configuration

### advent_calendar_ho.gui.impl.lobby.feature.resources_balance_view.IWalletController.isAvailable

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "advent_calendar_ho.gui.impl.lobby.feature.resources_balance_view.IWalletController"
}

**Additional Topics:** Resources and Configuration, Entities and Components, Equipment and Consumables

### advent_calendar_ho.gui.impl.lobby.feature.resources_balance_view.IWalletController.isNotAvailable

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "advent_calendar_ho.gui.impl.lobby.feature.resources_balance_view.IWalletController"
}

**Additional Topics:** Resources and Configuration, Entities and Components, Equipment and Consumables

### advent_calendar_ho.gui.impl.lobby.feature.resources_balance_view.IWalletController.isSyncing

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "advent_calendar_ho.gui.impl.lobby.feature.resources_balance_view.IWalletController"
}

**Additional Topics:** Resources and Configuration, Client-Server Communication, Entities and Components, Equipment and Consumables

### advent_calendar_ho.gui.impl.lobby.feature.resources_balance_view.IWalletController.status

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "advent_calendar_ho.gui.impl.lobby.feature.resources_balance_view.IWalletController"
}

**Additional Topics:** Resources and Configuration, Entities and Components, Equipment and Consumables

### advent_calendar_ho.gui.impl.lobby.feature.resources_balance_view.NyResourceCollectorTooltip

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

**Additional Topics:** Resources and Configuration, Equipment and Consumables

### advent_calendar_ho.gui.impl.lobby.feature.resources_balance_view.NyResourceCollectorTooltip._onLoading

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, collectorTooltipType, *args, **kwargs)

**Attributes and Metadata (JSON):**

{
  "owner_class": "advent_calendar_ho.gui.impl.lobby.feature.resources_balance_view.NyResourceCollectorTooltip"
}

**Additional Topics:** Resources and Configuration, Equipment and Consumables

### advent_calendar_ho.gui.impl.lobby.feature.resources_balance_view.NyResourceCollectorTooltip.viewModel

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "advent_calendar_ho.gui.impl.lobby.feature.resources_balance_view.NyResourceCollectorTooltip"
}

**Additional Topics:** Resources and Configuration, Battle Modes and Scenarios, Equipment and Consumables

### advent_calendar_ho.gui.impl.lobby.feature.resources_balance_view.R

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

**Additional Topics:** Resources and Configuration, XML and Game Configuration, Equipment and Consumables

### advent_calendar_ho.gui.impl.lobby.feature.resources_balance_view.ResourceBalancePanel

- Type: class
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "attribute_count": 23, 
  "attribute_names": [
    "_ResourceBalancePanel__getCollectState", 
    "_ResourceBalancePanel__hoController", 
    "_ResourceBalancePanel__onBalanceUpdated", 
    "_ResourceBalancePanel__onCollectResources", 
    "_ResourceBalancePanel__onGoToResources", 
    "_ResourceBalancePanel__onWalletChanged", 
    "_ResourceBalancePanel__updateCollecting", 
    "_ResourceBalancePanel__updateResources", 
    "_ResourceBalancePanel__wallet", 
    "_abc_cache", 
    "_abc_negative_cache", 
    "_abc_negative_cache_version", 
    "_abc_registry", 
    "_finalize", 
    "_getEvents", 
    "_onLoading", 
    "createPopOverContent", 
    "createToolTipContent", 
    "viewModel"
  ], 
  "bases": [
    "gui.impl.pub.view_component.ViewComponent"
  ]
}

**Additional Topics:** Resources and Configuration

### advent_calendar_ho.gui.impl.lobby.feature.resources_balance_view.ResourceBalancePanel._ResourceBalancePanel__getCollectState

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "advent_calendar_ho.gui.impl.lobby.feature.resources_balance_view.ResourceBalancePanel"
}

**Additional Topics:** Resources and Configuration

### advent_calendar_ho.gui.impl.lobby.feature.resources_balance_view.ResourceBalancePanel._ResourceBalancePanel__onBalanceUpdated

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "advent_calendar_ho.gui.impl.lobby.feature.resources_balance_view.ResourceBalancePanel"
}

**Additional Topics:** Resources and Configuration

### advent_calendar_ho.gui.impl.lobby.feature.resources_balance_view.ResourceBalancePanel._ResourceBalancePanel__onCollectResources

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "advent_calendar_ho.gui.impl.lobby.feature.resources_balance_view.ResourceBalancePanel"
}

**Additional Topics:** Resources and Configuration

### advent_calendar_ho.gui.impl.lobby.feature.resources_balance_view.ResourceBalancePanel._ResourceBalancePanel__onGoToResources

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "advent_calendar_ho.gui.impl.lobby.feature.resources_balance_view.ResourceBalancePanel"
}

**Additional Topics:** Resources and Configuration

### advent_calendar_ho.gui.impl.lobby.feature.resources_balance_view.ResourceBalancePanel._ResourceBalancePanel__onWalletChanged

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, _)

**Attributes and Metadata (JSON):**

{
  "owner_class": "advent_calendar_ho.gui.impl.lobby.feature.resources_balance_view.ResourceBalancePanel"
}

**Additional Topics:** Resources and Configuration

### advent_calendar_ho.gui.impl.lobby.feature.resources_balance_view.ResourceBalancePanel._ResourceBalancePanel__updateCollecting

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, *args, **kwargs)

**Attributes and Metadata (JSON):**

{
  "owner_class": "advent_calendar_ho.gui.impl.lobby.feature.resources_balance_view.ResourceBalancePanel"
}

**Additional Topics:** Resources and Configuration

### advent_calendar_ho.gui.impl.lobby.feature.resources_balance_view.ResourceBalancePanel._ResourceBalancePanel__updateResources

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "advent_calendar_ho.gui.impl.lobby.feature.resources_balance_view.ResourceBalancePanel"
}

**Additional Topics:** Resources and Configuration

### advent_calendar_ho.gui.impl.lobby.feature.resources_balance_view.ResourceBalancePanel._finalize

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "advent_calendar_ho.gui.impl.lobby.feature.resources_balance_view.ResourceBalancePanel"
}

**Additional Topics:** Resources and Configuration

### advent_calendar_ho.gui.impl.lobby.feature.resources_balance_view.ResourceBalancePanel._getEvents

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "advent_calendar_ho.gui.impl.lobby.feature.resources_balance_view.ResourceBalancePanel"
}

**Additional Topics:** Resources and Configuration

### advent_calendar_ho.gui.impl.lobby.feature.resources_balance_view.ResourceBalancePanel._onLoading

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, *args, **kwargs)

**Attributes and Metadata (JSON):**

{
  "owner_class": "advent_calendar_ho.gui.impl.lobby.feature.resources_balance_view.ResourceBalancePanel"
}

**Additional Topics:** Resources and Configuration

### advent_calendar_ho.gui.impl.lobby.feature.resources_balance_view.ResourceBalancePanel.createPopOverContent

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, event)

**Attributes and Metadata (JSON):**

{
  "owner_class": "advent_calendar_ho.gui.impl.lobby.feature.resources_balance_view.ResourceBalancePanel"
}

**Additional Topics:** Resources and Configuration

### advent_calendar_ho.gui.impl.lobby.feature.resources_balance_view.ResourceBalancePanel.createToolTipContent

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, event, contentID)

**Attributes and Metadata (JSON):**

{
  "owner_class": "advent_calendar_ho.gui.impl.lobby.feature.resources_balance_view.ResourceBalancePanel"
}

**Additional Topics:** Resources and Configuration

### advent_calendar_ho.gui.impl.lobby.feature.resources_balance_view.ResourceBalancePanel.viewModel

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "advent_calendar_ho.gui.impl.lobby.feature.resources_balance_view.ResourceBalancePanel"
}

**Additional Topics:** Resources and Configuration

### advent_calendar_ho.gui.impl.lobby.feature.resources_balance_view.ResourceTooltip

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

**Additional Topics:** Resources and Configuration, Equipment and Consumables

### advent_calendar_ho.gui.impl.lobby.feature.resources_balance_view.ResourceTooltip._onLoading

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, resourceType, *args, **kwargs)

**Attributes and Metadata (JSON):**

{
  "owner_class": "advent_calendar_ho.gui.impl.lobby.feature.resources_balance_view.ResourceTooltip"
}

**Additional Topics:** Resources and Configuration, Equipment and Consumables

### advent_calendar_ho.gui.impl.lobby.feature.resources_balance_view.ResourceTooltip.viewModel

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "advent_calendar_ho.gui.impl.lobby.feature.resources_balance_view.ResourceTooltip"
}

**Additional Topics:** Resources and Configuration, Battle Modes and Scenarios, Equipment and Consumables

### advent_calendar_ho.gui.impl.lobby.feature.resources_balance_view.ResourcesConvertPopover

- Type: class
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "attribute_count": 13, 
  "attribute_names": [
    "_ResourcesConvertPopover__getConfirmator", 
    "_abc_cache", 
    "_abc_negative_cache", 
    "_abc_negative_cache_version", 
    "_abc_registry", 
    "_convert", 
    "_onGoToQuests", 
    "_onGoToRewardKits"
  ], 
  "bases": [
    "holiday_ops.gui.impl.lobby.popovers.ho_resources_convert_popover.HOResourcesConvertPopover"
  ]
}

**Additional Topics:** Resources and Configuration, Equipment and Consumables

### advent_calendar_ho.gui.impl.lobby.feature.resources_balance_view.ResourcesConvertPopover._ResourcesConvertPopover__getConfirmator

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "advent_calendar_ho.gui.impl.lobby.feature.resources_balance_view.ResourcesConvertPopover"
}

**Additional Topics:** Resources and Configuration, Equipment and Consumables

### advent_calendar_ho.gui.impl.lobby.feature.resources_balance_view.ResourcesConvertPopover._convert

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (*kargs, **kwargs)

**Attributes and Metadata (JSON):**

{
  "owner_class": "advent_calendar_ho.gui.impl.lobby.feature.resources_balance_view.ResourcesConvertPopover"
}

**Additional Topics:** Resources and Configuration, Equipment and Consumables

### advent_calendar_ho.gui.impl.lobby.feature.resources_balance_view.ResourcesConvertPopover._onGoToQuests

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "advent_calendar_ho.gui.impl.lobby.feature.resources_balance_view.ResourcesConvertPopover"
}

**Additional Topics:** Resources and Configuration, Equipment and Consumables, Missions and Objectives

### advent_calendar_ho.gui.impl.lobby.feature.resources_balance_view.ResourcesConvertPopover._onGoToRewardKits

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "advent_calendar_ho.gui.impl.lobby.feature.resources_balance_view.ResourcesConvertPopover"
}

**Additional Topics:** Resources and Configuration, Equipment and Consumables, Progression and Economy

### advent_calendar_ho.gui.impl.lobby.feature.resources_balance_view.SimpleNotifier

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

**Additional Topics:** Resources and Configuration, Equipment and Consumables

### advent_calendar_ho.gui.impl.lobby.feature.resources_balance_view.SimpleNotifier._getNextNotificationDelta

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, delta)

**Attributes and Metadata (JSON):**

{
  "owner_class": "advent_calendar_ho.gui.impl.lobby.feature.resources_balance_view.SimpleNotifier"
}

**Additional Topics:** Resources and Configuration, Equipment and Consumables, Social Features and Communication

### advent_calendar_ho.gui.impl.lobby.feature.resources_balance_view.ViewComponent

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

**Additional Topics:** Resources and Configuration

### advent_calendar_ho.gui.impl.lobby.feature.resources_balance_view.ViewComponent._ViewComponent__constructChildFromFactory

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, resId, *args, **kwargs)

**Attributes and Metadata (JSON):**

{
  "owner_class": "advent_calendar_ho.gui.impl.lobby.feature.resources_balance_view.ViewComponent"
}

**Additional Topics:** Resources and Configuration

### advent_calendar_ho.gui.impl.lobby.feature.resources_balance_view.ViewComponent._ViewComponent__onChildEnabledChanged

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, uid)

**Attributes and Metadata (JSON):**

{
  "owner_class": "advent_calendar_ho.gui.impl.lobby.feature.resources_balance_view.ViewComponent"
}

**Additional Topics:** Resources and Configuration

### advent_calendar_ho.gui.impl.lobby.feature.resources_balance_view.ViewComponent._constructChild

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "advent_calendar_ho.gui.impl.lobby.feature.resources_balance_view.ViewComponent"
}

**Additional Topics:** Resources and Configuration

### advent_calendar_ho.gui.impl.lobby.feature.resources_balance_view.ViewComponent._finalize

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "advent_calendar_ho.gui.impl.lobby.feature.resources_balance_view.ViewComponent"
}

**Additional Topics:** Resources and Configuration

### advent_calendar_ho.gui.impl.lobby.feature.resources_balance_view.ViewComponent._getChild

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, posId)

**Attributes and Metadata (JSON):**

{
  "owner_class": "advent_calendar_ho.gui.impl.lobby.feature.resources_balance_view.ViewComponent"
}

**Additional Topics:** Resources and Configuration

### advent_calendar_ho.gui.impl.lobby.feature.resources_balance_view.ViewComponent._getChildComponents

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "advent_calendar_ho.gui.impl.lobby.feature.resources_balance_view.ViewComponent"
}

**Additional Topics:** Resources and Configuration

### advent_calendar_ho.gui.impl.lobby.feature.resources_balance_view.ViewComponent._getRoot

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "advent_calendar_ho.gui.impl.lobby.feature.resources_balance_view.ViewComponent"
}

**Additional Topics:** Resources and Configuration

### advent_calendar_ho.gui.impl.lobby.feature.resources_balance_view.ViewComponent._initChildren

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "advent_calendar_ho.gui.impl.lobby.feature.resources_balance_view.ViewComponent"
}

**Additional Topics:** Resources and Configuration

### advent_calendar_ho.gui.impl.lobby.feature.resources_balance_view.ViewComponent._onLoading

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, *args, **kwargs)

**Attributes and Metadata (JSON):**

{
  "owner_class": "advent_calendar_ho.gui.impl.lobby.feature.resources_balance_view.ViewComponent"
}

**Additional Topics:** Resources and Configuration

### advent_calendar_ho.gui.impl.lobby.feature.resources_balance_view.ViewComponent._prepareChild

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, uid, child)

**Attributes and Metadata (JSON):**

{
  "owner_class": "advent_calendar_ho.gui.impl.lobby.feature.resources_balance_view.ViewComponent"
}

**Additional Topics:** Resources and Configuration

### advent_calendar_ho.gui.impl.lobby.feature.resources_balance_view.ViewComponent._prepareChildren

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "advent_calendar_ho.gui.impl.lobby.feature.resources_balance_view.ViewComponent"
}

**Additional Topics:** Resources and Configuration

### advent_calendar_ho.gui.impl.lobby.feature.resources_balance_view.ViewComponent._registerChild

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, posId, child)

**Attributes and Metadata (JSON):**

{
  "owner_class": "advent_calendar_ho.gui.impl.lobby.feature.resources_balance_view.ViewComponent"
}

**Additional Topics:** Resources and Configuration

### advent_calendar_ho.gui.impl.lobby.feature.resources_balance_view.ViewComponent._removeChildren

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "advent_calendar_ho.gui.impl.lobby.feature.resources_balance_view.ViewComponent"
}

**Additional Topics:** Resources and Configuration

### advent_calendar_ho.gui.impl.lobby.feature.resources_balance_view.ViewComponent._setChild

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, posId, child)

**Attributes and Metadata (JSON):**

{
  "owner_class": "advent_calendar_ho.gui.impl.lobby.feature.resources_balance_view.ViewComponent"
}

**Additional Topics:** Resources and Configuration

### advent_calendar_ho.gui.impl.lobby.feature.resources_balance_view.ViewComponent._unregisterChild

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, uid, destroy)

**Attributes and Metadata (JSON):**

{
  "owner_class": "advent_calendar_ho.gui.impl.lobby.feature.resources_balance_view.ViewComponent"
}

**Additional Topics:** Resources and Configuration

### advent_calendar_ho.gui.impl.lobby.feature.resources_balance_view.ViewComponent.dependencies

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "advent_calendar_ho.gui.impl.lobby.feature.resources_balance_view.ViewComponent"
}

**Additional Topics:** Resources and Configuration

### advent_calendar_ho.gui.impl.lobby.feature.resources_balance_view.ViewComponent.dependents

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "advent_calendar_ho.gui.impl.lobby.feature.resources_balance_view.ViewComponent"
}

**Additional Topics:** Resources and Configuration

### advent_calendar_ho.gui.impl.lobby.feature.resources_balance_view.ViewComponent.getChildByPosId

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, posId)

**Attributes and Metadata (JSON):**

{
  "owner_class": "advent_calendar_ho.gui.impl.lobby.feature.resources_balance_view.ViewComponent"
}

**Additional Topics:** Resources and Configuration

### advent_calendar_ho.gui.impl.lobby.feature.resources_balance_view.ViewComponent.isEnabled

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "advent_calendar_ho.gui.impl.lobby.feature.resources_balance_view.ViewComponent"
}

**Additional Topics:** Resources and Configuration

### advent_calendar_ho.gui.impl.lobby.feature.resources_balance_view.ViewComponent.prepare

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "advent_calendar_ho.gui.impl.lobby.feature.resources_balance_view.ViewComponent"
}

**Additional Topics:** Resources and Configuration

### advent_calendar_ho.gui.impl.lobby.feature.resources_balance_view.ViewComponent.setEnabled

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, value)

**Attributes and Metadata (JSON):**

{
  "owner_class": "advent_calendar_ho.gui.impl.lobby.feature.resources_balance_view.ViewComponent"
}

**Additional Topics:** Resources and Configuration

### advent_calendar_ho.gui.impl.lobby.feature.resources_balance_view.WindowLayer

- Type: class
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "attribute_count": 19, 
  "attribute_names": [
    "CURSOR", 
    "FULLSCREEN_WINDOW", 
    "HIDDEN_SERVICE_LAYOUT", 
    "IME", 
    "MARKER", 
    "OVERLAY", 
    "ROOT", 
    "SERVICE_LAYOUT", 
    "SUB_VIEW", 
    "SYSTEM_MESSAGE", 
    "TOOLTIP", 
    "TOP_SUB_VIEW", 
    "TOP_WINDOW", 
    "UNDEFINED", 
    "VIEW", 
    "WAITING", 
    "WINDOW"
  ], 
  "bases": [
    "shared_utils.CONST_CONTAINER"
  ]
}

**Additional Topics:** Resources and Configuration

### advent_calendar_ho.gui.impl.lobby.feature.resources_balance_view.getCollectingCooldownTime

- Type: function
- Evidence Levels: CONFIRMED
- Signature: (*args, **kwargs)

**Attributes and Metadata (JSON):**

{
  "callable": true
}

**Additional Topics:** Resources and Configuration, Equipment and Consumables

### advent_calendar_ho.gui.impl.lobby.feature.resources_balance_view.getHOGeneralConfig

- Type: function
- Evidence Levels: CONFIRMED
- Signature: (*args, **kwargs)

**Attributes and Metadata (JSON):**

{
  "callable": true
}

**Additional Topics:** Resources and Configuration

### advent_calendar_ho.gui.impl.lobby.feature.resources_balance_view.isCollectingAvailable

- Type: function
- Evidence Levels: CONFIRMED
- Signature: (*args, **kwargs)

**Attributes and Metadata (JSON):**

{
  "callable": true
}

**Additional Topics:** Resources and Configuration, Equipment and Consumables

### advent_calendar_ho.gui.impl.lobby.feature.resources_balance_view.isExtraCollectingAvailable

- Type: function
- Evidence Levels: CONFIRMED
- Signature: (*args, **kwargs)

**Attributes and Metadata (JSON):**

{
  "callable": true
}

**Additional Topics:** Resources and Configuration, Equipment and Consumables

### advent_calendar_ho.gui.impl.lobby.feature.resources_balance_view.partial

- Type: class
- Evidence Levels: CONFIRMED

**Documentation:**

partial(func, *args, **keywords) - new function with partial application
    of the given arguments and keywords.

**Attributes and Metadata (JSON):**

{
  "attribute_count": 12, 
  "attribute_names": [
    "args", 
    "func", 
    "keywords"
  ], 
  "bases": [
    "__builtin__.object"
  ]
}

**Additional Topics:** Resources and Configuration, Equipment and Consumables

### advent_calendar_ho.gui.impl.lobby.feature.resources_balance_view.replaceNoneKwargsModel

- Type: function
- Evidence Levels: CONFIRMED
- Signature: (func)

**Attributes and Metadata (JSON):**

{
  "callable": true
}

**Additional Topics:** Resources and Configuration, Battle Modes and Scenarios, Equipment and Consumables

### advent_calendar_ho.gui.impl.lobby.feature.resources_balance_view.showResourcesConvertDialog

- Type: function
- Evidence Levels: CONFIRMED
- Signature: (*args, **kwargs)

**Attributes and Metadata (JSON):**

{
  "callable": true
}

**Additional Topics:** Resources and Configuration

## Relationships

- advent_calendar_ho.gui.impl.lobby.feature.resources_balance_view.partial - **INHERITS** -> __builtin__.object (Runtime class __bases__)
- advent_calendar_ho.gui.impl.lobby.feature.resources_balance_view.SimpleNotifier - **INHERITS** -> gui.shared.utils.scheduled_notifications._Notifier (Runtime class __bases__)
- advent_calendar_ho.gui.impl.lobby.feature.resources_balance_view.SimpleNotifier - **DECLARES_METHOD** -> advent_calendar_ho.gui.impl.lobby.feature.resources_balance_view.SimpleNotifier._getNextNotificationDelta (Runtime class dictionary)
- advent_calendar_ho.gui.impl.lobby.feature.resources_balance_view - **IMPORTS** -> helpers.time_utils (Runtime module namespace reference)
- advent_calendar_ho.gui.impl.lobby.feature.resources_balance_view.CollectState - **INHERITS** -> enum.Enum (Runtime class __bases__)
- advent_calendar_ho.gui.impl.lobby.feature.resources_balance_view.CollectState - **DECLARES_METHOD** -> advent_calendar_ho.gui.impl.lobby.feature.resources_balance_view.CollectState._member_type_ (Runtime class dictionary)
- advent_calendar_ho.gui.impl.lobby.feature.resources_balance_view.ViewComponent - **INHERITS** -> gui.impl.pub.view_impl.ViewImpl (Runtime class __bases__)
- advent_calendar_ho.gui.impl.lobby.feature.resources_balance_view.ViewComponent - **DECLARES_METHOD** -> advent_calendar_ho.gui.impl.lobby.feature.resources_balance_view.ViewComponent.setEnabled (Runtime class dictionary)
- advent_calendar_ho.gui.impl.lobby.feature.resources_balance_view.ViewComponent - **DECLARES_METHOD** -> advent_calendar_ho.gui.impl.lobby.feature.resources_balance_view.ViewComponent._ViewComponent__constructChildFromFactory (Runtime class dictionary)
- advent_calendar_ho.gui.impl.lobby.feature.resources_balance_view.ViewComponent - **DECLARES_METHOD** -> advent_calendar_ho.gui.impl.lobby.feature.resources_balance_view.ViewComponent._finalize (Runtime class dictionary)
- advent_calendar_ho.gui.impl.lobby.feature.resources_balance_view.ViewComponent - **DECLARES_METHOD** -> advent_calendar_ho.gui.impl.lobby.feature.resources_balance_view.ViewComponent._initChildren (Runtime class dictionary)
- advent_calendar_ho.gui.impl.lobby.feature.resources_balance_view.ViewComponent - **DECLARES_METHOD** -> advent_calendar_ho.gui.impl.lobby.feature.resources_balance_view.ViewComponent._prepareChild (Runtime class dictionary)
- advent_calendar_ho.gui.impl.lobby.feature.resources_balance_view.ViewComponent - **DECLARES_PROPERTY** -> advent_calendar_ho.gui.impl.lobby.feature.resources_balance_view.ViewComponent.dependencies (Runtime property descriptor)
- advent_calendar_ho.gui.impl.lobby.feature.resources_balance_view.ViewComponent - **DECLARES_METHOD** -> advent_calendar_ho.gui.impl.lobby.feature.resources_balance_view.ViewComponent.getChildByPosId (Runtime class dictionary)
- advent_calendar_ho.gui.impl.lobby.feature.resources_balance_view.ViewComponent - **DECLARES_METHOD** -> advent_calendar_ho.gui.impl.lobby.feature.resources_balance_view.ViewComponent._setChild (Runtime class dictionary)
- advent_calendar_ho.gui.impl.lobby.feature.resources_balance_view.ViewComponent - **DECLARES_METHOD** -> advent_calendar_ho.gui.impl.lobby.feature.resources_balance_view.ViewComponent._registerChild (Runtime class dictionary)
- advent_calendar_ho.gui.impl.lobby.feature.resources_balance_view.ViewComponent - **DECLARES_METHOD** -> advent_calendar_ho.gui.impl.lobby.feature.resources_balance_view.ViewComponent._constructChild (Runtime class dictionary)
- advent_calendar_ho.gui.impl.lobby.feature.resources_balance_view.ViewComponent - **DECLARES_METHOD** -> advent_calendar_ho.gui.impl.lobby.feature.resources_balance_view.ViewComponent.prepare (Runtime class dictionary)
- advent_calendar_ho.gui.impl.lobby.feature.resources_balance_view.ViewComponent - **DECLARES_METHOD** -> advent_calendar_ho.gui.impl.lobby.feature.resources_balance_view.ViewComponent._onLoading (Runtime class dictionary)
- advent_calendar_ho.gui.impl.lobby.feature.resources_balance_view.ViewComponent - **DECLARES_METHOD** -> advent_calendar_ho.gui.impl.lobby.feature.resources_balance_view.ViewComponent._prepareChildren (Runtime class dictionary)
- advent_calendar_ho.gui.impl.lobby.feature.resources_balance_view.ViewComponent - **DECLARES_METHOD** -> advent_calendar_ho.gui.impl.lobby.feature.resources_balance_view.ViewComponent._removeChildren (Runtime class dictionary)
- advent_calendar_ho.gui.impl.lobby.feature.resources_balance_view.ViewComponent - **DECLARES_METHOD** -> advent_calendar_ho.gui.impl.lobby.feature.resources_balance_view.ViewComponent._getChildComponents (Runtime class dictionary)
- advent_calendar_ho.gui.impl.lobby.feature.resources_balance_view.ViewComponent - **DECLARES_METHOD** -> advent_calendar_ho.gui.impl.lobby.feature.resources_balance_view.ViewComponent._unregisterChild (Runtime class dictionary)
- advent_calendar_ho.gui.impl.lobby.feature.resources_balance_view.ViewComponent - **DECLARES_METHOD** -> advent_calendar_ho.gui.impl.lobby.feature.resources_balance_view.ViewComponent._getRoot (Runtime class dictionary)
- advent_calendar_ho.gui.impl.lobby.feature.resources_balance_view.ViewComponent - **DECLARES_PROPERTY** -> advent_calendar_ho.gui.impl.lobby.feature.resources_balance_view.ViewComponent.dependents (Runtime property descriptor)
- advent_calendar_ho.gui.impl.lobby.feature.resources_balance_view.ViewComponent - **DECLARES_METHOD** -> advent_calendar_ho.gui.impl.lobby.feature.resources_balance_view.ViewComponent._getChild (Runtime class dictionary)
- advent_calendar_ho.gui.impl.lobby.feature.resources_balance_view.ViewComponent - **DECLARES_METHOD** -> advent_calendar_ho.gui.impl.lobby.feature.resources_balance_view.ViewComponent.isEnabled (Runtime class dictionary)
- advent_calendar_ho.gui.impl.lobby.feature.resources_balance_view.ViewComponent - **DECLARES_METHOD** -> advent_calendar_ho.gui.impl.lobby.feature.resources_balance_view.ViewComponent._ViewComponent__onChildEnabledChanged (Runtime class dictionary)
- advent_calendar_ho.gui.impl.lobby.feature.resources_balance_view.NyResourceCollectorTooltip - **INHERITS** -> gui.impl.pub.view_impl.ViewImpl (Runtime class __bases__)
- advent_calendar_ho.gui.impl.lobby.feature.resources_balance_view.NyResourceCollectorTooltip - **DECLARES_METHOD** -> advent_calendar_ho.gui.impl.lobby.feature.resources_balance_view.NyResourceCollectorTooltip._onLoading (Runtime class dictionary)
- advent_calendar_ho.gui.impl.lobby.feature.resources_balance_view.NyResourceCollectorTooltip - **DECLARES_PROPERTY** -> advent_calendar_ho.gui.impl.lobby.feature.resources_balance_view.NyResourceCollectorTooltip.viewModel (Runtime property descriptor)
- advent_calendar_ho.gui.impl.lobby.feature.resources_balance_view.ConvertResourcesProcessor - **INHERITS** -> gui.shared.gui_items.processors.Processor (Runtime class __bases__)
- advent_calendar_ho.gui.impl.lobby.feature.resources_balance_view.ConvertResourcesProcessor - **DECLARES_METHOD** -> advent_calendar_ho.gui.impl.lobby.feature.resources_balance_view.ConvertResourcesProcessor._successHandler (Runtime class dictionary)
- advent_calendar_ho.gui.impl.lobby.feature.resources_balance_view.ConvertResourcesProcessor - **DECLARES_METHOD** -> advent_calendar_ho.gui.impl.lobby.feature.resources_balance_view.ConvertResourcesProcessor._request (Runtime class dictionary)
- advent_calendar_ho.gui.impl.lobby.feature.resources_balance_view.ConvertResourcesProcessor - **DECLARES_METHOD** -> advent_calendar_ho.gui.impl.lobby.feature.resources_balance_view.ConvertResourcesProcessor._errorHandler (Runtime class dictionary)
- advent_calendar_ho.gui.impl.lobby.feature.resources_balance_view.HoResourcesBalanceModel - **INHERITS** -> frameworks.wulf.view.view_model.ViewModel (Runtime class __bases__)
- advent_calendar_ho.gui.impl.lobby.feature.resources_balance_view.HoResourcesBalanceModel - **DECLARES_METHOD** -> advent_calendar_ho.gui.impl.lobby.feature.resources_balance_view.HoResourcesBalanceModel.getResourcesType (Runtime class dictionary)
- advent_calendar_ho.gui.impl.lobby.feature.resources_balance_view.HoResourcesBalanceModel - **DECLARES_METHOD** -> advent_calendar_ho.gui.impl.lobby.feature.resources_balance_view.HoResourcesBalanceModel.getIsFriendHangar (Runtime class dictionary)
- advent_calendar_ho.gui.impl.lobby.feature.resources_balance_view.HoResourcesBalanceModel - **DECLARES_METHOD** -> advent_calendar_ho.gui.impl.lobby.feature.resources_balance_view.HoResourcesBalanceModel.getCollectState (Runtime class dictionary)
- advent_calendar_ho.gui.impl.lobby.feature.resources_balance_view.HoResourcesBalanceModel - **DECLARES_METHOD** -> advent_calendar_ho.gui.impl.lobby.feature.resources_balance_view.HoResourcesBalanceModel.setCollectState (Runtime class dictionary)
- advent_calendar_ho.gui.impl.lobby.feature.resources_balance_view.HoResourcesBalanceModel - **DECLARES_METHOD** -> advent_calendar_ho.gui.impl.lobby.feature.resources_balance_view.HoResourcesBalanceModel.setCollectCooldown (Runtime class dictionary)
- advent_calendar_ho.gui.impl.lobby.feature.resources_balance_view.HoResourcesBalanceModel - **DECLARES_METHOD** -> advent_calendar_ho.gui.impl.lobby.feature.resources_balance_view.HoResourcesBalanceModel.setResources (Runtime class dictionary)
- advent_calendar_ho.gui.impl.lobby.feature.resources_balance_view.HoResourcesBalanceModel - **DECLARES_METHOD** -> advent_calendar_ho.gui.impl.lobby.feature.resources_balance_view.HoResourcesBalanceModel.getCollectCooldown (Runtime class dictionary)
- advent_calendar_ho.gui.impl.lobby.feature.resources_balance_view.HoResourcesBalanceModel - **DECLARES_METHOD** -> advent_calendar_ho.gui.impl.lobby.feature.resources_balance_view.HoResourcesBalanceModel.setIsWalletAvailable (Runtime class dictionary)
- advent_calendar_ho.gui.impl.lobby.feature.resources_balance_view.HoResourcesBalanceModel - **DECLARES_METHOD** -> advent_calendar_ho.gui.impl.lobby.feature.resources_balance_view.HoResourcesBalanceModel.getIsResourcesTabOpen (Runtime class dictionary)
- advent_calendar_ho.gui.impl.lobby.feature.resources_balance_view.HoResourcesBalanceModel - **DECLARES_METHOD** -> advent_calendar_ho.gui.impl.lobby.feature.resources_balance_view.HoResourcesBalanceModel.setIsFriendHangar (Runtime class dictionary)
- advent_calendar_ho.gui.impl.lobby.feature.resources_balance_view.HoResourcesBalanceModel - **DECLARES_METHOD** -> advent_calendar_ho.gui.impl.lobby.feature.resources_balance_view.HoResourcesBalanceModel._initialize (Runtime class dictionary)
- advent_calendar_ho.gui.impl.lobby.feature.resources_balance_view.HoResourcesBalanceModel - **DECLARES_METHOD** -> advent_calendar_ho.gui.impl.lobby.feature.resources_balance_view.HoResourcesBalanceModel.getIsWalletAvailable (Runtime class dictionary)
- advent_calendar_ho.gui.impl.lobby.feature.resources_balance_view.HoResourcesBalanceModel - **DECLARES_METHOD** -> advent_calendar_ho.gui.impl.lobby.feature.resources_balance_view.HoResourcesBalanceModel.getIsHintVisible (Runtime class dictionary)
- advent_calendar_ho.gui.impl.lobby.feature.resources_balance_view.HoResourcesBalanceModel - **DECLARES_METHOD** -> advent_calendar_ho.gui.impl.lobby.feature.resources_balance_view.HoResourcesBalanceModel.setIsResourcesTabOpen (Runtime class dictionary)
- advent_calendar_ho.gui.impl.lobby.feature.resources_balance_view.HoResourcesBalanceModel - **DECLARES_METHOD** -> advent_calendar_ho.gui.impl.lobby.feature.resources_balance_view.HoResourcesBalanceModel.setIsHintVisible (Runtime class dictionary)
- advent_calendar_ho.gui.impl.lobby.feature.resources_balance_view.HoResourcesBalanceModel - **DECLARES_METHOD** -> advent_calendar_ho.gui.impl.lobby.feature.resources_balance_view.HoResourcesBalanceModel.getResources (Runtime class dictionary)
- advent_calendar_ho.gui.impl.lobby.feature.resources_balance_view - **IMPORTS** -> helpers.dependency (Runtime module namespace reference)
- advent_calendar_ho.gui.impl.lobby.feature.resources_balance_view.WindowLayer - **INHERITS** -> shared_utils.CONST_CONTAINER (Runtime class __bases__)
- advent_calendar_ho.gui.impl.lobby.feature.resources_balance_view.ResourceTooltip - **INHERITS** -> gui.impl.pub.view_impl.ViewImpl (Runtime class __bases__)
- advent_calendar_ho.gui.impl.lobby.feature.resources_balance_view.ResourceTooltip - **DECLARES_METHOD** -> advent_calendar_ho.gui.impl.lobby.feature.resources_balance_view.ResourceTooltip._onLoading (Runtime class dictionary)
- advent_calendar_ho.gui.impl.lobby.feature.resources_balance_view.ResourceTooltip - **DECLARES_PROPERTY** -> advent_calendar_ho.gui.impl.lobby.feature.resources_balance_view.ResourceTooltip.viewModel (Runtime property descriptor)
- advent_calendar_ho.gui.impl.lobby.feature.resources_balance_view.IHolidayOpsController - **INHERITS** -> skeletons.gui.game_control.IFestivityController (Runtime class __bases__)
- advent_calendar_ho.gui.impl.lobby.feature.resources_balance_view.IHolidayOpsController - **DECLARES_METHOD** -> advent_calendar_ho.gui.impl.lobby.feature.resources_balance_view.IHolidayOpsController.setLastViewedTab (Runtime class dictionary)
- advent_calendar_ho.gui.impl.lobby.feature.resources_balance_view.IHolidayOpsController - **DECLARES_METHOD** -> advent_calendar_ho.gui.impl.lobby.feature.resources_balance_view.IHolidayOpsController.setWidgetLevelUpAnimationEnd (Runtime class dictionary)
- advent_calendar_ho.gui.impl.lobby.feature.resources_balance_view.IHolidayOpsController - **DECLARES_PROPERTY** -> advent_calendar_ho.gui.impl.lobby.feature.resources_balance_view.IHolidayOpsController.customizationObjects (Runtime property descriptor)
- advent_calendar_ho.gui.impl.lobby.feature.resources_balance_view.IHolidayOpsController - **DECLARES_METHOD** -> advent_calendar_ho.gui.impl.lobby.feature.resources_balance_view.IHolidayOpsController.isSacksMarkerShown (Runtime class dictionary)
- advent_calendar_ho.gui.impl.lobby.feature.resources_balance_view.IHolidayOpsController - **DECLARES_METHOD** -> advent_calendar_ho.gui.impl.lobby.feature.resources_balance_view.IHolidayOpsController.sendSeenToys (Runtime class dictionary)
- advent_calendar_ho.gui.impl.lobby.feature.resources_balance_view.IHolidayOpsController - **DECLARES_METHOD** -> advent_calendar_ho.gui.impl.lobby.feature.resources_balance_view.IHolidayOpsController.isEnabled (Runtime class dictionary)
- advent_calendar_ho.gui.impl.lobby.feature.resources_balance_view.IHolidayOpsController - **DECLARES_METHOD** -> advent_calendar_ho.gui.impl.lobby.feature.resources_balance_view.IHolidayOpsController.isSuspended (Runtime class dictionary)
- advent_calendar_ho.gui.impl.lobby.feature.resources_balance_view.IHolidayOpsController - **DECLARES_METHOD** -> advent_calendar_ho.gui.impl.lobby.feature.resources_balance_view.IHolidayOpsController.setCustomizationObjectLevelUp (Runtime class dictionary)
- advent_calendar_ho.gui.impl.lobby.feature.resources_balance_view.IHolidayOpsController - **DECLARES_METHOD** -> advent_calendar_ho.gui.impl.lobby.feature.resources_balance_view.IHolidayOpsController.getSlotDescrs (Runtime class dictionary)
- advent_calendar_ho.gui.impl.lobby.feature.resources_balance_view.IHolidayOpsController - **DECLARES_METHOD** -> advent_calendar_ho.gui.impl.lobby.feature.resources_balance_view.IHolidayOpsController.getHangToyEffectEnabled (Runtime class dictionary)
- advent_calendar_ho.gui.impl.lobby.feature.resources_balance_view.IHolidayOpsController - **DECLARES_PROPERTY** -> advent_calendar_ho.gui.impl.lobby.feature.resources_balance_view.IHolidayOpsController.resourceCollecting (Runtime property descriptor)
- advent_calendar_ho.gui.impl.lobby.feature.resources_balance_view.IHolidayOpsController - **DECLARES_METHOD** -> advent_calendar_ho.gui.impl.lobby.feature.resources_balance_view.IHolidayOpsController.setPiggyTokensCount (Runtime class dictionary)
- advent_calendar_ho.gui.impl.lobby.feature.resources_balance_view.IHolidayOpsController - **DECLARES_METHOD** -> advent_calendar_ho.gui.impl.lobby.feature.resources_balance_view.IHolidayOpsController.isRestoringSlots (Runtime class dictionary)
- advent_calendar_ho.gui.impl.lobby.feature.resources_balance_view.IHolidayOpsController - **DECLARES_METHOD** -> advent_calendar_ho.gui.impl.lobby.feature.resources_balance_view.IHolidayOpsController.showStateMessage (Runtime class dictionary)
- advent_calendar_ho.gui.impl.lobby.feature.resources_balance_view.IHolidayOpsController - **DECLARES_METHOD** -> advent_calendar_ho.gui.impl.lobby.feature.resources_balance_view.IHolidayOpsController.getFirstNonReceivedMarketPlaceCollectionData (Runtime class dictionary)
- advent_calendar_ho.gui.impl.lobby.feature.resources_balance_view.IHolidayOpsController - **DECLARES_METHOD** -> advent_calendar_ho.gui.impl.lobby.feature.resources_balance_view.IHolidayOpsController.getHangarEdgeColor (Runtime class dictionary)
- advent_calendar_ho.gui.impl.lobby.feature.resources_balance_view.IHolidayOpsController - **DECLARES_PROPERTY** -> advent_calendar_ho.gui.impl.lobby.feature.resources_balance_view.IHolidayOpsController.sacksHelper (Runtime property descriptor)
- advent_calendar_ho.gui.impl.lobby.feature.resources_balance_view.IHolidayOpsController - **DECLARES_METHOD** -> advent_calendar_ho.gui.impl.lobby.feature.resources_balance_view.IHolidayOpsController.setFriendsResourcesFinishVisited (Runtime class dictionary)
- advent_calendar_ho.gui.impl.lobby.feature.resources_balance_view.IHolidayOpsController - **DECLARES_METHOD** -> advent_calendar_ho.gui.impl.lobby.feature.resources_balance_view.IHolidayOpsController.checkForNewToys (Runtime class dictionary)
- advent_calendar_ho.gui.impl.lobby.feature.resources_balance_view.IHolidayOpsController - **DECLARES_METHOD** -> advent_calendar_ho.gui.impl.lobby.feature.resources_balance_view.IHolidayOpsController.getAllCollectedToysId (Runtime class dictionary)
- advent_calendar_ho.gui.impl.lobby.feature.resources_balance_view.IHolidayOpsController - **DECLARES_METHOD** -> advent_calendar_ho.gui.impl.lobby.feature.resources_balance_view.IHolidayOpsController.getToyDescr (Runtime class dictionary)
- advent_calendar_ho.gui.impl.lobby.feature.resources_balance_view.IHolidayOpsController - **DECLARES_METHOD** -> advent_calendar_ho.gui.impl.lobby.feature.resources_balance_view.IHolidayOpsController.getNumberOfSlotsByType (Runtime class dictionary)
- advent_calendar_ho.gui.impl.lobby.feature.resources_balance_view.IHolidayOpsController - **DECLARES_METHOD** -> advent_calendar_ho.gui.impl.lobby.feature.resources_balance_view.IHolidayOpsController.setIsPiggyOpenAnimationTriggered (Runtime class dictionary)
- advent_calendar_ho.gui.impl.lobby.feature.resources_balance_view.IHolidayOpsController - **DECLARES_METHOD** -> advent_calendar_ho.gui.impl.lobby.feature.resources_balance_view.IHolidayOpsController.setResourceTypeFrom (Runtime class dictionary)
- advent_calendar_ho.gui.impl.lobby.feature.resources_balance_view.IHolidayOpsController - **DECLARES_METHOD** -> advent_calendar_ho.gui.impl.lobby.feature.resources_balance_view.IHolidayOpsController.setIsResourcesFinishVisited (Runtime class dictionary)
- advent_calendar_ho.gui.impl.lobby.feature.resources_balance_view.IHolidayOpsController - **DECLARES_METHOD** -> advent_calendar_ho.gui.impl.lobby.feature.resources_balance_view.IHolidayOpsController.chooseXPBonus (Runtime class dictionary)
- advent_calendar_ho.gui.impl.lobby.feature.resources_balance_view.IHolidayOpsController - **DECLARES_METHOD** -> advent_calendar_ho.gui.impl.lobby.feature.resources_balance_view.IHolidayOpsController.getInstalledToyInSlot (Runtime class dictionary)
- advent_calendar_ho.gui.impl.lobby.feature.resources_balance_view.IHolidayOpsController - **DECLARES_METHOD** -> advent_calendar_ho.gui.impl.lobby.feature.resources_balance_view.IHolidayOpsController.getResourceTypeFrom (Runtime class dictionary)
- advent_calendar_ho.gui.impl.lobby.feature.resources_balance_view.IHolidayOpsController - **DECLARES_METHOD** -> advent_calendar_ho.gui.impl.lobby.feature.resources_balance_view.IHolidayOpsController.setSomethingVisited (Runtime class dictionary)
- advent_calendar_ho.gui.impl.lobby.feature.resources_balance_view.IHolidayOpsController - **DECLARES_METHOD** -> advent_calendar_ho.gui.impl.lobby.feature.resources_balance_view.IHolidayOpsController.isMaxAtmosphereLevel (Runtime class dictionary)
- advent_calendar_ho.gui.impl.lobby.feature.resources_balance_view.IHolidayOpsController - **DECLARES_METHOD** -> advent_calendar_ho.gui.impl.lobby.feature.resources_balance_view.IHolidayOpsController.getTokenCount (Runtime class dictionary)
- advent_calendar_ho.gui.impl.lobby.feature.resources_balance_view.IHolidayOpsController - **DECLARES_METHOD** -> advent_calendar_ho.gui.impl.lobby.feature.resources_balance_view.IHolidayOpsController.setHangToyEffectEnabled (Runtime class dictionary)
- advent_calendar_ho.gui.impl.lobby.feature.resources_balance_view.IHolidayOpsController - **DECLARES_METHOD** -> advent_calendar_ho.gui.impl.lobby.feature.resources_balance_view.IHolidayOpsController.getEnvironmentState (Runtime class dictionary)
- advent_calendar_ho.gui.impl.lobby.feature.resources_balance_view.IHolidayOpsController - **DECLARES_METHOD** -> advent_calendar_ho.gui.impl.lobby.feature.resources_balance_view.IHolidayOpsController.getResourceTypeTo (Runtime class dictionary)
- advent_calendar_ho.gui.impl.lobby.feature.resources_balance_view.IHolidayOpsController - **DECLARES_PROPERTY** -> advent_calendar_ho.gui.impl.lobby.feature.resources_balance_view.IHolidayOpsController.surpriseBannerHelper (Runtime property descriptor)
- advent_calendar_ho.gui.impl.lobby.feature.resources_balance_view.IHolidayOpsController - **DECLARES_PROPERTY** -> advent_calendar_ho.gui.impl.lobby.feature.resources_balance_view.IHolidayOpsController.serverSettings (Runtime property descriptor)
- advent_calendar_ho.gui.impl.lobby.feature.resources_balance_view.IHolidayOpsController - **DECLARES_METHOD** -> advent_calendar_ho.gui.impl.lobby.feature.resources_balance_view.IHolidayOpsController.getHangarNameMask (Runtime class dictionary)
- advent_calendar_ho.gui.impl.lobby.feature.resources_balance_view.IHolidayOpsController - **DECLARES_METHOD** -> advent_calendar_ho.gui.impl.lobby.feature.resources_balance_view.IHolidayOpsController.getLevel (Runtime class dictionary)
- advent_calendar_ho.gui.impl.lobby.feature.resources_balance_view.IHolidayOpsController - **DECLARES_METHOD** -> advent_calendar_ho.gui.impl.lobby.feature.resources_balance_view.IHolidayOpsController.setIsSacksMarker (Runtime class dictionary)
- advent_calendar_ho.gui.impl.lobby.feature.resources_balance_view.IHolidayOpsController - **DECLARES_METHOD** -> advent_calendar_ho.gui.impl.lobby.feature.resources_balance_view.IHolidayOpsController.isFinished (Runtime class dictionary)
- advent_calendar_ho.gui.impl.lobby.feature.resources_balance_view.IHolidayOpsController - **DECLARES_METHOD** -> advent_calendar_ho.gui.impl.lobby.feature.resources_balance_view.IHolidayOpsController.getIsResourcesFinishVisited (Runtime class dictionary)
- advent_calendar_ho.gui.impl.lobby.feature.resources_balance_view.IHolidayOpsController - **DECLARES_PROPERTY** -> advent_calendar_ho.gui.impl.lobby.feature.resources_balance_view.IHolidayOpsController.currencies (Runtime property descriptor)
- advent_calendar_ho.gui.impl.lobby.feature.resources_balance_view.IHolidayOpsController - **DECLARES_METHOD** -> advent_calendar_ho.gui.impl.lobby.feature.resources_balance_view.IHolidayOpsController.getToysBySlot (Runtime class dictionary)
- advent_calendar_ho.gui.impl.lobby.feature.resources_balance_view.IHolidayOpsController - **DECLARES_METHOD** -> advent_calendar_ho.gui.impl.lobby.feature.resources_balance_view.IHolidayOpsController.isSackOwnerTokenReceived (Runtime class dictionary)
- advent_calendar_ho.gui.impl.lobby.feature.resources_balance_view.IHolidayOpsController - **DECLARES_METHOD** -> advent_calendar_ho.gui.impl.lobby.feature.resources_balance_view.IHolidayOpsController.checkForNewToysByType (Runtime class dictionary)
- advent_calendar_ho.gui.impl.lobby.feature.resources_balance_view.IHolidayOpsController - **DECLARES_METHOD** -> advent_calendar_ho.gui.impl.lobby.feature.resources_balance_view.IHolidayOpsController.prepareNotifications (Runtime class dictionary)
- advent_calendar_ho.gui.impl.lobby.feature.resources_balance_view.IHolidayOpsController - **DECLARES_METHOD** -> advent_calendar_ho.gui.impl.lobby.feature.resources_balance_view.IHolidayOpsController.isTokenReceived (Runtime class dictionary)
- advent_calendar_ho.gui.impl.lobby.feature.resources_balance_view.IHolidayOpsController - **DECLARES_METHOD** -> advent_calendar_ho.gui.impl.lobby.feature.resources_balance_view.IHolidayOpsController.isDogObtainTokenReceived (Runtime class dictionary)
- advent_calendar_ho.gui.impl.lobby.feature.resources_balance_view.IHolidayOpsController - **DECLARES_PROPERTY** -> advent_calendar_ho.gui.impl.lobby.feature.resources_balance_view.IHolidayOpsController.requester (Runtime property descriptor)
- advent_calendar_ho.gui.impl.lobby.feature.resources_balance_view.IHolidayOpsController - **DECLARES_METHOD** -> advent_calendar_ho.gui.impl.lobby.feature.resources_balance_view.IHolidayOpsController.convertResources (Runtime class dictionary)
- advent_calendar_ho.gui.impl.lobby.feature.resources_balance_view.IHolidayOpsController - **DECLARES_METHOD** -> advent_calendar_ho.gui.impl.lobby.feature.resources_balance_view.IHolidayOpsController.getLastViewedTab (Runtime class dictionary)
- advent_calendar_ho.gui.impl.lobby.feature.resources_balance_view.IHolidayOpsController - **DECLARES_METHOD** -> advent_calendar_ho.gui.impl.lobby.feature.resources_balance_view.IHolidayOpsController.hangToy (Runtime class dictionary)
- advent_calendar_ho.gui.impl.lobby.feature.resources_balance_view.IHolidayOpsController - **DECLARES_METHOD** -> advent_calendar_ho.gui.impl.lobby.feature.resources_balance_view.IHolidayOpsController.getPiggyTokensCount (Runtime class dictionary)
- advent_calendar_ho.gui.impl.lobby.feature.resources_balance_view.IHolidayOpsController - **DECLARES_METHOD** -> advent_calendar_ho.gui.impl.lobby.feature.resources_balance_view.IHolidayOpsController.getFriendsResourcesFinishVisited (Runtime class dictionary)
- advent_calendar_ho.gui.impl.lobby.feature.resources_balance_view.IHolidayOpsController - **DECLARES_METHOD** -> advent_calendar_ho.gui.impl.lobby.feature.resources_balance_view.IHolidayOpsController.getIsPiggyOpenAnimationTriggered (Runtime class dictionary)
- advent_calendar_ho.gui.impl.lobby.feature.resources_balance_view.IHolidayOpsController - **DECLARES_METHOD** -> advent_calendar_ho.gui.impl.lobby.feature.resources_balance_view.IHolidayOpsController.setResourceTypeTo (Runtime class dictionary)
- advent_calendar_ho.gui.impl.lobby.feature.resources_balance_view.IHolidayOpsController - **DECLARES_METHOD** -> advent_calendar_ho.gui.impl.lobby.feature.resources_balance_view.IHolidayOpsController.checkForNewToysInSlot (Runtime class dictionary)
- advent_calendar_ho.gui.impl.lobby.feature.resources_balance_view.ResourcesConvertPopover - **INHERITS** -> holiday_ops.gui.impl.lobby.popovers.ho_resources_convert_popover.HOResourcesConvertPopover (Runtime class __bases__)
- advent_calendar_ho.gui.impl.lobby.feature.resources_balance_view.ResourcesConvertPopover - **DECLARES_PROPERTY** -> advent_calendar_ho.gui.impl.lobby.feature.resources_balance_view.ResourcesConvertPopover._ResourcesConvertPopover__getConfirmator (Runtime property descriptor)
- advent_calendar_ho.gui.impl.lobby.feature.resources_balance_view.ResourcesConvertPopover - **DECLARES_METHOD** -> advent_calendar_ho.gui.impl.lobby.feature.resources_balance_view.ResourcesConvertPopover._convert (Runtime class dictionary)
- advent_calendar_ho.gui.impl.lobby.feature.resources_balance_view.ResourcesConvertPopover - **DECLARES_METHOD** -> advent_calendar_ho.gui.impl.lobby.feature.resources_balance_view.ResourcesConvertPopover._onGoToRewardKits (Runtime class dictionary)
- advent_calendar_ho.gui.impl.lobby.feature.resources_balance_view.ResourcesConvertPopover - **DECLARES_METHOD** -> advent_calendar_ho.gui.impl.lobby.feature.resources_balance_view.ResourcesConvertPopover._onGoToQuests (Runtime class dictionary)
- advent_calendar_ho.gui.impl.lobby.feature.resources_balance_view.HoResourceModel - **INHERITS** -> frameworks.wulf.view.view_model.ViewModel (Runtime class __bases__)
- advent_calendar_ho.gui.impl.lobby.feature.resources_balance_view.HoResourceModel - **DECLARES_METHOD** -> advent_calendar_ho.gui.impl.lobby.feature.resources_balance_view.HoResourceModel.setValue (Runtime class dictionary)
- advent_calendar_ho.gui.impl.lobby.feature.resources_balance_view.HoResourceModel - **DECLARES_METHOD** -> advent_calendar_ho.gui.impl.lobby.feature.resources_balance_view.HoResourceModel._initialize (Runtime class dictionary)
- advent_calendar_ho.gui.impl.lobby.feature.resources_balance_view.HoResourceModel - **DECLARES_METHOD** -> advent_calendar_ho.gui.impl.lobby.feature.resources_balance_view.HoResourceModel.getType (Runtime class dictionary)
- advent_calendar_ho.gui.impl.lobby.feature.resources_balance_view.HoResourceModel - **DECLARES_METHOD** -> advent_calendar_ho.gui.impl.lobby.feature.resources_balance_view.HoResourceModel.getValue (Runtime class dictionary)
- advent_calendar_ho.gui.impl.lobby.feature.resources_balance_view.HoResourceModel - **DECLARES_METHOD** -> advent_calendar_ho.gui.impl.lobby.feature.resources_balance_view.HoResourceModel.setType (Runtime class dictionary)
- advent_calendar_ho.gui.impl.lobby.feature.resources_balance_view.HOResourcesConvertPopover - **INHERITS** -> gui.impl.pub.view_impl.PopOverViewImpl (Runtime class __bases__)
- advent_calendar_ho.gui.impl.lobby.feature.resources_balance_view.HOResourcesConvertPopover - **DECLARES_METHOD** -> advent_calendar_ho.gui.impl.lobby.feature.resources_balance_view.HOResourcesConvertPopover._finalize (Runtime class dictionary)
- advent_calendar_ho.gui.impl.lobby.feature.resources_balance_view.HOResourcesConvertPopover - **DECLARES_METHOD** -> advent_calendar_ho.gui.impl.lobby.feature.resources_balance_view.HOResourcesConvertPopover._HOResourcesConvertPopover__checkConvertResult (Runtime class dictionary)
- advent_calendar_ho.gui.impl.lobby.feature.resources_balance_view.HOResourcesConvertPopover - **DECLARES_METHOD** -> advent_calendar_ho.gui.impl.lobby.feature.resources_balance_view.HOResourcesConvertPopover._HOResourcesConvertPopover__updateAvailableResources (Runtime class dictionary)
- advent_calendar_ho.gui.impl.lobby.feature.resources_balance_view.HOResourcesConvertPopover - **DECLARES_METHOD** -> advent_calendar_ho.gui.impl.lobby.feature.resources_balance_view.HOResourcesConvertPopover._HOResourcesConvertPopover__onConvertClick (Runtime class dictionary)
- advent_calendar_ho.gui.impl.lobby.feature.resources_balance_view.HOResourcesConvertPopover - **DECLARES_PROPERTY** -> advent_calendar_ho.gui.impl.lobby.feature.resources_balance_view.HOResourcesConvertPopover.viewModel (Runtime property descriptor)
- advent_calendar_ho.gui.impl.lobby.feature.resources_balance_view.HOResourcesConvertPopover - **DECLARES_METHOD** -> advent_calendar_ho.gui.impl.lobby.feature.resources_balance_view.HOResourcesConvertPopover._onGoToRewardKits (Runtime class dictionary)
- advent_calendar_ho.gui.impl.lobby.feature.resources_balance_view.HOResourcesConvertPopover - **DECLARES_METHOD** -> advent_calendar_ho.gui.impl.lobby.feature.resources_balance_view.HOResourcesConvertPopover._getEvents (Runtime class dictionary)
- advent_calendar_ho.gui.impl.lobby.feature.resources_balance_view.HOResourcesConvertPopover - **DECLARES_METHOD** -> advent_calendar_ho.gui.impl.lobby.feature.resources_balance_view.HOResourcesConvertPopover._onGoToQuests (Runtime class dictionary)
- advent_calendar_ho.gui.impl.lobby.feature.resources_balance_view.HOResourcesConvertPopover - **DECLARES_METHOD** -> advent_calendar_ho.gui.impl.lobby.feature.resources_balance_view.HOResourcesConvertPopover._convert (Runtime class dictionary)
- advent_calendar_ho.gui.impl.lobby.feature.resources_balance_view.HOResourcesConvertPopover - **DECLARES_METHOD** -> advent_calendar_ho.gui.impl.lobby.feature.resources_balance_view.HOResourcesConvertPopover._HOResourcesConvertPopover__updateWallet (Runtime class dictionary)
- advent_calendar_ho.gui.impl.lobby.feature.resources_balance_view.HOResourcesConvertPopover - **DECLARES_METHOD** -> advent_calendar_ho.gui.impl.lobby.feature.resources_balance_view.HOResourcesConvertPopover._onLoading (Runtime class dictionary)
- advent_calendar_ho.gui.impl.lobby.feature.resources_balance_view.HOResourcesConvertPopover - **DECLARES_METHOD** -> advent_calendar_ho.gui.impl.lobby.feature.resources_balance_view.HOResourcesConvertPopover._initialize (Runtime class dictionary)
- advent_calendar_ho.gui.impl.lobby.feature.resources_balance_view.HOResourcesConvertPopover - **DECLARES_METHOD** -> advent_calendar_ho.gui.impl.lobby.feature.resources_balance_view.HOResourcesConvertPopover.createToolTipContent (Runtime class dictionary)
- advent_calendar_ho.gui.impl.lobby.feature.resources_balance_view.HOResourcesConvertPopover - **DECLARES_METHOD** -> advent_calendar_ho.gui.impl.lobby.feature.resources_balance_view.HOResourcesConvertPopover._HOResourcesConvertPopover__onChangeResourcesType (Runtime class dictionary)
- advent_calendar_ho.gui.impl.lobby.feature.resources_balance_view.HOResourcesConvertPopover - **DECLARES_METHOD** -> advent_calendar_ho.gui.impl.lobby.feature.resources_balance_view.HOResourcesConvertPopover._HOResourcesConvertPopover__updateBoxesAvailability (Runtime class dictionary)
- advent_calendar_ho.gui.impl.lobby.feature.resources_balance_view.GladeResourcesState - **INHERITS** -> holiday_ops.gui.impl.lobby.states.GladeTabState (Runtime class __bases__)
- advent_calendar_ho.gui.impl.lobby.feature.resources_balance_view.GladeResourcesState - **DECLARES_METHOD** -> advent_calendar_ho.gui.impl.lobby.feature.resources_balance_view.GladeResourcesState._PARENT_CLS (Runtime class dictionary)
- advent_calendar_ho.gui.impl.lobby.feature.resources_balance_view.ResourceBalancePanel - **INHERITS** -> gui.impl.pub.view_component.ViewComponent (Runtime class __bases__)
- advent_calendar_ho.gui.impl.lobby.feature.resources_balance_view.ResourceBalancePanel - **DECLARES_METHOD** -> advent_calendar_ho.gui.impl.lobby.feature.resources_balance_view.ResourceBalancePanel._ResourceBalancePanel__onWalletChanged (Runtime class dictionary)
- advent_calendar_ho.gui.impl.lobby.feature.resources_balance_view.ResourceBalancePanel - **DECLARES_METHOD** -> advent_calendar_ho.gui.impl.lobby.feature.resources_balance_view.ResourceBalancePanel._finalize (Runtime class dictionary)
- advent_calendar_ho.gui.impl.lobby.feature.resources_balance_view.ResourceBalancePanel - **DECLARES_METHOD** -> advent_calendar_ho.gui.impl.lobby.feature.resources_balance_view.ResourceBalancePanel._ResourceBalancePanel__onGoToResources (Runtime class dictionary)
- advent_calendar_ho.gui.impl.lobby.feature.resources_balance_view.ResourceBalancePanel - **DECLARES_PROPERTY** -> advent_calendar_ho.gui.impl.lobby.feature.resources_balance_view.ResourceBalancePanel.viewModel (Runtime property descriptor)
- advent_calendar_ho.gui.impl.lobby.feature.resources_balance_view.ResourceBalancePanel - **DECLARES_METHOD** -> advent_calendar_ho.gui.impl.lobby.feature.resources_balance_view.ResourceBalancePanel._ResourceBalancePanel__getCollectState (Runtime class dictionary)
- advent_calendar_ho.gui.impl.lobby.feature.resources_balance_view.ResourceBalancePanel - **DECLARES_METHOD** -> advent_calendar_ho.gui.impl.lobby.feature.resources_balance_view.ResourceBalancePanel._ResourceBalancePanel__onCollectResources (Runtime class dictionary)
- advent_calendar_ho.gui.impl.lobby.feature.resources_balance_view.ResourceBalancePanel - **DECLARES_METHOD** -> advent_calendar_ho.gui.impl.lobby.feature.resources_balance_view.ResourceBalancePanel._ResourceBalancePanel__updateResources (Runtime class dictionary)
- advent_calendar_ho.gui.impl.lobby.feature.resources_balance_view.ResourceBalancePanel - **DECLARES_METHOD** -> advent_calendar_ho.gui.impl.lobby.feature.resources_balance_view.ResourceBalancePanel.createPopOverContent (Runtime class dictionary)
- advent_calendar_ho.gui.impl.lobby.feature.resources_balance_view.ResourceBalancePanel - **DECLARES_METHOD** -> advent_calendar_ho.gui.impl.lobby.feature.resources_balance_view.ResourceBalancePanel._ResourceBalancePanel__updateCollecting (Runtime class dictionary)
- advent_calendar_ho.gui.impl.lobby.feature.resources_balance_view.ResourceBalancePanel - **DECLARES_METHOD** -> advent_calendar_ho.gui.impl.lobby.feature.resources_balance_view.ResourceBalancePanel._onLoading (Runtime class dictionary)
- advent_calendar_ho.gui.impl.lobby.feature.resources_balance_view.ResourceBalancePanel - **DECLARES_METHOD** -> advent_calendar_ho.gui.impl.lobby.feature.resources_balance_view.ResourceBalancePanel._ResourceBalancePanel__onBalanceUpdated (Runtime class dictionary)
- advent_calendar_ho.gui.impl.lobby.feature.resources_balance_view.ResourceBalancePanel - **DECLARES_METHOD** -> advent_calendar_ho.gui.impl.lobby.feature.resources_balance_view.ResourceBalancePanel.createToolTipContent (Runtime class dictionary)
- advent_calendar_ho.gui.impl.lobby.feature.resources_balance_view.ResourceBalancePanel - **DECLARES_METHOD** -> advent_calendar_ho.gui.impl.lobby.feature.resources_balance_view.ResourceBalancePanel._getEvents (Runtime class dictionary)
- advent_calendar_ho.gui.impl.lobby.feature.resources_balance_view.IWalletController - **INHERITS** -> skeletons.gui.game_control.IGameController (Runtime class __bases__)
- advent_calendar_ho.gui.impl.lobby.feature.resources_balance_view.IWalletController - **DECLARES_PROPERTY** -> advent_calendar_ho.gui.impl.lobby.feature.resources_balance_view.IWalletController.status (Runtime property descriptor)
- advent_calendar_ho.gui.impl.lobby.feature.resources_balance_view.IWalletController - **DECLARES_PROPERTY** -> advent_calendar_ho.gui.impl.lobby.feature.resources_balance_view.IWalletController.componentsStatuses (Runtime property descriptor)
- advent_calendar_ho.gui.impl.lobby.feature.resources_balance_view.IWalletController - **DECLARES_PROPERTY** -> advent_calendar_ho.gui.impl.lobby.feature.resources_balance_view.IWalletController.isAvailable (Runtime property descriptor)
- advent_calendar_ho.gui.impl.lobby.feature.resources_balance_view.IWalletController - **DECLARES_PROPERTY** -> advent_calendar_ho.gui.impl.lobby.feature.resources_balance_view.IWalletController.isNotAvailable (Runtime property descriptor)
- advent_calendar_ho.gui.impl.lobby.feature.resources_balance_view.IWalletController - **DECLARES_PROPERTY** -> advent_calendar_ho.gui.impl.lobby.feature.resources_balance_view.IWalletController.isSyncing (Runtime property descriptor)
- advent_calendar_ho.gui.impl.lobby.feature.resources_balance_view - **IMPORTS** -> gui.shared.utils.decorators (Runtime module namespace reference)
- advent_calendar_ho.gui.impl.lobby.feature.resources_balance_view.CollectorTooltipType - **INHERITS** -> enum.Enum (Runtime class __bases__)
- advent_calendar_ho.gui.impl.lobby.feature.resources_balance_view.CollectorTooltipType - **DECLARES_METHOD** -> advent_calendar_ho.gui.impl.lobby.feature.resources_balance_view.CollectorTooltipType._member_type_ (Runtime class dictionary)