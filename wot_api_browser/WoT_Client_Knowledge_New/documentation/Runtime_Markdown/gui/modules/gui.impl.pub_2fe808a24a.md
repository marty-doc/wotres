# gui.impl.pub

- **Source:** REPL
- **Source Status:** CONFIRMED
- **Topic:** User Interface
- **Identifier:** REPL://module/gui.impl.pub
- **Objects:** 57
- **Updated:** 2026-12-02 11:14:13

## Objects

### gui.impl.pub

- Type: module
- Evidence Levels: CONFIRMED

**Representation:**

scripts/client/gui/impl/pub/__init__.pyc

**Attributes and Metadata (JSON):**

{
  "attribute_count": 44, 
  "attribute_names": [
    "AdvancedToolTipWindow", 
    "ContextMenuContent", 
    "ContextMenuID", 
    "ContextMenuWindow", 
    "MainWindow", 
    "PopOverViewImpl", 
    "PopOverWindow", 
    "ServiceWindow", 
    "SimpleToolTipWindow", 
    "StandardWindow", 
    "ToolTipWindow", 
    "ViewImpl", 
    "WindowImpl", 
    "WindowView", 
    "absolute_import", 
    "context_menu_window", 
    "dialog_window", 
    "fullscreen_manager", 
    "gui_impl_constants", 
    "lobby_window", 
    "main_view", 
    "main_window", 
    "notification_commands", 
    "notification_window_controller", 
    "pop_over_window", 
    "pure_dialog_window", 
    "service_window", 
    "simple_dialog_window", 
    "standard_window", 
    "tooltip_window", 
    "view_component", 
    "view_impl", 
    "view_impl_helpers", 
    "window_impl", 
    "window_loader_controller", 
    "window_view"
  ]
}

**Additional Topics:** Equipment and Consumables

### gui.impl.pub.AdvancedToolTipWindow

- Type: class
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "attribute_count": 4, 
  "attribute_names": [], 
  "bases": [
    "gui.impl.pub.tooltip_window.ToolTipWindow"
  ]
}

**Additional Topics:** Equipment and Consumables

### gui.impl.pub.ContextMenuContent

- Type: class
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "attribute_count": 20, 
  "attribute_names": [
    "_ContextMenuContent__onItemClicked", 
    "_abc_cache", 
    "_abc_negative_cache", 
    "_abc_negative_cache_version", 
    "_abc_registry", 
    "_addItem", 
    "_addSeparator", 
    "_addSubItem", 
    "_finalize", 
    "_initItems", 
    "_onAction", 
    "_onLoading", 
    "_updateItem", 
    "isGameface", 
    "viewModel"
  ], 
  "bases": [
    "frameworks.wulf.view.view.View"
  ]
}

**Additional Topics:** Equipment and Consumables, Localization and Text

### gui.impl.pub.ContextMenuContent._ContextMenuContent__onItemClicked

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.pub.ContextMenuContent"
}

**Additional Topics:** Equipment and Consumables, Localization and Text

### gui.impl.pub.ContextMenuContent._addItem

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.pub.ContextMenuContent"
}

**Additional Topics:** Equipment and Consumables, Localization and Text

### gui.impl.pub.ContextMenuContent._addSeparator

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.pub.ContextMenuContent"
}

**Additional Topics:** Equipment and Consumables, Localization and Text

### gui.impl.pub.ContextMenuContent._addSubItem

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.pub.ContextMenuContent"
}

**Additional Topics:** Equipment and Consumables, Localization and Text

### gui.impl.pub.ContextMenuContent._finalize

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.pub.ContextMenuContent"
}

**Additional Topics:** Equipment and Consumables, Localization and Text

### gui.impl.pub.ContextMenuContent._initItems

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.pub.ContextMenuContent"
}

**Additional Topics:** Equipment and Consumables, Localization and Text

### gui.impl.pub.ContextMenuContent._onAction

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, actionID)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.pub.ContextMenuContent"
}

