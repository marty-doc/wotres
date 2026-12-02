# grinch.visual_script_client

- **Source:** REPL
- **Source Status:** CONFIRMED
- **Topic:** Client-Server Communication
- **Identifier:** REPL://module/grinch.visual_script_client
- **Objects:** 18
- **Updated:** 2026-12-02 11:00:32

## Objects

### grinch.visual_script_client

- Type: module
- Evidence Levels: CONFIRMED

**Representation:**

grinch/scripts/client/grinch/visual_script_client/__init__.pyc

**Attributes and Metadata (JSON):**

{
  "attribute_count": 17, 
  "attribute_names": [
    "ASPECT", 
    "StackableAbilityContextClient", 
    "VSBlockRegistrar", 
    "ability_context", 
    "absolute_import", 
    "arena_blocks", 
    "enum_types", 
    "g_blockRegistrar", 
    "player_blocks", 
    "vehicle_blocks"
  ]
}

**Additional Topics:** Equipment and Consumables

### grinch.visual_script_client.ASPECT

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

### grinch.visual_script_client.StackableAbilityContextClient

- Type: class
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "attribute_count": 5, 
  "attribute_names": [
    "getAbilityStacks", 
    "updateStacks"
  ], 
  "bases": [
    "visual_script_client.contexts.ability_context.AbilityContextClient"
  ]
}

**Additional Topics:** Equipment and Consumables, Localization and Text

### grinch.visual_script_client.StackableAbilityContextClient.getAbilityStacks

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, *args_, **kwargs_)

**Attributes and Metadata (JSON):**

{
  "owner_class": "grinch.visual_script_client.StackableAbilityContextClient"
}

**Additional Topics:** Equipment and Consumables, Localization and Text

### grinch.visual_script_client.StackableAbilityContextClient.updateStacks

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, stacks)

**Attributes and Metadata (JSON):**

{
  "owner_class": "grinch.visual_script_client.StackableAbilityContextClient"
}

**Additional Topics:** Equipment and Consumables, Localization and Text

### grinch.visual_script_client.VSBlockRegistrar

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

### grinch.visual_script_client.VSBlockRegistrar.aspects

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "grinch.visual_script_client.VSBlockRegistrar"
}

**Additional Topics:** Equipment and Consumables

### grinch.visual_script_client.VSBlockRegistrar.getBlocks

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "grinch.visual_script_client.VSBlockRegistrar"
}

**Additional Topics:** Equipment and Consumables

### grinch.visual_script_client.VSBlockRegistrar.getContexts

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "grinch.visual_script_client.VSBlockRegistrar"
}

**Additional Topics:** Equipment and Consumables, Localization and Text

### grinch.visual_script_client.VSBlockRegistrar.getEnums

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "grinch.visual_script_client.VSBlockRegistrar"
}

**Additional Topics:** Equipment and Consumables

### grinch.visual_script_client.VSBlockRegistrar.getStructs

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "grinch.visual_script_client.VSBlockRegistrar"
}

**Additional Topics:** Equipment and Consumables

### grinch.visual_script_client.VSBlockRegistrar.getTypes

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "grinch.visual_script_client.VSBlockRegistrar"
}

**Additional Topics:** Equipment and Consumables

### grinch.visual_script_client.VSBlockRegistrar.regBlock

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, block)

**Attributes and Metadata (JSON):**

{
  "owner_class": "grinch.visual_script_client.VSBlockRegistrar"
}

**Additional Topics:** Equipment and Consumables

### grinch.visual_script_client.VSBlockRegistrar.regBlocksFromModule

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, module)

**Attributes and Metadata (JSON):**

{
  "owner_class": "grinch.visual_script_client.VSBlockRegistrar"
}

**Additional Topics:** Equipment and Consumables

### grinch.visual_script_client.VSBlockRegistrar.regContext

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, ctx)

**Attributes and Metadata (JSON):**

{
  "owner_class": "grinch.visual_script_client.VSBlockRegistrar"
}

**Additional Topics:** Equipment and Consumables, Localization and Text

### grinch.visual_script_client.VSBlockRegistrar.regType

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, cls)

**Attributes and Metadata (JSON):**

