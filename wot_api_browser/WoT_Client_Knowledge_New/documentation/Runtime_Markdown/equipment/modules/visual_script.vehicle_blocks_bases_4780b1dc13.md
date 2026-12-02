# visual_script.vehicle_blocks_bases

- **Source:** REPL
- **Source Status:** CONFIRMED
- **Topic:** Equipment and Consumables
- **Identifier:** REPL://module/visual_script.vehicle_blocks_bases
- **Objects:** 48
- **Updated:** 2026-12-02 11:23:35

## Objects

### visual_script.vehicle_blocks_bases

- Type: module
- Evidence Levels: CONFIRMED

**Representation:**

scripts/common/visual_script/vehicle_blocks_bases.pyc

**Attributes and Metadata (JSON):**

{
  "attribute_count": 23, 
  "attribute_names": [
    "Block", 
    "GetTankOptDevicesHPModBase", 
    "GunTypeInfoBase", 
    "IsInHangarBase", 
    "NoCrewCriticalBase", 
    "NoDeviceCriticalBase", 
    "NoInnerDeviceDamagedBase", 
    "OptionalDevicesBase", 
    "SLOT_TYPE", 
    "VehicleClassBase", 
    "VehicleClipFullAndReadyBase", 
    "VehicleCooldownEquipmentBase", 
    "VehicleForwardSpeedBase", 
    "VehicleMeta", 
    "VehicleRadioDistanceBase", 
    "absolute_import", 
    "arrayOf"
  ]
}

**Additional Topics:** Vehicles

### visual_script.vehicle_blocks_bases.Block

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

### visual_script.vehicle_blocks_bases.Block._getInitParams

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "visual_script.vehicle_blocks_bases.Block"
}

**Additional Topics:** Vehicles

### visual_script.vehicle_blocks_bases.Block._getSlots

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "visual_script.vehicle_blocks_bases.Block"
}

**Additional Topics:** Vehicles

### visual_script.vehicle_blocks_bases.Block._makeDataInputSlot

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "visual_script.vehicle_blocks_bases.Block"
}

**Additional Topics:** Controls and Input, Vehicles

### visual_script.vehicle_blocks_bases.Block._makeDataOutputSlot

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, name, slotType, fun)

**Attributes and Metadata (JSON):**

{
  "owner_class": "visual_script.vehicle_blocks_bases.Block"
}

**Additional Topics:** Vehicles

### visual_script.vehicle_blocks_bases.Block._makeEventInputSlot

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, name, fun)

**Attributes and Metadata (JSON):**

{
  "owner_class": "visual_script.vehicle_blocks_bases.Block"
}

**Additional Topics:** Events and Handlers, Controls and Input, Vehicles

### visual_script.vehicle_blocks_bases.Block._makeEventOutputSlot

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, name)

**Attributes and Metadata (JSON):**

{
  "owner_class": "visual_script.vehicle_blocks_bases.Block"
}

**Additional Topics:** Events and Handlers, Vehicles

### visual_script.vehicle_blocks_bases.Block._writeLog

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, msg)

**Attributes and Metadata (JSON):**

{
  "owner_class": "visual_script.vehicle_blocks_bases.Block"
}

**Additional Topics:** Vehicles

### visual_script.vehicle_blocks_bases.Block.blockId

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "visual_script.vehicle_blocks_bases.Block"
}

**Additional Topics:** Vehicles

### visual_script.vehicle_blocks_bases.Block.captionText

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "visual_script.vehicle_blocks_bases.Block"
}

**Additional Topics:** Localization and Text, Vehicles

### visual_script.vehicle_blocks_bases.Block.isOnFinishScriptCallRequired

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (cls)

**Attributes and Metadata (JSON):**

{
  "owner_class": "visual_script.vehicle_blocks_bases.Block"
}

**Additional Topics:** Client-Server Communication, Vehicles

### visual_script.vehicle_blocks_bases.Block.isOnStartScriptCallRequired

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (cls)

**Attributes and Metadata (JSON):**

{
  "owner_class": "visual_script.vehicle_blocks_bases.Block"
}

**Additional Topics:** Client-Server Communication, Vehicles

### visual_script.vehicle_blocks_bases.Block.onFinishScript

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "visual_script.vehicle_blocks_bases.Block"
}

