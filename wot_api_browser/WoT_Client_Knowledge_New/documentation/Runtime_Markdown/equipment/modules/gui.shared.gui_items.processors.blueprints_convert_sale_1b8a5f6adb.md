# gui.shared.gui_items.processors.blueprints_convert_sale

- **Source:** REPL
- **Source Status:** CONFIRMED
- **Topic:** Equipment and Consumables
- **Identifier:** REPL://module/gui.shared.gui_items.processors.blueprints_convert_sale
- **Objects:** 16
- **Updated:** 2026-12-02 11:16:48

## Objects

### gui.shared.gui_items.processors.blueprints_convert_sale

- Type: module
- Evidence Levels: CONFIRMED

**Representation:**

scripts/client/gui/shared/gui_items/processors/blueprints_convert_sale.pyc

**Attributes and Metadata (JSON):**

{
  "attribute_count": 10, 
  "attribute_names": [
    "BigWorld", 
    "ProcessExchangeBlueprintsProcessor", 
    "Processor", 
    "absolute_import"
  ]
}

**Additional Topics:** User Interface, Platform and System Integration

### gui.shared.gui_items.processors.blueprints_convert_sale.ProcessExchangeBlueprintsProcessor

- Type: class
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "attribute_count": 4, 
  "attribute_names": [
    "_request"
  ], 
  "bases": [
    "gui.shared.gui_items.processors.Processor"
  ]
}

**Additional Topics:** User Interface, Platform and System Integration

### gui.shared.gui_items.processors.blueprints_convert_sale.ProcessExchangeBlueprintsProcessor._request

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, callback)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.shared.gui_items.processors.blueprints_convert_sale.ProcessExchangeBlueprintsProcessor"
}

**Additional Topics:** Client-Server Communication, User Interface, Missions and Objectives, Platform and System Integration

### gui.shared.gui_items.processors.blueprints_convert_sale.Processor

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

### gui.shared.gui_items.processors.blueprints_convert_sale.Processor._Processor__confirm

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (*args, **kwargs)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.shared.gui_items.processors.blueprints_convert_sale.Processor"
}

**Additional Topics:** User Interface, Platform and System Integration

### gui.shared.gui_items.processors.blueprints_convert_sale.Processor._Processor__validate

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (*args, **kwargs)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.shared.gui_items.processors.blueprints_convert_sale.Processor"
}

**Additional Topics:** User Interface, Platform and System Integration, Security and Validation

### gui.shared.gui_items.processors.blueprints_convert_sale.Processor._errorHandler

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.shared.gui_items.processors.blueprints_convert_sale.Processor"
}

**Additional Topics:** Events and Handlers, User Interface, Platform and System Integration

### gui.shared.gui_items.processors.blueprints_convert_sale.Processor._getResCodeHandler

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, code, baseHandler)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.shared.gui_items.processors.blueprints_convert_sale.Processor"
}

**Additional Topics:** Events and Handlers, User Interface, Platform and System Integration

### gui.shared.gui_items.processors.blueprints_convert_sale.Processor._lockedVehicleHandler

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.shared.gui_items.processors.blueprints_convert_sale.Processor"
}

**Additional Topics:** Events and Handlers, User Interface, Platform and System Integration, Vehicles

### gui.shared.gui_items.processors.blueprints_convert_sale.Processor._request

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, callback)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.shared.gui_items.processors.blueprints_convert_sale.Processor"
}

**Additional Topics:** Client-Server Communication, User Interface, Missions and Objectives, Platform and System Integration

### gui.shared.gui_items.processors.blueprints_convert_sale.Processor._response

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.shared.gui_items.processors.blueprints_convert_sale.Processor"
}

**Additional Topics:** Client-Server Communication, User Interface, Platform and System Integration

### gui.shared.gui_items.processors.blueprints_convert_sale.Processor._successHandler

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.shared.gui_items.processors.blueprints_convert_sale.Processor"
}

**Additional Topics:** Events and Handlers, User Interface, Platform and System Integration

### gui.shared.gui_items.processors.blueprints_convert_sale.Processor.addPlugin

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, plugin)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.shared.gui_items.processors.blueprints_convert_sale.Processor"
}

**Additional Topics:** User Interface, Platform and System Integration

