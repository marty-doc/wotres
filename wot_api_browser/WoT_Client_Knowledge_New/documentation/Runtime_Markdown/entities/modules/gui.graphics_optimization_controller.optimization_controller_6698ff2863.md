# gui.graphics_optimization_controller.optimization_controller

- **Source:** REPL
- **Source Status:** CONFIRMED
- **Topic:** Entities and Components
- **Identifier:** REPL://module/gui.graphics_optimization_controller.optimization_controller
- **Objects:** 57
- **Updated:** 2026-12-02 11:05:54

## Objects

### gui.graphics_optimization_controller.optimization_controller

- Type: module
- Evidence Levels: CONFIRMED

**Representation:**

scripts/client/gui/graphics_optimization_controller/optimization_controller.pyc

**Attributes and Metadata (JSON):**

{
  "attribute_count": 24, 
  "attribute_names": [
    "EVENT_BUS_SCOPE", 
    "Event", 
    "GUI", 
    "GraphicsOptimizationController", 
    "IGraphicsOptimizationController", 
    "ISettingsCore", 
    "Int32IDGenerator", 
    "OPTIMIZED_VIEWS_SETTINGS", 
    "PERMANENT_SETTING_ID", 
    "_logger", 
    "collectOptimizedViews", 
    "dependency", 
    "events", 
    "g_eventBus", 
    "getRectBounds", 
    "getSettingsNames", 
    "logging", 
    "registerOptimizedViews"
  ]
}

**Additional Topics:** Equipment and Consumables, User Interface, Graphics and Rendering

### gui.graphics_optimization_controller.optimization_controller.EVENT_BUS_SCOPE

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

**Additional Topics:** Equipment and Consumables, Events and Handlers, User Interface, Graphics and Rendering

### gui.graphics_optimization_controller.optimization_controller.GraphicsOptimizationController

- Type: class
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "attribute_count": 17, 
  "attribute_names": [
    "_GraphicsOptimizationController__handleGuiVisibility", 
    "_GraphicsOptimizationController__onSettingsChanged", 
    "_GraphicsOptimizationController__settingsCore", 
    "fini", 
    "getConfig", 
    "getEnable", 
    "init", 
    "isOptimizationAvailable", 
    "isOptimizationEnabled", 
    "registerOptimizationArea", 
    "switchOptimizationEnabled", 
    "unregisterOptimizationArea", 
    "updateConfig", 
    "updateOptimizationArea"
  ], 
  "bases": [
    "skeletons.gui.game_control.IGraphicsOptimizationController"
  ]
}

**Additional Topics:** Equipment and Consumables, User Interface, Graphics and Rendering

### gui.graphics_optimization_controller.optimization_controller.GraphicsOptimizationController._GraphicsOptimizationController__handleGuiVisibility

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, event)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.graphics_optimization_controller.optimization_controller.GraphicsOptimizationController"
}

**Additional Topics:** Detection and Visibility, Equipment and Consumables, User Interface, Graphics and Rendering

### gui.graphics_optimization_controller.optimization_controller.GraphicsOptimizationController._GraphicsOptimizationController__onSettingsChanged

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, diff)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.graphics_optimization_controller.optimization_controller.GraphicsOptimizationController"
}

**Additional Topics:** Equipment and Consumables, User Interface, Graphics and Rendering, Resources and Configuration

### gui.graphics_optimization_controller.optimization_controller.GraphicsOptimizationController.fini

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.graphics_optimization_controller.optimization_controller.GraphicsOptimizationController"
}

**Additional Topics:** Equipment and Consumables, User Interface, Graphics and Rendering

### gui.graphics_optimization_controller.optimization_controller.GraphicsOptimizationController.getConfig

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.graphics_optimization_controller.optimization_controller.GraphicsOptimizationController"
}

**Additional Topics:** Equipment and Consumables, User Interface, Graphics and Rendering, Resources and Configuration

### gui.graphics_optimization_controller.optimization_controller.GraphicsOptimizationController.getEnable

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.graphics_optimization_controller.optimization_controller.GraphicsOptimizationController"
}

