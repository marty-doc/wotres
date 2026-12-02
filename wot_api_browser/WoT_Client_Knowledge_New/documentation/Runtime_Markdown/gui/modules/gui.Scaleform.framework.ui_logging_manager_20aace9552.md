# gui.Scaleform.framework.ui_logging_manager

- **Source:** REPL
- **Source Status:** CONFIRMED
- **Topic:** User Interface
- **Identifier:** REPL://module/gui.Scaleform.framework.ui_logging_manager
- **Objects:** 16
- **Updated:** 2026-12-02 11:03:30

## Objects

### gui.Scaleform.framework.ui_logging_manager

- Type: module
- Evidence Levels: CONFIRMED

**Representation:**

scripts/client/gui/Scaleform/framework/ui_logging_manager.pyc

**Attributes and Metadata (JSON):**

{
  "attribute_count": 13, 
  "attribute_names": [
    "IUILoggingCore", 
    "UILoggerManager", 
    "UILoggerManagerMeta", 
    "absolute_import", 
    "dependency", 
    "flashObject2Dict", 
    "noexcept"
  ]
}

**Additional Topics:** Equipment and Consumables, Logging and Diagnostics

### gui.Scaleform.framework.ui_logging_manager.IUILoggingCore

- Type: class
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "attribute_count": 12, 
  "attribute_names": [
    "ensureSession", 
    "fini", 
    "init", 
    "isFeatureEnabled", 
    "log", 
    "logImmediately", 
    "send", 
    "start"
  ], 
  "bases": [
    "__builtin__.object"
  ]
}

**Additional Topics:** Equipment and Consumables, Logging and Diagnostics

### gui.Scaleform.framework.ui_logging_manager.IUILoggingCore.ensureSession

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.framework.ui_logging_manager.IUILoggingCore"
}

**Additional Topics:** Equipment and Consumables, Logging and Diagnostics

### gui.Scaleform.framework.ui_logging_manager.IUILoggingCore.fini

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.framework.ui_logging_manager.IUILoggingCore"
}

**Additional Topics:** Equipment and Consumables, Logging and Diagnostics

### gui.Scaleform.framework.ui_logging_manager.IUILoggingCore.init

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.framework.ui_logging_manager.IUILoggingCore"
}

**Additional Topics:** Equipment and Consumables, Logging and Diagnostics

### gui.Scaleform.framework.ui_logging_manager.IUILoggingCore.isFeatureEnabled

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, feature)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.framework.ui_logging_manager.IUILoggingCore"
}

**Additional Topics:** Equipment and Consumables, Logging and Diagnostics

### gui.Scaleform.framework.ui_logging_manager.IUILoggingCore.log

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, feature, group, action, loglevel, **params)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.framework.ui_logging_manager.IUILoggingCore"
}

**Additional Topics:** Logging and Diagnostics, Equipment and Consumables

### gui.Scaleform.framework.ui_logging_manager.IUILoggingCore.logImmediately

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, feature, group, action, loglevel, **params)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.framework.ui_logging_manager.IUILoggingCore"
}

**Additional Topics:** Equipment and Consumables, Logging and Diagnostics

### gui.Scaleform.framework.ui_logging_manager.IUILoggingCore.send

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.framework.ui_logging_manager.IUILoggingCore"
}

**Additional Topics:** Equipment and Consumables, Logging and Diagnostics

### gui.Scaleform.framework.ui_logging_manager.IUILoggingCore.start

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.framework.ui_logging_manager.IUILoggingCore"
}

**Additional Topics:** Equipment and Consumables, Logging and Diagnostics

### gui.Scaleform.framework.ui_logging_manager.UILoggerManager

- Type: class
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "attribute_count": 4, 
  "attribute_names": [
    "_logger", 
    "onLog"
  ], 
  "bases": [
    "gui.Scaleform.framework.entities.abstract.UILoggerManagerMeta.UILoggerManagerMeta"
  ]
}

**Additional Topics:** Logging and Diagnostics, Equipment and Consumables

### gui.Scaleform.framework.ui_logging_manager.UILoggerManager.onLog

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (*args, **kwArgs)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.framework.ui_logging_manager.UILoggerManager"
}

**Additional Topics:** Logging and Diagnostics, Equipment and Consumables