### gui.shared.gui_items.processors.blueprints_convert_sale.Processor.addPlugins

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, plugins)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.shared.gui_items.processors.blueprints_convert_sale.Processor"
}

**Additional Topics:** User Interface, Platform and System Integration

### gui.shared.gui_items.processors.blueprints_convert_sale.Processor.getPluginsByType

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, pluginType)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.shared.gui_items.processors.blueprints_convert_sale.Processor"
}

**Additional Topics:** User Interface, Platform and System Integration

### gui.shared.gui_items.processors.blueprints_convert_sale.Processor.request

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (*args, **kwargs)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.shared.gui_items.processors.blueprints_convert_sale.Processor"
}

**Additional Topics:** Client-Server Communication, User Interface, Missions and Objectives, Platform and System Integration

## Relationships

- gui.shared.gui_items.processors.blueprints_convert_sale.Processor - **INHERITS** -> __builtin__.object (Runtime class __bases__)
- gui.shared.gui_items.processors.blueprints_convert_sale.Processor - **DECLARES_METHOD** -> gui.shared.gui_items.processors.blueprints_convert_sale.Processor.getPluginsByType (Runtime class dictionary)
- gui.shared.gui_items.processors.blueprints_convert_sale.Processor - **DECLARES_METHOD** -> gui.shared.gui_items.processors.blueprints_convert_sale.Processor._Processor__validate (Runtime class dictionary)
- gui.shared.gui_items.processors.blueprints_convert_sale.Processor - **DECLARES_METHOD** -> gui.shared.gui_items.processors.blueprints_convert_sale.Processor._request (Runtime class dictionary)
- gui.shared.gui_items.processors.blueprints_convert_sale.Processor - **DECLARES_METHOD** -> gui.shared.gui_items.processors.blueprints_convert_sale.Processor._lockedVehicleHandler (Runtime class dictionary)
- gui.shared.gui_items.processors.blueprints_convert_sale.Processor - **DECLARES_METHOD** -> gui.shared.gui_items.processors.blueprints_convert_sale.Processor.addPlugin (Runtime class dictionary)
- gui.shared.gui_items.processors.blueprints_convert_sale.Processor - **DECLARES_METHOD** -> gui.shared.gui_items.processors.blueprints_convert_sale.Processor._successHandler (Runtime class dictionary)
- gui.shared.gui_items.processors.blueprints_convert_sale.Processor - **DECLARES_METHOD** -> gui.shared.gui_items.processors.blueprints_convert_sale.Processor._errorHandler (Runtime class dictionary)
- gui.shared.gui_items.processors.blueprints_convert_sale.Processor - **DECLARES_METHOD** -> gui.shared.gui_items.processors.blueprints_convert_sale.Processor.request (Runtime class dictionary)
- gui.shared.gui_items.processors.blueprints_convert_sale.Processor - **DECLARES_METHOD** -> gui.shared.gui_items.processors.blueprints_convert_sale.Processor.addPlugins (Runtime class dictionary)
- gui.shared.gui_items.processors.blueprints_convert_sale.Processor - **DECLARES_METHOD** -> gui.shared.gui_items.processors.blueprints_convert_sale.Processor._Processor__confirm (Runtime class dictionary)
- gui.shared.gui_items.processors.blueprints_convert_sale.Processor - **DECLARES_METHOD** -> gui.shared.gui_items.processors.blueprints_convert_sale.Processor._getResCodeHandler (Runtime class dictionary)
- gui.shared.gui_items.processors.blueprints_convert_sale.Processor - **DECLARES_METHOD** -> gui.shared.gui_items.processors.blueprints_convert_sale.Processor._response (Runtime class dictionary)
- gui.shared.gui_items.processors.blueprints_convert_sale.ProcessExchangeBlueprintsProcessor - **INHERITS** -> gui.shared.gui_items.processors.Processor (Runtime class __bases__)
- gui.shared.gui_items.processors.blueprints_convert_sale.ProcessExchangeBlueprintsProcessor - **DECLARES_METHOD** -> gui.shared.gui_items.processors.blueprints_convert_sale.ProcessExchangeBlueprintsProcessor._request (Runtime class dictionary)
- gui.shared.gui_items.processors.blueprints_convert_sale - **IMPORTS** -> BigWorld (Runtime module namespace reference)