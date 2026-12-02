# gui.impl.pub.context_menu_window

- **Source:** REPL
- **Source Status:** CONFIRMED
- **Topic:** User Interface
- **Identifier:** REPL://module/gui.impl.pub.context_menu_window
- **Objects:** 118
- **Updated:** 2026-12-02 11:14:13

## Objects

### gui.impl.pub.context_menu_window

- Type: module
- Evidence Levels: CONFIRMED

**Representation:**

scripts/client/gui/impl/pub/context_menu_window.pyc

**Attributes and Metadata (JSON):**

{
  "attribute_count": 22, 
  "attribute_names": [
    "ContextMenuContent", 
    "ContextMenuContentModel", 
    "ContextMenuItemModel", 
    "ContextMenuSubItemModel", 
    "ContextMenuWindow", 
    "R", 
    "View", 
    "ViewFlags", 
    "ViewSettings", 
    "WindowFlags", 
    "WindowImpl", 
    "WindowView", 
    "_logger", 
    "absolute_import", 
    "logging", 
    "typing"
  ]
}

**Additional Topics:** Equipment and Consumables, Localization and Text

### gui.impl.pub.context_menu_window.ContextMenuContent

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

### gui.impl.pub.context_menu_window.ContextMenuContent._ContextMenuContent__onItemClicked

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.pub.context_menu_window.ContextMenuContent"
}

**Additional Topics:** Equipment and Consumables, Localization and Text

### gui.impl.pub.context_menu_window.ContextMenuContent._addItem

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.pub.context_menu_window.ContextMenuContent"
}

**Additional Topics:** Equipment and Consumables, Localization and Text

### gui.impl.pub.context_menu_window.ContextMenuContent._addSeparator

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.pub.context_menu_window.ContextMenuContent"
}

**Additional Topics:** Equipment and Consumables, Localization and Text

### gui.impl.pub.context_menu_window.ContextMenuContent._addSubItem

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.pub.context_menu_window.ContextMenuContent"
}

**Additional Topics:** Equipment and Consumables, Localization and Text

### gui.impl.pub.context_menu_window.ContextMenuContent._finalize

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.pub.context_menu_window.ContextMenuContent"
}

**Additional Topics:** Equipment and Consumables, Localization and Text

### gui.impl.pub.context_menu_window.ContextMenuContent._initItems

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.pub.context_menu_window.ContextMenuContent"
}

**Additional Topics:** Equipment and Consumables, Localization and Text

### gui.impl.pub.context_menu_window.ContextMenuContent._onAction

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, actionID)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.pub.context_menu_window.ContextMenuContent"
}

**Additional Topics:** Equipment and Consumables, Localization and Text

### gui.impl.pub.context_menu_window.ContextMenuContent._onLoading

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, *args, **kwargs)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.pub.context_menu_window.ContextMenuContent"
}

**Additional Topics:** Equipment and Consumables, Localization and Text

### gui.impl.pub.context_menu_window.ContextMenuContent._updateItem

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.pub.context_menu_window.ContextMenuContent"
}

**Additional Topics:** Equipment and Consumables, Localization and Text

### gui.impl.pub.context_menu_window.ContextMenuContent.isGameface

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.impl.pub.context_menu_window.ContextMenuContent"
}

**Additional Topics:** Equipment and Consumables, Localization and Text

### gui.impl.pub.context_menu_window.ContextMenuContent.viewModel

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.impl.pub.context_menu_window.ContextMenuContent"
}

### gui.impl.pub.context_menu_window.ContextMenuContentModel

- Type: class
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "attribute_count": 12, 
  "attribute_names": [
    "_initialize", 
    "contextMenuList", 
    "getContextMenuListType", 
    "getItemsCount", 
    "getSeparatorsCount", 
    "onItemClicked", 
    "setItemsCount", 
    "setSeparatorsCount"
  ], 
  "bases": [
    "frameworks.wulf.view.view_model.ViewModel"
  ]
}

**Additional Topics:** Battle Modes and Scenarios, Equipment and Consumables, Localization and Text

### gui.impl.pub.context_menu_window.ContextMenuContentModel._initialize

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.pub.context_menu_window.ContextMenuContentModel"
}

**Additional Topics:** Battle Modes and Scenarios, Equipment and Consumables, Localization and Text

### gui.impl.pub.context_menu_window.ContextMenuContentModel.contextMenuList

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.impl.pub.context_menu_window.ContextMenuContentModel"
}

**Additional Topics:** Battle Modes and Scenarios, Equipment and Consumables, Localization and Text

### gui.impl.pub.context_menu_window.ContextMenuContentModel.getContextMenuListType

- Type: method
- Evidence Levels: CONFIRMED
- Signature: ()

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.pub.context_menu_window.ContextMenuContentModel"
}

**Additional Topics:** Battle Modes and Scenarios, Equipment and Consumables, Localization and Text

### gui.impl.pub.context_menu_window.ContextMenuContentModel.getItemsCount

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.pub.context_menu_window.ContextMenuContentModel"
}

**Additional Topics:** Battle Modes and Scenarios, Equipment and Consumables, Localization and Text

### gui.impl.pub.context_menu_window.ContextMenuContentModel.getSeparatorsCount

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.pub.context_menu_window.ContextMenuContentModel"
}

**Additional Topics:** Battle Modes and Scenarios, Equipment and Consumables, Localization and Text

### gui.impl.pub.context_menu_window.ContextMenuContentModel.setItemsCount

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, value)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.pub.context_menu_window.ContextMenuContentModel"
}

**Additional Topics:** Battle Modes and Scenarios, Equipment and Consumables, Localization and Text

