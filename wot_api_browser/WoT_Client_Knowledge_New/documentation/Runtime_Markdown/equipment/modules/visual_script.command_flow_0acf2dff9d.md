# visual_script.command_flow

- **Source:** REPL
- **Source Status:** CONFIRMED
- **Topic:** Equipment and Consumables
- **Identifier:** REPL://module/visual_script.command_flow
- **Objects:** 39
- **Updated:** 2026-12-02 11:23:32

## Objects

### visual_script.command_flow

- Type: module
- Evidence Levels: CONFIRMED

**Representation:**

scripts/common/visual_script/command_flow.pyc

**Attributes and Metadata (JSON):**

{
  "attribute_count": 13, 
  "attribute_names": [
    "ASPECT", 
    "Block", 
    "Meta", 
    "MutexGate", 
    "SLOT_TYPE", 
    "_CommandFlowMeta", 
    "absolute_import"
  ]
}

### visual_script.command_flow.ASPECT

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

### visual_script.command_flow.Block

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

### visual_script.command_flow.Block._getInitParams

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "visual_script.command_flow.Block"
}

### visual_script.command_flow.Block._getSlots

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "visual_script.command_flow.Block"
}

### visual_script.command_flow.Block._makeDataInputSlot

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "visual_script.command_flow.Block"
}

**Additional Topics:** Controls and Input

### visual_script.command_flow.Block._makeDataOutputSlot

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, name, slotType, fun)

**Attributes and Metadata (JSON):**

{
  "owner_class": "visual_script.command_flow.Block"
}

### visual_script.command_flow.Block._makeEventInputSlot

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, name, fun)

**Attributes and Metadata (JSON):**

{
  "owner_class": "visual_script.command_flow.Block"
}

**Additional Topics:** Events and Handlers, Controls and Input

### visual_script.command_flow.Block._makeEventOutputSlot

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, name)

**Attributes and Metadata (JSON):**

{
  "owner_class": "visual_script.command_flow.Block"
}

**Additional Topics:** Events and Handlers

### visual_script.command_flow.Block._writeLog

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, msg)

**Attributes and Metadata (JSON):**

{
  "owner_class": "visual_script.command_flow.Block"
}

### visual_script.command_flow.Block.blockId

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "visual_script.command_flow.Block"
}

### visual_script.command_flow.Block.captionText

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "visual_script.command_flow.Block"
}

**Additional Topics:** Localization and Text

### visual_script.command_flow.Block.isOnFinishScriptCallRequired

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (cls)

**Attributes and Metadata (JSON):**

{
  "owner_class": "visual_script.command_flow.Block"
}

**Additional Topics:** Client-Server Communication

### visual_script.command_flow.Block.isOnStartScriptCallRequired

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (cls)

**Attributes and Metadata (JSON):**

{
  "owner_class": "visual_script.command_flow.Block"
}

**Additional Topics:** Client-Server Communication

### visual_script.command_flow.Block.onFinishScript

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "visual_script.command_flow.Block"
}

### visual_script.command_flow.Block.onStartScript

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "visual_script.command_flow.Block"
}

### visual_script.command_flow.Block.planName

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "visual_script.command_flow.Block"
}

### visual_script.command_flow.Block.validate

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "visual_script.command_flow.Block"
}

**Additional Topics:** Security and Validation

### visual_script.command_flow.Block.validateAllRequired

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "visual_script.command_flow.Block"
}

**Additional Topics:** Security and Validation

### visual_script.command_flow.Meta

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

### visual_script.command_flow.Meta.blockAspects

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (cls)

**Attributes and Metadata (JSON):**

{
  "owner_class": "visual_script.command_flow.Meta"
}

### visual_script.command_flow.Meta.blockCategory

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (cls)

**Attributes and Metadata (JSON):**

{
  "owner_class": "visual_script.command_flow.Meta"
}

### visual_script.command_flow.Meta.blockColor

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (cls)

**Attributes and Metadata (JSON):**

{
  "owner_class": "visual_script.command_flow.Meta"
}

### visual_script.command_flow.Meta.blockIcon

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (cls)

**Attributes and Metadata (JSON):**

