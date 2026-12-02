# frameworks.wulf.gui_application

- **Source:** REPL
- **Source Status:** CONFIRMED
- **Topic:** Equipment and Consumables
- **Identifier:** REPL://module/frameworks.wulf.gui_application
- **Objects:** 72
- **Updated:** 2026-12-02 10:58:58

## Objects

### frameworks.wulf.gui_application

- Type: module
- Evidence Levels: CONFIRMED

**Representation:**

scripts/client/frameworks/wulf/gui_application.pyc

**Attributes and Metadata (JSON):**

{
  "attribute_count": 17, 
  "attribute_names": [
    "Formatters", 
    "GuiApplication", 
    "LayoutManager", 
    "PyGuiApplication", 
    "ResourceManager", 
    "Tutorial", 
    "UILogger", 
    "WindowsManager", 
    "absolute_import", 
    "time_utils", 
    "typing"
  ]
}

### frameworks.wulf.gui_application.Formatters

- Type: class
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "attribute_count": 10, 
  "attribute_names": [
    "caseMap", 
    "create", 
    "destroy", 
    "getDateFormat", 
    "getNumberFormat", 
    "getRealFormat", 
    "getTimeFormat"
  ], 
  "bases": [
    "frameworks.wulf.py_object_binder.PyObjectEntity"
  ]
}

### frameworks.wulf.gui_application.Formatters.caseMap

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, value, caseType)

**Attributes and Metadata (JSON):**

{
  "owner_class": "frameworks.wulf.gui_application.Formatters"
}

### frameworks.wulf.gui_application.Formatters.create

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (cls, proxy)

**Attributes and Metadata (JSON):**

{
  "owner_class": "frameworks.wulf.gui_application.Formatters"
}

### frameworks.wulf.gui_application.Formatters.destroy

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "frameworks.wulf.gui_application.Formatters"
}

**Additional Topics:** Damage and Destruction

### frameworks.wulf.gui_application.Formatters.getDateFormat

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "frameworks.wulf.gui_application.Formatters"
}

### frameworks.wulf.gui_application.Formatters.getNumberFormat

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "frameworks.wulf.gui_application.Formatters"
}

### frameworks.wulf.gui_application.Formatters.getRealFormat

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "frameworks.wulf.gui_application.Formatters"
}

### frameworks.wulf.gui_application.Formatters.getTimeFormat

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "frameworks.wulf.gui_application.Formatters"
}

### frameworks.wulf.gui_application.GuiApplication

- Type: class
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "attribute_count": 18, 
  "attribute_names": [
    "_GuiApplication__instance", 
    "_setServerTimeCallback", 
    "destroy", 
    "formatters", 
    "getInstance", 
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

### frameworks.wulf.gui_application.GuiApplication._setServerTimeCallback

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, callback)

**Attributes and Metadata (JSON):**

{
  "owner_class": "frameworks.wulf.gui_application.GuiApplication"
}

**Additional Topics:** Client-Server Communication, Events and Handlers

### frameworks.wulf.gui_application.GuiApplication.destroy

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "frameworks.wulf.gui_application.GuiApplication"
}

**Additional Topics:** Damage and Destruction

### frameworks.wulf.gui_application.GuiApplication.formatters

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "frameworks.wulf.gui_application.GuiApplication"
}

### frameworks.wulf.gui_application.GuiApplication.getInstance

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (cls)

**Attributes and Metadata (JSON):**

{
  "owner_class": "frameworks.wulf.gui_application.GuiApplication"
}

### frameworks.wulf.gui_application.GuiApplication.init

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "frameworks.wulf.gui_application.GuiApplication"
}

### frameworks.wulf.gui_application.GuiApplication.layoutManager

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "frameworks.wulf.gui_application.GuiApplication"
}

### frameworks.wulf.gui_application.GuiApplication.resourceManager

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "frameworks.wulf.gui_application.GuiApplication"
}

**Additional Topics:** Resources and Configuration

### frameworks.wulf.gui_application.GuiApplication.scale

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "frameworks.wulf.gui_application.GuiApplication"
}

