# gui.impl.gui_factories

- **Source:** REPL
- **Source Status:** CONFIRMED
- **Topic:** User Interface
- **Identifier:** REPL://module/gui.impl.gui_factories
- **Objects:** 138
- **Updated:** 2026-12-02 11:10:19

## Objects

### gui.impl.gui_factories

- Type: module
- Evidence Levels: CONFIRMED

**Representation:**

scripts/client/gui/impl/gui_factories.pyc

**Attributes and Metadata (JSON):**

{
  "attribute_count": 25, 
  "attribute_names": [
    "BaseDAAPIComponent", 
    "BaseDAAPIModule", 
    "BaseGuiEntityFactory", 
    "DAAPIModuleFactory", 
    "GuiEntitiesFactories", 
    "IS_DEVELOPMENT", 
    "LOG_CURRENT_EXCEPTION", 
    "LOG_ERROR", 
    "LoadViewEvent", 
    "SoftException", 
    "View", 
    "ViewComponent", 
    "ViewFactory", 
    "WindowLayer", 
    "WulfPackageLayoutAdapter", 
    "_getDefaultFactories", 
    "absolute_import", 
    "getargspec", 
    "typing"
  ]
}

**Additional Topics:** Equipment and Consumables

### gui.impl.gui_factories.BaseDAAPIComponent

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

**Additional Topics:** Entities and Components, Equipment and Consumables

### gui.impl.gui_factories.BaseDAAPIComponent._BaseDAAPIComponent__destroyPythonComponents

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.gui_factories.BaseDAAPIComponent"
}

**Additional Topics:** Damage and Destruction, Entities and Components, Equipment and Consumables

### gui.impl.gui_factories.BaseDAAPIComponent._BaseDAAPIComponent__fireRegisteringEvent

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, event, componentPy, alias)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.gui_factories.BaseDAAPIComponent"
}

**Additional Topics:** Entities and Components, Equipment and Consumables, Events and Handlers

### gui.impl.gui_factories.BaseDAAPIComponent._BaseDAAPIComponent__unregisterPythonComponent

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, alias, viewPy)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.gui_factories.BaseDAAPIComponent"
}

**Additional Topics:** Entities and Components, Equipment and Consumables

### gui.impl.gui_factories.BaseDAAPIComponent._dispose

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.gui_factories.BaseDAAPIComponent"
}

**Additional Topics:** Entities and Components, Equipment and Consumables

### gui.impl.gui_factories.BaseDAAPIComponent._disposeWithReloading

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.gui_factories.BaseDAAPIComponent"
}

**Additional Topics:** Entities and Components, Equipment and Consumables

### gui.impl.gui_factories.BaseDAAPIComponent._invalidate

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, *args, **kwargs)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.gui_factories.BaseDAAPIComponent"
}

**Additional Topics:** Entities and Components, Equipment and Consumables, Security and Validation

### gui.impl.gui_factories.BaseDAAPIComponent._onRegisterFlashComponent

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, viewPy, alias)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.gui_factories.BaseDAAPIComponent"
}

### gui.impl.gui_factories.BaseDAAPIComponent._onUnregisterFlashComponent

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, viewPy, alias)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.gui_factories.BaseDAAPIComponent"
}

### gui.impl.gui_factories.BaseDAAPIComponent.components

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.impl.gui_factories.BaseDAAPIComponent"
}

**Additional Topics:** Entities and Components, Equipment and Consumables

### gui.impl.gui_factories.BaseDAAPIComponent.componentsSnapshot

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.impl.gui_factories.BaseDAAPIComponent"
}

**Additional Topics:** Entities and Components, Equipment and Consumables

### gui.impl.gui_factories.BaseDAAPIComponent.getActive

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.gui_factories.BaseDAAPIComponent"
}

**Additional Topics:** Entities and Components, Equipment and Consumables

### gui.impl.gui_factories.BaseDAAPIComponent.getAlias

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.gui_factories.BaseDAAPIComponent"
}

**Additional Topics:** Entities and Components, Equipment and Consumables

### gui.impl.gui_factories.BaseDAAPIComponent.getComponent

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, alias)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.gui_factories.BaseDAAPIComponent"
}

**Additional Topics:** Entities and Components, Equipment and Consumables

### gui.impl.gui_factories.BaseDAAPIComponent.isFlashComponentRegistered

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, alias)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.gui_factories.BaseDAAPIComponent"
}

### gui.impl.gui_factories.BaseDAAPIComponent.registerFlashComponent

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, component, alias, *args)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.gui_factories.BaseDAAPIComponent"
}

### gui.impl.gui_factories.BaseDAAPIComponent.reloadComponents

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.gui_factories.BaseDAAPIComponent"
}

**Additional Topics:** Entities and Components, Equipment and Consumables

### gui.impl.gui_factories.BaseDAAPIComponent.setActive

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, isActive)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.gui_factories.BaseDAAPIComponent"
}

**Additional Topics:** Entities and Components, Equipment and Consumables

### gui.impl.gui_factories.BaseDAAPIComponent.setAlias

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, alias)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.gui_factories.BaseDAAPIComponent"
}

**Additional Topics:** Entities and Components, Equipment and Consumables

### gui.impl.gui_factories.BaseDAAPIComponent.unregisterFlashComponent

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, alias)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.gui_factories.BaseDAAPIComponent"
}

### gui.impl.gui_factories.BaseDAAPIModule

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

**Additional Topics:** Equipment and Consumables

### gui.impl.gui_factories.BaseDAAPIModule._destroy

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.gui_factories.BaseDAAPIModule"
}

**Additional Topics:** Damage and Destruction, Equipment and Consumables

### gui.impl.gui_factories.BaseDAAPIModule._getPyReloading

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.gui_factories.BaseDAAPIModule"
}

**Additional Topics:** Equipment and Consumables

### gui.impl.gui_factories.BaseDAAPIModule._populate

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.gui_factories.BaseDAAPIModule"
}

**Additional Topics:** Equipment and Consumables

### gui.impl.gui_factories.BaseDAAPIModule._printOverrideError

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, methodName)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.gui_factories.BaseDAAPIModule"
}

**Additional Topics:** Equipment and Consumables

### gui.impl.gui_factories.BaseDAAPIModule.app

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.impl.gui_factories.BaseDAAPIModule"
}

**Additional Topics:** Equipment and Consumables

### gui.impl.gui_factories.BaseDAAPIModule.setEnvironment

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, app)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.gui_factories.BaseDAAPIModule"
}

**Additional Topics:** Equipment and Consumables, Maps and Environment

### gui.impl.gui_factories.BaseDAAPIModule.setFlashObject

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.gui_factories.BaseDAAPIModule"
}

**Additional Topics:** Equipment and Consumables

### gui.impl.gui_factories.BaseDAAPIModule.setPyReloading

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, flag)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.gui_factories.BaseDAAPIModule"
}

