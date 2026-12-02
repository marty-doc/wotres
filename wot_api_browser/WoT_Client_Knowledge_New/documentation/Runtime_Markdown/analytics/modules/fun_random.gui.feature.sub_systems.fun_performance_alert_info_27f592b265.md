# fun_random.gui.feature.sub_systems.fun_performance_alert_info

- **Source:** REPL
- **Source Status:** CONFIRMED
- **Topic:** Statistics and Analytics
- **Identifier:** REPL://module/fun_random.gui.feature.sub_systems.fun_performance_alert_info
- **Objects:** 15
- **Updated:** 2026-12-02 10:59:26

## Objects

### fun_random.gui.feature.sub_systems.fun_performance_alert_info

- Type: module
- Evidence Levels: CONFIRMED

**Representation:**

fun_random/scripts/client/fun_random/gui/feature/sub_systems/fun_performance_alert_info.pyc

**Attributes and Metadata (JSON):**

{
  "attribute_count": 17, 
  "attribute_names": [
    "FunPerformanceParameter", 
    "GraphicsPresetAnalyzerHandler", 
    "HighPerformanceGroupHandler", 
    "MediumPerformanceGroupHandler", 
    "PerformanceAlertInfo", 
    "PerformanceGroup", 
    "RenderPipelineAnalyzerHandler", 
    "_ALERT_HANDLERS", 
    "_logger", 
    "absolute_import", 
    "logging"
  ]
}

**Additional Topics:** Equipment and Consumables, User Interface, Platform and System Integration

### fun_random.gui.feature.sub_systems.fun_performance_alert_info.FunPerformanceParameter

- Type: class
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "attribute_count": 9, 
  "attribute_names": [
    "ALL", 
    "HIGH_RISK", 
    "MEDIUM_RISK", 
    "RECOMMENDED_GRAPHICS_PRESET", 
    "RENDER_PIPELINE"
  ], 
  "bases": [
    "__builtin__.object"
  ]
}

**Additional Topics:** Equipment and Consumables, User Interface, Platform and System Integration

### fun_random.gui.feature.sub_systems.fun_performance_alert_info.GraphicsPresetAnalyzerHandler

- Type: class
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "attribute_count": 4, 
  "attribute_names": [
    "_GraphicsPresetAnalyzerHandler__ALERT_LEVELS_KEYS", 
    "analyze"
  ], 
  "bases": [
    "fun_random.gui.feature.sub_systems.fun_performance_analyzers.IPerformanceAlertHandler"
  ]
}

**Additional Topics:** Equipment and Consumables, Events and Handlers, User Interface, Platform and System Integration

### fun_random.gui.feature.sub_systems.fun_performance_alert_info.GraphicsPresetAnalyzerHandler.analyze

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "fun_random.gui.feature.sub_systems.fun_performance_alert_info.GraphicsPresetAnalyzerHandler"
}

**Additional Topics:** Equipment and Consumables, Events and Handlers, User Interface, Platform and System Integration

### fun_random.gui.feature.sub_systems.fun_performance_alert_info.HighPerformanceGroupHandler

- Type: class
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "attribute_count": 3, 
  "attribute_names": [
    "analyze"
  ], 
  "bases": [
    "fun_random.gui.feature.sub_systems.fun_performance_analyzers.IPerformanceAlertHandler"
  ]
}

**Additional Topics:** Equipment and Consumables, Events and Handlers, User Interface, Platform and System Integration

### fun_random.gui.feature.sub_systems.fun_performance_alert_info.HighPerformanceGroupHandler.analyze

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "fun_random.gui.feature.sub_systems.fun_performance_alert_info.HighPerformanceGroupHandler"
}

**Additional Topics:** Equipment and Consumables, Events and Handlers, User Interface, Platform and System Integration

### fun_random.gui.feature.sub_systems.fun_performance_alert_info.MediumPerformanceGroupHandler

- Type: class
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "attribute_count": 3, 
  "attribute_names": [
    "analyze"
  ], 
  "bases": [
    "fun_random.gui.feature.sub_systems.fun_performance_analyzers.IPerformanceAlertHandler"
  ]
}

**Additional Topics:** Equipment and Consumables, Events and Handlers, User Interface, Platform and System Integration

### fun_random.gui.feature.sub_systems.fun_performance_alert_info.MediumPerformanceGroupHandler.analyze

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "fun_random.gui.feature.sub_systems.fun_performance_alert_info.MediumPerformanceGroupHandler"
}

**Additional Topics:** Equipment and Consumables, Events and Handlers, User Interface, Platform and System Integration

### fun_random.gui.feature.sub_systems.fun_performance_alert_info.PerformanceAlertInfo

- Type: class
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "attribute_count": 8, 
  "attribute_names": [
    "_DEFAULT_ALERT_GROUP", 
    "_analyzeClientSystem", 
    "performanceGroup"
  ], 
  "bases": [
    "__builtin__.object"
  ]
}

**Additional Topics:** Equipment and Consumables, User Interface, Platform and System Integration

### fun_random.gui.feature.sub_systems.fun_performance_alert_info.PerformanceAlertInfo._analyzeClientSystem

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, alertType)

**Attributes and Metadata (JSON):**

{
  "owner_class": "fun_random.gui.feature.sub_systems.fun_performance_alert_info.PerformanceAlertInfo"
}

**Additional Topics:** Client-Server Communication, Equipment and Consumables, User Interface, Platform and System Integration

