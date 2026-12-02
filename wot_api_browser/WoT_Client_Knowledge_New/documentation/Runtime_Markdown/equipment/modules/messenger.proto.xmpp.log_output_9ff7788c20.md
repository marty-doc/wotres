# messenger.proto.xmpp.log_output

- **Source:** REPL
- **Source Status:** CONFIRMED
- **Topic:** Equipment and Consumables
- **Identifier:** REPL://module/messenger.proto.xmpp.log_output
- **Objects:** 26
- **Updated:** 2026-12-02 11:22:02

## Objects

### messenger.proto.xmpp.log_output

- Type: module
- Evidence Levels: CONFIRMED

**Representation:**

scripts/client/messenger/proto/xmpp/log_output.pyc

**Attributes and Metadata (JSON):**

{
  "attribute_count": 18, 
  "attribute_names": [
    "CLIENT_LOG_AREA", 
    "CLIENT_LOG_AREA_NAMES", 
    "ConsoleLogOutput", 
    "ILogOutput", 
    "LOG_DEBUG", 
    "LOG_ERROR", 
    "LOG_WARNING", 
    "_LogOutputDecorator", 
    "absolute_import", 
    "g_logOutput", 
    "viewitems", 
    "viewvalues"
  ]
}

**Additional Topics:** Social Features and Communication

### messenger.proto.xmpp.log_output.CLIENT_LOG_AREA

- Type: class
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "attribute_count": 20, 
  "attribute_names": [
    "BLOCK_LIST", 
    "CONNECTION", 
    "GENERIC", 
    "GLOOX_SOURCE", 
    "GLOOX_XML", 
    "GROUP", 
    "LOGIN", 
    "MESSAGE", 
    "OBSOLETE", 
    "PY_WRAPPER", 
    "RESOURCE", 
    "ROSTER", 
    "SETTINGS", 
    "SUBSCRIPTION", 
    "SYNC", 
    "TOKEN"
  ], 
  "bases": [
    "__builtin__.object"
  ]
}

**Additional Topics:** Client-Server Communication, Social Features and Communication

### messenger.proto.xmpp.log_output.ConsoleLogOutput

- Type: class
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "attribute_count": 6, 
  "attribute_names": [
    "_ConsoleLogOutput__makeHeader", 
    "debug", 
    "error", 
    "warning"
  ], 
  "bases": [
    "messenger.proto.xmpp.log_output.ILogOutput"
  ]
}

**Additional Topics:** Social Features and Communication

### messenger.proto.xmpp.log_output.ConsoleLogOutput._ConsoleLogOutput__makeHeader

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, area, message)

**Attributes and Metadata (JSON):**

{
  "owner_class": "messenger.proto.xmpp.log_output.ConsoleLogOutput"
}

**Additional Topics:** Social Features and Communication

### messenger.proto.xmpp.log_output.ConsoleLogOutput.debug

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, area, message, *args)

**Attributes and Metadata (JSON):**

{
  "owner_class": "messenger.proto.xmpp.log_output.ConsoleLogOutput"
}

**Additional Topics:** Logging and Diagnostics, Social Features and Communication

### messenger.proto.xmpp.log_output.ConsoleLogOutput.error

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, area, message, *args)

**Attributes and Metadata (JSON):**

{
  "owner_class": "messenger.proto.xmpp.log_output.ConsoleLogOutput"
}

**Additional Topics:** Social Features and Communication

### messenger.proto.xmpp.log_output.ConsoleLogOutput.warning

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, area, message, *args)

**Attributes and Metadata (JSON):**

{
  "owner_class": "messenger.proto.xmpp.log_output.ConsoleLogOutput"
}

**Additional Topics:** Logging and Diagnostics, Social Features and Communication

### messenger.proto.xmpp.log_output.ILogOutput

- Type: class
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "attribute_count": 8, 
  "attribute_names": [
    "clear", 
    "debug", 
    "error", 
    "warning"
  ], 
  "bases": [
    "__builtin__.object"
  ]
}

**Additional Topics:** Social Features and Communication

### messenger.proto.xmpp.log_output.ILogOutput.clear

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "messenger.proto.xmpp.log_output.ILogOutput"
}

**Additional Topics:** Social Features and Communication

### messenger.proto.xmpp.log_output.ILogOutput.debug

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, area, message, *args, **kwargs)

**Attributes and Metadata (JSON):**

{
  "owner_class": "messenger.proto.xmpp.log_output.ILogOutput"
}

