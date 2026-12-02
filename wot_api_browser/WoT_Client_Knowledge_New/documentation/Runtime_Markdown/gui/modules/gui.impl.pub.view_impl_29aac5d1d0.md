# gui.impl.pub.view_impl

- **Source:** REPL
- **Source Status:** CONFIRMED
- **Topic:** User Interface
- **Identifier:** REPL://module/gui.impl.pub.view_impl
- **Objects:** 221
- **Updated:** 2026-12-02 11:14:18

## Objects

### gui.impl.pub.view_impl

- Type: module
- Evidence Levels: CONFIRMED

**Representation:**

scripts/client/gui/impl/pub/view_impl.pyc

**Attributes and Metadata (JSON):**

{
  "attribute_count": 36, 
  "attribute_names": [
    "AdvancedToolTipWindow", 
    "ContextMenuContent", 
    "ContextMenuWindow", 
    "EventsHandler", 
    "IGuiLoader", 
    "PopOverViewImpl", 
    "PopOverWindow", 
    "R", 
    "SimpleToolTipWindow", 
    "SoftException", 
    "TViewModel", 
    "ToolTipWindow", 
    "View", 
    "ViewEvent", 
    "ViewImpl", 
    "ViewModel", 
    "Window", 
    "WindowLayer", 
    "WindowStatus", 
    "_BACKPORT_POPOVER_DIRECTION_OVERRIDE", 
    "_logger", 
    "absolute_import", 
    "createBackportContextMenuWindow", 
    "createParamTooltipWindow", 
    "createWulfTooltipWindow", 
    "dependency", 
    "json", 
    "logging", 
    "patched_typing", 
    "typing"
  ]
}

**Additional Topics:** Equipment and Consumables

### gui.impl.pub.view_impl.AdvancedToolTipWindow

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

### gui.impl.pub.view_impl.ContextMenuContent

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

### gui.impl.pub.view_impl.ContextMenuContent._ContextMenuContent__onItemClicked

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.pub.view_impl.ContextMenuContent"
}

**Additional Topics:** Equipment and Consumables, Localization and Text

### gui.impl.pub.view_impl.ContextMenuContent._addItem

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.pub.view_impl.ContextMenuContent"
}

**Additional Topics:** Equipment and Consumables, Localization and Text

### gui.impl.pub.view_impl.ContextMenuContent._addSeparator

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.pub.view_impl.ContextMenuContent"
}

**Additional Topics:** Equipment and Consumables, Localization and Text

### gui.impl.pub.view_impl.ContextMenuContent._addSubItem

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.pub.view_impl.ContextMenuContent"
}

**Additional Topics:** Equipment and Consumables, Localization and Text

### gui.impl.pub.view_impl.ContextMenuContent._finalize

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.pub.view_impl.ContextMenuContent"
}

**Additional Topics:** Equipment and Consumables, Localization and Text

### gui.impl.pub.view_impl.ContextMenuContent._initItems

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.pub.view_impl.ContextMenuContent"
}

**Additional Topics:** Equipment and Consumables, Localization and Text

### gui.impl.pub.view_impl.ContextMenuContent._onAction

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, actionID)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.pub.view_impl.ContextMenuContent"
}

**Additional Topics:** Equipment and Consumables, Localization and Text

### gui.impl.pub.view_impl.ContextMenuContent._onLoading

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, *args, **kwargs)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.pub.view_impl.ContextMenuContent"
}

**Additional Topics:** Equipment and Consumables, Localization and Text

### gui.impl.pub.view_impl.ContextMenuContent._updateItem

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.pub.view_impl.ContextMenuContent"
}

**Additional Topics:** Equipment and Consumables, Localization and Text

### gui.impl.pub.view_impl.ContextMenuContent.isGameface

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.impl.pub.view_impl.ContextMenuContent"
}

**Additional Topics:** Equipment and Consumables, Localization and Text

### gui.impl.pub.view_impl.ContextMenuContent.viewModel

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.impl.pub.view_impl.ContextMenuContent"
}

**Additional Topics:** Battle Modes and Scenarios, Equipment and Consumables, Localization and Text

### gui.impl.pub.view_impl.ContextMenuWindow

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

### gui.impl.pub.view_impl.EventsHandler

- Type: class
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "attribute_count": 9, 
  "attribute_names": [
    "_getCallbacks", 
    "_getEvents", 
    "_getListeners", 
    "_getRestrictions", 
    "_subscribe", 
    "_unsubscribe"
  ], 
  "bases": [
    "__builtin__.object"
  ]
}

**Additional Topics:** Events and Handlers, Equipment and Consumables

### gui.impl.pub.view_impl.EventsHandler._getCallbacks

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.pub.view_impl.EventsHandler"
}

**Additional Topics:** Events and Handlers

### gui.impl.pub.view_impl.EventsHandler._getEvents

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.pub.view_impl.EventsHandler"
}

**Additional Topics:** Events and Handlers, Equipment and Consumables

### gui.impl.pub.view_impl.EventsHandler._getListeners

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.pub.view_impl.EventsHandler"
}

**Additional Topics:** Events and Handlers

### gui.impl.pub.view_impl.EventsHandler._getRestrictions

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.pub.view_impl.EventsHandler"
}

**Additional Topics:** Events and Handlers, Equipment and Consumables

### gui.impl.pub.view_impl.EventsHandler._subscribe

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.pub.view_impl.EventsHandler"
}

**Additional Topics:** Events and Handlers

### gui.impl.pub.view_impl.EventsHandler._unsubscribe

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.pub.view_impl.EventsHandler"
}

**Additional Topics:** Events and Handlers

### gui.impl.pub.view_impl.IGuiLoader

- Type: class
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "attribute_count": 14, 
  "attribute_names": [
    "entitiesFactory", 
    "fini", 
    "formatters", 
    "init", 
    "layoutManager", 
    "resourceManager", 
    "scale", 
    "systemLocale", 
    "tutorial", 
    "uiLogger", 
    "windowsManager"
  ], 
  "bases": [
    "__builtin__.object"
  ]
}

**Additional Topics:** Crew and Skills, Equipment and Consumables

### gui.impl.pub.view_impl.IGuiLoader.entitiesFactory

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.impl.pub.view_impl.IGuiLoader"
}

**Additional Topics:** Crew and Skills, Equipment and Consumables

### gui.impl.pub.view_impl.IGuiLoader.fini

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.pub.view_impl.IGuiLoader"
}

**Additional Topics:** Crew and Skills, Equipment and Consumables

### gui.impl.pub.view_impl.IGuiLoader.formatters

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.impl.pub.view_impl.IGuiLoader"
}

**Additional Topics:** Crew and Skills, Equipment and Consumables

### gui.impl.pub.view_impl.IGuiLoader.init

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.pub.view_impl.IGuiLoader"
}

**Additional Topics:** Crew and Skills, Equipment and Consumables

### gui.impl.pub.view_impl.IGuiLoader.layoutManager

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.impl.pub.view_impl.IGuiLoader"
}

**Additional Topics:** Crew and Skills, Equipment and Consumables

### gui.impl.pub.view_impl.IGuiLoader.resourceManager

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.impl.pub.view_impl.IGuiLoader"
}

**Additional Topics:** Crew and Skills, Equipment and Consumables, Resources and Configuration

### gui.impl.pub.view_impl.IGuiLoader.scale

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.impl.pub.view_impl.IGuiLoader"
}

**Additional Topics:** Crew and Skills, Equipment and Consumables

### gui.impl.pub.view_impl.IGuiLoader.systemLocale

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.impl.pub.view_impl.IGuiLoader"
}

**Additional Topics:** Crew and Skills, Equipment and Consumables, Localization and Text, Platform and System Integration

### gui.impl.pub.view_impl.IGuiLoader.tutorial

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.impl.pub.view_impl.IGuiLoader"
}

**Additional Topics:** Crew and Skills, Equipment and Consumables

### gui.impl.pub.view_impl.IGuiLoader.uiLogger

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.impl.pub.view_impl.IGuiLoader"
}

**Additional Topics:** Crew and Skills, Equipment and Consumables, Logging and Diagnostics

### gui.impl.pub.view_impl.IGuiLoader.windowsManager

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.impl.pub.view_impl.IGuiLoader"
}

### gui.impl.pub.view_impl.PopOverViewImpl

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

### gui.impl.pub.view_impl.PopOverViewImpl.isCloseBtnVisible

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.impl.pub.view_impl.PopOverViewImpl"
}

**Additional Topics:** Equipment and Consumables

### gui.impl.pub.view_impl.PopOverWindow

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

### gui.impl.pub.view_impl.PopOverWindow.popOverModel

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.impl.pub.view_impl.PopOverWindow"
}

### gui.impl.pub.view_impl.R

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

### gui.impl.pub.view_impl.SimpleToolTipWindow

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

### gui.impl.pub.view_impl.SimpleToolTipWindow.makeString

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (cls, value)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.pub.view_impl.SimpleToolTipWindow"
}

### gui.impl.pub.view_impl.SoftException

- Type: class
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "attribute_count": 3, 
  "attribute_names": [], 
  "bases": [
    "exceptions.Exception"
  ]
}

**Additional Topics:** Equipment and Consumables, Logging and Diagnostics

### gui.impl.pub.view_impl.TViewModel

- Type: function
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "callable": true
}

**Additional Topics:** Battle Modes and Scenarios, Equipment and Consumables

### gui.impl.pub.view_impl.ToolTipWindow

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

### gui.impl.pub.view_impl.ToolTipWindow._onReady

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.pub.view_impl.ToolTipWindow"
}

### gui.impl.pub.view_impl.ToolTipWindow.move

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.pub.view_impl.ToolTipWindow"
}

### gui.impl.pub.view_impl.View