**Additional Topics:** Equipment and Consumables, User Interface, Graphics and Rendering

### gui.graphics_optimization_controller.optimization_controller.GraphicsOptimizationController.init

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.graphics_optimization_controller.optimization_controller.GraphicsOptimizationController"
}

**Additional Topics:** Equipment and Consumables, User Interface, Graphics and Rendering

### gui.graphics_optimization_controller.optimization_controller.GraphicsOptimizationController.isOptimizationAvailable

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, alias)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.graphics_optimization_controller.optimization_controller.GraphicsOptimizationController"
}

**Additional Topics:** Equipment and Consumables, User Interface, Graphics and Rendering

### gui.graphics_optimization_controller.optimization_controller.GraphicsOptimizationController.isOptimizationEnabled

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, alias)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.graphics_optimization_controller.optimization_controller.GraphicsOptimizationController"
}

**Additional Topics:** Equipment and Consumables, User Interface, Graphics and Rendering

### gui.graphics_optimization_controller.optimization_controller.GraphicsOptimizationController.registerOptimizationArea

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, x, y, width, height)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.graphics_optimization_controller.optimization_controller.GraphicsOptimizationController"
}

**Additional Topics:** Equipment and Consumables, User Interface, Graphics and Rendering

### gui.graphics_optimization_controller.optimization_controller.GraphicsOptimizationController.switchOptimizationEnabled

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, value)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.graphics_optimization_controller.optimization_controller.GraphicsOptimizationController"
}

**Additional Topics:** Equipment and Consumables, User Interface, Graphics and Rendering

### gui.graphics_optimization_controller.optimization_controller.GraphicsOptimizationController.unregisterOptimizationArea

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, optimizationID)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.graphics_optimization_controller.optimization_controller.GraphicsOptimizationController"
}

**Additional Topics:** Equipment and Consumables, User Interface, Graphics and Rendering

### gui.graphics_optimization_controller.optimization_controller.GraphicsOptimizationController.updateConfig

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, config)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.graphics_optimization_controller.optimization_controller.GraphicsOptimizationController"
}

**Additional Topics:** Equipment and Consumables, User Interface, Graphics and Rendering, Resources and Configuration

### gui.graphics_optimization_controller.optimization_controller.GraphicsOptimizationController.updateOptimizationArea

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, optimizationID, x, y, width, height)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.graphics_optimization_controller.optimization_controller.GraphicsOptimizationController"
}

**Additional Topics:** Equipment and Consumables, User Interface, Graphics and Rendering

### gui.graphics_optimization_controller.optimization_controller.IGraphicsOptimizationController

- Type: class
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "attribute_count": 13, 
  "attribute_names": [
    "getConfig", 
    "getEnable", 
    "isOptimizationAvailable", 
    "isOptimizationEnabled", 
    "onSettingsChanged", 
    "onUiVisibilityToggled", 
    "registerOptimizationArea", 
    "switchOptimizationEnabled", 
    "unregisterOptimizationArea", 
    "updateConfig", 
    "updateOptimizationArea"
  ], 
  "bases": [
    "skeletons.gui.game_control.IGameController"
  ]
}

**Additional Topics:** Equipment and Consumables, User Interface, Graphics and Rendering

### gui.graphics_optimization_controller.optimization_controller.IGraphicsOptimizationController.getConfig

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.graphics_optimization_controller.optimization_controller.IGraphicsOptimizationController"
}

**Additional Topics:** Equipment and Consumables, User Interface, Graphics and Rendering, Resources and Configuration

### gui.graphics_optimization_controller.optimization_controller.IGraphicsOptimizationController.getEnable

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.graphics_optimization_controller.optimization_controller.IGraphicsOptimizationController"
}

**Additional Topics:** Equipment and Consumables, User Interface, Graphics and Rendering

### gui.graphics_optimization_controller.optimization_controller.IGraphicsOptimizationController.isOptimizationAvailable

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, alias)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.graphics_optimization_controller.optimization_controller.IGraphicsOptimizationController"
}

