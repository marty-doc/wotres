# gui.pet_system.processor

- **Source:** REPL
- **Source Status:** CONFIRMED
- **Topic:** Equipment and Consumables
- **Identifier:** REPL://module/gui.pet_system.processor
- **Objects:** 32
- **Updated:** 2026-12-02 11:14:51

## Objects

### gui.pet_system.processor

- Type: module
- Evidence Levels: CONFIRMED

**Representation:**

scripts/client/gui/pet_system/processor.pyc

**Attributes and Metadata (JSON):**

{
  "attribute_count": 21, 
  "attribute_names": [
    "BigWorld", 
    "FirstClickSynergyProcessor", 
    "PetEventOpenProcessor", 
    "PetPurchaseProcessor", 
    "PetSystemProcessor", 
    "Processor", 
    "R", 
    "SelectActivePetProcessor", 
    "SelectPetActiveBonusProcessor", 
    "SelectPetNameProcessor", 
    "SelectPetStateProcessor", 
    "SystemMessages", 
    "_logger", 
    "backport", 
    "logging"
  ]
}

**Additional Topics:** Platform and System Integration, User Interface

### gui.pet_system.processor.FirstClickSynergyProcessor

- Type: class
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "attribute_count": 4, 
  "attribute_names": [
    "_request"
  ], 
  "bases": [
    "gui.pet_system.processor.PetSystemProcessor"
  ]
}

**Additional Topics:** Platform and System Integration, User Interface

### gui.pet_system.processor.FirstClickSynergyProcessor._request

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, callback)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.pet_system.processor.FirstClickSynergyProcessor"
}

**Additional Topics:** Platform and System Integration, Client-Server Communication, User Interface, Missions and Objectives

### gui.pet_system.processor.PetEventOpenProcessor

- Type: class
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "attribute_count": 3, 
  "attribute_names": [
    "_request"
  ], 
  "bases": [
    "gui.pet_system.processor.PetSystemProcessor"
  ]
}

**Additional Topics:** Platform and System Integration, Events and Handlers, User Interface

### gui.pet_system.processor.PetEventOpenProcessor._request

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, callback)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.pet_system.processor.PetEventOpenProcessor"
}

**Additional Topics:** Platform and System Integration, Client-Server Communication, Events and Handlers, User Interface

### gui.pet_system.processor.PetPurchaseProcessor

- Type: class
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "attribute_count": 4, 
  "attribute_names": [
    "_request"
  ], 
  "bases": [
    "gui.pet_system.processor.PetSystemProcessor"
  ]
}

**Additional Topics:** Platform and System Integration, User Interface, Store and Purchases

### gui.pet_system.processor.PetPurchaseProcessor._request

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, callback)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.pet_system.processor.PetPurchaseProcessor"
}

**Additional Topics:** Platform and System Integration, Client-Server Communication, User Interface, Missions and Objectives

### gui.pet_system.processor.PetSystemProcessor

- Type: class
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "attribute_count": 3, 
  "attribute_names": [
    "_errorHandler"
  ], 
  "bases": [
    "gui.shared.gui_items.processors.Processor"
  ]
}

**Additional Topics:** Platform and System Integration, User Interface

### gui.pet_system.processor.PetSystemProcessor._errorHandler

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.pet_system.processor.PetSystemProcessor"
}

**Additional Topics:** Platform and System Integration, Events and Handlers, User Interface

### gui.pet_system.processor.Processor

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

**Additional Topics:** Platform and System Integration, User Interface

### gui.pet_system.processor.Processor._Processor__confirm

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (*args, **kwargs)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.pet_system.processor.Processor"
}

**Additional Topics:** Platform and System Integration, User Interface

### gui.pet_system.processor.Processor._Processor__validate

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (*args, **kwargs)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.pet_system.processor.Processor"
}

**Additional Topics:** Platform and System Integration, User Interface, Security and Validation

### gui.pet_system.processor.Processor._errorHandler

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.pet_system.processor.Processor"
}

**Additional Topics:** Platform and System Integration, Events and Handlers, User Interface

### gui.pet_system.processor.Processor._getResCodeHandler

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, code, baseHandler)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.pet_system.processor.Processor"
}

**Additional Topics:** Platform and System Integration, Events and Handlers, User Interface

### gui.pet_system.processor.Processor._lockedVehicleHandler

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.pet_system.processor.Processor"
}

**Additional Topics:** Platform and System Integration, Events and Handlers, User Interface, Vehicles

### gui.pet_system.processor.Processor._request

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, callback)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.pet_system.processor.Processor"
}

**Additional Topics:** Platform and System Integration, Client-Server Communication, User Interface, Missions and Objectives

