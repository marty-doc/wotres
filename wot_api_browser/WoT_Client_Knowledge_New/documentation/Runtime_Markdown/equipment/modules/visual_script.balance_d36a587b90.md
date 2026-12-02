# visual_script.balance

- **Source:** REPL
- **Source Status:** CONFIRMED
- **Topic:** Equipment and Consumables
- **Identifier:** REPL://module/visual_script.balance
- **Objects:** 71
- **Updated:** 2026-12-02 11:23:32

## Objects

### visual_script.balance

- Type: module
- Evidence Levels: CONFIRMED

**Representation:**

scripts/common/visual_script/balance.pyc

**Attributes and Metadata (JSON):**

{
  "attribute_count": 37, 
  "attribute_names": [
    "ASPECT", 
    "BigWorld", 
    "Block", 
    "ConfigParamStruct", 
    "EDITOR_TYPE", 
    "EquipmentMeta", 
    "EquipmentParams", 
    "InitParam", 
    "IntCompDescrDecoder", 
    "Meta", 
    "ReloadClientPlan", 
    "ResMgr", 
    "ResMgrSpy", 
    "SLOT_TYPE", 
    "VScriptStruct", 
    "VScriptStructField", 
    "VsePaths", 
    "_dataSection", 
    "_gList", 
    "absolute_import", 
    "arrayOf", 
    "buildStrKeysValue", 
    "cache", 
    "constants", 
    "eqDataSection", 
    "errorVScript", 
    "getArtefact", 
    "getVehicleList", 
    "iv", 
    "nations", 
    "os"
  ]
}

### visual_script.balance.ASPECT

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

### visual_script.balance.Block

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

### visual_script.balance.Block._getInitParams

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "visual_script.balance.Block"
}

### visual_script.balance.Block._getSlots

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "visual_script.balance.Block"
}

### visual_script.balance.Block._makeDataInputSlot

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "visual_script.balance.Block"
}

**Additional Topics:** Controls and Input

### visual_script.balance.Block._makeDataOutputSlot

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, name, slotType, fun)

**Attributes and Metadata (JSON):**

{
  "owner_class": "visual_script.balance.Block"
}

### visual_script.balance.Block._makeEventInputSlot

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, name, fun)

**Attributes and Metadata (JSON):**

{
  "owner_class": "visual_script.balance.Block"
}

**Additional Topics:** Events and Handlers, Controls and Input

### visual_script.balance.Block._makeEventOutputSlot

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, name)

**Attributes and Metadata (JSON):**

{
  "owner_class": "visual_script.balance.Block"
}

**Additional Topics:** Events and Handlers

### visual_script.balance.Block._writeLog

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, msg)

**Attributes and Metadata (JSON):**

{
  "owner_class": "visual_script.balance.Block"
}

### visual_script.balance.Block.blockId

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "visual_script.balance.Block"
}

### visual_script.balance.Block.captionText

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "visual_script.balance.Block"
}

**Additional Topics:** Localization and Text

### visual_script.balance.Block.isOnFinishScriptCallRequired

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (cls)

**Attributes and Metadata (JSON):**

{
  "owner_class": "visual_script.balance.Block"
}

**Additional Topics:** Client-Server Communication

### visual_script.balance.Block.isOnStartScriptCallRequired

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (cls)

**Attributes and Metadata (JSON):**

{
  "owner_class": "visual_script.balance.Block"
}

**Additional Topics:** Client-Server Communication

### visual_script.balance.Block.onFinishScript

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "visual_script.balance.Block"
}

### visual_script.balance.Block.onStartScript

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "visual_script.balance.Block"
}

### visual_script.balance.Block.planName

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "visual_script.balance.Block"
}

### visual_script.balance.Block.validate

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "visual_script.balance.Block"
}

**Additional Topics:** Security and Validation

### visual_script.balance.Block.validateAllRequired

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "visual_script.balance.Block"
}

**Additional Topics:** Security and Validation

### visual_script.balance.ConfigParamStruct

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

**Additional Topics:** Resources and Configuration

### visual_script.balance.EDITOR_TYPE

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

### visual_script.balance.EquipmentMeta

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

### visual_script.balance.EquipmentMeta.blockAspects

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (cls)

**Attributes and Metadata (JSON):**

{
  "owner_class": "visual_script.balance.EquipmentMeta"
}

### visual_script.balance.EquipmentMeta.blockCategory

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (cls)

**Attributes and Metadata (JSON):**

{
  "owner_class": "visual_script.balance.EquipmentMeta"
}