**Additional Topics:** Equipment and Consumables, User Interface, Graphics and Rendering

### gui.graphics_optimization_controller.optimization_controller.IGraphicsOptimizationController.isOptimizationEnabled

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, alias)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.graphics_optimization_controller.optimization_controller.IGraphicsOptimizationController"
}

**Additional Topics:** Equipment and Consumables, User Interface, Graphics and Rendering

### gui.graphics_optimization_controller.optimization_controller.IGraphicsOptimizationController.registerOptimizationArea

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, x, y, width, height)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.graphics_optimization_controller.optimization_controller.IGraphicsOptimizationController"
}

**Additional Topics:** Equipment and Consumables, User Interface, Graphics and Rendering

### gui.graphics_optimization_controller.optimization_controller.IGraphicsOptimizationController.switchOptimizationEnabled

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, value)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.graphics_optimization_controller.optimization_controller.IGraphicsOptimizationController"
}

**Additional Topics:** Equipment and Consumables, User Interface, Graphics and Rendering

### gui.graphics_optimization_controller.optimization_controller.IGraphicsOptimizationController.unregisterOptimizationArea

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, optimizationId)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.graphics_optimization_controller.optimization_controller.IGraphicsOptimizationController"
}

**Additional Topics:** Equipment and Consumables, User Interface, Graphics and Rendering

### gui.graphics_optimization_controller.optimization_controller.IGraphicsOptimizationController.updateConfig

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, config)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.graphics_optimization_controller.optimization_controller.IGraphicsOptimizationController"
}

**Additional Topics:** Equipment and Consumables, User Interface, Graphics and Rendering, Resources and Configuration

### gui.graphics_optimization_controller.optimization_controller.IGraphicsOptimizationController.updateOptimizationArea

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, optimizationId, x, y, width, height)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.graphics_optimization_controller.optimization_controller.IGraphicsOptimizationController"
}

**Additional Topics:** Equipment and Consumables, User Interface, Graphics and Rendering

### gui.graphics_optimization_controller.optimization_controller.ISettingsCore

- Type: class
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "attribute_count": 29, 
  "attribute_names": [
    "applySetting", 
    "applySettings", 
    "applyStorages", 
    "clear", 
    "clearStorages", 
    "confirmChanges", 
    "fini", 
    "getApplyMethod", 
    "getSetting", 
    "init", 
    "interfaceScale", 
    "isReady", 
    "isSettingChanged", 
    "onOnceOnlyHintsChanged", 
    "onSettingsApplied", 
    "onSettingsChanged", 
    "onSettingsReady", 
    "options", 
    "packSettings", 
    "previewSetting", 
    "revertSettings", 
    "serverSettings", 
    "setOverrideSettings", 
    "storages", 
    "unsetOverrideSettings"
  ], 
  "bases": [
    "__builtin__.object"
  ]
}

**Additional Topics:** Equipment and Consumables, User Interface, Graphics and Rendering, Resources and Configuration

### gui.graphics_optimization_controller.optimization_controller.ISettingsCore.applySetting

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, key, value)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.graphics_optimization_controller.optimization_controller.ISettingsCore"
}

**Additional Topics:** Equipment and Consumables, User Interface, Graphics and Rendering, Resources and Configuration

### gui.graphics_optimization_controller.optimization_controller.ISettingsCore.applySettings

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, diff)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.graphics_optimization_controller.optimization_controller.ISettingsCore"
}

**Additional Topics:** Equipment and Consumables, User Interface, Graphics and Rendering, Resources and Configuration

### gui.graphics_optimization_controller.optimization_controller.ISettingsCore.applyStorages

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.graphics_optimization_controller.optimization_controller.ISettingsCore"
}

**Additional Topics:** Equipment and Consumables, User Interface, Graphics and Rendering, Resources and Configuration

### gui.graphics_optimization_controller.optimization_controller.ISettingsCore.clear

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.graphics_optimization_controller.optimization_controller.ISettingsCore"
}