### gui.impl.pub.context_menu_window.ContextMenuContentModel.setSeparatorsCount

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, value)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.pub.context_menu_window.ContextMenuContentModel"
}

**Additional Topics:** Battle Modes and Scenarios, Equipment and Consumables, Localization and Text

### gui.impl.pub.context_menu_window.ContextMenuItemModel

- Type: class
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "attribute_count": 19, 
  "attribute_names": [
    "_initialize", 
    "getIcon", 
    "getId", 
    "getIsEnabled", 
    "getIsSeparator", 
    "getLabel", 
    "getSubItemsCount", 
    "getSubItemsListType", 
    "setIcon", 
    "setId", 
    "setIsEnabled", 
    "setIsSeparator", 
    "setLabel", 
    "setSubItemsCount", 
    "subItemsList"
  ], 
  "bases": [
    "frameworks.wulf.view.view_model.ViewModel"
  ]
}

**Additional Topics:** Battle Modes and Scenarios, Equipment and Consumables, Localization and Text

### gui.impl.pub.context_menu_window.ContextMenuItemModel._initialize

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.pub.context_menu_window.ContextMenuItemModel"
}

**Additional Topics:** Battle Modes and Scenarios, Equipment and Consumables, Localization and Text

### gui.impl.pub.context_menu_window.ContextMenuItemModel.getIcon

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.pub.context_menu_window.ContextMenuItemModel"
}

**Additional Topics:** Battle Modes and Scenarios, Equipment and Consumables, Localization and Text

### gui.impl.pub.context_menu_window.ContextMenuItemModel.getId

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.pub.context_menu_window.ContextMenuItemModel"
}

**Additional Topics:** Battle Modes and Scenarios, Equipment and Consumables, Localization and Text

### gui.impl.pub.context_menu_window.ContextMenuItemModel.getIsEnabled

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.pub.context_menu_window.ContextMenuItemModel"
}

**Additional Topics:** Battle Modes and Scenarios, Equipment and Consumables, Localization and Text

### gui.impl.pub.context_menu_window.ContextMenuItemModel.getIsSeparator

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.pub.context_menu_window.ContextMenuItemModel"
}

**Additional Topics:** Battle Modes and Scenarios, Equipment and Consumables, Localization and Text

### gui.impl.pub.context_menu_window.ContextMenuItemModel.getLabel

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.pub.context_menu_window.ContextMenuItemModel"
}

**Additional Topics:** Battle Modes and Scenarios, Equipment and Consumables, Localization and Text

### gui.impl.pub.context_menu_window.ContextMenuItemModel.getSubItemsCount

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.pub.context_menu_window.ContextMenuItemModel"
}

**Additional Topics:** Battle Modes and Scenarios, Equipment and Consumables, Localization and Text

### gui.impl.pub.context_menu_window.ContextMenuItemModel.getSubItemsListType

- Type: method
- Evidence Levels: CONFIRMED
- Signature: ()

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.pub.context_menu_window.ContextMenuItemModel"
}

**Additional Topics:** Battle Modes and Scenarios, Equipment and Consumables, Localization and Text

### gui.impl.pub.context_menu_window.ContextMenuItemModel.setIcon

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, value)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.pub.context_menu_window.ContextMenuItemModel"
}

**Additional Topics:** Battle Modes and Scenarios, Equipment and Consumables, Localization and Text

### gui.impl.pub.context_menu_window.ContextMenuItemModel.setId

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, value)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.pub.context_menu_window.ContextMenuItemModel"
}

**Additional Topics:** Battle Modes and Scenarios, Equipment and Consumables, Localization and Text

### gui.impl.pub.context_menu_window.ContextMenuItemModel.setIsEnabled

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, value)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.pub.context_menu_window.ContextMenuItemModel"
}

**Additional Topics:** Battle Modes and Scenarios, Equipment and Consumables, Localization and Text

### gui.impl.pub.context_menu_window.ContextMenuItemModel.setIsSeparator

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, value)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.pub.context_menu_window.ContextMenuItemModel"
}

**Additional Topics:** Battle Modes and Scenarios, Equipment and Consumables, Localization and Text

### gui.impl.pub.context_menu_window.ContextMenuItemModel.setLabel

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, value)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.pub.context_menu_window.ContextMenuItemModel"
}

**Additional Topics:** Battle Modes and Scenarios, Equipment and Consumables, Localization and Text

### gui.impl.pub.context_menu_window.ContextMenuItemModel.setSubItemsCount

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, value)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.pub.context_menu_window.ContextMenuItemModel"
}

**Additional Topics:** Battle Modes and Scenarios, Equipment and Consumables, Localization and Text

### gui.impl.pub.context_menu_window.ContextMenuItemModel.subItemsList

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.impl.pub.context_menu_window.ContextMenuItemModel"
}

**Additional Topics:** Battle Modes and Scenarios, Equipment and Consumables, Localization and Text

### gui.impl.pub.context_menu_window.ContextMenuSubItemModel

- Type: class
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "attribute_count": 13, 
  "attribute_names": [
    "_initialize", 
    "getIcon", 
    "getId", 
    "getIsEnabled", 
    "getLabel", 
    "setIcon", 
    "setId", 
    "setIsEnabled", 
    "setLabel"
  ], 
  "bases": [
    "frameworks.wulf.view.view_model.ViewModel"
  ]
}

**Additional Topics:** Battle Modes and Scenarios, Equipment and Consumables, Localization and Text

### gui.impl.pub.context_menu_window.ContextMenuSubItemModel._initialize

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.pub.context_menu_window.ContextMenuSubItemModel"
}

