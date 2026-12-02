# holiday_ops.gui.impl.lobby.popovers.ho_resources_convert_popover

- **Source:** REPL
- **Source Status:** CONFIRMED
- **Topic:** Resources and Configuration
- **Identifier:** REPL://module/holiday_ops.gui.impl.lobby.popovers.ho_resources_convert_popover
- **Objects:** 175
- **Updated:** 2026-12-02 11:19:26

## Objects

### holiday_ops.gui.impl.lobby.popovers.ho_resources_convert_popover

- Type: module
- Evidence Levels: CONFIRMED

**Representation:**

holiday_ops/scripts/client/holiday_ops/gui/impl/lobby/popovers/ho_resources_convert_popover.pyc

**Attributes and Metadata (JSON):**

{
  "attribute_count": 34, 
  "attribute_names": [
    "ConvertResourcesProcessor", 
    "ConverterInfoTooltipType", 
    "DailyTabs", 
    "HOResourcesConvertPopover", 
    "HoResourceModel", 
    "HoResourcesConvertPopoverModel", 
    "HolidayOpsSoundsManager", 
    "IHolidayOpsController", 
    "ILootBoxSystemController", 
    "IWalletController", 
    "NewYearLootBoxes", 
    "NyResourceConverterInfoTooltip", 
    "PopOverViewImpl", 
    "R", 
    "RESOURCES_ORDER", 
    "ResourcesConverterPopup", 
    "SystemMessages", 
    "ViewSettings", 
    "absolute_import", 
    "backport", 
    "decorators", 
    "dependency", 
    "g_eventBus", 
    "getRewardKitsCount", 
    "replaceNoneKwargsModel", 
    "showDailyQuests", 
    "showLootBoxBuyWindow", 
    "showLootBoxEntry"
  ]
}

**Additional Topics:** Equipment and Consumables, User Interface

### holiday_ops.gui.impl.lobby.popovers.ho_resources_convert_popover.ConvertResourcesProcessor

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

**Additional Topics:** Equipment and Consumables, User Interface, Platform and System Integration

### holiday_ops.gui.impl.lobby.popovers.ho_resources_convert_popover.ConvertResourcesProcessor._errorHandler

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "holiday_ops.gui.impl.lobby.popovers.ho_resources_convert_popover.ConvertResourcesProcessor"
}

**Additional Topics:** Equipment and Consumables, Events and Handlers, User Interface, Platform and System Integration

### holiday_ops.gui.impl.lobby.popovers.ho_resources_convert_popover.ConvertResourcesProcessor._request

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, callback)

**Attributes and Metadata (JSON):**

{
  "owner_class": "holiday_ops.gui.impl.lobby.popovers.ho_resources_convert_popover.ConvertResourcesProcessor"
}

**Additional Topics:** Client-Server Communication, Equipment and Consumables, User Interface, Missions and Objectives

### holiday_ops.gui.impl.lobby.popovers.ho_resources_convert_popover.ConvertResourcesProcessor._successHandler

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "holiday_ops.gui.impl.lobby.popovers.ho_resources_convert_popover.ConvertResourcesProcessor"
}

**Additional Topics:** Equipment and Consumables, Events and Handlers, User Interface, Platform and System Integration

### holiday_ops.gui.impl.lobby.popovers.ho_resources_convert_popover.ConverterInfoTooltipType

- Type: class
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "attribute_count": 13, 
  "attribute_names": [
    "FROM", 
    "TO", 
    "_member_map_", 
    "_member_names_", 
    "_member_type_", 
    "_value2member_map_"
  ], 
  "bases": [
    "enum.Enum"
  ]
}

**Additional Topics:** Equipment and Consumables, User Interface

### holiday_ops.gui.impl.lobby.popovers.ho_resources_convert_popover.ConverterInfoTooltipType._member_type_

- Type: method
- Evidence Levels: CONFIRMED

**Documentation:**

The most base type

**Attributes and Metadata (JSON):**

{
  "owner_class": "holiday_ops.gui.impl.lobby.popovers.ho_resources_convert_popover.ConverterInfoTooltipType"
}

**Additional Topics:** Equipment and Consumables, User Interface

### holiday_ops.gui.impl.lobby.popovers.ho_resources_convert_popover.DailyTabs

- Type: class
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "attribute_count": 6, 
  "attribute_names": [
    "PREMIUM_MISSIONS", 
    "QUESTS"
  ], 
  "bases": [
    "__builtin__.object"
  ]
}

**Additional Topics:** Equipment and Consumables, User Interface

### holiday_ops.gui.impl.lobby.popovers.ho_resources_convert_popover.HOResourcesConvertPopover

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

**Additional Topics:** Equipment and Consumables, User Interface

### holiday_ops.gui.impl.lobby.popovers.ho_resources_convert_popover.HOResourcesConvertPopover._HOResourcesConvertPopover__checkConvertResult

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (result)

**Attributes and Metadata (JSON):**

{
  "owner_class": "holiday_ops.gui.impl.lobby.popovers.ho_resources_convert_popover.HOResourcesConvertPopover"
}

**Additional Topics:** Equipment and Consumables, User Interface

### holiday_ops.gui.impl.lobby.popovers.ho_resources_convert_popover.HOResourcesConvertPopover._HOResourcesConvertPopover__onChangeResourcesType

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, args)

**Attributes and Metadata (JSON):**

{
  "owner_class": "holiday_ops.gui.impl.lobby.popovers.ho_resources_convert_popover.HOResourcesConvertPopover"
}

**Additional Topics:** Equipment and Consumables, User Interface

### holiday_ops.gui.impl.lobby.popovers.ho_resources_convert_popover.HOResourcesConvertPopover._HOResourcesConvertPopover__onConvertClick

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, args)

**Attributes and Metadata (JSON):**

{
  "owner_class": "holiday_ops.gui.impl.lobby.popovers.ho_resources_convert_popover.HOResourcesConvertPopover"
}

**Additional Topics:** Equipment and Consumables, User Interface

### holiday_ops.gui.impl.lobby.popovers.ho_resources_convert_popover.HOResourcesConvertPopover._HOResourcesConvertPopover__updateAvailableResources

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, *args, **kwargs)

**Attributes and Metadata (JSON):**

{
  "owner_class": "holiday_ops.gui.impl.lobby.popovers.ho_resources_convert_popover.HOResourcesConvertPopover"
}

**Additional Topics:** Equipment and Consumables, User Interface

### holiday_ops.gui.impl.lobby.popovers.ho_resources_convert_popover.HOResourcesConvertPopover._HOResourcesConvertPopover__updateBoxesAvailability

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "holiday_ops.gui.impl.lobby.popovers.ho_resources_convert_popover.HOResourcesConvertPopover"
}

**Additional Topics:** Equipment and Consumables, User Interface

### holiday_ops.gui.impl.lobby.popovers.ho_resources_convert_popover.HOResourcesConvertPopover._HOResourcesConvertPopover__updateWallet

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, *args)

**Attributes and Metadata (JSON):**

{
  "owner_class": "holiday_ops.gui.impl.lobby.popovers.ho_resources_convert_popover.HOResourcesConvertPopover"
}

**Additional Topics:** Equipment and Consumables, User Interface

### holiday_ops.gui.impl.lobby.popovers.ho_resources_convert_popover.HOResourcesConvertPopover._convert

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (*kargs, **kwargs)

**Attributes and Metadata (JSON):**

{
  "owner_class": "holiday_ops.gui.impl.lobby.popovers.ho_resources_convert_popover.HOResourcesConvertPopover"
}

**Additional Topics:** Equipment and Consumables, User Interface

### holiday_ops.gui.impl.lobby.popovers.ho_resources_convert_popover.HOResourcesConvertPopover._finalize

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "holiday_ops.gui.impl.lobby.popovers.ho_resources_convert_popover.HOResourcesConvertPopover"
}

**Additional Topics:** Equipment and Consumables, User Interface

### holiday_ops.gui.impl.lobby.popovers.ho_resources_convert_popover.HOResourcesConvertPopover._getEvents

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "holiday_ops.gui.impl.lobby.popovers.ho_resources_convert_popover.HOResourcesConvertPopover"
}

**Additional Topics:** Equipment and Consumables, Events and Handlers, User Interface

### holiday_ops.gui.impl.lobby.popovers.ho_resources_convert_popover.HOResourcesConvertPopover._initialize

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, *args, **kwargs)

**Attributes and Metadata (JSON):**

{
  "owner_class": "holiday_ops.gui.impl.lobby.popovers.ho_resources_convert_popover.HOResourcesConvertPopover"
}

**Additional Topics:** Equipment and Consumables, User Interface

### holiday_ops.gui.impl.lobby.popovers.ho_resources_convert_popover.HOResourcesConvertPopover._onGoToQuests

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "holiday_ops.gui.impl.lobby.popovers.ho_resources_convert_popover.HOResourcesConvertPopover"
}

**Additional Topics:** Equipment and Consumables, User Interface, Missions and Objectives

### holiday_ops.gui.impl.lobby.popovers.ho_resources_convert_popover.HOResourcesConvertPopover._onGoToRewardKits

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "holiday_ops.gui.impl.lobby.popovers.ho_resources_convert_popover.HOResourcesConvertPopover"
}

**Additional Topics:** Equipment and Consumables, User Interface, Progression and Economy

### holiday_ops.gui.impl.lobby.popovers.ho_resources_convert_popover.HOResourcesConvertPopover._onLoading

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, *args, **kwargs)

**Attributes and Metadata (JSON):**

{
  "owner_class": "holiday_ops.gui.impl.lobby.popovers.ho_resources_convert_popover.HOResourcesConvertPopover"
}

**Additional Topics:** Equipment and Consumables, User Interface

### holiday_ops.gui.impl.lobby.popovers.ho_resources_convert_popover.HOResourcesConvertPopover.createToolTipContent

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, event, contentID)

**Attributes and Metadata (JSON):**

{
  "owner_class": "holiday_ops.gui.impl.lobby.popovers.ho_resources_convert_popover.HOResourcesConvertPopover"
}

**Additional Topics:** Equipment and Consumables, User Interface

### holiday_ops.gui.impl.lobby.popovers.ho_resources_convert_popover.HOResourcesConvertPopover.viewModel

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "holiday_ops.gui.impl.lobby.popovers.ho_resources_convert_popover.HOResourcesConvertPopover"
}

**Additional Topics:** User Interface, Battle Modes and Scenarios, Equipment and Consumables

### holiday_ops.gui.impl.lobby.popovers.ho_resources_convert_popover.HoResourceModel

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

**Additional Topics:** Battle Modes and Scenarios, Equipment and Consumables, User Interface

### holiday_ops.gui.impl.lobby.popovers.ho_resources_convert_popover.HoResourceModel._initialize

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "holiday_ops.gui.impl.lobby.popovers.ho_resources_convert_popover.HoResourceModel"
}

**Additional Topics:** Battle Modes and Scenarios, Equipment and Consumables, User Interface

### holiday_ops.gui.impl.lobby.popovers.ho_resources_convert_popover.HoResourceModel.getType

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "holiday_ops.gui.impl.lobby.popovers.ho_resources_convert_popover.HoResourceModel"
}

**Additional Topics:** Battle Modes and Scenarios, Equipment and Consumables, User Interface

### holiday_ops.gui.impl.lobby.popovers.ho_resources_convert_popover.HoResourceModel.getValue

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "holiday_ops.gui.impl.lobby.popovers.ho_resources_convert_popover.HoResourceModel"
}

**Additional Topics:** Battle Modes and Scenarios, Equipment and Consumables, User Interface

### holiday_ops.gui.impl.lobby.popovers.ho_resources_convert_popover.HoResourceModel.setType

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, value)

**Attributes and Metadata (JSON):**

{
  "owner_class": "holiday_ops.gui.impl.lobby.popovers.ho_resources_convert_popover.HoResourceModel"
}

**Additional Topics:** Battle Modes and Scenarios, Equipment and Consumables, User Interface

### holiday_ops.gui.impl.lobby.popovers.ho_resources_convert_popover.HoResourceModel.setValue

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, value)

**Attributes and Metadata (JSON):**

{
  "owner_class": "holiday_ops.gui.impl.lobby.popovers.ho_resources_convert_popover.HoResourceModel"
}

**Additional Topics:** Battle Modes and Scenarios, Equipment and Consumables, User Interface

### holiday_ops.gui.impl.lobby.popovers.ho_resources_convert_popover.HoResourcesConvertPopoverModel

- Type: class
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "attribute_count": 24, 
  "attribute_names": [
    "_initialize", 
    "convertRate", 
    "getAvailableResources", 
    "getAvailableResourcesType", 
    "getConvertRateType", 
    "getIsBoxesAvailable", 
    "getIsExternal", 
    "getIsWalletAvailable", 
    "getResourceTypeFrom", 
    "getResourceTypeTo", 
    "onChangeResourcesType", 
    "onConvertClick", 
    "onGoToQuests", 
    "onGoToRewardKits", 
    "setAvailableResources", 
    "setIsBoxesAvailable", 
    "setIsExternal", 
    "setIsWalletAvailable", 
    "setResourceTypeFrom", 
    "setResourceTypeTo"
  ], 
  "bases": [
    "frameworks.wulf.view.view_model.ViewModel"
  ]
}

**Additional Topics:** Battle Modes and Scenarios, Equipment and Consumables, User Interface

### holiday_ops.gui.impl.lobby.popovers.ho_resources_convert_popover.HoResourcesConvertPopoverModel._initialize

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "holiday_ops.gui.impl.lobby.popovers.ho_resources_convert_popover.HoResourcesConvertPopoverModel"
}

**Additional Topics:** Battle Modes and Scenarios, Equipment and Consumables, User Interface

### holiday_ops.gui.impl.lobby.popovers.ho_resources_convert_popover.HoResourcesConvertPopoverModel.convertRate

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "holiday_ops.gui.impl.lobby.popovers.ho_resources_convert_popover.HoResourcesConvertPopoverModel"
}

**Additional Topics:** Battle Modes and Scenarios, Equipment and Consumables, User Interface

### holiday_ops.gui.impl.lobby.popovers.ho_resources_convert_popover.HoResourcesConvertPopoverModel.getAvailableResources

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "holiday_ops.gui.impl.lobby.popovers.ho_resources_convert_popover.HoResourcesConvertPopoverModel"
}

**Additional Topics:** Battle Modes and Scenarios, Equipment and Consumables, User Interface

### holiday_ops.gui.impl.lobby.popovers.ho_resources_convert_popover.HoResourcesConvertPopoverModel.getAvailableResourcesType

- Type: method
- Evidence Levels: CONFIRMED
- Signature: ()

**Attributes and Metadata (JSON):**

{
  "owner_class": "holiday_ops.gui.impl.lobby.popovers.ho_resources_convert_popover.HoResourcesConvertPopoverModel"
}

