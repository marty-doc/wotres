# frameworks.wulf.view.view

- **Source:** REPL
- **Source Status:** CONFIRMED
- **Topic:** Equipment and Consumables
- **Identifier:** REPL://module/frameworks.wulf.view.view
- **Objects:** 149
- **Updated:** 2026-12-02 10:58:59

## Objects

### frameworks.wulf.view.view

- Type: module
- Evidence Levels: CONFIRMED

**Representation:**

scripts/client/frameworks/wulf/view/view.pyc

**Attributes and Metadata (JSON):**

{
  "attribute_count": 28, 
  "attribute_names": [
    "ChildFlags", 
    "Event", 
    "PyObjectEntity", 
    "PyObjectView", 
    "PyObjectViewSettings", 
    "ShowingStatus", 
    "SoftException", 
    "TViewModel", 
    "View", 
    "ViewEvent", 
    "ViewEventType", 
    "ViewFlags", 
    "ViewModel", 
    "ViewSettings", 
    "ViewSoundExtension", 
    "ViewStatus", 
    "_logger", 
    "absolute_import", 
    "getProxy", 
    "logging", 
    "patched_typing", 
    "typing"
  ]
}

**Additional Topics:** User Interface

### frameworks.wulf.view.view.ChildFlags

- Type: class
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "attribute_count": 4, 
  "attribute_names": [
    "AUTO_DESTROY", 
    "EMPTY"
  ], 
  "bases": [
    "shared_utils.CONST_CONTAINER"
  ]
}

**Additional Topics:** User Interface

### frameworks.wulf.view.view.PyObjectEntity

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

**Additional Topics:** BigWorld Engine, Entities and Components, User Interface

### frameworks.wulf.view.view.PyObjectEntity._bind

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, cppObject)

**Attributes and Metadata (JSON):**

{
  "owner_class": "frameworks.wulf.view.view.PyObjectEntity"
}

**Additional Topics:** BigWorld Engine, Entities and Components, User Interface

### frameworks.wulf.view.view.PyObjectEntity._unbind

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "frameworks.wulf.view.view.PyObjectEntity"
}

**Additional Topics:** BigWorld Engine, Entities and Components, User Interface

### frameworks.wulf.view.view.PyObjectEntity.bind

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, cppObject)

**Attributes and Metadata (JSON):**

{
  "owner_class": "frameworks.wulf.view.view.PyObjectEntity"
}

**Additional Topics:** BigWorld Engine, Entities and Components, User Interface

### frameworks.wulf.view.view.PyObjectEntity.isBound

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "frameworks.wulf.view.view.PyObjectEntity"
}

**Additional Topics:** BigWorld Engine, Entities and Components, User Interface

### frameworks.wulf.view.view.PyObjectEntity.proxy

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "frameworks.wulf.view.view.PyObjectEntity"
}

**Additional Topics:** BigWorld Engine, Entities and Components, User Interface

### frameworks.wulf.view.view.PyObjectEntity.unbind

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "frameworks.wulf.view.view.PyObjectEntity"
}

**Additional Topics:** BigWorld Engine, Entities and Components, User Interface

### frameworks.wulf.view.view.PyObjectView

- Type: class
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "attribute_count": 21, 
  "attribute_names": [
    "addChild", 
    "checkViewFlags", 
    "destroy", 
    "getChild", 
    "getParent", 
    "getParentWindow", 
    "getSubView", 
    "getWindow", 
    "layoutID", 
    "load", 
    "removeChild", 
    "setSubView", 
    "sharedLayoutID", 
    "uniqueID", 
    "viewFlags", 
    "viewModel", 
    "viewStatus"
  ], 
  "bases": [
    "_wulf.PyObjectEntity"
  ]
}

**Additional Topics:** User Interface

### frameworks.wulf.view.view.PyObjectView.addChild

- Type: method
- Evidence Levels: CONFIRMED

**Documentation:**

addChild(self: _wulf.PyObjectView, arg0: int, arg1: _wulf.PyObjectView, arg2: bool) -> None

**Attributes and Metadata (JSON):**

{
  "owner_class": "frameworks.wulf.view.view.PyObjectView"
}

**Additional Topics:** User Interface

### frameworks.wulf.view.view.PyObjectView.checkViewFlags

- Type: method
- Evidence Levels: CONFIRMED

**Documentation:**

checkViewFlags(self: _wulf.PyObjectView, arg0: int) -> bool

**Attributes and Metadata (JSON):**

{
  "owner_class": "frameworks.wulf.view.view.PyObjectView"
}

**Additional Topics:** User Interface

### frameworks.wulf.view.view.PyObjectView.destroy

- Type: method
- Evidence Levels: CONFIRMED

**Documentation:**

destroy(self: _wulf.PyObjectView) -> None

**Attributes and Metadata (JSON):**

{
  "owner_class": "frameworks.wulf.view.view.PyObjectView"
}

**Additional Topics:** Damage and Destruction, User Interface

### frameworks.wulf.view.view.PyObjectView.getChild

- Type: method
- Evidence Levels: CONFIRMED

**Documentation:**

getChild(self: _wulf.PyObjectView, arg0: int) -> BW::ScriptObject

**Attributes and Metadata (JSON):**

{
  "owner_class": "frameworks.wulf.view.view.PyObjectView"
}

**Additional Topics:** User Interface

### frameworks.wulf.view.view.PyObjectView.getParent

- Type: method
- Evidence Levels: CONFIRMED

**Documentation:**

getParent(self: _wulf.PyObjectView) -> BW::ScriptObject

**Attributes and Metadata (JSON):**

{
  "owner_class": "frameworks.wulf.view.view.PyObjectView"
}

**Additional Topics:** User Interface

### frameworks.wulf.view.view.PyObjectView.getParentWindow

- Type: method
- Evidence Levels: CONFIRMED

**Documentation:**

getParentWindow(self: _wulf.PyObjectView) -> BW::ScriptObject

**Attributes and Metadata (JSON):**

{
  "owner_class": "frameworks.wulf.view.view.PyObjectView"
}

**Additional Topics:** User Interface

### frameworks.wulf.view.view.PyObjectView.getSubView

- Type: method
- Evidence Levels: CONFIRMED

**Documentation:**

getSubView(self: _wulf.PyObjectView, arg0: int) -> BW::ScriptObject

**Attributes and Metadata (JSON):**

{
  "owner_class": "frameworks.wulf.view.view.PyObjectView"
}

**Additional Topics:** User Interface

### frameworks.wulf.view.view.PyObjectView.getWindow

- Type: method
- Evidence Levels: CONFIRMED

**Documentation:**

getWindow(self: _wulf.PyObjectView) -> BW::ScriptObject

**Attributes and Metadata (JSON):**

{
  "owner_class": "frameworks.wulf.view.view.PyObjectView"
}

**Additional Topics:** User Interface

### frameworks.wulf.view.view.PyObjectView.layoutID

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "frameworks.wulf.view.view.PyObjectView"
}

**Additional Topics:** User Interface

### frameworks.wulf.view.view.PyObjectView.load

- Type: method
- Evidence Levels: CONFIRMED

**Documentation:**

load(self: _wulf.PyObjectView) -> None

**Attributes and Metadata (JSON):**

{
  "owner_class": "frameworks.wulf.view.view.PyObjectView"
}

**Additional Topics:** User Interface

### frameworks.wulf.view.view.PyObjectView.removeChild

