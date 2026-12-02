# frameworks.wulf.windows_system.window

- **Source:** REPL
- **Source Status:** CONFIRMED
- **Topic:** Equipment and Consumables
- **Identifier:** REPL://module/frameworks.wulf.windows_system.window
- **Objects:** 169
- **Updated:** 2026-12-02 10:58:59

## Objects

### frameworks.wulf.windows_system.window

- Type: module
- Evidence Levels: CONFIRMED

**Representation:**

scripts/client/frameworks/wulf/windows_system/window.pyc

**Attributes and Metadata (JSON):**

{
  "attribute_count": 25, 
  "attribute_names": [
    "Event", 
    "NO_WINDOW_OWNER", 
    "PyObjectEntity", 
    "PyObjectWindow", 
    "PyObjectWindowSettings", 
    "ShowingStatus", 
    "SoftException", 
    "View", 
    "ViewStatus", 
    "Window", 
    "WindowFlags", 
    "WindowSettings", 
    "WindowStatus", 
    "_logger", 
    "absolute_import", 
    "getObject", 
    "getProxy", 
    "logging", 
    "typing"
  ]
}

**Additional Topics:** Platform and System Integration, User Interface

### frameworks.wulf.windows_system.window.NO_WINDOW_OWNER

- Type: constant
- Evidence Levels: CONFIRMED

**Representation:**

0

**Attributes and Metadata (JSON):**

{
  "value_type": "__builtin__.int"
}

**Additional Topics:** Platform and System Integration, User Interface

### frameworks.wulf.windows_system.window.PyObjectEntity

- Type: class
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "attribute_count": 12, 
  "attribute_names": [
    "_PyObjectEntity__cppObject", 
    "_bind", 
    "_unbind", 
    "bind", 
    "isBound", 
    "proxy", 
    "unbind"
  ], 
  "bases": [
    "__builtin__.object"
  ]
}

**Additional Topics:** Platform and System Integration, BigWorld Engine, Entities and Components, User Interface

### frameworks.wulf.windows_system.window.PyObjectEntity._bind

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, cppObject)

**Attributes and Metadata (JSON):**

{
  "owner_class": "frameworks.wulf.windows_system.window.PyObjectEntity"
}

**Additional Topics:** Platform and System Integration, BigWorld Engine, Entities and Components, User Interface

### frameworks.wulf.windows_system.window.PyObjectEntity._unbind

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "frameworks.wulf.windows_system.window.PyObjectEntity"
}

**Additional Topics:** Platform and System Integration, BigWorld Engine, Entities and Components, User Interface

### frameworks.wulf.windows_system.window.PyObjectEntity.bind

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, cppObject)

**Attributes and Metadata (JSON):**

{
  "owner_class": "frameworks.wulf.windows_system.window.PyObjectEntity"
}

**Additional Topics:** Platform and System Integration, BigWorld Engine, Entities and Components, User Interface

### frameworks.wulf.windows_system.window.PyObjectEntity.isBound

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "frameworks.wulf.windows_system.window.PyObjectEntity"
}

**Additional Topics:** Platform and System Integration, BigWorld Engine, Entities and Components, User Interface

### frameworks.wulf.windows_system.window.PyObjectEntity.proxy

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "frameworks.wulf.windows_system.window.PyObjectEntity"
}

**Additional Topics:** Platform and System Integration, BigWorld Engine, Entities and Components, User Interface

### frameworks.wulf.windows_system.window.PyObjectEntity.unbind

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "frameworks.wulf.windows_system.window.PyObjectEntity"
}

**Additional Topics:** Platform and System Integration, BigWorld Engine, Entities and Components, User Interface

### frameworks.wulf.windows_system.window.PyObjectWindow

- Type: class
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "attribute_count": 29, 
  "attribute_names": [
    "areaID", 
    "calculateGlobalPosition", 
    "checkWindowFlags", 
    "content", 
    "decorator", 
    "destroy", 
    "hide", 
    "isHidden", 
    "isModal", 
    "layer", 
    "load", 
    "parent", 
    "reload", 
    "resetLayer", 
    "setContent", 
    "setDecorator", 
    "setLayer", 
    "setParent", 
    "show", 
    "tryFocus", 
    "uniqueID", 
    "windowFlags", 
    "windowPosition", 
    "windowSize", 
    "windowStatus"
  ], 
  "bases": [
    "_wulf.PyObjectEntity"
  ]
}

**Additional Topics:** Platform and System Integration, User Interface

### frameworks.wulf.windows_system.window.PyObjectWindow.areaID

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "frameworks.wulf.windows_system.window.PyObjectWindow"
}

**Additional Topics:** Platform and System Integration, User Interface

### frameworks.wulf.windows_system.window.PyObjectWindow.calculateGlobalPosition

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "frameworks.wulf.windows_system.window.PyObjectWindow"
}

**Additional Topics:** Platform and System Integration, User Interface

### frameworks.wulf.windows_system.window.PyObjectWindow.checkWindowFlags

- Type: method
- Evidence Levels: CONFIRMED

**Documentation:**

checkWindowFlags(self: _wulf.PyObjectWindow, arg0: int) -> bool

**Attributes and Metadata (JSON):**

{
  "owner_class": "frameworks.wulf.windows_system.window.PyObjectWindow"
}

**Additional Topics:** Platform and System Integration, User Interface

### frameworks.wulf.windows_system.window.PyObjectWindow.content

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "frameworks.wulf.windows_system.window.PyObjectWindow"
}

**Additional Topics:** Platform and System Integration, User Interface

### frameworks.wulf.windows_system.window.PyObjectWindow.decorator

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "frameworks.wulf.windows_system.window.PyObjectWindow"
}

**Additional Topics:** Platform and System Integration, User Interface, Python API and Object Model

### frameworks.wulf.windows_system.window.PyObjectWindow.destroy

- Type: method
- Evidence Levels: CONFIRMED

**Documentation:**

destroy(self: _wulf.PyObjectWindow) -> None

**Attributes and Metadata (JSON):**

{
  "owner_class": "frameworks.wulf.windows_system.window.PyObjectWindow"
}

**Additional Topics:** Platform and System Integration, Damage and Destruction, User Interface

### frameworks.wulf.windows_system.window.PyObjectWindow.hide

- Type: method
- Evidence Levels: CONFIRMED

**Documentation:**

hide(self: _wulf.PyObjectWindow, arg0: bool) -> None

**Attributes and Metadata (JSON):**

{
  "owner_class": "frameworks.wulf.windows_system.window.PyObjectWindow"
}

**Additional Topics:** Platform and System Integration, User Interface

### frameworks.wulf.windows_system.window.PyObjectWindow.isHidden

- Type: method
- Evidence Levels: CONFIRMED

**Documentation:**

isHidden(self: _wulf.PyObjectWindow) -> bool

**Attributes and Metadata (JSON):**

{
  "owner_class": "frameworks.wulf.windows_system.window.PyObjectWindow"
}

**Additional Topics:** Platform and System Integration, User Interface

### frameworks.wulf.windows_system.window.PyObjectWindow.isModal

- Type: method
- Evidence Levels: CONFIRMED

**Documentation:**

isModal(self: _wulf.PyObjectWindow) -> bool

**Attributes and Metadata (JSON):**

{
  "owner_class": "frameworks.wulf.windows_system.window.PyObjectWindow"
}

**Additional Topics:** Platform and System Integration, User Interface

### frameworks.wulf.windows_system.window.PyObjectWindow.layer

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "frameworks.wulf.windows_system.window.PyObjectWindow"
}

**Additional Topics:** Platform and System Integration, User Interface

### frameworks.wulf.windows_system.window.PyObjectWindow.load

- Type: method
- Evidence Levels: CONFIRMED

**Documentation:**

load(self: _wulf.PyObjectWindow) -> None

**Attributes and Metadata (JSON):**

{
  "owner_class": "frameworks.wulf.windows_system.window.PyObjectWindow"
}

**Additional Topics:** Platform and System Integration, User Interface

### frameworks.wulf.windows_system.window.PyObjectWindow.parent

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "frameworks.wulf.windows_system.window.PyObjectWindow"
}

**Additional Topics:** Platform and System Integration, User Interface

### frameworks.wulf.windows_system.window.PyObjectWindow.reload

- Type: method
- Evidence Levels: CONFIRMED

**Documentation:**

reload(self: _wulf.PyObjectWindow) -> None

**Attributes and Metadata (JSON):**

{
  "owner_class": "frameworks.wulf.windows_system.window.PyObjectWindow"
}

**Additional Topics:** Platform and System Integration, User Interface

### frameworks.wulf.windows_system.window.PyObjectWindow.resetLayer

- Type: method
- Evidence Levels: CONFIRMED

**Documentation:**

resetLayer(self: _wulf.PyObjectWindow) -> None

**Attributes and Metadata (JSON):**

{
  "owner_class": "frameworks.wulf.windows_system.window.PyObjectWindow"
}

**Additional Topics:** Platform and System Integration, User Interface

### frameworks.wulf.windows_system.window.PyObjectWindow.setContent