### visual_script.balance.EquipmentMeta.blockColor

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (cls)

**Attributes and Metadata (JSON):**

{
  "owner_class": "visual_script.balance.EquipmentMeta"
}

### visual_script.balance.EquipmentMeta.blockIcon

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (cls)

**Attributes and Metadata (JSON):**

{
  "owner_class": "visual_script.balance.EquipmentMeta"
}

### visual_script.balance.EquipmentParams

- Type: class
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "attribute_count": 8, 
  "attribute_names": [
    "_execute", 
    "_processParams", 
    "captionText", 
    "initParams", 
    "validate"
  ], 
  "bases": [
    "visual_script.block.Block", 
    "visual_script.balance.EquipmentMeta"
  ]
}

### visual_script.balance.EquipmentParams._execute

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "visual_script.balance.EquipmentParams"
}

### visual_script.balance.EquipmentParams._processParams

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "visual_script.balance.EquipmentParams"
}

**Additional Topics:** Platform and System Integration

### visual_script.balance.EquipmentParams.captionText

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "visual_script.balance.EquipmentParams"
}

**Additional Topics:** Localization and Text

### visual_script.balance.EquipmentParams.initParams

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (cls)

**Attributes and Metadata (JSON):**

{
  "owner_class": "visual_script.balance.EquipmentParams"
}

### visual_script.balance.EquipmentParams.validate

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "visual_script.balance.EquipmentParams"
}

**Additional Topics:** Security and Validation

### visual_script.balance.InitParam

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

### visual_script.balance.IntCompDescrDecoder

- Type: class
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "attribute_count": 7, 
  "attribute_names": [
    "_IntCompDescrDecoder__parseCDs", 
    "_execute", 
    "captionText", 
    "validate"
  ], 
  "bases": [
    "visual_script.block.Block", 
    "visual_script.balance.EquipmentMeta"
  ]
}

### visual_script.balance.IntCompDescrDecoder._IntCompDescrDecoder__parseCDs

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "visual_script.balance.IntCompDescrDecoder"
}

### visual_script.balance.IntCompDescrDecoder._execute

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "visual_script.balance.IntCompDescrDecoder"
}

### visual_script.balance.IntCompDescrDecoder.captionText

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "visual_script.balance.IntCompDescrDecoder"
}

**Additional Topics:** Localization and Text

### visual_script.balance.IntCompDescrDecoder.validate

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "visual_script.balance.IntCompDescrDecoder"
}

**Additional Topics:** Security and Validation

### visual_script.balance.Meta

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

### visual_script.balance.Meta.blockAspects

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (cls)

**Attributes and Metadata (JSON):**

{
  "owner_class": "visual_script.balance.Meta"
}

### visual_script.balance.Meta.blockCategory

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (cls)

**Attributes and Metadata (JSON):**

{
  "owner_class": "visual_script.balance.Meta"
}

### visual_script.balance.Meta.blockColor

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (cls)

**Attributes and Metadata (JSON):**

{
  "owner_class": "visual_script.balance.Meta"
}

### visual_script.balance.Meta.blockIcon

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (cls)

**Attributes and Metadata (JSON):**

{
  "owner_class": "visual_script.balance.Meta"
}

### visual_script.balance.Meta.blockModule

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (cls)

**Attributes and Metadata (JSON):**

{
  "owner_class": "visual_script.balance.Meta"
}

### visual_script.balance.Meta.blockName

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (cls)

**Attributes and Metadata (JSON):**

{
  "owner_class": "visual_script.balance.Meta"
}

### visual_script.balance.Meta.initParams

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (cls)

**Attributes and Metadata (JSON):**

{
  "owner_class": "visual_script.balance.Meta"
}

### visual_script.balance.Meta.mode

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (cls)

**Attributes and Metadata (JSON):**

{
  "owner_class": "visual_script.balance.Meta"
}

**Additional Topics:** Battle Modes and Scenarios

### visual_script.balance.ReloadClientPlan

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
    "visual_script.balance.EquipmentMeta"
  ]
}

**Additional Topics:** Client-Server Communication

### visual_script.balance.ReloadClientPlan._execute

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "visual_script.balance.ReloadClientPlan"
}

**Additional Topics:** Client-Server Communication

### visual_script.balance.ResMgrSpy

- Type: class
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "attribute_count": 9, 
  "attribute_names": [
    "_ResMgrSpy__path", 
    "_ResMgrSpy__traceCalls", 
    "stop", 
    "traceCalls"
  ], 
  "bases": [
    "__builtin__.object"
  ]
}