**Additional Topics:** Logging and Diagnostics, Social Features and Communication

### messenger.proto.xmpp.log_output.ILogOutput.error

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, area, message, *args, **kwargs)

**Attributes and Metadata (JSON):**

{
  "owner_class": "messenger.proto.xmpp.log_output.ILogOutput"
}

**Additional Topics:** Social Features and Communication

### messenger.proto.xmpp.log_output.ILogOutput.warning

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, area, message, *args, **kwargs)

**Attributes and Metadata (JSON):**

{
  "owner_class": "messenger.proto.xmpp.log_output.ILogOutput"
}

**Additional Topics:** Logging and Diagnostics, Social Features and Communication

### messenger.proto.xmpp.log_output.LOG_DEBUG

- Type: function
- Evidence Levels: CONFIRMED
- Signature: (*args, **kwargs)

**Attributes and Metadata (JSON):**

{
  "callable": true
}

**Additional Topics:** Logging and Diagnostics, Social Features and Communication

### messenger.proto.xmpp.log_output.LOG_ERROR

- Type: function
- Evidence Levels: CONFIRMED
- Signature: (msg, *kargs, **kwargs)

**Attributes and Metadata (JSON):**

{
  "callable": true
}

**Additional Topics:** Social Features and Communication

### messenger.proto.xmpp.log_output.LOG_WARNING

- Type: function
- Evidence Levels: CONFIRMED
- Signature: (msg, *kargs, **kwargs)

**Attributes and Metadata (JSON):**

{
  "callable": true
}

**Additional Topics:** Logging and Diagnostics, Social Features and Communication

### messenger.proto.xmpp.log_output._LogOutputDecorator

- Type: class
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "attribute_count": 12, 
  "attribute_names": [
    "_LogOutputDecorator__outputs", 
    "addOutput", 
    "clear", 
    "debug", 
    "error", 
    "getOutput", 
    "removeOutput", 
    "warning"
  ], 
  "bases": [
    "messenger.proto.xmpp.log_output.ILogOutput"
  ]
}

**Additional Topics:** Python API and Object Model, Social Features and Communication

### messenger.proto.xmpp.log_output._LogOutputDecorator.addOutput

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, name, output)

**Attributes and Metadata (JSON):**

{
  "owner_class": "messenger.proto.xmpp.log_output._LogOutputDecorator"
}

**Additional Topics:** Python API and Object Model, Social Features and Communication

### messenger.proto.xmpp.log_output._LogOutputDecorator.clear

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "messenger.proto.xmpp.log_output._LogOutputDecorator"
}

**Additional Topics:** Python API and Object Model, Social Features and Communication

### messenger.proto.xmpp.log_output._LogOutputDecorator.debug

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, area, message, *args)

**Attributes and Metadata (JSON):**

{
  "owner_class": "messenger.proto.xmpp.log_output._LogOutputDecorator"
}

**Additional Topics:** Logging and Diagnostics, Python API and Object Model, Social Features and Communication

### messenger.proto.xmpp.log_output._LogOutputDecorator.error

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, area, message, *args)

**Attributes and Metadata (JSON):**

{
  "owner_class": "messenger.proto.xmpp.log_output._LogOutputDecorator"
}

**Additional Topics:** Python API and Object Model, Social Features and Communication

### messenger.proto.xmpp.log_output._LogOutputDecorator.getOutput

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, name)

**Attributes and Metadata (JSON):**

{
  "owner_class": "messenger.proto.xmpp.log_output._LogOutputDecorator"
}

**Additional Topics:** Python API and Object Model, Social Features and Communication

### messenger.proto.xmpp.log_output._LogOutputDecorator.removeOutput

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, name)

**Attributes and Metadata (JSON):**

{
  "owner_class": "messenger.proto.xmpp.log_output._LogOutputDecorator"
}

**Additional Topics:** Python API and Object Model, Social Features and Communication

### messenger.proto.xmpp.log_output._LogOutputDecorator.warning

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, area, message, *args)

**Attributes and Metadata (JSON):**

{
  "owner_class": "messenger.proto.xmpp.log_output._LogOutputDecorator"
}

**Additional Topics:** Logging and Diagnostics, Python API and Object Model, Social Features and Communication

### messenger.proto.xmpp.log_output.g_logOutput

- Type: runtime_instance
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "attribute_count": 0, 
  "attribute_names": [], 
  "class": "messenger.proto.xmpp.log_output._LogOutputDecorator"
}

**Additional Topics:** Social Features and Communication