- Type: method
- Evidence Levels: CONFIRMED

**Documentation:**

setContent(self: _wulf.PyObjectWindow, arg0: _wulf.PyObjectView) -> None

**Attributes and Metadata (JSON):**

{
  "owner_class": "frameworks.wulf.windows_system.window.PyObjectWindow"
}

**Additional Topics:** User Interface, Platform and System Integration

### frameworks.wulf.windows_system.window.PyObjectWindow.setDecorator

- Type: method
- Evidence Levels: CONFIRMED

**Documentation:**

setDecorator(self: _wulf.PyObjectWindow, arg0: _wulf.PyObjectView) -> None

**Attributes and Metadata (JSON):**

{
  "owner_class": "frameworks.wulf.windows_system.window.PyObjectWindow"
}

**Additional Topics:** User Interface, Platform and System Integration, Python API and Object Model

### frameworks.wulf.windows_system.window.PyObjectWindow.setLayer

- Type: method
- Evidence Levels: CONFIRMED

**Documentation:**

setLayer(self: _wulf.PyObjectWindow, arg0: int) -> None

**Attributes and Metadata (JSON):**

{
  "owner_class": "frameworks.wulf.windows_system.window.PyObjectWindow"
}

**Additional Topics:** Platform and System Integration, User Interface

### frameworks.wulf.windows_system.window.PyObjectWindow.setParent

- Type: method
- Evidence Levels: CONFIRMED

**Documentation:**

setParent(self: _wulf.PyObjectWindow, arg0: _wulf.PyObjectWindow) -> None

**Attributes and Metadata (JSON):**

{
  "owner_class": "frameworks.wulf.windows_system.window.PyObjectWindow"
}

**Additional Topics:** Platform and System Integration, User Interface

### frameworks.wulf.windows_system.window.PyObjectWindow.show

- Type: method
- Evidence Levels: CONFIRMED

**Documentation:**

show(self: _wulf.PyObjectWindow, arg0: bool) -> None

**Attributes and Metadata (JSON):**

{
  "owner_class": "frameworks.wulf.windows_system.window.PyObjectWindow"
}

**Additional Topics:** Platform and System Integration, User Interface

### frameworks.wulf.windows_system.window.PyObjectWindow.tryFocus

- Type: method
- Evidence Levels: CONFIRMED

**Documentation:**

tryFocus(self: _wulf.PyObjectWindow) -> None

**Attributes and Metadata (JSON):**

{
  "owner_class": "frameworks.wulf.windows_system.window.PyObjectWindow"
}

**Additional Topics:** Platform and System Integration, User Interface

### frameworks.wulf.windows_system.window.PyObjectWindow.uniqueID

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "frameworks.wulf.windows_system.window.PyObjectWindow"
}

**Additional Topics:** Platform and System Integration, User Interface

### frameworks.wulf.windows_system.window.PyObjectWindow.windowFlags

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "frameworks.wulf.windows_system.window.PyObjectWindow"
}

**Additional Topics:** Platform and System Integration, User Interface

### frameworks.wulf.windows_system.window.PyObjectWindow.windowPosition

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "frameworks.wulf.windows_system.window.PyObjectWindow"
}

**Additional Topics:** Platform and System Integration, User Interface

### frameworks.wulf.windows_system.window.PyObjectWindow.windowSize

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "frameworks.wulf.windows_system.window.PyObjectWindow"
}

**Additional Topics:** Platform and System Integration, User Interface

### frameworks.wulf.windows_system.window.PyObjectWindow.windowStatus

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "frameworks.wulf.windows_system.window.PyObjectWindow"
}

**Additional Topics:** Platform and System Integration, User Interface

### frameworks.wulf.windows_system.window.PyObjectWindowSettings

- Type: class
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "attribute_count": 12, 
  "attribute_names": [
    "areaID", 
    "content", 
    "decorator", 
    "flags", 
    "layer", 
    "name", 
    "ownerViewID", 
    "parent"
  ], 
  "bases": [
    "pybind11_builtins.pybind11_object"
  ]
}

**Additional Topics:** Platform and System Integration, User Interface, Resources and Configuration, XML and Game Configuration

### frameworks.wulf.windows_system.window.PyObjectWindowSettings.areaID

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": true, 
  "owner_class": "frameworks.wulf.windows_system.window.PyObjectWindowSettings"
}

**Additional Topics:** Platform and System Integration, User Interface, Resources and Configuration, XML and Game Configuration

### frameworks.wulf.windows_system.window.PyObjectWindowSettings.content

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": true, 
  "owner_class": "frameworks.wulf.windows_system.window.PyObjectWindowSettings"
}

**Additional Topics:** Platform and System Integration, User Interface, Resources and Configuration, XML and Game Configuration

### frameworks.wulf.windows_system.window.PyObjectWindowSettings.decorator

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": true, 
  "owner_class": "frameworks.wulf.windows_system.window.PyObjectWindowSettings"
}

**Additional Topics:** Platform and System Integration, User Interface, Python API and Object Model, Resources and Configuration

### frameworks.wulf.windows_system.window.PyObjectWindowSettings.flags

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": true, 
  "owner_class": "frameworks.wulf.windows_system.window.PyObjectWindowSettings"
}

**Additional Topics:** Platform and System Integration, User Interface, Resources and Configuration, XML and Game Configuration

### frameworks.wulf.windows_system.window.PyObjectWindowSettings.layer

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": true, 
  "owner_class": "frameworks.wulf.windows_system.window.PyObjectWindowSettings"
}

**Additional Topics:** Platform and System Integration, User Interface, Resources and Configuration, XML and Game Configuration

### frameworks.wulf.windows_system.window.PyObjectWindowSettings.name

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": true, 
  "owner_class": "frameworks.wulf.windows_system.window.PyObjectWindowSettings"
}

**Additional Topics:** Platform and System Integration, User Interface, Resources and Configuration, XML and Game Configuration

### frameworks.wulf.windows_system.window.PyObjectWindowSettings.ownerViewID

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": true, 
  "owner_class": "frameworks.wulf.windows_system.window.PyObjectWindowSettings"
}

**Additional Topics:** User Interface, Platform and System Integration, Resources and Configuration, XML and Game Configuration

### frameworks.wulf.windows_system.window.PyObjectWindowSettings.parent

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": true, 
  "owner_class": "frameworks.wulf.windows_system.window.PyObjectWindowSettings"
}

**Additional Topics:** Platform and System Integration, User Interface, Resources and Configuration, XML and Game Configuration

### frameworks.wulf.windows_system.window.ShowingStatus

- Type: class
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "attribute_count": 15, 
  "attribute_names": [
    "HIDDEN", 
    "HIDING", 
    "SHOWING", 
    "SHOWN", 
    "_member_map_", 
    "_member_names_", 
    "_member_type_", 
    "_value2member_map_"
  ], 
  "bases": [
    "enum.Enum"
  ]
}

**Additional Topics:** Platform and System Integration, User Interface

### frameworks.wulf.windows_system.window.ShowingStatus._member_type_

- Type: method
- Evidence Levels: CONFIRMED

**Documentation:**

The most base type

**Attributes and Metadata (JSON):**

{
  "owner_class": "frameworks.wulf.windows_system.window.ShowingStatus"
}

**Additional Topics:** Platform and System Integration, User Interface

### frameworks.wulf.windows_system.window.SoftException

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

**Additional Topics:** Platform and System Integration, User Interface, Logging and Diagnostics

### frameworks.wulf.windows_system.window.View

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

**Additional Topics:** User Interface, Platform and System Integration

### frameworks.wulf.windows_system.window.View._cFini

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "frameworks.wulf.windows_system.window.View"
}

**Additional Topics:** User Interface, Platform and System Integration

### frameworks.wulf.windows_system.window.View._cFocusChanged

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, focused)

**Attributes and Metadata (JSON):**

{
  "owner_class": "frameworks.wulf.windows_system.window.View"
}

**Additional Topics:** User Interface, Platform and System Integration

### frameworks.wulf.windows_system.window.View._cInit

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "frameworks.wulf.windows_system.window.View"
}

**Additional Topics:** User Interface, Platform and System Integration

### frameworks.wulf.windows_system.window.View._cOnViewEventReceived

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, cppObject)

**Attributes and Metadata (JSON):**

{
  "owner_class": "frameworks.wulf.windows_system.window.View"
}

**Additional Topics:** User Interface, Platform and System Integration, Events and Handlers

### frameworks.wulf.windows_system.window.View._cReady

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "frameworks.wulf.windows_system.window.View"
}

**Additional Topics:** User Interface, Platform and System Integration

### frameworks.wulf.windows_system.window.View._cShowingStatusChanged

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, oldStatus, newStatus)

**Attributes and Metadata (JSON):**

{
  "owner_class": "frameworks.wulf.windows_system.window.View"
}

**Additional Topics:** User Interface, Platform and System Integration

### frameworks.wulf.windows_system.window.View._cViewStatusChanged

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, oldStatus, newStatus)

**Attributes and Metadata (JSON):**