- Type: class
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "attribute_count": 68, 
  "attribute_names": [
    "_COMMON_SOUND_SPACE", 
    "_View__args", 
    "_View__eventManager", 
    "_View__isFocused", 
    "_View__isShown", 
    "_View__kwargs", 
    "_View__showingStatus", 
    "_View__soundExtension", 
    "_View__viewModel", 
    "_View__viewStatus", 
    "_abc_cache", 
    "_abc_negative_cache", 
    "_abc_negative_cache_version", 
    "_abc_registry", 
    "_cFini", 
    "_cFocusChanged", 
    "_cInit", 
    "_cOnViewEventReceived", 
    "_cReady", 
    "_cShowingStatusChanged", 
    "_cViewStatusChanged", 
    "_finalize", 
    "_initialize", 
    "_onFocus", 
    "_onHidden", 
    "_onLoaded", 
    "_onLoading", 
    "_onReady", 
    "_onShown", 
    "_swapShowingStates", 
    "_swapStates", 
    "addChild", 
    "canBeClosed", 
    "checkViewFlags", 
    "createContextMenu", 
    "createPopOver", 
    "createToolTip", 
    "destroy", 
    "destroyWindow", 
    "getChild", 
    "getChildView", 
    "getParentView", 
    "getParentWindow", 
    "getViewModel", 
    "getWindow", 
    "hide", 
    "isFocused", 
    "layer", 
    "layoutID", 
    "load", 
    "onFocusChanged", 
    "onShowingStatusChanged", 
    "onStatusChanged", 
    "removeChild", 
    "setChildView", 
    "sharedLayoutID", 
    "show", 
    "showingStatus", 
    "soundManager", 
    "uniqueID", 
    "viewFlags", 
    "viewStatus"
  ], 
  "bases": [
    "frameworks.wulf.py_object_binder.PyObjectEntity", 
    "py2to3.patched_typing.Generic"
  ]
}

**Additional Topics:** Equipment and Consumables

### gui.impl.pub.view_impl.View._cFini

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.pub.view_impl.View"
}

**Additional Topics:** Equipment and Consumables

### gui.impl.pub.view_impl.View._cFocusChanged

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, focused)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.pub.view_impl.View"
}

**Additional Topics:** Equipment and Consumables

### gui.impl.pub.view_impl.View._cInit

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.pub.view_impl.View"
}

**Additional Topics:** Equipment and Consumables

### gui.impl.pub.view_impl.View._cOnViewEventReceived

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, cppObject)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.pub.view_impl.View"
}

**Additional Topics:** Equipment and Consumables, Events and Handlers

### gui.impl.pub.view_impl.View._cReady

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.pub.view_impl.View"
}

**Additional Topics:** Equipment and Consumables

### gui.impl.pub.view_impl.View._cShowingStatusChanged

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, oldStatus, newStatus)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.pub.view_impl.View"
}

**Additional Topics:** Equipment and Consumables

### gui.impl.pub.view_impl.View._cViewStatusChanged

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, oldStatus, newStatus)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.pub.view_impl.View"
}

**Additional Topics:** Equipment and Consumables

### gui.impl.pub.view_impl.View._finalize

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.pub.view_impl.View"
}

**Additional Topics:** Equipment and Consumables

### gui.impl.pub.view_impl.View._initialize

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, *args, **kwargs)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.pub.view_impl.View"
}

**Additional Topics:** Equipment and Consumables

### gui.impl.pub.view_impl.View._onFocus

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, focused)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.pub.view_impl.View"
}

**Additional Topics:** Equipment and Consumables

### gui.impl.pub.view_impl.View._onHidden

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.pub.view_impl.View"
}

**Additional Topics:** Equipment and Consumables

### gui.impl.pub.view_impl.View._onLoaded

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, *args, **kwargs)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.pub.view_impl.View"
}

**Additional Topics:** Equipment and Consumables

### gui.impl.pub.view_impl.View._onLoading

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, *args, **kwargs)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.pub.view_impl.View"
}

**Additional Topics:** Equipment and Consumables

### gui.impl.pub.view_impl.View._onReady

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.pub.view_impl.View"
}

**Additional Topics:** Equipment and Consumables

### gui.impl.pub.view_impl.View._onShown

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.pub.view_impl.View"
}

**Additional Topics:** Equipment and Consumables

### gui.impl.pub.view_impl.View._swapShowingStates

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, oldStatus, newStatus)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.pub.view_impl.View"
}

**Additional Topics:** Equipment and Consumables

### gui.impl.pub.view_impl.View._swapStates

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, oldStatus, newStatus)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.pub.view_impl.View"
}

**Additional Topics:** Equipment and Consumables

### gui.impl.pub.view_impl.View.addChild

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.pub.view_impl.View"
}

**Additional Topics:** Equipment and Consumables

### gui.impl.pub.view_impl.View.canBeClosed

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.pub.view_impl.View"
}

**Additional Topics:** Equipment and Consumables

### gui.impl.pub.view_impl.View.checkViewFlags

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, flags)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.pub.view_impl.View"
}

**Additional Topics:** Equipment and Consumables

### gui.impl.pub.view_impl.View.createContextMenu

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, event)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.pub.view_impl.View"
}

**Additional Topics:** Equipment and Consumables, Localization and Text

### gui.impl.pub.view_impl.View.createPopOver

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, event)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.pub.view_impl.View"
}

**Additional Topics:** Equipment and Consumables

### gui.impl.pub.view_impl.View.createToolTip

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, event)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.pub.view_impl.View"
}

**Additional Topics:** Equipment and Consumables

### gui.impl.pub.view_impl.View.destroy

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.pub.view_impl.View"
}

**Additional Topics:** Damage and Destruction, Equipment and Consumables

### gui.impl.pub.view_impl.View.destroyWindow

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.pub.view_impl.View"
}

### gui.impl.pub.view_impl.View.getChild

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, childId)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.pub.view_impl.View"
}

**Additional Topics:** Equipment and Consumables

### gui.impl.pub.view_impl.View.getChildView

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, resourceID)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.pub.view_impl.View"
}

**Additional Topics:** Equipment and Consumables

### gui.impl.pub.view_impl.View.getParentView

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.pub.view_impl.View"
}

**Additional Topics:** Equipment and Consumables

### gui.impl.pub.view_impl.View.getParentWindow

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.pub.view_impl.View"
}

### gui.impl.pub.view_impl.View.getViewModel

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.pub.view_impl.View"
}

**Additional Topics:** Battle Modes and Scenarios, Equipment and Consumables

### gui.impl.pub.view_impl.View.getWindow

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.pub.view_impl.View"
}

### gui.impl.pub.view_impl.View.hide

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.pub.view_impl.View"
}

**Additional Topics:** Equipment and Consumables

### gui.impl.pub.view_impl.View.isFocused

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.impl.pub.view_impl.View"
}

**Additional Topics:** Equipment and Consumables

### gui.impl.pub.view_impl.View.layer

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.impl.pub.view_impl.View"
}

**Additional Topics:** Equipment and Consumables

### gui.impl.pub.view_impl.View.layoutID

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.impl.pub.view_impl.View"
}

**Additional Topics:** Equipment and Consumables

### gui.impl.pub.view_impl.View.load

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.pub.view_impl.View"
}

**Additional Topics:** Equipment and Consumables

### gui.impl.pub.view_impl.View.removeChild

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.pub.view_impl.View"
}

**Additional Topics:** Equipment and Consumables

### gui.impl.pub.view_impl.View.setChildView

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.pub.view_impl.View"
}

**Additional Topics:** Equipment and Consumables

### gui.impl.pub.view_impl.View.sharedLayoutID

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.impl.pub.view_impl.View"
}

**Additional Topics:** Equipment and Consumables

### gui.impl.pub.view_impl.View.show

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.pub.view_impl.View"
}

**Additional Topics:** Equipment and Consumables

### gui.impl.pub.view_impl.View.showingStatus

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.impl.pub.view_impl.View"
}

**Additional Topics:** Equipment and Consumables

### gui.impl.pub.view_impl.View.soundManager

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.impl.pub.view_impl.View"
}

**Additional Topics:** Sound and Audio, Equipment and Consumables

### gui.impl.pub.view_impl.View.uniqueID

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.impl.pub.view_impl.View"
}

**Additional Topics:** Equipment and Consumables

### gui.impl.pub.view_impl.View.viewFlags

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.impl.pub.view_impl.View"
}

**Additional Topics:** Equipment and Consumables

### gui.impl.pub.view_impl.View.viewStatus

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.impl.pub.view_impl.View"
}

**Additional Topics:** Equipment and Consumables

### gui.impl.pub.view_impl.ViewEvent

- Type: class
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "attribute_count": 16, 
  "attribute_names": [
    "_ViewEvent__core", 
    "bbox", 
    "contentID", 
    "decoratorID", 
    "direction", 
    "eventType", 
    "getArgument", 
    "hasArgument", 
    "isOn", 
    "mouse", 
    "targetViewID"
  ], 
  "bases": [
    "__builtin__.object"
  ]
}

**Additional Topics:** Equipment and Consumables, Events and Handlers

### gui.impl.pub.view_impl.ViewEvent.bbox

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.impl.pub.view_impl.ViewEvent"
}

**Additional Topics:** Equipment and Consumables, Events and Handlers

### gui.impl.pub.view_impl.ViewEvent.contentID

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.impl.pub.view_impl.ViewEvent"
}

**Additional Topics:** Equipment and Consumables, Events and Handlers

### gui.impl.pub.view_impl.ViewEvent.decoratorID

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.impl.pub.view_impl.ViewEvent"
}

**Additional Topics:** Equipment and Consumables, Events and Handlers, Python API and Object Model

### gui.impl.pub.view_impl.ViewEvent.direction

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.impl.pub.view_impl.ViewEvent"
}

**Additional Topics:** Equipment and Consumables, Events and Handlers

### gui.impl.pub.view_impl.ViewEvent.eventType

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.impl.pub.view_impl.ViewEvent"
}

**Additional Topics:** Equipment and Consumables, Events and Handlers

### gui.impl.pub.view_impl.ViewEvent.getArgument

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.pub.view_impl.ViewEvent"
}

**Additional Topics:** Equipment and Consumables, Events and Handlers

### gui.impl.pub.view_impl.ViewEvent.hasArgument

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, name)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.pub.view_impl.ViewEvent"
}

