# frameworks.wulf.windows_system.windows_area

- **Source:** REPL
- **Source Status:** CONFIRMED
- **Topic:** Equipment and Consumables
- **Identifier:** REPL://module/frameworks.wulf.windows_system.windows_area
- **Objects:** 90
- **Updated:** 2026-12-02 10:58:59

## Objects

### frameworks.wulf.windows_system.windows_area

- Type: module
- Evidence Levels: CONFIRMED

**Representation:**

scripts/client/frameworks/wulf/windows_system/windows_area.pyc

**Attributes and Metadata (JSON):**

{
  "attribute_count": 13, 
  "attribute_names": [
    "PositionAnchor", 
    "PyObjectEntity", 
    "PyObjectWindowsArea", 
    "Window", 
    "WindowsArea", 
    "absolute_import", 
    "typing"
  ]
}

**Additional Topics:** Platform and System Integration, User Interface

### frameworks.wulf.windows_system.windows_area.PositionAnchor

- Type: class
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "attribute_count": 6, 
  "attribute_names": [
    "BOTTOM", 
    "LEFT", 
    "RIGHT", 
    "TOP"
  ], 
  "bases": [
    "shared_utils.CONST_CONTAINER"
  ]
}

**Additional Topics:** Platform and System Integration, User Interface

### frameworks.wulf.windows_system.windows_area.PyObjectEntity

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

### frameworks.wulf.windows_system.windows_area.PyObjectEntity._bind

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, cppObject)

**Attributes and Metadata (JSON):**

{
  "owner_class": "frameworks.wulf.windows_system.windows_area.PyObjectEntity"
}

**Additional Topics:** Platform and System Integration, BigWorld Engine, Entities and Components, User Interface

### frameworks.wulf.windows_system.windows_area.PyObjectEntity._unbind

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "frameworks.wulf.windows_system.windows_area.PyObjectEntity"
}

**Additional Topics:** Platform and System Integration, BigWorld Engine, Entities and Components, User Interface

### frameworks.wulf.windows_system.windows_area.PyObjectEntity.bind

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, cppObject)

**Attributes and Metadata (JSON):**

{
  "owner_class": "frameworks.wulf.windows_system.windows_area.PyObjectEntity"
}

**Additional Topics:** Platform and System Integration, BigWorld Engine, Entities and Components, User Interface

### frameworks.wulf.windows_system.windows_area.PyObjectEntity.isBound

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "frameworks.wulf.windows_system.windows_area.PyObjectEntity"
}

**Additional Topics:** Platform and System Integration, BigWorld Engine, Entities and Components, User Interface

### frameworks.wulf.windows_system.windows_area.PyObjectEntity.proxy

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "frameworks.wulf.windows_system.windows_area.PyObjectEntity"
}

**Additional Topics:** Platform and System Integration, BigWorld Engine, Entities and Components, User Interface

### frameworks.wulf.windows_system.windows_area.PyObjectEntity.unbind

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "frameworks.wulf.windows_system.windows_area.PyObjectEntity"
}

**Additional Topics:** Platform and System Integration, BigWorld Engine, Entities and Components, User Interface

### frameworks.wulf.windows_system.windows_area.PyObjectWindowsArea

- Type: class
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "attribute_count": 14, 
  "attribute_names": [
    "addPyWindow", 
    "areaID", 
    "cascadePyWindow", 
    "centerPyWindow", 
    "getFirstPyWindow", 
    "getLastPyWindow", 
    "getNextPyNeighbor", 
    "getPreviousPyNeighbor", 
    "movePyWindow", 
    "removePyWindow"
  ], 
  "bases": [
    "_wulf.PyObjectEntity"
  ]
}

**Additional Topics:** Platform and System Integration, User Interface

### frameworks.wulf.windows_system.windows_area.PyObjectWindowsArea.addPyWindow

- Type: method
- Evidence Levels: CONFIRMED

**Documentation:**

addPyWindow(self: _wulf.PyObjectWindowsArea, arg0: BW::WULF::PyObjectWindow) -> bool

**Attributes and Metadata (JSON):**

{
  "owner_class": "frameworks.wulf.windows_system.windows_area.PyObjectWindowsArea"
}

**Additional Topics:** Platform and System Integration, User Interface

### frameworks.wulf.windows_system.windows_area.PyObjectWindowsArea.areaID

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "frameworks.wulf.windows_system.windows_area.PyObjectWindowsArea"
}

**Additional Topics:** Platform and System Integration, User Interface

### frameworks.wulf.windows_system.windows_area.PyObjectWindowsArea.cascadePyWindow

- Type: method
- Evidence Levels: CONFIRMED

**Documentation:**

cascadePyWindow(self: _wulf.PyObjectWindowsArea, arg0: int) -> bool

**Attributes and Metadata (JSON):**

{
  "owner_class": "frameworks.wulf.windows_system.windows_area.PyObjectWindowsArea"
}

**Additional Topics:** Platform and System Integration, User Interface

### frameworks.wulf.windows_system.windows_area.PyObjectWindowsArea.centerPyWindow

- Type: method
- Evidence Levels: CONFIRMED

**Documentation:**

centerPyWindow(self: _wulf.PyObjectWindowsArea, arg0: int) -> bool

**Attributes and Metadata (JSON):**

{
  "owner_class": "frameworks.wulf.windows_system.windows_area.PyObjectWindowsArea"
}

