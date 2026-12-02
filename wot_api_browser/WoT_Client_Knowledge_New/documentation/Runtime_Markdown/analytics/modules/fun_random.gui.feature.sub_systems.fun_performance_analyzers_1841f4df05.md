# fun_random.gui.feature.sub_systems.fun_performance_analyzers

- **Source:** REPL
- **Source Status:** CONFIRMED
- **Topic:** Statistics and Analytics
- **Identifier:** REPL://module/fun_random.gui.feature.sub_systems.fun_performance_analyzers
- **Objects:** 13
- **Updated:** 2026-12-02 10:59:26

## Objects

### fun_random.gui.feature.sub_systems.fun_performance_analyzers

- Type: module
- Evidence Levels: CONFIRMED

**Representation:**

fun_random/scripts/client/fun_random/gui/feature/sub_systems/fun_performance_analyzers.pyc

**Attributes and Metadata (JSON):**

{
  "attribute_count": 15, 
  "attribute_names": [
    "BigWorld", 
    "GraphicsPresetAnalyzerHandler", 
    "HighPerformanceGroupHandler", 
    "IPerformanceAlertHandler", 
    "MediumPerformanceGroupHandler", 
    "PerformanceGroup", 
    "RenderPipelineAnalyzerHandler", 
    "absolute_import", 
    "isLowPreset"
  ]
}

**Additional Topics:** Equipment and Consumables, User Interface, Platform and System Integration

### fun_random.gui.feature.sub_systems.fun_performance_analyzers.GraphicsPresetAnalyzerHandler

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

### fun_random.gui.feature.sub_systems.fun_performance_analyzers.GraphicsPresetAnalyzerHandler.analyze

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "fun_random.gui.feature.sub_systems.fun_performance_analyzers.GraphicsPresetAnalyzerHandler"
}

**Additional Topics:** Equipment and Consumables, Events and Handlers, User Interface, Platform and System Integration

### fun_random.gui.feature.sub_systems.fun_performance_analyzers.HighPerformanceGroupHandler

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

### fun_random.gui.feature.sub_systems.fun_performance_analyzers.HighPerformanceGroupHandler.analyze

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "fun_random.gui.feature.sub_systems.fun_performance_analyzers.HighPerformanceGroupHandler"
}

**Additional Topics:** Equipment and Consumables, Events and Handlers, User Interface, Platform and System Integration

### fun_random.gui.feature.sub_systems.fun_performance_analyzers.IPerformanceAlertHandler

- Type: class
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "attribute_count": 5, 
  "attribute_names": [
    "analyze"
  ], 
  "bases": [
    "__builtin__.object"
  ]
}

**Additional Topics:** Equipment and Consumables, Events and Handlers, User Interface, Platform and System Integration

### fun_random.gui.feature.sub_systems.fun_performance_analyzers.IPerformanceAlertHandler.analyze

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "fun_random.gui.feature.sub_systems.fun_performance_analyzers.IPerformanceAlertHandler"
}

**Additional Topics:** Equipment and Consumables, Events and Handlers, User Interface, Platform and System Integration

### fun_random.gui.feature.sub_systems.fun_performance_analyzers.MediumPerformanceGroupHandler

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

### fun_random.gui.feature.sub_systems.fun_performance_analyzers.MediumPerformanceGroupHandler.analyze

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "fun_random.gui.feature.sub_systems.fun_performance_analyzers.MediumPerformanceGroupHandler"
}

**Additional Topics:** Equipment and Consumables, Events and Handlers, User Interface, Platform and System Integration

### fun_random.gui.feature.sub_systems.fun_performance_analyzers.PerformanceGroup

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

### fun_random.gui.feature.sub_systems.fun_performance_analyzers.RenderPipelineAnalyzerHandler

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

### fun_random.gui.feature.sub_systems.fun_performance_analyzers.RenderPipelineAnalyzerHandler.analyze

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "fun_random.gui.feature.sub_systems.fun_performance_analyzers.RenderPipelineAnalyzerHandler"
}

**Additional Topics:** Equipment and Consumables, Events and Handlers, User Interface, Platform and System Integration

### fun_random.gui.feature.sub_systems.fun_performance_analyzers.isLowPreset

- Type: function
- Evidence Levels: CONFIRMED
- Signature: ()

**Attributes and Metadata (JSON):**

{
  "callable": true
}

**Additional Topics:** Equipment and Consumables, User Interface, Platform and System Integration

## Relationships

- fun_random.gui.feature.sub_systems.fun_performance_analyzers.HighPerformanceGroupHandler - **INHERITS** -> fun_random.gui.feature.sub_systems.fun_performance_analyzers.IPerformanceAlertHandler (Runtime class __bases__)
- fun_random.gui.feature.sub_systems.fun_performance_analyzers.HighPerformanceGroupHandler - **DECLARES_METHOD** -> fun_random.gui.feature.sub_systems.fun_performance_analyzers.HighPerformanceGroupHandler.analyze (Runtime class dictionary)
- fun_random.gui.feature.sub_systems.fun_performance_analyzers.RenderPipelineAnalyzerHandler - **INHERITS** -> fun_random.gui.feature.sub_systems.fun_performance_analyzers.IPerformanceAlertHandler (Runtime class __bases__)
- fun_random.gui.feature.sub_systems.fun_performance_analyzers.RenderPipelineAnalyzerHandler - **DECLARES_METHOD** -> fun_random.gui.feature.sub_systems.fun_performance_analyzers.RenderPipelineAnalyzerHandler.analyze (Runtime class dictionary)
- fun_random.gui.feature.sub_systems.fun_performance_analyzers.GraphicsPresetAnalyzerHandler - **INHERITS** -> fun_random.gui.feature.sub_systems.fun_performance_analyzers.IPerformanceAlertHandler (Runtime class __bases__)
- fun_random.gui.feature.sub_systems.fun_performance_analyzers.GraphicsPresetAnalyzerHandler - **DECLARES_METHOD** -> fun_random.gui.feature.sub_systems.fun_performance_analyzers.GraphicsPresetAnalyzerHandler.analyze (Runtime class dictionary)
- fun_random.gui.feature.sub_systems.fun_performance_analyzers.PerformanceGroup - **INHERITS** -> __builtin__.object (Runtime class __bases__)
- fun_random.gui.feature.sub_systems.fun_performance_analyzers.IPerformanceAlertHandler - **INHERITS** -> __builtin__.object (Runtime class __bases__)
- fun_random.gui.feature.sub_systems.fun_performance_analyzers.IPerformanceAlertHandler - **DECLARES_METHOD** -> fun_random.gui.feature.sub_systems.fun_performance_analyzers.IPerformanceAlertHandler.analyze (Runtime class dictionary)
- fun_random.gui.feature.sub_systems.fun_performance_analyzers.MediumPerformanceGroupHandler - **INHERITS** -> fun_random.gui.feature.sub_systems.fun_performance_analyzers.IPerformanceAlertHandler (Runtime class __bases__)
- fun_random.gui.feature.sub_systems.fun_performance_analyzers.MediumPerformanceGroupHandler - **DECLARES_METHOD** -> fun_random.gui.feature.sub_systems.fun_performance_analyzers.MediumPerformanceGroupHandler.analyze (Runtime class dictionary)
- fun_random.gui.feature.sub_systems.fun_performance_analyzers - **IMPORTS** -> BigWorld (Runtime module namespace reference)