**Additional Topics:** Equipment and Consumables, Events and Handlers

### gui.impl.pub.view_impl.ViewEvent.isOn

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.impl.pub.view_impl.ViewEvent"
}

**Additional Topics:** Equipment and Consumables, Events and Handlers

### gui.impl.pub.view_impl.ViewEvent.mouse

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.impl.pub.view_impl.ViewEvent"
}

**Additional Topics:** Equipment and Consumables, Events and Handlers, Controls and Input

### gui.impl.pub.view_impl.ViewEvent.targetViewID

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.impl.pub.view_impl.ViewEvent"
}

**Additional Topics:** Equipment and Consumables, Events and Handlers

### gui.impl.pub.view_impl.ViewImpl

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

### gui.impl.pub.view_impl.ViewImpl._ViewImpl__createAdvancedTooltipContentWindow

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, event, parentWindow)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.pub.view_impl.ViewImpl"
}

### gui.impl.pub.view_impl.ViewImpl._ViewImpl__createBackportPopOverContent

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, event)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.pub.view_impl.ViewImpl"
}

**Additional Topics:** Equipment and Consumables

### gui.impl.pub.view_impl.ViewImpl._ViewImpl__createSpecialTooltipContentWindow

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, event, parentWindow)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.pub.view_impl.ViewImpl"
}

### gui.impl.pub.view_impl.ViewImpl._finalize

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.pub.view_impl.ViewImpl"
}

**Additional Topics:** Equipment and Consumables

### gui.impl.pub.view_impl.ViewImpl._getPopOverLayer

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.pub.view_impl.ViewImpl"
}

**Additional Topics:** Equipment and Consumables

### gui.impl.pub.view_impl.ViewImpl._onLoading

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, *args, **kwargs)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.pub.view_impl.ViewImpl"
}

**Additional Topics:** Equipment and Consumables

### gui.impl.pub.view_impl.ViewImpl.createContextMenu

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, event)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.pub.view_impl.ViewImpl"
}

**Additional Topics:** Equipment and Consumables, Localization and Text

### gui.impl.pub.view_impl.ViewImpl.createContextMenuContent

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, event)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.pub.view_impl.ViewImpl"
}

**Additional Topics:** Equipment and Consumables, Localization and Text

### gui.impl.pub.view_impl.ViewImpl.createPopOver

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, event)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.pub.view_impl.ViewImpl"
}

**Additional Topics:** Equipment and Consumables

### gui.impl.pub.view_impl.ViewImpl.createPopOverContent

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, event)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.pub.view_impl.ViewImpl"
}

**Additional Topics:** Equipment and Consumables

### gui.impl.pub.view_impl.ViewImpl.createToolTip

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, event)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.pub.view_impl.ViewImpl"
}

**Additional Topics:** Equipment and Consumables

### gui.impl.pub.view_impl.ViewImpl.createToolTipContent

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, event, contentID)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.pub.view_impl.ViewImpl"
}

**Additional Topics:** Equipment and Consumables

### gui.impl.pub.view_impl.ViewImpl.prepareBackportPopOverArgs

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, args)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.pub.view_impl.ViewImpl"
}

**Additional Topics:** Equipment and Consumables

### gui.impl.pub.view_impl.ViewImpl.prepareBackportTooltipArgs

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, args)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.pub.view_impl.ViewImpl"
}

**Additional Topics:** Equipment and Consumables

### gui.impl.pub.view_impl.ViewModel

- Type: class
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "attribute_count": 47, 
  "attribute_names": [
    "_addArrayProperty", 
    "_addBoolProperty", 
    "_addCommand", 
    "_addMapProperty", 
    "_addNumberProperty", 
    "_addProperty", 
    "_addPropertyAsPyObjectEntity", 
    "_addRealProperty", 
    "_addResourceProperty", 
    "_addStringProperty", 
    "_addViewModelProperty", 
    "_addViewProperty", 
    "_getArray", 
    "_getBool", 
    "_getMap", 
    "_getNumber", 
    "_getReal", 
    "_getResource", 
    "_getString", 
    "_getValue", 
    "_getView", 
    "_getViewModel", 
    "_initialize", 
    "_setArray", 
    "_setBool", 
    "_setMap", 
    "_setNumber", 
    "_setReal", 
    "_setResource", 
    "_setString", 
    "_setValue", 
    "_setView", 
    "_setViewModel", 
    "commit", 
    "hold", 
    "proxy", 
    "rollback", 
    "transaction"
  ], 
  "bases": [
    "__builtin__.object"
  ]
}

**Additional Topics:** Battle Modes and Scenarios, Equipment and Consumables

### gui.impl.pub.view_impl.ViewModel._addArrayProperty

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.pub.view_impl.ViewModel"
}

**Additional Topics:** Battle Modes and Scenarios, Equipment and Consumables

### gui.impl.pub.view_impl.ViewModel._addBoolProperty

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.pub.view_impl.ViewModel"
}

**Additional Topics:** Battle Modes and Scenarios, Equipment and Consumables

### gui.impl.pub.view_impl.ViewModel._addCommand

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, name)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.pub.view_impl.ViewModel"
}

**Additional Topics:** Battle Modes and Scenarios, Equipment and Consumables

### gui.impl.pub.view_impl.ViewModel._addMapProperty

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, name, value)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.pub.view_impl.ViewModel"
}

**Additional Topics:** Battle Modes and Scenarios, Equipment and Consumables

### gui.impl.pub.view_impl.ViewModel._addNumberProperty

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.pub.view_impl.ViewModel"
}

**Additional Topics:** Battle Modes and Scenarios, Equipment and Consumables

### gui.impl.pub.view_impl.ViewModel._addProperty

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, name, propertyType, defaultValue)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.pub.view_impl.ViewModel"
}

**Additional Topics:** Battle Modes and Scenarios, Equipment and Consumables

### gui.impl.pub.view_impl.ViewModel._addPropertyAsPyObjectEntity

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.pub.view_impl.ViewModel"
}

**Additional Topics:** Battle Modes and Scenarios, BigWorld Engine, Entities and Components, Equipment and Consumables

### gui.impl.pub.view_impl.ViewModel._addRealProperty

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.pub.view_impl.ViewModel"
}

**Additional Topics:** Battle Modes and Scenarios, Equipment and Consumables

### gui.impl.pub.view_impl.ViewModel._addResourceProperty

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, name, defaultValue)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.pub.view_impl.ViewModel"
}

**Additional Topics:** Battle Modes and Scenarios, Equipment and Consumables, Resources and Configuration

### gui.impl.pub.view_impl.ViewModel._addStringProperty

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.pub.view_impl.ViewModel"
}

**Additional Topics:** Battle Modes and Scenarios, Equipment and Consumables

### gui.impl.pub.view_impl.ViewModel._addViewModelProperty

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, name, defaultValue)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.pub.view_impl.ViewModel"
}

**Additional Topics:** Battle Modes and Scenarios, Equipment and Consumables

### gui.impl.pub.view_impl.ViewModel._addViewProperty

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.pub.view_impl.ViewModel"
}

**Additional Topics:** Battle Modes and Scenarios, Equipment and Consumables

### gui.impl.pub.view_impl.ViewModel._getArray

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, index)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.pub.view_impl.ViewModel"
}

**Additional Topics:** Battle Modes and Scenarios, Equipment and Consumables

### gui.impl.pub.view_impl.ViewModel._getBool

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, index)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.pub.view_impl.ViewModel"
}

**Additional Topics:** Battle Modes and Scenarios, Equipment and Consumables

### gui.impl.pub.view_impl.ViewModel._getMap

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, index)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.pub.view_impl.ViewModel"
}

**Additional Topics:** Battle Modes and Scenarios, Equipment and Consumables

### gui.impl.pub.view_impl.ViewModel._getNumber

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, index)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.pub.view_impl.ViewModel"
}

**Additional Topics:** Battle Modes and Scenarios, Equipment and Consumables

### gui.impl.pub.view_impl.ViewModel._getReal

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, index)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.pub.view_impl.ViewModel"
}

**Additional Topics:** Battle Modes and Scenarios, Equipment and Consumables

### gui.impl.pub.view_impl.ViewModel._getResource

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, index)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.pub.view_impl.ViewModel"
}

**Additional Topics:** Battle Modes and Scenarios, Equipment and Consumables, Resources and Configuration

### gui.impl.pub.view_impl.ViewModel._getString

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, index)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.pub.view_impl.ViewModel"
}

**Additional Topics:** Battle Modes and Scenarios, Equipment and Consumables

### gui.impl.pub.view_impl.ViewModel._getValue

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, index, propertyType)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.pub.view_impl.ViewModel"
}

**Additional Topics:** Battle Modes and Scenarios, Equipment and Consumables

### gui.impl.pub.view_impl.ViewModel._getView

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, index)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.pub.view_impl.ViewModel"
}

**Additional Topics:** Battle Modes and Scenarios, Equipment and Consumables

### gui.impl.pub.view_impl.ViewModel._getViewModel

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, index)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.pub.view_impl.ViewModel"
}

**Additional Topics:** Battle Modes and Scenarios, Equipment and Consumables

### gui.impl.pub.view_impl.ViewModel._initialize

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.pub.view_impl.ViewModel"
}

**Additional Topics:** Battle Modes and Scenarios, Equipment and Consumables

### gui.impl.pub.view_impl.ViewModel._setArray

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, index, value)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.pub.view_impl.ViewModel"
}

**Additional Topics:** Battle Modes and Scenarios, Equipment and Consumables

### gui.impl.pub.view_impl.ViewModel._setBool

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, index, value)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.pub.view_impl.ViewModel"
}

**Additional Topics:** Battle Modes and Scenarios, Equipment and Consumables

### gui.impl.pub.view_impl.ViewModel._setMap

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, index, value)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.pub.view_impl.ViewModel"
}

**Additional Topics:** Battle Modes and Scenarios, Equipment and Consumables

### gui.impl.pub.view_impl.ViewModel._setNumber

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, index, value)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.pub.view_impl.ViewModel"
}