**Additional Topics:** Platform and System Integration, User Interface

### frameworks.wulf.windows_system.windows_area.PyObjectWindowsArea.getFirstPyWindow

- Type: method
- Evidence Levels: CONFIRMED

**Documentation:**

getFirstPyWindow(self: _wulf.PyObjectWindowsArea) -> BW::ScriptObject

**Attributes and Metadata (JSON):**

{
  "owner_class": "frameworks.wulf.windows_system.windows_area.PyObjectWindowsArea"
}

**Additional Topics:** Platform and System Integration, User Interface

### frameworks.wulf.windows_system.windows_area.PyObjectWindowsArea.getLastPyWindow

- Type: method
- Evidence Levels: CONFIRMED

**Documentation:**

getLastPyWindow(self: _wulf.PyObjectWindowsArea) -> BW::ScriptObject

**Attributes and Metadata (JSON):**

{
  "owner_class": "frameworks.wulf.windows_system.windows_area.PyObjectWindowsArea"
}

**Additional Topics:** Platform and System Integration, User Interface

### frameworks.wulf.windows_system.windows_area.PyObjectWindowsArea.getNextPyNeighbor

- Type: method
- Evidence Levels: CONFIRMED

**Documentation:**

getNextPyNeighbor(self: _wulf.PyObjectWindowsArea, arg0: int) -> BW::ScriptObject

**Attributes and Metadata (JSON):**

{
  "owner_class": "frameworks.wulf.windows_system.windows_area.PyObjectWindowsArea"
}

**Additional Topics:** Platform and System Integration, User Interface

### frameworks.wulf.windows_system.windows_area.PyObjectWindowsArea.getPreviousPyNeighbor

- Type: method
- Evidence Levels: CONFIRMED

**Documentation:**

getPreviousPyNeighbor(self: _wulf.PyObjectWindowsArea, arg0: int) -> BW::ScriptObject

**Attributes and Metadata (JSON):**

{
  "owner_class": "frameworks.wulf.windows_system.windows_area.PyObjectWindowsArea"
}

**Additional Topics:** Platform and System Integration, User Interface

### frameworks.wulf.windows_system.windows_area.PyObjectWindowsArea.movePyWindow

- Type: method
- Evidence Levels: CONFIRMED

**Documentation:**

movePyWindow(self: _wulf.PyObjectWindowsArea, arg0: int, arg1: int, arg2: int, arg3: int, arg4: int) -> bool

**Attributes and Metadata (JSON):**

{
  "owner_class": "frameworks.wulf.windows_system.windows_area.PyObjectWindowsArea"
}

**Additional Topics:** Platform and System Integration, User Interface

### frameworks.wulf.windows_system.windows_area.PyObjectWindowsArea.removePyWindow

- Type: method
- Evidence Levels: CONFIRMED

**Documentation:**

removePyWindow(self: _wulf.PyObjectWindowsArea, arg0: BW::WULF::PyObjectWindow) -> bool

**Attributes and Metadata (JSON):**

{
  "owner_class": "frameworks.wulf.windows_system.windows_area.PyObjectWindowsArea"
}

**Additional Topics:** Platform and System Integration, User Interface

### frameworks.wulf.windows_system.windows_area.Window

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

### frameworks.wulf.windows_system.windows_area.Window._Window__attachToContent

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "frameworks.wulf.windows_system.windows_area.Window"
}

**Additional Topics:** Platform and System Integration, User Interface

### frameworks.wulf.windows_system.windows_area.Window._Window__attachToDecorator

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "frameworks.wulf.windows_system.windows_area.Window"
}

**Additional Topics:** Platform and System Integration, User Interface, Python API and Object Model

### frameworks.wulf.windows_system.windows_area.Window._Window__detachFromContent

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "frameworks.wulf.windows_system.windows_area.Window"
}

**Additional Topics:** Platform and System Integration, User Interface

### frameworks.wulf.windows_system.windows_area.Window._Window__detachFromDecorator

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "frameworks.wulf.windows_system.windows_area.Window"
}

**Additional Topics:** Platform and System Integration, User Interface, Python API and Object Model

### frameworks.wulf.windows_system.windows_area.Window._Window__onContentStatusChanged

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, newStatus)

**Attributes and Metadata (JSON):**

{
  "owner_class": "frameworks.wulf.windows_system.windows_area.Window"
}

**Additional Topics:** Platform and System Integration, User Interface

### frameworks.wulf.windows_system.windows_area.Window._Window__onDecoratorStatusChanged

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, newStatus)

**Attributes and Metadata (JSON):**

{
  "owner_class": "frameworks.wulf.windows_system.windows_area.Window"
}

**Additional Topics:** Platform and System Integration, User Interface, Python API and Object Model

### frameworks.wulf.windows_system.windows_area.Window._cFini

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "frameworks.wulf.windows_system.windows_area.Window"
}

**Additional Topics:** Platform and System Integration, User Interface

### frameworks.wulf.windows_system.windows_area.Window._cFocusChanged

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, focused)

**Attributes and Metadata (JSON):**

{
  "owner_class": "frameworks.wulf.windows_system.windows_area.Window"
}

**Additional Topics:** Platform and System Integration, User Interface

### frameworks.wulf.windows_system.windows_area.Window._cInit

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "frameworks.wulf.windows_system.windows_area.Window"
}

