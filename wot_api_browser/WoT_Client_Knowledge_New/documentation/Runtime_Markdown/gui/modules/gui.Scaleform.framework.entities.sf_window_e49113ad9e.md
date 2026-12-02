# gui.Scaleform.framework.entities.sf_window

- **Source:** REPL
- **Source Status:** CONFIRMED
- **Topic:** User Interface
- **Identifier:** REPL://module/gui.Scaleform.framework.entities.sf_window
- **Objects:** 106
- **Updated:** 2026-12-02 11:03:27

## Objects

### gui.Scaleform.framework.entities.sf_window

- Type: module
- Evidence Levels: CONFIRMED

**Representation:**

scripts/client/gui/Scaleform/framework/entities/sf_window.pyc

**Attributes and Metadata (JSON):**

{
  "attribute_count": 27, 
  "attribute_names": [
    "AsyncReturn", 
    "EVENT_BUS_SCOPE", 
    "Event", 
    "IGuiLoader", 
    "SFWindow", 
    "ShowingStatus", 
    "SoftException", 
    "Window", 
    "WindowFlags", 
    "WindowSettings", 
    "WindowStatus", 
    "_logger", 
    "absolute_import", 
    "dependency", 
    "events", 
    "g_eventBus", 
    "logging", 
    "typing", 
    "weakref", 
    "wg_async", 
    "wg_await"
  ]
}

### gui.Scaleform.framework.entities.sf_window.AsyncReturn

- Type: class
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "attribute_count": 5, 
  "attribute_names": [
    "value"
  ], 
  "bases": [
    "exceptions.StopIteration"
  ]
}

### gui.Scaleform.framework.entities.sf_window.EVENT_BUS_SCOPE

- Type: class
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "attribute_count": 11, 
  "attribute_names": [
    "ALL", 
    "BATTLE", 
    "DEFAULT", 
    "GLOBAL", 
    "LOBBY", 
    "STATS", 
    "STRONGHOLD"
  ], 
  "bases": [
    "__builtin__.object"
  ]
}

### gui.Scaleform.framework.entities.sf_window.IGuiLoader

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

### gui.Scaleform.framework.entities.sf_window.IGuiLoader.entitiesFactory

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.Scaleform.framework.entities.sf_window.IGuiLoader"
}

### gui.Scaleform.framework.entities.sf_window.IGuiLoader.fini

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.framework.entities.sf_window.IGuiLoader"
}

### gui.Scaleform.framework.entities.sf_window.IGuiLoader.formatters

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.Scaleform.framework.entities.sf_window.IGuiLoader"
}

### gui.Scaleform.framework.entities.sf_window.IGuiLoader.init

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.framework.entities.sf_window.IGuiLoader"
}

### gui.Scaleform.framework.entities.sf_window.IGuiLoader.layoutManager

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.Scaleform.framework.entities.sf_window.IGuiLoader"
}

### gui.Scaleform.framework.entities.sf_window.IGuiLoader.resourceManager

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.Scaleform.framework.entities.sf_window.IGuiLoader"
}

### gui.Scaleform.framework.entities.sf_window.IGuiLoader.scale

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.Scaleform.framework.entities.sf_window.IGuiLoader"
}

### gui.Scaleform.framework.entities.sf_window.IGuiLoader.systemLocale

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.Scaleform.framework.entities.sf_window.IGuiLoader"
}

### gui.Scaleform.framework.entities.sf_window.IGuiLoader.tutorial

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.Scaleform.framework.entities.sf_window.IGuiLoader"
}

### gui.Scaleform.framework.entities.sf_window.IGuiLoader.uiLogger

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.Scaleform.framework.entities.sf_window.IGuiLoader"
}

### gui.Scaleform.framework.entities.sf_window.IGuiLoader.windowsManager

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.Scaleform.framework.entities.sf_window.IGuiLoader"
}

### gui.Scaleform.framework.entities.sf_window.SFWindow

- Type: class
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "attribute_count": 25, 
  "attribute_names": [
    "_SFWindow__fireEvent", 
    "_SFWindow__guiLoader", 
    "_SFWindow__loadParams", 
    "_SFWindow__onViewDispose", 
    "_SFWindow__scope", 
    "_SFWindow__view", 
    "_finalize", 
    "args", 
    "content", 
    "getName", 
    "isParamsEqual", 
    "kwargs", 
    "load", 
    "loadParams", 
    "onContentLoaded", 
    "setContent", 
    "setViewLoaded", 
    "showingStatus", 
    "wait", 
    "windowStatus"
  ], 
  "bases": [
    "frameworks.wulf.windows_system.window.Window"
  ]
}

### gui.Scaleform.framework.entities.sf_window.SFWindow._SFWindow__onViewDispose

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, _)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.framework.entities.sf_window.SFWindow"
}