### frameworks.wulf.gui_application.GuiApplication.systemLocale

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "frameworks.wulf.gui_application.GuiApplication"
}

**Additional Topics:** Localization and Text, Platform and System Integration

### frameworks.wulf.gui_application.GuiApplication.tutorial

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "frameworks.wulf.gui_application.GuiApplication"
}

### frameworks.wulf.gui_application.GuiApplication.uiLogger

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "frameworks.wulf.gui_application.GuiApplication"
}

**Additional Topics:** Logging and Diagnostics

### frameworks.wulf.gui_application.GuiApplication.windowsManager

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "frameworks.wulf.gui_application.GuiApplication"
}

**Additional Topics:** User Interface, Platform and System Integration

### frameworks.wulf.gui_application.LayoutManager

- Type: class
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "attribute_count": 9, 
  "attribute_names": [
    "create", 
    "createAbsoluteLayout", 
    "destroy", 
    "destroyLayouts", 
    "getLayoutByName"
  ], 
  "bases": [
    "frameworks.wulf.py_object_binder.PyObjectEntity"
  ]
}

### frameworks.wulf.gui_application.LayoutManager.create

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (cls, proxy)

**Attributes and Metadata (JSON):**

{
  "owner_class": "frameworks.wulf.gui_application.LayoutManager"
}

### frameworks.wulf.gui_application.LayoutManager.createAbsoluteLayout

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, appNS, layoutName)

**Attributes and Metadata (JSON):**

{
  "owner_class": "frameworks.wulf.gui_application.LayoutManager"
}

### frameworks.wulf.gui_application.LayoutManager.destroy

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "frameworks.wulf.gui_application.LayoutManager"
}

**Additional Topics:** Damage and Destruction

### frameworks.wulf.gui_application.LayoutManager.destroyLayouts

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, appNS)

**Attributes and Metadata (JSON):**

{
  "owner_class": "frameworks.wulf.gui_application.LayoutManager"
}

**Additional Topics:** Damage and Destruction

### frameworks.wulf.gui_application.LayoutManager.getLayoutByName

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, appNS, layoutName)

**Attributes and Metadata (JSON):**

{
  "owner_class": "frameworks.wulf.gui_application.LayoutManager"
}

### frameworks.wulf.gui_application.PyGuiApplication

- Type: class
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "attribute_count": 15, 
  "attribute_names": [
    "destroy", 
    "formatters", 
    "initialize", 
    "isInitialized", 
    "layoutManager", 
    "resourceManager", 
    "scale", 
    "setServerTimeCallback", 
    "tutorial", 
    "uiLogger", 
    "windowsManager"
  ], 
  "bases": [
    "pybind11_builtins.pybind11_object"
  ]
}

### frameworks.wulf.gui_application.PyGuiApplication.destroy

- Type: method
- Evidence Levels: CONFIRMED

**Documentation:**

destroy(self: _wulf.PyGuiApplication) -> None

**Attributes and Metadata (JSON):**

{
  "owner_class": "frameworks.wulf.gui_application.PyGuiApplication"
}

**Additional Topics:** Damage and Destruction

### frameworks.wulf.gui_application.PyGuiApplication.formatters

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "frameworks.wulf.gui_application.PyGuiApplication"
}

### frameworks.wulf.gui_application.PyGuiApplication.initialize

- Type: method
- Evidence Levels: CONFIRMED

**Documentation:**

initialize(self: _wulf.PyGuiApplication) -> None

**Attributes and Metadata (JSON):**

{
  "owner_class": "frameworks.wulf.gui_application.PyGuiApplication"
}

### frameworks.wulf.gui_application.PyGuiApplication.isInitialized

- Type: method
- Evidence Levels: CONFIRMED

**Documentation:**

isInitialized(self: _wulf.PyGuiApplication) -> bool

**Attributes and Metadata (JSON):**

{
  "owner_class": "frameworks.wulf.gui_application.PyGuiApplication"
}