### gui.pet_system.processor.Processor._response

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.pet_system.processor.Processor"
}

**Additional Topics:** Platform and System Integration, Client-Server Communication, User Interface

### gui.pet_system.processor.Processor._successHandler

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.pet_system.processor.Processor"
}

**Additional Topics:** Platform and System Integration, Events and Handlers, User Interface

### gui.pet_system.processor.Processor.addPlugin

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, plugin)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.pet_system.processor.Processor"
}

**Additional Topics:** Platform and System Integration, User Interface

### gui.pet_system.processor.Processor.addPlugins

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, plugins)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.pet_system.processor.Processor"
}

**Additional Topics:** Platform and System Integration, User Interface

### gui.pet_system.processor.Processor.getPluginsByType

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, pluginType)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.pet_system.processor.Processor"
}

**Additional Topics:** Platform and System Integration, User Interface

### gui.pet_system.processor.Processor.request

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (*args, **kwargs)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.pet_system.processor.Processor"
}

**Additional Topics:** Platform and System Integration, Client-Server Communication, User Interface, Missions and Objectives

### gui.pet_system.processor.R

- Type: function
- Evidence Levels: CONFIRMED

**Documentation:**

Accessor for a node in the WULF resource tree (the 'R' object).
Attribute access (R.images.foo) walks the tree; each attribute returns
another ResAccessor for the child node. Mirrors the Gameface-side DynAccessor.

**Attributes and Metadata (JSON):**

{
  "callable": true
}

**Additional Topics:** Platform and System Integration, XML and Game Configuration, User Interface, Resources and Configuration

### gui.pet_system.processor.SelectActivePetProcessor

- Type: class
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "attribute_count": 4, 
  "attribute_names": [
    "_request"
  ], 
  "bases": [
    "gui.pet_system.processor.PetSystemProcessor"
  ]
}

**Additional Topics:** Platform and System Integration, User Interface

### gui.pet_system.processor.SelectActivePetProcessor._request

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, callback)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.pet_system.processor.SelectActivePetProcessor"
}

**Additional Topics:** Platform and System Integration, Client-Server Communication, User Interface, Missions and Objectives

### gui.pet_system.processor.SelectPetActiveBonusProcessor

- Type: class
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "attribute_count": 4, 
  "attribute_names": [
    "_request"
  ], 
  "bases": [
    "gui.pet_system.processor.PetSystemProcessor"
  ]
}

**Additional Topics:** Platform and System Integration, User Interface

### gui.pet_system.processor.SelectPetActiveBonusProcessor._request

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, callback)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.pet_system.processor.SelectPetActiveBonusProcessor"
}

**Additional Topics:** Platform and System Integration, Client-Server Communication, User Interface, Missions and Objectives

### gui.pet_system.processor.SelectPetNameProcessor

- Type: class
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "attribute_count": 4, 
  "attribute_names": [
    "_request"
  ], 
  "bases": [
    "gui.pet_system.processor.PetSystemProcessor"
  ]
}

**Additional Topics:** Platform and System Integration, User Interface

### gui.pet_system.processor.SelectPetNameProcessor._request

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, callback)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.pet_system.processor.SelectPetNameProcessor"
}

**Additional Topics:** Platform and System Integration, Client-Server Communication, User Interface, Missions and Objectives

### gui.pet_system.processor.SelectPetStateProcessor

- Type: class
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "attribute_count": 4, 
  "attribute_names": [
    "_request"
  ], 
  "bases": [
    "gui.pet_system.processor.PetSystemProcessor"
  ]
}

**Additional Topics:** Platform and System Integration, User Interface

### gui.pet_system.processor.SelectPetStateProcessor._request

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, callback)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.pet_system.processor.SelectPetStateProcessor"
}

**Additional Topics:** Platform and System Integration, Client-Server Communication, User Interface, Missions and Objectives

### gui.pet_system.processor._logger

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

**Additional Topics:** Platform and System Integration, User Interface, Logging and Diagnostics

## Relationships