### gui.Scaleform.framework.entities.sf_window.SFWindow._finalize

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.framework.entities.sf_window.SFWindow"
}

### gui.Scaleform.framework.entities.sf_window.SFWindow.content

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.Scaleform.framework.entities.sf_window.SFWindow"
}

### gui.Scaleform.framework.entities.sf_window.SFWindow.getName

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.framework.entities.sf_window.SFWindow"
}

### gui.Scaleform.framework.entities.sf_window.SFWindow.isParamsEqual

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.framework.entities.sf_window.SFWindow"
}

### gui.Scaleform.framework.entities.sf_window.SFWindow.load

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.framework.entities.sf_window.SFWindow"
}

### gui.Scaleform.framework.entities.sf_window.SFWindow.loadParams

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.Scaleform.framework.entities.sf_window.SFWindow"
}

### gui.Scaleform.framework.entities.sf_window.SFWindow.setContent

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, view)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.framework.entities.sf_window.SFWindow"
}

### gui.Scaleform.framework.entities.sf_window.SFWindow.setViewLoaded

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.framework.entities.sf_window.SFWindow"
}

### gui.Scaleform.framework.entities.sf_window.SFWindow.showingStatus

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.Scaleform.framework.entities.sf_window.SFWindow"
}

### gui.Scaleform.framework.entities.sf_window.SFWindow.wait

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (*args, **kwargs)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.framework.entities.sf_window.SFWindow"
}

### gui.Scaleform.framework.entities.sf_window.SFWindow.windowStatus

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.Scaleform.framework.entities.sf_window.SFWindow"
}

### gui.Scaleform.framework.entities.sf_window.ShowingStatus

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

### gui.Scaleform.framework.entities.sf_window.ShowingStatus._member_type_

- Type: method
- Evidence Levels: CONFIRMED

**Documentation:**

The most base type

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.framework.entities.sf_window.ShowingStatus"
}

### gui.Scaleform.framework.entities.sf_window.SoftException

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

### gui.Scaleform.framework.entities.sf_window.Window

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

### gui.Scaleform.framework.entities.sf_window.Window._Window__attachToContent

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.framework.entities.sf_window.Window"
}

### gui.Scaleform.framework.entities.sf_window.Window._Window__attachToDecorator

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.framework.entities.sf_window.Window"
}

### gui.Scaleform.framework.entities.sf_window.Window._Window__detachFromContent

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.framework.entities.sf_window.Window"
}

### gui.Scaleform.framework.entities.sf_window.Window._Window__detachFromDecorator

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.framework.entities.sf_window.Window"
}

### gui.Scaleform.framework.entities.sf_window.Window._Window__onContentStatusChanged

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, newStatus)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.framework.entities.sf_window.Window"
}

### gui.Scaleform.framework.entities.sf_window.Window._Window__onDecoratorStatusChanged

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, newStatus)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.framework.entities.sf_window.Window"
}

### gui.Scaleform.framework.entities.sf_window.Window._cFini

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.framework.entities.sf_window.Window"
}

### gui.Scaleform.framework.entities.sf_window.Window._cFocusChanged

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, focused)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.framework.entities.sf_window.Window"
}

### gui.Scaleform.framework.entities.sf_window.Window._cInit

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.framework.entities.sf_window.Window"
}

### gui.Scaleform.framework.entities.sf_window.Window._cPositionChanged

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, x, y)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.framework.entities.sf_window.Window"
}

### gui.Scaleform.framework.entities.sf_window.Window._cReady

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.framework.entities.sf_window.Window"
}

### gui.Scaleform.framework.entities.sf_window.Window._cResized

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, width, height)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.framework.entities.sf_window.Window"
}

### gui.Scaleform.framework.entities.sf_window.Window._cShowingStatusChanged

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, oldStatus, newStatus)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.framework.entities.sf_window.Window"
}

### gui.Scaleform.framework.entities.sf_window.Window._cWindowStatusChanged

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, _, newStatus)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.framework.entities.sf_window.Window"
}

### gui.Scaleform.framework.entities.sf_window.Window._finalize

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.framework.entities.sf_window.Window"
}

### gui.Scaleform.framework.entities.sf_window.Window._getDecoratorViewModel

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.framework.entities.sf_window.Window"
}

### gui.Scaleform.framework.entities.sf_window.Window._initialize

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.framework.entities.sf_window.Window"
}

### gui.Scaleform.framework.entities.sf_window.Window._onContentReady

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.framework.entities.sf_window.Window"
}

### gui.Scaleform.framework.entities.sf_window.Window._onContentReleased

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.framework.entities.sf_window.Window"
}

### gui.Scaleform.framework.entities.sf_window.Window._onDecoratorReady

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.framework.entities.sf_window.Window"
}