**Additional Topics:** Resources and Configuration

### visual_script.balance.ResMgrSpy._ResMgrSpy__path

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, section)

**Attributes and Metadata (JSON):**

{
  "owner_class": "visual_script.balance.ResMgrSpy"
}

**Additional Topics:** File System and Packages, Resources and Configuration

### visual_script.balance.ResMgrSpy._ResMgrSpy__traceCalls

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, frame, event)

**Attributes and Metadata (JSON):**

{
  "owner_class": "visual_script.balance.ResMgrSpy"
}

**Additional Topics:** Client-Server Communication, Resources and Configuration

### visual_script.balance.ResMgrSpy.stop

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "visual_script.balance.ResMgrSpy"
}

**Additional Topics:** Resources and Configuration

### visual_script.balance.ResMgrSpy.traceCalls

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, frame, event, arg)

**Attributes and Metadata (JSON):**

{
  "owner_class": "visual_script.balance.ResMgrSpy"
}

**Additional Topics:** Client-Server Communication, Resources and Configuration

### visual_script.balance.SLOT_TYPE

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

### visual_script.balance.VScriptStruct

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

### visual_script.balance.VScriptStruct.slotType

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (cls)

**Attributes and Metadata (JSON):**

{
  "owner_class": "visual_script.balance.VScriptStruct"
}

### visual_script.balance.VScriptStruct.vs_aspects

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (cls)

**Attributes and Metadata (JSON):**

{
  "owner_class": "visual_script.balance.VScriptStruct"
}

### visual_script.balance.VScriptStruct.vs_module

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (cls)

**Attributes and Metadata (JSON):**

{
  "owner_class": "visual_script.balance.VScriptStruct"
}

### visual_script.balance.VScriptStruct.vs_name

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (cls)

**Attributes and Metadata (JSON):**

{
  "owner_class": "visual_script.balance.VScriptStruct"
}

### visual_script.balance.VScriptStructField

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

### visual_script.balance.VsePaths

- Type: class
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "attribute_count": 6, 
  "attribute_names": [], 
  "bases": [
    "__builtin__.object"
  ]
}

**Additional Topics:** File System and Packages

### visual_script.balance._dataSection

- Type: constant
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "value_type": "__builtin__.NoneType"
}

**Additional Topics:** Resources and Configuration, XML and Game Configuration

### visual_script.balance._gList

- Type: constant
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "value_type": "__builtin__.NoneType"
}

### visual_script.balance.arrayOf

- Type: function
- Evidence Levels: CONFIRMED
- Signature: (slotType)

**Attributes and Metadata (JSON):**

{
  "callable": true
}

### visual_script.balance.buildStrKeysValue

- Type: function
- Evidence Levels: CONFIRMED
- Signature: (*args)

**Attributes and Metadata (JSON):**

{
  "callable": true
}

### visual_script.balance.cache

- Type: function
- Evidence Levels: CONFIRMED
- Signature: ()

**Attributes and Metadata (JSON):**

{
  "callable": true
}

### visual_script.balance.eqDataSection

- Type: function
- Evidence Levels: CONFIRMED
- Signature: (eqName)

**Attributes and Metadata (JSON):**

{
  "callable": true
}

**Additional Topics:** Resources and Configuration, XML and Game Configuration

### visual_script.balance.errorVScript

- Type: function
- Evidence Levels: CONFIRMED
- Signature: (owner, msg)

**Attributes and Metadata (JSON):**

{
  "callable": true
}

### visual_script.balance.getArtefact

- Type: function
- Evidence Levels: CONFIRMED
- Signature: (name)

**Attributes and Metadata (JSON):**

{
  "callable": true
}

### visual_script.balance.getVehicleList

- Type: function
- Evidence Levels: CONFIRMED
- Signature: (naton)

**Attributes and Metadata (JSON):**

{
  "callable": true
}

**Additional Topics:** Vehicles

## Relationships

