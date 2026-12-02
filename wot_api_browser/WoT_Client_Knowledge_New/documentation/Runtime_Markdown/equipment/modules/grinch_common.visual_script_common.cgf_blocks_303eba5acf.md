# grinch_common.visual_script_common.cgf_blocks

- **Source:** REPL
- **Source Status:** CONFIRMED
- **Topic:** Equipment and Consumables
- **Identifier:** REPL://module/grinch_common.visual_script_common.cgf_blocks
- **Objects:** 30
- **Updated:** 2026-12-02 11:00:34

## Objects

### grinch_common.visual_script_common.cgf_blocks

- Type: module
- Evidence Levels: CONFIRMED

**Representation:**

grinch/scripts/common/grinch_common/visual_script_common/cgf_blocks.pyc

**Attributes and Metadata (JSON):**

{
  "attribute_count": 15, 
  "attribute_names": [
    "ASPECT", 
    "Block", 
    "CGF", 
    "CGFMeta", 
    "GenericComponents", 
    "GrinchAttachPosition", 
    "SLOT_TYPE", 
    "absolute_import", 
    "dependencyImporter"
  ]
}

### grinch_common.visual_script_common.cgf_blocks.ASPECT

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

### grinch_common.visual_script_common.cgf_blocks.Block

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

### grinch_common.visual_script_common.cgf_blocks.Block._getInitParams

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "grinch_common.visual_script_common.cgf_blocks.Block"
}

### grinch_common.visual_script_common.cgf_blocks.Block._getSlots

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "grinch_common.visual_script_common.cgf_blocks.Block"
}

### grinch_common.visual_script_common.cgf_blocks.Block._makeDataInputSlot

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "grinch_common.visual_script_common.cgf_blocks.Block"
}

**Additional Topics:** Controls and Input

### grinch_common.visual_script_common.cgf_blocks.Block._makeDataOutputSlot

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, name, slotType, fun)

**Attributes and Metadata (JSON):**

{
  "owner_class": "grinch_common.visual_script_common.cgf_blocks.Block"
}

### grinch_common.visual_script_common.cgf_blocks.Block._makeEventInputSlot

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, name, fun)

**Attributes and Metadata (JSON):**

{
  "owner_class": "grinch_common.visual_script_common.cgf_blocks.Block"
}

**Additional Topics:** Events and Handlers, Controls and Input

### grinch_common.visual_script_common.cgf_blocks.Block._makeEventOutputSlot

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, name)

**Attributes and Metadata (JSON):**

{
  "owner_class": "grinch_common.visual_script_common.cgf_blocks.Block"
}

**Additional Topics:** Events and Handlers

### grinch_common.visual_script_common.cgf_blocks.Block._writeLog

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, msg)

**Attributes and Metadata (JSON):**

{
  "owner_class": "grinch_common.visual_script_common.cgf_blocks.Block"
}

### grinch_common.visual_script_common.cgf_blocks.Block.blockId

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "grinch_common.visual_script_common.cgf_blocks.Block"
}

### grinch_common.visual_script_common.cgf_blocks.Block.captionText

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "grinch_common.visual_script_common.cgf_blocks.Block"
}

**Additional Topics:** Localization and Text

### grinch_common.visual_script_common.cgf_blocks.Block.isOnFinishScriptCallRequired

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (cls)

**Attributes and Metadata (JSON):**

{
  "owner_class": "grinch_common.visual_script_common.cgf_blocks.Block"
}

**Additional Topics:** Client-Server Communication

### grinch_common.visual_script_common.cgf_blocks.Block.isOnStartScriptCallRequired

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (cls)

**Attributes and Metadata (JSON):**

{
  "owner_class": "grinch_common.visual_script_common.cgf_blocks.Block"
}

**Additional Topics:** Client-Server Communication

### grinch_common.visual_script_common.cgf_blocks.Block.onFinishScript

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "grinch_common.visual_script_common.cgf_blocks.Block"
}

### grinch_common.visual_script_common.cgf_blocks.Block.onStartScript

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "grinch_common.visual_script_common.cgf_blocks.Block"
}

### grinch_common.visual_script_common.cgf_blocks.Block.planName

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "grinch_common.visual_script_common.cgf_blocks.Block"
}

### grinch_common.visual_script_common.cgf_blocks.Block.validate

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "grinch_common.visual_script_common.cgf_blocks.Block"
}

**Additional Topics:** Security and Validation

### grinch_common.visual_script_common.cgf_blocks.Block.validateAllRequired

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "grinch_common.visual_script_common.cgf_blocks.Block"
}

