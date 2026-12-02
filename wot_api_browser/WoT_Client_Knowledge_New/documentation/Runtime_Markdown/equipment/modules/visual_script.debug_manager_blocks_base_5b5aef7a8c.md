# visual_script.debug_manager_blocks_base

- **Source:** REPL
- **Source Status:** CONFIRMED
- **Topic:** Equipment and Consumables
- **Identifier:** REPL://module/visual_script.debug_manager_blocks_base
- **Objects:** 47
- **Updated:** 2026-12-02 11:23:33

## Objects

### visual_script.debug_manager_blocks_base

- Type: module
- Evidence Levels: CONFIRMED

**Representation:**

scripts/common/visual_script/debug_manager_blocks_base.pyc

**Attributes and Metadata (JSON):**

{
  "attribute_count": 21, 
  "attribute_names": [
    "ASPECT", 
    "Block", 
    "COLORS", 
    "DEFAULT_COLOR", 
    "DebugManager", 
    "DebugManagerBlock", 
    "DebugManagerBlockMeta", 
    "Meta", 
    "SLOT_TYPE", 
    "absolute_import", 
    "errorVScript", 
    "int32ToUint32", 
    "isGroupEnabled", 
    "setGroupEnabled", 
    "uint32toInt32"
  ]
}

**Additional Topics:** Logging and Diagnostics

### visual_script.debug_manager_blocks_base.ASPECT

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

**Additional Topics:** Logging and Diagnostics

### visual_script.debug_manager_blocks_base.Block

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

**Additional Topics:** Logging and Diagnostics

### visual_script.debug_manager_blocks_base.Block._getInitParams

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "visual_script.debug_manager_blocks_base.Block"
}

**Additional Topics:** Logging and Diagnostics

### visual_script.debug_manager_blocks_base.Block._getSlots

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "visual_script.debug_manager_blocks_base.Block"
}

**Additional Topics:** Logging and Diagnostics

### visual_script.debug_manager_blocks_base.Block._makeDataInputSlot

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "visual_script.debug_manager_blocks_base.Block"
}

**Additional Topics:** Controls and Input, Logging and Diagnostics

### visual_script.debug_manager_blocks_base.Block._makeDataOutputSlot

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, name, slotType, fun)

**Attributes and Metadata (JSON):**

{
  "owner_class": "visual_script.debug_manager_blocks_base.Block"
}

**Additional Topics:** Logging and Diagnostics

### visual_script.debug_manager_blocks_base.Block._makeEventInputSlot

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, name, fun)

**Attributes and Metadata (JSON):**

{
  "owner_class": "visual_script.debug_manager_blocks_base.Block"
}

**Additional Topics:** Events and Handlers, Controls and Input, Logging and Diagnostics

### visual_script.debug_manager_blocks_base.Block._makeEventOutputSlot

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, name)

**Attributes and Metadata (JSON):**

{
  "owner_class": "visual_script.debug_manager_blocks_base.Block"
}

**Additional Topics:** Events and Handlers, Logging and Diagnostics

### visual_script.debug_manager_blocks_base.Block._writeLog

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, msg)

**Attributes and Metadata (JSON):**

{
  "owner_class": "visual_script.debug_manager_blocks_base.Block"
}

**Additional Topics:** Logging and Diagnostics

### visual_script.debug_manager_blocks_base.Block.blockId

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "visual_script.debug_manager_blocks_base.Block"
}

**Additional Topics:** Logging and Diagnostics

### visual_script.debug_manager_blocks_base.Block.captionText

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "visual_script.debug_manager_blocks_base.Block"
}

**Additional Topics:** Localization and Text, Logging and Diagnostics

### visual_script.debug_manager_blocks_base.Block.isOnFinishScriptCallRequired

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (cls)

**Attributes and Metadata (JSON):**

{
  "owner_class": "visual_script.debug_manager_blocks_base.Block"
}

**Additional Topics:** Client-Server Communication, Logging and Diagnostics

### visual_script.debug_manager_blocks_base.Block.isOnStartScriptCallRequired

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (cls)

**Attributes and Metadata (JSON):**

{
  "owner_class": "visual_script.debug_manager_blocks_base.Block"
}