**Additional Topics:** Platform and System Integration, User Interface

### frameworks.wulf.windows_system.windows_area.Window._cPositionChanged

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, x, y)

**Attributes and Metadata (JSON):**

{
  "owner_class": "frameworks.wulf.windows_system.windows_area.Window"
}

**Additional Topics:** Platform and System Integration, User Interface

### frameworks.wulf.windows_system.windows_area.Window._cReady

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "frameworks.wulf.windows_system.windows_area.Window"
}

**Additional Topics:** Platform and System Integration, User Interface

### frameworks.wulf.windows_system.windows_area.Window._cResized

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, width, height)

**Attributes and Metadata (JSON):**

{
  "owner_class": "frameworks.wulf.windows_system.windows_area.Window"
}

**Additional Topics:** Platform and System Integration, User Interface

### frameworks.wulf.windows_system.windows_area.Window._cShowingStatusChanged

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, oldStatus, newStatus)

**Attributes and Metadata (JSON):**

{
  "owner_class": "frameworks.wulf.windows_system.windows_area.Window"
}

**Additional Topics:** Platform and System Integration, User Interface

### frameworks.wulf.windows_system.windows_area.Window._cWindowStatusChanged

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, _, newStatus)

**Attributes and Metadata (JSON):**

{
  "owner_class": "frameworks.wulf.windows_system.windows_area.Window"
}

**Additional Topics:** Platform and System Integration, User Interface

### frameworks.wulf.windows_system.windows_area.Window._finalize

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "frameworks.wulf.windows_system.windows_area.Window"
}

**Additional Topics:** Platform and System Integration, User Interface

### frameworks.wulf.windows_system.windows_area.Window._getDecoratorViewModel

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "frameworks.wulf.windows_system.windows_area.Window"
}

**Additional Topics:** User Interface, Platform and System Integration, Battle Modes and Scenarios, Python API and Object Model

### frameworks.wulf.windows_system.windows_area.Window._initialize

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "frameworks.wulf.windows_system.windows_area.Window"
}

**Additional Topics:** Platform and System Integration, User Interface

### frameworks.wulf.windows_system.windows_area.Window._onContentReady

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "frameworks.wulf.windows_system.windows_area.Window"
}

**Additional Topics:** Platform and System Integration, User Interface

### frameworks.wulf.windows_system.windows_area.Window._onContentReleased

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "frameworks.wulf.windows_system.windows_area.Window"
}

**Additional Topics:** Platform and System Integration, User Interface

### frameworks.wulf.windows_system.windows_area.Window._onDecoratorReady

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "frameworks.wulf.windows_system.windows_area.Window"
}

**Additional Topics:** Platform and System Integration, User Interface, Python API and Object Model

### frameworks.wulf.windows_system.windows_area.Window._onDecoratorReleased

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "frameworks.wulf.windows_system.windows_area.Window"
}

**Additional Topics:** Platform and System Integration, User Interface, Python API and Object Model

### frameworks.wulf.windows_system.windows_area.Window._onFocus

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, focused)

**Attributes and Metadata (JSON):**

{
  "owner_class": "frameworks.wulf.windows_system.windows_area.Window"
}

**Additional Topics:** Platform and System Integration, User Interface

### frameworks.wulf.windows_system.windows_area.Window._onHidden

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "frameworks.wulf.windows_system.windows_area.Window"
}

**Additional Topics:** Platform and System Integration, User Interface

### frameworks.wulf.windows_system.windows_area.Window._onReady

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "frameworks.wulf.windows_system.windows_area.Window"
}

**Additional Topics:** Platform and System Integration, User Interface

### frameworks.wulf.windows_system.windows_area.Window._onShown

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "frameworks.wulf.windows_system.windows_area.Window"
}

**Additional Topics:** Platform and System Integration, User Interface

### frameworks.wulf.windows_system.windows_area.Window._swapShowingStates

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, oldStatus, newStatus)

**Attributes and Metadata (JSON):**

{
  "owner_class": "frameworks.wulf.windows_system.windows_area.Window"
}

**Additional Topics:** Platform and System Integration, User Interface

### frameworks.wulf.windows_system.windows_area.Window.canBeClosed

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "frameworks.wulf.windows_system.windows_area.Window"
}

**Additional Topics:** Platform and System Integration, User Interface

### frameworks.wulf.windows_system.windows_area.Window.checkWindowFlags

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, flags)

**Attributes and Metadata (JSON):**

{
  "owner_class": "frameworks.wulf.windows_system.windows_area.Window"
}

**Additional Topics:** Platform and System Integration, User Interface

### frameworks.wulf.windows_system.windows_area.Window.content

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "frameworks.wulf.windows_system.windows_area.Window"
}

**Additional Topics:** Platform and System Integration, User Interface

### frameworks.wulf.windows_system.windows_area.Window.decorator

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "frameworks.wulf.windows_system.windows_area.Window"
}

**Additional Topics:** Platform and System Integration, User Interface, Python API and Object Model

### frameworks.wulf.windows_system.windows_area.Window.destroy

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "frameworks.wulf.windows_system.windows_area.Window"
}

**Additional Topics:** Platform and System Integration, Damage and Destruction, User Interface

### frameworks.wulf.windows_system.windows_area.Window.getName

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "frameworks.wulf.windows_system.windows_area.Window"
}

