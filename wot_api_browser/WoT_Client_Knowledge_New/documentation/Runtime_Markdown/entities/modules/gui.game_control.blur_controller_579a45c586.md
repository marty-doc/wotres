# gui.game_control.blur_controller

- **Source:** REPL
- **Source Status:** CONFIRMED
- **Topic:** Entities and Components
- **Identifier:** REPL://module/gui.game_control.blur_controller
- **Objects:** 29
- **Updated:** 2026-12-02 11:05:13

## Objects

### gui.game_control.blur_controller

- Type: module
- Evidence Levels: CONFIRMED

**Representation:**

scripts/client/gui/game_control/blur_controller.pyc

**Attributes and Metadata (JSON):**

{
  "attribute_count": 14, 
  "attribute_names": [
    "BlurController", 
    "BlurEffect", 
    "BlurManager", 
    "IBlurController", 
    "_logger", 
    "absolute_import", 
    "logging", 
    "readBlurSettings"
  ]
}

**Additional Topics:** Equipment and Consumables, User Interface

### gui.game_control.blur_controller.BlurController

- Type: class
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "attribute_count": 8, 
  "attribute_names": [
    "createBlur", 
    "fini", 
    "getSettingsByAlias", 
    "init", 
    "onAccountBecomeNonPlayer"
  ], 
  "bases": [
    "skeletons.gui.game_control.IBlurController"
  ]
}

**Additional Topics:** Equipment and Consumables, User Interface

### gui.game_control.blur_controller.BlurController.createBlur

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, config)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.game_control.blur_controller.BlurController"
}

**Additional Topics:** Equipment and Consumables, User Interface

### gui.game_control.blur_controller.BlurController.fini

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.game_control.blur_controller.BlurController"
}

**Additional Topics:** Equipment and Consumables, User Interface

### gui.game_control.blur_controller.BlurController.getSettingsByAlias

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, alias)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.game_control.blur_controller.BlurController"
}

**Additional Topics:** Equipment and Consumables, User Interface, Resources and Configuration, XML and Game Configuration

### gui.game_control.blur_controller.BlurController.init

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.game_control.blur_controller.BlurController"
}

**Additional Topics:** Equipment and Consumables, User Interface

### gui.game_control.blur_controller.BlurController.onAccountBecomeNonPlayer

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.game_control.blur_controller.BlurController"
}

**Additional Topics:** Equipment and Consumables, User Interface

### gui.game_control.blur_controller.BlurEffect

- Type: class
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "attribute_count": 9, 
  "attribute_names": [
    "blurId", 
    "config", 
    "disable", 
    "enable", 
    "fini", 
    "updateConfig"
  ], 
  "bases": [
    "skeletons.gui.game_control.IBlurEffect"
  ]
}

**Additional Topics:** Visual Effects, Equipment and Consumables, User Interface

### gui.game_control.blur_controller.BlurEffect.blurId

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.game_control.blur_controller.BlurEffect"
}

**Additional Topics:** Visual Effects, Equipment and Consumables, User Interface

### gui.game_control.blur_controller.BlurEffect.config

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.game_control.blur_controller.BlurEffect"
}

**Additional Topics:** Visual Effects, Equipment and Consumables, User Interface, Resources and Configuration

### gui.game_control.blur_controller.BlurEffect.disable

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.game_control.blur_controller.BlurEffect"
}

**Additional Topics:** Visual Effects, Equipment and Consumables, User Interface

### gui.game_control.blur_controller.BlurEffect.enable

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.game_control.blur_controller.BlurEffect"
}

**Additional Topics:** Visual Effects, Equipment and Consumables, User Interface

### gui.game_control.blur_controller.BlurEffect.fini

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.game_control.blur_controller.BlurEffect"
}

**Additional Topics:** Visual Effects, Equipment and Consumables, User Interface

### gui.game_control.blur_controller.BlurEffect.updateConfig

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, config)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.game_control.blur_controller.BlurEffect"
}

**Additional Topics:** Visual Effects, Equipment and Consumables, User Interface, Resources and Configuration

### gui.game_control.blur_controller.BlurManager