**Additional Topics:** Client-Server Communication, Logging and Diagnostics

### visual_script.debug_manager_blocks_base.Block.onFinishScript

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "visual_script.debug_manager_blocks_base.Block"
}

**Additional Topics:** Logging and Diagnostics

### visual_script.debug_manager_blocks_base.Block.onStartScript

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "visual_script.debug_manager_blocks_base.Block"
}

**Additional Topics:** Logging and Diagnostics

### visual_script.debug_manager_blocks_base.Block.planName

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "visual_script.debug_manager_blocks_base.Block"
}

**Additional Topics:** Logging and Diagnostics

### visual_script.debug_manager_blocks_base.Block.validate

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "visual_script.debug_manager_blocks_base.Block"
}

**Additional Topics:** Logging and Diagnostics, Security and Validation

### visual_script.debug_manager_blocks_base.Block.validateAllRequired

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "visual_script.debug_manager_blocks_base.Block"
}

**Additional Topics:** Logging and Diagnostics, Security and Validation

### visual_script.debug_manager_blocks_base.COLORS

- Type: class
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "attribute_count": 12, 
  "attribute_names": [
    "BLUE", 
    "DARK_BLUE", 
    "DARK_GREEN", 
    "DEFAULT", 
    "GREEN", 
    "RED", 
    "WHITE", 
    "ZERO"
  ], 
  "bases": [
    "__builtin__.object"
  ]
}

**Additional Topics:** Logging and Diagnostics

### visual_script.debug_manager_blocks_base.DebugManagerBlock

- Type: class
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "attribute_count": 10, 
  "attribute_names": [
    "_createDataInputSlot", 
    "_eventSlotsEnabled", 
    "_execute", 
    "_groupAutoEnable", 
    "_nameSlotEnabled", 
    "_slotGetValue", 
    "captionText"
  ], 
  "bases": [
    "visual_script.block.Block", 
    "visual_script.debug_manager_blocks_base.DebugManagerBlockMeta"
  ]
}

**Additional Topics:** Logging and Diagnostics

### visual_script.debug_manager_blocks_base.DebugManagerBlock._createDataInputSlot

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "visual_script.debug_manager_blocks_base.DebugManagerBlock"
}

**Additional Topics:** Controls and Input, Logging and Diagnostics

### visual_script.debug_manager_blocks_base.DebugManagerBlock._eventSlotsEnabled

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "visual_script.debug_manager_blocks_base.DebugManagerBlock"
}

**Additional Topics:** Events and Handlers, Logging and Diagnostics

### visual_script.debug_manager_blocks_base.DebugManagerBlock._execute

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "visual_script.debug_manager_blocks_base.DebugManagerBlock"
}

**Additional Topics:** Logging and Diagnostics

### visual_script.debug_manager_blocks_base.DebugManagerBlock._groupAutoEnable

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "visual_script.debug_manager_blocks_base.DebugManagerBlock"
}

**Additional Topics:** Logging and Diagnostics

### visual_script.debug_manager_blocks_base.DebugManagerBlock._nameSlotEnabled

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "visual_script.debug_manager_blocks_base.DebugManagerBlock"
}

**Additional Topics:** Logging and Diagnostics

### visual_script.debug_manager_blocks_base.DebugManagerBlock._slotGetValue

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, slotName)

**Attributes and Metadata (JSON):**

{
  "owner_class": "visual_script.debug_manager_blocks_base.DebugManagerBlock"
}

**Additional Topics:** Logging and Diagnostics

### visual_script.debug_manager_blocks_base.DebugManagerBlock.captionText

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "visual_script.debug_manager_blocks_base.DebugManagerBlock"
}

**Additional Topics:** Localization and Text, Logging and Diagnostics

### visual_script.debug_manager_blocks_base.DebugManagerBlockMeta

- Type: class
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "attribute_count": 5, 
  "attribute_names": [
    "blockAspects", 
    "blockCategory", 
    "blockColor"
  ], 
  "bases": [
    "visual_script.block.Meta"
  ]
}

**Additional Topics:** Logging and Diagnostics

### visual_script.debug_manager_blocks_base.DebugManagerBlockMeta.blockAspects

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (cls)

