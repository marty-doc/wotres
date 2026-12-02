# grinch_common.visual_script_common

- **Source:** REPL
- **Source Status:** CONFIRMED
- **Topic:** Equipment and Consumables
- **Identifier:** REPL://module/grinch_common.visual_script_common
- **Objects:** 15
- **Updated:** 2026-12-02 11:00:34

## Objects

### grinch_common.visual_script_common

- Type: module
- Evidence Levels: CONFIRMED

**Representation:**

grinch/scripts/common/grinch_common/visual_script_common/__init__.pyc

**Attributes and Metadata (JSON):**

{
  "attribute_count": 14, 
  "attribute_names": [
    "ASPECT", 
    "VSBlockRegistrar", 
    "absolute_import", 
    "arena_blocks", 
    "cgf_blocks", 
    "g_blockRegistrar", 
    "vehicle_blocks"
  ]
}

### grinch_common.visual_script_common.ASPECT

- Type: class
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "attribute_count": 8, 
  "attribute_names": [
    "ALL", 
    "CLIENT", 
    "HANGAR", 
    "SERVER"
  ], 
  "bases": [
    "__builtin__.object"
  ]
}

### grinch_common.visual_script_common.VSBlockRegistrar

- Type: class
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "attribute_count": 16, 
  "attribute_names": [
    "aspects", 
    "getBlocks", 
    "getContexts", 
    "getEnums", 
    "getStructs", 
    "getTypes", 
    "regBlock", 
    "regBlocksFromModule", 
    "regContext", 
    "regType", 
    "regTypesFromModule"
  ], 
  "bases": [
    "__builtin__.object"
  ]
}

### grinch_common.visual_script_common.VSBlockRegistrar.aspects

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "grinch_common.visual_script_common.VSBlockRegistrar"
}

### grinch_common.visual_script_common.VSBlockRegistrar.getBlocks

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "grinch_common.visual_script_common.VSBlockRegistrar"
}

### grinch_common.visual_script_common.VSBlockRegistrar.getContexts

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "grinch_common.visual_script_common.VSBlockRegistrar"
}

**Additional Topics:** Localization and Text

### grinch_common.visual_script_common.VSBlockRegistrar.getEnums

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "grinch_common.visual_script_common.VSBlockRegistrar"
}

### grinch_common.visual_script_common.VSBlockRegistrar.getStructs

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "grinch_common.visual_script_common.VSBlockRegistrar"
}

### grinch_common.visual_script_common.VSBlockRegistrar.getTypes

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "grinch_common.visual_script_common.VSBlockRegistrar"
}

### grinch_common.visual_script_common.VSBlockRegistrar.regBlock

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, block)

**Attributes and Metadata (JSON):**

{
  "owner_class": "grinch_common.visual_script_common.VSBlockRegistrar"
}

### grinch_common.visual_script_common.VSBlockRegistrar.regBlocksFromModule

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, module)

**Attributes and Metadata (JSON):**

{
  "owner_class": "grinch_common.visual_script_common.VSBlockRegistrar"
}

### grinch_common.visual_script_common.VSBlockRegistrar.regContext

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, ctx)

**Attributes and Metadata (JSON):**

{
  "owner_class": "grinch_common.visual_script_common.VSBlockRegistrar"
}

**Additional Topics:** Localization and Text

### grinch_common.visual_script_common.VSBlockRegistrar.regType

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, cls)

**Attributes and Metadata (JSON):**

{
  "owner_class": "grinch_common.visual_script_common.VSBlockRegistrar"
}

### grinch_common.visual_script_common.VSBlockRegistrar.regTypesFromModule

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, module)

**Attributes and Metadata (JSON):**

{
  "owner_class": "grinch_common.visual_script_common.VSBlockRegistrar"
}

### grinch_common.visual_script_common.g_blockRegistrar