**Additional Topics:** Vehicles

### visual_script.vehicle_blocks_bases.Block.onStartScript

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "visual_script.vehicle_blocks_bases.Block"
}

**Additional Topics:** Vehicles

### visual_script.vehicle_blocks_bases.Block.planName

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "visual_script.vehicle_blocks_bases.Block"
}

**Additional Topics:** Vehicles

### visual_script.vehicle_blocks_bases.Block.validate

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "visual_script.vehicle_blocks_bases.Block"
}

**Additional Topics:** Security and Validation, Vehicles

### visual_script.vehicle_blocks_bases.Block.validateAllRequired

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "visual_script.vehicle_blocks_bases.Block"
}

**Additional Topics:** Security and Validation, Vehicles

### visual_script.vehicle_blocks_bases.GetTankOptDevicesHPModBase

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
    "visual_script.vehicle_blocks.VehicleMeta"
  ]
}

**Additional Topics:** Vehicles

### visual_script.vehicle_blocks_bases.GetTankOptDevicesHPModBase._execute

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "visual_script.vehicle_blocks_bases.GetTankOptDevicesHPModBase"
}

**Additional Topics:** Vehicles

### visual_script.vehicle_blocks_bases.GunTypeInfoBase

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
    "visual_script.vehicle_blocks.VehicleMeta"
  ]
}

**Additional Topics:** Vehicles

### visual_script.vehicle_blocks_bases.GunTypeInfoBase._execute

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "visual_script.vehicle_blocks_bases.GunTypeInfoBase"
}

**Additional Topics:** Vehicles

### visual_script.vehicle_blocks_bases.IsInHangarBase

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

**Additional Topics:** Hangar and Garage, Vehicles

### visual_script.vehicle_blocks_bases.IsInHangarBase._execute

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "visual_script.vehicle_blocks_bases.IsInHangarBase"
}

**Additional Topics:** Hangar and Garage, Vehicles

### visual_script.vehicle_blocks_bases.NoCrewCriticalBase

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
    "visual_script.vehicle_blocks.VehicleMeta"
  ]
}

**Additional Topics:** Crew and Skills, Damage and Destruction, Vehicles

### visual_script.vehicle_blocks_bases.NoCrewCriticalBase._execute

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "visual_script.vehicle_blocks_bases.NoCrewCriticalBase"
}

**Additional Topics:** Crew and Skills, Damage and Destruction, Vehicles

### visual_script.vehicle_blocks_bases.NoDeviceCriticalBase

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
    "visual_script.vehicle_blocks.VehicleMeta"
  ]
}

**Additional Topics:** Damage and Destruction, Vehicles, XML and Game Configuration

### visual_script.vehicle_blocks_bases.NoDeviceCriticalBase._execute

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "visual_script.vehicle_blocks_bases.NoDeviceCriticalBase"
}

**Additional Topics:** Damage and Destruction, Vehicles, XML and Game Configuration

### visual_script.vehicle_blocks_bases.NoInnerDeviceDamagedBase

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
    "visual_script.vehicle_blocks.VehicleMeta"
  ]
}

**Additional Topics:** Damage and Destruction, Vehicles

### visual_script.vehicle_blocks_bases.NoInnerDeviceDamagedBase._execute

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "visual_script.vehicle_blocks_bases.NoInnerDeviceDamagedBase"
}

**Additional Topics:** Damage and Destruction, Vehicles

### visual_script.vehicle_blocks_bases.OptionalDevicesBase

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
    "visual_script.vehicle_blocks.VehicleMeta"
  ]
}

### visual_script.vehicle_blocks_bases.OptionalDevicesBase._execute

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "visual_script.vehicle_blocks_bases.OptionalDevicesBase"
}

### visual_script.vehicle_blocks_bases.SLOT_TYPE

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

### visual_script.vehicle_blocks_bases.VehicleClassBase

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
    "visual_script.vehicle_blocks.VehicleMeta"
  ]
}

**Additional Topics:** Vehicles

### visual_script.vehicle_blocks_bases.VehicleClassBase._execute

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "visual_script.vehicle_blocks_bases.VehicleClassBase"
}

**Additional Topics:** Vehicles