**Additional Topics:** Battle Modes and Scenarios, Equipment and Consumables

### gui.impl.pub.view_impl.ViewModel._setReal

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, index, value)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.pub.view_impl.ViewModel"
}

**Additional Topics:** Battle Modes and Scenarios, Equipment and Consumables

### gui.impl.pub.view_impl.ViewModel._setResource

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, index, value)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.pub.view_impl.ViewModel"
}

**Additional Topics:** Battle Modes and Scenarios, Equipment and Consumables, Resources and Configuration

### gui.impl.pub.view_impl.ViewModel._setString

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, index, value)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.pub.view_impl.ViewModel"
}

**Additional Topics:** Battle Modes and Scenarios, Equipment and Consumables

### gui.impl.pub.view_impl.ViewModel._setValue

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, index, propertyType, value)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.pub.view_impl.ViewModel"
}

**Additional Topics:** Battle Modes and Scenarios, Equipment and Consumables

### gui.impl.pub.view_impl.ViewModel._setView

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, index, pyValue)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.pub.view_impl.ViewModel"
}

**Additional Topics:** Battle Modes and Scenarios, Equipment and Consumables

### gui.impl.pub.view_impl.ViewModel._setViewModel

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, index, value)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.pub.view_impl.ViewModel"
}

**Additional Topics:** Battle Modes and Scenarios, Equipment and Consumables

### gui.impl.pub.view_impl.ViewModel.commit

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.pub.view_impl.ViewModel"
}

**Additional Topics:** Battle Modes and Scenarios, Equipment and Consumables

### gui.impl.pub.view_impl.ViewModel.hold

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.pub.view_impl.ViewModel"
}

**Additional Topics:** Battle Modes and Scenarios, Equipment and Consumables

### gui.impl.pub.view_impl.ViewModel.rollback

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.pub.view_impl.ViewModel"
}

**Additional Topics:** Battle Modes and Scenarios, Equipment and Consumables

### gui.impl.pub.view_impl.ViewModel.transaction

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (*args, **kwds)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.pub.view_impl.ViewModel"
}

**Additional Topics:** Battle Modes and Scenarios, Equipment and Consumables, Store and Purchases

### gui.impl.pub.view_impl.Window

- Type: class
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "attribute_count": 75, 
  "attribute_names": [
    "_Window__attachToContent", 
    "_Window__attachToDecorator", 
    "_Window__detachFromContent", 
    "_Window__detachFromDecorator", 
    "_Window__em", 
    "_Window__isFocused", 
    "_Window__isReady", 
    "_Window__isShown", 
    "_Window__onContentStatusChanged", 
    "_Window__onDecoratorStatusChanged", 
    "_Window__showingStatus", 
    "_Window__windowStatus", 
    "_cFini", 
    "_cFocusChanged", 
    "_cInit", 
    "_cPositionChanged", 
    "_cReady", 
    "_cResized", 
    "_cShowingStatusChanged", 
    "_cWindowStatusChanged", 
    "_finalize", 
    "_getDecoratorViewModel", 
    "_initialize", 
    "_onContentReady", 
    "_onContentReleased", 
    "_onDecoratorReady", 
    "_onDecoratorReleased", 
    "_onFocus", 
    "_onHidden", 
    "_onReady", 
    "_onShown", 
    "_swapShowingStates", 
    "canBeClosed", 
    "checkWindowFlags", 
    "content", 
    "decorator", 
    "destroy", 
    "getName", 
    "globalPosition", 
    "hide", 
    "isFocused", 
    "isHidden", 
    "isModal", 
    "isReady", 
    "layer", 
    "load", 
    "modalityFlag", 
    "onFocusChanged", 
    "onPositionChanged", 
    "onReady", 
    "onShowingStatusChanged", 
    "onSizeChanged", 
    "onStatusChanged", 
    "parent", 
    "position", 
    "reload", 
    "resetLayer", 
    "setContent", 
    "setDecorator", 
    "setLayer", 
    "setParent", 
    "show", 
    "showingStatus", 
    "size", 
    "stateFlag", 
    "tryFocus", 
    "typeFlag", 
    "uniqueID", 
    "windowFlags", 
    "windowStatus"
  ], 
  "bases": [
    "frameworks.wulf.py_object_binder.PyObjectEntity"
  ]
}

### gui.impl.pub.view_impl.Window._Window__attachToContent

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.pub.view_impl.Window"
}

### gui.impl.pub.view_impl.Window._Window__attachToDecorator

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.pub.view_impl.Window"
}

### gui.impl.pub.view_impl.Window._Window__detachFromContent

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.pub.view_impl.Window"
}

### gui.impl.pub.view_impl.Window._Window__detachFromDecorator

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.pub.view_impl.Window"
}

### gui.impl.pub.view_impl.Window._Window__onContentStatusChanged

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, newStatus)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.pub.view_impl.Window"
}

### gui.impl.pub.view_impl.Window._Window__onDecoratorStatusChanged

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, newStatus)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.pub.view_impl.Window"
}

### gui.impl.pub.view_impl.Window._cFini

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.pub.view_impl.Window"
}

### gui.impl.pub.view_impl.Window._cFocusChanged

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, focused)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.pub.view_impl.Window"
}

### gui.impl.pub.view_impl.Window._cInit

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.pub.view_impl.Window"
}

### gui.impl.pub.view_impl.Window._cPositionChanged

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, x, y)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.pub.view_impl.Window"
}

### gui.impl.pub.view_impl.Window._cReady

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.pub.view_impl.Window"
}

### gui.impl.pub.view_impl.Window._cResized

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, width, height)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.pub.view_impl.Window"
}

### gui.impl.pub.view_impl.Window._cShowingStatusChanged

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, oldStatus, newStatus)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.pub.view_impl.Window"
}

### gui.impl.pub.view_impl.Window._cWindowStatusChanged

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, _, newStatus)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.pub.view_impl.Window"
}

### gui.impl.pub.view_impl.Window._finalize

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.pub.view_impl.Window"
}

### gui.impl.pub.view_impl.Window._getDecoratorViewModel

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.pub.view_impl.Window"
}

### gui.impl.pub.view_impl.Window._initialize

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.pub.view_impl.Window"
}

### gui.impl.pub.view_impl.Window._onContentReady

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.pub.view_impl.Window"
}

### gui.impl.pub.view_impl.Window._onContentReleased

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.pub.view_impl.Window"
}

### gui.impl.pub.view_impl.Window._onDecoratorReady

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.pub.view_impl.Window"
}

### gui.impl.pub.view_impl.Window._onDecoratorReleased

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.pub.view_impl.Window"
}

### gui.impl.pub.view_impl.Window._onFocus

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, focused)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.pub.view_impl.Window"
}

### gui.impl.pub.view_impl.Window._onHidden

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.pub.view_impl.Window"
}

### gui.impl.pub.view_impl.Window._onReady

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.pub.view_impl.Window"
}

### gui.impl.pub.view_impl.Window._onShown

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.pub.view_impl.Window"
}

### gui.impl.pub.view_impl.Window._swapShowingStates

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, oldStatus, newStatus)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.pub.view_impl.Window"
}

### gui.impl.pub.view_impl.Window.canBeClosed

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.pub.view_impl.Window"
}

### gui.impl.pub.view_impl.Window.checkWindowFlags

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, flags)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.pub.view_impl.Window"
}

### gui.impl.pub.view_impl.Window.content

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.impl.pub.view_impl.Window"
}

### gui.impl.pub.view_impl.Window.decorator

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.impl.pub.view_impl.Window"
}

### gui.impl.pub.view_impl.Window.destroy

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.pub.view_impl.Window"
}

### gui.impl.pub.view_impl.Window.getName

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.pub.view_impl.Window"
}

### gui.impl.pub.view_impl.Window.globalPosition

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.impl.pub.view_impl.Window"
}

### gui.impl.pub.view_impl.Window.hide

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.pub.view_impl.Window"
}

### gui.impl.pub.view_impl.Window.isFocused

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.impl.pub.view_impl.Window"
}

### gui.impl.pub.view_impl.Window.isHidden

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.pub.view_impl.Window"
}

### gui.impl.pub.view_impl.Window.isModal

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.pub.view_impl.Window"
}

### gui.impl.pub.view_impl.Window.isReady

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": true, 
  "owner_class": "gui.impl.pub.view_impl.Window"
}

### gui.impl.pub.view_impl.Window.layer

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.impl.pub.view_impl.Window"
}

### gui.impl.pub.view_impl.Window.load

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.pub.view_impl.Window"
}

### gui.impl.pub.view_impl.Window.modalityFlag

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.impl.pub.view_impl.Window"
}

### gui.impl.pub.view_impl.Window.parent

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.impl.pub.view_impl.Window"
}

### gui.impl.pub.view_impl.Window.position

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.impl.pub.view_impl.Window"
}

### gui.impl.pub.view_impl.Window.reload

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.pub.view_impl.Window"
}

### gui.impl.pub.view_impl.Window.resetLayer

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.pub.view_impl.Window"
}

### gui.impl.pub.view_impl.Window.setContent

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, view)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.pub.view_impl.Window"
}

### gui.impl.pub.view_impl.Window.setDecorator

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, decorator)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.pub.view_impl.Window"
}

### gui.impl.pub.view_impl.Window.setLayer

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, layerID)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.pub.view_impl.Window"
}

### gui.impl.pub.view_impl.Window.setParent

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, parent)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.pub.view_impl.Window"
}

### gui.impl.pub.view_impl.Window.show

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.pub.view_impl.Window"
}

### gui.impl.pub.view_impl.Window.showingStatus

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.impl.pub.view_impl.Window"
}

### gui.impl.pub.view_impl.Window.size

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.impl.pub.view_impl.Window"
}

### gui.impl.pub.view_impl.Window.stateFlag

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.impl.pub.view_impl.Window"
}

### gui.impl.pub.view_impl.Window.tryFocus

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.pub.view_impl.Window"
}

