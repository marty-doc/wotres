# gui.shared.gui_items.processors.player_satisfaction_rating

- **Source:** REPL
- **Source Status:** CONFIRMED
- **Topic:** Equipment and Consumables
- **Identifier:** REPL://module/gui.shared.gui_items.processors.player_satisfaction_rating
- **Objects:** 16
- **Updated:** 2026-12-02 11:16:52

## Objects

### gui.shared.gui_items.processors.player_satisfaction_rating

- Type: module
- Evidence Levels: CONFIRMED

**Representation:**

scripts/client/gui/shared/gui_items/processors/player_satisfaction_rating.pyc

**Attributes and Metadata (JSON):**

{
  "attribute_count": 10, 
  "attribute_names": [
    "BigWorld", 
    "PlayerSatisfactionRatingProcessor", 
    "Processor", 
    "absolute_import"
  ]
}

**Additional Topics:** User Interface, Platform and System Integration

### gui.shared.gui_items.processors.player_satisfaction_rating.PlayerSatisfactionRatingProcessor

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

### gui.shared.gui_items.processors.player_satisfaction_rating.PlayerSatisfactionRatingProcessor._request

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, callback)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.shared.gui_items.processors.player_satisfaction_rating.PlayerSatisfactionRatingProcessor"
}

**Additional Topics:** Client-Server Communication, User Interface, Missions and Objectives, Platform and System Integration

### gui.shared.gui_items.processors.player_satisfaction_rating.Processor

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

### gui.shared.gui_items.processors.player_satisfaction_rating.Processor._Processor__confirm

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (*args, **kwargs)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.shared.gui_items.processors.player_satisfaction_rating.Processor"
}

**Additional Topics:** User Interface, Platform and System Integration

### gui.shared.gui_items.processors.player_satisfaction_rating.Processor._Processor__validate

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (*args, **kwargs)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.shared.gui_items.processors.player_satisfaction_rating.Processor"
}

**Additional Topics:** User Interface, Platform and System Integration, Security and Validation

### gui.shared.gui_items.processors.player_satisfaction_rating.Processor._errorHandler

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.shared.gui_items.processors.player_satisfaction_rating.Processor"
}

**Additional Topics:** Events and Handlers, User Interface, Platform and System Integration

### gui.shared.gui_items.processors.player_satisfaction_rating.Processor._getResCodeHandler

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, code, baseHandler)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.shared.gui_items.processors.player_satisfaction_rating.Processor"
}

**Additional Topics:** Events and Handlers, User Interface, Platform and System Integration

### gui.shared.gui_items.processors.player_satisfaction_rating.Processor._lockedVehicleHandler

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.shared.gui_items.processors.player_satisfaction_rating.Processor"
}

**Additional Topics:** Events and Handlers, User Interface, Platform and System Integration, Vehicles

### gui.shared.gui_items.processors.player_satisfaction_rating.Processor._request

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, callback)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.shared.gui_items.processors.player_satisfaction_rating.Processor"
}

**Additional Topics:** Client-Server Communication, User Interface, Missions and Objectives, Platform and System Integration

### gui.shared.gui_items.processors.player_satisfaction_rating.Processor._response

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.shared.gui_items.processors.player_satisfaction_rating.Processor"
}

**Additional Topics:** Client-Server Communication, User Interface, Platform and System Integration

### gui.shared.gui_items.processors.player_satisfaction_rating.Processor._successHandler

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.shared.gui_items.processors.player_satisfaction_rating.Processor"
}

**Additional Topics:** Events and Handlers, User Interface, Platform and System Integration

### gui.shared.gui_items.processors.player_satisfaction_rating.Processor.addPlugin

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, plugin)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.shared.gui_items.processors.player_satisfaction_rating.Processor"
}

**Additional Topics:** User Interface, Platform and System Integration

### gui.shared.gui_items.processors.player_satisfaction_rating.Processor.addPlugins

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, plugins)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.shared.gui_items.processors.player_satisfaction_rating.Processor"
}

**Additional Topics:** User Interface, Platform and System Integration

