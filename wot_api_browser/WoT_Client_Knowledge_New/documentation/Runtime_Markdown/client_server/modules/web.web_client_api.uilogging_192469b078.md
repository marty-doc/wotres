# web.web_client_api.uilogging

- **Source:** REPL
- **Source Status:** CONFIRMED
- **Topic:** Client-Server Communication
- **Identifier:** REPL://module/web.web_client_api.uilogging
- **Objects:** 22
- **Updated:** 2026-12-02 11:23:49

## Objects

### web.web_client_api.uilogging

- Type: module
- Evidence Levels: CONFIRMED

**Representation:**

scripts/client/web/web_client_api/uilogging/__init__.pyc

**Attributes and Metadata (JSON):**

{
  "attribute_count": 18, 
  "attribute_names": [
    "Field", 
    "IUILoggingCore", 
    "LogLevels", 
    "UILoggingWebApi", 
    "W2CSchema", 
    "_UILoggingLogSchema", 
    "absolute_import", 
    "basestring", 
    "dependency", 
    "w2c", 
    "w2capi"
  ]
}

**Additional Topics:** Equipment and Consumables, Logging and Diagnostics

### web.web_client_api.uilogging.Field

- Type: class
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "attribute_count": 12, 
  "attribute_names": [
    "default", 
    "deprecated", 
    "hasType", 
    "hasValidator", 
    "required", 
    "type", 
    "validator"
  ], 
  "bases": [
    "__builtin__.object"
  ]
}

**Additional Topics:** Equipment and Consumables, Logging and Diagnostics

### web.web_client_api.uilogging.Field.hasType

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "web.web_client_api.uilogging.Field"
}

**Additional Topics:** Equipment and Consumables, Logging and Diagnostics

### web.web_client_api.uilogging.Field.hasValidator

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "web.web_client_api.uilogging.Field"
}

**Additional Topics:** Equipment and Consumables, Logging and Diagnostics

### web.web_client_api.uilogging.IUILoggingCore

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

### web.web_client_api.uilogging.IUILoggingCore.ensureSession

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "web.web_client_api.uilogging.IUILoggingCore"
}

**Additional Topics:** Equipment and Consumables, Logging and Diagnostics

### web.web_client_api.uilogging.IUILoggingCore.fini

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "web.web_client_api.uilogging.IUILoggingCore"
}

**Additional Topics:** Equipment and Consumables, Logging and Diagnostics

### web.web_client_api.uilogging.IUILoggingCore.init

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "web.web_client_api.uilogging.IUILoggingCore"
}

**Additional Topics:** Equipment and Consumables, Logging and Diagnostics

### web.web_client_api.uilogging.IUILoggingCore.isFeatureEnabled

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, feature)

**Attributes and Metadata (JSON):**

{
  "owner_class": "web.web_client_api.uilogging.IUILoggingCore"
}

**Additional Topics:** Equipment and Consumables, Logging and Diagnostics

### web.web_client_api.uilogging.IUILoggingCore.log

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, feature, group, action, loglevel, **params)

**Attributes and Metadata (JSON):**

{
  "owner_class": "web.web_client_api.uilogging.IUILoggingCore"
}

**Additional Topics:** Logging and Diagnostics, Equipment and Consumables

### web.web_client_api.uilogging.IUILoggingCore.logImmediately

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, feature, group, action, loglevel, **params)

**Attributes and Metadata (JSON):**

{
  "owner_class": "web.web_client_api.uilogging.IUILoggingCore"
}

**Additional Topics:** Equipment and Consumables, Logging and Diagnostics

### web.web_client_api.uilogging.IUILoggingCore.send

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "web.web_client_api.uilogging.IUILoggingCore"
}

**Additional Topics:** Equipment and Consumables, Logging and Diagnostics

### web.web_client_api.uilogging.IUILoggingCore.start

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "web.web_client_api.uilogging.IUILoggingCore"
}

**Additional Topics:** Equipment and Consumables, Logging and Diagnostics

### web.web_client_api.uilogging.LogLevels

- Type: class
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "attribute_count": 8, 
  "attribute_names": [
    "DEBUG", 
    "INFO", 
    "NOTSET", 
    "WARNING"
  ], 
  "bases": [
    "__builtin__.object"
  ]
}

**Additional Topics:** Equipment and Consumables, Logging and Diagnostics

### web.web_client_api.uilogging.UILoggingWebApi

- Type: class
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "attribute_count": 8, 
  "attribute_names": [
    "_logger", 
    "getHandlers", 
    "log", 
    "w2c_name"
  ], 
  "bases": [
    "__builtin__.object"
  ]
}

**Additional Topics:** Equipment and Consumables, Logging and Diagnostics

### web.web_client_api.uilogging.UILoggingWebApi.getHandlers

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (api)

**Attributes and Metadata (JSON):**

{
  "owner_class": "web.web_client_api.uilogging.UILoggingWebApi"
}

**Additional Topics:** Equipment and Consumables, Events and Handlers, Logging and Diagnostics

### web.web_client_api.uilogging.UILoggingWebApi.log

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (*args, **kwargs)

**Attributes and Metadata (JSON):**