- Type: runtime_instance
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "attribute_count": 9, 
  "attribute_names": [
    {
      "name": "_domainBlocks", 
      "type": "__builtin__.list"
    }, 
    {
      "name": "_domainStructs", 
      "type": "__builtin__.list"
    }, 
    {
      "name": "_aspects", 
      "type": "__builtin__.set"
    }, 
    {
      "name": "_isEngineLoadContexts", 
      "type": "__builtin__.bool"
    }, 
    {
      "name": "_isEngineLoadBlocks", 
      "type": "__builtin__.bool"
    }, 
    {
      "name": "_isEngineLoadTypes", 
      "type": "__builtin__.bool"
    }, 
    {
      "name": "_domainEnums", 
      "type": "__builtin__.list"
    }, 
    {
      "name": "_domainContexts", 
      "type": "__builtin__.dict"
    }, 
    {
      "name": "_domainTypes", 
      "type": "__builtin__.list"
    }
  ], 
  "class": "visual_script.registrar.VSBlockRegistrar"
}

## Relationships

- grinch_common.visual_script_common - **EXPOSES_RUNTIME_INSTANCE** -> visual_script.registrar.VSBlockRegistrar (Instance found in module global namespace)
- grinch_common.visual_script_common - **IMPORTS** -> grinch_common.visual_script_common.vehicle_blocks (Runtime module namespace reference)
- grinch_common.visual_script_common - **IMPORTS** -> grinch_common.visual_script_common.cgf_blocks (Runtime module namespace reference)
- grinch_common.visual_script_common.ASPECT - **INHERITS** -> __builtin__.object (Runtime class __bases__)
- grinch_common.visual_script_common - **IMPORTS** -> grinch_common.visual_script_common.arena_blocks (Runtime module namespace reference)
- grinch_common.visual_script_common.VSBlockRegistrar - **INHERITS** -> __builtin__.object (Runtime class __bases__)
- grinch_common.visual_script_common.VSBlockRegistrar - **DECLARES_METHOD** -> grinch_common.visual_script_common.VSBlockRegistrar.regTypesFromModule (Runtime class dictionary)
- grinch_common.visual_script_common.VSBlockRegistrar - **DECLARES_PROPERTY** -> grinch_common.visual_script_common.VSBlockRegistrar.aspects (Runtime property descriptor)
- grinch_common.visual_script_common.VSBlockRegistrar - **DECLARES_METHOD** -> grinch_common.visual_script_common.VSBlockRegistrar.regBlocksFromModule (Runtime class dictionary)
- grinch_common.visual_script_common.VSBlockRegistrar - **DECLARES_METHOD** -> grinch_common.visual_script_common.VSBlockRegistrar.getEnums (Runtime class dictionary)
- grinch_common.visual_script_common.VSBlockRegistrar - **DECLARES_METHOD** -> grinch_common.visual_script_common.VSBlockRegistrar.regBlock (Runtime class dictionary)
- grinch_common.visual_script_common.VSBlockRegistrar - **DECLARES_METHOD** -> grinch_common.visual_script_common.VSBlockRegistrar.getStructs (Runtime class dictionary)
- grinch_common.visual_script_common.VSBlockRegistrar - **DECLARES_METHOD** -> grinch_common.visual_script_common.VSBlockRegistrar.getContexts (Runtime class dictionary)
- grinch_common.visual_script_common.VSBlockRegistrar - **DECLARES_METHOD** -> grinch_common.visual_script_common.VSBlockRegistrar.regType (Runtime class dictionary)
- grinch_common.visual_script_common.VSBlockRegistrar - **DECLARES_METHOD** -> grinch_common.visual_script_common.VSBlockRegistrar.getTypes (Runtime class dictionary)
- grinch_common.visual_script_common.VSBlockRegistrar - **DECLARES_METHOD** -> grinch_common.visual_script_common.VSBlockRegistrar.regContext (Runtime class dictionary)
- grinch_common.visual_script_common.VSBlockRegistrar - **DECLARES_METHOD** -> grinch_common.visual_script_common.VSBlockRegistrar.getBlocks (Runtime class dictionary)