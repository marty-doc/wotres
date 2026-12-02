# visual_script.vehicle_blocks

- **Source:** REPL
- **Source Status:** CONFIRMED
- **Topic:** Equipment and Consumables
- **Identifier:** REPL://module/visual_script.vehicle_blocks
- **Objects:** 52
- **Updated:** 2026-12-02 11:23:34

## Objects

### visual_script.vehicle_blocks

- Type: module
- Evidence Levels: CONFIRMED

**Representation:**

scripts/common/visual_script/vehicle_blocks.pyc

**Attributes and Metadata (JSON):**

{
  "attribute_count": 23, 
  "attribute_names": [
    "ASPECT", 
    "Block", 
    "EDITOR_TYPE", 
    "GetVehicleFilterName", 
    "GetVehicleId", 
    "GetVehicleOutfitId", 
    "GetVehicleOutfitLevel", 
    "InitParam", 
    "Meta", 
    "NULL_ENTITY_ID", 
    "SLOT_TYPE", 
    "VehicleEventsMeta", 
    "VehicleMeta", 
    "absolute_import", 
    "errorVScript", 
    "getVehicleFilters", 
    "typing"
  ]
}

**Additional Topics:** Vehicles

### visual_script.vehicle_blocks.ASPECT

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

**Additional Topics:** Vehicles

### visual_script.vehicle_blocks.Block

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

**Additional Topics:** Vehicles

### visual_script.vehicle_blocks.Block._getInitParams

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "visual_script.vehicle_blocks.Block"
}

**Additional Topics:** Vehicles

### visual_script.vehicle_blocks.Block._getSlots

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "visual_script.vehicle_blocks.Block"
}

**Additional Topics:** Vehicles

### visual_script.vehicle_blocks.Block._makeDataInputSlot

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "visual_script.vehicle_blocks.Block"
}

**Additional Topics:** Controls and Input, Vehicles

### visual_script.vehicle_blocks.Block._makeDataOutputSlot

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, name, slotType, fun)

**Attributes and Metadata (JSON):**

{
  "owner_class": "visual_script.vehicle_blocks.Block"
}

**Additional Topics:** Vehicles

### visual_script.vehicle_blocks.Block._makeEventInputSlot

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, name, fun)

**Attributes and Metadata (JSON):**

{
  "owner_class": "visual_script.vehicle_blocks.Block"
}

**Additional Topics:** Events and Handlers, Controls and Input, Vehicles

### visual_script.vehicle_blocks.Block._makeEventOutputSlot

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, name)

**Attributes and Metadata (JSON):**

{
  "owner_class": "visual_script.vehicle_blocks.Block"
}

**Additional Topics:** Events and Handlers, Vehicles

### visual_script.vehicle_blocks.Block._writeLog

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, msg)

**Attributes and Metadata (JSON):**

{
  "owner_class": "visual_script.vehicle_blocks.Block"
}

**Additional Topics:** Vehicles

### visual_script.vehicle_blocks.Block.blockId

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "visual_script.vehicle_blocks.Block"
}

**Additional Topics:** Vehicles

### visual_script.vehicle_blocks.Block.captionText

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "visual_script.vehicle_blocks.Block"
}

**Additional Topics:** Localization and Text, Vehicles

### visual_script.vehicle_blocks.Block.isOnFinishScriptCallRequired

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (cls)

**Attributes and Metadata (JSON):**

{
  "owner_class": "visual_script.vehicle_blocks.Block"
}

**Additional Topics:** Client-Server Communication, Vehicles

### visual_script.vehicle_blocks.Block.isOnStartScriptCallRequired

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (cls)

**Attributes and Metadata (JSON):**

{
  "owner_class": "visual_script.vehicle_blocks.Block"
}

**Additional Topics:** Client-Server Communication, Vehicles

### visual_script.vehicle_blocks.Block.onFinishScript

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "visual_script.vehicle_blocks.Block"
}

**Additional Topics:** Vehicles

### visual_script.vehicle_blocks.Block.onStartScript

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "visual_script.vehicle_blocks.Block"
}

**Additional Topics:** Vehicles

### visual_script.vehicle_blocks.Block.planName

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "visual_script.vehicle_blocks.Block"
}

