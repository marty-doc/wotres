# gui.impl.gui_decorators

- **Source:** REPL
- **Source Status:** CONFIRMED
- **Topic:** User Interface
- **Identifier:** REPL://module/gui.impl.gui_decorators
- **Objects:** 57
- **Updated:** 2026-12-02 11:10:19

## Objects

### gui.impl.gui_decorators

- Type: module
- Evidence Levels: CONFIRMED

**Representation:**

scripts/client/gui/impl/gui_decorators.pyc

**Attributes and Metadata (JSON):**

{
  "attribute_count": 19, 
  "attribute_names": [
    "View", 
    "ViewLifeCycleToRegions", 
    "ViewStatus", 
    "_REGION_FORMAT", 
    "_logger", 
    "absolute_import", 
    "args2params", 
    "functools", 
    "getargspec", 
    "inspect", 
    "logging", 
    "regions", 
    "trackLifeCycle"
  ]
}

**Additional Topics:** Equipment and Consumables, Python API and Object Model

### gui.impl.gui_decorators.View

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

**Additional Topics:** Equipment and Consumables, Python API and Object Model

### gui.impl.gui_decorators.View._cFini

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.gui_decorators.View"
}

**Additional Topics:** Equipment and Consumables, Python API and Object Model

### gui.impl.gui_decorators.View._cFocusChanged

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, focused)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.gui_decorators.View"
}

**Additional Topics:** Equipment and Consumables, Python API and Object Model

### gui.impl.gui_decorators.View._cInit

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.gui_decorators.View"
}

**Additional Topics:** Equipment and Consumables, Python API and Object Model

### gui.impl.gui_decorators.View._cOnViewEventReceived

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, cppObject)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.gui_decorators.View"
}

**Additional Topics:** Equipment and Consumables, Events and Handlers, Python API and Object Model

### gui.impl.gui_decorators.View._cReady

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.gui_decorators.View"
}

**Additional Topics:** Equipment and Consumables, Python API and Object Model

### gui.impl.gui_decorators.View._cShowingStatusChanged

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, oldStatus, newStatus)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.gui_decorators.View"
}

**Additional Topics:** Equipment and Consumables, Python API and Object Model

### gui.impl.gui_decorators.View._cViewStatusChanged

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, oldStatus, newStatus)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.gui_decorators.View"
}

**Additional Topics:** Equipment and Consumables, Python API and Object Model

### gui.impl.gui_decorators.View._finalize

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.gui_decorators.View"
}

**Additional Topics:** Equipment and Consumables, Python API and Object Model

### gui.impl.gui_decorators.View._initialize

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, *args, **kwargs)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.gui_decorators.View"
}

**Additional Topics:** Equipment and Consumables, Python API and Object Model

### gui.impl.gui_decorators.View._onFocus

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, focused)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.gui_decorators.View"
}

**Additional Topics:** Equipment and Consumables, Python API and Object Model

### gui.impl.gui_decorators.View._onHidden

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.gui_decorators.View"
}

**Additional Topics:** Equipment and Consumables, Python API and Object Model

### gui.impl.gui_decorators.View._onLoaded

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, *args, **kwargs)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.gui_decorators.View"
}

**Additional Topics:** Equipment and Consumables, Python API and Object Model

### gui.impl.gui_decorators.View._onLoading

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, *args, **kwargs)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.gui_decorators.View"
}

**Additional Topics:** Equipment and Consumables, Python API and Object Model

### gui.impl.gui_decorators.View._onReady

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.gui_decorators.View"
}

**Additional Topics:** Equipment and Consumables, Python API and Object Model

### gui.impl.gui_decorators.View._onShown

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.gui_decorators.View"
}

**Additional Topics:** Equipment and Consumables, Python API and Object Model

### gui.impl.gui_decorators.View._swapShowingStates

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, oldStatus, newStatus)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.gui_decorators.View"
}

**Additional Topics:** Equipment and Consumables, Python API and Object Model

### gui.impl.gui_decorators.View._swapStates

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, oldStatus, newStatus)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.gui_decorators.View"
}