**Additional Topics:** Platform and System Integration, User Interface

### frameworks.wulf.windows_system.windows_area.Window.globalPosition

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "frameworks.wulf.windows_system.windows_area.Window"
}

**Additional Topics:** Platform and System Integration, User Interface

### frameworks.wulf.windows_system.windows_area.Window.hide

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "frameworks.wulf.windows_system.windows_area.Window"
}

**Additional Topics:** Platform and System Integration, User Interface

### frameworks.wulf.windows_system.windows_area.Window.isFocused

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "frameworks.wulf.windows_system.windows_area.Window"
}

**Additional Topics:** Platform and System Integration, User Interface

### frameworks.wulf.windows_system.windows_area.Window.isHidden

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "frameworks.wulf.windows_system.windows_area.Window"
}

**Additional Topics:** Platform and System Integration, User Interface

### frameworks.wulf.windows_system.windows_area.Window.isModal

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "frameworks.wulf.windows_system.windows_area.Window"
}

**Additional Topics:** Platform and System Integration, User Interface

### frameworks.wulf.windows_system.windows_area.Window.isReady

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": true, 
  "owner_class": "frameworks.wulf.windows_system.windows_area.Window"
}

**Additional Topics:** Platform and System Integration, User Interface

### frameworks.wulf.windows_system.windows_area.Window.layer

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "frameworks.wulf.windows_system.windows_area.Window"
}

**Additional Topics:** Platform and System Integration, User Interface

### frameworks.wulf.windows_system.windows_area.Window.load

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "frameworks.wulf.windows_system.windows_area.Window"
}

**Additional Topics:** Platform and System Integration, User Interface

### frameworks.wulf.windows_system.windows_area.Window.modalityFlag

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "frameworks.wulf.windows_system.windows_area.Window"
}

**Additional Topics:** Platform and System Integration, User Interface

### frameworks.wulf.windows_system.windows_area.Window.parent

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "frameworks.wulf.windows_system.windows_area.Window"
}

**Additional Topics:** Platform and System Integration, User Interface

### frameworks.wulf.windows_system.windows_area.Window.position

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "frameworks.wulf.windows_system.windows_area.Window"
}

**Additional Topics:** Platform and System Integration, User Interface

### frameworks.wulf.windows_system.windows_area.Window.reload

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "frameworks.wulf.windows_system.windows_area.Window"
}

**Additional Topics:** Platform and System Integration, User Interface

### frameworks.wulf.windows_system.windows_area.Window.resetLayer

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "frameworks.wulf.windows_system.windows_area.Window"
}

**Additional Topics:** Platform and System Integration, User Interface

### frameworks.wulf.windows_system.windows_area.Window.setContent

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, view)

**Attributes and Metadata (JSON):**

{
  "owner_class": "frameworks.wulf.windows_system.windows_area.Window"
}

**Additional Topics:** Platform and System Integration, User Interface

### frameworks.wulf.windows_system.windows_area.Window.setDecorator

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, decorator)

**Attributes and Metadata (JSON):**

{
  "owner_class": "frameworks.wulf.windows_system.windows_area.Window"
}

**Additional Topics:** Platform and System Integration, User Interface, Python API and Object Model

### frameworks.wulf.windows_system.windows_area.Window.setLayer

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, layerID)

**Attributes and Metadata (JSON):**

{
  "owner_class": "frameworks.wulf.windows_system.windows_area.Window"
}

**Additional Topics:** Platform and System Integration, User Interface

### frameworks.wulf.windows_system.windows_area.Window.setParent

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, parent)

**Attributes and Metadata (JSON):**

{
  "owner_class": "frameworks.wulf.windows_system.windows_area.Window"
}

**Additional Topics:** Platform and System Integration, User Interface

### frameworks.wulf.windows_system.windows_area.Window.show

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "frameworks.wulf.windows_system.windows_area.Window"
}

**Additional Topics:** Platform and System Integration, User Interface

### frameworks.wulf.windows_system.windows_area.Window.showingStatus

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "frameworks.wulf.windows_system.windows_area.Window"
}

**Additional Topics:** Platform and System Integration, User Interface

### frameworks.wulf.windows_system.windows_area.Window.size

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "frameworks.wulf.windows_system.windows_area.Window"
}

**Additional Topics:** Platform and System Integration, User Interface

### frameworks.wulf.windows_system.windows_area.Window.stateFlag

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "frameworks.wulf.windows_system.windows_area.Window"
}

**Additional Topics:** Platform and System Integration, User Interface

### frameworks.wulf.windows_system.windows_area.Window.tryFocus

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "frameworks.wulf.windows_system.windows_area.Window"
}

**Additional Topics:** Platform and System Integration, User Interface

### frameworks.wulf.windows_system.windows_area.Window.typeFlag

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "frameworks.wulf.windows_system.windows_area.Window"
}

**Additional Topics:** Platform and System Integration, User Interface

### frameworks.wulf.windows_system.windows_area.Window.uniqueID

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "frameworks.wulf.windows_system.windows_area.Window"
}

**Additional Topics:** Platform and System Integration, User Interface

### frameworks.wulf.windows_system.windows_area.Window.windowFlags

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "frameworks.wulf.windows_system.windows_area.Window"
}

**Additional Topics:** Platform and System Integration, User Interface