**Additional Topics:** Vehicles

### visual_script.vehicle_blocks.Block.validate

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "visual_script.vehicle_blocks.Block"
}

**Additional Topics:** Security and Validation, Vehicles

### visual_script.vehicle_blocks.Block.validateAllRequired

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "visual_script.vehicle_blocks.Block"
}

**Additional Topics:** Security and Validation, Vehicles

### visual_script.vehicle_blocks.EDITOR_TYPE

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

**Additional Topics:** Vehicles

### visual_script.vehicle_blocks.GetVehicleFilterName

- Type: class
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "attribute_count": 6, 
  "attribute_names": [
    "blockAspects", 
    "captionText", 
    "initParams"
  ], 
  "bases": [
    "visual_script.block.Block", 
    "visual_script.vehicle_blocks.VehicleMeta"
  ]
}

**Additional Topics:** Vehicles

### visual_script.vehicle_blocks.GetVehicleFilterName.blockAspects

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (cls)

**Attributes and Metadata (JSON):**

{
  "owner_class": "visual_script.vehicle_blocks.GetVehicleFilterName"
}

**Additional Topics:** Vehicles

### visual_script.vehicle_blocks.GetVehicleFilterName.captionText

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "visual_script.vehicle_blocks.GetVehicleFilterName"
}

**Additional Topics:** Localization and Text, Vehicles

### visual_script.vehicle_blocks.GetVehicleFilterName.initParams

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (cls)

**Attributes and Metadata (JSON):**

{
  "owner_class": "visual_script.vehicle_blocks.GetVehicleFilterName"
}

**Additional Topics:** Vehicles

### visual_script.vehicle_blocks.GetVehicleId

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
    "visual_script.vehicle_blocks.VehicleMeta"
  ]
}

**Additional Topics:** Vehicles

### visual_script.vehicle_blocks.GetVehicleId._exec

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "visual_script.vehicle_blocks.GetVehicleId"
}

**Additional Topics:** Vehicles

### visual_script.vehicle_blocks.GetVehicleOutfitId

- Type: class
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "attribute_count": 4, 
  "attribute_names": [
    "_getData"
  ], 
  "bases": [
    "visual_script.block.Block", 
    "visual_script.vehicle_blocks.VehicleMeta"
  ]
}

**Additional Topics:** Vehicles

### visual_script.vehicle_blocks.GetVehicleOutfitId._getData

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, *args, **kwargs)

**Attributes and Metadata (JSON):**

{
  "owner_class": "visual_script.vehicle_blocks.GetVehicleOutfitId"
}

**Additional Topics:** Vehicles

### visual_script.vehicle_blocks.GetVehicleOutfitLevel

- Type: class
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "attribute_count": 4, 
  "attribute_names": [
    "_getLevel"
  ], 
  "bases": [
    "visual_script.block.Block", 
    "visual_script.vehicle_blocks.VehicleMeta"
  ]
}

**Additional Topics:** Vehicles

### visual_script.vehicle_blocks.GetVehicleOutfitLevel._getLevel

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "visual_script.vehicle_blocks.GetVehicleOutfitLevel"
}

**Additional Topics:** Vehicles

### visual_script.vehicle_blocks.InitParam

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

**Additional Topics:** Vehicles

### visual_script.vehicle_blocks.Meta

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

**Additional Topics:** Vehicles

### visual_script.vehicle_blocks.Meta.blockAspects

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (cls)

**Attributes and Metadata (JSON):**

{
  "owner_class": "visual_script.vehicle_blocks.Meta"
}

**Additional Topics:** Vehicles

### visual_script.vehicle_blocks.Meta.blockCategory

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (cls)

**Attributes and Metadata (JSON):**

{
  "owner_class": "visual_script.vehicle_blocks.Meta"
}

**Additional Topics:** Vehicles

### visual_script.vehicle_blocks.Meta.blockColor

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (cls)

**Attributes and Metadata (JSON):**

{
  "owner_class": "visual_script.vehicle_blocks.Meta"
}

**Additional Topics:** Vehicles

### visual_script.vehicle_blocks.Meta.blockIcon

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (cls)

**Attributes and Metadata (JSON):**

{
  "owner_class": "visual_script.vehicle_blocks.Meta"
}