**Additional Topics:** Equipment and Consumables, Localization and Text

### gui.impl.pub.ContextMenuContent._onLoading

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, *args, **kwargs)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.pub.ContextMenuContent"
}

**Additional Topics:** Equipment and Consumables, Localization and Text

### gui.impl.pub.ContextMenuContent._updateItem

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.pub.ContextMenuContent"
}

**Additional Topics:** Equipment and Consumables, Localization and Text

### gui.impl.pub.ContextMenuContent.isGameface

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.impl.pub.ContextMenuContent"
}

**Additional Topics:** Equipment and Consumables, Localization and Text

### gui.impl.pub.ContextMenuContent.viewModel

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.impl.pub.ContextMenuContent"
}

**Additional Topics:** Battle Modes and Scenarios, Equipment and Consumables, Localization and Text

### gui.impl.pub.ContextMenuID

- Type: class
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "attribute_count": 3, 
  "attribute_names": [
    "EXAMPLE_ID"
  ], 
  "bases": [
    "shared_utils.CONST_CONTAINER"
  ]
}

**Additional Topics:** Equipment and Consumables, Localization and Text

### gui.impl.pub.ContextMenuWindow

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

**Additional Topics:** Equipment and Consumables, Localization and Text

### gui.impl.pub.MainWindow

- Type: class
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "attribute_count": 6, 
  "attribute_names": [
    "_finalize", 
    "_initialize"
  ], 
  "bases": [
    "gui.impl.pub.window_impl.WindowImpl"
  ]
}

**Additional Topics:** Equipment and Consumables

### gui.impl.pub.MainWindow._finalize

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.pub.MainWindow"
}

**Additional Topics:** Equipment and Consumables

### gui.impl.pub.MainWindow._initialize

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.pub.MainWindow"
}

**Additional Topics:** Equipment and Consumables

### gui.impl.pub.PopOverViewImpl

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

**Additional Topics:** Equipment and Consumables

### gui.impl.pub.PopOverViewImpl.isCloseBtnVisible

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.impl.pub.PopOverViewImpl"
}

**Additional Topics:** Equipment and Consumables

### gui.impl.pub.PopOverWindow

- Type: class
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "attribute_count": 5, 
  "attribute_names": [
    "popOverModel"
  ], 
  "bases": [
    "gui.impl.pub.window_impl.WindowImpl"
  ]
}

**Additional Topics:** Equipment and Consumables

### gui.impl.pub.PopOverWindow.popOverModel

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.impl.pub.PopOverWindow"
}

**Additional Topics:** Battle Modes and Scenarios, Equipment and Consumables

### gui.impl.pub.ServiceWindow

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

### gui.impl.pub.SimpleToolTipWindow

- Type: class
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "attribute_count": 6, 
  "attribute_names": [
    "_SimpleToolTipWindow__gui", 
    "makeString"
  ], 
  "bases": [
    "gui.impl.pub.tooltip_window.ToolTipWindow"
  ]
}

**Additional Topics:** Equipment and Consumables

### gui.impl.pub.SimpleToolTipWindow.makeString

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (cls, value)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.pub.SimpleToolTipWindow"
}

**Additional Topics:** Equipment and Consumables

### gui.impl.pub.StandardWindow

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

### gui.impl.pub.ToolTipWindow

- Type: class
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "attribute_count": 8, 
  "attribute_names": [
    "_onReady", 
    "_posX", 
    "_posY", 
    "move"
  ], 
  "bases": [
    "gui.impl.pub.window_impl.WindowImpl"
  ]
}

**Additional Topics:** Equipment and Consumables

### gui.impl.pub.ToolTipWindow._onReady

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.pub.ToolTipWindow"
}

**Additional Topics:** Equipment and Consumables

### gui.impl.pub.ToolTipWindow.move

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.pub.ToolTipWindow"
}

**Additional Topics:** Equipment and Consumables

### gui.impl.pub.ViewImpl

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

**Additional Topics:** Equipment and Consumables

