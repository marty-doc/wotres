# last_stand.gui.impl.lobby.tooltips.event_banner_tooltip

- **Source:** REPL
- **Source Status:** CONFIRMED
- **Topic:** User Interface
- **Identifier:** REPL://module/last_stand.gui.impl.lobby.tooltips.event_banner_tooltip
- **Objects:** 60
- **Updated:** 2026-12-02 11:21:03

## Objects

### last_stand.gui.impl.lobby.tooltips.event_banner_tooltip

- Type: module
- Evidence Levels: CONFIRMED

**Representation:**

last_stand/scripts/client/last_stand/gui/impl/lobby/tooltips/event_banner_tooltip.pyc

**Attributes and Metadata (JSON):**

{
  "attribute_count": 18, 
  "attribute_names": [
    "EventBannerTooltipView", 
    "EventBannerViewModel", 
    "ILSController", 
    "PERFORMANCE_MAP", 
    "PerformanceGroup", 
    "PerformanceRiskEnum", 
    "R", 
    "ViewImpl", 
    "ViewSettings", 
    "absolute_import", 
    "dependency", 
    "time_utils"
  ]
}

**Additional Topics:** Equipment and Consumables, Events and Handlers

### last_stand.gui.impl.lobby.tooltips.event_banner_tooltip.EventBannerTooltipView

- Type: class
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "attribute_count": 13, 
  "attribute_names": [
    "_EventBannerTooltipView__performanceRisk", 
    "_abc_cache", 
    "_abc_negative_cache", 
    "_abc_negative_cache_version", 
    "_abc_registry", 
    "_onLoading", 
    "lsCtrl", 
    "viewModel"
  ], 
  "bases": [
    "gui.impl.pub.view_impl.ViewImpl"
  ]
}

**Additional Topics:** Equipment and Consumables, Events and Handlers

### last_stand.gui.impl.lobby.tooltips.event_banner_tooltip.EventBannerTooltipView._onLoading

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, *args, **kwargs)

**Attributes and Metadata (JSON):**

{
  "owner_class": "last_stand.gui.impl.lobby.tooltips.event_banner_tooltip.EventBannerTooltipView"
}

**Additional Topics:** Equipment and Consumables, Events and Handlers

### last_stand.gui.impl.lobby.tooltips.event_banner_tooltip.EventBannerTooltipView.viewModel

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "last_stand.gui.impl.lobby.tooltips.event_banner_tooltip.EventBannerTooltipView"
}

**Additional Topics:** Battle Modes and Scenarios, Equipment and Consumables, Events and Handlers

### last_stand.gui.impl.lobby.tooltips.event_banner_tooltip.EventBannerViewModel

- Type: class
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "attribute_count": 12, 
  "attribute_names": [
    "_initialize", 
    "getDate", 
    "getEndDate", 
    "getPerformanceRisk", 
    "onClick", 
    "setDate", 
    "setEndDate", 
    "setPerformanceRisk"
  ], 
  "bases": [
    "frameworks.wulf.view.view_model.ViewModel"
  ]
}

**Additional Topics:** Battle Modes and Scenarios, Equipment and Consumables, Events and Handlers

### last_stand.gui.impl.lobby.tooltips.event_banner_tooltip.EventBannerViewModel._initialize

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "last_stand.gui.impl.lobby.tooltips.event_banner_tooltip.EventBannerViewModel"
}

**Additional Topics:** Battle Modes and Scenarios, Equipment and Consumables, Events and Handlers

### last_stand.gui.impl.lobby.tooltips.event_banner_tooltip.EventBannerViewModel.getDate

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "last_stand.gui.impl.lobby.tooltips.event_banner_tooltip.EventBannerViewModel"
}

**Additional Topics:** Battle Modes and Scenarios, Equipment and Consumables, Events and Handlers

### last_stand.gui.impl.lobby.tooltips.event_banner_tooltip.EventBannerViewModel.getEndDate

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "last_stand.gui.impl.lobby.tooltips.event_banner_tooltip.EventBannerViewModel"
}

**Additional Topics:** Battle Modes and Scenarios, Equipment and Consumables, Events and Handlers

### last_stand.gui.impl.lobby.tooltips.event_banner_tooltip.EventBannerViewModel.getPerformanceRisk

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "last_stand.gui.impl.lobby.tooltips.event_banner_tooltip.EventBannerViewModel"
}

**Additional Topics:** Statistics and Analytics, Battle Modes and Scenarios, Equipment and Consumables, Events and Handlers

### last_stand.gui.impl.lobby.tooltips.event_banner_tooltip.EventBannerViewModel.setDate

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, value)

**Attributes and Metadata (JSON):**

{
  "owner_class": "last_stand.gui.impl.lobby.tooltips.event_banner_tooltip.EventBannerViewModel"
}

