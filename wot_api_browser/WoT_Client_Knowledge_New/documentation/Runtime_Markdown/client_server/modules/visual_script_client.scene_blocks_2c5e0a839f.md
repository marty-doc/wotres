# visual_script_client.scene_blocks

- **Source:** REPL
- **Source Status:** CONFIRMED
- **Topic:** Client-Server Communication
- **Identifier:** REPL://module/visual_script_client.scene_blocks
- **Objects:** 36
- **Updated:** 2026-12-02 11:23:37

## Objects

### visual_script_client.scene_blocks

- Type: module
- Evidence Levels: CONFIRMED

**Representation:**

scripts/client/visual_script_client/scene_blocks.pyc

**Attributes and Metadata (JSON):**

{
  "attribute_count": 18, 
  "attribute_names": [
    "ASPECT", 
    "ArenaMeta", 
    "BigWorld", 
    "Block", 
    "EFFECT_MATERIAL_INDEXES_BY_IDS", 
    "EFFECT_MATERIAL_NAMES_BY_INDEXES", 
    "GetSpaceId", 
    "GetSpaceName", 
    "GetTerrainMaterialUnderPoint", 
    "SLOT_TYPE", 
    "TerrainIndexToName", 
    "absolute_import"
  ]
}

**Additional Topics:** Equipment and Consumables

### visual_script_client.scene_blocks.ASPECT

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

### visual_script_client.scene_blocks.ArenaMeta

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

**Additional Topics:** Battle Logic, Equipment and Consumables

### visual_script_client.scene_blocks.ArenaMeta.blockCategory

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (cls)

**Attributes and Metadata (JSON):**

{
  "owner_class": "visual_script_client.scene_blocks.ArenaMeta"
}

**Additional Topics:** Battle Logic, Equipment and Consumables

### visual_script_client.scene_blocks.ArenaMeta.blockColor

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (cls)

**Attributes and Metadata (JSON):**

{
  "owner_class": "visual_script_client.scene_blocks.ArenaMeta"
}

**Additional Topics:** Battle Logic, Equipment and Consumables

### visual_script_client.scene_blocks.ArenaMeta.blockIcon

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (cls)

**Attributes and Metadata (JSON):**

{
  "owner_class": "visual_script_client.scene_blocks.ArenaMeta"
}

**Additional Topics:** Battle Logic, Equipment and Consumables

### visual_script_client.scene_blocks.Block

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

### visual_script_client.scene_blocks.Block._getInitParams

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "visual_script_client.scene_blocks.Block"
}

**Additional Topics:** Equipment and Consumables

### visual_script_client.scene_blocks.Block._getSlots

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "visual_script_client.scene_blocks.Block"
}

**Additional Topics:** Equipment and Consumables

### visual_script_client.scene_blocks.Block._makeDataInputSlot

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "visual_script_client.scene_blocks.Block"
}

**Additional Topics:** Equipment and Consumables, Controls and Input

### visual_script_client.scene_blocks.Block._makeDataOutputSlot

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, name, slotType, fun)

**Attributes and Metadata (JSON):**

{
  "owner_class": "visual_script_client.scene_blocks.Block"
}

**Additional Topics:** Equipment and Consumables

### visual_script_client.scene_blocks.Block._makeEventInputSlot

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, name, fun)

**Attributes and Metadata (JSON):**

{
  "owner_class": "visual_script_client.scene_blocks.Block"
}

**Additional Topics:** Equipment and Consumables, Events and Handlers, Controls and Input

### visual_script_client.scene_blocks.Block._makeEventOutputSlot

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, name)

**Attributes and Metadata (JSON):**

{
  "owner_class": "visual_script_client.scene_blocks.Block"
}

**Additional Topics:** Equipment and Consumables, Events and Handlers

### visual_script_client.scene_blocks.Block._writeLog

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, msg)

**Attributes and Metadata (JSON):**

{
  "owner_class": "visual_script_client.scene_blocks.Block"
}

**Additional Topics:** Equipment and Consumables

