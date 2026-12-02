# gui.graphics_optimization_controller.utils

- **Source:** REPL
- **Source Status:** CONFIRMED
- **Topic:** Entities and Components
- **Identifier:** REPL://module/gui.graphics_optimization_controller.utils
- **Objects:** 8
- **Updated:** 2026-12-02 11:05:55

## Objects

### gui.graphics_optimization_controller.utils

- Type: module
- Evidence Levels: CONFIRMED

**Representation:**

scripts/client/gui/graphics_optimization_controller/utils.pyc

**Attributes and Metadata (JSON):**

{
  "attribute_count": 13, 
  "attribute_names": [
    "Math", 
    "OptimizationSetting", 
    "PERMANENT_SETTING_ID", 
    "getRectBounds", 
    "getSettingsNames", 
    "rescaleRectBounds", 
    "typing"
  ]
}

**Additional Topics:** Equipment and Consumables, User Interface, Graphics and Rendering

### gui.graphics_optimization_controller.utils.OptimizationSetting

- Type: class
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "attribute_count": 8, 
  "attribute_names": [
    "_OptimizationSetting__id", 
    "_OptimizationSetting__isInvert", 
    "id", 
    "isInvert"
  ], 
  "bases": [
    "__builtin__.object"
  ]
}

**Additional Topics:** Equipment and Consumables, User Interface, Graphics and Rendering

### gui.graphics_optimization_controller.utils.OptimizationSetting.id

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.graphics_optimization_controller.utils.OptimizationSetting"
}

**Additional Topics:** Equipment and Consumables, User Interface, Graphics and Rendering

### gui.graphics_optimization_controller.utils.OptimizationSetting.isInvert

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.graphics_optimization_controller.utils.OptimizationSetting"
}

**Additional Topics:** Equipment and Consumables, User Interface, Graphics and Rendering

### gui.graphics_optimization_controller.utils.PERMANENT_SETTING_ID

- Type: constant
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "value_type": "__builtin__.str"
}

**Additional Topics:** Equipment and Consumables, User Interface, Graphics and Rendering

### gui.graphics_optimization_controller.utils.getRectBounds

- Type: function
- Evidence Levels: CONFIRMED
- Signature: (x, y, width, height)

**Attributes and Metadata (JSON):**

{
  "callable": true
}

**Additional Topics:** Equipment and Consumables, User Interface, Graphics and Rendering

### gui.graphics_optimization_controller.utils.getSettingsNames

- Type: function
- Evidence Levels: CONFIRMED
- Signature: (config)

**Attributes and Metadata (JSON):**

{
  "callable": true
}

**Additional Topics:** Equipment and Consumables, User Interface, Graphics and Rendering, Resources and Configuration

### gui.graphics_optimization_controller.utils.rescaleRectBounds

- Type: function
- Evidence Levels: CONFIRMED
- Signature: (scale, x, y, width, height)

**Attributes and Metadata (JSON):**

{
  "callable": true
}

**Additional Topics:** Equipment and Consumables, User Interface, Graphics and Rendering

## Relationships

- gui.graphics_optimization_controller.utils.OptimizationSetting - **INHERITS** -> __builtin__.object (Runtime class __bases__)
- gui.graphics_optimization_controller.utils.OptimizationSetting - **DECLARES_PROPERTY** -> gui.graphics_optimization_controller.utils.OptimizationSetting.isInvert (Runtime property descriptor)
- gui.graphics_optimization_controller.utils.OptimizationSetting - **DECLARES_PROPERTY** -> gui.graphics_optimization_controller.utils.OptimizationSetting.id (Runtime property descriptor)
- gui.graphics_optimization_controller.utils - **IMPORTS** -> typing (Runtime module namespace reference)
- gui.graphics_optimization_controller.utils - **IMPORTS** -> Math (Runtime module namespace reference)