**Additional Topics:** Battle Modes and Scenarios, Equipment and Consumables, User Interface

### holiday_ops.gui.impl.lobby.popovers.ho_resources_convert_popover.HoResourcesConvertPopoverModel.getConvertRateType

- Type: method
- Evidence Levels: CONFIRMED
- Signature: ()

**Attributes and Metadata (JSON):**

{
  "owner_class": "holiday_ops.gui.impl.lobby.popovers.ho_resources_convert_popover.HoResourcesConvertPopoverModel"
}

**Additional Topics:** Battle Modes and Scenarios, Equipment and Consumables, User Interface

### holiday_ops.gui.impl.lobby.popovers.ho_resources_convert_popover.HoResourcesConvertPopoverModel.getIsBoxesAvailable

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "holiday_ops.gui.impl.lobby.popovers.ho_resources_convert_popover.HoResourcesConvertPopoverModel"
}

**Additional Topics:** Battle Modes and Scenarios, Equipment and Consumables, User Interface

### holiday_ops.gui.impl.lobby.popovers.ho_resources_convert_popover.HoResourcesConvertPopoverModel.getIsExternal

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "holiday_ops.gui.impl.lobby.popovers.ho_resources_convert_popover.HoResourcesConvertPopoverModel"
}

**Additional Topics:** Battle Modes and Scenarios, Equipment and Consumables, User Interface

### holiday_ops.gui.impl.lobby.popovers.ho_resources_convert_popover.HoResourcesConvertPopoverModel.getIsWalletAvailable

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "holiday_ops.gui.impl.lobby.popovers.ho_resources_convert_popover.HoResourcesConvertPopoverModel"
}

**Additional Topics:** Battle Modes and Scenarios, Equipment and Consumables, User Interface

### holiday_ops.gui.impl.lobby.popovers.ho_resources_convert_popover.HoResourcesConvertPopoverModel.getResourceTypeFrom

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "holiday_ops.gui.impl.lobby.popovers.ho_resources_convert_popover.HoResourcesConvertPopoverModel"
}

**Additional Topics:** Battle Modes and Scenarios, Equipment and Consumables, User Interface

### holiday_ops.gui.impl.lobby.popovers.ho_resources_convert_popover.HoResourcesConvertPopoverModel.getResourceTypeTo

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "holiday_ops.gui.impl.lobby.popovers.ho_resources_convert_popover.HoResourcesConvertPopoverModel"
}

**Additional Topics:** Battle Modes and Scenarios, Equipment and Consumables, User Interface

### holiday_ops.gui.impl.lobby.popovers.ho_resources_convert_popover.HoResourcesConvertPopoverModel.setAvailableResources

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, value)

**Attributes and Metadata (JSON):**

{
  "owner_class": "holiday_ops.gui.impl.lobby.popovers.ho_resources_convert_popover.HoResourcesConvertPopoverModel"
}

**Additional Topics:** Battle Modes and Scenarios, Equipment and Consumables, User Interface

### holiday_ops.gui.impl.lobby.popovers.ho_resources_convert_popover.HoResourcesConvertPopoverModel.setIsBoxesAvailable

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, value)

**Attributes and Metadata (JSON):**

{
  "owner_class": "holiday_ops.gui.impl.lobby.popovers.ho_resources_convert_popover.HoResourcesConvertPopoverModel"
}

**Additional Topics:** Battle Modes and Scenarios, Equipment and Consumables, User Interface

### holiday_ops.gui.impl.lobby.popovers.ho_resources_convert_popover.HoResourcesConvertPopoverModel.setIsExternal

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, value)

**Attributes and Metadata (JSON):**

{
  "owner_class": "holiday_ops.gui.impl.lobby.popovers.ho_resources_convert_popover.HoResourcesConvertPopoverModel"
}

**Additional Topics:** Battle Modes and Scenarios, Equipment and Consumables, User Interface

### holiday_ops.gui.impl.lobby.popovers.ho_resources_convert_popover.HoResourcesConvertPopoverModel.setIsWalletAvailable

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, value)

**Attributes and Metadata (JSON):**

{
  "owner_class": "holiday_ops.gui.impl.lobby.popovers.ho_resources_convert_popover.HoResourcesConvertPopoverModel"
}

**Additional Topics:** Battle Modes and Scenarios, Equipment and Consumables, User Interface

### holiday_ops.gui.impl.lobby.popovers.ho_resources_convert_popover.HoResourcesConvertPopoverModel.setResourceTypeFrom

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, value)

**Attributes and Metadata (JSON):**

{
  "owner_class": "holiday_ops.gui.impl.lobby.popovers.ho_resources_convert_popover.HoResourcesConvertPopoverModel"
}

**Additional Topics:** Battle Modes and Scenarios, Equipment and Consumables, User Interface

### holiday_ops.gui.impl.lobby.popovers.ho_resources_convert_popover.HoResourcesConvertPopoverModel.setResourceTypeTo

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, value)

**Attributes and Metadata (JSON):**

{
  "owner_class": "holiday_ops.gui.impl.lobby.popovers.ho_resources_convert_popover.HoResourcesConvertPopoverModel"
}

**Additional Topics:** Battle Modes and Scenarios, Equipment and Consumables, User Interface

### holiday_ops.gui.impl.lobby.popovers.ho_resources_convert_popover.HolidayOpsSoundsManager

- Type: class
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "attribute_count": 23, 
  "attribute_names": [
    "_HolidayOpsSoundsManager__getCustomStateGroup", 
    "_HolidayOpsSoundsManager__getValueByKey", 
    "_HolidayOpsSoundsManager__playEvent", 
    "_hoController", 
    "clear", 
    "onEnterView", 
    "onExitView", 
    "playEvent", 
    "setEnterViewState", 
    "setFriendHangarState", 
    "setGiftMachineAnimState", 
    "setGiftMachineState", 
    "setHangarFilteredState", 
    "setHangarPlaceFriends", 
    "setOverlayState", 
    "setRTPC", 
    "setState", 
    "setSwitch"
  ], 
  "bases": [
    "__builtin__.object"
  ]
}

**Additional Topics:** Sound and Audio, Equipment and Consumables, User Interface

### holiday_ops.gui.impl.lobby.popovers.ho_resources_convert_popover.HolidayOpsSoundsManager._HolidayOpsSoundsManager__getCustomStateGroup

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "holiday_ops.gui.impl.lobby.popovers.ho_resources_convert_popover.HolidayOpsSoundsManager"
}

**Additional Topics:** Sound and Audio, Equipment and Consumables, User Interface

### holiday_ops.gui.impl.lobby.popovers.ho_resources_convert_popover.HolidayOpsSoundsManager._HolidayOpsSoundsManager__getValueByKey

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, keyName)

**Attributes and Metadata (JSON):**

{
  "owner_class": "holiday_ops.gui.impl.lobby.popovers.ho_resources_convert_popover.HolidayOpsSoundsManager"
}

**Additional Topics:** Sound and Audio, Equipment and Consumables, User Interface

### holiday_ops.gui.impl.lobby.popovers.ho_resources_convert_popover.HolidayOpsSoundsManager._HolidayOpsSoundsManager__playEvent

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, eventKey)

**Attributes and Metadata (JSON):**

{
  "owner_class": "holiday_ops.gui.impl.lobby.popovers.ho_resources_convert_popover.HolidayOpsSoundsManager"
}

**Additional Topics:** Sound and Audio, Equipment and Consumables, Events and Handlers, User Interface

### holiday_ops.gui.impl.lobby.popovers.ho_resources_convert_popover.HolidayOpsSoundsManager.clear

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "holiday_ops.gui.impl.lobby.popovers.ho_resources_convert_popover.HolidayOpsSoundsManager"
}

**Additional Topics:** Sound and Audio, Equipment and Consumables, User Interface

### holiday_ops.gui.impl.lobby.popovers.ho_resources_convert_popover.HolidayOpsSoundsManager.onEnterView

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "holiday_ops.gui.impl.lobby.popovers.ho_resources_convert_popover.HolidayOpsSoundsManager"
}

**Additional Topics:** User Interface, Sound and Audio, Equipment and Consumables

### holiday_ops.gui.impl.lobby.popovers.ho_resources_convert_popover.HolidayOpsSoundsManager.onExitView

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "holiday_ops.gui.impl.lobby.popovers.ho_resources_convert_popover.HolidayOpsSoundsManager"
}

**Additional Topics:** User Interface, Sound and Audio, Equipment and Consumables

### holiday_ops.gui.impl.lobby.popovers.ho_resources_convert_popover.HolidayOpsSoundsManager.playEvent

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (cls, eventName)

**Attributes and Metadata (JSON):**

{
  "owner_class": "holiday_ops.gui.impl.lobby.popovers.ho_resources_convert_popover.HolidayOpsSoundsManager"
}

**Additional Topics:** Sound and Audio, Equipment and Consumables, Events and Handlers, User Interface

### holiday_ops.gui.impl.lobby.popovers.ho_resources_convert_popover.HolidayOpsSoundsManager.setEnterViewState

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "holiday_ops.gui.impl.lobby.popovers.ho_resources_convert_popover.HolidayOpsSoundsManager"
}

**Additional Topics:** User Interface, Sound and Audio, Equipment and Consumables

### holiday_ops.gui.impl.lobby.popovers.ho_resources_convert_popover.HolidayOpsSoundsManager.setFriendHangarState

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (cls, on)

**Attributes and Metadata (JSON):**

{
  "owner_class": "holiday_ops.gui.impl.lobby.popovers.ho_resources_convert_popover.HolidayOpsSoundsManager"
}

**Additional Topics:** Sound and Audio, Equipment and Consumables, User Interface, Hangar and Garage

### holiday_ops.gui.impl.lobby.popovers.ho_resources_convert_popover.HolidayOpsSoundsManager.setGiftMachineAnimState

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (cls, on)

**Attributes and Metadata (JSON):**

{
  "owner_class": "holiday_ops.gui.impl.lobby.popovers.ho_resources_convert_popover.HolidayOpsSoundsManager"
}

**Additional Topics:** Sound and Audio, Equipment and Consumables, User Interface

### holiday_ops.gui.impl.lobby.popovers.ho_resources_convert_popover.HolidayOpsSoundsManager.setGiftMachineState

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (cls, isShop)

**Attributes and Metadata (JSON):**

{
  "owner_class": "holiday_ops.gui.impl.lobby.popovers.ho_resources_convert_popover.HolidayOpsSoundsManager"
}

**Additional Topics:** Sound and Audio, Equipment and Consumables, User Interface

### holiday_ops.gui.impl.lobby.popovers.ho_resources_convert_popover.HolidayOpsSoundsManager.setHangarFilteredState

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (cls, on)

**Attributes and Metadata (JSON):**

{
  "owner_class": "holiday_ops.gui.impl.lobby.popovers.ho_resources_convert_popover.HolidayOpsSoundsManager"
}

**Additional Topics:** Sound and Audio, Equipment and Consumables, User Interface, Hangar and Garage

### holiday_ops.gui.impl.lobby.popovers.ho_resources_convert_popover.HolidayOpsSoundsManager.setHangarPlaceFriends

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (cls)

**Attributes and Metadata (JSON):**

{
  "owner_class": "holiday_ops.gui.impl.lobby.popovers.ho_resources_convert_popover.HolidayOpsSoundsManager"
}

**Additional Topics:** Sound and Audio, Equipment and Consumables, User Interface, Hangar and Garage

### holiday_ops.gui.impl.lobby.popovers.ho_resources_convert_popover.HolidayOpsSoundsManager.setOverlayState

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (cls, on)

**Attributes and Metadata (JSON):**

{
  "owner_class": "holiday_ops.gui.impl.lobby.popovers.ho_resources_convert_popover.HolidayOpsSoundsManager"
}

**Additional Topics:** Sound and Audio, Equipment and Consumables, User Interface

### holiday_ops.gui.impl.lobby.popovers.ho_resources_convert_popover.HolidayOpsSoundsManager.setRTPC

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (cls, name, value)

**Attributes and Metadata (JSON):**

{
  "owner_class": "holiday_ops.gui.impl.lobby.popovers.ho_resources_convert_popover.HolidayOpsSoundsManager"
}

**Additional Topics:** Sound and Audio, Equipment and Consumables, User Interface

### holiday_ops.gui.impl.lobby.popovers.ho_resources_convert_popover.HolidayOpsSoundsManager.setState

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (cls, state, value)

**Attributes and Metadata (JSON):**

{
  "owner_class": "holiday_ops.gui.impl.lobby.popovers.ho_resources_convert_popover.HolidayOpsSoundsManager"
}

**Additional Topics:** Sound and Audio, Equipment and Consumables, User Interface

### holiday_ops.gui.impl.lobby.popovers.ho_resources_convert_popover.HolidayOpsSoundsManager.setSwitch

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (cls, group, switch)

**Attributes and Metadata (JSON):**

{
  "owner_class": "holiday_ops.gui.impl.lobby.popovers.ho_resources_convert_popover.HolidayOpsSoundsManager"
}

**Additional Topics:** Sound and Audio, Equipment and Consumables, User Interface

### holiday_ops.gui.impl.lobby.popovers.ho_resources_convert_popover.IHolidayOpsController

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

**Additional Topics:** Entities and Components, Equipment and Consumables, User Interface

### holiday_ops.gui.impl.lobby.popovers.ho_resources_convert_popover.IHolidayOpsController.checkForNewToys

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "holiday_ops.gui.impl.lobby.popovers.ho_resources_convert_popover.IHolidayOpsController"
}

**Additional Topics:** Entities and Components, Equipment and Consumables, User Interface

### holiday_ops.gui.impl.lobby.popovers.ho_resources_convert_popover.IHolidayOpsController.checkForNewToysByType

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, objectType)

**Attributes and Metadata (JSON):**

{
  "owner_class": "holiday_ops.gui.impl.lobby.popovers.ho_resources_convert_popover.IHolidayOpsController"
}

**Additional Topics:** Entities and Components, Equipment and Consumables, User Interface

### holiday_ops.gui.impl.lobby.popovers.ho_resources_convert_popover.IHolidayOpsController.checkForNewToysInSlot

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, slot)

**Attributes and Metadata (JSON):**

{
  "owner_class": "holiday_ops.gui.impl.lobby.popovers.ho_resources_convert_popover.IHolidayOpsController"
}

**Additional Topics:** Entities and Components, Equipment and Consumables, User Interface

### holiday_ops.gui.impl.lobby.popovers.ho_resources_convert_popover.IHolidayOpsController.chooseXPBonus

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, choiceID)

**Attributes and Metadata (JSON):**

{
  "owner_class": "holiday_ops.gui.impl.lobby.popovers.ho_resources_convert_popover.IHolidayOpsController"
}

