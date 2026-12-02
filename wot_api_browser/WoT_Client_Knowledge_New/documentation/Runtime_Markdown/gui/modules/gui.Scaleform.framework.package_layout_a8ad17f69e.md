# gui.Scaleform.framework.package_layout

- **Source:** REPL
- **Source Status:** CONFIRMED
- **Topic:** User Interface
- **Identifier:** REPL://module/gui.Scaleform.framework.package_layout
- **Objects:** 58
- **Updated:** 2026-12-02 11:03:29

## Objects

### gui.Scaleform.framework.package_layout

- Type: module
- Evidence Levels: CONFIRMED

**Representation:**

scripts/client/gui/Scaleform/framework/package_layout.pyc

**Attributes and Metadata (JSON):**

{
  "attribute_count": 28, 
  "attribute_names": [
    "EVENT_BUS_SCOPE", 
    "GroupedViewSettings", 
    "IGuiLoader", 
    "POP_UP_CRITERIA", 
    "PackageBusinessHandler", 
    "PackageImporter", 
    "SFViewLoadParams", 
    "SequenceIDGenerator", 
    "SoftException", 
    "ViewEventType", 
    "WindowLayer", 
    "_addListener", 
    "_logger", 
    "_removeListener", 
    "absolute_import", 
    "context_menu", 
    "dependency", 
    "g_eventBus", 
    "g_overrideScaleFormViewsConfig", 
    "importlib", 
    "logging", 
    "viewvalues"
  ]
}

**Additional Topics:** Equipment and Consumables, File System and Packages, Resources and Configuration

### gui.Scaleform.framework.package_layout.EVENT_BUS_SCOPE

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

**Additional Topics:** Equipment and Consumables, Events and Handlers, File System and Packages, Resources and Configuration

### gui.Scaleform.framework.package_layout.GroupedViewSettings

- Type: class
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "attribute_count": 6, 
  "attribute_names": [
    "getDAAPIObject", 
    "replaceSettings", 
    "toImmutableSettings"
  ], 
  "bases": [
    "gui.Scaleform.framework.GroupedViewSettings"
  ]
}

**Additional Topics:** Resources and Configuration

### gui.Scaleform.framework.package_layout.GroupedViewSettings.getDAAPIObject

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.framework.package_layout.GroupedViewSettings"
}

**Additional Topics:** Resources and Configuration

### gui.Scaleform.framework.package_layout.GroupedViewSettings.replaceSettings

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, settings)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.framework.package_layout.GroupedViewSettings"
}

**Additional Topics:** Resources and Configuration

### gui.Scaleform.framework.package_layout.GroupedViewSettings.toImmutableSettings

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.framework.package_layout.GroupedViewSettings"
}

**Additional Topics:** Resources and Configuration

### gui.Scaleform.framework.package_layout.IGuiLoader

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

**Additional Topics:** Crew and Skills, Equipment and Consumables, File System and Packages, Resources and Configuration

### gui.Scaleform.framework.package_layout.IGuiLoader.entitiesFactory

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.Scaleform.framework.package_layout.IGuiLoader"
}

**Additional Topics:** Crew and Skills, Equipment and Consumables, File System and Packages, Resources and Configuration

### gui.Scaleform.framework.package_layout.IGuiLoader.fini

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.framework.package_layout.IGuiLoader"
}

**Additional Topics:** Crew and Skills, Equipment and Consumables, File System and Packages, Resources and Configuration

### gui.Scaleform.framework.package_layout.IGuiLoader.formatters

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.Scaleform.framework.package_layout.IGuiLoader"
}

**Additional Topics:** Crew and Skills, Equipment and Consumables, File System and Packages, Resources and Configuration

### gui.Scaleform.framework.package_layout.IGuiLoader.init

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.framework.package_layout.IGuiLoader"
}

**Additional Topics:** Crew and Skills, Equipment and Consumables, File System and Packages, Resources and Configuration

