# gui.integrated_auction.tooltips.event_banner_tooltip

- **Source:** REPL
- **Source Status:** CONFIRMED
- **Topic:** User Interface
- **Identifier:** REPL://module/gui.integrated_auction.tooltips.event_banner_tooltip
- **Objects:** 47
- **Updated:** 2026-12-02 11:14:21

## Objects

### gui.integrated_auction.tooltips.event_banner_tooltip

- Type: module
- Evidence Levels: CONFIRMED

**Representation:**

scripts/client/gui/integrated_auction/tooltips/event_banner_tooltip.pyc

**Attributes and Metadata (JSON):**

{
  "attribute_count": 16, 
  "attribute_names": [
    "AUCTION_ENTRY_POINT_NAME", 
    "AuctionEventBannerTooltipModel", 
    "EventBannerTooltip", 
    "IEventsService", 
    "R", 
    "ViewImpl", 
    "ViewSettings", 
    "dependency", 
    "getServerUTCTime", 
    "getTimestampByStrDate"
  ]
}

**Additional Topics:** Equipment and Consumables, Events and Handlers

### gui.integrated_auction.tooltips.event_banner_tooltip.AUCTION_ENTRY_POINT_NAME

- Type: constant
- Evidence Levels: CONFIRMED

**Representation:**

IntegratedAuctionEntryPont

**Attributes and Metadata (JSON):**

{
  "value_type": "__builtin__.str"
}

**Additional Topics:** Equipment and Consumables, Events and Handlers

### gui.integrated_auction.tooltips.event_banner_tooltip.AuctionEventBannerTooltipModel

- Type: class
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "attribute_count": 9, 
  "attribute_names": [
    "_initialize", 
    "getIsAvailable", 
    "getTimerValue", 
    "setIsAvailable", 
    "setTimerValue"
  ], 
  "bases": [
    "frameworks.wulf.view.view_model.ViewModel"
  ]
}

**Additional Topics:** Battle Modes and Scenarios, Equipment and Consumables, Events and Handlers

### gui.integrated_auction.tooltips.event_banner_tooltip.AuctionEventBannerTooltipModel._initialize

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.integrated_auction.tooltips.event_banner_tooltip.AuctionEventBannerTooltipModel"
}

**Additional Topics:** Battle Modes and Scenarios, Equipment and Consumables, Events and Handlers

### gui.integrated_auction.tooltips.event_banner_tooltip.AuctionEventBannerTooltipModel.getIsAvailable

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.integrated_auction.tooltips.event_banner_tooltip.AuctionEventBannerTooltipModel"
}

**Additional Topics:** Battle Modes and Scenarios, Equipment and Consumables, Events and Handlers

### gui.integrated_auction.tooltips.event_banner_tooltip.AuctionEventBannerTooltipModel.getTimerValue

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.integrated_auction.tooltips.event_banner_tooltip.AuctionEventBannerTooltipModel"
}

**Additional Topics:** Battle Modes and Scenarios, Equipment and Consumables, Events and Handlers, Timers and Scheduling

### gui.integrated_auction.tooltips.event_banner_tooltip.AuctionEventBannerTooltipModel.setIsAvailable

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, value)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.integrated_auction.tooltips.event_banner_tooltip.AuctionEventBannerTooltipModel"
}

**Additional Topics:** Battle Modes and Scenarios, Equipment and Consumables, Events and Handlers

### gui.integrated_auction.tooltips.event_banner_tooltip.AuctionEventBannerTooltipModel.setTimerValue

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, value)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.integrated_auction.tooltips.event_banner_tooltip.AuctionEventBannerTooltipModel"
}

**Additional Topics:** Battle Modes and Scenarios, Equipment and Consumables, Events and Handlers, Timers and Scheduling

### gui.integrated_auction.tooltips.event_banner_tooltip.EventBannerTooltip

- Type: class
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "attribute_count": 15, 
  "attribute_names": [
    "_EventBannerTooltip__eventService", 
    "_EventBannerTooltip__getAuctionStart", 
    "_EventBannerTooltip__getIsAvailable", 
    "_EventBannerTooltip__getTimerValue", 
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

### gui.integrated_auction.tooltips.event_banner_tooltip.EventBannerTooltip._EventBannerTooltip__getAuctionStart

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.integrated_auction.tooltips.event_banner_tooltip.EventBannerTooltip"
}

