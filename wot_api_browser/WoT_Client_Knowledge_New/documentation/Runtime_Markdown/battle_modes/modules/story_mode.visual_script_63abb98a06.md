# story_mode.visual_script

- **Source:** REPL
- **Source Status:** CONFIRMED
- **Topic:** Battle Modes and Scenarios
- **Identifier:** REPL://module/story_mode.visual_script
- **Objects:** 17
- **Updated:** 2026-12-02 11:23:03

## Objects

### story_mode.visual_script

- Type: module
- Evidence Levels: CONFIRMED

**Representation:**

story_mode/scripts/client/story_mode/visual_script/__init__.pyc

**Attributes and Metadata (JSON):**

{
  "attribute_count": 18, 
  "attribute_names": [
    "ASPECT", 
    "IS_UE_EDITOR", 
    "VSBlockRegistrar", 
    "absolute_import", 
    "arena_blocks", 
    "enums", 
    "g_blockRegistrar", 
    "registerForGeneral", 
    "ui_blocks", 
    "vehicle_blocks", 
    "voiceover_blocks"
  ]
}

**Additional Topics:** Equipment and Consumables

### story_mode.visual_script.ASPECT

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

### story_mode.visual_script.IS_UE_EDITOR

- Type: constant
- Evidence Levels: CONFIRMED

**Representation:**

False

**Attributes and Metadata (JSON):**

{
  "value_type": "__builtin__.bool"
}

**Additional Topics:** Equipment and Consumables

### story_mode.visual_script.VSBlockRegistrar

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

### story_mode.visual_script.VSBlockRegistrar.aspects

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "story_mode.visual_script.VSBlockRegistrar"
}

**Additional Topics:** Equipment and Consumables

### story_mode.visual_script.VSBlockRegistrar.getBlocks

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "story_mode.visual_script.VSBlockRegistrar"
}

**Additional Topics:** Equipment and Consumables

### story_mode.visual_script.VSBlockRegistrar.getContexts

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "story_mode.visual_script.VSBlockRegistrar"
}

**Additional Topics:** Equipment and Consumables, Localization and Text

### story_mode.visual_script.VSBlockRegistrar.getEnums

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "story_mode.visual_script.VSBlockRegistrar"
}

**Additional Topics:** Equipment and Consumables

### story_mode.visual_script.VSBlockRegistrar.getStructs

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "story_mode.visual_script.VSBlockRegistrar"
}

**Additional Topics:** Equipment and Consumables

### story_mode.visual_script.VSBlockRegistrar.getTypes

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "story_mode.visual_script.VSBlockRegistrar"
}

**Additional Topics:** Equipment and Consumables

### story_mode.visual_script.VSBlockRegistrar.regBlock

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, block)

**Attributes and Metadata (JSON):**

{
  "owner_class": "story_mode.visual_script.VSBlockRegistrar"
}

**Additional Topics:** Equipment and Consumables

### story_mode.visual_script.VSBlockRegistrar.regBlocksFromModule

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, module)

**Attributes and Metadata (JSON):**

{
  "owner_class": "story_mode.visual_script.VSBlockRegistrar"
}

**Additional Topics:** Equipment and Consumables

### story_mode.visual_script.VSBlockRegistrar.regContext

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, ctx)

**Attributes and Metadata (JSON):**

{
  "owner_class": "story_mode.visual_script.VSBlockRegistrar"
}

**Additional Topics:** Equipment and Consumables, Localization and Text

### story_mode.visual_script.VSBlockRegistrar.regType

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, cls)

**Attributes and Metadata (JSON):**

{
  "owner_class": "story_mode.visual_script.VSBlockRegistrar"
}

**Additional Topics:** Equipment and Consumables

### story_mode.visual_script.VSBlockRegistrar.regTypesFromModule

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, module)

**Attributes and Metadata (JSON):**

{
  "owner_class": "story_mode.visual_script.VSBlockRegistrar"
}

**Additional Topics:** Equipment and Consumables

### story_mode.visual_script.g_blockRegistrar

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

### story_mode.visual_script.registerForGeneral

- Type: function
- Evidence Levels: CONFIRMED
- Signature: ()

**Attributes and Metadata (JSON):**

{
  "callable": true
}

**Additional Topics:** Equipment and Consumables

## Relationships

- story_mode.visual_script - **IMPORTS** -> story_mode.visual_script.ui_blocks (Runtime module namespace reference)
- story_mode.visual_script - **IMPORTS** -> story_mode.visual_script.enums (Runtime module namespace reference)
- story_mode.visual_script.ASPECT - **INHERITS** -> __builtin__.object (Runtime class __bases__)
- story_mode.visual_script.VSBlockRegistrar - **INHERITS** -> __builtin__.object (Runtime class __bases__)
- story_mode.visual_script.VSBlockRegistrar - **DECLARES_METHOD** -> story_mode.visual_script.VSBlockRegistrar.regTypesFromModule (Runtime class dictionary)
- story_mode.visual_script.VSBlockRegistrar - **DECLARES_PROPERTY** -> story_mode.visual_script.VSBlockRegistrar.aspects (Runtime property descriptor)
- story_mode.visual_script.VSBlockRegistrar - **DECLARES_METHOD** -> story_mode.visual_script.VSBlockRegistrar.regBlocksFromModule (Runtime class dictionary)
- story_mode.visual_script.VSBlockRegistrar - **DECLARES_METHOD** -> story_mode.visual_script.VSBlockRegistrar.getEnums (Runtime class dictionary)
- story_mode.visual_script.VSBlockRegistrar - **DECLARES_METHOD** -> story_mode.visual_script.VSBlockRegistrar.regBlock (Runtime class dictionary)
- story_mode.visual_script.VSBlockRegistrar - **DECLARES_METHOD** -> story_mode.visual_script.VSBlockRegistrar.getStructs (Runtime class dictionary)
- story_mode.visual_script.VSBlockRegistrar - **DECLARES_METHOD** -> story_mode.visual_script.VSBlockRegistrar.getContexts (Runtime class dictionary)
- story_mode.visual_script.VSBlockRegistrar - **DECLARES_METHOD** -> story_mode.visual_script.VSBlockRegistrar.regType (Runtime class dictionary)
- story_mode.visual_script.VSBlockRegistrar - **DECLARES_METHOD** -> story_mode.visual_script.VSBlockRegistrar.getTypes (Runtime class dictionary)
- story_mode.visual_script.VSBlockRegistrar - **DECLARES_METHOD** -> story_mode.visual_script.VSBlockRegistrar.regContext (Runtime class dictionary)
- story_mode.visual_script.VSBlockRegistrar - **DECLARES_METHOD** -> story_mode.visual_script.VSBlockRegistrar.getBlocks (Runtime class dictionary)
- story_mode.visual_script - **IMPORTS** -> story_mode.visual_script.vehicle_blocks (Runtime module namespace reference)
- story_mode.visual_script - **IMPORTS** -> story_mode.visual_script.arena_blocks (Runtime module namespace reference)
- story_mode.visual_script - **EXPOSES_RUNTIME_INSTANCE** -> visual_script.registrar.VSBlockRegistrar (Instance found in module global namespace)
- story_mode.visual_script - **IMPORTS** -> story_mode.visual_script.voiceover_blocks (Runtime module namespace reference)