**Additional Topics:** Equipment and Consumables

### gui.impl.gui_factories.BaseGuiEntityFactory

- Type: class
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "attribute_count": 9, 
  "attribute_names": [
    "create", 
    "getManagedLayers", 
    "initialize", 
    "validate"
  ], 
  "bases": [
    "__builtin__.object"
  ]
}

**Additional Topics:** BigWorld Engine, Entities and Components, Equipment and Consumables

### gui.impl.gui_factories.BaseGuiEntityFactory.create

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, settings, *args, **kwargs)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.gui_factories.BaseGuiEntityFactory"
}

**Additional Topics:** BigWorld Engine, Entities and Components, Equipment and Consumables

### gui.impl.gui_factories.BaseGuiEntityFactory.getManagedLayers

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.gui_factories.BaseGuiEntityFactory"
}

**Additional Topics:** BigWorld Engine, Entities and Components, Equipment and Consumables

### gui.impl.gui_factories.BaseGuiEntityFactory.initialize

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.gui_factories.BaseGuiEntityFactory"
}

**Additional Topics:** BigWorld Engine, Entities and Components, Equipment and Consumables

### gui.impl.gui_factories.BaseGuiEntityFactory.validate

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, settings)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.gui_factories.BaseGuiEntityFactory"
}

**Additional Topics:** BigWorld Engine, Entities and Components, Equipment and Consumables, Security and Validation

### gui.impl.gui_factories.DAAPIModuleFactory

- Type: class
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "attribute_count": 5, 
  "attribute_names": [
    "create", 
    "initialize", 
    "validate"
  ], 
  "bases": [
    "gui.impl.gui_factories.BaseGuiEntityFactory"
  ]
}

**Additional Topics:** Equipment and Consumables

### gui.impl.gui_factories.DAAPIModuleFactory.create

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, settings, *args, **kwargs)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.gui_factories.DAAPIModuleFactory"
}

**Additional Topics:** Equipment and Consumables

### gui.impl.gui_factories.DAAPIModuleFactory.initialize

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.gui_factories.DAAPIModuleFactory"
}

**Additional Topics:** Equipment and Consumables

### gui.impl.gui_factories.DAAPIModuleFactory.validate

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, settings)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.gui_factories.DAAPIModuleFactory"
}

**Additional Topics:** Equipment and Consumables, Security and Validation

### gui.impl.gui_factories.GuiEntitiesFactories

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

**Additional Topics:** Equipment and Consumables

### gui.impl.gui_factories.GuiEntitiesFactories.addSettings

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, settings)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.gui_factories.GuiEntitiesFactories"
}

**Additional Topics:** Equipment and Consumables, Resources and Configuration, XML and Game Configuration

### gui.impl.gui_factories.GuiEntitiesFactories.clearSettings

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, aliases)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.gui_factories.GuiEntitiesFactories"
}

**Additional Topics:** Equipment and Consumables, Resources and Configuration, XML and Game Configuration

### gui.impl.gui_factories.GuiEntitiesFactories.factory

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, alias, *args, **kwargs)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.gui_factories.GuiEntitiesFactories"
}

**Additional Topics:** Equipment and Consumables

### gui.impl.gui_factories.GuiEntitiesFactories.getAliasByEvent

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, eventType)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.gui_factories.GuiEntitiesFactories"
}

**Additional Topics:** Equipment and Consumables, Events and Handlers

### gui.impl.gui_factories.GuiEntitiesFactories.getSettings

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, alias)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.gui_factories.GuiEntitiesFactories"
}

**Additional Topics:** Equipment and Consumables, Resources and Configuration, XML and Game Configuration

### gui.impl.gui_factories.GuiEntitiesFactories.initSettings

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, settingsList)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.gui_factories.GuiEntitiesFactories"
}

**Additional Topics:** Equipment and Consumables, Resources and Configuration, XML and Game Configuration

### gui.impl.gui_factories.GuiEntitiesFactories.initialize

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.gui_factories.GuiEntitiesFactories"
}

**Additional Topics:** Equipment and Consumables

### gui.impl.gui_factories.GuiEntitiesFactories.makeShowPopoverEvent

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.gui_factories.GuiEntitiesFactories"
}

**Additional Topics:** Equipment and Consumables, Events and Handlers

### gui.impl.gui_factories.GuiEntitiesFactories.removeSettings

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, alias)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.gui_factories.GuiEntitiesFactories"
}

**Additional Topics:** Equipment and Consumables, Resources and Configuration, XML and Game Configuration

### gui.impl.gui_factories.IS_DEVELOPMENT

- Type: constant
- Evidence Levels: CONFIRMED

**Representation:**

False

**Attributes and Metadata (JSON):**

{
  "value_type": "__builtin__.bool"
}

**Additional Topics:** Equipment and Consumables

### gui.impl.gui_factories.LOG_CURRENT_EXCEPTION

- Type: function
- Evidence Levels: CONFIRMED
- Signature: (tags=())

**Attributes and Metadata (JSON):**

{
  "callable": true
}

**Additional Topics:** Equipment and Consumables, Logging and Diagnostics

### gui.impl.gui_factories.LOG_ERROR

- Type: function
- Evidence Levels: CONFIRMED
- Signature: (msg, *kargs, **kwargs)

**Attributes and Metadata (JSON):**

{
  "callable": true
}

**Additional Topics:** Equipment and Consumables

### gui.impl.gui_factories.LoadViewEvent

- Type: class
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "attribute_count": 4, 
  "attribute_names": [], 
  "bases": [
    "gui.shared.events._ViewEvent"
  ]
}

**Additional Topics:** Equipment and Consumables, Events and Handlers

### gui.impl.gui_factories.SoftException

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

**Additional Topics:** Equipment and Consumables, Logging and Diagnostics

### gui.impl.gui_factories.View

- Type: class
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "attribute_count": 31, 
  "attribute_names": [
    "_COMMON_SOUND_SPACE", 
    "_View__tutorialLoader", 
    "_destroy", 
    "_populate", 
    "alias", 
    "canBeClosed", 
    "getCurrentScope", 
    "getParentWindow", 
    "getSubContainersSettings", 
    "getUniqueName", 
    "initSoundManager", 
    "isViewModal", 
    "isVisible", 
    "key", 
    "layer", 
    "onFocusIn", 
    "setCurrentScope", 
    "setParentWindow", 
    "setSettings", 
    "setUniqueName", 
    "settings", 
    "setupContextHints", 
    "soundManager", 
    "uiImpl", 
    "uniqueName", 
    "viewScope"
  ], 
  "bases": [
    "gui.Scaleform.framework.entities.abstract.AbstractViewMeta.AbstractViewMeta", 
    "gui.Scaleform.framework.entities.view_interface.ViewInterface"
  ]
}

