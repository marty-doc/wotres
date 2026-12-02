# gui.impl.lobby.live_ops_web_events.entry_point_tooltip_view

- **Source:** REPL
- **Source Status:** CONFIRMED
- **Topic:** User Interface
- **Identifier:** REPL://module/gui.impl.lobby.live_ops_web_events.entry_point_tooltip_view
- **Objects:** 54
- **Updated:** 2026-12-02 11:12:24

## Objects

### gui.impl.lobby.live_ops_web_events.entry_point_tooltip_view

- Type: module
- Evidence Levels: CONFIRMED

**Representation:**

scripts/client/gui/impl/lobby/live_ops_web_events/entry_point_tooltip_view.pyc

**Attributes and Metadata (JSON):**

{
  "attribute_count": 14, 
  "attribute_names": [
    "EntryPointTooltipView", 
    "EntryPointTooltipViewModel", 
    "ILiveOpsWebEventsController", 
    "R", 
    "State", 
    "ViewImpl", 
    "ViewSettings", 
    "dependency"
  ]
}

**Additional Topics:** Equipment and Consumables, Events and Handlers

### gui.impl.lobby.live_ops_web_events.entry_point_tooltip_view.EntryPointTooltipView

- Type: class
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "attribute_count": 13, 
  "attribute_names": [
    "_EntryPointTooltipView__liveOpsWebEventsController", 
    "_EntryPointTooltipView__state", 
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

**Additional Topics:** Equipment and Consumables, Events and Handlers

### gui.impl.lobby.live_ops_web_events.entry_point_tooltip_view.EntryPointTooltipView._onLoading

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, *args, **kwargs)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.live_ops_web_events.entry_point_tooltip_view.EntryPointTooltipView"
}

**Additional Topics:** Equipment and Consumables, Events and Handlers

### gui.impl.lobby.live_ops_web_events.entry_point_tooltip_view.EntryPointTooltipView.viewModel

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.impl.lobby.live_ops_web_events.entry_point_tooltip_view.EntryPointTooltipView"
}

**Additional Topics:** Battle Modes and Scenarios, Equipment and Consumables, Events and Handlers

### gui.impl.lobby.live_ops_web_events.entry_point_tooltip_view.EntryPointTooltipViewModel

- Type: class
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "attribute_count": 9, 
  "attribute_names": [
    "_initialize", 
    "getEventEndDate", 
    "getEventStartDate", 
    "setEventEndDate", 
    "setEventStartDate"
  ], 
  "bases": [
    "gui.impl.gen.view_models.views.lobby.live_ops_web_events.entry_point_base.EntryPointBase"
  ]
}

**Additional Topics:** Battle Modes and Scenarios, Equipment and Consumables, Events and Handlers

### gui.impl.lobby.live_ops_web_events.entry_point_tooltip_view.EntryPointTooltipViewModel._initialize

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.live_ops_web_events.entry_point_tooltip_view.EntryPointTooltipViewModel"
}

**Additional Topics:** Battle Modes and Scenarios, Equipment and Consumables, Events and Handlers

### gui.impl.lobby.live_ops_web_events.entry_point_tooltip_view.EntryPointTooltipViewModel.getEventEndDate

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.live_ops_web_events.entry_point_tooltip_view.EntryPointTooltipViewModel"
}

**Additional Topics:** Battle Modes and Scenarios, Equipment and Consumables, Events and Handlers

### gui.impl.lobby.live_ops_web_events.entry_point_tooltip_view.EntryPointTooltipViewModel.getEventStartDate

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.live_ops_web_events.entry_point_tooltip_view.EntryPointTooltipViewModel"
}

**Additional Topics:** Battle Modes and Scenarios, Equipment and Consumables, Events and Handlers

### gui.impl.lobby.live_ops_web_events.entry_point_tooltip_view.EntryPointTooltipViewModel.setEventEndDate

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, value)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.live_ops_web_events.entry_point_tooltip_view.EntryPointTooltipViewModel"
}

**Additional Topics:** Battle Modes and Scenarios, Equipment and Consumables, Events and Handlers

### gui.impl.lobby.live_ops_web_events.entry_point_tooltip_view.EntryPointTooltipViewModel.setEventStartDate

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, value)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.live_ops_web_events.entry_point_tooltip_view.EntryPointTooltipViewModel"
}

