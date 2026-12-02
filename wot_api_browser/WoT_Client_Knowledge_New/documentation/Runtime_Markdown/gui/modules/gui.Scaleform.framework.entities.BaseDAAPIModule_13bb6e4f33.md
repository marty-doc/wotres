# gui.Scaleform.framework.entities.BaseDAAPIModule

- **Source:** REPL
- **Source Status:** CONFIRMED
- **Topic:** User Interface
- **Identifier:** REPL://module/gui.Scaleform.framework.entities.BaseDAAPIModule
- **Objects:** 15
- **Updated:** 2026-12-02 11:03:22

## Objects

### gui.Scaleform.framework.entities.BaseDAAPIModule

- Type: module
- Evidence Levels: CONFIRMED

**Representation:**

scripts/client/gui/Scaleform/framework/entities/BaseDAAPIModule.pyc

**Attributes and Metadata (JSON):**

{
  "attribute_count": 12, 
  "attribute_names": [
    "BaseDAAPIModule", 
    "BaseDAAPIModuleMeta", 
    "SoftException", 
    "_logger", 
    "absolute_import", 
    "logging"
  ]
}

**Additional Topics:** Equipment and Consumables

### gui.Scaleform.framework.entities.BaseDAAPIModule.BaseDAAPIModule

- Type: class
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "attribute_count": 11, 
  "attribute_names": [
    "_destroy", 
    "_getPyReloading", 
    "_populate", 
    "_printOverrideError", 
    "app", 
    "setEnvironment", 
    "setFlashObject", 
    "setPyReloading"
  ], 
  "bases": [
    "gui.Scaleform.framework.entities.abstract.BaseDAAPIModuleMeta.BaseDAAPIModuleMeta"
  ]
}

**Additional Topics:** Equipment and Consumables

### gui.Scaleform.framework.entities.BaseDAAPIModule.BaseDAAPIModule._destroy

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.framework.entities.BaseDAAPIModule.BaseDAAPIModule"
}

**Additional Topics:** Damage and Destruction, Equipment and Consumables

### gui.Scaleform.framework.entities.BaseDAAPIModule.BaseDAAPIModule._getPyReloading

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.framework.entities.BaseDAAPIModule.BaseDAAPIModule"
}

**Additional Topics:** Equipment and Consumables

### gui.Scaleform.framework.entities.BaseDAAPIModule.BaseDAAPIModule._populate

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.framework.entities.BaseDAAPIModule.BaseDAAPIModule"
}

**Additional Topics:** Equipment and Consumables

### gui.Scaleform.framework.entities.BaseDAAPIModule.BaseDAAPIModule._printOverrideError

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, methodName)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.framework.entities.BaseDAAPIModule.BaseDAAPIModule"
}

**Additional Topics:** Equipment and Consumables

### gui.Scaleform.framework.entities.BaseDAAPIModule.BaseDAAPIModule.app

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.Scaleform.framework.entities.BaseDAAPIModule.BaseDAAPIModule"
}

**Additional Topics:** Equipment and Consumables

### gui.Scaleform.framework.entities.BaseDAAPIModule.BaseDAAPIModule.setEnvironment

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, app)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.framework.entities.BaseDAAPIModule.BaseDAAPIModule"
}

**Additional Topics:** Equipment and Consumables, Maps and Environment

### gui.Scaleform.framework.entities.BaseDAAPIModule.BaseDAAPIModule.setFlashObject

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.framework.entities.BaseDAAPIModule.BaseDAAPIModule"
}

### gui.Scaleform.framework.entities.BaseDAAPIModule.BaseDAAPIModule.setPyReloading

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, flag)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.framework.entities.BaseDAAPIModule.BaseDAAPIModule"
}

**Additional Topics:** Equipment and Consumables

### gui.Scaleform.framework.entities.BaseDAAPIModule.BaseDAAPIModuleMeta

- Type: class
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "attribute_count": 4, 
  "attribute_names": [
    "as_disposeS", 
    "as_populateS"
  ], 
  "bases": [
    "gui.Scaleform.framework.entities.DAAPIEntity.DAAPIEntity"
  ]
}

**Additional Topics:** Equipment and Consumables

### gui.Scaleform.framework.entities.BaseDAAPIModule.BaseDAAPIModuleMeta.as_disposeS

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.framework.entities.BaseDAAPIModule.BaseDAAPIModuleMeta"
}

**Additional Topics:** Equipment and Consumables