**Additional Topics:** Equipment and Consumables

### gui.impl.gui_factories.View._destroy

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.gui_factories.View"
}

**Additional Topics:** Damage and Destruction, Equipment and Consumables

### gui.impl.gui_factories.View._populate

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.gui_factories.View"
}

**Additional Topics:** Equipment and Consumables

### gui.impl.gui_factories.View.alias

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.impl.gui_factories.View"
}

**Additional Topics:** Equipment and Consumables

### gui.impl.gui_factories.View.canBeClosed

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.gui_factories.View"
}

**Additional Topics:** Equipment and Consumables

### gui.impl.gui_factories.View.getCurrentScope

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.gui_factories.View"
}

**Additional Topics:** Equipment and Consumables

### gui.impl.gui_factories.View.getParentWindow

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.gui_factories.View"
}

### gui.impl.gui_factories.View.getSubContainersSettings

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.gui_factories.View"
}

**Additional Topics:** Equipment and Consumables, Resources and Configuration, XML and Game Configuration

### gui.impl.gui_factories.View.getUniqueName

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.gui_factories.View"
}

**Additional Topics:** Equipment and Consumables

### gui.impl.gui_factories.View.initSoundManager

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, soundSpace)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.gui_factories.View"
}

**Additional Topics:** Sound and Audio, Equipment and Consumables

### gui.impl.gui_factories.View.isViewModal

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.gui_factories.View"
}

**Additional Topics:** Equipment and Consumables

### gui.impl.gui_factories.View.isVisible

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.gui_factories.View"
}

**Additional Topics:** Equipment and Consumables

### gui.impl.gui_factories.View.key

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.impl.gui_factories.View"
}

**Additional Topics:** Equipment and Consumables

### gui.impl.gui_factories.View.layer

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.impl.gui_factories.View"
}

**Additional Topics:** Equipment and Consumables

### gui.impl.gui_factories.View.onFocusIn

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, alias)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.gui_factories.View"
}

**Additional Topics:** Equipment and Consumables

### gui.impl.gui_factories.View.setCurrentScope

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, scope)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.gui_factories.View"
}

**Additional Topics:** Equipment and Consumables

### gui.impl.gui_factories.View.setParentWindow

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, window)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.gui_factories.View"
}

### gui.impl.gui_factories.View.setSettings

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, settings)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.gui_factories.View"
}

**Additional Topics:** Equipment and Consumables, Resources and Configuration, XML and Game Configuration

### gui.impl.gui_factories.View.setUniqueName

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, name)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.gui_factories.View"
}

**Additional Topics:** Equipment and Consumables

### gui.impl.gui_factories.View.settings

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.impl.gui_factories.View"
}

**Additional Topics:** Equipment and Consumables, Resources and Configuration, XML and Game Configuration

### gui.impl.gui_factories.View.setupContextHints

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.gui_factories.View"
}

**Additional Topics:** Equipment and Consumables, Localization and Text

### gui.impl.gui_factories.View.soundManager

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.impl.gui_factories.View"
}

**Additional Topics:** Sound and Audio, Equipment and Consumables

### gui.impl.gui_factories.View.uiImpl

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.impl.gui_factories.View"
}

**Additional Topics:** Equipment and Consumables

### gui.impl.gui_factories.View.uniqueName

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.impl.gui_factories.View"
}

**Additional Topics:** Equipment and Consumables

### gui.impl.gui_factories.View.viewScope

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.impl.gui_factories.View"
}

**Additional Topics:** Equipment and Consumables

### gui.impl.gui_factories.ViewComponent

- Type: class
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "attribute_count": 30, 
  "attribute_names": [
    "_ViewComponent__constructChildFromFactory", 
    "_ViewComponent__onChildEnabledChanged", 
    "_abc_cache", 
    "_abc_negative_cache", 
    "_abc_negative_cache_version", 
    "_abc_registry", 
    "_constructChild", 
    "_finalize", 
    "_getChild", 
    "_getChildComponents", 
    "_getRoot", 
    "_initChildren", 
    "_onLoading", 
    "_prepareChild", 
    "_prepareChildren", 
    "_registerChild", 
    "_removeChildren", 
    "_setChild", 
    "_unregisterChild", 
    "dependencies", 
    "dependents", 
    "getChildByPosId", 
    "isEnabled", 
    "prepare", 
    "setEnabled"
  ], 
  "bases": [
    "gui.impl.pub.view_impl.ViewImpl"
  ]
}

### gui.impl.gui_factories.ViewComponent._ViewComponent__constructChildFromFactory

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, resId, *args, **kwargs)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.gui_factories.ViewComponent"
}

### gui.impl.gui_factories.ViewComponent._ViewComponent__onChildEnabledChanged

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, uid)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.gui_factories.ViewComponent"
}

### gui.impl.gui_factories.ViewComponent._constructChild

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.gui_factories.ViewComponent"
}

### gui.impl.gui_factories.ViewComponent._finalize

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.gui_factories.ViewComponent"
}

### gui.impl.gui_factories.ViewComponent._getChild

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, posId)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.gui_factories.ViewComponent"
}

### gui.impl.gui_factories.ViewComponent._getChildComponents

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.gui_factories.ViewComponent"
}

### gui.impl.gui_factories.ViewComponent._getRoot

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.gui_factories.ViewComponent"
}

### gui.impl.gui_factories.ViewComponent._initChildren

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.gui_factories.ViewComponent"
}

### gui.impl.gui_factories.ViewComponent._onLoading

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, *args, **kwargs)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.gui_factories.ViewComponent"
}

### gui.impl.gui_factories.ViewComponent._prepareChild

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, uid, child)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.gui_factories.ViewComponent"
}

### gui.impl.gui_factories.ViewComponent._prepareChildren

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.gui_factories.ViewComponent"
}

### gui.impl.gui_factories.ViewComponent._registerChild

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, posId, child)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.gui_factories.ViewComponent"
}

### gui.impl.gui_factories.ViewComponent._removeChildren

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.gui_factories.ViewComponent"
}

### gui.impl.gui_factories.ViewComponent._setChild

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, posId, child)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.gui_factories.ViewComponent"
}

### gui.impl.gui_factories.ViewComponent._unregisterChild

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, uid, destroy)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.gui_factories.ViewComponent"
}

### gui.impl.gui_factories.ViewComponent.dependencies

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.impl.gui_factories.ViewComponent"
}

### gui.impl.gui_factories.ViewComponent.dependents

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.impl.gui_factories.ViewComponent"
}

### gui.impl.gui_factories.ViewComponent.getChildByPosId

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, posId)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.gui_factories.ViewComponent"
}

### gui.impl.gui_factories.ViewComponent.isEnabled

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.gui_factories.ViewComponent"
}

### gui.impl.gui_factories.ViewComponent.prepare

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.gui_factories.ViewComponent"
}

