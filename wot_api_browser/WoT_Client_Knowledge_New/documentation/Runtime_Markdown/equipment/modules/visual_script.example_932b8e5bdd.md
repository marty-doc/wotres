# visual_script.example

- **Source:** REPL
- **Source Status:** CONFIRMED
- **Topic:** Equipment and Consumables
- **Identifier:** REPL://module/visual_script.example
- **Objects:** 130
- **Updated:** 2026-12-02 11:23:33

## Objects

### visual_script.example

- Type: module
- Evidence Levels: CONFIRMED

**Representation:**

scripts/common/visual_script/example.pyc

**Attributes and Metadata (JSON):**

{
  "attribute_count": 49, 
  "attribute_names": [
    "ASPECT", 
    "AnimalComplexKeySelect", 
    "BLOCK_MODE", 
    "BigWorld", 
    "Block", 
    "BreakTestType", 
    "ClampedBlock", 
    "ClampedBlockEx", 
    "EDITOR_CUSTOM_ICON", 
    "EDITOR_TYPE", 
    "Example", 
    "GetProjectName", 
    "HelloFromPython", 
    "HelloFromPythonOverride", 
    "InitParam", 
    "MakeTestType", 
    "MakeTestTypeArray", 
    "Meta", 
    "ModeBlock", 
    "MulArray", 
    "PrintTestStruct", 
    "PrintToTerminal", 
    "SLOT_TYPE", 
    "SelectProjectID", 
    "SelectTest", 
    "StringSelectorExample", 
    "SumArray", 
    "TestEnum", 
    "TestOnResult", 
    "TestStruct", 
    "TestTunableEvent", 
    "TestType", 
    "TunableEventBlock", 
    "VScriptEnum", 
    "VScriptStruct", 
    "VScriptStructField", 
    "VScriptType", 
    "WeightSequence", 
    "absolute_import", 
    "arrayOf", 
    "buildStrKeysValue", 
    "lmap", 
    "range"
  ]
}

### visual_script.example.ASPECT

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

### visual_script.example.AnimalComplexKeySelect

- Type: class
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "attribute_count": 5, 
  "attribute_names": [
    "animals", 
    "initParams"
  ], 
  "bases": [
    "visual_script.block.Block", 
    "visual_script.example.Example"
  ]
}

### visual_script.example.AnimalComplexKeySelect.initParams

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (cls)

**Attributes and Metadata (JSON):**

{
  "owner_class": "visual_script.example.AnimalComplexKeySelect"
}

### visual_script.example.BLOCK_MODE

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

### visual_script.example.Block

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

### visual_script.example.Block._getInitParams

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "visual_script.example.Block"
}

### visual_script.example.Block._getSlots

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "visual_script.example.Block"
}

### visual_script.example.Block._makeDataInputSlot

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "visual_script.example.Block"
}

**Additional Topics:** Controls and Input

### visual_script.example.Block._makeDataOutputSlot

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, name, slotType, fun)

**Attributes and Metadata (JSON):**

{
  "owner_class": "visual_script.example.Block"
}

### visual_script.example.Block._makeEventInputSlot

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, name, fun)

**Attributes and Metadata (JSON):**

{
  "owner_class": "visual_script.example.Block"
}

**Additional Topics:** Events and Handlers, Controls and Input

### visual_script.example.Block._makeEventOutputSlot

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, name)

**Attributes and Metadata (JSON):**

{
  "owner_class": "visual_script.example.Block"
}

**Additional Topics:** Events and Handlers

### visual_script.example.Block._writeLog

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, msg)

**Attributes and Metadata (JSON):**

{
  "owner_class": "visual_script.example.Block"
}

### visual_script.example.Block.blockId

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "visual_script.example.Block"
}

### visual_script.example.Block.captionText

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "visual_script.example.Block"
}

**Additional Topics:** Localization and Text

### visual_script.example.Block.isOnFinishScriptCallRequired

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (cls)

**Attributes and Metadata (JSON):**

{
  "owner_class": "visual_script.example.Block"
}

**Additional Topics:** Client-Server Communication

### visual_script.example.Block.isOnStartScriptCallRequired

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (cls)

**Attributes and Metadata (JSON):**

{
  "owner_class": "visual_script.example.Block"
}

**Additional Topics:** Client-Server Communication

### visual_script.example.Block.onFinishScript

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "visual_script.example.Block"
}

### visual_script.example.Block.onStartScript

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "visual_script.example.Block"
}

### visual_script.example.Block.planName

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "visual_script.example.Block"
}

### visual_script.example.Block.validate

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "visual_script.example.Block"
}

**Additional Topics:** Security and Validation

### visual_script.example.Block.validateAllRequired

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "visual_script.example.Block"
}

**Additional Topics:** Security and Validation

### visual_script.example.BreakTestType

- Type: class
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "attribute_count": 6, 
  "attribute_names": [
    "_execAge", 
    "_execName", 
    "mode"
  ], 
  "bases": [
    "visual_script.block.Block", 
    "visual_script.example.Example"
  ]
}

### visual_script.example.BreakTestType._execAge

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "visual_script.example.BreakTestType"
}

### visual_script.example.BreakTestType._execName

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "visual_script.example.BreakTestType"
}

### visual_script.example.BreakTestType.mode

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (cls)

**Attributes and Metadata (JSON):**

{
  "owner_class": "visual_script.example.BreakTestType"
}

**Additional Topics:** Battle Modes and Scenarios

