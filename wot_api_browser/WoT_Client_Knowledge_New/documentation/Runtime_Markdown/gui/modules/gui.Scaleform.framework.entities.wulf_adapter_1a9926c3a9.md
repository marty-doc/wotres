# gui.Scaleform.framework.entities.wulf_adapter

- **Source:** REPL
- **Source Status:** CONFIRMED
- **Topic:** User Interface
- **Identifier:** REPL://module/gui.Scaleform.framework.entities.wulf_adapter
- **Objects:** 53
- **Updated:** 2026-12-02 11:03:28

## Objects

### gui.Scaleform.framework.entities.wulf_adapter

- Type: module
- Evidence Levels: CONFIRMED

**Representation:**

scripts/client/gui/Scaleform/framework/entities/wulf_adapter.pyc

**Attributes and Metadata (JSON):**

{
  "attribute_count": 19, 
  "attribute_names": [
    "BigWorld", 
    "Event", 
    "EventManager", 
    "ShowingStatus", 
    "ViewKey", 
    "WindowImpl", 
    "WindowLayer", 
    "WindowStatus", 
    "WulfPackageLayoutAdapter", 
    "_logger", 
    "absolute_import", 
    "logging", 
    "typing"
  ]
}

**Additional Topics:** Equipment and Consumables

### gui.Scaleform.framework.entities.wulf_adapter.Event

- Type: class
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "attribute_count": 10, 
  "attribute_names": [
    "clear"
  ], 
  "bases": [
    "__builtin__.list"
  ]
}

**Additional Topics:** Equipment and Consumables, Events and Handlers

### gui.Scaleform.framework.entities.wulf_adapter.Event.clear

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.framework.entities.wulf_adapter.Event"
}

**Additional Topics:** Equipment and Consumables, Events and Handlers

### gui.Scaleform.framework.entities.wulf_adapter.EventManager

- Type: class
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "attribute_count": 8, 
  "attribute_names": [
    "_EventManager__events", 
    "clear", 
    "hasAnyListener", 
    "register"
  ], 
  "bases": [
    "__builtin__.object"
  ]
}

**Additional Topics:** Equipment and Consumables, Events and Handlers

### gui.Scaleform.framework.entities.wulf_adapter.EventManager.clear

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.framework.entities.wulf_adapter.EventManager"
}

**Additional Topics:** Equipment and Consumables, Events and Handlers

### gui.Scaleform.framework.entities.wulf_adapter.EventManager.hasAnyListener

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.Scaleform.framework.entities.wulf_adapter.EventManager"
}

**Additional Topics:** Events and Handlers, Equipment and Consumables

### gui.Scaleform.framework.entities.wulf_adapter.EventManager.register

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, event)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.framework.entities.wulf_adapter.EventManager"
}

**Additional Topics:** Equipment and Consumables, Events and Handlers

### gui.Scaleform.framework.entities.wulf_adapter.ShowingStatus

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

**Additional Topics:** Equipment and Consumables

### gui.Scaleform.framework.entities.wulf_adapter.ShowingStatus._member_type_

- Type: method
- Evidence Levels: CONFIRMED

**Documentation:**

The most base type

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.framework.entities.wulf_adapter.ShowingStatus"
}

**Additional Topics:** Equipment and Consumables

### gui.Scaleform.framework.entities.wulf_adapter.ViewKey

- Type: class
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "attribute_count": 7, 
  "attribute_names": [], 
  "bases": [
    "gui.Scaleform.framework.entities.View._ViewKey"
  ]
}

### gui.Scaleform.framework.entities.wulf_adapter.WindowImpl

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

### gui.Scaleform.framework.entities.wulf_adapter.WindowImpl._onClosed

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.framework.entities.wulf_adapter.WindowImpl"
}

### gui.Scaleform.framework.entities.wulf_adapter.WindowImpl._onDecoratorReady

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.framework.entities.wulf_adapter.WindowImpl"
}

### gui.Scaleform.framework.entities.wulf_adapter.WindowImpl._onDecoratorReleased

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.framework.entities.wulf_adapter.WindowImpl"
}

