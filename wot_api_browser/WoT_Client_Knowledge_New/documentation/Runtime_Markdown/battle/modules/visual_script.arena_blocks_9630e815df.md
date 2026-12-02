# visual_script.arena_blocks

- **Source:** REPL
- **Source Status:** CONFIRMED
- **Topic:** Battle Logic
- **Identifier:** REPL://module/visual_script.arena_blocks
- **Objects:** 53
- **Updated:** 2026-12-02 11:23:32

## Objects

### visual_script.arena_blocks

- Type: module
- Evidence Levels: CONFIRMED

**Representation:**

scripts/common/visual_script/arena_blocks.pyc

**Attributes and Metadata (JSON):**

{
  "attribute_count": 22, 
  "attribute_names": [
    "ASPECT", 
    "ArenaMeta", 
    "Block", 
    "EDITOR_TYPE", 
    "GetDataFromStorageBase", 
    "GetFlyDirection", 
    "GetUDOByNameBase", 
    "InitParam", 
    "Math", 
    "Meta", 
    "SLOT_TYPE", 
    "SoftException", 
    "absolute_import", 
    "arrayOf", 
    "buildStrKeysValue", 
    "errorVScript"
  ]
}

**Additional Topics:** Equipment and Consumables

### visual_script.arena_blocks.ASPECT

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

### visual_script.arena_blocks.ArenaMeta

- Type: class
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "attribute_count": 5, 
  "attribute_names": [
    "blockCategory", 
    "blockColor", 
    "blockIcon"
  ], 
  "bases": [
    "visual_script.block.Meta"
  ]
}

**Additional Topics:** Equipment and Consumables

### visual_script.arena_blocks.ArenaMeta.blockCategory

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (cls)

**Attributes and Metadata (JSON):**

{
  "owner_class": "visual_script.arena_blocks.ArenaMeta"
}

**Additional Topics:** Equipment and Consumables

### visual_script.arena_blocks.ArenaMeta.blockColor

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (cls)

**Attributes and Metadata (JSON):**

{
  "owner_class": "visual_script.arena_blocks.ArenaMeta"
}

**Additional Topics:** Equipment and Consumables

### visual_script.arena_blocks.ArenaMeta.blockIcon

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (cls)

**Attributes and Metadata (JSON):**

{
  "owner_class": "visual_script.arena_blocks.ArenaMeta"
}

**Additional Topics:** Equipment and Consumables

### visual_script.arena_blocks.Block

- Type: class
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "attribute_count": 19, 
  "attribute_names": [
    "_getInitParams", 
    "_getSlots", 
    "_makeDataInputSlot", 
    "_makeDataOutputSlot", 
    "_makeEventInputSlot", 
    "_makeEventOutputSlot", 
    "_writeLog", 
    "blockId", 
    "captionText", 
    "isOnFinishScriptCallRequired", 
    "isOnStartScriptCallRequired", 
    "onFinishScript", 
    "onStartScript", 
    "planName", 
    "validate", 
    "validateAllRequired"
  ], 
  "bases": [
    "visual_script.block.Meta"
  ]
}

**Additional Topics:** Equipment and Consumables

### visual_script.arena_blocks.Block._getInitParams

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "visual_script.arena_blocks.Block"
}

**Additional Topics:** Equipment and Consumables

### visual_script.arena_blocks.Block._getSlots

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "visual_script.arena_blocks.Block"
}

**Additional Topics:** Equipment and Consumables

### visual_script.arena_blocks.Block._makeDataInputSlot

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "visual_script.arena_blocks.Block"
}

**Additional Topics:** Equipment and Consumables, Controls and Input

### visual_script.arena_blocks.Block._makeDataOutputSlot

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, name, slotType, fun)

**Attributes and Metadata (JSON):**

{
  "owner_class": "visual_script.arena_blocks.Block"
}

**Additional Topics:** Equipment and Consumables

### visual_script.arena_blocks.Block._makeEventInputSlot

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, name, fun)

**Attributes and Metadata (JSON):**