**Additional Topics:** Battle Modes and Scenarios, Equipment and Consumables, Events and Handlers

### last_stand.gui.impl.lobby.tooltips.event_banner_tooltip.EventBannerViewModel.setEndDate

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, value)

**Attributes and Metadata (JSON):**

{
  "owner_class": "last_stand.gui.impl.lobby.tooltips.event_banner_tooltip.EventBannerViewModel"
}

**Additional Topics:** Battle Modes and Scenarios, Equipment and Consumables, Events and Handlers

### last_stand.gui.impl.lobby.tooltips.event_banner_tooltip.EventBannerViewModel.setPerformanceRisk

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, value)

**Attributes and Metadata (JSON):**

{
  "owner_class": "last_stand.gui.impl.lobby.tooltips.event_banner_tooltip.EventBannerViewModel"
}

**Additional Topics:** Statistics and Analytics, Battle Modes and Scenarios, Equipment and Consumables, Events and Handlers

### last_stand.gui.impl.lobby.tooltips.event_banner_tooltip.ILSController

- Type: class
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "attribute_count": 25, 
  "attribute_names": [
    "getConfig", 
    "getModeSettings", 
    "getSuitableVehicles", 
    "getVehiclesConfig", 
    "getVehiclesCriteria", 
    "isAvailable", 
    "isBattlesEnabled", 
    "isEnabled", 
    "isEventPrb", 
    "isHangar3dPointRewardVisible", 
    "isHangar3dPointVisible", 
    "isInfoPageEnabled", 
    "isIntroVideoEnabled", 
    "isLootBoxEntryPointEnabled", 
    "isMetaInfoEnabled", 
    "isParallaxEnabled", 
    "isPromoScreenEnabled", 
    "lootBoxesEvent", 
    "onEventDisabled", 
    "onSettingsUpdate", 
    "openHangar", 
    "selectBattle", 
    "selectRandomMode"
  ], 
  "bases": [
    "skeletons.gui.game_control.IGameController"
  ]
}

**Additional Topics:** Entities and Components, Equipment and Consumables, Events and Handlers

### last_stand.gui.impl.lobby.tooltips.event_banner_tooltip.ILSController.getConfig

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "last_stand.gui.impl.lobby.tooltips.event_banner_tooltip.ILSController"
}

**Additional Topics:** Entities and Components, Equipment and Consumables, Events and Handlers, Resources and Configuration

### last_stand.gui.impl.lobby.tooltips.event_banner_tooltip.ILSController.getModeSettings

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "last_stand.gui.impl.lobby.tooltips.event_banner_tooltip.ILSController"
}

**Additional Topics:** Battle Modes and Scenarios, Entities and Components, Equipment and Consumables, Events and Handlers

### last_stand.gui.impl.lobby.tooltips.event_banner_tooltip.ILSController.getSuitableVehicles

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "last_stand.gui.impl.lobby.tooltips.event_banner_tooltip.ILSController"
}

**Additional Topics:** Entities and Components, Equipment and Consumables, Events and Handlers, Vehicles

### last_stand.gui.impl.lobby.tooltips.event_banner_tooltip.ILSController.getVehiclesConfig

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "last_stand.gui.impl.lobby.tooltips.event_banner_tooltip.ILSController"
}

**Additional Topics:** Entities and Components, Equipment and Consumables, Events and Handlers, Resources and Configuration

### last_stand.gui.impl.lobby.tooltips.event_banner_tooltip.ILSController.getVehiclesCriteria

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "last_stand.gui.impl.lobby.tooltips.event_banner_tooltip.ILSController"
}

**Additional Topics:** Entities and Components, Equipment and Consumables, Events and Handlers, Vehicles

### last_stand.gui.impl.lobby.tooltips.event_banner_tooltip.ILSController.isAvailable

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "last_stand.gui.impl.lobby.tooltips.event_banner_tooltip.ILSController"
}

**Additional Topics:** Entities and Components, Equipment and Consumables, Events and Handlers

### last_stand.gui.impl.lobby.tooltips.event_banner_tooltip.ILSController.isBattlesEnabled

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "last_stand.gui.impl.lobby.tooltips.event_banner_tooltip.ILSController"
}

**Additional Topics:** Battle Logic, Entities and Components, Equipment and Consumables, Events and Handlers

### last_stand.gui.impl.lobby.tooltips.event_banner_tooltip.ILSController.isEnabled

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "last_stand.gui.impl.lobby.tooltips.event_banner_tooltip.ILSController"
}

**Additional Topics:** Entities and Components, Equipment and Consumables, Events and Handlers

### last_stand.gui.impl.lobby.tooltips.event_banner_tooltip.ILSController.isEventPrb

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "last_stand.gui.impl.lobby.tooltips.event_banner_tooltip.ILSController"
}

**Additional Topics:** Entities and Components, Equipment and Consumables, Events and Handlers

