# gui.impl.pub.window_impl

- **Source:** REPL
- **Source Status:** CONFIRMED
- **Topic:** User Interface
- **Identifier:** REPL://module/gui.impl.pub.window_impl
- **Objects:** 105
- **Updated:** 2026-12-02 11:14:18

## Objects

### gui.impl.pub.window_impl

- Type: module
- Evidence Levels: CONFIRMED

**Representation:**

scripts/client/gui/impl/pub/window_impl.pyc

**Attributes and Metadata (JSON):**

{
  "attribute_count": 19, 
  "attribute_names": [
    "IGuiLoader", 
    "PositionAnchor", 
    "R", 
    "Window", 
    "WindowImpl", 
    "WindowLayer", 
    "WindowModel", 
    "WindowSettings", 
    "_logger", 
    "absolute_import", 
    "dependency", 
    "logging", 
    "typing"
  ]
}

**Additional Topics:** Equipment and Consumables

### gui.impl.pub.window_impl.IGuiLoader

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

### gui.impl.pub.window_impl.IGuiLoader.entitiesFactory

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.impl.pub.window_impl.IGuiLoader"
}

**Additional Topics:** Crew and Skills, Equipment and Consumables

### gui.impl.pub.window_impl.IGuiLoader.fini

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.pub.window_impl.IGuiLoader"
}

**Additional Topics:** Crew and Skills, Equipment and Consumables

### gui.impl.pub.window_impl.IGuiLoader.formatters

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.impl.pub.window_impl.IGuiLoader"
}

**Additional Topics:** Crew and Skills, Equipment and Consumables

### gui.impl.pub.window_impl.IGuiLoader.init

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.pub.window_impl.IGuiLoader"
}

**Additional Topics:** Crew and Skills, Equipment and Consumables

### gui.impl.pub.window_impl.IGuiLoader.layoutManager

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.impl.pub.window_impl.IGuiLoader"
}

**Additional Topics:** Crew and Skills, Equipment and Consumables

### gui.impl.pub.window_impl.IGuiLoader.resourceManager

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.impl.pub.window_impl.IGuiLoader"
}

**Additional Topics:** Crew and Skills, Equipment and Consumables, Resources and Configuration

### gui.impl.pub.window_impl.IGuiLoader.scale

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.impl.pub.window_impl.IGuiLoader"
}

**Additional Topics:** Crew and Skills, Equipment and Consumables

### gui.impl.pub.window_impl.IGuiLoader.systemLocale

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.impl.pub.window_impl.IGuiLoader"
}

**Additional Topics:** Crew and Skills, Equipment and Consumables, Localization and Text, Platform and System Integration

### gui.impl.pub.window_impl.IGuiLoader.tutorial

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.impl.pub.window_impl.IGuiLoader"
}

**Additional Topics:** Crew and Skills, Equipment and Consumables

### gui.impl.pub.window_impl.IGuiLoader.uiLogger

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.impl.pub.window_impl.IGuiLoader"
}

**Additional Topics:** Crew and Skills, Equipment and Consumables, Logging and Diagnostics

### gui.impl.pub.window_impl.IGuiLoader.windowsManager

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.impl.pub.window_impl.IGuiLoader"
}

**Additional Topics:** Crew and Skills, Equipment and Consumables, Platform and System Integration

### gui.impl.pub.window_impl.PositionAnchor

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

**Additional Topics:** Equipment and Consumables

### gui.impl.pub.window_impl.R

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

### gui.impl.pub.window_impl.Window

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

**Additional Topics:** Equipment and Consumables

### gui.impl.pub.window_impl.Window._Window__attachToContent

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.pub.window_impl.Window"
}

**Additional Topics:** Equipment and Consumables

### gui.impl.pub.window_impl.Window._Window__attachToDecorator

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.pub.window_impl.Window"
}

**Additional Topics:** Equipment and Consumables, Python API and Object Model

### gui.impl.pub.window_impl.Window._Window__detachFromContent

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.pub.window_impl.Window"
}

**Additional Topics:** Equipment and Consumables

### gui.impl.pub.window_impl.Window._Window__detachFromDecorator

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.pub.window_impl.Window"
}

**Additional Topics:** Equipment and Consumables, Python API and Object Model

### gui.impl.pub.window_impl.Window._Window__onContentStatusChanged

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, newStatus)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.pub.window_impl.Window"
}

**Additional Topics:** Equipment and Consumables

### gui.impl.pub.window_impl.Window._Window__onDecoratorStatusChanged

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, newStatus)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.pub.window_impl.Window"
}

**Additional Topics:** Equipment and Consumables, Python API and Object Model

### gui.impl.pub.window_impl.Window._cFini

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.pub.window_impl.Window"
}