{
  "owner_class": "visual_script.arena_blocks.Block"
}

**Additional Topics:** Equipment and Consumables, Events and Handlers, Controls and Input

### visual_script.arena_blocks.Block._makeEventOutputSlot

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, name)

**Attributes and Metadata (JSON):**

{
  "owner_class": "visual_script.arena_blocks.Block"
}

**Additional Topics:** Equipment and Consumables, Events and Handlers

### visual_script.arena_blocks.Block._writeLog

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, msg)

**Attributes and Metadata (JSON):**

{
  "owner_class": "visual_script.arena_blocks.Block"
}

**Additional Topics:** Equipment and Consumables

### visual_script.arena_blocks.Block.blockId

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "visual_script.arena_blocks.Block"
}

**Additional Topics:** Equipment and Consumables

### visual_script.arena_blocks.Block.captionText

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "visual_script.arena_blocks.Block"
}

**Additional Topics:** Equipment and Consumables, Localization and Text

### visual_script.arena_blocks.Block.isOnFinishScriptCallRequired

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (cls)

**Attributes and Metadata (JSON):**

{
  "owner_class": "visual_script.arena_blocks.Block"
}

**Additional Topics:** Client-Server Communication, Equipment and Consumables

### visual_script.arena_blocks.Block.isOnStartScriptCallRequired

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (cls)

**Attributes and Metadata (JSON):**

{
  "owner_class": "visual_script.arena_blocks.Block"
}

**Additional Topics:** Client-Server Communication, Equipment and Consumables

### visual_script.arena_blocks.Block.onFinishScript

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "visual_script.arena_blocks.Block"
}

**Additional Topics:** Equipment and Consumables

### visual_script.arena_blocks.Block.onStartScript

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "visual_script.arena_blocks.Block"
}

**Additional Topics:** Equipment and Consumables

### visual_script.arena_blocks.Block.planName

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "visual_script.arena_blocks.Block"
}

**Additional Topics:** Equipment and Consumables

### visual_script.arena_blocks.Block.validate

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "visual_script.arena_blocks.Block"
}

**Additional Topics:** Equipment and Consumables, Security and Validation

### visual_script.arena_blocks.Block.validateAllRequired

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "visual_script.arena_blocks.Block"
}

**Additional Topics:** Equipment and Consumables, Security and Validation

### visual_script.arena_blocks.EDITOR_TYPE

- Type: class
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "attribute_count": 10, 
  "attribute_names": [
    "COMPLEX_KEY_SELECTOR", 
    "ENUM_SELECTOR", 
    "NONE", 
    "STR_KEY_SELECTOR", 
    "VEHICLE_NAME_SELECTOR", 
    "VEHICLE_PRESET_SELECTOR"
  ], 
  "bases": [
    "__builtin__.object"
  ]
}

**Additional Topics:** Equipment and Consumables

### visual_script.arena_blocks.GetDataFromStorageBase

- Type: class
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "attribute_count": 5, 
  "attribute_names": [
    "_exec", 
    "initParams"
  ], 
  "bases": [
    "visual_script.block.Block", 
    "visual_script.arena_blocks.ArenaMeta"
  ]
}

**Additional Topics:** Equipment and Consumables

### visual_script.arena_blocks.GetDataFromStorageBase._exec

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "visual_script.arena_blocks.GetDataFromStorageBase"
}

**Additional Topics:** Equipment and Consumables

### visual_script.arena_blocks.GetDataFromStorageBase.initParams

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (cls)

**Attributes and Metadata (JSON):**

{
  "owner_class": "visual_script.arena_blocks.GetDataFromStorageBase"
}

**Additional Topics:** Equipment and Consumables

### visual_script.arena_blocks.GetFlyDirection

- Type: class
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "attribute_count": 5, 
  "attribute_names": [
    "_exec", 
    "blockAspects"
  ], 
  "bases": [
    "visual_script.block.Block", 
    "visual_script.arena_blocks.ArenaMeta"
  ]
}