### visual_script.example.ClampedBlock

- Type: class
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "attribute_count": 4, 
  "attribute_names": [
    "initParams"
  ], 
  "bases": [
    "visual_script.block.Block", 
    "visual_script.example.Example"
  ]
}

### visual_script.example.ClampedBlock.initParams

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (cls)

**Attributes and Metadata (JSON):**

{
  "owner_class": "visual_script.example.ClampedBlock"
}

### visual_script.example.ClampedBlockEx

- Type: class
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "attribute_count": 6, 
  "attribute_names": [
    "_clampAngle", 
    "_clampFloat", 
    "_clampInt"
  ], 
  "bases": [
    "visual_script.block.Block", 
    "visual_script.example.Example"
  ]
}

### visual_script.example.ClampedBlockEx._clampAngle

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "visual_script.example.ClampedBlockEx"
}

### visual_script.example.ClampedBlockEx._clampFloat

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "visual_script.example.ClampedBlockEx"
}

### visual_script.example.ClampedBlockEx._clampInt

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "visual_script.example.ClampedBlockEx"
}

### visual_script.example.EDITOR_CUSTOM_ICON

- Type: class
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "attribute_count": 5, 
  "attribute_names": [
    "EVENT_DELAYED"
  ], 
  "bases": [
    "__builtin__.object"
  ]
}

### visual_script.example.EDITOR_TYPE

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

### visual_script.example.Example

- Type: class
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "attribute_count": 4, 
  "attribute_names": [
    "blockCategory", 
    "mode"
  ], 
  "bases": [
    "visual_script.block.Meta"
  ]
}

### visual_script.example.Example.blockCategory

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (cls)

**Attributes and Metadata (JSON):**

{
  "owner_class": "visual_script.example.Example"
}

### visual_script.example.Example.mode

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (cls)

**Attributes and Metadata (JSON):**

{
  "owner_class": "visual_script.example.Example"
}

**Additional Topics:** Battle Modes and Scenarios

### visual_script.example.GetProjectName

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
    "visual_script.example.Example"
  ]
}

### visual_script.example.GetProjectName._execute

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "visual_script.example.GetProjectName"
}

### visual_script.example.HelloFromPython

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
    "visual_script.example.Example"
  ]
}

### visual_script.example.HelloFromPython._execute

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "visual_script.example.HelloFromPython"
}

### visual_script.example.HelloFromPythonOverride

- Type: class
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "attribute_count": 3, 
  "attribute_names": [
    "_execute"
  ], 
  "bases": [
    "visual_script.example.HelloFromPython"
  ]
}

### visual_script.example.HelloFromPythonOverride._execute

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "visual_script.example.HelloFromPythonOverride"
}

### visual_script.example.InitParam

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

### visual_script.example.MakeTestType

- Type: class
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "attribute_count": 5, 
  "attribute_names": [
    "_exec", 
    "mode"
  ], 
  "bases": [
    "visual_script.block.Block", 
    "visual_script.example.Example"
  ]
}

### visual_script.example.MakeTestType._exec

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "visual_script.example.MakeTestType"
}

### visual_script.example.MakeTestType.mode

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (cls)

**Attributes and Metadata (JSON):**

{
  "owner_class": "visual_script.example.MakeTestType"
}

**Additional Topics:** Battle Modes and Scenarios

### visual_script.example.MakeTestTypeArray

- Type: class
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "attribute_count": 3, 
  "attribute_names": [], 
  "bases": [
    "visual_script.block.Block", 
    "visual_script.example.Example"
  ]
}

### visual_script.example.Meta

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

### visual_script.example.Meta.blockAspects

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (cls)

**Attributes and Metadata (JSON):**

{
  "owner_class": "visual_script.example.Meta"
}

### visual_script.example.Meta.blockCategory

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (cls)

**Attributes and Metadata (JSON):**

{
  "owner_class": "visual_script.example.Meta"
}

### visual_script.example.Meta.blockColor

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (cls)

**Attributes and Metadata (JSON):**

{
  "owner_class": "visual_script.example.Meta"
}

### visual_script.example.Meta.blockIcon

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (cls)

**Attributes and Metadata (JSON):**

{
  "owner_class": "visual_script.example.Meta"
}

### visual_script.example.Meta.blockModule

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (cls)

**Attributes and Metadata (JSON):**

{
  "owner_class": "visual_script.example.Meta"
}

### visual_script.example.Meta.blockName

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (cls)

**Attributes and Metadata (JSON):**

{
  "owner_class": "visual_script.example.Meta"
}

### visual_script.example.Meta.initParams

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (cls)

**Attributes and Metadata (JSON):**

{
  "owner_class": "visual_script.example.Meta"
}

### visual_script.example.Meta.mode

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (cls)

**Attributes and Metadata (JSON):**

{
  "owner_class": "visual_script.example.Meta"
}

**Additional Topics:** Battle Modes and Scenarios

### visual_script.example.ModeBlock

- Type: class
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "attribute_count": 4, 
  "attribute_names": [
    "mode"
  ], 
  "bases": [
    "visual_script.block.Block", 
    "visual_script.example.Example"
  ]
}

**Additional Topics:** Battle Modes and Scenarios

### visual_script.example.ModeBlock.mode

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (cls)

**Attributes and Metadata (JSON):**

{
  "owner_class": "visual_script.example.ModeBlock"
}

**Additional Topics:** Battle Modes and Scenarios