**Additional Topics:** Security and Validation

### grinch_common.visual_script_common.cgf_blocks.CGFMeta

- Type: class
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "attribute_count": 6, 
  "attribute_names": [
    "blockAspects", 
    "blockCategory", 
    "blockColor", 
    "blockIcon"
  ], 
  "bases": [
    "visual_script.block.Meta"
  ]
}

### grinch_common.visual_script_common.cgf_blocks.CGFMeta.blockAspects

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (cls)

**Attributes and Metadata (JSON):**

{
  "owner_class": "grinch_common.visual_script_common.cgf_blocks.CGFMeta"
}

### grinch_common.visual_script_common.cgf_blocks.CGFMeta.blockCategory

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (cls)

**Attributes and Metadata (JSON):**

{
  "owner_class": "grinch_common.visual_script_common.cgf_blocks.CGFMeta"
}

### grinch_common.visual_script_common.cgf_blocks.CGFMeta.blockColor

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (cls)

**Attributes and Metadata (JSON):**

{
  "owner_class": "grinch_common.visual_script_common.cgf_blocks.CGFMeta"
}

### grinch_common.visual_script_common.cgf_blocks.CGFMeta.blockIcon

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (cls)

**Attributes and Metadata (JSON):**

{
  "owner_class": "grinch_common.visual_script_common.cgf_blocks.CGFMeta"
}

### grinch_common.visual_script_common.cgf_blocks.GrinchAttachPosition

- Type: class
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "attribute_count": 6, 
  "attribute_names": [
    "_execute", 
    "blockAspects", 
    "blockCategory"
  ], 
  "bases": [
    "visual_script.block.Block", 
    "visual_script.cgf_blocks.CGFMeta"
  ]
}

**Additional Topics:** Social Features and Communication

### grinch_common.visual_script_common.cgf_blocks.GrinchAttachPosition._execute

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "grinch_common.visual_script_common.cgf_blocks.GrinchAttachPosition"
}

**Additional Topics:** Social Features and Communication

### grinch_common.visual_script_common.cgf_blocks.GrinchAttachPosition.blockAspects

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (cls)

**Attributes and Metadata (JSON):**

{
  "owner_class": "grinch_common.visual_script_common.cgf_blocks.GrinchAttachPosition"
}

**Additional Topics:** Social Features and Communication

### grinch_common.visual_script_common.cgf_blocks.GrinchAttachPosition.blockCategory

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (cls)

**Attributes and Metadata (JSON):**

{
  "owner_class": "grinch_common.visual_script_common.cgf_blocks.GrinchAttachPosition"
}

**Additional Topics:** Social Features and Communication

### grinch_common.visual_script_common.cgf_blocks.SLOT_TYPE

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

### grinch_common.visual_script_common.cgf_blocks.dependencyImporter

- Type: function
- Evidence Levels: CONFIRMED
- Signature: (*modules)

**Attributes and Metadata (JSON):**

{
  "callable": true
}

## Relationships