**Additional Topics:** Entities and Components, Equipment and Consumables, User Interface

### holiday_ops.gui.impl.lobby.popovers.ho_resources_convert_popover.IHolidayOpsController.convertResources

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "holiday_ops.gui.impl.lobby.popovers.ho_resources_convert_popover.IHolidayOpsController"
}

**Additional Topics:** Entities and Components, Equipment and Consumables, User Interface

### holiday_ops.gui.impl.lobby.popovers.ho_resources_convert_popover.IHolidayOpsController.currencies

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "holiday_ops.gui.impl.lobby.popovers.ho_resources_convert_popover.IHolidayOpsController"
}

**Additional Topics:** Entities and Components, Equipment and Consumables, User Interface

### holiday_ops.gui.impl.lobby.popovers.ho_resources_convert_popover.IHolidayOpsController.customizationObjects

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "holiday_ops.gui.impl.lobby.popovers.ho_resources_convert_popover.IHolidayOpsController"
}

**Additional Topics:** Vehicle Customization, Entities and Components, Equipment and Consumables, User Interface

### holiday_ops.gui.impl.lobby.popovers.ho_resources_convert_popover.IHolidayOpsController.getAllCollectedToysId

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "holiday_ops.gui.impl.lobby.popovers.ho_resources_convert_popover.IHolidayOpsController"
}

**Additional Topics:** Entities and Components, Equipment and Consumables, User Interface

### holiday_ops.gui.impl.lobby.popovers.ho_resources_convert_popover.IHolidayOpsController.getEnvironmentState

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "holiday_ops.gui.impl.lobby.popovers.ho_resources_convert_popover.IHolidayOpsController"
}

**Additional Topics:** Entities and Components, Equipment and Consumables, User Interface, Maps and Environment

### holiday_ops.gui.impl.lobby.popovers.ho_resources_convert_popover.IHolidayOpsController.getFirstNonReceivedMarketPlaceCollectionData

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "holiday_ops.gui.impl.lobby.popovers.ho_resources_convert_popover.IHolidayOpsController"
}

**Additional Topics:** Entities and Components, Equipment and Consumables, User Interface

### holiday_ops.gui.impl.lobby.popovers.ho_resources_convert_popover.IHolidayOpsController.getFriendsResourcesFinishVisited

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, spaId)

**Attributes and Metadata (JSON):**

{
  "owner_class": "holiday_ops.gui.impl.lobby.popovers.ho_resources_convert_popover.IHolidayOpsController"
}

**Additional Topics:** Entities and Components, Equipment and Consumables, User Interface, Social Features and Communication

### holiday_ops.gui.impl.lobby.popovers.ho_resources_convert_popover.IHolidayOpsController.getHangToyEffectEnabled

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "holiday_ops.gui.impl.lobby.popovers.ho_resources_convert_popover.IHolidayOpsController"
}

**Additional Topics:** Visual Effects, Entities and Components, Equipment and Consumables, User Interface

### holiday_ops.gui.impl.lobby.popovers.ho_resources_convert_popover.IHolidayOpsController.getHangarEdgeColor

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "holiday_ops.gui.impl.lobby.popovers.ho_resources_convert_popover.IHolidayOpsController"
}

**Additional Topics:** Entities and Components, Equipment and Consumables, User Interface, Hangar and Garage

### holiday_ops.gui.impl.lobby.popovers.ho_resources_convert_popover.IHolidayOpsController.getHangarNameMask

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "holiday_ops.gui.impl.lobby.popovers.ho_resources_convert_popover.IHolidayOpsController"
}

**Additional Topics:** Entities and Components, Equipment and Consumables, User Interface, Hangar and Garage

### holiday_ops.gui.impl.lobby.popovers.ho_resources_convert_popover.IHolidayOpsController.getInstalledToyInSlot

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, slotID)

**Attributes and Metadata (JSON):**

{
  "owner_class": "holiday_ops.gui.impl.lobby.popovers.ho_resources_convert_popover.IHolidayOpsController"
}

**Additional Topics:** Entities and Components, Equipment and Consumables, User Interface

### holiday_ops.gui.impl.lobby.popovers.ho_resources_convert_popover.IHolidayOpsController.getIsPiggyOpenAnimationTriggered

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "holiday_ops.gui.impl.lobby.popovers.ho_resources_convert_popover.IHolidayOpsController"
}

**Additional Topics:** Animation, Entities and Components, Equipment and Consumables, User Interface

### holiday_ops.gui.impl.lobby.popovers.ho_resources_convert_popover.IHolidayOpsController.getIsResourcesFinishVisited

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "holiday_ops.gui.impl.lobby.popovers.ho_resources_convert_popover.IHolidayOpsController"
}

**Additional Topics:** Entities and Components, Equipment and Consumables, User Interface

### holiday_ops.gui.impl.lobby.popovers.ho_resources_convert_popover.IHolidayOpsController.getLastViewedTab

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, menuName)

**Attributes and Metadata (JSON):**

{
  "owner_class": "holiday_ops.gui.impl.lobby.popovers.ho_resources_convert_popover.IHolidayOpsController"
}

**Additional Topics:** User Interface, Entities and Components, Equipment and Consumables

### holiday_ops.gui.impl.lobby.popovers.ho_resources_convert_popover.IHolidayOpsController.getLevel

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, level)

**Attributes and Metadata (JSON):**

{
  "owner_class": "holiday_ops.gui.impl.lobby.popovers.ho_resources_convert_popover.IHolidayOpsController"
}

**Additional Topics:** Entities and Components, Equipment and Consumables, User Interface

### holiday_ops.gui.impl.lobby.popovers.ho_resources_convert_popover.IHolidayOpsController.getNumberOfSlotsByType

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, slotType)

**Attributes and Metadata (JSON):**

{
  "owner_class": "holiday_ops.gui.impl.lobby.popovers.ho_resources_convert_popover.IHolidayOpsController"
}

**Additional Topics:** Entities and Components, Equipment and Consumables, User Interface

### holiday_ops.gui.impl.lobby.popovers.ho_resources_convert_popover.IHolidayOpsController.getPiggyTokensCount

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "holiday_ops.gui.impl.lobby.popovers.ho_resources_convert_popover.IHolidayOpsController"
}

**Additional Topics:** Entities and Components, Equipment and Consumables, User Interface

### holiday_ops.gui.impl.lobby.popovers.ho_resources_convert_popover.IHolidayOpsController.getResourceTypeFrom

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "holiday_ops.gui.impl.lobby.popovers.ho_resources_convert_popover.IHolidayOpsController"
}

**Additional Topics:** Entities and Components, Equipment and Consumables, User Interface

### holiday_ops.gui.impl.lobby.popovers.ho_resources_convert_popover.IHolidayOpsController.getResourceTypeTo

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "holiday_ops.gui.impl.lobby.popovers.ho_resources_convert_popover.IHolidayOpsController"
}

**Additional Topics:** Entities and Components, Equipment and Consumables, User Interface

### holiday_ops.gui.impl.lobby.popovers.ho_resources_convert_popover.IHolidayOpsController.getSlotDescrs

- Type: method
- Evidence Levels: CONFIRMED
- Signature: ()

**Attributes and Metadata (JSON):**

{
  "owner_class": "holiday_ops.gui.impl.lobby.popovers.ho_resources_convert_popover.IHolidayOpsController"
}

**Additional Topics:** Entities and Components, Equipment and Consumables, User Interface

### holiday_ops.gui.impl.lobby.popovers.ho_resources_convert_popover.IHolidayOpsController.getTokenCount

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, token)

**Attributes and Metadata (JSON):**

{
  "owner_class": "holiday_ops.gui.impl.lobby.popovers.ho_resources_convert_popover.IHolidayOpsController"
}

**Additional Topics:** Entities and Components, Equipment and Consumables, User Interface

### holiday_ops.gui.impl.lobby.popovers.ho_resources_convert_popover.IHolidayOpsController.getToyDescr

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (toyID)

**Attributes and Metadata (JSON):**

{
  "owner_class": "holiday_ops.gui.impl.lobby.popovers.ho_resources_convert_popover.IHolidayOpsController"
}

**Additional Topics:** Entities and Components, Equipment and Consumables, User Interface

### holiday_ops.gui.impl.lobby.popovers.ho_resources_convert_popover.IHolidayOpsController.getToysBySlot

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, slotID)

**Attributes and Metadata (JSON):**

{
  "owner_class": "holiday_ops.gui.impl.lobby.popovers.ho_resources_convert_popover.IHolidayOpsController"
}

**Additional Topics:** Entities and Components, Equipment and Consumables, User Interface

### holiday_ops.gui.impl.lobby.popovers.ho_resources_convert_popover.IHolidayOpsController.hangToy

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (*args, **kwargs)

**Attributes and Metadata (JSON):**

{
  "owner_class": "holiday_ops.gui.impl.lobby.popovers.ho_resources_convert_popover.IHolidayOpsController"
}

**Additional Topics:** Entities and Components, Equipment and Consumables, User Interface

### holiday_ops.gui.impl.lobby.popovers.ho_resources_convert_popover.IHolidayOpsController.isDogObtainTokenReceived

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "holiday_ops.gui.impl.lobby.popovers.ho_resources_convert_popover.IHolidayOpsController"
}

**Additional Topics:** Entities and Components, Equipment and Consumables, User Interface

### holiday_ops.gui.impl.lobby.popovers.ho_resources_convert_popover.IHolidayOpsController.isEnabled

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "holiday_ops.gui.impl.lobby.popovers.ho_resources_convert_popover.IHolidayOpsController"
}

**Additional Topics:** Entities and Components, Equipment and Consumables, User Interface

### holiday_ops.gui.impl.lobby.popovers.ho_resources_convert_popover.IHolidayOpsController.isFinished

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "holiday_ops.gui.impl.lobby.popovers.ho_resources_convert_popover.IHolidayOpsController"
}

**Additional Topics:** Entities and Components, Equipment and Consumables, User Interface

### holiday_ops.gui.impl.lobby.popovers.ho_resources_convert_popover.IHolidayOpsController.isMaxAtmosphereLevel

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "holiday_ops.gui.impl.lobby.popovers.ho_resources_convert_popover.IHolidayOpsController"
}

**Additional Topics:** Entities and Components, Equipment and Consumables, User Interface

### holiday_ops.gui.impl.lobby.popovers.ho_resources_convert_popover.IHolidayOpsController.isRestoringSlots

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "holiday_ops.gui.impl.lobby.popovers.ho_resources_convert_popover.IHolidayOpsController"
}

**Additional Topics:** Entities and Components, Equipment and Consumables, User Interface

### holiday_ops.gui.impl.lobby.popovers.ho_resources_convert_popover.IHolidayOpsController.isSackOwnerTokenReceived

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "holiday_ops.gui.impl.lobby.popovers.ho_resources_convert_popover.IHolidayOpsController"
}

**Additional Topics:** Entities and Components, Equipment and Consumables, User Interface

### holiday_ops.gui.impl.lobby.popovers.ho_resources_convert_popover.IHolidayOpsController.isSacksMarkerShown

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "holiday_ops.gui.impl.lobby.popovers.ho_resources_convert_popover.IHolidayOpsController"
}

**Additional Topics:** Entities and Components, Equipment and Consumables, User Interface, Battle Interface and HUD

### holiday_ops.gui.impl.lobby.popovers.ho_resources_convert_popover.IHolidayOpsController.isSuspended

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "holiday_ops.gui.impl.lobby.popovers.ho_resources_convert_popover.IHolidayOpsController"
}

**Additional Topics:** Entities and Components, Equipment and Consumables, User Interface

### holiday_ops.gui.impl.lobby.popovers.ho_resources_convert_popover.IHolidayOpsController.isTokenReceived

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, token)

**Attributes and Metadata (JSON):**

{
  "owner_class": "holiday_ops.gui.impl.lobby.popovers.ho_resources_convert_popover.IHolidayOpsController"
}

**Additional Topics:** Entities and Components, Equipment and Consumables, User Interface

### holiday_ops.gui.impl.lobby.popovers.ho_resources_convert_popover.IHolidayOpsController.prepareNotifications

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, tokens)

**Attributes and Metadata (JSON):**

{
  "owner_class": "holiday_ops.gui.impl.lobby.popovers.ho_resources_convert_popover.IHolidayOpsController"
}

**Additional Topics:** Entities and Components, Equipment and Consumables, User Interface, Social Features and Communication

### holiday_ops.gui.impl.lobby.popovers.ho_resources_convert_popover.IHolidayOpsController.requester

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "holiday_ops.gui.impl.lobby.popovers.ho_resources_convert_popover.IHolidayOpsController"
}

**Additional Topics:** Client-Server Communication, Entities and Components, Equipment and Consumables, User Interface

### holiday_ops.gui.impl.lobby.popovers.ho_resources_convert_popover.IHolidayOpsController.resourceCollecting

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "holiday_ops.gui.impl.lobby.popovers.ho_resources_convert_popover.IHolidayOpsController"
}

**Additional Topics:** Entities and Components, Equipment and Consumables, User Interface

### holiday_ops.gui.impl.lobby.popovers.ho_resources_convert_popover.IHolidayOpsController.sacksHelper

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "holiday_ops.gui.impl.lobby.popovers.ho_resources_convert_popover.IHolidayOpsController"
}

**Additional Topics:** Entities and Components, Equipment and Consumables, User Interface

### holiday_ops.gui.impl.lobby.popovers.ho_resources_convert_popover.IHolidayOpsController.sendSeenToys

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, slotID)

**Attributes and Metadata (JSON):**

{
  "owner_class": "holiday_ops.gui.impl.lobby.popovers.ho_resources_convert_popover.IHolidayOpsController"
}

**Additional Topics:** Entities and Components, Equipment and Consumables, User Interface

### holiday_ops.gui.impl.lobby.popovers.ho_resources_convert_popover.IHolidayOpsController.serverSettings

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "holiday_ops.gui.impl.lobby.popovers.ho_resources_convert_popover.IHolidayOpsController"
}

### holiday_ops.gui.impl.lobby.popovers.ho_resources_convert_popover.IHolidayOpsController.setCustomizationObjectLevelUp

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "holiday_ops.gui.impl.lobby.popovers.ho_resources_convert_popover.IHolidayOpsController"
}

**Additional Topics:** Vehicle Customization, Entities and Components, Equipment and Consumables, User Interface

### holiday_ops.gui.impl.lobby.popovers.ho_resources_convert_popover.IHolidayOpsController.setFriendsResourcesFinishVisited

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, spaId)

**Attributes and Metadata (JSON):**

{
  "owner_class": "holiday_ops.gui.impl.lobby.popovers.ho_resources_convert_popover.IHolidayOpsController"
}