- Type: method
- Evidence Levels: CONFIRMED

**Documentation:**

removeChild(self: _wulf.PyObjectView, arg0: int, arg1: bool) -> BW::ScriptObject

**Attributes and Metadata (JSON):**

{
  "owner_class": "frameworks.wulf.view.view.PyObjectView"
}

**Additional Topics:** User Interface

### frameworks.wulf.view.view.PyObjectView.setSubView

- Type: method
- Evidence Levels: CONFIRMED

**Documentation:**

setSubView(self: _wulf.PyObjectView, arg0: int, arg1: _wulf.PyObjectView, arg2: int) -> bool

**Attributes and Metadata (JSON):**

{
  "owner_class": "frameworks.wulf.view.view.PyObjectView"
}

**Additional Topics:** User Interface

### frameworks.wulf.view.view.PyObjectView.sharedLayoutID

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "frameworks.wulf.view.view.PyObjectView"
}

**Additional Topics:** User Interface

### frameworks.wulf.view.view.PyObjectView.uniqueID

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "frameworks.wulf.view.view.PyObjectView"
}

**Additional Topics:** User Interface

### frameworks.wulf.view.view.PyObjectView.viewFlags

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "frameworks.wulf.view.view.PyObjectView"
}

**Additional Topics:** User Interface

### frameworks.wulf.view.view.PyObjectView.viewModel

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "frameworks.wulf.view.view.PyObjectView"
}

**Additional Topics:** Battle Modes and Scenarios, User Interface

### frameworks.wulf.view.view.PyObjectView.viewStatus

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "frameworks.wulf.view.view.PyObjectView"
}

**Additional Topics:** User Interface

### frameworks.wulf.view.view.PyObjectViewSettings

- Type: class
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "attribute_count": 8, 
  "attribute_names": [
    "flags", 
    "layoutID", 
    "model", 
    "sharedLayoutID"
  ], 
  "bases": [
    "pybind11_builtins.pybind11_object"
  ]
}

**Additional Topics:** User Interface, Resources and Configuration, XML and Game Configuration

### frameworks.wulf.view.view.PyObjectViewSettings.flags

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": true, 
  "owner_class": "frameworks.wulf.view.view.PyObjectViewSettings"
}

**Additional Topics:** User Interface, Resources and Configuration, XML and Game Configuration

### frameworks.wulf.view.view.PyObjectViewSettings.layoutID

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": true, 
  "owner_class": "frameworks.wulf.view.view.PyObjectViewSettings"
}

**Additional Topics:** User Interface, Resources and Configuration, XML and Game Configuration

### frameworks.wulf.view.view.PyObjectViewSettings.model

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": true, 
  "owner_class": "frameworks.wulf.view.view.PyObjectViewSettings"
}

**Additional Topics:** Battle Modes and Scenarios, User Interface, Resources and Configuration, XML and Game Configuration

### frameworks.wulf.view.view.PyObjectViewSettings.sharedLayoutID

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": true, 
  "owner_class": "frameworks.wulf.view.view.PyObjectViewSettings"
}

**Additional Topics:** User Interface, Resources and Configuration, XML and Game Configuration

### frameworks.wulf.view.view.ShowingStatus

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

**Additional Topics:** User Interface

### frameworks.wulf.view.view.ShowingStatus._member_type_

- Type: method
- Evidence Levels: CONFIRMED

**Documentation:**

The most base type

**Attributes and Metadata (JSON):**

{
  "owner_class": "frameworks.wulf.view.view.ShowingStatus"
}

**Additional Topics:** User Interface

### frameworks.wulf.view.view.SoftException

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

**Additional Topics:** User Interface, Logging and Diagnostics

### frameworks.wulf.view.view.TViewModel

- Type: function
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "callable": true
}

**Additional Topics:** Battle Modes and Scenarios, User Interface

### frameworks.wulf.view.view.View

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

**Additional Topics:** User Interface

### frameworks.wulf.view.view.View._cFini

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "frameworks.wulf.view.view.View"
}

**Additional Topics:** User Interface

### frameworks.wulf.view.view.View._cFocusChanged

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, focused)

**Attributes and Metadata (JSON):**

{
  "owner_class": "frameworks.wulf.view.view.View"
}

**Additional Topics:** User Interface

### frameworks.wulf.view.view.View._cInit

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "frameworks.wulf.view.view.View"
}

**Additional Topics:** User Interface

### frameworks.wulf.view.view.View._cOnViewEventReceived

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, cppObject)

**Attributes and Metadata (JSON):**

{
  "owner_class": "frameworks.wulf.view.view.View"
}

**Additional Topics:** Events and Handlers, User Interface

### frameworks.wulf.view.view.View._cReady

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "frameworks.wulf.view.view.View"
}

**Additional Topics:** User Interface

### frameworks.wulf.view.view.View._cShowingStatusChanged

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, oldStatus, newStatus)

**Attributes and Metadata (JSON):**

{
  "owner_class": "frameworks.wulf.view.view.View"
}

**Additional Topics:** User Interface

### frameworks.wulf.view.view.View._cViewStatusChanged

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, oldStatus, newStatus)

**Attributes and Metadata (JSON):**

{
  "owner_class": "frameworks.wulf.view.view.View"
}

**Additional Topics:** User Interface

### frameworks.wulf.view.view.View._finalize

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "frameworks.wulf.view.view.View"
}

**Additional Topics:** User Interface

### frameworks.wulf.view.view.View._initialize

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, *args, **kwargs)

**Attributes and Metadata (JSON):**

{
  "owner_class": "frameworks.wulf.view.view.View"
}

**Additional Topics:** User Interface

### frameworks.wulf.view.view.View._onFocus

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, focused)

**Attributes and Metadata (JSON):**

{
  "owner_class": "frameworks.wulf.view.view.View"
}

**Additional Topics:** User Interface

### frameworks.wulf.view.view.View._onHidden

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "frameworks.wulf.view.view.View"
}

**Additional Topics:** User Interface

### frameworks.wulf.view.view.View._onLoaded

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, *args, **kwargs)

**Attributes and Metadata (JSON):**

{
  "owner_class": "frameworks.wulf.view.view.View"
}

**Additional Topics:** User Interface

### frameworks.wulf.view.view.View._onLoading

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, *args, **kwargs)

**Attributes and Metadata (JSON):**

{
  "owner_class": "frameworks.wulf.view.view.View"
}

**Additional Topics:** User Interface

### frameworks.wulf.view.view.View._onReady

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "frameworks.wulf.view.view.View"
}

**Additional Topics:** User Interface

### frameworks.wulf.view.view.View._onShown

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "frameworks.wulf.view.view.View"
}

**Additional Topics:** User Interface

### frameworks.wulf.view.view.View._swapShowingStates

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, oldStatus, newStatus)

**Attributes and Metadata (JSON):**

{
  "owner_class": "frameworks.wulf.view.view.View"
}

**Additional Topics:** User Interface

### frameworks.wulf.view.view.View._swapStates

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, oldStatus, newStatus)

**Attributes and Metadata (JSON):**

{
  "owner_class": "frameworks.wulf.view.view.View"
}

**Additional Topics:** User Interface

### frameworks.wulf.view.view.View.addChild

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "frameworks.wulf.view.view.View"
}

**Additional Topics:** User Interface

### frameworks.wulf.view.view.View.canBeClosed

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "frameworks.wulf.view.view.View"
}

**Additional Topics:** User Interface