**Additional Topics:** Equipment and Consumables

### gui.impl.pub.window_impl.Window._cFocusChanged

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, focused)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.pub.window_impl.Window"
}

**Additional Topics:** Equipment and Consumables

### gui.impl.pub.window_impl.Window._cInit

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.pub.window_impl.Window"
}

**Additional Topics:** Equipment and Consumables

### gui.impl.pub.window_impl.Window._cPositionChanged

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, x, y)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.pub.window_impl.Window"
}

**Additional Topics:** Equipment and Consumables

### gui.impl.pub.window_impl.Window._cReady

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.pub.window_impl.Window"
}

**Additional Topics:** Equipment and Consumables

### gui.impl.pub.window_impl.Window._cResized

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, width, height)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.pub.window_impl.Window"
}

**Additional Topics:** Equipment and Consumables

### gui.impl.pub.window_impl.Window._cShowingStatusChanged

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, oldStatus, newStatus)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.pub.window_impl.Window"
}

**Additional Topics:** Equipment and Consumables

### gui.impl.pub.window_impl.Window._cWindowStatusChanged

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, _, newStatus)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.pub.window_impl.Window"
}

**Additional Topics:** Equipment and Consumables, Platform and System Integration

### gui.impl.pub.window_impl.Window._finalize

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.pub.window_impl.Window"
}

**Additional Topics:** Equipment and Consumables

### gui.impl.pub.window_impl.Window._getDecoratorViewModel

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.pub.window_impl.Window"
}

### gui.impl.pub.window_impl.Window._initialize

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.pub.window_impl.Window"
}

**Additional Topics:** Equipment and Consumables

### gui.impl.pub.window_impl.Window._onContentReady

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.pub.window_impl.Window"
}

**Additional Topics:** Equipment and Consumables

### gui.impl.pub.window_impl.Window._onContentReleased

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.pub.window_impl.Window"
}

**Additional Topics:** Equipment and Consumables

### gui.impl.pub.window_impl.Window._onDecoratorReady

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.pub.window_impl.Window"
}

**Additional Topics:** Equipment and Consumables, Python API and Object Model

### gui.impl.pub.window_impl.Window._onDecoratorReleased

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.pub.window_impl.Window"
}

**Additional Topics:** Equipment and Consumables, Python API and Object Model

### gui.impl.pub.window_impl.Window._onFocus

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, focused)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.pub.window_impl.Window"
}

**Additional Topics:** Equipment and Consumables

### gui.impl.pub.window_impl.Window._onHidden

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.pub.window_impl.Window"
}

**Additional Topics:** Equipment and Consumables

### gui.impl.pub.window_impl.Window._onReady

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.pub.window_impl.Window"
}

**Additional Topics:** Equipment and Consumables

### gui.impl.pub.window_impl.Window._onShown

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.pub.window_impl.Window"
}

**Additional Topics:** Equipment and Consumables

### gui.impl.pub.window_impl.Window._swapShowingStates

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, oldStatus, newStatus)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.pub.window_impl.Window"
}

**Additional Topics:** Equipment and Consumables

### gui.impl.pub.window_impl.Window.canBeClosed

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.pub.window_impl.Window"
}

**Additional Topics:** Equipment and Consumables

### gui.impl.pub.window_impl.Window.checkWindowFlags

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, flags)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.pub.window_impl.Window"
}

**Additional Topics:** Equipment and Consumables

### gui.impl.pub.window_impl.Window.content

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.impl.pub.window_impl.Window"
}

**Additional Topics:** Equipment and Consumables

### gui.impl.pub.window_impl.Window.decorator

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.impl.pub.window_impl.Window"
}

**Additional Topics:** Equipment and Consumables, Python API and Object Model

### gui.impl.pub.window_impl.Window.destroy

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.pub.window_impl.Window"
}

**Additional Topics:** Damage and Destruction, Equipment and Consumables

### gui.impl.pub.window_impl.Window.getName

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.pub.window_impl.Window"
}

**Additional Topics:** Equipment and Consumables

### gui.impl.pub.window_impl.Window.globalPosition

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.impl.pub.window_impl.Window"
}

**Additional Topics:** Equipment and Consumables

### gui.impl.pub.window_impl.Window.hide

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.pub.window_impl.Window"
}

**Additional Topics:** Equipment and Consumables

### gui.impl.pub.window_impl.Window.isFocused

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.impl.pub.window_impl.Window"
}

**Additional Topics:** Equipment and Consumables

### gui.impl.pub.window_impl.Window.isHidden

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.pub.window_impl.Window"
}

**Additional Topics:** Equipment and Consumables