### gui.Scaleform.framework.entities.wulf_adapter.WindowImpl._onMinimize

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.framework.entities.wulf_adapter.WindowImpl"
}

### gui.Scaleform.framework.entities.wulf_adapter.WindowImpl.area

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.Scaleform.framework.entities.wulf_adapter.WindowImpl"
}

### gui.Scaleform.framework.entities.wulf_adapter.WindowImpl.cascade

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.framework.entities.wulf_adapter.WindowImpl"
}

### gui.Scaleform.framework.entities.wulf_adapter.WindowImpl.center

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.framework.entities.wulf_adapter.WindowImpl"
}

### gui.Scaleform.framework.entities.wulf_adapter.WindowImpl.move

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.framework.entities.wulf_adapter.WindowImpl"
}

### gui.Scaleform.framework.entities.wulf_adapter.WindowImpl.windowModel

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.Scaleform.framework.entities.wulf_adapter.WindowImpl"
}

### gui.Scaleform.framework.entities.wulf_adapter.WindowLayer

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

### gui.Scaleform.framework.entities.wulf_adapter.WindowStatus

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

### gui.Scaleform.framework.entities.wulf_adapter.WulfPackageLayoutAdapter

- Type: class
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "attribute_count": 49, 
  "attribute_names": [
    "_WulfPackageLayoutAdapter__app", 
    "_WulfPackageLayoutAdapter__eManager", 
    "_WulfPackageLayoutAdapter__isDestroyed", 
    "_WulfPackageLayoutAdapter__key", 
    "_WulfPackageLayoutAdapter__loadID", 
    "_WulfPackageLayoutAdapter__onShowingStatusChanged", 
    "_WulfPackageLayoutAdapter__onStatusChanged", 
    "_WulfPackageLayoutAdapter__onViewLoaded", 
    "_WulfPackageLayoutAdapter__scope", 
    "_WulfPackageLayoutAdapter__settings", 
    "_WulfPackageLayoutAdapter__sfWindow", 
    "_WulfPackageLayoutAdapter__window", 
    "_WulfPackageLayoutAdapter__windowLoad", 
    "alias", 
    "content", 
    "create", 
    "destroy", 
    "getAlias", 
    "getCurrentScope", 
    "getParentWindow", 
    "getSubContainersSettings", 
    "initWindow", 
    "isCreated", 
    "isDisposed", 
    "isViewModal", 
    "key", 
    "layer", 
    "load", 
    "onCreated", 
    "onDispose", 
    "onDisposed", 
    "onWulfViewLoadError", 
    "onWulfViewLoaded", 
    "setEnvironment", 
    "setParentWindow", 
    "setSettings", 
    "setUniqueName", 
    "settings", 
    "shoudBeWrapped", 
    "uiImpl", 
    "uniqueName", 
    "validate", 
    "viewScope"
  ], 
  "bases": [
    "__builtin__.object"
  ]
}

**Additional Topics:** Equipment and Consumables, File System and Packages, Resources and Configuration

### gui.Scaleform.framework.entities.wulf_adapter.WulfPackageLayoutAdapter._WulfPackageLayoutAdapter__onShowingStatusChanged

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, newStatus)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.framework.entities.wulf_adapter.WulfPackageLayoutAdapter"
}

**Additional Topics:** Equipment and Consumables, File System and Packages, Resources and Configuration

### gui.Scaleform.framework.entities.wulf_adapter.WulfPackageLayoutAdapter._WulfPackageLayoutAdapter__onStatusChanged

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, newStatus)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.framework.entities.wulf_adapter.WulfPackageLayoutAdapter"
}

**Additional Topics:** Equipment and Consumables, File System and Packages, Resources and Configuration

### gui.Scaleform.framework.entities.wulf_adapter.WulfPackageLayoutAdapter._WulfPackageLayoutAdapter__onViewLoaded

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.framework.entities.wulf_adapter.WulfPackageLayoutAdapter"
}

### gui.Scaleform.framework.entities.wulf_adapter.WulfPackageLayoutAdapter._WulfPackageLayoutAdapter__windowLoad

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.framework.entities.wulf_adapter.WulfPackageLayoutAdapter"
}