### gui.shared.gui_items.processors.player_satisfaction_rating.Processor.getPluginsByType

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, pluginType)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.shared.gui_items.processors.player_satisfaction_rating.Processor"
}

**Additional Topics:** User Interface, Platform and System Integration

### gui.shared.gui_items.processors.player_satisfaction_rating.Processor.request

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (*args, **kwargs)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.shared.gui_items.processors.player_satisfaction_rating.Processor"
}

**Additional Topics:** Client-Server Communication, User Interface, Missions and Objectives, Platform and System Integration

## Relationships

- gui.shared.gui_items.processors.player_satisfaction_rating.Processor - **INHERITS** -> __builtin__.object (Runtime class __bases__)
- gui.shared.gui_items.processors.player_satisfaction_rating.Processor - **DECLARES_METHOD** -> gui.shared.gui_items.processors.player_satisfaction_rating.Processor.getPluginsByType (Runtime class dictionary)
- gui.shared.gui_items.processors.player_satisfaction_rating.Processor - **DECLARES_METHOD** -> gui.shared.gui_items.processors.player_satisfaction_rating.Processor._Processor__validate (Runtime class dictionary)
- gui.shared.gui_items.processors.player_satisfaction_rating.Processor - **DECLARES_METHOD** -> gui.shared.gui_items.processors.player_satisfaction_rating.Processor._request (Runtime class dictionary)
- gui.shared.gui_items.processors.player_satisfaction_rating.Processor - **DECLARES_METHOD** -> gui.shared.gui_items.processors.player_satisfaction_rating.Processor._lockedVehicleHandler (Runtime class dictionary)
- gui.shared.gui_items.processors.player_satisfaction_rating.Processor - **DECLARES_METHOD** -> gui.shared.gui_items.processors.player_satisfaction_rating.Processor.addPlugin (Runtime class dictionary)
- gui.shared.gui_items.processors.player_satisfaction_rating.Processor - **DECLARES_METHOD** -> gui.shared.gui_items.processors.player_satisfaction_rating.Processor._successHandler (Runtime class dictionary)
- gui.shared.gui_items.processors.player_satisfaction_rating.Processor - **DECLARES_METHOD** -> gui.shared.gui_items.processors.player_satisfaction_rating.Processor._errorHandler (Runtime class dictionary)
- gui.shared.gui_items.processors.player_satisfaction_rating.Processor - **DECLARES_METHOD** -> gui.shared.gui_items.processors.player_satisfaction_rating.Processor.request (Runtime class dictionary)
- gui.shared.gui_items.processors.player_satisfaction_rating.Processor - **DECLARES_METHOD** -> gui.shared.gui_items.processors.player_satisfaction_rating.Processor.addPlugins (Runtime class dictionary)
- gui.shared.gui_items.processors.player_satisfaction_rating.Processor - **DECLARES_METHOD** -> gui.shared.gui_items.processors.player_satisfaction_rating.Processor._Processor__confirm (Runtime class dictionary)
- gui.shared.gui_items.processors.player_satisfaction_rating.Processor - **DECLARES_METHOD** -> gui.shared.gui_items.processors.player_satisfaction_rating.Processor._getResCodeHandler (Runtime class dictionary)
- gui.shared.gui_items.processors.player_satisfaction_rating.Processor - **DECLARES_METHOD** -> gui.shared.gui_items.processors.player_satisfaction_rating.Processor._response (Runtime class dictionary)
- gui.shared.gui_items.processors.player_satisfaction_rating.PlayerSatisfactionRatingProcessor - **INHERITS** -> gui.shared.gui_items.processors.Processor (Runtime class __bases__)
- gui.shared.gui_items.processors.player_satisfaction_rating.PlayerSatisfactionRatingProcessor - **DECLARES_METHOD** -> gui.shared.gui_items.processors.player_satisfaction_rating.PlayerSatisfactionRatingProcessor._request (Runtime class dictionary)
- gui.shared.gui_items.processors.player_satisfaction_rating - **IMPORTS** -> BigWorld (Runtime module namespace reference)