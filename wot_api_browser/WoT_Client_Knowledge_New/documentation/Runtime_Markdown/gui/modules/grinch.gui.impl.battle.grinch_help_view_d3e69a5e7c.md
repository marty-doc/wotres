# grinch.gui.impl.battle.grinch_help_view

- **Source:** REPL
- **Source Status:** CONFIRMED
- **Topic:** User Interface
- **Identifier:** REPL://module/grinch.gui.impl.battle.grinch_help_view
- **Objects:** 48
- **Updated:** 2026-12-02 11:00:26

## Objects

### grinch.gui.impl.battle.grinch_help_view

- Type: module
- Evidence Levels: CONFIRMED

**Representation:**

grinch/scripts/client/grinch/gui/impl/battle/grinch_help_view.pyc

**Attributes and Metadata (JSON):**

{
  "attribute_count": 20, 
  "attribute_names": [
    "ArenaType", 
    "BigWorld", 
    "GrinchHelpView", 
    "GrinchHelpViewModel", 
    "GrinchHelpWindow", 
    "MapTypeEnum", 
    "R", 
    "TYPE_CHECKING", 
    "ViewFlags", 
    "ViewImpl", 
    "ViewSettings", 
    "WindowFlags", 
    "WindowImpl", 
    "absolute_import"
  ]
}

**Additional Topics:** Battle Logic, Equipment and Consumables

### grinch.gui.impl.battle.grinch_help_view.GrinchHelpView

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

**Additional Topics:** Battle Logic, Equipment and Consumables

### grinch.gui.impl.battle.grinch_help_view.GrinchHelpView._onLoading

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, *args, **kwargs)

**Attributes and Metadata (JSON):**

{
  "owner_class": "grinch.gui.impl.battle.grinch_help_view.GrinchHelpView"
}

**Additional Topics:** Battle Logic, Equipment and Consumables

### grinch.gui.impl.battle.grinch_help_view.GrinchHelpView.viewModel

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "grinch.gui.impl.battle.grinch_help_view.GrinchHelpView"
}

**Additional Topics:** Battle Logic, Battle Modes and Scenarios, Equipment and Consumables

### grinch.gui.impl.battle.grinch_help_view.GrinchHelpViewModel

- Type: class
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "attribute_count": 7, 
  "attribute_names": [
    "_initialize", 
    "getType", 
    "setType"
  ], 
  "bases": [
    "frameworks.wulf.view.view_model.ViewModel"
  ]
}

**Additional Topics:** Battle Logic, Battle Modes and Scenarios, Equipment and Consumables

### grinch.gui.impl.battle.grinch_help_view.GrinchHelpViewModel._initialize

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "grinch.gui.impl.battle.grinch_help_view.GrinchHelpViewModel"
}

**Additional Topics:** Battle Logic, Battle Modes and Scenarios, Equipment and Consumables

### grinch.gui.impl.battle.grinch_help_view.GrinchHelpViewModel.getType

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "grinch.gui.impl.battle.grinch_help_view.GrinchHelpViewModel"
}

**Additional Topics:** Battle Logic, Battle Modes and Scenarios, Equipment and Consumables

### grinch.gui.impl.battle.grinch_help_view.GrinchHelpViewModel.setType

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, value)

**Attributes and Metadata (JSON):**

{
  "owner_class": "grinch.gui.impl.battle.grinch_help_view.GrinchHelpViewModel"
}

**Additional Topics:** Battle Logic, Battle Modes and Scenarios, Equipment and Consumables

### grinch.gui.impl.battle.grinch_help_view.GrinchHelpWindow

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

### grinch.gui.impl.battle.grinch_help_view.MapTypeEnum

- Type: class
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "attribute_count": 13, 
  "attribute_names": [
    "GIFTDEFEND", 
    "LASTGIFTSTANDING", 
    "_member_map_", 
    "_member_names_", 
    "_member_type_", 
    "_value2member_map_"
  ], 
  "bases": [
    "enum.Enum"
  ]
}

**Additional Topics:** Battle Logic, Equipment and Consumables