### fun_random.gui.feature.sub_systems.fun_performance_alert_info.PerformanceAlertInfo.performanceGroup

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "fun_random.gui.feature.sub_systems.fun_performance_alert_info.PerformanceAlertInfo"
}

**Additional Topics:** Equipment and Consumables, User Interface, Platform and System Integration

### fun_random.gui.feature.sub_systems.fun_performance_alert_info.PerformanceGroup

- Type: class
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "attribute_count": 7, 
  "attribute_names": [
    "HIGH_RISK", 
    "LOW_RISK", 
    "MEDIUM_RISK"
  ], 
  "bases": [
    "__builtin__.object"
  ]
}

**Additional Topics:** Equipment and Consumables, User Interface, Platform and System Integration

### fun_random.gui.feature.sub_systems.fun_performance_alert_info.RenderPipelineAnalyzerHandler

- Type: class
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "attribute_count": 3, 
  "attribute_names": [
    "analyze"
  ], 
  "bases": [
    "fun_random.gui.feature.sub_systems.fun_performance_analyzers.IPerformanceAlertHandler"
  ]
}

**Additional Topics:** Equipment and Consumables, Events and Handlers, User Interface, Platform and System Integration

### fun_random.gui.feature.sub_systems.fun_performance_alert_info.RenderPipelineAnalyzerHandler.analyze

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "fun_random.gui.feature.sub_systems.fun_performance_alert_info.RenderPipelineAnalyzerHandler"
}

**Additional Topics:** Equipment and Consumables, Events and Handlers, User Interface, Platform and System Integration

### fun_random.gui.feature.sub_systems.fun_performance_alert_info._logger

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
      "type": "logging.RootLogger"
    }, 
    {
      "name": "level", 
      "type": "__builtin__.int"
    }
  ], 
  "class": "BWLogging.BWLogger"
}

**Additional Topics:** Equipment and Consumables, User Interface, Logging and Diagnostics, Platform and System Integration

## Relationships

- fun_random.gui.feature.sub_systems.fun_performance_alert_info.HighPerformanceGroupHandler - **INHERITS** -> fun_random.gui.feature.sub_systems.fun_performance_analyzers.IPerformanceAlertHandler (Runtime class __bases__)
- fun_random.gui.feature.sub_systems.fun_performance_alert_info.HighPerformanceGroupHandler - **DECLARES_METHOD** -> fun_random.gui.feature.sub_systems.fun_performance_alert_info.HighPerformanceGroupHandler.analyze (Runtime class dictionary)
- fun_random.gui.feature.sub_systems.fun_performance_alert_info.FunPerformanceParameter - **INHERITS** -> __builtin__.object (Runtime class __bases__)
- fun_random.gui.feature.sub_systems.fun_performance_alert_info - **IMPORTS** -> logging (Runtime module namespace reference)
- fun_random.gui.feature.sub_systems.fun_performance_alert_info.RenderPipelineAnalyzerHandler - **INHERITS** -> fun_random.gui.feature.sub_systems.fun_performance_analyzers.IPerformanceAlertHandler (Runtime class __bases__)
- fun_random.gui.feature.sub_systems.fun_performance_alert_info.RenderPipelineAnalyzerHandler - **DECLARES_METHOD** -> fun_random.gui.feature.sub_systems.fun_performance_alert_info.RenderPipelineAnalyzerHandler.analyze (Runtime class dictionary)
- fun_random.gui.feature.sub_systems.fun_performance_alert_info.PerformanceAlertInfo - **INHERITS** -> __builtin__.object (Runtime class __bases__)
- fun_random.gui.feature.sub_systems.fun_performance_alert_info.PerformanceAlertInfo - **DECLARES_PROPERTY** -> fun_random.gui.feature.sub_systems.fun_performance_alert_info.PerformanceAlertInfo.performanceGroup (Runtime property descriptor)
- fun_random.gui.feature.sub_systems.fun_performance_alert_info.PerformanceAlertInfo - **DECLARES_METHOD** -> fun_random.gui.feature.sub_systems.fun_performance_alert_info.PerformanceAlertInfo._analyzeClientSystem (Runtime class dictionary)
- fun_random.gui.feature.sub_systems.fun_performance_alert_info.GraphicsPresetAnalyzerHandler - **INHERITS** -> fun_random.gui.feature.sub_systems.fun_performance_analyzers.IPerformanceAlertHandler (Runtime class __bases__)
- fun_random.gui.feature.sub_systems.fun_performance_alert_info.GraphicsPresetAnalyzerHandler - **DECLARES_METHOD** -> fun_random.gui.feature.sub_systems.fun_performance_alert_info.GraphicsPresetAnalyzerHandler.analyze (Runtime class dictionary)
- fun_random.gui.feature.sub_systems.fun_performance_alert_info - **EXPOSES_RUNTIME_INSTANCE** -> BWLogging.BWLogger (Instance found in module global namespace)
- fun_random.gui.feature.sub_systems.fun_performance_alert_info.PerformanceGroup - **INHERITS** -> __builtin__.object (Runtime class __bases__)
- fun_random.gui.feature.sub_systems.fun_performance_alert_info.MediumPerformanceGroupHandler - **INHERITS** -> fun_random.gui.feature.sub_systems.fun_performance_analyzers.IPerformanceAlertHandler (Runtime class __bases__)
- fun_random.gui.feature.sub_systems.fun_performance_alert_info.MediumPerformanceGroupHandler - **DECLARES_METHOD** -> fun_random.gui.feature.sub_systems.fun_performance_alert_info.MediumPerformanceGroupHandler.analyze (Runtime class dictionary)