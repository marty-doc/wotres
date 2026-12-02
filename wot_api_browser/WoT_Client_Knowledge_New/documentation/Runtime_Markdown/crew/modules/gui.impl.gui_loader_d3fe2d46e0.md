# gui.impl.gui_loader

- **Source:** REPL
- **Source Status:** CONFIRMED
- **Topic:** Crew and Skills
- **Identifier:** REPL://module/gui.impl.gui_loader
- **Objects:** 63
- **Updated:** 2026-12-02 11:10:19

## Objects

### gui.impl.gui_loader

- Type: module
- Evidence Levels: CONFIRMED

**Representation:**

scripts/client/gui/impl/gui_loader.pyc

**Attributes and Metadata (JSON):**

{
  "attribute_count": 13, 
  "attribute_names": [
    "GraphicsOptimizationManager", 
    "GuiApplication", 
    "GuiEntitiesFactories", 
    "GuiLoader", 
    "IGuiLoader", 
    "absolute_import", 
    "typing"
  ]
}

**Additional Topics:** Equipment and Consumables, User Interface

### gui.impl.gui_loader.GraphicsOptimizationManager

- Type: class
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "attribute_count": 20, 
  "attribute_names": [
    "_GraphicsOptimizationManager__addWindowListeners", 
    "_GraphicsOptimizationManager__handleGuiVisibility", 
    "_GraphicsOptimizationManager__invalidateRectangles", 
    "_GraphicsOptimizationManager__isOptimizationAvailable", 
    "_GraphicsOptimizationManager__isOptimizationEnabled", 
    "_GraphicsOptimizationManager__onAppResolutionChanged", 
    "_GraphicsOptimizationManager__onSettingsChanged", 
    "_GraphicsOptimizationManager__onWindowPositionChanged", 
    "_GraphicsOptimizationManager__onWindowShowingStatusChanged", 
    "_GraphicsOptimizationManager__onWindowSizeChanged", 
    "_GraphicsOptimizationManager__optimizationController", 
    "_GraphicsOptimizationManager__removeWindowListeners", 
    "fini", 
    "init", 
    "switchOptimizationEnabled"
  ], 
  "bases": [
    "__builtin__.object"
  ]
}

**Additional Topics:** Equipment and Consumables, User Interface, Graphics and Rendering

### gui.impl.gui_loader.GraphicsOptimizationManager._GraphicsOptimizationManager__addWindowListeners

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, window)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.gui_loader.GraphicsOptimizationManager"
}

**Additional Topics:** User Interface, Equipment and Consumables, Events and Handlers, Graphics and Rendering

### gui.impl.gui_loader.GraphicsOptimizationManager._GraphicsOptimizationManager__handleGuiVisibility

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.gui_loader.GraphicsOptimizationManager"
}

**Additional Topics:** Detection and Visibility, Equipment and Consumables, User Interface, Graphics and Rendering

### gui.impl.gui_loader.GraphicsOptimizationManager._GraphicsOptimizationManager__invalidateRectangles

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.gui_loader.GraphicsOptimizationManager"
}

**Additional Topics:** Equipment and Consumables, User Interface, Graphics and Rendering, Security and Validation

### gui.impl.gui_loader.GraphicsOptimizationManager._GraphicsOptimizationManager__isOptimizationAvailable

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, alias)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.gui_loader.GraphicsOptimizationManager"
}

**Additional Topics:** Equipment and Consumables, User Interface, Graphics and Rendering

### gui.impl.gui_loader.GraphicsOptimizationManager._GraphicsOptimizationManager__isOptimizationEnabled

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, alias)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.gui_loader.GraphicsOptimizationManager"
}

**Additional Topics:** Equipment and Consumables, User Interface, Graphics and Rendering

### gui.impl.gui_loader.GraphicsOptimizationManager._GraphicsOptimizationManager__onAppResolutionChanged

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, event)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.gui_loader.GraphicsOptimizationManager"
}

**Additional Topics:** Equipment and Consumables, User Interface, Graphics and Rendering

