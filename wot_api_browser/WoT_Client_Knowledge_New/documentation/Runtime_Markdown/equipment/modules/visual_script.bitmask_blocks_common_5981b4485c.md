# visual_script.bitmask_blocks_common

- **Source:** REPL
- **Source Status:** CONFIRMED
- **Topic:** Equipment and Consumables
- **Identifier:** REPL://module/visual_script.bitmask_blocks_common
- **Objects:** 53
- **Updated:** 2026-12-02 11:23:32

## Objects

### visual_script.bitmask_blocks_common

- Type: module
- Evidence Levels: CONFIRMED

**Representation:**

scripts/common/visual_script/bitmask_blocks_common.pyc

**Attributes and Metadata (JSON):**

{
  "attribute_count": 21, 
  "attribute_names": [
    "BLOCK_MODE", 
    "BitMaskBase", 
    "BitMaskMeta", 
    "BitwiseOperationBase", 
    "Block", 
    "EDITOR_TYPE", 
    "InitParam", 
    "Meta", 
    "SLOT_TYPE", 
    "absolute_import", 
    "buildStrKeysValue", 
    "errorVScript", 
    "long", 
    "viewitems", 
    "xrange"
  ]
}

### visual_script.bitmask_blocks_common.BLOCK_MODE

- Type: class
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "attribute_count": 10, 
  "attribute_names": [
    "CAN_BE_CONST_EXPR", 
    "DEPRECATED", 
    "DEV", 
    "HIDE_FROM_LIB", 
    "NONE", 
    "UNIQUE"
  ], 
  "bases": [
    "__builtin__.object"
  ]
}

**Additional Topics:** Battle Modes and Scenarios

### visual_script.bitmask_blocks_common.BitMaskBase

- Type: class
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "attribute_count": 7, 
  "attribute_names": [
    "_MASK_TYPES", 
    "_addInputNode", 
    "_getValue", 
    "initParams"
  ], 
  "bases": [
    "visual_script.block.Block", 
    "visual_script.bitmask_blocks_common.BitMaskMeta"
  ]
}

### visual_script.bitmask_blocks_common.BitMaskBase._addInputNode

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "visual_script.bitmask_blocks_common.BitMaskBase"
}

**Additional Topics:** Controls and Input, XML and Game Configuration

### visual_script.bitmask_blocks_common.BitMaskBase._getValue

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "visual_script.bitmask_blocks_common.BitMaskBase"
}

### visual_script.bitmask_blocks_common.BitMaskBase.initParams

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (cls)

**Attributes and Metadata (JSON):**

{
  "owner_class": "visual_script.bitmask_blocks_common.BitMaskBase"
}

### visual_script.bitmask_blocks_common.BitMaskMeta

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

### visual_script.bitmask_blocks_common.BitMaskMeta.blockCategory

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (cls)

**Attributes and Metadata (JSON):**

{
  "owner_class": "visual_script.bitmask_blocks_common.BitMaskMeta"
}

### visual_script.bitmask_blocks_common.BitMaskMeta.blockColor

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (cls)

**Attributes and Metadata (JSON):**

{
  "owner_class": "visual_script.bitmask_blocks_common.BitMaskMeta"
}

### visual_script.bitmask_blocks_common.BitMaskMeta.blockIcon

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (cls)

**Attributes and Metadata (JSON):**

{
  "owner_class": "visual_script.bitmask_blocks_common.BitMaskMeta"
}

### visual_script.bitmask_blocks_common.BitwiseOperationBase

- Type: class
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "attribute_count": 9, 
  "attribute_names": [
    "_addInputNode", 
    "_addOutputNode", 
    "_getValue", 
    "_maskValues", 
    "initParams", 
    "mode"
  ], 
  "bases": [
    "visual_script.block.Block", 
    "visual_script.bitmask_blocks_common.BitMaskMeta"
  ]
}

**Additional Topics:** Missions and Objectives

### visual_script.bitmask_blocks_common.BitwiseOperationBase._addInputNode

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "visual_script.bitmask_blocks_common.BitwiseOperationBase"
}

**Additional Topics:** Controls and Input, Missions and Objectives, XML and Game Configuration

### visual_script.bitmask_blocks_common.BitwiseOperationBase._addOutputNode

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "visual_script.bitmask_blocks_common.BitwiseOperationBase"
}

**Additional Topics:** Missions and Objectives, XML and Game Configuration