{
  "owner_class": "grinch.visual_script_client.VSBlockRegistrar"
}

**Additional Topics:** Equipment and Consumables

### grinch.visual_script_client.VSBlockRegistrar.regTypesFromModule

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, module)

**Attributes and Metadata (JSON):**

{
  "owner_class": "grinch.visual_script_client.VSBlockRegistrar"
}

**Additional Topics:** Equipment and Consumables

### grinch.visual_script_client.g_blockRegistrar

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

- grinch.visual_script_client.StackableAbilityContextClient - **INHERITS** -> visual_script_client.contexts.ability_context.AbilityContextClient (Runtime class __bases__)
- grinch.visual_script_client.StackableAbilityContextClient - **DECLARES_METHOD** -> grinch.visual_script_client.StackableAbilityContextClient.updateStacks (Runtime class dictionary)
- grinch.visual_script_client.StackableAbilityContextClient - **DECLARES_METHOD** -> grinch.visual_script_client.StackableAbilityContextClient.getAbilityStacks (Runtime class dictionary)
- grinch.visual_script_client - **EXPOSES_RUNTIME_INSTANCE** -> visual_script.registrar.VSBlockRegistrar (Instance found in module global namespace)
- grinch.visual_script_client.VSBlockRegistrar - **INHERITS** -> __builtin__.object (Runtime class __bases__)
- grinch.visual_script_client.VSBlockRegistrar - **DECLARES_METHOD** -> grinch.visual_script_client.VSBlockRegistrar.regTypesFromModule (Runtime class dictionary)
- grinch.visual_script_client.VSBlockRegistrar - **DECLARES_PROPERTY** -> grinch.visual_script_client.VSBlockRegistrar.aspects (Runtime property descriptor)
- grinch.visual_script_client.VSBlockRegistrar - **DECLARES_METHOD** -> grinch.visual_script_client.VSBlockRegistrar.regBlocksFromModule (Runtime class dictionary)
- grinch.visual_script_client.VSBlockRegistrar - **DECLARES_METHOD** -> grinch.visual_script_client.VSBlockRegistrar.getEnums (Runtime class dictionary)
- grinch.visual_script_client.VSBlockRegistrar - **DECLARES_METHOD** -> grinch.visual_script_client.VSBlockRegistrar.regBlock (Runtime class dictionary)
- grinch.visual_script_client.VSBlockRegistrar - **DECLARES_METHOD** -> grinch.visual_script_client.VSBlockRegistrar.getStructs (Runtime class dictionary)
- grinch.visual_script_client.VSBlockRegistrar - **DECLARES_METHOD** -> grinch.visual_script_client.VSBlockRegistrar.getContexts (Runtime class dictionary)
- grinch.visual_script_client.VSBlockRegistrar - **DECLARES_METHOD** -> grinch.visual_script_client.VSBlockRegistrar.regType (Runtime class dictionary)
- grinch.visual_script_client.VSBlockRegistrar - **DECLARES_METHOD** -> grinch.visual_script_client.VSBlockRegistrar.getTypes (Runtime class dictionary)
- grinch.visual_script_client.VSBlockRegistrar - **DECLARES_METHOD** -> grinch.visual_script_client.VSBlockRegistrar.regContext (Runtime class dictionary)
- grinch.visual_script_client.VSBlockRegistrar - **DECLARES_METHOD** -> grinch.visual_script_client.VSBlockRegistrar.getBlocks (Runtime class dictionary)
- grinch.visual_script_client - **IMPORTS** -> grinch.visual_script_client.vehicle_blocks (Runtime module namespace reference)
- grinch.visual_script_client - **IMPORTS** -> grinch.visual_script_client.player_blocks (Runtime module namespace reference)
- grinch.visual_script_client.ASPECT - **INHERITS** -> __builtin__.object (Runtime class __bases__)
- grinch.visual_script_client - **IMPORTS** -> grinch.visual_script_client.ability_context (Runtime module namespace reference)
- grinch.visual_script_client - **IMPORTS** -> grinch.visual_script_client.arena_blocks (Runtime module namespace reference)
- grinch.visual_script_client - **IMPORTS** -> grinch.visual_script_client.enum_types (Runtime module namespace reference)