**Additional Topics:** Equipment and Consumables, User Interface, Graphics and Rendering, Resources and Configuration

### gui.graphics_optimization_controller.optimization_controller.ISettingsCore.clearStorages

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.graphics_optimization_controller.optimization_controller.ISettingsCore"
}

**Additional Topics:** Equipment and Consumables, User Interface, Graphics and Rendering, Resources and Configuration

### gui.graphics_optimization_controller.optimization_controller.ISettingsCore.confirmChanges

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, confirmators)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.graphics_optimization_controller.optimization_controller.ISettingsCore"
}

**Additional Topics:** Equipment and Consumables, User Interface, Graphics and Rendering, Resources and Configuration

### gui.graphics_optimization_controller.optimization_controller.ISettingsCore.fini

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.graphics_optimization_controller.optimization_controller.ISettingsCore"
}

**Additional Topics:** Equipment and Consumables, User Interface, Graphics and Rendering, Resources and Configuration

### gui.graphics_optimization_controller.optimization_controller.ISettingsCore.getApplyMethod

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, diff)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.graphics_optimization_controller.optimization_controller.ISettingsCore"
}

**Additional Topics:** Equipment and Consumables, User Interface, Graphics and Rendering, Resources and Configuration

### gui.graphics_optimization_controller.optimization_controller.ISettingsCore.getSetting

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, name)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.graphics_optimization_controller.optimization_controller.ISettingsCore"
}

**Additional Topics:** Equipment and Consumables, User Interface, Graphics and Rendering, Resources and Configuration

### gui.graphics_optimization_controller.optimization_controller.ISettingsCore.init

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.graphics_optimization_controller.optimization_controller.ISettingsCore"
}

**Additional Topics:** Equipment and Consumables, User Interface, Graphics and Rendering, Resources and Configuration

### gui.graphics_optimization_controller.optimization_controller.ISettingsCore.interfaceScale

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.graphics_optimization_controller.optimization_controller.ISettingsCore"
}

**Additional Topics:** Equipment and Consumables, User Interface, Graphics and Rendering, Resources and Configuration

### gui.graphics_optimization_controller.optimization_controller.ISettingsCore.isReady

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.graphics_optimization_controller.optimization_controller.ISettingsCore"
}

**Additional Topics:** Equipment and Consumables, User Interface, Graphics and Rendering, Resources and Configuration

### gui.graphics_optimization_controller.optimization_controller.ISettingsCore.isSettingChanged

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, name, value)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.graphics_optimization_controller.optimization_controller.ISettingsCore"
}

**Additional Topics:** Equipment and Consumables, User Interface, Graphics and Rendering, Resources and Configuration

### gui.graphics_optimization_controller.optimization_controller.ISettingsCore.options

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.graphics_optimization_controller.optimization_controller.ISettingsCore"
}

**Additional Topics:** Equipment and Consumables, User Interface, Graphics and Rendering, Resources and Configuration

### gui.graphics_optimization_controller.optimization_controller.ISettingsCore.packSettings

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, names)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.graphics_optimization_controller.optimization_controller.ISettingsCore"
}

**Additional Topics:** Equipment and Consumables, User Interface, Graphics and Rendering, Resources and Configuration

### gui.graphics_optimization_controller.optimization_controller.ISettingsCore.previewSetting

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, name, value)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.graphics_optimization_controller.optimization_controller.ISettingsCore"
}

**Additional Topics:** User Interface, Equipment and Consumables, Graphics and Rendering, Resources and Configuration

### gui.graphics_optimization_controller.optimization_controller.ISettingsCore.revertSettings

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.graphics_optimization_controller.optimization_controller.ISettingsCore"
}

**Additional Topics:** Equipment and Consumables, User Interface, Graphics and Rendering, Resources and Configuration

### gui.graphics_optimization_controller.optimization_controller.ISettingsCore.serverSettings

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.graphics_optimization_controller.optimization_controller.ISettingsCore"
}

**Additional Topics:** Client-Server Communication, Equipment and Consumables, User Interface, Graphics and Rendering