**Additional Topics:** Equipment and Consumables

### visual_script.arena_blocks.GetFlyDirection._exec

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "visual_script.arena_blocks.GetFlyDirection"
}

**Additional Topics:** Equipment and Consumables

### visual_script.arena_blocks.GetFlyDirection.blockAspects

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (cls)

**Attributes and Metadata (JSON):**

{
  "owner_class": "visual_script.arena_blocks.GetFlyDirection"
}

**Additional Topics:** Equipment and Consumables

### visual_script.arena_blocks.GetUDOByNameBase

- Type: class
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "attribute_count": 11, 
  "attribute_names": [
    "_UDOTypes", 
    "_allValidUDOs", 
    "_getAll", 
    "_getFirst", 
    "_getUDOsOfType", 
    "blockIcon", 
    "captionText", 
    "initParams"
  ], 
  "bases": [
    "visual_script.block.Block", 
    "visual_script.arena_blocks.ArenaMeta"
  ]
}

**Additional Topics:** Equipment and Consumables

### visual_script.arena_blocks.GetUDOByNameBase._allValidUDOs

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "visual_script.arena_blocks.GetUDOByNameBase"
}

**Additional Topics:** Equipment and Consumables

### visual_script.arena_blocks.GetUDOByNameBase._getAll

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "visual_script.arena_blocks.GetUDOByNameBase"
}

**Additional Topics:** Equipment and Consumables

### visual_script.arena_blocks.GetUDOByNameBase._getFirst

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "visual_script.arena_blocks.GetUDOByNameBase"
}

**Additional Topics:** Equipment and Consumables

### visual_script.arena_blocks.GetUDOByNameBase._getUDOsOfType

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, typeName)

**Attributes and Metadata (JSON):**

{
  "owner_class": "visual_script.arena_blocks.GetUDOByNameBase"
}

**Additional Topics:** Equipment and Consumables

### visual_script.arena_blocks.GetUDOByNameBase.blockIcon

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (cls)

**Attributes and Metadata (JSON):**

{
  "owner_class": "visual_script.arena_blocks.GetUDOByNameBase"
}

**Additional Topics:** Equipment and Consumables

### visual_script.arena_blocks.GetUDOByNameBase.captionText

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "visual_script.arena_blocks.GetUDOByNameBase"
}

**Additional Topics:** Equipment and Consumables, Localization and Text

### visual_script.arena_blocks.GetUDOByNameBase.initParams

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (cls)

**Attributes and Metadata (JSON):**

{
  "owner_class": "visual_script.arena_blocks.GetUDOByNameBase"
}

**Additional Topics:** Equipment and Consumables

### visual_script.arena_blocks.InitParam

- Type: class
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "attribute_count": 5, 
  "attribute_names": [], 
  "bases": [
    "__builtin__.object"
  ]
}

**Additional Topics:** Equipment and Consumables

### visual_script.arena_blocks.Meta

- Type: class
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "attribute_count": 12, 
  "attribute_names": [
    "blockAspects", 
    "blockCategory", 
    "blockColor", 
    "blockIcon", 
    "blockModule", 
    "blockName", 
    "initParams", 
    "mode"
  ], 
  "bases": [
    "__builtin__.object"
  ]
}

**Additional Topics:** Equipment and Consumables

### visual_script.arena_blocks.Meta.blockAspects

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (cls)

**Attributes and Metadata (JSON):**

{
  "owner_class": "visual_script.arena_blocks.Meta"
}

**Additional Topics:** Equipment and Consumables

### visual_script.arena_blocks.Meta.blockCategory

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (cls)

**Attributes and Metadata (JSON):**

{
  "owner_class": "visual_script.arena_blocks.Meta"
}

**Additional Topics:** Equipment and Consumables

### visual_script.arena_blocks.Meta.blockColor

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (cls)

**Attributes and Metadata (JSON):**

{
  "owner_class": "visual_script.arena_blocks.Meta"
}

**Additional Topics:** Equipment and Consumables

