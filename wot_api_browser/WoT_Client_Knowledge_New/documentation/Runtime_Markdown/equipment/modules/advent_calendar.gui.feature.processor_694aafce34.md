# advent_calendar.gui.feature.processor

- **Source:** REPL
- **Source Status:** CONFIRMED
- **Topic:** Equipment and Consumables
- **Identifier:** REPL://module/advent_calendar.gui.feature.processor
- **Objects:** 18
- **Updated:** 2026-12-02 10:57:18

## Objects

### advent_calendar.gui.feature.processor

- Type: module
- Evidence Levels: CONFIRMED

**Representation:**

advent_calendar/scripts/client/advent_calendar/gui/feature/processor.pyc

**Attributes and Metadata (JSON):**

{
  "attribute_count": 12, 
  "attribute_names": [
    "AdventCalendarDoorsProcessor", 
    "BigWorld", 
    "Processor", 
    "_logger", 
    "absolute_import", 
    "logging"
  ]
}

**Additional Topics:** User Interface, Platform and System Integration

### advent_calendar.gui.feature.processor.AdventCalendarDoorsProcessor

- Type: class
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "attribute_count": 5, 
  "attribute_names": [
    "_errorHandler", 
    "_request"
  ], 
  "bases": [
    "gui.shared.gui_items.processors.Processor"
  ]
}

**Additional Topics:** User Interface, Platform and System Integration

### advent_calendar.gui.feature.processor.AdventCalendarDoorsProcessor._errorHandler

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "advent_calendar.gui.feature.processor.AdventCalendarDoorsProcessor"
}

**Additional Topics:** Events and Handlers, User Interface, Platform and System Integration

### advent_calendar.gui.feature.processor.AdventCalendarDoorsProcessor._request

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, callback)

**Attributes and Metadata (JSON):**

{
  "owner_class": "advent_calendar.gui.feature.processor.AdventCalendarDoorsProcessor"
}

**Additional Topics:** Client-Server Communication, User Interface, Missions and Objectives, Platform and System Integration

### advent_calendar.gui.feature.processor.Processor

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

### advent_calendar.gui.feature.processor.Processor._Processor__confirm

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (*args, **kwargs)

**Attributes and Metadata (JSON):**

{
  "owner_class": "advent_calendar.gui.feature.processor.Processor"
}

**Additional Topics:** User Interface, Platform and System Integration

### advent_calendar.gui.feature.processor.Processor._Processor__validate

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (*args, **kwargs)

**Attributes and Metadata (JSON):**

{
  "owner_class": "advent_calendar.gui.feature.processor.Processor"
}

**Additional Topics:** User Interface, Platform and System Integration, Security and Validation

### advent_calendar.gui.feature.processor.Processor._errorHandler

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "advent_calendar.gui.feature.processor.Processor"
}

**Additional Topics:** Events and Handlers, User Interface, Platform and System Integration

### advent_calendar.gui.feature.processor.Processor._getResCodeHandler

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, code, baseHandler)

**Attributes and Metadata (JSON):**

{
  "owner_class": "advent_calendar.gui.feature.processor.Processor"
}

**Additional Topics:** Events and Handlers, User Interface, Platform and System Integration

### advent_calendar.gui.feature.processor.Processor._lockedVehicleHandler

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "advent_calendar.gui.feature.processor.Processor"
}

**Additional Topics:** Events and Handlers, User Interface, Platform and System Integration, Vehicles

### advent_calendar.gui.feature.processor.Processor._request

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, callback)

**Attributes and Metadata (JSON):**

{
  "owner_class": "advent_calendar.gui.feature.processor.Processor"
}

**Additional Topics:** Client-Server Communication, User Interface, Missions and Objectives, Platform and System Integration

### advent_calendar.gui.feature.processor.Processor._response

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "advent_calendar.gui.feature.processor.Processor"
}

**Additional Topics:** Client-Server Communication, User Interface, Platform and System Integration

### advent_calendar.gui.feature.processor.Processor._successHandler

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "advent_calendar.gui.feature.processor.Processor"
}

**Additional Topics:** Events and Handlers, User Interface, Platform and System Integration

### advent_calendar.gui.feature.processor.Processor.addPlugin

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, plugin)

**Attributes and Metadata (JSON):**

{
  "owner_class": "advent_calendar.gui.feature.processor.Processor"
}

**Additional Topics:** User Interface, Platform and System Integration