### gui.graphics_optimization_controller.optimization_controller.ISettingsCore.setOverrideSettings

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, overrideDict, disableStorages)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.graphics_optimization_controller.optimization_controller.ISettingsCore"
}

**Additional Topics:** Equipment and Consumables, User Interface, Graphics and Rendering, Resources and Configuration

### gui.graphics_optimization_controller.optimization_controller.ISettingsCore.storages

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.graphics_optimization_controller.optimization_controller.ISettingsCore"
}

**Additional Topics:** Equipment and Consumables, User Interface, Graphics and Rendering, Resources and Configuration

### gui.graphics_optimization_controller.optimization_controller.ISettingsCore.unsetOverrideSettings

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.graphics_optimization_controller.optimization_controller.ISettingsCore"
}

**Additional Topics:** Equipment and Consumables, User Interface, Graphics and Rendering, Resources and Configuration

### gui.graphics_optimization_controller.optimization_controller.Int32IDGenerator

- Type: class
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "attribute_count": 8, 
  "attribute_names": [
    "currSequenceID", 
    "next"
  ], 
  "bases": [
    "__builtin__.object"
  ]
}

**Additional Topics:** Equipment and Consumables, User Interface, Graphics and Rendering

### gui.graphics_optimization_controller.optimization_controller.Int32IDGenerator.currSequenceID

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.graphics_optimization_controller.optimization_controller.Int32IDGenerator"
}

**Additional Topics:** Equipment and Consumables, User Interface, Graphics and Rendering

### gui.graphics_optimization_controller.optimization_controller.Int32IDGenerator.next

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.graphics_optimization_controller.optimization_controller.Int32IDGenerator"
}

**Additional Topics:** Equipment and Consumables, User Interface, Graphics and Rendering

### gui.graphics_optimization_controller.optimization_controller.PERMANENT_SETTING_ID

- Type: constant
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "value_type": "__builtin__.str"
}

**Additional Topics:** Equipment and Consumables, User Interface, Graphics and Rendering

### gui.graphics_optimization_controller.optimization_controller._logger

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

**Additional Topics:** Equipment and Consumables, User Interface, Logging and Diagnostics, Graphics and Rendering

### gui.graphics_optimization_controller.optimization_controller.collectOptimizedViews

- Type: function
- Evidence Levels: CONFIRMED
- Signature: ()

**Attributes and Metadata (JSON):**

{
  "callable": true
}

**Additional Topics:** User Interface, Equipment and Consumables, Graphics and Rendering

### gui.graphics_optimization_controller.optimization_controller.getRectBounds

- Type: function
- Evidence Levels: CONFIRMED
- Signature: (x, y, width, height)

**Attributes and Metadata (JSON):**

{
  "callable": true
}

**Additional Topics:** Equipment and Consumables, User Interface, Graphics and Rendering

### gui.graphics_optimization_controller.optimization_controller.getSettingsNames

- Type: function
- Evidence Levels: CONFIRMED
- Signature: (config)

**Attributes and Metadata (JSON):**

{
  "callable": true
}

**Additional Topics:** Equipment and Consumables, User Interface, Graphics and Rendering, Resources and Configuration

### gui.graphics_optimization_controller.optimization_controller.registerOptimizedViews

- Type: function
- Evidence Levels: CONFIRMED
- Signature: (optimizedViewsSettings)

**Attributes and Metadata (JSON):**

{
  "callable": true
}

**Additional Topics:** User Interface, Equipment and Consumables, Graphics and Rendering

## Relationships