**Additional Topics:** Equipment and Consumables, Events and Handlers

### gui.integrated_auction.tooltips.event_banner_tooltip.EventBannerTooltip._EventBannerTooltip__getIsAvailable

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.integrated_auction.tooltips.event_banner_tooltip.EventBannerTooltip"
}

**Additional Topics:** Equipment and Consumables, Events and Handlers

### gui.integrated_auction.tooltips.event_banner_tooltip.EventBannerTooltip._EventBannerTooltip__getTimerValue

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.integrated_auction.tooltips.event_banner_tooltip.EventBannerTooltip"
}

**Additional Topics:** Equipment and Consumables, Events and Handlers, Timers and Scheduling

### gui.integrated_auction.tooltips.event_banner_tooltip.EventBannerTooltip._onLoading

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, *args, **kwargs)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.integrated_auction.tooltips.event_banner_tooltip.EventBannerTooltip"
}

**Additional Topics:** Equipment and Consumables, Events and Handlers

### gui.integrated_auction.tooltips.event_banner_tooltip.EventBannerTooltip.viewModel

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.integrated_auction.tooltips.event_banner_tooltip.EventBannerTooltip"
}

**Additional Topics:** Battle Modes and Scenarios, Equipment and Consumables, Events and Handlers

### gui.integrated_auction.tooltips.event_banner_tooltip.IEventsService

- Type: class
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "attribute_count": 10, 
  "attribute_names": [
    "finalize", 
    "getEntries", 
    "getEntryData", 
    "isAvailable", 
    "onEventsListChanged", 
    "startListening", 
    "stopListening", 
    "updateEntries"
  ], 
  "bases": [
    "gui.prb_control.entities.listener.IGlobalListener"
  ]
}

**Additional Topics:** Equipment and Consumables, Events and Handlers

### gui.integrated_auction.tooltips.event_banner_tooltip.IEventsService.finalize

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.integrated_auction.tooltips.event_banner_tooltip.IEventsService"
}

**Additional Topics:** Equipment and Consumables, Events and Handlers

### gui.integrated_auction.tooltips.event_banner_tooltip.IEventsService.getEntries

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.integrated_auction.tooltips.event_banner_tooltip.IEventsService"
}

**Additional Topics:** Equipment and Consumables, Events and Handlers

### gui.integrated_auction.tooltips.event_banner_tooltip.IEventsService.getEntryData

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.integrated_auction.tooltips.event_banner_tooltip.IEventsService"
}

**Additional Topics:** Equipment and Consumables, Events and Handlers

### gui.integrated_auction.tooltips.event_banner_tooltip.IEventsService.isAvailable

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.integrated_auction.tooltips.event_banner_tooltip.IEventsService"
}

**Additional Topics:** Equipment and Consumables, Events and Handlers

### gui.integrated_auction.tooltips.event_banner_tooltip.IEventsService.startListening

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.integrated_auction.tooltips.event_banner_tooltip.IEventsService"
}

**Additional Topics:** Equipment and Consumables, Events and Handlers

### gui.integrated_auction.tooltips.event_banner_tooltip.IEventsService.stopListening

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.integrated_auction.tooltips.event_banner_tooltip.IEventsService"
}

**Additional Topics:** Equipment and Consumables, Events and Handlers

### gui.integrated_auction.tooltips.event_banner_tooltip.IEventsService.updateEntries

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.integrated_auction.tooltips.event_banner_tooltip.IEventsService"
}

**Additional Topics:** Equipment and Consumables, Events and Handlers

### gui.integrated_auction.tooltips.event_banner_tooltip.R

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

### gui.integrated_auction.tooltips.event_banner_tooltip.ViewImpl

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

### gui.integrated_auction.tooltips.event_banner_tooltip.ViewImpl._ViewImpl__createAdvancedTooltipContentWindow

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, event, parentWindow)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.integrated_auction.tooltips.event_banner_tooltip.ViewImpl"
}

### gui.integrated_auction.tooltips.event_banner_tooltip.ViewImpl._ViewImpl__createBackportPopOverContent

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, event)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.integrated_auction.tooltips.event_banner_tooltip.ViewImpl"
}