### frameworks.wulf.gui_application.PyGuiApplication.layoutManager

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "frameworks.wulf.gui_application.PyGuiApplication"
}

### frameworks.wulf.gui_application.PyGuiApplication.resourceManager

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "frameworks.wulf.gui_application.PyGuiApplication"
}

**Additional Topics:** Resources and Configuration

### frameworks.wulf.gui_application.PyGuiApplication.scale

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "frameworks.wulf.gui_application.PyGuiApplication"
}

### frameworks.wulf.gui_application.PyGuiApplication.setServerTimeCallback

- Type: method
- Evidence Levels: CONFIRMED

**Documentation:**

setServerTimeCallback(self: _wulf.PyGuiApplication, arg0: Callable[[], float]) -> None

**Attributes and Metadata (JSON):**

{
  "owner_class": "frameworks.wulf.gui_application.PyGuiApplication"
}

**Additional Topics:** Client-Server Communication, Events and Handlers, Python API and Object Model

### frameworks.wulf.gui_application.PyGuiApplication.tutorial

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "frameworks.wulf.gui_application.PyGuiApplication"
}

### frameworks.wulf.gui_application.PyGuiApplication.uiLogger

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "frameworks.wulf.gui_application.PyGuiApplication"
}

**Additional Topics:** Logging and Diagnostics

### frameworks.wulf.gui_application.PyGuiApplication.windowsManager

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "frameworks.wulf.gui_application.PyGuiApplication"
}

**Additional Topics:** User Interface, Platform and System Integration

### frameworks.wulf.gui_application.ResourceManager

- Type: class
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "attribute_count": 9, 
  "attribute_names": [
    "create", 
    "destroy", 
    "getImagePath", 
    "getRootNode", 
    "getSoundEffectId", 
    "getTranslatedText"
  ], 
  "bases": [
    "frameworks.wulf.py_object_binder.PyObjectEntity"
  ]
}

**Additional Topics:** Resources and Configuration

### frameworks.wulf.gui_application.ResourceManager.create

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (cls, proxy)

**Attributes and Metadata (JSON):**

{
  "owner_class": "frameworks.wulf.gui_application.ResourceManager"
}

**Additional Topics:** Resources and Configuration

### frameworks.wulf.gui_application.ResourceManager.destroy

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "frameworks.wulf.gui_application.ResourceManager"
}

**Additional Topics:** Damage and Destruction, Resources and Configuration

### frameworks.wulf.gui_application.ResourceManager.getImagePath

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, resourceID)

**Attributes and Metadata (JSON):**

{
  "owner_class": "frameworks.wulf.gui_application.ResourceManager"
}

**Additional Topics:** File System and Packages, Resources and Configuration

### frameworks.wulf.gui_application.ResourceManager.getRootNode

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "frameworks.wulf.gui_application.ResourceManager"
}

**Additional Topics:** Resources and Configuration, XML and Game Configuration

### frameworks.wulf.gui_application.ResourceManager.getSoundEffectId

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, resourceID)

**Attributes and Metadata (JSON):**

{
  "owner_class": "frameworks.wulf.gui_application.ResourceManager"
}

**Additional Topics:** Sound and Audio, Visual Effects, Resources and Configuration

### frameworks.wulf.gui_application.ResourceManager.getTranslatedText

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, resourceID)

**Attributes and Metadata (JSON):**

{
  "owner_class": "frameworks.wulf.gui_application.ResourceManager"
}

**Additional Topics:** Localization and Text, Resources and Configuration

### frameworks.wulf.gui_application.Tutorial

- Type: class
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "attribute_count": 6, 
  "attribute_names": [
    "create", 
    "destroy", 
    "getModel"
  ], 
  "bases": [
    "frameworks.wulf.py_object_binder.PyObjectEntity"
  ]
}

### frameworks.wulf.gui_application.Tutorial.create

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (cls, proxy, model)

**Attributes and Metadata (JSON):**

{
  "owner_class": "frameworks.wulf.gui_application.Tutorial"
}

