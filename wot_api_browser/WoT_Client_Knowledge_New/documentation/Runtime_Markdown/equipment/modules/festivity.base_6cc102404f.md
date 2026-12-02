# festivity.base

- **Source:** REPL
- **Source Status:** CONFIRMED
- **Topic:** Equipment and Consumables
- **Identifier:** REPL://module/festivity.base
- **Objects:** 16
- **Updated:** 2026-12-02 10:58:57

## Objects

### festivity.base

- Type: module
- Evidence Levels: CONFIRMED

**Representation:**

scripts/client/festivity/base.pyc

**Attributes and Metadata (JSON):**

{
  "attribute_count": 16, 
  "attribute_names": [
    "AbstractSyncDataRequester", 
    "BaseFestivityProcessor", 
    "BaseFestivityRequester", 
    "BigWorld", 
    "_defaultLogger", 
    "_getProxy", 
    "_logger", 
    "absolute_import", 
    "logging", 
    "pformat"
  ]
}

### festivity.base.AbstractSyncDataRequester

- Type: class
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "attribute_count": 6, 
  "attribute_names": [
    "_getDefaultDataValue", 
    "_preprocessValidData", 
    "getCacheValue", 
    "getCacheValueByPath"
  ], 
  "bases": [
    "gui.shared.utils.requesters.abstract.AbstractRequester"
  ]
}

**Additional Topics:** Client-Server Communication, Missions and Objectives

### festivity.base.AbstractSyncDataRequester._getDefaultDataValue

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "festivity.base.AbstractSyncDataRequester"
}

**Additional Topics:** Client-Server Communication, Missions and Objectives

### festivity.base.AbstractSyncDataRequester._preprocessValidData

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, data)

**Attributes and Metadata (JSON):**

{
  "owner_class": "festivity.base.AbstractSyncDataRequester"
}

**Additional Topics:** Client-Server Communication, Missions and Objectives, Platform and System Integration

### festivity.base.AbstractSyncDataRequester.getCacheValue

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "festivity.base.AbstractSyncDataRequester"
}

**Additional Topics:** Client-Server Communication, Missions and Objectives

### festivity.base.AbstractSyncDataRequester.getCacheValueByPath

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "festivity.base.AbstractSyncDataRequester"
}

**Additional Topics:** Client-Server Communication, File System and Packages, Missions and Objectives

### festivity.base.BaseFestivityProcessor

- Type: class
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "attribute_count": 7, 
  "attribute_names": [
    "_perform", 
    "setCommandProxy"
  ], 
  "bases": [
    "__builtin__.object"
  ]
}

**Additional Topics:** Platform and System Integration

### festivity.base.BaseFestivityProcessor._perform

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "festivity.base.BaseFestivityProcessor"
}

**Additional Topics:** Platform and System Integration

### festivity.base.BaseFestivityProcessor.setCommandProxy

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, account)

**Attributes and Metadata (JSON):**

{
  "owner_class": "festivity.base.BaseFestivityProcessor"
}

**Additional Topics:** Platform and System Integration

### festivity.base.BaseFestivityRequester

- Type: class
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "attribute_count": 5, 
  "attribute_names": [
    "_preprocessValidData", 
    "_requestCache", 
    "dataKey"
  ], 
  "bases": [
    "gui.shared.utils.requesters.abstract.AbstractSyncDataRequester"
  ]
}

**Additional Topics:** Client-Server Communication, Missions and Objectives

### festivity.base.BaseFestivityRequester._preprocessValidData

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, data)

**Attributes and Metadata (JSON):**

{
  "owner_class": "festivity.base.BaseFestivityRequester"
}

**Additional Topics:** Client-Server Communication, Missions and Objectives, Platform and System Integration

### festivity.base.BaseFestivityRequester._requestCache

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "festivity.base.BaseFestivityRequester"
}

**Additional Topics:** Client-Server Communication, Missions and Objectives

### festivity.base._defaultLogger

- Type: function
- Evidence Levels: CONFIRMED
- Signature: (*args)

**Attributes and Metadata (JSON):**

{
  "callable": true
}

**Additional Topics:** Logging and Diagnostics

### festivity.base._getProxy

- Type: function
- Evidence Levels: CONFIRMED
- Signature: (callback)

**Attributes and Metadata (JSON):**

{
  "callable": true
}

### festivity.base._logger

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

**Additional Topics:** Logging and Diagnostics

### festivity.base.pformat

- Type: function
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "callable": true
}

## Relationships

- festivity.base - **IMPORTS** -> logging (Runtime module namespace reference)
- festivity.base.BaseFestivityProcessor - **INHERITS** -> __builtin__.object (Runtime class __bases__)
- festivity.base.BaseFestivityProcessor - **DECLARES_METHOD** -> festivity.base.BaseFestivityProcessor._perform (Runtime class dictionary)
- festivity.base.BaseFestivityProcessor - **DECLARES_METHOD** -> festivity.base.BaseFestivityProcessor.setCommandProxy (Runtime class dictionary)
- festivity.base - **EXPOSES_RUNTIME_INSTANCE** -> BWLogging.BWLogger (Instance found in module global namespace)
- festivity.base.AbstractSyncDataRequester - **INHERITS** -> gui.shared.utils.requesters.abstract.AbstractRequester (Runtime class __bases__)
- festivity.base.AbstractSyncDataRequester - **DECLARES_METHOD** -> festivity.base.AbstractSyncDataRequester.getCacheValue (Runtime class dictionary)
- festivity.base.AbstractSyncDataRequester - **DECLARES_METHOD** -> festivity.base.AbstractSyncDataRequester.getCacheValueByPath (Runtime class dictionary)
- festivity.base.AbstractSyncDataRequester - **DECLARES_METHOD** -> festivity.base.AbstractSyncDataRequester._preprocessValidData (Runtime class dictionary)
- festivity.base.AbstractSyncDataRequester - **DECLARES_METHOD** -> festivity.base.AbstractSyncDataRequester._getDefaultDataValue (Runtime class dictionary)
- festivity.base.BaseFestivityRequester - **INHERITS** -> gui.shared.utils.requesters.abstract.AbstractSyncDataRequester (Runtime class __bases__)
- festivity.base.BaseFestivityRequester - **DECLARES_METHOD** -> festivity.base.BaseFestivityRequester._requestCache (Runtime class dictionary)
- festivity.base.BaseFestivityRequester - **DECLARES_METHOD** -> festivity.base.BaseFestivityRequester._preprocessValidData (Runtime class dictionary)
- festivity.base - **IMPORTS** -> BigWorld (Runtime module namespace reference)