**Additional Topics:** Equipment and Consumables, Events and Handlers

### gui.integrated_auction.tooltips.event_banner_tooltip.ViewImpl._ViewImpl__createSpecialTooltipContentWindow

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, event, parentWindow)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.integrated_auction.tooltips.event_banner_tooltip.ViewImpl"
}

### gui.integrated_auction.tooltips.event_banner_tooltip.ViewImpl._finalize

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.integrated_auction.tooltips.event_banner_tooltip.ViewImpl"
}

**Additional Topics:** Equipment and Consumables, Events and Handlers

### gui.integrated_auction.tooltips.event_banner_tooltip.ViewImpl._getPopOverLayer

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.integrated_auction.tooltips.event_banner_tooltip.ViewImpl"
}

**Additional Topics:** Equipment and Consumables, Events and Handlers

### gui.integrated_auction.tooltips.event_banner_tooltip.ViewImpl._onLoading

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, *args, **kwargs)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.integrated_auction.tooltips.event_banner_tooltip.ViewImpl"
}

**Additional Topics:** Equipment and Consumables, Events and Handlers

### gui.integrated_auction.tooltips.event_banner_tooltip.ViewImpl.createContextMenu

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, event)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.integrated_auction.tooltips.event_banner_tooltip.ViewImpl"
}

**Additional Topics:** Equipment and Consumables, Events and Handlers, Localization and Text

### gui.integrated_auction.tooltips.event_banner_tooltip.ViewImpl.createContextMenuContent

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, event)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.integrated_auction.tooltips.event_banner_tooltip.ViewImpl"
}

**Additional Topics:** Equipment and Consumables, Events and Handlers, Localization and Text

### gui.integrated_auction.tooltips.event_banner_tooltip.ViewImpl.createPopOver

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, event)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.integrated_auction.tooltips.event_banner_tooltip.ViewImpl"
}

**Additional Topics:** Equipment and Consumables, Events and Handlers

### gui.integrated_auction.tooltips.event_banner_tooltip.ViewImpl.createPopOverContent

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, event)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.integrated_auction.tooltips.event_banner_tooltip.ViewImpl"
}

**Additional Topics:** Equipment and Consumables, Events and Handlers

### gui.integrated_auction.tooltips.event_banner_tooltip.ViewImpl.createToolTip

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, event)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.integrated_auction.tooltips.event_banner_tooltip.ViewImpl"
}

**Additional Topics:** Equipment and Consumables, Events and Handlers

### gui.integrated_auction.tooltips.event_banner_tooltip.ViewImpl.createToolTipContent

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, event, contentID)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.integrated_auction.tooltips.event_banner_tooltip.ViewImpl"
}

**Additional Topics:** Equipment and Consumables, Events and Handlers

### gui.integrated_auction.tooltips.event_banner_tooltip.ViewImpl.prepareBackportPopOverArgs

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, args)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.integrated_auction.tooltips.event_banner_tooltip.ViewImpl"
}

**Additional Topics:** Equipment and Consumables, Events and Handlers

### gui.integrated_auction.tooltips.event_banner_tooltip.ViewImpl.prepareBackportTooltipArgs

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, args)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.integrated_auction.tooltips.event_banner_tooltip.ViewImpl"
}

**Additional Topics:** Equipment and Consumables, Events and Handlers

### gui.integrated_auction.tooltips.event_banner_tooltip.ViewSettings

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

### gui.integrated_auction.tooltips.event_banner_tooltip.ViewSettings.clear

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.integrated_auction.tooltips.event_banner_tooltip.ViewSettings"
}

**Additional Topics:** Equipment and Consumables, Events and Handlers, Resources and Configuration, XML and Game Configuration

### gui.integrated_auction.tooltips.event_banner_tooltip.ViewSettings.flags

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": true, 
  "owner_class": "gui.integrated_auction.tooltips.event_banner_tooltip.ViewSettings"
}

**Additional Topics:** Equipment and Consumables, Events and Handlers, Resources and Configuration, XML and Game Configuration

### gui.integrated_auction.tooltips.event_banner_tooltip.ViewSettings.layoutID

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": true, 
  "owner_class": "gui.integrated_auction.tooltips.event_banner_tooltip.ViewSettings"
}