### gui.impl.pub.window_impl.Window.isModal

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.pub.window_impl.Window"
}

**Additional Topics:** Equipment and Consumables

### gui.impl.pub.window_impl.Window.isReady

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": true, 
  "owner_class": "gui.impl.pub.window_impl.Window"
}

**Additional Topics:** Equipment and Consumables

### gui.impl.pub.window_impl.Window.layer

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.impl.pub.window_impl.Window"
}

**Additional Topics:** Equipment and Consumables

### gui.impl.pub.window_impl.Window.load

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.pub.window_impl.Window"
}

**Additional Topics:** Equipment and Consumables

### gui.impl.pub.window_impl.Window.modalityFlag

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.impl.pub.window_impl.Window"
}

**Additional Topics:** Equipment and Consumables

### gui.impl.pub.window_impl.Window.parent

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.impl.pub.window_impl.Window"
}

**Additional Topics:** Equipment and Consumables

### gui.impl.pub.window_impl.Window.position

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.impl.pub.window_impl.Window"
}

**Additional Topics:** Equipment and Consumables

### gui.impl.pub.window_impl.Window.reload

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.pub.window_impl.Window"
}

**Additional Topics:** Equipment and Consumables

### gui.impl.pub.window_impl.Window.resetLayer

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.pub.window_impl.Window"
}

**Additional Topics:** Equipment and Consumables

### gui.impl.pub.window_impl.Window.setContent

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, view)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.pub.window_impl.Window"
}

**Additional Topics:** Equipment and Consumables

### gui.impl.pub.window_impl.Window.setDecorator

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, decorator)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.pub.window_impl.Window"
}

**Additional Topics:** Equipment and Consumables, Python API and Object Model

### gui.impl.pub.window_impl.Window.setLayer

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, layerID)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.pub.window_impl.Window"
}

**Additional Topics:** Equipment and Consumables

### gui.impl.pub.window_impl.Window.setParent

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, parent)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.pub.window_impl.Window"
}

**Additional Topics:** Equipment and Consumables

### gui.impl.pub.window_impl.Window.show

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.pub.window_impl.Window"
}

**Additional Topics:** Equipment and Consumables

### gui.impl.pub.window_impl.Window.showingStatus

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.impl.pub.window_impl.Window"
}

**Additional Topics:** Equipment and Consumables

### gui.impl.pub.window_impl.Window.size

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.impl.pub.window_impl.Window"
}

**Additional Topics:** Equipment and Consumables

### gui.impl.pub.window_impl.Window.stateFlag

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.impl.pub.window_impl.Window"
}

**Additional Topics:** Equipment and Consumables

### gui.impl.pub.window_impl.Window.tryFocus

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.pub.window_impl.Window"
}

**Additional Topics:** Equipment and Consumables

### gui.impl.pub.window_impl.Window.typeFlag

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.impl.pub.window_impl.Window"
}

**Additional Topics:** Equipment and Consumables

### gui.impl.pub.window_impl.Window.uniqueID

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.impl.pub.window_impl.Window"
}

**Additional Topics:** Equipment and Consumables

### gui.impl.pub.window_impl.Window.windowFlags

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.impl.pub.window_impl.Window"
}

**Additional Topics:** Equipment and Consumables

### gui.impl.pub.window_impl.Window.windowStatus

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.impl.pub.window_impl.Window"
}

**Additional Topics:** Equipment and Consumables, Platform and System Integration

### gui.impl.pub.window_impl.WindowImpl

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

### gui.impl.pub.window_impl.WindowImpl._onClosed

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.pub.window_impl.WindowImpl"
}

**Additional Topics:** Equipment and Consumables

### gui.impl.pub.window_impl.WindowImpl._onDecoratorReady

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.pub.window_impl.WindowImpl"
}

**Additional Topics:** Equipment and Consumables, Python API and Object Model

### gui.impl.pub.window_impl.WindowImpl._onDecoratorReleased

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.pub.window_impl.WindowImpl"
}

**Additional Topics:** Equipment and Consumables, Python API and Object Model

### gui.impl.pub.window_impl.WindowImpl._onMinimize

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.pub.window_impl.WindowImpl"
}

**Additional Topics:** Equipment and Consumables

### gui.impl.pub.window_impl.WindowImpl.area

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.impl.pub.window_impl.WindowImpl"
}

**Additional Topics:** Equipment and Consumables

### gui.impl.pub.window_impl.WindowImpl.cascade

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.pub.window_impl.WindowImpl"
}

**Additional Topics:** Equipment and Consumables

### gui.impl.pub.window_impl.WindowImpl.center

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.pub.window_impl.WindowImpl"
}

**Additional Topics:** Equipment and Consumables