### frameworks.wulf.gui_application.Tutorial.destroy

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "frameworks.wulf.gui_application.Tutorial"
}

**Additional Topics:** Damage and Destruction

### frameworks.wulf.gui_application.Tutorial.getModel

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "frameworks.wulf.gui_application.Tutorial"
}

**Additional Topics:** Battle Modes and Scenarios

### frameworks.wulf.gui_application.UILogger

- Type: class
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "attribute_count": 6, 
  "attribute_names": [
    "create", 
    "destroy", 
    "getModel"
  ], 
  "bases": [
    "frameworks.wulf.py_object_binder.PyObjectEntity"
  ]
}

**Additional Topics:** Logging and Diagnostics

### frameworks.wulf.gui_application.UILogger.create

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (cls, proxy, model)

**Attributes and Metadata (JSON):**

{
  "owner_class": "frameworks.wulf.gui_application.UILogger"
}

**Additional Topics:** Logging and Diagnostics

### frameworks.wulf.gui_application.UILogger.destroy

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "frameworks.wulf.gui_application.UILogger"
}

**Additional Topics:** Damage and Destruction, Logging and Diagnostics

### frameworks.wulf.gui_application.UILogger.getModel

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "frameworks.wulf.gui_application.UILogger"
}

**Additional Topics:** Battle Modes and Scenarios, Logging and Diagnostics

### frameworks.wulf.gui_application.WindowsManager

- Type: class
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "attribute_count": 24, 
  "attribute_names": [
    "_WindowsManager__eManager", 
    "_cViewStatusChangedEvent", 
    "_cWindowShowingStatusChangedEvent", 
    "_cWindowStatusChangedEvent", 
    "addWindowsArea", 
    "create", 
    "destroy", 
    "findViews", 
    "findWindows", 
    "getMainWindow", 
    "getView", 
    "getViewByLayoutID", 
    "getViewsByLayout", 
    "getWindow", 
    "getWindowsArea", 
    "loadView", 
    "onViewStatusChanged", 
    "onWindowShowingStatusChanged", 
    "onWindowStatusChanged", 
    "removeWindowsArea"
  ], 
  "bases": [
    "frameworks.wulf.py_object_binder.PyObjectEntity"
  ]
}

**Additional Topics:** User Interface, Platform and System Integration

### frameworks.wulf.gui_application.WindowsManager._cViewStatusChangedEvent

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, uniqueID, newStatus)

**Attributes and Metadata (JSON):**

{
  "owner_class": "frameworks.wulf.gui_application.WindowsManager"
}

**Additional Topics:** User Interface, Events and Handlers, Platform and System Integration

### frameworks.wulf.gui_application.WindowsManager._cWindowShowingStatusChangedEvent

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, uniqueID, newStatus)

**Attributes and Metadata (JSON):**

{
  "owner_class": "frameworks.wulf.gui_application.WindowsManager"
}

**Additional Topics:** Events and Handlers, User Interface, Platform and System Integration

### frameworks.wulf.gui_application.WindowsManager._cWindowStatusChangedEvent

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, uniqueID, newStatus)

**Attributes and Metadata (JSON):**

{
  "owner_class": "frameworks.wulf.gui_application.WindowsManager"
}

**Additional Topics:** Events and Handlers, User Interface, Platform and System Integration

### frameworks.wulf.gui_application.WindowsManager.addWindowsArea

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, areaID)

**Attributes and Metadata (JSON):**

{
  "owner_class": "frameworks.wulf.gui_application.WindowsManager"
}

**Additional Topics:** User Interface, Platform and System Integration

### frameworks.wulf.gui_application.WindowsManager.create

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (cls, proxy)

**Attributes and Metadata (JSON):**

{
  "owner_class": "frameworks.wulf.gui_application.WindowsManager"
}

**Additional Topics:** User Interface, Platform and System Integration

### frameworks.wulf.gui_application.WindowsManager.destroy

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "frameworks.wulf.gui_application.WindowsManager"
}

**Additional Topics:** Damage and Destruction, User Interface, Platform and System Integration