### last_stand.gui.impl.lobby.tooltips.event_banner_tooltip.ILSController.isHangar3dPointRewardVisible

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "last_stand.gui.impl.lobby.tooltips.event_banner_tooltip.ILSController"
}

**Additional Topics:** Entities and Components, Equipment and Consumables, Events and Handlers, Hangar and Garage

### last_stand.gui.impl.lobby.tooltips.event_banner_tooltip.ILSController.isHangar3dPointVisible

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "last_stand.gui.impl.lobby.tooltips.event_banner_tooltip.ILSController"
}

**Additional Topics:** Entities and Components, Equipment and Consumables, Events and Handlers, Hangar and Garage

### last_stand.gui.impl.lobby.tooltips.event_banner_tooltip.ILSController.isInfoPageEnabled

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "last_stand.gui.impl.lobby.tooltips.event_banner_tooltip.ILSController"
}

**Additional Topics:** Entities and Components, Equipment and Consumables, Events and Handlers

### last_stand.gui.impl.lobby.tooltips.event_banner_tooltip.ILSController.isIntroVideoEnabled

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "last_stand.gui.impl.lobby.tooltips.event_banner_tooltip.ILSController"
}

**Additional Topics:** Entities and Components, Equipment and Consumables, Events and Handlers

### last_stand.gui.impl.lobby.tooltips.event_banner_tooltip.ILSController.isLootBoxEntryPointEnabled

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "last_stand.gui.impl.lobby.tooltips.event_banner_tooltip.ILSController"
}

**Additional Topics:** Entities and Components, Equipment and Consumables, Events and Handlers

### last_stand.gui.impl.lobby.tooltips.event_banner_tooltip.ILSController.isMetaInfoEnabled

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "last_stand.gui.impl.lobby.tooltips.event_banner_tooltip.ILSController"
}

**Additional Topics:** Entities and Components, Equipment and Consumables, Events and Handlers

### last_stand.gui.impl.lobby.tooltips.event_banner_tooltip.ILSController.isParallaxEnabled

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "last_stand.gui.impl.lobby.tooltips.event_banner_tooltip.ILSController"
}

**Additional Topics:** Entities and Components, Equipment and Consumables, Events and Handlers

### last_stand.gui.impl.lobby.tooltips.event_banner_tooltip.ILSController.isPromoScreenEnabled

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "last_stand.gui.impl.lobby.tooltips.event_banner_tooltip.ILSController"
}

**Additional Topics:** Entities and Components, Equipment and Consumables, Events and Handlers

### last_stand.gui.impl.lobby.tooltips.event_banner_tooltip.ILSController.lootBoxesEvent

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "last_stand.gui.impl.lobby.tooltips.event_banner_tooltip.ILSController"
}

**Additional Topics:** Entities and Components, Equipment and Consumables, Events and Handlers

### last_stand.gui.impl.lobby.tooltips.event_banner_tooltip.ILSController.openHangar

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "last_stand.gui.impl.lobby.tooltips.event_banner_tooltip.ILSController"
}

**Additional Topics:** Entities and Components, Equipment and Consumables, Events and Handlers, Hangar and Garage

### last_stand.gui.impl.lobby.tooltips.event_banner_tooltip.ILSController.selectBattle

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, *args, **kwargs)

**Attributes and Metadata (JSON):**

{
  "owner_class": "last_stand.gui.impl.lobby.tooltips.event_banner_tooltip.ILSController"
}

**Additional Topics:** Battle Logic, Entities and Components, Equipment and Consumables, Events and Handlers

### last_stand.gui.impl.lobby.tooltips.event_banner_tooltip.ILSController.selectRandomMode

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "last_stand.gui.impl.lobby.tooltips.event_banner_tooltip.ILSController"
}

**Additional Topics:** Battle Modes and Scenarios, Entities and Components, Equipment and Consumables, Events and Handlers

### last_stand.gui.impl.lobby.tooltips.event_banner_tooltip.PerformanceGroup

- Type: class
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "attribute_count": 7, 
  "attribute_names": [
    "HIGH_RISK", 
    "LOW_RISK", 
    "MEDIUM_RISK"
  ], 
  "bases": [
    "__builtin__.object"
  ]
}

**Additional Topics:** Statistics and Analytics, Equipment and Consumables, Events and Handlers

### last_stand.gui.impl.lobby.tooltips.event_banner_tooltip.PerformanceRiskEnum

- Type: class
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "attribute_count": 14, 
  "attribute_names": [
    "HIGHRISK", 
    "LOWRISK", 
    "MEDIUMRISK", 
    "_member_map_", 
    "_member_names_", 
    "_member_type_", 
    "_value2member_map_"
  ], 
  "bases": [
    "enum.Enum"
  ]
}

**Additional Topics:** Statistics and Analytics, Equipment and Consumables, Events and Handlers