### gui.Scaleform.framework.package_layout.IGuiLoader.layoutManager

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.Scaleform.framework.package_layout.IGuiLoader"
}

**Additional Topics:** Crew and Skills, Equipment and Consumables, File System and Packages, Resources and Configuration

### gui.Scaleform.framework.package_layout.IGuiLoader.resourceManager

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.Scaleform.framework.package_layout.IGuiLoader"
}

**Additional Topics:** Resources and Configuration, Crew and Skills, Equipment and Consumables, File System and Packages

### gui.Scaleform.framework.package_layout.IGuiLoader.scale

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.Scaleform.framework.package_layout.IGuiLoader"
}

**Additional Topics:** Crew and Skills, Equipment and Consumables, File System and Packages, Resources and Configuration

### gui.Scaleform.framework.package_layout.IGuiLoader.systemLocale

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.Scaleform.framework.package_layout.IGuiLoader"
}

**Additional Topics:** Crew and Skills, Equipment and Consumables, File System and Packages, Localization and Text

### gui.Scaleform.framework.package_layout.IGuiLoader.tutorial

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.Scaleform.framework.package_layout.IGuiLoader"
}

**Additional Topics:** Crew and Skills, Equipment and Consumables, File System and Packages, Resources and Configuration

### gui.Scaleform.framework.package_layout.IGuiLoader.uiLogger

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.Scaleform.framework.package_layout.IGuiLoader"
}

**Additional Topics:** Crew and Skills, Equipment and Consumables, File System and Packages, Logging and Diagnostics

### gui.Scaleform.framework.package_layout.IGuiLoader.windowsManager

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.Scaleform.framework.package_layout.IGuiLoader"
}

### gui.Scaleform.framework.package_layout.POP_UP_CRITERIA

- Type: class
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "attribute_count": 6, 
  "attribute_names": [
    "UNIQUE_NAME", 
    "VIEW_ALIAS"
  ], 
  "bases": [
    "__builtin__.object"
  ]
}

**Additional Topics:** Equipment and Consumables, File System and Packages, Resources and Configuration

### gui.Scaleform.framework.package_layout.PackageBusinessHandler

- Type: class
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "attribute_count": 24, 
  "attribute_names": [
    "_PackageBusinessHandler__counter", 
    "_PackageBusinessHandler__getContainer", 
    "_PackageBusinessHandler__loadViewHandler", 
    "_app", 
    "_appNS", 
    "_listeners", 
    "_scope", 
    "bringViewToFront", 
    "findViewByAlias", 
    "findViewByName", 
    "fini", 
    "getAppNS", 
    "getScope", 
    "init", 
    "loadView", 
    "loadViewByCtxEvent", 
    "loadViewBySharedEvent", 
    "loadViewWithDefName", 
    "loadViewWithGenName", 
    "setApp"
  ], 
  "bases": [
    "__builtin__.object"
  ]
}

**Additional Topics:** Equipment and Consumables, Events and Handlers, File System and Packages, Resources and Configuration

### gui.Scaleform.framework.package_layout.PackageBusinessHandler._PackageBusinessHandler__getContainer

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, layer)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.framework.package_layout.PackageBusinessHandler"
}

**Additional Topics:** Equipment and Consumables, Events and Handlers, File System and Packages, Resources and Configuration

### gui.Scaleform.framework.package_layout.PackageBusinessHandler._PackageBusinessHandler__loadViewHandler

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, event)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.framework.package_layout.PackageBusinessHandler"
}

### gui.Scaleform.framework.package_layout.PackageBusinessHandler.bringViewToFront

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, name)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.framework.package_layout.PackageBusinessHandler"
}

### gui.Scaleform.framework.package_layout.PackageBusinessHandler.findViewByAlias

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, layer, alias)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.framework.package_layout.PackageBusinessHandler"
}

### gui.Scaleform.framework.package_layout.PackageBusinessHandler.findViewByName

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, layer, name)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.framework.package_layout.PackageBusinessHandler"
}