**Additional Topics:** Entities and Components, Equipment and Consumables, User Interface, Social Features and Communication

### holiday_ops.gui.impl.lobby.popovers.ho_resources_convert_popover.IHolidayOpsController.setHangToyEffectEnabled

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, value)

**Attributes and Metadata (JSON):**

{
  "owner_class": "holiday_ops.gui.impl.lobby.popovers.ho_resources_convert_popover.IHolidayOpsController"
}

**Additional Topics:** Visual Effects, Entities and Components, Equipment and Consumables, User Interface

### holiday_ops.gui.impl.lobby.popovers.ho_resources_convert_popover.IHolidayOpsController.setIsPiggyOpenAnimationTriggered

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, isTriggered)

**Attributes and Metadata (JSON):**

{
  "owner_class": "holiday_ops.gui.impl.lobby.popovers.ho_resources_convert_popover.IHolidayOpsController"
}

**Additional Topics:** Animation, Entities and Components, Equipment and Consumables, User Interface

### holiday_ops.gui.impl.lobby.popovers.ho_resources_convert_popover.IHolidayOpsController.setIsResourcesFinishVisited

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, isVisited)

**Attributes and Metadata (JSON):**

{
  "owner_class": "holiday_ops.gui.impl.lobby.popovers.ho_resources_convert_popover.IHolidayOpsController"
}

**Additional Topics:** Entities and Components, Equipment and Consumables, User Interface

### holiday_ops.gui.impl.lobby.popovers.ho_resources_convert_popover.IHolidayOpsController.setIsSacksMarker

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, state)

**Attributes and Metadata (JSON):**

{
  "owner_class": "holiday_ops.gui.impl.lobby.popovers.ho_resources_convert_popover.IHolidayOpsController"
}

**Additional Topics:** Entities and Components, Equipment and Consumables, User Interface, Battle Interface and HUD

### holiday_ops.gui.impl.lobby.popovers.ho_resources_convert_popover.IHolidayOpsController.setLastViewedTab

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, menuName, tabName, isReset)

**Attributes and Metadata (JSON):**

{
  "owner_class": "holiday_ops.gui.impl.lobby.popovers.ho_resources_convert_popover.IHolidayOpsController"
}

**Additional Topics:** User Interface, Entities and Components, Equipment and Consumables

### holiday_ops.gui.impl.lobby.popovers.ho_resources_convert_popover.IHolidayOpsController.setPiggyTokensCount

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, amount)

**Attributes and Metadata (JSON):**

{
  "owner_class": "holiday_ops.gui.impl.lobby.popovers.ho_resources_convert_popover.IHolidayOpsController"
}

**Additional Topics:** Entities and Components, Equipment and Consumables, User Interface

### holiday_ops.gui.impl.lobby.popovers.ho_resources_convert_popover.IHolidayOpsController.setResourceTypeFrom

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, resource)

**Attributes and Metadata (JSON):**

{
  "owner_class": "holiday_ops.gui.impl.lobby.popovers.ho_resources_convert_popover.IHolidayOpsController"
}

**Additional Topics:** Entities and Components, Equipment and Consumables, User Interface

### holiday_ops.gui.impl.lobby.popovers.ho_resources_convert_popover.IHolidayOpsController.setResourceTypeTo

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, resource)

**Attributes and Metadata (JSON):**

{
  "owner_class": "holiday_ops.gui.impl.lobby.popovers.ho_resources_convert_popover.IHolidayOpsController"
}

**Additional Topics:** Entities and Components, Equipment and Consumables, User Interface

### holiday_ops.gui.impl.lobby.popovers.ho_resources_convert_popover.IHolidayOpsController.setSomethingVisited

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "holiday_ops.gui.impl.lobby.popovers.ho_resources_convert_popover.IHolidayOpsController"
}

**Additional Topics:** Entities and Components, Equipment and Consumables, User Interface

### holiday_ops.gui.impl.lobby.popovers.ho_resources_convert_popover.IHolidayOpsController.setWidgetLevelUpAnimationEnd

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "holiday_ops.gui.impl.lobby.popovers.ho_resources_convert_popover.IHolidayOpsController"
}

**Additional Topics:** User Interface, Animation, Entities and Components, Equipment and Consumables

### holiday_ops.gui.impl.lobby.popovers.ho_resources_convert_popover.IHolidayOpsController.showStateMessage

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "holiday_ops.gui.impl.lobby.popovers.ho_resources_convert_popover.IHolidayOpsController"
}

**Additional Topics:** Entities and Components, Equipment and Consumables, User Interface

### holiday_ops.gui.impl.lobby.popovers.ho_resources_convert_popover.IHolidayOpsController.surpriseBannerHelper

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "holiday_ops.gui.impl.lobby.popovers.ho_resources_convert_popover.IHolidayOpsController"
}

**Additional Topics:** Entities and Components, Equipment and Consumables, User Interface

### holiday_ops.gui.impl.lobby.popovers.ho_resources_convert_popover.ILootBoxSystemController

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

**Additional Topics:** Entities and Components, Equipment and Consumables, User Interface, Platform and System Integration

### holiday_ops.gui.impl.lobby.popovers.ho_resources_convert_popover.ILootBoxSystemController.eventNames

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "holiday_ops.gui.impl.lobby.popovers.ho_resources_convert_popover.ILootBoxSystemController"
}

**Additional Topics:** Entities and Components, Equipment and Consumables, Events and Handlers, User Interface

### holiday_ops.gui.impl.lobby.popovers.ho_resources_convert_popover.ILootBoxSystemController.getActiveBoxes

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "holiday_ops.gui.impl.lobby.popovers.ho_resources_convert_popover.ILootBoxSystemController"
}

**Additional Topics:** Entities and Components, Equipment and Consumables, User Interface, Platform and System Integration

### holiday_ops.gui.impl.lobby.popovers.ho_resources_convert_popover.ILootBoxSystemController.getActiveEvents

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "holiday_ops.gui.impl.lobby.popovers.ho_resources_convert_popover.ILootBoxSystemController"
}

**Additional Topics:** Entities and Components, Equipment and Consumables, Events and Handlers, User Interface

### holiday_ops.gui.impl.lobby.popovers.ho_resources_convert_popover.ILootBoxSystemController.getActiveTime

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, eventName)

**Attributes and Metadata (JSON):**

{
  "owner_class": "holiday_ops.gui.impl.lobby.popovers.ho_resources_convert_popover.ILootBoxSystemController"
}

**Additional Topics:** Entities and Components, Equipment and Consumables, User Interface, Platform and System Integration

### holiday_ops.gui.impl.lobby.popovers.ho_resources_convert_popover.ILootBoxSystemController.getBox

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, eventName, category)

**Attributes and Metadata (JSON):**

{
  "owner_class": "holiday_ops.gui.impl.lobby.popovers.ho_resources_convert_popover.ILootBoxSystemController"
}

**Additional Topics:** Entities and Components, Equipment and Consumables, User Interface, Platform and System Integration

### holiday_ops.gui.impl.lobby.popovers.ho_resources_convert_popover.ILootBoxSystemController.getBoxInfo

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, boxID)

**Attributes and Metadata (JSON):**

{
  "owner_class": "holiday_ops.gui.impl.lobby.popovers.ho_resources_convert_popover.ILootBoxSystemController"
}

**Additional Topics:** Entities and Components, Equipment and Consumables, User Interface, Platform and System Integration

### holiday_ops.gui.impl.lobby.popovers.ho_resources_convert_popover.ILootBoxSystemController.getBoxInfoByCategory

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, boxCategory)

**Attributes and Metadata (JSON):**

{
  "owner_class": "holiday_ops.gui.impl.lobby.popovers.ho_resources_convert_popover.ILootBoxSystemController"
}

**Additional Topics:** Entities and Components, Equipment and Consumables, User Interface, Platform and System Integration

### holiday_ops.gui.impl.lobby.popovers.ho_resources_convert_popover.ILootBoxSystemController.getBoxes

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "holiday_ops.gui.impl.lobby.popovers.ho_resources_convert_popover.ILootBoxSystemController"
}

**Additional Topics:** Entities and Components, Equipment and Consumables, User Interface, Platform and System Integration

### holiday_ops.gui.impl.lobby.popovers.ho_resources_convert_popover.ILootBoxSystemController.getBoxesCount

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "holiday_ops.gui.impl.lobby.popovers.ho_resources_convert_popover.ILootBoxSystemController"
}

**Additional Topics:** Entities and Components, Equipment and Consumables, User Interface, Platform and System Integration

### holiday_ops.gui.impl.lobby.popovers.ho_resources_convert_popover.ILootBoxSystemController.getBoxesCountToGuaranteed

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, category)

**Attributes and Metadata (JSON):**

{
  "owner_class": "holiday_ops.gui.impl.lobby.popovers.ho_resources_convert_popover.ILootBoxSystemController"
}

**Additional Topics:** Entities and Components, Equipment and Consumables, User Interface, Platform and System Integration

### holiday_ops.gui.impl.lobby.popovers.ho_resources_convert_popover.ILootBoxSystemController.getBoxesIDs

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, boxType)

**Attributes and Metadata (JSON):**

{
  "owner_class": "holiday_ops.gui.impl.lobby.popovers.ho_resources_convert_popover.ILootBoxSystemController"
}

**Additional Topics:** Entities and Components, Equipment and Consumables, User Interface, Platform and System Integration

### holiday_ops.gui.impl.lobby.popovers.ho_resources_convert_popover.ILootBoxSystemController.getBoxesInfo

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "holiday_ops.gui.impl.lobby.popovers.ho_resources_convert_popover.ILootBoxSystemController"
}

**Additional Topics:** Entities and Components, Equipment and Consumables, User Interface, Platform and System Integration

### holiday_ops.gui.impl.lobby.popovers.ho_resources_convert_popover.ILootBoxSystemController.getBoxesPriority

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, eventName)

**Attributes and Metadata (JSON):**

{
  "owner_class": "holiday_ops.gui.impl.lobby.popovers.ho_resources_convert_popover.ILootBoxSystemController"
}

**Additional Topics:** Entities and Components, Equipment and Consumables, User Interface, Platform and System Integration

### holiday_ops.gui.impl.lobby.popovers.ho_resources_convert_popover.ILootBoxSystemController.getPendingRerollRewards

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, eventName, category)

**Attributes and Metadata (JSON):**

{
  "owner_class": "holiday_ops.gui.impl.lobby.popovers.ho_resources_convert_popover.ILootBoxSystemController"
}

**Additional Topics:** Entities and Components, Equipment and Consumables, User Interface, Platform and System Integration

### holiday_ops.gui.impl.lobby.popovers.ho_resources_convert_popover.ILootBoxSystemController.getSetting

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, eventName, setting)

**Attributes and Metadata (JSON):**

{
  "owner_class": "holiday_ops.gui.impl.lobby.popovers.ho_resources_convert_popover.ILootBoxSystemController"
}

**Additional Topics:** Entities and Components, Equipment and Consumables, User Interface, Platform and System Integration

### holiday_ops.gui.impl.lobby.popovers.ho_resources_convert_popover.ILootBoxSystemController.getStatistics

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "holiday_ops.gui.impl.lobby.popovers.ho_resources_convert_popover.ILootBoxSystemController"
}

**Additional Topics:** Statistics and Analytics, Entities and Components, Equipment and Consumables, User Interface

### holiday_ops.gui.impl.lobby.popovers.ho_resources_convert_popover.ILootBoxSystemController.isActive

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, eventName)

**Attributes and Metadata (JSON):**

{
  "owner_class": "holiday_ops.gui.impl.lobby.popovers.ho_resources_convert_popover.ILootBoxSystemController"
}

**Additional Topics:** Entities and Components, Equipment and Consumables, User Interface, Platform and System Integration

### holiday_ops.gui.impl.lobby.popovers.ho_resources_convert_popover.ILootBoxSystemController.isAvailable

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, eventName)

**Attributes and Metadata (JSON):**

{
  "owner_class": "holiday_ops.gui.impl.lobby.popovers.ho_resources_convert_popover.ILootBoxSystemController"
}

**Additional Topics:** Entities and Components, Equipment and Consumables, User Interface, Platform and System Integration

### holiday_ops.gui.impl.lobby.popovers.ho_resources_convert_popover.ILootBoxSystemController.isEnabled

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, eventName)

**Attributes and Metadata (JSON):**

{
  "owner_class": "holiday_ops.gui.impl.lobby.popovers.ho_resources_convert_popover.ILootBoxSystemController"
}

**Additional Topics:** Entities and Components, Equipment and Consumables, User Interface, Platform and System Integration

### holiday_ops.gui.impl.lobby.popovers.ho_resources_convert_popover.ILootBoxSystemController.isEnoughMoneyForReroll

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, box)

**Attributes and Metadata (JSON):**

{
  "owner_class": "holiday_ops.gui.impl.lobby.popovers.ho_resources_convert_popover.ILootBoxSystemController"
}

**Additional Topics:** Entities and Components, Equipment and Consumables, User Interface, Platform and System Integration

### holiday_ops.gui.impl.lobby.popovers.ho_resources_convert_popover.ILootBoxSystemController.isLootBoxesAvailable

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "holiday_ops.gui.impl.lobby.popovers.ho_resources_convert_popover.ILootBoxSystemController"
}

**Additional Topics:** Entities and Components, Equipment and Consumables, User Interface, Platform and System Integration

### holiday_ops.gui.impl.lobby.popovers.ho_resources_convert_popover.ILootBoxSystemController.mainEntryPoint

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "holiday_ops.gui.impl.lobby.popovers.ho_resources_convert_popover.ILootBoxSystemController"
}

**Additional Topics:** Entities and Components, Equipment and Consumables, User Interface, Platform and System Integration

### holiday_ops.gui.impl.lobby.popovers.ho_resources_convert_popover.ILootBoxSystemController.resetStatistics

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, boxIDs)

**Attributes and Metadata (JSON):**

{
  "owner_class": "holiday_ops.gui.impl.lobby.popovers.ho_resources_convert_popover.ILootBoxSystemController"
}

**Additional Topics:** Statistics and Analytics, Entities and Components, Equipment and Consumables, User Interface

### holiday_ops.gui.impl.lobby.popovers.ho_resources_convert_popover.ILootBoxSystemController.setSetting

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, eventName, setting, value)

**Attributes and Metadata (JSON):**

{
  "owner_class": "holiday_ops.gui.impl.lobby.popovers.ho_resources_convert_popover.ILootBoxSystemController"
}

**Additional Topics:** Entities and Components, Equipment and Consumables, User Interface, Platform and System Integration

### holiday_ops.gui.impl.lobby.popovers.ho_resources_convert_popover.ILootBoxSystemController.useStats

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, eventName)

**Attributes and Metadata (JSON):**