### messenger.proto.xmpp.log_output.viewitems

- Type: function
- Evidence Levels: CONFIRMED
- Signature: (obj, **kwargs)

**Attributes and Metadata (JSON):**

{
  "callable": true
}

**Additional Topics:** User Interface, Social Features and Communication

### messenger.proto.xmpp.log_output.viewvalues

- Type: function
- Evidence Levels: CONFIRMED
- Signature: (obj, **kwargs)

**Attributes and Metadata (JSON):**

{
  "callable": true
}

**Additional Topics:** User Interface, Social Features and Communication

## Relationships

- messenger.proto.xmpp.log_output._LogOutputDecorator - **INHERITS** -> messenger.proto.xmpp.log_output.ILogOutput (Runtime class __bases__)
- messenger.proto.xmpp.log_output._LogOutputDecorator - **DECLARES_METHOD** -> messenger.proto.xmpp.log_output._LogOutputDecorator.addOutput (Runtime class dictionary)
- messenger.proto.xmpp.log_output._LogOutputDecorator - **DECLARES_METHOD** -> messenger.proto.xmpp.log_output._LogOutputDecorator.clear (Runtime class dictionary)
- messenger.proto.xmpp.log_output._LogOutputDecorator - **DECLARES_METHOD** -> messenger.proto.xmpp.log_output._LogOutputDecorator.getOutput (Runtime class dictionary)
- messenger.proto.xmpp.log_output._LogOutputDecorator - **DECLARES_METHOD** -> messenger.proto.xmpp.log_output._LogOutputDecorator.warning (Runtime class dictionary)
- messenger.proto.xmpp.log_output._LogOutputDecorator - **DECLARES_METHOD** -> messenger.proto.xmpp.log_output._LogOutputDecorator.error (Runtime class dictionary)
- messenger.proto.xmpp.log_output._LogOutputDecorator - **DECLARES_METHOD** -> messenger.proto.xmpp.log_output._LogOutputDecorator.debug (Runtime class dictionary)
- messenger.proto.xmpp.log_output._LogOutputDecorator - **DECLARES_METHOD** -> messenger.proto.xmpp.log_output._LogOutputDecorator.removeOutput (Runtime class dictionary)
- messenger.proto.xmpp.log_output.CLIENT_LOG_AREA - **INHERITS** -> __builtin__.object (Runtime class __bases__)
- messenger.proto.xmpp.log_output.ILogOutput - **INHERITS** -> __builtin__.object (Runtime class __bases__)
- messenger.proto.xmpp.log_output.ILogOutput - **DECLARES_METHOD** -> messenger.proto.xmpp.log_output.ILogOutput.warning (Runtime class dictionary)
- messenger.proto.xmpp.log_output.ILogOutput - **DECLARES_METHOD** -> messenger.proto.xmpp.log_output.ILogOutput.error (Runtime class dictionary)
- messenger.proto.xmpp.log_output.ILogOutput - **DECLARES_METHOD** -> messenger.proto.xmpp.log_output.ILogOutput.debug (Runtime class dictionary)
- messenger.proto.xmpp.log_output.ILogOutput - **DECLARES_METHOD** -> messenger.proto.xmpp.log_output.ILogOutput.clear (Runtime class dictionary)
- messenger.proto.xmpp.log_output - **EXPOSES_RUNTIME_INSTANCE** -> messenger.proto.xmpp.log_output._LogOutputDecorator (Instance found in module global namespace)
- messenger.proto.xmpp.log_output.ConsoleLogOutput - **INHERITS** -> messenger.proto.xmpp.log_output.ILogOutput (Runtime class __bases__)
- messenger.proto.xmpp.log_output.ConsoleLogOutput - **DECLARES_METHOD** -> messenger.proto.xmpp.log_output.ConsoleLogOutput._ConsoleLogOutput__makeHeader (Runtime class dictionary)
- messenger.proto.xmpp.log_output.ConsoleLogOutput - **DECLARES_METHOD** -> messenger.proto.xmpp.log_output.ConsoleLogOutput.warning (Runtime class dictionary)
- messenger.proto.xmpp.log_output.ConsoleLogOutput - **DECLARES_METHOD** -> messenger.proto.xmpp.log_output.ConsoleLogOutput.error (Runtime class dictionary)
- messenger.proto.xmpp.log_output.ConsoleLogOutput - **DECLARES_METHOD** -> messenger.proto.xmpp.log_output.ConsoleLogOutput.debug (Runtime class dictionary)