### gui.impl.gui_loader.GraphicsOptimizationManager._GraphicsOptimizationManager__onSettingsChanged

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.gui_loader.GraphicsOptimizationManager"
}

**Additional Topics:** Equipment and Consumables, User Interface, Graphics and Rendering, Resources and Configuration

### gui.impl.gui_loader.GraphicsOptimizationManager._GraphicsOptimizationManager__onWindowPositionChanged

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, uniqueID, x, y)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.gui_loader.GraphicsOptimizationManager"
}

**Additional Topics:** User Interface, Equipment and Consumables, Graphics and Rendering

### gui.impl.gui_loader.GraphicsOptimizationManager._GraphicsOptimizationManager__onWindowShowingStatusChanged

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, uniqueID, status)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.gui_loader.GraphicsOptimizationManager"
}

**Additional Topics:** User Interface, Equipment and Consumables, Platform and System Integration, Graphics and Rendering

### gui.impl.gui_loader.GraphicsOptimizationManager._GraphicsOptimizationManager__onWindowSizeChanged

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, uniqueID, width, height)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.gui_loader.GraphicsOptimizationManager"
}

**Additional Topics:** User Interface, Equipment and Consumables, Platform and System Integration, Graphics and Rendering

### gui.impl.gui_loader.GraphicsOptimizationManager._GraphicsOptimizationManager__removeWindowListeners

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, window)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.gui_loader.GraphicsOptimizationManager"
}

**Additional Topics:** User Interface, Equipment and Consumables, Events and Handlers, Graphics and Rendering

### gui.impl.gui_loader.GraphicsOptimizationManager.fini

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.gui_loader.GraphicsOptimizationManager"
}

**Additional Topics:** Equipment and Consumables, User Interface, Graphics and Rendering

### gui.impl.gui_loader.GraphicsOptimizationManager.init

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, windowsManager, scale)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.gui_loader.GraphicsOptimizationManager"
}

**Additional Topics:** Equipment and Consumables, User Interface, Graphics and Rendering

### gui.impl.gui_loader.GraphicsOptimizationManager.switchOptimizationEnabled

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, value)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.gui_loader.GraphicsOptimizationManager"
}

**Additional Topics:** Equipment and Consumables, User Interface, Graphics and Rendering

### gui.impl.gui_loader.GuiApplication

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

**Additional Topics:** Equipment and Consumables, User Interface

### gui.impl.gui_loader.GuiApplication._setServerTimeCallback

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, callback)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.gui_loader.GuiApplication"
}

**Additional Topics:** Client-Server Communication, Equipment and Consumables, Events and Handlers, User Interface

### gui.impl.gui_loader.GuiApplication.destroy

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.gui_loader.GuiApplication"
}

**Additional Topics:** Damage and Destruction, Equipment and Consumables, User Interface

### gui.impl.gui_loader.GuiApplication.formatters

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.impl.gui_loader.GuiApplication"
}

**Additional Topics:** Equipment and Consumables, User Interface

### gui.impl.gui_loader.GuiApplication.getInstance

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (cls)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.gui_loader.GuiApplication"
}

**Additional Topics:** Equipment and Consumables, User Interface

### gui.impl.gui_loader.GuiApplication.init

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.gui_loader.GuiApplication"
}

**Additional Topics:** Equipment and Consumables, User Interface

### gui.impl.gui_loader.GuiApplication.layoutManager

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.impl.gui_loader.GuiApplication"
}

**Additional Topics:** Equipment and Consumables, User Interface

### gui.impl.gui_loader.GuiApplication.resourceManager

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.impl.gui_loader.GuiApplication"
}

**Additional Topics:** Equipment and Consumables, User Interface, Resources and Configuration

### gui.impl.gui_loader.GuiApplication.scale

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.impl.gui_loader.GuiApplication"
}

**Additional Topics:** Equipment and Consumables, User Interface

### gui.impl.gui_loader.GuiApplication.systemLocale

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.impl.gui_loader.GuiApplication"
}