### gui.impl.pub.ViewImpl._ViewImpl__createAdvancedTooltipContentWindow

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, event, parentWindow)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.pub.ViewImpl"
}

### gui.impl.pub.ViewImpl._ViewImpl__createBackportPopOverContent

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, event)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.pub.ViewImpl"
}

**Additional Topics:** Equipment and Consumables

### gui.impl.pub.ViewImpl._ViewImpl__createSpecialTooltipContentWindow

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, event, parentWindow)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.pub.ViewImpl"
}

### gui.impl.pub.ViewImpl._finalize

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.pub.ViewImpl"
}

**Additional Topics:** Equipment and Consumables

### gui.impl.pub.ViewImpl._getPopOverLayer

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.pub.ViewImpl"
}

**Additional Topics:** Equipment and Consumables

### gui.impl.pub.ViewImpl._onLoading

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, *args, **kwargs)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.pub.ViewImpl"
}

**Additional Topics:** Equipment and Consumables

### gui.impl.pub.ViewImpl.createContextMenu

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, event)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.pub.ViewImpl"
}

**Additional Topics:** Equipment and Consumables, Localization and Text

### gui.impl.pub.ViewImpl.createContextMenuContent

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, event)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.pub.ViewImpl"
}

**Additional Topics:** Equipment and Consumables, Localization and Text

### gui.impl.pub.ViewImpl.createPopOver

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, event)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.pub.ViewImpl"
}

**Additional Topics:** Equipment and Consumables

### gui.impl.pub.ViewImpl.createPopOverContent

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, event)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.pub.ViewImpl"
}

**Additional Topics:** Equipment and Consumables

### gui.impl.pub.ViewImpl.createToolTip

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, event)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.pub.ViewImpl"
}

**Additional Topics:** Equipment and Consumables

### gui.impl.pub.ViewImpl.createToolTipContent

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, event, contentID)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.pub.ViewImpl"
}

**Additional Topics:** Equipment and Consumables

### gui.impl.pub.ViewImpl.prepareBackportPopOverArgs

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, args)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.pub.ViewImpl"
}

**Additional Topics:** Equipment and Consumables

### gui.impl.pub.ViewImpl.prepareBackportTooltipArgs

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, args)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.pub.ViewImpl"
}

**Additional Topics:** Equipment and Consumables

### gui.impl.pub.WindowImpl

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

### gui.impl.pub.WindowImpl._onClosed

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.pub.WindowImpl"
}

**Additional Topics:** Equipment and Consumables

### gui.impl.pub.WindowImpl._onDecoratorReady

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.pub.WindowImpl"
}

**Additional Topics:** Equipment and Consumables, Python API and Object Model

### gui.impl.pub.WindowImpl._onDecoratorReleased

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.pub.WindowImpl"
}

**Additional Topics:** Equipment and Consumables, Python API and Object Model

### gui.impl.pub.WindowImpl._onMinimize

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.pub.WindowImpl"
}

**Additional Topics:** Equipment and Consumables

### gui.impl.pub.WindowImpl.area

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.impl.pub.WindowImpl"
}

**Additional Topics:** Equipment and Consumables

### gui.impl.pub.WindowImpl.cascade

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.pub.WindowImpl"
}

**Additional Topics:** Equipment and Consumables

### gui.impl.pub.WindowImpl.center

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.pub.WindowImpl"
}

**Additional Topics:** Equipment and Consumables

### gui.impl.pub.WindowImpl.move

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.pub.WindowImpl"
}

**Additional Topics:** Equipment and Consumables

### gui.impl.pub.WindowImpl.windowModel

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.impl.pub.WindowImpl"
}

**Additional Topics:** Battle Modes and Scenarios, Equipment and Consumables

### gui.impl.pub.WindowView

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
    "frameworks.wulf.view.view.View"
  ]
}

### gui.impl.pub.WindowView.viewModel

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.impl.pub.WindowView"
}

## Relationships

