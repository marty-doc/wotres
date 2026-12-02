# story_mode.gui.impl.lobby.event_banner_tooltip

- **Source:** REPL
- **Source Status:** CONFIRMED
- **Topic:** User Interface
- **Identifier:** REPL://module/story_mode.gui.impl.lobby.event_banner_tooltip
- **Objects:** 37
- **Updated:** 2026-12-02 11:22:57

## Objects

### story_mode.gui.impl.lobby.event_banner_tooltip

- Type: module
- Evidence Levels: CONFIRMED

**Representation:**

story_mode/scripts/client/story_mode/gui/impl/lobby/event_banner_tooltip.pyc

**Attributes and Metadata (JSON):**

{
  "attribute_count": 16, 
  "attribute_names": [
    "EventBannerTooltip", 
    "EventBannerTooltipModel", 
    "EventEntryPointTooltipLogger", 
    "R", 
    "ViewImpl", 
    "ViewSettings", 
    "absolute_import", 
    "getServerUTCTime", 
    "getTimestampFromUTC", 
    "settingsSchema"
  ]
}

**Additional Topics:** Battle Modes and Scenarios, Equipment and Consumables, Events and Handlers

### story_mode.gui.impl.lobby.event_banner_tooltip.EventBannerTooltip

- Type: class
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "attribute_count": 12, 
  "attribute_names": [
    "_abc_cache", 
    "_abc_negative_cache", 
    "_abc_negative_cache_version", 
    "_abc_registry", 
    "_finalize", 
    "_onLoading", 
    "viewModel"
  ], 
  "bases": [
    "gui.impl.pub.view_impl.ViewImpl"
  ]
}

**Additional Topics:** Battle Modes and Scenarios, Equipment and Consumables, Events and Handlers

### story_mode.gui.impl.lobby.event_banner_tooltip.EventBannerTooltip._finalize

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "story_mode.gui.impl.lobby.event_banner_tooltip.EventBannerTooltip"
}

**Additional Topics:** Battle Modes and Scenarios, Equipment and Consumables, Events and Handlers

### story_mode.gui.impl.lobby.event_banner_tooltip.EventBannerTooltip._onLoading

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, *args, **kwargs)

**Attributes and Metadata (JSON):**

{
  "owner_class": "story_mode.gui.impl.lobby.event_banner_tooltip.EventBannerTooltip"
}

**Additional Topics:** Battle Modes and Scenarios, Equipment and Consumables, Events and Handlers

### story_mode.gui.impl.lobby.event_banner_tooltip.EventBannerTooltip.viewModel

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "story_mode.gui.impl.lobby.event_banner_tooltip.EventBannerTooltip"
}

**Additional Topics:** Battle Modes and Scenarios, Equipment and Consumables, Events and Handlers

### story_mode.gui.impl.lobby.event_banner_tooltip.EventBannerTooltipModel

- Type: class
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "attribute_count": 7, 
  "attribute_names": [
    "_initialize", 
    "getTimerValue", 
    "setTimerValue"
  ], 
  "bases": [
    "frameworks.wulf.view.view_model.ViewModel"
  ]
}

**Additional Topics:** Battle Modes and Scenarios, Equipment and Consumables, Events and Handlers

### story_mode.gui.impl.lobby.event_banner_tooltip.EventBannerTooltipModel._initialize

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "story_mode.gui.impl.lobby.event_banner_tooltip.EventBannerTooltipModel"
}

**Additional Topics:** Battle Modes and Scenarios, Equipment and Consumables, Events and Handlers

### story_mode.gui.impl.lobby.event_banner_tooltip.EventBannerTooltipModel.getTimerValue

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "story_mode.gui.impl.lobby.event_banner_tooltip.EventBannerTooltipModel"
}

**Additional Topics:** Battle Modes and Scenarios, Equipment and Consumables, Events and Handlers, Timers and Scheduling

### story_mode.gui.impl.lobby.event_banner_tooltip.EventBannerTooltipModel.setTimerValue

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, value)

**Attributes and Metadata (JSON):**

{
  "owner_class": "story_mode.gui.impl.lobby.event_banner_tooltip.EventBannerTooltipModel"
}

**Additional Topics:** Battle Modes and Scenarios, Equipment and Consumables, Events and Handlers, Timers and Scheduling

### story_mode.gui.impl.lobby.event_banner_tooltip.EventEntryPointTooltipLogger