### visual_script.vehicle_blocks_bases.VehicleClipFullAndReadyBase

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

**Additional Topics:** Vehicles

### visual_script.vehicle_blocks_bases.VehicleClipFullAndReadyBase._execute

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "visual_script.vehicle_blocks_bases.VehicleClipFullAndReadyBase"
}

**Additional Topics:** Vehicles

### visual_script.vehicle_blocks_bases.VehicleCooldownEquipmentBase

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

**Additional Topics:** Vehicles

### visual_script.vehicle_blocks_bases.VehicleCooldownEquipmentBase._execute

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "visual_script.vehicle_blocks_bases.VehicleCooldownEquipmentBase"
}

**Additional Topics:** Vehicles

### visual_script.vehicle_blocks_bases.VehicleForwardSpeedBase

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
    "visual_script.vehicle_blocks.VehicleMeta"
  ]
}

**Additional Topics:** Vehicles, Vehicle Physics and Movement

### visual_script.vehicle_blocks_bases.VehicleForwardSpeedBase._execute

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "visual_script.vehicle_blocks_bases.VehicleForwardSpeedBase"
}

**Additional Topics:** Vehicles, Vehicle Physics and Movement

### visual_script.vehicle_blocks_bases.VehicleMeta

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

### visual_script.vehicle_blocks_bases.VehicleMeta.blockCategory

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (cls)

**Attributes and Metadata (JSON):**

{
  "owner_class": "visual_script.vehicle_blocks_bases.VehicleMeta"
}

**Additional Topics:** Vehicles

### visual_script.vehicle_blocks_bases.VehicleMeta.blockColor

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (cls)

**Attributes and Metadata (JSON):**

{
  "owner_class": "visual_script.vehicle_blocks_bases.VehicleMeta"
}

**Additional Topics:** Vehicles

### visual_script.vehicle_blocks_bases.VehicleMeta.blockIcon

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (cls)

**Attributes and Metadata (JSON):**

{
  "owner_class": "visual_script.vehicle_blocks_bases.VehicleMeta"
}

**Additional Topics:** Vehicles

### visual_script.vehicle_blocks_bases.VehicleRadioDistanceBase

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

**Additional Topics:** Vehicles

### visual_script.vehicle_blocks_bases.VehicleRadioDistanceBase._execute

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "visual_script.vehicle_blocks_bases.VehicleRadioDistanceBase"
}

**Additional Topics:** Vehicles

### visual_script.vehicle_blocks_bases.arrayOf

- Type: function
- Evidence Levels: CONFIRMED
- Signature: (slotType)

**Attributes and Metadata (JSON):**

{
  "callable": true
}

**Additional Topics:** Vehicles

## Relationships