### gui.impl.pub.window_impl.WindowImpl.move

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.pub.window_impl.WindowImpl"
}

**Additional Topics:** Equipment and Consumables

### gui.impl.pub.window_impl.WindowImpl.windowModel

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.impl.pub.window_impl.WindowImpl"
}

**Additional Topics:** Battle Modes and Scenarios, Equipment and Consumables

### gui.impl.pub.window_impl.WindowLayer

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

**Additional Topics:** Equipment and Consumables

### gui.impl.pub.window_impl.WindowModel

- Type: class
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "attribute_count": 13, 
  "attribute_names": [
    "_initialize", 
    "getCanMinimize", 
    "getRawTitle", 
    "getTitle", 
    "onClosed", 
    "onMinimized", 
    "setCanMinimize", 
    "setRawTitle", 
    "setTitle"
  ], 
  "bases": [
    "frameworks.wulf.view.view_model.ViewModel"
  ]
}

**Additional Topics:** Battle Modes and Scenarios, Equipment and Consumables

### gui.impl.pub.window_impl.WindowModel._initialize

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.pub.window_impl.WindowModel"
}

**Additional Topics:** Battle Modes and Scenarios, Equipment and Consumables

### gui.impl.pub.window_impl.WindowModel.getCanMinimize

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.pub.window_impl.WindowModel"
}

**Additional Topics:** Battle Modes and Scenarios, Equipment and Consumables

### gui.impl.pub.window_impl.WindowModel.getRawTitle

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.pub.window_impl.WindowModel"
}

**Additional Topics:** Battle Modes and Scenarios, Equipment and Consumables

### gui.impl.pub.window_impl.WindowModel.getTitle

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.pub.window_impl.WindowModel"
}

**Additional Topics:** Battle Modes and Scenarios, Equipment and Consumables

### gui.impl.pub.window_impl.WindowModel.setCanMinimize

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, value)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.pub.window_impl.WindowModel"
}

**Additional Topics:** Battle Modes and Scenarios, Equipment and Consumables

### gui.impl.pub.window_impl.WindowModel.setRawTitle

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, value)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.pub.window_impl.WindowModel"
}

**Additional Topics:** Battle Modes and Scenarios, Equipment and Consumables

### gui.impl.pub.window_impl.WindowModel.setTitle

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, value)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.pub.window_impl.WindowModel"
}

**Additional Topics:** Battle Modes and Scenarios, Equipment and Consumables

### gui.impl.pub.window_impl.WindowSettings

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

**Additional Topics:** Equipment and Consumables, Platform and System Integration, Resources and Configuration, XML and Game Configuration

### gui.impl.pub.window_impl.WindowSettings.areaID

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": true, 
  "owner_class": "gui.impl.pub.window_impl.WindowSettings"
}

**Additional Topics:** Equipment and Consumables, Platform and System Integration, Resources and Configuration, XML and Game Configuration

### gui.impl.pub.window_impl.WindowSettings.clear

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.pub.window_impl.WindowSettings"
}

**Additional Topics:** Equipment and Consumables, Platform and System Integration, Resources and Configuration, XML and Game Configuration

### gui.impl.pub.window_impl.WindowSettings.content

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": true, 
  "owner_class": "gui.impl.pub.window_impl.WindowSettings"
}

**Additional Topics:** Equipment and Consumables, Platform and System Integration, Resources and Configuration, XML and Game Configuration

### gui.impl.pub.window_impl.WindowSettings.decorator

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": true, 
  "owner_class": "gui.impl.pub.window_impl.WindowSettings"
}

**Additional Topics:** Equipment and Consumables, Platform and System Integration, Python API and Object Model, Resources and Configuration

### gui.impl.pub.window_impl.WindowSettings.flags

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": true, 
  "owner_class": "gui.impl.pub.window_impl.WindowSettings"
}

**Additional Topics:** Equipment and Consumables, Platform and System Integration, Resources and Configuration, XML and Game Configuration

### gui.impl.pub.window_impl.WindowSettings.layer

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": true, 
  "owner_class": "gui.impl.pub.window_impl.WindowSettings"
}

**Additional Topics:** Equipment and Consumables, Platform and System Integration, Resources and Configuration, XML and Game Configuration

### gui.impl.pub.window_impl.WindowSettings.name

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": true, 
  "owner_class": "gui.impl.pub.window_impl.WindowSettings"
}

**Additional Topics:** Equipment and Consumables, Platform and System Integration, Resources and Configuration, XML and Game Configuration

### gui.impl.pub.window_impl.WindowSettings.ownerViewID

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": true, 
  "owner_class": "gui.impl.pub.window_impl.WindowSettings"
}