- grinch_common.visual_script_common.cgf_blocks.GrinchAttachPosition - **INHERITS** -> visual_script.block.Block (Runtime class __bases__)
- grinch_common.visual_script_common.cgf_blocks.GrinchAttachPosition - **INHERITS** -> visual_script.cgf_blocks.CGFMeta (Runtime class __bases__)
- grinch_common.visual_script_common.cgf_blocks.GrinchAttachPosition - **DECLARES_METHOD** -> grinch_common.visual_script_common.cgf_blocks.GrinchAttachPosition._execute (Runtime class dictionary)
- grinch_common.visual_script_common.cgf_blocks.GrinchAttachPosition - **DECLARES_METHOD** -> grinch_common.visual_script_common.cgf_blocks.GrinchAttachPosition.blockCategory (Runtime class dictionary)
- grinch_common.visual_script_common.cgf_blocks.GrinchAttachPosition - **DECLARES_METHOD** -> grinch_common.visual_script_common.cgf_blocks.GrinchAttachPosition.blockAspects (Runtime class dictionary)
- grinch_common.visual_script_common.cgf_blocks.CGFMeta - **INHERITS** -> visual_script.block.Meta (Runtime class __bases__)
- grinch_common.visual_script_common.cgf_blocks.CGFMeta - **DECLARES_METHOD** -> grinch_common.visual_script_common.cgf_blocks.CGFMeta.blockCategory (Runtime class dictionary)
- grinch_common.visual_script_common.cgf_blocks.CGFMeta - **DECLARES_METHOD** -> grinch_common.visual_script_common.cgf_blocks.CGFMeta.blockColor (Runtime class dictionary)
- grinch_common.visual_script_common.cgf_blocks.CGFMeta - **DECLARES_METHOD** -> grinch_common.visual_script_common.cgf_blocks.CGFMeta.blockAspects (Runtime class dictionary)
- grinch_common.visual_script_common.cgf_blocks.CGFMeta - **DECLARES_METHOD** -> grinch_common.visual_script_common.cgf_blocks.CGFMeta.blockIcon (Runtime class dictionary)
- grinch_common.visual_script_common.cgf_blocks - **IMPORTS** -> CGF (Runtime module namespace reference)
- grinch_common.visual_script_common.cgf_blocks.SLOT_TYPE - **INHERITS** -> __builtin__.object (Runtime class __bases__)
- grinch_common.visual_script_common.cgf_blocks.ASPECT - **INHERITS** -> __builtin__.object (Runtime class __bases__)
- grinch_common.visual_script_common.cgf_blocks - **IMPORTS** -> GenericComponents (Runtime module namespace reference)
- grinch_common.visual_script_common.cgf_blocks.Block - **INHERITS** -> visual_script.block.Meta (Runtime class __bases__)
- grinch_common.visual_script_common.cgf_blocks.Block - **DECLARES_METHOD** -> grinch_common.visual_script_common.cgf_blocks.Block._getInitParams (Runtime class dictionary)
- grinch_common.visual_script_common.cgf_blocks.Block - **DECLARES_METHOD** -> grinch_common.visual_script_common.cgf_blocks.Block.isOnStartScriptCallRequired (Runtime class dictionary)
- grinch_common.visual_script_common.cgf_blocks.Block - **DECLARES_METHOD** -> grinch_common.visual_script_common.cgf_blocks.Block.onStartScript (Runtime class dictionary)
- grinch_common.visual_script_common.cgf_blocks.Block - **DECLARES_METHOD** -> grinch_common.visual_script_common.cgf_blocks.Block.blockId (Runtime class dictionary)
- grinch_common.visual_script_common.cgf_blocks.Block - **DECLARES_METHOD** -> grinch_common.visual_script_common.cgf_blocks.Block._makeEventInputSlot (Runtime class dictionary)
- grinch_common.visual_script_common.cgf_blocks.Block - **DECLARES_METHOD** -> grinch_common.visual_script_common.cgf_blocks.Block.validateAllRequired (Runtime class dictionary)
- grinch_common.visual_script_common.cgf_blocks.Block - **DECLARES_METHOD** -> grinch_common.visual_script_common.cgf_blocks.Block.isOnFinishScriptCallRequired (Runtime class dictionary)
- grinch_common.visual_script_common.cgf_blocks.Block - **DECLARES_METHOD** -> grinch_common.visual_script_common.cgf_blocks.Block.validate (Runtime class dictionary)
- grinch_common.visual_script_common.cgf_blocks.Block - **DECLARES_METHOD** -> grinch_common.visual_script_common.cgf_blocks.Block._writeLog (Runtime class dictionary)
- grinch_common.visual_script_common.cgf_blocks.Block - **DECLARES_METHOD** -> grinch_common.visual_script_common.cgf_blocks.Block._makeEventOutputSlot (Runtime class dictionary)
- grinch_common.visual_script_common.cgf_blocks.Block - **DECLARES_METHOD** -> grinch_common.visual_script_common.cgf_blocks.Block.planName (Runtime class dictionary)
- grinch_common.visual_script_common.cgf_blocks.Block - **DECLARES_METHOD** -> grinch_common.visual_script_common.cgf_blocks.Block._makeDataOutputSlot (Runtime class dictionary)
- grinch_common.visual_script_common.cgf_blocks.Block - **DECLARES_METHOD** -> grinch_common.visual_script_common.cgf_blocks.Block._getSlots (Runtime class dictionary)
- grinch_common.visual_script_common.cgf_blocks.Block - **DECLARES_METHOD** -> grinch_common.visual_script_common.cgf_blocks.Block._makeDataInputSlot (Runtime class dictionary)
- grinch_common.visual_script_common.cgf_blocks.Block - **DECLARES_METHOD** -> grinch_common.visual_script_common.cgf_blocks.Block.onFinishScript (Runtime class dictionary)
- grinch_common.visual_script_common.cgf_blocks.Block - **DECLARES_METHOD** -> grinch_common.visual_script_common.cgf_blocks.Block.captionText (Runtime class dictionary)