**Additional Topics:** Battle Modes and Scenarios, Equipment and Consumables, Localization and Text

### gui.impl.pub.context_menu_window.ContextMenuSubItemModel.getIcon

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.pub.context_menu_window.ContextMenuSubItemModel"
}

**Additional Topics:** Battle Modes and Scenarios, Equipment and Consumables, Localization and Text

### gui.impl.pub.context_menu_window.ContextMenuSubItemModel.getId

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.pub.context_menu_window.ContextMenuSubItemModel"
}

**Additional Topics:** Battle Modes and Scenarios, Equipment and Consumables, Localization and Text

### gui.impl.pub.context_menu_window.ContextMenuSubItemModel.getIsEnabled

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.pub.context_menu_window.ContextMenuSubItemModel"
}

**Additional Topics:** Battle Modes and Scenarios, Equipment and Consumables, Localization and Text

### gui.impl.pub.context_menu_window.ContextMenuSubItemModel.getLabel

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.pub.context_menu_window.ContextMenuSubItemModel"
}

**Additional Topics:** Battle Modes and Scenarios, Equipment and Consumables, Localization and Text

### gui.impl.pub.context_menu_window.ContextMenuSubItemModel.setIcon

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, value)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.pub.context_menu_window.ContextMenuSubItemModel"
}

**Additional Topics:** Battle Modes and Scenarios, Equipment and Consumables, Localization and Text

### gui.impl.pub.context_menu_window.ContextMenuSubItemModel.setId

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, value)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.pub.context_menu_window.ContextMenuSubItemModel"
}

**Additional Topics:** Battle Modes and Scenarios, Equipment and Consumables, Localization and Text

### gui.impl.pub.context_menu_window.ContextMenuSubItemModel.setIsEnabled

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, value)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.pub.context_menu_window.ContextMenuSubItemModel"
}

**Additional Topics:** Battle Modes and Scenarios, Equipment and Consumables, Localization and Text

### gui.impl.pub.context_menu_window.ContextMenuSubItemModel.setLabel

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, value)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.pub.context_menu_window.ContextMenuSubItemModel"
}

**Additional Topics:** Battle Modes and Scenarios, Equipment and Consumables, Localization and Text

### gui.impl.pub.context_menu_window.ContextMenuWindow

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

### gui.impl.pub.context_menu_window.R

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

**Additional Topics:** XML and Game Configuration, Equipment and Consumables, Localization and Text, Resources and Configuration

### gui.impl.pub.context_menu_window.View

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

### gui.impl.pub.context_menu_window.View._cFini

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.pub.context_menu_window.View"
}

### gui.impl.pub.context_menu_window.View._cFocusChanged

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, focused)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.pub.context_menu_window.View"
}

### gui.impl.pub.context_menu_window.View._cInit

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.pub.context_menu_window.View"
}

### gui.impl.pub.context_menu_window.View._cOnViewEventReceived

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, cppObject)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.pub.context_menu_window.View"
}

### gui.impl.pub.context_menu_window.View._cReady

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.pub.context_menu_window.View"
}

### gui.impl.pub.context_menu_window.View._cShowingStatusChanged

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, oldStatus, newStatus)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.pub.context_menu_window.View"
}

### gui.impl.pub.context_menu_window.View._cViewStatusChanged

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, oldStatus, newStatus)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.pub.context_menu_window.View"
}

### gui.impl.pub.context_menu_window.View._finalize

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.pub.context_menu_window.View"
}

### gui.impl.pub.context_menu_window.View._initialize

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, *args, **kwargs)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.pub.context_menu_window.View"
}

### gui.impl.pub.context_menu_window.View._onFocus

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, focused)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.pub.context_menu_window.View"
}

### gui.impl.pub.context_menu_window.View._onHidden

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.pub.context_menu_window.View"
}

### gui.impl.pub.context_menu_window.View._onLoaded

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, *args, **kwargs)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.pub.context_menu_window.View"
}

### gui.impl.pub.context_menu_window.View._onLoading

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, *args, **kwargs)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.pub.context_menu_window.View"
}

### gui.impl.pub.context_menu_window.View._onReady

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.pub.context_menu_window.View"
}

### gui.impl.pub.context_menu_window.View._onShown

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.pub.context_menu_window.View"
}

### gui.impl.pub.context_menu_window.View._swapShowingStates

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, oldStatus, newStatus)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.pub.context_menu_window.View"
}

### gui.impl.pub.context_menu_window.View._swapStates

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, oldStatus, newStatus)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.pub.context_menu_window.View"
}

### gui.impl.pub.context_menu_window.View.addChild

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.pub.context_menu_window.View"
}

### gui.impl.pub.context_menu_window.View.canBeClosed

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.pub.context_menu_window.View"
}

### gui.impl.pub.context_menu_window.View.checkViewFlags

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, flags)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.pub.context_menu_window.View"
}

### gui.impl.pub.context_menu_window.View.createContextMenu

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, event)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.pub.context_menu_window.View"
}

### gui.impl.pub.context_menu_window.View.createPopOver

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, event)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.pub.context_menu_window.View"
}

### gui.impl.pub.context_menu_window.View.createToolTip

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, event)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.pub.context_menu_window.View"
}

### gui.impl.pub.context_menu_window.View.destroy

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.pub.context_menu_window.View"
}

### gui.impl.pub.context_menu_window.View.destroyWindow

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.pub.context_menu_window.View"
}

### gui.impl.pub.context_menu_window.View.getChild

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, childId)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.pub.context_menu_window.View"
}