### visual_script.example.MulArray

- Type: class
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "attribute_count": 5, 
  "attribute_names": [
    "_execute", 
    "mode"
  ], 
  "bases": [
    "visual_script.block.Block", 
    "visual_script.example.Example"
  ]
}

### visual_script.example.MulArray._execute

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "visual_script.example.MulArray"
}

### visual_script.example.MulArray.mode

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (cls)

**Attributes and Metadata (JSON):**

{
  "owner_class": "visual_script.example.MulArray"
}

**Additional Topics:** Battle Modes and Scenarios

### visual_script.example.PrintTestStruct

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
    "visual_script.example.Example"
  ]
}

### visual_script.example.PrintTestStruct._exec

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "visual_script.example.PrintTestStruct"
}

### visual_script.example.PrintToTerminal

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
    "visual_script.example.Example"
  ]
}

### visual_script.example.PrintToTerminal._execute

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "visual_script.example.PrintToTerminal"
}

### visual_script.example.SLOT_TYPE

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

### visual_script.example.SelectProjectID

- Type: class
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "attribute_count": 6, 
  "attribute_names": [
    "captionText", 
    "convert", 
    "initParams"
  ], 
  "bases": [
    "visual_script.block.Block", 
    "visual_script.example.Example"
  ]
}

### visual_script.example.SelectProjectID.captionText

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "visual_script.example.SelectProjectID"
}

**Additional Topics:** Localization and Text

### visual_script.example.SelectProjectID.initParams

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (cls)

**Attributes and Metadata (JSON):**

{
  "owner_class": "visual_script.example.SelectProjectID"
}

### visual_script.example.SelectTest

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
    "visual_script.example.Example"
  ]
}

### visual_script.example.SelectTest._exec

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "visual_script.example.SelectTest"
}

### visual_script.example.StringSelectorExample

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
    "visual_script.example.Example"
  ]
}

### visual_script.example.StringSelectorExample._execute

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "visual_script.example.StringSelectorExample"
}

### visual_script.example.SumArray

- Type: class
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "attribute_count": 5, 
  "attribute_names": [
    "_execute", 
    "mode"
  ], 
  "bases": [
    "visual_script.block.Block", 
    "visual_script.example.Example"
  ]
}

### visual_script.example.SumArray._execute

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "visual_script.example.SumArray"
}

### visual_script.example.SumArray.mode

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (cls)

**Attributes and Metadata (JSON):**

{
  "owner_class": "visual_script.example.SumArray"
}

**Additional Topics:** Battle Modes and Scenarios

### visual_script.example.TestEnum

- Type: class
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "attribute_count": 5, 
  "attribute_names": [
    "A", 
    "B", 
    "C"
  ], 
  "bases": [
    "visual_script.type.VScriptEnum"
  ]
}

### visual_script.example.TestOnResult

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
    "visual_script.example.Example"
  ]
}

### visual_script.example.TestOnResult._exec

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "visual_script.example.TestOnResult"
}

### visual_script.example.TestStruct

- Type: class
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "attribute_count": 6, 
  "attribute_names": [
    "name", 
    "value", 
    "vs_fields"
  ], 
  "bases": [
    "visual_script.type.VScriptStruct"
  ]
}

### visual_script.example.TestTunableEvent

- Type: class
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "attribute_count": 7, 
  "attribute_names": [
    "_exec", 
    "blockAspects", 
    "onFinishScript", 
    "onStartScript"
  ], 
  "bases": [
    "visual_script.tunable_event_block.TunableEventBlock", 
    "visual_script.example.Example"
  ]
}

**Additional Topics:** Events and Handlers

### visual_script.example.TestTunableEvent._exec

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, *args, **kwargs)

**Attributes and Metadata (JSON):**

{
  "owner_class": "visual_script.example.TestTunableEvent"
}

**Additional Topics:** Events and Handlers

### visual_script.example.TestTunableEvent.blockAspects

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (cls)

**Attributes and Metadata (JSON):**

{
  "owner_class": "visual_script.example.TestTunableEvent"
}

**Additional Topics:** Events and Handlers

### visual_script.example.TestTunableEvent.onFinishScript

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "visual_script.example.TestTunableEvent"
}

**Additional Topics:** Events and Handlers

### visual_script.example.TestTunableEvent.onStartScript

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "visual_script.example.TestTunableEvent"
}

**Additional Topics:** Events and Handlers

### visual_script.example.TestType

- Type: class
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "attribute_count": 4, 
  "attribute_names": [
    "vs_connectionColor"
  ], 
  "bases": [
    "visual_script.type.VScriptType"
  ]
}

### visual_script.example.TestType.vs_connectionColor

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (cls)

**Attributes and Metadata (JSON):**

{
  "owner_class": "visual_script.example.TestType"
}

**Additional Topics:** Networking and Protocols

### visual_script.example.TunableEventBlock

- Type: class
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "attribute_count": 8, 
  "attribute_names": [
    "_EVENT_SLOT_NAMES", 
    "_isReady", 
    "_push", 
    "eventProcessor", 
    "validate"
  ], 
  "bases": [
    "visual_script.block.Block"
  ]
}

**Additional Topics:** Events and Handlers

### visual_script.example.TunableEventBlock._isReady

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "visual_script.example.TunableEventBlock"
}

**Additional Topics:** Events and Handlers

### visual_script.example.TunableEventBlock._push

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "visual_script.example.TunableEventBlock"
}