### grinch.gui.impl.battle.grinch_help_view.MapTypeEnum._member_type_

- Type: method
- Evidence Levels: CONFIRMED

**Documentation:**

The most base type

**Attributes and Metadata (JSON):**

{
  "owner_class": "grinch.gui.impl.battle.grinch_help_view.MapTypeEnum"
}

**Additional Topics:** Battle Logic, Equipment and Consumables

### grinch.gui.impl.battle.grinch_help_view.R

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

### grinch.gui.impl.battle.grinch_help_view.TYPE_CHECKING

- Type: constant
- Evidence Levels: CONFIRMED

**Representation:**

False

**Attributes and Metadata (JSON):**

{
  "value_type": "__builtin__.bool"
}

**Additional Topics:** Battle Logic, Equipment and Consumables

### grinch.gui.impl.battle.grinch_help_view.ViewFlags

- Type: class
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "attribute_count": 11, 
  "attribute_names": [
    "LOBBY_SUB_VIEW", 
    "LOBBY_TOP_SUB_VIEW", 
    "MAIN_VIEW", 
    "OLD_STYLE_VIEW", 
    "POP_OVER_DECORATOR", 
    "VIEW", 
    "VIEW_TYPE_MASK", 
    "WINDOW_DECORATOR", 
    "getViewType"
  ], 
  "bases": [
    "shared_utils.CONST_CONTAINER"
  ]
}

**Additional Topics:** Battle Logic, Equipment and Consumables

### grinch.gui.impl.battle.grinch_help_view.ViewFlags.getViewType

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (cls, flags)

**Attributes and Metadata (JSON):**

{
  "owner_class": "grinch.gui.impl.battle.grinch_help_view.ViewFlags"
}

**Additional Topics:** Battle Logic, Equipment and Consumables

### grinch.gui.impl.battle.grinch_help_view.ViewImpl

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

**Additional Topics:** Battle Logic, Equipment and Consumables

### grinch.gui.impl.battle.grinch_help_view.ViewImpl._ViewImpl__createAdvancedTooltipContentWindow

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, event, parentWindow)

**Attributes and Metadata (JSON):**

{
  "owner_class": "grinch.gui.impl.battle.grinch_help_view.ViewImpl"
}

### grinch.gui.impl.battle.grinch_help_view.ViewImpl._ViewImpl__createBackportPopOverContent

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, event)

**Attributes and Metadata (JSON):**

{
  "owner_class": "grinch.gui.impl.battle.grinch_help_view.ViewImpl"
}

**Additional Topics:** Battle Logic, Equipment and Consumables

### grinch.gui.impl.battle.grinch_help_view.ViewImpl._ViewImpl__createSpecialTooltipContentWindow

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, event, parentWindow)

**Attributes and Metadata (JSON):**

{
  "owner_class": "grinch.gui.impl.battle.grinch_help_view.ViewImpl"
}

### grinch.gui.impl.battle.grinch_help_view.ViewImpl._finalize

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "grinch.gui.impl.battle.grinch_help_view.ViewImpl"
}

**Additional Topics:** Battle Logic, Equipment and Consumables

### grinch.gui.impl.battle.grinch_help_view.ViewImpl._getPopOverLayer

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "grinch.gui.impl.battle.grinch_help_view.ViewImpl"
}

**Additional Topics:** Battle Logic, Equipment and Consumables

### grinch.gui.impl.battle.grinch_help_view.ViewImpl._onLoading

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, *args, **kwargs)

**Attributes and Metadata (JSON):**

{
  "owner_class": "grinch.gui.impl.battle.grinch_help_view.ViewImpl"
}

**Additional Topics:** Battle Logic, Equipment and Consumables

### grinch.gui.impl.battle.grinch_help_view.ViewImpl.createContextMenu

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, event)

**Attributes and Metadata (JSON):**

{
  "owner_class": "grinch.gui.impl.battle.grinch_help_view.ViewImpl"
}

**Additional Topics:** Battle Logic, Equipment and Consumables, Localization and Text

### grinch.gui.impl.battle.grinch_help_view.ViewImpl.createContextMenuContent

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, event)