### frameworks.wulf.view.view.View.checkViewFlags

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, flags)

**Attributes and Metadata (JSON):**

{
  "owner_class": "frameworks.wulf.view.view.View"
}

**Additional Topics:** User Interface

### frameworks.wulf.view.view.View.createContextMenu

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, event)

**Attributes and Metadata (JSON):**

{
  "owner_class": "frameworks.wulf.view.view.View"
}

**Additional Topics:** User Interface, Localization and Text

### frameworks.wulf.view.view.View.createPopOver

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, event)

**Attributes and Metadata (JSON):**

{
  "owner_class": "frameworks.wulf.view.view.View"
}

**Additional Topics:** User Interface

### frameworks.wulf.view.view.View.createToolTip

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, event)

**Attributes and Metadata (JSON):**

{
  "owner_class": "frameworks.wulf.view.view.View"
}

**Additional Topics:** User Interface

### frameworks.wulf.view.view.View.destroy

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "frameworks.wulf.view.view.View"
}

**Additional Topics:** Damage and Destruction, User Interface

### frameworks.wulf.view.view.View.destroyWindow

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "frameworks.wulf.view.view.View"
}

**Additional Topics:** User Interface, Damage and Destruction

### frameworks.wulf.view.view.View.getChild

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, childId)

**Attributes and Metadata (JSON):**

{
  "owner_class": "frameworks.wulf.view.view.View"
}

**Additional Topics:** User Interface

### frameworks.wulf.view.view.View.getChildView

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, resourceID)

**Attributes and Metadata (JSON):**

{
  "owner_class": "frameworks.wulf.view.view.View"
}

**Additional Topics:** User Interface

### frameworks.wulf.view.view.View.getParentView

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "frameworks.wulf.view.view.View"
}

**Additional Topics:** User Interface

### frameworks.wulf.view.view.View.getParentWindow

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "frameworks.wulf.view.view.View"
}

**Additional Topics:** User Interface

### frameworks.wulf.view.view.View.getViewModel

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "frameworks.wulf.view.view.View"
}

**Additional Topics:** Battle Modes and Scenarios, User Interface

### frameworks.wulf.view.view.View.getWindow

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "frameworks.wulf.view.view.View"
}

**Additional Topics:** User Interface

### frameworks.wulf.view.view.View.hide

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "frameworks.wulf.view.view.View"
}

**Additional Topics:** User Interface

### frameworks.wulf.view.view.View.isFocused

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "frameworks.wulf.view.view.View"
}

**Additional Topics:** User Interface

### frameworks.wulf.view.view.View.layer

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "frameworks.wulf.view.view.View"
}

**Additional Topics:** User Interface

### frameworks.wulf.view.view.View.layoutID

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "frameworks.wulf.view.view.View"
}

**Additional Topics:** User Interface

### frameworks.wulf.view.view.View.load

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "frameworks.wulf.view.view.View"
}

**Additional Topics:** User Interface

### frameworks.wulf.view.view.View.removeChild

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "frameworks.wulf.view.view.View"
}

**Additional Topics:** User Interface

### frameworks.wulf.view.view.View.setChildView

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "frameworks.wulf.view.view.View"
}

**Additional Topics:** User Interface

### frameworks.wulf.view.view.View.sharedLayoutID

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "frameworks.wulf.view.view.View"
}

**Additional Topics:** User Interface

### frameworks.wulf.view.view.View.show

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "frameworks.wulf.view.view.View"
}

**Additional Topics:** User Interface

### frameworks.wulf.view.view.View.showingStatus

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "frameworks.wulf.view.view.View"
}

**Additional Topics:** User Interface

### frameworks.wulf.view.view.View.soundManager

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "frameworks.wulf.view.view.View"
}

**Additional Topics:** Sound and Audio, User Interface

### frameworks.wulf.view.view.View.uniqueID

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "frameworks.wulf.view.view.View"
}

**Additional Topics:** User Interface

### frameworks.wulf.view.view.View.viewFlags

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "frameworks.wulf.view.view.View"
}

**Additional Topics:** User Interface

### frameworks.wulf.view.view.View.viewStatus

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "frameworks.wulf.view.view.View"
}

**Additional Topics:** User Interface

### frameworks.wulf.view.view.ViewEvent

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

**Additional Topics:** Events and Handlers, User Interface

### frameworks.wulf.view.view.ViewEvent.bbox

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "frameworks.wulf.view.view.ViewEvent"
}

**Additional Topics:** Events and Handlers, User Interface

### frameworks.wulf.view.view.ViewEvent.contentID

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "frameworks.wulf.view.view.ViewEvent"
}

**Additional Topics:** Events and Handlers, User Interface

### frameworks.wulf.view.view.ViewEvent.decoratorID

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "frameworks.wulf.view.view.ViewEvent"
}

**Additional Topics:** Events and Handlers, User Interface, Python API and Object Model

### frameworks.wulf.view.view.ViewEvent.direction

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "frameworks.wulf.view.view.ViewEvent"
}

**Additional Topics:** Events and Handlers, User Interface

### frameworks.wulf.view.view.ViewEvent.eventType

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "frameworks.wulf.view.view.ViewEvent"
}

**Additional Topics:** Events and Handlers, User Interface

### frameworks.wulf.view.view.ViewEvent.getArgument

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "frameworks.wulf.view.view.ViewEvent"
}

**Additional Topics:** Events and Handlers, User Interface

### frameworks.wulf.view.view.ViewEvent.hasArgument

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, name)

**Attributes and Metadata (JSON):**

{
  "owner_class": "frameworks.wulf.view.view.ViewEvent"
}

**Additional Topics:** Events and Handlers, User Interface

### frameworks.wulf.view.view.ViewEvent.isOn

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "frameworks.wulf.view.view.ViewEvent"
}

**Additional Topics:** Events and Handlers, User Interface

### frameworks.wulf.view.view.ViewEvent.mouse

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "frameworks.wulf.view.view.ViewEvent"
}

**Additional Topics:** Events and Handlers, User Interface, Controls and Input

### frameworks.wulf.view.view.ViewEvent.targetViewID

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "frameworks.wulf.view.view.ViewEvent"
}

**Additional Topics:** Events and Handlers, User Interface

### frameworks.wulf.view.view.ViewEventType

- Type: class
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "attribute_count": 7, 
  "attribute_names": [
    "CONTEXT_MENU", 
    "DROP_DOWN", 
    "POP_OVER", 
    "TOOLTIP", 
    "UNDEFINED"
  ], 
  "bases": [
    "shared_utils.CONST_CONTAINER"
  ]
}

**Additional Topics:** Events and Handlers, User Interface

### frameworks.wulf.view.view.ViewFlags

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

**Additional Topics:** User Interface

### frameworks.wulf.view.view.ViewFlags.getViewType

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (cls, flags)

**Attributes and Metadata (JSON):**

{
  "owner_class": "frameworks.wulf.view.view.ViewFlags"
}

**Additional Topics:** User Interface

### frameworks.wulf.view.view.ViewModel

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

**Additional Topics:** Battle Modes and Scenarios, User Interface

### frameworks.wulf.view.view.ViewModel._addArrayProperty

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "frameworks.wulf.view.view.ViewModel"
}

**Additional Topics:** Battle Modes and Scenarios, User Interface

### frameworks.wulf.view.view.ViewModel._addBoolProperty

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "frameworks.wulf.view.view.ViewModel"
}