### gui.Scaleform.framework.package_layout.PackageBusinessHandler.fini

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.framework.package_layout.PackageBusinessHandler"
}

**Additional Topics:** Equipment and Consumables, Events and Handlers, File System and Packages, Resources and Configuration

### gui.Scaleform.framework.package_layout.PackageBusinessHandler.getAppNS

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.framework.package_layout.PackageBusinessHandler"
}

**Additional Topics:** Equipment and Consumables, Events and Handlers, File System and Packages, Resources and Configuration

### gui.Scaleform.framework.package_layout.PackageBusinessHandler.getScope

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.framework.package_layout.PackageBusinessHandler"
}

**Additional Topics:** Equipment and Consumables, Events and Handlers, File System and Packages, Resources and Configuration

### gui.Scaleform.framework.package_layout.PackageBusinessHandler.init

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.framework.package_layout.PackageBusinessHandler"
}

**Additional Topics:** Equipment and Consumables, Events and Handlers, File System and Packages, Resources and Configuration

### gui.Scaleform.framework.package_layout.PackageBusinessHandler.loadView

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, event)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.framework.package_layout.PackageBusinessHandler"
}

### gui.Scaleform.framework.package_layout.PackageBusinessHandler.loadViewByCtxEvent

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, event)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.framework.package_layout.PackageBusinessHandler"
}

**Additional Topics:** Events and Handlers

### gui.Scaleform.framework.package_layout.PackageBusinessHandler.loadViewBySharedEvent

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, event)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.framework.package_layout.PackageBusinessHandler"
}

**Additional Topics:** Events and Handlers

### gui.Scaleform.framework.package_layout.PackageBusinessHandler.loadViewWithDefName

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.framework.package_layout.PackageBusinessHandler"
}

### gui.Scaleform.framework.package_layout.PackageBusinessHandler.loadViewWithGenName

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.framework.package_layout.PackageBusinessHandler"
}

### gui.Scaleform.framework.package_layout.PackageBusinessHandler.setApp

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, app)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.framework.package_layout.PackageBusinessHandler"
}

**Additional Topics:** Equipment and Consumables, Events and Handlers, File System and Packages, Resources and Configuration

### gui.Scaleform.framework.package_layout.PackageImporter

- Type: class
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "attribute_count": 16, 
  "attribute_names": [
    "_PackageImporter__guiLoader", 
    "_aliases", 
    "_contextMenuTypes", 
    "_getHandlesWithoutExtensionOverride", 
    "_handlers", 
    "_loadPackage", 
    "_stateMachineConfigurators", 
    "getAliasesByPackage", 
    "getLoadedPackages", 
    "isPackageLoaded", 
    "load", 
    "unload"
  ], 
  "bases": [
    "__builtin__.object"
  ]
}

**Additional Topics:** Equipment and Consumables, File System and Packages, Resources and Configuration

### gui.Scaleform.framework.package_layout.PackageImporter._getHandlesWithoutExtensionOverride

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, handlers, arenaGuiType)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.framework.package_layout.PackageImporter"
}

**Additional Topics:** Equipment and Consumables, File System and Packages, Localization and Text, Resources and Configuration

### gui.Scaleform.framework.package_layout.PackageImporter._loadPackage

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, path, arenaGuiType, isExtention)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.framework.package_layout.PackageImporter"
}

**Additional Topics:** Equipment and Consumables, File System and Packages, Resources and Configuration

### gui.Scaleform.framework.package_layout.PackageImporter.getAliasesByPackage

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, path)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.framework.package_layout.PackageImporter"
}

**Additional Topics:** Equipment and Consumables, File System and Packages, Resources and Configuration

### gui.Scaleform.framework.package_layout.PackageImporter.getLoadedPackages

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.framework.package_layout.PackageImporter"
}

**Additional Topics:** Equipment and Consumables, File System and Packages, Resources and Configuration

