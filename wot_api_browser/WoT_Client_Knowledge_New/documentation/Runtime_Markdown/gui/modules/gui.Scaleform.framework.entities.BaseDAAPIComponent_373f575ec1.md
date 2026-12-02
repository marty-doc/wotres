# gui.Scaleform.framework.entities.BaseDAAPIComponent

- **Source:** REPL
- **Source Status:** CONFIRMED
- **Topic:** User Interface
- **Identifier:** REPL://module/gui.Scaleform.framework.entities.BaseDAAPIComponent
- **Objects:** 54
- **Updated:** 2026-12-02 11:03:22

## Objects

### gui.Scaleform.framework.entities.BaseDAAPIComponent

- Type: module
- Evidence Levels: CONFIRMED

**Representation:**

scripts/client/gui/Scaleform/framework/entities/BaseDAAPIComponent.pyc

**Attributes and Metadata (JSON):**

{
  "attribute_count": 20, 
  "attribute_names": [
    "BaseDAAPIComponent", 
    "BaseDAAPIComponentMeta", 
    "BaseDAAPIModule", 
    "EVENT_BUS_SCOPE", 
    "IGuiLoader", 
    "_logger", 
    "_registerReloadedComponent", 
    "absolute_import", 
    "dependency", 
    "events", 
    "g_eventBus", 
    "logging", 
    "viewitems", 
    "viewvalues"
  ]
}

### gui.Scaleform.framework.entities.BaseDAAPIComponent.BaseDAAPIComponent

- Type: class
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "attribute_count": 23, 
  "attribute_names": [
    "_BaseDAAPIComponent__destroyPythonComponents", 
    "_BaseDAAPIComponent__fireRegisteringEvent", 
    "_BaseDAAPIComponent__unregisterPythonComponent", 
    "_dispose", 
    "_disposeWithReloading", 
    "_invalidate", 
    "_onRegisterFlashComponent", 
    "_onUnregisterFlashComponent", 
    "components", 
    "componentsSnapshot", 
    "getActive", 
    "getAlias", 
    "getComponent", 
    "guiLoader", 
    "isFlashComponentRegistered", 
    "registerFlashComponent", 
    "reloadComponents", 
    "setActive", 
    "setAlias", 
    "unregisterFlashComponent"
  ], 
  "bases": [
    "gui.Scaleform.framework.entities.abstract.BaseDAAPIComponentMeta.BaseDAAPIComponentMeta"
  ]
}

### gui.Scaleform.framework.entities.BaseDAAPIComponent.BaseDAAPIComponent._BaseDAAPIComponent__destroyPythonComponents

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.framework.entities.BaseDAAPIComponent.BaseDAAPIComponent"
}

### gui.Scaleform.framework.entities.BaseDAAPIComponent.BaseDAAPIComponent._BaseDAAPIComponent__fireRegisteringEvent

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, event, componentPy, alias)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.framework.entities.BaseDAAPIComponent.BaseDAAPIComponent"
}

### gui.Scaleform.framework.entities.BaseDAAPIComponent.BaseDAAPIComponent._BaseDAAPIComponent__unregisterPythonComponent

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, alias, viewPy)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.framework.entities.BaseDAAPIComponent.BaseDAAPIComponent"
}

### gui.Scaleform.framework.entities.BaseDAAPIComponent.BaseDAAPIComponent._dispose

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.framework.entities.BaseDAAPIComponent.BaseDAAPIComponent"
}

### gui.Scaleform.framework.entities.BaseDAAPIComponent.BaseDAAPIComponent._disposeWithReloading

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.framework.entities.BaseDAAPIComponent.BaseDAAPIComponent"
}

### gui.Scaleform.framework.entities.BaseDAAPIComponent.BaseDAAPIComponent._invalidate

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, *args, **kwargs)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.framework.entities.BaseDAAPIComponent.BaseDAAPIComponent"
}

### gui.Scaleform.framework.entities.BaseDAAPIComponent.BaseDAAPIComponent._onRegisterFlashComponent

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, viewPy, alias)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.framework.entities.BaseDAAPIComponent.BaseDAAPIComponent"
}