**Additional Topics:** Battle Modes and Scenarios, User Interface

### frameworks.wulf.view.view.ViewModel._addCommand

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, name)

**Attributes and Metadata (JSON):**

{
  "owner_class": "frameworks.wulf.view.view.ViewModel"
}

**Additional Topics:** Battle Modes and Scenarios, User Interface

### frameworks.wulf.view.view.ViewModel._addMapProperty

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, name, value)

**Attributes and Metadata (JSON):**

{
  "owner_class": "frameworks.wulf.view.view.ViewModel"
}

**Additional Topics:** Battle Modes and Scenarios, User Interface

### frameworks.wulf.view.view.ViewModel._addNumberProperty

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "frameworks.wulf.view.view.ViewModel"
}

**Additional Topics:** Battle Modes and Scenarios, User Interface

### frameworks.wulf.view.view.ViewModel._addProperty

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, name, propertyType, defaultValue)

**Attributes and Metadata (JSON):**

{
  "owner_class": "frameworks.wulf.view.view.ViewModel"
}

**Additional Topics:** Battle Modes and Scenarios, User Interface

### frameworks.wulf.view.view.ViewModel._addPropertyAsPyObjectEntity

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "frameworks.wulf.view.view.ViewModel"
}

**Additional Topics:** Battle Modes and Scenarios, BigWorld Engine, Entities and Components, User Interface

### frameworks.wulf.view.view.ViewModel._addRealProperty

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "frameworks.wulf.view.view.ViewModel"
}

**Additional Topics:** Battle Modes and Scenarios, User Interface

### frameworks.wulf.view.view.ViewModel._addResourceProperty

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, name, defaultValue)

**Attributes and Metadata (JSON):**

{
  "owner_class": "frameworks.wulf.view.view.ViewModel"
}

**Additional Topics:** Battle Modes and Scenarios, User Interface, Resources and Configuration

### frameworks.wulf.view.view.ViewModel._addStringProperty

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "frameworks.wulf.view.view.ViewModel"
}

**Additional Topics:** Battle Modes and Scenarios, User Interface

### frameworks.wulf.view.view.ViewModel._addViewModelProperty

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, name, defaultValue)

**Attributes and Metadata (JSON):**

{
  "owner_class": "frameworks.wulf.view.view.ViewModel"
}

**Additional Topics:** Battle Modes and Scenarios, User Interface

### frameworks.wulf.view.view.ViewModel._addViewProperty

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "frameworks.wulf.view.view.ViewModel"
}

**Additional Topics:** Battle Modes and Scenarios, User Interface

### frameworks.wulf.view.view.ViewModel._getArray

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, index)

**Attributes and Metadata (JSON):**

{
  "owner_class": "frameworks.wulf.view.view.ViewModel"
}

**Additional Topics:** Battle Modes and Scenarios, User Interface

### frameworks.wulf.view.view.ViewModel._getBool

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, index)

**Attributes and Metadata (JSON):**

{
  "owner_class": "frameworks.wulf.view.view.ViewModel"
}

**Additional Topics:** Battle Modes and Scenarios, User Interface

### frameworks.wulf.view.view.ViewModel._getMap

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, index)

**Attributes and Metadata (JSON):**

{
  "owner_class": "frameworks.wulf.view.view.ViewModel"
}

**Additional Topics:** Battle Modes and Scenarios, User Interface

### frameworks.wulf.view.view.ViewModel._getNumber

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, index)

**Attributes and Metadata (JSON):**

{
  "owner_class": "frameworks.wulf.view.view.ViewModel"
}

**Additional Topics:** Battle Modes and Scenarios, User Interface

### frameworks.wulf.view.view.ViewModel._getReal

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, index)

**Attributes and Metadata (JSON):**

{
  "owner_class": "frameworks.wulf.view.view.ViewModel"
}

**Additional Topics:** Battle Modes and Scenarios, User Interface

### frameworks.wulf.view.view.ViewModel._getResource

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, index)

**Attributes and Metadata (JSON):**

{
  "owner_class": "frameworks.wulf.view.view.ViewModel"
}

**Additional Topics:** Battle Modes and Scenarios, User Interface, Resources and Configuration

### frameworks.wulf.view.view.ViewModel._getString

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, index)

**Attributes and Metadata (JSON):**

{
  "owner_class": "frameworks.wulf.view.view.ViewModel"
}

**Additional Topics:** Battle Modes and Scenarios, User Interface

### frameworks.wulf.view.view.ViewModel._getValue

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, index, propertyType)

**Attributes and Metadata (JSON):**

{
  "owner_class": "frameworks.wulf.view.view.ViewModel"
}

**Additional Topics:** Battle Modes and Scenarios, User Interface

### frameworks.wulf.view.view.ViewModel._getView

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, index)

**Attributes and Metadata (JSON):**

{
  "owner_class": "frameworks.wulf.view.view.ViewModel"
}

**Additional Topics:** Battle Modes and Scenarios, User Interface

### frameworks.wulf.view.view.ViewModel._getViewModel

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, index)

**Attributes and Metadata (JSON):**

{
  "owner_class": "frameworks.wulf.view.view.ViewModel"
}

**Additional Topics:** Battle Modes and Scenarios, User Interface

### frameworks.wulf.view.view.ViewModel._initialize

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "frameworks.wulf.view.view.ViewModel"
}

**Additional Topics:** Battle Modes and Scenarios, User Interface

### frameworks.wulf.view.view.ViewModel._setArray

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, index, value)

**Attributes and Metadata (JSON):**

{
  "owner_class": "frameworks.wulf.view.view.ViewModel"
}

**Additional Topics:** Battle Modes and Scenarios, User Interface

### frameworks.wulf.view.view.ViewModel._setBool

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, index, value)

**Attributes and Metadata (JSON):**

{
  "owner_class": "frameworks.wulf.view.view.ViewModel"
}

**Additional Topics:** Battle Modes and Scenarios, User Interface

### frameworks.wulf.view.view.ViewModel._setMap

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, index, value)

**Attributes and Metadata (JSON):**

{
  "owner_class": "frameworks.wulf.view.view.ViewModel"
}

**Additional Topics:** Battle Modes and Scenarios, User Interface

### frameworks.wulf.view.view.ViewModel._setNumber

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, index, value)

**Attributes and Metadata (JSON):**

{
  "owner_class": "frameworks.wulf.view.view.ViewModel"
}

**Additional Topics:** Battle Modes and Scenarios, User Interface

### frameworks.wulf.view.view.ViewModel._setReal

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, index, value)

**Attributes and Metadata (JSON):**

{
  "owner_class": "frameworks.wulf.view.view.ViewModel"
}

**Additional Topics:** Battle Modes and Scenarios, User Interface

### frameworks.wulf.view.view.ViewModel._setResource

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, index, value)

**Attributes and Metadata (JSON):**

{
  "owner_class": "frameworks.wulf.view.view.ViewModel"
}

**Additional Topics:** Battle Modes and Scenarios, User Interface, Resources and Configuration

### frameworks.wulf.view.view.ViewModel._setString

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, index, value)

**Attributes and Metadata (JSON):**

{
  "owner_class": "frameworks.wulf.view.view.ViewModel"
}

**Additional Topics:** Battle Modes and Scenarios, User Interface

### frameworks.wulf.view.view.ViewModel._setValue

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, index, propertyType, value)

**Attributes and Metadata (JSON):**