### last_stand.gui.impl.lobby.tooltips.event_banner_tooltip.PerformanceRiskEnum._member_type_

- Type: method
- Evidence Levels: CONFIRMED

**Documentation:**

The most base type

**Attributes and Metadata (JSON):**

{
  "owner_class": "last_stand.gui.impl.lobby.tooltips.event_banner_tooltip.PerformanceRiskEnum"
}

**Additional Topics:** Statistics and Analytics, Equipment and Consumables, Events and Handlers

### last_stand.gui.impl.lobby.tooltips.event_banner_tooltip.R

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

**Additional Topics:** XML and Game Configuration, Equipment and Consumables, Events and Handlers, Resources and Configuration

### last_stand.gui.impl.lobby.tooltips.event_banner_tooltip.ViewImpl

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

**Additional Topics:** Equipment and Consumables, Events and Handlers

### last_stand.gui.impl.lobby.tooltips.event_banner_tooltip.ViewImpl._ViewImpl__createAdvancedTooltipContentWindow

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, event, parentWindow)

**Attributes and Metadata (JSON):**

{
  "owner_class": "last_stand.gui.impl.lobby.tooltips.event_banner_tooltip.ViewImpl"
}

### last_stand.gui.impl.lobby.tooltips.event_banner_tooltip.ViewImpl._ViewImpl__createBackportPopOverContent

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, event)

**Attributes and Metadata (JSON):**

{
  "owner_class": "last_stand.gui.impl.lobby.tooltips.event_banner_tooltip.ViewImpl"
}

**Additional Topics:** Equipment and Consumables, Events and Handlers

### last_stand.gui.impl.lobby.tooltips.event_banner_tooltip.ViewImpl._ViewImpl__createSpecialTooltipContentWindow

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, event, parentWindow)

**Attributes and Metadata (JSON):**

{
  "owner_class": "last_stand.gui.impl.lobby.tooltips.event_banner_tooltip.ViewImpl"
}

### last_stand.gui.impl.lobby.tooltips.event_banner_tooltip.ViewImpl._finalize

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "last_stand.gui.impl.lobby.tooltips.event_banner_tooltip.ViewImpl"
}

**Additional Topics:** Equipment and Consumables, Events and Handlers

### last_stand.gui.impl.lobby.tooltips.event_banner_tooltip.ViewImpl._getPopOverLayer

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "last_stand.gui.impl.lobby.tooltips.event_banner_tooltip.ViewImpl"
}

**Additional Topics:** Equipment and Consumables, Events and Handlers

### last_stand.gui.impl.lobby.tooltips.event_banner_tooltip.ViewImpl._onLoading

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, *args, **kwargs)

**Attributes and Metadata (JSON):**

{
  "owner_class": "last_stand.gui.impl.lobby.tooltips.event_banner_tooltip.ViewImpl"
}

**Additional Topics:** Equipment and Consumables, Events and Handlers

### last_stand.gui.impl.lobby.tooltips.event_banner_tooltip.ViewImpl.createContextMenu

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, event)

**Attributes and Metadata (JSON):**

{
  "owner_class": "last_stand.gui.impl.lobby.tooltips.event_banner_tooltip.ViewImpl"
}

**Additional Topics:** Equipment and Consumables, Events and Handlers, Localization and Text

### last_stand.gui.impl.lobby.tooltips.event_banner_tooltip.ViewImpl.createContextMenuContent

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, event)

**Attributes and Metadata (JSON):**

{
  "owner_class": "last_stand.gui.impl.lobby.tooltips.event_banner_tooltip.ViewImpl"
}

**Additional Topics:** Equipment and Consumables, Events and Handlers, Localization and Text

### last_stand.gui.impl.lobby.tooltips.event_banner_tooltip.ViewImpl.createPopOver

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, event)

**Attributes and Metadata (JSON):**

{
  "owner_class": "last_stand.gui.impl.lobby.tooltips.event_banner_tooltip.ViewImpl"
}

**Additional Topics:** Equipment and Consumables, Events and Handlers

### last_stand.gui.impl.lobby.tooltips.event_banner_tooltip.ViewImpl.createPopOverContent

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, event)

**Attributes and Metadata (JSON):**

{
  "owner_class": "last_stand.gui.impl.lobby.tooltips.event_banner_tooltip.ViewImpl"
}

**Additional Topics:** Equipment and Consumables, Events and Handlers

### last_stand.gui.impl.lobby.tooltips.event_banner_tooltip.ViewImpl.createToolTip

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, event)

**Attributes and Metadata (JSON):**

{
  "owner_class": "last_stand.gui.impl.lobby.tooltips.event_banner_tooltip.ViewImpl"
}

**Additional Topics:** Equipment and Consumables, Events and Handlers

### last_stand.gui.impl.lobby.tooltips.event_banner_tooltip.ViewImpl.createToolTipContent

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, event, contentID)