{
  "owner_class": "frameworks.wulf.windows_system.window.View"
}

**Additional Topics:** User Interface, Platform and System Integration

### frameworks.wulf.windows_system.window.View._finalize

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "frameworks.wulf.windows_system.window.View"
}

**Additional Topics:** User Interface, Platform and System Integration

### frameworks.wulf.windows_system.window.View._initialize

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, *args, **kwargs)

**Attributes and Metadata (JSON):**

{
  "owner_class": "frameworks.wulf.windows_system.window.View"
}

**Additional Topics:** User Interface, Platform and System Integration

### frameworks.wulf.windows_system.window.View._onFocus

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, focused)

**Attributes and Metadata (JSON):**

{
  "owner_class": "frameworks.wulf.windows_system.window.View"
}

**Additional Topics:** User Interface, Platform and System Integration

### frameworks.wulf.windows_system.window.View._onHidden

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "frameworks.wulf.windows_system.window.View"
}

**Additional Topics:** User Interface, Platform and System Integration

### frameworks.wulf.windows_system.window.View._onLoaded

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, *args, **kwargs)

**Attributes and Metadata (JSON):**

{
  "owner_class": "frameworks.wulf.windows_system.window.View"
}

**Additional Topics:** User Interface, Platform and System Integration

### frameworks.wulf.windows_system.window.View._onLoading

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, *args, **kwargs)

**Attributes and Metadata (JSON):**

{
  "owner_class": "frameworks.wulf.windows_system.window.View"
}

**Additional Topics:** User Interface, Platform and System Integration

### frameworks.wulf.windows_system.window.View._onReady

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "frameworks.wulf.windows_system.window.View"
}

**Additional Topics:** User Interface, Platform and System Integration

### frameworks.wulf.windows_system.window.View._onShown

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "frameworks.wulf.windows_system.window.View"
}

**Additional Topics:** User Interface, Platform and System Integration

### frameworks.wulf.windows_system.window.View._swapShowingStates

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, oldStatus, newStatus)

**Attributes and Metadata (JSON):**

{
  "owner_class": "frameworks.wulf.windows_system.window.View"
}

**Additional Topics:** User Interface, Platform and System Integration

### frameworks.wulf.windows_system.window.View._swapStates

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, oldStatus, newStatus)

**Attributes and Metadata (JSON):**

{
  "owner_class": "frameworks.wulf.windows_system.window.View"
}

**Additional Topics:** User Interface, Platform and System Integration

### frameworks.wulf.windows_system.window.View.addChild

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "frameworks.wulf.windows_system.window.View"
}

**Additional Topics:** User Interface, Platform and System Integration

### frameworks.wulf.windows_system.window.View.canBeClosed

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "frameworks.wulf.windows_system.window.View"
}

**Additional Topics:** User Interface, Platform and System Integration

### frameworks.wulf.windows_system.window.View.checkViewFlags

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, flags)

**Attributes and Metadata (JSON):**

{
  "owner_class": "frameworks.wulf.windows_system.window.View"
}

**Additional Topics:** User Interface, Platform and System Integration

### frameworks.wulf.windows_system.window.View.createContextMenu

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, event)

**Attributes and Metadata (JSON):**

{
  "owner_class": "frameworks.wulf.windows_system.window.View"
}

**Additional Topics:** User Interface, Platform and System Integration, Localization and Text

### frameworks.wulf.windows_system.window.View.createPopOver

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, event)

**Attributes and Metadata (JSON):**

{
  "owner_class": "frameworks.wulf.windows_system.window.View"
}

**Additional Topics:** User Interface, Platform and System Integration

### frameworks.wulf.windows_system.window.View.createToolTip

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, event)

**Attributes and Metadata (JSON):**

{
  "owner_class": "frameworks.wulf.windows_system.window.View"
}

**Additional Topics:** User Interface, Platform and System Integration

### frameworks.wulf.windows_system.window.View.destroy

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "frameworks.wulf.windows_system.window.View"
}

**Additional Topics:** User Interface, Platform and System Integration, Damage and Destruction

### frameworks.wulf.windows_system.window.View.destroyWindow

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "frameworks.wulf.windows_system.window.View"
}

**Additional Topics:** User Interface, Platform and System Integration, Damage and Destruction

### frameworks.wulf.windows_system.window.View.getChild

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, childId)

**Attributes and Metadata (JSON):**

{
  "owner_class": "frameworks.wulf.windows_system.window.View"
}

**Additional Topics:** User Interface, Platform and System Integration

### frameworks.wulf.windows_system.window.View.getChildView

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, resourceID)

**Attributes and Metadata (JSON):**

{
  "owner_class": "frameworks.wulf.windows_system.window.View"
}

**Additional Topics:** User Interface, Platform and System Integration

### frameworks.wulf.windows_system.window.View.getParentView

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "frameworks.wulf.windows_system.window.View"
}

**Additional Topics:** User Interface, Platform and System Integration

### frameworks.wulf.windows_system.window.View.getParentWindow

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "frameworks.wulf.windows_system.window.View"
}

**Additional Topics:** User Interface, Platform and System Integration

### frameworks.wulf.windows_system.window.View.getViewModel

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "frameworks.wulf.windows_system.window.View"
}

**Additional Topics:** User Interface, Platform and System Integration, Battle Modes and Scenarios

### frameworks.wulf.windows_system.window.View.getWindow

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "frameworks.wulf.windows_system.window.View"
}

**Additional Topics:** User Interface, Platform and System Integration

### frameworks.wulf.windows_system.window.View.hide

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "frameworks.wulf.windows_system.window.View"
}

**Additional Topics:** User Interface, Platform and System Integration

### frameworks.wulf.windows_system.window.View.isFocused

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "frameworks.wulf.windows_system.window.View"
}

**Additional Topics:** User Interface, Platform and System Integration

### frameworks.wulf.windows_system.window.View.layer

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "frameworks.wulf.windows_system.window.View"
}

**Additional Topics:** User Interface, Platform and System Integration

### frameworks.wulf.windows_system.window.View.layoutID

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "frameworks.wulf.windows_system.window.View"
}

**Additional Topics:** User Interface, Platform and System Integration

### frameworks.wulf.windows_system.window.View.load

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "frameworks.wulf.windows_system.window.View"
}

**Additional Topics:** User Interface, Platform and System Integration

### frameworks.wulf.windows_system.window.View.removeChild

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "frameworks.wulf.windows_system.window.View"
}

**Additional Topics:** User Interface, Platform and System Integration

### frameworks.wulf.windows_system.window.View.setChildView

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "frameworks.wulf.windows_system.window.View"
}

**Additional Topics:** User Interface, Platform and System Integration

### frameworks.wulf.windows_system.window.View.sharedLayoutID

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "frameworks.wulf.windows_system.window.View"
}

**Additional Topics:** User Interface, Platform and System Integration

### frameworks.wulf.windows_system.window.View.show

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "frameworks.wulf.windows_system.window.View"
}

**Additional Topics:** User Interface, Platform and System Integration

### frameworks.wulf.windows_system.window.View.showingStatus

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "frameworks.wulf.windows_system.window.View"
}

**Additional Topics:** User Interface, Platform and System Integration

### frameworks.wulf.windows_system.window.View.soundManager

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "frameworks.wulf.windows_system.window.View"
}

**Additional Topics:** Sound and Audio, User Interface, Platform and System Integration

### frameworks.wulf.windows_system.window.View.uniqueID

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "frameworks.wulf.windows_system.window.View"
}

**Additional Topics:** User Interface, Platform and System Integration

### frameworks.wulf.windows_system.window.View.viewFlags

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "frameworks.wulf.windows_system.window.View"
}

**Additional Topics:** User Interface, Platform and System Integration

### frameworks.wulf.windows_system.window.View.viewStatus

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "frameworks.wulf.windows_system.window.View"
}

**Additional Topics:** User Interface, Platform and System Integration

### frameworks.wulf.windows_system.window.ViewStatus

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

**Additional Topics:** User Interface, Platform and System Integration

### frameworks.wulf.windows_system.window.Window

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

**Additional Topics:** Platform and System Integration, User Interface

### frameworks.wulf.windows_system.window.Window._Window__attachToContent

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "frameworks.wulf.windows_system.window.Window"
}

**Additional Topics:** Platform and System Integration, User Interface

### frameworks.wulf.windows_system.window.Window._Window__attachToDecorator

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "frameworks.wulf.windows_system.window.Window"
}

**Additional Topics:** Platform and System Integration, User Interface, Python API and Object Model

### frameworks.wulf.windows_system.window.Window._Window__detachFromContent

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "frameworks.wulf.windows_system.window.Window"
}

**Additional Topics:** Platform and System Integration, User Interface

### frameworks.wulf.windows_system.window.Window._Window__detachFromDecorator

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "frameworks.wulf.windows_system.window.Window"
}

**Additional Topics:** Platform and System Integration, User Interface, Python API and Object Model

### frameworks.wulf.windows_system.window.Window._Window__onContentStatusChanged

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, newStatus)

**Attributes and Metadata (JSON):**