### gui.Scaleform.framework.entities.BaseDAAPIComponent.BaseDAAPIComponent._onUnregisterFlashComponent

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, viewPy, alias)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.framework.entities.BaseDAAPIComponent.BaseDAAPIComponent"
}

### gui.Scaleform.framework.entities.BaseDAAPIComponent.BaseDAAPIComponent.components

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.Scaleform.framework.entities.BaseDAAPIComponent.BaseDAAPIComponent"
}

### gui.Scaleform.framework.entities.BaseDAAPIComponent.BaseDAAPIComponent.componentsSnapshot

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.Scaleform.framework.entities.BaseDAAPIComponent.BaseDAAPIComponent"
}

### gui.Scaleform.framework.entities.BaseDAAPIComponent.BaseDAAPIComponent.getActive

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.framework.entities.BaseDAAPIComponent.BaseDAAPIComponent"
}

### gui.Scaleform.framework.entities.BaseDAAPIComponent.BaseDAAPIComponent.getAlias

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.framework.entities.BaseDAAPIComponent.BaseDAAPIComponent"
}

### gui.Scaleform.framework.entities.BaseDAAPIComponent.BaseDAAPIComponent.getComponent

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, alias)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.framework.entities.BaseDAAPIComponent.BaseDAAPIComponent"
}

### gui.Scaleform.framework.entities.BaseDAAPIComponent.BaseDAAPIComponent.isFlashComponentRegistered

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, alias)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.framework.entities.BaseDAAPIComponent.BaseDAAPIComponent"
}

### gui.Scaleform.framework.entities.BaseDAAPIComponent.BaseDAAPIComponent.registerFlashComponent

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, component, alias, *args)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.framework.entities.BaseDAAPIComponent.BaseDAAPIComponent"
}

### gui.Scaleform.framework.entities.BaseDAAPIComponent.BaseDAAPIComponent.reloadComponents

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.framework.entities.BaseDAAPIComponent.BaseDAAPIComponent"
}

### gui.Scaleform.framework.entities.BaseDAAPIComponent.BaseDAAPIComponent.setActive

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, isActive)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.framework.entities.BaseDAAPIComponent.BaseDAAPIComponent"
}

### gui.Scaleform.framework.entities.BaseDAAPIComponent.BaseDAAPIComponent.setAlias

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, alias)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.framework.entities.BaseDAAPIComponent.BaseDAAPIComponent"
}

### gui.Scaleform.framework.entities.BaseDAAPIComponent.BaseDAAPIComponent.unregisterFlashComponent

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, alias)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.framework.entities.BaseDAAPIComponent.BaseDAAPIComponent"
}

### gui.Scaleform.framework.entities.BaseDAAPIComponent.BaseDAAPIComponentMeta

- Type: class
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "attribute_count": 8, 
  "attribute_names": [
    "as_disposeS", 
    "as_populateS", 
    "getAlias", 
    "isFlashComponentRegistered", 
    "registerFlashComponent", 
    "unregisterFlashComponent"
  ], 
  "bases": [
    "gui.Scaleform.framework.entities.BaseDAAPIModule.BaseDAAPIModule"
  ]
}

### gui.Scaleform.framework.entities.BaseDAAPIComponent.BaseDAAPIComponentMeta.as_disposeS

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.framework.entities.BaseDAAPIComponent.BaseDAAPIComponentMeta"
}

### gui.Scaleform.framework.entities.BaseDAAPIComponent.BaseDAAPIComponentMeta.as_populateS

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.framework.entities.BaseDAAPIComponent.BaseDAAPIComponentMeta"
}

### gui.Scaleform.framework.entities.BaseDAAPIComponent.BaseDAAPIComponentMeta.getAlias

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.framework.entities.BaseDAAPIComponent.BaseDAAPIComponentMeta"
}