**Attributes and Metadata (JSON):**

{
  "owner_class": "grinch.gui.impl.battle.grinch_help_view.ViewImpl"
}

**Additional Topics:** Battle Logic, Equipment and Consumables, Localization and Text

### grinch.gui.impl.battle.grinch_help_view.ViewImpl.createPopOver

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, event)

**Attributes and Metadata (JSON):**

{
  "owner_class": "grinch.gui.impl.battle.grinch_help_view.ViewImpl"
}

**Additional Topics:** Battle Logic, Equipment and Consumables

### grinch.gui.impl.battle.grinch_help_view.ViewImpl.createPopOverContent

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, event)

**Attributes and Metadata (JSON):**

{
  "owner_class": "grinch.gui.impl.battle.grinch_help_view.ViewImpl"
}

**Additional Topics:** Battle Logic, Equipment and Consumables

### grinch.gui.impl.battle.grinch_help_view.ViewImpl.createToolTip

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, event)

**Attributes and Metadata (JSON):**

{
  "owner_class": "grinch.gui.impl.battle.grinch_help_view.ViewImpl"
}

**Additional Topics:** Battle Logic, Equipment and Consumables

### grinch.gui.impl.battle.grinch_help_view.ViewImpl.createToolTipContent

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, event, contentID)

**Attributes and Metadata (JSON):**

{
  "owner_class": "grinch.gui.impl.battle.grinch_help_view.ViewImpl"
}

**Additional Topics:** Battle Logic, Equipment and Consumables

### grinch.gui.impl.battle.grinch_help_view.ViewImpl.prepareBackportPopOverArgs

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, args)

**Attributes and Metadata (JSON):**

{
  "owner_class": "grinch.gui.impl.battle.grinch_help_view.ViewImpl"
}

**Additional Topics:** Battle Logic, Equipment and Consumables

### grinch.gui.impl.battle.grinch_help_view.ViewImpl.prepareBackportTooltipArgs

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, args)

**Attributes and Metadata (JSON):**

{
  "owner_class": "grinch.gui.impl.battle.grinch_help_view.ViewImpl"
}

**Additional Topics:** Battle Logic, Equipment and Consumables

### grinch.gui.impl.battle.grinch_help_view.ViewSettings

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

**Additional Topics:** Battle Logic, Equipment and Consumables, Resources and Configuration, XML and Game Configuration

### grinch.gui.impl.battle.grinch_help_view.ViewSettings.clear

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "grinch.gui.impl.battle.grinch_help_view.ViewSettings"
}

**Additional Topics:** Battle Logic, Equipment and Consumables, Resources and Configuration, XML and Game Configuration

### grinch.gui.impl.battle.grinch_help_view.ViewSettings.flags

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": true, 
  "owner_class": "grinch.gui.impl.battle.grinch_help_view.ViewSettings"
}

**Additional Topics:** Battle Logic, Equipment and Consumables, Resources and Configuration, XML and Game Configuration

### grinch.gui.impl.battle.grinch_help_view.ViewSettings.layoutID

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": true, 
  "owner_class": "grinch.gui.impl.battle.grinch_help_view.ViewSettings"
}

**Additional Topics:** Battle Logic, Equipment and Consumables, Resources and Configuration, XML and Game Configuration

### grinch.gui.impl.battle.grinch_help_view.ViewSettings.model

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": true, 
  "owner_class": "grinch.gui.impl.battle.grinch_help_view.ViewSettings"
}

**Additional Topics:** Battle Logic, Battle Modes and Scenarios, Equipment and Consumables, Resources and Configuration

### grinch.gui.impl.battle.grinch_help_view.ViewSettings.proxy

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "grinch.gui.impl.battle.grinch_help_view.ViewSettings"
}

**Additional Topics:** Battle Logic, Equipment and Consumables, Resources and Configuration, XML and Game Configuration

### grinch.gui.impl.battle.grinch_help_view.ViewSettings.sharedLayoutID

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": true, 
  "owner_class": "grinch.gui.impl.battle.grinch_help_view.ViewSettings"
}

