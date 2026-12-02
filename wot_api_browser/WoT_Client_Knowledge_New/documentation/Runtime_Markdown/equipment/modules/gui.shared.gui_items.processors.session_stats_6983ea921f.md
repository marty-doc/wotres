# gui.shared.gui_items.processors.session_stats

- **Source:** REPL
- **Source Status:** CONFIRMED
- **Topic:** Equipment and Consumables
- **Identifier:** REPL://module/gui.shared.gui_items.processors.session_stats
- **Objects:** 19
- **Updated:** 2026-12-02 11:16:53

## Objects

### gui.shared.gui_items.processors.session_stats

- Type: module
- Evidence Levels: CONFIRMED

**Representation:**

scripts/client/gui/shared/gui_items/processors/session_stats.pyc

**Attributes and Metadata (JSON):**

{
  "attribute_count": 13, 
  "attribute_names": [
    "BigWorld", 
    "Processor", 
    "ResetSessionStatsProcessor", 
    "_logger", 
    "absolute_import", 
    "logging", 
    "makeI18nError"
  ]
}

**Additional Topics:** User Interface, Platform and System Integration

### gui.shared.gui_items.processors.session_stats.Processor

- Type: class
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "attribute_count": 19, 
  "attribute_names": [
    "PLUGIN_RES_CODE", 
    "_Processor__confirm", 
    "_Processor__validate", 
    "_errorHandler", 
    "_getResCodeHandler", 
    "_lockedVehicleHandler", 
    "_request", 
    "_response", 
    "_successHandler", 
    "addPlugin", 
    "addPlugins", 
    "getPluginsByType", 
    "itemsCache", 
    "request"
  ], 
  "bases": [
    "__builtin__.object"
  ]
}

**Additional Topics:** User Interface, Platform and System Integration

### gui.shared.gui_items.processors.session_stats.Processor._Processor__confirm

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (*args, **kwargs)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.shared.gui_items.processors.session_stats.Processor"
}

**Additional Topics:** User Interface, Platform and System Integration

### gui.shared.gui_items.processors.session_stats.Processor._Processor__validate

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (*args, **kwargs)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.shared.gui_items.processors.session_stats.Processor"
}

**Additional Topics:** User Interface, Platform and System Integration, Security and Validation

### gui.shared.gui_items.processors.session_stats.Processor._errorHandler

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.shared.gui_items.processors.session_stats.Processor"
}

**Additional Topics:** Events and Handlers, User Interface, Platform and System Integration

### gui.shared.gui_items.processors.session_stats.Processor._getResCodeHandler

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, code, baseHandler)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.shared.gui_items.processors.session_stats.Processor"
}

**Additional Topics:** Events and Handlers, User Interface, Platform and System Integration

### gui.shared.gui_items.processors.session_stats.Processor._lockedVehicleHandler

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.shared.gui_items.processors.session_stats.Processor"
}

**Additional Topics:** Events and Handlers, User Interface, Platform and System Integration, Vehicles

### gui.shared.gui_items.processors.session_stats.Processor._request

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, callback)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.shared.gui_items.processors.session_stats.Processor"
}

**Additional Topics:** Client-Server Communication, User Interface, Missions and Objectives, Platform and System Integration

### gui.shared.gui_items.processors.session_stats.Processor._response

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.shared.gui_items.processors.session_stats.Processor"
}

**Additional Topics:** Client-Server Communication, User Interface, Platform and System Integration

### gui.shared.gui_items.processors.session_stats.Processor._successHandler

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.shared.gui_items.processors.session_stats.Processor"
}

**Additional Topics:** Events and Handlers, User Interface, Platform and System Integration

### gui.shared.gui_items.processors.session_stats.Processor.addPlugin

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, plugin)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.shared.gui_items.processors.session_stats.Processor"
}

**Additional Topics:** User Interface, Platform and System Integration

### gui.shared.gui_items.processors.session_stats.Processor.addPlugins

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, plugins)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.shared.gui_items.processors.session_stats.Processor"
}

**Additional Topics:** User Interface, Platform and System Integration

### gui.shared.gui_items.processors.session_stats.Processor.getPluginsByType

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, pluginType)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.shared.gui_items.processors.session_stats.Processor"
}

**Additional Topics:** User Interface, Platform and System Integration

### gui.shared.gui_items.processors.session_stats.Processor.request

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (*args, **kwargs)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.shared.gui_items.processors.session_stats.Processor"
}

**Additional Topics:** Client-Server Communication, User Interface, Missions and Objectives, Platform and System Integration

### gui.shared.gui_items.processors.session_stats.ResetSessionStatsProcessor