### gui.impl.pub.window_impl.WindowSettings.parent

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": true, 
  "owner_class": "gui.impl.pub.window_impl.WindowSettings"
}

**Additional Topics:** Equipment and Consumables, Platform and System Integration, Resources and Configuration, XML and Game Configuration

### gui.impl.pub.window_impl.WindowSettings.proxy

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.impl.pub.window_impl.WindowSettings"
}

**Additional Topics:** Equipment and Consumables, Platform and System Integration, Resources and Configuration, XML and Game Configuration

### gui.impl.pub.window_impl._logger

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

## Relationships

- gui.impl.pub.window_impl.PositionAnchor - **INHERITS** -> shared_utils.CONST_CONTAINER (Runtime class __bases__)
- gui.impl.pub.window_impl - **IMPORTS** -> logging (Runtime module namespace reference)
- gui.impl.pub.window_impl.WindowSettings - **INHERITS** -> __builtin__.object (Runtime class __bases__)
- gui.impl.pub.window_impl.WindowSettings - **DECLARES_PROPERTY** -> gui.impl.pub.window_impl.WindowSettings.layer (Runtime property descriptor)
- gui.impl.pub.window_impl.WindowSettings - **DECLARES_PROPERTY** -> gui.impl.pub.window_impl.WindowSettings.name (Runtime property descriptor)
- gui.impl.pub.window_impl.WindowSettings - **DECLARES_PROPERTY** -> gui.impl.pub.window_impl.WindowSettings.parent (Runtime property descriptor)
- gui.impl.pub.window_impl.WindowSettings - **DECLARES_METHOD** -> gui.impl.pub.window_impl.WindowSettings.clear (Runtime class dictionary)
- gui.impl.pub.window_impl.WindowSettings - **DECLARES_PROPERTY** -> gui.impl.pub.window_impl.WindowSettings.ownerViewID (Runtime property descriptor)
- gui.impl.pub.window_impl.WindowSettings - **DECLARES_PROPERTY** -> gui.impl.pub.window_impl.WindowSettings.content (Runtime property descriptor)
- gui.impl.pub.window_impl.WindowSettings - **DECLARES_PROPERTY** -> gui.impl.pub.window_impl.WindowSettings.flags (Runtime property descriptor)
- gui.impl.pub.window_impl.WindowSettings - **DECLARES_PROPERTY** -> gui.impl.pub.window_impl.WindowSettings.proxy (Runtime property descriptor)
- gui.impl.pub.window_impl.WindowSettings - **DECLARES_PROPERTY** -> gui.impl.pub.window_impl.WindowSettings.decorator (Runtime property descriptor)
- gui.impl.pub.window_impl.WindowSettings - **DECLARES_PROPERTY** -> gui.impl.pub.window_impl.WindowSettings.areaID (Runtime property descriptor)
- gui.impl.pub.window_impl - **IMPORTS** -> helpers.dependency (Runtime module namespace reference)
- gui.impl.pub.window_impl.WindowLayer - **INHERITS** -> shared_utils.CONST_CONTAINER (Runtime class __bases__)
- gui.impl.pub.window_impl.IGuiLoader - **INHERITS** -> __builtin__.object (Runtime class __bases__)
- gui.impl.pub.window_impl.IGuiLoader - **DECLARES_PROPERTY** -> gui.impl.pub.window_impl.IGuiLoader.entitiesFactory (Runtime property descriptor)
- gui.impl.pub.window_impl.IGuiLoader - **DECLARES_PROPERTY** -> gui.impl.pub.window_impl.IGuiLoader.scale (Runtime property descriptor)
- gui.impl.pub.window_impl.IGuiLoader - **DECLARES_PROPERTY** -> gui.impl.pub.window_impl.IGuiLoader.resourceManager (Runtime property descriptor)
- gui.impl.pub.window_impl.IGuiLoader - **DECLARES_PROPERTY** -> gui.impl.pub.window_impl.IGuiLoader.uiLogger (Runtime property descriptor)
- gui.impl.pub.window_impl.IGuiLoader - **DECLARES_PROPERTY** -> gui.impl.pub.window_impl.IGuiLoader.formatters (Runtime property descriptor)
- gui.impl.pub.window_impl.IGuiLoader - **DECLARES_METHOD** -> gui.impl.pub.window_impl.IGuiLoader.fini (Runtime class dictionary)
- gui.impl.pub.window_impl.IGuiLoader - **DECLARES_METHOD** -> gui.impl.pub.window_impl.IGuiLoader.init (Runtime class dictionary)
- gui.impl.pub.window_impl.IGuiLoader - **DECLARES_PROPERTY** -> gui.impl.pub.window_impl.IGuiLoader.layoutManager (Runtime property descriptor)
- gui.impl.pub.window_impl.IGuiLoader - **DECLARES_PROPERTY** -> gui.impl.pub.window_impl.IGuiLoader.windowsManager (Runtime property descriptor)
- gui.impl.pub.window_impl.IGuiLoader - **DECLARES_PROPERTY** -> gui.impl.pub.window_impl.IGuiLoader.systemLocale (Runtime property descriptor)
- gui.impl.pub.window_impl.IGuiLoader - **DECLARES_PROPERTY** -> gui.impl.pub.window_impl.IGuiLoader.tutorial (Runtime property descriptor)
- gui.impl.pub.window_impl - **EXPOSES_RUNTIME_INSTANCE** -> BWLogging.BWLogger (Instance found in module global namespace)
- gui.impl.pub.window_impl.Window - **INHERITS** -> frameworks.wulf.py_object_binder.PyObjectEntity (Runtime class __bases__)
- gui.impl.pub.window_impl.Window - **DECLARES_METHOD** -> gui.impl.pub.window_impl.Window.load (Runtime class dictionary)
- gui.impl.pub.window_impl.Window - **DECLARES_METHOD** -> gui.impl.pub.window_impl.Window._cFocusChanged (Runtime class dictionary)
- gui.impl.pub.window_impl.Window - **DECLARES_PROPERTY** -> gui.impl.pub.window_impl.Window.layer (Runtime property descriptor)
- gui.impl.pub.window_impl.Window - **DECLARES_METHOD** -> gui.impl.pub.window_impl.Window._cInit (Runtime class dictionary)
- gui.impl.pub.window_impl.Window - **DECLARES_PROPERTY** -> gui.impl.pub.window_impl.Window.uniqueID (Runtime property descriptor)
- gui.impl.pub.window_impl.Window - **DECLARES_METHOD** -> gui.impl.pub.window_impl.Window._Window__attachToDecorator (Runtime class dictionary)
- gui.impl.pub.window_impl.Window - **DECLARES_METHOD** -> gui.impl.pub.window_impl.Window.show (Runtime class dictionary)
- gui.impl.pub.window_impl.Window - **DECLARES_METHOD** -> gui.impl.pub.window_impl.Window._Window__onDecoratorStatusChanged (Runtime class dictionary)
- gui.impl.pub.window_impl.Window - **DECLARES_METHOD** -> gui.impl.pub.window_impl.Window.tryFocus (Runtime class dictionary)
- gui.impl.pub.window_impl.Window - **DECLARES_PROPERTY** -> gui.impl.pub.window_impl.Window.typeFlag (Runtime property descriptor)
- gui.impl.pub.window_impl.Window - **DECLARES_METHOD** -> gui.impl.pub.window_impl.Window._cFini (Runtime class dictionary)
- gui.impl.pub.window_impl.Window - **DECLARES_METHOD** -> gui.impl.pub.window_impl.Window._onReady (Runtime class dictionary)
- gui.impl.pub.window_impl.Window - **DECLARES_METHOD** -> gui.impl.pub.window_impl.Window._swapShowingStates (Runtime class dictionary)
- gui.impl.pub.window_impl.Window - **DECLARES_METHOD** -> gui.impl.pub.window_impl.Window._getDecoratorViewModel (Runtime class dictionary)
- gui.impl.pub.window_impl.Window - **DECLARES_PROPERTY** -> gui.impl.pub.window_impl.Window.showingStatus (Runtime property descriptor)
- gui.impl.pub.window_impl.Window - **DECLARES_METHOD** -> gui.impl.pub.window_impl.Window._cPositionChanged (Runtime class dictionary)
- gui.impl.pub.window_impl.Window - **DECLARES_METHOD** -> gui.impl.pub.window_impl.Window.setParent (Runtime class dictionary)
- gui.impl.pub.window_impl.Window - **DECLARES_METHOD** -> gui.impl.pub.window_impl.Window.resetLayer (Runtime class dictionary)
- gui.impl.pub.window_impl.Window - **DECLARES_METHOD** -> gui.impl.pub.window_impl.Window._onContentReady (Runtime class dictionary)
- gui.impl.pub.window_impl.Window - **DECLARES_METHOD** -> gui.impl.pub.window_impl.Window._cReady (Runtime class dictionary)
- gui.impl.pub.window_impl.Window - **DECLARES_METHOD** -> gui.impl.pub.window_impl.Window._onHidden (Runtime class dictionary)
- gui.impl.pub.window_impl.Window - **DECLARES_PROPERTY** -> gui.impl.pub.window_impl.Window.windowFlags (Runtime property descriptor)
- gui.impl.pub.window_impl.Window - **DECLARES_METHOD** -> gui.impl.pub.window_impl.Window._Window__detachFromDecorator (Runtime class dictionary)
- gui.impl.pub.window_impl.Window - **DECLARES_PROPERTY** -> gui.impl.pub.window_impl.Window.content (Runtime property descriptor)
- gui.impl.pub.window_impl.Window - **DECLARES_METHOD** -> gui.impl.pub.window_impl.Window._Window__detachFromContent (Runtime class dictionary)
- gui.impl.pub.window_impl.Window - **DECLARES_PROPERTY** -> gui.impl.pub.window_impl.Window.isReady (Runtime property descriptor)
- gui.impl.pub.window_impl.Window - **DECLARES_METHOD** -> gui.impl.pub.window_impl.Window._onShown (Runtime class dictionary)
- gui.impl.pub.window_impl.Window - **DECLARES_METHOD** -> gui.impl.pub.window_impl.Window.destroy (Runtime class dictionary)
- gui.impl.pub.window_impl.Window - **DECLARES_PROPERTY** -> gui.impl.pub.window_impl.Window.size (Runtime property descriptor)
- gui.impl.pub.window_impl.Window - **DECLARES_METHOD** -> gui.impl.pub.window_impl.Window.isHidden (Runtime class dictionary)
- gui.impl.pub.window_impl.Window - **DECLARES_METHOD** -> gui.impl.pub.window_impl.Window._onContentReleased (Runtime class dictionary)
- gui.impl.pub.window_impl.Window - **DECLARES_METHOD** -> gui.impl.pub.window_impl.Window._Window__onContentStatusChanged (Runtime class dictionary)
- gui.impl.pub.window_impl.Window - **DECLARES_METHOD** -> gui.impl.pub.window_impl.Window._cResized (Runtime class dictionary)
- gui.impl.pub.window_impl.Window - **DECLARES_METHOD** -> gui.impl.pub.window_impl.Window._finalize (Runtime class dictionary)
- gui.impl.pub.window_impl.Window - **DECLARES_METHOD** -> gui.impl.pub.window_impl.Window._onDecoratorReady (Runtime class dictionary)
- gui.impl.pub.window_impl.Window - **DECLARES_PROPERTY** -> gui.impl.pub.window_impl.Window.parent (Runtime property descriptor)
- gui.impl.pub.window_impl.Window - **DECLARES_METHOD** -> gui.impl.pub.window_impl.Window._onFocus (Runtime class dictionary)
- gui.impl.pub.window_impl.Window - **DECLARES_METHOD** -> gui.impl.pub.window_impl.Window._Window__attachToContent (Runtime class dictionary)
- gui.impl.pub.window_impl.Window - **DECLARES_METHOD** -> gui.impl.pub.window_impl.Window._onDecoratorReleased (Runtime class dictionary)
- gui.impl.pub.window_impl.Window - **DECLARES_METHOD** -> gui.impl.pub.window_impl.Window.hide (Runtime class dictionary)
- gui.impl.pub.window_impl.Window - **DECLARES_METHOD** -> gui.impl.pub.window_impl.Window.canBeClosed (Runtime class dictionary)
- gui.impl.pub.window_impl.Window - **DECLARES_METHOD** -> gui.impl.pub.window_impl.Window.checkWindowFlags (Runtime class dictionary)
- gui.impl.pub.window_impl.Window - **DECLARES_PROPERTY** -> gui.impl.pub.window_impl.Window.decorator (Runtime property descriptor)
- gui.impl.pub.window_impl.Window - **DECLARES_METHOD** -> gui.impl.pub.window_impl.Window.setContent (Runtime class dictionary)
- gui.impl.pub.window_impl.Window - **DECLARES_METHOD** -> gui.impl.pub.window_impl.Window._cWindowStatusChanged (Runtime class dictionary)
- gui.impl.pub.window_impl.Window - **DECLARES_PROPERTY** -> gui.impl.pub.window_impl.Window.globalPosition (Runtime property descriptor)
- gui.impl.pub.window_impl.Window - **DECLARES_METHOD** -> gui.impl.pub.window_impl.Window.setDecorator (Runtime class dictionary)
- gui.impl.pub.window_impl.Window - **DECLARES_METHOD** -> gui.impl.pub.window_impl.Window.isModal (Runtime class dictionary)
- gui.impl.pub.window_impl.Window - **DECLARES_METHOD** -> gui.impl.pub.window_impl.Window._initialize (Runtime class dictionary)
- gui.impl.pub.window_impl.Window - **DECLARES_METHOD** -> gui.impl.pub.window_impl.Window.setLayer (Runtime class dictionary)
- gui.impl.pub.window_impl.Window - **DECLARES_METHOD** -> gui.impl.pub.window_impl.Window.reload (Runtime class dictionary)
- gui.impl.pub.window_impl.Window - **DECLARES_PROPERTY** -> gui.impl.pub.window_impl.Window.isFocused (Runtime property descriptor)
- gui.impl.pub.window_impl.Window - **DECLARES_PROPERTY** -> gui.impl.pub.window_impl.Window.stateFlag (Runtime property descriptor)
- gui.impl.pub.window_impl.Window - **DECLARES_PROPERTY** -> gui.impl.pub.window_impl.Window.modalityFlag (Runtime property descriptor)
- gui.impl.pub.window_impl.Window - **DECLARES_PROPERTY** -> gui.impl.pub.window_impl.Window.position (Runtime property descriptor)
- gui.impl.pub.window_impl.Window - **DECLARES_METHOD** -> gui.impl.pub.window_impl.Window.getName (Runtime class dictionary)
- gui.impl.pub.window_impl.Window - **DECLARES_PROPERTY** -> gui.impl.pub.window_impl.Window.windowStatus (Runtime property descriptor)
- gui.impl.pub.window_impl.Window - **DECLARES_METHOD** -> gui.impl.pub.window_impl.Window._cShowingStatusChanged (Runtime class dictionary)
- gui.impl.pub.window_impl.WindowImpl - **INHERITS** -> frameworks.wulf.windows_system.window.Window (Runtime class __bases__)
- gui.impl.pub.window_impl.WindowImpl - **DECLARES_METHOD** -> gui.impl.pub.window_impl.WindowImpl._onClosed (Runtime class dictionary)
- gui.impl.pub.window_impl.WindowImpl - **DECLARES_METHOD** -> gui.impl.pub.window_impl.WindowImpl._onMinimize (Runtime class dictionary)
- gui.impl.pub.window_impl.WindowImpl - **DECLARES_METHOD** -> gui.impl.pub.window_impl.WindowImpl.center (Runtime class dictionary)
- gui.impl.pub.window_impl.WindowImpl - **DECLARES_PROPERTY** -> gui.impl.pub.window_impl.WindowImpl.area (Runtime property descriptor)
- gui.impl.pub.window_impl.WindowImpl - **DECLARES_METHOD** -> gui.impl.pub.window_impl.WindowImpl.move (Runtime class dictionary)
- gui.impl.pub.window_impl.WindowImpl - **DECLARES_METHOD** -> gui.impl.pub.window_impl.WindowImpl.cascade (Runtime class dictionary)
- gui.impl.pub.window_impl.WindowImpl - **DECLARES_METHOD** -> gui.impl.pub.window_impl.WindowImpl._onDecoratorReleased (Runtime class dictionary)
- gui.impl.pub.window_impl.WindowImpl - **DECLARES_PROPERTY** -> gui.impl.pub.window_impl.WindowImpl.windowModel (Runtime property descriptor)
- gui.impl.pub.window_impl.WindowImpl - **DECLARES_METHOD** -> gui.impl.pub.window_impl.WindowImpl._onDecoratorReady (Runtime class dictionary)
- gui.impl.pub.window_impl - **IMPORTS** -> typing (Runtime module namespace reference)
- gui.impl.pub.window_impl.WindowModel - **INHERITS** -> frameworks.wulf.view.view_model.ViewModel (Runtime class __bases__)
- gui.impl.pub.window_impl.WindowModel - **DECLARES_METHOD** -> gui.impl.pub.window_impl.WindowModel.getCanMinimize (Runtime class dictionary)
- gui.impl.pub.window_impl.WindowModel - **DECLARES_METHOD** -> gui.impl.pub.window_impl.WindowModel.getRawTitle (Runtime class dictionary)
- gui.impl.pub.window_impl.WindowModel - **DECLARES_METHOD** -> gui.impl.pub.window_impl.WindowModel.setCanMinimize (Runtime class dictionary)
- gui.impl.pub.window_impl.WindowModel - **DECLARES_METHOD** -> gui.impl.pub.window_impl.WindowModel.setTitle (Runtime class dictionary)
- gui.impl.pub.window_impl.WindowModel - **DECLARES_METHOD** -> gui.impl.pub.window_impl.WindowModel.getTitle (Runtime class dictionary)
- gui.impl.pub.window_impl.WindowModel - **DECLARES_METHOD** -> gui.impl.pub.window_impl.WindowModel.setRawTitle (Runtime class dictionary)
- gui.impl.pub.window_impl.WindowModel - **DECLARES_METHOD** -> gui.impl.pub.window_impl.WindowModel._initialize (Runtime class dictionary)