### gui.impl.pub.context_menu_window.View.getChildView

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, resourceID)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.pub.context_menu_window.View"
}

### gui.impl.pub.context_menu_window.View.getParentView

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.pub.context_menu_window.View"
}

### gui.impl.pub.context_menu_window.View.getParentWindow

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.pub.context_menu_window.View"
}

### gui.impl.pub.context_menu_window.View.getViewModel

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.pub.context_menu_window.View"
}

### gui.impl.pub.context_menu_window.View.getWindow

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.pub.context_menu_window.View"
}

### gui.impl.pub.context_menu_window.View.hide

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.pub.context_menu_window.View"
}

### gui.impl.pub.context_menu_window.View.isFocused

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.impl.pub.context_menu_window.View"
}

### gui.impl.pub.context_menu_window.View.layer

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.impl.pub.context_menu_window.View"
}

### gui.impl.pub.context_menu_window.View.layoutID

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.impl.pub.context_menu_window.View"
}

### gui.impl.pub.context_menu_window.View.load

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.pub.context_menu_window.View"
}

### gui.impl.pub.context_menu_window.View.removeChild

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.pub.context_menu_window.View"
}

### gui.impl.pub.context_menu_window.View.setChildView

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.pub.context_menu_window.View"
}

### gui.impl.pub.context_menu_window.View.sharedLayoutID

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.impl.pub.context_menu_window.View"
}

### gui.impl.pub.context_menu_window.View.show

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.pub.context_menu_window.View"
}

### gui.impl.pub.context_menu_window.View.showingStatus

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.impl.pub.context_menu_window.View"
}

### gui.impl.pub.context_menu_window.View.soundManager

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.impl.pub.context_menu_window.View"
}

**Additional Topics:** Sound and Audio

### gui.impl.pub.context_menu_window.View.uniqueID

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.impl.pub.context_menu_window.View"
}

### gui.impl.pub.context_menu_window.View.viewFlags

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.impl.pub.context_menu_window.View"
}

### gui.impl.pub.context_menu_window.View.viewStatus

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.impl.pub.context_menu_window.View"
}

### gui.impl.pub.context_menu_window.ViewFlags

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

### gui.impl.pub.context_menu_window.ViewFlags.getViewType

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (cls, flags)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.pub.context_menu_window.ViewFlags"
}

### gui.impl.pub.context_menu_window.ViewSettings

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

### gui.impl.pub.context_menu_window.ViewSettings.clear

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.pub.context_menu_window.ViewSettings"
}

### gui.impl.pub.context_menu_window.ViewSettings.flags

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": true, 
  "owner_class": "gui.impl.pub.context_menu_window.ViewSettings"
}

### gui.impl.pub.context_menu_window.ViewSettings.layoutID

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": true, 
  "owner_class": "gui.impl.pub.context_menu_window.ViewSettings"
}

### gui.impl.pub.context_menu_window.ViewSettings.model

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": true, 
  "owner_class": "gui.impl.pub.context_menu_window.ViewSettings"
}

### gui.impl.pub.context_menu_window.ViewSettings.proxy

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.impl.pub.context_menu_window.ViewSettings"
}

### gui.impl.pub.context_menu_window.ViewSettings.sharedLayoutID

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": true, 
  "owner_class": "gui.impl.pub.context_menu_window.ViewSettings"
}

### gui.impl.pub.context_menu_window.WindowFlags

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

**Additional Topics:** Equipment and Consumables, Localization and Text

### gui.impl.pub.context_menu_window.WindowImpl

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

**Additional Topics:** Equipment and Consumables, Localization and Text

### gui.impl.pub.context_menu_window.WindowImpl._onClosed

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.pub.context_menu_window.WindowImpl"
}

**Additional Topics:** Equipment and Consumables, Localization and Text

### gui.impl.pub.context_menu_window.WindowImpl._onDecoratorReady

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.pub.context_menu_window.WindowImpl"
}

**Additional Topics:** Equipment and Consumables, Localization and Text, Python API and Object Model

### gui.impl.pub.context_menu_window.WindowImpl._onDecoratorReleased

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.pub.context_menu_window.WindowImpl"
}

**Additional Topics:** Equipment and Consumables, Localization and Text, Python API and Object Model

### gui.impl.pub.context_menu_window.WindowImpl._onMinimize

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.pub.context_menu_window.WindowImpl"
}

**Additional Topics:** Equipment and Consumables, Localization and Text

### gui.impl.pub.context_menu_window.WindowImpl.area

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.impl.pub.context_menu_window.WindowImpl"
}

**Additional Topics:** Equipment and Consumables, Localization and Text

### gui.impl.pub.context_menu_window.WindowImpl.cascade

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.pub.context_menu_window.WindowImpl"
}

**Additional Topics:** Equipment and Consumables, Localization and Text

### gui.impl.pub.context_menu_window.WindowImpl.center

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.pub.context_menu_window.WindowImpl"
}

**Additional Topics:** Equipment and Consumables, Localization and Text

### gui.impl.pub.context_menu_window.WindowImpl.move

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.pub.context_menu_window.WindowImpl"
}

**Additional Topics:** Equipment and Consumables, Localization and Text

### gui.impl.pub.context_menu_window.WindowImpl.windowModel

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.impl.pub.context_menu_window.WindowImpl"
}

**Additional Topics:** Battle Modes and Scenarios, Equipment and Consumables, Localization and Text

### gui.impl.pub.context_menu_window.WindowView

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

### gui.impl.pub.context_menu_window.WindowView.viewModel

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.impl.pub.context_menu_window.WindowView"
}

### gui.impl.pub.context_menu_window._logger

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