{
  "owner_class": "frameworks.wulf.windows_system.window.Window"
}

**Additional Topics:** Platform and System Integration, User Interface

### frameworks.wulf.windows_system.window.Window._Window__onDecoratorStatusChanged

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, newStatus)

**Attributes and Metadata (JSON):**

{
  "owner_class": "frameworks.wulf.windows_system.window.Window"
}

**Additional Topics:** Platform and System Integration, User Interface, Python API and Object Model

### frameworks.wulf.windows_system.window.Window._cFini

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "frameworks.wulf.windows_system.window.Window"
}

**Additional Topics:** Platform and System Integration, User Interface

### frameworks.wulf.windows_system.window.Window._cFocusChanged

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, focused)

**Attributes and Metadata (JSON):**

{
  "owner_class": "frameworks.wulf.windows_system.window.Window"
}

**Additional Topics:** Platform and System Integration, User Interface

### frameworks.wulf.windows_system.window.Window._cInit

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "frameworks.wulf.windows_system.window.Window"
}

**Additional Topics:** Platform and System Integration, User Interface

### frameworks.wulf.windows_system.window.Window._cPositionChanged

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, x, y)

**Attributes and Metadata (JSON):**

{
  "owner_class": "frameworks.wulf.windows_system.window.Window"
}

**Additional Topics:** Platform and System Integration, User Interface

### frameworks.wulf.windows_system.window.Window._cReady

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "frameworks.wulf.windows_system.window.Window"
}

**Additional Topics:** Platform and System Integration, User Interface

### frameworks.wulf.windows_system.window.Window._cResized

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, width, height)

**Attributes and Metadata (JSON):**

{
  "owner_class": "frameworks.wulf.windows_system.window.Window"
}

**Additional Topics:** Platform and System Integration, User Interface

### frameworks.wulf.windows_system.window.Window._cShowingStatusChanged

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, oldStatus, newStatus)

**Attributes and Metadata (JSON):**

{
  "owner_class": "frameworks.wulf.windows_system.window.Window"
}

**Additional Topics:** Platform and System Integration, User Interface

### frameworks.wulf.windows_system.window.Window._cWindowStatusChanged

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, _, newStatus)

**Attributes and Metadata (JSON):**

{
  "owner_class": "frameworks.wulf.windows_system.window.Window"
}

**Additional Topics:** Platform and System Integration, User Interface

### frameworks.wulf.windows_system.window.Window._finalize

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "frameworks.wulf.windows_system.window.Window"
}

**Additional Topics:** Platform and System Integration, User Interface

### frameworks.wulf.windows_system.window.Window._getDecoratorViewModel

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "frameworks.wulf.windows_system.window.Window"
}

**Additional Topics:** User Interface, Platform and System Integration, Battle Modes and Scenarios, Python API and Object Model

### frameworks.wulf.windows_system.window.Window._initialize

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "frameworks.wulf.windows_system.window.Window"
}

**Additional Topics:** Platform and System Integration, User Interface

### frameworks.wulf.windows_system.window.Window._onContentReady

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "frameworks.wulf.windows_system.window.Window"
}

**Additional Topics:** Platform and System Integration, User Interface

### frameworks.wulf.windows_system.window.Window._onContentReleased

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "frameworks.wulf.windows_system.window.Window"
}

**Additional Topics:** Platform and System Integration, User Interface

### frameworks.wulf.windows_system.window.Window._onDecoratorReady

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "frameworks.wulf.windows_system.window.Window"
}

**Additional Topics:** Platform and System Integration, User Interface, Python API and Object Model

### frameworks.wulf.windows_system.window.Window._onDecoratorReleased

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "frameworks.wulf.windows_system.window.Window"
}

**Additional Topics:** Platform and System Integration, User Interface, Python API and Object Model

### frameworks.wulf.windows_system.window.Window._onFocus

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, focused)

**Attributes and Metadata (JSON):**

{
  "owner_class": "frameworks.wulf.windows_system.window.Window"
}

**Additional Topics:** Platform and System Integration, User Interface

### frameworks.wulf.windows_system.window.Window._onHidden

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "frameworks.wulf.windows_system.window.Window"
}

**Additional Topics:** Platform and System Integration, User Interface

### frameworks.wulf.windows_system.window.Window._onReady

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "frameworks.wulf.windows_system.window.Window"
}

**Additional Topics:** Platform and System Integration, User Interface

### frameworks.wulf.windows_system.window.Window._onShown

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "frameworks.wulf.windows_system.window.Window"
}

**Additional Topics:** Platform and System Integration, User Interface

### frameworks.wulf.windows_system.window.Window._swapShowingStates

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, oldStatus, newStatus)

**Attributes and Metadata (JSON):**

{
  "owner_class": "frameworks.wulf.windows_system.window.Window"
}

**Additional Topics:** Platform and System Integration, User Interface

### frameworks.wulf.windows_system.window.Window.canBeClosed

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "frameworks.wulf.windows_system.window.Window"
}

**Additional Topics:** Platform and System Integration, User Interface

### frameworks.wulf.windows_system.window.Window.checkWindowFlags

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, flags)

**Attributes and Metadata (JSON):**

{
  "owner_class": "frameworks.wulf.windows_system.window.Window"
}

**Additional Topics:** Platform and System Integration, User Interface

### frameworks.wulf.windows_system.window.Window.content

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "frameworks.wulf.windows_system.window.Window"
}

**Additional Topics:** Platform and System Integration, User Interface

### frameworks.wulf.windows_system.window.Window.decorator

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "frameworks.wulf.windows_system.window.Window"
}

**Additional Topics:** Platform and System Integration, User Interface, Python API and Object Model

### frameworks.wulf.windows_system.window.Window.destroy

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "frameworks.wulf.windows_system.window.Window"
}

**Additional Topics:** Platform and System Integration, Damage and Destruction, User Interface

### frameworks.wulf.windows_system.window.Window.getName

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "frameworks.wulf.windows_system.window.Window"
}

**Additional Topics:** Platform and System Integration, User Interface

### frameworks.wulf.windows_system.window.Window.globalPosition

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "frameworks.wulf.windows_system.window.Window"
}

**Additional Topics:** Platform and System Integration, User Interface

### frameworks.wulf.windows_system.window.Window.hide

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "frameworks.wulf.windows_system.window.Window"
}

**Additional Topics:** Platform and System Integration, User Interface

### frameworks.wulf.windows_system.window.Window.isFocused

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "frameworks.wulf.windows_system.window.Window"
}

**Additional Topics:** Platform and System Integration, User Interface

### frameworks.wulf.windows_system.window.Window.isHidden

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "frameworks.wulf.windows_system.window.Window"
}

**Additional Topics:** Platform and System Integration, User Interface

### frameworks.wulf.windows_system.window.Window.isModal

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "frameworks.wulf.windows_system.window.Window"
}

**Additional Topics:** Platform and System Integration, User Interface

### frameworks.wulf.windows_system.window.Window.isReady

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": true, 
  "owner_class": "frameworks.wulf.windows_system.window.Window"
}

**Additional Topics:** Platform and System Integration, User Interface

### frameworks.wulf.windows_system.window.Window.layer

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "frameworks.wulf.windows_system.window.Window"
}

**Additional Topics:** Platform and System Integration, User Interface

### frameworks.wulf.windows_system.window.Window.load

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "frameworks.wulf.windows_system.window.Window"
}

**Additional Topics:** Platform and System Integration, User Interface

### frameworks.wulf.windows_system.window.Window.modalityFlag

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "frameworks.wulf.windows_system.window.Window"
}

**Additional Topics:** Platform and System Integration, User Interface

### frameworks.wulf.windows_system.window.Window.parent

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "frameworks.wulf.windows_system.window.Window"
}

**Additional Topics:** Platform and System Integration, User Interface

### frameworks.wulf.windows_system.window.Window.position

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "frameworks.wulf.windows_system.window.Window"
}

**Additional Topics:** Platform and System Integration, User Interface

### frameworks.wulf.windows_system.window.Window.reload

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "frameworks.wulf.windows_system.window.Window"
}

**Additional Topics:** Platform and System Integration, User Interface

### frameworks.wulf.windows_system.window.Window.resetLayer

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "frameworks.wulf.windows_system.window.Window"
}

**Additional Topics:** Platform and System Integration, User Interface

### frameworks.wulf.windows_system.window.Window.setContent

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, view)

**Attributes and Metadata (JSON):**

{
  "owner_class": "frameworks.wulf.windows_system.window.Window"
}

**Additional Topics:** Platform and System Integration, User Interface

### frameworks.wulf.windows_system.window.Window.setDecorator

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, decorator)

**Attributes and Metadata (JSON):**

{
  "owner_class": "frameworks.wulf.windows_system.window.Window"
}

**Additional Topics:** Platform and System Integration, User Interface, Python API and Object Model

### frameworks.wulf.windows_system.window.Window.setLayer

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, layerID)

**Attributes and Metadata (JSON):**

{
  "owner_class": "frameworks.wulf.windows_system.window.Window"
}

**Additional Topics:** Platform and System Integration, User Interface