### gui.Scaleform.framework.entities.BaseDAAPIComponent.BaseDAAPIComponentMeta.isFlashComponentRegistered

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, alias)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.framework.entities.BaseDAAPIComponent.BaseDAAPIComponentMeta"
}

### gui.Scaleform.framework.entities.BaseDAAPIComponent.BaseDAAPIComponentMeta.registerFlashComponent

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, component, alias)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.framework.entities.BaseDAAPIComponent.BaseDAAPIComponentMeta"
}

### gui.Scaleform.framework.entities.BaseDAAPIComponent.BaseDAAPIComponentMeta.unregisterFlashComponent

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, alias)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.framework.entities.BaseDAAPIComponent.BaseDAAPIComponentMeta"
}

### gui.Scaleform.framework.entities.BaseDAAPIComponent.BaseDAAPIModule

- Type: class
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "attribute_count": 11, 
  "attribute_names": [
    "_destroy", 
    "_getPyReloading", 
    "_populate", 
    "_printOverrideError", 
    "app", 
    "setEnvironment", 
    "setFlashObject", 
    "setPyReloading"
  ], 
  "bases": [
    "gui.Scaleform.framework.entities.abstract.BaseDAAPIModuleMeta.BaseDAAPIModuleMeta"
  ]
}

### gui.Scaleform.framework.entities.BaseDAAPIComponent.BaseDAAPIModule._destroy

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.framework.entities.BaseDAAPIComponent.BaseDAAPIModule"
}

### gui.Scaleform.framework.entities.BaseDAAPIComponent.BaseDAAPIModule._getPyReloading

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.framework.entities.BaseDAAPIComponent.BaseDAAPIModule"
}

### gui.Scaleform.framework.entities.BaseDAAPIComponent.BaseDAAPIModule._populate

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.framework.entities.BaseDAAPIComponent.BaseDAAPIModule"
}

### gui.Scaleform.framework.entities.BaseDAAPIComponent.BaseDAAPIModule._printOverrideError

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, methodName)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.framework.entities.BaseDAAPIComponent.BaseDAAPIModule"
}

### gui.Scaleform.framework.entities.BaseDAAPIComponent.BaseDAAPIModule.app

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.Scaleform.framework.entities.BaseDAAPIComponent.BaseDAAPIModule"
}

### gui.Scaleform.framework.entities.BaseDAAPIComponent.BaseDAAPIModule.setEnvironment

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, app)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.framework.entities.BaseDAAPIComponent.BaseDAAPIModule"
}

### gui.Scaleform.framework.entities.BaseDAAPIComponent.BaseDAAPIModule.setFlashObject

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.framework.entities.BaseDAAPIComponent.BaseDAAPIModule"
}

### gui.Scaleform.framework.entities.BaseDAAPIComponent.BaseDAAPIModule.setPyReloading

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, flag)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.framework.entities.BaseDAAPIComponent.BaseDAAPIModule"
}

### gui.Scaleform.framework.entities.BaseDAAPIComponent.EVENT_BUS_SCOPE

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

### gui.Scaleform.framework.entities.BaseDAAPIComponent.IGuiLoader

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

### gui.Scaleform.framework.entities.BaseDAAPIComponent.IGuiLoader.entitiesFactory

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.Scaleform.framework.entities.BaseDAAPIComponent.IGuiLoader"
}

### gui.Scaleform.framework.entities.BaseDAAPIComponent.IGuiLoader.fini

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.framework.entities.BaseDAAPIComponent.IGuiLoader"
}

### gui.Scaleform.framework.entities.BaseDAAPIComponent.IGuiLoader.formatters

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.Scaleform.framework.entities.BaseDAAPIComponent.IGuiLoader"
}

### gui.Scaleform.framework.entities.BaseDAAPIComponent.IGuiLoader.init

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.framework.entities.BaseDAAPIComponent.IGuiLoader"
}

### gui.Scaleform.framework.entities.BaseDAAPIComponent.IGuiLoader.layoutManager

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.Scaleform.framework.entities.BaseDAAPIComponent.IGuiLoader"
}

