# helpers.DecalMap

- **Source:** REPL
- **Source Status:** CONFIRMED
- **Topic:** Vehicle Customization
- **Identifier:** REPL://module/helpers.DecalMap
- **Objects:** 15
- **Updated:** 2026-12-02 11:18:09

## Objects

### helpers.DecalMap

- Type: module
- Evidence Levels: CONFIRMED

**Representation:**

scripts/client/helpers/DecalMap.pyc

**Attributes and Metadata (JSON):**

{
  "attribute_count": 22, 
  "attribute_names": [
    "BigWorld", 
    "DecalMap", 
    "IS_EDITOR", 
    "LOG_CURRENT_EXCEPTION", 
    "LOG_ERROR", 
    "ResMgr", 
    "_readCfg", 
    "_readFloat", 
    "absolute_import", 
    "g_instance", 
    "init", 
    "material_kinds", 
    "partial", 
    "pdc", 
    "typing", 
    "viewitems"
  ]
}

**Additional Topics:** Equipment and Consumables

### helpers.DecalMap.DecalMap

- Type: class
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "attribute_count": 9, 
  "attribute_names": [
    "_init", 
    "_initGroups", 
    "getIndex", 
    "getTextureSet"
  ], 
  "bases": [
    "__builtin__.object"
  ]
}

**Additional Topics:** Equipment and Consumables

### helpers.DecalMap.DecalMap._init

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, config)

**Attributes and Metadata (JSON):**

{
  "owner_class": "helpers.DecalMap.DecalMap"
}

**Additional Topics:** Equipment and Consumables

### helpers.DecalMap.DecalMap._initGroups

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "helpers.DecalMap.DecalMap"
}

**Additional Topics:** Equipment and Consumables

### helpers.DecalMap.DecalMap.getIndex

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, name)

**Attributes and Metadata (JSON):**

{
  "owner_class": "helpers.DecalMap.DecalMap"
}

**Additional Topics:** Equipment and Consumables

### helpers.DecalMap.DecalMap.getTextureSet

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, name)

**Attributes and Metadata (JSON):**

{
  "owner_class": "helpers.DecalMap.DecalMap"
}

**Additional Topics:** Equipment and Consumables, Localization and Text, Graphics and Rendering

### helpers.DecalMap.IS_EDITOR

- Type: constant
- Evidence Levels: CONFIRMED

**Representation:**

False

**Attributes and Metadata (JSON):**

{
  "value_type": "__builtin__.bool"
}

**Additional Topics:** Equipment and Consumables

### helpers.DecalMap.LOG_CURRENT_EXCEPTION

- Type: function
- Evidence Levels: CONFIRMED
- Signature: (tags=())

**Attributes and Metadata (JSON):**

{
  "callable": true
}

**Additional Topics:** Equipment and Consumables, Logging and Diagnostics

### helpers.DecalMap.LOG_ERROR

- Type: function
- Evidence Levels: CONFIRMED
- Signature: (msg, *kargs, **kwargs)

**Attributes and Metadata (JSON):**

{
  "callable": true
}

**Additional Topics:** Equipment and Consumables

### helpers.DecalMap._readCfg

- Type: function
- Evidence Levels: CONFIRMED
- Signature: (dataSec)

**Attributes and Metadata (JSON):**

{
  "callable": true
}

**Additional Topics:** Equipment and Consumables

### helpers.DecalMap._readFloat

- Type: function
- Evidence Levels: CONFIRMED
- Signature: (dataSec, name, minVal, maxVal, defaultVal)

**Attributes and Metadata (JSON):**

{
  "callable": true
}

**Additional Topics:** Equipment and Consumables

### helpers.DecalMap.g_instance

- Type: runtime_instance
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "attribute_count": 2, 
  "attribute_names": [
    {
      "name": "_DecalMap__texMap", 
      "type": "__builtin__.dict"
    }, 
    {
      "name": "_DecalMap__textureSets", 
      "type": "__builtin__.dict"
    }
  ], 
  "class": "helpers.DecalMap.DecalMap"
}

**Additional Topics:** Equipment and Consumables

### helpers.DecalMap.init

- Type: function
- Evidence Levels: CONFIRMED
- Signature: (section)

**Attributes and Metadata (JSON):**

{
  "callable": true
}

**Additional Topics:** Equipment and Consumables

### helpers.DecalMap.partial

- Type: class
- Evidence Levels: CONFIRMED

**Documentation:**

partial(func, *args, **keywords) - new function with partial application
    of the given arguments and keywords.

**Attributes and Metadata (JSON):**

{
  "attribute_count": 12, 
  "attribute_names": [
    "args", 
    "func", 
    "keywords"
  ], 
  "bases": [
    "__builtin__.object"
  ]
}

**Additional Topics:** Equipment and Consumables

### helpers.DecalMap.viewitems

- Type: function
- Evidence Levels: CONFIRMED
- Signature: (obj, **kwargs)

**Attributes and Metadata (JSON):**

{
  "callable": true
}

**Additional Topics:** Equipment and Consumables, User Interface

## Relationships

- helpers.DecalMap.partial - **INHERITS** -> __builtin__.object (Runtime class __bases__)
- helpers.DecalMap - **IMPORTS** -> ResMgr (Runtime module namespace reference)
- helpers.DecalMap - **EXPOSES_RUNTIME_INSTANCE** -> helpers.DecalMap.DecalMap (Instance found in module global namespace)
- helpers.DecalMap.DecalMap - **INHERITS** -> __builtin__.object (Runtime class __bases__)
- helpers.DecalMap.DecalMap - **DECLARES_METHOD** -> helpers.DecalMap.DecalMap.getIndex (Runtime class dictionary)
- helpers.DecalMap.DecalMap - **DECLARES_METHOD** -> helpers.DecalMap.DecalMap._initGroups (Runtime class dictionary)
- helpers.DecalMap.DecalMap - **DECLARES_METHOD** -> helpers.DecalMap.DecalMap._init (Runtime class dictionary)
- helpers.DecalMap.DecalMap - **DECLARES_METHOD** -> helpers.DecalMap.DecalMap.getTextureSet (Runtime class dictionary)
- helpers.DecalMap - **IMPORTS** -> typing (Runtime module namespace reference)
- helpers.DecalMap - **IMPORTS** -> material_kinds (Runtime module namespace reference)
- helpers.DecalMap - **IMPORTS** -> persistent_data_cache (Runtime module namespace reference)
- helpers.DecalMap - **IMPORTS** -> BigWorld (Runtime module namespace reference)