### gui.Scaleform.framework.entities.sf_window.Window._onDecoratorReleased

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.framework.entities.sf_window.Window"
}

### gui.Scaleform.framework.entities.sf_window.Window._onFocus

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, focused)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.framework.entities.sf_window.Window"
}

### gui.Scaleform.framework.entities.sf_window.Window._onHidden

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.framework.entities.sf_window.Window"
}

### gui.Scaleform.framework.entities.sf_window.Window._onReady

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.framework.entities.sf_window.Window"
}

### gui.Scaleform.framework.entities.sf_window.Window._onShown

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.framework.entities.sf_window.Window"
}

### gui.Scaleform.framework.entities.sf_window.Window._swapShowingStates

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, oldStatus, newStatus)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.framework.entities.sf_window.Window"
}

### gui.Scaleform.framework.entities.sf_window.Window.canBeClosed

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.framework.entities.sf_window.Window"
}

### gui.Scaleform.framework.entities.sf_window.Window.checkWindowFlags

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, flags)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.framework.entities.sf_window.Window"
}

### gui.Scaleform.framework.entities.sf_window.Window.content

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.Scaleform.framework.entities.sf_window.Window"
}

### gui.Scaleform.framework.entities.sf_window.Window.decorator

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.Scaleform.framework.entities.sf_window.Window"
}

### gui.Scaleform.framework.entities.sf_window.Window.destroy

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.framework.entities.sf_window.Window"
}

### gui.Scaleform.framework.entities.sf_window.Window.getName

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.framework.entities.sf_window.Window"
}

### gui.Scaleform.framework.entities.sf_window.Window.globalPosition

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.Scaleform.framework.entities.sf_window.Window"
}

### gui.Scaleform.framework.entities.sf_window.Window.hide

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.framework.entities.sf_window.Window"
}

### gui.Scaleform.framework.entities.sf_window.Window.isFocused

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.Scaleform.framework.entities.sf_window.Window"
}

### gui.Scaleform.framework.entities.sf_window.Window.isHidden

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.framework.entities.sf_window.Window"
}

### gui.Scaleform.framework.entities.sf_window.Window.isModal

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.framework.entities.sf_window.Window"
}

### gui.Scaleform.framework.entities.sf_window.Window.isReady

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": true, 
  "owner_class": "gui.Scaleform.framework.entities.sf_window.Window"
}

### gui.Scaleform.framework.entities.sf_window.Window.layer

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.Scaleform.framework.entities.sf_window.Window"
}

### gui.Scaleform.framework.entities.sf_window.Window.load

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.framework.entities.sf_window.Window"
}

### gui.Scaleform.framework.entities.sf_window.Window.modalityFlag

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.Scaleform.framework.entities.sf_window.Window"
}

### gui.Scaleform.framework.entities.sf_window.Window.parent

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.Scaleform.framework.entities.sf_window.Window"
}

### gui.Scaleform.framework.entities.sf_window.Window.position

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.Scaleform.framework.entities.sf_window.Window"
}

### gui.Scaleform.framework.entities.sf_window.Window.reload

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.framework.entities.sf_window.Window"
}

### gui.Scaleform.framework.entities.sf_window.Window.resetLayer

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.framework.entities.sf_window.Window"
}

### gui.Scaleform.framework.entities.sf_window.Window.setContent

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, view)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.framework.entities.sf_window.Window"
}

### gui.Scaleform.framework.entities.sf_window.Window.setDecorator

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, decorator)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.framework.entities.sf_window.Window"
}

### gui.Scaleform.framework.entities.sf_window.Window.setLayer

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, layerID)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.framework.entities.sf_window.Window"
}

### gui.Scaleform.framework.entities.sf_window.Window.setParent

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, parent)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.framework.entities.sf_window.Window"
}

### gui.Scaleform.framework.entities.sf_window.Window.show

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.framework.entities.sf_window.Window"
}

### gui.Scaleform.framework.entities.sf_window.Window.showingStatus

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.Scaleform.framework.entities.sf_window.Window"
}

### gui.Scaleform.framework.entities.sf_window.Window.size

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.Scaleform.framework.entities.sf_window.Window"
}

### gui.Scaleform.framework.entities.sf_window.Window.stateFlag

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.Scaleform.framework.entities.sf_window.Window"
}

### gui.Scaleform.framework.entities.sf_window.Window.tryFocus

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.framework.entities.sf_window.Window"
}

### gui.Scaleform.framework.entities.sf_window.Window.typeFlag

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.Scaleform.framework.entities.sf_window.Window"
}

### gui.Scaleform.framework.entities.sf_window.Window.uniqueID

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.Scaleform.framework.entities.sf_window.Window"
}

### gui.Scaleform.framework.entities.sf_window.Window.windowFlags

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.Scaleform.framework.entities.sf_window.Window"
}