### frameworks.wulf.gui_application.WindowsManager.findViews

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, predicate)

**Attributes and Metadata (JSON):**

{
  "owner_class": "frameworks.wulf.gui_application.WindowsManager"
}

**Additional Topics:** User Interface, Platform and System Integration

### frameworks.wulf.gui_application.WindowsManager.findWindows

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, predicate)

**Attributes and Metadata (JSON):**

{
  "owner_class": "frameworks.wulf.gui_application.WindowsManager"
}

**Additional Topics:** User Interface, Platform and System Integration

### frameworks.wulf.gui_application.WindowsManager.getMainWindow

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "frameworks.wulf.gui_application.WindowsManager"
}

**Additional Topics:** User Interface, Platform and System Integration

### frameworks.wulf.gui_application.WindowsManager.getView

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, uniqueID)

**Attributes and Metadata (JSON):**

{
  "owner_class": "frameworks.wulf.gui_application.WindowsManager"
}

**Additional Topics:** User Interface, Platform and System Integration

### frameworks.wulf.gui_application.WindowsManager.getViewByLayoutID

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, layoutID)

**Attributes and Metadata (JSON):**

{
  "owner_class": "frameworks.wulf.gui_application.WindowsManager"
}

**Additional Topics:** User Interface, Platform and System Integration

### frameworks.wulf.gui_application.WindowsManager.getViewsByLayout

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, layoutID)

**Attributes and Metadata (JSON):**

{
  "owner_class": "frameworks.wulf.gui_application.WindowsManager"
}

**Additional Topics:** User Interface, Platform and System Integration

### frameworks.wulf.gui_application.WindowsManager.getWindow

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, uniqueID)

**Attributes and Metadata (JSON):**

{
  "owner_class": "frameworks.wulf.gui_application.WindowsManager"
}

**Additional Topics:** User Interface, Platform and System Integration

### frameworks.wulf.gui_application.WindowsManager.getWindowsArea

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, areaID)

**Attributes and Metadata (JSON):**

{
  "owner_class": "frameworks.wulf.gui_application.WindowsManager"
}

**Additional Topics:** User Interface, Platform and System Integration

### frameworks.wulf.gui_application.WindowsManager.loadView

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, layoutID, viewClass, *args, **kwargs)

**Attributes and Metadata (JSON):**

{
  "owner_class": "frameworks.wulf.gui_application.WindowsManager"
}

**Additional Topics:** User Interface, Platform and System Integration

### frameworks.wulf.gui_application.WindowsManager.removeWindowsArea

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, areaID)

**Attributes and Metadata (JSON):**

{
  "owner_class": "frameworks.wulf.gui_application.WindowsManager"
}

**Additional Topics:** User Interface, Platform and System Integration

## Relationships