**Additional Topics:** Equipment and Consumables, Events and Handlers, Resources and Configuration, XML and Game Configuration

### gui.integrated_auction.tooltips.event_banner_tooltip.ViewSettings.model

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": true, 
  "owner_class": "gui.integrated_auction.tooltips.event_banner_tooltip.ViewSettings"
}

**Additional Topics:** Battle Modes and Scenarios, Equipment and Consumables, Events and Handlers, Resources and Configuration

### gui.integrated_auction.tooltips.event_banner_tooltip.ViewSettings.proxy

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.integrated_auction.tooltips.event_banner_tooltip.ViewSettings"
}

**Additional Topics:** Equipment and Consumables, Events and Handlers, Resources and Configuration, XML and Game Configuration

### gui.integrated_auction.tooltips.event_banner_tooltip.ViewSettings.sharedLayoutID

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": true, 
  "owner_class": "gui.integrated_auction.tooltips.event_banner_tooltip.ViewSettings"
}

**Additional Topics:** Equipment and Consumables, Events and Handlers, Resources and Configuration, XML and Game Configuration

### gui.integrated_auction.tooltips.event_banner_tooltip.getServerUTCTime

- Type: function
- Evidence Levels: CONFIRMED
- Signature: ()

**Attributes and Metadata (JSON):**

{
  "callable": true
}

**Additional Topics:** Client-Server Communication, Equipment and Consumables, Events and Handlers

### gui.integrated_auction.tooltips.event_banner_tooltip.getTimestampByStrDate

- Type: function
- Evidence Levels: CONFIRMED
- Signature: (dateStr)

**Attributes and Metadata (JSON):**

{
  "callable": true
}

**Additional Topics:** Equipment and Consumables, Events and Handlers

## Relationships