**Additional Topics:** Vehicles

### visual_script.vehicle_blocks.Meta.blockModule

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (cls)

**Attributes and Metadata (JSON):**

{
  "owner_class": "visual_script.vehicle_blocks.Meta"
}

**Additional Topics:** Vehicles

### visual_script.vehicle_blocks.Meta.blockName

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (cls)

**Attributes and Metadata (JSON):**

{
  "owner_class": "visual_script.vehicle_blocks.Meta"
}

**Additional Topics:** Vehicles

### visual_script.vehicle_blocks.Meta.initParams

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (cls)

**Attributes and Metadata (JSON):**

{
  "owner_class": "visual_script.vehicle_blocks.Meta"
}

**Additional Topics:** Vehicles

### visual_script.vehicle_blocks.Meta.mode

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (cls)

**Attributes and Metadata (JSON):**

{
  "owner_class": "visual_script.vehicle_blocks.Meta"
}

**Additional Topics:** Battle Modes and Scenarios, Vehicles

### visual_script.vehicle_blocks.NULL_ENTITY_ID

- Type: constant
- Evidence Levels: CONFIRMED

**Representation:**

0

**Attributes and Metadata (JSON):**

{
  "value_type": "__builtin__.int"
}

**Additional Topics:** BigWorld Engine, Entities and Components, Vehicles

### visual_script.vehicle_blocks.SLOT_TYPE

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

**Additional Topics:** Vehicles

### visual_script.vehicle_blocks.VehicleEventsMeta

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

**Additional Topics:** Events and Handlers, Vehicles

### visual_script.vehicle_blocks.VehicleEventsMeta.blockCategory

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (cls)

**Attributes and Metadata (JSON):**

{
  "owner_class": "visual_script.vehicle_blocks.VehicleEventsMeta"
}

**Additional Topics:** Events and Handlers, Vehicles

### visual_script.vehicle_blocks.VehicleEventsMeta.blockColor

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (cls)

**Attributes and Metadata (JSON):**

{
  "owner_class": "visual_script.vehicle_blocks.VehicleEventsMeta"
}

**Additional Topics:** Events and Handlers, Vehicles

### visual_script.vehicle_blocks.VehicleEventsMeta.blockIcon

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (cls)

**Attributes and Metadata (JSON):**

{
  "owner_class": "visual_script.vehicle_blocks.VehicleEventsMeta"
}

**Additional Topics:** Events and Handlers, Vehicles

### visual_script.vehicle_blocks.VehicleMeta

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

**Additional Topics:** Vehicles

### visual_script.vehicle_blocks.VehicleMeta.blockCategory

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (cls)

**Attributes and Metadata (JSON):**

{
  "owner_class": "visual_script.vehicle_blocks.VehicleMeta"
}

**Additional Topics:** Vehicles

### visual_script.vehicle_blocks.VehicleMeta.blockColor

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (cls)

**Attributes and Metadata (JSON):**

{
  "owner_class": "visual_script.vehicle_blocks.VehicleMeta"
}

**Additional Topics:** Vehicles

### visual_script.vehicle_blocks.VehicleMeta.blockIcon

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (cls)

**Attributes and Metadata (JSON):**

{
  "owner_class": "visual_script.vehicle_blocks.VehicleMeta"
}

**Additional Topics:** Vehicles

### visual_script.vehicle_blocks.errorVScript

- Type: function
- Evidence Levels: CONFIRMED
- Signature: (owner, msg)

**Attributes and Metadata (JSON):**

{
  "callable": true
}

**Additional Topics:** Vehicles

### visual_script.vehicle_blocks.getVehicleFilters

- Type: function
- Evidence Levels: CONFIRMED
- Signature: ()

**Attributes and Metadata (JSON):**

{
  "callable": true
}

**Additional Topics:** Vehicles

## Relationships

