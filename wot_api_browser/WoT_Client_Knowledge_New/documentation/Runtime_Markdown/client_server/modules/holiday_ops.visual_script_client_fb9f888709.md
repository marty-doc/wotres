# holiday_ops.visual_script_client

- **Source:** REPL
- **Source Status:** CONFIRMED
- **Topic:** Client-Server Communication
- **Identifier:** REPL://module/holiday_ops.visual_script_client
- **Objects:** 15
- **Updated:** 2026-12-02 11:19:53

## Objects

### holiday_ops.visual_script_client

- Type: module
- Evidence Levels: CONFIRMED

**Representation:**

holiday_ops/scripts/client/holiday_ops/visual_script_client/__init__.pyc

**Attributes and Metadata (JSON):**

{
  "attribute_count": 13, 
  "attribute_names": [
    "ASPECT", 
    "VSBlockRegistrar", 
    "absolute_import", 
    "g_blockRegistrar", 
    "ho_blocks", 
    "winter_raid_entrypoint_blocks"
  ]
}

**Additional Topics:** Equipment and Consumables

### holiday_ops.visual_script_client.ASPECT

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

**Additional Topics:** Equipment and Consumables

### holiday_ops.visual_script_client.VSBlockRegistrar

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

**Additional Topics:** Equipment and Consumables

### holiday_ops.visual_script_client.VSBlockRegistrar.aspects

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "holiday_ops.visual_script_client.VSBlockRegistrar"
}

**Additional Topics:** Equipment and Consumables

### holiday_ops.visual_script_client.VSBlockRegistrar.getBlocks

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "holiday_ops.visual_script_client.VSBlockRegistrar"
}

**Additional Topics:** Equipment and Consumables

### holiday_ops.visual_script_client.VSBlockRegistrar.getContexts

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "holiday_ops.visual_script_client.VSBlockRegistrar"
}

**Additional Topics:** Equipment and Consumables, Localization and Text

### holiday_ops.visual_script_client.VSBlockRegistrar.getEnums

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "holiday_ops.visual_script_client.VSBlockRegistrar"
}

**Additional Topics:** Equipment and Consumables

### holiday_ops.visual_script_client.VSBlockRegistrar.getStructs

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "holiday_ops.visual_script_client.VSBlockRegistrar"
}

**Additional Topics:** Equipment and Consumables

### holiday_ops.visual_script_client.VSBlockRegistrar.getTypes

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "holiday_ops.visual_script_client.VSBlockRegistrar"
}

**Additional Topics:** Equipment and Consumables

### holiday_ops.visual_script_client.VSBlockRegistrar.regBlock

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, block)

**Attributes and Metadata (JSON):**

{
  "owner_class": "holiday_ops.visual_script_client.VSBlockRegistrar"
}

**Additional Topics:** Equipment and Consumables

### holiday_ops.visual_script_client.VSBlockRegistrar.regBlocksFromModule

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, module)

**Attributes and Metadata (JSON):**

{
  "owner_class": "holiday_ops.visual_script_client.VSBlockRegistrar"
}

**Additional Topics:** Equipment and Consumables

### holiday_ops.visual_script_client.VSBlockRegistrar.regContext

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, ctx)

**Attributes and Metadata (JSON):**

{
  "owner_class": "holiday_ops.visual_script_client.VSBlockRegistrar"
}

**Additional Topics:** Equipment and Consumables, Localization and Text

### holiday_ops.visual_script_client.VSBlockRegistrar.regType

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, cls)

**Attributes and Metadata (JSON):**

{
  "owner_class": "holiday_ops.visual_script_client.VSBlockRegistrar"
}

**Additional Topics:** Equipment and Consumables

### holiday_ops.visual_script_client.VSBlockRegistrar.regTypesFromModule

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, module)

**Attributes and Metadata (JSON):**

{
  "owner_class": "holiday_ops.visual_script_client.VSBlockRegistrar"
}

**Additional Topics:** Equipment and Consumables

### holiday_ops.visual_script_client.g_blockRegistrar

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

**Additional Topics:** Equipment and Consumables

## Relationships

- holiday_ops.visual_script_client.ASPECT - **INHERITS** -> __builtin__.object (Runtime class __bases__)
- holiday_ops.visual_script_client - **IMPORTS** -> holiday_ops.visual_script_client.ho_blocks (Runtime module namespace reference)
- holiday_ops.visual_script_client - **EXPOSES_RUNTIME_INSTANCE** -> visual_script.registrar.VSBlockRegistrar (Instance found in module global namespace)
- holiday_ops.visual_script_client - **IMPORTS** -> holiday_ops.visual_script_client.winter_raid_entrypoint_blocks (Runtime module namespace reference)
- holiday_ops.visual_script_client.VSBlockRegistrar - **INHERITS** -> __builtin__.object (Runtime class __bases__)
- holiday_ops.visual_script_client.VSBlockRegistrar - **DECLARES_METHOD** -> holiday_ops.visual_script_client.VSBlockRegistrar.regTypesFromModule (Runtime class dictionary)
- holiday_ops.visual_script_client.VSBlockRegistrar - **DECLARES_PROPERTY** -> holiday_ops.visual_script_client.VSBlockRegistrar.aspects (Runtime property descriptor)
- holiday_ops.visual_script_client.VSBlockRegistrar - **DECLARES_METHOD** -> holiday_ops.visual_script_client.VSBlockRegistrar.regBlocksFromModule (Runtime class dictionary)
- holiday_ops.visual_script_client.VSBlockRegistrar - **DECLARES_METHOD** -> holiday_ops.visual_script_client.VSBlockRegistrar.getEnums (Runtime class dictionary)
- holiday_ops.visual_script_client.VSBlockRegistrar - **DECLARES_METHOD** -> holiday_ops.visual_script_client.VSBlockRegistrar.regBlock (Runtime class dictionary)
- holiday_ops.visual_script_client.VSBlockRegistrar - **DECLARES_METHOD** -> holiday_ops.visual_script_client.VSBlockRegistrar.getStructs (Runtime class dictionary)
- holiday_ops.visual_script_client.VSBlockRegistrar - **DECLARES_METHOD** -> holiday_ops.visual_script_client.VSBlockRegistrar.getContexts (Runtime class dictionary)
- holiday_ops.visual_script_client.VSBlockRegistrar - **DECLARES_METHOD** -> holiday_ops.visual_script_client.VSBlockRegistrar.regType (Runtime class dictionary)
- holiday_ops.visual_script_client.VSBlockRegistrar - **DECLARES_METHOD** -> holiday_ops.visual_script_client.VSBlockRegistrar.getTypes (Runtime class dictionary)
- holiday_ops.visual_script_client.VSBlockRegistrar - **DECLARES_METHOD** -> holiday_ops.visual_script_client.VSBlockRegistrar.regContext (Runtime class dictionary)
- holiday_ops.visual_script_client.VSBlockRegistrar - **DECLARES_METHOD** -> holiday_ops.visual_script_client.VSBlockRegistrar.getBlocks (Runtime class dictionary)