{
  "owner_class": "frameworks.wulf.view.view.ViewModel"
}

**Additional Topics:** Battle Modes and Scenarios, User Interface

### frameworks.wulf.view.view.ViewModel._setView

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, index, pyValue)

**Attributes and Metadata (JSON):**

{
  "owner_class": "frameworks.wulf.view.view.ViewModel"
}

**Additional Topics:** Battle Modes and Scenarios, User Interface

### frameworks.wulf.view.view.ViewModel._setViewModel

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, index, value)

**Attributes and Metadata (JSON):**

{
  "owner_class": "frameworks.wulf.view.view.ViewModel"
}

**Additional Topics:** Battle Modes and Scenarios, User Interface

### frameworks.wulf.view.view.ViewModel.commit

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "frameworks.wulf.view.view.ViewModel"
}

**Additional Topics:** Battle Modes and Scenarios, User Interface

### frameworks.wulf.view.view.ViewModel.hold

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "frameworks.wulf.view.view.ViewModel"
}

**Additional Topics:** Battle Modes and Scenarios, User Interface

### frameworks.wulf.view.view.ViewModel.rollback

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "frameworks.wulf.view.view.ViewModel"
}

**Additional Topics:** Battle Modes and Scenarios, User Interface

### frameworks.wulf.view.view.ViewModel.transaction

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (*args, **kwds)

**Attributes and Metadata (JSON):**

{
  "owner_class": "frameworks.wulf.view.view.ViewModel"
}

**Additional Topics:** Battle Modes and Scenarios, User Interface, Store and Purchases

### frameworks.wulf.view.view.ViewSettings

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

**Additional Topics:** User Interface, Resources and Configuration, XML and Game Configuration

### frameworks.wulf.view.view.ViewSettings.clear

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "frameworks.wulf.view.view.ViewSettings"
}

**Additional Topics:** User Interface, Resources and Configuration, XML and Game Configuration

### frameworks.wulf.view.view.ViewSettings.flags

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": true, 
  "owner_class": "frameworks.wulf.view.view.ViewSettings"
}

**Additional Topics:** User Interface, Resources and Configuration, XML and Game Configuration

### frameworks.wulf.view.view.ViewSettings.layoutID

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": true, 
  "owner_class": "frameworks.wulf.view.view.ViewSettings"
}

**Additional Topics:** User Interface, Resources and Configuration, XML and Game Configuration

### frameworks.wulf.view.view.ViewSettings.model

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": true, 
  "owner_class": "frameworks.wulf.view.view.ViewSettings"
}

**Additional Topics:** Battle Modes and Scenarios, User Interface, Resources and Configuration, XML and Game Configuration

### frameworks.wulf.view.view.ViewSettings.proxy

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "frameworks.wulf.view.view.ViewSettings"
}

**Additional Topics:** User Interface, Resources and Configuration, XML and Game Configuration

### frameworks.wulf.view.view.ViewSettings.sharedLayoutID

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": true, 
  "owner_class": "frameworks.wulf.view.view.ViewSettings"
}

**Additional Topics:** User Interface, Resources and Configuration, XML and Game Configuration

### frameworks.wulf.view.view.ViewSoundExtension

- Type: class
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "attribute_count": 10, 
  "attribute_names": [
    "_ViewSoundExtension__commonSoundManagers", 
    "destroySoundManager", 
    "initSoundManager", 
    "soundManager", 
    "startSoundSpace"
  ], 
  "bases": [
    "__builtin__.object"
  ]
}

**Additional Topics:** Sound and Audio, User Interface

### frameworks.wulf.view.view.ViewSoundExtension.destroySoundManager

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "frameworks.wulf.view.view.ViewSoundExtension"
}

**Additional Topics:** Sound and Audio, Damage and Destruction, User Interface

### frameworks.wulf.view.view.ViewSoundExtension.initSoundManager

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "frameworks.wulf.view.view.ViewSoundExtension"
}

**Additional Topics:** Sound and Audio, User Interface

### frameworks.wulf.view.view.ViewSoundExtension.soundManager

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "frameworks.wulf.view.view.ViewSoundExtension"
}

**Additional Topics:** Sound and Audio, User Interface

### frameworks.wulf.view.view.ViewSoundExtension.startSoundSpace

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "frameworks.wulf.view.view.ViewSoundExtension"
}

**Additional Topics:** Sound and Audio, User Interface

### frameworks.wulf.view.view.ViewStatus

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

**Additional Topics:** User Interface

### frameworks.wulf.view.view._logger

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

**Additional Topics:** User Interface, Logging and Diagnostics

### frameworks.wulf.view.view.getProxy

- Type: function
- Evidence Levels: CONFIRMED
- Signature: (object_)

**Attributes and Metadata (JSON):**

{
  "callable": true
}

**Additional Topics:** User Interface

## Relationships