- frameworks.wulf.gui_application.ResourceManager - **INHERITS** -> frameworks.wulf.py_object_binder.PyObjectEntity (Runtime class __bases__)
- frameworks.wulf.gui_application.ResourceManager - **DECLARES_METHOD** -> frameworks.wulf.gui_application.ResourceManager.getTranslatedText (Runtime class dictionary)
- frameworks.wulf.gui_application.ResourceManager - **DECLARES_METHOD** -> frameworks.wulf.gui_application.ResourceManager.getRootNode (Runtime class dictionary)
- frameworks.wulf.gui_application.ResourceManager - **DECLARES_METHOD** -> frameworks.wulf.gui_application.ResourceManager.getSoundEffectId (Runtime class dictionary)
- frameworks.wulf.gui_application.ResourceManager - **DECLARES_METHOD** -> frameworks.wulf.gui_application.ResourceManager.destroy (Runtime class dictionary)
- frameworks.wulf.gui_application.ResourceManager - **DECLARES_METHOD** -> frameworks.wulf.gui_application.ResourceManager.getImagePath (Runtime class dictionary)
- frameworks.wulf.gui_application.ResourceManager - **DECLARES_METHOD** -> frameworks.wulf.gui_application.ResourceManager.create (Runtime class dictionary)
- frameworks.wulf.gui_application.GuiApplication - **INHERITS** -> __builtin__.object (Runtime class __bases__)
- frameworks.wulf.gui_application.GuiApplication - **DECLARES_METHOD** -> frameworks.wulf.gui_application.GuiApplication._setServerTimeCallback (Runtime class dictionary)
- frameworks.wulf.gui_application.GuiApplication - **DECLARES_PROPERTY** -> frameworks.wulf.gui_application.GuiApplication.scale (Runtime property descriptor)
- frameworks.wulf.gui_application.GuiApplication - **DECLARES_METHOD** -> frameworks.wulf.gui_application.GuiApplication.getInstance (Runtime class dictionary)
- frameworks.wulf.gui_application.GuiApplication - **DECLARES_PROPERTY** -> frameworks.wulf.gui_application.GuiApplication.resourceManager (Runtime property descriptor)
- frameworks.wulf.gui_application.GuiApplication - **DECLARES_PROPERTY** -> frameworks.wulf.gui_application.GuiApplication.uiLogger (Runtime property descriptor)
- frameworks.wulf.gui_application.GuiApplication - **DECLARES_PROPERTY** -> frameworks.wulf.gui_application.GuiApplication.formatters (Runtime property descriptor)
- frameworks.wulf.gui_application.GuiApplication - **DECLARES_METHOD** -> frameworks.wulf.gui_application.GuiApplication.init (Runtime class dictionary)
- frameworks.wulf.gui_application.GuiApplication - **DECLARES_PROPERTY** -> frameworks.wulf.gui_application.GuiApplication.tutorial (Runtime property descriptor)
- frameworks.wulf.gui_application.GuiApplication - **DECLARES_METHOD** -> frameworks.wulf.gui_application.GuiApplication.destroy (Runtime class dictionary)
- frameworks.wulf.gui_application.GuiApplication - **DECLARES_PROPERTY** -> frameworks.wulf.gui_application.GuiApplication.layoutManager (Runtime property descriptor)
- frameworks.wulf.gui_application.GuiApplication - **DECLARES_PROPERTY** -> frameworks.wulf.gui_application.GuiApplication.windowsManager (Runtime property descriptor)
- frameworks.wulf.gui_application.GuiApplication - **DECLARES_PROPERTY** -> frameworks.wulf.gui_application.GuiApplication.systemLocale (Runtime property descriptor)
- frameworks.wulf.gui_application.PyGuiApplication - **INHERITS** -> pybind11_builtins.pybind11_object (Runtime class __bases__)
- frameworks.wulf.gui_application.PyGuiApplication - **DECLARES_PROPERTY** -> frameworks.wulf.gui_application.PyGuiApplication.scale (Runtime property descriptor)
- frameworks.wulf.gui_application.PyGuiApplication - **DECLARES_PROPERTY** -> frameworks.wulf.gui_application.PyGuiApplication.resourceManager (Runtime property descriptor)
- frameworks.wulf.gui_application.PyGuiApplication - **DECLARES_PROPERTY** -> frameworks.wulf.gui_application.PyGuiApplication.uiLogger (Runtime property descriptor)
- frameworks.wulf.gui_application.PyGuiApplication - **DECLARES_PROPERTY** -> frameworks.wulf.gui_application.PyGuiApplication.formatters (Runtime property descriptor)
- frameworks.wulf.gui_application.PyGuiApplication - **DECLARES_METHOD** -> frameworks.wulf.gui_application.PyGuiApplication.setServerTimeCallback (Runtime class dictionary)
- frameworks.wulf.gui_application.PyGuiApplication - **DECLARES_METHOD** -> frameworks.wulf.gui_application.PyGuiApplication.isInitialized (Runtime class dictionary)
- frameworks.wulf.gui_application.PyGuiApplication - **DECLARES_METHOD** -> frameworks.wulf.gui_application.PyGuiApplication.initialize (Runtime class dictionary)
- frameworks.wulf.gui_application.PyGuiApplication - **DECLARES_METHOD** -> frameworks.wulf.gui_application.PyGuiApplication.destroy (Runtime class dictionary)
- frameworks.wulf.gui_application.PyGuiApplication - **DECLARES_PROPERTY** -> frameworks.wulf.gui_application.PyGuiApplication.layoutManager (Runtime property descriptor)
- frameworks.wulf.gui_application.PyGuiApplication - **DECLARES_PROPERTY** -> frameworks.wulf.gui_application.PyGuiApplication.windowsManager (Runtime property descriptor)
- frameworks.wulf.gui_application.PyGuiApplication - **DECLARES_PROPERTY** -> frameworks.wulf.gui_application.PyGuiApplication.tutorial (Runtime property descriptor)
- frameworks.wulf.gui_application.WindowsManager - **INHERITS** -> frameworks.wulf.py_object_binder.PyObjectEntity (Runtime class __bases__)
- frameworks.wulf.gui_application.WindowsManager - **DECLARES_METHOD** -> frameworks.wulf.gui_application.WindowsManager.getView (Runtime class dictionary)
- frameworks.wulf.gui_application.WindowsManager - **DECLARES_METHOD** -> frameworks.wulf.gui_application.WindowsManager.findWindows (Runtime class dictionary)
- frameworks.wulf.gui_application.WindowsManager - **DECLARES_METHOD** -> frameworks.wulf.gui_application.WindowsManager.findViews (Runtime class dictionary)
- frameworks.wulf.gui_application.WindowsManager - **DECLARES_METHOD** -> frameworks.wulf.gui_application.WindowsManager.getViewsByLayout (Runtime class dictionary)
- frameworks.wulf.gui_application.WindowsManager - **DECLARES_METHOD** -> frameworks.wulf.gui_application.WindowsManager.getViewByLayoutID (Runtime class dictionary)
- frameworks.wulf.gui_application.WindowsManager - **DECLARES_METHOD** -> frameworks.wulf.gui_application.WindowsManager.removeWindowsArea (Runtime class dictionary)
- frameworks.wulf.gui_application.WindowsManager - **DECLARES_METHOD** -> frameworks.wulf.gui_application.WindowsManager.loadView (Runtime class dictionary)
- frameworks.wulf.gui_application.WindowsManager - **DECLARES_METHOD** -> frameworks.wulf.gui_application.WindowsManager.getWindow (Runtime class dictionary)
- frameworks.wulf.gui_application.WindowsManager - **DECLARES_METHOD** -> frameworks.wulf.gui_application.WindowsManager._cViewStatusChangedEvent (Runtime class dictionary)
- frameworks.wulf.gui_application.WindowsManager - **DECLARES_METHOD** -> frameworks.wulf.gui_application.WindowsManager._cWindowStatusChangedEvent (Runtime class dictionary)
- frameworks.wulf.gui_application.WindowsManager - **DECLARES_METHOD** -> frameworks.wulf.gui_application.WindowsManager.create (Runtime class dictionary)
- frameworks.wulf.gui_application.WindowsManager - **DECLARES_METHOD** -> frameworks.wulf.gui_application.WindowsManager._cWindowShowingStatusChangedEvent (Runtime class dictionary)
- frameworks.wulf.gui_application.WindowsManager - **DECLARES_METHOD** -> frameworks.wulf.gui_application.WindowsManager.getMainWindow (Runtime class dictionary)
- frameworks.wulf.gui_application.WindowsManager - **DECLARES_METHOD** -> frameworks.wulf.gui_application.WindowsManager.destroy (Runtime class dictionary)
- frameworks.wulf.gui_application.WindowsManager - **DECLARES_METHOD** -> frameworks.wulf.gui_application.WindowsManager.getWindowsArea (Runtime class dictionary)
- frameworks.wulf.gui_application.WindowsManager - **DECLARES_METHOD** -> frameworks.wulf.gui_application.WindowsManager.addWindowsArea (Runtime class dictionary)
- frameworks.wulf.gui_application.Formatters - **INHERITS** -> frameworks.wulf.py_object_binder.PyObjectEntity (Runtime class __bases__)
- frameworks.wulf.gui_application.Formatters - **DECLARES_METHOD** -> frameworks.wulf.gui_application.Formatters.caseMap (Runtime class dictionary)
- frameworks.wulf.gui_application.Formatters - **DECLARES_METHOD** -> frameworks.wulf.gui_application.Formatters.getRealFormat (Runtime class dictionary)
- frameworks.wulf.gui_application.Formatters - **DECLARES_METHOD** -> frameworks.wulf.gui_application.Formatters.create (Runtime class dictionary)
- frameworks.wulf.gui_application.Formatters - **DECLARES_METHOD** -> frameworks.wulf.gui_application.Formatters.getNumberFormat (Runtime class dictionary)
- frameworks.wulf.gui_application.Formatters - **DECLARES_METHOD** -> frameworks.wulf.gui_application.Formatters.getTimeFormat (Runtime class dictionary)
- frameworks.wulf.gui_application.Formatters - **DECLARES_METHOD** -> frameworks.wulf.gui_application.Formatters.getDateFormat (Runtime class dictionary)
- frameworks.wulf.gui_application.Formatters - **DECLARES_METHOD** -> frameworks.wulf.gui_application.Formatters.destroy (Runtime class dictionary)
- frameworks.wulf.gui_application.UILogger - **INHERITS** -> frameworks.wulf.py_object_binder.PyObjectEntity (Runtime class __bases__)
- frameworks.wulf.gui_application.UILogger - **DECLARES_METHOD** -> frameworks.wulf.gui_application.UILogger.destroy (Runtime class dictionary)
- frameworks.wulf.gui_application.UILogger - **DECLARES_METHOD** -> frameworks.wulf.gui_application.UILogger.create (Runtime class dictionary)
- frameworks.wulf.gui_application.UILogger - **DECLARES_METHOD** -> frameworks.wulf.gui_application.UILogger.getModel (Runtime class dictionary)
- frameworks.wulf.gui_application - **IMPORTS** -> typing (Runtime module namespace reference)
- frameworks.wulf.gui_application.LayoutManager - **INHERITS** -> frameworks.wulf.py_object_binder.PyObjectEntity (Runtime class __bases__)
- frameworks.wulf.gui_application.LayoutManager - **DECLARES_METHOD** -> frameworks.wulf.gui_application.LayoutManager.destroy (Runtime class dictionary)
- frameworks.wulf.gui_application.LayoutManager - **DECLARES_METHOD** -> frameworks.wulf.gui_application.LayoutManager.destroyLayouts (Runtime class dictionary)
- frameworks.wulf.gui_application.LayoutManager - **DECLARES_METHOD** -> frameworks.wulf.gui_application.LayoutManager.create (Runtime class dictionary)
- frameworks.wulf.gui_application.LayoutManager - **DECLARES_METHOD** -> frameworks.wulf.gui_application.LayoutManager.createAbsoluteLayout (Runtime class dictionary)
- frameworks.wulf.gui_application.LayoutManager - **DECLARES_METHOD** -> frameworks.wulf.gui_application.LayoutManager.getLayoutByName (Runtime class dictionary)
- frameworks.wulf.gui_application - **IMPORTS** -> helpers.time_utils (Runtime module namespace reference)
- frameworks.wulf.gui_application.Tutorial - **INHERITS** -> frameworks.wulf.py_object_binder.PyObjectEntity (Runtime class __bases__)
- frameworks.wulf.gui_application.Tutorial - **DECLARES_METHOD** -> frameworks.wulf.gui_application.Tutorial.destroy (Runtime class dictionary)
- frameworks.wulf.gui_application.Tutorial - **DECLARES_METHOD** -> frameworks.wulf.gui_application.Tutorial.create (Runtime class dictionary)
- frameworks.wulf.gui_application.Tutorial - **DECLARES_METHOD** -> frameworks.wulf.gui_application.Tutorial.getModel (Runtime class dictionary)