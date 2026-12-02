# skeletons.ui_logging

- **Source:** REPL
- **Source Status:** CONFIRMED
- **Topic:** Animation
- **Identifier:** REPL://module/skeletons.ui_logging
- **Objects:** 12
- **Updated:** 2026-12-02 11:22:49

## Objects

### skeletons.ui_logging

- Type: module
- Evidence Levels: CONFIRMED

**Representation:**

scripts/client/skeletons/ui_logging.pyc

**Attributes and Metadata (JSON):**

{
  "attribute_count": 10, 
  "attribute_names": [
    "IUILoggingCore", 
    "IUILoggingListener", 
    "absolute_import", 
    "typing"
  ]
}

**Additional Topics:** Equipment and Consumables, Logging and Diagnostics

### skeletons.ui_logging.IUILoggingCore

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

### skeletons.ui_logging.IUILoggingCore.ensureSession

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "skeletons.ui_logging.IUILoggingCore"
}

**Additional Topics:** Equipment and Consumables, Logging and Diagnostics

### skeletons.ui_logging.IUILoggingCore.fini

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "skeletons.ui_logging.IUILoggingCore"
}

**Additional Topics:** Equipment and Consumables, Logging and Diagnostics

### skeletons.ui_logging.IUILoggingCore.init

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "skeletons.ui_logging.IUILoggingCore"
}

**Additional Topics:** Equipment and Consumables, Logging and Diagnostics

### skeletons.ui_logging.IUILoggingCore.isFeatureEnabled

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, feature)

**Attributes and Metadata (JSON):**

{
  "owner_class": "skeletons.ui_logging.IUILoggingCore"
}

**Additional Topics:** Equipment and Consumables, Logging and Diagnostics

### skeletons.ui_logging.IUILoggingCore.log

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, feature, group, action, loglevel, **params)

**Attributes and Metadata (JSON):**

{
  "owner_class": "skeletons.ui_logging.IUILoggingCore"
}

**Additional Topics:** Logging and Diagnostics, Equipment and Consumables

### skeletons.ui_logging.IUILoggingCore.logImmediately

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, feature, group, action, loglevel, **params)

**Attributes and Metadata (JSON):**

{
  "owner_class": "skeletons.ui_logging.IUILoggingCore"
}

**Additional Topics:** Equipment and Consumables, Logging and Diagnostics

### skeletons.ui_logging.IUILoggingCore.send

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "skeletons.ui_logging.IUILoggingCore"
}

**Additional Topics:** Equipment and Consumables, Logging and Diagnostics

### skeletons.ui_logging.IUILoggingCore.start

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "skeletons.ui_logging.IUILoggingCore"
}

**Additional Topics:** Equipment and Consumables, Logging and Diagnostics

### skeletons.ui_logging.IUILoggingListener

- Type: class
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "attribute_count": 5, 
  "attribute_names": [
    "fini"
  ], 
  "bases": [
    "__builtin__.object"
  ]
}

**Additional Topics:** Equipment and Consumables, Events and Handlers, Logging and Diagnostics

### skeletons.ui_logging.IUILoggingListener.fini

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "skeletons.ui_logging.IUILoggingListener"
}

**Additional Topics:** Equipment and Consumables, Events and Handlers, Logging and Diagnostics

## Relationships

- skeletons.ui_logging.IUILoggingListener - **INHERITS** -> __builtin__.object (Runtime class __bases__)
- skeletons.ui_logging.IUILoggingListener - **DECLARES_METHOD** -> skeletons.ui_logging.IUILoggingListener.fini (Runtime class dictionary)
- skeletons.ui_logging.IUILoggingCore - **INHERITS** -> __builtin__.object (Runtime class __bases__)
- skeletons.ui_logging.IUILoggingCore - **DECLARES_METHOD** -> skeletons.ui_logging.IUILoggingCore.isFeatureEnabled (Runtime class dictionary)
- skeletons.ui_logging.IUILoggingCore - **DECLARES_METHOD** -> skeletons.ui_logging.IUILoggingCore.log (Runtime class dictionary)
- skeletons.ui_logging.IUILoggingCore - **DECLARES_METHOD** -> skeletons.ui_logging.IUILoggingCore.send (Runtime class dictionary)
- skeletons.ui_logging.IUILoggingCore - **DECLARES_METHOD** -> skeletons.ui_logging.IUILoggingCore.fini (Runtime class dictionary)
- skeletons.ui_logging.IUILoggingCore - **DECLARES_METHOD** -> skeletons.ui_logging.IUILoggingCore.start (Runtime class dictionary)
- skeletons.ui_logging.IUILoggingCore - **DECLARES_METHOD** -> skeletons.ui_logging.IUILoggingCore.init (Runtime class dictionary)
- skeletons.ui_logging.IUILoggingCore - **DECLARES_METHOD** -> skeletons.ui_logging.IUILoggingCore.ensureSession (Runtime class dictionary)
- skeletons.ui_logging.IUILoggingCore - **DECLARES_METHOD** -> skeletons.ui_logging.IUILoggingCore.logImmediately (Runtime class dictionary)
- skeletons.ui_logging - **IMPORTS** -> typing (Runtime module namespace reference)