**Additional Topics:** Equipment and Consumables, Python API and Object Model

### gui.impl.gui_decorators.View.addChild

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.gui_decorators.View"
}

**Additional Topics:** Equipment and Consumables, Python API and Object Model

### gui.impl.gui_decorators.View.canBeClosed

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.gui_decorators.View"
}

**Additional Topics:** Equipment and Consumables, Python API and Object Model

### gui.impl.gui_decorators.View.checkViewFlags

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, flags)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.gui_decorators.View"
}

**Additional Topics:** Equipment and Consumables, Python API and Object Model

### gui.impl.gui_decorators.View.createContextMenu

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, event)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.gui_decorators.View"
}

**Additional Topics:** Equipment and Consumables, Localization and Text, Python API and Object Model

### gui.impl.gui_decorators.View.createPopOver

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, event)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.gui_decorators.View"
}

**Additional Topics:** Equipment and Consumables, Python API and Object Model

### gui.impl.gui_decorators.View.createToolTip

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, event)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.gui_decorators.View"
}

**Additional Topics:** Equipment and Consumables, Python API and Object Model

### gui.impl.gui_decorators.View.destroy

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.gui_decorators.View"
}

**Additional Topics:** Damage and Destruction, Equipment and Consumables, Python API and Object Model

### gui.impl.gui_decorators.View.destroyWindow

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.gui_decorators.View"
}

### gui.impl.gui_decorators.View.getChild

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, childId)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.gui_decorators.View"
}

**Additional Topics:** Equipment and Consumables, Python API and Object Model

### gui.impl.gui_decorators.View.getChildView

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, resourceID)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.gui_decorators.View"
}

**Additional Topics:** Equipment and Consumables, Python API and Object Model

### gui.impl.gui_decorators.View.getParentView

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.gui_decorators.View"
}

**Additional Topics:** Equipment and Consumables, Python API and Object Model

### gui.impl.gui_decorators.View.getParentWindow

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.gui_decorators.View"
}

### gui.impl.gui_decorators.View.getViewModel

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.gui_decorators.View"
}

**Additional Topics:** Battle Modes and Scenarios, Equipment and Consumables, Python API and Object Model

### gui.impl.gui_decorators.View.getWindow

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.gui_decorators.View"
}

### gui.impl.gui_decorators.View.hide

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.gui_decorators.View"
}

**Additional Topics:** Equipment and Consumables, Python API and Object Model

### gui.impl.gui_decorators.View.isFocused

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.impl.gui_decorators.View"
}

**Additional Topics:** Equipment and Consumables, Python API and Object Model

### gui.impl.gui_decorators.View.layer

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.impl.gui_decorators.View"
}

**Additional Topics:** Equipment and Consumables, Python API and Object Model

### gui.impl.gui_decorators.View.layoutID

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.impl.gui_decorators.View"
}

**Additional Topics:** Equipment and Consumables, Python API and Object Model

### gui.impl.gui_decorators.View.load

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.gui_decorators.View"
}

**Additional Topics:** Equipment and Consumables, Python API and Object Model

### gui.impl.gui_decorators.View.removeChild

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.gui_decorators.View"
}

**Additional Topics:** Equipment and Consumables, Python API and Object Model

### gui.impl.gui_decorators.View.setChildView

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.gui_decorators.View"
}

**Additional Topics:** Equipment and Consumables, Python API and Object Model

### gui.impl.gui_decorators.View.sharedLayoutID

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.impl.gui_decorators.View"
}

**Additional Topics:** Equipment and Consumables, Python API and Object Model

### gui.impl.gui_decorators.View.show

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.gui_decorators.View"
}

**Additional Topics:** Equipment and Consumables, Python API and Object Model

### gui.impl.gui_decorators.View.showingStatus

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.impl.gui_decorators.View"
}

**Additional Topics:** Equipment and Consumables, Python API and Object Model

### gui.impl.gui_decorators.View.soundManager

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.impl.gui_decorators.View"
}

**Additional Topics:** Sound and Audio, Equipment and Consumables, Python API and Object Model