### gui.Scaleform.framework.entities.BaseDAAPIModule.BaseDAAPIModuleMeta.as_populateS

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.framework.entities.BaseDAAPIModule.BaseDAAPIModuleMeta"
}

**Additional Topics:** Equipment and Consumables

### gui.Scaleform.framework.entities.BaseDAAPIModule.SoftException

- Type: class
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "attribute_count": 3, 
  "attribute_names": [], 
  "bases": [
    "exceptions.Exception"
  ]
}

**Additional Topics:** Equipment and Consumables, Logging and Diagnostics

### gui.Scaleform.framework.entities.BaseDAAPIModule._logger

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

**Additional Topics:** Equipment and Consumables, Logging and Diagnostics

## Relationships

- gui.Scaleform.framework.entities.BaseDAAPIModule.BaseDAAPIModule - **INHERITS** -> gui.Scaleform.framework.entities.abstract.BaseDAAPIModuleMeta.BaseDAAPIModuleMeta (Runtime class __bases__)
- gui.Scaleform.framework.entities.BaseDAAPIModule.BaseDAAPIModule - **DECLARES_METHOD** -> gui.Scaleform.framework.entities.BaseDAAPIModule.BaseDAAPIModule._printOverrideError (Runtime class dictionary)
- gui.Scaleform.framework.entities.BaseDAAPIModule.BaseDAAPIModule - **DECLARES_METHOD** -> gui.Scaleform.framework.entities.BaseDAAPIModule.BaseDAAPIModule.setPyReloading (Runtime class dictionary)
- gui.Scaleform.framework.entities.BaseDAAPIModule.BaseDAAPIModule - **DECLARES_METHOD** -> gui.Scaleform.framework.entities.BaseDAAPIModule.BaseDAAPIModule._getPyReloading (Runtime class dictionary)
- gui.Scaleform.framework.entities.BaseDAAPIModule.BaseDAAPIModule - **DECLARES_METHOD** -> gui.Scaleform.framework.entities.BaseDAAPIModule.BaseDAAPIModule._populate (Runtime class dictionary)
- gui.Scaleform.framework.entities.BaseDAAPIModule.BaseDAAPIModule - **DECLARES_METHOD** -> gui.Scaleform.framework.entities.BaseDAAPIModule.BaseDAAPIModule.setEnvironment (Runtime class dictionary)
- gui.Scaleform.framework.entities.BaseDAAPIModule.BaseDAAPIModule - **DECLARES_METHOD** -> gui.Scaleform.framework.entities.BaseDAAPIModule.BaseDAAPIModule._destroy (Runtime class dictionary)
- gui.Scaleform.framework.entities.BaseDAAPIModule.BaseDAAPIModule - **DECLARES_PROPERTY** -> gui.Scaleform.framework.entities.BaseDAAPIModule.BaseDAAPIModule.app (Runtime property descriptor)
- gui.Scaleform.framework.entities.BaseDAAPIModule.BaseDAAPIModule - **DECLARES_METHOD** -> gui.Scaleform.framework.entities.BaseDAAPIModule.BaseDAAPIModule.setFlashObject (Runtime class dictionary)
- gui.Scaleform.framework.entities.BaseDAAPIModule - **EXPOSES_RUNTIME_INSTANCE** -> BWLogging.BWLogger (Instance found in module global namespace)
- gui.Scaleform.framework.entities.BaseDAAPIModule.BaseDAAPIModuleMeta - **INHERITS** -> gui.Scaleform.framework.entities.DAAPIEntity.DAAPIEntity (Runtime class __bases__)
- gui.Scaleform.framework.entities.BaseDAAPIModule.BaseDAAPIModuleMeta - **DECLARES_METHOD** -> gui.Scaleform.framework.entities.BaseDAAPIModule.BaseDAAPIModuleMeta.as_populateS (Runtime class dictionary)
- gui.Scaleform.framework.entities.BaseDAAPIModule.BaseDAAPIModuleMeta - **DECLARES_METHOD** -> gui.Scaleform.framework.entities.BaseDAAPIModule.BaseDAAPIModuleMeta.as_disposeS (Runtime class dictionary)
- gui.Scaleform.framework.entities.BaseDAAPIModule - **IMPORTS** -> logging (Runtime module namespace reference)
- gui.Scaleform.framework.entities.BaseDAAPIModule.SoftException - **INHERITS** -> exceptions.Exception (Runtime class __bases__)