- Type: class
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "attribute_count": 6, 
  "attribute_names": [
    "start", 
    "stop"
  ], 
  "bases": [
    "story_mode.uilogging.story_mode.loggers.BaseMetricsLogger"
  ]
}

**Additional Topics:** Battle Modes and Scenarios, Equipment and Consumables, Events and Handlers, Logging and Diagnostics

### story_mode.gui.impl.lobby.event_banner_tooltip.EventEntryPointTooltipLogger.start

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "story_mode.gui.impl.lobby.event_banner_tooltip.EventEntryPointTooltipLogger"
}

**Additional Topics:** Battle Modes and Scenarios, Equipment and Consumables, Events and Handlers, Logging and Diagnostics

### story_mode.gui.impl.lobby.event_banner_tooltip.EventEntryPointTooltipLogger.stop

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (*args, **kwArgs)

**Attributes and Metadata (JSON):**

{
  "owner_class": "story_mode.gui.impl.lobby.event_banner_tooltip.EventEntryPointTooltipLogger"
}

**Additional Topics:** Battle Modes and Scenarios, Equipment and Consumables, Events and Handlers, Logging and Diagnostics

### story_mode.gui.impl.lobby.event_banner_tooltip.R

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

**Additional Topics:** XML and Game Configuration, Battle Modes and Scenarios, Equipment and Consumables, Events and Handlers

### story_mode.gui.impl.lobby.event_banner_tooltip.ViewImpl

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

**Additional Topics:** Battle Modes and Scenarios, Equipment and Consumables, Events and Handlers

### story_mode.gui.impl.lobby.event_banner_tooltip.ViewImpl._ViewImpl__createAdvancedTooltipContentWindow

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, event, parentWindow)

**Attributes and Metadata (JSON):**

{
  "owner_class": "story_mode.gui.impl.lobby.event_banner_tooltip.ViewImpl"
}

### story_mode.gui.impl.lobby.event_banner_tooltip.ViewImpl._ViewImpl__createBackportPopOverContent

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, event)

**Attributes and Metadata (JSON):**

{
  "owner_class": "story_mode.gui.impl.lobby.event_banner_tooltip.ViewImpl"
}

**Additional Topics:** Battle Modes and Scenarios, Equipment and Consumables, Events and Handlers

### story_mode.gui.impl.lobby.event_banner_tooltip.ViewImpl._ViewImpl__createSpecialTooltipContentWindow

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, event, parentWindow)

**Attributes and Metadata (JSON):**

{
  "owner_class": "story_mode.gui.impl.lobby.event_banner_tooltip.ViewImpl"
}

### story_mode.gui.impl.lobby.event_banner_tooltip.ViewImpl._finalize

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "story_mode.gui.impl.lobby.event_banner_tooltip.ViewImpl"
}

**Additional Topics:** Battle Modes and Scenarios, Equipment and Consumables, Events and Handlers

### story_mode.gui.impl.lobby.event_banner_tooltip.ViewImpl._getPopOverLayer

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "story_mode.gui.impl.lobby.event_banner_tooltip.ViewImpl"
}

**Additional Topics:** Battle Modes and Scenarios, Equipment and Consumables, Events and Handlers

### story_mode.gui.impl.lobby.event_banner_tooltip.ViewImpl._onLoading

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, *args, **kwargs)

**Attributes and Metadata (JSON):**

{
  "owner_class": "story_mode.gui.impl.lobby.event_banner_tooltip.ViewImpl"
}

**Additional Topics:** Battle Modes and Scenarios, Equipment and Consumables, Events and Handlers

### story_mode.gui.impl.lobby.event_banner_tooltip.ViewImpl.createContextMenu

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, event)

**Attributes and Metadata (JSON):**

{
  "owner_class": "story_mode.gui.impl.lobby.event_banner_tooltip.ViewImpl"
}

**Additional Topics:** Battle Modes and Scenarios, Equipment and Consumables, Events and Handlers, Localization and Text

### story_mode.gui.impl.lobby.event_banner_tooltip.ViewImpl.createContextMenuContent

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, event)

**Attributes and Metadata (JSON):**

{
  "owner_class": "story_mode.gui.impl.lobby.event_banner_tooltip.ViewImpl"
}

**Additional Topics:** Battle Modes and Scenarios, Equipment and Consumables, Events and Handlers, Localization and Text

### story_mode.gui.impl.lobby.event_banner_tooltip.ViewImpl.createPopOver

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, event)

**Attributes and Metadata (JSON):**

{
  "owner_class": "story_mode.gui.impl.lobby.event_banner_tooltip.ViewImpl"
}