**Additional Topics:** Equipment and Consumables, Localization and Text, Logging and Diagnostics

## Relationships

- gui.impl.pub.context_menu_window.ViewFlags - **INHERITS** -> shared_utils.CONST_CONTAINER (Runtime class __bases__)
- gui.impl.pub.context_menu_window.ViewFlags - **DECLARES_METHOD** -> gui.impl.pub.context_menu_window.ViewFlags.getViewType (Runtime class dictionary)
- gui.impl.pub.context_menu_window.ContextMenuContentModel - **INHERITS** -> frameworks.wulf.view.view_model.ViewModel (Runtime class __bases__)
- gui.impl.pub.context_menu_window.ContextMenuContentModel - **DECLARES_METHOD** -> gui.impl.pub.context_menu_window.ContextMenuContentModel.setSeparatorsCount (Runtime class dictionary)
- gui.impl.pub.context_menu_window.ContextMenuContentModel - **DECLARES_METHOD** -> gui.impl.pub.context_menu_window.ContextMenuContentModel.setItemsCount (Runtime class dictionary)
- gui.impl.pub.context_menu_window.ContextMenuContentModel - **DECLARES_METHOD** -> gui.impl.pub.context_menu_window.ContextMenuContentModel.getContextMenuListType (Runtime class dictionary)
- gui.impl.pub.context_menu_window.ContextMenuContentModel - **DECLARES_METHOD** -> gui.impl.pub.context_menu_window.ContextMenuContentModel.getItemsCount (Runtime class dictionary)
- gui.impl.pub.context_menu_window.ContextMenuContentModel - **DECLARES_METHOD** -> gui.impl.pub.context_menu_window.ContextMenuContentModel._initialize (Runtime class dictionary)
- gui.impl.pub.context_menu_window.ContextMenuContentModel - **DECLARES_METHOD** -> gui.impl.pub.context_menu_window.ContextMenuContentModel.getSeparatorsCount (Runtime class dictionary)
- gui.impl.pub.context_menu_window.ContextMenuContentModel - **DECLARES_PROPERTY** -> gui.impl.pub.context_menu_window.ContextMenuContentModel.contextMenuList (Runtime property descriptor)
- gui.impl.pub.context_menu_window - **IMPORTS** -> logging (Runtime module namespace reference)
- gui.impl.pub.context_menu_window.WindowView - **INHERITS** -> frameworks.wulf.view.view.View (Runtime class __bases__)
- gui.impl.pub.context_menu_window.WindowView - **DECLARES_PROPERTY** -> gui.impl.pub.context_menu_window.WindowView.viewModel (Runtime property descriptor)
- gui.impl.pub.context_menu_window.ContextMenuContent - **INHERITS** -> frameworks.wulf.view.view.View (Runtime class __bases__)
- gui.impl.pub.context_menu_window.ContextMenuContent - **DECLARES_PROPERTY** -> gui.impl.pub.context_menu_window.ContextMenuContent.isGameface (Runtime property descriptor)
- gui.impl.pub.context_menu_window.ContextMenuContent - **DECLARES_METHOD** -> gui.impl.pub.context_menu_window.ContextMenuContent._finalize (Runtime class dictionary)
- gui.impl.pub.context_menu_window.ContextMenuContent - **DECLARES_METHOD** -> gui.impl.pub.context_menu_window.ContextMenuContent._ContextMenuContent__onItemClicked (Runtime class dictionary)
- gui.impl.pub.context_menu_window.ContextMenuContent - **DECLARES_METHOD** -> gui.impl.pub.context_menu_window.ContextMenuContent._onLoading (Runtime class dictionary)
- gui.impl.pub.context_menu_window.ContextMenuContent - **DECLARES_METHOD** -> gui.impl.pub.context_menu_window.ContextMenuContent._addItem (Runtime class dictionary)
- gui.impl.pub.context_menu_window.ContextMenuContent - **DECLARES_PROPERTY** -> gui.impl.pub.context_menu_window.ContextMenuContent.viewModel (Runtime property descriptor)
- gui.impl.pub.context_menu_window.ContextMenuContent - **DECLARES_METHOD** -> gui.impl.pub.context_menu_window.ContextMenuContent._addSeparator (Runtime class dictionary)
- gui.impl.pub.context_menu_window.ContextMenuContent - **DECLARES_METHOD** -> gui.impl.pub.context_menu_window.ContextMenuContent._onAction (Runtime class dictionary)
- gui.impl.pub.context_menu_window.ContextMenuContent - **DECLARES_METHOD** -> gui.impl.pub.context_menu_window.ContextMenuContent._initItems (Runtime class dictionary)
- gui.impl.pub.context_menu_window.ContextMenuContent - **DECLARES_METHOD** -> gui.impl.pub.context_menu_window.ContextMenuContent._addSubItem (Runtime class dictionary)
- gui.impl.pub.context_menu_window.ContextMenuContent - **DECLARES_METHOD** -> gui.impl.pub.context_menu_window.ContextMenuContent._updateItem (Runtime class dictionary)
- gui.impl.pub.context_menu_window.ContextMenuSubItemModel - **INHERITS** -> frameworks.wulf.view.view_model.ViewModel (Runtime class __bases__)
- gui.impl.pub.context_menu_window.ContextMenuSubItemModel - **DECLARES_METHOD** -> gui.impl.pub.context_menu_window.ContextMenuSubItemModel.getIcon (Runtime class dictionary)
- gui.impl.pub.context_menu_window.ContextMenuSubItemModel - **DECLARES_METHOD** -> gui.impl.pub.context_menu_window.ContextMenuSubItemModel._initialize (Runtime class dictionary)
- gui.impl.pub.context_menu_window.ContextMenuSubItemModel - **DECLARES_METHOD** -> gui.impl.pub.context_menu_window.ContextMenuSubItemModel.getIsEnabled (Runtime class dictionary)
- gui.impl.pub.context_menu_window.ContextMenuSubItemModel - **DECLARES_METHOD** -> gui.impl.pub.context_menu_window.ContextMenuSubItemModel.setLabel (Runtime class dictionary)
- gui.impl.pub.context_menu_window.ContextMenuSubItemModel - **DECLARES_METHOD** -> gui.impl.pub.context_menu_window.ContextMenuSubItemModel.getId (Runtime class dictionary)
- gui.impl.pub.context_menu_window.ContextMenuSubItemModel - **DECLARES_METHOD** -> gui.impl.pub.context_menu_window.ContextMenuSubItemModel.setIsEnabled (Runtime class dictionary)
- gui.impl.pub.context_menu_window.ContextMenuSubItemModel - **DECLARES_METHOD** -> gui.impl.pub.context_menu_window.ContextMenuSubItemModel.getLabel (Runtime class dictionary)
- gui.impl.pub.context_menu_window.ContextMenuSubItemModel - **DECLARES_METHOD** -> gui.impl.pub.context_menu_window.ContextMenuSubItemModel.setId (Runtime class dictionary)
- gui.impl.pub.context_menu_window.ContextMenuSubItemModel - **DECLARES_METHOD** -> gui.impl.pub.context_menu_window.ContextMenuSubItemModel.setIcon (Runtime class dictionary)
- gui.impl.pub.context_menu_window.ContextMenuItemModel - **INHERITS** -> frameworks.wulf.view.view_model.ViewModel (Runtime class __bases__)
- gui.impl.pub.context_menu_window.ContextMenuItemModel - **DECLARES_METHOD** -> gui.impl.pub.context_menu_window.ContextMenuItemModel.getIsSeparator (Runtime class dictionary)
- gui.impl.pub.context_menu_window.ContextMenuItemModel - **DECLARES_METHOD** -> gui.impl.pub.context_menu_window.ContextMenuItemModel.setIsSeparator (Runtime class dictionary)
- gui.impl.pub.context_menu_window.ContextMenuItemModel - **DECLARES_METHOD** -> gui.impl.pub.context_menu_window.ContextMenuItemModel.setLabel (Runtime class dictionary)
- gui.impl.pub.context_menu_window.ContextMenuItemModel - **DECLARES_METHOD** -> gui.impl.pub.context_menu_window.ContextMenuItemModel.setIsEnabled (Runtime class dictionary)
- gui.impl.pub.context_menu_window.ContextMenuItemModel - **DECLARES_METHOD** -> gui.impl.pub.context_menu_window.ContextMenuItemModel.getLabel (Runtime class dictionary)
- gui.impl.pub.context_menu_window.ContextMenuItemModel - **DECLARES_METHOD** -> gui.impl.pub.context_menu_window.ContextMenuItemModel.getIcon (Runtime class dictionary)
- gui.impl.pub.context_menu_window.ContextMenuItemModel - **DECLARES_METHOD** -> gui.impl.pub.context_menu_window.ContextMenuItemModel._initialize (Runtime class dictionary)
- gui.impl.pub.context_menu_window.ContextMenuItemModel - **DECLARES_METHOD** -> gui.impl.pub.context_menu_window.ContextMenuItemModel.getIsEnabled (Runtime class dictionary)
- gui.impl.pub.context_menu_window.ContextMenuItemModel - **DECLARES_PROPERTY** -> gui.impl.pub.context_menu_window.ContextMenuItemModel.subItemsList (Runtime property descriptor)
- gui.impl.pub.context_menu_window.ContextMenuItemModel - **DECLARES_METHOD** -> gui.impl.pub.context_menu_window.ContextMenuItemModel.getId (Runtime class dictionary)
- gui.impl.pub.context_menu_window.ContextMenuItemModel - **DECLARES_METHOD** -> gui.impl.pub.context_menu_window.ContextMenuItemModel.setSubItemsCount (Runtime class dictionary)
- gui.impl.pub.context_menu_window.ContextMenuItemModel - **DECLARES_METHOD** -> gui.impl.pub.context_menu_window.ContextMenuItemModel.getSubItemsListType (Runtime class dictionary)
- gui.impl.pub.context_menu_window.ContextMenuItemModel - **DECLARES_METHOD** -> gui.impl.pub.context_menu_window.ContextMenuItemModel.setId (Runtime class dictionary)
- gui.impl.pub.context_menu_window.ContextMenuItemModel - **DECLARES_METHOD** -> gui.impl.pub.context_menu_window.ContextMenuItemModel.getSubItemsCount (Runtime class dictionary)
- gui.impl.pub.context_menu_window.ContextMenuItemModel - **DECLARES_METHOD** -> gui.impl.pub.context_menu_window.ContextMenuItemModel.setIcon (Runtime class dictionary)
- gui.impl.pub.context_menu_window.WindowFlags - **INHERITS** -> shared_utils.CONST_CONTAINER (Runtime class __bases__)
- gui.impl.pub.context_menu_window - **EXPOSES_RUNTIME_INSTANCE** -> BWLogging.BWLogger (Instance found in module global namespace)
- gui.impl.pub.context_menu_window.WindowImpl - **INHERITS** -> frameworks.wulf.windows_system.window.Window (Runtime class __bases__)
- gui.impl.pub.context_menu_window.WindowImpl - **DECLARES_METHOD** -> gui.impl.pub.context_menu_window.WindowImpl._onClosed (Runtime class dictionary)
- gui.impl.pub.context_menu_window.WindowImpl - **DECLARES_METHOD** -> gui.impl.pub.context_menu_window.WindowImpl._onMinimize (Runtime class dictionary)
- gui.impl.pub.context_menu_window.WindowImpl - **DECLARES_METHOD** -> gui.impl.pub.context_menu_window.WindowImpl.center (Runtime class dictionary)
- gui.impl.pub.context_menu_window.WindowImpl - **DECLARES_PROPERTY** -> gui.impl.pub.context_menu_window.WindowImpl.area (Runtime property descriptor)
- gui.impl.pub.context_menu_window.WindowImpl - **DECLARES_METHOD** -> gui.impl.pub.context_menu_window.WindowImpl.move (Runtime class dictionary)
- gui.impl.pub.context_menu_window.WindowImpl - **DECLARES_METHOD** -> gui.impl.pub.context_menu_window.WindowImpl.cascade (Runtime class dictionary)
- gui.impl.pub.context_menu_window.WindowImpl - **DECLARES_METHOD** -> gui.impl.pub.context_menu_window.WindowImpl._onDecoratorReleased (Runtime class dictionary)
- gui.impl.pub.context_menu_window.WindowImpl - **DECLARES_PROPERTY** -> gui.impl.pub.context_menu_window.WindowImpl.windowModel (Runtime property descriptor)
- gui.impl.pub.context_menu_window.WindowImpl - **DECLARES_METHOD** -> gui.impl.pub.context_menu_window.WindowImpl._onDecoratorReady (Runtime class dictionary)
- gui.impl.pub.context_menu_window - **IMPORTS** -> typing (Runtime module namespace reference)
- gui.impl.pub.context_menu_window.ViewSettings - **INHERITS** -> py2to3.patched_typing.Generic (Runtime class __bases__)
- gui.impl.pub.context_menu_window.ViewSettings - **DECLARES_PROPERTY** -> gui.impl.pub.context_menu_window.ViewSettings.sharedLayoutID (Runtime property descriptor)
- gui.impl.pub.context_menu_window.ViewSettings - **DECLARES_PROPERTY** -> gui.impl.pub.context_menu_window.ViewSettings.layoutID (Runtime property descriptor)
- gui.impl.pub.context_menu_window.ViewSettings - **DECLARES_METHOD** -> gui.impl.pub.context_menu_window.ViewSettings.clear (Runtime class dictionary)
- gui.impl.pub.context_menu_window.ViewSettings - **DECLARES_PROPERTY** -> gui.impl.pub.context_menu_window.ViewSettings.flags (Runtime property descriptor)
- gui.impl.pub.context_menu_window.ViewSettings - **DECLARES_PROPERTY** -> gui.impl.pub.context_menu_window.ViewSettings.proxy (Runtime property descriptor)
- gui.impl.pub.context_menu_window.ViewSettings - **DECLARES_PROPERTY** -> gui.impl.pub.context_menu_window.ViewSettings.model (Runtime property descriptor)
- gui.impl.pub.context_menu_window.ContextMenuWindow - **INHERITS** -> gui.impl.pub.window_impl.WindowImpl (Runtime class __bases__)
- gui.impl.pub.context_menu_window.View - **INHERITS** -> frameworks.wulf.py_object_binder.PyObjectEntity (Runtime class __bases__)
- gui.impl.pub.context_menu_window.View - **INHERITS** -> py2to3.patched_typing.Generic (Runtime class __bases__)
- gui.impl.pub.context_menu_window.View - **DECLARES_PROPERTY** -> gui.impl.pub.context_menu_window.View.sharedLayoutID (Runtime property descriptor)
- gui.impl.pub.context_menu_window.View - **DECLARES_PROPERTY** -> gui.impl.pub.context_menu_window.View.layoutID (Runtime property descriptor)
- gui.impl.pub.context_menu_window.View - **DECLARES_PROPERTY** -> gui.impl.pub.context_menu_window.View.layer (Runtime property descriptor)
- gui.impl.pub.context_menu_window.View - **DECLARES_PROPERTY** -> gui.impl.pub.context_menu_window.View.uniqueID (Runtime property descriptor)
- gui.impl.pub.context_menu_window.View - **DECLARES_METHOD** -> gui.impl.pub.context_menu_window.View.getParentWindow (Runtime class dictionary)
- gui.impl.pub.context_menu_window.View - **DECLARES_METHOD** -> gui.impl.pub.context_menu_window.View._cViewStatusChanged (Runtime class dictionary)
- gui.impl.pub.context_menu_window.View - **DECLARES_METHOD** -> gui.impl.pub.context_menu_window.View.createPopOver (Runtime class dictionary)
- gui.impl.pub.context_menu_window.View - **DECLARES_METHOD** -> gui.impl.pub.context_menu_window.View.addChild (Runtime class dictionary)
- gui.impl.pub.context_menu_window.View - **DECLARES_METHOD** -> gui.impl.pub.context_menu_window.View._cInit (Runtime class dictionary)
- gui.impl.pub.context_menu_window.View - **DECLARES_METHOD** -> gui.impl.pub.context_menu_window.View.getWindow (Runtime class dictionary)
- gui.impl.pub.context_menu_window.View - **DECLARES_METHOD** -> gui.impl.pub.context_menu_window.View.getChildView (Runtime class dictionary)
- gui.impl.pub.context_menu_window.View - **DECLARES_METHOD** -> gui.impl.pub.context_menu_window.View._swapShowingStates (Runtime class dictionary)
- gui.impl.pub.context_menu_window.View - **DECLARES_METHOD** -> gui.impl.pub.context_menu_window.View._cFini (Runtime class dictionary)
- gui.impl.pub.context_menu_window.View - **DECLARES_PROPERTY** -> gui.impl.pub.context_menu_window.View.viewFlags (Runtime property descriptor)
- gui.impl.pub.context_menu_window.View - **DECLARES_METHOD** -> gui.impl.pub.context_menu_window.View.hide (Runtime class dictionary)
- gui.impl.pub.context_menu_window.View - **DECLARES_PROPERTY** -> gui.impl.pub.context_menu_window.View.showingStatus (Runtime property descriptor)
- gui.impl.pub.context_menu_window.View - **DECLARES_METHOD** -> gui.impl.pub.context_menu_window.View.createToolTip (Runtime class dictionary)
- gui.impl.pub.context_menu_window.View - **DECLARES_METHOD** -> gui.impl.pub.context_menu_window.View.show (Runtime class dictionary)
- gui.impl.pub.context_menu_window.View - **DECLARES_METHOD** -> gui.impl.pub.context_menu_window.View._cReady (Runtime class dictionary)
- gui.impl.pub.context_menu_window.View - **DECLARES_METHOD** -> gui.impl.pub.context_menu_window.View._onHidden (Runtime class dictionary)
- gui.impl.pub.context_menu_window.View - **DECLARES_METHOD** -> gui.impl.pub.context_menu_window.View.load (Runtime class dictionary)
- gui.impl.pub.context_menu_window.View - **DECLARES_METHOD** -> gui.impl.pub.context_menu_window.View._onReady (Runtime class dictionary)
- gui.impl.pub.context_menu_window.View - **DECLARES_PROPERTY** -> gui.impl.pub.context_menu_window.View.soundManager (Runtime property descriptor)
- gui.impl.pub.context_menu_window.View - **DECLARES_METHOD** -> gui.impl.pub.context_menu_window.View.getChild (Runtime class dictionary)
- gui.impl.pub.context_menu_window.View - **DECLARES_METHOD** -> gui.impl.pub.context_menu_window.View._onShown (Runtime class dictionary)
- gui.impl.pub.context_menu_window.View - **DECLARES_METHOD** -> gui.impl.pub.context_menu_window.View.destroy (Runtime class dictionary)
- gui.impl.pub.context_menu_window.View - **DECLARES_METHOD** -> gui.impl.pub.context_menu_window.View._onLoaded (Runtime class dictionary)
- gui.impl.pub.context_menu_window.View - **DECLARES_METHOD** -> gui.impl.pub.context_menu_window.View._swapStates (Runtime class dictionary)
- gui.impl.pub.context_menu_window.View - **DECLARES_METHOD** -> gui.impl.pub.context_menu_window.View._finalize (Runtime class dictionary)
- gui.impl.pub.context_menu_window.View - **DECLARES_METHOD** -> gui.impl.pub.context_menu_window.View._onFocus (Runtime class dictionary)
- gui.impl.pub.context_menu_window.View - **DECLARES_PROPERTY** -> gui.impl.pub.context_menu_window.View.isFocused (Runtime property descriptor)
- gui.impl.pub.context_menu_window.View - **DECLARES_PROPERTY** -> gui.impl.pub.context_menu_window.View.viewStatus (Runtime property descriptor)
- gui.impl.pub.context_menu_window.View - **DECLARES_METHOD** -> gui.impl.pub.context_menu_window.View.getParentView (Runtime class dictionary)
- gui.impl.pub.context_menu_window.View - **DECLARES_METHOD** -> gui.impl.pub.context_menu_window.View.createContextMenu (Runtime class dictionary)
- gui.impl.pub.context_menu_window.View - **DECLARES_METHOD** -> gui.impl.pub.context_menu_window.View.canBeClosed (Runtime class dictionary)
- gui.impl.pub.context_menu_window.View - **DECLARES_METHOD** -> gui.impl.pub.context_menu_window.View.destroyWindow (Runtime class dictionary)
- gui.impl.pub.context_menu_window.View - **DECLARES_METHOD** -> gui.impl.pub.context_menu_window.View.setChildView (Runtime class dictionary)
- gui.impl.pub.context_menu_window.View - **DECLARES_METHOD** -> gui.impl.pub.context_menu_window.View.getViewModel (Runtime class dictionary)
- gui.impl.pub.context_menu_window.View - **DECLARES_METHOD** -> gui.impl.pub.context_menu_window.View._onLoading (Runtime class dictionary)
- gui.impl.pub.context_menu_window.View - **DECLARES_METHOD** -> gui.impl.pub.context_menu_window.View._initialize (Runtime class dictionary)
- gui.impl.pub.context_menu_window.View - **DECLARES_METHOD** -> gui.impl.pub.context_menu_window.View._cFocusChanged (Runtime class dictionary)
- gui.impl.pub.context_menu_window.View - **DECLARES_METHOD** -> gui.impl.pub.context_menu_window.View.removeChild (Runtime class dictionary)
- gui.impl.pub.context_menu_window.View - **DECLARES_METHOD** -> gui.impl.pub.context_menu_window.View._cOnViewEventReceived (Runtime class dictionary)
- gui.impl.pub.context_menu_window.View - **DECLARES_METHOD** -> gui.impl.pub.context_menu_window.View._cShowingStatusChanged (Runtime class dictionary)
- gui.impl.pub.context_menu_window.View - **DECLARES_METHOD** -> gui.impl.pub.context_menu_window.View.checkViewFlags (Runtime class dictionary)