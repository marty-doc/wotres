# visual_script.cgf_blocks

- **Source:** REPL
- **Source Status:** CONFIRMED
- **Topic:** Equipment and Consumables
- **Identifier:** REPL://module/visual_script.cgf_blocks
- **Objects:** 51
- **Updated:** 2026-12-02 11:23:32

## Objects

### visual_script.cgf_blocks

- Type: module
- Evidence Levels: CONFIRMED

**Representation:**

scripts/common/visual_script/cgf_blocks.pyc

**Attributes and Metadata (JSON):**

{
  "attribute_count": 22, 
  "attribute_names": [
    "ASPECT", 
    "Block", 
    "CGFMeta", 
    "GameObjectWrapper", 
    "GetEntityGameObject", 
    "GetPrefabsByVehicleFilter", 
    "Meta", 
    "PrefabsToVehFilter", 
    "SLOT_TYPE", 
    "VScriptStruct", 
    "VScriptStructField", 
    "absolute_import", 
    "arrayOf", 
    "getVehicleFilters", 
    "typing", 
    "weakref"
  ]
}

### visual_script.cgf_blocks.ASPECT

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

### visual_script.cgf_blocks.Block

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

### visual_script.cgf_blocks.Block._getInitParams

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "visual_script.cgf_blocks.Block"
}

### visual_script.cgf_blocks.Block._getSlots

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "visual_script.cgf_blocks.Block"
}

### visual_script.cgf_blocks.Block._makeDataInputSlot

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "visual_script.cgf_blocks.Block"
}

**Additional Topics:** Controls and Input

### visual_script.cgf_blocks.Block._makeDataOutputSlot

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, name, slotType, fun)

**Attributes and Metadata (JSON):**

{
  "owner_class": "visual_script.cgf_blocks.Block"
}

### visual_script.cgf_blocks.Block._makeEventInputSlot

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, name, fun)

**Attributes and Metadata (JSON):**

{
  "owner_class": "visual_script.cgf_blocks.Block"
}

**Additional Topics:** Events and Handlers, Controls and Input

### visual_script.cgf_blocks.Block._makeEventOutputSlot

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, name)

**Attributes and Metadata (JSON):**

{
  "owner_class": "visual_script.cgf_blocks.Block"
}

**Additional Topics:** Events and Handlers

### visual_script.cgf_blocks.Block._writeLog

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, msg)

**Attributes and Metadata (JSON):**

{
  "owner_class": "visual_script.cgf_blocks.Block"
}

### visual_script.cgf_blocks.Block.blockId

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "visual_script.cgf_blocks.Block"
}

### visual_script.cgf_blocks.Block.captionText

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "visual_script.cgf_blocks.Block"
}

**Additional Topics:** Localization and Text

### visual_script.cgf_blocks.Block.isOnFinishScriptCallRequired

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (cls)

**Attributes and Metadata (JSON):**

{
  "owner_class": "visual_script.cgf_blocks.Block"
}

**Additional Topics:** Client-Server Communication

### visual_script.cgf_blocks.Block.isOnStartScriptCallRequired

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (cls)

**Attributes and Metadata (JSON):**

{
  "owner_class": "visual_script.cgf_blocks.Block"
}

**Additional Topics:** Client-Server Communication

### visual_script.cgf_blocks.Block.onFinishScript

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "visual_script.cgf_blocks.Block"
}

### visual_script.cgf_blocks.Block.onStartScript

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "visual_script.cgf_blocks.Block"
}

### visual_script.cgf_blocks.Block.planName

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "visual_script.cgf_blocks.Block"
}

### visual_script.cgf_blocks.Block.validate

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "visual_script.cgf_blocks.Block"
}

**Additional Topics:** Security and Validation

### visual_script.cgf_blocks.Block.validateAllRequired

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "visual_script.cgf_blocks.Block"
}

**Additional Topics:** Security and Validation

### visual_script.cgf_blocks.CGFMeta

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

### visual_script.cgf_blocks.CGFMeta.blockAspects

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (cls)

**Attributes and Metadata (JSON):**

{
  "owner_class": "visual_script.cgf_blocks.CGFMeta"
}

### visual_script.cgf_blocks.CGFMeta.blockCategory

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (cls)

**Attributes and Metadata (JSON):**

{
  "owner_class": "visual_script.cgf_blocks.CGFMeta"
}

### visual_script.cgf_blocks.CGFMeta.blockColor

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (cls)

**Attributes and Metadata (JSON):**

{
  "owner_class": "visual_script.cgf_blocks.CGFMeta"
}

### visual_script.cgf_blocks.CGFMeta.blockIcon

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (cls)