### visual_script.arena_blocks.Meta.blockIcon

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (cls)

**Attributes and Metadata (JSON):**

{
  "owner_class": "visual_script.arena_blocks.Meta"
}

**Additional Topics:** Equipment and Consumables

### visual_script.arena_blocks.Meta.blockModule

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (cls)

**Attributes and Metadata (JSON):**

{
  "owner_class": "visual_script.arena_blocks.Meta"
}

**Additional Topics:** Equipment and Consumables

### visual_script.arena_blocks.Meta.blockName

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (cls)

**Attributes and Metadata (JSON):**

{
  "owner_class": "visual_script.arena_blocks.Meta"
}

**Additional Topics:** Equipment and Consumables

### visual_script.arena_blocks.Meta.initParams

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (cls)

**Attributes and Metadata (JSON):**

{
  "owner_class": "visual_script.arena_blocks.Meta"
}

**Additional Topics:** Equipment and Consumables

### visual_script.arena_blocks.Meta.mode

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (cls)

**Attributes and Metadata (JSON):**

{
  "owner_class": "visual_script.arena_blocks.Meta"
}

**Additional Topics:** Battle Modes and Scenarios, Equipment and Consumables

### visual_script.arena_blocks.SLOT_TYPE

- Type: class
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "attribute_count": 42, 
  "attribute_names": [
    "AI_ZONE_CENTER", 
    "ANGLE", 
    "AREA_TRIGGER", 
    "ARENA", 
    "BOOL", 
    "COLOR", 
    "CONTROL_POINT", 
    "DICTIONARY", 
    "ENTITY", 
    "E_ARENA_PERIOD", 
    "E_FINISH_REASON", 
    "E_MODULE_STATE", 
    "E_VEHICLE_DEVICE", 
    "E_VEHICLE_STATUS", 
    "E_VEHICLE_TANKMAN", 
    "FLOAT", 
    "GAME_OBJECT", 
    "ID", 
    "INT", 
    "LOOT_ADVANCED", 
    "LOOT_BASIC", 
    "MARKER_POINT", 
    "MATRIX4", 
    "PATROL_NODE", 
    "PERK", 
    "POINT_OF_INTEREST_UDO", 
    "PVE_SPAWN_POINT", 
    "RESOURCE", 
    "SOUND", 
    "SPAWN_POINT", 
    "STR", 
    "TRIGGER_VEHICLE_AREA", 
    "UDO", 
    "VECTOR2", 
    "VECTOR3", 
    "VECTOR4", 
    "VEHICLE", 
    "VEHICLE_ATTR_FACTOR"
  ], 
  "bases": [
    "__builtin__.object"
  ]
}

**Additional Topics:** Equipment and Consumables

### visual_script.arena_blocks.SoftException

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

### visual_script.arena_blocks.arrayOf

- Type: function
- Evidence Levels: CONFIRMED
- Signature: (slotType)

**Attributes and Metadata (JSON):**

{
  "callable": true
}

**Additional Topics:** Equipment and Consumables

### visual_script.arena_blocks.buildStrKeysValue

- Type: function
- Evidence Levels: CONFIRMED
- Signature: (*args)

**Attributes and Metadata (JSON):**

{
  "callable": true
}

**Additional Topics:** Equipment and Consumables

### visual_script.arena_blocks.errorVScript

- Type: function
- Evidence Levels: CONFIRMED
- Signature: (owner, msg)

**Attributes and Metadata (JSON):**

{
  "callable": true
}

**Additional Topics:** Equipment and Consumables

## Relationships