### gui.impl.pub.view_impl.Window.typeFlag

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.impl.pub.view_impl.Window"
}

### gui.impl.pub.view_impl.Window.uniqueID

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.impl.pub.view_impl.Window"
}

### gui.impl.pub.view_impl.Window.windowFlags

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.impl.pub.view_impl.Window"
}

### gui.impl.pub.view_impl.Window.windowStatus

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.impl.pub.view_impl.Window"
}

### gui.impl.pub.view_impl.WindowLayer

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

### gui.impl.pub.view_impl.WindowStatus

- Type: class
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "attribute_count": 8, 
  "attribute_names": [
    "CREATED", 
    "DESTROYED", 
    "DESTROYING", 
    "LOADED", 
    "LOADING", 
    "UNDEFINED"
  ], 
  "bases": [
    "shared_utils.CONST_CONTAINER"
  ]
}

### gui.impl.pub.view_impl._logger

- Type: runtime_instance
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "attribute_count": 8, 
  "attribute_names": [
    {
      "name": "disabled", 
      "type": "__builtin__.int"
    }, 
    {
      "name": "manager", 
      "type": "logging.Manager"
    }, 
    {
      "name": "propagate", 
      "type": "__builtin__.int"
    }, 
    {
      "name": "name", 
      "type": "__builtin__.str"
    }, 
    {
      "name": "filters", 
      "type": "__builtin__.list"
    }, 
    {
      "name": "handlers", 
      "type": "__builtin__.list"
    }, 
    {
      "name": "parent", 
      "type": "BWLogging.BWLogger"
    }, 
    {
      "name": "level", 
      "type": "__builtin__.int"
    }
  ], 
  "class": "BWLogging.BWLogger"
}

**Additional Topics:** Equipment and Consumables, Logging and Diagnostics

### gui.impl.pub.view_impl.createBackportContextMenuWindow

- Type: function
- Evidence Levels: CONFIRMED
- Signature: (event, parentWindow)

**Attributes and Metadata (JSON):**

{
  "callable": true
}

### gui.impl.pub.view_impl.createParamTooltipWindow

- Type: function
- Evidence Levels: CONFIRMED
- Signature: (event, parentWindow)

**Attributes and Metadata (JSON):**

{
  "callable": true
}

### gui.impl.pub.view_impl.createWulfTooltipWindow

- Type: function
- Evidence Levels: CONFIRMED
- Signature: (event, parentWindow)

**Attributes and Metadata (JSON):**

{
  "callable": true
}

## Relationships