**Additional Topics:** Equipment and Consumables, User Interface, Localization and Text, Platform and System Integration

### gui.impl.gui_loader.GuiApplication.tutorial

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.impl.gui_loader.GuiApplication"
}

**Additional Topics:** Equipment and Consumables, User Interface

### gui.impl.gui_loader.GuiApplication.uiLogger

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.impl.gui_loader.GuiApplication"
}

**Additional Topics:** Equipment and Consumables, User Interface, Logging and Diagnostics

### gui.impl.gui_loader.GuiApplication.windowsManager

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.impl.gui_loader.GuiApplication"
}

**Additional Topics:** User Interface, Equipment and Consumables, Platform and System Integration

### gui.impl.gui_loader.GuiEntitiesFactories

- Type: class
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "attribute_count": 14, 
  "attribute_names": [
    "addSettings", 
    "clearSettings", 
    "factory", 
    "getAliasByEvent", 
    "getSettings", 
    "initSettings", 
    "initialize", 
    "makeShowPopoverEvent", 
    "removeSettings"
  ], 
  "bases": [
    "__builtin__.object"
  ]
}

**Additional Topics:** Equipment and Consumables, User Interface

### gui.impl.gui_loader.GuiEntitiesFactories.addSettings

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, settings)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.gui_loader.GuiEntitiesFactories"
}

**Additional Topics:** Equipment and Consumables, User Interface, Resources and Configuration, XML and Game Configuration

### gui.impl.gui_loader.GuiEntitiesFactories.clearSettings

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, aliases)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.gui_loader.GuiEntitiesFactories"
}

**Additional Topics:** Equipment and Consumables, User Interface, Resources and Configuration, XML and Game Configuration

### gui.impl.gui_loader.GuiEntitiesFactories.factory

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, alias, *args, **kwargs)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.gui_loader.GuiEntitiesFactories"
}

**Additional Topics:** Equipment and Consumables, User Interface

### gui.impl.gui_loader.GuiEntitiesFactories.getAliasByEvent

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, eventType)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.gui_loader.GuiEntitiesFactories"
}

**Additional Topics:** Equipment and Consumables, Events and Handlers, User Interface

### gui.impl.gui_loader.GuiEntitiesFactories.getSettings

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, alias)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.gui_loader.GuiEntitiesFactories"
}

**Additional Topics:** Equipment and Consumables, User Interface, Resources and Configuration, XML and Game Configuration

### gui.impl.gui_loader.GuiEntitiesFactories.initSettings

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, settingsList)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.gui_loader.GuiEntitiesFactories"
}

**Additional Topics:** Equipment and Consumables, User Interface, Resources and Configuration, XML and Game Configuration

### gui.impl.gui_loader.GuiEntitiesFactories.initialize

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.gui_loader.GuiEntitiesFactories"
}

**Additional Topics:** Equipment and Consumables, User Interface

### gui.impl.gui_loader.GuiEntitiesFactories.makeShowPopoverEvent

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.gui_loader.GuiEntitiesFactories"
}

**Additional Topics:** Equipment and Consumables, Events and Handlers, User Interface

### gui.impl.gui_loader.GuiEntitiesFactories.removeSettings

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, alias)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.gui_loader.GuiEntitiesFactories"
}

**Additional Topics:** Equipment and Consumables, User Interface, Resources and Configuration, XML and Game Configuration

### gui.impl.gui_loader.GuiLoader

- Type: class
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "attribute_count": 16, 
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
    "skeletons.gui.impl.IGuiLoader"
  ]
}

**Additional Topics:** Equipment and Consumables, User Interface

### gui.impl.gui_loader.GuiLoader.entitiesFactory

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.impl.gui_loader.GuiLoader"
}

**Additional Topics:** Equipment and Consumables, User Interface

### gui.impl.gui_loader.GuiLoader.fini

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.gui_loader.GuiLoader"
}

**Additional Topics:** Equipment and Consumables, User Interface