### gui.Scaleform.framework.entities.sf_window.Window.windowStatus

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.Scaleform.framework.entities.sf_window.Window"
}

### gui.Scaleform.framework.entities.sf_window.WindowFlags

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

### gui.Scaleform.framework.entities.sf_window.WindowSettings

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

### gui.Scaleform.framework.entities.sf_window.WindowSettings.areaID

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": true, 
  "owner_class": "gui.Scaleform.framework.entities.sf_window.WindowSettings"
}

### gui.Scaleform.framework.entities.sf_window.WindowSettings.clear

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.framework.entities.sf_window.WindowSettings"
}

### gui.Scaleform.framework.entities.sf_window.WindowSettings.content

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": true, 
  "owner_class": "gui.Scaleform.framework.entities.sf_window.WindowSettings"
}

### gui.Scaleform.framework.entities.sf_window.WindowSettings.decorator

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": true, 
  "owner_class": "gui.Scaleform.framework.entities.sf_window.WindowSettings"
}

### gui.Scaleform.framework.entities.sf_window.WindowSettings.flags

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": true, 
  "owner_class": "gui.Scaleform.framework.entities.sf_window.WindowSettings"
}

### gui.Scaleform.framework.entities.sf_window.WindowSettings.layer

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": true, 
  "owner_class": "gui.Scaleform.framework.entities.sf_window.WindowSettings"
}

### gui.Scaleform.framework.entities.sf_window.WindowSettings.name

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": true, 
  "owner_class": "gui.Scaleform.framework.entities.sf_window.WindowSettings"
}

### gui.Scaleform.framework.entities.sf_window.WindowSettings.ownerViewID

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": true, 
  "owner_class": "gui.Scaleform.framework.entities.sf_window.WindowSettings"
}

### gui.Scaleform.framework.entities.sf_window.WindowSettings.parent

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": true, 
  "owner_class": "gui.Scaleform.framework.entities.sf_window.WindowSettings"
}

### gui.Scaleform.framework.entities.sf_window.WindowSettings.proxy

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.Scaleform.framework.entities.sf_window.WindowSettings"
}

### gui.Scaleform.framework.entities.sf_window.WindowStatus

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

### gui.Scaleform.framework.entities.sf_window._logger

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

### gui.Scaleform.framework.entities.sf_window.wg_async

- Type: function
- Evidence Levels: CONFIRMED
- Signature: (func)

**Attributes and Metadata (JSON):**

{
  "callable": true
}

### gui.Scaleform.framework.entities.sf_window.wg_await

- Type: function
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "callable": true
}

## Relationships