{
  "owner_class": "visual_script.command_flow.Meta"
}

### visual_script.command_flow.Meta.blockModule

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (cls)

**Attributes and Metadata (JSON):**

{
  "owner_class": "visual_script.command_flow.Meta"
}

### visual_script.command_flow.Meta.blockName

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (cls)

**Attributes and Metadata (JSON):**

{
  "owner_class": "visual_script.command_flow.Meta"
}

### visual_script.command_flow.Meta.initParams

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (cls)

**Attributes and Metadata (JSON):**

{
  "owner_class": "visual_script.command_flow.Meta"
}

### visual_script.command_flow.Meta.mode

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (cls)

**Attributes and Metadata (JSON):**

{
  "owner_class": "visual_script.command_flow.Meta"
}

**Additional Topics:** Battle Modes and Scenarios

### visual_script.command_flow.MutexGate

- Type: class
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "attribute_count": 7, 
  "attribute_names": [
    "lock", 
    "onStartScript", 
    "release", 
    "tryActivate"
  ], 
  "bases": [
    "visual_script.block.Block", 
    "visual_script.command_flow._CommandFlowMeta"
  ]
}

### visual_script.command_flow.MutexGate.lock

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "visual_script.command_flow.MutexGate"
}

### visual_script.command_flow.MutexGate.onStartScript

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "visual_script.command_flow.MutexGate"
}

### visual_script.command_flow.MutexGate.release

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "visual_script.command_flow.MutexGate"
}

### visual_script.command_flow.MutexGate.tryActivate

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "visual_script.command_flow.MutexGate"
}

### visual_script.command_flow.SLOT_TYPE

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

### visual_script.command_flow._CommandFlowMeta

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

### visual_script.command_flow._CommandFlowMeta.blockAspects

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (cls)

**Attributes and Metadata (JSON):**

{
  "owner_class": "visual_script.command_flow._CommandFlowMeta"
}

### visual_script.command_flow._CommandFlowMeta.blockCategory

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (cls)

**Attributes and Metadata (JSON):**

{
  "owner_class": "visual_script.command_flow._CommandFlowMeta"
}

### visual_script.command_flow._CommandFlowMeta.blockColor

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (cls)

**Attributes and Metadata (JSON):**

{
  "owner_class": "visual_script.command_flow._CommandFlowMeta"
}

### visual_script.command_flow._CommandFlowMeta.blockIcon

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (cls)

**Attributes and Metadata (JSON):**

{
  "owner_class": "visual_script.command_flow._CommandFlowMeta"
}

## Relationships