### gui.impl.gui_factories.ViewComponent.setEnabled

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, value)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.gui_factories.ViewComponent"
}

### gui.impl.gui_factories.ViewFactory

- Type: class
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "attribute_count": 5, 
  "attribute_names": [
    "create", 
    "initialize", 
    "validate"
  ], 
  "bases": [
    "gui.impl.gui_factories.DAAPIModuleFactory"
  ]
}

**Additional Topics:** Equipment and Consumables

### gui.impl.gui_factories.ViewFactory.create

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, settings, *args, **kwargs)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.gui_factories.ViewFactory"
}

**Additional Topics:** Equipment and Consumables

### gui.impl.gui_factories.ViewFactory.initialize

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.gui_factories.ViewFactory"
}

**Additional Topics:** Equipment and Consumables

### gui.impl.gui_factories.ViewFactory.validate

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, settings)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.gui_factories.ViewFactory"
}

**Additional Topics:** Equipment and Consumables, Security and Validation

### gui.impl.gui_factories.WindowLayer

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

### gui.impl.gui_factories.WulfPackageLayoutAdapter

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

### gui.impl.gui_factories.WulfPackageLayoutAdapter._WulfPackageLayoutAdapter__onShowingStatusChanged

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, newStatus)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.gui_factories.WulfPackageLayoutAdapter"
}

**Additional Topics:** Equipment and Consumables, File System and Packages, Resources and Configuration

### gui.impl.gui_factories.WulfPackageLayoutAdapter._WulfPackageLayoutAdapter__onStatusChanged

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, newStatus)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.gui_factories.WulfPackageLayoutAdapter"
}

**Additional Topics:** Equipment and Consumables, File System and Packages, Resources and Configuration

### gui.impl.gui_factories.WulfPackageLayoutAdapter._WulfPackageLayoutAdapter__onViewLoaded

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.gui_factories.WulfPackageLayoutAdapter"
}

**Additional Topics:** Equipment and Consumables, File System and Packages, Resources and Configuration

### gui.impl.gui_factories.WulfPackageLayoutAdapter._WulfPackageLayoutAdapter__windowLoad

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.gui_factories.WulfPackageLayoutAdapter"
}

**Additional Topics:** Equipment and Consumables, File System and Packages, Resources and Configuration

### gui.impl.gui_factories.WulfPackageLayoutAdapter.alias

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.impl.gui_factories.WulfPackageLayoutAdapter"
}

**Additional Topics:** Equipment and Consumables, File System and Packages, Resources and Configuration

### gui.impl.gui_factories.WulfPackageLayoutAdapter.content

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.impl.gui_factories.WulfPackageLayoutAdapter"
}

**Additional Topics:** Equipment and Consumables, File System and Packages, Resources and Configuration

### gui.impl.gui_factories.WulfPackageLayoutAdapter.create

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.gui_factories.WulfPackageLayoutAdapter"
}

**Additional Topics:** Equipment and Consumables, File System and Packages, Resources and Configuration

### gui.impl.gui_factories.WulfPackageLayoutAdapter.destroy

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.gui_factories.WulfPackageLayoutAdapter"
}

**Additional Topics:** Damage and Destruction, Equipment and Consumables, File System and Packages, Resources and Configuration

### gui.impl.gui_factories.WulfPackageLayoutAdapter.getAlias

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.gui_factories.WulfPackageLayoutAdapter"
}

**Additional Topics:** Equipment and Consumables, File System and Packages, Resources and Configuration

### gui.impl.gui_factories.WulfPackageLayoutAdapter.getCurrentScope

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.gui_factories.WulfPackageLayoutAdapter"
}

**Additional Topics:** Equipment and Consumables, File System and Packages, Resources and Configuration

### gui.impl.gui_factories.WulfPackageLayoutAdapter.getParentWindow

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.gui_factories.WulfPackageLayoutAdapter"
}

**Additional Topics:** Equipment and Consumables, File System and Packages, Resources and Configuration

### gui.impl.gui_factories.WulfPackageLayoutAdapter.getSubContainersSettings

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.gui_factories.WulfPackageLayoutAdapter"
}

**Additional Topics:** Resources and Configuration, Equipment and Consumables, File System and Packages, XML and Game Configuration

### gui.impl.gui_factories.WulfPackageLayoutAdapter.initWindow

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, windowClass, *args, **kwargs)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.gui_factories.WulfPackageLayoutAdapter"
}

**Additional Topics:** Equipment and Consumables, File System and Packages, Resources and Configuration

### gui.impl.gui_factories.WulfPackageLayoutAdapter.isCreated

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.gui_factories.WulfPackageLayoutAdapter"
}

**Additional Topics:** Equipment and Consumables, File System and Packages, Resources and Configuration

### gui.impl.gui_factories.WulfPackageLayoutAdapter.isDisposed

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.gui_factories.WulfPackageLayoutAdapter"
}

**Additional Topics:** Equipment and Consumables, File System and Packages, Resources and Configuration

### gui.impl.gui_factories.WulfPackageLayoutAdapter.isViewModal

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.gui_factories.WulfPackageLayoutAdapter"
}

**Additional Topics:** Equipment and Consumables, File System and Packages, Resources and Configuration

### gui.impl.gui_factories.WulfPackageLayoutAdapter.key

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.impl.gui_factories.WulfPackageLayoutAdapter"
}

**Additional Topics:** Equipment and Consumables, File System and Packages, Resources and Configuration

### gui.impl.gui_factories.WulfPackageLayoutAdapter.layer

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.impl.gui_factories.WulfPackageLayoutAdapter"
}

**Additional Topics:** Equipment and Consumables, File System and Packages, Resources and Configuration

### gui.impl.gui_factories.WulfPackageLayoutAdapter.load

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.gui_factories.WulfPackageLayoutAdapter"
}

**Additional Topics:** Equipment and Consumables, File System and Packages, Resources and Configuration

### gui.impl.gui_factories.WulfPackageLayoutAdapter.setEnvironment

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, app)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.gui_factories.WulfPackageLayoutAdapter"
}

**Additional Topics:** Equipment and Consumables, File System and Packages, Maps and Environment, Resources and Configuration

### gui.impl.gui_factories.WulfPackageLayoutAdapter.setParentWindow

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, window)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.gui_factories.WulfPackageLayoutAdapter"
}

**Additional Topics:** Equipment and Consumables, File System and Packages, Resources and Configuration

### gui.impl.gui_factories.WulfPackageLayoutAdapter.setSettings

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, settings)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.gui_factories.WulfPackageLayoutAdapter"
}

**Additional Topics:** Resources and Configuration, Equipment and Consumables, File System and Packages, XML and Game Configuration

### gui.impl.gui_factories.WulfPackageLayoutAdapter.setUniqueName

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, name)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.gui_factories.WulfPackageLayoutAdapter"
}