**Additional Topics:** Battle Modes and Scenarios, Equipment and Consumables, Events and Handlers

### story_mode.gui.impl.lobby.event_banner_tooltip.ViewImpl.createPopOverContent

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, event)

**Attributes and Metadata (JSON):**

{
  "owner_class": "story_mode.gui.impl.lobby.event_banner_tooltip.ViewImpl"
}

**Additional Topics:** Battle Modes and Scenarios, Equipment and Consumables, Events and Handlers

### story_mode.gui.impl.lobby.event_banner_tooltip.ViewImpl.createToolTip

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, event)

**Attributes and Metadata (JSON):**

{
  "owner_class": "story_mode.gui.impl.lobby.event_banner_tooltip.ViewImpl"
}

**Additional Topics:** Battle Modes and Scenarios, Equipment and Consumables, Events and Handlers

### story_mode.gui.impl.lobby.event_banner_tooltip.ViewImpl.createToolTipContent

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, event, contentID)

**Attributes and Metadata (JSON):**

{
  "owner_class": "story_mode.gui.impl.lobby.event_banner_tooltip.ViewImpl"
}

**Additional Topics:** Battle Modes and Scenarios, Equipment and Consumables, Events and Handlers

### story_mode.gui.impl.lobby.event_banner_tooltip.ViewImpl.prepareBackportPopOverArgs

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, args)

**Attributes and Metadata (JSON):**

{
  "owner_class": "story_mode.gui.impl.lobby.event_banner_tooltip.ViewImpl"
}

**Additional Topics:** Battle Modes and Scenarios, Equipment and Consumables, Events and Handlers

### story_mode.gui.impl.lobby.event_banner_tooltip.ViewImpl.prepareBackportTooltipArgs

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, args)

**Attributes and Metadata (JSON):**

{
  "owner_class": "story_mode.gui.impl.lobby.event_banner_tooltip.ViewImpl"
}

**Additional Topics:** Battle Modes and Scenarios, Equipment and Consumables, Events and Handlers

### story_mode.gui.impl.lobby.event_banner_tooltip.ViewSettings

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

**Additional Topics:** Battle Modes and Scenarios, Equipment and Consumables, Events and Handlers, Resources and Configuration

### story_mode.gui.impl.lobby.event_banner_tooltip.ViewSettings.clear

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "story_mode.gui.impl.lobby.event_banner_tooltip.ViewSettings"
}

**Additional Topics:** Battle Modes and Scenarios, Equipment and Consumables, Events and Handlers, Resources and Configuration

### story_mode.gui.impl.lobby.event_banner_tooltip.ViewSettings.flags

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": true, 
  "owner_class": "story_mode.gui.impl.lobby.event_banner_tooltip.ViewSettings"
}

**Additional Topics:** Battle Modes and Scenarios, Equipment and Consumables, Events and Handlers, Resources and Configuration

### story_mode.gui.impl.lobby.event_banner_tooltip.ViewSettings.layoutID

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": true, 
  "owner_class": "story_mode.gui.impl.lobby.event_banner_tooltip.ViewSettings"
}

**Additional Topics:** Battle Modes and Scenarios, Equipment and Consumables, Events and Handlers, Resources and Configuration

### story_mode.gui.impl.lobby.event_banner_tooltip.ViewSettings.model

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": true, 
  "owner_class": "story_mode.gui.impl.lobby.event_banner_tooltip.ViewSettings"
}

**Additional Topics:** Battle Modes and Scenarios, Equipment and Consumables, Events and Handlers, Resources and Configuration

### story_mode.gui.impl.lobby.event_banner_tooltip.ViewSettings.proxy

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "story_mode.gui.impl.lobby.event_banner_tooltip.ViewSettings"
}

**Additional Topics:** Battle Modes and Scenarios, Equipment and Consumables, Events and Handlers, Resources and Configuration

### story_mode.gui.impl.lobby.event_banner_tooltip.ViewSettings.sharedLayoutID

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": true, 
  "owner_class": "story_mode.gui.impl.lobby.event_banner_tooltip.ViewSettings"
}

**Additional Topics:** Battle Modes and Scenarios, Equipment and Consumables, Events and Handlers, Resources and Configuration

### story_mode.gui.impl.lobby.event_banner_tooltip.getServerUTCTime

- Type: function
- Evidence Levels: CONFIRMED
- Signature: ()

**Attributes and Metadata (JSON):**