**Additional Topics:** Battle Modes and Scenarios, Equipment and Consumables, Events and Handlers

### gui.impl.lobby.live_ops_web_events.entry_point_tooltip_view.ILiveOpsWebEventsController

- Type: class
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "attribute_count": 22, 
  "attribute_names": [
    "canShowEventsTab", 
    "canShowHangarEntryPoint", 
    "eventConfig", 
    "eventEnd", 
    "eventStart", 
    "eventState", 
    "eventUniqueName", 
    "eventUrl", 
    "getEventTabVisited", 
    "getIsFirstEventEntry", 
    "isEnabled", 
    "isEntryPointSmall", 
    "isHighQualityPreset", 
    "markEventEntered", 
    "markEventTabVisited", 
    "onEventStateChanged", 
    "onSettingsChanged", 
    "postEventEnd", 
    "preEventStart", 
    "previousEventState"
  ], 
  "bases": [
    "skeletons.gui.game_control.IGameController"
  ]
}

**Additional Topics:** Entities and Components, Equipment and Consumables, Events and Handlers

### gui.impl.lobby.live_ops_web_events.entry_point_tooltip_view.ILiveOpsWebEventsController.canShowEventsTab

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.live_ops_web_events.entry_point_tooltip_view.ILiveOpsWebEventsController"
}

**Additional Topics:** Entities and Components, Equipment and Consumables, Events and Handlers

### gui.impl.lobby.live_ops_web_events.entry_point_tooltip_view.ILiveOpsWebEventsController.canShowHangarEntryPoint

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.live_ops_web_events.entry_point_tooltip_view.ILiveOpsWebEventsController"
}

**Additional Topics:** Entities and Components, Equipment and Consumables, Events and Handlers, Hangar and Garage

### gui.impl.lobby.live_ops_web_events.entry_point_tooltip_view.ILiveOpsWebEventsController.eventConfig

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.impl.lobby.live_ops_web_events.entry_point_tooltip_view.ILiveOpsWebEventsController"
}

**Additional Topics:** Entities and Components, Equipment and Consumables, Events and Handlers, Resources and Configuration

### gui.impl.lobby.live_ops_web_events.entry_point_tooltip_view.ILiveOpsWebEventsController.eventEnd

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.impl.lobby.live_ops_web_events.entry_point_tooltip_view.ILiveOpsWebEventsController"
}

**Additional Topics:** Entities and Components, Equipment and Consumables, Events and Handlers

### gui.impl.lobby.live_ops_web_events.entry_point_tooltip_view.ILiveOpsWebEventsController.eventStart

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.impl.lobby.live_ops_web_events.entry_point_tooltip_view.ILiveOpsWebEventsController"
}

**Additional Topics:** Entities and Components, Equipment and Consumables, Events and Handlers

### gui.impl.lobby.live_ops_web_events.entry_point_tooltip_view.ILiveOpsWebEventsController.eventState

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.impl.lobby.live_ops_web_events.entry_point_tooltip_view.ILiveOpsWebEventsController"
}

**Additional Topics:** Entities and Components, Equipment and Consumables, Events and Handlers

### gui.impl.lobby.live_ops_web_events.entry_point_tooltip_view.ILiveOpsWebEventsController.eventUniqueName

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.impl.lobby.live_ops_web_events.entry_point_tooltip_view.ILiveOpsWebEventsController"
}

**Additional Topics:** Entities and Components, Equipment and Consumables, Events and Handlers

### gui.impl.lobby.live_ops_web_events.entry_point_tooltip_view.ILiveOpsWebEventsController.eventUrl

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.impl.lobby.live_ops_web_events.entry_point_tooltip_view.ILiveOpsWebEventsController"
}

**Additional Topics:** Entities and Components, Equipment and Consumables, Events and Handlers

### gui.impl.lobby.live_ops_web_events.entry_point_tooltip_view.ILiveOpsWebEventsController.getEventTabVisited

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.live_ops_web_events.entry_point_tooltip_view.ILiveOpsWebEventsController"
}

**Additional Topics:** Entities and Components, Equipment and Consumables, Events and Handlers