**Attributes and Metadata (JSON):**

{
  "owner_class": "visual_script.cgf_blocks.CGFMeta"
}

### visual_script.cgf_blocks.GameObjectWrapper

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

### visual_script.cgf_blocks.GetEntityGameObject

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
    "visual_script.cgf_blocks.CGFMeta"
  ]
}

**Additional Topics:** BigWorld Engine, Entities and Components

### visual_script.cgf_blocks.GetEntityGameObject._exec

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "visual_script.cgf_blocks.GetEntityGameObject"
}

**Additional Topics:** BigWorld Engine, Entities and Components

### visual_script.cgf_blocks.GetPrefabsByVehicleFilter

- Type: class
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "attribute_count": 6, 
  "attribute_names": [
    "_execute", 
    "blockAspects", 
    "validate"
  ], 
  "bases": [
    "visual_script.block.Block", 
    "visual_script.cgf_blocks.CGFMeta"
  ]
}

**Additional Topics:** Vehicles

### visual_script.cgf_blocks.GetPrefabsByVehicleFilter._execute

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "visual_script.cgf_blocks.GetPrefabsByVehicleFilter"
}

**Additional Topics:** Vehicles

### visual_script.cgf_blocks.GetPrefabsByVehicleFilter.blockAspects

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (cls)

**Attributes and Metadata (JSON):**

{
  "owner_class": "visual_script.cgf_blocks.GetPrefabsByVehicleFilter"
}

**Additional Topics:** Vehicles

### visual_script.cgf_blocks.GetPrefabsByVehicleFilter.validate

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "visual_script.cgf_blocks.GetPrefabsByVehicleFilter"
}

**Additional Topics:** Security and Validation, Vehicles

### visual_script.cgf_blocks.Meta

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

### visual_script.cgf_blocks.Meta.blockAspects

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (cls)

**Attributes and Metadata (JSON):**

{
  "owner_class": "visual_script.cgf_blocks.Meta"
}

### visual_script.cgf_blocks.Meta.blockCategory

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (cls)

**Attributes and Metadata (JSON):**

{
  "owner_class": "visual_script.cgf_blocks.Meta"
}

### visual_script.cgf_blocks.Meta.blockColor

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (cls)

**Attributes and Metadata (JSON):**

{
  "owner_class": "visual_script.cgf_blocks.Meta"
}

### visual_script.cgf_blocks.Meta.blockIcon

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (cls)

**Attributes and Metadata (JSON):**

{
  "owner_class": "visual_script.cgf_blocks.Meta"
}

### visual_script.cgf_blocks.Meta.blockModule

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (cls)

**Attributes and Metadata (JSON):**

{
  "owner_class": "visual_script.cgf_blocks.Meta"
}

### visual_script.cgf_blocks.Meta.blockName

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (cls)

**Attributes and Metadata (JSON):**

{
  "owner_class": "visual_script.cgf_blocks.Meta"
}

### visual_script.cgf_blocks.Meta.initParams

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (cls)

**Attributes and Metadata (JSON):**

{
  "owner_class": "visual_script.cgf_blocks.Meta"
}

### visual_script.cgf_blocks.Meta.mode

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (cls)

**Attributes and Metadata (JSON):**

{
  "owner_class": "visual_script.cgf_blocks.Meta"
}

**Additional Topics:** Battle Modes and Scenarios

### visual_script.cgf_blocks.PrefabsToVehFilter

- Type: class
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "attribute_count": 6, 
  "attribute_names": [
    "filter", 
    "prefabs", 
    "vs_aspects", 
    "vs_fields"
  ], 
  "bases": [
    "visual_script.type.VScriptStruct"
  ]
}

### visual_script.cgf_blocks.PrefabsToVehFilter.vs_aspects

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (cls)

**Attributes and Metadata (JSON):**

{
  "owner_class": "visual_script.cgf_blocks.PrefabsToVehFilter"
}

### visual_script.cgf_blocks.SLOT_TYPE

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

### visual_script.cgf_blocks.VScriptStruct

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

### visual_script.cgf_blocks.VScriptStruct.slotType

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (cls)

**Attributes and Metadata (JSON):**

{
  "owner_class": "visual_script.cgf_blocks.VScriptStruct"
}

### visual_script.cgf_blocks.VScriptStruct.vs_aspects

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (cls)

**Attributes and Metadata (JSON):**

{
  "owner_class": "visual_script.cgf_blocks.VScriptStruct"
}

### visual_script.cgf_blocks.VScriptStruct.vs_module

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (cls)

**Attributes and Metadata (JSON):**