### visual_script_client.scene_blocks.Block.blockId

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "visual_script_client.scene_blocks.Block"
}

**Additional Topics:** Equipment and Consumables

### visual_script_client.scene_blocks.Block.captionText

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "visual_script_client.scene_blocks.Block"
}

**Additional Topics:** Equipment and Consumables, Localization and Text

### visual_script_client.scene_blocks.Block.isOnFinishScriptCallRequired

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (cls)

**Attributes and Metadata (JSON):**

{
  "owner_class": "visual_script_client.scene_blocks.Block"
}

**Additional Topics:** Equipment and Consumables

### visual_script_client.scene_blocks.Block.isOnStartScriptCallRequired

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (cls)

**Attributes and Metadata (JSON):**

{
  "owner_class": "visual_script_client.scene_blocks.Block"
}

**Additional Topics:** Equipment and Consumables

### visual_script_client.scene_blocks.Block.onFinishScript

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "visual_script_client.scene_blocks.Block"
}

**Additional Topics:** Equipment and Consumables

### visual_script_client.scene_blocks.Block.onStartScript

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "visual_script_client.scene_blocks.Block"
}

**Additional Topics:** Equipment and Consumables

### visual_script_client.scene_blocks.Block.planName

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "visual_script_client.scene_blocks.Block"
}

**Additional Topics:** Equipment and Consumables

### visual_script_client.scene_blocks.Block.validate

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "visual_script_client.scene_blocks.Block"
}

**Additional Topics:** Equipment and Consumables, Security and Validation

### visual_script_client.scene_blocks.Block.validateAllRequired

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "visual_script_client.scene_blocks.Block"
}

**Additional Topics:** Equipment and Consumables, Security and Validation

### visual_script_client.scene_blocks.GetSpaceId

- Type: class
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "attribute_count": 5, 
  "attribute_names": [
    "_execute", 
    "blockAspects"
  ], 
  "bases": [
    "visual_script.block.Block", 
    "visual_script.arena_blocks.ArenaMeta"
  ]
}

**Additional Topics:** BigWorld Engine, Equipment and Consumables

### visual_script_client.scene_blocks.GetSpaceId._execute

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "visual_script_client.scene_blocks.GetSpaceId"
}

**Additional Topics:** BigWorld Engine, Equipment and Consumables

### visual_script_client.scene_blocks.GetSpaceId.blockAspects

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (cls)

**Attributes and Metadata (JSON):**

{
  "owner_class": "visual_script_client.scene_blocks.GetSpaceId"
}

**Additional Topics:** BigWorld Engine, Equipment and Consumables

### visual_script_client.scene_blocks.GetSpaceName

- Type: class
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "attribute_count": 5, 
  "attribute_names": [
    "_execute", 
    "blockAspects"
  ], 
  "bases": [
    "visual_script.block.Block", 
    "visual_script.arena_blocks.ArenaMeta"
  ]
}

**Additional Topics:** Equipment and Consumables

### visual_script_client.scene_blocks.GetSpaceName._execute

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "visual_script_client.scene_blocks.GetSpaceName"
}

**Additional Topics:** Equipment and Consumables

### visual_script_client.scene_blocks.GetSpaceName.blockAspects

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (cls)

**Attributes and Metadata (JSON):**

{
  "owner_class": "visual_script_client.scene_blocks.GetSpaceName"
}

**Additional Topics:** Equipment and Consumables

### visual_script_client.scene_blocks.GetTerrainMaterialUnderPoint

- Type: class
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "attribute_count": 5, 
  "attribute_names": [
    "_execute", 
    "blockAspects"
  ], 
  "bases": [
    "visual_script.block.Block", 
    "visual_script.arena_blocks.ArenaMeta"
  ]
}

**Additional Topics:** Equipment and Consumables, Maps and Environment, Graphics and Rendering

### visual_script_client.scene_blocks.GetTerrainMaterialUnderPoint._execute

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "visual_script_client.scene_blocks.GetTerrainMaterialUnderPoint"
}

**Additional Topics:** Equipment and Consumables, Maps and Environment, Graphics and Rendering