### gui.Scaleform.framework.entities.BaseDAAPIComponent.IGuiLoader.resourceManager

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.Scaleform.framework.entities.BaseDAAPIComponent.IGuiLoader"
}

### gui.Scaleform.framework.entities.BaseDAAPIComponent.IGuiLoader.scale

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.Scaleform.framework.entities.BaseDAAPIComponent.IGuiLoader"
}

### gui.Scaleform.framework.entities.BaseDAAPIComponent.IGuiLoader.systemLocale

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.Scaleform.framework.entities.BaseDAAPIComponent.IGuiLoader"
}

### gui.Scaleform.framework.entities.BaseDAAPIComponent.IGuiLoader.tutorial

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.Scaleform.framework.entities.BaseDAAPIComponent.IGuiLoader"
}

### gui.Scaleform.framework.entities.BaseDAAPIComponent.IGuiLoader.uiLogger

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.Scaleform.framework.entities.BaseDAAPIComponent.IGuiLoader"
}

### gui.Scaleform.framework.entities.BaseDAAPIComponent.IGuiLoader.windowsManager

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.Scaleform.framework.entities.BaseDAAPIComponent.IGuiLoader"
}

### gui.Scaleform.framework.entities.BaseDAAPIComponent._logger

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

### gui.Scaleform.framework.entities.BaseDAAPIComponent._registerReloadedComponent

- Type: function
- Evidence Levels: CONFIRMED
- Signature: (viewPy, componentsSnapshot)

**Attributes and Metadata (JSON):**

{
  "callable": true
}

### gui.Scaleform.framework.entities.BaseDAAPIComponent.viewitems

- Type: function
- Evidence Levels: CONFIRMED
- Signature: (obj, **kwargs)

**Attributes and Metadata (JSON):**

{
  "callable": true
}

### gui.Scaleform.framework.entities.BaseDAAPIComponent.viewvalues

- Type: function
- Evidence Levels: CONFIRMED
- Signature: (obj, **kwargs)

**Attributes and Metadata (JSON):**

{
  "callable": true
}

## Relationships