### gui.impl.lobby.live_ops_web_events.entry_point_tooltip_view.ILiveOpsWebEventsController.getIsFirstEventEntry

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.live_ops_web_events.entry_point_tooltip_view.ILiveOpsWebEventsController"
}

**Additional Topics:** Entities and Components, Equipment and Consumables, Events and Handlers

### gui.impl.lobby.live_ops_web_events.entry_point_tooltip_view.ILiveOpsWebEventsController.isEnabled

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.live_ops_web_events.entry_point_tooltip_view.ILiveOpsWebEventsController"
}

**Additional Topics:** Entities and Components, Equipment and Consumables, Events and Handlers

### gui.impl.lobby.live_ops_web_events.entry_point_tooltip_view.ILiveOpsWebEventsController.isEntryPointSmall

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.impl.lobby.live_ops_web_events.entry_point_tooltip_view.ILiveOpsWebEventsController"
}

**Additional Topics:** Entities and Components, Equipment and Consumables, Events and Handlers

### gui.impl.lobby.live_ops_web_events.entry_point_tooltip_view.ILiveOpsWebEventsController.isHighQualityPreset

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.impl.lobby.live_ops_web_events.entry_point_tooltip_view.ILiveOpsWebEventsController"
}

**Additional Topics:** Entities and Components, Equipment and Consumables, Events and Handlers

### gui.impl.lobby.live_ops_web_events.entry_point_tooltip_view.ILiveOpsWebEventsController.markEventEntered

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.live_ops_web_events.entry_point_tooltip_view.ILiveOpsWebEventsController"
}

**Additional Topics:** Entities and Components, Equipment and Consumables, Events and Handlers

### gui.impl.lobby.live_ops_web_events.entry_point_tooltip_view.ILiveOpsWebEventsController.markEventTabVisited

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.live_ops_web_events.entry_point_tooltip_view.ILiveOpsWebEventsController"
}

**Additional Topics:** Entities and Components, Equipment and Consumables, Events and Handlers

### gui.impl.lobby.live_ops_web_events.entry_point_tooltip_view.ILiveOpsWebEventsController.postEventEnd

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.impl.lobby.live_ops_web_events.entry_point_tooltip_view.ILiveOpsWebEventsController"
}

**Additional Topics:** Entities and Components, Equipment and Consumables, Events and Handlers

### gui.impl.lobby.live_ops_web_events.entry_point_tooltip_view.ILiveOpsWebEventsController.preEventStart

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.impl.lobby.live_ops_web_events.entry_point_tooltip_view.ILiveOpsWebEventsController"
}

**Additional Topics:** Entities and Components, Equipment and Consumables, Events and Handlers

### gui.impl.lobby.live_ops_web_events.entry_point_tooltip_view.ILiveOpsWebEventsController.previousEventState

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.impl.lobby.live_ops_web_events.entry_point_tooltip_view.ILiveOpsWebEventsController"
}

**Additional Topics:** Entities and Components, Equipment and Consumables, Events and Handlers

### gui.impl.lobby.live_ops_web_events.entry_point_tooltip_view.R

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

### gui.impl.lobby.live_ops_web_events.entry_point_tooltip_view.State

- Type: class
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "attribute_count": 14, 
  "attribute_names": [
    "EVENT_ACTIVE", 
    "POST_EVENT", 
    "PRE_EVENT", 
    "_member_map_", 
    "_member_names_", 
    "_member_type_", 
    "_value2member_map_"
  ], 
  "bases": [
    "enum.Enum"
  ]
}

**Additional Topics:** Equipment and Consumables, Events and Handlers

### gui.impl.lobby.live_ops_web_events.entry_point_tooltip_view.State._member_type_

- Type: method
- Evidence Levels: CONFIRMED

**Documentation:**

The most base type

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.live_ops_web_events.entry_point_tooltip_view.State"
}

**Additional Topics:** Equipment and Consumables, Events and Handlers

### gui.impl.lobby.live_ops_web_events.entry_point_tooltip_view.ViewImpl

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

### gui.impl.lobby.live_ops_web_events.entry_point_tooltip_view.ViewImpl._ViewImpl__createAdvancedTooltipContentWindow

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, event, parentWindow)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.live_ops_web_events.entry_point_tooltip_view.ViewImpl"
}