### visual_script_client.scene_blocks.GetTerrainMaterialUnderPoint.blockAspects

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (cls)

**Attributes and Metadata (JSON):**

{
  "owner_class": "visual_script_client.scene_blocks.GetTerrainMaterialUnderPoint"
}

**Additional Topics:** Equipment and Consumables, Maps and Environment, Graphics and Rendering

### visual_script_client.scene_blocks.SLOT_TYPE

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

### visual_script_client.scene_blocks.TerrainIndexToName

- Type: class
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "attribute_count": 5, 
  "attribute_names": [
    "_execute", 
    "blockAspects"
  ], 
  "bases": [
    "visual_script.block.Block", 
    "visual_script.arena_blocks.ArenaMeta"
  ]
}

**Additional Topics:** Equipment and Consumables, Maps and Environment

### visual_script_client.scene_blocks.TerrainIndexToName._execute

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "visual_script_client.scene_blocks.TerrainIndexToName"
}

**Additional Topics:** Equipment and Consumables, Maps and Environment

### visual_script_client.scene_blocks.TerrainIndexToName.blockAspects

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (cls)

**Attributes and Metadata (JSON):**

{
  "owner_class": "visual_script_client.scene_blocks.TerrainIndexToName"
}

**Additional Topics:** Equipment and Consumables, Maps and Environment

## Relationships