### advent_calendar.gui.feature.processor.Processor.addPlugins

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, plugins)

**Attributes and Metadata (JSON):**

{
  "owner_class": "advent_calendar.gui.feature.processor.Processor"
}

**Additional Topics:** User Interface, Platform and System Integration

### advent_calendar.gui.feature.processor.Processor.getPluginsByType

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, pluginType)

**Attributes and Metadata (JSON):**

{
  "owner_class": "advent_calendar.gui.feature.processor.Processor"
}

**Additional Topics:** User Interface, Platform and System Integration

### advent_calendar.gui.feature.processor.Processor.request

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (*args, **kwargs)

**Attributes and Metadata (JSON):**

{
  "owner_class": "advent_calendar.gui.feature.processor.Processor"
}

**Additional Topics:** Client-Server Communication, User Interface, Missions and Objectives, Platform and System Integration

### advent_calendar.gui.feature.processor._logger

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

**Additional Topics:** User Interface, Logging and Diagnostics, Platform and System Integration

## Relationships

- advent_calendar.gui.feature.processor - **EXPOSES_RUNTIME_INSTANCE** -> BWLogging.BWLogger (Instance found in module global namespace)
- advent_calendar.gui.feature.processor.Processor - **INHERITS** -> __builtin__.object (Runtime class __bases__)
- advent_calendar.gui.feature.processor.Processor - **DECLARES_METHOD** -> advent_calendar.gui.feature.processor.Processor.getPluginsByType (Runtime class dictionary)
- advent_calendar.gui.feature.processor.Processor - **DECLARES_METHOD** -> advent_calendar.gui.feature.processor.Processor._Processor__validate (Runtime class dictionary)
- advent_calendar.gui.feature.processor.Processor - **DECLARES_METHOD** -> advent_calendar.gui.feature.processor.Processor._request (Runtime class dictionary)
- advent_calendar.gui.feature.processor.Processor - **DECLARES_METHOD** -> advent_calendar.gui.feature.processor.Processor._lockedVehicleHandler (Runtime class dictionary)
- advent_calendar.gui.feature.processor.Processor - **DECLARES_METHOD** -> advent_calendar.gui.feature.processor.Processor.addPlugin (Runtime class dictionary)
- advent_calendar.gui.feature.processor.Processor - **DECLARES_METHOD** -> advent_calendar.gui.feature.processor.Processor._successHandler (Runtime class dictionary)
- advent_calendar.gui.feature.processor.Processor - **DECLARES_METHOD** -> advent_calendar.gui.feature.processor.Processor._errorHandler (Runtime class dictionary)
- advent_calendar.gui.feature.processor.Processor - **DECLARES_METHOD** -> advent_calendar.gui.feature.processor.Processor.request (Runtime class dictionary)
- advent_calendar.gui.feature.processor.Processor - **DECLARES_METHOD** -> advent_calendar.gui.feature.processor.Processor.addPlugins (Runtime class dictionary)
- advent_calendar.gui.feature.processor.Processor - **DECLARES_METHOD** -> advent_calendar.gui.feature.processor.Processor._Processor__confirm (Runtime class dictionary)
- advent_calendar.gui.feature.processor.Processor - **DECLARES_METHOD** -> advent_calendar.gui.feature.processor.Processor._getResCodeHandler (Runtime class dictionary)
- advent_calendar.gui.feature.processor.Processor - **DECLARES_METHOD** -> advent_calendar.gui.feature.processor.Processor._response (Runtime class dictionary)
- advent_calendar.gui.feature.processor.AdventCalendarDoorsProcessor - **INHERITS** -> gui.shared.gui_items.processors.Processor (Runtime class __bases__)
- advent_calendar.gui.feature.processor.AdventCalendarDoorsProcessor - **DECLARES_METHOD** -> advent_calendar.gui.feature.processor.AdventCalendarDoorsProcessor._request (Runtime class dictionary)
- advent_calendar.gui.feature.processor.AdventCalendarDoorsProcessor - **DECLARES_METHOD** -> advent_calendar.gui.feature.processor.AdventCalendarDoorsProcessor._errorHandler (Runtime class dictionary)
- advent_calendar.gui.feature.processor - **IMPORTS** -> logging (Runtime module namespace reference)
- advent_calendar.gui.feature.processor - **IMPORTS** -> BigWorld (Runtime module namespace reference)