**Attributes and Metadata (JSON):**

{
  "owner_class": "last_stand.gui.impl.lobby.tooltips.event_banner_tooltip.ViewImpl"
}

**Additional Topics:** Equipment and Consumables, Events and Handlers

### last_stand.gui.impl.lobby.tooltips.event_banner_tooltip.ViewImpl.prepareBackportPopOverArgs

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, args)

**Attributes and Metadata (JSON):**

{
  "owner_class": "last_stand.gui.impl.lobby.tooltips.event_banner_tooltip.ViewImpl"
}

**Additional Topics:** Equipment and Consumables, Events and Handlers

### last_stand.gui.impl.lobby.tooltips.event_banner_tooltip.ViewImpl.prepareBackportTooltipArgs

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, args)

**Attributes and Metadata (JSON):**

{
  "owner_class": "last_stand.gui.impl.lobby.tooltips.event_banner_tooltip.ViewImpl"
}

**Additional Topics:** Equipment and Consumables, Events and Handlers

### last_stand.gui.impl.lobby.tooltips.event_banner_tooltip.ViewSettings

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

**Additional Topics:** Equipment and Consumables, Events and Handlers, Resources and Configuration, XML and Game Configuration

### last_stand.gui.impl.lobby.tooltips.event_banner_tooltip.ViewSettings.clear

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "last_stand.gui.impl.lobby.tooltips.event_banner_tooltip.ViewSettings"
}

**Additional Topics:** Equipment and Consumables, Events and Handlers, Resources and Configuration, XML and Game Configuration

### last_stand.gui.impl.lobby.tooltips.event_banner_tooltip.ViewSettings.flags

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": true, 
  "owner_class": "last_stand.gui.impl.lobby.tooltips.event_banner_tooltip.ViewSettings"
}

**Additional Topics:** Equipment and Consumables, Events and Handlers, Resources and Configuration, XML and Game Configuration

### last_stand.gui.impl.lobby.tooltips.event_banner_tooltip.ViewSettings.layoutID

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": true, 
  "owner_class": "last_stand.gui.impl.lobby.tooltips.event_banner_tooltip.ViewSettings"
}

**Additional Topics:** Equipment and Consumables, Events and Handlers, Resources and Configuration, XML and Game Configuration

### last_stand.gui.impl.lobby.tooltips.event_banner_tooltip.ViewSettings.model

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": true, 
  "owner_class": "last_stand.gui.impl.lobby.tooltips.event_banner_tooltip.ViewSettings"
}

**Additional Topics:** Battle Modes and Scenarios, Equipment and Consumables, Events and Handlers, Resources and Configuration

### last_stand.gui.impl.lobby.tooltips.event_banner_tooltip.ViewSettings.proxy

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "last_stand.gui.impl.lobby.tooltips.event_banner_tooltip.ViewSettings"
}

**Additional Topics:** Equipment and Consumables, Events and Handlers, Resources and Configuration, XML and Game Configuration

### last_stand.gui.impl.lobby.tooltips.event_banner_tooltip.ViewSettings.sharedLayoutID

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": true, 
  "owner_class": "last_stand.gui.impl.lobby.tooltips.event_banner_tooltip.ViewSettings"
}

**Additional Topics:** Equipment and Consumables, Events and Handlers, Resources and Configuration, XML and Game Configuration

## Relationships