### visual_script.bitmask_blocks_common.BitwiseOperationBase._getValue

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "visual_script.bitmask_blocks_common.BitwiseOperationBase"
}

**Additional Topics:** Missions and Objectives

### visual_script.bitmask_blocks_common.BitwiseOperationBase._maskValues

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "visual_script.bitmask_blocks_common.BitwiseOperationBase"
}

**Additional Topics:** Missions and Objectives

### visual_script.bitmask_blocks_common.BitwiseOperationBase.initParams

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (cls)

**Attributes and Metadata (JSON):**

{
  "owner_class": "visual_script.bitmask_blocks_common.BitwiseOperationBase"
}

**Additional Topics:** Missions and Objectives

### visual_script.bitmask_blocks_common.BitwiseOperationBase.mode

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (cls)

**Attributes and Metadata (JSON):**

{
  "owner_class": "visual_script.bitmask_blocks_common.BitwiseOperationBase"
}

**Additional Topics:** Battle Modes and Scenarios, Missions and Objectives

### visual_script.bitmask_blocks_common.Block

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

### visual_script.bitmask_blocks_common.Block._getInitParams

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "visual_script.bitmask_blocks_common.Block"
}

### visual_script.bitmask_blocks_common.Block._getSlots

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "visual_script.bitmask_blocks_common.Block"
}

### visual_script.bitmask_blocks_common.Block._makeDataInputSlot

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "visual_script.bitmask_blocks_common.Block"
}

**Additional Topics:** Controls and Input

### visual_script.bitmask_blocks_common.Block._makeDataOutputSlot

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, name, slotType, fun)

**Attributes and Metadata (JSON):**

{
  "owner_class": "visual_script.bitmask_blocks_common.Block"
}

### visual_script.bitmask_blocks_common.Block._makeEventInputSlot

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, name, fun)

**Attributes and Metadata (JSON):**

{
  "owner_class": "visual_script.bitmask_blocks_common.Block"
}

**Additional Topics:** Events and Handlers, Controls and Input

### visual_script.bitmask_blocks_common.Block._makeEventOutputSlot

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, name)

**Attributes and Metadata (JSON):**

{
  "owner_class": "visual_script.bitmask_blocks_common.Block"
}

**Additional Topics:** Events and Handlers

### visual_script.bitmask_blocks_common.Block._writeLog

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, msg)

**Attributes and Metadata (JSON):**

{
  "owner_class": "visual_script.bitmask_blocks_common.Block"
}

### visual_script.bitmask_blocks_common.Block.blockId

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "visual_script.bitmask_blocks_common.Block"
}

### visual_script.bitmask_blocks_common.Block.captionText

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "visual_script.bitmask_blocks_common.Block"
}

**Additional Topics:** Localization and Text

### visual_script.bitmask_blocks_common.Block.isOnFinishScriptCallRequired

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (cls)

**Attributes and Metadata (JSON):**

{
  "owner_class": "visual_script.bitmask_blocks_common.Block"
}

**Additional Topics:** Client-Server Communication

### visual_script.bitmask_blocks_common.Block.isOnStartScriptCallRequired

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (cls)

**Attributes and Metadata (JSON):**

{
  "owner_class": "visual_script.bitmask_blocks_common.Block"
}

**Additional Topics:** Client-Server Communication

### visual_script.bitmask_blocks_common.Block.onFinishScript

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "visual_script.bitmask_blocks_common.Block"
}

### visual_script.bitmask_blocks_common.Block.onStartScript

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "visual_script.bitmask_blocks_common.Block"
}

### visual_script.bitmask_blocks_common.Block.planName

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "visual_script.bitmask_blocks_common.Block"
}

### visual_script.bitmask_blocks_common.Block.validate

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "visual_script.bitmask_blocks_common.Block"
}

**Additional Topics:** Security and Validation

### visual_script.bitmask_blocks_common.Block.validateAllRequired

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "visual_script.bitmask_blocks_common.Block"
}

**Additional Topics:** Security and Validation

### visual_script.bitmask_blocks_common.EDITOR_TYPE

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

### visual_script.bitmask_blocks_common.InitParam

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

### visual_script.bitmask_blocks_common.Meta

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

### visual_script.bitmask_blocks_common.Meta.blockAspects

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (cls)

**Attributes and Metadata (JSON):**

{
  "owner_class": "visual_script.bitmask_blocks_common.Meta"
}

### visual_script.bitmask_blocks_common.Meta.blockCategory

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (cls)

**Attributes and Metadata (JSON):**