- visual_script.vehicle_blocks_bases.VehicleClipFullAndReadyBase - **INHERITS** -> visual_script.block.Block (Runtime class __bases__)
- visual_script.vehicle_blocks_bases.VehicleClipFullAndReadyBase - **DECLARES_METHOD** -> visual_script.vehicle_blocks_bases.VehicleClipFullAndReadyBase._execute (Runtime class dictionary)
- visual_script.vehicle_blocks_bases.VehicleClassBase - **INHERITS** -> visual_script.block.Block (Runtime class __bases__)
- visual_script.vehicle_blocks_bases.VehicleClassBase - **INHERITS** -> visual_script.vehicle_blocks.VehicleMeta (Runtime class __bases__)
- visual_script.vehicle_blocks_bases.VehicleClassBase - **DECLARES_METHOD** -> visual_script.vehicle_blocks_bases.VehicleClassBase._execute (Runtime class dictionary)
- visual_script.vehicle_blocks_bases.OptionalDevicesBase - **INHERITS** -> visual_script.block.Block (Runtime class __bases__)
- visual_script.vehicle_blocks_bases.OptionalDevicesBase - **INHERITS** -> visual_script.vehicle_blocks.VehicleMeta (Runtime class __bases__)
- visual_script.vehicle_blocks_bases.OptionalDevicesBase - **DECLARES_METHOD** -> visual_script.vehicle_blocks_bases.OptionalDevicesBase._execute (Runtime class dictionary)
- visual_script.vehicle_blocks_bases.GetTankOptDevicesHPModBase - **INHERITS** -> visual_script.block.Block (Runtime class __bases__)
- visual_script.vehicle_blocks_bases.GetTankOptDevicesHPModBase - **INHERITS** -> visual_script.vehicle_blocks.VehicleMeta (Runtime class __bases__)
- visual_script.vehicle_blocks_bases.GetTankOptDevicesHPModBase - **DECLARES_METHOD** -> visual_script.vehicle_blocks_bases.GetTankOptDevicesHPModBase._execute (Runtime class dictionary)
- visual_script.vehicle_blocks_bases.VehicleForwardSpeedBase - **INHERITS** -> visual_script.block.Block (Runtime class __bases__)
- visual_script.vehicle_blocks_bases.VehicleForwardSpeedBase - **INHERITS** -> visual_script.vehicle_blocks.VehicleMeta (Runtime class __bases__)
- visual_script.vehicle_blocks_bases.VehicleForwardSpeedBase - **DECLARES_METHOD** -> visual_script.vehicle_blocks_bases.VehicleForwardSpeedBase._execute (Runtime class dictionary)
- visual_script.vehicle_blocks_bases.VehicleMeta - **INHERITS** -> visual_script.block.Meta (Runtime class __bases__)
- visual_script.vehicle_blocks_bases.VehicleMeta - **DECLARES_METHOD** -> visual_script.vehicle_blocks_bases.VehicleMeta.blockCategory (Runtime class dictionary)
- visual_script.vehicle_blocks_bases.VehicleMeta - **DECLARES_METHOD** -> visual_script.vehicle_blocks_bases.VehicleMeta.blockColor (Runtime class dictionary)
- visual_script.vehicle_blocks_bases.VehicleMeta - **DECLARES_METHOD** -> visual_script.vehicle_blocks_bases.VehicleMeta.blockIcon (Runtime class dictionary)
- visual_script.vehicle_blocks_bases.VehicleRadioDistanceBase - **INHERITS** -> visual_script.block.Block (Runtime class __bases__)
- visual_script.vehicle_blocks_bases.VehicleRadioDistanceBase - **DECLARES_METHOD** -> visual_script.vehicle_blocks_bases.VehicleRadioDistanceBase._execute (Runtime class dictionary)
- visual_script.vehicle_blocks_bases.NoInnerDeviceDamagedBase - **INHERITS** -> visual_script.block.Block (Runtime class __bases__)
- visual_script.vehicle_blocks_bases.NoInnerDeviceDamagedBase - **INHERITS** -> visual_script.vehicle_blocks.VehicleMeta (Runtime class __bases__)
- visual_script.vehicle_blocks_bases.NoInnerDeviceDamagedBase - **DECLARES_METHOD** -> visual_script.vehicle_blocks_bases.NoInnerDeviceDamagedBase._execute (Runtime class dictionary)
- visual_script.vehicle_blocks_bases.SLOT_TYPE - **INHERITS** -> __builtin__.object (Runtime class __bases__)
- visual_script.vehicle_blocks_bases.VehicleCooldownEquipmentBase - **INHERITS** -> visual_script.block.Block (Runtime class __bases__)
- visual_script.vehicle_blocks_bases.VehicleCooldownEquipmentBase - **DECLARES_METHOD** -> visual_script.vehicle_blocks_bases.VehicleCooldownEquipmentBase._execute (Runtime class dictionary)
- visual_script.vehicle_blocks_bases.NoCrewCriticalBase - **INHERITS** -> visual_script.block.Block (Runtime class __bases__)
- visual_script.vehicle_blocks_bases.NoCrewCriticalBase - **INHERITS** -> visual_script.vehicle_blocks.VehicleMeta (Runtime class __bases__)
- visual_script.vehicle_blocks_bases.NoCrewCriticalBase - **DECLARES_METHOD** -> visual_script.vehicle_blocks_bases.NoCrewCriticalBase._execute (Runtime class dictionary)
- visual_script.vehicle_blocks_bases.GunTypeInfoBase - **INHERITS** -> visual_script.block.Block (Runtime class __bases__)
- visual_script.vehicle_blocks_bases.GunTypeInfoBase - **INHERITS** -> visual_script.vehicle_blocks.VehicleMeta (Runtime class __bases__)
- visual_script.vehicle_blocks_bases.GunTypeInfoBase - **DECLARES_METHOD** -> visual_script.vehicle_blocks_bases.GunTypeInfoBase._execute (Runtime class dictionary)
- visual_script.vehicle_blocks_bases.NoDeviceCriticalBase - **INHERITS** -> visual_script.block.Block (Runtime class __bases__)
- visual_script.vehicle_blocks_bases.NoDeviceCriticalBase - **INHERITS** -> visual_script.vehicle_blocks.VehicleMeta (Runtime class __bases__)
- visual_script.vehicle_blocks_bases.NoDeviceCriticalBase - **DECLARES_METHOD** -> visual_script.vehicle_blocks_bases.NoDeviceCriticalBase._execute (Runtime class dictionary)
- visual_script.vehicle_blocks_bases.Block - **INHERITS** -> visual_script.block.Meta (Runtime class __bases__)
- visual_script.vehicle_blocks_bases.Block - **DECLARES_METHOD** -> visual_script.vehicle_blocks_bases.Block._getInitParams (Runtime class dictionary)
- visual_script.vehicle_blocks_bases.Block - **DECLARES_METHOD** -> visual_script.vehicle_blocks_bases.Block.isOnStartScriptCallRequired (Runtime class dictionary)
- visual_script.vehicle_blocks_bases.Block - **DECLARES_METHOD** -> visual_script.vehicle_blocks_bases.Block.onStartScript (Runtime class dictionary)
- visual_script.vehicle_blocks_bases.Block - **DECLARES_METHOD** -> visual_script.vehicle_blocks_bases.Block.blockId (Runtime class dictionary)
- visual_script.vehicle_blocks_bases.Block - **DECLARES_METHOD** -> visual_script.vehicle_blocks_bases.Block._makeEventInputSlot (Runtime class dictionary)
- visual_script.vehicle_blocks_bases.Block - **DECLARES_METHOD** -> visual_script.vehicle_blocks_bases.Block.validateAllRequired (Runtime class dictionary)
- visual_script.vehicle_blocks_bases.Block - **DECLARES_METHOD** -> visual_script.vehicle_blocks_bases.Block.isOnFinishScriptCallRequired (Runtime class dictionary)
- visual_script.vehicle_blocks_bases.Block - **DECLARES_METHOD** -> visual_script.vehicle_blocks_bases.Block.validate (Runtime class dictionary)
- visual_script.vehicle_blocks_bases.Block - **DECLARES_METHOD** -> visual_script.vehicle_blocks_bases.Block._writeLog (Runtime class dictionary)
- visual_script.vehicle_blocks_bases.Block - **DECLARES_METHOD** -> visual_script.vehicle_blocks_bases.Block._makeEventOutputSlot (Runtime class dictionary)
- visual_script.vehicle_blocks_bases.Block - **DECLARES_METHOD** -> visual_script.vehicle_blocks_bases.Block.planName (Runtime class dictionary)
- visual_script.vehicle_blocks_bases.Block - **DECLARES_METHOD** -> visual_script.vehicle_blocks_bases.Block._makeDataOutputSlot (Runtime class dictionary)
- visual_script.vehicle_blocks_bases.Block - **DECLARES_METHOD** -> visual_script.vehicle_blocks_bases.Block._getSlots (Runtime class dictionary)
- visual_script.vehicle_blocks_bases.Block - **DECLARES_METHOD** -> visual_script.vehicle_blocks_bases.Block._makeDataInputSlot (Runtime class dictionary)
- visual_script.vehicle_blocks_bases.Block - **DECLARES_METHOD** -> visual_script.vehicle_blocks_bases.Block.onFinishScript (Runtime class dictionary)
- visual_script.vehicle_blocks_bases.Block - **DECLARES_METHOD** -> visual_script.vehicle_blocks_bases.Block.captionText (Runtime class dictionary)
- visual_script.vehicle_blocks_bases.IsInHangarBase - **INHERITS** -> visual_script.block.Block (Runtime class __bases__)
- visual_script.vehicle_blocks_bases.IsInHangarBase - **DECLARES_METHOD** -> visual_script.vehicle_blocks_bases.IsInHangarBase._execute (Runtime class dictionary)