- last_stand.gui.impl.lobby.tooltips.event_banner_tooltip.PerformanceRiskEnum - **INHERITS** -> enum.Enum (Runtime class __bases__)
- last_stand.gui.impl.lobby.tooltips.event_banner_tooltip.PerformanceRiskEnum - **DECLARES_METHOD** -> last_stand.gui.impl.lobby.tooltips.event_banner_tooltip.PerformanceRiskEnum._member_type_ (Runtime class dictionary)
- last_stand.gui.impl.lobby.tooltips.event_banner_tooltip - **IMPORTS** -> helpers.time_utils (Runtime module namespace reference)
- last_stand.gui.impl.lobby.tooltips.event_banner_tooltip.EventBannerTooltipView - **INHERITS** -> gui.impl.pub.view_impl.ViewImpl (Runtime class __bases__)
- last_stand.gui.impl.lobby.tooltips.event_banner_tooltip.EventBannerTooltipView - **DECLARES_PROPERTY** -> last_stand.gui.impl.lobby.tooltips.event_banner_tooltip.EventBannerTooltipView.viewModel (Runtime property descriptor)
- last_stand.gui.impl.lobby.tooltips.event_banner_tooltip.EventBannerTooltipView - **DECLARES_METHOD** -> last_stand.gui.impl.lobby.tooltips.event_banner_tooltip.EventBannerTooltipView._onLoading (Runtime class dictionary)
- last_stand.gui.impl.lobby.tooltips.event_banner_tooltip - **IMPORTS** -> helpers.dependency (Runtime module namespace reference)
- last_stand.gui.impl.lobby.tooltips.event_banner_tooltip.EventBannerViewModel - **INHERITS** -> frameworks.wulf.view.view_model.ViewModel (Runtime class __bases__)
- last_stand.gui.impl.lobby.tooltips.event_banner_tooltip.EventBannerViewModel - **DECLARES_METHOD** -> last_stand.gui.impl.lobby.tooltips.event_banner_tooltip.EventBannerViewModel.getEndDate (Runtime class dictionary)
- last_stand.gui.impl.lobby.tooltips.event_banner_tooltip.EventBannerViewModel - **DECLARES_METHOD** -> last_stand.gui.impl.lobby.tooltips.event_banner_tooltip.EventBannerViewModel.getPerformanceRisk (Runtime class dictionary)
- last_stand.gui.impl.lobby.tooltips.event_banner_tooltip.EventBannerViewModel - **DECLARES_METHOD** -> last_stand.gui.impl.lobby.tooltips.event_banner_tooltip.EventBannerViewModel._initialize (Runtime class dictionary)
- last_stand.gui.impl.lobby.tooltips.event_banner_tooltip.EventBannerViewModel - **DECLARES_METHOD** -> last_stand.gui.impl.lobby.tooltips.event_banner_tooltip.EventBannerViewModel.setPerformanceRisk (Runtime class dictionary)
- last_stand.gui.impl.lobby.tooltips.event_banner_tooltip.EventBannerViewModel - **DECLARES_METHOD** -> last_stand.gui.impl.lobby.tooltips.event_banner_tooltip.EventBannerViewModel.setEndDate (Runtime class dictionary)
- last_stand.gui.impl.lobby.tooltips.event_banner_tooltip.EventBannerViewModel - **DECLARES_METHOD** -> last_stand.gui.impl.lobby.tooltips.event_banner_tooltip.EventBannerViewModel.setDate (Runtime class dictionary)
- last_stand.gui.impl.lobby.tooltips.event_banner_tooltip.EventBannerViewModel - **DECLARES_METHOD** -> last_stand.gui.impl.lobby.tooltips.event_banner_tooltip.EventBannerViewModel.getDate (Runtime class dictionary)
- last_stand.gui.impl.lobby.tooltips.event_banner_tooltip.ILSController - **INHERITS** -> skeletons.gui.game_control.IGameController (Runtime class __bases__)
- last_stand.gui.impl.lobby.tooltips.event_banner_tooltip.ILSController - **DECLARES_METHOD** -> last_stand.gui.impl.lobby.tooltips.event_banner_tooltip.ILSController.isInfoPageEnabled (Runtime class dictionary)
- last_stand.gui.impl.lobby.tooltips.event_banner_tooltip.ILSController - **DECLARES_PROPERTY** -> last_stand.gui.impl.lobby.tooltips.event_banner_tooltip.ILSController.lootBoxesEvent (Runtime property descriptor)
- last_stand.gui.impl.lobby.tooltips.event_banner_tooltip.ILSController - **DECLARES_METHOD** -> last_stand.gui.impl.lobby.tooltips.event_banner_tooltip.ILSController.selectBattle (Runtime class dictionary)
- last_stand.gui.impl.lobby.tooltips.event_banner_tooltip.ILSController - **DECLARES_METHOD** -> last_stand.gui.impl.lobby.tooltips.event_banner_tooltip.ILSController.isIntroVideoEnabled (Runtime class dictionary)
- last_stand.gui.impl.lobby.tooltips.event_banner_tooltip.ILSController - **DECLARES_METHOD** -> last_stand.gui.impl.lobby.tooltips.event_banner_tooltip.ILSController.isLootBoxEntryPointEnabled (Runtime class dictionary)
- last_stand.gui.impl.lobby.tooltips.event_banner_tooltip.ILSController - **DECLARES_METHOD** -> last_stand.gui.impl.lobby.tooltips.event_banner_tooltip.ILSController.isBattlesEnabled (Runtime class dictionary)
- last_stand.gui.impl.lobby.tooltips.event_banner_tooltip.ILSController - **DECLARES_METHOD** -> last_stand.gui.impl.lobby.tooltips.event_banner_tooltip.ILSController.openHangar (Runtime class dictionary)
- last_stand.gui.impl.lobby.tooltips.event_banner_tooltip.ILSController - **DECLARES_METHOD** -> last_stand.gui.impl.lobby.tooltips.event_banner_tooltip.ILSController.isPromoScreenEnabled (Runtime class dictionary)
- last_stand.gui.impl.lobby.tooltips.event_banner_tooltip.ILSController - **DECLARES_METHOD** -> last_stand.gui.impl.lobby.tooltips.event_banner_tooltip.ILSController.isHangar3dPointVisible (Runtime class dictionary)
- last_stand.gui.impl.lobby.tooltips.event_banner_tooltip.ILSController - **DECLARES_METHOD** -> last_stand.gui.impl.lobby.tooltips.event_banner_tooltip.ILSController.getVehiclesCriteria (Runtime class dictionary)
- last_stand.gui.impl.lobby.tooltips.event_banner_tooltip.ILSController - **DECLARES_METHOD** -> last_stand.gui.impl.lobby.tooltips.event_banner_tooltip.ILSController.isEnabled (Runtime class dictionary)
- last_stand.gui.impl.lobby.tooltips.event_banner_tooltip.ILSController - **DECLARES_METHOD** -> last_stand.gui.impl.lobby.tooltips.event_banner_tooltip.ILSController.getVehiclesConfig (Runtime class dictionary)
- last_stand.gui.impl.lobby.tooltips.event_banner_tooltip.ILSController - **DECLARES_METHOD** -> last_stand.gui.impl.lobby.tooltips.event_banner_tooltip.ILSController.isParallaxEnabled (Runtime class dictionary)
- last_stand.gui.impl.lobby.tooltips.event_banner_tooltip.ILSController - **DECLARES_METHOD** -> last_stand.gui.impl.lobby.tooltips.event_banner_tooltip.ILSController.isEventPrb (Runtime class dictionary)
- last_stand.gui.impl.lobby.tooltips.event_banner_tooltip.ILSController - **DECLARES_METHOD** -> last_stand.gui.impl.lobby.tooltips.event_banner_tooltip.ILSController.getSuitableVehicles (Runtime class dictionary)
- last_stand.gui.impl.lobby.tooltips.event_banner_tooltip.ILSController - **DECLARES_METHOD** -> last_stand.gui.impl.lobby.tooltips.event_banner_tooltip.ILSController.isMetaInfoEnabled (Runtime class dictionary)
- last_stand.gui.impl.lobby.tooltips.event_banner_tooltip.ILSController - **DECLARES_METHOD** -> last_stand.gui.impl.lobby.tooltips.event_banner_tooltip.ILSController.getConfig (Runtime class dictionary)
- last_stand.gui.impl.lobby.tooltips.event_banner_tooltip.ILSController - **DECLARES_METHOD** -> last_stand.gui.impl.lobby.tooltips.event_banner_tooltip.ILSController.selectRandomMode (Runtime class dictionary)
- last_stand.gui.impl.lobby.tooltips.event_banner_tooltip.ILSController - **DECLARES_METHOD** -> last_stand.gui.impl.lobby.tooltips.event_banner_tooltip.ILSController.getModeSettings (Runtime class dictionary)
- last_stand.gui.impl.lobby.tooltips.event_banner_tooltip.ILSController - **DECLARES_METHOD** -> last_stand.gui.impl.lobby.tooltips.event_banner_tooltip.ILSController.isAvailable (Runtime class dictionary)
- last_stand.gui.impl.lobby.tooltips.event_banner_tooltip.ILSController - **DECLARES_METHOD** -> last_stand.gui.impl.lobby.tooltips.event_banner_tooltip.ILSController.isHangar3dPointRewardVisible (Runtime class dictionary)
- last_stand.gui.impl.lobby.tooltips.event_banner_tooltip.ViewSettings - **INHERITS** -> py2to3.patched_typing.Generic (Runtime class __bases__)
- last_stand.gui.impl.lobby.tooltips.event_banner_tooltip.ViewSettings - **DECLARES_PROPERTY** -> last_stand.gui.impl.lobby.tooltips.event_banner_tooltip.ViewSettings.sharedLayoutID (Runtime property descriptor)
- last_stand.gui.impl.lobby.tooltips.event_banner_tooltip.ViewSettings - **DECLARES_PROPERTY** -> last_stand.gui.impl.lobby.tooltips.event_banner_tooltip.ViewSettings.layoutID (Runtime property descriptor)
- last_stand.gui.impl.lobby.tooltips.event_banner_tooltip.ViewSettings - **DECLARES_METHOD** -> last_stand.gui.impl.lobby.tooltips.event_banner_tooltip.ViewSettings.clear (Runtime class dictionary)
- last_stand.gui.impl.lobby.tooltips.event_banner_tooltip.ViewSettings - **DECLARES_PROPERTY** -> last_stand.gui.impl.lobby.tooltips.event_banner_tooltip.ViewSettings.flags (Runtime property descriptor)
- last_stand.gui.impl.lobby.tooltips.event_banner_tooltip.ViewSettings - **DECLARES_PROPERTY** -> last_stand.gui.impl.lobby.tooltips.event_banner_tooltip.ViewSettings.proxy (Runtime property descriptor)
- last_stand.gui.impl.lobby.tooltips.event_banner_tooltip.ViewSettings - **DECLARES_PROPERTY** -> last_stand.gui.impl.lobby.tooltips.event_banner_tooltip.ViewSettings.model (Runtime property descriptor)
- last_stand.gui.impl.lobby.tooltips.event_banner_tooltip.ViewImpl - **INHERITS** -> frameworks.wulf.view.view.View (Runtime class __bases__)
- last_stand.gui.impl.lobby.tooltips.event_banner_tooltip.ViewImpl - **INHERITS** -> helpers.events_handler.EventsHandler (Runtime class __bases__)
- last_stand.gui.impl.lobby.tooltips.event_banner_tooltip.ViewImpl - **INHERITS** -> py2to3.patched_typing.Generic (Runtime class __bases__)
- last_stand.gui.impl.lobby.tooltips.event_banner_tooltip.ViewImpl - **DECLARES_METHOD** -> last_stand.gui.impl.lobby.tooltips.event_banner_tooltip.ViewImpl._finalize (Runtime class dictionary)
- last_stand.gui.impl.lobby.tooltips.event_banner_tooltip.ViewImpl - **DECLARES_METHOD** -> last_stand.gui.impl.lobby.tooltips.event_banner_tooltip.ViewImpl._ViewImpl__createAdvancedTooltipContentWindow (Runtime class dictionary)
- last_stand.gui.impl.lobby.tooltips.event_banner_tooltip.ViewImpl - **DECLARES_METHOD** -> last_stand.gui.impl.lobby.tooltips.event_banner_tooltip.ViewImpl.prepareBackportPopOverArgs (Runtime class dictionary)
- last_stand.gui.impl.lobby.tooltips.event_banner_tooltip.ViewImpl - **DECLARES_METHOD** -> last_stand.gui.impl.lobby.tooltips.event_banner_tooltip.ViewImpl.createPopOver (Runtime class dictionary)
- last_stand.gui.impl.lobby.tooltips.event_banner_tooltip.ViewImpl - **DECLARES_METHOD** -> last_stand.gui.impl.lobby.tooltips.event_banner_tooltip.ViewImpl._ViewImpl__createSpecialTooltipContentWindow (Runtime class dictionary)
- last_stand.gui.impl.lobby.tooltips.event_banner_tooltip.ViewImpl - **DECLARES_METHOD** -> last_stand.gui.impl.lobby.tooltips.event_banner_tooltip.ViewImpl.createContextMenu (Runtime class dictionary)
- last_stand.gui.impl.lobby.tooltips.event_banner_tooltip.ViewImpl - **DECLARES_METHOD** -> last_stand.gui.impl.lobby.tooltips.event_banner_tooltip.ViewImpl.createPopOverContent (Runtime class dictionary)
- last_stand.gui.impl.lobby.tooltips.event_banner_tooltip.ViewImpl - **DECLARES_METHOD** -> last_stand.gui.impl.lobby.tooltips.event_banner_tooltip.ViewImpl.prepareBackportTooltipArgs (Runtime class dictionary)
- last_stand.gui.impl.lobby.tooltips.event_banner_tooltip.ViewImpl - **DECLARES_METHOD** -> last_stand.gui.impl.lobby.tooltips.event_banner_tooltip.ViewImpl._onLoading (Runtime class dictionary)
- last_stand.gui.impl.lobby.tooltips.event_banner_tooltip.ViewImpl - **DECLARES_METHOD** -> last_stand.gui.impl.lobby.tooltips.event_banner_tooltip.ViewImpl.createContextMenuContent (Runtime class dictionary)
- last_stand.gui.impl.lobby.tooltips.event_banner_tooltip.ViewImpl - **DECLARES_METHOD** -> last_stand.gui.impl.lobby.tooltips.event_banner_tooltip.ViewImpl.createToolTip (Runtime class dictionary)
- last_stand.gui.impl.lobby.tooltips.event_banner_tooltip.ViewImpl - **DECLARES_METHOD** -> last_stand.gui.impl.lobby.tooltips.event_banner_tooltip.ViewImpl._getPopOverLayer (Runtime class dictionary)
- last_stand.gui.impl.lobby.tooltips.event_banner_tooltip.ViewImpl - **DECLARES_METHOD** -> last_stand.gui.impl.lobby.tooltips.event_banner_tooltip.ViewImpl.createToolTipContent (Runtime class dictionary)
- last_stand.gui.impl.lobby.tooltips.event_banner_tooltip.ViewImpl - **DECLARES_METHOD** -> last_stand.gui.impl.lobby.tooltips.event_banner_tooltip.ViewImpl._ViewImpl__createBackportPopOverContent (Runtime class dictionary)
- last_stand.gui.impl.lobby.tooltips.event_banner_tooltip.PerformanceGroup - **INHERITS** -> __builtin__.object (Runtime class __bases__)