- Type: class
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "attribute_count": 4, 
  "attribute_names": [
    "_errorHandler", 
    "_request"
  ], 
  "bases": [
    "gui.shared.gui_items.processors.Processor"
  ]
}

**Additional Topics:** User Interface, Platform and System Integration

### gui.shared.gui_items.processors.session_stats.ResetSessionStatsProcessor._errorHandler

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.shared.gui_items.processors.session_stats.ResetSessionStatsProcessor"
}

**Additional Topics:** Events and Handlers, User Interface, Platform and System Integration

### gui.shared.gui_items.processors.session_stats.ResetSessionStatsProcessor._request

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, callback)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.shared.gui_items.processors.session_stats.ResetSessionStatsProcessor"
}

**Additional Topics:** Client-Server Communication, User Interface, Missions and Objectives, Platform and System Integration

### gui.shared.gui_items.processors.session_stats._logger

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

**Additional Topics:** User Interface, Logging and Diagnostics, Platform and System Integration

### gui.shared.gui_items.processors.session_stats.makeI18nError

- Type: function
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "callable": true
}

**Additional Topics:** User Interface, Platform and System Integration

## Relationships

- gui.shared.gui_items.processors.session_stats - **IMPORTS** -> logging (Runtime module namespace reference)
- gui.shared.gui_items.processors.session_stats - **EXPOSES_RUNTIME_INSTANCE** -> BWLogging.BWLogger (Instance found in module global namespace)
- gui.shared.gui_items.processors.session_stats.ResetSessionStatsProcessor - **INHERITS** -> gui.shared.gui_items.processors.Processor (Runtime class __bases__)
- gui.shared.gui_items.processors.session_stats.ResetSessionStatsProcessor - **DECLARES_METHOD** -> gui.shared.gui_items.processors.session_stats.ResetSessionStatsProcessor._errorHandler (Runtime class dictionary)
- gui.shared.gui_items.processors.session_stats.ResetSessionStatsProcessor - **DECLARES_METHOD** -> gui.shared.gui_items.processors.session_stats.ResetSessionStatsProcessor._request (Runtime class dictionary)
- gui.shared.gui_items.processors.session_stats.Processor - **INHERITS** -> __builtin__.object (Runtime class __bases__)
- gui.shared.gui_items.processors.session_stats.Processor - **DECLARES_METHOD** -> gui.shared.gui_items.processors.session_stats.Processor.getPluginsByType (Runtime class dictionary)
- gui.shared.gui_items.processors.session_stats.Processor - **DECLARES_METHOD** -> gui.shared.gui_items.processors.session_stats.Processor._Processor__validate (Runtime class dictionary)
- gui.shared.gui_items.processors.session_stats.Processor - **DECLARES_METHOD** -> gui.shared.gui_items.processors.session_stats.Processor._request (Runtime class dictionary)
- gui.shared.gui_items.processors.session_stats.Processor - **DECLARES_METHOD** -> gui.shared.gui_items.processors.session_stats.Processor._lockedVehicleHandler (Runtime class dictionary)
- gui.shared.gui_items.processors.session_stats.Processor - **DECLARES_METHOD** -> gui.shared.gui_items.processors.session_stats.Processor.addPlugin (Runtime class dictionary)
- gui.shared.gui_items.processors.session_stats.Processor - **DECLARES_METHOD** -> gui.shared.gui_items.processors.session_stats.Processor._successHandler (Runtime class dictionary)
- gui.shared.gui_items.processors.session_stats.Processor - **DECLARES_METHOD** -> gui.shared.gui_items.processors.session_stats.Processor._errorHandler (Runtime class dictionary)
- gui.shared.gui_items.processors.session_stats.Processor - **DECLARES_METHOD** -> gui.shared.gui_items.processors.session_stats.Processor.request (Runtime class dictionary)
- gui.shared.gui_items.processors.session_stats.Processor - **DECLARES_METHOD** -> gui.shared.gui_items.processors.session_stats.Processor.addPlugins (Runtime class dictionary)
- gui.shared.gui_items.processors.session_stats.Processor - **DECLARES_METHOD** -> gui.shared.gui_items.processors.session_stats.Processor._Processor__confirm (Runtime class dictionary)
- gui.shared.gui_items.processors.session_stats.Processor - **DECLARES_METHOD** -> gui.shared.gui_items.processors.session_stats.Processor._getResCodeHandler (Runtime class dictionary)
- gui.shared.gui_items.processors.session_stats.Processor - **DECLARES_METHOD** -> gui.shared.gui_items.processors.session_stats.Processor._response (Runtime class dictionary)
- gui.shared.gui_items.processors.session_stats - **IMPORTS** -> BigWorld (Runtime module namespace reference)