**Additional Topics:** Events and Handlers

### visual_script.example.TunableEventBlock.eventProcessor

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (func)

**Attributes and Metadata (JSON):**

{
  "owner_class": "visual_script.example.TunableEventBlock"
}

**Additional Topics:** Events and Handlers, Platform and System Integration

### visual_script.example.TunableEventBlock.validate

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "visual_script.example.TunableEventBlock"
}

**Additional Topics:** Events and Handlers, Security and Validation

### visual_script.example.VScriptEnum

- Type: class
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "attribute_count": 9, 
  "attribute_names": [
    "_vs_collectEnumEntries", 
    "slotType", 
    "vs_aspects", 
    "vs_enum", 
    "vs_name"
  ], 
  "bases": [
    "__builtin__.object"
  ]
}

### visual_script.example.VScriptEnum._vs_collectEnumEntries

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (cls)

**Attributes and Metadata (JSON):**

{
  "owner_class": "visual_script.example.VScriptEnum"
}

### visual_script.example.VScriptEnum.slotType

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (cls)

**Attributes and Metadata (JSON):**

{
  "owner_class": "visual_script.example.VScriptEnum"
}

### visual_script.example.VScriptEnum.vs_aspects

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (cls)

**Attributes and Metadata (JSON):**

{
  "owner_class": "visual_script.example.VScriptEnum"
}

### visual_script.example.VScriptEnum.vs_enum

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (cls)

**Attributes and Metadata (JSON):**

{
  "owner_class": "visual_script.example.VScriptEnum"
}

### visual_script.example.VScriptEnum.vs_name

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (cls)

**Attributes and Metadata (JSON):**

{
  "owner_class": "visual_script.example.VScriptEnum"
}

### visual_script.example.VScriptStruct

- Type: class
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "attribute_count": 11, 
  "attribute_names": [
    "slotType", 
    "vs_aspects", 
    "vs_fields", 
    "vs_module", 
    "vs_name"
  ], 
  "bases": [
    "__builtin__.object"
  ]
}

### visual_script.example.VScriptStruct.slotType

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (cls)

**Attributes and Metadata (JSON):**

{
  "owner_class": "visual_script.example.VScriptStruct"
}

### visual_script.example.VScriptStruct.vs_aspects

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (cls)

**Attributes and Metadata (JSON):**

{
  "owner_class": "visual_script.example.VScriptStruct"
}

### visual_script.example.VScriptStruct.vs_module

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (cls)

**Attributes and Metadata (JSON):**

{
  "owner_class": "visual_script.example.VScriptStruct"
}

### visual_script.example.VScriptStruct.vs_name

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (cls)

**Attributes and Metadata (JSON):**

{
  "owner_class": "visual_script.example.VScriptStruct"
}

### visual_script.example.VScriptStructField

- Type: class
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "attribute_count": 7, 
  "attribute_names": [], 
  "bases": [
    "__builtin__.object"
  ]
}

### visual_script.example.VScriptType

- Type: class
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "attribute_count": 15, 
  "attribute_names": [
    "slotType", 
    "vs_aspects", 
    "vs_connectionColor", 
    "vs_editor", 
    "vs_equals", 
    "vs_fromString", 
    "vs_iconConnected", 
    "vs_iconDisconnected", 
    "vs_name", 
    "vs_pyType", 
    "vs_toString"
  ], 
  "bases": [
    "__builtin__.object"
  ]
}

### visual_script.example.VScriptType.slotType

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (cls)

**Attributes and Metadata (JSON):**

{
  "owner_class": "visual_script.example.VScriptType"
}

### visual_script.example.VScriptType.vs_aspects

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (cls)

**Attributes and Metadata (JSON):**

{
  "owner_class": "visual_script.example.VScriptType"
}

### visual_script.example.VScriptType.vs_connectionColor

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (cls)

**Attributes and Metadata (JSON):**

{
  "owner_class": "visual_script.example.VScriptType"
}

**Additional Topics:** Networking and Protocols

### visual_script.example.VScriptType.vs_editor

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (cls)

**Attributes and Metadata (JSON):**

{
  "owner_class": "visual_script.example.VScriptType"
}

### visual_script.example.VScriptType.vs_equals

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (cls, a, b)

**Attributes and Metadata (JSON):**

{
  "owner_class": "visual_script.example.VScriptType"
}

### visual_script.example.VScriptType.vs_fromString

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (cls, str_)

**Attributes and Metadata (JSON):**

{
  "owner_class": "visual_script.example.VScriptType"
}

### visual_script.example.VScriptType.vs_iconConnected

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (cls)

**Attributes and Metadata (JSON):**

{
  "owner_class": "visual_script.example.VScriptType"
}

### visual_script.example.VScriptType.vs_iconDisconnected

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (cls)

**Attributes and Metadata (JSON):**

{
  "owner_class": "visual_script.example.VScriptType"
}

### visual_script.example.VScriptType.vs_name

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (cls)

**Attributes and Metadata (JSON):**

{
  "owner_class": "visual_script.example.VScriptType"
}

### visual_script.example.VScriptType.vs_pyType

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (cls)

**Attributes and Metadata (JSON):**

{
  "owner_class": "visual_script.example.VScriptType"
}

### visual_script.example.VScriptType.vs_toString

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (cls, value)

**Attributes and Metadata (JSON):**

{
  "owner_class": "visual_script.example.VScriptType"
}