- Type: class
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "attribute_count": 14, 
  "attribute_names": [
    "_activeBlur", 
    "_findBlurToRestore", 
    "_isBlurInCache", 
    "_validateCache", 
    "clear", 
    "fini", 
    "registerBlur", 
    "unregisterBlur", 
    "updateBlur"
  ], 
  "bases": [
    "__builtin__.object"
  ]
}

**Additional Topics:** Equipment and Consumables, User Interface

### gui.game_control.blur_controller.BlurManager._activeBlur

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.game_control.blur_controller.BlurManager"
}

**Additional Topics:** Equipment and Consumables, User Interface

### gui.game_control.blur_controller.BlurManager._findBlurToRestore

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, blurCls)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.game_control.blur_controller.BlurManager"
}

**Additional Topics:** Equipment and Consumables, User Interface, Store and Purchases

### gui.game_control.blur_controller.BlurManager._isBlurInCache

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, blur)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.game_control.blur_controller.BlurManager"
}

**Additional Topics:** Equipment and Consumables, User Interface

### gui.game_control.blur_controller.BlurManager._validateCache

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.game_control.blur_controller.BlurManager"
}

**Additional Topics:** Equipment and Consumables, User Interface, Security and Validation

### gui.game_control.blur_controller.BlurManager.clear

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.game_control.blur_controller.BlurManager"
}

**Additional Topics:** Equipment and Consumables, User Interface

### gui.game_control.blur_controller.BlurManager.fini

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.game_control.blur_controller.BlurManager"
}

**Additional Topics:** Equipment and Consumables, User Interface

### gui.game_control.blur_controller.BlurManager.registerBlur

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, blur)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.game_control.blur_controller.BlurManager"
}

**Additional Topics:** Equipment and Consumables, User Interface

### gui.game_control.blur_controller.BlurManager.unregisterBlur

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, blur)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.game_control.blur_controller.BlurManager"
}

**Additional Topics:** Equipment and Consumables, User Interface

### gui.game_control.blur_controller.BlurManager.updateBlur

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, blur)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.game_control.blur_controller.BlurManager"
}

**Additional Topics:** Equipment and Consumables, User Interface

### gui.game_control.blur_controller.IBlurController

- Type: class
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "attribute_count": 4, 
  "attribute_names": [
    "createBlur", 
    "getSettingsByAlias"
  ], 
  "bases": [
    "skeletons.gui.game_control.IGameController"
  ]
}

**Additional Topics:** Equipment and Consumables, User Interface

### gui.game_control.blur_controller.IBlurController.createBlur

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, config)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.game_control.blur_controller.IBlurController"
}

**Additional Topics:** Equipment and Consumables, User Interface

### gui.game_control.blur_controller.IBlurController.getSettingsByAlias

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, alias)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.game_control.blur_controller.IBlurController"
}

**Additional Topics:** Equipment and Consumables, User Interface, Resources and Configuration, XML and Game Configuration

### gui.game_control.blur_controller._logger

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

**Additional Topics:** Equipment and Consumables, User Interface, Logging and Diagnostics

### gui.game_control.blur_controller.readBlurSettings

- Type: function
- Evidence Levels: CONFIRMED
- Signature: (xmlConfigPath=gui/blur_settings.xml)

**Attributes and Metadata (JSON):**

{
  "callable": true
}

**Additional Topics:** Equipment and Consumables, User Interface, Resources and Configuration, XML and Game Configuration

## Relationships