- gui.impl.pub.StandardWindow - **INHERITS** -> gui.impl.pub.window_impl.WindowImpl (Runtime class __bases__)
- gui.impl.pub - **IMPORTS** -> gui.impl.pub.notification_window_controller (Runtime module namespace reference)
- gui.impl.pub.WindowView - **INHERITS** -> frameworks.wulf.view.view.View (Runtime class __bases__)
- gui.impl.pub.WindowView - **DECLARES_PROPERTY** -> gui.impl.pub.WindowView.viewModel (Runtime property descriptor)
- gui.impl.pub.ServiceWindow - **INHERITS** -> gui.impl.pub.window_impl.WindowImpl (Runtime class __bases__)
- gui.impl.pub.ViewImpl - **INHERITS** -> frameworks.wulf.view.view.View (Runtime class __bases__)
- gui.impl.pub.ViewImpl - **INHERITS** -> helpers.events_handler.EventsHandler (Runtime class __bases__)
- gui.impl.pub.ViewImpl - **INHERITS** -> py2to3.patched_typing.Generic (Runtime class __bases__)
- gui.impl.pub.ViewImpl - **DECLARES_METHOD** -> gui.impl.pub.ViewImpl._finalize (Runtime class dictionary)
- gui.impl.pub.ViewImpl - **DECLARES_METHOD** -> gui.impl.pub.ViewImpl._ViewImpl__createAdvancedTooltipContentWindow (Runtime class dictionary)
- gui.impl.pub.ViewImpl - **DECLARES_METHOD** -> gui.impl.pub.ViewImpl.prepareBackportPopOverArgs (Runtime class dictionary)
- gui.impl.pub.ViewImpl - **DECLARES_METHOD** -> gui.impl.pub.ViewImpl.createPopOver (Runtime class dictionary)
- gui.impl.pub.ViewImpl - **DECLARES_METHOD** -> gui.impl.pub.ViewImpl._ViewImpl__createSpecialTooltipContentWindow (Runtime class dictionary)
- gui.impl.pub.ViewImpl - **DECLARES_METHOD** -> gui.impl.pub.ViewImpl.createContextMenu (Runtime class dictionary)
- gui.impl.pub.ViewImpl - **DECLARES_METHOD** -> gui.impl.pub.ViewImpl.createPopOverContent (Runtime class dictionary)
- gui.impl.pub.ViewImpl - **DECLARES_METHOD** -> gui.impl.pub.ViewImpl.prepareBackportTooltipArgs (Runtime class dictionary)
- gui.impl.pub.ViewImpl - **DECLARES_METHOD** -> gui.impl.pub.ViewImpl._onLoading (Runtime class dictionary)
- gui.impl.pub.ViewImpl - **DECLARES_METHOD** -> gui.impl.pub.ViewImpl.createContextMenuContent (Runtime class dictionary)
- gui.impl.pub.ViewImpl - **DECLARES_METHOD** -> gui.impl.pub.ViewImpl.createToolTip (Runtime class dictionary)
- gui.impl.pub.ViewImpl - **DECLARES_METHOD** -> gui.impl.pub.ViewImpl._getPopOverLayer (Runtime class dictionary)
- gui.impl.pub.ViewImpl - **DECLARES_METHOD** -> gui.impl.pub.ViewImpl.createToolTipContent (Runtime class dictionary)
- gui.impl.pub.ViewImpl - **DECLARES_METHOD** -> gui.impl.pub.ViewImpl._ViewImpl__createBackportPopOverContent (Runtime class dictionary)
- gui.impl.pub.AdvancedToolTipWindow - **INHERITS** -> gui.impl.pub.tooltip_window.ToolTipWindow (Runtime class __bases__)
- gui.impl.pub - **IMPORTS** -> gui.impl.pub.pure_dialog_window (Runtime module namespace reference)
- gui.impl.pub - **IMPORTS** -> gui.impl.pub.pop_over_window (Runtime module namespace reference)
- gui.impl.pub - **IMPORTS** -> gui.impl.pub.view_component (Runtime module namespace reference)
- gui.impl.pub - **IMPORTS** -> gui.impl.pub.lobby_window (Runtime module namespace reference)
- gui.impl.pub.WindowImpl - **INHERITS** -> frameworks.wulf.windows_system.window.Window (Runtime class __bases__)
- gui.impl.pub.WindowImpl - **DECLARES_METHOD** -> gui.impl.pub.WindowImpl._onClosed (Runtime class dictionary)
- gui.impl.pub.WindowImpl - **DECLARES_METHOD** -> gui.impl.pub.WindowImpl._onMinimize (Runtime class dictionary)
- gui.impl.pub.WindowImpl - **DECLARES_METHOD** -> gui.impl.pub.WindowImpl.center (Runtime class dictionary)
- gui.impl.pub.WindowImpl - **DECLARES_PROPERTY** -> gui.impl.pub.WindowImpl.area (Runtime property descriptor)
- gui.impl.pub.WindowImpl - **DECLARES_METHOD** -> gui.impl.pub.WindowImpl.move (Runtime class dictionary)
- gui.impl.pub.WindowImpl - **DECLARES_METHOD** -> gui.impl.pub.WindowImpl.cascade (Runtime class dictionary)
- gui.impl.pub.WindowImpl - **DECLARES_METHOD** -> gui.impl.pub.WindowImpl._onDecoratorReleased (Runtime class dictionary)
- gui.impl.pub.WindowImpl - **DECLARES_PROPERTY** -> gui.impl.pub.WindowImpl.windowModel (Runtime property descriptor)
- gui.impl.pub.WindowImpl - **DECLARES_METHOD** -> gui.impl.pub.WindowImpl._onDecoratorReady (Runtime class dictionary)
- gui.impl.pub - **IMPORTS** -> gui.impl.pub.main_window (Runtime module namespace reference)
- gui.impl.pub.ContextMenuWindow - **INHERITS** -> gui.impl.pub.window_impl.WindowImpl (Runtime class __bases__)
- gui.impl.pub.SimpleToolTipWindow - **INHERITS** -> gui.impl.pub.tooltip_window.ToolTipWindow (Runtime class __bases__)
- gui.impl.pub.SimpleToolTipWindow - **DECLARES_METHOD** -> gui.impl.pub.SimpleToolTipWindow.makeString (Runtime class dictionary)
- gui.impl.pub - **IMPORTS** -> gui.impl.pub.fullscreen_manager (Runtime module namespace reference)
- gui.impl.pub - **IMPORTS** -> gui.impl.pub.gui_impl_constants (Runtime module namespace reference)
- gui.impl.pub - **IMPORTS** -> gui.impl.pub.tooltip_window (Runtime module namespace reference)
- gui.impl.pub - **IMPORTS** -> gui.impl.pub.view_impl_helpers (Runtime module namespace reference)
- gui.impl.pub - **IMPORTS** -> gui.impl.pub.notification_commands (Runtime module namespace reference)
- gui.impl.pub - **IMPORTS** -> gui.impl.pub.window_impl (Runtime module namespace reference)
- gui.impl.pub - **IMPORTS** -> gui.impl.pub.context_menu_window (Runtime module namespace reference)
- gui.impl.pub - **IMPORTS** -> gui.impl.pub.view_impl (Runtime module namespace reference)
- gui.impl.pub - **IMPORTS** -> gui.impl.pub.simple_dialog_window (Runtime module namespace reference)
- gui.impl.pub.ContextMenuContent - **INHERITS** -> frameworks.wulf.view.view.View (Runtime class __bases__)
- gui.impl.pub.ContextMenuContent - **DECLARES_PROPERTY** -> gui.impl.pub.ContextMenuContent.isGameface (Runtime property descriptor)
- gui.impl.pub.ContextMenuContent - **DECLARES_METHOD** -> gui.impl.pub.ContextMenuContent._finalize (Runtime class dictionary)
- gui.impl.pub.ContextMenuContent - **DECLARES_METHOD** -> gui.impl.pub.ContextMenuContent._ContextMenuContent__onItemClicked (Runtime class dictionary)
- gui.impl.pub.ContextMenuContent - **DECLARES_METHOD** -> gui.impl.pub.ContextMenuContent._onLoading (Runtime class dictionary)
- gui.impl.pub.ContextMenuContent - **DECLARES_METHOD** -> gui.impl.pub.ContextMenuContent._addItem (Runtime class dictionary)
- gui.impl.pub.ContextMenuContent - **DECLARES_PROPERTY** -> gui.impl.pub.ContextMenuContent.viewModel (Runtime property descriptor)
- gui.impl.pub.ContextMenuContent - **DECLARES_METHOD** -> gui.impl.pub.ContextMenuContent._addSeparator (Runtime class dictionary)
- gui.impl.pub.ContextMenuContent - **DECLARES_METHOD** -> gui.impl.pub.ContextMenuContent._onAction (Runtime class dictionary)
- gui.impl.pub.ContextMenuContent - **DECLARES_METHOD** -> gui.impl.pub.ContextMenuContent._initItems (Runtime class dictionary)
- gui.impl.pub.ContextMenuContent - **DECLARES_METHOD** -> gui.impl.pub.ContextMenuContent._addSubItem (Runtime class dictionary)
- gui.impl.pub.ContextMenuContent - **DECLARES_METHOD** -> gui.impl.pub.ContextMenuContent._updateItem (Runtime class dictionary)
- gui.impl.pub - **IMPORTS** -> gui.impl.pub.dialog_window (Runtime module namespace reference)
- gui.impl.pub.ToolTipWindow - **INHERITS** -> gui.impl.pub.window_impl.WindowImpl (Runtime class __bases__)
- gui.impl.pub.ToolTipWindow - **DECLARES_METHOD** -> gui.impl.pub.ToolTipWindow.move (Runtime class dictionary)
- gui.impl.pub.ToolTipWindow - **DECLARES_METHOD** -> gui.impl.pub.ToolTipWindow._onReady (Runtime class dictionary)
- gui.impl.pub.ContextMenuID - **INHERITS** -> shared_utils.CONST_CONTAINER (Runtime class __bases__)
- gui.impl.pub - **IMPORTS** -> gui.impl.pub.main_view (Runtime module namespace reference)
- gui.impl.pub.PopOverViewImpl - **INHERITS** -> gui.impl.pub.view_impl.ViewImpl (Runtime class __bases__)
- gui.impl.pub.PopOverViewImpl - **DECLARES_PROPERTY** -> gui.impl.pub.PopOverViewImpl.isCloseBtnVisible (Runtime property descriptor)
- gui.impl.pub - **IMPORTS** -> gui.impl.pub.service_window (Runtime module namespace reference)
- gui.impl.pub - **IMPORTS** -> gui.impl.pub.window_view (Runtime module namespace reference)
- gui.impl.pub - **IMPORTS** -> gui.impl.pub.standard_window (Runtime module namespace reference)
- gui.impl.pub.PopOverWindow - **INHERITS** -> gui.impl.pub.window_impl.WindowImpl (Runtime class __bases__)
- gui.impl.pub.PopOverWindow - **DECLARES_PROPERTY** -> gui.impl.pub.PopOverWindow.popOverModel (Runtime property descriptor)
- gui.impl.pub.MainWindow - **INHERITS** -> gui.impl.pub.window_impl.WindowImpl (Runtime class __bases__)
- gui.impl.pub.MainWindow - **DECLARES_METHOD** -> gui.impl.pub.MainWindow._finalize (Runtime class dictionary)
- gui.impl.pub.MainWindow - **DECLARES_METHOD** -> gui.impl.pub.MainWindow._initialize (Runtime class dictionary)
- gui.impl.pub - **IMPORTS** -> gui.impl.pub.window_loader_controller (Runtime module namespace reference)