{
  "owner_class": "visual_script.cgf_blocks.VScriptStruct"
}

### visual_script.cgf_blocks.VScriptStruct.vs_name

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (cls)

**Attributes and Metadata (JSON):**

{
  "owner_class": "visual_script.cgf_blocks.VScriptStruct"
}

### visual_script.cgf_blocks.VScriptStructField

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

### visual_script.cgf_blocks.arrayOf

- Type: function
- Evidence Levels: CONFIRMED
- Signature: (slotType)

**Attributes and Metadata (JSON):**

{
  "callable": true
}

### visual_script.cgf_blocks.getVehicleFilters

- Type: function
- Evidence Levels: CONFIRMED
- Signature: ()

**Attributes and Metadata (JSON):**

{
  "callable": true
}

**Additional Topics:** Vehicles

## Relationships

- visual_script.cgf_blocks.VScriptStructField - **INHERITS** -> __builtin__.object (Runtime class __bases__)
- visual_script.cgf_blocks.VScriptStruct - **INHERITS** -> __builtin__.object (Runtime class __bases__)
- visual_script.cgf_blocks.VScriptStruct - **DECLARES_METHOD** -> visual_script.cgf_blocks.VScriptStruct.vs_name (Runtime class dictionary)
- visual_script.cgf_blocks.VScriptStruct - **DECLARES_METHOD** -> visual_script.cgf_blocks.VScriptStruct.slotType (Runtime class dictionary)
- visual_script.cgf_blocks.VScriptStruct - **DECLARES_METHOD** -> visual_script.cgf_blocks.VScriptStruct.vs_aspects (Runtime class dictionary)
- visual_script.cgf_blocks.VScriptStruct - **DECLARES_METHOD** -> visual_script.cgf_blocks.VScriptStruct.vs_module (Runtime class dictionary)
- visual_script.cgf_blocks.PrefabsToVehFilter - **INHERITS** -> visual_script.type.VScriptStruct (Runtime class __bases__)
- visual_script.cgf_blocks.PrefabsToVehFilter - **DECLARES_METHOD** -> visual_script.cgf_blocks.PrefabsToVehFilter.vs_aspects (Runtime class dictionary)
- visual_script.cgf_blocks.CGFMeta - **INHERITS** -> visual_script.block.Meta (Runtime class __bases__)
- visual_script.cgf_blocks.CGFMeta - **DECLARES_METHOD** -> visual_script.cgf_blocks.CGFMeta.blockCategory (Runtime class dictionary)
- visual_script.cgf_blocks.CGFMeta - **DECLARES_METHOD** -> visual_script.cgf_blocks.CGFMeta.blockColor (Runtime class dictionary)
- visual_script.cgf_blocks.CGFMeta - **DECLARES_METHOD** -> visual_script.cgf_blocks.CGFMeta.blockAspects (Runtime class dictionary)
- visual_script.cgf_blocks.CGFMeta - **DECLARES_METHOD** -> visual_script.cgf_blocks.CGFMeta.blockIcon (Runtime class dictionary)
- visual_script.cgf_blocks.GetPrefabsByVehicleFilter - **INHERITS** -> visual_script.block.Block (Runtime class __bases__)
- visual_script.cgf_blocks.GetPrefabsByVehicleFilter - **INHERITS** -> visual_script.cgf_blocks.CGFMeta (Runtime class __bases__)
- visual_script.cgf_blocks.GetPrefabsByVehicleFilter - **DECLARES_METHOD** -> visual_script.cgf_blocks.GetPrefabsByVehicleFilter.blockAspects (Runtime class dictionary)
- visual_script.cgf_blocks.GetPrefabsByVehicleFilter - **DECLARES_METHOD** -> visual_script.cgf_blocks.GetPrefabsByVehicleFilter._execute (Runtime class dictionary)
- visual_script.cgf_blocks.GetPrefabsByVehicleFilter - **DECLARES_METHOD** -> visual_script.cgf_blocks.GetPrefabsByVehicleFilter.validate (Runtime class dictionary)
- visual_script.cgf_blocks - **IMPORTS** -> weakref (Runtime module namespace reference)
- visual_script.cgf_blocks.GameObjectWrapper - **INHERITS** -> __builtin__.object (Runtime class __bases__)
- visual_script.cgf_blocks.SLOT_TYPE - **INHERITS** -> __builtin__.object (Runtime class __bases__)
- visual_script.cgf_blocks.Meta - **INHERITS** -> __builtin__.object (Runtime class __bases__)
- visual_script.cgf_blocks.Meta - **DECLARES_METHOD** -> visual_script.cgf_blocks.Meta.blockCategory (Runtime class dictionary)
- visual_script.cgf_blocks.Meta - **DECLARES_METHOD** -> visual_script.cgf_blocks.Meta.blockName (Runtime class dictionary)
- visual_script.cgf_blocks.Meta - **DECLARES_METHOD** -> visual_script.cgf_blocks.Meta.blockIcon (Runtime class dictionary)
- visual_script.cgf_blocks.Meta - **DECLARES_METHOD** -> visual_script.cgf_blocks.Meta.blockAspects (Runtime class dictionary)
- visual_script.cgf_blocks.Meta - **DECLARES_METHOD** -> visual_script.cgf_blocks.Meta.mode (Runtime class dictionary)
- visual_script.cgf_blocks.Meta - **DECLARES_METHOD** -> visual_script.cgf_blocks.Meta.blockColor (Runtime class dictionary)
- visual_script.cgf_blocks.Meta - **DECLARES_METHOD** -> visual_script.cgf_blocks.Meta.blockModule (Runtime class dictionary)
- visual_script.cgf_blocks.Meta - **DECLARES_METHOD** -> visual_script.cgf_blocks.Meta.initParams (Runtime class dictionary)
- visual_script.cgf_blocks.ASPECT - **INHERITS** -> __builtin__.object (Runtime class __bases__)
- visual_script.cgf_blocks - **IMPORTS** -> typing (Runtime module namespace reference)
- visual_script.cgf_blocks.Block - **INHERITS** -> visual_script.block.Meta (Runtime class __bases__)
- visual_script.cgf_blocks.Block - **DECLARES_METHOD** -> visual_script.cgf_blocks.Block._getInitParams (Runtime class dictionary)
- visual_script.cgf_blocks.Block - **DECLARES_METHOD** -> visual_script.cgf_blocks.Block.isOnStartScriptCallRequired (Runtime class dictionary)
- visual_script.cgf_blocks.Block - **DECLARES_METHOD** -> visual_script.cgf_blocks.Block.onStartScript (Runtime class dictionary)
- visual_script.cgf_blocks.Block - **DECLARES_METHOD** -> visual_script.cgf_blocks.Block.blockId (Runtime class dictionary)
- visual_script.cgf_blocks.Block - **DECLARES_METHOD** -> visual_script.cgf_blocks.Block._makeEventInputSlot (Runtime class dictionary)
- visual_script.cgf_blocks.Block - **DECLARES_METHOD** -> visual_script.cgf_blocks.Block.validateAllRequired (Runtime class dictionary)
- visual_script.cgf_blocks.Block - **DECLARES_METHOD** -> visual_script.cgf_blocks.Block.isOnFinishScriptCallRequired (Runtime class dictionary)
- visual_script.cgf_blocks.Block - **DECLARES_METHOD** -> visual_script.cgf_blocks.Block.validate (Runtime class dictionary)
- visual_script.cgf_blocks.Block - **DECLARES_METHOD** -> visual_script.cgf_blocks.Block._writeLog (Runtime class dictionary)
- visual_script.cgf_blocks.Block - **DECLARES_METHOD** -> visual_script.cgf_blocks.Block._makeEventOutputSlot (Runtime class dictionary)
- visual_script.cgf_blocks.Block - **DECLARES_METHOD** -> visual_script.cgf_blocks.Block.planName (Runtime class dictionary)
- visual_script.cgf_blocks.Block - **DECLARES_METHOD** -> visual_script.cgf_blocks.Block._makeDataOutputSlot (Runtime class dictionary)
- visual_script.cgf_blocks.Block - **DECLARES_METHOD** -> visual_script.cgf_blocks.Block._getSlots (Runtime class dictionary)
- visual_script.cgf_blocks.Block - **DECLARES_METHOD** -> visual_script.cgf_blocks.Block._makeDataInputSlot (Runtime class dictionary)
- visual_script.cgf_blocks.Block - **DECLARES_METHOD** -> visual_script.cgf_blocks.Block.onFinishScript (Runtime class dictionary)
- visual_script.cgf_blocks.Block - **DECLARES_METHOD** -> visual_script.cgf_blocks.Block.captionText (Runtime class dictionary)
- visual_script.cgf_blocks.GetEntityGameObject - **INHERITS** -> visual_script.block.Block (Runtime class __bases__)
- visual_script.cgf_blocks.GetEntityGameObject - **INHERITS** -> visual_script.cgf_blocks.CGFMeta (Runtime class __bases__)
- visual_script.cgf_blocks.GetEntityGameObject - **DECLARES_METHOD** -> visual_script.cgf_blocks.GetEntityGameObject._exec (Runtime class dictionary)