- visual_script.balance.ConfigParamStruct - **INHERITS** -> visual_script.type.VScriptStruct (Runtime class __bases__)
- visual_script.balance.ReloadClientPlan - **INHERITS** -> visual_script.block.Block (Runtime class __bases__)
- visual_script.balance.ReloadClientPlan - **INHERITS** -> visual_script.balance.EquipmentMeta (Runtime class __bases__)
- visual_script.balance.ReloadClientPlan - **DECLARES_METHOD** -> visual_script.balance.ReloadClientPlan._execute (Runtime class dictionary)
- visual_script.balance - **IMPORTS** -> items.vehicles (Runtime module namespace reference)
- visual_script.balance.ASPECT - **INHERITS** -> __builtin__.object (Runtime class __bases__)
- visual_script.balance - **IMPORTS** -> nations (Runtime module namespace reference)
- visual_script.balance.EDITOR_TYPE - **INHERITS** -> __builtin__.object (Runtime class __bases__)
- visual_script.balance.Block - **INHERITS** -> visual_script.block.Meta (Runtime class __bases__)
- visual_script.balance.Block - **DECLARES_METHOD** -> visual_script.balance.Block._getInitParams (Runtime class dictionary)
- visual_script.balance.Block - **DECLARES_METHOD** -> visual_script.balance.Block.isOnStartScriptCallRequired (Runtime class dictionary)
- visual_script.balance.Block - **DECLARES_METHOD** -> visual_script.balance.Block.onStartScript (Runtime class dictionary)
- visual_script.balance.Block - **DECLARES_METHOD** -> visual_script.balance.Block.blockId (Runtime class dictionary)
- visual_script.balance.Block - **DECLARES_METHOD** -> visual_script.balance.Block._makeEventInputSlot (Runtime class dictionary)
- visual_script.balance.Block - **DECLARES_METHOD** -> visual_script.balance.Block.validateAllRequired (Runtime class dictionary)
- visual_script.balance.Block - **DECLARES_METHOD** -> visual_script.balance.Block.isOnFinishScriptCallRequired (Runtime class dictionary)
- visual_script.balance.Block - **DECLARES_METHOD** -> visual_script.balance.Block.validate (Runtime class dictionary)
- visual_script.balance.Block - **DECLARES_METHOD** -> visual_script.balance.Block._writeLog (Runtime class dictionary)
- visual_script.balance.Block - **DECLARES_METHOD** -> visual_script.balance.Block._makeEventOutputSlot (Runtime class dictionary)
- visual_script.balance.Block - **DECLARES_METHOD** -> visual_script.balance.Block.planName (Runtime class dictionary)
- visual_script.balance.Block - **DECLARES_METHOD** -> visual_script.balance.Block._makeDataOutputSlot (Runtime class dictionary)
- visual_script.balance.Block - **DECLARES_METHOD** -> visual_script.balance.Block._getSlots (Runtime class dictionary)
- visual_script.balance.Block - **DECLARES_METHOD** -> visual_script.balance.Block._makeDataInputSlot (Runtime class dictionary)
- visual_script.balance.Block - **DECLARES_METHOD** -> visual_script.balance.Block.onFinishScript (Runtime class dictionary)
- visual_script.balance.Block - **DECLARES_METHOD** -> visual_script.balance.Block.captionText (Runtime class dictionary)
- visual_script.balance.EquipmentMeta - **INHERITS** -> visual_script.block.Meta (Runtime class __bases__)
- visual_script.balance.EquipmentMeta - **DECLARES_METHOD** -> visual_script.balance.EquipmentMeta.blockCategory (Runtime class dictionary)
- visual_script.balance.EquipmentMeta - **DECLARES_METHOD** -> visual_script.balance.EquipmentMeta.blockColor (Runtime class dictionary)
- visual_script.balance.EquipmentMeta - **DECLARES_METHOD** -> visual_script.balance.EquipmentMeta.blockAspects (Runtime class dictionary)
- visual_script.balance.EquipmentMeta - **DECLARES_METHOD** -> visual_script.balance.EquipmentMeta.blockIcon (Runtime class dictionary)
- visual_script.balance.VScriptStructField - **INHERITS** -> __builtin__.object (Runtime class __bases__)
- visual_script.balance.ResMgrSpy - **INHERITS** -> __builtin__.object (Runtime class __bases__)
- visual_script.balance.ResMgrSpy - **DECLARES_METHOD** -> visual_script.balance.ResMgrSpy.traceCalls (Runtime class dictionary)
- visual_script.balance.ResMgrSpy - **DECLARES_METHOD** -> visual_script.balance.ResMgrSpy._ResMgrSpy__path (Runtime class dictionary)
- visual_script.balance.ResMgrSpy - **DECLARES_METHOD** -> visual_script.balance.ResMgrSpy._ResMgrSpy__traceCalls (Runtime class dictionary)
- visual_script.balance.ResMgrSpy - **DECLARES_METHOD** -> visual_script.balance.ResMgrSpy.stop (Runtime class dictionary)
- visual_script.balance.IntCompDescrDecoder - **INHERITS** -> visual_script.block.Block (Runtime class __bases__)
- visual_script.balance.IntCompDescrDecoder - **INHERITS** -> visual_script.balance.EquipmentMeta (Runtime class __bases__)
- visual_script.balance.IntCompDescrDecoder - **DECLARES_METHOD** -> visual_script.balance.IntCompDescrDecoder._execute (Runtime class dictionary)
- visual_script.balance.IntCompDescrDecoder - **DECLARES_METHOD** -> visual_script.balance.IntCompDescrDecoder.captionText (Runtime class dictionary)
- visual_script.balance.IntCompDescrDecoder - **DECLARES_METHOD** -> visual_script.balance.IntCompDescrDecoder._IntCompDescrDecoder__parseCDs (Runtime class dictionary)
- visual_script.balance.IntCompDescrDecoder - **DECLARES_METHOD** -> visual_script.balance.IntCompDescrDecoder.validate (Runtime class dictionary)
- visual_script.balance.VsePaths - **INHERITS** -> __builtin__.object (Runtime class __bases__)
- visual_script.balance - **IMPORTS** -> ResMgr (Runtime module namespace reference)
- visual_script.balance.InitParam - **INHERITS** -> __builtin__.object (Runtime class __bases__)
- visual_script.balance.SLOT_TYPE - **INHERITS** -> __builtin__.object (Runtime class __bases__)
- visual_script.balance.Meta - **INHERITS** -> __builtin__.object (Runtime class __bases__)
- visual_script.balance.Meta - **DECLARES_METHOD** -> visual_script.balance.Meta.blockCategory (Runtime class dictionary)
- visual_script.balance.Meta - **DECLARES_METHOD** -> visual_script.balance.Meta.blockName (Runtime class dictionary)
- visual_script.balance.Meta - **DECLARES_METHOD** -> visual_script.balance.Meta.blockIcon (Runtime class dictionary)
- visual_script.balance.Meta - **DECLARES_METHOD** -> visual_script.balance.Meta.blockAspects (Runtime class dictionary)
- visual_script.balance.Meta - **DECLARES_METHOD** -> visual_script.balance.Meta.mode (Runtime class dictionary)
- visual_script.balance.Meta - **DECLARES_METHOD** -> visual_script.balance.Meta.blockColor (Runtime class dictionary)
- visual_script.balance.Meta - **DECLARES_METHOD** -> visual_script.balance.Meta.blockModule (Runtime class dictionary)
- visual_script.balance.Meta - **DECLARES_METHOD** -> visual_script.balance.Meta.initParams (Runtime class dictionary)
- visual_script.balance - **IMPORTS** -> constants (Runtime module namespace reference)
- visual_script.balance.VScriptStruct - **INHERITS** -> __builtin__.object (Runtime class __bases__)
- visual_script.balance.VScriptStruct - **DECLARES_METHOD** -> visual_script.balance.VScriptStruct.vs_name (Runtime class dictionary)
- visual_script.balance.VScriptStruct - **DECLARES_METHOD** -> visual_script.balance.VScriptStruct.slotType (Runtime class dictionary)
- visual_script.balance.VScriptStruct - **DECLARES_METHOD** -> visual_script.balance.VScriptStruct.vs_aspects (Runtime class dictionary)
- visual_script.balance.VScriptStruct - **DECLARES_METHOD** -> visual_script.balance.VScriptStruct.vs_module (Runtime class dictionary)
- visual_script.balance - **IMPORTS** -> os (Runtime module namespace reference)
- visual_script.balance - **IMPORTS** -> BigWorld (Runtime module namespace reference)
- visual_script.balance.EquipmentParams - **INHERITS** -> visual_script.block.Block (Runtime class __bases__)
- visual_script.balance.EquipmentParams - **INHERITS** -> visual_script.balance.EquipmentMeta (Runtime class __bases__)
- visual_script.balance.EquipmentParams - **DECLARES_METHOD** -> visual_script.balance.EquipmentParams.captionText (Runtime class dictionary)
- visual_script.balance.EquipmentParams - **DECLARES_METHOD** -> visual_script.balance.EquipmentParams._execute (Runtime class dictionary)
- visual_script.balance.EquipmentParams - **DECLARES_METHOD** -> visual_script.balance.EquipmentParams.validate (Runtime class dictionary)
- visual_script.balance.EquipmentParams - **DECLARES_METHOD** -> visual_script.balance.EquipmentParams.initParams (Runtime class dictionary)
- visual_script.balance.EquipmentParams - **DECLARES_METHOD** -> visual_script.balance.EquipmentParams._processParams (Runtime class dictionary)