- gui.pet_system.processor.SelectPetActiveBonusProcessor - **INHERITS** -> gui.pet_system.processor.PetSystemProcessor (Runtime class __bases__)
- gui.pet_system.processor.SelectPetActiveBonusProcessor - **DECLARES_METHOD** -> gui.pet_system.processor.SelectPetActiveBonusProcessor._request (Runtime class dictionary)
- gui.pet_system.processor - **IMPORTS** -> logging (Runtime module namespace reference)
- gui.pet_system.processor.PetEventOpenProcessor - **INHERITS** -> gui.pet_system.processor.PetSystemProcessor (Runtime class __bases__)
- gui.pet_system.processor.PetEventOpenProcessor - **DECLARES_METHOD** -> gui.pet_system.processor.PetEventOpenProcessor._request (Runtime class dictionary)
- gui.pet_system.processor.PetSystemProcessor - **INHERITS** -> gui.shared.gui_items.processors.Processor (Runtime class __bases__)
- gui.pet_system.processor.PetSystemProcessor - **DECLARES_METHOD** -> gui.pet_system.processor.PetSystemProcessor._errorHandler (Runtime class dictionary)
- gui.pet_system.processor - **EXPOSES_RUNTIME_INSTANCE** -> BWLogging.BWLogger (Instance found in module global namespace)
- gui.pet_system.processor.SelectActivePetProcessor - **INHERITS** -> gui.pet_system.processor.PetSystemProcessor (Runtime class __bases__)
- gui.pet_system.processor.SelectActivePetProcessor - **DECLARES_METHOD** -> gui.pet_system.processor.SelectActivePetProcessor._request (Runtime class dictionary)
- gui.pet_system.processor.SelectPetStateProcessor - **INHERITS** -> gui.pet_system.processor.PetSystemProcessor (Runtime class __bases__)
- gui.pet_system.processor.SelectPetStateProcessor - **DECLARES_METHOD** -> gui.pet_system.processor.SelectPetStateProcessor._request (Runtime class dictionary)
- gui.pet_system.processor.PetPurchaseProcessor - **INHERITS** -> gui.pet_system.processor.PetSystemProcessor (Runtime class __bases__)
- gui.pet_system.processor.PetPurchaseProcessor - **DECLARES_METHOD** -> gui.pet_system.processor.PetPurchaseProcessor._request (Runtime class dictionary)
- gui.pet_system.processor - **IMPORTS** -> gui.impl.backport (Runtime module namespace reference)
- gui.pet_system.processor - **IMPORTS** -> gui.SystemMessages (Runtime module namespace reference)
- gui.pet_system.processor.FirstClickSynergyProcessor - **INHERITS** -> gui.pet_system.processor.PetSystemProcessor (Runtime class __bases__)
- gui.pet_system.processor.FirstClickSynergyProcessor - **DECLARES_METHOD** -> gui.pet_system.processor.FirstClickSynergyProcessor._request (Runtime class dictionary)
- gui.pet_system.processor.SelectPetNameProcessor - **INHERITS** -> gui.pet_system.processor.PetSystemProcessor (Runtime class __bases__)
- gui.pet_system.processor.SelectPetNameProcessor - **DECLARES_METHOD** -> gui.pet_system.processor.SelectPetNameProcessor._request (Runtime class dictionary)
- gui.pet_system.processor.Processor - **INHERITS** -> __builtin__.object (Runtime class __bases__)
- gui.pet_system.processor.Processor - **DECLARES_METHOD** -> gui.pet_system.processor.Processor.getPluginsByType (Runtime class dictionary)
- gui.pet_system.processor.Processor - **DECLARES_METHOD** -> gui.pet_system.processor.Processor._Processor__validate (Runtime class dictionary)
- gui.pet_system.processor.Processor - **DECLARES_METHOD** -> gui.pet_system.processor.Processor._request (Runtime class dictionary)
- gui.pet_system.processor.Processor - **DECLARES_METHOD** -> gui.pet_system.processor.Processor._lockedVehicleHandler (Runtime class dictionary)
- gui.pet_system.processor.Processor - **DECLARES_METHOD** -> gui.pet_system.processor.Processor.addPlugin (Runtime class dictionary)
- gui.pet_system.processor.Processor - **DECLARES_METHOD** -> gui.pet_system.processor.Processor._successHandler (Runtime class dictionary)
- gui.pet_system.processor.Processor - **DECLARES_METHOD** -> gui.pet_system.processor.Processor._errorHandler (Runtime class dictionary)
- gui.pet_system.processor.Processor - **DECLARES_METHOD** -> gui.pet_system.processor.Processor.request (Runtime class dictionary)
- gui.pet_system.processor.Processor - **DECLARES_METHOD** -> gui.pet_system.processor.Processor.addPlugins (Runtime class dictionary)
- gui.pet_system.processor.Processor - **DECLARES_METHOD** -> gui.pet_system.processor.Processor._Processor__confirm (Runtime class dictionary)
- gui.pet_system.processor.Processor - **DECLARES_METHOD** -> gui.pet_system.processor.Processor._getResCodeHandler (Runtime class dictionary)
- gui.pet_system.processor.Processor - **DECLARES_METHOD** -> gui.pet_system.processor.Processor._response (Runtime class dictionary)
- gui.pet_system.processor - **IMPORTS** -> BigWorld (Runtime module namespace reference)