### gui.Scaleform.framework.package_layout.PackageImporter.isPackageLoaded

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, path)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.framework.package_layout.PackageImporter"
}

**Additional Topics:** Equipment and Consumables, File System and Packages, Resources and Configuration

### gui.Scaleform.framework.package_layout.PackageImporter.load

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.framework.package_layout.PackageImporter"
}

**Additional Topics:** Equipment and Consumables, File System and Packages, Resources and Configuration

### gui.Scaleform.framework.package_layout.PackageImporter.unload

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.framework.package_layout.PackageImporter"
}

**Additional Topics:** Equipment and Consumables, File System and Packages, Resources and Configuration

### gui.Scaleform.framework.package_layout.SFViewLoadParams

- Type: class
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "attribute_count": 6, 
  "attribute_names": [
    "uiImpl", 
    "window"
  ], 
  "bases": [
    "gui.Scaleform.framework.managers.loaders.ViewLoadParams"
  ]
}

### gui.Scaleform.framework.package_layout.SFViewLoadParams.uiImpl

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.Scaleform.framework.package_layout.SFViewLoadParams"
}

### gui.Scaleform.framework.package_layout.SequenceIDGenerator

- Type: class
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "attribute_count": 11, 
  "attribute_names": [
    "clear", 
    "currSequenceID", 
    "max", 
    "next", 
    "nextSequenceID"
  ], 
  "bases": [
    "__builtin__.object"
  ]
}

**Additional Topics:** Equipment and Consumables, File System and Packages, Resources and Configuration

### gui.Scaleform.framework.package_layout.SequenceIDGenerator.clear

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.framework.package_layout.SequenceIDGenerator"
}

**Additional Topics:** Equipment and Consumables, File System and Packages, Resources and Configuration

### gui.Scaleform.framework.package_layout.SequenceIDGenerator.currSequenceID

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.Scaleform.framework.package_layout.SequenceIDGenerator"
}

**Additional Topics:** Equipment and Consumables, File System and Packages, Resources and Configuration

### gui.Scaleform.framework.package_layout.SequenceIDGenerator.max

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.framework.package_layout.SequenceIDGenerator"
}

**Additional Topics:** Equipment and Consumables, File System and Packages, Resources and Configuration

### gui.Scaleform.framework.package_layout.SequenceIDGenerator.next

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.framework.package_layout.SequenceIDGenerator"
}

**Additional Topics:** Equipment and Consumables, File System and Packages, Resources and Configuration

### gui.Scaleform.framework.package_layout.SequenceIDGenerator.nextSequenceID

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.Scaleform.framework.package_layout.SequenceIDGenerator"
}

**Additional Topics:** Equipment and Consumables, File System and Packages, Resources and Configuration

### gui.Scaleform.framework.package_layout.SoftException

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

**Additional Topics:** Equipment and Consumables, File System and Packages, Logging and Diagnostics, Resources and Configuration

### gui.Scaleform.framework.package_layout.ViewEventType

- Type: class
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "attribute_count": 8, 
  "attribute_names": [
    "DESTROY_GUI_IMPL_VIEW", 
    "DESTROY_VIEW", 
    "LOAD_GUI_IMPL_VIEW", 
    "LOAD_VIEW", 
    "LOAD_VIEWS_CHAIN", 
    "PRELOAD_VIEW"
  ], 
  "bases": [
    "shared_utils.CONST_CONTAINER"
  ]
}

### gui.Scaleform.framework.package_layout.WindowLayer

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

### gui.Scaleform.framework.package_layout._addListener

- Type: function
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "callable": true
}

**Additional Topics:** Equipment and Consumables, Events and Handlers, File System and Packages, Resources and Configuration

### gui.Scaleform.framework.package_layout._logger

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

**Additional Topics:** Equipment and Consumables, File System and Packages, Logging and Diagnostics, Resources and Configuration

### gui.Scaleform.framework.package_layout._removeListener

- Type: function
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "callable": true
}