**Attributes and Metadata (JSON):**

{
  "owner_class": "visual_script.debug_manager_blocks_base.DebugManagerBlockMeta"
}

**Additional Topics:** Logging and Diagnostics

### visual_script.debug_manager_blocks_base.DebugManagerBlockMeta.blockCategory

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (cls)

**Attributes and Metadata (JSON):**

{
  "owner_class": "visual_script.debug_manager_blocks_base.DebugManagerBlockMeta"
}

**Additional Topics:** Logging and Diagnostics

### visual_script.debug_manager_blocks_base.DebugManagerBlockMeta.blockColor

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (cls)

**Attributes and Metadata (JSON):**

{
  "owner_class": "visual_script.debug_manager_blocks_base.DebugManagerBlockMeta"
}

**Additional Topics:** Logging and Diagnostics

### visual_script.debug_manager_blocks_base.Meta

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

**Additional Topics:** Logging and Diagnostics

### visual_script.debug_manager_blocks_base.Meta.blockAspects

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (cls)

**Attributes and Metadata (JSON):**

{
  "owner_class": "visual_script.debug_manager_blocks_base.Meta"
}

**Additional Topics:** Logging and Diagnostics

### visual_script.debug_manager_blocks_base.Meta.blockCategory

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (cls)

**Attributes and Metadata (JSON):**

{
  "owner_class": "visual_script.debug_manager_blocks_base.Meta"
}

**Additional Topics:** Logging and Diagnostics

### visual_script.debug_manager_blocks_base.Meta.blockColor

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (cls)

**Attributes and Metadata (JSON):**

{
  "owner_class": "visual_script.debug_manager_blocks_base.Meta"
}

**Additional Topics:** Logging and Diagnostics

### visual_script.debug_manager_blocks_base.Meta.blockIcon

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (cls)

**Attributes and Metadata (JSON):**

{
  "owner_class": "visual_script.debug_manager_blocks_base.Meta"
}

**Additional Topics:** Logging and Diagnostics

### visual_script.debug_manager_blocks_base.Meta.blockModule

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (cls)

**Attributes and Metadata (JSON):**

{
  "owner_class": "visual_script.debug_manager_blocks_base.Meta"
}

**Additional Topics:** Logging and Diagnostics

### visual_script.debug_manager_blocks_base.Meta.blockName

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (cls)

**Attributes and Metadata (JSON):**

{
  "owner_class": "visual_script.debug_manager_blocks_base.Meta"
}

**Additional Topics:** Logging and Diagnostics

### visual_script.debug_manager_blocks_base.Meta.initParams

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (cls)

**Attributes and Metadata (JSON):**

{
  "owner_class": "visual_script.debug_manager_blocks_base.Meta"
}

**Additional Topics:** Logging and Diagnostics

### visual_script.debug_manager_blocks_base.Meta.mode

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (cls)

**Attributes and Metadata (JSON):**

{
  "owner_class": "visual_script.debug_manager_blocks_base.Meta"
}

**Additional Topics:** Battle Modes and Scenarios, Logging and Diagnostics

### visual_script.debug_manager_blocks_base.SLOT_TYPE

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

**Additional Topics:** Logging and Diagnostics

### visual_script.debug_manager_blocks_base.errorVScript

- Type: function
- Evidence Levels: CONFIRMED
- Signature: (owner, msg)

**Attributes and Metadata (JSON):**

{
  "callable": true
}

**Additional Topics:** Logging and Diagnostics

### visual_script.debug_manager_blocks_base.int32ToUint32

- Type: function
- Evidence Levels: CONFIRMED
- Signature: (value)

**Attributes and Metadata (JSON):**

{
  "callable": true
}

**Additional Topics:** Logging and Diagnostics

### visual_script.debug_manager_blocks_base.isGroupEnabled

- Type: function
- Evidence Levels: CONFIRMED
- Signature: (groupID)

**Attributes and Metadata (JSON):**

{
  "callable": true
}

**Additional Topics:** Logging and Diagnostics

### visual_script.debug_manager_blocks_base.setGroupEnabled

- Type: function
- Evidence Levels: CONFIRMED
- Signature: (groupID, isEnabled)