{
  "owner_class": "web.web_client_api.uilogging.UILoggingWebApi"
}

**Additional Topics:** Logging and Diagnostics, Equipment and Consumables

### web.web_client_api.uilogging.W2CSchema

- Type: class
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "attribute_count": 6, 
  "attribute_names": [
    "_W2CSchemaMeta__methods", 
    "_W2CSchemaMeta__schema"
  ], 
  "bases": [
    "web.web_client_api.Schema"
  ]
}

**Additional Topics:** Equipment and Consumables, Logging and Diagnostics

### web.web_client_api.uilogging._UILoggingLogSchema

- Type: class
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "attribute_count": 9, 
  "attribute_names": [
    "_W2CSchemaMeta__methods", 
    "_W2CSchemaMeta__schema", 
    "feature", 
    "group", 
    "log_action", 
    "log_level", 
    "params"
  ], 
  "bases": [
    "web.web_client_api.W2CSchema"
  ]
}

**Additional Topics:** Equipment and Consumables, Logging and Diagnostics

### web.web_client_api.uilogging.basestring

- Type: class
- Evidence Levels: CONFIRMED

**Documentation:**

Type basestring cannot be instantiated; it is the base for str and unicode.

**Attributes and Metadata (JSON):**

{
  "attribute_count": 2, 
  "attribute_names": [], 
  "bases": [
    "__builtin__.object"
  ]
}

**Additional Topics:** Equipment and Consumables, Localization and Text, Logging and Diagnostics

### web.web_client_api.uilogging.w2c

- Type: function
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "callable": true
}

**Additional Topics:** Equipment and Consumables, Logging and Diagnostics

### web.web_client_api.uilogging.w2capi

- Type: function
- Evidence Levels: CONFIRMED
- Signature: (name=, key=, finiHandlerName=)

**Attributes and Metadata (JSON):**

{
  "callable": true
}

**Additional Topics:** Equipment and Consumables, Logging and Diagnostics

## Relationships

- web.web_client_api.uilogging.Field - **INHERITS** -> __builtin__.object (Runtime class __bases__)
- web.web_client_api.uilogging.Field - **DECLARES_METHOD** -> web.web_client_api.uilogging.Field.hasType (Runtime class dictionary)
- web.web_client_api.uilogging.Field - **DECLARES_METHOD** -> web.web_client_api.uilogging.Field.hasValidator (Runtime class dictionary)
- web.web_client_api.uilogging.basestring - **INHERITS** -> __builtin__.object (Runtime class __bases__)
- web.web_client_api.uilogging.W2CSchema - **INHERITS** -> web.web_client_api.Schema (Runtime class __bases__)
- web.web_client_api.uilogging.IUILoggingCore - **INHERITS** -> __builtin__.object (Runtime class __bases__)
- web.web_client_api.uilogging.IUILoggingCore - **DECLARES_METHOD** -> web.web_client_api.uilogging.IUILoggingCore.isFeatureEnabled (Runtime class dictionary)
- web.web_client_api.uilogging.IUILoggingCore - **DECLARES_METHOD** -> web.web_client_api.uilogging.IUILoggingCore.log (Runtime class dictionary)
- web.web_client_api.uilogging.IUILoggingCore - **DECLARES_METHOD** -> web.web_client_api.uilogging.IUILoggingCore.send (Runtime class dictionary)
- web.web_client_api.uilogging.IUILoggingCore - **DECLARES_METHOD** -> web.web_client_api.uilogging.IUILoggingCore.fini (Runtime class dictionary)
- web.web_client_api.uilogging.IUILoggingCore - **DECLARES_METHOD** -> web.web_client_api.uilogging.IUILoggingCore.start (Runtime class dictionary)
- web.web_client_api.uilogging.IUILoggingCore - **DECLARES_METHOD** -> web.web_client_api.uilogging.IUILoggingCore.init (Runtime class dictionary)
- web.web_client_api.uilogging.IUILoggingCore - **DECLARES_METHOD** -> web.web_client_api.uilogging.IUILoggingCore.ensureSession (Runtime class dictionary)
- web.web_client_api.uilogging.IUILoggingCore - **DECLARES_METHOD** -> web.web_client_api.uilogging.IUILoggingCore.logImmediately (Runtime class dictionary)
- web.web_client_api.uilogging.UILoggingWebApi - **INHERITS** -> __builtin__.object (Runtime class __bases__)
- web.web_client_api.uilogging.UILoggingWebApi - **DECLARES_METHOD** -> web.web_client_api.uilogging.UILoggingWebApi.getHandlers (Runtime class dictionary)
- web.web_client_api.uilogging.UILoggingWebApi - **DECLARES_METHOD** -> web.web_client_api.uilogging.UILoggingWebApi.log (Runtime class dictionary)
- web.web_client_api.uilogging._UILoggingLogSchema - **INHERITS** -> web.web_client_api.W2CSchema (Runtime class __bases__)
- web.web_client_api.uilogging.LogLevels - **INHERITS** -> __builtin__.object (Runtime class __bases__)
- web.web_client_api.uilogging - **IMPORTS** -> helpers.dependency (Runtime module namespace reference)