### frameworks.wulf.windows_system.window.Window.setParent

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, parent)

**Attributes and Metadata (JSON):**

{
  "owner_class": "frameworks.wulf.windows_system.window.Window"
}

**Additional Topics:** Platform and System Integration, User Interface

### frameworks.wulf.windows_system.window.Window.show

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "frameworks.wulf.windows_system.window.Window"
}

**Additional Topics:** Platform and System Integration, User Interface

### frameworks.wulf.windows_system.window.Window.showingStatus

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "frameworks.wulf.windows_system.window.Window"
}

**Additional Topics:** Platform and System Integration, User Interface

### frameworks.wulf.windows_system.window.Window.size

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "frameworks.wulf.windows_system.window.Window"
}

**Additional Topics:** Platform and System Integration, User Interface

### frameworks.wulf.windows_system.window.Window.stateFlag

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "frameworks.wulf.windows_system.window.Window"
}

**Additional Topics:** Platform and System Integration, User Interface

### frameworks.wulf.windows_system.window.Window.tryFocus

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "frameworks.wulf.windows_system.window.Window"
}

**Additional Topics:** Platform and System Integration, User Interface

### frameworks.wulf.windows_system.window.Window.typeFlag

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "frameworks.wulf.windows_system.window.Window"
}

**Additional Topics:** Platform and System Integration, User Interface

### frameworks.wulf.windows_system.window.Window.uniqueID

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "frameworks.wulf.windows_system.window.Window"
}

**Additional Topics:** Platform and System Integration, User Interface

### frameworks.wulf.windows_system.window.Window.windowFlags

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "frameworks.wulf.windows_system.window.Window"
}

**Additional Topics:** Platform and System Integration, User Interface

### frameworks.wulf.windows_system.window.Window.windowStatus

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "frameworks.wulf.windows_system.window.Window"
}

**Additional Topics:** Platform and System Integration, User Interface

### frameworks.wulf.windows_system.window.WindowFlags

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

**Additional Topics:** Platform and System Integration, User Interface

### frameworks.wulf.windows_system.window.WindowSettings

- Type: class
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "attribute_count": 15, 
  "attribute_names": [
    "_WindowSettings__proxy", 
    "areaID", 
    "clear", 
    "content", 
    "decorator", 
    "flags", 
    "layer", 
    "name", 
    "ownerViewID", 
    "parent", 
    "proxy"
  ], 
  "bases": [
    "__builtin__.object"
  ]
}

**Additional Topics:** Platform and System Integration, User Interface, Resources and Configuration, XML and Game Configuration

### frameworks.wulf.windows_system.window.WindowSettings.areaID

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": true, 
  "owner_class": "frameworks.wulf.windows_system.window.WindowSettings"
}

**Additional Topics:** Platform and System Integration, User Interface, Resources and Configuration, XML and Game Configuration

### frameworks.wulf.windows_system.window.WindowSettings.clear

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "frameworks.wulf.windows_system.window.WindowSettings"
}

**Additional Topics:** Platform and System Integration, User Interface, Resources and Configuration, XML and Game Configuration

### frameworks.wulf.windows_system.window.WindowSettings.content

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": true, 
  "owner_class": "frameworks.wulf.windows_system.window.WindowSettings"
}

**Additional Topics:** Platform and System Integration, User Interface, Resources and Configuration, XML and Game Configuration

### frameworks.wulf.windows_system.window.WindowSettings.decorator

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": true, 
  "owner_class": "frameworks.wulf.windows_system.window.WindowSettings"
}

**Additional Topics:** Platform and System Integration, User Interface, Python API and Object Model, Resources and Configuration

### frameworks.wulf.windows_system.window.WindowSettings.flags

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": true, 
  "owner_class": "frameworks.wulf.windows_system.window.WindowSettings"
}

**Additional Topics:** Platform and System Integration, User Interface, Resources and Configuration, XML and Game Configuration

### frameworks.wulf.windows_system.window.WindowSettings.layer

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": true, 
  "owner_class": "frameworks.wulf.windows_system.window.WindowSettings"
}

**Additional Topics:** Platform and System Integration, User Interface, Resources and Configuration, XML and Game Configuration

### frameworks.wulf.windows_system.window.WindowSettings.name

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": true, 
  "owner_class": "frameworks.wulf.windows_system.window.WindowSettings"
}

**Additional Topics:** Platform and System Integration, User Interface, Resources and Configuration, XML and Game Configuration

### frameworks.wulf.windows_system.window.WindowSettings.ownerViewID

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": true, 
  "owner_class": "frameworks.wulf.windows_system.window.WindowSettings"
}

**Additional Topics:** User Interface, Platform and System Integration, Resources and Configuration, XML and Game Configuration

### frameworks.wulf.windows_system.window.WindowSettings.parent

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": true, 
  "owner_class": "frameworks.wulf.windows_system.window.WindowSettings"
}

**Additional Topics:** Platform and System Integration, User Interface, Resources and Configuration, XML and Game Configuration

### frameworks.wulf.windows_system.window.WindowSettings.proxy

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "frameworks.wulf.windows_system.window.WindowSettings"
}

**Additional Topics:** Platform and System Integration, User Interface, Resources and Configuration, XML and Game Configuration

### frameworks.wulf.windows_system.window.WindowStatus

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

**Additional Topics:** Platform and System Integration, User Interface

### frameworks.wulf.windows_system.window._logger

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
      "type": "logging.RootLogger"
    }, 
    {
      "name": "level", 
      "type": "__builtin__.int"
    }
  ], 
  "class": "BWLogging.BWLogger"
}

**Additional Topics:** Platform and System Integration, User Interface, Logging and Diagnostics

### frameworks.wulf.windows_system.window.getObject

- Type: function
- Evidence Levels: CONFIRMED
- Signature: (proxy)

**Attributes and Metadata (JSON):**

{
  "callable": true
}

**Additional Topics:** Platform and System Integration, User Interface

### frameworks.wulf.windows_system.window.getProxy

- Type: function
- Evidence Levels: CONFIRMED
- Signature: (object_)

**Attributes and Metadata (JSON):**

{
  "callable": true
}

**Additional Topics:** Platform and System Integration, User Interface

## Relationships