### gui.Scaleform.framework.entities.wulf_adapter.WulfPackageLayoutAdapter.alias

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.Scaleform.framework.entities.wulf_adapter.WulfPackageLayoutAdapter"
}

**Additional Topics:** Equipment and Consumables, File System and Packages, Resources and Configuration

### gui.Scaleform.framework.entities.wulf_adapter.WulfPackageLayoutAdapter.content

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.Scaleform.framework.entities.wulf_adapter.WulfPackageLayoutAdapter"
}

**Additional Topics:** Equipment and Consumables, File System and Packages, Resources and Configuration

### gui.Scaleform.framework.entities.wulf_adapter.WulfPackageLayoutAdapter.create

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.framework.entities.wulf_adapter.WulfPackageLayoutAdapter"
}

**Additional Topics:** Equipment and Consumables, File System and Packages, Resources and Configuration

### gui.Scaleform.framework.entities.wulf_adapter.WulfPackageLayoutAdapter.destroy

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.framework.entities.wulf_adapter.WulfPackageLayoutAdapter"
}

**Additional Topics:** Damage and Destruction, Equipment and Consumables, File System and Packages, Resources and Configuration

### gui.Scaleform.framework.entities.wulf_adapter.WulfPackageLayoutAdapter.getAlias

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.framework.entities.wulf_adapter.WulfPackageLayoutAdapter"
}

**Additional Topics:** Equipment and Consumables, File System and Packages, Resources and Configuration

### gui.Scaleform.framework.entities.wulf_adapter.WulfPackageLayoutAdapter.getCurrentScope

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.framework.entities.wulf_adapter.WulfPackageLayoutAdapter"
}

**Additional Topics:** Equipment and Consumables, File System and Packages, Resources and Configuration

### gui.Scaleform.framework.entities.wulf_adapter.WulfPackageLayoutAdapter.getParentWindow

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.framework.entities.wulf_adapter.WulfPackageLayoutAdapter"
}

### gui.Scaleform.framework.entities.wulf_adapter.WulfPackageLayoutAdapter.getSubContainersSettings

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.framework.entities.wulf_adapter.WulfPackageLayoutAdapter"
}

**Additional Topics:** Resources and Configuration, Equipment and Consumables, File System and Packages, XML and Game Configuration

### gui.Scaleform.framework.entities.wulf_adapter.WulfPackageLayoutAdapter.initWindow

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, windowClass, *args, **kwargs)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.framework.entities.wulf_adapter.WulfPackageLayoutAdapter"
}

### gui.Scaleform.framework.entities.wulf_adapter.WulfPackageLayoutAdapter.isCreated

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.framework.entities.wulf_adapter.WulfPackageLayoutAdapter"
}

**Additional Topics:** Equipment and Consumables, File System and Packages, Resources and Configuration

### gui.Scaleform.framework.entities.wulf_adapter.WulfPackageLayoutAdapter.isDisposed

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.framework.entities.wulf_adapter.WulfPackageLayoutAdapter"
}

**Additional Topics:** Equipment and Consumables, File System and Packages, Resources and Configuration

### gui.Scaleform.framework.entities.wulf_adapter.WulfPackageLayoutAdapter.isViewModal

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.framework.entities.wulf_adapter.WulfPackageLayoutAdapter"
}

### gui.Scaleform.framework.entities.wulf_adapter.WulfPackageLayoutAdapter.key

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.Scaleform.framework.entities.wulf_adapter.WulfPackageLayoutAdapter"
}

**Additional Topics:** Equipment and Consumables, File System and Packages, Resources and Configuration

### gui.Scaleform.framework.entities.wulf_adapter.WulfPackageLayoutAdapter.layer

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.Scaleform.framework.entities.wulf_adapter.WulfPackageLayoutAdapter"
}

**Additional Topics:** Equipment and Consumables, File System and Packages, Resources and Configuration