**Additional Topics:** Equipment and Consumables, File System and Packages, Resources and Configuration

### gui.impl.gui_factories.WulfPackageLayoutAdapter.settings

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.impl.gui_factories.WulfPackageLayoutAdapter"
}

**Additional Topics:** Resources and Configuration, Equipment and Consumables, File System and Packages, XML and Game Configuration

### gui.impl.gui_factories.WulfPackageLayoutAdapter.shoudBeWrapped

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (cls, windowClass)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.gui_factories.WulfPackageLayoutAdapter"
}

**Additional Topics:** Equipment and Consumables, File System and Packages, Resources and Configuration

### gui.impl.gui_factories.WulfPackageLayoutAdapter.uiImpl

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.impl.gui_factories.WulfPackageLayoutAdapter"
}

**Additional Topics:** Equipment and Consumables, File System and Packages, Resources and Configuration

### gui.impl.gui_factories.WulfPackageLayoutAdapter.uniqueName

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.impl.gui_factories.WulfPackageLayoutAdapter"
}

**Additional Topics:** Equipment and Consumables, File System and Packages, Resources and Configuration

### gui.impl.gui_factories.WulfPackageLayoutAdapter.validate

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, *args, **kwargs)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.gui_factories.WulfPackageLayoutAdapter"
}

**Additional Topics:** Equipment and Consumables, File System and Packages, Resources and Configuration, Security and Validation

### gui.impl.gui_factories.WulfPackageLayoutAdapter.viewScope

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.impl.gui_factories.WulfPackageLayoutAdapter"
}

**Additional Topics:** Equipment and Consumables, File System and Packages, Resources and Configuration

### gui.impl.gui_factories._getDefaultFactories

- Type: function
- Evidence Levels: CONFIRMED
- Signature: ()

**Attributes and Metadata (JSON):**

{
  "callable": true
}

**Additional Topics:** Equipment and Consumables

### gui.impl.gui_factories.getargspec

- Type: function
- Evidence Levels: CONFIRMED
- Signature: (func)

**Attributes and Metadata (JSON):**

{
  "callable": true
}

**Additional Topics:** Equipment and Consumables

## Relationships