### gui.impl.gui_decorators.View.uniqueID

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.impl.gui_decorators.View"
}

**Additional Topics:** Equipment and Consumables, Python API and Object Model

### gui.impl.gui_decorators.View.viewFlags

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.impl.gui_decorators.View"
}

**Additional Topics:** Equipment and Consumables, Python API and Object Model

### gui.impl.gui_decorators.View.viewStatus

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.impl.gui_decorators.View"
}

**Additional Topics:** Equipment and Consumables, Python API and Object Model

### gui.impl.gui_decorators.ViewLifeCycleToRegions

- Type: class
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "attribute_count": 10, 
  "attribute_names": [
    "_ViewLifeCycleToRegions__enter", 
    "_ViewLifeCycleToRegions__exit", 
    "_ViewLifeCycleToRegions__trigger", 
    "_ViewLifeCycleToRegions__uniqueName", 
    "_ViewLifeCycleToRegions__viewStatus"
  ], 
  "bases": [
    "__builtin__.object"
  ]
}

**Additional Topics:** Equipment and Consumables, Python API and Object Model

### gui.impl.gui_decorators.ViewLifeCycleToRegions._ViewLifeCycleToRegions__enter

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.gui_decorators.ViewLifeCycleToRegions"
}

**Additional Topics:** Equipment and Consumables, Python API and Object Model

### gui.impl.gui_decorators.ViewLifeCycleToRegions._ViewLifeCycleToRegions__exit

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.gui_decorators.ViewLifeCycleToRegions"
}

**Additional Topics:** Equipment and Consumables, Python API and Object Model

### gui.impl.gui_decorators.ViewLifeCycleToRegions._ViewLifeCycleToRegions__trigger

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, newState)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.gui_decorators.ViewLifeCycleToRegions"
}

**Additional Topics:** Equipment and Consumables, Python API and Object Model

### gui.impl.gui_decorators.ViewStatus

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

**Additional Topics:** Equipment and Consumables, Python API and Object Model

### gui.impl.gui_decorators._REGION_FORMAT

- Type: constant
- Evidence Levels: CONFIRMED

**Representation:**

view.{}.{}

**Attributes and Metadata (JSON):**

{
  "value_type": "__builtin__.str"
}

**Additional Topics:** Equipment and Consumables, Python API and Object Model

### gui.impl.gui_decorators._logger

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

**Additional Topics:** Equipment and Consumables, Logging and Diagnostics, Python API and Object Model

### gui.impl.gui_decorators.args2params

- Type: function
- Evidence Levels: CONFIRMED
- Signature: (*types)

**Attributes and Metadata (JSON):**

{
  "callable": true
}

**Additional Topics:** Equipment and Consumables, Python API and Object Model

### gui.impl.gui_decorators.getargspec

- Type: function
- Evidence Levels: CONFIRMED
- Signature: (func)

**Attributes and Metadata (JSON):**

{
  "callable": true
}

**Additional Topics:** Equipment and Consumables, Python API and Object Model

### gui.impl.gui_decorators.trackLifeCycle

- Type: function
- Evidence Levels: CONFIRMED
- Signature: (uniqueName)

**Attributes and Metadata (JSON):**

{
  "callable": true
}

**Additional Topics:** Equipment and Consumables, Python API and Object Model, Vehicle Physics and Movement

## Relationships