**Additional Topics:** Equipment and Consumables, Events and Handlers, File System and Packages, Resources and Configuration

### gui.Scaleform.framework.package_layout.viewvalues

- Type: function
- Evidence Levels: CONFIRMED
- Signature: (obj, **kwargs)

**Attributes and Metadata (JSON):**

{
  "callable": true
}

## Relationships

- gui.Scaleform.framework.package_layout - **IMPORTS** -> gui.Scaleform.framework.managers.context_menu (Runtime module namespace reference)
- gui.Scaleform.framework.package_layout - **EXPOSES_RUNTIME_INSTANCE** -> BWLogging.BWLogger (Instance found in module global namespace)
- gui.Scaleform.framework.package_layout.PackageBusinessHandler - **INHERITS** -> __builtin__.object (Runtime class __bases__)
- gui.Scaleform.framework.package_layout.PackageBusinessHandler - **DECLARES_METHOD** -> gui.Scaleform.framework.package_layout.PackageBusinessHandler.getScope (Runtime class dictionary)
- gui.Scaleform.framework.package_layout.PackageBusinessHandler - **DECLARES_METHOD** -> gui.Scaleform.framework.package_layout.PackageBusinessHandler._PackageBusinessHandler__loadViewHandler (Runtime class dictionary)
- gui.Scaleform.framework.package_layout.PackageBusinessHandler - **DECLARES_METHOD** -> gui.Scaleform.framework.package_layout.PackageBusinessHandler.findViewByName (Runtime class dictionary)
- gui.Scaleform.framework.package_layout.PackageBusinessHandler - **DECLARES_METHOD** -> gui.Scaleform.framework.package_layout.PackageBusinessHandler.loadView (Runtime class dictionary)
- gui.Scaleform.framework.package_layout.PackageBusinessHandler - **DECLARES_METHOD** -> gui.Scaleform.framework.package_layout.PackageBusinessHandler.fini (Runtime class dictionary)
- gui.Scaleform.framework.package_layout.PackageBusinessHandler - **DECLARES_METHOD** -> gui.Scaleform.framework.package_layout.PackageBusinessHandler.findViewByAlias (Runtime class dictionary)
- gui.Scaleform.framework.package_layout.PackageBusinessHandler - **DECLARES_METHOD** -> gui.Scaleform.framework.package_layout.PackageBusinessHandler.loadViewWithDefName (Runtime class dictionary)
- gui.Scaleform.framework.package_layout.PackageBusinessHandler - **DECLARES_METHOD** -> gui.Scaleform.framework.package_layout.PackageBusinessHandler._PackageBusinessHandler__getContainer (Runtime class dictionary)
- gui.Scaleform.framework.package_layout.PackageBusinessHandler - **DECLARES_METHOD** -> gui.Scaleform.framework.package_layout.PackageBusinessHandler.loadViewWithGenName (Runtime class dictionary)
- gui.Scaleform.framework.package_layout.PackageBusinessHandler - **DECLARES_METHOD** -> gui.Scaleform.framework.package_layout.PackageBusinessHandler.getAppNS (Runtime class dictionary)
- gui.Scaleform.framework.package_layout.PackageBusinessHandler - **DECLARES_METHOD** -> gui.Scaleform.framework.package_layout.PackageBusinessHandler.loadViewByCtxEvent (Runtime class dictionary)
- gui.Scaleform.framework.package_layout.PackageBusinessHandler - **DECLARES_METHOD** -> gui.Scaleform.framework.package_layout.PackageBusinessHandler.setApp (Runtime class dictionary)
- gui.Scaleform.framework.package_layout.PackageBusinessHandler - **DECLARES_METHOD** -> gui.Scaleform.framework.package_layout.PackageBusinessHandler.bringViewToFront (Runtime class dictionary)
- gui.Scaleform.framework.package_layout.PackageBusinessHandler - **DECLARES_METHOD** -> gui.Scaleform.framework.package_layout.PackageBusinessHandler.init (Runtime class dictionary)
- gui.Scaleform.framework.package_layout.PackageBusinessHandler - **DECLARES_METHOD** -> gui.Scaleform.framework.package_layout.PackageBusinessHandler.loadViewBySharedEvent (Runtime class dictionary)
- gui.Scaleform.framework.package_layout.PackageImporter - **INHERITS** -> __builtin__.object (Runtime class __bases__)
- gui.Scaleform.framework.package_layout.PackageImporter - **DECLARES_METHOD** -> gui.Scaleform.framework.package_layout.PackageImporter.load (Runtime class dictionary)
- gui.Scaleform.framework.package_layout.PackageImporter - **DECLARES_METHOD** -> gui.Scaleform.framework.package_layout.PackageImporter._getHandlesWithoutExtensionOverride (Runtime class dictionary)
- gui.Scaleform.framework.package_layout.PackageImporter - **DECLARES_METHOD** -> gui.Scaleform.framework.package_layout.PackageImporter.unload (Runtime class dictionary)
- gui.Scaleform.framework.package_layout.PackageImporter - **DECLARES_METHOD** -> gui.Scaleform.framework.package_layout.PackageImporter.isPackageLoaded (Runtime class dictionary)
- gui.Scaleform.framework.package_layout.PackageImporter - **DECLARES_METHOD** -> gui.Scaleform.framework.package_layout.PackageImporter._loadPackage (Runtime class dictionary)
- gui.Scaleform.framework.package_layout.PackageImporter - **DECLARES_METHOD** -> gui.Scaleform.framework.package_layout.PackageImporter.getAliasesByPackage (Runtime class dictionary)
- gui.Scaleform.framework.package_layout.PackageImporter - **DECLARES_METHOD** -> gui.Scaleform.framework.package_layout.PackageImporter.getLoadedPackages (Runtime class dictionary)
- gui.Scaleform.framework.package_layout.SequenceIDGenerator - **INHERITS** -> __builtin__.object (Runtime class __bases__)
- gui.Scaleform.framework.package_layout.SequenceIDGenerator - **DECLARES_PROPERTY** -> gui.Scaleform.framework.package_layout.SequenceIDGenerator.currSequenceID (Runtime property descriptor)
- gui.Scaleform.framework.package_layout.SequenceIDGenerator - **DECLARES_METHOD** -> gui.Scaleform.framework.package_layout.SequenceIDGenerator.max (Runtime class dictionary)
- gui.Scaleform.framework.package_layout.SequenceIDGenerator - **DECLARES_METHOD** -> gui.Scaleform.framework.package_layout.SequenceIDGenerator.clear (Runtime class dictionary)
- gui.Scaleform.framework.package_layout.SequenceIDGenerator - **DECLARES_METHOD** -> gui.Scaleform.framework.package_layout.SequenceIDGenerator.next (Runtime class dictionary)
- gui.Scaleform.framework.package_layout.SequenceIDGenerator - **DECLARES_PROPERTY** -> gui.Scaleform.framework.package_layout.SequenceIDGenerator.nextSequenceID (Runtime property descriptor)
- gui.Scaleform.framework.package_layout.SoftException - **INHERITS** -> exceptions.Exception (Runtime class __bases__)
- gui.Scaleform.framework.package_layout.GroupedViewSettings - **INHERITS** -> gui.Scaleform.framework.GroupedViewSettings (Runtime class __bases__)
- gui.Scaleform.framework.package_layout.GroupedViewSettings - **DECLARES_METHOD** -> gui.Scaleform.framework.package_layout.GroupedViewSettings.toImmutableSettings (Runtime class dictionary)
- gui.Scaleform.framework.package_layout.GroupedViewSettings - **DECLARES_METHOD** -> gui.Scaleform.framework.package_layout.GroupedViewSettings.replaceSettings (Runtime class dictionary)
- gui.Scaleform.framework.package_layout.GroupedViewSettings - **DECLARES_METHOD** -> gui.Scaleform.framework.package_layout.GroupedViewSettings.getDAAPIObject (Runtime class dictionary)
- gui.Scaleform.framework.package_layout - **IMPORTS** -> logging (Runtime module namespace reference)
- gui.Scaleform.framework.package_layout - **IMPORTS** -> importlib (Runtime module namespace reference)
- gui.Scaleform.framework.package_layout.POP_UP_CRITERIA - **INHERITS** -> __builtin__.object (Runtime class __bases__)
- gui.Scaleform.framework.package_layout.ViewEventType - **INHERITS** -> shared_utils.CONST_CONTAINER (Runtime class __bases__)
- gui.Scaleform.framework.package_layout.EVENT_BUS_SCOPE - **INHERITS** -> __builtin__.object (Runtime class __bases__)
- gui.Scaleform.framework.package_layout.WindowLayer - **INHERITS** -> shared_utils.CONST_CONTAINER (Runtime class __bases__)
- gui.Scaleform.framework.package_layout.SFViewLoadParams - **INHERITS** -> gui.Scaleform.framework.managers.loaders.ViewLoadParams (Runtime class __bases__)
- gui.Scaleform.framework.package_layout.SFViewLoadParams - **DECLARES_PROPERTY** -> gui.Scaleform.framework.package_layout.SFViewLoadParams.uiImpl (Runtime property descriptor)
- gui.Scaleform.framework.package_layout.IGuiLoader - **INHERITS** -> __builtin__.object (Runtime class __bases__)
- gui.Scaleform.framework.package_layout.IGuiLoader - **DECLARES_PROPERTY** -> gui.Scaleform.framework.package_layout.IGuiLoader.entitiesFactory (Runtime property descriptor)
- gui.Scaleform.framework.package_layout.IGuiLoader - **DECLARES_PROPERTY** -> gui.Scaleform.framework.package_layout.IGuiLoader.scale (Runtime property descriptor)
- gui.Scaleform.framework.package_layout.IGuiLoader - **DECLARES_PROPERTY** -> gui.Scaleform.framework.package_layout.IGuiLoader.resourceManager (Runtime property descriptor)
- gui.Scaleform.framework.package_layout.IGuiLoader - **DECLARES_PROPERTY** -> gui.Scaleform.framework.package_layout.IGuiLoader.uiLogger (Runtime property descriptor)
- gui.Scaleform.framework.package_layout.IGuiLoader - **DECLARES_PROPERTY** -> gui.Scaleform.framework.package_layout.IGuiLoader.formatters (Runtime property descriptor)
- gui.Scaleform.framework.package_layout.IGuiLoader - **DECLARES_METHOD** -> gui.Scaleform.framework.package_layout.IGuiLoader.fini (Runtime class dictionary)
- gui.Scaleform.framework.package_layout.IGuiLoader - **DECLARES_METHOD** -> gui.Scaleform.framework.package_layout.IGuiLoader.init (Runtime class dictionary)
- gui.Scaleform.framework.package_layout.IGuiLoader - **DECLARES_PROPERTY** -> gui.Scaleform.framework.package_layout.IGuiLoader.layoutManager (Runtime property descriptor)
- gui.Scaleform.framework.package_layout.IGuiLoader - **DECLARES_PROPERTY** -> gui.Scaleform.framework.package_layout.IGuiLoader.windowsManager (Runtime property descriptor)
- gui.Scaleform.framework.package_layout.IGuiLoader - **DECLARES_PROPERTY** -> gui.Scaleform.framework.package_layout.IGuiLoader.systemLocale (Runtime property descriptor)
- gui.Scaleform.framework.package_layout.IGuiLoader - **DECLARES_PROPERTY** -> gui.Scaleform.framework.package_layout.IGuiLoader.tutorial (Runtime property descriptor)
- gui.Scaleform.framework.package_layout - **IMPORTS** -> helpers.dependency (Runtime module namespace reference)