### gui.impl.lobby.live_ops_web_events.entry_point_tooltip_view.ViewImpl._ViewImpl__createBackportPopOverContent

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, event)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.live_ops_web_events.entry_point_tooltip_view.ViewImpl"
}

**Additional Topics:** Equipment and Consumables, Events and Handlers

### gui.impl.lobby.live_ops_web_events.entry_point_tooltip_view.ViewImpl._ViewImpl__createSpecialTooltipContentWindow

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, event, parentWindow)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.live_ops_web_events.entry_point_tooltip_view.ViewImpl"
}

### gui.impl.lobby.live_ops_web_events.entry_point_tooltip_view.ViewImpl._finalize

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.live_ops_web_events.entry_point_tooltip_view.ViewImpl"
}

**Additional Topics:** Equipment and Consumables, Events and Handlers

### gui.impl.lobby.live_ops_web_events.entry_point_tooltip_view.ViewImpl._getPopOverLayer

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.live_ops_web_events.entry_point_tooltip_view.ViewImpl"
}

**Additional Topics:** Equipment and Consumables, Events and Handlers

### gui.impl.lobby.live_ops_web_events.entry_point_tooltip_view.ViewImpl._onLoading

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, *args, **kwargs)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.live_ops_web_events.entry_point_tooltip_view.ViewImpl"
}

**Additional Topics:** Equipment and Consumables, Events and Handlers

### gui.impl.lobby.live_ops_web_events.entry_point_tooltip_view.ViewImpl.createContextMenu

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, event)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.live_ops_web_events.entry_point_tooltip_view.ViewImpl"
}

**Additional Topics:** Equipment and Consumables, Events and Handlers, Localization and Text

### gui.impl.lobby.live_ops_web_events.entry_point_tooltip_view.ViewImpl.createContextMenuContent

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, event)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.live_ops_web_events.entry_point_tooltip_view.ViewImpl"
}

**Additional Topics:** Equipment and Consumables, Events and Handlers, Localization and Text

### gui.impl.lobby.live_ops_web_events.entry_point_tooltip_view.ViewImpl.createPopOver

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, event)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.live_ops_web_events.entry_point_tooltip_view.ViewImpl"
}

**Additional Topics:** Equipment and Consumables, Events and Handlers

### gui.impl.lobby.live_ops_web_events.entry_point_tooltip_view.ViewImpl.createPopOverContent

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, event)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.live_ops_web_events.entry_point_tooltip_view.ViewImpl"
}

**Additional Topics:** Equipment and Consumables, Events and Handlers

### gui.impl.lobby.live_ops_web_events.entry_point_tooltip_view.ViewImpl.createToolTip

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, event)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.live_ops_web_events.entry_point_tooltip_view.ViewImpl"
}

**Additional Topics:** Equipment and Consumables, Events and Handlers

### gui.impl.lobby.live_ops_web_events.entry_point_tooltip_view.ViewImpl.createToolTipContent

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, event, contentID)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.live_ops_web_events.entry_point_tooltip_view.ViewImpl"
}

**Additional Topics:** Equipment and Consumables, Events and Handlers

### gui.impl.lobby.live_ops_web_events.entry_point_tooltip_view.ViewImpl.prepareBackportPopOverArgs

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, args)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.live_ops_web_events.entry_point_tooltip_view.ViewImpl"
}

**Additional Topics:** Equipment and Consumables, Events and Handlers

### gui.impl.lobby.live_ops_web_events.entry_point_tooltip_view.ViewImpl.prepareBackportTooltipArgs

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, args)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.live_ops_web_events.entry_point_tooltip_view.ViewImpl"
}

**Additional Topics:** Equipment and Consumables, Events and Handlers

### gui.impl.lobby.live_ops_web_events.entry_point_tooltip_view.ViewSettings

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

### gui.impl.lobby.live_ops_web_events.entry_point_tooltip_view.ViewSettings.clear

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.live_ops_web_events.entry_point_tooltip_view.ViewSettings"
}

**Additional Topics:** Equipment and Consumables, Events and Handlers, Resources and Configuration, XML and Game Configuration

### gui.impl.lobby.live_ops_web_events.entry_point_tooltip_view.ViewSettings.flags

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": true, 
  "owner_class": "gui.impl.lobby.live_ops_web_events.entry_point_tooltip_view.ViewSettings"
}