{
  "owner_class": "holiday_ops.gui.impl.lobby.popovers.ho_resources_convert_popover.ILootBoxSystemController"
}

**Additional Topics:** Entities and Components, Equipment and Consumables, User Interface, Platform and System Integration

### holiday_ops.gui.impl.lobby.popovers.ho_resources_convert_popover.IWalletController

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

**Additional Topics:** Entities and Components, Equipment and Consumables, User Interface

### holiday_ops.gui.impl.lobby.popovers.ho_resources_convert_popover.IWalletController.componentsStatuses

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "holiday_ops.gui.impl.lobby.popovers.ho_resources_convert_popover.IWalletController"
}

**Additional Topics:** Entities and Components, User Interface, Equipment and Consumables

### holiday_ops.gui.impl.lobby.popovers.ho_resources_convert_popover.IWalletController.isAvailable

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "holiday_ops.gui.impl.lobby.popovers.ho_resources_convert_popover.IWalletController"
}

**Additional Topics:** Entities and Components, Equipment and Consumables, User Interface

### holiday_ops.gui.impl.lobby.popovers.ho_resources_convert_popover.IWalletController.isNotAvailable

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "holiday_ops.gui.impl.lobby.popovers.ho_resources_convert_popover.IWalletController"
}

**Additional Topics:** Entities and Components, Equipment and Consumables, User Interface

### holiday_ops.gui.impl.lobby.popovers.ho_resources_convert_popover.IWalletController.isSyncing

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "holiday_ops.gui.impl.lobby.popovers.ho_resources_convert_popover.IWalletController"
}

**Additional Topics:** Client-Server Communication, Entities and Components, Equipment and Consumables, User Interface

### holiday_ops.gui.impl.lobby.popovers.ho_resources_convert_popover.IWalletController.status

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "holiday_ops.gui.impl.lobby.popovers.ho_resources_convert_popover.IWalletController"
}

**Additional Topics:** Entities and Components, Equipment and Consumables, User Interface

### holiday_ops.gui.impl.lobby.popovers.ho_resources_convert_popover.NewYearLootBoxes

- Type: class
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "attribute_count": 3, 
  "attribute_names": [
    "PREMIUM"
  ], 
  "bases": [
    "shared_utils.CONST_CONTAINER"
  ]
}

**Additional Topics:** Equipment and Consumables, User Interface

### holiday_ops.gui.impl.lobby.popovers.ho_resources_convert_popover.NyResourceConverterInfoTooltip

- Type: class
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "attribute_count": 12, 
  "attribute_names": [
    "_NyResourceConverterInfoTooltip__hoController", 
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

**Additional Topics:** Equipment and Consumables, User Interface

### holiday_ops.gui.impl.lobby.popovers.ho_resources_convert_popover.NyResourceConverterInfoTooltip._onLoading

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, tooltipType, *args, **kwargs)

**Attributes and Metadata (JSON):**

{
  "owner_class": "holiday_ops.gui.impl.lobby.popovers.ho_resources_convert_popover.NyResourceConverterInfoTooltip"
}

**Additional Topics:** Equipment and Consumables, User Interface

### holiday_ops.gui.impl.lobby.popovers.ho_resources_convert_popover.NyResourceConverterInfoTooltip.viewModel

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "holiday_ops.gui.impl.lobby.popovers.ho_resources_convert_popover.NyResourceConverterInfoTooltip"
}

**Additional Topics:** User Interface, Battle Modes and Scenarios, Equipment and Consumables

### holiday_ops.gui.impl.lobby.popovers.ho_resources_convert_popover.PopOverViewImpl

- Type: class
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "attribute_count": 9, 
  "attribute_names": [
    "_abc_cache", 
    "_abc_negative_cache", 
    "_abc_negative_cache_version", 
    "_abc_registry", 
    "isCloseBtnVisible"
  ], 
  "bases": [
    "gui.impl.pub.view_impl.ViewImpl"
  ]
}

**Additional Topics:** User Interface, Equipment and Consumables

### holiday_ops.gui.impl.lobby.popovers.ho_resources_convert_popover.PopOverViewImpl.isCloseBtnVisible

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "holiday_ops.gui.impl.lobby.popovers.ho_resources_convert_popover.PopOverViewImpl"
}

**Additional Topics:** User Interface, Equipment and Consumables

### holiday_ops.gui.impl.lobby.popovers.ho_resources_convert_popover.R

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

**Additional Topics:** XML and Game Configuration, Equipment and Consumables, User Interface

### holiday_ops.gui.impl.lobby.popovers.ho_resources_convert_popover.ResourcesConverterPopup

- Type: class
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "attribute_count": 4, 
  "attribute_names": [
    "HIDE", 
    "SHOW"
  ], 
  "bases": [
    "gui.shared.event_bus.SharedEvent"
  ]
}

**Additional Topics:** Equipment and Consumables, User Interface

### holiday_ops.gui.impl.lobby.popovers.ho_resources_convert_popover.ViewSettings

- Type: class
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "attribute_count": 18, 
  "attribute_names": [
    "_ViewSettings__proxy", 
    "_abc_cache", 
    "_abc_negative_cache", 
    "_abc_negative_cache_version", 
    "_abc_registry", 
    "args", 
    "clear", 
    "flags", 
    "kwargs", 
    "layoutID", 
    "model", 
    "proxy", 
    "sharedLayoutID"
  ], 
  "bases": [
    "py2to3.patched_typing.Generic"
  ]
}

**Additional Topics:** User Interface

### holiday_ops.gui.impl.lobby.popovers.ho_resources_convert_popover.ViewSettings.clear

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "holiday_ops.gui.impl.lobby.popovers.ho_resources_convert_popover.ViewSettings"
}

**Additional Topics:** User Interface

### holiday_ops.gui.impl.lobby.popovers.ho_resources_convert_popover.ViewSettings.flags

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": true, 
  "owner_class": "holiday_ops.gui.impl.lobby.popovers.ho_resources_convert_popover.ViewSettings"
}

**Additional Topics:** User Interface

### holiday_ops.gui.impl.lobby.popovers.ho_resources_convert_popover.ViewSettings.layoutID

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": true, 
  "owner_class": "holiday_ops.gui.impl.lobby.popovers.ho_resources_convert_popover.ViewSettings"
}

**Additional Topics:** User Interface

### holiday_ops.gui.impl.lobby.popovers.ho_resources_convert_popover.ViewSettings.model

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": true, 
  "owner_class": "holiday_ops.gui.impl.lobby.popovers.ho_resources_convert_popover.ViewSettings"
}

**Additional Topics:** User Interface

### holiday_ops.gui.impl.lobby.popovers.ho_resources_convert_popover.ViewSettings.proxy

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "holiday_ops.gui.impl.lobby.popovers.ho_resources_convert_popover.ViewSettings"
}

**Additional Topics:** User Interface

### holiday_ops.gui.impl.lobby.popovers.ho_resources_convert_popover.ViewSettings.sharedLayoutID

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": true, 
  "owner_class": "holiday_ops.gui.impl.lobby.popovers.ho_resources_convert_popover.ViewSettings"
}

**Additional Topics:** User Interface

### holiday_ops.gui.impl.lobby.popovers.ho_resources_convert_popover.getRewardKitsCount

- Type: function
- Evidence Levels: CONFIRMED
- Signature: (*args, **kwargs)

**Attributes and Metadata (JSON):**

{
  "callable": true
}

**Additional Topics:** Equipment and Consumables, User Interface, Progression and Economy

### holiday_ops.gui.impl.lobby.popovers.ho_resources_convert_popover.replaceNoneKwargsModel

- Type: function
- Evidence Levels: CONFIRMED
- Signature: (func)

**Attributes and Metadata (JSON):**

{
  "callable": true
}

**Additional Topics:** Battle Modes and Scenarios, Equipment and Consumables, User Interface

### holiday_ops.gui.impl.lobby.popovers.ho_resources_convert_popover.showDailyQuests

- Type: function
- Evidence Levels: CONFIRMED
- Signature: (subTab=, questId=)

**Attributes and Metadata (JSON):**

{
  "callable": true
}

**Additional Topics:** Equipment and Consumables, User Interface, Missions and Objectives

### holiday_ops.gui.impl.lobby.popovers.ho_resources_convert_popover.showLootBoxBuyWindow

- Type: function
- Evidence Levels: CONFIRMED
- Signature: (*args, **kwargs)

**Attributes and Metadata (JSON):**

{
  "callable": true
}

**Additional Topics:** User Interface, Equipment and Consumables

### holiday_ops.gui.impl.lobby.popovers.ho_resources_convert_popover.showLootBoxEntry

- Type: function
- Evidence Levels: CONFIRMED
- Signature: ()

**Attributes and Metadata (JSON):**

{
  "callable": true
}

**Additional Topics:** Equipment and Consumables, User Interface

## Relationships