### gui.Scaleform.framework.entities.wulf_adapter.WulfPackageLayoutAdapter.load

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.framework.entities.wulf_adapter.WulfPackageLayoutAdapter"
}

**Additional Topics:** Equipment and Consumables, File System and Packages, Resources and Configuration

### gui.Scaleform.framework.entities.wulf_adapter.WulfPackageLayoutAdapter.setEnvironment

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, app)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.framework.entities.wulf_adapter.WulfPackageLayoutAdapter"
}

**Additional Topics:** Equipment and Consumables, File System and Packages, Maps and Environment, Resources and Configuration

### gui.Scaleform.framework.entities.wulf_adapter.WulfPackageLayoutAdapter.setParentWindow

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, window)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.framework.entities.wulf_adapter.WulfPackageLayoutAdapter"
}

### gui.Scaleform.framework.entities.wulf_adapter.WulfPackageLayoutAdapter.setSettings

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, settings)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.framework.entities.wulf_adapter.WulfPackageLayoutAdapter"
}

**Additional Topics:** Resources and Configuration, Equipment and Consumables, File System and Packages, XML and Game Configuration

### gui.Scaleform.framework.entities.wulf_adapter.WulfPackageLayoutAdapter.setUniqueName

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, name)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.framework.entities.wulf_adapter.WulfPackageLayoutAdapter"
}

**Additional Topics:** Equipment and Consumables, File System and Packages, Resources and Configuration

### gui.Scaleform.framework.entities.wulf_adapter.WulfPackageLayoutAdapter.settings

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.Scaleform.framework.entities.wulf_adapter.WulfPackageLayoutAdapter"
}

**Additional Topics:** Resources and Configuration, Equipment and Consumables, File System and Packages, XML and Game Configuration

### gui.Scaleform.framework.entities.wulf_adapter.WulfPackageLayoutAdapter.shoudBeWrapped

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (cls, windowClass)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.framework.entities.wulf_adapter.WulfPackageLayoutAdapter"
}

**Additional Topics:** Equipment and Consumables, File System and Packages, Resources and Configuration

### gui.Scaleform.framework.entities.wulf_adapter.WulfPackageLayoutAdapter.uiImpl

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.Scaleform.framework.entities.wulf_adapter.WulfPackageLayoutAdapter"
}

**Additional Topics:** Equipment and Consumables, File System and Packages, Resources and Configuration

### gui.Scaleform.framework.entities.wulf_adapter.WulfPackageLayoutAdapter.uniqueName

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.Scaleform.framework.entities.wulf_adapter.WulfPackageLayoutAdapter"
}

**Additional Topics:** Equipment and Consumables, File System and Packages, Resources and Configuration

### gui.Scaleform.framework.entities.wulf_adapter.WulfPackageLayoutAdapter.validate

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, *args, **kwargs)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.framework.entities.wulf_adapter.WulfPackageLayoutAdapter"
}

**Additional Topics:** Equipment and Consumables, File System and Packages, Resources and Configuration, Security and Validation

### gui.Scaleform.framework.entities.wulf_adapter.WulfPackageLayoutAdapter.viewScope

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.Scaleform.framework.entities.wulf_adapter.WulfPackageLayoutAdapter"
}

### gui.Scaleform.framework.entities.wulf_adapter._logger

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