- gui.Scaleform.framework.entities.sf_window.AsyncReturn - **INHERITS** -> exceptions.StopIteration (Runtime class __bases__)
- gui.Scaleform.framework.entities.sf_window.ShowingStatus - **INHERITS** -> enum.Enum (Runtime class __bases__)
- gui.Scaleform.framework.entities.sf_window.ShowingStatus - **DECLARES_METHOD** -> gui.Scaleform.framework.entities.sf_window.ShowingStatus._member_type_ (Runtime class dictionary)
- gui.Scaleform.framework.entities.sf_window - **IMPORTS** -> typing (Runtime module namespace reference)
- gui.Scaleform.framework.entities.sf_window.WindowFlags - **INHERITS** -> shared_utils.CONST_CONTAINER (Runtime class __bases__)
- gui.Scaleform.framework.entities.sf_window - **EXPOSES_RUNTIME_INSTANCE** -> BWLogging.BWLogger (Instance found in module global namespace)
- gui.Scaleform.framework.entities.sf_window.Window - **INHERITS** -> frameworks.wulf.py_object_binder.PyObjectEntity (Runtime class __bases__)
- gui.Scaleform.framework.entities.sf_window.Window - **DECLARES_METHOD** -> gui.Scaleform.framework.entities.sf_window.Window.load (Runtime class dictionary)
- gui.Scaleform.framework.entities.sf_window.Window - **DECLARES_METHOD** -> gui.Scaleform.framework.entities.sf_window.Window._cFocusChanged (Runtime class dictionary)
- gui.Scaleform.framework.entities.sf_window.Window - **DECLARES_PROPERTY** -> gui.Scaleform.framework.entities.sf_window.Window.layer (Runtime property descriptor)
- gui.Scaleform.framework.entities.sf_window.Window - **DECLARES_METHOD** -> gui.Scaleform.framework.entities.sf_window.Window._cInit (Runtime class dictionary)
- gui.Scaleform.framework.entities.sf_window.Window - **DECLARES_PROPERTY** -> gui.Scaleform.framework.entities.sf_window.Window.uniqueID (Runtime property descriptor)
- gui.Scaleform.framework.entities.sf_window.Window - **DECLARES_METHOD** -> gui.Scaleform.framework.entities.sf_window.Window._Window__attachToDecorator (Runtime class dictionary)
- gui.Scaleform.framework.entities.sf_window.Window - **DECLARES_METHOD** -> gui.Scaleform.framework.entities.sf_window.Window.show (Runtime class dictionary)
- gui.Scaleform.framework.entities.sf_window.Window - **DECLARES_METHOD** -> gui.Scaleform.framework.entities.sf_window.Window._Window__onDecoratorStatusChanged (Runtime class dictionary)
- gui.Scaleform.framework.entities.sf_window.Window - **DECLARES_METHOD** -> gui.Scaleform.framework.entities.sf_window.Window.tryFocus (Runtime class dictionary)
- gui.Scaleform.framework.entities.sf_window.Window - **DECLARES_PROPERTY** -> gui.Scaleform.framework.entities.sf_window.Window.typeFlag (Runtime property descriptor)
- gui.Scaleform.framework.entities.sf_window.Window - **DECLARES_METHOD** -> gui.Scaleform.framework.entities.sf_window.Window._cFini (Runtime class dictionary)
- gui.Scaleform.framework.entities.sf_window.Window - **DECLARES_METHOD** -> gui.Scaleform.framework.entities.sf_window.Window._onReady (Runtime class dictionary)
- gui.Scaleform.framework.entities.sf_window.Window - **DECLARES_METHOD** -> gui.Scaleform.framework.entities.sf_window.Window._swapShowingStates (Runtime class dictionary)
- gui.Scaleform.framework.entities.sf_window.Window - **DECLARES_METHOD** -> gui.Scaleform.framework.entities.sf_window.Window._getDecoratorViewModel (Runtime class dictionary)
- gui.Scaleform.framework.entities.sf_window.Window - **DECLARES_PROPERTY** -> gui.Scaleform.framework.entities.sf_window.Window.showingStatus (Runtime property descriptor)
- gui.Scaleform.framework.entities.sf_window.Window - **DECLARES_METHOD** -> gui.Scaleform.framework.entities.sf_window.Window._cPositionChanged (Runtime class dictionary)
- gui.Scaleform.framework.entities.sf_window.Window - **DECLARES_METHOD** -> gui.Scaleform.framework.entities.sf_window.Window.setParent (Runtime class dictionary)
- gui.Scaleform.framework.entities.sf_window.Window - **DECLARES_METHOD** -> gui.Scaleform.framework.entities.sf_window.Window.resetLayer (Runtime class dictionary)
- gui.Scaleform.framework.entities.sf_window.Window - **DECLARES_METHOD** -> gui.Scaleform.framework.entities.sf_window.Window._onContentReady (Runtime class dictionary)
- gui.Scaleform.framework.entities.sf_window.Window - **DECLARES_METHOD** -> gui.Scaleform.framework.entities.sf_window.Window._cReady (Runtime class dictionary)
- gui.Scaleform.framework.entities.sf_window.Window - **DECLARES_METHOD** -> gui.Scaleform.framework.entities.sf_window.Window._onHidden (Runtime class dictionary)
- gui.Scaleform.framework.entities.sf_window.Window - **DECLARES_PROPERTY** -> gui.Scaleform.framework.entities.sf_window.Window.windowFlags (Runtime property descriptor)
- gui.Scaleform.framework.entities.sf_window.Window - **DECLARES_METHOD** -> gui.Scaleform.framework.entities.sf_window.Window._Window__detachFromDecorator (Runtime class dictionary)
- gui.Scaleform.framework.entities.sf_window.Window - **DECLARES_PROPERTY** -> gui.Scaleform.framework.entities.sf_window.Window.content (Runtime property descriptor)
- gui.Scaleform.framework.entities.sf_window.Window - **DECLARES_METHOD** -> gui.Scaleform.framework.entities.sf_window.Window._Window__detachFromContent (Runtime class dictionary)
- gui.Scaleform.framework.entities.sf_window.Window - **DECLARES_PROPERTY** -> gui.Scaleform.framework.entities.sf_window.Window.isReady (Runtime property descriptor)
- gui.Scaleform.framework.entities.sf_window.Window - **DECLARES_METHOD** -> gui.Scaleform.framework.entities.sf_window.Window._onShown (Runtime class dictionary)
- gui.Scaleform.framework.entities.sf_window.Window - **DECLARES_METHOD** -> gui.Scaleform.framework.entities.sf_window.Window.destroy (Runtime class dictionary)
- gui.Scaleform.framework.entities.sf_window.Window - **DECLARES_PROPERTY** -> gui.Scaleform.framework.entities.sf_window.Window.size (Runtime property descriptor)
- gui.Scaleform.framework.entities.sf_window.Window - **DECLARES_METHOD** -> gui.Scaleform.framework.entities.sf_window.Window.isHidden (Runtime class dictionary)
- gui.Scaleform.framework.entities.sf_window.Window - **DECLARES_METHOD** -> gui.Scaleform.framework.entities.sf_window.Window._onContentReleased (Runtime class dictionary)
- gui.Scaleform.framework.entities.sf_window.Window - **DECLARES_METHOD** -> gui.Scaleform.framework.entities.sf_window.Window._Window__onContentStatusChanged (Runtime class dictionary)
- gui.Scaleform.framework.entities.sf_window.Window - **DECLARES_METHOD** -> gui.Scaleform.framework.entities.sf_window.Window._cResized (Runtime class dictionary)
- gui.Scaleform.framework.entities.sf_window.Window - **DECLARES_METHOD** -> gui.Scaleform.framework.entities.sf_window.Window._finalize (Runtime class dictionary)
- gui.Scaleform.framework.entities.sf_window.Window - **DECLARES_METHOD** -> gui.Scaleform.framework.entities.sf_window.Window._onDecoratorReady (Runtime class dictionary)
- gui.Scaleform.framework.entities.sf_window.Window - **DECLARES_PROPERTY** -> gui.Scaleform.framework.entities.sf_window.Window.parent (Runtime property descriptor)
- gui.Scaleform.framework.entities.sf_window.Window - **DECLARES_METHOD** -> gui.Scaleform.framework.entities.sf_window.Window._onFocus (Runtime class dictionary)
- gui.Scaleform.framework.entities.sf_window.Window - **DECLARES_METHOD** -> gui.Scaleform.framework.entities.sf_window.Window._Window__attachToContent (Runtime class dictionary)
- gui.Scaleform.framework.entities.sf_window.Window - **DECLARES_METHOD** -> gui.Scaleform.framework.entities.sf_window.Window._onDecoratorReleased (Runtime class dictionary)
- gui.Scaleform.framework.entities.sf_window.Window - **DECLARES_METHOD** -> gui.Scaleform.framework.entities.sf_window.Window.hide (Runtime class dictionary)
- gui.Scaleform.framework.entities.sf_window.Window - **DECLARES_METHOD** -> gui.Scaleform.framework.entities.sf_window.Window.canBeClosed (Runtime class dictionary)
- gui.Scaleform.framework.entities.sf_window.Window - **DECLARES_METHOD** -> gui.Scaleform.framework.entities.sf_window.Window.checkWindowFlags (Runtime class dictionary)
- gui.Scaleform.framework.entities.sf_window.Window - **DECLARES_PROPERTY** -> gui.Scaleform.framework.entities.sf_window.Window.decorator (Runtime property descriptor)
- gui.Scaleform.framework.entities.sf_window.Window - **DECLARES_METHOD** -> gui.Scaleform.framework.entities.sf_window.Window.setContent (Runtime class dictionary)
- gui.Scaleform.framework.entities.sf_window.Window - **DECLARES_METHOD** -> gui.Scaleform.framework.entities.sf_window.Window._cWindowStatusChanged (Runtime class dictionary)
- gui.Scaleform.framework.entities.sf_window.Window - **DECLARES_PROPERTY** -> gui.Scaleform.framework.entities.sf_window.Window.globalPosition (Runtime property descriptor)
- gui.Scaleform.framework.entities.sf_window.Window - **DECLARES_METHOD** -> gui.Scaleform.framework.entities.sf_window.Window.setDecorator (Runtime class dictionary)
- gui.Scaleform.framework.entities.sf_window.Window - **DECLARES_METHOD** -> gui.Scaleform.framework.entities.sf_window.Window.isModal (Runtime class dictionary)
- gui.Scaleform.framework.entities.sf_window.Window - **DECLARES_METHOD** -> gui.Scaleform.framework.entities.sf_window.Window._initialize (Runtime class dictionary)
- gui.Scaleform.framework.entities.sf_window.Window - **DECLARES_METHOD** -> gui.Scaleform.framework.entities.sf_window.Window.setLayer (Runtime class dictionary)
- gui.Scaleform.framework.entities.sf_window.Window - **DECLARES_METHOD** -> gui.Scaleform.framework.entities.sf_window.Window.reload (Runtime class dictionary)
- gui.Scaleform.framework.entities.sf_window.Window - **DECLARES_PROPERTY** -> gui.Scaleform.framework.entities.sf_window.Window.isFocused (Runtime property descriptor)
- gui.Scaleform.framework.entities.sf_window.Window - **DECLARES_PROPERTY** -> gui.Scaleform.framework.entities.sf_window.Window.stateFlag (Runtime property descriptor)
- gui.Scaleform.framework.entities.sf_window.Window - **DECLARES_PROPERTY** -> gui.Scaleform.framework.entities.sf_window.Window.modalityFlag (Runtime property descriptor)
- gui.Scaleform.framework.entities.sf_window.Window - **DECLARES_PROPERTY** -> gui.Scaleform.framework.entities.sf_window.Window.position (Runtime property descriptor)
- gui.Scaleform.framework.entities.sf_window.Window - **DECLARES_METHOD** -> gui.Scaleform.framework.entities.sf_window.Window.getName (Runtime class dictionary)
- gui.Scaleform.framework.entities.sf_window.Window - **DECLARES_PROPERTY** -> gui.Scaleform.framework.entities.sf_window.Window.windowStatus (Runtime property descriptor)
- gui.Scaleform.framework.entities.sf_window.Window - **DECLARES_METHOD** -> gui.Scaleform.framework.entities.sf_window.Window._cShowingStatusChanged (Runtime class dictionary)
- gui.Scaleform.framework.entities.sf_window - **IMPORTS** -> gui.shared.events (Runtime module namespace reference)
- gui.Scaleform.framework.entities.sf_window.SoftException - **INHERITS** -> exceptions.Exception (Runtime class __bases__)
- gui.Scaleform.framework.entities.sf_window - **IMPORTS** -> logging (Runtime module namespace reference)
- gui.Scaleform.framework.entities.sf_window.WindowSettings - **INHERITS** -> __builtin__.object (Runtime class __bases__)
- gui.Scaleform.framework.entities.sf_window.WindowSettings - **DECLARES_PROPERTY** -> gui.Scaleform.framework.entities.sf_window.WindowSettings.layer (Runtime property descriptor)
- gui.Scaleform.framework.entities.sf_window.WindowSettings - **DECLARES_PROPERTY** -> gui.Scaleform.framework.entities.sf_window.WindowSettings.name (Runtime property descriptor)
- gui.Scaleform.framework.entities.sf_window.WindowSettings - **DECLARES_PROPERTY** -> gui.Scaleform.framework.entities.sf_window.WindowSettings.parent (Runtime property descriptor)
- gui.Scaleform.framework.entities.sf_window.WindowSettings - **DECLARES_METHOD** -> gui.Scaleform.framework.entities.sf_window.WindowSettings.clear (Runtime class dictionary)
- gui.Scaleform.framework.entities.sf_window.WindowSettings - **DECLARES_PROPERTY** -> gui.Scaleform.framework.entities.sf_window.WindowSettings.ownerViewID (Runtime property descriptor)
- gui.Scaleform.framework.entities.sf_window.WindowSettings - **DECLARES_PROPERTY** -> gui.Scaleform.framework.entities.sf_window.WindowSettings.content (Runtime property descriptor)
- gui.Scaleform.framework.entities.sf_window.WindowSettings - **DECLARES_PROPERTY** -> gui.Scaleform.framework.entities.sf_window.WindowSettings.flags (Runtime property descriptor)
- gui.Scaleform.framework.entities.sf_window.WindowSettings - **DECLARES_PROPERTY** -> gui.Scaleform.framework.entities.sf_window.WindowSettings.proxy (Runtime property descriptor)
- gui.Scaleform.framework.entities.sf_window.WindowSettings - **DECLARES_PROPERTY** -> gui.Scaleform.framework.entities.sf_window.WindowSettings.decorator (Runtime property descriptor)
- gui.Scaleform.framework.entities.sf_window.WindowSettings - **DECLARES_PROPERTY** -> gui.Scaleform.framework.entities.sf_window.WindowSettings.areaID (Runtime property descriptor)
- gui.Scaleform.framework.entities.sf_window - **IMPORTS** -> Event (Runtime module namespace reference)
- gui.Scaleform.framework.entities.sf_window - **IMPORTS** -> weakref (Runtime module namespace reference)
- gui.Scaleform.framework.entities.sf_window - **IMPORTS** -> helpers.dependency (Runtime module namespace reference)
- gui.Scaleform.framework.entities.sf_window.WindowStatus - **INHERITS** -> shared_utils.CONST_CONTAINER (Runtime class __bases__)
- gui.Scaleform.framework.entities.sf_window.IGuiLoader - **INHERITS** -> __builtin__.object (Runtime class __bases__)
- gui.Scaleform.framework.entities.sf_window.IGuiLoader - **DECLARES_PROPERTY** -> gui.Scaleform.framework.entities.sf_window.IGuiLoader.entitiesFactory (Runtime property descriptor)
- gui.Scaleform.framework.entities.sf_window.IGuiLoader - **DECLARES_PROPERTY** -> gui.Scaleform.framework.entities.sf_window.IGuiLoader.scale (Runtime property descriptor)
- gui.Scaleform.framework.entities.sf_window.IGuiLoader - **DECLARES_PROPERTY** -> gui.Scaleform.framework.entities.sf_window.IGuiLoader.resourceManager (Runtime property descriptor)
- gui.Scaleform.framework.entities.sf_window.IGuiLoader - **DECLARES_PROPERTY** -> gui.Scaleform.framework.entities.sf_window.IGuiLoader.uiLogger (Runtime property descriptor)
- gui.Scaleform.framework.entities.sf_window.IGuiLoader - **DECLARES_PROPERTY** -> gui.Scaleform.framework.entities.sf_window.IGuiLoader.formatters (Runtime property descriptor)
- gui.Scaleform.framework.entities.sf_window.IGuiLoader - **DECLARES_METHOD** -> gui.Scaleform.framework.entities.sf_window.IGuiLoader.fini (Runtime class dictionary)
- gui.Scaleform.framework.entities.sf_window.IGuiLoader - **DECLARES_METHOD** -> gui.Scaleform.framework.entities.sf_window.IGuiLoader.init (Runtime class dictionary)
- gui.Scaleform.framework.entities.sf_window.IGuiLoader - **DECLARES_PROPERTY** -> gui.Scaleform.framework.entities.sf_window.IGuiLoader.layoutManager (Runtime property descriptor)
- gui.Scaleform.framework.entities.sf_window.IGuiLoader - **DECLARES_PROPERTY** -> gui.Scaleform.framework.entities.sf_window.IGuiLoader.windowsManager (Runtime property descriptor)
- gui.Scaleform.framework.entities.sf_window.IGuiLoader - **DECLARES_PROPERTY** -> gui.Scaleform.framework.entities.sf_window.IGuiLoader.systemLocale (Runtime property descriptor)
- gui.Scaleform.framework.entities.sf_window.IGuiLoader - **DECLARES_PROPERTY** -> gui.Scaleform.framework.entities.sf_window.IGuiLoader.tutorial (Runtime property descriptor)
- gui.Scaleform.framework.entities.sf_window.EVENT_BUS_SCOPE - **INHERITS** -> __builtin__.object (Runtime class __bases__)
- gui.Scaleform.framework.entities.sf_window.SFWindow - **INHERITS** -> frameworks.wulf.windows_system.window.Window (Runtime class __bases__)
- gui.Scaleform.framework.entities.sf_window.SFWindow - **DECLARES_METHOD** -> gui.Scaleform.framework.entities.sf_window.SFWindow.load (Runtime class dictionary)
- gui.Scaleform.framework.entities.sf_window.SFWindow - **DECLARES_METHOD** -> gui.Scaleform.framework.entities.sf_window.SFWindow._finalize (Runtime class dictionary)
- gui.Scaleform.framework.entities.sf_window.SFWindow - **DECLARES_METHOD** -> gui.Scaleform.framework.entities.sf_window.SFWindow._SFWindow__onViewDispose (Runtime class dictionary)
- gui.Scaleform.framework.entities.sf_window.SFWindow - **DECLARES_METHOD** -> gui.Scaleform.framework.entities.sf_window.SFWindow.setContent (Runtime class dictionary)
- gui.Scaleform.framework.entities.sf_window.SFWindow - **DECLARES_METHOD** -> gui.Scaleform.framework.entities.sf_window.SFWindow.wait (Runtime class dictionary)
- gui.Scaleform.framework.entities.sf_window.SFWindow - **DECLARES_METHOD** -> gui.Scaleform.framework.entities.sf_window.SFWindow.setViewLoaded (Runtime class dictionary)
- gui.Scaleform.framework.entities.sf_window.SFWindow - **DECLARES_PROPERTY** -> gui.Scaleform.framework.entities.sf_window.SFWindow.loadParams (Runtime property descriptor)
- gui.Scaleform.framework.entities.sf_window.SFWindow - **DECLARES_PROPERTY** -> gui.Scaleform.framework.entities.sf_window.SFWindow.showingStatus (Runtime property descriptor)
- gui.Scaleform.framework.entities.sf_window.SFWindow - **DECLARES_METHOD** -> gui.Scaleform.framework.entities.sf_window.SFWindow.getName (Runtime class dictionary)
- gui.Scaleform.framework.entities.sf_window.SFWindow - **DECLARES_PROPERTY** -> gui.Scaleform.framework.entities.sf_window.SFWindow.content (Runtime property descriptor)
- gui.Scaleform.framework.entities.sf_window.SFWindow - **DECLARES_METHOD** -> gui.Scaleform.framework.entities.sf_window.SFWindow.isParamsEqual (Runtime class dictionary)
- gui.Scaleform.framework.entities.sf_window.SFWindow - **DECLARES_PROPERTY** -> gui.Scaleform.framework.entities.sf_window.SFWindow.windowStatus (Runtime property descriptor)