- visual_script.arena_blocks.GetUDOByNameBase - **INHERITS** -> visual_script.block.Block (Runtime class __bases__)
- visual_script.arena_blocks.GetUDOByNameBase - **INHERITS** -> visual_script.arena_blocks.ArenaMeta (Runtime class __bases__)
- visual_script.arena_blocks.GetUDOByNameBase - **DECLARES_METHOD** -> visual_script.arena_blocks.GetUDOByNameBase._getAll (Runtime class dictionary)
- visual_script.arena_blocks.GetUDOByNameBase - **DECLARES_METHOD** -> visual_script.arena_blocks.GetUDOByNameBase.blockIcon (Runtime class dictionary)
- visual_script.arena_blocks.GetUDOByNameBase - **DECLARES_METHOD** -> visual_script.arena_blocks.GetUDOByNameBase._allValidUDOs (Runtime class dictionary)
- visual_script.arena_blocks.GetUDOByNameBase - **DECLARES_METHOD** -> visual_script.arena_blocks.GetUDOByNameBase._getFirst (Runtime class dictionary)
- visual_script.arena_blocks.GetUDOByNameBase - **DECLARES_METHOD** -> visual_script.arena_blocks.GetUDOByNameBase.captionText (Runtime class dictionary)
- visual_script.arena_blocks.GetUDOByNameBase - **DECLARES_METHOD** -> visual_script.arena_blocks.GetUDOByNameBase.initParams (Runtime class dictionary)
- visual_script.arena_blocks.GetUDOByNameBase - **DECLARES_METHOD** -> visual_script.arena_blocks.GetUDOByNameBase._getUDOsOfType (Runtime class dictionary)
- visual_script.arena_blocks - **IMPORTS** -> Math (Runtime module namespace reference)
- visual_script.arena_blocks.GetDataFromStorageBase - **INHERITS** -> visual_script.block.Block (Runtime class __bases__)
- visual_script.arena_blocks.GetDataFromStorageBase - **INHERITS** -> visual_script.arena_blocks.ArenaMeta (Runtime class __bases__)
- visual_script.arena_blocks.GetDataFromStorageBase - **DECLARES_METHOD** -> visual_script.arena_blocks.GetDataFromStorageBase._exec (Runtime class dictionary)
- visual_script.arena_blocks.GetDataFromStorageBase - **DECLARES_METHOD** -> visual_script.arena_blocks.GetDataFromStorageBase.initParams (Runtime class dictionary)
- visual_script.arena_blocks.GetFlyDirection - **INHERITS** -> visual_script.block.Block (Runtime class __bases__)
- visual_script.arena_blocks.GetFlyDirection - **INHERITS** -> visual_script.arena_blocks.ArenaMeta (Runtime class __bases__)
- visual_script.arena_blocks.GetFlyDirection - **DECLARES_METHOD** -> visual_script.arena_blocks.GetFlyDirection.blockAspects (Runtime class dictionary)
- visual_script.arena_blocks.GetFlyDirection - **DECLARES_METHOD** -> visual_script.arena_blocks.GetFlyDirection._exec (Runtime class dictionary)
- visual_script.arena_blocks.InitParam - **INHERITS** -> __builtin__.object (Runtime class __bases__)
- visual_script.arena_blocks.SLOT_TYPE - **INHERITS** -> __builtin__.object (Runtime class __bases__)
- visual_script.arena_blocks.Meta - **INHERITS** -> __builtin__.object (Runtime class __bases__)
- visual_script.arena_blocks.Meta - **DECLARES_METHOD** -> visual_script.arena_blocks.Meta.blockCategory (Runtime class dictionary)
- visual_script.arena_blocks.Meta - **DECLARES_METHOD** -> visual_script.arena_blocks.Meta.blockName (Runtime class dictionary)
- visual_script.arena_blocks.Meta - **DECLARES_METHOD** -> visual_script.arena_blocks.Meta.blockIcon (Runtime class dictionary)
- visual_script.arena_blocks.Meta - **DECLARES_METHOD** -> visual_script.arena_blocks.Meta.blockAspects (Runtime class dictionary)
- visual_script.arena_blocks.Meta - **DECLARES_METHOD** -> visual_script.arena_blocks.Meta.mode (Runtime class dictionary)
- visual_script.arena_blocks.Meta - **DECLARES_METHOD** -> visual_script.arena_blocks.Meta.blockColor (Runtime class dictionary)
- visual_script.arena_blocks.Meta - **DECLARES_METHOD** -> visual_script.arena_blocks.Meta.blockModule (Runtime class dictionary)
- visual_script.arena_blocks.Meta - **DECLARES_METHOD** -> visual_script.arena_blocks.Meta.initParams (Runtime class dictionary)
- visual_script.arena_blocks.EDITOR_TYPE - **INHERITS** -> __builtin__.object (Runtime class __bases__)
- visual_script.arena_blocks.SoftException - **INHERITS** -> exceptions.Exception (Runtime class __bases__)
- visual_script.arena_blocks.ASPECT - **INHERITS** -> __builtin__.object (Runtime class __bases__)
- visual_script.arena_blocks.Block - **INHERITS** -> visual_script.block.Meta (Runtime class __bases__)
- visual_script.arena_blocks.Block - **DECLARES_METHOD** -> visual_script.arena_blocks.Block._getInitParams (Runtime class dictionary)
- visual_script.arena_blocks.Block - **DECLARES_METHOD** -> visual_script.arena_blocks.Block.isOnStartScriptCallRequired (Runtime class dictionary)
- visual_script.arena_blocks.Block - **DECLARES_METHOD** -> visual_script.arena_blocks.Block.onStartScript (Runtime class dictionary)
- visual_script.arena_blocks.Block - **DECLARES_METHOD** -> visual_script.arena_blocks.Block.blockId (Runtime class dictionary)
- visual_script.arena_blocks.Block - **DECLARES_METHOD** -> visual_script.arena_blocks.Block._makeEventInputSlot (Runtime class dictionary)
- visual_script.arena_blocks.Block - **DECLARES_METHOD** -> visual_script.arena_blocks.Block.validateAllRequired (Runtime class dictionary)
- visual_script.arena_blocks.Block - **DECLARES_METHOD** -> visual_script.arena_blocks.Block.isOnFinishScriptCallRequired (Runtime class dictionary)
- visual_script.arena_blocks.Block - **DECLARES_METHOD** -> visual_script.arena_blocks.Block.validate (Runtime class dictionary)
- visual_script.arena_blocks.Block - **DECLARES_METHOD** -> visual_script.arena_blocks.Block._writeLog (Runtime class dictionary)
- visual_script.arena_blocks.Block - **DECLARES_METHOD** -> visual_script.arena_blocks.Block._makeEventOutputSlot (Runtime class dictionary)
- visual_script.arena_blocks.Block - **DECLARES_METHOD** -> visual_script.arena_blocks.Block.planName (Runtime class dictionary)
- visual_script.arena_blocks.Block - **DECLARES_METHOD** -> visual_script.arena_blocks.Block._makeDataOutputSlot (Runtime class dictionary)
- visual_script.arena_blocks.Block - **DECLARES_METHOD** -> visual_script.arena_blocks.Block._getSlots (Runtime class dictionary)
- visual_script.arena_blocks.Block - **DECLARES_METHOD** -> visual_script.arena_blocks.Block._makeDataInputSlot (Runtime class dictionary)
- visual_script.arena_blocks.Block - **DECLARES_METHOD** -> visual_script.arena_blocks.Block.onFinishScript (Runtime class dictionary)
- visual_script.arena_blocks.Block - **DECLARES_METHOD** -> visual_script.arena_blocks.Block.captionText (Runtime class dictionary)
- visual_script.arena_blocks.ArenaMeta - **INHERITS** -> visual_script.block.Meta (Runtime class __bases__)
- visual_script.arena_blocks.ArenaMeta - **DECLARES_METHOD** -> visual_script.arena_blocks.ArenaMeta.blockCategory (Runtime class dictionary)
- visual_script.arena_blocks.ArenaMeta - **DECLARES_METHOD** -> visual_script.arena_blocks.ArenaMeta.blockColor (Runtime class dictionary)
- visual_script.arena_blocks.ArenaMeta - **DECLARES_METHOD** -> visual_script.arena_blocks.ArenaMeta.blockIcon (Runtime class dictionary)