- frameworks.wulf.view.view.PyObjectViewSettings - **INHERITS** -> pybind11_builtins.pybind11_object (Runtime class __bases__)
- frameworks.wulf.view.view.PyObjectViewSettings - **DECLARES_PROPERTY** -> frameworks.wulf.view.view.PyObjectViewSettings.layoutID (Runtime property descriptor)
- frameworks.wulf.view.view.PyObjectViewSettings - **DECLARES_PROPERTY** -> frameworks.wulf.view.view.PyObjectViewSettings.flags (Runtime property descriptor)
- frameworks.wulf.view.view.PyObjectViewSettings - **DECLARES_PROPERTY** -> frameworks.wulf.view.view.PyObjectViewSettings.model (Runtime property descriptor)
- frameworks.wulf.view.view.PyObjectViewSettings - **DECLARES_PROPERTY** -> frameworks.wulf.view.view.PyObjectViewSettings.sharedLayoutID (Runtime property descriptor)
- frameworks.wulf.view.view.ViewModel - **INHERITS** -> __builtin__.object (Runtime class __bases__)
- frameworks.wulf.view.view.ViewModel - **DECLARES_METHOD** -> frameworks.wulf.view.view.ViewModel._setReal (Runtime class dictionary)
- frameworks.wulf.view.view.ViewModel - **DECLARES_METHOD** -> frameworks.wulf.view.view.ViewModel._getBool (Runtime class dictionary)
- frameworks.wulf.view.view.ViewModel - **DECLARES_METHOD** -> frameworks.wulf.view.view.ViewModel._getMap (Runtime class dictionary)
- frameworks.wulf.view.view.ViewModel - **DECLARES_METHOD** -> frameworks.wulf.view.view.ViewModel._getValue (Runtime class dictionary)
- frameworks.wulf.view.view.ViewModel - **DECLARES_METHOD** -> frameworks.wulf.view.view.ViewModel._addResourceProperty (Runtime class dictionary)
- frameworks.wulf.view.view.ViewModel - **DECLARES_METHOD** -> frameworks.wulf.view.view.ViewModel._addCommand (Runtime class dictionary)
- frameworks.wulf.view.view.ViewModel - **DECLARES_METHOD** -> frameworks.wulf.view.view.ViewModel._getViewModel (Runtime class dictionary)
- frameworks.wulf.view.view.ViewModel - **DECLARES_METHOD** -> frameworks.wulf.view.view.ViewModel._addStringProperty (Runtime class dictionary)
- frameworks.wulf.view.view.ViewModel - **DECLARES_METHOD** -> frameworks.wulf.view.view.ViewModel._setArray (Runtime class dictionary)
- frameworks.wulf.view.view.ViewModel - **DECLARES_METHOD** -> frameworks.wulf.view.view.ViewModel._setResource (Runtime class dictionary)
- frameworks.wulf.view.view.ViewModel - **DECLARES_METHOD** -> frameworks.wulf.view.view.ViewModel._getArray (Runtime class dictionary)
- frameworks.wulf.view.view.ViewModel - **DECLARES_METHOD** -> frameworks.wulf.view.view.ViewModel._getNumber (Runtime class dictionary)
- frameworks.wulf.view.view.ViewModel - **DECLARES_METHOD** -> frameworks.wulf.view.view.ViewModel._addMapProperty (Runtime class dictionary)
- frameworks.wulf.view.view.ViewModel - **DECLARES_METHOD** -> frameworks.wulf.view.view.ViewModel._addProperty (Runtime class dictionary)
- frameworks.wulf.view.view.ViewModel - **DECLARES_METHOD** -> frameworks.wulf.view.view.ViewModel._setNumber (Runtime class dictionary)
- frameworks.wulf.view.view.ViewModel - **DECLARES_METHOD** -> frameworks.wulf.view.view.ViewModel._setView (Runtime class dictionary)
- frameworks.wulf.view.view.ViewModel - **DECLARES_METHOD** -> frameworks.wulf.view.view.ViewModel.rollback (Runtime class dictionary)
- frameworks.wulf.view.view.ViewModel - **DECLARES_METHOD** -> frameworks.wulf.view.view.ViewModel._addArrayProperty (Runtime class dictionary)
- frameworks.wulf.view.view.ViewModel - **DECLARES_METHOD** -> frameworks.wulf.view.view.ViewModel._getView (Runtime class dictionary)
- frameworks.wulf.view.view.ViewModel - **DECLARES_METHOD** -> frameworks.wulf.view.view.ViewModel._addRealProperty (Runtime class dictionary)
- frameworks.wulf.view.view.ViewModel - **DECLARES_METHOD** -> frameworks.wulf.view.view.ViewModel._addNumberProperty (Runtime class dictionary)
- frameworks.wulf.view.view.ViewModel - **DECLARES_METHOD** -> frameworks.wulf.view.view.ViewModel._setMap (Runtime class dictionary)
- frameworks.wulf.view.view.ViewModel - **DECLARES_METHOD** -> frameworks.wulf.view.view.ViewModel._setString (Runtime class dictionary)
- frameworks.wulf.view.view.ViewModel - **DECLARES_METHOD** -> frameworks.wulf.view.view.ViewModel._getResource (Runtime class dictionary)
- frameworks.wulf.view.view.ViewModel - **DECLARES_METHOD** -> frameworks.wulf.view.view.ViewModel._addPropertyAsPyObjectEntity (Runtime class dictionary)
- frameworks.wulf.view.view.ViewModel - **DECLARES_METHOD** -> frameworks.wulf.view.view.ViewModel._getString (Runtime class dictionary)
- frameworks.wulf.view.view.ViewModel - **DECLARES_METHOD** -> frameworks.wulf.view.view.ViewModel.hold (Runtime class dictionary)
- frameworks.wulf.view.view.ViewModel - **DECLARES_METHOD** -> frameworks.wulf.view.view.ViewModel._setBool (Runtime class dictionary)
- frameworks.wulf.view.view.ViewModel - **DECLARES_METHOD** -> frameworks.wulf.view.view.ViewModel._addViewModelProperty (Runtime class dictionary)
- frameworks.wulf.view.view.ViewModel - **DECLARES_METHOD** -> frameworks.wulf.view.view.ViewModel.transaction (Runtime class dictionary)
- frameworks.wulf.view.view.ViewModel - **DECLARES_METHOD** -> frameworks.wulf.view.view.ViewModel._setViewModel (Runtime class dictionary)
- frameworks.wulf.view.view.ViewModel - **DECLARES_METHOD** -> frameworks.wulf.view.view.ViewModel._setValue (Runtime class dictionary)
- frameworks.wulf.view.view.ViewModel - **DECLARES_METHOD** -> frameworks.wulf.view.view.ViewModel._initialize (Runtime class dictionary)
- frameworks.wulf.view.view.ViewModel - **DECLARES_METHOD** -> frameworks.wulf.view.view.ViewModel._getReal (Runtime class dictionary)
- frameworks.wulf.view.view.ViewModel - **DECLARES_METHOD** -> frameworks.wulf.view.view.ViewModel._addBoolProperty (Runtime class dictionary)
- frameworks.wulf.view.view.ViewModel - **DECLARES_METHOD** -> frameworks.wulf.view.view.ViewModel._addViewProperty (Runtime class dictionary)
- frameworks.wulf.view.view.ViewModel - **DECLARES_METHOD** -> frameworks.wulf.view.view.ViewModel.commit (Runtime class dictionary)
- frameworks.wulf.view.view.ShowingStatus - **INHERITS** -> enum.Enum (Runtime class __bases__)
- frameworks.wulf.view.view.ShowingStatus - **DECLARES_METHOD** -> frameworks.wulf.view.view.ShowingStatus._member_type_ (Runtime class dictionary)
- frameworks.wulf.view.view.ViewFlags - **INHERITS** -> shared_utils.CONST_CONTAINER (Runtime class __bases__)
- frameworks.wulf.view.view.ViewFlags - **DECLARES_METHOD** -> frameworks.wulf.view.view.ViewFlags.getViewType (Runtime class dictionary)
- frameworks.wulf.view.view.ChildFlags - **INHERITS** -> shared_utils.CONST_CONTAINER (Runtime class __bases__)
- frameworks.wulf.view.view.PyObjectView - **INHERITS** -> _wulf.PyObjectEntity (Runtime class __bases__)
- frameworks.wulf.view.view.PyObjectView - **DECLARES_PROPERTY** -> frameworks.wulf.view.view.PyObjectView.sharedLayoutID (Runtime property descriptor)
- frameworks.wulf.view.view.PyObjectView - **DECLARES_PROPERTY** -> frameworks.wulf.view.view.PyObjectView.layoutID (Runtime property descriptor)
- frameworks.wulf.view.view.PyObjectView - **DECLARES_PROPERTY** -> frameworks.wulf.view.view.PyObjectView.viewStatus (Runtime property descriptor)
- frameworks.wulf.view.view.PyObjectView - **DECLARES_METHOD** -> frameworks.wulf.view.view.PyObjectView.getParent (Runtime class dictionary)
- frameworks.wulf.view.view.PyObjectView - **DECLARES_PROPERTY** -> frameworks.wulf.view.view.PyObjectView.viewFlags (Runtime property descriptor)
- frameworks.wulf.view.view.PyObjectView - **DECLARES_METHOD** -> frameworks.wulf.view.view.PyObjectView.getChild (Runtime class dictionary)
- frameworks.wulf.view.view.PyObjectView - **DECLARES_PROPERTY** -> frameworks.wulf.view.view.PyObjectView.viewModel (Runtime property descriptor)
- frameworks.wulf.view.view.PyObjectView - **DECLARES_METHOD** -> frameworks.wulf.view.view.PyObjectView.getParentWindow (Runtime class dictionary)
- frameworks.wulf.view.view.PyObjectView - **DECLARES_METHOD** -> frameworks.wulf.view.view.PyObjectView.load (Runtime class dictionary)
- frameworks.wulf.view.view.PyObjectView - **DECLARES_METHOD** -> frameworks.wulf.view.view.PyObjectView.getSubView (Runtime class dictionary)
- frameworks.wulf.view.view.PyObjectView - **DECLARES_METHOD** -> frameworks.wulf.view.view.PyObjectView.removeChild (Runtime class dictionary)
- frameworks.wulf.view.view.PyObjectView - **DECLARES_METHOD** -> frameworks.wulf.view.view.PyObjectView.setSubView (Runtime class dictionary)
- frameworks.wulf.view.view.PyObjectView - **DECLARES_METHOD** -> frameworks.wulf.view.view.PyObjectView.addChild (Runtime class dictionary)
- frameworks.wulf.view.view.PyObjectView - **DECLARES_METHOD** -> frameworks.wulf.view.view.PyObjectView.checkViewFlags (Runtime class dictionary)
- frameworks.wulf.view.view.PyObjectView - **DECLARES_PROPERTY** -> frameworks.wulf.view.view.PyObjectView.uniqueID (Runtime property descriptor)
- frameworks.wulf.view.view.PyObjectView - **DECLARES_METHOD** -> frameworks.wulf.view.view.PyObjectView.getWindow (Runtime class dictionary)
- frameworks.wulf.view.view.PyObjectView - **DECLARES_METHOD** -> frameworks.wulf.view.view.PyObjectView.destroy (Runtime class dictionary)
- frameworks.wulf.view.view.SoftException - **INHERITS** -> exceptions.Exception (Runtime class __bases__)
- frameworks.wulf.view.view.View - **INHERITS** -> frameworks.wulf.py_object_binder.PyObjectEntity (Runtime class __bases__)
- frameworks.wulf.view.view.View - **INHERITS** -> py2to3.patched_typing.Generic (Runtime class __bases__)
- frameworks.wulf.view.view.View - **DECLARES_PROPERTY** -> frameworks.wulf.view.view.View.sharedLayoutID (Runtime property descriptor)
- frameworks.wulf.view.view.View - **DECLARES_PROPERTY** -> frameworks.wulf.view.view.View.layoutID (Runtime property descriptor)
- frameworks.wulf.view.view.View - **DECLARES_PROPERTY** -> frameworks.wulf.view.view.View.layer (Runtime property descriptor)
- frameworks.wulf.view.view.View - **DECLARES_PROPERTY** -> frameworks.wulf.view.view.View.uniqueID (Runtime property descriptor)
- frameworks.wulf.view.view.View - **DECLARES_METHOD** -> frameworks.wulf.view.view.View.getParentWindow (Runtime class dictionary)
- frameworks.wulf.view.view.View - **DECLARES_METHOD** -> frameworks.wulf.view.view.View._cViewStatusChanged (Runtime class dictionary)
- frameworks.wulf.view.view.View - **DECLARES_METHOD** -> frameworks.wulf.view.view.View.createPopOver (Runtime class dictionary)
- frameworks.wulf.view.view.View - **DECLARES_METHOD** -> frameworks.wulf.view.view.View.addChild (Runtime class dictionary)
- frameworks.wulf.view.view.View - **DECLARES_METHOD** -> frameworks.wulf.view.view.View._cInit (Runtime class dictionary)
- frameworks.wulf.view.view.View - **DECLARES_METHOD** -> frameworks.wulf.view.view.View.getWindow (Runtime class dictionary)
- frameworks.wulf.view.view.View - **DECLARES_METHOD** -> frameworks.wulf.view.view.View.getChildView (Runtime class dictionary)
- frameworks.wulf.view.view.View - **DECLARES_METHOD** -> frameworks.wulf.view.view.View._swapShowingStates (Runtime class dictionary)
- frameworks.wulf.view.view.View - **DECLARES_METHOD** -> frameworks.wulf.view.view.View._cFini (Runtime class dictionary)
- frameworks.wulf.view.view.View - **DECLARES_PROPERTY** -> frameworks.wulf.view.view.View.viewFlags (Runtime property descriptor)
- frameworks.wulf.view.view.View - **DECLARES_METHOD** -> frameworks.wulf.view.view.View.hide (Runtime class dictionary)
- frameworks.wulf.view.view.View - **DECLARES_PROPERTY** -> frameworks.wulf.view.view.View.showingStatus (Runtime property descriptor)
- frameworks.wulf.view.view.View - **DECLARES_METHOD** -> frameworks.wulf.view.view.View.createToolTip (Runtime class dictionary)
- frameworks.wulf.view.view.View - **DECLARES_METHOD** -> frameworks.wulf.view.view.View.show (Runtime class dictionary)
- frameworks.wulf.view.view.View - **DECLARES_METHOD** -> frameworks.wulf.view.view.View._cReady (Runtime class dictionary)
- frameworks.wulf.view.view.View - **DECLARES_METHOD** -> frameworks.wulf.view.view.View._onHidden (Runtime class dictionary)
- frameworks.wulf.view.view.View - **DECLARES_METHOD** -> frameworks.wulf.view.view.View.load (Runtime class dictionary)
- frameworks.wulf.view.view.View - **DECLARES_METHOD** -> frameworks.wulf.view.view.View._onReady (Runtime class dictionary)
- frameworks.wulf.view.view.View - **DECLARES_PROPERTY** -> frameworks.wulf.view.view.View.soundManager (Runtime property descriptor)
- frameworks.wulf.view.view.View - **DECLARES_METHOD** -> frameworks.wulf.view.view.View.getChild (Runtime class dictionary)
- frameworks.wulf.view.view.View - **DECLARES_METHOD** -> frameworks.wulf.view.view.View._onShown (Runtime class dictionary)
- frameworks.wulf.view.view.View - **DECLARES_METHOD** -> frameworks.wulf.view.view.View.destroy (Runtime class dictionary)
- frameworks.wulf.view.view.View - **DECLARES_METHOD** -> frameworks.wulf.view.view.View._onLoaded (Runtime class dictionary)
- frameworks.wulf.view.view.View - **DECLARES_METHOD** -> frameworks.wulf.view.view.View._swapStates (Runtime class dictionary)
- frameworks.wulf.view.view.View - **DECLARES_METHOD** -> frameworks.wulf.view.view.View._finalize (Runtime class dictionary)
- frameworks.wulf.view.view.View - **DECLARES_METHOD** -> frameworks.wulf.view.view.View._onFocus (Runtime class dictionary)
- frameworks.wulf.view.view.View - **DECLARES_PROPERTY** -> frameworks.wulf.view.view.View.isFocused (Runtime property descriptor)
- frameworks.wulf.view.view.View - **DECLARES_PROPERTY** -> frameworks.wulf.view.view.View.viewStatus (Runtime property descriptor)
- frameworks.wulf.view.view.View - **DECLARES_METHOD** -> frameworks.wulf.view.view.View.getParentView (Runtime class dictionary)
- frameworks.wulf.view.view.View - **DECLARES_METHOD** -> frameworks.wulf.view.view.View.createContextMenu (Runtime class dictionary)
- frameworks.wulf.view.view.View - **DECLARES_METHOD** -> frameworks.wulf.view.view.View.canBeClosed (Runtime class dictionary)
- frameworks.wulf.view.view.View - **DECLARES_METHOD** -> frameworks.wulf.view.view.View.destroyWindow (Runtime class dictionary)
- frameworks.wulf.view.view.View - **DECLARES_METHOD** -> frameworks.wulf.view.view.View.setChildView (Runtime class dictionary)
- frameworks.wulf.view.view.View - **DECLARES_METHOD** -> frameworks.wulf.view.view.View.getViewModel (Runtime class dictionary)
- frameworks.wulf.view.view.View - **DECLARES_METHOD** -> frameworks.wulf.view.view.View._onLoading (Runtime class dictionary)
- frameworks.wulf.view.view.View - **DECLARES_METHOD** -> frameworks.wulf.view.view.View._initialize (Runtime class dictionary)
- frameworks.wulf.view.view.View - **DECLARES_METHOD** -> frameworks.wulf.view.view.View._cFocusChanged (Runtime class dictionary)
- frameworks.wulf.view.view.View - **DECLARES_METHOD** -> frameworks.wulf.view.view.View.removeChild (Runtime class dictionary)
- frameworks.wulf.view.view.View - **DECLARES_METHOD** -> frameworks.wulf.view.view.View._cOnViewEventReceived (Runtime class dictionary)
- frameworks.wulf.view.view.View - **DECLARES_METHOD** -> frameworks.wulf.view.view.View._cShowingStatusChanged (Runtime class dictionary)
- frameworks.wulf.view.view.View - **DECLARES_METHOD** -> frameworks.wulf.view.view.View.checkViewFlags (Runtime class dictionary)
- frameworks.wulf.view.view.ViewEvent - **INHERITS** -> __builtin__.object (Runtime class __bases__)
- frameworks.wulf.view.view.ViewEvent - **DECLARES_PROPERTY** -> frameworks.wulf.view.view.ViewEvent.direction (Runtime property descriptor)
- frameworks.wulf.view.view.ViewEvent - **DECLARES_METHOD** -> frameworks.wulf.view.view.ViewEvent.getArgument (Runtime class dictionary)
- frameworks.wulf.view.view.ViewEvent - **DECLARES_PROPERTY** -> frameworks.wulf.view.view.ViewEvent.contentID (Runtime property descriptor)
- frameworks.wulf.view.view.ViewEvent - **DECLARES_PROPERTY** -> frameworks.wulf.view.view.ViewEvent.decoratorID (Runtime property descriptor)
- frameworks.wulf.view.view.ViewEvent - **DECLARES_PROPERTY** -> frameworks.wulf.view.view.ViewEvent.bbox (Runtime property descriptor)
- frameworks.wulf.view.view.ViewEvent - **DECLARES_PROPERTY** -> frameworks.wulf.view.view.ViewEvent.isOn (Runtime property descriptor)
- frameworks.wulf.view.view.ViewEvent - **DECLARES_METHOD** -> frameworks.wulf.view.view.ViewEvent.hasArgument (Runtime class dictionary)
- frameworks.wulf.view.view.ViewEvent - **DECLARES_PROPERTY** -> frameworks.wulf.view.view.ViewEvent.eventType (Runtime property descriptor)
- frameworks.wulf.view.view.ViewEvent - **DECLARES_PROPERTY** -> frameworks.wulf.view.view.ViewEvent.mouse (Runtime property descriptor)
- frameworks.wulf.view.view.ViewEvent - **DECLARES_PROPERTY** -> frameworks.wulf.view.view.ViewEvent.targetViewID (Runtime property descriptor)
- frameworks.wulf.view.view - **IMPORTS** -> logging (Runtime module namespace reference)
- frameworks.wulf.view.view.ViewSoundExtension - **INHERITS** -> __builtin__.object (Runtime class __bases__)
- frameworks.wulf.view.view.ViewSoundExtension - **DECLARES_METHOD** -> frameworks.wulf.view.view.ViewSoundExtension.destroySoundManager (Runtime class dictionary)
- frameworks.wulf.view.view.ViewSoundExtension - **DECLARES_METHOD** -> frameworks.wulf.view.view.ViewSoundExtension.initSoundManager (Runtime class dictionary)
- frameworks.wulf.view.view.ViewSoundExtension - **DECLARES_METHOD** -> frameworks.wulf.view.view.ViewSoundExtension.startSoundSpace (Runtime class dictionary)
- frameworks.wulf.view.view.ViewSoundExtension - **DECLARES_PROPERTY** -> frameworks.wulf.view.view.ViewSoundExtension.soundManager (Runtime property descriptor)
- frameworks.wulf.view.view.PyObjectEntity - **INHERITS** -> __builtin__.object (Runtime class __bases__)
- frameworks.wulf.view.view.PyObjectEntity - **DECLARES_METHOD** -> frameworks.wulf.view.view.PyObjectEntity.unbind (Runtime class dictionary)
- frameworks.wulf.view.view.PyObjectEntity - **DECLARES_METHOD** -> frameworks.wulf.view.view.PyObjectEntity.isBound (Runtime class dictionary)
- frameworks.wulf.view.view.PyObjectEntity - **DECLARES_METHOD** -> frameworks.wulf.view.view.PyObjectEntity.bind (Runtime class dictionary)
- frameworks.wulf.view.view.PyObjectEntity - **DECLARES_PROPERTY** -> frameworks.wulf.view.view.PyObjectEntity.proxy (Runtime property descriptor)
- frameworks.wulf.view.view.PyObjectEntity - **DECLARES_METHOD** -> frameworks.wulf.view.view.PyObjectEntity._bind (Runtime class dictionary)
- frameworks.wulf.view.view.PyObjectEntity - **DECLARES_METHOD** -> frameworks.wulf.view.view.PyObjectEntity._unbind (Runtime class dictionary)
- frameworks.wulf.view.view.ViewStatus - **INHERITS** -> shared_utils.CONST_CONTAINER (Runtime class __bases__)
- frameworks.wulf.view.view.ViewEventType - **INHERITS** -> shared_utils.CONST_CONTAINER (Runtime class __bases__)
- frameworks.wulf.view.view - **IMPORTS** -> Event (Runtime module namespace reference)
- frameworks.wulf.view.view - **EXPOSES_RUNTIME_INSTANCE** -> BWLogging.BWLogger (Instance found in module global namespace)
- frameworks.wulf.view.view - **IMPORTS** -> typing (Runtime module namespace reference)
- frameworks.wulf.view.view.ViewSettings - **INHERITS** -> py2to3.patched_typing.Generic (Runtime class __bases__)
- frameworks.wulf.view.view.ViewSettings - **DECLARES_PROPERTY** -> frameworks.wulf.view.view.ViewSettings.sharedLayoutID (Runtime property descriptor)
- frameworks.wulf.view.view.ViewSettings - **DECLARES_PROPERTY** -> frameworks.wulf.view.view.ViewSettings.layoutID (Runtime property descriptor)
- frameworks.wulf.view.view.ViewSettings - **DECLARES_METHOD** -> frameworks.wulf.view.view.ViewSettings.clear (Runtime class dictionary)
- frameworks.wulf.view.view.ViewSettings - **DECLARES_PROPERTY** -> frameworks.wulf.view.view.ViewSettings.flags (Runtime property descriptor)
- frameworks.wulf.view.view.ViewSettings - **DECLARES_PROPERTY** -> frameworks.wulf.view.view.ViewSettings.proxy (Runtime property descriptor)
- frameworks.wulf.view.view.ViewSettings - **DECLARES_PROPERTY** -> frameworks.wulf.view.view.ViewSettings.model (Runtime property descriptor)
- frameworks.wulf.view.view - **IMPORTS** -> py2to3.patched_typing (Runtime module namespace reference)