### gui.impl.gui_loader.GuiLoader.formatters

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.impl.gui_loader.GuiLoader"
}

**Additional Topics:** Equipment and Consumables, User Interface

### gui.impl.gui_loader.GuiLoader.init

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.gui_loader.GuiLoader"
}

**Additional Topics:** Equipment and Consumables, User Interface

### gui.impl.gui_loader.GuiLoader.layoutManager

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.impl.gui_loader.GuiLoader"
}

**Additional Topics:** Equipment and Consumables, User Interface

### gui.impl.gui_loader.GuiLoader.resourceManager

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.impl.gui_loader.GuiLoader"
}

**Additional Topics:** Equipment and Consumables, User Interface, Resources and Configuration

### gui.impl.gui_loader.GuiLoader.scale

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.impl.gui_loader.GuiLoader"
}

**Additional Topics:** Equipment and Consumables, User Interface

### gui.impl.gui_loader.GuiLoader.systemLocale

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.impl.gui_loader.GuiLoader"
}

**Additional Topics:** Equipment and Consumables, User Interface, Localization and Text, Platform and System Integration

### gui.impl.gui_loader.GuiLoader.tutorial

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.impl.gui_loader.GuiLoader"
}

**Additional Topics:** Equipment and Consumables, User Interface

### gui.impl.gui_loader.GuiLoader.uiLogger

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.impl.gui_loader.GuiLoader"
}

**Additional Topics:** Equipment and Consumables, User Interface, Logging and Diagnostics

### gui.impl.gui_loader.GuiLoader.windowsManager

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.impl.gui_loader.GuiLoader"
}

**Additional Topics:** User Interface, Equipment and Consumables, Platform and System Integration

### gui.impl.gui_loader.IGuiLoader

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

**Additional Topics:** Equipment and Consumables, User Interface

### gui.impl.gui_loader.IGuiLoader.entitiesFactory

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.impl.gui_loader.IGuiLoader"
}

**Additional Topics:** Equipment and Consumables, User Interface

### gui.impl.gui_loader.IGuiLoader.fini

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.gui_loader.IGuiLoader"
}

**Additional Topics:** Equipment and Consumables, User Interface

### gui.impl.gui_loader.IGuiLoader.formatters

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.impl.gui_loader.IGuiLoader"
}

**Additional Topics:** Equipment and Consumables, User Interface

### gui.impl.gui_loader.IGuiLoader.init

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.gui_loader.IGuiLoader"
}

**Additional Topics:** Equipment and Consumables, User Interface

### gui.impl.gui_loader.IGuiLoader.layoutManager

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.impl.gui_loader.IGuiLoader"
}

**Additional Topics:** Equipment and Consumables, User Interface

### gui.impl.gui_loader.IGuiLoader.resourceManager

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.impl.gui_loader.IGuiLoader"
}

**Additional Topics:** Equipment and Consumables, User Interface, Resources and Configuration

### gui.impl.gui_loader.IGuiLoader.scale

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.impl.gui_loader.IGuiLoader"
}

**Additional Topics:** Equipment and Consumables, User Interface

### gui.impl.gui_loader.IGuiLoader.systemLocale

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.impl.gui_loader.IGuiLoader"
}

**Additional Topics:** Equipment and Consumables, User Interface, Localization and Text, Platform and System Integration

### gui.impl.gui_loader.IGuiLoader.tutorial

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.impl.gui_loader.IGuiLoader"
}

**Additional Topics:** Equipment and Consumables, User Interface

### gui.impl.gui_loader.IGuiLoader.uiLogger

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.impl.gui_loader.IGuiLoader"
}

**Additional Topics:** Equipment and Consumables, User Interface, Logging and Diagnostics

### gui.impl.gui_loader.IGuiLoader.windowsManager

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.impl.gui_loader.IGuiLoader"
}

**Additional Topics:** User Interface, Equipment and Consumables, Platform and System Integration

## Relationships