- visual_script_client.scene_blocks.TerrainIndexToName - **INHERITS** -> visual_script.block.Block (Runtime class __bases__)
- visual_script_client.scene_blocks.TerrainIndexToName - **INHERITS** -> visual_script.arena_blocks.ArenaMeta (Runtime class __bases__)
- visual_script_client.scene_blocks.TerrainIndexToName - **DECLARES_METHOD** -> visual_script_client.scene_blocks.TerrainIndexToName._execute (Runtime class dictionary)
- visual_script_client.scene_blocks.TerrainIndexToName - **DECLARES_METHOD** -> visual_script_client.scene_blocks.TerrainIndexToName.blockAspects (Runtime class dictionary)
- visual_script_client.scene_blocks.GetSpaceName - **INHERITS** -> visual_script.block.Block (Runtime class __bases__)
- visual_script_client.scene_blocks.GetSpaceName - **INHERITS** -> visual_script.arena_blocks.ArenaMeta (Runtime class __bases__)
- visual_script_client.scene_blocks.GetSpaceName - **DECLARES_METHOD** -> visual_script_client.scene_blocks.GetSpaceName._execute (Runtime class dictionary)
- visual_script_client.scene_blocks.GetSpaceName - **DECLARES_METHOD** -> visual_script_client.scene_blocks.GetSpaceName.blockAspects (Runtime class dictionary)
- visual_script_client.scene_blocks.GetTerrainMaterialUnderPoint - **INHERITS** -> visual_script.block.Block (Runtime class __bases__)
- visual_script_client.scene_blocks.GetTerrainMaterialUnderPoint - **INHERITS** -> visual_script.arena_blocks.ArenaMeta (Runtime class __bases__)
- visual_script_client.scene_blocks.GetTerrainMaterialUnderPoint - **DECLARES_METHOD** -> visual_script_client.scene_blocks.GetTerrainMaterialUnderPoint._execute (Runtime class dictionary)
- visual_script_client.scene_blocks.GetTerrainMaterialUnderPoint - **DECLARES_METHOD** -> visual_script_client.scene_blocks.GetTerrainMaterialUnderPoint.blockAspects (Runtime class dictionary)
- visual_script_client.scene_blocks.SLOT_TYPE - **INHERITS** -> __builtin__.object (Runtime class __bases__)
- visual_script_client.scene_blocks - **IMPORTS** -> BigWorld (Runtime module namespace reference)
- visual_script_client.scene_blocks.ASPECT - **INHERITS** -> __builtin__.object (Runtime class __bases__)
- visual_script_client.scene_blocks.GetSpaceId - **INHERITS** -> visual_script.block.Block (Runtime class __bases__)
- visual_script_client.scene_blocks.GetSpaceId - **INHERITS** -> visual_script.arena_blocks.ArenaMeta (Runtime class __bases__)
- visual_script_client.scene_blocks.GetSpaceId - **DECLARES_METHOD** -> visual_script_client.scene_blocks.GetSpaceId._execute (Runtime class dictionary)
- visual_script_client.scene_blocks.GetSpaceId - **DECLARES_METHOD** -> visual_script_client.scene_blocks.GetSpaceId.blockAspects (Runtime class dictionary)
- visual_script_client.scene_blocks.Block - **INHERITS** -> visual_script.block.Meta (Runtime class __bases__)
- visual_script_client.scene_blocks.Block - **DECLARES_METHOD** -> visual_script_client.scene_blocks.Block._getInitParams (Runtime class dictionary)
- visual_script_client.scene_blocks.Block - **DECLARES_METHOD** -> visual_script_client.scene_blocks.Block.isOnStartScriptCallRequired (Runtime class dictionary)
- visual_script_client.scene_blocks.Block - **DECLARES_METHOD** -> visual_script_client.scene_blocks.Block.onStartScript (Runtime class dictionary)
- visual_script_client.scene_blocks.Block - **DECLARES_METHOD** -> visual_script_client.scene_blocks.Block.blockId (Runtime class dictionary)
- visual_script_client.scene_blocks.Block - **DECLARES_METHOD** -> visual_script_client.scene_blocks.Block._makeEventInputSlot (Runtime class dictionary)
- visual_script_client.scene_blocks.Block - **DECLARES_METHOD** -> visual_script_client.scene_blocks.Block.validateAllRequired (Runtime class dictionary)
- visual_script_client.scene_blocks.Block - **DECLARES_METHOD** -> visual_script_client.scene_blocks.Block.isOnFinishScriptCallRequired (Runtime class dictionary)
- visual_script_client.scene_blocks.Block - **DECLARES_METHOD** -> visual_script_client.scene_blocks.Block.validate (Runtime class dictionary)
- visual_script_client.scene_blocks.Block - **DECLARES_METHOD** -> visual_script_client.scene_blocks.Block._writeLog (Runtime class dictionary)
- visual_script_client.scene_blocks.Block - **DECLARES_METHOD** -> visual_script_client.scene_blocks.Block._makeEventOutputSlot (Runtime class dictionary)
- visual_script_client.scene_blocks.Block - **DECLARES_METHOD** -> visual_script_client.scene_blocks.Block.planName (Runtime class dictionary)
- visual_script_client.scene_blocks.Block - **DECLARES_METHOD** -> visual_script_client.scene_blocks.Block._makeDataOutputSlot (Runtime class dictionary)
- visual_script_client.scene_blocks.Block - **DECLARES_METHOD** -> visual_script_client.scene_blocks.Block._getSlots (Runtime class dictionary)
- visual_script_client.scene_blocks.Block - **DECLARES_METHOD** -> visual_script_client.scene_blocks.Block._makeDataInputSlot (Runtime class dictionary)
- visual_script_client.scene_blocks.Block - **DECLARES_METHOD** -> visual_script_client.scene_blocks.Block.onFinishScript (Runtime class dictionary)
- visual_script_client.scene_blocks.Block - **DECLARES_METHOD** -> visual_script_client.scene_blocks.Block.captionText (Runtime class dictionary)
- visual_script_client.scene_blocks.ArenaMeta - **INHERITS** -> visual_script.block.Meta (Runtime class __bases__)
- visual_script_client.scene_blocks.ArenaMeta - **DECLARES_METHOD** -> visual_script_client.scene_blocks.ArenaMeta.blockCategory (Runtime class dictionary)
- visual_script_client.scene_blocks.ArenaMeta - **DECLARES_METHOD** -> visual_script_client.scene_blocks.ArenaMeta.blockColor (Runtime class dictionary)
- visual_script_client.scene_blocks.ArenaMeta - **DECLARES_METHOD** -> visual_script_client.scene_blocks.ArenaMeta.blockIcon (Runtime class dictionary)