{
  "owner_class": "visual_script.bitmask_blocks_common.Meta"
}

### visual_script.bitmask_blocks_common.Meta.blockColor

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (cls)

**Attributes and Metadata (JSON):**

{
  "owner_class": "visual_script.bitmask_blocks_common.Meta"
}

### visual_script.bitmask_blocks_common.Meta.blockIcon

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (cls)

**Attributes and Metadata (JSON):**

{
  "owner_class": "visual_script.bitmask_blocks_common.Meta"
}

### visual_script.bitmask_blocks_common.Meta.blockModule

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (cls)

**Attributes and Metadata (JSON):**

{
  "owner_class": "visual_script.bitmask_blocks_common.Meta"
}

### visual_script.bitmask_blocks_common.Meta.blockName

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (cls)

**Attributes and Metadata (JSON):**

{
  "owner_class": "visual_script.bitmask_blocks_common.Meta"
}

### visual_script.bitmask_blocks_common.Meta.initParams

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (cls)

**Attributes and Metadata (JSON):**

{
  "owner_class": "visual_script.bitmask_blocks_common.Meta"
}

### visual_script.bitmask_blocks_common.Meta.mode

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (cls)

**Attributes and Metadata (JSON):**

{
  "owner_class": "visual_script.bitmask_blocks_common.Meta"
}

**Additional Topics:** Battle Modes and Scenarios

### visual_script.bitmask_blocks_common.SLOT_TYPE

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

### visual_script.bitmask_blocks_common.buildStrKeysValue

- Type: function
- Evidence Levels: CONFIRMED
- Signature: (*args)

**Attributes and Metadata (JSON):**

{
  "callable": true
}

### visual_script.bitmask_blocks_common.errorVScript

- Type: function
- Evidence Levels: CONFIRMED
- Signature: (owner, msg)

**Attributes and Metadata (JSON):**

{
  "callable": true
}

### visual_script.bitmask_blocks_common.long

- Type: class
- Evidence Levels: CONFIRMED

**Documentation:**

long(x=0) -> long
long(x, base=10) -> long

Convert a number or string to a long integer, or return 0L if no arguments
are given.  If x is floating point, the conversion truncates towards zero.

If x is not a number or if base is given, then x must be a string or
Unicode object representing an integer literal in the given base.  The
literal can be preceded by '+' or '-' and be surrounded by whitespace.
The base defaults to 10.  Valid bases are 0 and 2-36.  Base 0 means to
interpret the base from the string as an integer literal.
>>> int('0b100', base=0)
4L

**Attributes and Metadata (JSON):**

{
  "attribute_count": 57, 
  "attribute_names": [
    "bit_length", 
    "conjugate", 
    "denominator", 
    "imag", 
    "numerator", 
    "real"
  ], 
  "bases": [
    "__builtin__.object"
  ]
}

**Additional Topics:** Localization and Text

### visual_script.bitmask_blocks_common.long.bit_length

- Type: method
- Evidence Levels: CONFIRMED

**Documentation:**

long.bit_length() -> int or long

Number of bits necessary to represent self in binary.
>>> bin(37L)
'0b100101'
>>> (37L).bit_length()
6

**Attributes and Metadata (JSON):**

{
  "owner_class": "visual_script.bitmask_blocks_common.long"
}

### visual_script.bitmask_blocks_common.long.conjugate

- Type: method
- Evidence Levels: CONFIRMED

**Documentation:**

Returns self, the complex conjugate of any long.

**Attributes and Metadata (JSON):**

{
  "owner_class": "visual_script.bitmask_blocks_common.long"
}

### visual_script.bitmask_blocks_common.viewitems

- Type: function
- Evidence Levels: CONFIRMED
- Signature: (obj, **kwargs)

**Attributes and Metadata (JSON):**

{
  "callable": true
}

**Additional Topics:** User Interface

### visual_script.bitmask_blocks_common.xrange

- Type: class
- Evidence Levels: CONFIRMED

**Documentation:**

xrange(stop) -> xrange object
xrange(start, stop[, step]) -> xrange object

Like range(), but instead of returning a list, returns an object that
generates the numbers in the range on demand.  For looping, this is 
slightly faster than range() and more memory efficient.

**Attributes and Metadata (JSON):**

{
  "attribute_count": 9, 
  "attribute_names": [], 
  "bases": [
    "__builtin__.object"
  ]
}

## Relationships