- gui.Scaleform.framework.entities.BaseDAAPIComponent.BaseDAAPIComponentMeta - **INHERITS** -> gui.Scaleform.framework.entities.BaseDAAPIModule.BaseDAAPIModule (Runtime class __bases__)
- gui.Scaleform.framework.entities.BaseDAAPIComponent.BaseDAAPIComponentMeta - **DECLARES_METHOD** -> gui.Scaleform.framework.entities.BaseDAAPIComponent.BaseDAAPIComponentMeta.getAlias (Runtime class dictionary)
- gui.Scaleform.framework.entities.BaseDAAPIComponent.BaseDAAPIComponentMeta - **DECLARES_METHOD** -> gui.Scaleform.framework.entities.BaseDAAPIComponent.BaseDAAPIComponentMeta.as_populateS (Runtime class dictionary)
- gui.Scaleform.framework.entities.BaseDAAPIComponent.BaseDAAPIComponentMeta - **DECLARES_METHOD** -> gui.Scaleform.framework.entities.BaseDAAPIComponent.BaseDAAPIComponentMeta.isFlashComponentRegistered (Runtime class dictionary)
- gui.Scaleform.framework.entities.BaseDAAPIComponent.BaseDAAPIComponentMeta - **DECLARES_METHOD** -> gui.Scaleform.framework.entities.BaseDAAPIComponent.BaseDAAPIComponentMeta.registerFlashComponent (Runtime class dictionary)
- gui.Scaleform.framework.entities.BaseDAAPIComponent.BaseDAAPIComponentMeta - **DECLARES_METHOD** -> gui.Scaleform.framework.entities.BaseDAAPIComponent.BaseDAAPIComponentMeta.as_disposeS (Runtime class dictionary)
- gui.Scaleform.framework.entities.BaseDAAPIComponent.BaseDAAPIComponentMeta - **DECLARES_METHOD** -> gui.Scaleform.framework.entities.BaseDAAPIComponent.BaseDAAPIComponentMeta.unregisterFlashComponent (Runtime class dictionary)
- gui.Scaleform.framework.entities.BaseDAAPIComponent - **IMPORTS** -> logging (Runtime module namespace reference)
- gui.Scaleform.framework.entities.BaseDAAPIComponent.BaseDAAPIModule - **INHERITS** -> gui.Scaleform.framework.entities.abstract.BaseDAAPIModuleMeta.BaseDAAPIModuleMeta (Runtime class __bases__)
- gui.Scaleform.framework.entities.BaseDAAPIComponent.BaseDAAPIModule - **DECLARES_METHOD** -> gui.Scaleform.framework.entities.BaseDAAPIComponent.BaseDAAPIModule._printOverrideError (Runtime class dictionary)
- gui.Scaleform.framework.entities.BaseDAAPIComponent.BaseDAAPIModule - **DECLARES_METHOD** -> gui.Scaleform.framework.entities.BaseDAAPIComponent.BaseDAAPIModule.setPyReloading (Runtime class dictionary)
- gui.Scaleform.framework.entities.BaseDAAPIComponent.BaseDAAPIModule - **DECLARES_METHOD** -> gui.Scaleform.framework.entities.BaseDAAPIComponent.BaseDAAPIModule._getPyReloading (Runtime class dictionary)
- gui.Scaleform.framework.entities.BaseDAAPIComponent.BaseDAAPIModule - **DECLARES_METHOD** -> gui.Scaleform.framework.entities.BaseDAAPIComponent.BaseDAAPIModule._populate (Runtime class dictionary)
- gui.Scaleform.framework.entities.BaseDAAPIComponent.BaseDAAPIModule - **DECLARES_METHOD** -> gui.Scaleform.framework.entities.BaseDAAPIComponent.BaseDAAPIModule.setEnvironment (Runtime class dictionary)
- gui.Scaleform.framework.entities.BaseDAAPIComponent.BaseDAAPIModule - **DECLARES_METHOD** -> gui.Scaleform.framework.entities.BaseDAAPIComponent.BaseDAAPIModule._destroy (Runtime class dictionary)
- gui.Scaleform.framework.entities.BaseDAAPIComponent.BaseDAAPIModule - **DECLARES_PROPERTY** -> gui.Scaleform.framework.entities.BaseDAAPIComponent.BaseDAAPIModule.app (Runtime property descriptor)
- gui.Scaleform.framework.entities.BaseDAAPIComponent.BaseDAAPIModule - **DECLARES_METHOD** -> gui.Scaleform.framework.entities.BaseDAAPIComponent.BaseDAAPIModule.setFlashObject (Runtime class dictionary)
- gui.Scaleform.framework.entities.BaseDAAPIComponent.BaseDAAPIComponent - **INHERITS** -> gui.Scaleform.framework.entities.abstract.BaseDAAPIComponentMeta.BaseDAAPIComponentMeta (Runtime class __bases__)
- gui.Scaleform.framework.entities.BaseDAAPIComponent.BaseDAAPIComponent - **DECLARES_METHOD** -> gui.Scaleform.framework.entities.BaseDAAPIComponent.BaseDAAPIComponent._BaseDAAPIComponent__fireRegisteringEvent (Runtime class dictionary)
- gui.Scaleform.framework.entities.BaseDAAPIComponent.BaseDAAPIComponent - **DECLARES_METHOD** -> gui.Scaleform.framework.entities.BaseDAAPIComponent.BaseDAAPIComponent.registerFlashComponent (Runtime class dictionary)
- gui.Scaleform.framework.entities.BaseDAAPIComponent.BaseDAAPIComponent - **DECLARES_METHOD** -> gui.Scaleform.framework.entities.BaseDAAPIComponent.BaseDAAPIComponent.unregisterFlashComponent (Runtime class dictionary)
- gui.Scaleform.framework.entities.BaseDAAPIComponent.BaseDAAPIComponent - **DECLARES_METHOD** -> gui.Scaleform.framework.entities.BaseDAAPIComponent.BaseDAAPIComponent.getAlias (Runtime class dictionary)
- gui.Scaleform.framework.entities.BaseDAAPIComponent.BaseDAAPIComponent - **DECLARES_METHOD** -> gui.Scaleform.framework.entities.BaseDAAPIComponent.BaseDAAPIComponent._dispose (Runtime class dictionary)
- gui.Scaleform.framework.entities.BaseDAAPIComponent.BaseDAAPIComponent - **DECLARES_METHOD** -> gui.Scaleform.framework.entities.BaseDAAPIComponent.BaseDAAPIComponent.reloadComponents (Runtime class dictionary)
- gui.Scaleform.framework.entities.BaseDAAPIComponent.BaseDAAPIComponent - **DECLARES_METHOD** -> gui.Scaleform.framework.entities.BaseDAAPIComponent.BaseDAAPIComponent._BaseDAAPIComponent__unregisterPythonComponent (Runtime class dictionary)
- gui.Scaleform.framework.entities.BaseDAAPIComponent.BaseDAAPIComponent - **DECLARES_METHOD** -> gui.Scaleform.framework.entities.BaseDAAPIComponent.BaseDAAPIComponent._disposeWithReloading (Runtime class dictionary)
- gui.Scaleform.framework.entities.BaseDAAPIComponent.BaseDAAPIComponent - **DECLARES_METHOD** -> gui.Scaleform.framework.entities.BaseDAAPIComponent.BaseDAAPIComponent.setAlias (Runtime class dictionary)
- gui.Scaleform.framework.entities.BaseDAAPIComponent.BaseDAAPIComponent - **DECLARES_METHOD** -> gui.Scaleform.framework.entities.BaseDAAPIComponent.BaseDAAPIComponent._onUnregisterFlashComponent (Runtime class dictionary)
- gui.Scaleform.framework.entities.BaseDAAPIComponent.BaseDAAPIComponent - **DECLARES_METHOD** -> gui.Scaleform.framework.entities.BaseDAAPIComponent.BaseDAAPIComponent._BaseDAAPIComponent__destroyPythonComponents (Runtime class dictionary)
- gui.Scaleform.framework.entities.BaseDAAPIComponent.BaseDAAPIComponent - **DECLARES_METHOD** -> gui.Scaleform.framework.entities.BaseDAAPIComponent.BaseDAAPIComponent.getActive (Runtime class dictionary)
- gui.Scaleform.framework.entities.BaseDAAPIComponent.BaseDAAPIComponent - **DECLARES_METHOD** -> gui.Scaleform.framework.entities.BaseDAAPIComponent.BaseDAAPIComponent._onRegisterFlashComponent (Runtime class dictionary)
- gui.Scaleform.framework.entities.BaseDAAPIComponent.BaseDAAPIComponent - **DECLARES_PROPERTY** -> gui.Scaleform.framework.entities.BaseDAAPIComponent.BaseDAAPIComponent.componentsSnapshot (Runtime property descriptor)
- gui.Scaleform.framework.entities.BaseDAAPIComponent.BaseDAAPIComponent - **DECLARES_METHOD** -> gui.Scaleform.framework.entities.BaseDAAPIComponent.BaseDAAPIComponent._invalidate (Runtime class dictionary)
- gui.Scaleform.framework.entities.BaseDAAPIComponent.BaseDAAPIComponent - **DECLARES_METHOD** -> gui.Scaleform.framework.entities.BaseDAAPIComponent.BaseDAAPIComponent.getComponent (Runtime class dictionary)
- gui.Scaleform.framework.entities.BaseDAAPIComponent.BaseDAAPIComponent - **DECLARES_PROPERTY** -> gui.Scaleform.framework.entities.BaseDAAPIComponent.BaseDAAPIComponent.components (Runtime property descriptor)
- gui.Scaleform.framework.entities.BaseDAAPIComponent.BaseDAAPIComponent - **DECLARES_METHOD** -> gui.Scaleform.framework.entities.BaseDAAPIComponent.BaseDAAPIComponent.setActive (Runtime class dictionary)
- gui.Scaleform.framework.entities.BaseDAAPIComponent.BaseDAAPIComponent - **DECLARES_METHOD** -> gui.Scaleform.framework.entities.BaseDAAPIComponent.BaseDAAPIComponent.isFlashComponentRegistered (Runtime class dictionary)
- gui.Scaleform.framework.entities.BaseDAAPIComponent - **EXPOSES_RUNTIME_INSTANCE** -> BWLogging.BWLogger (Instance found in module global namespace)
- gui.Scaleform.framework.entities.BaseDAAPIComponent - **IMPORTS** -> helpers.dependency (Runtime module namespace reference)
- gui.Scaleform.framework.entities.BaseDAAPIComponent - **IMPORTS** -> gui.shared.events (Runtime module namespace reference)
- gui.Scaleform.framework.entities.BaseDAAPIComponent.IGuiLoader - **INHERITS** -> __builtin__.object (Runtime class __bases__)
- gui.Scaleform.framework.entities.BaseDAAPIComponent.IGuiLoader - **DECLARES_PROPERTY** -> gui.Scaleform.framework.entities.BaseDAAPIComponent.IGuiLoader.entitiesFactory (Runtime property descriptor)
- gui.Scaleform.framework.entities.BaseDAAPIComponent.IGuiLoader - **DECLARES_PROPERTY** -> gui.Scaleform.framework.entities.BaseDAAPIComponent.IGuiLoader.scale (Runtime property descriptor)
- gui.Scaleform.framework.entities.BaseDAAPIComponent.IGuiLoader - **DECLARES_PROPERTY** -> gui.Scaleform.framework.entities.BaseDAAPIComponent.IGuiLoader.resourceManager (Runtime property descriptor)
- gui.Scaleform.framework.entities.BaseDAAPIComponent.IGuiLoader - **DECLARES_PROPERTY** -> gui.Scaleform.framework.entities.BaseDAAPIComponent.IGuiLoader.uiLogger (Runtime property descriptor)
- gui.Scaleform.framework.entities.BaseDAAPIComponent.IGuiLoader - **DECLARES_PROPERTY** -> gui.Scaleform.framework.entities.BaseDAAPIComponent.IGuiLoader.formatters (Runtime property descriptor)
- gui.Scaleform.framework.entities.BaseDAAPIComponent.IGuiLoader - **DECLARES_METHOD** -> gui.Scaleform.framework.entities.BaseDAAPIComponent.IGuiLoader.fini (Runtime class dictionary)
- gui.Scaleform.framework.entities.BaseDAAPIComponent.IGuiLoader - **DECLARES_METHOD** -> gui.Scaleform.framework.entities.BaseDAAPIComponent.IGuiLoader.init (Runtime class dictionary)
- gui.Scaleform.framework.entities.BaseDAAPIComponent.IGuiLoader - **DECLARES_PROPERTY** -> gui.Scaleform.framework.entities.BaseDAAPIComponent.IGuiLoader.layoutManager (Runtime property descriptor)
- gui.Scaleform.framework.entities.BaseDAAPIComponent.IGuiLoader - **DECLARES_PROPERTY** -> gui.Scaleform.framework.entities.BaseDAAPIComponent.IGuiLoader.windowsManager (Runtime property descriptor)
- gui.Scaleform.framework.entities.BaseDAAPIComponent.IGuiLoader - **DECLARES_PROPERTY** -> gui.Scaleform.framework.entities.BaseDAAPIComponent.IGuiLoader.systemLocale (Runtime property descriptor)
- gui.Scaleform.framework.entities.BaseDAAPIComponent.IGuiLoader - **DECLARES_PROPERTY** -> gui.Scaleform.framework.entities.BaseDAAPIComponent.IGuiLoader.tutorial (Runtime property descriptor)
- gui.Scaleform.framework.entities.BaseDAAPIComponent.EVENT_BUS_SCOPE - **INHERITS** -> __builtin__.object (Runtime class __bases__)