### frameworks.wulf.windows_system.windows_area.Window.windowStatus

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "frameworks.wulf.windows_system.windows_area.Window"
}

**Additional Topics:** Platform and System Integration, User Interface

### frameworks.wulf.windows_system.windows_area.WindowsArea

- Type: class
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "attribute_count": 14, 
  "attribute_names": [
    "addWindow", 
    "areaID", 
    "cascade", 
    "center", 
    "getFirstWindow", 
    "getLastWindow", 
    "getNextNeighbor", 
    "getPreviousNeighbor", 
    "move", 
    "removeWindow"
  ], 
  "bases": [
    "frameworks.wulf.py_object_binder.PyObjectEntity"
  ]
}

**Additional Topics:** Platform and System Integration, User Interface

### frameworks.wulf.windows_system.windows_area.WindowsArea.addWindow

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, window)

**Attributes and Metadata (JSON):**

{
  "owner_class": "frameworks.wulf.windows_system.windows_area.WindowsArea"
}

**Additional Topics:** Platform and System Integration, User Interface

### frameworks.wulf.windows_system.windows_area.WindowsArea.areaID

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "frameworks.wulf.windows_system.windows_area.WindowsArea"
}

**Additional Topics:** Platform and System Integration, User Interface

### frameworks.wulf.windows_system.windows_area.WindowsArea.cascade

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, window)

**Attributes and Metadata (JSON):**

{
  "owner_class": "frameworks.wulf.windows_system.windows_area.WindowsArea"
}

**Additional Topics:** Platform and System Integration, User Interface

### frameworks.wulf.windows_system.windows_area.WindowsArea.center

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, window)

**Attributes and Metadata (JSON):**

{
  "owner_class": "frameworks.wulf.windows_system.windows_area.WindowsArea"
}

**Additional Topics:** Platform and System Integration, User Interface

### frameworks.wulf.windows_system.windows_area.WindowsArea.getFirstWindow

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "frameworks.wulf.windows_system.windows_area.WindowsArea"
}

**Additional Topics:** Platform and System Integration, User Interface

### frameworks.wulf.windows_system.windows_area.WindowsArea.getLastWindow

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "frameworks.wulf.windows_system.windows_area.WindowsArea"
}

**Additional Topics:** Platform and System Integration, User Interface

### frameworks.wulf.windows_system.windows_area.WindowsArea.getNextNeighbor

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, window)

**Attributes and Metadata (JSON):**

{
  "owner_class": "frameworks.wulf.windows_system.windows_area.WindowsArea"
}

**Additional Topics:** Platform and System Integration, User Interface

### frameworks.wulf.windows_system.windows_area.WindowsArea.getPreviousNeighbor

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, window)

**Attributes and Metadata (JSON):**

{
  "owner_class": "frameworks.wulf.windows_system.windows_area.WindowsArea"
}

**Additional Topics:** Platform and System Integration, User Interface

### frameworks.wulf.windows_system.windows_area.WindowsArea.move

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "frameworks.wulf.windows_system.windows_area.WindowsArea"
}

**Additional Topics:** Platform and System Integration, User Interface

### frameworks.wulf.windows_system.windows_area.WindowsArea.removeWindow

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, window)

**Attributes and Metadata (JSON):**

{
  "owner_class": "frameworks.wulf.windows_system.windows_area.WindowsArea"
}

**Additional Topics:** Platform and System Integration, User Interface

## Relationships