### visual_script.example.WeightSequence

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
    "visual_script.example.Example"
  ]
}

### visual_script.example.WeightSequence._execute

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "visual_script.example.WeightSequence"
}

### visual_script.example.WeightSequence.initParams

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (cls)

**Attributes and Metadata (JSON):**

{
  "owner_class": "visual_script.example.WeightSequence"
}

### visual_script.example.arrayOf

- Type: function
- Evidence Levels: CONFIRMED
- Signature: (slotType)

**Attributes and Metadata (JSON):**

{
  "callable": true
}

### visual_script.example.buildStrKeysValue

- Type: function
- Evidence Levels: CONFIRMED
- Signature: (*args)

**Attributes and Metadata (JSON):**

{
  "callable": true
}

### visual_script.example.lmap

- Type: function
- Evidence Levels: CONFIRMED

**Documentation:**

map(function, sequence[, sequence, ...]) -> list

Return a list of the results of applying the function to the items of
the argument sequence(s).  If more than one sequence is given, the
function is called with an argument list consisting of the corresponding
item of each sequence, substituting None for missing values when not all
sequences have the same length.  If the function is None, return a list of
the items of the sequence (or a list of tuples if more than one sequence).

**Attributes and Metadata (JSON):**

{
  "callable": true
}

**Additional Topics:** Client-Server Communication, Maps and Environment

### visual_script.example.range

- Type: class
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "attribute_count": 21, 
  "attribute_names": [
    "_abc_cache", 
    "_abc_negative_cache", 
    "_abc_negative_cache_version", 
    "_abc_registry", 
    "_newrange__getitem_slice", 
    "count", 
    "index", 
    "start", 
    "step", 
    "stop"
  ], 
  "bases": [
    "_abcoll.Sequence"
  ]
}

### visual_script.example.range._newrange__getitem_slice

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, slce)

**Attributes and Metadata (JSON):**

{
  "owner_class": "visual_script.example.range"
}

### visual_script.example.range.count

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, value)

**Attributes and Metadata (JSON):**

{
  "owner_class": "visual_script.example.range"
}

### visual_script.example.range.index

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, value)

**Attributes and Metadata (JSON):**

{
  "owner_class": "visual_script.example.range"
}

### visual_script.example.range.start

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "visual_script.example.range"
}

### visual_script.example.range.step

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "visual_script.example.range"
}

### visual_script.example.range.stop

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "visual_script.example.range"
}

## Relationships