- visual_script.bitmask_blocks_common.BLOCK_MODE - **INHERITS** -> __builtin__.object (Runtime class __bases__)
- visual_script.bitmask_blocks_common.InitParam - **INHERITS** -> __builtin__.object (Runtime class __bases__)
- visual_script.bitmask_blocks_common.xrange - **INHERITS** -> __builtin__.object (Runtime class __bases__)
- visual_script.bitmask_blocks_common.BitwiseOperationBase - **INHERITS** -> visual_script.block.Block (Runtime class __bases__)
- visual_script.bitmask_blocks_common.BitwiseOperationBase - **INHERITS** -> visual_script.bitmask_blocks_common.BitMaskMeta (Runtime class __bases__)
- visual_script.bitmask_blocks_common.BitwiseOperationBase - **DECLARES_METHOD** -> visual_script.bitmask_blocks_common.BitwiseOperationBase._addInputNode (Runtime class dictionary)
- visual_script.bitmask_blocks_common.BitwiseOperationBase - **DECLARES_METHOD** -> visual_script.bitmask_blocks_common.BitwiseOperationBase._addOutputNode (Runtime class dictionary)
- visual_script.bitmask_blocks_common.BitwiseOperationBase - **DECLARES_METHOD** -> visual_script.bitmask_blocks_common.BitwiseOperationBase._getValue (Runtime class dictionary)
- visual_script.bitmask_blocks_common.BitwiseOperationBase - **DECLARES_PROPERTY** -> visual_script.bitmask_blocks_common.BitwiseOperationBase._maskValues (Runtime property descriptor)
- visual_script.bitmask_blocks_common.BitwiseOperationBase - **DECLARES_METHOD** -> visual_script.bitmask_blocks_common.BitwiseOperationBase.initParams (Runtime class dictionary)
- visual_script.bitmask_blocks_common.BitwiseOperationBase - **DECLARES_METHOD** -> visual_script.bitmask_blocks_common.BitwiseOperationBase.mode (Runtime class dictionary)
- visual_script.bitmask_blocks_common.BitMaskMeta - **INHERITS** -> visual_script.block.Meta (Runtime class __bases__)
- visual_script.bitmask_blocks_common.BitMaskMeta - **DECLARES_METHOD** -> visual_script.bitmask_blocks_common.BitMaskMeta.blockCategory (Runtime class dictionary)
- visual_script.bitmask_blocks_common.BitMaskMeta - **DECLARES_METHOD** -> visual_script.bitmask_blocks_common.BitMaskMeta.blockColor (Runtime class dictionary)
- visual_script.bitmask_blocks_common.BitMaskMeta - **DECLARES_METHOD** -> visual_script.bitmask_blocks_common.BitMaskMeta.blockIcon (Runtime class dictionary)
- visual_script.bitmask_blocks_common.long - **INHERITS** -> __builtin__.object (Runtime class __bases__)
- visual_script.bitmask_blocks_common.long - **DECLARES_METHOD** -> visual_script.bitmask_blocks_common.long.conjugate (Runtime class dictionary)
- visual_script.bitmask_blocks_common.long - **DECLARES_METHOD** -> visual_script.bitmask_blocks_common.long.bit_length (Runtime class dictionary)
- visual_script.bitmask_blocks_common.SLOT_TYPE - **INHERITS** -> __builtin__.object (Runtime class __bases__)
- visual_script.bitmask_blocks_common.Meta - **INHERITS** -> __builtin__.object (Runtime class __bases__)
- visual_script.bitmask_blocks_common.Meta - **DECLARES_METHOD** -> visual_script.bitmask_blocks_common.Meta.blockCategory (Runtime class dictionary)
- visual_script.bitmask_blocks_common.Meta - **DECLARES_METHOD** -> visual_script.bitmask_blocks_common.Meta.blockName (Runtime class dictionary)
- visual_script.bitmask_blocks_common.Meta - **DECLARES_METHOD** -> visual_script.bitmask_blocks_common.Meta.blockIcon (Runtime class dictionary)
- visual_script.bitmask_blocks_common.Meta - **DECLARES_METHOD** -> visual_script.bitmask_blocks_common.Meta.blockAspects (Runtime class dictionary)
- visual_script.bitmask_blocks_common.Meta - **DECLARES_METHOD** -> visual_script.bitmask_blocks_common.Meta.mode (Runtime class dictionary)
- visual_script.bitmask_blocks_common.Meta - **DECLARES_METHOD** -> visual_script.bitmask_blocks_common.Meta.blockColor (Runtime class dictionary)
- visual_script.bitmask_blocks_common.Meta - **DECLARES_METHOD** -> visual_script.bitmask_blocks_common.Meta.blockModule (Runtime class dictionary)
- visual_script.bitmask_blocks_common.Meta - **DECLARES_METHOD** -> visual_script.bitmask_blocks_common.Meta.initParams (Runtime class dictionary)
- visual_script.bitmask_blocks_common.EDITOR_TYPE - **INHERITS** -> __builtin__.object (Runtime class __bases__)
- visual_script.bitmask_blocks_common.BitMaskBase - **INHERITS** -> visual_script.block.Block (Runtime class __bases__)
- visual_script.bitmask_blocks_common.BitMaskBase - **INHERITS** -> visual_script.bitmask_blocks_common.BitMaskMeta (Runtime class __bases__)
- visual_script.bitmask_blocks_common.BitMaskBase - **DECLARES_METHOD** -> visual_script.bitmask_blocks_common.BitMaskBase._getValue (Runtime class dictionary)
- visual_script.bitmask_blocks_common.BitMaskBase - **DECLARES_METHOD** -> visual_script.bitmask_blocks_common.BitMaskBase._addInputNode (Runtime class dictionary)
- visual_script.bitmask_blocks_common.BitMaskBase - **DECLARES_METHOD** -> visual_script.bitmask_blocks_common.BitMaskBase.initParams (Runtime class dictionary)
- visual_script.bitmask_blocks_common.Block - **INHERITS** -> visual_script.block.Meta (Runtime class __bases__)
- visual_script.bitmask_blocks_common.Block - **DECLARES_METHOD** -> visual_script.bitmask_blocks_common.Block._getInitParams (Runtime class dictionary)
- visual_script.bitmask_blocks_common.Block - **DECLARES_METHOD** -> visual_script.bitmask_blocks_common.Block.isOnStartScriptCallRequired (Runtime class dictionary)
- visual_script.bitmask_blocks_common.Block - **DECLARES_METHOD** -> visual_script.bitmask_blocks_common.Block.onStartScript (Runtime class dictionary)
- visual_script.bitmask_blocks_common.Block - **DECLARES_METHOD** -> visual_script.bitmask_blocks_common.Block.blockId (Runtime class dictionary)
- visual_script.bitmask_blocks_common.Block - **DECLARES_METHOD** -> visual_script.bitmask_blocks_common.Block._makeEventInputSlot (Runtime class dictionary)
- visual_script.bitmask_blocks_common.Block - **DECLARES_METHOD** -> visual_script.bitmask_blocks_common.Block.validateAllRequired (Runtime class dictionary)
- visual_script.bitmask_blocks_common.Block - **DECLARES_METHOD** -> visual_script.bitmask_blocks_common.Block.isOnFinishScriptCallRequired (Runtime class dictionary)
- visual_script.bitmask_blocks_common.Block - **DECLARES_METHOD** -> visual_script.bitmask_blocks_common.Block.validate (Runtime class dictionary)
- visual_script.bitmask_blocks_common.Block - **DECLARES_METHOD** -> visual_script.bitmask_blocks_common.Block._writeLog (Runtime class dictionary)
- visual_script.bitmask_blocks_common.Block - **DECLARES_METHOD** -> visual_script.bitmask_blocks_common.Block._makeEventOutputSlot (Runtime class dictionary)
- visual_script.bitmask_blocks_common.Block - **DECLARES_METHOD** -> visual_script.bitmask_blocks_common.Block.planName (Runtime class dictionary)
- visual_script.bitmask_blocks_common.Block - **DECLARES_METHOD** -> visual_script.bitmask_blocks_common.Block._makeDataOutputSlot (Runtime class dictionary)
- visual_script.bitmask_blocks_common.Block - **DECLARES_METHOD** -> visual_script.bitmask_blocks_common.Block._getSlots (Runtime class dictionary)
- visual_script.bitmask_blocks_common.Block - **DECLARES_METHOD** -> visual_script.bitmask_blocks_common.Block._makeDataInputSlot (Runtime class dictionary)
- visual_script.bitmask_blocks_common.Block - **DECLARES_METHOD** -> visual_script.bitmask_blocks_common.Block.onFinishScript (Runtime class dictionary)
- visual_script.bitmask_blocks_common.Block - **DECLARES_METHOD** -> visual_script.bitmask_blocks_common.Block.captionText (Runtime class dictionary)