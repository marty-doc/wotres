# visual_script.qa_blocks

- **Source:** REPL
- **Source Status:** CONFIRMED
- **Topic:** Equipment and Consumables
- **Identifier:** REPL://module/visual_script.qa_blocks
- **Objects:** 55
- **Updated:** 2026-12-02 11:23:34

## Objects

### visual_script.qa_blocks

- Type: module
- Evidence Levels: CONFIRMED

**Representation:**

scripts/common/visual_script/qa_blocks.pyc

**Attributes and Metadata (JSON):**

{
  "attribute_count": 25, 
  "attribute_names": [
    "ASPECT", 
    "AddTestResult", 
    "Assert", 
    "BLOCK_MODE", 
    "BigWorld", 
    "Block", 
    "EDITOR_TYPE", 
    "IS_CELLAPP", 
    "IS_DEVELOPMENT", 
    "InitParam", 
    "Meta", 
    "QAMeta", 
    "SLOT_TYPE", 
    "TestCase", 
    "TestIdentifier", 
    "TestSlotPyObjectToArrayVSEBlock", 
    "absolute_import", 
    "arrayOf", 
    "buildStrKeysValue"
  ]
}

### visual_script.qa_blocks.ASPECT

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

### visual_script.qa_blocks.AddTestResult

- Type: class
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "attribute_count": 7, 
  "attribute_names": [
    "_execute", 
    "_storageKey", 
    "blockAspects", 
    "onStartScript"
  ], 
  "bases": [
    "visual_script.block.Block", 
    "visual_script.qa_blocks.QAMeta"
  ]
}

### visual_script.qa_blocks.AddTestResult._execute

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "visual_script.qa_blocks.AddTestResult"
}

### visual_script.qa_blocks.AddTestResult._storageKey

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "visual_script.qa_blocks.AddTestResult"
}

### visual_script.qa_blocks.AddTestResult.blockAspects

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (cls)

**Attributes and Metadata (JSON):**

{
  "owner_class": "visual_script.qa_blocks.AddTestResult"
}

### visual_script.qa_blocks.AddTestResult.onStartScript

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "visual_script.qa_blocks.AddTestResult"
}

### visual_script.qa_blocks.Assert

- Type: class
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "attribute_count": 4, 
  "attribute_names": [
    "_execute"
  ], 
  "bases": [
    "visual_script.block.Block", 
    "visual_script.qa_blocks.QAMeta"
  ]
}

### visual_script.qa_blocks.Assert._execute

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "visual_script.qa_blocks.Assert"
}

### visual_script.qa_blocks.BLOCK_MODE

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

### visual_script.qa_blocks.Block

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

### visual_script.qa_blocks.Block._getInitParams

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "visual_script.qa_blocks.Block"
}

### visual_script.qa_blocks.Block._getSlots

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "visual_script.qa_blocks.Block"
}

### visual_script.qa_blocks.Block._makeDataInputSlot

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "visual_script.qa_blocks.Block"
}

**Additional Topics:** Controls and Input

### visual_script.qa_blocks.Block._makeDataOutputSlot

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, name, slotType, fun)

**Attributes and Metadata (JSON):**

{
  "owner_class": "visual_script.qa_blocks.Block"
}

### visual_script.qa_blocks.Block._makeEventInputSlot

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, name, fun)

**Attributes and Metadata (JSON):**

{
  "owner_class": "visual_script.qa_blocks.Block"
}

**Additional Topics:** Events and Handlers, Controls and Input

### visual_script.qa_blocks.Block._makeEventOutputSlot

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, name)

**Attributes and Metadata (JSON):**

{
  "owner_class": "visual_script.qa_blocks.Block"
}

**Additional Topics:** Events and Handlers

### visual_script.qa_blocks.Block._writeLog

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, msg)

**Attributes and Metadata (JSON):**

{
  "owner_class": "visual_script.qa_blocks.Block"
}

### visual_script.qa_blocks.Block.blockId

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "visual_script.qa_blocks.Block"
}

### visual_script.qa_blocks.Block.captionText

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "visual_script.qa_blocks.Block"
}

**Additional Topics:** Localization and Text

### visual_script.qa_blocks.Block.isOnFinishScriptCallRequired

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (cls)

**Attributes and Metadata (JSON):**

{
  "owner_class": "visual_script.qa_blocks.Block"
}

**Additional Topics:** Client-Server Communication

### visual_script.qa_blocks.Block.isOnStartScriptCallRequired

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (cls)

**Attributes and Metadata (JSON):**

{
  "owner_class": "visual_script.qa_blocks.Block"
}

**Additional Topics:** Client-Server Communication

### visual_script.qa_blocks.Block.onFinishScript

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "visual_script.qa_blocks.Block"
}