**Additional Topics:** Equipment and Consumables, Events and Handlers, Resources and Configuration, XML and Game Configuration

### gui.impl.lobby.live_ops_web_events.entry_point_tooltip_view.ViewSettings.layoutID

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": true, 
  "owner_class": "gui.impl.lobby.live_ops_web_events.entry_point_tooltip_view.ViewSettings"
}

**Additional Topics:** Equipment and Consumables, Events and Handlers, Resources and Configuration, XML and Game Configuration

### gui.impl.lobby.live_ops_web_events.entry_point_tooltip_view.ViewSettings.model

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": true, 
  "owner_class": "gui.impl.lobby.live_ops_web_events.entry_point_tooltip_view.ViewSettings"
}

**Additional Topics:** Battle Modes and Scenarios, Equipment and Consumables, Events and Handlers, Resources and Configuration

### gui.impl.lobby.live_ops_web_events.entry_point_tooltip_view.ViewSettings.proxy

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.impl.lobby.live_ops_web_events.entry_point_tooltip_view.ViewSettings"
}

**Additional Topics:** Equipment and Consumables, Events and Handlers, Resources and Configuration, XML and Game Configuration

### gui.impl.lobby.live_ops_web_events.entry_point_tooltip_view.ViewSettings.sharedLayoutID

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": true, 
  "owner_class": "gui.impl.lobby.live_ops_web_events.entry_point_tooltip_view.ViewSettings"
}

**Additional Topics:** Equipment and Consumables, Events and Handlers, Resources and Configuration, XML and Game Configuration

## Relationships