- gui.integrated_auction.tooltips.event_banner_tooltip.EventBannerTooltip - **INHERITS** -> gui.impl.pub.view_impl.ViewImpl (Runtime class __bases__)
- gui.integrated_auction.tooltips.event_banner_tooltip.EventBannerTooltip - **DECLARES_METHOD** -> gui.integrated_auction.tooltips.event_banner_tooltip.EventBannerTooltip._onLoading (Runtime class dictionary)
- gui.integrated_auction.tooltips.event_banner_tooltip.EventBannerTooltip - **DECLARES_METHOD** -> gui.integrated_auction.tooltips.event_banner_tooltip.EventBannerTooltip._EventBannerTooltip__getIsAvailable (Runtime class dictionary)
- gui.integrated_auction.tooltips.event_banner_tooltip.EventBannerTooltip - **DECLARES_PROPERTY** -> gui.integrated_auction.tooltips.event_banner_tooltip.EventBannerTooltip.viewModel (Runtime property descriptor)
- gui.integrated_auction.tooltips.event_banner_tooltip.EventBannerTooltip - **DECLARES_METHOD** -> gui.integrated_auction.tooltips.event_banner_tooltip.EventBannerTooltip._EventBannerTooltip__getTimerValue (Runtime class dictionary)
- gui.integrated_auction.tooltips.event_banner_tooltip.EventBannerTooltip - **DECLARES_METHOD** -> gui.integrated_auction.tooltips.event_banner_tooltip.EventBannerTooltip._EventBannerTooltip__getAuctionStart (Runtime class dictionary)
- gui.integrated_auction.tooltips.event_banner_tooltip - **IMPORTS** -> helpers.dependency (Runtime module namespace reference)
- gui.integrated_auction.tooltips.event_banner_tooltip.ViewSettings - **INHERITS** -> py2to3.patched_typing.Generic (Runtime class __bases__)
- gui.integrated_auction.tooltips.event_banner_tooltip.ViewSettings - **DECLARES_PROPERTY** -> gui.integrated_auction.tooltips.event_banner_tooltip.ViewSettings.sharedLayoutID (Runtime property descriptor)
- gui.integrated_auction.tooltips.event_banner_tooltip.ViewSettings - **DECLARES_PROPERTY** -> gui.integrated_auction.tooltips.event_banner_tooltip.ViewSettings.layoutID (Runtime property descriptor)
- gui.integrated_auction.tooltips.event_banner_tooltip.ViewSettings - **DECLARES_METHOD** -> gui.integrated_auction.tooltips.event_banner_tooltip.ViewSettings.clear (Runtime class dictionary)
- gui.integrated_auction.tooltips.event_banner_tooltip.ViewSettings - **DECLARES_PROPERTY** -> gui.integrated_auction.tooltips.event_banner_tooltip.ViewSettings.flags (Runtime property descriptor)
- gui.integrated_auction.tooltips.event_banner_tooltip.ViewSettings - **DECLARES_PROPERTY** -> gui.integrated_auction.tooltips.event_banner_tooltip.ViewSettings.proxy (Runtime property descriptor)
- gui.integrated_auction.tooltips.event_banner_tooltip.ViewSettings - **DECLARES_PROPERTY** -> gui.integrated_auction.tooltips.event_banner_tooltip.ViewSettings.model (Runtime property descriptor)
- gui.integrated_auction.tooltips.event_banner_tooltip.ViewImpl - **INHERITS** -> frameworks.wulf.view.view.View (Runtime class __bases__)
- gui.integrated_auction.tooltips.event_banner_tooltip.ViewImpl - **INHERITS** -> helpers.events_handler.EventsHandler (Runtime class __bases__)
- gui.integrated_auction.tooltips.event_banner_tooltip.ViewImpl - **INHERITS** -> py2to3.patched_typing.Generic (Runtime class __bases__)
- gui.integrated_auction.tooltips.event_banner_tooltip.ViewImpl - **DECLARES_METHOD** -> gui.integrated_auction.tooltips.event_banner_tooltip.ViewImpl._finalize (Runtime class dictionary)
- gui.integrated_auction.tooltips.event_banner_tooltip.ViewImpl - **DECLARES_METHOD** -> gui.integrated_auction.tooltips.event_banner_tooltip.ViewImpl._ViewImpl__createAdvancedTooltipContentWindow (Runtime class dictionary)
- gui.integrated_auction.tooltips.event_banner_tooltip.ViewImpl - **DECLARES_METHOD** -> gui.integrated_auction.tooltips.event_banner_tooltip.ViewImpl.prepareBackportPopOverArgs (Runtime class dictionary)
- gui.integrated_auction.tooltips.event_banner_tooltip.ViewImpl - **DECLARES_METHOD** -> gui.integrated_auction.tooltips.event_banner_tooltip.ViewImpl.createPopOver (Runtime class dictionary)
- gui.integrated_auction.tooltips.event_banner_tooltip.ViewImpl - **DECLARES_METHOD** -> gui.integrated_auction.tooltips.event_banner_tooltip.ViewImpl._ViewImpl__createSpecialTooltipContentWindow (Runtime class dictionary)
- gui.integrated_auction.tooltips.event_banner_tooltip.ViewImpl - **DECLARES_METHOD** -> gui.integrated_auction.tooltips.event_banner_tooltip.ViewImpl.createContextMenu (Runtime class dictionary)
- gui.integrated_auction.tooltips.event_banner_tooltip.ViewImpl - **DECLARES_METHOD** -> gui.integrated_auction.tooltips.event_banner_tooltip.ViewImpl.createPopOverContent (Runtime class dictionary)
- gui.integrated_auction.tooltips.event_banner_tooltip.ViewImpl - **DECLARES_METHOD** -> gui.integrated_auction.tooltips.event_banner_tooltip.ViewImpl.prepareBackportTooltipArgs (Runtime class dictionary)
- gui.integrated_auction.tooltips.event_banner_tooltip.ViewImpl - **DECLARES_METHOD** -> gui.integrated_auction.tooltips.event_banner_tooltip.ViewImpl._onLoading (Runtime class dictionary)
- gui.integrated_auction.tooltips.event_banner_tooltip.ViewImpl - **DECLARES_METHOD** -> gui.integrated_auction.tooltips.event_banner_tooltip.ViewImpl.createContextMenuContent (Runtime class dictionary)
- gui.integrated_auction.tooltips.event_banner_tooltip.ViewImpl - **DECLARES_METHOD** -> gui.integrated_auction.tooltips.event_banner_tooltip.ViewImpl.createToolTip (Runtime class dictionary)
- gui.integrated_auction.tooltips.event_banner_tooltip.ViewImpl - **DECLARES_METHOD** -> gui.integrated_auction.tooltips.event_banner_tooltip.ViewImpl._getPopOverLayer (Runtime class dictionary)
- gui.integrated_auction.tooltips.event_banner_tooltip.ViewImpl - **DECLARES_METHOD** -> gui.integrated_auction.tooltips.event_banner_tooltip.ViewImpl.createToolTipContent (Runtime class dictionary)
- gui.integrated_auction.tooltips.event_banner_tooltip.ViewImpl - **DECLARES_METHOD** -> gui.integrated_auction.tooltips.event_banner_tooltip.ViewImpl._ViewImpl__createBackportPopOverContent (Runtime class dictionary)
- gui.integrated_auction.tooltips.event_banner_tooltip.IEventsService - **INHERITS** -> gui.prb_control.entities.listener.IGlobalListener (Runtime class __bases__)
- gui.integrated_auction.tooltips.event_banner_tooltip.IEventsService - **DECLARES_METHOD** -> gui.integrated_auction.tooltips.event_banner_tooltip.IEventsService.updateEntries (Runtime class dictionary)
- gui.integrated_auction.tooltips.event_banner_tooltip.IEventsService - **DECLARES_METHOD** -> gui.integrated_auction.tooltips.event_banner_tooltip.IEventsService.finalize (Runtime class dictionary)
- gui.integrated_auction.tooltips.event_banner_tooltip.IEventsService - **DECLARES_METHOD** -> gui.integrated_auction.tooltips.event_banner_tooltip.IEventsService.getEntries (Runtime class dictionary)
- gui.integrated_auction.tooltips.event_banner_tooltip.IEventsService - **DECLARES_METHOD** -> gui.integrated_auction.tooltips.event_banner_tooltip.IEventsService.stopListening (Runtime class dictionary)
- gui.integrated_auction.tooltips.event_banner_tooltip.IEventsService - **DECLARES_METHOD** -> gui.integrated_auction.tooltips.event_banner_tooltip.IEventsService.getEntryData (Runtime class dictionary)
- gui.integrated_auction.tooltips.event_banner_tooltip.IEventsService - **DECLARES_METHOD** -> gui.integrated_auction.tooltips.event_banner_tooltip.IEventsService.startListening (Runtime class dictionary)
- gui.integrated_auction.tooltips.event_banner_tooltip.IEventsService - **DECLARES_PROPERTY** -> gui.integrated_auction.tooltips.event_banner_tooltip.IEventsService.isAvailable (Runtime property descriptor)
- gui.integrated_auction.tooltips.event_banner_tooltip.AuctionEventBannerTooltipModel - **INHERITS** -> frameworks.wulf.view.view_model.ViewModel (Runtime class __bases__)
- gui.integrated_auction.tooltips.event_banner_tooltip.AuctionEventBannerTooltipModel - **DECLARES_METHOD** -> gui.integrated_auction.tooltips.event_banner_tooltip.AuctionEventBannerTooltipModel.getIsAvailable (Runtime class dictionary)
- gui.integrated_auction.tooltips.event_banner_tooltip.AuctionEventBannerTooltipModel - **DECLARES_METHOD** -> gui.integrated_auction.tooltips.event_banner_tooltip.AuctionEventBannerTooltipModel._initialize (Runtime class dictionary)
- gui.integrated_auction.tooltips.event_banner_tooltip.AuctionEventBannerTooltipModel - **DECLARES_METHOD** -> gui.integrated_auction.tooltips.event_banner_tooltip.AuctionEventBannerTooltipModel.setTimerValue (Runtime class dictionary)
- gui.integrated_auction.tooltips.event_banner_tooltip.AuctionEventBannerTooltipModel - **DECLARES_METHOD** -> gui.integrated_auction.tooltips.event_banner_tooltip.AuctionEventBannerTooltipModel.getTimerValue (Runtime class dictionary)
- gui.integrated_auction.tooltips.event_banner_tooltip.AuctionEventBannerTooltipModel - **DECLARES_METHOD** -> gui.integrated_auction.tooltips.event_banner_tooltip.AuctionEventBannerTooltipModel.setIsAvailable (Runtime class dictionary)