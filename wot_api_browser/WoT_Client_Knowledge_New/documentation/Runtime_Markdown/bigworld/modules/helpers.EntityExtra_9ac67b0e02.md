# helpers.EntityExtra

- **Source:** REPL
- **Source Status:** CONFIRMED
- **Topic:** BigWorld Engine
- **Identifier:** REPL://module/helpers.EntityExtra
- **Objects:** 16
- **Updated:** 2026-12-02 11:18:11

## Objects

### helpers.EntityExtra

- Type: module
- Evidence Levels: CONFIRMED

**Representation:**

scripts/client/helpers/EntityExtra.pyc

**Attributes and Metadata (JSON):**

{
  "attribute_count": 10, 
  "attribute_names": [
    "EntityExtra", 
    "LOG_CURRENT_EXCEPTION", 
    "SoftException", 
    "absolute_import"
  ]
}

**Additional Topics:** Entities and Components, Equipment and Consumables

### helpers.EntityExtra.EntityExtra

- Type: class
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "attribute_count": 18, 
  "attribute_names": [
    "_cleanup", 
    "_newData", 
    "_raiseWrongConfig", 
    "_readConfig", 
    "_start", 
    "_update", 
    "index", 
    "isRunningFor", 
    "name", 
    "prerequisites", 
    "startFor", 
    "stop", 
    "stopFor", 
    "updateFor"
  ], 
  "bases": [
    "__builtin__.object"
  ]
}

**Additional Topics:** Entities and Components, Equipment and Consumables

### helpers.EntityExtra.EntityExtra._cleanup

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, data)

**Attributes and Metadata (JSON):**

{
  "owner_class": "helpers.EntityExtra.EntityExtra"
}

**Additional Topics:** Entities and Components, Equipment and Consumables

### helpers.EntityExtra.EntityExtra._newData

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, entity)

**Attributes and Metadata (JSON):**

{
  "owner_class": "helpers.EntityExtra.EntityExtra"
}

**Additional Topics:** Entities and Components, Equipment and Consumables

### helpers.EntityExtra.EntityExtra._raiseWrongConfig

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, paramName, containerName)

**Attributes and Metadata (JSON):**

{
  "owner_class": "helpers.EntityExtra.EntityExtra"
}

**Additional Topics:** Entities and Components, Equipment and Consumables, Resources and Configuration

### helpers.EntityExtra.EntityExtra._readConfig

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, dataSection, containerName)

**Attributes and Metadata (JSON):**

{
  "owner_class": "helpers.EntityExtra.EntityExtra"
}

**Additional Topics:** Entities and Components, Equipment and Consumables, Resources and Configuration

### helpers.EntityExtra.EntityExtra._start

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, data, args)

**Attributes and Metadata (JSON):**

{
  "owner_class": "helpers.EntityExtra.EntityExtra"
}

**Additional Topics:** Entities and Components, Equipment and Consumables

### helpers.EntityExtra.EntityExtra._update

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, data, args)

**Attributes and Metadata (JSON):**

{
  "owner_class": "helpers.EntityExtra.EntityExtra"
}

**Additional Topics:** Entities and Components, Equipment and Consumables

### helpers.EntityExtra.EntityExtra.isRunningFor

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, entity)

**Attributes and Metadata (JSON):**

{
  "owner_class": "helpers.EntityExtra.EntityExtra"
}

**Additional Topics:** Entities and Components, Equipment and Consumables

### helpers.EntityExtra.EntityExtra.prerequisites

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "helpers.EntityExtra.EntityExtra"
}

**Additional Topics:** Entities and Components, Equipment and Consumables

### helpers.EntityExtra.EntityExtra.startFor

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "helpers.EntityExtra.EntityExtra"
}

**Additional Topics:** Entities and Components, Equipment and Consumables

### helpers.EntityExtra.EntityExtra.stop

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, data)

**Attributes and Metadata (JSON):**

{
  "owner_class": "helpers.EntityExtra.EntityExtra"
}

**Additional Topics:** Entities and Components, Equipment and Consumables

### helpers.EntityExtra.EntityExtra.stopFor

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, entity)

**Attributes and Metadata (JSON):**

{
  "owner_class": "helpers.EntityExtra.EntityExtra"
}

**Additional Topics:** Entities and Components, Equipment and Consumables

### helpers.EntityExtra.EntityExtra.updateFor

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, entity, args)

**Attributes and Metadata (JSON):**

{
  "owner_class": "helpers.EntityExtra.EntityExtra"
}

**Additional Topics:** Entities and Components, Equipment and Consumables

### helpers.EntityExtra.LOG_CURRENT_EXCEPTION

- Type: function
- Evidence Levels: CONFIRMED
- Signature: (tags=())

**Attributes and Metadata (JSON):**

{
  "callable": true
}

**Additional Topics:** Entities and Components, Equipment and Consumables, Logging and Diagnostics

### helpers.EntityExtra.SoftException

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

**Additional Topics:** Entities and Components, Equipment and Consumables, Logging and Diagnostics

## Relationships

- helpers.EntityExtra.EntityExtra - **INHERITS** -> __builtin__.object (Runtime class __bases__)
- helpers.EntityExtra.EntityExtra - **DECLARES_METHOD** -> helpers.EntityExtra.EntityExtra._update (Runtime class dictionary)
- helpers.EntityExtra.EntityExtra - **DECLARES_METHOD** -> helpers.EntityExtra.EntityExtra._raiseWrongConfig (Runtime class dictionary)
- helpers.EntityExtra.EntityExtra - **DECLARES_METHOD** -> helpers.EntityExtra.EntityExtra.prerequisites (Runtime class dictionary)
- helpers.EntityExtra.EntityExtra - **DECLARES_METHOD** -> helpers.EntityExtra.EntityExtra.stopFor (Runtime class dictionary)
- helpers.EntityExtra.EntityExtra - **DECLARES_METHOD** -> helpers.EntityExtra.EntityExtra.stop (Runtime class dictionary)
- helpers.EntityExtra.EntityExtra - **DECLARES_METHOD** -> helpers.EntityExtra.EntityExtra._cleanup (Runtime class dictionary)
- helpers.EntityExtra.EntityExtra - **DECLARES_METHOD** -> helpers.EntityExtra.EntityExtra.updateFor (Runtime class dictionary)
- helpers.EntityExtra.EntityExtra - **DECLARES_METHOD** -> helpers.EntityExtra.EntityExtra._start (Runtime class dictionary)
- helpers.EntityExtra.EntityExtra - **DECLARES_METHOD** -> helpers.EntityExtra.EntityExtra.startFor (Runtime class dictionary)
- helpers.EntityExtra.EntityExtra - **DECLARES_METHOD** -> helpers.EntityExtra.EntityExtra.isRunningFor (Runtime class dictionary)
- helpers.EntityExtra.EntityExtra - **DECLARES_METHOD** -> helpers.EntityExtra.EntityExtra._newData (Runtime class dictionary)
- helpers.EntityExtra.EntityExtra - **DECLARES_METHOD** -> helpers.EntityExtra.EntityExtra._readConfig (Runtime class dictionary)
- helpers.EntityExtra.SoftException - **INHERITS** -> exceptions.Exception (Runtime class __bases__)