- gui.impl.lobby.live_ops_web_events.entry_point_tooltip_view - **IMPORTS** -> helpers.dependency (Runtime module namespace reference)
- gui.impl.lobby.live_ops_web_events.entry_point_tooltip_view.ILiveOpsWebEventsController - **INHERITS** -> skeletons.gui.game_control.IGameController (Runtime class __bases__)
- gui.impl.lobby.live_ops_web_events.entry_point_tooltip_view.ILiveOpsWebEventsController - **DECLARES_PROPERTY** -> gui.impl.lobby.live_ops_web_events.entry_point_tooltip_view.ILiveOpsWebEventsController.eventStart (Runtime property descriptor)
- gui.impl.lobby.live_ops_web_events.entry_point_tooltip_view.ILiveOpsWebEventsController - **DECLARES_PROPERTY** -> gui.impl.lobby.live_ops_web_events.entry_point_tooltip_view.ILiveOpsWebEventsController.isHighQualityPreset (Runtime property descriptor)
- gui.impl.lobby.live_ops_web_events.entry_point_tooltip_view.ILiveOpsWebEventsController - **DECLARES_PROPERTY** -> gui.impl.lobby.live_ops_web_events.entry_point_tooltip_view.ILiveOpsWebEventsController.eventUrl (Runtime property descriptor)
- gui.impl.lobby.live_ops_web_events.entry_point_tooltip_view.ILiveOpsWebEventsController - **DECLARES_METHOD** -> gui.impl.lobby.live_ops_web_events.entry_point_tooltip_view.ILiveOpsWebEventsController.canShowHangarEntryPoint (Runtime class dictionary)
- gui.impl.lobby.live_ops_web_events.entry_point_tooltip_view.ILiveOpsWebEventsController - **DECLARES_PROPERTY** -> gui.impl.lobby.live_ops_web_events.entry_point_tooltip_view.ILiveOpsWebEventsController.previousEventState (Runtime property descriptor)
- gui.impl.lobby.live_ops_web_events.entry_point_tooltip_view.ILiveOpsWebEventsController - **DECLARES_PROPERTY** -> gui.impl.lobby.live_ops_web_events.entry_point_tooltip_view.ILiveOpsWebEventsController.eventUniqueName (Runtime property descriptor)
- gui.impl.lobby.live_ops_web_events.entry_point_tooltip_view.ILiveOpsWebEventsController - **DECLARES_METHOD** -> gui.impl.lobby.live_ops_web_events.entry_point_tooltip_view.ILiveOpsWebEventsController.getIsFirstEventEntry (Runtime class dictionary)
- gui.impl.lobby.live_ops_web_events.entry_point_tooltip_view.ILiveOpsWebEventsController - **DECLARES_METHOD** -> gui.impl.lobby.live_ops_web_events.entry_point_tooltip_view.ILiveOpsWebEventsController.markEventTabVisited (Runtime class dictionary)
- gui.impl.lobby.live_ops_web_events.entry_point_tooltip_view.ILiveOpsWebEventsController - **DECLARES_METHOD** -> gui.impl.lobby.live_ops_web_events.entry_point_tooltip_view.ILiveOpsWebEventsController.getEventTabVisited (Runtime class dictionary)
- gui.impl.lobby.live_ops_web_events.entry_point_tooltip_view.ILiveOpsWebEventsController - **DECLARES_PROPERTY** -> gui.impl.lobby.live_ops_web_events.entry_point_tooltip_view.ILiveOpsWebEventsController.eventConfig (Runtime property descriptor)
- gui.impl.lobby.live_ops_web_events.entry_point_tooltip_view.ILiveOpsWebEventsController - **DECLARES_METHOD** -> gui.impl.lobby.live_ops_web_events.entry_point_tooltip_view.ILiveOpsWebEventsController.isEnabled (Runtime class dictionary)
- gui.impl.lobby.live_ops_web_events.entry_point_tooltip_view.ILiveOpsWebEventsController - **DECLARES_METHOD** -> gui.impl.lobby.live_ops_web_events.entry_point_tooltip_view.ILiveOpsWebEventsController.canShowEventsTab (Runtime class dictionary)
- gui.impl.lobby.live_ops_web_events.entry_point_tooltip_view.ILiveOpsWebEventsController - **DECLARES_PROPERTY** -> gui.impl.lobby.live_ops_web_events.entry_point_tooltip_view.ILiveOpsWebEventsController.postEventEnd (Runtime property descriptor)
- gui.impl.lobby.live_ops_web_events.entry_point_tooltip_view.ILiveOpsWebEventsController - **DECLARES_PROPERTY** -> gui.impl.lobby.live_ops_web_events.entry_point_tooltip_view.ILiveOpsWebEventsController.eventState (Runtime property descriptor)
- gui.impl.lobby.live_ops_web_events.entry_point_tooltip_view.ILiveOpsWebEventsController - **DECLARES_PROPERTY** -> gui.impl.lobby.live_ops_web_events.entry_point_tooltip_view.ILiveOpsWebEventsController.preEventStart (Runtime property descriptor)
- gui.impl.lobby.live_ops_web_events.entry_point_tooltip_view.ILiveOpsWebEventsController - **DECLARES_PROPERTY** -> gui.impl.lobby.live_ops_web_events.entry_point_tooltip_view.ILiveOpsWebEventsController.eventEnd (Runtime property descriptor)
- gui.impl.lobby.live_ops_web_events.entry_point_tooltip_view.ILiveOpsWebEventsController - **DECLARES_METHOD** -> gui.impl.lobby.live_ops_web_events.entry_point_tooltip_view.ILiveOpsWebEventsController.markEventEntered (Runtime class dictionary)
- gui.impl.lobby.live_ops_web_events.entry_point_tooltip_view.ILiveOpsWebEventsController - **DECLARES_PROPERTY** -> gui.impl.lobby.live_ops_web_events.entry_point_tooltip_view.ILiveOpsWebEventsController.isEntryPointSmall (Runtime property descriptor)
- gui.impl.lobby.live_ops_web_events.entry_point_tooltip_view.EntryPointTooltipView - **INHERITS** -> gui.impl.pub.view_impl.ViewImpl (Runtime class __bases__)
- gui.impl.lobby.live_ops_web_events.entry_point_tooltip_view.EntryPointTooltipView - **DECLARES_PROPERTY** -> gui.impl.lobby.live_ops_web_events.entry_point_tooltip_view.EntryPointTooltipView.viewModel (Runtime property descriptor)
- gui.impl.lobby.live_ops_web_events.entry_point_tooltip_view.EntryPointTooltipView - **DECLARES_METHOD** -> gui.impl.lobby.live_ops_web_events.entry_point_tooltip_view.EntryPointTooltipView._onLoading (Runtime class dictionary)
- gui.impl.lobby.live_ops_web_events.entry_point_tooltip_view.State - **INHERITS** -> enum.Enum (Runtime class __bases__)
- gui.impl.lobby.live_ops_web_events.entry_point_tooltip_view.State - **DECLARES_METHOD** -> gui.impl.lobby.live_ops_web_events.entry_point_tooltip_view.State._member_type_ (Runtime class dictionary)
- gui.impl.lobby.live_ops_web_events.entry_point_tooltip_view.EntryPointTooltipViewModel - **INHERITS** -> gui.impl.gen.view_models.views.lobby.live_ops_web_events.entry_point_base.EntryPointBase (Runtime class __bases__)
- gui.impl.lobby.live_ops_web_events.entry_point_tooltip_view.EntryPointTooltipViewModel - **DECLARES_METHOD** -> gui.impl.lobby.live_ops_web_events.entry_point_tooltip_view.EntryPointTooltipViewModel.setEventStartDate (Runtime class dictionary)
- gui.impl.lobby.live_ops_web_events.entry_point_tooltip_view.EntryPointTooltipViewModel - **DECLARES_METHOD** -> gui.impl.lobby.live_ops_web_events.entry_point_tooltip_view.EntryPointTooltipViewModel.getEventStartDate (Runtime class dictionary)
- gui.impl.lobby.live_ops_web_events.entry_point_tooltip_view.EntryPointTooltipViewModel - **DECLARES_METHOD** -> gui.impl.lobby.live_ops_web_events.entry_point_tooltip_view.EntryPointTooltipViewModel._initialize (Runtime class dictionary)
- gui.impl.lobby.live_ops_web_events.entry_point_tooltip_view.EntryPointTooltipViewModel - **DECLARES_METHOD** -> gui.impl.lobby.live_ops_web_events.entry_point_tooltip_view.EntryPointTooltipViewModel.setEventEndDate (Runtime class dictionary)
- gui.impl.lobby.live_ops_web_events.entry_point_tooltip_view.EntryPointTooltipViewModel - **DECLARES_METHOD** -> gui.impl.lobby.live_ops_web_events.entry_point_tooltip_view.EntryPointTooltipViewModel.getEventEndDate (Runtime class dictionary)
- gui.impl.lobby.live_ops_web_events.entry_point_tooltip_view.ViewSettings - **INHERITS** -> py2to3.patched_typing.Generic (Runtime class __bases__)
- gui.impl.lobby.live_ops_web_events.entry_point_tooltip_view.ViewSettings - **DECLARES_PROPERTY** -> gui.impl.lobby.live_ops_web_events.entry_point_tooltip_view.ViewSettings.sharedLayoutID (Runtime property descriptor)
- gui.impl.lobby.live_ops_web_events.entry_point_tooltip_view.ViewSettings - **DECLARES_PROPERTY** -> gui.impl.lobby.live_ops_web_events.entry_point_tooltip_view.ViewSettings.layoutID (Runtime property descriptor)
- gui.impl.lobby.live_ops_web_events.entry_point_tooltip_view.ViewSettings - **DECLARES_METHOD** -> gui.impl.lobby.live_ops_web_events.entry_point_tooltip_view.ViewSettings.clear (Runtime class dictionary)
- gui.impl.lobby.live_ops_web_events.entry_point_tooltip_view.ViewSettings - **DECLARES_PROPERTY** -> gui.impl.lobby.live_ops_web_events.entry_point_tooltip_view.ViewSettings.flags (Runtime property descriptor)
- gui.impl.lobby.live_ops_web_events.entry_point_tooltip_view.ViewSettings - **DECLARES_PROPERTY** -> gui.impl.lobby.live_ops_web_events.entry_point_tooltip_view.ViewSettings.proxy (Runtime property descriptor)
- gui.impl.lobby.live_ops_web_events.entry_point_tooltip_view.ViewSettings - **DECLARES_PROPERTY** -> gui.impl.lobby.live_ops_web_events.entry_point_tooltip_view.ViewSettings.model (Runtime property descriptor)
- gui.impl.lobby.live_ops_web_events.entry_point_tooltip_view.ViewImpl - **INHERITS** -> frameworks.wulf.view.view.View (Runtime class __bases__)
- gui.impl.lobby.live_ops_web_events.entry_point_tooltip_view.ViewImpl - **INHERITS** -> helpers.events_handler.EventsHandler (Runtime class __bases__)
- gui.impl.lobby.live_ops_web_events.entry_point_tooltip_view.ViewImpl - **INHERITS** -> py2to3.patched_typing.Generic (Runtime class __bases__)
- gui.impl.lobby.live_ops_web_events.entry_point_tooltip_view.ViewImpl - **DECLARES_METHOD** -> gui.impl.lobby.live_ops_web_events.entry_point_tooltip_view.ViewImpl._finalize (Runtime class dictionary)
- gui.impl.lobby.live_ops_web_events.entry_point_tooltip_view.ViewImpl - **DECLARES_METHOD** -> gui.impl.lobby.live_ops_web_events.entry_point_tooltip_view.ViewImpl._ViewImpl__createAdvancedTooltipContentWindow (Runtime class dictionary)
- gui.impl.lobby.live_ops_web_events.entry_point_tooltip_view.ViewImpl - **DECLARES_METHOD** -> gui.impl.lobby.live_ops_web_events.entry_point_tooltip_view.ViewImpl.prepareBackportPopOverArgs (Runtime class dictionary)
- gui.impl.lobby.live_ops_web_events.entry_point_tooltip_view.ViewImpl - **DECLARES_METHOD** -> gui.impl.lobby.live_ops_web_events.entry_point_tooltip_view.ViewImpl.createPopOver (Runtime class dictionary)
- gui.impl.lobby.live_ops_web_events.entry_point_tooltip_view.ViewImpl - **DECLARES_METHOD** -> gui.impl.lobby.live_ops_web_events.entry_point_tooltip_view.ViewImpl._ViewImpl__createSpecialTooltipContentWindow (Runtime class dictionary)
- gui.impl.lobby.live_ops_web_events.entry_point_tooltip_view.ViewImpl - **DECLARES_METHOD** -> gui.impl.lobby.live_ops_web_events.entry_point_tooltip_view.ViewImpl.createContextMenu (Runtime class dictionary)
- gui.impl.lobby.live_ops_web_events.entry_point_tooltip_view.ViewImpl - **DECLARES_METHOD** -> gui.impl.lobby.live_ops_web_events.entry_point_tooltip_view.ViewImpl.createPopOverContent (Runtime class dictionary)
- gui.impl.lobby.live_ops_web_events.entry_point_tooltip_view.ViewImpl - **DECLARES_METHOD** -> gui.impl.lobby.live_ops_web_events.entry_point_tooltip_view.ViewImpl.prepareBackportTooltipArgs (Runtime class dictionary)
- gui.impl.lobby.live_ops_web_events.entry_point_tooltip_view.ViewImpl - **DECLARES_METHOD** -> gui.impl.lobby.live_ops_web_events.entry_point_tooltip_view.ViewImpl._onLoading (Runtime class dictionary)
- gui.impl.lobby.live_ops_web_events.entry_point_tooltip_view.ViewImpl - **DECLARES_METHOD** -> gui.impl.lobby.live_ops_web_events.entry_point_tooltip_view.ViewImpl.createContextMenuContent (Runtime class dictionary)
- gui.impl.lobby.live_ops_web_events.entry_point_tooltip_view.ViewImpl - **DECLARES_METHOD** -> gui.impl.lobby.live_ops_web_events.entry_point_tooltip_view.ViewImpl.createToolTip (Runtime class dictionary)
- gui.impl.lobby.live_ops_web_events.entry_point_tooltip_view.ViewImpl - **DECLARES_METHOD** -> gui.impl.lobby.live_ops_web_events.entry_point_tooltip_view.ViewImpl._getPopOverLayer (Runtime class dictionary)
- gui.impl.lobby.live_ops_web_events.entry_point_tooltip_view.ViewImpl - **DECLARES_METHOD** -> gui.impl.lobby.live_ops_web_events.entry_point_tooltip_view.ViewImpl.createToolTipContent (Runtime class dictionary)
- gui.impl.lobby.live_ops_web_events.entry_point_tooltip_view.ViewImpl - **DECLARES_METHOD** -> gui.impl.lobby.live_ops_web_events.entry_point_tooltip_view.ViewImpl._ViewImpl__createBackportPopOverContent (Runtime class dictionary)