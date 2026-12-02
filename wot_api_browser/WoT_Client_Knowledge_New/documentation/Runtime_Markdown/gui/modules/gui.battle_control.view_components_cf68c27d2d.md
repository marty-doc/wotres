# gui.battle_control.view_components

- **Source:** REPL
- **Source Status:** CONFIRMED
- **Topic:** User Interface
- **Identifier:** REPL://module/gui.battle_control.view_components
- **Objects:** 31
- **Updated:** 2026-12-02 11:04:20

## Objects

### gui.battle_control.view_components

- Type: module
- Evidence Levels: CONFIRMED

**Representation:**

scripts/client/gui/battle_control/view_components.pyc

**Attributes and Metadata (JSON):**

{
  "attribute_count": 20, 
  "attribute_names": [
    "ComponentsBridgeError", 
    "IBattleController", 
    "IViewComponentsController", 
    "IViewComponentsCtrlListener", 
    "SoftException", 
    "VIEW_COMPONENT_RULE", 
    "ViewComponentsController", 
    "_ComponentsBridge", 
    "_logger", 
    "absolute_import", 
    "createComponentsBridge", 
    "defaultdict", 
    "logging", 
    "weakref"
  ]
}

### gui.battle_control.view_components.ComponentsBridgeError

- Type: class
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "attribute_count": 2, 
  "attribute_names": [], 
  "bases": [
    "soft_exception.SoftException"
  ]
}

### gui.battle_control.view_components.IBattleController

- Type: class
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "attribute_count": 6, 
  "attribute_names": [
    "getControllerID", 
    "startControl", 
    "stopControl"
  ], 
  "bases": [
    "__builtin__.object"
  ]
}

**Additional Topics:** Battle Logic, Entities and Components

### gui.battle_control.view_components.IBattleController.getControllerID

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.battle_control.view_components.IBattleController"
}

**Additional Topics:** Battle Logic, Entities and Components

### gui.battle_control.view_components.IBattleController.startControl

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, *args)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.battle_control.view_components.IBattleController"
}

**Additional Topics:** Battle Logic, Entities and Components

### gui.battle_control.view_components.IBattleController.stopControl

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.battle_control.view_components.IBattleController"
}

**Additional Topics:** Battle Logic, Entities and Components

### gui.battle_control.view_components.IViewComponentsController

- Type: class
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "attribute_count": 8, 
  "attribute_names": [
    "clearViewComponents", 
    "getControllerID", 
    "setViewComponents", 
    "startControl", 
    "stopControl"
  ], 
  "bases": [
    "gui.battle_control.controllers.interfaces.IBattleController"
  ]
}

**Additional Topics:** Entities and Components

### gui.battle_control.view_components.IViewComponentsController.clearViewComponents

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.battle_control.view_components.IViewComponentsController"
}

**Additional Topics:** Entities and Components

### gui.battle_control.view_components.IViewComponentsController.getControllerID

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.battle_control.view_components.IViewComponentsController"
}

**Additional Topics:** Entities and Components

### gui.battle_control.view_components.IViewComponentsController.setViewComponents

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, *components)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.battle_control.view_components.IViewComponentsController"
}

**Additional Topics:** Entities and Components

### gui.battle_control.view_components.IViewComponentsController.startControl

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, *args)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.battle_control.view_components.IViewComponentsController"
}

**Additional Topics:** Entities and Components

### gui.battle_control.view_components.IViewComponentsController.stopControl

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.battle_control.view_components.IViewComponentsController"
}

**Additional Topics:** Entities and Components

### gui.battle_control.view_components.IViewComponentsCtrlListener

- Type: class
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "attribute_count": 5, 
  "attribute_names": [
    "detachedFromCtrl"
  ], 
  "bases": [
    "__builtin__.object"
  ]
}

### gui.battle_control.view_components.IViewComponentsCtrlListener.detachedFromCtrl

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, ctrlID)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.battle_control.view_components.IViewComponentsCtrlListener"
}

### gui.battle_control.view_components.SoftException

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

### gui.battle_control.view_components.VIEW_COMPONENT_RULE

- Type: class
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "attribute_count": 6, 
  "attribute_names": [
    "NONE", 
    "PROXY"
  ], 
  "bases": [
    "__builtin__.object"
  ]
}