- visual_script.vehicle_blocks.GetVehicleFilterName - **INHERITS** -> visual_script.block.Block (Runtime class __bases__)
- visual_script.vehicle_blocks.GetVehicleFilterName - **INHERITS** -> visual_script.vehicle_blocks.VehicleMeta (Runtime class __bases__)
- visual_script.vehicle_blocks.GetVehicleFilterName - **DECLARES_METHOD** -> visual_script.vehicle_blocks.GetVehicleFilterName.blockAspects (Runtime class dictionary)
- visual_script.vehicle_blocks.GetVehicleFilterName - **DECLARES_METHOD** -> visual_script.vehicle_blocks.GetVehicleFilterName.captionText (Runtime class dictionary)
- visual_script.vehicle_blocks.GetVehicleFilterName - **DECLARES_METHOD** -> visual_script.vehicle_blocks.GetVehicleFilterName.initParams (Runtime class dictionary)
- visual_script.vehicle_blocks.InitParam - **INHERITS** -> __builtin__.object (Runtime class __bases__)
- visual_script.vehicle_blocks.GetVehicleOutfitId - **INHERITS** -> visual_script.block.Block (Runtime class __bases__)
- visual_script.vehicle_blocks.GetVehicleOutfitId - **INHERITS** -> visual_script.vehicle_blocks.VehicleMeta (Runtime class __bases__)
- visual_script.vehicle_blocks.GetVehicleOutfitId - **DECLARES_METHOD** -> visual_script.vehicle_blocks.GetVehicleOutfitId._getData (Runtime class dictionary)
- visual_script.vehicle_blocks.VehicleMeta - **INHERITS** -> visual_script.block.Meta (Runtime class __bases__)
- visual_script.vehicle_blocks.VehicleMeta - **DECLARES_METHOD** -> visual_script.vehicle_blocks.VehicleMeta.blockCategory (Runtime class dictionary)
- visual_script.vehicle_blocks.VehicleMeta - **DECLARES_METHOD** -> visual_script.vehicle_blocks.VehicleMeta.blockColor (Runtime class dictionary)
- visual_script.vehicle_blocks.VehicleMeta - **DECLARES_METHOD** -> visual_script.vehicle_blocks.VehicleMeta.blockIcon (Runtime class dictionary)
- visual_script.vehicle_blocks.SLOT_TYPE - **INHERITS** -> __builtin__.object (Runtime class __bases__)
- visual_script.vehicle_blocks.Meta - **INHERITS** -> __builtin__.object (Runtime class __bases__)
- visual_script.vehicle_blocks.Meta - **DECLARES_METHOD** -> visual_script.vehicle_blocks.Meta.blockCategory (Runtime class dictionary)
- visual_script.vehicle_blocks.Meta - **DECLARES_METHOD** -> visual_script.vehicle_blocks.Meta.blockName (Runtime class dictionary)
- visual_script.vehicle_blocks.Meta - **DECLARES_METHOD** -> visual_script.vehicle_blocks.Meta.blockIcon (Runtime class dictionary)
- visual_script.vehicle_blocks.Meta - **DECLARES_METHOD** -> visual_script.vehicle_blocks.Meta.blockAspects (Runtime class dictionary)
- visual_script.vehicle_blocks.Meta - **DECLARES_METHOD** -> visual_script.vehicle_blocks.Meta.mode (Runtime class dictionary)
- visual_script.vehicle_blocks.Meta - **DECLARES_METHOD** -> visual_script.vehicle_blocks.Meta.blockColor (Runtime class dictionary)
- visual_script.vehicle_blocks.Meta - **DECLARES_METHOD** -> visual_script.vehicle_blocks.Meta.blockModule (Runtime class dictionary)
- visual_script.vehicle_blocks.Meta - **DECLARES_METHOD** -> visual_script.vehicle_blocks.Meta.initParams (Runtime class dictionary)
- visual_script.vehicle_blocks.EDITOR_TYPE - **INHERITS** -> __builtin__.object (Runtime class __bases__)
- visual_script.vehicle_blocks.VehicleEventsMeta - **INHERITS** -> visual_script.block.Meta (Runtime class __bases__)
- visual_script.vehicle_blocks.VehicleEventsMeta - **DECLARES_METHOD** -> visual_script.vehicle_blocks.VehicleEventsMeta.blockCategory (Runtime class dictionary)
- visual_script.vehicle_blocks.VehicleEventsMeta - **DECLARES_METHOD** -> visual_script.vehicle_blocks.VehicleEventsMeta.blockColor (Runtime class dictionary)
- visual_script.vehicle_blocks.VehicleEventsMeta - **DECLARES_METHOD** -> visual_script.vehicle_blocks.VehicleEventsMeta.blockIcon (Runtime class dictionary)
- visual_script.vehicle_blocks.ASPECT - **INHERITS** -> __builtin__.object (Runtime class __bases__)
- visual_script.vehicle_blocks - **IMPORTS** -> typing (Runtime module namespace reference)
- visual_script.vehicle_blocks.GetVehicleOutfitLevel - **INHERITS** -> visual_script.block.Block (Runtime class __bases__)
- visual_script.vehicle_blocks.GetVehicleOutfitLevel - **INHERITS** -> visual_script.vehicle_blocks.VehicleMeta (Runtime class __bases__)
- visual_script.vehicle_blocks.GetVehicleOutfitLevel - **DECLARES_METHOD** -> visual_script.vehicle_blocks.GetVehicleOutfitLevel._getLevel (Runtime class dictionary)
- visual_script.vehicle_blocks.Block - **INHERITS** -> visual_script.block.Meta (Runtime class __bases__)
- visual_script.vehicle_blocks.Block - **DECLARES_METHOD** -> visual_script.vehicle_blocks.Block._getInitParams (Runtime class dictionary)
- visual_script.vehicle_blocks.Block - **DECLARES_METHOD** -> visual_script.vehicle_blocks.Block.isOnStartScriptCallRequired (Runtime class dictionary)
- visual_script.vehicle_blocks.Block - **DECLARES_METHOD** -> visual_script.vehicle_blocks.Block.onStartScript (Runtime class dictionary)
- visual_script.vehicle_blocks.Block - **DECLARES_METHOD** -> visual_script.vehicle_blocks.Block.blockId (Runtime class dictionary)
- visual_script.vehicle_blocks.Block - **DECLARES_METHOD** -> visual_script.vehicle_blocks.Block._makeEventInputSlot (Runtime class dictionary)
- visual_script.vehicle_blocks.Block - **DECLARES_METHOD** -> visual_script.vehicle_blocks.Block.validateAllRequired (Runtime class dictionary)
- visual_script.vehicle_blocks.Block - **DECLARES_METHOD** -> visual_script.vehicle_blocks.Block.isOnFinishScriptCallRequired (Runtime class dictionary)
- visual_script.vehicle_blocks.Block - **DECLARES_METHOD** -> visual_script.vehicle_blocks.Block.validate (Runtime class dictionary)
- visual_script.vehicle_blocks.Block - **DECLARES_METHOD** -> visual_script.vehicle_blocks.Block._writeLog (Runtime class dictionary)
- visual_script.vehicle_blocks.Block - **DECLARES_METHOD** -> visual_script.vehicle_blocks.Block._makeEventOutputSlot (Runtime class dictionary)
- visual_script.vehicle_blocks.Block - **DECLARES_METHOD** -> visual_script.vehicle_blocks.Block.planName (Runtime class dictionary)
- visual_script.vehicle_blocks.Block - **DECLARES_METHOD** -> visual_script.vehicle_blocks.Block._makeDataOutputSlot (Runtime class dictionary)
- visual_script.vehicle_blocks.Block - **DECLARES_METHOD** -> visual_script.vehicle_blocks.Block._getSlots (Runtime class dictionary)
- visual_script.vehicle_blocks.Block - **DECLARES_METHOD** -> visual_script.vehicle_blocks.Block._makeDataInputSlot (Runtime class dictionary)
- visual_script.vehicle_blocks.Block - **DECLARES_METHOD** -> visual_script.vehicle_blocks.Block.onFinishScript (Runtime class dictionary)
- visual_script.vehicle_blocks.Block - **DECLARES_METHOD** -> visual_script.vehicle_blocks.Block.captionText (Runtime class dictionary)
- visual_script.vehicle_blocks.GetVehicleId - **INHERITS** -> visual_script.block.Block (Runtime class __bases__)
- visual_script.vehicle_blocks.GetVehicleId - **INHERITS** -> visual_script.vehicle_blocks.VehicleMeta (Runtime class __bases__)
- visual_script.vehicle_blocks.GetVehicleId - **DECLARES_METHOD** -> visual_script.vehicle_blocks.GetVehicleId._exec (Runtime class dictionary)