- gui.impl.gui_factories.ViewFactory - **INHERITS** -> gui.impl.gui_factories.DAAPIModuleFactory (Runtime class __bases__)
- gui.impl.gui_factories.ViewFactory - **DECLARES_METHOD** -> gui.impl.gui_factories.ViewFactory.initialize (Runtime class dictionary)
- gui.impl.gui_factories.ViewFactory - **DECLARES_METHOD** -> gui.impl.gui_factories.ViewFactory.validate (Runtime class dictionary)
- gui.impl.gui_factories.ViewFactory - **DECLARES_METHOD** -> gui.impl.gui_factories.ViewFactory.create (Runtime class dictionary)
- gui.impl.gui_factories.BaseDAAPIModule - **INHERITS** -> gui.Scaleform.framework.entities.abstract.BaseDAAPIModuleMeta.BaseDAAPIModuleMeta (Runtime class __bases__)
- gui.impl.gui_factories.BaseDAAPIModule - **DECLARES_METHOD** -> gui.impl.gui_factories.BaseDAAPIModule._printOverrideError (Runtime class dictionary)
- gui.impl.gui_factories.BaseDAAPIModule - **DECLARES_METHOD** -> gui.impl.gui_factories.BaseDAAPIModule.setPyReloading (Runtime class dictionary)
- gui.impl.gui_factories.BaseDAAPIModule - **DECLARES_METHOD** -> gui.impl.gui_factories.BaseDAAPIModule._getPyReloading (Runtime class dictionary)
- gui.impl.gui_factories.BaseDAAPIModule - **DECLARES_METHOD** -> gui.impl.gui_factories.BaseDAAPIModule._populate (Runtime class dictionary)
- gui.impl.gui_factories.BaseDAAPIModule - **DECLARES_METHOD** -> gui.impl.gui_factories.BaseDAAPIModule.setEnvironment (Runtime class dictionary)
- gui.impl.gui_factories.BaseDAAPIModule - **DECLARES_METHOD** -> gui.impl.gui_factories.BaseDAAPIModule._destroy (Runtime class dictionary)
- gui.impl.gui_factories.BaseDAAPIModule - **DECLARES_PROPERTY** -> gui.impl.gui_factories.BaseDAAPIModule.app (Runtime property descriptor)
- gui.impl.gui_factories.BaseDAAPIModule - **DECLARES_METHOD** -> gui.impl.gui_factories.BaseDAAPIModule.setFlashObject (Runtime class dictionary)
- gui.impl.gui_factories.BaseGuiEntityFactory - **INHERITS** -> __builtin__.object (Runtime class __bases__)
- gui.impl.gui_factories.BaseGuiEntityFactory - **DECLARES_METHOD** -> gui.impl.gui_factories.BaseGuiEntityFactory.getManagedLayers (Runtime class dictionary)
- gui.impl.gui_factories.BaseGuiEntityFactory - **DECLARES_METHOD** -> gui.impl.gui_factories.BaseGuiEntityFactory.initialize (Runtime class dictionary)
- gui.impl.gui_factories.BaseGuiEntityFactory - **DECLARES_METHOD** -> gui.impl.gui_factories.BaseGuiEntityFactory.validate (Runtime class dictionary)
- gui.impl.gui_factories.BaseGuiEntityFactory - **DECLARES_METHOD** -> gui.impl.gui_factories.BaseGuiEntityFactory.create (Runtime class dictionary)
- gui.impl.gui_factories.WindowLayer - **INHERITS** -> shared_utils.CONST_CONTAINER (Runtime class __bases__)
- gui.impl.gui_factories.BaseDAAPIComponent - **INHERITS** -> gui.Scaleform.framework.entities.abstract.BaseDAAPIComponentMeta.BaseDAAPIComponentMeta (Runtime class __bases__)
- gui.impl.gui_factories.BaseDAAPIComponent - **DECLARES_METHOD** -> gui.impl.gui_factories.BaseDAAPIComponent._BaseDAAPIComponent__fireRegisteringEvent (Runtime class dictionary)
- gui.impl.gui_factories.BaseDAAPIComponent - **DECLARES_METHOD** -> gui.impl.gui_factories.BaseDAAPIComponent.registerFlashComponent (Runtime class dictionary)
- gui.impl.gui_factories.BaseDAAPIComponent - **DECLARES_METHOD** -> gui.impl.gui_factories.BaseDAAPIComponent.unregisterFlashComponent (Runtime class dictionary)
- gui.impl.gui_factories.BaseDAAPIComponent - **DECLARES_METHOD** -> gui.impl.gui_factories.BaseDAAPIComponent.getAlias (Runtime class dictionary)
- gui.impl.gui_factories.BaseDAAPIComponent - **DECLARES_METHOD** -> gui.impl.gui_factories.BaseDAAPIComponent._dispose (Runtime class dictionary)
- gui.impl.gui_factories.BaseDAAPIComponent - **DECLARES_METHOD** -> gui.impl.gui_factories.BaseDAAPIComponent.reloadComponents (Runtime class dictionary)
- gui.impl.gui_factories.BaseDAAPIComponent - **DECLARES_METHOD** -> gui.impl.gui_factories.BaseDAAPIComponent._BaseDAAPIComponent__unregisterPythonComponent (Runtime class dictionary)
- gui.impl.gui_factories.BaseDAAPIComponent - **DECLARES_METHOD** -> gui.impl.gui_factories.BaseDAAPIComponent._disposeWithReloading (Runtime class dictionary)
- gui.impl.gui_factories.BaseDAAPIComponent - **DECLARES_METHOD** -> gui.impl.gui_factories.BaseDAAPIComponent.setAlias (Runtime class dictionary)
- gui.impl.gui_factories.BaseDAAPIComponent - **DECLARES_METHOD** -> gui.impl.gui_factories.BaseDAAPIComponent._onUnregisterFlashComponent (Runtime class dictionary)
- gui.impl.gui_factories.BaseDAAPIComponent - **DECLARES_METHOD** -> gui.impl.gui_factories.BaseDAAPIComponent._BaseDAAPIComponent__destroyPythonComponents (Runtime class dictionary)
- gui.impl.gui_factories.BaseDAAPIComponent - **DECLARES_METHOD** -> gui.impl.gui_factories.BaseDAAPIComponent.getActive (Runtime class dictionary)
- gui.impl.gui_factories.BaseDAAPIComponent - **DECLARES_METHOD** -> gui.impl.gui_factories.BaseDAAPIComponent._onRegisterFlashComponent (Runtime class dictionary)
- gui.impl.gui_factories.BaseDAAPIComponent - **DECLARES_PROPERTY** -> gui.impl.gui_factories.BaseDAAPIComponent.componentsSnapshot (Runtime property descriptor)
- gui.impl.gui_factories.BaseDAAPIComponent - **DECLARES_METHOD** -> gui.impl.gui_factories.BaseDAAPIComponent._invalidate (Runtime class dictionary)
- gui.impl.gui_factories.BaseDAAPIComponent - **DECLARES_METHOD** -> gui.impl.gui_factories.BaseDAAPIComponent.getComponent (Runtime class dictionary)
- gui.impl.gui_factories.BaseDAAPIComponent - **DECLARES_PROPERTY** -> gui.impl.gui_factories.BaseDAAPIComponent.components (Runtime property descriptor)
- gui.impl.gui_factories.BaseDAAPIComponent - **DECLARES_METHOD** -> gui.impl.gui_factories.BaseDAAPIComponent.setActive (Runtime class dictionary)
- gui.impl.gui_factories.BaseDAAPIComponent - **DECLARES_METHOD** -> gui.impl.gui_factories.BaseDAAPIComponent.isFlashComponentRegistered (Runtime class dictionary)
- gui.impl.gui_factories.ViewComponent - **INHERITS** -> gui.impl.pub.view_impl.ViewImpl (Runtime class __bases__)
- gui.impl.gui_factories.ViewComponent - **DECLARES_METHOD** -> gui.impl.gui_factories.ViewComponent.setEnabled (Runtime class dictionary)
- gui.impl.gui_factories.ViewComponent - **DECLARES_METHOD** -> gui.impl.gui_factories.ViewComponent._ViewComponent__constructChildFromFactory (Runtime class dictionary)
- gui.impl.gui_factories.ViewComponent - **DECLARES_METHOD** -> gui.impl.gui_factories.ViewComponent._finalize (Runtime class dictionary)
- gui.impl.gui_factories.ViewComponent - **DECLARES_METHOD** -> gui.impl.gui_factories.ViewComponent._initChildren (Runtime class dictionary)
- gui.impl.gui_factories.ViewComponent - **DECLARES_METHOD** -> gui.impl.gui_factories.ViewComponent._prepareChild (Runtime class dictionary)
- gui.impl.gui_factories.ViewComponent - **DECLARES_PROPERTY** -> gui.impl.gui_factories.ViewComponent.dependencies (Runtime property descriptor)
- gui.impl.gui_factories.ViewComponent - **DECLARES_METHOD** -> gui.impl.gui_factories.ViewComponent.getChildByPosId (Runtime class dictionary)
- gui.impl.gui_factories.ViewComponent - **DECLARES_METHOD** -> gui.impl.gui_factories.ViewComponent._setChild (Runtime class dictionary)
- gui.impl.gui_factories.ViewComponent - **DECLARES_METHOD** -> gui.impl.gui_factories.ViewComponent._registerChild (Runtime class dictionary)
- gui.impl.gui_factories.ViewComponent - **DECLARES_METHOD** -> gui.impl.gui_factories.ViewComponent._constructChild (Runtime class dictionary)
- gui.impl.gui_factories.ViewComponent - **DECLARES_METHOD** -> gui.impl.gui_factories.ViewComponent.prepare (Runtime class dictionary)
- gui.impl.gui_factories.ViewComponent - **DECLARES_METHOD** -> gui.impl.gui_factories.ViewComponent._onLoading (Runtime class dictionary)
- gui.impl.gui_factories.ViewComponent - **DECLARES_METHOD** -> gui.impl.gui_factories.ViewComponent._prepareChildren (Runtime class dictionary)
- gui.impl.gui_factories.ViewComponent - **DECLARES_METHOD** -> gui.impl.gui_factories.ViewComponent._removeChildren (Runtime class dictionary)
- gui.impl.gui_factories.ViewComponent - **DECLARES_METHOD** -> gui.impl.gui_factories.ViewComponent._getChildComponents (Runtime class dictionary)
- gui.impl.gui_factories.ViewComponent - **DECLARES_METHOD** -> gui.impl.gui_factories.ViewComponent._unregisterChild (Runtime class dictionary)
- gui.impl.gui_factories.ViewComponent - **DECLARES_METHOD** -> gui.impl.gui_factories.ViewComponent._getRoot (Runtime class dictionary)
- gui.impl.gui_factories.ViewComponent - **DECLARES_PROPERTY** -> gui.impl.gui_factories.ViewComponent.dependents (Runtime property descriptor)
- gui.impl.gui_factories.ViewComponent - **DECLARES_METHOD** -> gui.impl.gui_factories.ViewComponent._getChild (Runtime class dictionary)
- gui.impl.gui_factories.ViewComponent - **DECLARES_METHOD** -> gui.impl.gui_factories.ViewComponent.isEnabled (Runtime class dictionary)
- gui.impl.gui_factories.ViewComponent - **DECLARES_METHOD** -> gui.impl.gui_factories.ViewComponent._ViewComponent__onChildEnabledChanged (Runtime class dictionary)
- gui.impl.gui_factories.GuiEntitiesFactories - **INHERITS** -> __builtin__.object (Runtime class __bases__)
- gui.impl.gui_factories.GuiEntitiesFactories - **DECLARES_METHOD** -> gui.impl.gui_factories.GuiEntitiesFactories.initSettings (Runtime class dictionary)
- gui.impl.gui_factories.GuiEntitiesFactories - **DECLARES_METHOD** -> gui.impl.gui_factories.GuiEntitiesFactories.addSettings (Runtime class dictionary)
- gui.impl.gui_factories.GuiEntitiesFactories - **DECLARES_METHOD** -> gui.impl.gui_factories.GuiEntitiesFactories.makeShowPopoverEvent (Runtime class dictionary)
- gui.impl.gui_factories.GuiEntitiesFactories - **DECLARES_METHOD** -> gui.impl.gui_factories.GuiEntitiesFactories.factory (Runtime class dictionary)
- gui.impl.gui_factories.GuiEntitiesFactories - **DECLARES_METHOD** -> gui.impl.gui_factories.GuiEntitiesFactories.getSettings (Runtime class dictionary)
- gui.impl.gui_factories.GuiEntitiesFactories - **DECLARES_METHOD** -> gui.impl.gui_factories.GuiEntitiesFactories.initialize (Runtime class dictionary)
- gui.impl.gui_factories.GuiEntitiesFactories - **DECLARES_METHOD** -> gui.impl.gui_factories.GuiEntitiesFactories.removeSettings (Runtime class dictionary)
- gui.impl.gui_factories.GuiEntitiesFactories - **DECLARES_METHOD** -> gui.impl.gui_factories.GuiEntitiesFactories.getAliasByEvent (Runtime class dictionary)
- gui.impl.gui_factories.GuiEntitiesFactories - **DECLARES_METHOD** -> gui.impl.gui_factories.GuiEntitiesFactories.clearSettings (Runtime class dictionary)
- gui.impl.gui_factories.WulfPackageLayoutAdapter - **INHERITS** -> __builtin__.object (Runtime class __bases__)
- gui.impl.gui_factories.WulfPackageLayoutAdapter - **DECLARES_METHOD** -> gui.impl.gui_factories.WulfPackageLayoutAdapter.load (Runtime class dictionary)
- gui.impl.gui_factories.WulfPackageLayoutAdapter - **DECLARES_METHOD** -> gui.impl.gui_factories.WulfPackageLayoutAdapter._WulfPackageLayoutAdapter__onShowingStatusChanged (Runtime class dictionary)
- gui.impl.gui_factories.WulfPackageLayoutAdapter - **DECLARES_PROPERTY** -> gui.impl.gui_factories.WulfPackageLayoutAdapter.key (Runtime property descriptor)
- gui.impl.gui_factories.WulfPackageLayoutAdapter - **DECLARES_METHOD** -> gui.impl.gui_factories.WulfPackageLayoutAdapter.getParentWindow (Runtime class dictionary)
- gui.impl.gui_factories.WulfPackageLayoutAdapter - **DECLARES_PROPERTY** -> gui.impl.gui_factories.WulfPackageLayoutAdapter.layer (Runtime property descriptor)
- gui.impl.gui_factories.WulfPackageLayoutAdapter - **DECLARES_METHOD** -> gui.impl.gui_factories.WulfPackageLayoutAdapter.setUniqueName (Runtime class dictionary)
- gui.impl.gui_factories.WulfPackageLayoutAdapter - **DECLARES_METHOD** -> gui.impl.gui_factories.WulfPackageLayoutAdapter.setEnvironment (Runtime class dictionary)
- gui.impl.gui_factories.WulfPackageLayoutAdapter - **DECLARES_PROPERTY** -> gui.impl.gui_factories.WulfPackageLayoutAdapter.viewScope (Runtime property descriptor)
- gui.impl.gui_factories.WulfPackageLayoutAdapter - **DECLARES_METHOD** -> gui.impl.gui_factories.WulfPackageLayoutAdapter.isViewModal (Runtime class dictionary)
- gui.impl.gui_factories.WulfPackageLayoutAdapter - **DECLARES_METHOD** -> gui.impl.gui_factories.WulfPackageLayoutAdapter.initWindow (Runtime class dictionary)
- gui.impl.gui_factories.WulfPackageLayoutAdapter - **DECLARES_METHOD** -> gui.impl.gui_factories.WulfPackageLayoutAdapter.isDisposed (Runtime class dictionary)
- gui.impl.gui_factories.WulfPackageLayoutAdapter - **DECLARES_METHOD** -> gui.impl.gui_factories.WulfPackageLayoutAdapter.create (Runtime class dictionary)
- gui.impl.gui_factories.WulfPackageLayoutAdapter - **DECLARES_METHOD** -> gui.impl.gui_factories.WulfPackageLayoutAdapter._WulfPackageLayoutAdapter__onViewLoaded (Runtime class dictionary)
- gui.impl.gui_factories.WulfPackageLayoutAdapter - **DECLARES_PROPERTY** -> gui.impl.gui_factories.WulfPackageLayoutAdapter.content (Runtime property descriptor)
- gui.impl.gui_factories.WulfPackageLayoutAdapter - **DECLARES_METHOD** -> gui.impl.gui_factories.WulfPackageLayoutAdapter.getCurrentScope (Runtime class dictionary)
- gui.impl.gui_factories.WulfPackageLayoutAdapter - **DECLARES_PROPERTY** -> gui.impl.gui_factories.WulfPackageLayoutAdapter.uiImpl (Runtime property descriptor)
- gui.impl.gui_factories.WulfPackageLayoutAdapter - **DECLARES_METHOD** -> gui.impl.gui_factories.WulfPackageLayoutAdapter._WulfPackageLayoutAdapter__onStatusChanged (Runtime class dictionary)
- gui.impl.gui_factories.WulfPackageLayoutAdapter - **DECLARES_METHOD** -> gui.impl.gui_factories.WulfPackageLayoutAdapter._WulfPackageLayoutAdapter__windowLoad (Runtime class dictionary)
- gui.impl.gui_factories.WulfPackageLayoutAdapter - **DECLARES_METHOD** -> gui.impl.gui_factories.WulfPackageLayoutAdapter.setSettings (Runtime class dictionary)
- gui.impl.gui_factories.WulfPackageLayoutAdapter - **DECLARES_METHOD** -> gui.impl.gui_factories.WulfPackageLayoutAdapter.getAlias (Runtime class dictionary)
- gui.impl.gui_factories.WulfPackageLayoutAdapter - **DECLARES_METHOD** -> gui.impl.gui_factories.WulfPackageLayoutAdapter.isCreated (Runtime class dictionary)
- gui.impl.gui_factories.WulfPackageLayoutAdapter - **DECLARES_PROPERTY** -> gui.impl.gui_factories.WulfPackageLayoutAdapter.uniqueName (Runtime property descriptor)
- gui.impl.gui_factories.WulfPackageLayoutAdapter - **DECLARES_METHOD** -> gui.impl.gui_factories.WulfPackageLayoutAdapter.destroy (Runtime class dictionary)
- gui.impl.gui_factories.WulfPackageLayoutAdapter - **DECLARES_METHOD** -> gui.impl.gui_factories.WulfPackageLayoutAdapter.validate (Runtime class dictionary)
- gui.impl.gui_factories.WulfPackageLayoutAdapter - **DECLARES_METHOD** -> gui.impl.gui_factories.WulfPackageLayoutAdapter.shoudBeWrapped (Runtime class dictionary)
- gui.impl.gui_factories.WulfPackageLayoutAdapter - **DECLARES_PROPERTY** -> gui.impl.gui_factories.WulfPackageLayoutAdapter.settings (Runtime property descriptor)
- gui.impl.gui_factories.WulfPackageLayoutAdapter - **DECLARES_PROPERTY** -> gui.impl.gui_factories.WulfPackageLayoutAdapter.alias (Runtime property descriptor)
- gui.impl.gui_factories.WulfPackageLayoutAdapter - **DECLARES_METHOD** -> gui.impl.gui_factories.WulfPackageLayoutAdapter.setParentWindow (Runtime class dictionary)
- gui.impl.gui_factories.WulfPackageLayoutAdapter - **DECLARES_METHOD** -> gui.impl.gui_factories.WulfPackageLayoutAdapter.getSubContainersSettings (Runtime class dictionary)
- gui.impl.gui_factories.DAAPIModuleFactory - **INHERITS** -> gui.impl.gui_factories.BaseGuiEntityFactory (Runtime class __bases__)
- gui.impl.gui_factories.DAAPIModuleFactory - **DECLARES_METHOD** -> gui.impl.gui_factories.DAAPIModuleFactory.initialize (Runtime class dictionary)
- gui.impl.gui_factories.DAAPIModuleFactory - **DECLARES_METHOD** -> gui.impl.gui_factories.DAAPIModuleFactory.validate (Runtime class dictionary)
- gui.impl.gui_factories.DAAPIModuleFactory - **DECLARES_METHOD** -> gui.impl.gui_factories.DAAPIModuleFactory.create (Runtime class dictionary)
- gui.impl.gui_factories - **IMPORTS** -> typing (Runtime module namespace reference)
- gui.impl.gui_factories.LoadViewEvent - **INHERITS** -> gui.shared.events._ViewEvent (Runtime class __bases__)
- gui.impl.gui_factories.SoftException - **INHERITS** -> exceptions.Exception (Runtime class __bases__)
- gui.impl.gui_factories.View - **INHERITS** -> gui.Scaleform.framework.entities.abstract.AbstractViewMeta.AbstractViewMeta (Runtime class __bases__)
- gui.impl.gui_factories.View - **INHERITS** -> gui.Scaleform.framework.entities.view_interface.ViewInterface (Runtime class __bases__)
- gui.impl.gui_factories.View - **DECLARES_METHOD** -> gui.impl.gui_factories.View.setSettings (Runtime class dictionary)
- gui.impl.gui_factories.View - **DECLARES_METHOD** -> gui.impl.gui_factories.View.getUniqueName (Runtime class dictionary)
- gui.impl.gui_factories.View - **DECLARES_METHOD** -> gui.impl.gui_factories.View.getParentWindow (Runtime class dictionary)
- gui.impl.gui_factories.View - **DECLARES_METHOD** -> gui.impl.gui_factories.View.isVisible (Runtime class dictionary)
- gui.impl.gui_factories.View - **DECLARES_PROPERTY** -> gui.impl.gui_factories.View.layer (Runtime property descriptor)
- gui.impl.gui_factories.View - **DECLARES_METHOD** -> gui.impl.gui_factories.View.setCurrentScope (Runtime class dictionary)
- gui.impl.gui_factories.View - **DECLARES_METHOD** -> gui.impl.gui_factories.View.setUniqueName (Runtime class dictionary)
- gui.impl.gui_factories.View - **DECLARES_METHOD** -> gui.impl.gui_factories.View._populate (Runtime class dictionary)
- gui.impl.gui_factories.View - **DECLARES_METHOD** -> gui.impl.gui_factories.View.setupContextHints (Runtime class dictionary)
- gui.impl.gui_factories.View - **DECLARES_PROPERTY** -> gui.impl.gui_factories.View.key (Runtime property descriptor)
- gui.impl.gui_factories.View - **DECLARES_METHOD** -> gui.impl.gui_factories.View.initSoundManager (Runtime class dictionary)
- gui.impl.gui_factories.View - **DECLARES_METHOD** -> gui.impl.gui_factories.View.canBeClosed (Runtime class dictionary)
- gui.impl.gui_factories.View - **DECLARES_PROPERTY** -> gui.impl.gui_factories.View.viewScope (Runtime property descriptor)
- gui.impl.gui_factories.View - **DECLARES_METHOD** -> gui.impl.gui_factories.View.isViewModal (Runtime class dictionary)
- gui.impl.gui_factories.View - **DECLARES_PROPERTY** -> gui.impl.gui_factories.View.settings (Runtime property descriptor)
- gui.impl.gui_factories.View - **DECLARES_METHOD** -> gui.impl.gui_factories.View.onFocusIn (Runtime class dictionary)
- gui.impl.gui_factories.View - **DECLARES_PROPERTY** -> gui.impl.gui_factories.View.uniqueName (Runtime property descriptor)
- gui.impl.gui_factories.View - **DECLARES_PROPERTY** -> gui.impl.gui_factories.View.alias (Runtime property descriptor)
- gui.impl.gui_factories.View - **DECLARES_METHOD** -> gui.impl.gui_factories.View.getCurrentScope (Runtime class dictionary)
- gui.impl.gui_factories.View - **DECLARES_PROPERTY** -> gui.impl.gui_factories.View.soundManager (Runtime property descriptor)
- gui.impl.gui_factories.View - **DECLARES_PROPERTY** -> gui.impl.gui_factories.View.uiImpl (Runtime property descriptor)
- gui.impl.gui_factories.View - **DECLARES_METHOD** -> gui.impl.gui_factories.View._destroy (Runtime class dictionary)
- gui.impl.gui_factories.View - **DECLARES_METHOD** -> gui.impl.gui_factories.View.setParentWindow (Runtime class dictionary)
- gui.impl.gui_factories.View - **DECLARES_METHOD** -> gui.impl.gui_factories.View.getSubContainersSettings (Runtime class dictionary)