- gui.impl.gui_loader.GuiEntitiesFactories - **INHERITS** -> __builtin__.object (Runtime class __bases__)
- gui.impl.gui_loader.GuiEntitiesFactories - **DECLARES_METHOD** -> gui.impl.gui_loader.GuiEntitiesFactories.initSettings (Runtime class dictionary)
- gui.impl.gui_loader.GuiEntitiesFactories - **DECLARES_METHOD** -> gui.impl.gui_loader.GuiEntitiesFactories.addSettings (Runtime class dictionary)
- gui.impl.gui_loader.GuiEntitiesFactories - **DECLARES_METHOD** -> gui.impl.gui_loader.GuiEntitiesFactories.makeShowPopoverEvent (Runtime class dictionary)
- gui.impl.gui_loader.GuiEntitiesFactories - **DECLARES_METHOD** -> gui.impl.gui_loader.GuiEntitiesFactories.factory (Runtime class dictionary)
- gui.impl.gui_loader.GuiEntitiesFactories - **DECLARES_METHOD** -> gui.impl.gui_loader.GuiEntitiesFactories.getSettings (Runtime class dictionary)
- gui.impl.gui_loader.GuiEntitiesFactories - **DECLARES_METHOD** -> gui.impl.gui_loader.GuiEntitiesFactories.initialize (Runtime class dictionary)
- gui.impl.gui_loader.GuiEntitiesFactories - **DECLARES_METHOD** -> gui.impl.gui_loader.GuiEntitiesFactories.removeSettings (Runtime class dictionary)
- gui.impl.gui_loader.GuiEntitiesFactories - **DECLARES_METHOD** -> gui.impl.gui_loader.GuiEntitiesFactories.getAliasByEvent (Runtime class dictionary)
- gui.impl.gui_loader.GuiEntitiesFactories - **DECLARES_METHOD** -> gui.impl.gui_loader.GuiEntitiesFactories.clearSettings (Runtime class dictionary)
- gui.impl.gui_loader.GuiApplication - **INHERITS** -> __builtin__.object (Runtime class __bases__)
- gui.impl.gui_loader.GuiApplication - **DECLARES_METHOD** -> gui.impl.gui_loader.GuiApplication._setServerTimeCallback (Runtime class dictionary)
- gui.impl.gui_loader.GuiApplication - **DECLARES_PROPERTY** -> gui.impl.gui_loader.GuiApplication.scale (Runtime property descriptor)
- gui.impl.gui_loader.GuiApplication - **DECLARES_METHOD** -> gui.impl.gui_loader.GuiApplication.getInstance (Runtime class dictionary)
- gui.impl.gui_loader.GuiApplication - **DECLARES_PROPERTY** -> gui.impl.gui_loader.GuiApplication.resourceManager (Runtime property descriptor)
- gui.impl.gui_loader.GuiApplication - **DECLARES_PROPERTY** -> gui.impl.gui_loader.GuiApplication.uiLogger (Runtime property descriptor)
- gui.impl.gui_loader.GuiApplication - **DECLARES_PROPERTY** -> gui.impl.gui_loader.GuiApplication.formatters (Runtime property descriptor)
- gui.impl.gui_loader.GuiApplication - **DECLARES_METHOD** -> gui.impl.gui_loader.GuiApplication.init (Runtime class dictionary)
- gui.impl.gui_loader.GuiApplication - **DECLARES_PROPERTY** -> gui.impl.gui_loader.GuiApplication.tutorial (Runtime property descriptor)
- gui.impl.gui_loader.GuiApplication - **DECLARES_METHOD** -> gui.impl.gui_loader.GuiApplication.destroy (Runtime class dictionary)
- gui.impl.gui_loader.GuiApplication - **DECLARES_PROPERTY** -> gui.impl.gui_loader.GuiApplication.layoutManager (Runtime property descriptor)
- gui.impl.gui_loader.GuiApplication - **DECLARES_PROPERTY** -> gui.impl.gui_loader.GuiApplication.windowsManager (Runtime property descriptor)
- gui.impl.gui_loader.GuiApplication - **DECLARES_PROPERTY** -> gui.impl.gui_loader.GuiApplication.systemLocale (Runtime property descriptor)
- gui.impl.gui_loader.GuiLoader - **INHERITS** -> skeletons.gui.impl.IGuiLoader (Runtime class __bases__)
- gui.impl.gui_loader.GuiLoader - **DECLARES_PROPERTY** -> gui.impl.gui_loader.GuiLoader.entitiesFactory (Runtime property descriptor)
- gui.impl.gui_loader.GuiLoader - **DECLARES_PROPERTY** -> gui.impl.gui_loader.GuiLoader.scale (Runtime property descriptor)
- gui.impl.gui_loader.GuiLoader - **DECLARES_PROPERTY** -> gui.impl.gui_loader.GuiLoader.resourceManager (Runtime property descriptor)
- gui.impl.gui_loader.GuiLoader - **DECLARES_PROPERTY** -> gui.impl.gui_loader.GuiLoader.uiLogger (Runtime property descriptor)
- gui.impl.gui_loader.GuiLoader - **DECLARES_PROPERTY** -> gui.impl.gui_loader.GuiLoader.formatters (Runtime property descriptor)
- gui.impl.gui_loader.GuiLoader - **DECLARES_METHOD** -> gui.impl.gui_loader.GuiLoader.fini (Runtime class dictionary)
- gui.impl.gui_loader.GuiLoader - **DECLARES_METHOD** -> gui.impl.gui_loader.GuiLoader.init (Runtime class dictionary)
- gui.impl.gui_loader.GuiLoader - **DECLARES_PROPERTY** -> gui.impl.gui_loader.GuiLoader.tutorial (Runtime property descriptor)
- gui.impl.gui_loader.GuiLoader - **DECLARES_PROPERTY** -> gui.impl.gui_loader.GuiLoader.layoutManager (Runtime property descriptor)
- gui.impl.gui_loader.GuiLoader - **DECLARES_PROPERTY** -> gui.impl.gui_loader.GuiLoader.windowsManager (Runtime property descriptor)
- gui.impl.gui_loader.GuiLoader - **DECLARES_PROPERTY** -> gui.impl.gui_loader.GuiLoader.systemLocale (Runtime property descriptor)
- gui.impl.gui_loader - **IMPORTS** -> typing (Runtime module namespace reference)
- gui.impl.gui_loader.IGuiLoader - **INHERITS** -> __builtin__.object (Runtime class __bases__)
- gui.impl.gui_loader.IGuiLoader - **DECLARES_PROPERTY** -> gui.impl.gui_loader.IGuiLoader.entitiesFactory (Runtime property descriptor)
- gui.impl.gui_loader.IGuiLoader - **DECLARES_PROPERTY** -> gui.impl.gui_loader.IGuiLoader.scale (Runtime property descriptor)
- gui.impl.gui_loader.IGuiLoader - **DECLARES_PROPERTY** -> gui.impl.gui_loader.IGuiLoader.resourceManager (Runtime property descriptor)
- gui.impl.gui_loader.IGuiLoader - **DECLARES_PROPERTY** -> gui.impl.gui_loader.IGuiLoader.uiLogger (Runtime property descriptor)
- gui.impl.gui_loader.IGuiLoader - **DECLARES_PROPERTY** -> gui.impl.gui_loader.IGuiLoader.formatters (Runtime property descriptor)
- gui.impl.gui_loader.IGuiLoader - **DECLARES_METHOD** -> gui.impl.gui_loader.IGuiLoader.fini (Runtime class dictionary)
- gui.impl.gui_loader.IGuiLoader - **DECLARES_METHOD** -> gui.impl.gui_loader.IGuiLoader.init (Runtime class dictionary)
- gui.impl.gui_loader.IGuiLoader - **DECLARES_PROPERTY** -> gui.impl.gui_loader.IGuiLoader.layoutManager (Runtime property descriptor)
- gui.impl.gui_loader.IGuiLoader - **DECLARES_PROPERTY** -> gui.impl.gui_loader.IGuiLoader.windowsManager (Runtime property descriptor)
- gui.impl.gui_loader.IGuiLoader - **DECLARES_PROPERTY** -> gui.impl.gui_loader.IGuiLoader.systemLocale (Runtime property descriptor)
- gui.impl.gui_loader.IGuiLoader - **DECLARES_PROPERTY** -> gui.impl.gui_loader.IGuiLoader.tutorial (Runtime property descriptor)
- gui.impl.gui_loader.GraphicsOptimizationManager - **INHERITS** -> __builtin__.object (Runtime class __bases__)
- gui.impl.gui_loader.GraphicsOptimizationManager - **DECLARES_METHOD** -> gui.impl.gui_loader.GraphicsOptimizationManager._GraphicsOptimizationManager__onWindowPositionChanged (Runtime class dictionary)
- gui.impl.gui_loader.GraphicsOptimizationManager - **DECLARES_METHOD** -> gui.impl.gui_loader.GraphicsOptimizationManager._GraphicsOptimizationManager__isOptimizationEnabled (Runtime class dictionary)
- gui.impl.gui_loader.GraphicsOptimizationManager - **DECLARES_METHOD** -> gui.impl.gui_loader.GraphicsOptimizationManager._GraphicsOptimizationManager__onSettingsChanged (Runtime class dictionary)
- gui.impl.gui_loader.GraphicsOptimizationManager - **DECLARES_METHOD** -> gui.impl.gui_loader.GraphicsOptimizationManager.fini (Runtime class dictionary)
- gui.impl.gui_loader.GraphicsOptimizationManager - **DECLARES_METHOD** -> gui.impl.gui_loader.GraphicsOptimizationManager._GraphicsOptimizationManager__isOptimizationAvailable (Runtime class dictionary)
- gui.impl.gui_loader.GraphicsOptimizationManager - **DECLARES_METHOD** -> gui.impl.gui_loader.GraphicsOptimizationManager._GraphicsOptimizationManager__onAppResolutionChanged (Runtime class dictionary)
- gui.impl.gui_loader.GraphicsOptimizationManager - **DECLARES_METHOD** -> gui.impl.gui_loader.GraphicsOptimizationManager._GraphicsOptimizationManager__removeWindowListeners (Runtime class dictionary)
- gui.impl.gui_loader.GraphicsOptimizationManager - **DECLARES_METHOD** -> gui.impl.gui_loader.GraphicsOptimizationManager._GraphicsOptimizationManager__handleGuiVisibility (Runtime class dictionary)
- gui.impl.gui_loader.GraphicsOptimizationManager - **DECLARES_METHOD** -> gui.impl.gui_loader.GraphicsOptimizationManager._GraphicsOptimizationManager__invalidateRectangles (Runtime class dictionary)
- gui.impl.gui_loader.GraphicsOptimizationManager - **DECLARES_METHOD** -> gui.impl.gui_loader.GraphicsOptimizationManager._GraphicsOptimizationManager__addWindowListeners (Runtime class dictionary)
- gui.impl.gui_loader.GraphicsOptimizationManager - **DECLARES_METHOD** -> gui.impl.gui_loader.GraphicsOptimizationManager._GraphicsOptimizationManager__onWindowSizeChanged (Runtime class dictionary)
- gui.impl.gui_loader.GraphicsOptimizationManager - **DECLARES_METHOD** -> gui.impl.gui_loader.GraphicsOptimizationManager._GraphicsOptimizationManager__onWindowShowingStatusChanged (Runtime class dictionary)
- gui.impl.gui_loader.GraphicsOptimizationManager - **DECLARES_METHOD** -> gui.impl.gui_loader.GraphicsOptimizationManager.switchOptimizationEnabled (Runtime class dictionary)
- gui.impl.gui_loader.GraphicsOptimizationManager - **DECLARES_METHOD** -> gui.impl.gui_loader.GraphicsOptimizationManager.init (Runtime class dictionary)