**Additional Topics:** Battle Logic, Equipment and Consumables, Resources and Configuration, XML and Game Configuration

### grinch.gui.impl.battle.grinch_help_view.WindowFlags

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

### grinch.gui.impl.battle.grinch_help_view.WindowImpl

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

### grinch.gui.impl.battle.grinch_help_view.WindowImpl._onClosed

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "grinch.gui.impl.battle.grinch_help_view.WindowImpl"
}

### grinch.gui.impl.battle.grinch_help_view.WindowImpl._onDecoratorReady

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "grinch.gui.impl.battle.grinch_help_view.WindowImpl"
}

### grinch.gui.impl.battle.grinch_help_view.WindowImpl._onDecoratorReleased

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "grinch.gui.impl.battle.grinch_help_view.WindowImpl"
}

### grinch.gui.impl.battle.grinch_help_view.WindowImpl._onMinimize

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "grinch.gui.impl.battle.grinch_help_view.WindowImpl"
}

### grinch.gui.impl.battle.grinch_help_view.WindowImpl.area

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "grinch.gui.impl.battle.grinch_help_view.WindowImpl"
}

### grinch.gui.impl.battle.grinch_help_view.WindowImpl.cascade

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "grinch.gui.impl.battle.grinch_help_view.WindowImpl"
}

### grinch.gui.impl.battle.grinch_help_view.WindowImpl.center

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "grinch.gui.impl.battle.grinch_help_view.WindowImpl"
}

### grinch.gui.impl.battle.grinch_help_view.WindowImpl.move

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "grinch.gui.impl.battle.grinch_help_view.WindowImpl"
}

### grinch.gui.impl.battle.grinch_help_view.WindowImpl.windowModel

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "grinch.gui.impl.battle.grinch_help_view.WindowImpl"
}

## Relationships