- frameworks.wulf.windows_system.windows_area.PositionAnchor - **INHERITS** -> shared_utils.CONST_CONTAINER (Runtime class __bases__)
- frameworks.wulf.windows_system.windows_area.PyObjectEntity - **INHERITS** -> __builtin__.object (Runtime class __bases__)
- frameworks.wulf.windows_system.windows_area.PyObjectEntity - **DECLARES_METHOD** -> frameworks.wulf.windows_system.windows_area.PyObjectEntity.unbind (Runtime class dictionary)
- frameworks.wulf.windows_system.windows_area.PyObjectEntity - **DECLARES_METHOD** -> frameworks.wulf.windows_system.windows_area.PyObjectEntity.isBound (Runtime class dictionary)
- frameworks.wulf.windows_system.windows_area.PyObjectEntity - **DECLARES_METHOD** -> frameworks.wulf.windows_system.windows_area.PyObjectEntity.bind (Runtime class dictionary)
- frameworks.wulf.windows_system.windows_area.PyObjectEntity - **DECLARES_PROPERTY** -> frameworks.wulf.windows_system.windows_area.PyObjectEntity.proxy (Runtime property descriptor)
- frameworks.wulf.windows_system.windows_area.PyObjectEntity - **DECLARES_METHOD** -> frameworks.wulf.windows_system.windows_area.PyObjectEntity._bind (Runtime class dictionary)
- frameworks.wulf.windows_system.windows_area.PyObjectEntity - **DECLARES_METHOD** -> frameworks.wulf.windows_system.windows_area.PyObjectEntity._unbind (Runtime class dictionary)
- frameworks.wulf.windows_system.windows_area.PyObjectWindowsArea - **INHERITS** -> _wulf.PyObjectEntity (Runtime class __bases__)
- frameworks.wulf.windows_system.windows_area.PyObjectWindowsArea - **DECLARES_METHOD** -> frameworks.wulf.windows_system.windows_area.PyObjectWindowsArea.centerPyWindow (Runtime class dictionary)
- frameworks.wulf.windows_system.windows_area.PyObjectWindowsArea - **DECLARES_PROPERTY** -> frameworks.wulf.windows_system.windows_area.PyObjectWindowsArea.areaID (Runtime property descriptor)
- frameworks.wulf.windows_system.windows_area.PyObjectWindowsArea - **DECLARES_METHOD** -> frameworks.wulf.windows_system.windows_area.PyObjectWindowsArea.removePyWindow (Runtime class dictionary)
- frameworks.wulf.windows_system.windows_area.PyObjectWindowsArea - **DECLARES_METHOD** -> frameworks.wulf.windows_system.windows_area.PyObjectWindowsArea.cascadePyWindow (Runtime class dictionary)
- frameworks.wulf.windows_system.windows_area.PyObjectWindowsArea - **DECLARES_METHOD** -> frameworks.wulf.windows_system.windows_area.PyObjectWindowsArea.getNextPyNeighbor (Runtime class dictionary)
- frameworks.wulf.windows_system.windows_area.PyObjectWindowsArea - **DECLARES_METHOD** -> frameworks.wulf.windows_system.windows_area.PyObjectWindowsArea.movePyWindow (Runtime class dictionary)
- frameworks.wulf.windows_system.windows_area.PyObjectWindowsArea - **DECLARES_METHOD** -> frameworks.wulf.windows_system.windows_area.PyObjectWindowsArea.addPyWindow (Runtime class dictionary)
- frameworks.wulf.windows_system.windows_area.PyObjectWindowsArea - **DECLARES_METHOD** -> frameworks.wulf.windows_system.windows_area.PyObjectWindowsArea.getLastPyWindow (Runtime class dictionary)
- frameworks.wulf.windows_system.windows_area.PyObjectWindowsArea - **DECLARES_METHOD** -> frameworks.wulf.windows_system.windows_area.PyObjectWindowsArea.getFirstPyWindow (Runtime class dictionary)
- frameworks.wulf.windows_system.windows_area.PyObjectWindowsArea - **DECLARES_METHOD** -> frameworks.wulf.windows_system.windows_area.PyObjectWindowsArea.getPreviousPyNeighbor (Runtime class dictionary)
- frameworks.wulf.windows_system.windows_area.Window - **INHERITS** -> frameworks.wulf.py_object_binder.PyObjectEntity (Runtime class __bases__)
- frameworks.wulf.windows_system.windows_area.Window - **DECLARES_METHOD** -> frameworks.wulf.windows_system.windows_area.Window.load (Runtime class dictionary)
- frameworks.wulf.windows_system.windows_area.Window - **DECLARES_METHOD** -> frameworks.wulf.windows_system.windows_area.Window._cFocusChanged (Runtime class dictionary)
- frameworks.wulf.windows_system.windows_area.Window - **DECLARES_PROPERTY** -> frameworks.wulf.windows_system.windows_area.Window.layer (Runtime property descriptor)
- frameworks.wulf.windows_system.windows_area.Window - **DECLARES_METHOD** -> frameworks.wulf.windows_system.windows_area.Window._cInit (Runtime class dictionary)
- frameworks.wulf.windows_system.windows_area.Window - **DECLARES_PROPERTY** -> frameworks.wulf.windows_system.windows_area.Window.uniqueID (Runtime property descriptor)
- frameworks.wulf.windows_system.windows_area.Window - **DECLARES_METHOD** -> frameworks.wulf.windows_system.windows_area.Window._Window__attachToDecorator (Runtime class dictionary)
- frameworks.wulf.windows_system.windows_area.Window - **DECLARES_METHOD** -> frameworks.wulf.windows_system.windows_area.Window.show (Runtime class dictionary)
- frameworks.wulf.windows_system.windows_area.Window - **DECLARES_METHOD** -> frameworks.wulf.windows_system.windows_area.Window._Window__onDecoratorStatusChanged (Runtime class dictionary)
- frameworks.wulf.windows_system.windows_area.Window - **DECLARES_METHOD** -> frameworks.wulf.windows_system.windows_area.Window.tryFocus (Runtime class dictionary)
- frameworks.wulf.windows_system.windows_area.Window - **DECLARES_PROPERTY** -> frameworks.wulf.windows_system.windows_area.Window.typeFlag (Runtime property descriptor)
- frameworks.wulf.windows_system.windows_area.Window - **DECLARES_METHOD** -> frameworks.wulf.windows_system.windows_area.Window._cFini (Runtime class dictionary)
- frameworks.wulf.windows_system.windows_area.Window - **DECLARES_METHOD** -> frameworks.wulf.windows_system.windows_area.Window._onReady (Runtime class dictionary)
- frameworks.wulf.windows_system.windows_area.Window - **DECLARES_METHOD** -> frameworks.wulf.windows_system.windows_area.Window._swapShowingStates (Runtime class dictionary)
- frameworks.wulf.windows_system.windows_area.Window - **DECLARES_METHOD** -> frameworks.wulf.windows_system.windows_area.Window._getDecoratorViewModel (Runtime class dictionary)
- frameworks.wulf.windows_system.windows_area.Window - **DECLARES_PROPERTY** -> frameworks.wulf.windows_system.windows_area.Window.showingStatus (Runtime property descriptor)
- frameworks.wulf.windows_system.windows_area.Window - **DECLARES_METHOD** -> frameworks.wulf.windows_system.windows_area.Window._cPositionChanged (Runtime class dictionary)
- frameworks.wulf.windows_system.windows_area.Window - **DECLARES_METHOD** -> frameworks.wulf.windows_system.windows_area.Window.setParent (Runtime class dictionary)
- frameworks.wulf.windows_system.windows_area.Window - **DECLARES_METHOD** -> frameworks.wulf.windows_system.windows_area.Window.resetLayer (Runtime class dictionary)
- frameworks.wulf.windows_system.windows_area.Window - **DECLARES_METHOD** -> frameworks.wulf.windows_system.windows_area.Window._onContentReady (Runtime class dictionary)
- frameworks.wulf.windows_system.windows_area.Window - **DECLARES_METHOD** -> frameworks.wulf.windows_system.windows_area.Window._cReady (Runtime class dictionary)
- frameworks.wulf.windows_system.windows_area.Window - **DECLARES_METHOD** -> frameworks.wulf.windows_system.windows_area.Window._onHidden (Runtime class dictionary)
- frameworks.wulf.windows_system.windows_area.Window - **DECLARES_PROPERTY** -> frameworks.wulf.windows_system.windows_area.Window.windowFlags (Runtime property descriptor)
- frameworks.wulf.windows_system.windows_area.Window - **DECLARES_METHOD** -> frameworks.wulf.windows_system.windows_area.Window._Window__detachFromDecorator (Runtime class dictionary)
- frameworks.wulf.windows_system.windows_area.Window - **DECLARES_PROPERTY** -> frameworks.wulf.windows_system.windows_area.Window.content (Runtime property descriptor)
- frameworks.wulf.windows_system.windows_area.Window - **DECLARES_METHOD** -> frameworks.wulf.windows_system.windows_area.Window._Window__detachFromContent (Runtime class dictionary)
- frameworks.wulf.windows_system.windows_area.Window - **DECLARES_PROPERTY** -> frameworks.wulf.windows_system.windows_area.Window.isReady (Runtime property descriptor)
- frameworks.wulf.windows_system.windows_area.Window - **DECLARES_METHOD** -> frameworks.wulf.windows_system.windows_area.Window._onShown (Runtime class dictionary)
- frameworks.wulf.windows_system.windows_area.Window - **DECLARES_METHOD** -> frameworks.wulf.windows_system.windows_area.Window.destroy (Runtime class dictionary)
- frameworks.wulf.windows_system.windows_area.Window - **DECLARES_PROPERTY** -> frameworks.wulf.windows_system.windows_area.Window.size (Runtime property descriptor)
- frameworks.wulf.windows_system.windows_area.Window - **DECLARES_METHOD** -> frameworks.wulf.windows_system.windows_area.Window.isHidden (Runtime class dictionary)
- frameworks.wulf.windows_system.windows_area.Window - **DECLARES_METHOD** -> frameworks.wulf.windows_system.windows_area.Window._onContentReleased (Runtime class dictionary)
- frameworks.wulf.windows_system.windows_area.Window - **DECLARES_METHOD** -> frameworks.wulf.windows_system.windows_area.Window._Window__onContentStatusChanged (Runtime class dictionary)
- frameworks.wulf.windows_system.windows_area.Window - **DECLARES_METHOD** -> frameworks.wulf.windows_system.windows_area.Window._cResized (Runtime class dictionary)
- frameworks.wulf.windows_system.windows_area.Window - **DECLARES_METHOD** -> frameworks.wulf.windows_system.windows_area.Window._finalize (Runtime class dictionary)
- frameworks.wulf.windows_system.windows_area.Window - **DECLARES_METHOD** -> frameworks.wulf.windows_system.windows_area.Window._onDecoratorReady (Runtime class dictionary)
- frameworks.wulf.windows_system.windows_area.Window - **DECLARES_PROPERTY** -> frameworks.wulf.windows_system.windows_area.Window.parent (Runtime property descriptor)
- frameworks.wulf.windows_system.windows_area.Window - **DECLARES_METHOD** -> frameworks.wulf.windows_system.windows_area.Window._onFocus (Runtime class dictionary)
- frameworks.wulf.windows_system.windows_area.Window - **DECLARES_METHOD** -> frameworks.wulf.windows_system.windows_area.Window._Window__attachToContent (Runtime class dictionary)
- frameworks.wulf.windows_system.windows_area.Window - **DECLARES_METHOD** -> frameworks.wulf.windows_system.windows_area.Window._onDecoratorReleased (Runtime class dictionary)
- frameworks.wulf.windows_system.windows_area.Window - **DECLARES_METHOD** -> frameworks.wulf.windows_system.windows_area.Window.hide (Runtime class dictionary)
- frameworks.wulf.windows_system.windows_area.Window - **DECLARES_METHOD** -> frameworks.wulf.windows_system.windows_area.Window.canBeClosed (Runtime class dictionary)
- frameworks.wulf.windows_system.windows_area.Window - **DECLARES_METHOD** -> frameworks.wulf.windows_system.windows_area.Window.checkWindowFlags (Runtime class dictionary)
- frameworks.wulf.windows_system.windows_area.Window - **DECLARES_PROPERTY** -> frameworks.wulf.windows_system.windows_area.Window.decorator (Runtime property descriptor)
- frameworks.wulf.windows_system.windows_area.Window - **DECLARES_METHOD** -> frameworks.wulf.windows_system.windows_area.Window.setContent (Runtime class dictionary)
- frameworks.wulf.windows_system.windows_area.Window - **DECLARES_METHOD** -> frameworks.wulf.windows_system.windows_area.Window._cWindowStatusChanged (Runtime class dictionary)
- frameworks.wulf.windows_system.windows_area.Window - **DECLARES_PROPERTY** -> frameworks.wulf.windows_system.windows_area.Window.globalPosition (Runtime property descriptor)
- frameworks.wulf.windows_system.windows_area.Window - **DECLARES_METHOD** -> frameworks.wulf.windows_system.windows_area.Window.setDecorator (Runtime class dictionary)
- frameworks.wulf.windows_system.windows_area.Window - **DECLARES_METHOD** -> frameworks.wulf.windows_system.windows_area.Window.isModal (Runtime class dictionary)
- frameworks.wulf.windows_system.windows_area.Window - **DECLARES_METHOD** -> frameworks.wulf.windows_system.windows_area.Window._initialize (Runtime class dictionary)
- frameworks.wulf.windows_system.windows_area.Window - **DECLARES_METHOD** -> frameworks.wulf.windows_system.windows_area.Window.setLayer (Runtime class dictionary)
- frameworks.wulf.windows_system.windows_area.Window - **DECLARES_METHOD** -> frameworks.wulf.windows_system.windows_area.Window.reload (Runtime class dictionary)
- frameworks.wulf.windows_system.windows_area.Window - **DECLARES_PROPERTY** -> frameworks.wulf.windows_system.windows_area.Window.isFocused (Runtime property descriptor)
- frameworks.wulf.windows_system.windows_area.Window - **DECLARES_PROPERTY** -> frameworks.wulf.windows_system.windows_area.Window.stateFlag (Runtime property descriptor)
- frameworks.wulf.windows_system.windows_area.Window - **DECLARES_PROPERTY** -> frameworks.wulf.windows_system.windows_area.Window.modalityFlag (Runtime property descriptor)
- frameworks.wulf.windows_system.windows_area.Window - **DECLARES_PROPERTY** -> frameworks.wulf.windows_system.windows_area.Window.position (Runtime property descriptor)
- frameworks.wulf.windows_system.windows_area.Window - **DECLARES_METHOD** -> frameworks.wulf.windows_system.windows_area.Window.getName (Runtime class dictionary)
- frameworks.wulf.windows_system.windows_area.Window - **DECLARES_PROPERTY** -> frameworks.wulf.windows_system.windows_area.Window.windowStatus (Runtime property descriptor)
- frameworks.wulf.windows_system.windows_area.Window - **DECLARES_METHOD** -> frameworks.wulf.windows_system.windows_area.Window._cShowingStatusChanged (Runtime class dictionary)
- frameworks.wulf.windows_system.windows_area - **IMPORTS** -> typing (Runtime module namespace reference)
- frameworks.wulf.windows_system.windows_area.WindowsArea - **INHERITS** -> frameworks.wulf.py_object_binder.PyObjectEntity (Runtime class __bases__)
- frameworks.wulf.windows_system.windows_area.WindowsArea - **DECLARES_METHOD** -> frameworks.wulf.windows_system.windows_area.WindowsArea.removeWindow (Runtime class dictionary)
- frameworks.wulf.windows_system.windows_area.WindowsArea - **DECLARES_PROPERTY** -> frameworks.wulf.windows_system.windows_area.WindowsArea.areaID (Runtime property descriptor)
- frameworks.wulf.windows_system.windows_area.WindowsArea - **DECLARES_METHOD** -> frameworks.wulf.windows_system.windows_area.WindowsArea.center (Runtime class dictionary)
- frameworks.wulf.windows_system.windows_area.WindowsArea - **DECLARES_METHOD** -> frameworks.wulf.windows_system.windows_area.WindowsArea.getNextNeighbor (Runtime class dictionary)
- frameworks.wulf.windows_system.windows_area.WindowsArea - **DECLARES_METHOD** -> frameworks.wulf.windows_system.windows_area.WindowsArea.move (Runtime class dictionary)
- frameworks.wulf.windows_system.windows_area.WindowsArea - **DECLARES_METHOD** -> frameworks.wulf.windows_system.windows_area.WindowsArea.addWindow (Runtime class dictionary)
- frameworks.wulf.windows_system.windows_area.WindowsArea - **DECLARES_METHOD** -> frameworks.wulf.windows_system.windows_area.WindowsArea.cascade (Runtime class dictionary)
- frameworks.wulf.windows_system.windows_area.WindowsArea - **DECLARES_METHOD** -> frameworks.wulf.windows_system.windows_area.WindowsArea.getFirstWindow (Runtime class dictionary)
- frameworks.wulf.windows_system.windows_area.WindowsArea - **DECLARES_METHOD** -> frameworks.wulf.windows_system.windows_area.WindowsArea.getPreviousNeighbor (Runtime class dictionary)
- frameworks.wulf.windows_system.windows_area.WindowsArea - **DECLARES_METHOD** -> frameworks.wulf.windows_system.windows_area.WindowsArea.getLastWindow (Runtime class dictionary)