### visual_script.qa_blocks.Block.onStartScript

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "visual_script.qa_blocks.Block"
}

### visual_script.qa_blocks.Block.planName

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "visual_script.qa_blocks.Block"
}

### visual_script.qa_blocks.Block.validate

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "visual_script.qa_blocks.Block"
}

**Additional Topics:** Security and Validation

### visual_script.qa_blocks.Block.validateAllRequired

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "visual_script.qa_blocks.Block"
}

**Additional Topics:** Security and Validation

### visual_script.qa_blocks.EDITOR_TYPE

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

### visual_script.qa_blocks.IS_CELLAPP

- Type: constant
- Evidence Levels: CONFIRMED

**Representation:**

False

**Attributes and Metadata (JSON):**

{
  "value_type": "__builtin__.bool"
}

**Additional Topics:** BigWorld Engine

### visual_script.qa_blocks.IS_DEVELOPMENT

- Type: constant
- Evidence Levels: CONFIRMED

**Representation:**

False

**Attributes and Metadata (JSON):**

{
  "value_type": "__builtin__.bool"
}

### visual_script.qa_blocks.InitParam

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

### visual_script.qa_blocks.Meta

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

### visual_script.qa_blocks.Meta.blockAspects

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (cls)

**Attributes and Metadata (JSON):**

{
  "owner_class": "visual_script.qa_blocks.Meta"
}

### visual_script.qa_blocks.Meta.blockCategory

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (cls)

**Attributes and Metadata (JSON):**

{
  "owner_class": "visual_script.qa_blocks.Meta"
}

### visual_script.qa_blocks.Meta.blockColor

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (cls)

**Attributes and Metadata (JSON):**

{
  "owner_class": "visual_script.qa_blocks.Meta"
}

### visual_script.qa_blocks.Meta.blockIcon

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (cls)

**Attributes and Metadata (JSON):**

{
  "owner_class": "visual_script.qa_blocks.Meta"
}

### visual_script.qa_blocks.Meta.blockModule

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (cls)

**Attributes and Metadata (JSON):**

{
  "owner_class": "visual_script.qa_blocks.Meta"
}

### visual_script.qa_blocks.Meta.blockName

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (cls)

**Attributes and Metadata (JSON):**

{
  "owner_class": "visual_script.qa_blocks.Meta"
}

### visual_script.qa_blocks.Meta.initParams

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (cls)

**Attributes and Metadata (JSON):**

{
  "owner_class": "visual_script.qa_blocks.Meta"
}

### visual_script.qa_blocks.Meta.mode

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (cls)

**Attributes and Metadata (JSON):**

{
  "owner_class": "visual_script.qa_blocks.Meta"
}

**Additional Topics:** Battle Modes and Scenarios

### visual_script.qa_blocks.QAMeta

- Type: class
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "attribute_count": 6, 
  "attribute_names": [
    "blockCategory", 
    "blockColor", 
    "blockIcon", 
    "mode"
  ], 
  "bases": [
    "visual_script.block.Meta"
  ]
}

### visual_script.qa_blocks.QAMeta.blockCategory

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (cls)

**Attributes and Metadata (JSON):**

{
  "owner_class": "visual_script.qa_blocks.QAMeta"
}

### visual_script.qa_blocks.QAMeta.blockColor

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (cls)

**Attributes and Metadata (JSON):**

{
  "owner_class": "visual_script.qa_blocks.QAMeta"
}

### visual_script.qa_blocks.QAMeta.blockIcon

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (cls)

**Attributes and Metadata (JSON):**

{
  "owner_class": "visual_script.qa_blocks.QAMeta"
}

### visual_script.qa_blocks.QAMeta.mode

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (cls)

**Attributes and Metadata (JSON):**

{
  "owner_class": "visual_script.qa_blocks.QAMeta"
}

**Additional Topics:** Battle Modes and Scenarios

### visual_script.qa_blocks.SLOT_TYPE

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

### visual_script.qa_blocks.TestCase

- Type: class
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "attribute_count": 4, 
  "attribute_names": [
    "_execute"
  ], 
  "bases": [
    "visual_script.block.Block"
  ]
}

### visual_script.qa_blocks.TestCase._execute

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "visual_script.qa_blocks.TestCase"
}

### visual_script.qa_blocks.TestIdentifier

- Type: class
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "attribute_count": 5, 
  "attribute_names": [
    "_execute", 
    "initParams"
  ], 
  "bases": [
    "visual_script.block.Block", 
    "visual_script.qa_blocks.QAMeta"
  ]
}

### visual_script.qa_blocks.TestIdentifier._execute

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "visual_script.qa_blocks.TestIdentifier"
}

### visual_script.qa_blocks.TestIdentifier.initParams

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (cls)