{
  "callable": true
}

**Additional Topics:** Battle Modes and Scenarios, Client-Server Communication, Equipment and Consumables, Events and Handlers

### story_mode.gui.impl.lobby.event_banner_tooltip.getTimestampFromUTC

- Type: function
- Evidence Levels: CONFIRMED
- Signature: (timeStructInUTC)

**Attributes and Metadata (JSON):**

{
  "callable": true
}

**Additional Topics:** Battle Modes and Scenarios, Equipment and Consumables, Events and Handlers

## Relationships

- story_mode.gui.impl.lobby.event_banner_tooltip.EventEntryPointTooltipLogger - **INHERITS** -> story_mode.uilogging.story_mode.loggers.BaseMetricsLogger (Runtime class __bases__)
- story_mode.gui.impl.lobby.event_banner_tooltip.EventEntryPointTooltipLogger - **DECLARES_METHOD** -> story_mode.gui.impl.lobby.event_banner_tooltip.EventEntryPointTooltipLogger.start (Runtime class dictionary)
- story_mode.gui.impl.lobby.event_banner_tooltip.EventEntryPointTooltipLogger - **DECLARES_METHOD** -> story_mode.gui.impl.lobby.event_banner_tooltip.EventEntryPointTooltipLogger.stop (Runtime class dictionary)
- story_mode.gui.impl.lobby.event_banner_tooltip.EventBannerTooltip - **INHERITS** -> gui.impl.pub.view_impl.ViewImpl (Runtime class __bases__)
- story_mode.gui.impl.lobby.event_banner_tooltip.EventBannerTooltip - **DECLARES_METHOD** -> story_mode.gui.impl.lobby.event_banner_tooltip.EventBannerTooltip._finalize (Runtime class dictionary)
- story_mode.gui.impl.lobby.event_banner_tooltip.EventBannerTooltip - **DECLARES_METHOD** -> story_mode.gui.impl.lobby.event_banner_tooltip.EventBannerTooltip._onLoading (Runtime class dictionary)
- story_mode.gui.impl.lobby.event_banner_tooltip.EventBannerTooltip - **DECLARES_PROPERTY** -> story_mode.gui.impl.lobby.event_banner_tooltip.EventBannerTooltip.viewModel (Runtime property descriptor)
- story_mode.gui.impl.lobby.event_banner_tooltip.EventBannerTooltipModel - **INHERITS** -> frameworks.wulf.view.view_model.ViewModel (Runtime class __bases__)
- story_mode.gui.impl.lobby.event_banner_tooltip.EventBannerTooltipModel - **DECLARES_METHOD** -> story_mode.gui.impl.lobby.event_banner_tooltip.EventBannerTooltipModel.setTimerValue (Runtime class dictionary)
- story_mode.gui.impl.lobby.event_banner_tooltip.EventBannerTooltipModel - **DECLARES_METHOD** -> story_mode.gui.impl.lobby.event_banner_tooltip.EventBannerTooltipModel._initialize (Runtime class dictionary)
- story_mode.gui.impl.lobby.event_banner_tooltip.EventBannerTooltipModel - **DECLARES_METHOD** -> story_mode.gui.impl.lobby.event_banner_tooltip.EventBannerTooltipModel.getTimerValue (Runtime class dictionary)
- story_mode.gui.impl.lobby.event_banner_tooltip.ViewSettings - **INHERITS** -> py2to3.patched_typing.Generic (Runtime class __bases__)
- story_mode.gui.impl.lobby.event_banner_tooltip.ViewSettings - **DECLARES_PROPERTY** -> story_mode.gui.impl.lobby.event_banner_tooltip.ViewSettings.sharedLayoutID (Runtime property descriptor)
- story_mode.gui.impl.lobby.event_banner_tooltip.ViewSettings - **DECLARES_PROPERTY** -> story_mode.gui.impl.lobby.event_banner_tooltip.ViewSettings.layoutID (Runtime property descriptor)
- story_mode.gui.impl.lobby.event_banner_tooltip.ViewSettings - **DECLARES_METHOD** -> story_mode.gui.impl.lobby.event_banner_tooltip.ViewSettings.clear (Runtime class dictionary)
- story_mode.gui.impl.lobby.event_banner_tooltip.ViewSettings - **DECLARES_PROPERTY** -> story_mode.gui.impl.lobby.event_banner_tooltip.ViewSettings.flags (Runtime property descriptor)
- story_mode.gui.impl.lobby.event_banner_tooltip.ViewSettings - **DECLARES_PROPERTY** -> story_mode.gui.impl.lobby.event_banner_tooltip.ViewSettings.proxy (Runtime property descriptor)
- story_mode.gui.impl.lobby.event_banner_tooltip.ViewSettings - **DECLARES_PROPERTY** -> story_mode.gui.impl.lobby.event_banner_tooltip.ViewSettings.model (Runtime property descriptor)
- story_mode.gui.impl.lobby.event_banner_tooltip.ViewImpl - **INHERITS** -> frameworks.wulf.view.view.View (Runtime class __bases__)
- story_mode.gui.impl.lobby.event_banner_tooltip.ViewImpl - **INHERITS** -> helpers.events_handler.EventsHandler (Runtime class __bases__)
- story_mode.gui.impl.lobby.event_banner_tooltip.ViewImpl - **INHERITS** -> py2to3.patched_typing.Generic (Runtime class __bases__)
- story_mode.gui.impl.lobby.event_banner_tooltip.ViewImpl - **DECLARES_METHOD** -> story_mode.gui.impl.lobby.event_banner_tooltip.ViewImpl._finalize (Runtime class dictionary)
- story_mode.gui.impl.lobby.event_banner_tooltip.ViewImpl - **DECLARES_METHOD** -> story_mode.gui.impl.lobby.event_banner_tooltip.ViewImpl._ViewImpl__createAdvancedTooltipContentWindow (Runtime class dictionary)
- story_mode.gui.impl.lobby.event_banner_tooltip.ViewImpl - **DECLARES_METHOD** -> story_mode.gui.impl.lobby.event_banner_tooltip.ViewImpl.prepareBackportPopOverArgs (Runtime class dictionary)
- story_mode.gui.impl.lobby.event_banner_tooltip.ViewImpl - **DECLARES_METHOD** -> story_mode.gui.impl.lobby.event_banner_tooltip.ViewImpl.createPopOver (Runtime class dictionary)
- story_mode.gui.impl.lobby.event_banner_tooltip.ViewImpl - **DECLARES_METHOD** -> story_mode.gui.impl.lobby.event_banner_tooltip.ViewImpl._ViewImpl__createSpecialTooltipContentWindow (Runtime class dictionary)
- story_mode.gui.impl.lobby.event_banner_tooltip.ViewImpl - **DECLARES_METHOD** -> story_mode.gui.impl.lobby.event_banner_tooltip.ViewImpl.createContextMenu (Runtime class dictionary)
- story_mode.gui.impl.lobby.event_banner_tooltip.ViewImpl - **DECLARES_METHOD** -> story_mode.gui.impl.lobby.event_banner_tooltip.ViewImpl.createPopOverContent (Runtime class dictionary)
- story_mode.gui.impl.lobby.event_banner_tooltip.ViewImpl - **DECLARES_METHOD** -> story_mode.gui.impl.lobby.event_banner_tooltip.ViewImpl.prepareBackportTooltipArgs (Runtime class dictionary)
- story_mode.gui.impl.lobby.event_banner_tooltip.ViewImpl - **DECLARES_METHOD** -> story_mode.gui.impl.lobby.event_banner_tooltip.ViewImpl._onLoading (Runtime class dictionary)
- story_mode.gui.impl.lobby.event_banner_tooltip.ViewImpl - **DECLARES_METHOD** -> story_mode.gui.impl.lobby.event_banner_tooltip.ViewImpl.createContextMenuContent (Runtime class dictionary)
- story_mode.gui.impl.lobby.event_banner_tooltip.ViewImpl - **DECLARES_METHOD** -> story_mode.gui.impl.lobby.event_banner_tooltip.ViewImpl.createToolTip (Runtime class dictionary)
- story_mode.gui.impl.lobby.event_banner_tooltip.ViewImpl - **DECLARES_METHOD** -> story_mode.gui.impl.lobby.event_banner_tooltip.ViewImpl._getPopOverLayer (Runtime class dictionary)
- story_mode.gui.impl.lobby.event_banner_tooltip.ViewImpl - **DECLARES_METHOD** -> story_mode.gui.impl.lobby.event_banner_tooltip.ViewImpl.createToolTipContent (Runtime class dictionary)
- story_mode.gui.impl.lobby.event_banner_tooltip.ViewImpl - **DECLARES_METHOD** -> story_mode.gui.impl.lobby.event_banner_tooltip.ViewImpl._ViewImpl__createBackportPopOverContent (Runtime class dictionary)