- gui.impl.gui_decorators.ViewStatus - **INHERITS** -> shared_utils.CONST_CONTAINER (Runtime class __bases__)
- gui.impl.gui_decorators - **IMPORTS** -> logging (Runtime module namespace reference)
- gui.impl.gui_decorators.ViewLifeCycleToRegions - **INHERITS** -> __builtin__.object (Runtime class __bases__)
- gui.impl.gui_decorators.ViewLifeCycleToRegions - **DECLARES_METHOD** -> gui.impl.gui_decorators.ViewLifeCycleToRegions._ViewLifeCycleToRegions__trigger (Runtime class dictionary)
- gui.impl.gui_decorators.ViewLifeCycleToRegions - **DECLARES_METHOD** -> gui.impl.gui_decorators.ViewLifeCycleToRegions._ViewLifeCycleToRegions__enter (Runtime class dictionary)
- gui.impl.gui_decorators.ViewLifeCycleToRegions - **DECLARES_METHOD** -> gui.impl.gui_decorators.ViewLifeCycleToRegions._ViewLifeCycleToRegions__exit (Runtime class dictionary)
- gui.impl.gui_decorators - **IMPORTS** -> inspect (Runtime module namespace reference)
- gui.impl.gui_decorators - **IMPORTS** -> helpers.uniprof.regions (Runtime module namespace reference)
- gui.impl.gui_decorators - **EXPOSES_RUNTIME_INSTANCE** -> BWLogging.BWLogger (Instance found in module global namespace)
- gui.impl.gui_decorators - **IMPORTS** -> functools (Runtime module namespace reference)
- gui.impl.gui_decorators.View - **INHERITS** -> frameworks.wulf.py_object_binder.PyObjectEntity (Runtime class __bases__)
- gui.impl.gui_decorators.View - **INHERITS** -> py2to3.patched_typing.Generic (Runtime class __bases__)
- gui.impl.gui_decorators.View - **DECLARES_PROPERTY** -> gui.impl.gui_decorators.View.sharedLayoutID (Runtime property descriptor)
- gui.impl.gui_decorators.View - **DECLARES_PROPERTY** -> gui.impl.gui_decorators.View.layoutID (Runtime property descriptor)
- gui.impl.gui_decorators.View - **DECLARES_PROPERTY** -> gui.impl.gui_decorators.View.layer (Runtime property descriptor)
- gui.impl.gui_decorators.View - **DECLARES_PROPERTY** -> gui.impl.gui_decorators.View.uniqueID (Runtime property descriptor)
- gui.impl.gui_decorators.View - **DECLARES_METHOD** -> gui.impl.gui_decorators.View.getParentWindow (Runtime class dictionary)
- gui.impl.gui_decorators.View - **DECLARES_METHOD** -> gui.impl.gui_decorators.View._cViewStatusChanged (Runtime class dictionary)
- gui.impl.gui_decorators.View - **DECLARES_METHOD** -> gui.impl.gui_decorators.View.createPopOver (Runtime class dictionary)
- gui.impl.gui_decorators.View - **DECLARES_METHOD** -> gui.impl.gui_decorators.View.addChild (Runtime class dictionary)
- gui.impl.gui_decorators.View - **DECLARES_METHOD** -> gui.impl.gui_decorators.View._cInit (Runtime class dictionary)
- gui.impl.gui_decorators.View - **DECLARES_METHOD** -> gui.impl.gui_decorators.View.getWindow (Runtime class dictionary)
- gui.impl.gui_decorators.View - **DECLARES_METHOD** -> gui.impl.gui_decorators.View.getChildView (Runtime class dictionary)
- gui.impl.gui_decorators.View - **DECLARES_METHOD** -> gui.impl.gui_decorators.View._swapShowingStates (Runtime class dictionary)
- gui.impl.gui_decorators.View - **DECLARES_METHOD** -> gui.impl.gui_decorators.View._cFini (Runtime class dictionary)
- gui.impl.gui_decorators.View - **DECLARES_PROPERTY** -> gui.impl.gui_decorators.View.viewFlags (Runtime property descriptor)
- gui.impl.gui_decorators.View - **DECLARES_METHOD** -> gui.impl.gui_decorators.View.hide (Runtime class dictionary)
- gui.impl.gui_decorators.View - **DECLARES_PROPERTY** -> gui.impl.gui_decorators.View.showingStatus (Runtime property descriptor)
- gui.impl.gui_decorators.View - **DECLARES_METHOD** -> gui.impl.gui_decorators.View.createToolTip (Runtime class dictionary)
- gui.impl.gui_decorators.View - **DECLARES_METHOD** -> gui.impl.gui_decorators.View.show (Runtime class dictionary)
- gui.impl.gui_decorators.View - **DECLARES_METHOD** -> gui.impl.gui_decorators.View._cReady (Runtime class dictionary)
- gui.impl.gui_decorators.View - **DECLARES_METHOD** -> gui.impl.gui_decorators.View._onHidden (Runtime class dictionary)
- gui.impl.gui_decorators.View - **DECLARES_METHOD** -> gui.impl.gui_decorators.View.load (Runtime class dictionary)
- gui.impl.gui_decorators.View - **DECLARES_METHOD** -> gui.impl.gui_decorators.View._onReady (Runtime class dictionary)
- gui.impl.gui_decorators.View - **DECLARES_PROPERTY** -> gui.impl.gui_decorators.View.soundManager (Runtime property descriptor)
- gui.impl.gui_decorators.View - **DECLARES_METHOD** -> gui.impl.gui_decorators.View.getChild (Runtime class dictionary)
- gui.impl.gui_decorators.View - **DECLARES_METHOD** -> gui.impl.gui_decorators.View._onShown (Runtime class dictionary)
- gui.impl.gui_decorators.View - **DECLARES_METHOD** -> gui.impl.gui_decorators.View.destroy (Runtime class dictionary)
- gui.impl.gui_decorators.View - **DECLARES_METHOD** -> gui.impl.gui_decorators.View._onLoaded (Runtime class dictionary)
- gui.impl.gui_decorators.View - **DECLARES_METHOD** -> gui.impl.gui_decorators.View._swapStates (Runtime class dictionary)
- gui.impl.gui_decorators.View - **DECLARES_METHOD** -> gui.impl.gui_decorators.View._finalize (Runtime class dictionary)
- gui.impl.gui_decorators.View - **DECLARES_METHOD** -> gui.impl.gui_decorators.View._onFocus (Runtime class dictionary)
- gui.impl.gui_decorators.View - **DECLARES_PROPERTY** -> gui.impl.gui_decorators.View.isFocused (Runtime property descriptor)
- gui.impl.gui_decorators.View - **DECLARES_PROPERTY** -> gui.impl.gui_decorators.View.viewStatus (Runtime property descriptor)
- gui.impl.gui_decorators.View - **DECLARES_METHOD** -> gui.impl.gui_decorators.View.getParentView (Runtime class dictionary)
- gui.impl.gui_decorators.View - **DECLARES_METHOD** -> gui.impl.gui_decorators.View.createContextMenu (Runtime class dictionary)
- gui.impl.gui_decorators.View - **DECLARES_METHOD** -> gui.impl.gui_decorators.View.canBeClosed (Runtime class dictionary)
- gui.impl.gui_decorators.View - **DECLARES_METHOD** -> gui.impl.gui_decorators.View.destroyWindow (Runtime class dictionary)
- gui.impl.gui_decorators.View - **DECLARES_METHOD** -> gui.impl.gui_decorators.View.setChildView (Runtime class dictionary)
- gui.impl.gui_decorators.View - **DECLARES_METHOD** -> gui.impl.gui_decorators.View.getViewModel (Runtime class dictionary)
- gui.impl.gui_decorators.View - **DECLARES_METHOD** -> gui.impl.gui_decorators.View._onLoading (Runtime class dictionary)
- gui.impl.gui_decorators.View - **DECLARES_METHOD** -> gui.impl.gui_decorators.View._initialize (Runtime class dictionary)
- gui.impl.gui_decorators.View - **DECLARES_METHOD** -> gui.impl.gui_decorators.View._cFocusChanged (Runtime class dictionary)
- gui.impl.gui_decorators.View - **DECLARES_METHOD** -> gui.impl.gui_decorators.View.removeChild (Runtime class dictionary)
- gui.impl.gui_decorators.View - **DECLARES_METHOD** -> gui.impl.gui_decorators.View._cOnViewEventReceived (Runtime class dictionary)
- gui.impl.gui_decorators.View - **DECLARES_METHOD** -> gui.impl.gui_decorators.View._cShowingStatusChanged (Runtime class dictionary)
- gui.impl.gui_decorators.View - **DECLARES_METHOD** -> gui.impl.gui_decorators.View.checkViewFlags (Runtime class dictionary)