**Attributes and Metadata (JSON):**

{
  "owner_class": "visual_script.qa_blocks.TestIdentifier"
}

### visual_script.qa_blocks.TestSlotPyObjectToArrayVSEBlock

- Type: class
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "attribute_count": 4, 
  "attribute_names": [
    "_exec"
  ], 
  "bases": [
    "visual_script.block.Block", 
    "visual_script.qa_blocks.QAMeta"
  ]
}

### visual_script.qa_blocks.TestSlotPyObjectToArrayVSEBlock._exec

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "visual_script.qa_blocks.TestSlotPyObjectToArrayVSEBlock"
}

### visual_script.qa_blocks.arrayOf

- Type: function
- Evidence Levels: CONFIRMED
- Signature: (slotType)

**Attributes and Metadata (JSON):**

{
  "callable": true
}

### visual_script.qa_blocks.buildStrKeysValue

- Type: function
- Evidence Levels: CONFIRMED
- Signature: (*args)

**Attributes and Metadata (JSON):**

{
  "callable": true
}

## Relationships

- visual_script.qa_blocks.Assert - **INHERITS** -> visual_script.block.Block (Runtime class __bases__)
- visual_script.qa_blocks.Assert - **INHERITS** -> visual_script.qa_blocks.QAMeta (Runtime class __bases__)
- visual_script.qa_blocks.Assert - **DECLARES_METHOD** -> visual_script.qa_blocks.Assert._execute (Runtime class dictionary)
- visual_script.qa_blocks.TestCase - **INHERITS** -> visual_script.block.Block (Runtime class __bases__)
- visual_script.qa_blocks.TestCase - **DECLARES_METHOD** -> visual_script.qa_blocks.TestCase._execute (Runtime class dictionary)
- visual_script.qa_blocks.TestIdentifier - **INHERITS** -> visual_script.block.Block (Runtime class __bases__)
- visual_script.qa_blocks.TestIdentifier - **INHERITS** -> visual_script.qa_blocks.QAMeta (Runtime class __bases__)
- visual_script.qa_blocks.TestIdentifier - **DECLARES_METHOD** -> visual_script.qa_blocks.TestIdentifier._execute (Runtime class dictionary)
- visual_script.qa_blocks.TestIdentifier - **DECLARES_METHOD** -> visual_script.qa_blocks.TestIdentifier.initParams (Runtime class dictionary)
- visual_script.qa_blocks.TestSlotPyObjectToArrayVSEBlock - **INHERITS** -> visual_script.block.Block (Runtime class __bases__)
- visual_script.qa_blocks.TestSlotPyObjectToArrayVSEBlock - **INHERITS** -> visual_script.qa_blocks.QAMeta (Runtime class __bases__)
- visual_script.qa_blocks.TestSlotPyObjectToArrayVSEBlock - **DECLARES_METHOD** -> visual_script.qa_blocks.TestSlotPyObjectToArrayVSEBlock._exec (Runtime class dictionary)
- visual_script.qa_blocks.BLOCK_MODE - **INHERITS** -> __builtin__.object (Runtime class __bases__)
- visual_script.qa_blocks.InitParam - **INHERITS** -> __builtin__.object (Runtime class __bases__)
- visual_script.qa_blocks.AddTestResult - **INHERITS** -> visual_script.block.Block (Runtime class __bases__)
- visual_script.qa_blocks.AddTestResult - **INHERITS** -> visual_script.qa_blocks.QAMeta (Runtime class __bases__)
- visual_script.qa_blocks.AddTestResult - **DECLARES_METHOD** -> visual_script.qa_blocks.AddTestResult._execute (Runtime class dictionary)
- visual_script.qa_blocks.AddTestResult - **DECLARES_METHOD** -> visual_script.qa_blocks.AddTestResult.onStartScript (Runtime class dictionary)
- visual_script.qa_blocks.AddTestResult - **DECLARES_PROPERTY** -> visual_script.qa_blocks.AddTestResult._storageKey (Runtime property descriptor)
- visual_script.qa_blocks.AddTestResult - **DECLARES_METHOD** -> visual_script.qa_blocks.AddTestResult.blockAspects (Runtime class dictionary)
- visual_script.qa_blocks.SLOT_TYPE - **INHERITS** -> __builtin__.object (Runtime class __bases__)
- visual_script.qa_blocks.Meta - **INHERITS** -> __builtin__.object (Runtime class __bases__)
- visual_script.qa_blocks.Meta - **DECLARES_METHOD** -> visual_script.qa_blocks.Meta.blockCategory (Runtime class dictionary)
- visual_script.qa_blocks.Meta - **DECLARES_METHOD** -> visual_script.qa_blocks.Meta.blockName (Runtime class dictionary)
- visual_script.qa_blocks.Meta - **DECLARES_METHOD** -> visual_script.qa_blocks.Meta.blockIcon (Runtime class dictionary)
- visual_script.qa_blocks.Meta - **DECLARES_METHOD** -> visual_script.qa_blocks.Meta.blockAspects (Runtime class dictionary)
- visual_script.qa_blocks.Meta - **DECLARES_METHOD** -> visual_script.qa_blocks.Meta.mode (Runtime class dictionary)
- visual_script.qa_blocks.Meta - **DECLARES_METHOD** -> visual_script.qa_blocks.Meta.blockColor (Runtime class dictionary)
- visual_script.qa_blocks.Meta - **DECLARES_METHOD** -> visual_script.qa_blocks.Meta.blockModule (Runtime class dictionary)
- visual_script.qa_blocks.Meta - **DECLARES_METHOD** -> visual_script.qa_blocks.Meta.initParams (Runtime class dictionary)
- visual_script.qa_blocks.EDITOR_TYPE - **INHERITS** -> __builtin__.object (Runtime class __bases__)
- visual_script.qa_blocks.ASPECT - **INHERITS** -> __builtin__.object (Runtime class __bases__)
- visual_script.qa_blocks - **IMPORTS** -> BigWorld (Runtime module namespace reference)
- visual_script.qa_blocks.Block - **INHERITS** -> visual_script.block.Meta (Runtime class __bases__)
- visual_script.qa_blocks.Block - **DECLARES_METHOD** -> visual_script.qa_blocks.Block._getInitParams (Runtime class dictionary)
- visual_script.qa_blocks.Block - **DECLARES_METHOD** -> visual_script.qa_blocks.Block.isOnStartScriptCallRequired (Runtime class dictionary)
- visual_script.qa_blocks.Block - **DECLARES_METHOD** -> visual_script.qa_blocks.Block.onStartScript (Runtime class dictionary)
- visual_script.qa_blocks.Block - **DECLARES_METHOD** -> visual_script.qa_blocks.Block.blockId (Runtime class dictionary)
- visual_script.qa_blocks.Block - **DECLARES_METHOD** -> visual_script.qa_blocks.Block._makeEventInputSlot (Runtime class dictionary)
- visual_script.qa_blocks.Block - **DECLARES_METHOD** -> visual_script.qa_blocks.Block.validateAllRequired (Runtime class dictionary)
- visual_script.qa_blocks.Block - **DECLARES_METHOD** -> visual_script.qa_blocks.Block.isOnFinishScriptCallRequired (Runtime class dictionary)
- visual_script.qa_blocks.Block - **DECLARES_METHOD** -> visual_script.qa_blocks.Block.validate (Runtime class dictionary)
- visual_script.qa_blocks.Block - **DECLARES_METHOD** -> visual_script.qa_blocks.Block._writeLog (Runtime class dictionary)
- visual_script.qa_blocks.Block - **DECLARES_METHOD** -> visual_script.qa_blocks.Block._makeEventOutputSlot (Runtime class dictionary)
- visual_script.qa_blocks.Block - **DECLARES_METHOD** -> visual_script.qa_blocks.Block.planName (Runtime class dictionary)
- visual_script.qa_blocks.Block - **DECLARES_METHOD** -> visual_script.qa_blocks.Block._makeDataOutputSlot (Runtime class dictionary)
- visual_script.qa_blocks.Block - **DECLARES_METHOD** -> visual_script.qa_blocks.Block._getSlots (Runtime class dictionary)
- visual_script.qa_blocks.Block - **DECLARES_METHOD** -> visual_script.qa_blocks.Block._makeDataInputSlot (Runtime class dictionary)
- visual_script.qa_blocks.Block - **DECLARES_METHOD** -> visual_script.qa_blocks.Block.onFinishScript (Runtime class dictionary)
- visual_script.qa_blocks.Block - **DECLARES_METHOD** -> visual_script.qa_blocks.Block.captionText (Runtime class dictionary)
- visual_script.qa_blocks.QAMeta - **INHERITS** -> visual_script.block.Meta (Runtime class __bases__)
- visual_script.qa_blocks.QAMeta - **DECLARES_METHOD** -> visual_script.qa_blocks.QAMeta.blockCategory (Runtime class dictionary)
- visual_script.qa_blocks.QAMeta - **DECLARES_METHOD** -> visual_script.qa_blocks.QAMeta.mode (Runtime class dictionary)
- visual_script.qa_blocks.QAMeta - **DECLARES_METHOD** -> visual_script.qa_blocks.QAMeta.blockColor (Runtime class dictionary)
- visual_script.qa_blocks.QAMeta - **DECLARES_METHOD** -> visual_script.qa_blocks.QAMeta.blockIcon (Runtime class dictionary)