- grinch.gui.impl.battle.grinch_help_view.ViewFlags - **INHERITS** -> shared_utils.CONST_CONTAINER (Runtime class __bases__)
- grinch.gui.impl.battle.grinch_help_view.ViewFlags - **DECLARES_METHOD** -> grinch.gui.impl.battle.grinch_help_view.ViewFlags.getViewType (Runtime class dictionary)
- grinch.gui.impl.battle.grinch_help_view.WindowImpl - **INHERITS** -> frameworks.wulf.windows_system.window.Window (Runtime class __bases__)
- grinch.gui.impl.battle.grinch_help_view.WindowImpl - **DECLARES_METHOD** -> grinch.gui.impl.battle.grinch_help_view.WindowImpl._onClosed (Runtime class dictionary)
- grinch.gui.impl.battle.grinch_help_view.WindowImpl - **DECLARES_METHOD** -> grinch.gui.impl.battle.grinch_help_view.WindowImpl._onMinimize (Runtime class dictionary)
- grinch.gui.impl.battle.grinch_help_view.WindowImpl - **DECLARES_METHOD** -> grinch.gui.impl.battle.grinch_help_view.WindowImpl.center (Runtime class dictionary)
- grinch.gui.impl.battle.grinch_help_view.WindowImpl - **DECLARES_PROPERTY** -> grinch.gui.impl.battle.grinch_help_view.WindowImpl.area (Runtime property descriptor)
- grinch.gui.impl.battle.grinch_help_view.WindowImpl - **DECLARES_METHOD** -> grinch.gui.impl.battle.grinch_help_view.WindowImpl.move (Runtime class dictionary)
- grinch.gui.impl.battle.grinch_help_view.WindowImpl - **DECLARES_METHOD** -> grinch.gui.impl.battle.grinch_help_view.WindowImpl.cascade (Runtime class dictionary)
- grinch.gui.impl.battle.grinch_help_view.WindowImpl - **DECLARES_METHOD** -> grinch.gui.impl.battle.grinch_help_view.WindowImpl._onDecoratorReleased (Runtime class dictionary)
- grinch.gui.impl.battle.grinch_help_view.WindowImpl - **DECLARES_PROPERTY** -> grinch.gui.impl.battle.grinch_help_view.WindowImpl.windowModel (Runtime property descriptor)
- grinch.gui.impl.battle.grinch_help_view.WindowImpl - **DECLARES_METHOD** -> grinch.gui.impl.battle.grinch_help_view.WindowImpl._onDecoratorReady (Runtime class dictionary)
- grinch.gui.impl.battle.grinch_help_view.GrinchHelpView - **INHERITS** -> gui.impl.pub.view_impl.ViewImpl (Runtime class __bases__)
- grinch.gui.impl.battle.grinch_help_view.GrinchHelpView - **DECLARES_METHOD** -> grinch.gui.impl.battle.grinch_help_view.GrinchHelpView._onLoading (Runtime class dictionary)
- grinch.gui.impl.battle.grinch_help_view.GrinchHelpView - **DECLARES_PROPERTY** -> grinch.gui.impl.battle.grinch_help_view.GrinchHelpView.viewModel (Runtime property descriptor)
- grinch.gui.impl.battle.grinch_help_view.WindowFlags - **INHERITS** -> shared_utils.CONST_CONTAINER (Runtime class __bases__)
- grinch.gui.impl.battle.grinch_help_view - **IMPORTS** -> ArenaType (Runtime module namespace reference)
- grinch.gui.impl.battle.grinch_help_view.MapTypeEnum - **INHERITS** -> enum.Enum (Runtime class __bases__)
- grinch.gui.impl.battle.grinch_help_view.MapTypeEnum - **DECLARES_METHOD** -> grinch.gui.impl.battle.grinch_help_view.MapTypeEnum._member_type_ (Runtime class dictionary)
- grinch.gui.impl.battle.grinch_help_view.ViewImpl - **INHERITS** -> frameworks.wulf.view.view.View (Runtime class __bases__)
- grinch.gui.impl.battle.grinch_help_view.ViewImpl - **INHERITS** -> helpers.events_handler.EventsHandler (Runtime class __bases__)
- grinch.gui.impl.battle.grinch_help_view.ViewImpl - **INHERITS** -> py2to3.patched_typing.Generic (Runtime class __bases__)
- grinch.gui.impl.battle.grinch_help_view.ViewImpl - **DECLARES_METHOD** -> grinch.gui.impl.battle.grinch_help_view.ViewImpl._finalize (Runtime class dictionary)
- grinch.gui.impl.battle.grinch_help_view.ViewImpl - **DECLARES_METHOD** -> grinch.gui.impl.battle.grinch_help_view.ViewImpl._ViewImpl__createAdvancedTooltipContentWindow (Runtime class dictionary)
- grinch.gui.impl.battle.grinch_help_view.ViewImpl - **DECLARES_METHOD** -> grinch.gui.impl.battle.grinch_help_view.ViewImpl.prepareBackportPopOverArgs (Runtime class dictionary)
- grinch.gui.impl.battle.grinch_help_view.ViewImpl - **DECLARES_METHOD** -> grinch.gui.impl.battle.grinch_help_view.ViewImpl.createPopOver (Runtime class dictionary)
- grinch.gui.impl.battle.grinch_help_view.ViewImpl - **DECLARES_METHOD** -> grinch.gui.impl.battle.grinch_help_view.ViewImpl._ViewImpl__createSpecialTooltipContentWindow (Runtime class dictionary)
- grinch.gui.impl.battle.grinch_help_view.ViewImpl - **DECLARES_METHOD** -> grinch.gui.impl.battle.grinch_help_view.ViewImpl.createContextMenu (Runtime class dictionary)
- grinch.gui.impl.battle.grinch_help_view.ViewImpl - **DECLARES_METHOD** -> grinch.gui.impl.battle.grinch_help_view.ViewImpl.createPopOverContent (Runtime class dictionary)
- grinch.gui.impl.battle.grinch_help_view.ViewImpl - **DECLARES_METHOD** -> grinch.gui.impl.battle.grinch_help_view.ViewImpl.prepareBackportTooltipArgs (Runtime class dictionary)
- grinch.gui.impl.battle.grinch_help_view.ViewImpl - **DECLARES_METHOD** -> grinch.gui.impl.battle.grinch_help_view.ViewImpl._onLoading (Runtime class dictionary)
- grinch.gui.impl.battle.grinch_help_view.ViewImpl - **DECLARES_METHOD** -> grinch.gui.impl.battle.grinch_help_view.ViewImpl.createContextMenuContent (Runtime class dictionary)
- grinch.gui.impl.battle.grinch_help_view.ViewImpl - **DECLARES_METHOD** -> grinch.gui.impl.battle.grinch_help_view.ViewImpl.createToolTip (Runtime class dictionary)
- grinch.gui.impl.battle.grinch_help_view.ViewImpl - **DECLARES_METHOD** -> grinch.gui.impl.battle.grinch_help_view.ViewImpl._getPopOverLayer (Runtime class dictionary)
- grinch.gui.impl.battle.grinch_help_view.ViewImpl - **DECLARES_METHOD** -> grinch.gui.impl.battle.grinch_help_view.ViewImpl.createToolTipContent (Runtime class dictionary)
- grinch.gui.impl.battle.grinch_help_view.ViewImpl - **DECLARES_METHOD** -> grinch.gui.impl.battle.grinch_help_view.ViewImpl._ViewImpl__createBackportPopOverContent (Runtime class dictionary)
- grinch.gui.impl.battle.grinch_help_view.ViewSettings - **INHERITS** -> py2to3.patched_typing.Generic (Runtime class __bases__)
- grinch.gui.impl.battle.grinch_help_view.ViewSettings - **DECLARES_PROPERTY** -> grinch.gui.impl.battle.grinch_help_view.ViewSettings.sharedLayoutID (Runtime property descriptor)
- grinch.gui.impl.battle.grinch_help_view.ViewSettings - **DECLARES_PROPERTY** -> grinch.gui.impl.battle.grinch_help_view.ViewSettings.layoutID (Runtime property descriptor)
- grinch.gui.impl.battle.grinch_help_view.ViewSettings - **DECLARES_METHOD** -> grinch.gui.impl.battle.grinch_help_view.ViewSettings.clear (Runtime class dictionary)
- grinch.gui.impl.battle.grinch_help_view.ViewSettings - **DECLARES_PROPERTY** -> grinch.gui.impl.battle.grinch_help_view.ViewSettings.flags (Runtime property descriptor)
- grinch.gui.impl.battle.grinch_help_view.ViewSettings - **DECLARES_PROPERTY** -> grinch.gui.impl.battle.grinch_help_view.ViewSettings.proxy (Runtime property descriptor)
- grinch.gui.impl.battle.grinch_help_view.ViewSettings - **DECLARES_PROPERTY** -> grinch.gui.impl.battle.grinch_help_view.ViewSettings.model (Runtime property descriptor)
- grinch.gui.impl.battle.grinch_help_view.GrinchHelpWindow - **INHERITS** -> gui.impl.pub.window_impl.WindowImpl (Runtime class __bases__)
- grinch.gui.impl.battle.grinch_help_view.GrinchHelpViewModel - **INHERITS** -> frameworks.wulf.view.view_model.ViewModel (Runtime class __bases__)
- grinch.gui.impl.battle.grinch_help_view.GrinchHelpViewModel - **DECLARES_METHOD** -> grinch.gui.impl.battle.grinch_help_view.GrinchHelpViewModel._initialize (Runtime class dictionary)
- grinch.gui.impl.battle.grinch_help_view.GrinchHelpViewModel - **DECLARES_METHOD** -> grinch.gui.impl.battle.grinch_help_view.GrinchHelpViewModel.getType (Runtime class dictionary)
- grinch.gui.impl.battle.grinch_help_view.GrinchHelpViewModel - **DECLARES_METHOD** -> grinch.gui.impl.battle.grinch_help_view.GrinchHelpViewModel.setType (Runtime class dictionary)
- grinch.gui.impl.battle.grinch_help_view - **IMPORTS** -> BigWorld (Runtime module namespace reference)