- frameworks.wulf.windows_system.window.ViewStatus - **INHERITS** -> shared_utils.CONST_CONTAINER (Runtime class __bases__)
- frameworks.wulf.windows_system.window - **IMPORTS** -> logging (Runtime module namespace reference)
- frameworks.wulf.windows_system.window.WindowSettings - **INHERITS** -> __builtin__.object (Runtime class __bases__)
- frameworks.wulf.windows_system.window.WindowSettings - **DECLARES_PROPERTY** -> frameworks.wulf.windows_system.window.WindowSettings.layer (Runtime property descriptor)
- frameworks.wulf.windows_system.window.WindowSettings - **DECLARES_PROPERTY** -> frameworks.wulf.windows_system.window.WindowSettings.name (Runtime property descriptor)
- frameworks.wulf.windows_system.window.WindowSettings - **DECLARES_PROPERTY** -> frameworks.wulf.windows_system.window.WindowSettings.parent (Runtime property descriptor)
- frameworks.wulf.windows_system.window.WindowSettings - **DECLARES_METHOD** -> frameworks.wulf.windows_system.window.WindowSettings.clear (Runtime class dictionary)
- frameworks.wulf.windows_system.window.WindowSettings - **DECLARES_PROPERTY** -> frameworks.wulf.windows_system.window.WindowSettings.ownerViewID (Runtime property descriptor)
- frameworks.wulf.windows_system.window.WindowSettings - **DECLARES_PROPERTY** -> frameworks.wulf.windows_system.window.WindowSettings.content (Runtime property descriptor)
- frameworks.wulf.windows_system.window.WindowSettings - **DECLARES_PROPERTY** -> frameworks.wulf.windows_system.window.WindowSettings.flags (Runtime property descriptor)
- frameworks.wulf.windows_system.window.WindowSettings - **DECLARES_PROPERTY** -> frameworks.wulf.windows_system.window.WindowSettings.proxy (Runtime property descriptor)
- frameworks.wulf.windows_system.window.WindowSettings - **DECLARES_PROPERTY** -> frameworks.wulf.windows_system.window.WindowSettings.decorator (Runtime property descriptor)
- frameworks.wulf.windows_system.window.WindowSettings - **DECLARES_PROPERTY** -> frameworks.wulf.windows_system.window.WindowSettings.areaID (Runtime property descriptor)
- frameworks.wulf.windows_system.window.ShowingStatus - **INHERITS** -> enum.Enum (Runtime class __bases__)
- frameworks.wulf.windows_system.window.ShowingStatus - **DECLARES_METHOD** -> frameworks.wulf.windows_system.window.ShowingStatus._member_type_ (Runtime class dictionary)
- frameworks.wulf.windows_system.window.PyObjectEntity - **INHERITS** -> __builtin__.object (Runtime class __bases__)
- frameworks.wulf.windows_system.window.PyObjectEntity - **DECLARES_METHOD** -> frameworks.wulf.windows_system.window.PyObjectEntity.unbind (Runtime class dictionary)
- frameworks.wulf.windows_system.window.PyObjectEntity - **DECLARES_METHOD** -> frameworks.wulf.windows_system.window.PyObjectEntity.isBound (Runtime class dictionary)
- frameworks.wulf.windows_system.window.PyObjectEntity - **DECLARES_METHOD** -> frameworks.wulf.windows_system.window.PyObjectEntity.bind (Runtime class dictionary)
- frameworks.wulf.windows_system.window.PyObjectEntity - **DECLARES_PROPERTY** -> frameworks.wulf.windows_system.window.PyObjectEntity.proxy (Runtime property descriptor)
- frameworks.wulf.windows_system.window.PyObjectEntity - **DECLARES_METHOD** -> frameworks.wulf.windows_system.window.PyObjectEntity._bind (Runtime class dictionary)
- frameworks.wulf.windows_system.window.PyObjectEntity - **DECLARES_METHOD** -> frameworks.wulf.windows_system.window.PyObjectEntity._unbind (Runtime class dictionary)
- frameworks.wulf.windows_system.window.PyObjectWindowSettings - **INHERITS** -> pybind11_builtins.pybind11_object (Runtime class __bases__)
- frameworks.wulf.windows_system.window.PyObjectWindowSettings - **DECLARES_PROPERTY** -> frameworks.wulf.windows_system.window.PyObjectWindowSettings.content (Runtime property descriptor)
- frameworks.wulf.windows_system.window.PyObjectWindowSettings - **DECLARES_PROPERTY** -> frameworks.wulf.windows_system.window.PyObjectWindowSettings.areaID (Runtime property descriptor)
- frameworks.wulf.windows_system.window.PyObjectWindowSettings - **DECLARES_PROPERTY** -> frameworks.wulf.windows_system.window.PyObjectWindowSettings.flags (Runtime property descriptor)
- frameworks.wulf.windows_system.window.PyObjectWindowSettings - **DECLARES_PROPERTY** -> frameworks.wulf.windows_system.window.PyObjectWindowSettings.parent (Runtime property descriptor)
- frameworks.wulf.windows_system.window.PyObjectWindowSettings - **DECLARES_PROPERTY** -> frameworks.wulf.windows_system.window.PyObjectWindowSettings.layer (Runtime property descriptor)
- frameworks.wulf.windows_system.window.PyObjectWindowSettings - **DECLARES_PROPERTY** -> frameworks.wulf.windows_system.window.PyObjectWindowSettings.name (Runtime property descriptor)
- frameworks.wulf.windows_system.window.PyObjectWindowSettings - **DECLARES_PROPERTY** -> frameworks.wulf.windows_system.window.PyObjectWindowSettings.ownerViewID (Runtime property descriptor)
- frameworks.wulf.windows_system.window.PyObjectWindowSettings - **DECLARES_PROPERTY** -> frameworks.wulf.windows_system.window.PyObjectWindowSettings.decorator (Runtime property descriptor)
- frameworks.wulf.windows_system.window - **EXPOSES_RUNTIME_INSTANCE** -> BWLogging.BWLogger (Instance found in module global namespace)
- frameworks.wulf.windows_system.window.Window - **INHERITS** -> frameworks.wulf.py_object_binder.PyObjectEntity (Runtime class __bases__)
- frameworks.wulf.windows_system.window.Window - **DECLARES_METHOD** -> frameworks.wulf.windows_system.window.Window.load (Runtime class dictionary)
- frameworks.wulf.windows_system.window.Window - **DECLARES_METHOD** -> frameworks.wulf.windows_system.window.Window._cFocusChanged (Runtime class dictionary)
- frameworks.wulf.windows_system.window.Window - **DECLARES_PROPERTY** -> frameworks.wulf.windows_system.window.Window.layer (Runtime property descriptor)
- frameworks.wulf.windows_system.window.Window - **DECLARES_METHOD** -> frameworks.wulf.windows_system.window.Window._cInit (Runtime class dictionary)
- frameworks.wulf.windows_system.window.Window - **DECLARES_PROPERTY** -> frameworks.wulf.windows_system.window.Window.uniqueID (Runtime property descriptor)
- frameworks.wulf.windows_system.window.Window - **DECLARES_METHOD** -> frameworks.wulf.windows_system.window.Window._Window__attachToDecorator (Runtime class dictionary)
- frameworks.wulf.windows_system.window.Window - **DECLARES_METHOD** -> frameworks.wulf.windows_system.window.Window.show (Runtime class dictionary)
- frameworks.wulf.windows_system.window.Window - **DECLARES_METHOD** -> frameworks.wulf.windows_system.window.Window._Window__onDecoratorStatusChanged (Runtime class dictionary)
- frameworks.wulf.windows_system.window.Window - **DECLARES_METHOD** -> frameworks.wulf.windows_system.window.Window.tryFocus (Runtime class dictionary)
- frameworks.wulf.windows_system.window.Window - **DECLARES_PROPERTY** -> frameworks.wulf.windows_system.window.Window.typeFlag (Runtime property descriptor)
- frameworks.wulf.windows_system.window.Window - **DECLARES_METHOD** -> frameworks.wulf.windows_system.window.Window._cFini (Runtime class dictionary)
- frameworks.wulf.windows_system.window.Window - **DECLARES_METHOD** -> frameworks.wulf.windows_system.window.Window._onReady (Runtime class dictionary)
- frameworks.wulf.windows_system.window.Window - **DECLARES_METHOD** -> frameworks.wulf.windows_system.window.Window._swapShowingStates (Runtime class dictionary)
- frameworks.wulf.windows_system.window.Window - **DECLARES_METHOD** -> frameworks.wulf.windows_system.window.Window._getDecoratorViewModel (Runtime class dictionary)
- frameworks.wulf.windows_system.window.Window - **DECLARES_PROPERTY** -> frameworks.wulf.windows_system.window.Window.showingStatus (Runtime property descriptor)
- frameworks.wulf.windows_system.window.Window - **DECLARES_METHOD** -> frameworks.wulf.windows_system.window.Window._cPositionChanged (Runtime class dictionary)
- frameworks.wulf.windows_system.window.Window - **DECLARES_METHOD** -> frameworks.wulf.windows_system.window.Window.setParent (Runtime class dictionary)
- frameworks.wulf.windows_system.window.Window - **DECLARES_METHOD** -> frameworks.wulf.windows_system.window.Window.resetLayer (Runtime class dictionary)
- frameworks.wulf.windows_system.window.Window - **DECLARES_METHOD** -> frameworks.wulf.windows_system.window.Window._onContentReady (Runtime class dictionary)
- frameworks.wulf.windows_system.window.Window - **DECLARES_METHOD** -> frameworks.wulf.windows_system.window.Window._cReady (Runtime class dictionary)
- frameworks.wulf.windows_system.window.Window - **DECLARES_METHOD** -> frameworks.wulf.windows_system.window.Window._onHidden (Runtime class dictionary)
- frameworks.wulf.windows_system.window.Window - **DECLARES_PROPERTY** -> frameworks.wulf.windows_system.window.Window.windowFlags (Runtime property descriptor)
- frameworks.wulf.windows_system.window.Window - **DECLARES_METHOD** -> frameworks.wulf.windows_system.window.Window._Window__detachFromDecorator (Runtime class dictionary)
- frameworks.wulf.windows_system.window.Window - **DECLARES_PROPERTY** -> frameworks.wulf.windows_system.window.Window.content (Runtime property descriptor)
- frameworks.wulf.windows_system.window.Window - **DECLARES_METHOD** -> frameworks.wulf.windows_system.window.Window._Window__detachFromContent (Runtime class dictionary)
- frameworks.wulf.windows_system.window.Window - **DECLARES_PROPERTY** -> frameworks.wulf.windows_system.window.Window.isReady (Runtime property descriptor)
- frameworks.wulf.windows_system.window.Window - **DECLARES_METHOD** -> frameworks.wulf.windows_system.window.Window._onShown (Runtime class dictionary)
- frameworks.wulf.windows_system.window.Window - **DECLARES_METHOD** -> frameworks.wulf.windows_system.window.Window.destroy (Runtime class dictionary)
- frameworks.wulf.windows_system.window.Window - **DECLARES_PROPERTY** -> frameworks.wulf.windows_system.window.Window.size (Runtime property descriptor)
- frameworks.wulf.windows_system.window.Window - **DECLARES_METHOD** -> frameworks.wulf.windows_system.window.Window.isHidden (Runtime class dictionary)
- frameworks.wulf.windows_system.window.Window - **DECLARES_METHOD** -> frameworks.wulf.windows_system.window.Window._onContentReleased (Runtime class dictionary)
- frameworks.wulf.windows_system.window.Window - **DECLARES_METHOD** -> frameworks.wulf.windows_system.window.Window._Window__onContentStatusChanged (Runtime class dictionary)
- frameworks.wulf.windows_system.window.Window - **DECLARES_METHOD** -> frameworks.wulf.windows_system.window.Window._cResized (Runtime class dictionary)
- frameworks.wulf.windows_system.window.Window - **DECLARES_METHOD** -> frameworks.wulf.windows_system.window.Window._finalize (Runtime class dictionary)
- frameworks.wulf.windows_system.window.Window - **DECLARES_METHOD** -> frameworks.wulf.windows_system.window.Window._onDecoratorReady (Runtime class dictionary)
- frameworks.wulf.windows_system.window.Window - **DECLARES_PROPERTY** -> frameworks.wulf.windows_system.window.Window.parent (Runtime property descriptor)
- frameworks.wulf.windows_system.window.Window - **DECLARES_METHOD** -> frameworks.wulf.windows_system.window.Window._onFocus (Runtime class dictionary)
- frameworks.wulf.windows_system.window.Window - **DECLARES_METHOD** -> frameworks.wulf.windows_system.window.Window._Window__attachToContent (Runtime class dictionary)
- frameworks.wulf.windows_system.window.Window - **DECLARES_METHOD** -> frameworks.wulf.windows_system.window.Window._onDecoratorReleased (Runtime class dictionary)
- frameworks.wulf.windows_system.window.Window - **DECLARES_METHOD** -> frameworks.wulf.windows_system.window.Window.hide (Runtime class dictionary)
- frameworks.wulf.windows_system.window.Window - **DECLARES_METHOD** -> frameworks.wulf.windows_system.window.Window.canBeClosed (Runtime class dictionary)
- frameworks.wulf.windows_system.window.Window - **DECLARES_METHOD** -> frameworks.wulf.windows_system.window.Window.checkWindowFlags (Runtime class dictionary)
- frameworks.wulf.windows_system.window.Window - **DECLARES_PROPERTY** -> frameworks.wulf.windows_system.window.Window.decorator (Runtime property descriptor)
- frameworks.wulf.windows_system.window.Window - **DECLARES_METHOD** -> frameworks.wulf.windows_system.window.Window.setContent (Runtime class dictionary)
- frameworks.wulf.windows_system.window.Window - **DECLARES_METHOD** -> frameworks.wulf.windows_system.window.Window._cWindowStatusChanged (Runtime class dictionary)
- frameworks.wulf.windows_system.window.Window - **DECLARES_PROPERTY** -> frameworks.wulf.windows_system.window.Window.globalPosition (Runtime property descriptor)
- frameworks.wulf.windows_system.window.Window - **DECLARES_METHOD** -> frameworks.wulf.windows_system.window.Window.setDecorator (Runtime class dictionary)
- frameworks.wulf.windows_system.window.Window - **DECLARES_METHOD** -> frameworks.wulf.windows_system.window.Window.isModal (Runtime class dictionary)
- frameworks.wulf.windows_system.window.Window - **DECLARES_METHOD** -> frameworks.wulf.windows_system.window.Window._initialize (Runtime class dictionary)
- frameworks.wulf.windows_system.window.Window - **DECLARES_METHOD** -> frameworks.wulf.windows_system.window.Window.setLayer (Runtime class dictionary)
- frameworks.wulf.windows_system.window.Window - **DECLARES_METHOD** -> frameworks.wulf.windows_system.window.Window.reload (Runtime class dictionary)
- frameworks.wulf.windows_system.window.Window - **DECLARES_PROPERTY** -> frameworks.wulf.windows_system.window.Window.isFocused (Runtime property descriptor)
- frameworks.wulf.windows_system.window.Window - **DECLARES_PROPERTY** -> frameworks.wulf.windows_system.window.Window.stateFlag (Runtime property descriptor)
- frameworks.wulf.windows_system.window.Window - **DECLARES_PROPERTY** -> frameworks.wulf.windows_system.window.Window.modalityFlag (Runtime property descriptor)
- frameworks.wulf.windows_system.window.Window - **DECLARES_PROPERTY** -> frameworks.wulf.windows_system.window.Window.position (Runtime property descriptor)
- frameworks.wulf.windows_system.window.Window - **DECLARES_METHOD** -> frameworks.wulf.windows_system.window.Window.getName (Runtime class dictionary)
- frameworks.wulf.windows_system.window.Window - **DECLARES_PROPERTY** -> frameworks.wulf.windows_system.window.Window.windowStatus (Runtime property descriptor)
- frameworks.wulf.windows_system.window.Window - **DECLARES_METHOD** -> frameworks.wulf.windows_system.window.Window._cShowingStatusChanged (Runtime class dictionary)
- frameworks.wulf.windows_system.window.WindowStatus - **INHERITS** -> shared_utils.CONST_CONTAINER (Runtime class __bases__)
- frameworks.wulf.windows_system.window - **IMPORTS** -> typing (Runtime module namespace reference)
- frameworks.wulf.windows_system.window.WindowFlags - **INHERITS** -> shared_utils.CONST_CONTAINER (Runtime class __bases__)
- frameworks.wulf.windows_system.window.PyObjectWindow - **INHERITS** -> _wulf.PyObjectEntity (Runtime class __bases__)
- frameworks.wulf.windows_system.window.PyObjectWindow - **DECLARES_METHOD** -> frameworks.wulf.windows_system.window.PyObjectWindow.load (Runtime class dictionary)
- frameworks.wulf.windows_system.window.PyObjectWindow - **DECLARES_METHOD** -> frameworks.wulf.windows_system.window.PyObjectWindow.tryFocus (Runtime class dictionary)
- frameworks.wulf.windows_system.window.PyObjectWindow - **DECLARES_PROPERTY** -> frameworks.wulf.windows_system.window.PyObjectWindow.parent (Runtime property descriptor)
- frameworks.wulf.windows_system.window.PyObjectWindow - **DECLARES_METHOD** -> frameworks.wulf.windows_system.window.PyObjectWindow.show (Runtime class dictionary)
- frameworks.wulf.windows_system.window.PyObjectWindow - **DECLARES_PROPERTY** -> frameworks.wulf.windows_system.window.PyObjectWindow.layer (Runtime property descriptor)
- frameworks.wulf.windows_system.window.PyObjectWindow - **DECLARES_PROPERTY** -> frameworks.wulf.windows_system.window.PyObjectWindow.windowSize (Runtime property descriptor)
- frameworks.wulf.windows_system.window.PyObjectWindow - **DECLARES_PROPERTY** -> frameworks.wulf.windows_system.window.PyObjectWindow.uniqueID (Runtime property descriptor)
- frameworks.wulf.windows_system.window.PyObjectWindow - **DECLARES_METHOD** -> frameworks.wulf.windows_system.window.PyObjectWindow.setLayer (Runtime class dictionary)
- frameworks.wulf.windows_system.window.PyObjectWindow - **DECLARES_METHOD** -> frameworks.wulf.windows_system.window.PyObjectWindow.setContent (Runtime class dictionary)
- frameworks.wulf.windows_system.window.PyObjectWindow - **DECLARES_PROPERTY** -> frameworks.wulf.windows_system.window.PyObjectWindow.decorator (Runtime property descriptor)
- frameworks.wulf.windows_system.window.PyObjectWindow - **DECLARES_PROPERTY** -> frameworks.wulf.windows_system.window.PyObjectWindow.calculateGlobalPosition (Runtime property descriptor)
- frameworks.wulf.windows_system.window.PyObjectWindow - **DECLARES_PROPERTY** -> frameworks.wulf.windows_system.window.PyObjectWindow.areaID (Runtime property descriptor)
- frameworks.wulf.windows_system.window.PyObjectWindow - **DECLARES_METHOD** -> frameworks.wulf.windows_system.window.PyObjectWindow.hide (Runtime class dictionary)
- frameworks.wulf.windows_system.window.PyObjectWindow - **DECLARES_METHOD** -> frameworks.wulf.windows_system.window.PyObjectWindow.isHidden (Runtime class dictionary)
- frameworks.wulf.windows_system.window.PyObjectWindow - **DECLARES_METHOD** -> frameworks.wulf.windows_system.window.PyObjectWindow.setParent (Runtime class dictionary)
- frameworks.wulf.windows_system.window.PyObjectWindow - **DECLARES_METHOD** -> frameworks.wulf.windows_system.window.PyObjectWindow.resetLayer (Runtime class dictionary)
- frameworks.wulf.windows_system.window.PyObjectWindow - **DECLARES_PROPERTY** -> frameworks.wulf.windows_system.window.PyObjectWindow.windowPosition (Runtime property descriptor)
- frameworks.wulf.windows_system.window.PyObjectWindow - **DECLARES_PROPERTY** -> frameworks.wulf.windows_system.window.PyObjectWindow.windowFlags (Runtime property descriptor)
- frameworks.wulf.windows_system.window.PyObjectWindow - **DECLARES_METHOD** -> frameworks.wulf.windows_system.window.PyObjectWindow.checkWindowFlags (Runtime class dictionary)
- frameworks.wulf.windows_system.window.PyObjectWindow - **DECLARES_PROPERTY** -> frameworks.wulf.windows_system.window.PyObjectWindow.content (Runtime property descriptor)
- frameworks.wulf.windows_system.window.PyObjectWindow - **DECLARES_METHOD** -> frameworks.wulf.windows_system.window.PyObjectWindow.reload (Runtime class dictionary)
- frameworks.wulf.windows_system.window.PyObjectWindow - **DECLARES_METHOD** -> frameworks.wulf.windows_system.window.PyObjectWindow.destroy (Runtime class dictionary)
- frameworks.wulf.windows_system.window.PyObjectWindow - **DECLARES_METHOD** -> frameworks.wulf.windows_system.window.PyObjectWindow.setDecorator (Runtime class dictionary)
- frameworks.wulf.windows_system.window.PyObjectWindow - **DECLARES_METHOD** -> frameworks.wulf.windows_system.window.PyObjectWindow.isModal (Runtime class dictionary)
- frameworks.wulf.windows_system.window.PyObjectWindow - **DECLARES_PROPERTY** -> frameworks.wulf.windows_system.window.PyObjectWindow.windowStatus (Runtime property descriptor)
- frameworks.wulf.windows_system.window - **IMPORTS** -> Event (Runtime module namespace reference)
- frameworks.wulf.windows_system.window.SoftException - **INHERITS** -> exceptions.Exception (Runtime class __bases__)
- frameworks.wulf.windows_system.window.View - **INHERITS** -> frameworks.wulf.py_object_binder.PyObjectEntity (Runtime class __bases__)
- frameworks.wulf.windows_system.window.View - **INHERITS** -> py2to3.patched_typing.Generic (Runtime class __bases__)
- frameworks.wulf.windows_system.window.View - **DECLARES_PROPERTY** -> frameworks.wulf.windows_system.window.View.sharedLayoutID (Runtime property descriptor)
- frameworks.wulf.windows_system.window.View - **DECLARES_PROPERTY** -> frameworks.wulf.windows_system.window.View.layoutID (Runtime property descriptor)
- frameworks.wulf.windows_system.window.View - **DECLARES_PROPERTY** -> frameworks.wulf.windows_system.window.View.layer (Runtime property descriptor)
- frameworks.wulf.windows_system.window.View - **DECLARES_PROPERTY** -> frameworks.wulf.windows_system.window.View.uniqueID (Runtime property descriptor)
- frameworks.wulf.windows_system.window.View - **DECLARES_METHOD** -> frameworks.wulf.windows_system.window.View.getParentWindow (Runtime class dictionary)
- frameworks.wulf.windows_system.window.View - **DECLARES_METHOD** -> frameworks.wulf.windows_system.window.View._cViewStatusChanged (Runtime class dictionary)
- frameworks.wulf.windows_system.window.View - **DECLARES_METHOD** -> frameworks.wulf.windows_system.window.View.createPopOver (Runtime class dictionary)
- frameworks.wulf.windows_system.window.View - **DECLARES_METHOD** -> frameworks.wulf.windows_system.window.View.addChild (Runtime class dictionary)
- frameworks.wulf.windows_system.window.View - **DECLARES_METHOD** -> frameworks.wulf.windows_system.window.View._cInit (Runtime class dictionary)
- frameworks.wulf.windows_system.window.View - **DECLARES_METHOD** -> frameworks.wulf.windows_system.window.View.getWindow (Runtime class dictionary)
- frameworks.wulf.windows_system.window.View - **DECLARES_METHOD** -> frameworks.wulf.windows_system.window.View.getChildView (Runtime class dictionary)
- frameworks.wulf.windows_system.window.View - **DECLARES_METHOD** -> frameworks.wulf.windows_system.window.View._swapShowingStates (Runtime class dictionary)
- frameworks.wulf.windows_system.window.View - **DECLARES_METHOD** -> frameworks.wulf.windows_system.window.View._cFini (Runtime class dictionary)
- frameworks.wulf.windows_system.window.View - **DECLARES_PROPERTY** -> frameworks.wulf.windows_system.window.View.viewFlags (Runtime property descriptor)
- frameworks.wulf.windows_system.window.View - **DECLARES_METHOD** -> frameworks.wulf.windows_system.window.View.hide (Runtime class dictionary)
- frameworks.wulf.windows_system.window.View - **DECLARES_PROPERTY** -> frameworks.wulf.windows_system.window.View.showingStatus (Runtime property descriptor)
- frameworks.wulf.windows_system.window.View - **DECLARES_METHOD** -> frameworks.wulf.windows_system.window.View.createToolTip (Runtime class dictionary)
- frameworks.wulf.windows_system.window.View - **DECLARES_METHOD** -> frameworks.wulf.windows_system.window.View.show (Runtime class dictionary)
- frameworks.wulf.windows_system.window.View - **DECLARES_METHOD** -> frameworks.wulf.windows_system.window.View._cReady (Runtime class dictionary)
- frameworks.wulf.windows_system.window.View - **DECLARES_METHOD** -> frameworks.wulf.windows_system.window.View._onHidden (Runtime class dictionary)
- frameworks.wulf.windows_system.window.View - **DECLARES_METHOD** -> frameworks.wulf.windows_system.window.View.load (Runtime class dictionary)
- frameworks.wulf.windows_system.window.View - **DECLARES_METHOD** -> frameworks.wulf.windows_system.window.View._onReady (Runtime class dictionary)
- frameworks.wulf.windows_system.window.View - **DECLARES_PROPERTY** -> frameworks.wulf.windows_system.window.View.soundManager (Runtime property descriptor)
- frameworks.wulf.windows_system.window.View - **DECLARES_METHOD** -> frameworks.wulf.windows_system.window.View.getChild (Runtime class dictionary)
- frameworks.wulf.windows_system.window.View - **DECLARES_METHOD** -> frameworks.wulf.windows_system.window.View._onShown (Runtime class dictionary)
- frameworks.wulf.windows_system.window.View - **DECLARES_METHOD** -> frameworks.wulf.windows_system.window.View.destroy (Runtime class dictionary)
- frameworks.wulf.windows_system.window.View - **DECLARES_METHOD** -> frameworks.wulf.windows_system.window.View._onLoaded (Runtime class dictionary)
- frameworks.wulf.windows_system.window.View - **DECLARES_METHOD** -> frameworks.wulf.windows_system.window.View._swapStates (Runtime class dictionary)
- frameworks.wulf.windows_system.window.View - **DECLARES_METHOD** -> frameworks.wulf.windows_system.window.View._finalize (Runtime class dictionary)
- frameworks.wulf.windows_system.window.View - **DECLARES_METHOD** -> frameworks.wulf.windows_system.window.View._onFocus (Runtime class dictionary)
- frameworks.wulf.windows_system.window.View - **DECLARES_PROPERTY** -> frameworks.wulf.windows_system.window.View.isFocused (Runtime property descriptor)
- frameworks.wulf.windows_system.window.View - **DECLARES_PROPERTY** -> frameworks.wulf.windows_system.window.View.viewStatus (Runtime property descriptor)
- frameworks.wulf.windows_system.window.View - **DECLARES_METHOD** -> frameworks.wulf.windows_system.window.View.getParentView (Runtime class dictionary)
- frameworks.wulf.windows_system.window.View - **DECLARES_METHOD** -> frameworks.wulf.windows_system.window.View.createContextMenu (Runtime class dictionary)
- frameworks.wulf.windows_system.window.View - **DECLARES_METHOD** -> frameworks.wulf.windows_system.window.View.canBeClosed (Runtime class dictionary)
- frameworks.wulf.windows_system.window.View - **DECLARES_METHOD** -> frameworks.wulf.windows_system.window.View.destroyWindow (Runtime class dictionary)
- frameworks.wulf.windows_system.window.View - **DECLARES_METHOD** -> frameworks.wulf.windows_system.window.View.setChildView (Runtime class dictionary)
- frameworks.wulf.windows_system.window.View - **DECLARES_METHOD** -> frameworks.wulf.windows_system.window.View.getViewModel (Runtime class dictionary)
- frameworks.wulf.windows_system.window.View - **DECLARES_METHOD** -> frameworks.wulf.windows_system.window.View._onLoading (Runtime class dictionary)
- frameworks.wulf.windows_system.window.View - **DECLARES_METHOD** -> frameworks.wulf.windows_system.window.View._initialize (Runtime class dictionary)
- frameworks.wulf.windows_system.window.View - **DECLARES_METHOD** -> frameworks.wulf.windows_system.window.View._cFocusChanged (Runtime class dictionary)
- frameworks.wulf.windows_system.window.View - **DECLARES_METHOD** -> frameworks.wulf.windows_system.window.View.removeChild (Runtime class dictionary)
- frameworks.wulf.windows_system.window.View - **DECLARES_METHOD** -> frameworks.wulf.windows_system.window.View._cOnViewEventReceived (Runtime class dictionary)
- frameworks.wulf.windows_system.window.View - **DECLARES_METHOD** -> frameworks.wulf.windows_system.window.View._cShowingStatusChanged (Runtime class dictionary)
- frameworks.wulf.windows_system.window.View - **DECLARES_METHOD** -> frameworks.wulf.windows_system.window.View.checkViewFlags (Runtime class dictionary)