**Attributes and Metadata (JSON):**

{
  "callable": true
}

**Additional Topics:** Logging and Diagnostics

### visual_script.debug_manager_blocks_base.uint32toInt32

- Type: function
- Evidence Levels: CONFIRMED
- Signature: (value)

**Attributes and Metadata (JSON):**

{
  "callable": true
}

**Additional Topics:** Logging and Diagnostics

## Relationships

- visual_script.debug_manager_blocks_base.SLOT_TYPE - **INHERITS** -> __builtin__.object (Runtime class __bases__)
- visual_script.debug_manager_blocks_base.ASPECT - **INHERITS** -> __builtin__.object (Runtime class __bases__)
- visual_script.debug_manager_blocks_base.DebugManagerBlockMeta - **INHERITS** -> visual_script.block.Meta (Runtime class __bases__)
- visual_script.debug_manager_blocks_base.DebugManagerBlockMeta - **DECLARES_METHOD** -> visual_script.debug_manager_blocks_base.DebugManagerBlockMeta.blockCategory (Runtime class dictionary)
- visual_script.debug_manager_blocks_base.DebugManagerBlockMeta - **DECLARES_METHOD** -> visual_script.debug_manager_blocks_base.DebugManagerBlockMeta.blockColor (Runtime class dictionary)
- visual_script.debug_manager_blocks_base.DebugManagerBlockMeta - **DECLARES_METHOD** -> visual_script.debug_manager_blocks_base.DebugManagerBlockMeta.blockAspects (Runtime class dictionary)
- visual_script.debug_manager_blocks_base.DebugManagerBlock - **INHERITS** -> visual_script.block.Block (Runtime class __bases__)
- visual_script.debug_manager_blocks_base.DebugManagerBlock - **INHERITS** -> visual_script.debug_manager_blocks_base.DebugManagerBlockMeta (Runtime class __bases__)
- visual_script.debug_manager_blocks_base.DebugManagerBlock - **DECLARES_METHOD** -> visual_script.debug_manager_blocks_base.DebugManagerBlock._execute (Runtime class dictionary)
- visual_script.debug_manager_blocks_base.DebugManagerBlock - **DECLARES_METHOD** -> visual_script.debug_manager_blocks_base.DebugManagerBlock._createDataInputSlot (Runtime class dictionary)
- visual_script.debug_manager_blocks_base.DebugManagerBlock - **DECLARES_METHOD** -> visual_script.debug_manager_blocks_base.DebugManagerBlock._nameSlotEnabled (Runtime class dictionary)
- visual_script.debug_manager_blocks_base.DebugManagerBlock - **DECLARES_METHOD** -> visual_script.debug_manager_blocks_base.DebugManagerBlock._eventSlotsEnabled (Runtime class dictionary)
- visual_script.debug_manager_blocks_base.DebugManagerBlock - **DECLARES_METHOD** -> visual_script.debug_manager_blocks_base.DebugManagerBlock._groupAutoEnable (Runtime class dictionary)
- visual_script.debug_manager_blocks_base.DebugManagerBlock - **DECLARES_METHOD** -> visual_script.debug_manager_blocks_base.DebugManagerBlock._slotGetValue (Runtime class dictionary)
- visual_script.debug_manager_blocks_base.DebugManagerBlock - **DECLARES_METHOD** -> visual_script.debug_manager_blocks_base.DebugManagerBlock.captionText (Runtime class dictionary)
- visual_script.debug_manager_blocks_base.COLORS - **INHERITS** -> __builtin__.object (Runtime class __bases__)
- visual_script.debug_manager_blocks_base.Meta - **INHERITS** -> __builtin__.object (Runtime class __bases__)
- visual_script.debug_manager_blocks_base.Meta - **DECLARES_METHOD** -> visual_script.debug_manager_blocks_base.Meta.blockCategory (Runtime class dictionary)
- visual_script.debug_manager_blocks_base.Meta - **DECLARES_METHOD** -> visual_script.debug_manager_blocks_base.Meta.blockName (Runtime class dictionary)
- visual_script.debug_manager_blocks_base.Meta - **DECLARES_METHOD** -> visual_script.debug_manager_blocks_base.Meta.blockIcon (Runtime class dictionary)
- visual_script.debug_manager_blocks_base.Meta - **DECLARES_METHOD** -> visual_script.debug_manager_blocks_base.Meta.blockAspects (Runtime class dictionary)
- visual_script.debug_manager_blocks_base.Meta - **DECLARES_METHOD** -> visual_script.debug_manager_blocks_base.Meta.mode (Runtime class dictionary)
- visual_script.debug_manager_blocks_base.Meta - **DECLARES_METHOD** -> visual_script.debug_manager_blocks_base.Meta.blockColor (Runtime class dictionary)
- visual_script.debug_manager_blocks_base.Meta - **DECLARES_METHOD** -> visual_script.debug_manager_blocks_base.Meta.blockModule (Runtime class dictionary)
- visual_script.debug_manager_blocks_base.Meta - **DECLARES_METHOD** -> visual_script.debug_manager_blocks_base.Meta.initParams (Runtime class dictionary)
- visual_script.debug_manager_blocks_base - **IMPORTS** -> DebugManager (Runtime module namespace reference)
- visual_script.debug_manager_blocks_base.Block - **INHERITS** -> visual_script.block.Meta (Runtime class __bases__)
- visual_script.debug_manager_blocks_base.Block - **DECLARES_METHOD** -> visual_script.debug_manager_blocks_base.Block._getInitParams (Runtime class dictionary)
- visual_script.debug_manager_blocks_base.Block - **DECLARES_METHOD** -> visual_script.debug_manager_blocks_base.Block.isOnStartScriptCallRequired (Runtime class dictionary)
- visual_script.debug_manager_blocks_base.Block - **DECLARES_METHOD** -> visual_script.debug_manager_blocks_base.Block.onStartScript (Runtime class dictionary)
- visual_script.debug_manager_blocks_base.Block - **DECLARES_METHOD** -> visual_script.debug_manager_blocks_base.Block.blockId (Runtime class dictionary)
- visual_script.debug_manager_blocks_base.Block - **DECLARES_METHOD** -> visual_script.debug_manager_blocks_base.Block._makeEventInputSlot (Runtime class dictionary)
- visual_script.debug_manager_blocks_base.Block - **DECLARES_METHOD** -> visual_script.debug_manager_blocks_base.Block.validateAllRequired (Runtime class dictionary)
- visual_script.debug_manager_blocks_base.Block - **DECLARES_METHOD** -> visual_script.debug_manager_blocks_base.Block.isOnFinishScriptCallRequired (Runtime class dictionary)
- visual_script.debug_manager_blocks_base.Block - **DECLARES_METHOD** -> visual_script.debug_manager_blocks_base.Block.validate (Runtime class dictionary)
- visual_script.debug_manager_blocks_base.Block - **DECLARES_METHOD** -> visual_script.debug_manager_blocks_base.Block._writeLog (Runtime class dictionary)
- visual_script.debug_manager_blocks_base.Block - **DECLARES_METHOD** -> visual_script.debug_manager_blocks_base.Block._makeEventOutputSlot (Runtime class dictionary)
- visual_script.debug_manager_blocks_base.Block - **DECLARES_METHOD** -> visual_script.debug_manager_blocks_base.Block.planName (Runtime class dictionary)
- visual_script.debug_manager_blocks_base.Block - **DECLARES_METHOD** -> visual_script.debug_manager_blocks_base.Block._makeDataOutputSlot (Runtime class dictionary)
- visual_script.debug_manager_blocks_base.Block - **DECLARES_METHOD** -> visual_script.debug_manager_blocks_base.Block._getSlots (Runtime class dictionary)
- visual_script.debug_manager_blocks_base.Block - **DECLARES_METHOD** -> visual_script.debug_manager_blocks_base.Block._makeDataInputSlot (Runtime class dictionary)
- visual_script.debug_manager_blocks_base.Block - **DECLARES_METHOD** -> visual_script.debug_manager_blocks_base.Block.onFinishScript (Runtime class dictionary)
- visual_script.debug_manager_blocks_base.Block - **DECLARES_METHOD** -> visual_script.debug_manager_blocks_base.Block.captionText (Runtime class dictionary)