- gui.graphics_optimization_controller.optimization_controller.Int32IDGenerator - **INHERITS** -> __builtin__.object (Runtime class __bases__)
- gui.graphics_optimization_controller.optimization_controller.Int32IDGenerator - **DECLARES_PROPERTY** -> gui.graphics_optimization_controller.optimization_controller.Int32IDGenerator.currSequenceID (Runtime property descriptor)
- gui.graphics_optimization_controller.optimization_controller.Int32IDGenerator - **DECLARES_METHOD** -> gui.graphics_optimization_controller.optimization_controller.Int32IDGenerator.next (Runtime class dictionary)
- gui.graphics_optimization_controller.optimization_controller.ISettingsCore - **INHERITS** -> __builtin__.object (Runtime class __bases__)
- gui.graphics_optimization_controller.optimization_controller.ISettingsCore - **DECLARES_METHOD** -> gui.graphics_optimization_controller.optimization_controller.ISettingsCore.clearStorages (Runtime class dictionary)
- gui.graphics_optimization_controller.optimization_controller.ISettingsCore - **DECLARES_PROPERTY** -> gui.graphics_optimization_controller.optimization_controller.ISettingsCore.isReady (Runtime property descriptor)
- gui.graphics_optimization_controller.optimization_controller.ISettingsCore - **DECLARES_METHOD** -> gui.graphics_optimization_controller.optimization_controller.ISettingsCore.setOverrideSettings (Runtime class dictionary)
- gui.graphics_optimization_controller.optimization_controller.ISettingsCore - **DECLARES_METHOD** -> gui.graphics_optimization_controller.optimization_controller.ISettingsCore.revertSettings (Runtime class dictionary)
- gui.graphics_optimization_controller.optimization_controller.ISettingsCore - **DECLARES_METHOD** -> gui.graphics_optimization_controller.optimization_controller.ISettingsCore.applySetting (Runtime class dictionary)
- gui.graphics_optimization_controller.optimization_controller.ISettingsCore - **DECLARES_METHOD** -> gui.graphics_optimization_controller.optimization_controller.ISettingsCore.fini (Runtime class dictionary)
- gui.graphics_optimization_controller.optimization_controller.ISettingsCore - **DECLARES_METHOD** -> gui.graphics_optimization_controller.optimization_controller.ISettingsCore.applyStorages (Runtime class dictionary)
- gui.graphics_optimization_controller.optimization_controller.ISettingsCore - **DECLARES_PROPERTY** -> gui.graphics_optimization_controller.optimization_controller.ISettingsCore.interfaceScale (Runtime property descriptor)
- gui.graphics_optimization_controller.optimization_controller.ISettingsCore - **DECLARES_METHOD** -> gui.graphics_optimization_controller.optimization_controller.ISettingsCore.packSettings (Runtime class dictionary)
- gui.graphics_optimization_controller.optimization_controller.ISettingsCore - **DECLARES_METHOD** -> gui.graphics_optimization_controller.optimization_controller.ISettingsCore.isSettingChanged (Runtime class dictionary)
- gui.graphics_optimization_controller.optimization_controller.ISettingsCore - **DECLARES_METHOD** -> gui.graphics_optimization_controller.optimization_controller.ISettingsCore.clear (Runtime class dictionary)
- gui.graphics_optimization_controller.optimization_controller.ISettingsCore - **DECLARES_PROPERTY** -> gui.graphics_optimization_controller.optimization_controller.ISettingsCore.serverSettings (Runtime property descriptor)
- gui.graphics_optimization_controller.optimization_controller.ISettingsCore - **DECLARES_METHOD** -> gui.graphics_optimization_controller.optimization_controller.ISettingsCore.init (Runtime class dictionary)
- gui.graphics_optimization_controller.optimization_controller.ISettingsCore - **DECLARES_METHOD** -> gui.graphics_optimization_controller.optimization_controller.ISettingsCore.previewSetting (Runtime class dictionary)
- gui.graphics_optimization_controller.optimization_controller.ISettingsCore - **DECLARES_METHOD** -> gui.graphics_optimization_controller.optimization_controller.ISettingsCore.unsetOverrideSettings (Runtime class dictionary)
- gui.graphics_optimization_controller.optimization_controller.ISettingsCore - **DECLARES_METHOD** -> gui.graphics_optimization_controller.optimization_controller.ISettingsCore.getSetting (Runtime class dictionary)
- gui.graphics_optimization_controller.optimization_controller.ISettingsCore - **DECLARES_METHOD** -> gui.graphics_optimization_controller.optimization_controller.ISettingsCore.getApplyMethod (Runtime class dictionary)
- gui.graphics_optimization_controller.optimization_controller.ISettingsCore - **DECLARES_PROPERTY** -> gui.graphics_optimization_controller.optimization_controller.ISettingsCore.storages (Runtime property descriptor)
- gui.graphics_optimization_controller.optimization_controller.ISettingsCore - **DECLARES_PROPERTY** -> gui.graphics_optimization_controller.optimization_controller.ISettingsCore.options (Runtime property descriptor)
- gui.graphics_optimization_controller.optimization_controller.ISettingsCore - **DECLARES_METHOD** -> gui.graphics_optimization_controller.optimization_controller.ISettingsCore.applySettings (Runtime class dictionary)
- gui.graphics_optimization_controller.optimization_controller.ISettingsCore - **DECLARES_METHOD** -> gui.graphics_optimization_controller.optimization_controller.ISettingsCore.confirmChanges (Runtime class dictionary)
- gui.graphics_optimization_controller.optimization_controller - **IMPORTS** -> helpers.dependency (Runtime module namespace reference)
- gui.graphics_optimization_controller.optimization_controller - **IMPORTS** -> GUI (Runtime module namespace reference)
- gui.graphics_optimization_controller.optimization_controller.EVENT_BUS_SCOPE - **INHERITS** -> __builtin__.object (Runtime class __bases__)
- gui.graphics_optimization_controller.optimization_controller - **EXPOSES_RUNTIME_INSTANCE** -> BWLogging.BWLogger (Instance found in module global namespace)
- gui.graphics_optimization_controller.optimization_controller.IGraphicsOptimizationController - **INHERITS** -> skeletons.gui.game_control.IGameController (Runtime class __bases__)
- gui.graphics_optimization_controller.optimization_controller.IGraphicsOptimizationController - **DECLARES_METHOD** -> gui.graphics_optimization_controller.optimization_controller.IGraphicsOptimizationController.unregisterOptimizationArea (Runtime class dictionary)
- gui.graphics_optimization_controller.optimization_controller.IGraphicsOptimizationController - **DECLARES_METHOD** -> gui.graphics_optimization_controller.optimization_controller.IGraphicsOptimizationController.updateOptimizationArea (Runtime class dictionary)
- gui.graphics_optimization_controller.optimization_controller.IGraphicsOptimizationController - **DECLARES_METHOD** -> gui.graphics_optimization_controller.optimization_controller.IGraphicsOptimizationController.updateConfig (Runtime class dictionary)
- gui.graphics_optimization_controller.optimization_controller.IGraphicsOptimizationController - **DECLARES_METHOD** -> gui.graphics_optimization_controller.optimization_controller.IGraphicsOptimizationController.isOptimizationAvailable (Runtime class dictionary)
- gui.graphics_optimization_controller.optimization_controller.IGraphicsOptimizationController - **DECLARES_METHOD** -> gui.graphics_optimization_controller.optimization_controller.IGraphicsOptimizationController.registerOptimizationArea (Runtime class dictionary)
- gui.graphics_optimization_controller.optimization_controller.IGraphicsOptimizationController - **DECLARES_METHOD** -> gui.graphics_optimization_controller.optimization_controller.IGraphicsOptimizationController.getConfig (Runtime class dictionary)
- gui.graphics_optimization_controller.optimization_controller.IGraphicsOptimizationController - **DECLARES_METHOD** -> gui.graphics_optimization_controller.optimization_controller.IGraphicsOptimizationController.getEnable (Runtime class dictionary)
- gui.graphics_optimization_controller.optimization_controller.IGraphicsOptimizationController - **DECLARES_METHOD** -> gui.graphics_optimization_controller.optimization_controller.IGraphicsOptimizationController.switchOptimizationEnabled (Runtime class dictionary)
- gui.graphics_optimization_controller.optimization_controller.IGraphicsOptimizationController - **DECLARES_METHOD** -> gui.graphics_optimization_controller.optimization_controller.IGraphicsOptimizationController.isOptimizationEnabled (Runtime class dictionary)
- gui.graphics_optimization_controller.optimization_controller - **IMPORTS** -> gui.shared.events (Runtime module namespace reference)
- gui.graphics_optimization_controller.optimization_controller - **IMPORTS** -> logging (Runtime module namespace reference)
- gui.graphics_optimization_controller.optimization_controller.GraphicsOptimizationController - **INHERITS** -> skeletons.gui.game_control.IGraphicsOptimizationController (Runtime class __bases__)
- gui.graphics_optimization_controller.optimization_controller.GraphicsOptimizationController - **DECLARES_METHOD** -> gui.graphics_optimization_controller.optimization_controller.GraphicsOptimizationController.getEnable (Runtime class dictionary)
- gui.graphics_optimization_controller.optimization_controller.GraphicsOptimizationController - **DECLARES_METHOD** -> gui.graphics_optimization_controller.optimization_controller.GraphicsOptimizationController._GraphicsOptimizationController__handleGuiVisibility (Runtime class dictionary)
- gui.graphics_optimization_controller.optimization_controller.GraphicsOptimizationController - **DECLARES_METHOD** -> gui.graphics_optimization_controller.optimization_controller.GraphicsOptimizationController.updateOptimizationArea (Runtime class dictionary)
- gui.graphics_optimization_controller.optimization_controller.GraphicsOptimizationController - **DECLARES_METHOD** -> gui.graphics_optimization_controller.optimization_controller.GraphicsOptimizationController.isOptimizationAvailable (Runtime class dictionary)
- gui.graphics_optimization_controller.optimization_controller.GraphicsOptimizationController - **DECLARES_METHOD** -> gui.graphics_optimization_controller.optimization_controller.GraphicsOptimizationController.fini (Runtime class dictionary)
- gui.graphics_optimization_controller.optimization_controller.GraphicsOptimizationController - **DECLARES_METHOD** -> gui.graphics_optimization_controller.optimization_controller.GraphicsOptimizationController._GraphicsOptimizationController__onSettingsChanged (Runtime class dictionary)
- gui.graphics_optimization_controller.optimization_controller.GraphicsOptimizationController - **DECLARES_METHOD** -> gui.graphics_optimization_controller.optimization_controller.GraphicsOptimizationController.isOptimizationEnabled (Runtime class dictionary)
- gui.graphics_optimization_controller.optimization_controller.GraphicsOptimizationController - **DECLARES_METHOD** -> gui.graphics_optimization_controller.optimization_controller.GraphicsOptimizationController.unregisterOptimizationArea (Runtime class dictionary)
- gui.graphics_optimization_controller.optimization_controller.GraphicsOptimizationController - **DECLARES_METHOD** -> gui.graphics_optimization_controller.optimization_controller.GraphicsOptimizationController.updateConfig (Runtime class dictionary)
- gui.graphics_optimization_controller.optimization_controller.GraphicsOptimizationController - **DECLARES_METHOD** -> gui.graphics_optimization_controller.optimization_controller.GraphicsOptimizationController.switchOptimizationEnabled (Runtime class dictionary)
- gui.graphics_optimization_controller.optimization_controller.GraphicsOptimizationController - **DECLARES_METHOD** -> gui.graphics_optimization_controller.optimization_controller.GraphicsOptimizationController.init (Runtime class dictionary)
- gui.graphics_optimization_controller.optimization_controller.GraphicsOptimizationController - **DECLARES_METHOD** -> gui.graphics_optimization_controller.optimization_controller.GraphicsOptimizationController.registerOptimizationArea (Runtime class dictionary)
- gui.graphics_optimization_controller.optimization_controller.GraphicsOptimizationController - **DECLARES_METHOD** -> gui.graphics_optimization_controller.optimization_controller.GraphicsOptimizationController.getConfig (Runtime class dictionary)
- gui.graphics_optimization_controller.optimization_controller - **IMPORTS** -> Event (Runtime module namespace reference)