- gui.game_control.blur_controller.BlurController - **INHERITS** -> skeletons.gui.game_control.IBlurController (Runtime class __bases__)
- gui.game_control.blur_controller.BlurController - **DECLARES_METHOD** -> gui.game_control.blur_controller.BlurController.fini (Runtime class dictionary)
- gui.game_control.blur_controller.BlurController - **DECLARES_METHOD** -> gui.game_control.blur_controller.BlurController.onAccountBecomeNonPlayer (Runtime class dictionary)
- gui.game_control.blur_controller.BlurController - **DECLARES_METHOD** -> gui.game_control.blur_controller.BlurController.createBlur (Runtime class dictionary)
- gui.game_control.blur_controller.BlurController - **DECLARES_METHOD** -> gui.game_control.blur_controller.BlurController.getSettingsByAlias (Runtime class dictionary)
- gui.game_control.blur_controller.BlurController - **DECLARES_METHOD** -> gui.game_control.blur_controller.BlurController.init (Runtime class dictionary)
- gui.game_control.blur_controller - **IMPORTS** -> logging (Runtime module namespace reference)
- gui.game_control.blur_controller - **EXPOSES_RUNTIME_INSTANCE** -> BWLogging.BWLogger (Instance found in module global namespace)
- gui.game_control.blur_controller.BlurEffect - **INHERITS** -> skeletons.gui.game_control.IBlurEffect (Runtime class __bases__)
- gui.game_control.blur_controller.BlurEffect - **DECLARES_METHOD** -> gui.game_control.blur_controller.BlurEffect.enable (Runtime class dictionary)
- gui.game_control.blur_controller.BlurEffect - **DECLARES_METHOD** -> gui.game_control.blur_controller.BlurEffect.updateConfig (Runtime class dictionary)
- gui.game_control.blur_controller.BlurEffect - **DECLARES_METHOD** -> gui.game_control.blur_controller.BlurEffect.fini (Runtime class dictionary)
- gui.game_control.blur_controller.BlurEffect - **DECLARES_PROPERTY** -> gui.game_control.blur_controller.BlurEffect.blurId (Runtime property descriptor)
- gui.game_control.blur_controller.BlurEffect - **DECLARES_METHOD** -> gui.game_control.blur_controller.BlurEffect.disable (Runtime class dictionary)
- gui.game_control.blur_controller.BlurEffect - **DECLARES_PROPERTY** -> gui.game_control.blur_controller.BlurEffect.config (Runtime property descriptor)
- gui.game_control.blur_controller.IBlurController - **INHERITS** -> skeletons.gui.game_control.IGameController (Runtime class __bases__)
- gui.game_control.blur_controller.IBlurController - **DECLARES_METHOD** -> gui.game_control.blur_controller.IBlurController.createBlur (Runtime class dictionary)
- gui.game_control.blur_controller.IBlurController - **DECLARES_METHOD** -> gui.game_control.blur_controller.IBlurController.getSettingsByAlias (Runtime class dictionary)
- gui.game_control.blur_controller.BlurManager - **INHERITS** -> __builtin__.object (Runtime class __bases__)
- gui.game_control.blur_controller.BlurManager - **DECLARES_METHOD** -> gui.game_control.blur_controller.BlurManager.unregisterBlur (Runtime class dictionary)
- gui.game_control.blur_controller.BlurManager - **DECLARES_METHOD** -> gui.game_control.blur_controller.BlurManager._findBlurToRestore (Runtime class dictionary)
- gui.game_control.blur_controller.BlurManager - **DECLARES_METHOD** -> gui.game_control.blur_controller.BlurManager.registerBlur (Runtime class dictionary)
- gui.game_control.blur_controller.BlurManager - **DECLARES_METHOD** -> gui.game_control.blur_controller.BlurManager.clear (Runtime class dictionary)
- gui.game_control.blur_controller.BlurManager - **DECLARES_METHOD** -> gui.game_control.blur_controller.BlurManager._activeBlur (Runtime class dictionary)
- gui.game_control.blur_controller.BlurManager - **DECLARES_METHOD** -> gui.game_control.blur_controller.BlurManager._isBlurInCache (Runtime class dictionary)
- gui.game_control.blur_controller.BlurManager - **DECLARES_METHOD** -> gui.game_control.blur_controller.BlurManager.fini (Runtime class dictionary)
- gui.game_control.blur_controller.BlurManager - **DECLARES_METHOD** -> gui.game_control.blur_controller.BlurManager._validateCache (Runtime class dictionary)
- gui.game_control.blur_controller.BlurManager - **DECLARES_METHOD** -> gui.game_control.blur_controller.BlurManager.updateBlur (Runtime class dictionary)