- gui.Scaleform.framework.entities.wulf_adapter - **IMPORTS** -> logging (Runtime module namespace reference)
- gui.Scaleform.framework.entities.wulf_adapter.WindowLayer - **INHERITS** -> shared_utils.CONST_CONTAINER (Runtime class __bases__)
- gui.Scaleform.framework.entities.wulf_adapter.ShowingStatus - **INHERITS** -> enum.Enum (Runtime class __bases__)
- gui.Scaleform.framework.entities.wulf_adapter.ShowingStatus - **DECLARES_METHOD** -> gui.Scaleform.framework.entities.wulf_adapter.ShowingStatus._member_type_ (Runtime class dictionary)
- gui.Scaleform.framework.entities.wulf_adapter - **EXPOSES_RUNTIME_INSTANCE** -> BWLogging.BWLogger (Instance found in module global namespace)
- gui.Scaleform.framework.entities.wulf_adapter.EventManager - **INHERITS** -> __builtin__.object (Runtime class __bases__)
- gui.Scaleform.framework.entities.wulf_adapter.EventManager - **DECLARES_PROPERTY** -> gui.Scaleform.framework.entities.wulf_adapter.EventManager.hasAnyListener (Runtime property descriptor)
- gui.Scaleform.framework.entities.wulf_adapter.EventManager - **DECLARES_METHOD** -> gui.Scaleform.framework.entities.wulf_adapter.EventManager.clear (Runtime class dictionary)
- gui.Scaleform.framework.entities.wulf_adapter.EventManager - **DECLARES_METHOD** -> gui.Scaleform.framework.entities.wulf_adapter.EventManager.register (Runtime class dictionary)
- gui.Scaleform.framework.entities.wulf_adapter.WindowImpl - **INHERITS** -> frameworks.wulf.windows_system.window.Window (Runtime class __bases__)
- gui.Scaleform.framework.entities.wulf_adapter.WindowImpl - **DECLARES_METHOD** -> gui.Scaleform.framework.entities.wulf_adapter.WindowImpl._onClosed (Runtime class dictionary)
- gui.Scaleform.framework.entities.wulf_adapter.WindowImpl - **DECLARES_METHOD** -> gui.Scaleform.framework.entities.wulf_adapter.WindowImpl._onMinimize (Runtime class dictionary)
- gui.Scaleform.framework.entities.wulf_adapter.WindowImpl - **DECLARES_METHOD** -> gui.Scaleform.framework.entities.wulf_adapter.WindowImpl.center (Runtime class dictionary)
- gui.Scaleform.framework.entities.wulf_adapter.WindowImpl - **DECLARES_PROPERTY** -> gui.Scaleform.framework.entities.wulf_adapter.WindowImpl.area (Runtime property descriptor)
- gui.Scaleform.framework.entities.wulf_adapter.WindowImpl - **DECLARES_METHOD** -> gui.Scaleform.framework.entities.wulf_adapter.WindowImpl.move (Runtime class dictionary)
- gui.Scaleform.framework.entities.wulf_adapter.WindowImpl - **DECLARES_METHOD** -> gui.Scaleform.framework.entities.wulf_adapter.WindowImpl.cascade (Runtime class dictionary)
- gui.Scaleform.framework.entities.wulf_adapter.WindowImpl - **DECLARES_METHOD** -> gui.Scaleform.framework.entities.wulf_adapter.WindowImpl._onDecoratorReleased (Runtime class dictionary)
- gui.Scaleform.framework.entities.wulf_adapter.WindowImpl - **DECLARES_PROPERTY** -> gui.Scaleform.framework.entities.wulf_adapter.WindowImpl.windowModel (Runtime property descriptor)
- gui.Scaleform.framework.entities.wulf_adapter.WindowImpl - **DECLARES_METHOD** -> gui.Scaleform.framework.entities.wulf_adapter.WindowImpl._onDecoratorReady (Runtime class dictionary)
- gui.Scaleform.framework.entities.wulf_adapter - **IMPORTS** -> BigWorld (Runtime module namespace reference)
- gui.Scaleform.framework.entities.wulf_adapter - **IMPORTS** -> typing (Runtime module namespace reference)
- gui.Scaleform.framework.entities.wulf_adapter.WulfPackageLayoutAdapter - **INHERITS** -> __builtin__.object (Runtime class __bases__)
- gui.Scaleform.framework.entities.wulf_adapter.WulfPackageLayoutAdapter - **DECLARES_METHOD** -> gui.Scaleform.framework.entities.wulf_adapter.WulfPackageLayoutAdapter.load (Runtime class dictionary)
- gui.Scaleform.framework.entities.wulf_adapter.WulfPackageLayoutAdapter - **DECLARES_METHOD** -> gui.Scaleform.framework.entities.wulf_adapter.WulfPackageLayoutAdapter._WulfPackageLayoutAdapter__onShowingStatusChanged (Runtime class dictionary)
- gui.Scaleform.framework.entities.wulf_adapter.WulfPackageLayoutAdapter - **DECLARES_PROPERTY** -> gui.Scaleform.framework.entities.wulf_adapter.WulfPackageLayoutAdapter.key (Runtime property descriptor)
- gui.Scaleform.framework.entities.wulf_adapter.WulfPackageLayoutAdapter - **DECLARES_METHOD** -> gui.Scaleform.framework.entities.wulf_adapter.WulfPackageLayoutAdapter.getParentWindow (Runtime class dictionary)
- gui.Scaleform.framework.entities.wulf_adapter.WulfPackageLayoutAdapter - **DECLARES_PROPERTY** -> gui.Scaleform.framework.entities.wulf_adapter.WulfPackageLayoutAdapter.layer (Runtime property descriptor)
- gui.Scaleform.framework.entities.wulf_adapter.WulfPackageLayoutAdapter - **DECLARES_METHOD** -> gui.Scaleform.framework.entities.wulf_adapter.WulfPackageLayoutAdapter.setUniqueName (Runtime class dictionary)
- gui.Scaleform.framework.entities.wulf_adapter.WulfPackageLayoutAdapter - **DECLARES_METHOD** -> gui.Scaleform.framework.entities.wulf_adapter.WulfPackageLayoutAdapter.setEnvironment (Runtime class dictionary)
- gui.Scaleform.framework.entities.wulf_adapter.WulfPackageLayoutAdapter - **DECLARES_PROPERTY** -> gui.Scaleform.framework.entities.wulf_adapter.WulfPackageLayoutAdapter.viewScope (Runtime property descriptor)
- gui.Scaleform.framework.entities.wulf_adapter.WulfPackageLayoutAdapter - **DECLARES_METHOD** -> gui.Scaleform.framework.entities.wulf_adapter.WulfPackageLayoutAdapter.isViewModal (Runtime class dictionary)
- gui.Scaleform.framework.entities.wulf_adapter.WulfPackageLayoutAdapter - **DECLARES_METHOD** -> gui.Scaleform.framework.entities.wulf_adapter.WulfPackageLayoutAdapter.initWindow (Runtime class dictionary)
- gui.Scaleform.framework.entities.wulf_adapter.WulfPackageLayoutAdapter - **DECLARES_METHOD** -> gui.Scaleform.framework.entities.wulf_adapter.WulfPackageLayoutAdapter.isDisposed (Runtime class dictionary)
- gui.Scaleform.framework.entities.wulf_adapter.WulfPackageLayoutAdapter - **DECLARES_METHOD** -> gui.Scaleform.framework.entities.wulf_adapter.WulfPackageLayoutAdapter.create (Runtime class dictionary)
- gui.Scaleform.framework.entities.wulf_adapter.WulfPackageLayoutAdapter - **DECLARES_METHOD** -> gui.Scaleform.framework.entities.wulf_adapter.WulfPackageLayoutAdapter._WulfPackageLayoutAdapter__onViewLoaded (Runtime class dictionary)
- gui.Scaleform.framework.entities.wulf_adapter.WulfPackageLayoutAdapter - **DECLARES_PROPERTY** -> gui.Scaleform.framework.entities.wulf_adapter.WulfPackageLayoutAdapter.content (Runtime property descriptor)
- gui.Scaleform.framework.entities.wulf_adapter.WulfPackageLayoutAdapter - **DECLARES_METHOD** -> gui.Scaleform.framework.entities.wulf_adapter.WulfPackageLayoutAdapter.getCurrentScope (Runtime class dictionary)
- gui.Scaleform.framework.entities.wulf_adapter.WulfPackageLayoutAdapter - **DECLARES_PROPERTY** -> gui.Scaleform.framework.entities.wulf_adapter.WulfPackageLayoutAdapter.uiImpl (Runtime property descriptor)
- gui.Scaleform.framework.entities.wulf_adapter.WulfPackageLayoutAdapter - **DECLARES_METHOD** -> gui.Scaleform.framework.entities.wulf_adapter.WulfPackageLayoutAdapter._WulfPackageLayoutAdapter__onStatusChanged (Runtime class dictionary)
- gui.Scaleform.framework.entities.wulf_adapter.WulfPackageLayoutAdapter - **DECLARES_METHOD** -> gui.Scaleform.framework.entities.wulf_adapter.WulfPackageLayoutAdapter._WulfPackageLayoutAdapter__windowLoad (Runtime class dictionary)
- gui.Scaleform.framework.entities.wulf_adapter.WulfPackageLayoutAdapter - **DECLARES_METHOD** -> gui.Scaleform.framework.entities.wulf_adapter.WulfPackageLayoutAdapter.setSettings (Runtime class dictionary)
- gui.Scaleform.framework.entities.wulf_adapter.WulfPackageLayoutAdapter - **DECLARES_METHOD** -> gui.Scaleform.framework.entities.wulf_adapter.WulfPackageLayoutAdapter.getAlias (Runtime class dictionary)
- gui.Scaleform.framework.entities.wulf_adapter.WulfPackageLayoutAdapter - **DECLARES_METHOD** -> gui.Scaleform.framework.entities.wulf_adapter.WulfPackageLayoutAdapter.isCreated (Runtime class dictionary)
- gui.Scaleform.framework.entities.wulf_adapter.WulfPackageLayoutAdapter - **DECLARES_PROPERTY** -> gui.Scaleform.framework.entities.wulf_adapter.WulfPackageLayoutAdapter.uniqueName (Runtime property descriptor)
- gui.Scaleform.framework.entities.wulf_adapter.WulfPackageLayoutAdapter - **DECLARES_METHOD** -> gui.Scaleform.framework.entities.wulf_adapter.WulfPackageLayoutAdapter.destroy (Runtime class dictionary)
- gui.Scaleform.framework.entities.wulf_adapter.WulfPackageLayoutAdapter - **DECLARES_METHOD** -> gui.Scaleform.framework.entities.wulf_adapter.WulfPackageLayoutAdapter.validate (Runtime class dictionary)
- gui.Scaleform.framework.entities.wulf_adapter.WulfPackageLayoutAdapter - **DECLARES_METHOD** -> gui.Scaleform.framework.entities.wulf_adapter.WulfPackageLayoutAdapter.shoudBeWrapped (Runtime class dictionary)
- gui.Scaleform.framework.entities.wulf_adapter.WulfPackageLayoutAdapter - **DECLARES_PROPERTY** -> gui.Scaleform.framework.entities.wulf_adapter.WulfPackageLayoutAdapter.settings (Runtime property descriptor)
- gui.Scaleform.framework.entities.wulf_adapter.WulfPackageLayoutAdapter - **DECLARES_PROPERTY** -> gui.Scaleform.framework.entities.wulf_adapter.WulfPackageLayoutAdapter.alias (Runtime property descriptor)
- gui.Scaleform.framework.entities.wulf_adapter.WulfPackageLayoutAdapter - **DECLARES_METHOD** -> gui.Scaleform.framework.entities.wulf_adapter.WulfPackageLayoutAdapter.setParentWindow (Runtime class dictionary)
- gui.Scaleform.framework.entities.wulf_adapter.WulfPackageLayoutAdapter - **DECLARES_METHOD** -> gui.Scaleform.framework.entities.wulf_adapter.WulfPackageLayoutAdapter.getSubContainersSettings (Runtime class dictionary)
- gui.Scaleform.framework.entities.wulf_adapter.Event - **INHERITS** -> __builtin__.list (Runtime class __bases__)
- gui.Scaleform.framework.entities.wulf_adapter.Event - **DECLARES_METHOD** -> gui.Scaleform.framework.entities.wulf_adapter.Event.clear (Runtime class dictionary)
- gui.Scaleform.framework.entities.wulf_adapter.WindowStatus - **INHERITS** -> shared_utils.CONST_CONTAINER (Runtime class __bases__)
- gui.Scaleform.framework.entities.wulf_adapter.ViewKey - **INHERITS** -> gui.Scaleform.framework.entities.View._ViewKey (Runtime class __bases__)