- visual_script.command_flow.MutexGate - **INHERITS** -> visual_script.block.Block (Runtime class __bases__)
- visual_script.command_flow.MutexGate - **INHERITS** -> visual_script.command_flow._CommandFlowMeta (Runtime class __bases__)
- visual_script.command_flow.MutexGate - **DECLARES_METHOD** -> visual_script.command_flow.MutexGate.tryActivate (Runtime class dictionary)
- visual_script.command_flow.MutexGate - **DECLARES_METHOD** -> visual_script.command_flow.MutexGate.release (Runtime class dictionary)
- visual_script.command_flow.MutexGate - **DECLARES_METHOD** -> visual_script.command_flow.MutexGate.lock (Runtime class dictionary)
- visual_script.command_flow.MutexGate - **DECLARES_METHOD** -> visual_script.command_flow.MutexGate.onStartScript (Runtime class dictionary)
- visual_script.command_flow.SLOT_TYPE - **INHERITS** -> __builtin__.object (Runtime class __bases__)
- visual_script.command_flow.Meta - **INHERITS** -> __builtin__.object (Runtime class __bases__)
- visual_script.command_flow.Meta - **DECLARES_METHOD** -> visual_script.command_flow.Meta.blockCategory (Runtime class dictionary)
- visual_script.command_flow.Meta - **DECLARES_METHOD** -> visual_script.command_flow.Meta.blockName (Runtime class dictionary)
- visual_script.command_flow.Meta - **DECLARES_METHOD** -> visual_script.command_flow.Meta.blockIcon (Runtime class dictionary)
- visual_script.command_flow.Meta - **DECLARES_METHOD** -> visual_script.command_flow.Meta.blockAspects (Runtime class dictionary)
- visual_script.command_flow.Meta - **DECLARES_METHOD** -> visual_script.command_flow.Meta.mode (Runtime class dictionary)
- visual_script.command_flow.Meta - **DECLARES_METHOD** -> visual_script.command_flow.Meta.blockColor (Runtime class dictionary)
- visual_script.command_flow.Meta - **DECLARES_METHOD** -> visual_script.command_flow.Meta.blockModule (Runtime class dictionary)
- visual_script.command_flow.Meta - **DECLARES_METHOD** -> visual_script.command_flow.Meta.initParams (Runtime class dictionary)
- visual_script.command_flow.ASPECT - **INHERITS** -> __builtin__.object (Runtime class __bases__)
- visual_script.command_flow._CommandFlowMeta - **INHERITS** -> visual_script.block.Meta (Runtime class __bases__)
- visual_script.command_flow._CommandFlowMeta - **DECLARES_METHOD** -> visual_script.command_flow._CommandFlowMeta.blockCategory (Runtime class dictionary)
- visual_script.command_flow._CommandFlowMeta - **DECLARES_METHOD** -> visual_script.command_flow._CommandFlowMeta.blockColor (Runtime class dictionary)
- visual_script.command_flow._CommandFlowMeta - **DECLARES_METHOD** -> visual_script.command_flow._CommandFlowMeta.blockAspects (Runtime class dictionary)
- visual_script.command_flow._CommandFlowMeta - **DECLARES_METHOD** -> visual_script.command_flow._CommandFlowMeta.blockIcon (Runtime class dictionary)
- visual_script.command_flow.Block - **INHERITS** -> visual_script.block.Meta (Runtime class __bases__)
- visual_script.command_flow.Block - **DECLARES_METHOD** -> visual_script.command_flow.Block._getInitParams (Runtime class dictionary)
- visual_script.command_flow.Block - **DECLARES_METHOD** -> visual_script.command_flow.Block.isOnStartScriptCallRequired (Runtime class dictionary)
- visual_script.command_flow.Block - **DECLARES_METHOD** -> visual_script.command_flow.Block.onStartScript (Runtime class dictionary)
- visual_script.command_flow.Block - **DECLARES_METHOD** -> visual_script.command_flow.Block.blockId (Runtime class dictionary)
- visual_script.command_flow.Block - **DECLARES_METHOD** -> visual_script.command_flow.Block._makeEventInputSlot (Runtime class dictionary)
- visual_script.command_flow.Block - **DECLARES_METHOD** -> visual_script.command_flow.Block.validateAllRequired (Runtime class dictionary)
- visual_script.command_flow.Block - **DECLARES_METHOD** -> visual_script.command_flow.Block.isOnFinishScriptCallRequired (Runtime class dictionary)
- visual_script.command_flow.Block - **DECLARES_METHOD** -> visual_script.command_flow.Block.validate (Runtime class dictionary)
- visual_script.command_flow.Block - **DECLARES_METHOD** -> visual_script.command_flow.Block._writeLog (Runtime class dictionary)
- visual_script.command_flow.Block - **DECLARES_METHOD** -> visual_script.command_flow.Block._makeEventOutputSlot (Runtime class dictionary)
- visual_script.command_flow.Block - **DECLARES_METHOD** -> visual_script.command_flow.Block.planName (Runtime class dictionary)
- visual_script.command_flow.Block - **DECLARES_METHOD** -> visual_script.command_flow.Block._makeDataOutputSlot (Runtime class dictionary)
- visual_script.command_flow.Block - **DECLARES_METHOD** -> visual_script.command_flow.Block._getSlots (Runtime class dictionary)
- visual_script.command_flow.Block - **DECLARES_METHOD** -> visual_script.command_flow.Block._makeDataInputSlot (Runtime class dictionary)
- visual_script.command_flow.Block - **DECLARES_METHOD** -> visual_script.command_flow.Block.onFinishScript (Runtime class dictionary)
- visual_script.command_flow.Block - **DECLARES_METHOD** -> visual_script.command_flow.Block.captionText (Runtime class dictionary)