- holiday_ops.gui.impl.lobby.popovers.ho_resources_convert_popover.ConverterInfoTooltipType - **INHERITS** -> enum.Enum (Runtime class __bases__)
- holiday_ops.gui.impl.lobby.popovers.ho_resources_convert_popover.ConverterInfoTooltipType - **DECLARES_METHOD** -> holiday_ops.gui.impl.lobby.popovers.ho_resources_convert_popover.ConverterInfoTooltipType._member_type_ (Runtime class dictionary)
- holiday_ops.gui.impl.lobby.popovers.ho_resources_convert_popover.ResourcesConverterPopup - **INHERITS** -> gui.shared.event_bus.SharedEvent (Runtime class __bases__)
- holiday_ops.gui.impl.lobby.popovers.ho_resources_convert_popover.NyResourceConverterInfoTooltip - **INHERITS** -> gui.impl.pub.view_impl.ViewImpl (Runtime class __bases__)
- holiday_ops.gui.impl.lobby.popovers.ho_resources_convert_popover.NyResourceConverterInfoTooltip - **DECLARES_METHOD** -> holiday_ops.gui.impl.lobby.popovers.ho_resources_convert_popover.NyResourceConverterInfoTooltip._onLoading (Runtime class dictionary)
- holiday_ops.gui.impl.lobby.popovers.ho_resources_convert_popover.NyResourceConverterInfoTooltip - **DECLARES_PROPERTY** -> holiday_ops.gui.impl.lobby.popovers.ho_resources_convert_popover.NyResourceConverterInfoTooltip.viewModel (Runtime property descriptor)
- holiday_ops.gui.impl.lobby.popovers.ho_resources_convert_popover - **IMPORTS** -> gui.impl.backport (Runtime module namespace reference)
- holiday_ops.gui.impl.lobby.popovers.ho_resources_convert_popover - **IMPORTS** -> gui.SystemMessages (Runtime module namespace reference)
- holiday_ops.gui.impl.lobby.popovers.ho_resources_convert_popover.HoResourcesConvertPopoverModel - **INHERITS** -> frameworks.wulf.view.view_model.ViewModel (Runtime class __bases__)
- holiday_ops.gui.impl.lobby.popovers.ho_resources_convert_popover.HoResourcesConvertPopoverModel - **DECLARES_METHOD** -> holiday_ops.gui.impl.lobby.popovers.ho_resources_convert_popover.HoResourcesConvertPopoverModel.getIsBoxesAvailable (Runtime class dictionary)
- holiday_ops.gui.impl.lobby.popovers.ho_resources_convert_popover.HoResourcesConvertPopoverModel - **DECLARES_PROPERTY** -> holiday_ops.gui.impl.lobby.popovers.ho_resources_convert_popover.HoResourcesConvertPopoverModel.convertRate (Runtime property descriptor)
- holiday_ops.gui.impl.lobby.popovers.ho_resources_convert_popover.HoResourcesConvertPopoverModel - **DECLARES_METHOD** -> holiday_ops.gui.impl.lobby.popovers.ho_resources_convert_popover.HoResourcesConvertPopoverModel.getResourceTypeFrom (Runtime class dictionary)
- holiday_ops.gui.impl.lobby.popovers.ho_resources_convert_popover.HoResourcesConvertPopoverModel - **DECLARES_METHOD** -> holiday_ops.gui.impl.lobby.popovers.ho_resources_convert_popover.HoResourcesConvertPopoverModel.getIsExternal (Runtime class dictionary)
- holiday_ops.gui.impl.lobby.popovers.ho_resources_convert_popover.HoResourcesConvertPopoverModel - **DECLARES_METHOD** -> holiday_ops.gui.impl.lobby.popovers.ho_resources_convert_popover.HoResourcesConvertPopoverModel.getAvailableResources (Runtime class dictionary)
- holiday_ops.gui.impl.lobby.popovers.ho_resources_convert_popover.HoResourcesConvertPopoverModel - **DECLARES_METHOD** -> holiday_ops.gui.impl.lobby.popovers.ho_resources_convert_popover.HoResourcesConvertPopoverModel.setIsBoxesAvailable (Runtime class dictionary)
- holiday_ops.gui.impl.lobby.popovers.ho_resources_convert_popover.HoResourcesConvertPopoverModel - **DECLARES_METHOD** -> holiday_ops.gui.impl.lobby.popovers.ho_resources_convert_popover.HoResourcesConvertPopoverModel.getAvailableResourcesType (Runtime class dictionary)
- holiday_ops.gui.impl.lobby.popovers.ho_resources_convert_popover.HoResourcesConvertPopoverModel - **DECLARES_METHOD** -> holiday_ops.gui.impl.lobby.popovers.ho_resources_convert_popover.HoResourcesConvertPopoverModel.setAvailableResources (Runtime class dictionary)
- holiday_ops.gui.impl.lobby.popovers.ho_resources_convert_popover.HoResourcesConvertPopoverModel - **DECLARES_METHOD** -> holiday_ops.gui.impl.lobby.popovers.ho_resources_convert_popover.HoResourcesConvertPopoverModel.setIsWalletAvailable (Runtime class dictionary)
- holiday_ops.gui.impl.lobby.popovers.ho_resources_convert_popover.HoResourcesConvertPopoverModel - **DECLARES_METHOD** -> holiday_ops.gui.impl.lobby.popovers.ho_resources_convert_popover.HoResourcesConvertPopoverModel.getResourceTypeTo (Runtime class dictionary)
- holiday_ops.gui.impl.lobby.popovers.ho_resources_convert_popover.HoResourcesConvertPopoverModel - **DECLARES_METHOD** -> holiday_ops.gui.impl.lobby.popovers.ho_resources_convert_popover.HoResourcesConvertPopoverModel.getIsWalletAvailable (Runtime class dictionary)
- holiday_ops.gui.impl.lobby.popovers.ho_resources_convert_popover.HoResourcesConvertPopoverModel - **DECLARES_METHOD** -> holiday_ops.gui.impl.lobby.popovers.ho_resources_convert_popover.HoResourcesConvertPopoverModel.getConvertRateType (Runtime class dictionary)
- holiday_ops.gui.impl.lobby.popovers.ho_resources_convert_popover.HoResourcesConvertPopoverModel - **DECLARES_METHOD** -> holiday_ops.gui.impl.lobby.popovers.ho_resources_convert_popover.HoResourcesConvertPopoverModel.setResourceTypeTo (Runtime class dictionary)
- holiday_ops.gui.impl.lobby.popovers.ho_resources_convert_popover.HoResourcesConvertPopoverModel - **DECLARES_METHOD** -> holiday_ops.gui.impl.lobby.popovers.ho_resources_convert_popover.HoResourcesConvertPopoverModel.setIsExternal (Runtime class dictionary)
- holiday_ops.gui.impl.lobby.popovers.ho_resources_convert_popover.HoResourcesConvertPopoverModel - **DECLARES_METHOD** -> holiday_ops.gui.impl.lobby.popovers.ho_resources_convert_popover.HoResourcesConvertPopoverModel._initialize (Runtime class dictionary)
- holiday_ops.gui.impl.lobby.popovers.ho_resources_convert_popover.HoResourcesConvertPopoverModel - **DECLARES_METHOD** -> holiday_ops.gui.impl.lobby.popovers.ho_resources_convert_popover.HoResourcesConvertPopoverModel.setResourceTypeFrom (Runtime class dictionary)
- holiday_ops.gui.impl.lobby.popovers.ho_resources_convert_popover.HolidayOpsSoundsManager - **INHERITS** -> __builtin__.object (Runtime class __bases__)
- holiday_ops.gui.impl.lobby.popovers.ho_resources_convert_popover.HolidayOpsSoundsManager - **DECLARES_METHOD** -> holiday_ops.gui.impl.lobby.popovers.ho_resources_convert_popover.HolidayOpsSoundsManager.setGiftMachineState (Runtime class dictionary)
- holiday_ops.gui.impl.lobby.popovers.ho_resources_convert_popover.HolidayOpsSoundsManager - **DECLARES_METHOD** -> holiday_ops.gui.impl.lobby.popovers.ho_resources_convert_popover.HolidayOpsSoundsManager.setHangarPlaceFriends (Runtime class dictionary)
- holiday_ops.gui.impl.lobby.popovers.ho_resources_convert_popover.HolidayOpsSoundsManager - **DECLARES_METHOD** -> holiday_ops.gui.impl.lobby.popovers.ho_resources_convert_popover.HolidayOpsSoundsManager.setEnterViewState (Runtime class dictionary)
- holiday_ops.gui.impl.lobby.popovers.ho_resources_convert_popover.HolidayOpsSoundsManager - **DECLARES_METHOD** -> holiday_ops.gui.impl.lobby.popovers.ho_resources_convert_popover.HolidayOpsSoundsManager.setFriendHangarState (Runtime class dictionary)
- holiday_ops.gui.impl.lobby.popovers.ho_resources_convert_popover.HolidayOpsSoundsManager - **DECLARES_METHOD** -> holiday_ops.gui.impl.lobby.popovers.ho_resources_convert_popover.HolidayOpsSoundsManager.onEnterView (Runtime class dictionary)
- holiday_ops.gui.impl.lobby.popovers.ho_resources_convert_popover.HolidayOpsSoundsManager - **DECLARES_METHOD** -> holiday_ops.gui.impl.lobby.popovers.ho_resources_convert_popover.HolidayOpsSoundsManager.setOverlayState (Runtime class dictionary)
- holiday_ops.gui.impl.lobby.popovers.ho_resources_convert_popover.HolidayOpsSoundsManager - **DECLARES_METHOD** -> holiday_ops.gui.impl.lobby.popovers.ho_resources_convert_popover.HolidayOpsSoundsManager.setSwitch (Runtime class dictionary)
- holiday_ops.gui.impl.lobby.popovers.ho_resources_convert_popover.HolidayOpsSoundsManager - **DECLARES_METHOD** -> holiday_ops.gui.impl.lobby.popovers.ho_resources_convert_popover.HolidayOpsSoundsManager.setGiftMachineAnimState (Runtime class dictionary)
- holiday_ops.gui.impl.lobby.popovers.ho_resources_convert_popover.HolidayOpsSoundsManager - **DECLARES_METHOD** -> holiday_ops.gui.impl.lobby.popovers.ho_resources_convert_popover.HolidayOpsSoundsManager.setState (Runtime class dictionary)
- holiday_ops.gui.impl.lobby.popovers.ho_resources_convert_popover.HolidayOpsSoundsManager - **DECLARES_METHOD** -> holiday_ops.gui.impl.lobby.popovers.ho_resources_convert_popover.HolidayOpsSoundsManager._HolidayOpsSoundsManager__getValueByKey (Runtime class dictionary)
- holiday_ops.gui.impl.lobby.popovers.ho_resources_convert_popover.HolidayOpsSoundsManager - **DECLARES_METHOD** -> holiday_ops.gui.impl.lobby.popovers.ho_resources_convert_popover.HolidayOpsSoundsManager._HolidayOpsSoundsManager__getCustomStateGroup (Runtime class dictionary)
- holiday_ops.gui.impl.lobby.popovers.ho_resources_convert_popover.HolidayOpsSoundsManager - **DECLARES_METHOD** -> holiday_ops.gui.impl.lobby.popovers.ho_resources_convert_popover.HolidayOpsSoundsManager.setRTPC (Runtime class dictionary)
- holiday_ops.gui.impl.lobby.popovers.ho_resources_convert_popover.HolidayOpsSoundsManager - **DECLARES_METHOD** -> holiday_ops.gui.impl.lobby.popovers.ho_resources_convert_popover.HolidayOpsSoundsManager.clear (Runtime class dictionary)
- holiday_ops.gui.impl.lobby.popovers.ho_resources_convert_popover.HolidayOpsSoundsManager - **DECLARES_METHOD** -> holiday_ops.gui.impl.lobby.popovers.ho_resources_convert_popover.HolidayOpsSoundsManager.setHangarFilteredState (Runtime class dictionary)
- holiday_ops.gui.impl.lobby.popovers.ho_resources_convert_popover.HolidayOpsSoundsManager - **DECLARES_METHOD** -> holiday_ops.gui.impl.lobby.popovers.ho_resources_convert_popover.HolidayOpsSoundsManager.playEvent (Runtime class dictionary)
- holiday_ops.gui.impl.lobby.popovers.ho_resources_convert_popover.HolidayOpsSoundsManager - **DECLARES_METHOD** -> holiday_ops.gui.impl.lobby.popovers.ho_resources_convert_popover.HolidayOpsSoundsManager.onExitView (Runtime class dictionary)
- holiday_ops.gui.impl.lobby.popovers.ho_resources_convert_popover.HolidayOpsSoundsManager - **DECLARES_METHOD** -> holiday_ops.gui.impl.lobby.popovers.ho_resources_convert_popover.HolidayOpsSoundsManager._HolidayOpsSoundsManager__playEvent (Runtime class dictionary)
- holiday_ops.gui.impl.lobby.popovers.ho_resources_convert_popover.ILootBoxSystemController - **INHERITS** -> skeletons.gui.game_control.IGameController (Runtime class __bases__)
- holiday_ops.gui.impl.lobby.popovers.ho_resources_convert_popover.ILootBoxSystemController - **DECLARES_METHOD** -> holiday_ops.gui.impl.lobby.popovers.ho_resources_convert_popover.ILootBoxSystemController.useStats (Runtime class dictionary)
- holiday_ops.gui.impl.lobby.popovers.ho_resources_convert_popover.ILootBoxSystemController - **DECLARES_METHOD** -> holiday_ops.gui.impl.lobby.popovers.ho_resources_convert_popover.ILootBoxSystemController.getActiveEvents (Runtime class dictionary)
- holiday_ops.gui.impl.lobby.popovers.ho_resources_convert_popover.ILootBoxSystemController - **DECLARES_PROPERTY** -> holiday_ops.gui.impl.lobby.popovers.ho_resources_convert_popover.ILootBoxSystemController.eventNames (Runtime property descriptor)
- holiday_ops.gui.impl.lobby.popovers.ho_resources_convert_popover.ILootBoxSystemController - **DECLARES_PROPERTY** -> holiday_ops.gui.impl.lobby.popovers.ho_resources_convert_popover.ILootBoxSystemController.isLootBoxesAvailable (Runtime property descriptor)
- holiday_ops.gui.impl.lobby.popovers.ho_resources_convert_popover.ILootBoxSystemController - **DECLARES_METHOD** -> holiday_ops.gui.impl.lobby.popovers.ho_resources_convert_popover.ILootBoxSystemController.getBoxesInfo (Runtime class dictionary)
- holiday_ops.gui.impl.lobby.popovers.ho_resources_convert_popover.ILootBoxSystemController - **DECLARES_METHOD** -> holiday_ops.gui.impl.lobby.popovers.ho_resources_convert_popover.ILootBoxSystemController.setSetting (Runtime class dictionary)
- holiday_ops.gui.impl.lobby.popovers.ho_resources_convert_popover.ILootBoxSystemController - **DECLARES_METHOD** -> holiday_ops.gui.impl.lobby.popovers.ho_resources_convert_popover.ILootBoxSystemController.getBoxesIDs (Runtime class dictionary)
- holiday_ops.gui.impl.lobby.popovers.ho_resources_convert_popover.ILootBoxSystemController - **DECLARES_METHOD** -> holiday_ops.gui.impl.lobby.popovers.ho_resources_convert_popover.ILootBoxSystemController.getBoxesCountToGuaranteed (Runtime class dictionary)
- holiday_ops.gui.impl.lobby.popovers.ho_resources_convert_popover.ILootBoxSystemController - **DECLARES_METHOD** -> holiday_ops.gui.impl.lobby.popovers.ho_resources_convert_popover.ILootBoxSystemController.getPendingRerollRewards (Runtime class dictionary)
- holiday_ops.gui.impl.lobby.popovers.ho_resources_convert_popover.ILootBoxSystemController - **DECLARES_METHOD** -> holiday_ops.gui.impl.lobby.popovers.ho_resources_convert_popover.ILootBoxSystemController.getBoxInfo (Runtime class dictionary)
- holiday_ops.gui.impl.lobby.popovers.ho_resources_convert_popover.ILootBoxSystemController - **DECLARES_METHOD** -> holiday_ops.gui.impl.lobby.popovers.ho_resources_convert_popover.ILootBoxSystemController.getSetting (Runtime class dictionary)
- holiday_ops.gui.impl.lobby.popovers.ho_resources_convert_popover.ILootBoxSystemController - **DECLARES_METHOD** -> holiday_ops.gui.impl.lobby.popovers.ho_resources_convert_popover.ILootBoxSystemController.getBoxes (Runtime class dictionary)
- holiday_ops.gui.impl.lobby.popovers.ho_resources_convert_popover.ILootBoxSystemController - **DECLARES_METHOD** -> holiday_ops.gui.impl.lobby.popovers.ho_resources_convert_popover.ILootBoxSystemController.getBoxesCount (Runtime class dictionary)
- holiday_ops.gui.impl.lobby.popovers.ho_resources_convert_popover.ILootBoxSystemController - **DECLARES_METHOD** -> holiday_ops.gui.impl.lobby.popovers.ho_resources_convert_popover.ILootBoxSystemController.getActiveTime (Runtime class dictionary)
- holiday_ops.gui.impl.lobby.popovers.ho_resources_convert_popover.ILootBoxSystemController - **DECLARES_METHOD** -> holiday_ops.gui.impl.lobby.popovers.ho_resources_convert_popover.ILootBoxSystemController.getStatistics (Runtime class dictionary)
- holiday_ops.gui.impl.lobby.popovers.ho_resources_convert_popover.ILootBoxSystemController - **DECLARES_METHOD** -> holiday_ops.gui.impl.lobby.popovers.ho_resources_convert_popover.ILootBoxSystemController.isEnoughMoneyForReroll (Runtime class dictionary)
- holiday_ops.gui.impl.lobby.popovers.ho_resources_convert_popover.ILootBoxSystemController - **DECLARES_METHOD** -> holiday_ops.gui.impl.lobby.popovers.ho_resources_convert_popover.ILootBoxSystemController.getActiveBoxes (Runtime class dictionary)
- holiday_ops.gui.impl.lobby.popovers.ho_resources_convert_popover.ILootBoxSystemController - **DECLARES_METHOD** -> holiday_ops.gui.impl.lobby.popovers.ho_resources_convert_popover.ILootBoxSystemController.isActive (Runtime class dictionary)
- holiday_ops.gui.impl.lobby.popovers.ho_resources_convert_popover.ILootBoxSystemController - **DECLARES_PROPERTY** -> holiday_ops.gui.impl.lobby.popovers.ho_resources_convert_popover.ILootBoxSystemController.mainEntryPoint (Runtime property descriptor)
- holiday_ops.gui.impl.lobby.popovers.ho_resources_convert_popover.ILootBoxSystemController - **DECLARES_METHOD** -> holiday_ops.gui.impl.lobby.popovers.ho_resources_convert_popover.ILootBoxSystemController.getBoxInfoByCategory (Runtime class dictionary)
- holiday_ops.gui.impl.lobby.popovers.ho_resources_convert_popover.ILootBoxSystemController - **DECLARES_METHOD** -> holiday_ops.gui.impl.lobby.popovers.ho_resources_convert_popover.ILootBoxSystemController.getBox (Runtime class dictionary)
- holiday_ops.gui.impl.lobby.popovers.ho_resources_convert_popover.ILootBoxSystemController - **DECLARES_METHOD** -> holiday_ops.gui.impl.lobby.popovers.ho_resources_convert_popover.ILootBoxSystemController.isAvailable (Runtime class dictionary)
- holiday_ops.gui.impl.lobby.popovers.ho_resources_convert_popover.ILootBoxSystemController - **DECLARES_METHOD** -> holiday_ops.gui.impl.lobby.popovers.ho_resources_convert_popover.ILootBoxSystemController.resetStatistics (Runtime class dictionary)
- holiday_ops.gui.impl.lobby.popovers.ho_resources_convert_popover.ILootBoxSystemController - **DECLARES_METHOD** -> holiday_ops.gui.impl.lobby.popovers.ho_resources_convert_popover.ILootBoxSystemController.isEnabled (Runtime class dictionary)
- holiday_ops.gui.impl.lobby.popovers.ho_resources_convert_popover.ILootBoxSystemController - **DECLARES_METHOD** -> holiday_ops.gui.impl.lobby.popovers.ho_resources_convert_popover.ILootBoxSystemController.getBoxesPriority (Runtime class dictionary)
- holiday_ops.gui.impl.lobby.popovers.ho_resources_convert_popover - **IMPORTS** -> helpers.dependency (Runtime module namespace reference)
- holiday_ops.gui.impl.lobby.popovers.ho_resources_convert_popover.IHolidayOpsController - **INHERITS** -> skeletons.gui.game_control.IFestivityController (Runtime class __bases__)
- holiday_ops.gui.impl.lobby.popovers.ho_resources_convert_popover.IHolidayOpsController - **DECLARES_METHOD** -> holiday_ops.gui.impl.lobby.popovers.ho_resources_convert_popover.IHolidayOpsController.setLastViewedTab (Runtime class dictionary)
- holiday_ops.gui.impl.lobby.popovers.ho_resources_convert_popover.IHolidayOpsController - **DECLARES_METHOD** -> holiday_ops.gui.impl.lobby.popovers.ho_resources_convert_popover.IHolidayOpsController.setWidgetLevelUpAnimationEnd (Runtime class dictionary)
- holiday_ops.gui.impl.lobby.popovers.ho_resources_convert_popover.IHolidayOpsController - **DECLARES_PROPERTY** -> holiday_ops.gui.impl.lobby.popovers.ho_resources_convert_popover.IHolidayOpsController.customizationObjects (Runtime property descriptor)
- holiday_ops.gui.impl.lobby.popovers.ho_resources_convert_popover.IHolidayOpsController - **DECLARES_METHOD** -> holiday_ops.gui.impl.lobby.popovers.ho_resources_convert_popover.IHolidayOpsController.isSacksMarkerShown (Runtime class dictionary)
- holiday_ops.gui.impl.lobby.popovers.ho_resources_convert_popover.IHolidayOpsController - **DECLARES_METHOD** -> holiday_ops.gui.impl.lobby.popovers.ho_resources_convert_popover.IHolidayOpsController.sendSeenToys (Runtime class dictionary)
- holiday_ops.gui.impl.lobby.popovers.ho_resources_convert_popover.IHolidayOpsController - **DECLARES_METHOD** -> holiday_ops.gui.impl.lobby.popovers.ho_resources_convert_popover.IHolidayOpsController.isEnabled (Runtime class dictionary)
- holiday_ops.gui.impl.lobby.popovers.ho_resources_convert_popover.IHolidayOpsController - **DECLARES_METHOD** -> holiday_ops.gui.impl.lobby.popovers.ho_resources_convert_popover.IHolidayOpsController.isSuspended (Runtime class dictionary)
- holiday_ops.gui.impl.lobby.popovers.ho_resources_convert_popover.IHolidayOpsController - **DECLARES_METHOD** -> holiday_ops.gui.impl.lobby.popovers.ho_resources_convert_popover.IHolidayOpsController.setCustomizationObjectLevelUp (Runtime class dictionary)
- holiday_ops.gui.impl.lobby.popovers.ho_resources_convert_popover.IHolidayOpsController - **DECLARES_METHOD** -> holiday_ops.gui.impl.lobby.popovers.ho_resources_convert_popover.IHolidayOpsController.getSlotDescrs (Runtime class dictionary)
- holiday_ops.gui.impl.lobby.popovers.ho_resources_convert_popover.IHolidayOpsController - **DECLARES_METHOD** -> holiday_ops.gui.impl.lobby.popovers.ho_resources_convert_popover.IHolidayOpsController.getHangToyEffectEnabled (Runtime class dictionary)
- holiday_ops.gui.impl.lobby.popovers.ho_resources_convert_popover.IHolidayOpsController - **DECLARES_PROPERTY** -> holiday_ops.gui.impl.lobby.popovers.ho_resources_convert_popover.IHolidayOpsController.resourceCollecting (Runtime property descriptor)
- holiday_ops.gui.impl.lobby.popovers.ho_resources_convert_popover.IHolidayOpsController - **DECLARES_METHOD** -> holiday_ops.gui.impl.lobby.popovers.ho_resources_convert_popover.IHolidayOpsController.setPiggyTokensCount (Runtime class dictionary)
- holiday_ops.gui.impl.lobby.popovers.ho_resources_convert_popover.IHolidayOpsController - **DECLARES_METHOD** -> holiday_ops.gui.impl.lobby.popovers.ho_resources_convert_popover.IHolidayOpsController.isRestoringSlots (Runtime class dictionary)
- holiday_ops.gui.impl.lobby.popovers.ho_resources_convert_popover.IHolidayOpsController - **DECLARES_METHOD** -> holiday_ops.gui.impl.lobby.popovers.ho_resources_convert_popover.IHolidayOpsController.showStateMessage (Runtime class dictionary)
- holiday_ops.gui.impl.lobby.popovers.ho_resources_convert_popover.IHolidayOpsController - **DECLARES_METHOD** -> holiday_ops.gui.impl.lobby.popovers.ho_resources_convert_popover.IHolidayOpsController.getFirstNonReceivedMarketPlaceCollectionData (Runtime class dictionary)
- holiday_ops.gui.impl.lobby.popovers.ho_resources_convert_popover.IHolidayOpsController - **DECLARES_METHOD** -> holiday_ops.gui.impl.lobby.popovers.ho_resources_convert_popover.IHolidayOpsController.getHangarEdgeColor (Runtime class dictionary)
- holiday_ops.gui.impl.lobby.popovers.ho_resources_convert_popover.IHolidayOpsController - **DECLARES_PROPERTY** -> holiday_ops.gui.impl.lobby.popovers.ho_resources_convert_popover.IHolidayOpsController.sacksHelper (Runtime property descriptor)
- holiday_ops.gui.impl.lobby.popovers.ho_resources_convert_popover.IHolidayOpsController - **DECLARES_METHOD** -> holiday_ops.gui.impl.lobby.popovers.ho_resources_convert_popover.IHolidayOpsController.setFriendsResourcesFinishVisited (Runtime class dictionary)
- holiday_ops.gui.impl.lobby.popovers.ho_resources_convert_popover.IHolidayOpsController - **DECLARES_METHOD** -> holiday_ops.gui.impl.lobby.popovers.ho_resources_convert_popover.IHolidayOpsController.checkForNewToys (Runtime class dictionary)
- holiday_ops.gui.impl.lobby.popovers.ho_resources_convert_popover.IHolidayOpsController - **DECLARES_METHOD** -> holiday_ops.gui.impl.lobby.popovers.ho_resources_convert_popover.IHolidayOpsController.getAllCollectedToysId (Runtime class dictionary)
- holiday_ops.gui.impl.lobby.popovers.ho_resources_convert_popover.IHolidayOpsController - **DECLARES_METHOD** -> holiday_ops.gui.impl.lobby.popovers.ho_resources_convert_popover.IHolidayOpsController.getToyDescr (Runtime class dictionary)
- holiday_ops.gui.impl.lobby.popovers.ho_resources_convert_popover.IHolidayOpsController - **DECLARES_METHOD** -> holiday_ops.gui.impl.lobby.popovers.ho_resources_convert_popover.IHolidayOpsController.getNumberOfSlotsByType (Runtime class dictionary)
- holiday_ops.gui.impl.lobby.popovers.ho_resources_convert_popover.IHolidayOpsController - **DECLARES_METHOD** -> holiday_ops.gui.impl.lobby.popovers.ho_resources_convert_popover.IHolidayOpsController.setIsPiggyOpenAnimationTriggered (Runtime class dictionary)
- holiday_ops.gui.impl.lobby.popovers.ho_resources_convert_popover.IHolidayOpsController - **DECLARES_METHOD** -> holiday_ops.gui.impl.lobby.popovers.ho_resources_convert_popover.IHolidayOpsController.setResourceTypeFrom (Runtime class dictionary)
- holiday_ops.gui.impl.lobby.popovers.ho_resources_convert_popover.IHolidayOpsController - **DECLARES_METHOD** -> holiday_ops.gui.impl.lobby.popovers.ho_resources_convert_popover.IHolidayOpsController.setIsResourcesFinishVisited (Runtime class dictionary)
- holiday_ops.gui.impl.lobby.popovers.ho_resources_convert_popover.IHolidayOpsController - **DECLARES_METHOD** -> holiday_ops.gui.impl.lobby.popovers.ho_resources_convert_popover.IHolidayOpsController.chooseXPBonus (Runtime class dictionary)
- holiday_ops.gui.impl.lobby.popovers.ho_resources_convert_popover.IHolidayOpsController - **DECLARES_METHOD** -> holiday_ops.gui.impl.lobby.popovers.ho_resources_convert_popover.IHolidayOpsController.getInstalledToyInSlot (Runtime class dictionary)
- holiday_ops.gui.impl.lobby.popovers.ho_resources_convert_popover.IHolidayOpsController - **DECLARES_METHOD** -> holiday_ops.gui.impl.lobby.popovers.ho_resources_convert_popover.IHolidayOpsController.getResourceTypeFrom (Runtime class dictionary)
- holiday_ops.gui.impl.lobby.popovers.ho_resources_convert_popover.IHolidayOpsController - **DECLARES_METHOD** -> holiday_ops.gui.impl.lobby.popovers.ho_resources_convert_popover.IHolidayOpsController.setSomethingVisited (Runtime class dictionary)
- holiday_ops.gui.impl.lobby.popovers.ho_resources_convert_popover.IHolidayOpsController - **DECLARES_METHOD** -> holiday_ops.gui.impl.lobby.popovers.ho_resources_convert_popover.IHolidayOpsController.isMaxAtmosphereLevel (Runtime class dictionary)
- holiday_ops.gui.impl.lobby.popovers.ho_resources_convert_popover.IHolidayOpsController - **DECLARES_METHOD** -> holiday_ops.gui.impl.lobby.popovers.ho_resources_convert_popover.IHolidayOpsController.getTokenCount (Runtime class dictionary)
- holiday_ops.gui.impl.lobby.popovers.ho_resources_convert_popover.IHolidayOpsController - **DECLARES_METHOD** -> holiday_ops.gui.impl.lobby.popovers.ho_resources_convert_popover.IHolidayOpsController.setHangToyEffectEnabled (Runtime class dictionary)
- holiday_ops.gui.impl.lobby.popovers.ho_resources_convert_popover.IHolidayOpsController - **DECLARES_METHOD** -> holiday_ops.gui.impl.lobby.popovers.ho_resources_convert_popover.IHolidayOpsController.getEnvironmentState (Runtime class dictionary)
- holiday_ops.gui.impl.lobby.popovers.ho_resources_convert_popover.IHolidayOpsController - **DECLARES_METHOD** -> holiday_ops.gui.impl.lobby.popovers.ho_resources_convert_popover.IHolidayOpsController.getResourceTypeTo (Runtime class dictionary)
- holiday_ops.gui.impl.lobby.popovers.ho_resources_convert_popover.IHolidayOpsController - **DECLARES_PROPERTY** -> holiday_ops.gui.impl.lobby.popovers.ho_resources_convert_popover.IHolidayOpsController.surpriseBannerHelper (Runtime property descriptor)
- holiday_ops.gui.impl.lobby.popovers.ho_resources_convert_popover.IHolidayOpsController - **DECLARES_PROPERTY** -> holiday_ops.gui.impl.lobby.popovers.ho_resources_convert_popover.IHolidayOpsController.serverSettings (Runtime property descriptor)
- holiday_ops.gui.impl.lobby.popovers.ho_resources_convert_popover.IHolidayOpsController - **DECLARES_METHOD** -> holiday_ops.gui.impl.lobby.popovers.ho_resources_convert_popover.IHolidayOpsController.getHangarNameMask (Runtime class dictionary)
- holiday_ops.gui.impl.lobby.popovers.ho_resources_convert_popover.IHolidayOpsController - **DECLARES_METHOD** -> holiday_ops.gui.impl.lobby.popovers.ho_resources_convert_popover.IHolidayOpsController.getLevel (Runtime class dictionary)
- holiday_ops.gui.impl.lobby.popovers.ho_resources_convert_popover.IHolidayOpsController - **DECLARES_METHOD** -> holiday_ops.gui.impl.lobby.popovers.ho_resources_convert_popover.IHolidayOpsController.setIsSacksMarker (Runtime class dictionary)
- holiday_ops.gui.impl.lobby.popovers.ho_resources_convert_popover.IHolidayOpsController - **DECLARES_METHOD** -> holiday_ops.gui.impl.lobby.popovers.ho_resources_convert_popover.IHolidayOpsController.isFinished (Runtime class dictionary)
- holiday_ops.gui.impl.lobby.popovers.ho_resources_convert_popover.IHolidayOpsController - **DECLARES_METHOD** -> holiday_ops.gui.impl.lobby.popovers.ho_resources_convert_popover.IHolidayOpsController.getIsResourcesFinishVisited (Runtime class dictionary)
- holiday_ops.gui.impl.lobby.popovers.ho_resources_convert_popover.IHolidayOpsController - **DECLARES_PROPERTY** -> holiday_ops.gui.impl.lobby.popovers.ho_resources_convert_popover.IHolidayOpsController.currencies (Runtime property descriptor)
- holiday_ops.gui.impl.lobby.popovers.ho_resources_convert_popover.IHolidayOpsController - **DECLARES_METHOD** -> holiday_ops.gui.impl.lobby.popovers.ho_resources_convert_popover.IHolidayOpsController.getToysBySlot (Runtime class dictionary)
- holiday_ops.gui.impl.lobby.popovers.ho_resources_convert_popover.IHolidayOpsController - **DECLARES_METHOD** -> holiday_ops.gui.impl.lobby.popovers.ho_resources_convert_popover.IHolidayOpsController.isSackOwnerTokenReceived (Runtime class dictionary)
- holiday_ops.gui.impl.lobby.popovers.ho_resources_convert_popover.IHolidayOpsController - **DECLARES_METHOD** -> holiday_ops.gui.impl.lobby.popovers.ho_resources_convert_popover.IHolidayOpsController.checkForNewToysByType (Runtime class dictionary)
- holiday_ops.gui.impl.lobby.popovers.ho_resources_convert_popover.IHolidayOpsController - **DECLARES_METHOD** -> holiday_ops.gui.impl.lobby.popovers.ho_resources_convert_popover.IHolidayOpsController.prepareNotifications (Runtime class dictionary)
- holiday_ops.gui.impl.lobby.popovers.ho_resources_convert_popover.IHolidayOpsController - **DECLARES_METHOD** -> holiday_ops.gui.impl.lobby.popovers.ho_resources_convert_popover.IHolidayOpsController.isTokenReceived (Runtime class dictionary)
- holiday_ops.gui.impl.lobby.popovers.ho_resources_convert_popover.IHolidayOpsController - **DECLARES_METHOD** -> holiday_ops.gui.impl.lobby.popovers.ho_resources_convert_popover.IHolidayOpsController.isDogObtainTokenReceived (Runtime class dictionary)
- holiday_ops.gui.impl.lobby.popovers.ho_resources_convert_popover.IHolidayOpsController - **DECLARES_PROPERTY** -> holiday_ops.gui.impl.lobby.popovers.ho_resources_convert_popover.IHolidayOpsController.requester (Runtime property descriptor)
- holiday_ops.gui.impl.lobby.popovers.ho_resources_convert_popover.IHolidayOpsController - **DECLARES_METHOD** -> holiday_ops.gui.impl.lobby.popovers.ho_resources_convert_popover.IHolidayOpsController.convertResources (Runtime class dictionary)
- holiday_ops.gui.impl.lobby.popovers.ho_resources_convert_popover.IHolidayOpsController - **DECLARES_METHOD** -> holiday_ops.gui.impl.lobby.popovers.ho_resources_convert_popover.IHolidayOpsController.getLastViewedTab (Runtime class dictionary)
- holiday_ops.gui.impl.lobby.popovers.ho_resources_convert_popover.IHolidayOpsController - **DECLARES_METHOD** -> holiday_ops.gui.impl.lobby.popovers.ho_resources_convert_popover.IHolidayOpsController.hangToy (Runtime class dictionary)
- holiday_ops.gui.impl.lobby.popovers.ho_resources_convert_popover.IHolidayOpsController - **DECLARES_METHOD** -> holiday_ops.gui.impl.lobby.popovers.ho_resources_convert_popover.IHolidayOpsController.getPiggyTokensCount (Runtime class dictionary)
- holiday_ops.gui.impl.lobby.popovers.ho_resources_convert_popover.IHolidayOpsController - **DECLARES_METHOD** -> holiday_ops.gui.impl.lobby.popovers.ho_resources_convert_popover.IHolidayOpsController.getFriendsResourcesFinishVisited (Runtime class dictionary)
- holiday_ops.gui.impl.lobby.popovers.ho_resources_convert_popover.IHolidayOpsController - **DECLARES_METHOD** -> holiday_ops.gui.impl.lobby.popovers.ho_resources_convert_popover.IHolidayOpsController.getIsPiggyOpenAnimationTriggered (Runtime class dictionary)
- holiday_ops.gui.impl.lobby.popovers.ho_resources_convert_popover.IHolidayOpsController - **DECLARES_METHOD** -> holiday_ops.gui.impl.lobby.popovers.ho_resources_convert_popover.IHolidayOpsController.setResourceTypeTo (Runtime class dictionary)
- holiday_ops.gui.impl.lobby.popovers.ho_resources_convert_popover.IHolidayOpsController - **DECLARES_METHOD** -> holiday_ops.gui.impl.lobby.popovers.ho_resources_convert_popover.IHolidayOpsController.checkForNewToysInSlot (Runtime class dictionary)
- holiday_ops.gui.impl.lobby.popovers.ho_resources_convert_popover.NewYearLootBoxes - **INHERITS** -> shared_utils.CONST_CONTAINER (Runtime class __bases__)
- holiday_ops.gui.impl.lobby.popovers.ho_resources_convert_popover.HoResourceModel - **INHERITS** -> frameworks.wulf.view.view_model.ViewModel (Runtime class __bases__)
- holiday_ops.gui.impl.lobby.popovers.ho_resources_convert_popover.HoResourceModel - **DECLARES_METHOD** -> holiday_ops.gui.impl.lobby.popovers.ho_resources_convert_popover.HoResourceModel.setValue (Runtime class dictionary)
- holiday_ops.gui.impl.lobby.popovers.ho_resources_convert_popover.HoResourceModel - **DECLARES_METHOD** -> holiday_ops.gui.impl.lobby.popovers.ho_resources_convert_popover.HoResourceModel._initialize (Runtime class dictionary)
- holiday_ops.gui.impl.lobby.popovers.ho_resources_convert_popover.HoResourceModel - **DECLARES_METHOD** -> holiday_ops.gui.impl.lobby.popovers.ho_resources_convert_popover.HoResourceModel.getType (Runtime class dictionary)
- holiday_ops.gui.impl.lobby.popovers.ho_resources_convert_popover.HoResourceModel - **DECLARES_METHOD** -> holiday_ops.gui.impl.lobby.popovers.ho_resources_convert_popover.HoResourceModel.getValue (Runtime class dictionary)
- holiday_ops.gui.impl.lobby.popovers.ho_resources_convert_popover.HoResourceModel - **DECLARES_METHOD** -> holiday_ops.gui.impl.lobby.popovers.ho_resources_convert_popover.HoResourceModel.setType (Runtime class dictionary)
- holiday_ops.gui.impl.lobby.popovers.ho_resources_convert_popover.DailyTabs - **INHERITS** -> __builtin__.object (Runtime class __bases__)
- holiday_ops.gui.impl.lobby.popovers.ho_resources_convert_popover.HOResourcesConvertPopover - **INHERITS** -> gui.impl.pub.view_impl.PopOverViewImpl (Runtime class __bases__)
- holiday_ops.gui.impl.lobby.popovers.ho_resources_convert_popover.HOResourcesConvertPopover - **DECLARES_METHOD** -> holiday_ops.gui.impl.lobby.popovers.ho_resources_convert_popover.HOResourcesConvertPopover._finalize (Runtime class dictionary)
- holiday_ops.gui.impl.lobby.popovers.ho_resources_convert_popover.HOResourcesConvertPopover - **DECLARES_METHOD** -> holiday_ops.gui.impl.lobby.popovers.ho_resources_convert_popover.HOResourcesConvertPopover._HOResourcesConvertPopover__checkConvertResult (Runtime class dictionary)
- holiday_ops.gui.impl.lobby.popovers.ho_resources_convert_popover.HOResourcesConvertPopover - **DECLARES_METHOD** -> holiday_ops.gui.impl.lobby.popovers.ho_resources_convert_popover.HOResourcesConvertPopover._HOResourcesConvertPopover__updateAvailableResources (Runtime class dictionary)
- holiday_ops.gui.impl.lobby.popovers.ho_resources_convert_popover.HOResourcesConvertPopover - **DECLARES_METHOD** -> holiday_ops.gui.impl.lobby.popovers.ho_resources_convert_popover.HOResourcesConvertPopover._HOResourcesConvertPopover__onConvertClick (Runtime class dictionary)
- holiday_ops.gui.impl.lobby.popovers.ho_resources_convert_popover.HOResourcesConvertPopover - **DECLARES_PROPERTY** -> holiday_ops.gui.impl.lobby.popovers.ho_resources_convert_popover.HOResourcesConvertPopover.viewModel (Runtime property descriptor)
- holiday_ops.gui.impl.lobby.popovers.ho_resources_convert_popover.HOResourcesConvertPopover - **DECLARES_METHOD** -> holiday_ops.gui.impl.lobby.popovers.ho_resources_convert_popover.HOResourcesConvertPopover._onGoToRewardKits (Runtime class dictionary)
- holiday_ops.gui.impl.lobby.popovers.ho_resources_convert_popover.HOResourcesConvertPopover - **DECLARES_METHOD** -> holiday_ops.gui.impl.lobby.popovers.ho_resources_convert_popover.HOResourcesConvertPopover._getEvents (Runtime class dictionary)
- holiday_ops.gui.impl.lobby.popovers.ho_resources_convert_popover.HOResourcesConvertPopover - **DECLARES_METHOD** -> holiday_ops.gui.impl.lobby.popovers.ho_resources_convert_popover.HOResourcesConvertPopover._onGoToQuests (Runtime class dictionary)
- holiday_ops.gui.impl.lobby.popovers.ho_resources_convert_popover.HOResourcesConvertPopover - **DECLARES_METHOD** -> holiday_ops.gui.impl.lobby.popovers.ho_resources_convert_popover.HOResourcesConvertPopover._convert (Runtime class dictionary)
- holiday_ops.gui.impl.lobby.popovers.ho_resources_convert_popover.HOResourcesConvertPopover - **DECLARES_METHOD** -> holiday_ops.gui.impl.lobby.popovers.ho_resources_convert_popover.HOResourcesConvertPopover._HOResourcesConvertPopover__updateWallet (Runtime class dictionary)
- holiday_ops.gui.impl.lobby.popovers.ho_resources_convert_popover.HOResourcesConvertPopover - **DECLARES_METHOD** -> holiday_ops.gui.impl.lobby.popovers.ho_resources_convert_popover.HOResourcesConvertPopover._onLoading (Runtime class dictionary)
- holiday_ops.gui.impl.lobby.popovers.ho_resources_convert_popover.HOResourcesConvertPopover - **DECLARES_METHOD** -> holiday_ops.gui.impl.lobby.popovers.ho_resources_convert_popover.HOResourcesConvertPopover._initialize (Runtime class dictionary)
- holiday_ops.gui.impl.lobby.popovers.ho_resources_convert_popover.HOResourcesConvertPopover - **DECLARES_METHOD** -> holiday_ops.gui.impl.lobby.popovers.ho_resources_convert_popover.HOResourcesConvertPopover.createToolTipContent (Runtime class dictionary)
- holiday_ops.gui.impl.lobby.popovers.ho_resources_convert_popover.HOResourcesConvertPopover - **DECLARES_METHOD** -> holiday_ops.gui.impl.lobby.popovers.ho_resources_convert_popover.HOResourcesConvertPopover._HOResourcesConvertPopover__onChangeResourcesType (Runtime class dictionary)
- holiday_ops.gui.impl.lobby.popovers.ho_resources_convert_popover.HOResourcesConvertPopover - **DECLARES_METHOD** -> holiday_ops.gui.impl.lobby.popovers.ho_resources_convert_popover.HOResourcesConvertPopover._HOResourcesConvertPopover__updateBoxesAvailability (Runtime class dictionary)
- holiday_ops.gui.impl.lobby.popovers.ho_resources_convert_popover.PopOverViewImpl - **INHERITS** -> gui.impl.pub.view_impl.ViewImpl (Runtime class __bases__)
- holiday_ops.gui.impl.lobby.popovers.ho_resources_convert_popover.PopOverViewImpl - **DECLARES_PROPERTY** -> holiday_ops.gui.impl.lobby.popovers.ho_resources_convert_popover.PopOverViewImpl.isCloseBtnVisible (Runtime property descriptor)
- holiday_ops.gui.impl.lobby.popovers.ho_resources_convert_popover.ViewSettings - **INHERITS** -> py2to3.patched_typing.Generic (Runtime class __bases__)
- holiday_ops.gui.impl.lobby.popovers.ho_resources_convert_popover.ViewSettings - **DECLARES_PROPERTY** -> holiday_ops.gui.impl.lobby.popovers.ho_resources_convert_popover.ViewSettings.sharedLayoutID (Runtime property descriptor)
- holiday_ops.gui.impl.lobby.popovers.ho_resources_convert_popover.ViewSettings - **DECLARES_PROPERTY** -> holiday_ops.gui.impl.lobby.popovers.ho_resources_convert_popover.ViewSettings.layoutID (Runtime property descriptor)
- holiday_ops.gui.impl.lobby.popovers.ho_resources_convert_popover.ViewSettings - **DECLARES_METHOD** -> holiday_ops.gui.impl.lobby.popovers.ho_resources_convert_popover.ViewSettings.clear (Runtime class dictionary)
- holiday_ops.gui.impl.lobby.popovers.ho_resources_convert_popover.ViewSettings - **DECLARES_PROPERTY** -> holiday_ops.gui.impl.lobby.popovers.ho_resources_convert_popover.ViewSettings.flags (Runtime property descriptor)
- holiday_ops.gui.impl.lobby.popovers.ho_resources_convert_popover.ViewSettings - **DECLARES_PROPERTY** -> holiday_ops.gui.impl.lobby.popovers.ho_resources_convert_popover.ViewSettings.proxy (Runtime property descriptor)
- holiday_ops.gui.impl.lobby.popovers.ho_resources_convert_popover.ViewSettings - **DECLARES_PROPERTY** -> holiday_ops.gui.impl.lobby.popovers.ho_resources_convert_popover.ViewSettings.model (Runtime property descriptor)
- holiday_ops.gui.impl.lobby.popovers.ho_resources_convert_popover.IWalletController - **INHERITS** -> skeletons.gui.game_control.IGameController (Runtime class __bases__)
- holiday_ops.gui.impl.lobby.popovers.ho_resources_convert_popover.IWalletController - **DECLARES_PROPERTY** -> holiday_ops.gui.impl.lobby.popovers.ho_resources_convert_popover.IWalletController.status (Runtime property descriptor)
- holiday_ops.gui.impl.lobby.popovers.ho_resources_convert_popover.IWalletController - **DECLARES_PROPERTY** -> holiday_ops.gui.impl.lobby.popovers.ho_resources_convert_popover.IWalletController.componentsStatuses (Runtime property descriptor)
- holiday_ops.gui.impl.lobby.popovers.ho_resources_convert_popover.IWalletController - **DECLARES_PROPERTY** -> holiday_ops.gui.impl.lobby.popovers.ho_resources_convert_popover.IWalletController.isAvailable (Runtime property descriptor)
- holiday_ops.gui.impl.lobby.popovers.ho_resources_convert_popover.IWalletController - **DECLARES_PROPERTY** -> holiday_ops.gui.impl.lobby.popovers.ho_resources_convert_popover.IWalletController.isNotAvailable (Runtime property descriptor)
- holiday_ops.gui.impl.lobby.popovers.ho_resources_convert_popover.IWalletController - **DECLARES_PROPERTY** -> holiday_ops.gui.impl.lobby.popovers.ho_resources_convert_popover.IWalletController.isSyncing (Runtime property descriptor)
- holiday_ops.gui.impl.lobby.popovers.ho_resources_convert_popover - **IMPORTS** -> gui.shared.utils.decorators (Runtime module namespace reference)
- holiday_ops.gui.impl.lobby.popovers.ho_resources_convert_popover.ConvertResourcesProcessor - **INHERITS** -> gui.shared.gui_items.processors.Processor (Runtime class __bases__)
- holiday_ops.gui.impl.lobby.popovers.ho_resources_convert_popover.ConvertResourcesProcessor - **DECLARES_METHOD** -> holiday_ops.gui.impl.lobby.popovers.ho_resources_convert_popover.ConvertResourcesProcessor._successHandler (Runtime class dictionary)
- holiday_ops.gui.impl.lobby.popovers.ho_resources_convert_popover.ConvertResourcesProcessor - **DECLARES_METHOD** -> holiday_ops.gui.impl.lobby.popovers.ho_resources_convert_popover.ConvertResourcesProcessor._request (Runtime class dictionary)
- holiday_ops.gui.impl.lobby.popovers.ho_resources_convert_popover.ConvertResourcesProcessor - **DECLARES_METHOD** -> holiday_ops.gui.impl.lobby.popovers.ho_resources_convert_popover.ConvertResourcesProcessor._errorHandler (Runtime class dictionary)