### gui.battle_control.view_components.ViewComponentsController

- Type: class
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "attribute_count": 7, 
  "attribute_names": [
    "_viewComponents", 
    "clearViewComponents", 
    "setViewComponents"
  ], 
  "bases": [
    "gui.battle_control.view_components.IViewComponentsController"
  ]
}

**Additional Topics:** Entities and Components

### gui.battle_control.view_components.ViewComponentsController.clearViewComponents

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.battle_control.view_components.ViewComponentsController"
}

**Additional Topics:** Entities and Components

### gui.battle_control.view_components.ViewComponentsController.setViewComponents

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, *components)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.battle_control.view_components.ViewComponentsController"
}

**Additional Topics:** Entities and Components

### gui.battle_control.view_components._ComponentsBridge

- Type: class
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "attribute_count": 12, 
  "attribute_names": [
    "_ComponentsBridge__getIndexByComponentID", 
    "addViewComponent", 
    "clear", 
    "registerController", 
    "registerControllers", 
    "registerViewComponents", 
    "removeViewComponent"
  ], 
  "bases": [
    "__builtin__.object"
  ]
}

### gui.battle_control.view_components._ComponentsBridge._ComponentsBridge__getIndexByComponentID

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, ctrlID, componentID)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.battle_control.view_components._ComponentsBridge"
}

### gui.battle_control.view_components._ComponentsBridge.addViewComponent

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.battle_control.view_components._ComponentsBridge"
}

### gui.battle_control.view_components._ComponentsBridge.clear

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.battle_control.view_components._ComponentsBridge"
}

### gui.battle_control.view_components._ComponentsBridge.registerController

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, ctrl)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.battle_control.view_components._ComponentsBridge"
}

**Additional Topics:** Entities and Components

### gui.battle_control.view_components._ComponentsBridge.registerControllers

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, *ctrls)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.battle_control.view_components._ComponentsBridge"
}

**Additional Topics:** Entities and Components

### gui.battle_control.view_components._ComponentsBridge.registerViewComponents

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, *data)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.battle_control.view_components._ComponentsBridge"
}

### gui.battle_control.view_components._ComponentsBridge.removeViewComponent

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, componentID)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.battle_control.view_components._ComponentsBridge"
}

### gui.battle_control.view_components._logger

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

### gui.battle_control.view_components.createComponentsBridge

- Type: function
- Evidence Levels: CONFIRMED
- Signature: ()

**Attributes and Metadata (JSON):**

{
  "callable": true
}

### gui.battle_control.view_components.defaultdict

- Type: class
- Evidence Levels: CONFIRMED

**Documentation:**

defaultdict(default_factory[, ...]) --> dict with default factory

The default factory is called without arguments to produce
a new value when a key is not present, in __getitem__ only.
A defaultdict compares equal to a dict with the same items.
All remaining arguments are treated the same as if they were
passed to the dict constructor, including keyword arguments.

**Attributes and Metadata (JSON):**

{
  "attribute_count": 9, 
  "attribute_names": [
    "copy", 
    "default_factory"
  ], 
  "bases": [
    "__builtin__.dict"
  ]
}

### gui.battle_control.view_components.defaultdict.copy

- Type: method
- Evidence Levels: CONFIRMED

**Documentation:**

D.copy() -> a shallow copy of D.

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.battle_control.view_components.defaultdict"
}

## Relationships