- visual_script.example.VScriptType - **INHERITS** -> __builtin__.object (Runtime class __bases__)
- visual_script.example.VScriptType - **DECLARES_METHOD** -> visual_script.example.VScriptType.vs_iconConnected (Runtime class dictionary)
- visual_script.example.VScriptType - **DECLARES_METHOD** -> visual_script.example.VScriptType.vs_toString (Runtime class dictionary)
- visual_script.example.VScriptType - **DECLARES_METHOD** -> visual_script.example.VScriptType.slotType (Runtime class dictionary)
- visual_script.example.VScriptType - **DECLARES_METHOD** -> visual_script.example.VScriptType.vs_equals (Runtime class dictionary)
- visual_script.example.VScriptType - **DECLARES_METHOD** -> visual_script.example.VScriptType.vs_name (Runtime class dictionary)
- visual_script.example.VScriptType - **DECLARES_METHOD** -> visual_script.example.VScriptType.vs_aspects (Runtime class dictionary)
- visual_script.example.VScriptType - **DECLARES_METHOD** -> visual_script.example.VScriptType.vs_fromString (Runtime class dictionary)
- visual_script.example.VScriptType - **DECLARES_METHOD** -> visual_script.example.VScriptType.vs_pyType (Runtime class dictionary)
- visual_script.example.VScriptType - **DECLARES_METHOD** -> visual_script.example.VScriptType.vs_editor (Runtime class dictionary)
- visual_script.example.VScriptType - **DECLARES_METHOD** -> visual_script.example.VScriptType.vs_connectionColor (Runtime class dictionary)
- visual_script.example.VScriptType - **DECLARES_METHOD** -> visual_script.example.VScriptType.vs_iconDisconnected (Runtime class dictionary)
- visual_script.example.WeightSequence - **INHERITS** -> visual_script.block.Block (Runtime class __bases__)
- visual_script.example.WeightSequence - **INHERITS** -> visual_script.example.Example (Runtime class __bases__)
- visual_script.example.WeightSequence - **DECLARES_METHOD** -> visual_script.example.WeightSequence._execute (Runtime class dictionary)
- visual_script.example.WeightSequence - **DECLARES_METHOD** -> visual_script.example.WeightSequence.initParams (Runtime class dictionary)
- visual_script.example.TestEnum - **INHERITS** -> visual_script.type.VScriptEnum (Runtime class __bases__)
- visual_script.example.PrintTestStruct - **INHERITS** -> visual_script.block.Block (Runtime class __bases__)
- visual_script.example.PrintTestStruct - **INHERITS** -> visual_script.example.Example (Runtime class __bases__)
- visual_script.example.PrintTestStruct - **DECLARES_METHOD** -> visual_script.example.PrintTestStruct._exec (Runtime class dictionary)
- visual_script.example.HelloFromPython - **INHERITS** -> visual_script.block.Block (Runtime class __bases__)
- visual_script.example.HelloFromPython - **INHERITS** -> visual_script.example.Example (Runtime class __bases__)
- visual_script.example.HelloFromPython - **DECLARES_METHOD** -> visual_script.example.HelloFromPython._execute (Runtime class dictionary)
- visual_script.example.StringSelectorExample - **INHERITS** -> visual_script.block.Block (Runtime class __bases__)
- visual_script.example.StringSelectorExample - **INHERITS** -> visual_script.example.Example (Runtime class __bases__)
- visual_script.example.StringSelectorExample - **DECLARES_METHOD** -> visual_script.example.StringSelectorExample._execute (Runtime class dictionary)
- visual_script.example.BreakTestType - **INHERITS** -> visual_script.block.Block (Runtime class __bases__)
- visual_script.example.BreakTestType - **INHERITS** -> visual_script.example.Example (Runtime class __bases__)
- visual_script.example.BreakTestType - **DECLARES_METHOD** -> visual_script.example.BreakTestType._execAge (Runtime class dictionary)
- visual_script.example.BreakTestType - **DECLARES_METHOD** -> visual_script.example.BreakTestType._execName (Runtime class dictionary)
- visual_script.example.BreakTestType - **DECLARES_METHOD** -> visual_script.example.BreakTestType.mode (Runtime class dictionary)
- visual_script.example.TestStruct - **INHERITS** -> visual_script.type.VScriptStruct (Runtime class __bases__)
- visual_script.example.MakeTestType - **INHERITS** -> visual_script.block.Block (Runtime class __bases__)
- visual_script.example.MakeTestType - **INHERITS** -> visual_script.example.Example (Runtime class __bases__)
- visual_script.example.MakeTestType - **DECLARES_METHOD** -> visual_script.example.MakeTestType.mode (Runtime class dictionary)
- visual_script.example.MakeTestType - **DECLARES_METHOD** -> visual_script.example.MakeTestType._exec (Runtime class dictionary)
- visual_script.example.SumArray - **INHERITS** -> visual_script.block.Block (Runtime class __bases__)
- visual_script.example.SumArray - **INHERITS** -> visual_script.example.Example (Runtime class __bases__)
- visual_script.example.SumArray - **DECLARES_METHOD** -> visual_script.example.SumArray.mode (Runtime class dictionary)
- visual_script.example.SumArray - **DECLARES_METHOD** -> visual_script.example.SumArray._execute (Runtime class dictionary)
- visual_script.example.EDITOR_TYPE - **INHERITS** -> __builtin__.object (Runtime class __bases__)
- visual_script.example.ClampedBlock - **INHERITS** -> visual_script.block.Block (Runtime class __bases__)
- visual_script.example.ClampedBlock - **INHERITS** -> visual_script.example.Example (Runtime class __bases__)
- visual_script.example.ClampedBlock - **DECLARES_METHOD** -> visual_script.example.ClampedBlock.initParams (Runtime class dictionary)
- visual_script.example.ASPECT - **INHERITS** -> __builtin__.object (Runtime class __bases__)
- visual_script.example.HelloFromPythonOverride - **INHERITS** -> visual_script.example.HelloFromPython (Runtime class __bases__)
- visual_script.example.HelloFromPythonOverride - **DECLARES_METHOD** -> visual_script.example.HelloFromPythonOverride._execute (Runtime class dictionary)
- visual_script.example.range - **INHERITS** -> _abcoll.Sequence (Runtime class __bases__)
- visual_script.example.range - **DECLARES_METHOD** -> visual_script.example.range.count (Runtime class dictionary)
- visual_script.example.range - **DECLARES_METHOD** -> visual_script.example.range.index (Runtime class dictionary)
- visual_script.example.range - **DECLARES_PROPERTY** -> visual_script.example.range.stop (Runtime property descriptor)
- visual_script.example.range - **DECLARES_PROPERTY** -> visual_script.example.range.start (Runtime property descriptor)
- visual_script.example.range - **DECLARES_PROPERTY** -> visual_script.example.range.step (Runtime property descriptor)
- visual_script.example.range - **DECLARES_METHOD** -> visual_script.example.range._newrange__getitem_slice (Runtime class dictionary)
- visual_script.example.TunableEventBlock - **INHERITS** -> visual_script.block.Block (Runtime class __bases__)
- visual_script.example.TunableEventBlock - **DECLARES_METHOD** -> visual_script.example.TunableEventBlock._push (Runtime class dictionary)
- visual_script.example.TunableEventBlock - **DECLARES_METHOD** -> visual_script.example.TunableEventBlock.validate (Runtime class dictionary)
- visual_script.example.TunableEventBlock - **DECLARES_METHOD** -> visual_script.example.TunableEventBlock._isReady (Runtime class dictionary)
- visual_script.example.TunableEventBlock - **DECLARES_METHOD** -> visual_script.example.TunableEventBlock.eventProcessor (Runtime class dictionary)
- visual_script.example.ClampedBlockEx - **INHERITS** -> visual_script.block.Block (Runtime class __bases__)
- visual_script.example.ClampedBlockEx - **INHERITS** -> visual_script.example.Example (Runtime class __bases__)
- visual_script.example.ClampedBlockEx - **DECLARES_METHOD** -> visual_script.example.ClampedBlockEx._clampAngle (Runtime class dictionary)
- visual_script.example.ClampedBlockEx - **DECLARES_METHOD** -> visual_script.example.ClampedBlockEx._clampInt (Runtime class dictionary)
- visual_script.example.ClampedBlockEx - **DECLARES_METHOD** -> visual_script.example.ClampedBlockEx._clampFloat (Runtime class dictionary)
- visual_script.example.Example - **INHERITS** -> visual_script.block.Meta (Runtime class __bases__)
- visual_script.example.Example - **DECLARES_METHOD** -> visual_script.example.Example.blockCategory (Runtime class dictionary)
- visual_script.example.Example - **DECLARES_METHOD** -> visual_script.example.Example.mode (Runtime class dictionary)
- visual_script.example.Block - **INHERITS** -> visual_script.block.Meta (Runtime class __bases__)
- visual_script.example.Block - **DECLARES_METHOD** -> visual_script.example.Block._getInitParams (Runtime class dictionary)
- visual_script.example.Block - **DECLARES_METHOD** -> visual_script.example.Block.isOnStartScriptCallRequired (Runtime class dictionary)
- visual_script.example.Block - **DECLARES_METHOD** -> visual_script.example.Block.onStartScript (Runtime class dictionary)
- visual_script.example.Block - **DECLARES_METHOD** -> visual_script.example.Block.blockId (Runtime class dictionary)
- visual_script.example.Block - **DECLARES_METHOD** -> visual_script.example.Block._makeEventInputSlot (Runtime class dictionary)
- visual_script.example.Block - **DECLARES_METHOD** -> visual_script.example.Block.validateAllRequired (Runtime class dictionary)
- visual_script.example.Block - **DECLARES_METHOD** -> visual_script.example.Block.isOnFinishScriptCallRequired (Runtime class dictionary)
- visual_script.example.Block - **DECLARES_METHOD** -> visual_script.example.Block.validate (Runtime class dictionary)
- visual_script.example.Block - **DECLARES_METHOD** -> visual_script.example.Block._writeLog (Runtime class dictionary)
- visual_script.example.Block - **DECLARES_METHOD** -> visual_script.example.Block._makeEventOutputSlot (Runtime class dictionary)
- visual_script.example.Block - **DECLARES_METHOD** -> visual_script.example.Block.planName (Runtime class dictionary)
- visual_script.example.Block - **DECLARES_METHOD** -> visual_script.example.Block._makeDataOutputSlot (Runtime class dictionary)
- visual_script.example.Block - **DECLARES_METHOD** -> visual_script.example.Block._getSlots (Runtime class dictionary)
- visual_script.example.Block - **DECLARES_METHOD** -> visual_script.example.Block._makeDataInputSlot (Runtime class dictionary)
- visual_script.example.Block - **DECLARES_METHOD** -> visual_script.example.Block.onFinishScript (Runtime class dictionary)
- visual_script.example.Block - **DECLARES_METHOD** -> visual_script.example.Block.captionText (Runtime class dictionary)
- visual_script.example.PrintToTerminal - **INHERITS** -> visual_script.block.Block (Runtime class __bases__)
- visual_script.example.PrintToTerminal - **INHERITS** -> visual_script.example.Example (Runtime class __bases__)
- visual_script.example.PrintToTerminal - **DECLARES_METHOD** -> visual_script.example.PrintToTerminal._execute (Runtime class dictionary)
- visual_script.example.VScriptStructField - **INHERITS** -> __builtin__.object (Runtime class __bases__)
- visual_script.example.TestOnResult - **INHERITS** -> visual_script.block.Block (Runtime class __bases__)
- visual_script.example.TestOnResult - **INHERITS** -> visual_script.example.Example (Runtime class __bases__)
- visual_script.example.TestOnResult - **DECLARES_METHOD** -> visual_script.example.TestOnResult._exec (Runtime class dictionary)
- visual_script.example.SelectTest - **INHERITS** -> visual_script.block.Block (Runtime class __bases__)
- visual_script.example.SelectTest - **INHERITS** -> visual_script.example.Example (Runtime class __bases__)
- visual_script.example.SelectTest - **DECLARES_METHOD** -> visual_script.example.SelectTest._exec (Runtime class dictionary)
- visual_script.example.ModeBlock - **INHERITS** -> visual_script.block.Block (Runtime class __bases__)
- visual_script.example.ModeBlock - **INHERITS** -> visual_script.example.Example (Runtime class __bases__)
- visual_script.example.ModeBlock - **DECLARES_METHOD** -> visual_script.example.ModeBlock.mode (Runtime class dictionary)
- visual_script.example.VScriptEnum - **INHERITS** -> __builtin__.object (Runtime class __bases__)
- visual_script.example.VScriptEnum - **DECLARES_METHOD** -> visual_script.example.VScriptEnum.slotType (Runtime class dictionary)
- visual_script.example.VScriptEnum - **DECLARES_METHOD** -> visual_script.example.VScriptEnum.vs_enum (Runtime class dictionary)
- visual_script.example.VScriptEnum - **DECLARES_METHOD** -> visual_script.example.VScriptEnum._vs_collectEnumEntries (Runtime class dictionary)
- visual_script.example.VScriptEnum - **DECLARES_METHOD** -> visual_script.example.VScriptEnum.vs_name (Runtime class dictionary)
- visual_script.example.VScriptEnum - **DECLARES_METHOD** -> visual_script.example.VScriptEnum.vs_aspects (Runtime class dictionary)
- visual_script.example.InitParam - **INHERITS** -> __builtin__.object (Runtime class __bases__)
- visual_script.example.GetProjectName - **INHERITS** -> visual_script.block.Block (Runtime class __bases__)
- visual_script.example.GetProjectName - **INHERITS** -> visual_script.example.Example (Runtime class __bases__)
- visual_script.example.GetProjectName - **DECLARES_METHOD** -> visual_script.example.GetProjectName._execute (Runtime class dictionary)
- visual_script.example.BLOCK_MODE - **INHERITS** -> __builtin__.object (Runtime class __bases__)
- visual_script.example.SLOT_TYPE - **INHERITS** -> __builtin__.object (Runtime class __bases__)
- visual_script.example.Meta - **INHERITS** -> __builtin__.object (Runtime class __bases__)
- visual_script.example.Meta - **DECLARES_METHOD** -> visual_script.example.Meta.blockCategory (Runtime class dictionary)
- visual_script.example.Meta - **DECLARES_METHOD** -> visual_script.example.Meta.blockName (Runtime class dictionary)
- visual_script.example.Meta - **DECLARES_METHOD** -> visual_script.example.Meta.blockIcon (Runtime class dictionary)
- visual_script.example.Meta - **DECLARES_METHOD** -> visual_script.example.Meta.blockAspects (Runtime class dictionary)
- visual_script.example.Meta - **DECLARES_METHOD** -> visual_script.example.Meta.mode (Runtime class dictionary)
- visual_script.example.Meta - **DECLARES_METHOD** -> visual_script.example.Meta.blockColor (Runtime class dictionary)
- visual_script.example.Meta - **DECLARES_METHOD** -> visual_script.example.Meta.blockModule (Runtime class dictionary)
- visual_script.example.Meta - **DECLARES_METHOD** -> visual_script.example.Meta.initParams (Runtime class dictionary)
- visual_script.example.MulArray - **INHERITS** -> visual_script.block.Block (Runtime class __bases__)
- visual_script.example.MulArray - **INHERITS** -> visual_script.example.Example (Runtime class __bases__)
- visual_script.example.MulArray - **DECLARES_METHOD** -> visual_script.example.MulArray.mode (Runtime class dictionary)
- visual_script.example.MulArray - **DECLARES_METHOD** -> visual_script.example.MulArray._execute (Runtime class dictionary)
- visual_script.example.SelectProjectID - **INHERITS** -> visual_script.block.Block (Runtime class __bases__)
- visual_script.example.SelectProjectID - **INHERITS** -> visual_script.example.Example (Runtime class __bases__)
- visual_script.example.SelectProjectID - **DECLARES_METHOD** -> visual_script.example.SelectProjectID.captionText (Runtime class dictionary)
- visual_script.example.SelectProjectID - **DECLARES_METHOD** -> visual_script.example.SelectProjectID.initParams (Runtime class dictionary)
- visual_script.example.EDITOR_CUSTOM_ICON - **INHERITS** -> __builtin__.object (Runtime class __bases__)
- visual_script.example.MakeTestTypeArray - **INHERITS** -> visual_script.block.Block (Runtime class __bases__)
- visual_script.example.MakeTestTypeArray - **INHERITS** -> visual_script.example.Example (Runtime class __bases__)
- visual_script.example.VScriptStruct - **INHERITS** -> __builtin__.object (Runtime class __bases__)
- visual_script.example.VScriptStruct - **DECLARES_METHOD** -> visual_script.example.VScriptStruct.vs_name (Runtime class dictionary)
- visual_script.example.VScriptStruct - **DECLARES_METHOD** -> visual_script.example.VScriptStruct.slotType (Runtime class dictionary)
- visual_script.example.VScriptStruct - **DECLARES_METHOD** -> visual_script.example.VScriptStruct.vs_aspects (Runtime class dictionary)
- visual_script.example.VScriptStruct - **DECLARES_METHOD** -> visual_script.example.VScriptStruct.vs_module (Runtime class dictionary)
- visual_script.example.TestTunableEvent - **INHERITS** -> visual_script.tunable_event_block.TunableEventBlock (Runtime class __bases__)
- visual_script.example.TestTunableEvent - **INHERITS** -> visual_script.example.Example (Runtime class __bases__)
- visual_script.example.TestTunableEvent - **DECLARES_METHOD** -> visual_script.example.TestTunableEvent._exec (Runtime class dictionary)
- visual_script.example.TestTunableEvent - **DECLARES_METHOD** -> visual_script.example.TestTunableEvent.onFinishScript (Runtime class dictionary)
- visual_script.example.TestTunableEvent - **DECLARES_METHOD** -> visual_script.example.TestTunableEvent.onStartScript (Runtime class dictionary)
- visual_script.example.TestTunableEvent - **DECLARES_METHOD** -> visual_script.example.TestTunableEvent.blockAspects (Runtime class dictionary)
- visual_script.example.TestType - **INHERITS** -> visual_script.type.VScriptType (Runtime class __bases__)
- visual_script.example.TestType - **DECLARES_METHOD** -> visual_script.example.TestType.vs_connectionColor (Runtime class dictionary)
- visual_script.example - **IMPORTS** -> BigWorld (Runtime module namespace reference)
- visual_script.example.AnimalComplexKeySelect - **INHERITS** -> visual_script.block.Block (Runtime class __bases__)
- visual_script.example.AnimalComplexKeySelect - **INHERITS** -> visual_script.example.Example (Runtime class __bases__)
- visual_script.example.AnimalComplexKeySelect - **DECLARES_METHOD** -> visual_script.example.AnimalComplexKeySelect.initParams (Runtime class dictionary)