### gui.Scaleform.framework.ui_logging_manager.UILoggerManagerMeta

- Type: class
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "attribute_count": 3, 
  "attribute_names": [
    "onLog"
  ], 
  "bases": [
    "gui.Scaleform.framework.entities.BaseDAAPIComponent.BaseDAAPIComponent"
  ]
}

**Additional Topics:** Logging and Diagnostics, Equipment and Consumables

### gui.Scaleform.framework.ui_logging_manager.UILoggerManagerMeta.onLog

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, feature, group, action, logLevel, params)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.framework.ui_logging_manager.UILoggerManagerMeta"
}

**Additional Topics:** Logging and Diagnostics, Equipment and Consumables

### gui.Scaleform.framework.ui_logging_manager.flashObject2Dict

- Type: function
- Evidence Levels: CONFIRMED
- Signature: (obj)

**Attributes and Metadata (JSON):**

{
  "callable": true
}

### gui.Scaleform.framework.ui_logging_manager.noexcept

- Type: function
- Evidence Levels: CONFIRMED
- Signature: (func)

**Attributes and Metadata (JSON):**

{
  "callable": true
}

**Additional Topics:** Equipment and Consumables, Logging and Diagnostics

## Relationships

- gui.Scaleform.framework.ui_logging_manager.IUILoggingCore - **INHERITS** -> __builtin__.object (Runtime class __bases__)
- gui.Scaleform.framework.ui_logging_manager.IUILoggingCore - **DECLARES_METHOD** -> gui.Scaleform.framework.ui_logging_manager.IUILoggingCore.isFeatureEnabled (Runtime class dictionary)
- gui.Scaleform.framework.ui_logging_manager.IUILoggingCore - **DECLARES_METHOD** -> gui.Scaleform.framework.ui_logging_manager.IUILoggingCore.log (Runtime class dictionary)
- gui.Scaleform.framework.ui_logging_manager.IUILoggingCore - **DECLARES_METHOD** -> gui.Scaleform.framework.ui_logging_manager.IUILoggingCore.send (Runtime class dictionary)
- gui.Scaleform.framework.ui_logging_manager.IUILoggingCore - **DECLARES_METHOD** -> gui.Scaleform.framework.ui_logging_manager.IUILoggingCore.fini (Runtime class dictionary)
- gui.Scaleform.framework.ui_logging_manager.IUILoggingCore - **DECLARES_METHOD** -> gui.Scaleform.framework.ui_logging_manager.IUILoggingCore.start (Runtime class dictionary)
- gui.Scaleform.framework.ui_logging_manager.IUILoggingCore - **DECLARES_METHOD** -> gui.Scaleform.framework.ui_logging_manager.IUILoggingCore.init (Runtime class dictionary)
- gui.Scaleform.framework.ui_logging_manager.IUILoggingCore - **DECLARES_METHOD** -> gui.Scaleform.framework.ui_logging_manager.IUILoggingCore.ensureSession (Runtime class dictionary)
- gui.Scaleform.framework.ui_logging_manager.IUILoggingCore - **DECLARES_METHOD** -> gui.Scaleform.framework.ui_logging_manager.IUILoggingCore.logImmediately (Runtime class dictionary)
- gui.Scaleform.framework.ui_logging_manager.UILoggerManager - **INHERITS** -> gui.Scaleform.framework.entities.abstract.UILoggerManagerMeta.UILoggerManagerMeta (Runtime class __bases__)
- gui.Scaleform.framework.ui_logging_manager.UILoggerManager - **DECLARES_METHOD** -> gui.Scaleform.framework.ui_logging_manager.UILoggerManager.onLog (Runtime class dictionary)
- gui.Scaleform.framework.ui_logging_manager - **IMPORTS** -> helpers.dependency (Runtime module namespace reference)
- gui.Scaleform.framework.ui_logging_manager.UILoggerManagerMeta - **INHERITS** -> gui.Scaleform.framework.entities.BaseDAAPIComponent.BaseDAAPIComponent (Runtime class __bases__)
- gui.Scaleform.framework.ui_logging_manager.UILoggerManagerMeta - **DECLARES_METHOD** -> gui.Scaleform.framework.ui_logging_manager.UILoggerManagerMeta.onLog (Runtime class dictionary)