- gui.impl.pub.view_impl.EventsHandler - **INHERITS** -> __builtin__.object (Runtime class __bases__)
- gui.impl.pub.view_impl.EventsHandler - **DECLARES_METHOD** -> gui.impl.pub.view_impl.EventsHandler._getRestrictions (Runtime class dictionary)
- gui.impl.pub.view_impl.EventsHandler - **DECLARES_METHOD** -> gui.impl.pub.view_impl.EventsHandler._getListeners (Runtime class dictionary)
- gui.impl.pub.view_impl.EventsHandler - **DECLARES_METHOD** -> gui.impl.pub.view_impl.EventsHandler._getCallbacks (Runtime class dictionary)
- gui.impl.pub.view_impl.EventsHandler - **DECLARES_METHOD** -> gui.impl.pub.view_impl.EventsHandler._unsubscribe (Runtime class dictionary)
- gui.impl.pub.view_impl.EventsHandler - **DECLARES_METHOD** -> gui.impl.pub.view_impl.EventsHandler._subscribe (Runtime class dictionary)
- gui.impl.pub.view_impl.EventsHandler - **DECLARES_METHOD** -> gui.impl.pub.view_impl.EventsHandler._getEvents (Runtime class dictionary)
- gui.impl.pub.view_impl.PopOverViewImpl - **INHERITS** -> gui.impl.pub.view_impl.ViewImpl (Runtime class __bases__)
- gui.impl.pub.view_impl.PopOverViewImpl - **DECLARES_PROPERTY** -> gui.impl.pub.view_impl.PopOverViewImpl.isCloseBtnVisible (Runtime property descriptor)
- gui.impl.pub.view_impl.AdvancedToolTipWindow - **INHERITS** -> gui.impl.pub.tooltip_window.ToolTipWindow (Runtime class __bases__)
- gui.impl.pub.view_impl.ToolTipWindow - **INHERITS** -> gui.impl.pub.window_impl.WindowImpl (Runtime class __bases__)
- gui.impl.pub.view_impl.ToolTipWindow - **DECLARES_METHOD** -> gui.impl.pub.view_impl.ToolTipWindow.move (Runtime class dictionary)
- gui.impl.pub.view_impl.ToolTipWindow - **DECLARES_METHOD** -> gui.impl.pub.view_impl.ToolTipWindow._onReady (Runtime class dictionary)
- gui.impl.pub.view_impl - **EXPOSES_RUNTIME_INSTANCE** -> BWLogging.BWLogger (Instance found in module global namespace)
- gui.impl.pub.view_impl.Window - **INHERITS** -> frameworks.wulf.py_object_binder.PyObjectEntity (Runtime class __bases__)
- gui.impl.pub.view_impl.Window - **DECLARES_METHOD** -> gui.impl.pub.view_impl.Window.load (Runtime class dictionary)
- gui.impl.pub.view_impl.Window - **DECLARES_METHOD** -> gui.impl.pub.view_impl.Window._cFocusChanged (Runtime class dictionary)
- gui.impl.pub.view_impl.Window - **DECLARES_PROPERTY** -> gui.impl.pub.view_impl.Window.layer (Runtime property descriptor)
- gui.impl.pub.view_impl.Window - **DECLARES_METHOD** -> gui.impl.pub.view_impl.Window._cInit (Runtime class dictionary)
- gui.impl.pub.view_impl.Window - **DECLARES_PROPERTY** -> gui.impl.pub.view_impl.Window.uniqueID (Runtime property descriptor)
- gui.impl.pub.view_impl.Window - **DECLARES_METHOD** -> gui.impl.pub.view_impl.Window._Window__attachToDecorator (Runtime class dictionary)
- gui.impl.pub.view_impl.Window - **DECLARES_METHOD** -> gui.impl.pub.view_impl.Window.show (Runtime class dictionary)
- gui.impl.pub.view_impl.Window - **DECLARES_METHOD** -> gui.impl.pub.view_impl.Window._Window__onDecoratorStatusChanged (Runtime class dictionary)
- gui.impl.pub.view_impl.Window - **DECLARES_METHOD** -> gui.impl.pub.view_impl.Window.tryFocus (Runtime class dictionary)
- gui.impl.pub.view_impl.Window - **DECLARES_PROPERTY** -> gui.impl.pub.view_impl.Window.typeFlag (Runtime property descriptor)
- gui.impl.pub.view_impl.Window - **DECLARES_METHOD** -> gui.impl.pub.view_impl.Window._cFini (Runtime class dictionary)
- gui.impl.pub.view_impl.Window - **DECLARES_METHOD** -> gui.impl.pub.view_impl.Window._onReady (Runtime class dictionary)
- gui.impl.pub.view_impl.Window - **DECLARES_METHOD** -> gui.impl.pub.view_impl.Window._swapShowingStates (Runtime class dictionary)
- gui.impl.pub.view_impl.Window - **DECLARES_METHOD** -> gui.impl.pub.view_impl.Window._getDecoratorViewModel (Runtime class dictionary)
- gui.impl.pub.view_impl.Window - **DECLARES_PROPERTY** -> gui.impl.pub.view_impl.Window.showingStatus (Runtime property descriptor)
- gui.impl.pub.view_impl.Window - **DECLARES_METHOD** -> gui.impl.pub.view_impl.Window._cPositionChanged (Runtime class dictionary)
- gui.impl.pub.view_impl.Window - **DECLARES_METHOD** -> gui.impl.pub.view_impl.Window.setParent (Runtime class dictionary)
- gui.impl.pub.view_impl.Window - **DECLARES_METHOD** -> gui.impl.pub.view_impl.Window.resetLayer (Runtime class dictionary)
- gui.impl.pub.view_impl.Window - **DECLARES_METHOD** -> gui.impl.pub.view_impl.Window._onContentReady (Runtime class dictionary)
- gui.impl.pub.view_impl.Window - **DECLARES_METHOD** -> gui.impl.pub.view_impl.Window._cReady (Runtime class dictionary)
- gui.impl.pub.view_impl.Window - **DECLARES_METHOD** -> gui.impl.pub.view_impl.Window._onHidden (Runtime class dictionary)
- gui.impl.pub.view_impl.Window - **DECLARES_PROPERTY** -> gui.impl.pub.view_impl.Window.windowFlags (Runtime property descriptor)
- gui.impl.pub.view_impl.Window - **DECLARES_METHOD** -> gui.impl.pub.view_impl.Window._Window__detachFromDecorator (Runtime class dictionary)
- gui.impl.pub.view_impl.Window - **DECLARES_PROPERTY** -> gui.impl.pub.view_impl.Window.content (Runtime property descriptor)
- gui.impl.pub.view_impl.Window - **DECLARES_METHOD** -> gui.impl.pub.view_impl.Window._Window__detachFromContent (Runtime class dictionary)
- gui.impl.pub.view_impl.Window - **DECLARES_PROPERTY** -> gui.impl.pub.view_impl.Window.isReady (Runtime property descriptor)
- gui.impl.pub.view_impl.Window - **DECLARES_METHOD** -> gui.impl.pub.view_impl.Window._onShown (Runtime class dictionary)
- gui.impl.pub.view_impl.Window - **DECLARES_METHOD** -> gui.impl.pub.view_impl.Window.destroy (Runtime class dictionary)
- gui.impl.pub.view_impl.Window - **DECLARES_PROPERTY** -> gui.impl.pub.view_impl.Window.size (Runtime property descriptor)
- gui.impl.pub.view_impl.Window - **DECLARES_METHOD** -> gui.impl.pub.view_impl.Window.isHidden (Runtime class dictionary)
- gui.impl.pub.view_impl.Window - **DECLARES_METHOD** -> gui.impl.pub.view_impl.Window._onContentReleased (Runtime class dictionary)
- gui.impl.pub.view_impl.Window - **DECLARES_METHOD** -> gui.impl.pub.view_impl.Window._Window__onContentStatusChanged (Runtime class dictionary)
- gui.impl.pub.view_impl.Window - **DECLARES_METHOD** -> gui.impl.pub.view_impl.Window._cResized (Runtime class dictionary)
- gui.impl.pub.view_impl.Window - **DECLARES_METHOD** -> gui.impl.pub.view_impl.Window._finalize (Runtime class dictionary)
- gui.impl.pub.view_impl.Window - **DECLARES_METHOD** -> gui.impl.pub.view_impl.Window._onDecoratorReady (Runtime class dictionary)
- gui.impl.pub.view_impl.Window - **DECLARES_PROPERTY** -> gui.impl.pub.view_impl.Window.parent (Runtime property descriptor)
- gui.impl.pub.view_impl.Window - **DECLARES_METHOD** -> gui.impl.pub.view_impl.Window._onFocus (Runtime class dictionary)
- gui.impl.pub.view_impl.Window - **DECLARES_METHOD** -> gui.impl.pub.view_impl.Window._Window__attachToContent (Runtime class dictionary)
- gui.impl.pub.view_impl.Window - **DECLARES_METHOD** -> gui.impl.pub.view_impl.Window._onDecoratorReleased (Runtime class dictionary)
- gui.impl.pub.view_impl.Window - **DECLARES_METHOD** -> gui.impl.pub.view_impl.Window.hide (Runtime class dictionary)
- gui.impl.pub.view_impl.Window - **DECLARES_METHOD** -> gui.impl.pub.view_impl.Window.canBeClosed (Runtime class dictionary)
- gui.impl.pub.view_impl.Window - **DECLARES_METHOD** -> gui.impl.pub.view_impl.Window.checkWindowFlags (Runtime class dictionary)
- gui.impl.pub.view_impl.Window - **DECLARES_PROPERTY** -> gui.impl.pub.view_impl.Window.decorator (Runtime property descriptor)
- gui.impl.pub.view_impl.Window - **DECLARES_METHOD** -> gui.impl.pub.view_impl.Window.setContent (Runtime class dictionary)
- gui.impl.pub.view_impl.Window - **DECLARES_METHOD** -> gui.impl.pub.view_impl.Window._cWindowStatusChanged (Runtime class dictionary)
- gui.impl.pub.view_impl.Window - **DECLARES_PROPERTY** -> gui.impl.pub.view_impl.Window.globalPosition (Runtime property descriptor)
- gui.impl.pub.view_impl.Window - **DECLARES_METHOD** -> gui.impl.pub.view_impl.Window.setDecorator (Runtime class dictionary)
- gui.impl.pub.view_impl.Window - **DECLARES_METHOD** -> gui.impl.pub.view_impl.Window.isModal (Runtime class dictionary)
- gui.impl.pub.view_impl.Window - **DECLARES_METHOD** -> gui.impl.pub.view_impl.Window._initialize (Runtime class dictionary)
- gui.impl.pub.view_impl.Window - **DECLARES_METHOD** -> gui.impl.pub.view_impl.Window.setLayer (Runtime class dictionary)
- gui.impl.pub.view_impl.Window - **DECLARES_METHOD** -> gui.impl.pub.view_impl.Window.reload (Runtime class dictionary)
- gui.impl.pub.view_impl.Window - **DECLARES_PROPERTY** -> gui.impl.pub.view_impl.Window.isFocused (Runtime property descriptor)
- gui.impl.pub.view_impl.Window - **DECLARES_PROPERTY** -> gui.impl.pub.view_impl.Window.stateFlag (Runtime property descriptor)
- gui.impl.pub.view_impl.Window - **DECLARES_PROPERTY** -> gui.impl.pub.view_impl.Window.modalityFlag (Runtime property descriptor)
- gui.impl.pub.view_impl.Window - **DECLARES_PROPERTY** -> gui.impl.pub.view_impl.Window.position (Runtime property descriptor)
- gui.impl.pub.view_impl.Window - **DECLARES_METHOD** -> gui.impl.pub.view_impl.Window.getName (Runtime class dictionary)
- gui.impl.pub.view_impl.Window - **DECLARES_PROPERTY** -> gui.impl.pub.view_impl.Window.windowStatus (Runtime property descriptor)
- gui.impl.pub.view_impl.Window - **DECLARES_METHOD** -> gui.impl.pub.view_impl.Window._cShowingStatusChanged (Runtime class dictionary)
- gui.impl.pub.view_impl.SimpleToolTipWindow - **INHERITS** -> gui.impl.pub.tooltip_window.ToolTipWindow (Runtime class __bases__)
- gui.impl.pub.view_impl.SimpleToolTipWindow - **DECLARES_METHOD** -> gui.impl.pub.view_impl.SimpleToolTipWindow.makeString (Runtime class dictionary)
- gui.impl.pub.view_impl.ContextMenuWindow - **INHERITS** -> gui.impl.pub.window_impl.WindowImpl (Runtime class __bases__)
- gui.impl.pub.view_impl.ViewImpl - **INHERITS** -> frameworks.wulf.view.view.View (Runtime class __bases__)
- gui.impl.pub.view_impl.ViewImpl - **INHERITS** -> helpers.events_handler.EventsHandler (Runtime class __bases__)
- gui.impl.pub.view_impl.ViewImpl - **INHERITS** -> py2to3.patched_typing.Generic (Runtime class __bases__)
- gui.impl.pub.view_impl.ViewImpl - **DECLARES_METHOD** -> gui.impl.pub.view_impl.ViewImpl._finalize (Runtime class dictionary)
- gui.impl.pub.view_impl.ViewImpl - **DECLARES_METHOD** -> gui.impl.pub.view_impl.ViewImpl._ViewImpl__createAdvancedTooltipContentWindow (Runtime class dictionary)
- gui.impl.pub.view_impl.ViewImpl - **DECLARES_METHOD** -> gui.impl.pub.view_impl.ViewImpl.prepareBackportPopOverArgs (Runtime class dictionary)
- gui.impl.pub.view_impl.ViewImpl - **DECLARES_METHOD** -> gui.impl.pub.view_impl.ViewImpl.createPopOver (Runtime class dictionary)
- gui.impl.pub.view_impl.ViewImpl - **DECLARES_METHOD** -> gui.impl.pub.view_impl.ViewImpl._ViewImpl__createSpecialTooltipContentWindow (Runtime class dictionary)
- gui.impl.pub.view_impl.ViewImpl - **DECLARES_METHOD** -> gui.impl.pub.view_impl.ViewImpl.createContextMenu (Runtime class dictionary)
- gui.impl.pub.view_impl.ViewImpl - **DECLARES_METHOD** -> gui.impl.pub.view_impl.ViewImpl.createPopOverContent (Runtime class dictionary)
- gui.impl.pub.view_impl.ViewImpl - **DECLARES_METHOD** -> gui.impl.pub.view_impl.ViewImpl.prepareBackportTooltipArgs (Runtime class dictionary)
- gui.impl.pub.view_impl.ViewImpl - **DECLARES_METHOD** -> gui.impl.pub.view_impl.ViewImpl._onLoading (Runtime class dictionary)
- gui.impl.pub.view_impl.ViewImpl - **DECLARES_METHOD** -> gui.impl.pub.view_impl.ViewImpl.createContextMenuContent (Runtime class dictionary)
- gui.impl.pub.view_impl.ViewImpl - **DECLARES_METHOD** -> gui.impl.pub.view_impl.ViewImpl.createToolTip (Runtime class dictionary)
- gui.impl.pub.view_impl.ViewImpl - **DECLARES_METHOD** -> gui.impl.pub.view_impl.ViewImpl._getPopOverLayer (Runtime class dictionary)
- gui.impl.pub.view_impl.ViewImpl - **DECLARES_METHOD** -> gui.impl.pub.view_impl.ViewImpl.createToolTipContent (Runtime class dictionary)
- gui.impl.pub.view_impl.ViewImpl - **DECLARES_METHOD** -> gui.impl.pub.view_impl.ViewImpl._ViewImpl__createBackportPopOverContent (Runtime class dictionary)
- gui.impl.pub.view_impl.WindowStatus - **INHERITS** -> shared_utils.CONST_CONTAINER (Runtime class __bases__)
- gui.impl.pub.view_impl.ViewEvent - **INHERITS** -> __builtin__.object (Runtime class __bases__)
- gui.impl.pub.view_impl.ViewEvent - **DECLARES_PROPERTY** -> gui.impl.pub.view_impl.ViewEvent.direction (Runtime property descriptor)
- gui.impl.pub.view_impl.ViewEvent - **DECLARES_METHOD** -> gui.impl.pub.view_impl.ViewEvent.getArgument (Runtime class dictionary)
- gui.impl.pub.view_impl.ViewEvent - **DECLARES_PROPERTY** -> gui.impl.pub.view_impl.ViewEvent.contentID (Runtime property descriptor)
- gui.impl.pub.view_impl.ViewEvent - **DECLARES_PROPERTY** -> gui.impl.pub.view_impl.ViewEvent.decoratorID (Runtime property descriptor)
- gui.impl.pub.view_impl.ViewEvent - **DECLARES_PROPERTY** -> gui.impl.pub.view_impl.ViewEvent.bbox (Runtime property descriptor)
- gui.impl.pub.view_impl.ViewEvent - **DECLARES_PROPERTY** -> gui.impl.pub.view_impl.ViewEvent.isOn (Runtime property descriptor)
- gui.impl.pub.view_impl.ViewEvent - **DECLARES_METHOD** -> gui.impl.pub.view_impl.ViewEvent.hasArgument (Runtime class dictionary)
- gui.impl.pub.view_impl.ViewEvent - **DECLARES_PROPERTY** -> gui.impl.pub.view_impl.ViewEvent.eventType (Runtime property descriptor)
- gui.impl.pub.view_impl.ViewEvent - **DECLARES_PROPERTY** -> gui.impl.pub.view_impl.ViewEvent.mouse (Runtime property descriptor)
- gui.impl.pub.view_impl.ViewEvent - **DECLARES_PROPERTY** -> gui.impl.pub.view_impl.ViewEvent.targetViewID (Runtime property descriptor)
- gui.impl.pub.view_impl - **IMPORTS** -> logging (Runtime module namespace reference)
- gui.impl.pub.view_impl.WindowLayer - **INHERITS** -> shared_utils.CONST_CONTAINER (Runtime class __bases__)
- gui.impl.pub.view_impl.ContextMenuContent - **INHERITS** -> frameworks.wulf.view.view.View (Runtime class __bases__)
- gui.impl.pub.view_impl.ContextMenuContent - **DECLARES_PROPERTY** -> gui.impl.pub.view_impl.ContextMenuContent.isGameface (Runtime property descriptor)
- gui.impl.pub.view_impl.ContextMenuContent - **DECLARES_METHOD** -> gui.impl.pub.view_impl.ContextMenuContent._finalize (Runtime class dictionary)
- gui.impl.pub.view_impl.ContextMenuContent - **DECLARES_METHOD** -> gui.impl.pub.view_impl.ContextMenuContent._ContextMenuContent__onItemClicked (Runtime class dictionary)
- gui.impl.pub.view_impl.ContextMenuContent - **DECLARES_METHOD** -> gui.impl.pub.view_impl.ContextMenuContent._onLoading (Runtime class dictionary)
- gui.impl.pub.view_impl.ContextMenuContent - **DECLARES_METHOD** -> gui.impl.pub.view_impl.ContextMenuContent._addItem (Runtime class dictionary)
- gui.impl.pub.view_impl.ContextMenuContent - **DECLARES_PROPERTY** -> gui.impl.pub.view_impl.ContextMenuContent.viewModel (Runtime property descriptor)
- gui.impl.pub.view_impl.ContextMenuContent - **DECLARES_METHOD** -> gui.impl.pub.view_impl.ContextMenuContent._addSeparator (Runtime class dictionary)
- gui.impl.pub.view_impl.ContextMenuContent - **DECLARES_METHOD** -> gui.impl.pub.view_impl.ContextMenuContent._onAction (Runtime class dictionary)
- gui.impl.pub.view_impl.ContextMenuContent - **DECLARES_METHOD** -> gui.impl.pub.view_impl.ContextMenuContent._initItems (Runtime class dictionary)
- gui.impl.pub.view_impl.ContextMenuContent - **DECLARES_METHOD** -> gui.impl.pub.view_impl.ContextMenuContent._addSubItem (Runtime class dictionary)
- gui.impl.pub.view_impl.ContextMenuContent - **DECLARES_METHOD** -> gui.impl.pub.view_impl.ContextMenuContent._updateItem (Runtime class dictionary)
- gui.impl.pub.view_impl.ViewModel - **INHERITS** -> __builtin__.object (Runtime class __bases__)
- gui.impl.pub.view_impl.ViewModel - **DECLARES_METHOD** -> gui.impl.pub.view_impl.ViewModel._setReal (Runtime class dictionary)
- gui.impl.pub.view_impl.ViewModel - **DECLARES_METHOD** -> gui.impl.pub.view_impl.ViewModel._getBool (Runtime class dictionary)
- gui.impl.pub.view_impl.ViewModel - **DECLARES_METHOD** -> gui.impl.pub.view_impl.ViewModel._getMap (Runtime class dictionary)
- gui.impl.pub.view_impl.ViewModel - **DECLARES_METHOD** -> gui.impl.pub.view_impl.ViewModel._getValue (Runtime class dictionary)
- gui.impl.pub.view_impl.ViewModel - **DECLARES_METHOD** -> gui.impl.pub.view_impl.ViewModel._addResourceProperty (Runtime class dictionary)
- gui.impl.pub.view_impl.ViewModel - **DECLARES_METHOD** -> gui.impl.pub.view_impl.ViewModel._addCommand (Runtime class dictionary)
- gui.impl.pub.view_impl.ViewModel - **DECLARES_METHOD** -> gui.impl.pub.view_impl.ViewModel._getViewModel (Runtime class dictionary)
- gui.impl.pub.view_impl.ViewModel - **DECLARES_METHOD** -> gui.impl.pub.view_impl.ViewModel._addStringProperty (Runtime class dictionary)
- gui.impl.pub.view_impl.ViewModel - **DECLARES_METHOD** -> gui.impl.pub.view_impl.ViewModel._setArray (Runtime class dictionary)
- gui.impl.pub.view_impl.ViewModel - **DECLARES_METHOD** -> gui.impl.pub.view_impl.ViewModel._setResource (Runtime class dictionary)
- gui.impl.pub.view_impl.ViewModel - **DECLARES_METHOD** -> gui.impl.pub.view_impl.ViewModel._getArray (Runtime class dictionary)
- gui.impl.pub.view_impl.ViewModel - **DECLARES_METHOD** -> gui.impl.pub.view_impl.ViewModel._getNumber (Runtime class dictionary)
- gui.impl.pub.view_impl.ViewModel - **DECLARES_METHOD** -> gui.impl.pub.view_impl.ViewModel._addMapProperty (Runtime class dictionary)
- gui.impl.pub.view_impl.ViewModel - **DECLARES_METHOD** -> gui.impl.pub.view_impl.ViewModel._addProperty (Runtime class dictionary)
- gui.impl.pub.view_impl.ViewModel - **DECLARES_METHOD** -> gui.impl.pub.view_impl.ViewModel._setNumber (Runtime class dictionary)
- gui.impl.pub.view_impl.ViewModel - **DECLARES_METHOD** -> gui.impl.pub.view_impl.ViewModel._setView (Runtime class dictionary)
- gui.impl.pub.view_impl.ViewModel - **DECLARES_METHOD** -> gui.impl.pub.view_impl.ViewModel.rollback (Runtime class dictionary)
- gui.impl.pub.view_impl.ViewModel - **DECLARES_METHOD** -> gui.impl.pub.view_impl.ViewModel._addArrayProperty (Runtime class dictionary)
- gui.impl.pub.view_impl.ViewModel - **DECLARES_METHOD** -> gui.impl.pub.view_impl.ViewModel._getView (Runtime class dictionary)
- gui.impl.pub.view_impl.ViewModel - **DECLARES_METHOD** -> gui.impl.pub.view_impl.ViewModel._addRealProperty (Runtime class dictionary)
- gui.impl.pub.view_impl.ViewModel - **DECLARES_METHOD** -> gui.impl.pub.view_impl.ViewModel._addNumberProperty (Runtime class dictionary)
- gui.impl.pub.view_impl.ViewModel - **DECLARES_METHOD** -> gui.impl.pub.view_impl.ViewModel._setMap (Runtime class dictionary)
- gui.impl.pub.view_impl.ViewModel - **DECLARES_METHOD** -> gui.impl.pub.view_impl.ViewModel._setString (Runtime class dictionary)
- gui.impl.pub.view_impl.ViewModel - **DECLARES_METHOD** -> gui.impl.pub.view_impl.ViewModel._getResource (Runtime class dictionary)
- gui.impl.pub.view_impl.ViewModel - **DECLARES_METHOD** -> gui.impl.pub.view_impl.ViewModel._addPropertyAsPyObjectEntity (Runtime class dictionary)
- gui.impl.pub.view_impl.ViewModel - **DECLARES_METHOD** -> gui.impl.pub.view_impl.ViewModel._getString (Runtime class dictionary)
- gui.impl.pub.view_impl.ViewModel - **DECLARES_METHOD** -> gui.impl.pub.view_impl.ViewModel.hold (Runtime class dictionary)
- gui.impl.pub.view_impl.ViewModel - **DECLARES_METHOD** -> gui.impl.pub.view_impl.ViewModel._setBool (Runtime class dictionary)
- gui.impl.pub.view_impl.ViewModel - **DECLARES_METHOD** -> gui.impl.pub.view_impl.ViewModel._addViewModelProperty (Runtime class dictionary)
- gui.impl.pub.view_impl.ViewModel - **DECLARES_METHOD** -> gui.impl.pub.view_impl.ViewModel.transaction (Runtime class dictionary)
- gui.impl.pub.view_impl.ViewModel - **DECLARES_METHOD** -> gui.impl.pub.view_impl.ViewModel._setViewModel (Runtime class dictionary)
- gui.impl.pub.view_impl.ViewModel - **DECLARES_METHOD** -> gui.impl.pub.view_impl.ViewModel._setValue (Runtime class dictionary)
- gui.impl.pub.view_impl.ViewModel - **DECLARES_METHOD** -> gui.impl.pub.view_impl.ViewModel._initialize (Runtime class dictionary)
- gui.impl.pub.view_impl.ViewModel - **DECLARES_METHOD** -> gui.impl.pub.view_impl.ViewModel._getReal (Runtime class dictionary)
- gui.impl.pub.view_impl.ViewModel - **DECLARES_METHOD** -> gui.impl.pub.view_impl.ViewModel._addBoolProperty (Runtime class dictionary)
- gui.impl.pub.view_impl.ViewModel - **DECLARES_METHOD** -> gui.impl.pub.view_impl.ViewModel._addViewProperty (Runtime class dictionary)
- gui.impl.pub.view_impl.ViewModel - **DECLARES_METHOD** -> gui.impl.pub.view_impl.ViewModel.commit (Runtime class dictionary)
- gui.impl.pub.view_impl - **IMPORTS** -> helpers.dependency (Runtime module namespace reference)
- gui.impl.pub.view_impl - **IMPORTS** -> json (Runtime module namespace reference)
- gui.impl.pub.view_impl.SoftException - **INHERITS** -> exceptions.Exception (Runtime class __bases__)
- gui.impl.pub.view_impl - **IMPORTS** -> typing (Runtime module namespace reference)
- gui.impl.pub.view_impl.IGuiLoader - **INHERITS** -> __builtin__.object (Runtime class __bases__)
- gui.impl.pub.view_impl.IGuiLoader - **DECLARES_PROPERTY** -> gui.impl.pub.view_impl.IGuiLoader.entitiesFactory (Runtime property descriptor)
- gui.impl.pub.view_impl.IGuiLoader - **DECLARES_PROPERTY** -> gui.impl.pub.view_impl.IGuiLoader.scale (Runtime property descriptor)
- gui.impl.pub.view_impl.IGuiLoader - **DECLARES_PROPERTY** -> gui.impl.pub.view_impl.IGuiLoader.resourceManager (Runtime property descriptor)
- gui.impl.pub.view_impl.IGuiLoader - **DECLARES_PROPERTY** -> gui.impl.pub.view_impl.IGuiLoader.uiLogger (Runtime property descriptor)
- gui.impl.pub.view_impl.IGuiLoader - **DECLARES_PROPERTY** -> gui.impl.pub.view_impl.IGuiLoader.formatters (Runtime property descriptor)
- gui.impl.pub.view_impl.IGuiLoader - **DECLARES_METHOD** -> gui.impl.pub.view_impl.IGuiLoader.fini (Runtime class dictionary)
- gui.impl.pub.view_impl.IGuiLoader - **DECLARES_METHOD** -> gui.impl.pub.view_impl.IGuiLoader.init (Runtime class dictionary)
- gui.impl.pub.view_impl.IGuiLoader - **DECLARES_PROPERTY** -> gui.impl.pub.view_impl.IGuiLoader.layoutManager (Runtime property descriptor)
- gui.impl.pub.view_impl.IGuiLoader - **DECLARES_PROPERTY** -> gui.impl.pub.view_impl.IGuiLoader.windowsManager (Runtime property descriptor)
- gui.impl.pub.view_impl.IGuiLoader - **DECLARES_PROPERTY** -> gui.impl.pub.view_impl.IGuiLoader.systemLocale (Runtime property descriptor)
- gui.impl.pub.view_impl.IGuiLoader - **DECLARES_PROPERTY** -> gui.impl.pub.view_impl.IGuiLoader.tutorial (Runtime property descriptor)
- gui.impl.pub.view_impl.PopOverWindow - **INHERITS** -> gui.impl.pub.window_impl.WindowImpl (Runtime class __bases__)
- gui.impl.pub.view_impl.PopOverWindow - **DECLARES_PROPERTY** -> gui.impl.pub.view_impl.PopOverWindow.popOverModel (Runtime property descriptor)
- gui.impl.pub.view_impl.View - **INHERITS** -> frameworks.wulf.py_object_binder.PyObjectEntity (Runtime class __bases__)
- gui.impl.pub.view_impl.View - **INHERITS** -> py2to3.patched_typing.Generic (Runtime class __bases__)
- gui.impl.pub.view_impl.View - **DECLARES_PROPERTY** -> gui.impl.pub.view_impl.View.sharedLayoutID (Runtime property descriptor)
- gui.impl.pub.view_impl.View - **DECLARES_PROPERTY** -> gui.impl.pub.view_impl.View.layoutID (Runtime property descriptor)
- gui.impl.pub.view_impl.View - **DECLARES_PROPERTY** -> gui.impl.pub.view_impl.View.layer (Runtime property descriptor)
- gui.impl.pub.view_impl.View - **DECLARES_PROPERTY** -> gui.impl.pub.view_impl.View.uniqueID (Runtime property descriptor)
- gui.impl.pub.view_impl.View - **DECLARES_METHOD** -> gui.impl.pub.view_impl.View.getParentWindow (Runtime class dictionary)
- gui.impl.pub.view_impl.View - **DECLARES_METHOD** -> gui.impl.pub.view_impl.View._cViewStatusChanged (Runtime class dictionary)
- gui.impl.pub.view_impl.View - **DECLARES_METHOD** -> gui.impl.pub.view_impl.View.createPopOver (Runtime class dictionary)
- gui.impl.pub.view_impl.View - **DECLARES_METHOD** -> gui.impl.pub.view_impl.View.addChild (Runtime class dictionary)
- gui.impl.pub.view_impl.View - **DECLARES_METHOD** -> gui.impl.pub.view_impl.View._cInit (Runtime class dictionary)
- gui.impl.pub.view_impl.View - **DECLARES_METHOD** -> gui.impl.pub.view_impl.View.getWindow (Runtime class dictionary)
- gui.impl.pub.view_impl.View - **DECLARES_METHOD** -> gui.impl.pub.view_impl.View.getChildView (Runtime class dictionary)
- gui.impl.pub.view_impl.View - **DECLARES_METHOD** -> gui.impl.pub.view_impl.View._swapShowingStates (Runtime class dictionary)
- gui.impl.pub.view_impl.View - **DECLARES_METHOD** -> gui.impl.pub.view_impl.View._cFini (Runtime class dictionary)
- gui.impl.pub.view_impl.View - **DECLARES_PROPERTY** -> gui.impl.pub.view_impl.View.viewFlags (Runtime property descriptor)
- gui.impl.pub.view_impl.View - **DECLARES_METHOD** -> gui.impl.pub.view_impl.View.hide (Runtime class dictionary)
- gui.impl.pub.view_impl.View - **DECLARES_PROPERTY** -> gui.impl.pub.view_impl.View.showingStatus (Runtime property descriptor)
- gui.impl.pub.view_impl.View - **DECLARES_METHOD** -> gui.impl.pub.view_impl.View.createToolTip (Runtime class dictionary)
- gui.impl.pub.view_impl.View - **DECLARES_METHOD** -> gui.impl.pub.view_impl.View.show (Runtime class dictionary)
- gui.impl.pub.view_impl.View - **DECLARES_METHOD** -> gui.impl.pub.view_impl.View._cReady (Runtime class dictionary)
- gui.impl.pub.view_impl.View - **DECLARES_METHOD** -> gui.impl.pub.view_impl.View._onHidden (Runtime class dictionary)
- gui.impl.pub.view_impl.View - **DECLARES_METHOD** -> gui.impl.pub.view_impl.View.load (Runtime class dictionary)
- gui.impl.pub.view_impl.View - **DECLARES_METHOD** -> gui.impl.pub.view_impl.View._onReady (Runtime class dictionary)
- gui.impl.pub.view_impl.View - **DECLARES_PROPERTY** -> gui.impl.pub.view_impl.View.soundManager (Runtime property descriptor)
- gui.impl.pub.view_impl.View - **DECLARES_METHOD** -> gui.impl.pub.view_impl.View.getChild (Runtime class dictionary)
- gui.impl.pub.view_impl.View - **DECLARES_METHOD** -> gui.impl.pub.view_impl.View._onShown (Runtime class dictionary)
- gui.impl.pub.view_impl.View - **DECLARES_METHOD** -> gui.impl.pub.view_impl.View.destroy (Runtime class dictionary)
- gui.impl.pub.view_impl.View - **DECLARES_METHOD** -> gui.impl.pub.view_impl.View._onLoaded (Runtime class dictionary)
- gui.impl.pub.view_impl.View - **DECLARES_METHOD** -> gui.impl.pub.view_impl.View._swapStates (Runtime class dictionary)
- gui.impl.pub.view_impl.View - **DECLARES_METHOD** -> gui.impl.pub.view_impl.View._finalize (Runtime class dictionary)
- gui.impl.pub.view_impl.View - **DECLARES_METHOD** -> gui.impl.pub.view_impl.View._onFocus (Runtime class dictionary)
- gui.impl.pub.view_impl.View - **DECLARES_PROPERTY** -> gui.impl.pub.view_impl.View.isFocused (Runtime property descriptor)
- gui.impl.pub.view_impl.View - **DECLARES_PROPERTY** -> gui.impl.pub.view_impl.View.viewStatus (Runtime property descriptor)
- gui.impl.pub.view_impl.View - **DECLARES_METHOD** -> gui.impl.pub.view_impl.View.getParentView (Runtime class dictionary)
- gui.impl.pub.view_impl.View - **DECLARES_METHOD** -> gui.impl.pub.view_impl.View.createContextMenu (Runtime class dictionary)
- gui.impl.pub.view_impl.View - **DECLARES_METHOD** -> gui.impl.pub.view_impl.View.canBeClosed (Runtime class dictionary)
- gui.impl.pub.view_impl.View - **DECLARES_METHOD** -> gui.impl.pub.view_impl.View.destroyWindow (Runtime class dictionary)
- gui.impl.pub.view_impl.View - **DECLARES_METHOD** -> gui.impl.pub.view_impl.View.setChildView (Runtime class dictionary)
- gui.impl.pub.view_impl.View - **DECLARES_METHOD** -> gui.impl.pub.view_impl.View.getViewModel (Runtime class dictionary)
- gui.impl.pub.view_impl.View - **DECLARES_METHOD** -> gui.impl.pub.view_impl.View._onLoading (Runtime class dictionary)
- gui.impl.pub.view_impl.View - **DECLARES_METHOD** -> gui.impl.pub.view_impl.View._initialize (Runtime class dictionary)
- gui.impl.pub.view_impl.View - **DECLARES_METHOD** -> gui.impl.pub.view_impl.View._cFocusChanged (Runtime class dictionary)
- gui.impl.pub.view_impl.View - **DECLARES_METHOD** -> gui.impl.pub.view_impl.View.removeChild (Runtime class dictionary)
- gui.impl.pub.view_impl.View - **DECLARES_METHOD** -> gui.impl.pub.view_impl.View._cOnViewEventReceived (Runtime class dictionary)
- gui.impl.pub.view_impl.View - **DECLARES_METHOD** -> gui.impl.pub.view_impl.View._cShowingStatusChanged (Runtime class dictionary)
- gui.impl.pub.view_impl.View - **DECLARES_METHOD** -> gui.impl.pub.view_impl.View.checkViewFlags (Runtime class dictionary)
- gui.impl.pub.view_impl - **IMPORTS** -> py2to3.patched_typing (Runtime module namespace reference)