- gui.battle_control.view_components.defaultdict - **INHERITS** -> __builtin__.dict (Runtime class __bases__)
- gui.battle_control.view_components.defaultdict - **DECLARES_METHOD** -> gui.battle_control.view_components.defaultdict.copy (Runtime class dictionary)
- gui.battle_control.view_components - **IMPORTS** -> logging (Runtime module namespace reference)
- gui.battle_control.view_components - **EXPOSES_RUNTIME_INSTANCE** -> BWLogging.BWLogger (Instance found in module global namespace)
- gui.battle_control.view_components.ViewComponentsController - **INHERITS** -> gui.battle_control.view_components.IViewComponentsController (Runtime class __bases__)
- gui.battle_control.view_components.ViewComponentsController - **DECLARES_METHOD** -> gui.battle_control.view_components.ViewComponentsController.setViewComponents (Runtime class dictionary)
- gui.battle_control.view_components.ViewComponentsController - **DECLARES_METHOD** -> gui.battle_control.view_components.ViewComponentsController.clearViewComponents (Runtime class dictionary)
- gui.battle_control.view_components.ComponentsBridgeError - **INHERITS** -> soft_exception.SoftException (Runtime class __bases__)
- gui.battle_control.view_components - **IMPORTS** -> weakref (Runtime module namespace reference)
- gui.battle_control.view_components.IViewComponentsCtrlListener - **INHERITS** -> __builtin__.object (Runtime class __bases__)
- gui.battle_control.view_components.IViewComponentsCtrlListener - **DECLARES_METHOD** -> gui.battle_control.view_components.IViewComponentsCtrlListener.detachedFromCtrl (Runtime class dictionary)
- gui.battle_control.view_components.IBattleController - **INHERITS** -> __builtin__.object (Runtime class __bases__)
- gui.battle_control.view_components.IBattleController - **DECLARES_METHOD** -> gui.battle_control.view_components.IBattleController.getControllerID (Runtime class dictionary)
- gui.battle_control.view_components.IBattleController - **DECLARES_METHOD** -> gui.battle_control.view_components.IBattleController.startControl (Runtime class dictionary)
- gui.battle_control.view_components.IBattleController - **DECLARES_METHOD** -> gui.battle_control.view_components.IBattleController.stopControl (Runtime class dictionary)
- gui.battle_control.view_components._ComponentsBridge - **INHERITS** -> __builtin__.object (Runtime class __bases__)
- gui.battle_control.view_components._ComponentsBridge - **DECLARES_METHOD** -> gui.battle_control.view_components._ComponentsBridge.addViewComponent (Runtime class dictionary)
- gui.battle_control.view_components._ComponentsBridge - **DECLARES_METHOD** -> gui.battle_control.view_components._ComponentsBridge._ComponentsBridge__getIndexByComponentID (Runtime class dictionary)
- gui.battle_control.view_components._ComponentsBridge - **DECLARES_METHOD** -> gui.battle_control.view_components._ComponentsBridge.clear (Runtime class dictionary)
- gui.battle_control.view_components._ComponentsBridge - **DECLARES_METHOD** -> gui.battle_control.view_components._ComponentsBridge.registerController (Runtime class dictionary)
- gui.battle_control.view_components._ComponentsBridge - **DECLARES_METHOD** -> gui.battle_control.view_components._ComponentsBridge.registerViewComponents (Runtime class dictionary)
- gui.battle_control.view_components._ComponentsBridge - **DECLARES_METHOD** -> gui.battle_control.view_components._ComponentsBridge.registerControllers (Runtime class dictionary)
- gui.battle_control.view_components._ComponentsBridge - **DECLARES_METHOD** -> gui.battle_control.view_components._ComponentsBridge.removeViewComponent (Runtime class dictionary)
- gui.battle_control.view_components.IViewComponentsController - **INHERITS** -> gui.battle_control.controllers.interfaces.IBattleController (Runtime class __bases__)
- gui.battle_control.view_components.IViewComponentsController - **DECLARES_METHOD** -> gui.battle_control.view_components.IViewComponentsController.stopControl (Runtime class dictionary)
- gui.battle_control.view_components.IViewComponentsController - **DECLARES_METHOD** -> gui.battle_control.view_components.IViewComponentsController.startControl (Runtime class dictionary)
- gui.battle_control.view_components.IViewComponentsController - **DECLARES_METHOD** -> gui.battle_control.view_components.IViewComponentsController.getControllerID (Runtime class dictionary)
- gui.battle_control.view_components.IViewComponentsController - **DECLARES_METHOD** -> gui.battle_control.view_components.IViewComponentsController.setViewComponents (Runtime class dictionary)
- gui.battle_control.view_components.IViewComponentsController - **DECLARES_METHOD** -> gui.battle_control.view_components.IViewComponentsController.clearViewComponents (Runtime class dictionary)
- gui.battle_control.view_components.SoftException - **INHERITS** -> exceptions.Exception (Runtime class __bases__)
- gui.battle_control.view_components.VIEW_COMPONENT_RULE - **INHERITS** -> __builtin__.object (Runtime class __bases__)