# visual_script_client.vehicle_blocks

- **Source:** REPL
- **Source Status:** CONFIRMED
- **Topic:** Equipment and Consumables
- **Identifier:** REPL://module/visual_script_client.vehicle_blocks
- **Objects:** 199
- **Updated:** 2026-12-02 11:23:38

## Objects

### visual_script_client.vehicle_blocks

- Type: module
- Evidence Levels: CONFIRMED

**Representation:**

scripts/client/visual_script_client/vehicle_blocks.pyc

**Attributes and Metadata (JSON):**

{
  "attribute_count": 74, 
  "attribute_names": [
    "ASPECT", 
    "BigWorld", 
    "Block", 
    "DROWN_WARNING_LEVEL", 
    "DrownWarningLevelEnum", 
    "EDITOR_TYPE", 
    "EntitySync", 
    "GameObjectToVehicle", 
    "GetAnyVehicle", 
    "GetNearestAliveVehicle", 
    "GetTankOptDevicesHPMod", 
    "GetTankOptDevicesHPModBase", 
    "GetVehicleDrownLevel", 
    "GetVehicleLabel", 
    "GetVehicleOverturnLevel", 
    "GetVehicleTier", 
    "GunTypeInfo", 
    "GunTypeInfoBase", 
    "IItemsCache", 
    "IS_VS_EDITOR", 
    "InitParam", 
    "IsInHangar", 
    "IsInHangarBase", 
    "IsVehicleBurning", 
    "LOG_DEBUG_DEV", 
    "NoCrewCritical", 
    "NoCrewCriticalBase", 
    "NoInnerDeviceDamaged", 
    "NoInnerDeviceDamagedBase", 
    "OVERTURN_WARNING_LEVEL", 
    "OnAnyVehicleDamaged", 
    "OnAnyVehicleDestroyed", 
    "OnAnyVehicleRespawned", 
    "OnDiscreteShotDone", 
    "OnVehicleCollided", 
    "OnVehicleHit", 
    "OnVehicleShot", 
    "OptionalDevices", 
    "OptionalDevicesBase", 
    "OverturnWarningLevelEnum", 
    "OwnVehicle", 
    "SLOT_TYPE", 
    "TunableEventBlock", 
    "VEHICLE_CLASSES", 
    "VScriptEnum", 
    "VehicleClass", 
    "VehicleClassBase", 
    "VehicleClipFullAndReady", 
    "VehicleClipFullAndReadyBase", 
    "VehicleCooldownEquipment", 
    "VehicleCooldownEquipmentBase", 
    "VehicleForwardSpeed", 
    "VehicleForwardSpeedBase", 
    "VehicleMaxSpeed", 
    "VehicleMeta", 
    "VehicleRadioDistance", 
    "VehicleRadioDistanceBase", 
    "VehicleRespawnComponent", 
    "absolute_import", 
    "buildStrKeysValue", 
    "dependency", 
    "dependencyImporter", 
    "errorVScript", 
    "isPlayerAccount", 
    "isPlayerAvatar", 
    "random", 
    "typing", 
    "weakref"
  ]
}

**Additional Topics:** Client-Server Communication, Vehicles

### visual_script_client.vehicle_blocks.ASPECT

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

**Additional Topics:** Client-Server Communication, Vehicles

### visual_script_client.vehicle_blocks.Block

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

**Additional Topics:** Client-Server Communication, Vehicles

### visual_script_client.vehicle_blocks.Block._getInitParams

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "visual_script_client.vehicle_blocks.Block"
}

**Additional Topics:** Client-Server Communication, Vehicles

### visual_script_client.vehicle_blocks.Block._getSlots

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "visual_script_client.vehicle_blocks.Block"
}

**Additional Topics:** Client-Server Communication, Vehicles

### visual_script_client.vehicle_blocks.Block._makeDataInputSlot

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "visual_script_client.vehicle_blocks.Block"
}

**Additional Topics:** Client-Server Communication, Controls and Input, Vehicles

### visual_script_client.vehicle_blocks.Block._makeDataOutputSlot

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, name, slotType, fun)

**Attributes and Metadata (JSON):**

{
  "owner_class": "visual_script_client.vehicle_blocks.Block"
}

**Additional Topics:** Client-Server Communication, Vehicles

### visual_script_client.vehicle_blocks.Block._makeEventInputSlot

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, name, fun)

**Attributes and Metadata (JSON):**

{
  "owner_class": "visual_script_client.vehicle_blocks.Block"
}

**Additional Topics:** Client-Server Communication, Events and Handlers, Controls and Input, Vehicles

### visual_script_client.vehicle_blocks.Block._makeEventOutputSlot

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, name)

**Attributes and Metadata (JSON):**

{
  "owner_class": "visual_script_client.vehicle_blocks.Block"
}

**Additional Topics:** Client-Server Communication, Events and Handlers, Vehicles

### visual_script_client.vehicle_blocks.Block._writeLog

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, msg)

**Attributes and Metadata (JSON):**

{
  "owner_class": "visual_script_client.vehicle_blocks.Block"
}

**Additional Topics:** Client-Server Communication, Vehicles

### visual_script_client.vehicle_blocks.Block.blockId

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "visual_script_client.vehicle_blocks.Block"
}

**Additional Topics:** Client-Server Communication, Vehicles

### visual_script_client.vehicle_blocks.Block.captionText

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "visual_script_client.vehicle_blocks.Block"
}

**Additional Topics:** Client-Server Communication, Localization and Text, Vehicles

### visual_script_client.vehicle_blocks.Block.isOnFinishScriptCallRequired

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (cls)

**Attributes and Metadata (JSON):**

{
  "owner_class": "visual_script_client.vehicle_blocks.Block"
}

**Additional Topics:** Client-Server Communication, Vehicles

### visual_script_client.vehicle_blocks.Block.isOnStartScriptCallRequired

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (cls)

**Attributes and Metadata (JSON):**

{
  "owner_class": "visual_script_client.vehicle_blocks.Block"
}

**Additional Topics:** Client-Server Communication, Vehicles

### visual_script_client.vehicle_blocks.Block.onFinishScript

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "visual_script_client.vehicle_blocks.Block"
}

**Additional Topics:** Client-Server Communication, Vehicles

### visual_script_client.vehicle_blocks.Block.onStartScript

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "visual_script_client.vehicle_blocks.Block"
}

**Additional Topics:** Client-Server Communication, Vehicles

### visual_script_client.vehicle_blocks.Block.planName

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "visual_script_client.vehicle_blocks.Block"
}

**Additional Topics:** Client-Server Communication, Vehicles

### visual_script_client.vehicle_blocks.Block.validate

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "visual_script_client.vehicle_blocks.Block"
}

**Additional Topics:** Client-Server Communication, Security and Validation, Vehicles

### visual_script_client.vehicle_blocks.Block.validateAllRequired

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "visual_script_client.vehicle_blocks.Block"
}

**Additional Topics:** Client-Server Communication, Security and Validation, Vehicles

### visual_script_client.vehicle_blocks.DROWN_WARNING_LEVEL

- Type: class
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "attribute_count": 6, 
  "attribute_names": [
    "CAUTION", 
    "DANGER", 
    "SAFE", 
    "isDrowning"
  ], 
  "bases": []
}

**Additional Topics:** Client-Server Communication, Logging and Diagnostics, Vehicles

### visual_script_client.vehicle_blocks.DROWN_WARNING_LEVEL.isDrowning

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (cls, warningLevel)

**Attributes and Metadata (JSON):**

{
  "owner_class": "visual_script_client.vehicle_blocks.DROWN_WARNING_LEVEL"
}

**Additional Topics:** Client-Server Communication, Logging and Diagnostics, Vehicles

### visual_script_client.vehicle_blocks.DrownWarningLevelEnum

- Type: class
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "attribute_count": 5, 
  "attribute_names": [
    "slotType", 
    "vs_aspects", 
    "vs_enum"
  ], 
  "bases": [
    "visual_script.type.VScriptEnum"
  ]
}

**Additional Topics:** Client-Server Communication, Logging and Diagnostics, Vehicles

### visual_script_client.vehicle_blocks.DrownWarningLevelEnum.slotType

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (cls)

**Attributes and Metadata (JSON):**

{
  "owner_class": "visual_script_client.vehicle_blocks.DrownWarningLevelEnum"
}

**Additional Topics:** Client-Server Communication, Logging and Diagnostics, Vehicles

### visual_script_client.vehicle_blocks.DrownWarningLevelEnum.vs_aspects

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (cls)

**Attributes and Metadata (JSON):**

{
  "owner_class": "visual_script_client.vehicle_blocks.DrownWarningLevelEnum"
}

**Additional Topics:** Client-Server Communication, Logging and Diagnostics, Vehicles

### visual_script_client.vehicle_blocks.DrownWarningLevelEnum.vs_enum

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (cls)

**Attributes and Metadata (JSON):**

{
  "owner_class": "visual_script_client.vehicle_blocks.DrownWarningLevelEnum"
}

**Additional Topics:** Client-Server Communication, Logging and Diagnostics, Vehicles

### visual_script_client.vehicle_blocks.EDITOR_TYPE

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

**Additional Topics:** Client-Server Communication, Vehicles

### visual_script_client.vehicle_blocks.GameObjectToVehicle

- Type: class
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "attribute_count": 5, 
  "attribute_names": [
    "_exec", 
    "blockAspects"
  ], 
  "bases": [
    "visual_script.block.Block", 
    "visual_script.vehicle_blocks.VehicleMeta"
  ]
}

**Additional Topics:** Client-Server Communication, Vehicles

### visual_script_client.vehicle_blocks.GameObjectToVehicle._exec

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "visual_script_client.vehicle_blocks.GameObjectToVehicle"
}

**Additional Topics:** Client-Server Communication, Vehicles

### visual_script_client.vehicle_blocks.GameObjectToVehicle.blockAspects

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (cls)

**Attributes and Metadata (JSON):**

{
  "owner_class": "visual_script_client.vehicle_blocks.GameObjectToVehicle"
}

**Additional Topics:** Client-Server Communication, Vehicles

### visual_script_client.vehicle_blocks.GetAnyVehicle

- Type: class
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "attribute_count": 8, 
  "attribute_names": [
    "_GetAnyVehicle__checkVehicle", 
    "_execute", 
    "_settingTypes", 
    "blockAspects", 
    "initParams"
  ], 
  "bases": [
    "visual_script.block.Block", 
    "visual_script.vehicle_blocks.VehicleMeta"
  ]
}

**Additional Topics:** Client-Server Communication, Vehicles

### visual_script_client.vehicle_blocks.GetAnyVehicle._GetAnyVehicle__checkVehicle

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, vehicle)

**Attributes and Metadata (JSON):**

{
  "owner_class": "visual_script_client.vehicle_blocks.GetAnyVehicle"
}

**Additional Topics:** Client-Server Communication, Vehicles

### visual_script_client.vehicle_blocks.GetAnyVehicle._execute

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "visual_script_client.vehicle_blocks.GetAnyVehicle"
}

**Additional Topics:** Client-Server Communication, Vehicles

### visual_script_client.vehicle_blocks.GetAnyVehicle.blockAspects

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (cls)

**Attributes and Metadata (JSON):**

{
  "owner_class": "visual_script_client.vehicle_blocks.GetAnyVehicle"
}

**Additional Topics:** Client-Server Communication, Vehicles

### visual_script_client.vehicle_blocks.GetAnyVehicle.initParams

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (cls)

**Attributes and Metadata (JSON):**

{
  "owner_class": "visual_script_client.vehicle_blocks.GetAnyVehicle"
}

**Additional Topics:** Client-Server Communication, Vehicles

### visual_script_client.vehicle_blocks.GetNearestAliveVehicle

- Type: class
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "attribute_count": 8, 
  "attribute_names": [
    "_GetNearestAliveVehicle__checkVehicle", 
    "_execute", 
    "_settingTypes", 
    "blockAspects", 
    "initParams"
  ], 
  "bases": [
    "visual_script.block.Block", 
    "visual_script.vehicle_blocks.VehicleMeta"
  ]
}

**Additional Topics:** Client-Server Communication, Vehicles

### visual_script_client.vehicle_blocks.GetNearestAliveVehicle._GetNearestAliveVehicle__checkVehicle

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, vehicle)

**Attributes and Metadata (JSON):**

{
  "owner_class": "visual_script_client.vehicle_blocks.GetNearestAliveVehicle"
}

**Additional Topics:** Client-Server Communication, Vehicles

### visual_script_client.vehicle_blocks.GetNearestAliveVehicle._execute

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "visual_script_client.vehicle_blocks.GetNearestAliveVehicle"
}

**Additional Topics:** Client-Server Communication, Vehicles

### visual_script_client.vehicle_blocks.GetNearestAliveVehicle.blockAspects

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (cls)

**Attributes and Metadata (JSON):**

{
  "owner_class": "visual_script_client.vehicle_blocks.GetNearestAliveVehicle"
}

**Additional Topics:** Client-Server Communication, Vehicles

### visual_script_client.vehicle_blocks.GetNearestAliveVehicle.initParams

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (cls)

**Attributes and Metadata (JSON):**

{
  "owner_class": "visual_script_client.vehicle_blocks.GetNearestAliveVehicle"
}

**Additional Topics:** Client-Server Communication, Vehicles

### visual_script_client.vehicle_blocks.GetTankOptDevicesHPMod

- Type: class
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "attribute_count": 4, 
  "attribute_names": [
    "_execute", 
    "blockAspects"
  ], 
  "bases": [
    "visual_script.vehicle_blocks_bases.GetTankOptDevicesHPModBase"
  ]
}

**Additional Topics:** Vehicles, Client-Server Communication

### visual_script_client.vehicle_blocks.GetTankOptDevicesHPMod._execute

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "visual_script_client.vehicle_blocks.GetTankOptDevicesHPMod"
}

**Additional Topics:** Vehicles, Client-Server Communication

### visual_script_client.vehicle_blocks.GetTankOptDevicesHPMod.blockAspects

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (cls)

**Attributes and Metadata (JSON):**

{
  "owner_class": "visual_script_client.vehicle_blocks.GetTankOptDevicesHPMod"
}

**Additional Topics:** Vehicles, Client-Server Communication

### visual_script_client.vehicle_blocks.GetTankOptDevicesHPModBase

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

**Additional Topics:** Vehicles, Client-Server Communication

### visual_script_client.vehicle_blocks.GetTankOptDevicesHPModBase._execute

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "visual_script_client.vehicle_blocks.GetTankOptDevicesHPModBase"
}

**Additional Topics:** Vehicles, Client-Server Communication

### visual_script_client.vehicle_blocks.GetVehicleDrownLevel

- Type: class
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "attribute_count": 5, 
  "attribute_names": [
    "_getData", 
    "blockAspects"
  ], 
  "bases": [
    "visual_script.block.Block", 
    "visual_script.vehicle_blocks.VehicleMeta"
  ]
}

**Additional Topics:** Client-Server Communication, Vehicles

### visual_script_client.vehicle_blocks.GetVehicleDrownLevel._getData

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "visual_script_client.vehicle_blocks.GetVehicleDrownLevel"
}

**Additional Topics:** Client-Server Communication, Vehicles

### visual_script_client.vehicle_blocks.GetVehicleDrownLevel.blockAspects

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (cls)

**Attributes and Metadata (JSON):**

{
  "owner_class": "visual_script_client.vehicle_blocks.GetVehicleDrownLevel"
}

**Additional Topics:** Client-Server Communication, Vehicles

### visual_script_client.vehicle_blocks.GetVehicleLabel

- Type: class
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "attribute_count": 5, 
  "attribute_names": [
    "_getLabel", 
    "blockAspects"
  ], 
  "bases": [
    "visual_script.block.Block", 
    "visual_script.vehicle_blocks.VehicleMeta"
  ]
}

**Additional Topics:** Client-Server Communication, Vehicles

### visual_script_client.vehicle_blocks.GetVehicleLabel._getLabel

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "visual_script_client.vehicle_blocks.GetVehicleLabel"
}

**Additional Topics:** Client-Server Communication, Vehicles

### visual_script_client.vehicle_blocks.GetVehicleLabel.blockAspects

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (cls)

**Attributes and Metadata (JSON):**

{
  "owner_class": "visual_script_client.vehicle_blocks.GetVehicleLabel"
}

**Additional Topics:** Client-Server Communication, Vehicles

### visual_script_client.vehicle_blocks.GetVehicleOverturnLevel

- Type: class
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "attribute_count": 5, 
  "attribute_names": [
    "_getData", 
    "blockAspects"
  ], 
  "bases": [
    "visual_script.block.Block", 
    "visual_script.vehicle_blocks.VehicleMeta"
  ]
}

**Additional Topics:** Client-Server Communication, Vehicles

### visual_script_client.vehicle_blocks.GetVehicleOverturnLevel._getData

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "visual_script_client.vehicle_blocks.GetVehicleOverturnLevel"
}

**Additional Topics:** Client-Server Communication, Vehicles

### visual_script_client.vehicle_blocks.GetVehicleOverturnLevel.blockAspects

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (cls)

**Attributes and Metadata (JSON):**

{
  "owner_class": "visual_script_client.vehicle_blocks.GetVehicleOverturnLevel"
}

**Additional Topics:** Client-Server Communication, Vehicles

### visual_script_client.vehicle_blocks.GetVehicleTier

- Type: class
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "attribute_count": 5, 
  "attribute_names": [
    "_execute", 
    "blockAspects"
  ], 
  "bases": [
    "visual_script.block.Block"
  ]
}

**Additional Topics:** Client-Server Communication, Vehicles

### visual_script_client.vehicle_blocks.GetVehicleTier._execute

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "visual_script_client.vehicle_blocks.GetVehicleTier"
}

**Additional Topics:** Client-Server Communication, Vehicles

### visual_script_client.vehicle_blocks.GetVehicleTier.blockAspects

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (cls)

**Attributes and Metadata (JSON):**

{
  "owner_class": "visual_script_client.vehicle_blocks.GetVehicleTier"
}

**Additional Topics:** Client-Server Communication, Vehicles

### visual_script_client.vehicle_blocks.GunTypeInfo

- Type: class
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "attribute_count": 4, 
  "attribute_names": [
    "_execute", 
    "blockAspects"
  ], 
  "bases": [
    "visual_script.vehicle_blocks_bases.GunTypeInfoBase"
  ]
}

**Additional Topics:** Client-Server Communication, Vehicles

### visual_script_client.vehicle_blocks.GunTypeInfo._execute

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "visual_script_client.vehicle_blocks.GunTypeInfo"
}

**Additional Topics:** Client-Server Communication, Vehicles

### visual_script_client.vehicle_blocks.GunTypeInfo.blockAspects

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (cls)

**Attributes and Metadata (JSON):**

{
  "owner_class": "visual_script_client.vehicle_blocks.GunTypeInfo"
}

**Additional Topics:** Client-Server Communication, Vehicles

### visual_script_client.vehicle_blocks.GunTypeInfoBase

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

**Additional Topics:** Client-Server Communication, Vehicles

### visual_script_client.vehicle_blocks.GunTypeInfoBase._execute

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "visual_script_client.vehicle_blocks.GunTypeInfoBase"
}

**Additional Topics:** Client-Server Communication, Vehicles

### visual_script_client.vehicle_blocks.IItemsCache

- Type: class
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "attribute_count": 12, 
  "attribute_names": [
    "compatVehiclesCache", 
    "fini", 
    "init", 
    "items", 
    "onDisconnected", 
    "onPMSyncCompleted", 
    "onSyncCompleted", 
    "onSyncStarted", 
    "update", 
    "waitForSync"
  ], 
  "bases": [
    "skeletons.gui.shared.utils.requesters.IRequester"
  ]
}

**Additional Topics:** Client-Server Communication, Vehicles

### visual_script_client.vehicle_blocks.IItemsCache.compatVehiclesCache

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "visual_script_client.vehicle_blocks.IItemsCache"
}

**Additional Topics:** Client-Server Communication, Vehicles

### visual_script_client.vehicle_blocks.IItemsCache.fini

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "visual_script_client.vehicle_blocks.IItemsCache"
}

**Additional Topics:** Client-Server Communication, Vehicles

### visual_script_client.vehicle_blocks.IItemsCache.init

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "visual_script_client.vehicle_blocks.IItemsCache"
}

**Additional Topics:** Client-Server Communication, Vehicles

### visual_script_client.vehicle_blocks.IItemsCache.items

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "visual_script_client.vehicle_blocks.IItemsCache"
}

**Additional Topics:** Client-Server Communication, Vehicles

### visual_script_client.vehicle_blocks.IItemsCache.onDisconnected

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "visual_script_client.vehicle_blocks.IItemsCache"
}

**Additional Topics:** Client-Server Communication, Vehicles

### visual_script_client.vehicle_blocks.IItemsCache.update

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "visual_script_client.vehicle_blocks.IItemsCache"
}

**Additional Topics:** Client-Server Communication, Vehicles

### visual_script_client.vehicle_blocks.IItemsCache.waitForSync

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "visual_script_client.vehicle_blocks.IItemsCache"
}

**Additional Topics:** Client-Server Communication, Vehicles

### visual_script_client.vehicle_blocks.IS_VS_EDITOR

- Type: constant
- Evidence Levels: CONFIRMED

**Representation:**

False

**Attributes and Metadata (JSON):**

{
  "value_type": "__builtin__.bool"
}

**Additional Topics:** Client-Server Communication, Vehicles

### visual_script_client.vehicle_blocks.InitParam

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

**Additional Topics:** Client-Server Communication, Vehicles

### visual_script_client.vehicle_blocks.IsInHangar

- Type: class
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "attribute_count": 4, 
  "attribute_names": [
    "_execute", 
    "blockAspects"
  ], 
  "bases": [
    "visual_script.vehicle_blocks_bases.IsInHangarBase"
  ]
}

**Additional Topics:** Client-Server Communication, Hangar and Garage, Vehicles

### visual_script_client.vehicle_blocks.IsInHangar._execute

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "visual_script_client.vehicle_blocks.IsInHangar"
}

**Additional Topics:** Client-Server Communication, Hangar and Garage, Vehicles

### visual_script_client.vehicle_blocks.IsInHangar.blockAspects

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (cls)

**Attributes and Metadata (JSON):**

{
  "owner_class": "visual_script_client.vehicle_blocks.IsInHangar"
}

**Additional Topics:** Client-Server Communication, Hangar and Garage, Vehicles

### visual_script_client.vehicle_blocks.IsInHangarBase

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

**Additional Topics:** Client-Server Communication, Hangar and Garage, Vehicles

### visual_script_client.vehicle_blocks.IsInHangarBase._execute

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "visual_script_client.vehicle_blocks.IsInHangarBase"
}

**Additional Topics:** Client-Server Communication, Hangar and Garage, Vehicles

### visual_script_client.vehicle_blocks.IsVehicleBurning

- Type: class
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "attribute_count": 5, 
  "attribute_names": [
    "_exec", 
    "blockAspects"
  ], 
  "bases": [
    "visual_script.block.Block", 
    "visual_script.vehicle_blocks.VehicleMeta"
  ]
}

**Additional Topics:** Client-Server Communication, Vehicles

### visual_script_client.vehicle_blocks.IsVehicleBurning._exec

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "visual_script_client.vehicle_blocks.IsVehicleBurning"
}

**Additional Topics:** Client-Server Communication, Vehicles

### visual_script_client.vehicle_blocks.IsVehicleBurning.blockAspects

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (cls)

**Attributes and Metadata (JSON):**

{
  "owner_class": "visual_script_client.vehicle_blocks.IsVehicleBurning"
}

**Additional Topics:** Client-Server Communication, Vehicles

### visual_script_client.vehicle_blocks.LOG_DEBUG_DEV

- Type: function
- Evidence Levels: CONFIRMED
- Signature: (*args, **kwargs)

**Attributes and Metadata (JSON):**

{
  "callable": true
}

**Additional Topics:** Client-Server Communication, Logging and Diagnostics, Vehicles

### visual_script_client.vehicle_blocks.NoCrewCritical

- Type: class
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "attribute_count": 4, 
  "attribute_names": [
    "_execute", 
    "blockAspects"
  ], 
  "bases": [
    "visual_script.vehicle_blocks_bases.NoCrewCriticalBase"
  ]
}

**Additional Topics:** Client-Server Communication, Crew and Skills, Damage and Destruction, Vehicles

### visual_script_client.vehicle_blocks.NoCrewCritical._execute

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "visual_script_client.vehicle_blocks.NoCrewCritical"
}

**Additional Topics:** Client-Server Communication, Crew and Skills, Damage and Destruction, Vehicles

### visual_script_client.vehicle_blocks.NoCrewCritical.blockAspects

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (cls)

**Attributes and Metadata (JSON):**

{
  "owner_class": "visual_script_client.vehicle_blocks.NoCrewCritical"
}

**Additional Topics:** Client-Server Communication, Crew and Skills, Damage and Destruction, Vehicles

### visual_script_client.vehicle_blocks.NoCrewCriticalBase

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

**Additional Topics:** Client-Server Communication, Crew and Skills, Damage and Destruction, Vehicles

### visual_script_client.vehicle_blocks.NoCrewCriticalBase._execute

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "visual_script_client.vehicle_blocks.NoCrewCriticalBase"
}

**Additional Topics:** Client-Server Communication, Crew and Skills, Damage and Destruction, Vehicles

### visual_script_client.vehicle_blocks.NoInnerDeviceDamaged

- Type: class
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "attribute_count": 4, 
  "attribute_names": [
    "_execute", 
    "blockAspects"
  ], 
  "bases": [
    "visual_script.vehicle_blocks_bases.NoInnerDeviceDamagedBase"
  ]
}

**Additional Topics:** Client-Server Communication, Damage and Destruction, Vehicles

### visual_script_client.vehicle_blocks.NoInnerDeviceDamaged._execute

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "visual_script_client.vehicle_blocks.NoInnerDeviceDamaged"
}

**Additional Topics:** Client-Server Communication, Damage and Destruction, Vehicles

### visual_script_client.vehicle_blocks.NoInnerDeviceDamaged.blockAspects

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (cls)

**Attributes and Metadata (JSON):**

{
  "owner_class": "visual_script_client.vehicle_blocks.NoInnerDeviceDamaged"
}

**Additional Topics:** Client-Server Communication, Damage and Destruction, Vehicles

### visual_script_client.vehicle_blocks.NoInnerDeviceDamagedBase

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

**Additional Topics:** Client-Server Communication, Damage and Destruction, Vehicles

### visual_script_client.vehicle_blocks.NoInnerDeviceDamagedBase._execute

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "visual_script_client.vehicle_blocks.NoInnerDeviceDamagedBase"
}

**Additional Topics:** Client-Server Communication, Damage and Destruction, Vehicles

### visual_script_client.vehicle_blocks.OVERTURN_WARNING_LEVEL

- Type: class
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "attribute_count": 7, 
  "attribute_names": [
    "BLOCKED", 
    "CAUTION", 
    "DANGER", 
    "SAFE", 
    "isOverturned"
  ], 
  "bases": []
}

**Additional Topics:** Client-Server Communication, Logging and Diagnostics, Vehicles

### visual_script_client.vehicle_blocks.OVERTURN_WARNING_LEVEL.isOverturned

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (cls, warningLevel)

**Attributes and Metadata (JSON):**

{
  "owner_class": "visual_script_client.vehicle_blocks.OVERTURN_WARNING_LEVEL"
}

**Additional Topics:** Client-Server Communication, Logging and Diagnostics, Vehicles

### visual_script_client.vehicle_blocks.OnAnyVehicleDamaged

- Type: class
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "attribute_count": 9, 
  "attribute_names": [
    "_EVENT_SLOT_NAMES", 
    "_OnAnyVehicleDamaged__onDamageReceived", 
    "blockAspects", 
    "blockIcon", 
    "onFinishScript", 
    "onStartScript"
  ], 
  "bases": [
    "visual_script.tunable_event_block.TunableEventBlock", 
    "visual_script.vehicle_blocks.VehicleMeta"
  ]
}

**Additional Topics:** Client-Server Communication, Damage and Destruction, Vehicles

### visual_script_client.vehicle_blocks.OnAnyVehicleDamaged._OnAnyVehicleDamaged__onDamageReceived

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, *args, **kwargs)

**Attributes and Metadata (JSON):**

{
  "owner_class": "visual_script_client.vehicle_blocks.OnAnyVehicleDamaged"
}

**Additional Topics:** Client-Server Communication, Damage and Destruction, Vehicles

### visual_script_client.vehicle_blocks.OnAnyVehicleDamaged.blockAspects

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (cls)

**Attributes and Metadata (JSON):**

{
  "owner_class": "visual_script_client.vehicle_blocks.OnAnyVehicleDamaged"
}

**Additional Topics:** Client-Server Communication, Damage and Destruction, Vehicles

### visual_script_client.vehicle_blocks.OnAnyVehicleDamaged.blockIcon

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (cls)

**Attributes and Metadata (JSON):**

{
  "owner_class": "visual_script_client.vehicle_blocks.OnAnyVehicleDamaged"
}

**Additional Topics:** Client-Server Communication, Damage and Destruction, Vehicles

### visual_script_client.vehicle_blocks.OnAnyVehicleDamaged.onFinishScript

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "visual_script_client.vehicle_blocks.OnAnyVehicleDamaged"
}

**Additional Topics:** Client-Server Communication, Damage and Destruction, Vehicles

### visual_script_client.vehicle_blocks.OnAnyVehicleDamaged.onStartScript

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "visual_script_client.vehicle_blocks.OnAnyVehicleDamaged"
}

**Additional Topics:** Client-Server Communication, Damage and Destruction, Vehicles

### visual_script_client.vehicle_blocks.OnAnyVehicleDestroyed

- Type: class
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "attribute_count": 9, 
  "attribute_names": [
    "_EVENT_SLOT_NAMES", 
    "_OnAnyVehicleDestroyed__onVehicleKilled", 
    "blockAspects", 
    "blockIcon", 
    "onFinishScript", 
    "onStartScript"
  ], 
  "bases": [
    "visual_script.tunable_event_block.TunableEventBlock", 
    "visual_script.vehicle_blocks.VehicleMeta"
  ]
}

**Additional Topics:** Client-Server Communication, Damage and Destruction, Vehicles

### visual_script_client.vehicle_blocks.OnAnyVehicleDestroyed._OnAnyVehicleDestroyed__onVehicleKilled

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, *args, **kwargs)

**Attributes and Metadata (JSON):**

{
  "owner_class": "visual_script_client.vehicle_blocks.OnAnyVehicleDestroyed"
}

**Additional Topics:** Client-Server Communication, Damage and Destruction, Vehicles

### visual_script_client.vehicle_blocks.OnAnyVehicleDestroyed.blockAspects

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (cls)

**Attributes and Metadata (JSON):**

{
  "owner_class": "visual_script_client.vehicle_blocks.OnAnyVehicleDestroyed"
}

**Additional Topics:** Client-Server Communication, Damage and Destruction, Vehicles

### visual_script_client.vehicle_blocks.OnAnyVehicleDestroyed.blockIcon

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (cls)

**Attributes and Metadata (JSON):**

{
  "owner_class": "visual_script_client.vehicle_blocks.OnAnyVehicleDestroyed"
}

**Additional Topics:** Client-Server Communication, Damage and Destruction, Vehicles

### visual_script_client.vehicle_blocks.OnAnyVehicleDestroyed.onFinishScript

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "visual_script_client.vehicle_blocks.OnAnyVehicleDestroyed"
}

**Additional Topics:** Client-Server Communication, Damage and Destruction, Vehicles

### visual_script_client.vehicle_blocks.OnAnyVehicleDestroyed.onStartScript

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "visual_script_client.vehicle_blocks.OnAnyVehicleDestroyed"
}

**Additional Topics:** Client-Server Communication, Damage and Destruction, Vehicles

### visual_script_client.vehicle_blocks.OnAnyVehicleRespawned

- Type: class
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "attribute_count": 9, 
  "attribute_names": [
    "_EVENT_SLOT_NAMES", 
    "_vehicleRespawnHandler", 
    "blockAspects", 
    "blockIcon", 
    "onFinishScript", 
    "onStartScript"
  ], 
  "bases": [
    "visual_script.tunable_event_block.TunableEventBlock", 
    "visual_script.vehicle_blocks.VehicleMeta"
  ]
}

**Additional Topics:** Client-Server Communication, Vehicles

### visual_script_client.vehicle_blocks.OnAnyVehicleRespawned._vehicleRespawnHandler

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, *args, **kwargs)

**Attributes and Metadata (JSON):**

{
  "owner_class": "visual_script_client.vehicle_blocks.OnAnyVehicleRespawned"
}

**Additional Topics:** Client-Server Communication, Events and Handlers, Vehicles

### visual_script_client.vehicle_blocks.OnAnyVehicleRespawned.blockAspects

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (cls)

**Attributes and Metadata (JSON):**

{
  "owner_class": "visual_script_client.vehicle_blocks.OnAnyVehicleRespawned"
}

**Additional Topics:** Client-Server Communication, Vehicles

### visual_script_client.vehicle_blocks.OnAnyVehicleRespawned.blockIcon

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (cls)

**Attributes and Metadata (JSON):**

{
  "owner_class": "visual_script_client.vehicle_blocks.OnAnyVehicleRespawned"
}

**Additional Topics:** Client-Server Communication, Vehicles

### visual_script_client.vehicle_blocks.OnAnyVehicleRespawned.onFinishScript

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "visual_script_client.vehicle_blocks.OnAnyVehicleRespawned"
}

**Additional Topics:** Client-Server Communication, Vehicles

### visual_script_client.vehicle_blocks.OnAnyVehicleRespawned.onStartScript

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "visual_script_client.vehicle_blocks.OnAnyVehicleRespawned"
}

**Additional Topics:** Client-Server Communication, Vehicles

### visual_script_client.vehicle_blocks.OnDiscreteShotDone

- Type: class
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "attribute_count": 7, 
  "attribute_names": [
    "_OnDiscreteShotDone__onDiscreteShotDone", 
    "_OnDiscreteShotDone__subscribe", 
    "_OnDiscreteShotDone__unsubscribe", 
    "blockAspects"
  ], 
  "bases": [
    "visual_script.block.Block", 
    "visual_script.vehicle_blocks.VehicleMeta"
  ]
}

**Additional Topics:** Client-Server Communication, Vehicles

### visual_script_client.vehicle_blocks.OnDiscreteShotDone._OnDiscreteShotDone__onDiscreteShotDone

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, gunInstallationSlot)

**Attributes and Metadata (JSON):**

{
  "owner_class": "visual_script_client.vehicle_blocks.OnDiscreteShotDone"
}

**Additional Topics:** Client-Server Communication, Vehicles

### visual_script_client.vehicle_blocks.OnDiscreteShotDone._OnDiscreteShotDone__subscribe

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "visual_script_client.vehicle_blocks.OnDiscreteShotDone"
}

**Additional Topics:** Client-Server Communication, Events and Handlers, Vehicles

### visual_script_client.vehicle_blocks.OnDiscreteShotDone._OnDiscreteShotDone__unsubscribe

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "visual_script_client.vehicle_blocks.OnDiscreteShotDone"
}

**Additional Topics:** Client-Server Communication, Events and Handlers, Vehicles

### visual_script_client.vehicle_blocks.OnDiscreteShotDone.blockAspects

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (cls)

**Attributes and Metadata (JSON):**

{
  "owner_class": "visual_script_client.vehicle_blocks.OnDiscreteShotDone"
}

**Additional Topics:** Client-Server Communication, Vehicles

### visual_script_client.vehicle_blocks.OnVehicleCollided

- Type: class
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "attribute_count": 7, 
  "attribute_names": [
    "_onVehicleCollided", 
    "blockAspects", 
    "onFinishScript", 
    "onStartScript"
  ], 
  "bases": [
    "visual_script.block.Block", 
    "visual_script.vehicle_blocks.VehicleMeta"
  ]
}

**Additional Topics:** Client-Server Communication, Vehicles

### visual_script_client.vehicle_blocks.OnVehicleCollided._onVehicleCollided

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, vehicleId, velocity)

**Attributes and Metadata (JSON):**

{
  "owner_class": "visual_script_client.vehicle_blocks.OnVehicleCollided"
}

**Additional Topics:** Client-Server Communication, Vehicles

### visual_script_client.vehicle_blocks.OnVehicleCollided.blockAspects

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (cls)

**Attributes and Metadata (JSON):**

{
  "owner_class": "visual_script_client.vehicle_blocks.OnVehicleCollided"
}

**Additional Topics:** Client-Server Communication, Vehicles

### visual_script_client.vehicle_blocks.OnVehicleCollided.onFinishScript

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "visual_script_client.vehicle_blocks.OnVehicleCollided"
}

**Additional Topics:** Client-Server Communication, Vehicles

### visual_script_client.vehicle_blocks.OnVehicleCollided.onStartScript

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "visual_script_client.vehicle_blocks.OnVehicleCollided"
}

**Additional Topics:** Client-Server Communication, Vehicles

### visual_script_client.vehicle_blocks.OnVehicleHit

- Type: class
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "attribute_count": 8, 
  "attribute_names": [
    "_EVENT_SLOT_NAMES", 
    "_OnVehicleHit__onVehicleHit", 
    "blockAspects", 
    "onFinishScript", 
    "onStartScript"
  ], 
  "bases": [
    "visual_script.tunable_event_block.TunableEventBlock", 
    "visual_script.vehicle_blocks.VehicleMeta"
  ]
}

**Additional Topics:** Client-Server Communication, Vehicles

### visual_script_client.vehicle_blocks.OnVehicleHit._OnVehicleHit__onVehicleHit

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, *args, **kwargs)

**Attributes and Metadata (JSON):**

{
  "owner_class": "visual_script_client.vehicle_blocks.OnVehicleHit"
}

**Additional Topics:** Client-Server Communication, Vehicles

### visual_script_client.vehicle_blocks.OnVehicleHit.blockAspects

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (cls)

**Attributes and Metadata (JSON):**

{
  "owner_class": "visual_script_client.vehicle_blocks.OnVehicleHit"
}

**Additional Topics:** Client-Server Communication, Vehicles

### visual_script_client.vehicle_blocks.OnVehicleHit.onFinishScript

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "visual_script_client.vehicle_blocks.OnVehicleHit"
}

**Additional Topics:** Client-Server Communication, Vehicles

### visual_script_client.vehicle_blocks.OnVehicleHit.onStartScript

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "visual_script_client.vehicle_blocks.OnVehicleHit"
}

**Additional Topics:** Client-Server Communication, Vehicles

### visual_script_client.vehicle_blocks.OnVehicleShot

- Type: class
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "attribute_count": 8, 
  "attribute_names": [
    "_EVENT_SLOT_NAMES", 
    "_OnVehicleShot__onVehicleShot", 
    "blockAspects", 
    "onFinishScript", 
    "onStartScript"
  ], 
  "bases": [
    "visual_script.tunable_event_block.TunableEventBlock", 
    "visual_script.vehicle_blocks.VehicleMeta"
  ]
}

**Additional Topics:** Client-Server Communication, Vehicles

### visual_script_client.vehicle_blocks.OnVehicleShot._OnVehicleShot__onVehicleShot

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, *args, **kwargs)

**Attributes and Metadata (JSON):**

{
  "owner_class": "visual_script_client.vehicle_blocks.OnVehicleShot"
}

**Additional Topics:** Client-Server Communication, Vehicles

### visual_script_client.vehicle_blocks.OnVehicleShot.blockAspects

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (cls)

**Attributes and Metadata (JSON):**

{
  "owner_class": "visual_script_client.vehicle_blocks.OnVehicleShot"
}

**Additional Topics:** Client-Server Communication, Vehicles

### visual_script_client.vehicle_blocks.OnVehicleShot.onFinishScript

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "visual_script_client.vehicle_blocks.OnVehicleShot"
}

**Additional Topics:** Client-Server Communication, Vehicles

### visual_script_client.vehicle_blocks.OnVehicleShot.onStartScript

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "visual_script_client.vehicle_blocks.OnVehicleShot"
}

**Additional Topics:** Client-Server Communication, Vehicles

### visual_script_client.vehicle_blocks.OptionalDevices

- Type: class
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "attribute_count": 4, 
  "attribute_names": [
    "_execute", 
    "blockAspects"
  ], 
  "bases": [
    "visual_script.vehicle_blocks_bases.OptionalDevicesBase"
  ]
}

### visual_script_client.vehicle_blocks.OptionalDevices._execute

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "visual_script_client.vehicle_blocks.OptionalDevices"
}

### visual_script_client.vehicle_blocks.OptionalDevices.blockAspects

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (cls)

**Attributes and Metadata (JSON):**

{
  "owner_class": "visual_script_client.vehicle_blocks.OptionalDevices"
}

### visual_script_client.vehicle_blocks.OptionalDevicesBase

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

### visual_script_client.vehicle_blocks.OptionalDevicesBase._execute

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "visual_script_client.vehicle_blocks.OptionalDevicesBase"
}

### visual_script_client.vehicle_blocks.OverturnWarningLevelEnum

- Type: class
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "attribute_count": 5, 
  "attribute_names": [
    "slotType", 
    "vs_aspects", 
    "vs_enum"
  ], 
  "bases": [
    "visual_script.type.VScriptEnum"
  ]
}

**Additional Topics:** Client-Server Communication, Logging and Diagnostics, Vehicles

### visual_script_client.vehicle_blocks.OverturnWarningLevelEnum.slotType

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (cls)

**Attributes and Metadata (JSON):**

{
  "owner_class": "visual_script_client.vehicle_blocks.OverturnWarningLevelEnum"
}

**Additional Topics:** Client-Server Communication, Logging and Diagnostics, Vehicles

### visual_script_client.vehicle_blocks.OverturnWarningLevelEnum.vs_aspects

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (cls)

**Attributes and Metadata (JSON):**

{
  "owner_class": "visual_script_client.vehicle_blocks.OverturnWarningLevelEnum"
}

**Additional Topics:** Client-Server Communication, Logging and Diagnostics, Vehicles

### visual_script_client.vehicle_blocks.OverturnWarningLevelEnum.vs_enum

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (cls)

**Attributes and Metadata (JSON):**

{
  "owner_class": "visual_script_client.vehicle_blocks.OverturnWarningLevelEnum"
}

**Additional Topics:** Client-Server Communication, Logging and Diagnostics, Vehicles

### visual_script_client.vehicle_blocks.SLOT_TYPE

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

**Additional Topics:** Client-Server Communication, Vehicles

### visual_script_client.vehicle_blocks.TunableEventBlock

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

**Additional Topics:** Client-Server Communication, Events and Handlers, Vehicles

### visual_script_client.vehicle_blocks.TunableEventBlock._isReady

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "visual_script_client.vehicle_blocks.TunableEventBlock"
}

**Additional Topics:** Client-Server Communication, Events and Handlers, Vehicles

### visual_script_client.vehicle_blocks.TunableEventBlock._push

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "visual_script_client.vehicle_blocks.TunableEventBlock"
}

**Additional Topics:** Client-Server Communication, Events and Handlers, Vehicles

### visual_script_client.vehicle_blocks.TunableEventBlock.eventProcessor

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (func)

**Attributes and Metadata (JSON):**

{
  "owner_class": "visual_script_client.vehicle_blocks.TunableEventBlock"
}

**Additional Topics:** Client-Server Communication, Events and Handlers, Platform and System Integration, Vehicles

### visual_script_client.vehicle_blocks.TunableEventBlock.validate

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "visual_script_client.vehicle_blocks.TunableEventBlock"
}

**Additional Topics:** Client-Server Communication, Events and Handlers, Security and Validation, Vehicles

### visual_script_client.vehicle_blocks.VScriptEnum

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

**Additional Topics:** Client-Server Communication, Vehicles

### visual_script_client.vehicle_blocks.VScriptEnum._vs_collectEnumEntries

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (cls)

**Attributes and Metadata (JSON):**

{
  "owner_class": "visual_script_client.vehicle_blocks.VScriptEnum"
}

**Additional Topics:** Client-Server Communication, Vehicles

### visual_script_client.vehicle_blocks.VScriptEnum.slotType

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (cls)

**Attributes and Metadata (JSON):**

{
  "owner_class": "visual_script_client.vehicle_blocks.VScriptEnum"
}

**Additional Topics:** Client-Server Communication, Vehicles

### visual_script_client.vehicle_blocks.VScriptEnum.vs_aspects

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (cls)

**Attributes and Metadata (JSON):**

{
  "owner_class": "visual_script_client.vehicle_blocks.VScriptEnum"
}

**Additional Topics:** Client-Server Communication, Vehicles

### visual_script_client.vehicle_blocks.VScriptEnum.vs_enum

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (cls)

**Attributes and Metadata (JSON):**

{
  "owner_class": "visual_script_client.vehicle_blocks.VScriptEnum"
}

**Additional Topics:** Client-Server Communication, Vehicles

### visual_script_client.vehicle_blocks.VScriptEnum.vs_name

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (cls)

**Attributes and Metadata (JSON):**

{
  "owner_class": "visual_script_client.vehicle_blocks.VScriptEnum"
}

**Additional Topics:** Client-Server Communication, Vehicles

### visual_script_client.vehicle_blocks.VehicleClass

- Type: class
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "attribute_count": 4, 
  "attribute_names": [
    "_execute", 
    "blockAspects"
  ], 
  "bases": [
    "visual_script.vehicle_blocks_bases.VehicleClassBase"
  ]
}

**Additional Topics:** Client-Server Communication, Vehicles

### visual_script_client.vehicle_blocks.VehicleClass._execute

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "visual_script_client.vehicle_blocks.VehicleClass"
}

**Additional Topics:** Client-Server Communication, Vehicles

### visual_script_client.vehicle_blocks.VehicleClass.blockAspects

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (cls)

**Attributes and Metadata (JSON):**

{
  "owner_class": "visual_script_client.vehicle_blocks.VehicleClass"
}

**Additional Topics:** Client-Server Communication, Vehicles

### visual_script_client.vehicle_blocks.VehicleClassBase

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

**Additional Topics:** Client-Server Communication, Vehicles

### visual_script_client.vehicle_blocks.VehicleClassBase._execute

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "visual_script_client.vehicle_blocks.VehicleClassBase"
}

**Additional Topics:** Client-Server Communication, Vehicles

### visual_script_client.vehicle_blocks.VehicleClipFullAndReady

- Type: class
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "attribute_count": 4, 
  "attribute_names": [
    "_execute", 
    "blockAspects"
  ], 
  "bases": [
    "visual_script.vehicle_blocks_bases.VehicleClipFullAndReadyBase"
  ]
}

**Additional Topics:** Client-Server Communication, Vehicles

### visual_script_client.vehicle_blocks.VehicleClipFullAndReady._execute

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "visual_script_client.vehicle_blocks.VehicleClipFullAndReady"
}

**Additional Topics:** Client-Server Communication, Vehicles

### visual_script_client.vehicle_blocks.VehicleClipFullAndReady.blockAspects

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (cls)

**Attributes and Metadata (JSON):**

{
  "owner_class": "visual_script_client.vehicle_blocks.VehicleClipFullAndReady"
}

**Additional Topics:** Client-Server Communication, Vehicles

### visual_script_client.vehicle_blocks.VehicleClipFullAndReadyBase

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

**Additional Topics:** Client-Server Communication, Vehicles

### visual_script_client.vehicle_blocks.VehicleClipFullAndReadyBase._execute

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "visual_script_client.vehicle_blocks.VehicleClipFullAndReadyBase"
}

**Additional Topics:** Client-Server Communication, Vehicles

### visual_script_client.vehicle_blocks.VehicleCooldownEquipment

- Type: class
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "attribute_count": 4, 
  "attribute_names": [
    "_execute", 
    "blockAspects"
  ], 
  "bases": [
    "visual_script.vehicle_blocks_bases.VehicleCooldownEquipmentBase"
  ]
}

**Additional Topics:** Client-Server Communication, Vehicles

### visual_script_client.vehicle_blocks.VehicleCooldownEquipment._execute

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "visual_script_client.vehicle_blocks.VehicleCooldownEquipment"
}

**Additional Topics:** Client-Server Communication, Vehicles

### visual_script_client.vehicle_blocks.VehicleCooldownEquipment.blockAspects

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (cls)

**Attributes and Metadata (JSON):**

{
  "owner_class": "visual_script_client.vehicle_blocks.VehicleCooldownEquipment"
}

**Additional Topics:** Client-Server Communication, Vehicles

### visual_script_client.vehicle_blocks.VehicleCooldownEquipmentBase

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

**Additional Topics:** Client-Server Communication, Vehicles

### visual_script_client.vehicle_blocks.VehicleCooldownEquipmentBase._execute

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "visual_script_client.vehicle_blocks.VehicleCooldownEquipmentBase"
}

**Additional Topics:** Client-Server Communication, Vehicles

### visual_script_client.vehicle_blocks.VehicleForwardSpeed

- Type: class
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "attribute_count": 4, 
  "attribute_names": [
    "_execute", 
    "blockAspects"
  ], 
  "bases": [
    "visual_script.vehicle_blocks_bases.VehicleForwardSpeedBase"
  ]
}

**Additional Topics:** Client-Server Communication, Vehicles, Vehicle Physics and Movement

### visual_script_client.vehicle_blocks.VehicleForwardSpeed._execute

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "visual_script_client.vehicle_blocks.VehicleForwardSpeed"
}

**Additional Topics:** Client-Server Communication, Vehicles, Vehicle Physics and Movement

### visual_script_client.vehicle_blocks.VehicleForwardSpeed.blockAspects

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (cls)

**Attributes and Metadata (JSON):**

{
  "owner_class": "visual_script_client.vehicle_blocks.VehicleForwardSpeed"
}

**Additional Topics:** Client-Server Communication, Vehicles, Vehicle Physics and Movement

### visual_script_client.vehicle_blocks.VehicleForwardSpeedBase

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

**Additional Topics:** Client-Server Communication, Vehicles, Vehicle Physics and Movement

### visual_script_client.vehicle_blocks.VehicleForwardSpeedBase._execute

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "visual_script_client.vehicle_blocks.VehicleForwardSpeedBase"
}

**Additional Topics:** Client-Server Communication, Vehicles, Vehicle Physics and Movement

### visual_script_client.vehicle_blocks.VehicleMaxSpeed

- Type: class
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "attribute_count": 5, 
  "attribute_names": [
    "_execute", 
    "blockAspects"
  ], 
  "bases": [
    "visual_script.block.Block", 
    "visual_script.vehicle_blocks.VehicleMeta"
  ]
}

**Additional Topics:** Client-Server Communication, Vehicles, Vehicle Physics and Movement

### visual_script_client.vehicle_blocks.VehicleMaxSpeed._execute

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "visual_script_client.vehicle_blocks.VehicleMaxSpeed"
}

**Additional Topics:** Client-Server Communication, Vehicles, Vehicle Physics and Movement

### visual_script_client.vehicle_blocks.VehicleMaxSpeed.blockAspects

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (cls)

**Attributes and Metadata (JSON):**

{
  "owner_class": "visual_script_client.vehicle_blocks.VehicleMaxSpeed"
}

**Additional Topics:** Client-Server Communication, Vehicles, Vehicle Physics and Movement

### visual_script_client.vehicle_blocks.VehicleMeta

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

**Additional Topics:** Client-Server Communication, Vehicles

### visual_script_client.vehicle_blocks.VehicleMeta.blockCategory

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (cls)

**Attributes and Metadata (JSON):**

{
  "owner_class": "visual_script_client.vehicle_blocks.VehicleMeta"
}

**Additional Topics:** Client-Server Communication, Vehicles

### visual_script_client.vehicle_blocks.VehicleMeta.blockColor

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (cls)

**Attributes and Metadata (JSON):**

{
  "owner_class": "visual_script_client.vehicle_blocks.VehicleMeta"
}

**Additional Topics:** Client-Server Communication, Vehicles

### visual_script_client.vehicle_blocks.VehicleMeta.blockIcon

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (cls)

**Attributes and Metadata (JSON):**

{
  "owner_class": "visual_script_client.vehicle_blocks.VehicleMeta"
}

**Additional Topics:** Client-Server Communication, Vehicles

### visual_script_client.vehicle_blocks.VehicleRadioDistance

- Type: class
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "attribute_count": 4, 
  "attribute_names": [
    "_execute", 
    "blockAspects"
  ], 
  "bases": [
    "visual_script.vehicle_blocks_bases.VehicleRadioDistanceBase"
  ]
}

**Additional Topics:** Client-Server Communication, Vehicles

### visual_script_client.vehicle_blocks.VehicleRadioDistance._execute

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "visual_script_client.vehicle_blocks.VehicleRadioDistance"
}

**Additional Topics:** Client-Server Communication, Vehicles

### visual_script_client.vehicle_blocks.VehicleRadioDistance.blockAspects

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (cls)

**Attributes and Metadata (JSON):**

{
  "owner_class": "visual_script_client.vehicle_blocks.VehicleRadioDistance"
}

**Additional Topics:** Client-Server Communication, Vehicles

### visual_script_client.vehicle_blocks.VehicleRadioDistanceBase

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

**Additional Topics:** Client-Server Communication, Vehicles

### visual_script_client.vehicle_blocks.VehicleRadioDistanceBase._execute

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "visual_script_client.vehicle_blocks.VehicleRadioDistanceBase"
}

**Additional Topics:** Client-Server Communication, Vehicles

### visual_script_client.vehicle_blocks.VehicleRespawnComponent

- Type: class
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "attribute_count": 13, 
  "attribute_names": [
    "_explodeVehicleBeforeRespawn", 
    "_onVehicleAppeared", 
    "_respawnVehicle", 
    "chooseSpawnGroup", 
    "guiSessionProvider", 
    "onDestroy", 
    "onSetSpawnTime", 
    "onVehicleRespawned", 
    "set_respawnState", 
    "set_spawnTime", 
    "waitForRespawnReadiness"
  ], 
  "bases": [
    "script_component.DynamicScriptComponent.DynamicScriptComponent"
  ]
}

**Additional Topics:** Client-Server Communication, Entities and Components, User Interface, Vehicles

### visual_script_client.vehicle_blocks.VehicleRespawnComponent._explodeVehicleBeforeRespawn

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "visual_script_client.vehicle_blocks.VehicleRespawnComponent"
}

**Additional Topics:** Client-Server Communication, Entities and Components, User Interface, Vehicles

### visual_script_client.vehicle_blocks.VehicleRespawnComponent._onVehicleAppeared

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "visual_script_client.vehicle_blocks.VehicleRespawnComponent"
}

**Additional Topics:** Client-Server Communication, Entities and Components, User Interface, Vehicles

### visual_script_client.vehicle_blocks.VehicleRespawnComponent._respawnVehicle

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "visual_script_client.vehicle_blocks.VehicleRespawnComponent"
}

**Additional Topics:** Client-Server Communication, Entities and Components, User Interface, Vehicles

### visual_script_client.vehicle_blocks.VehicleRespawnComponent.chooseSpawnGroup

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, groupName)

**Attributes and Metadata (JSON):**

{
  "owner_class": "visual_script_client.vehicle_blocks.VehicleRespawnComponent"
}

**Additional Topics:** Client-Server Communication, Entities and Components, User Interface, Vehicles

### visual_script_client.vehicle_blocks.VehicleRespawnComponent.onDestroy

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "visual_script_client.vehicle_blocks.VehicleRespawnComponent"
}

**Additional Topics:** Client-Server Communication, Damage and Destruction, Entities and Components, User Interface

### visual_script_client.vehicle_blocks.VehicleRespawnComponent.onSetSpawnTime

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "visual_script_client.vehicle_blocks.VehicleRespawnComponent"
}

**Additional Topics:** Client-Server Communication, Entities and Components, User Interface, Vehicles

### visual_script_client.vehicle_blocks.VehicleRespawnComponent.onVehicleRespawned

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "visual_script_client.vehicle_blocks.VehicleRespawnComponent"
}

**Additional Topics:** Client-Server Communication, Entities and Components, User Interface, Vehicles

### visual_script_client.vehicle_blocks.VehicleRespawnComponent.set_respawnState

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, prev)

**Attributes and Metadata (JSON):**

{
  "owner_class": "visual_script_client.vehicle_blocks.VehicleRespawnComponent"
}

**Additional Topics:** Client-Server Communication, Entities and Components, User Interface, Vehicles

### visual_script_client.vehicle_blocks.VehicleRespawnComponent.set_spawnTime

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, prev)

**Attributes and Metadata (JSON):**

{
  "owner_class": "visual_script_client.vehicle_blocks.VehicleRespawnComponent"
}

**Additional Topics:** Client-Server Communication, Entities and Components, User Interface, Vehicles

### visual_script_client.vehicle_blocks.VehicleRespawnComponent.waitForRespawnReadiness

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "visual_script_client.vehicle_blocks.VehicleRespawnComponent"
}

**Additional Topics:** Client-Server Communication, Entities and Components, User Interface, Vehicles

### visual_script_client.vehicle_blocks.buildStrKeysValue

- Type: function
- Evidence Levels: CONFIRMED
- Signature: (*args)

**Attributes and Metadata (JSON):**

{
  "callable": true
}

**Additional Topics:** Client-Server Communication, Vehicles

### visual_script_client.vehicle_blocks.dependencyImporter

- Type: function
- Evidence Levels: CONFIRMED
- Signature: (*modules)

**Attributes and Metadata (JSON):**

{
  "callable": true
}

**Additional Topics:** Client-Server Communication, Vehicles

### visual_script_client.vehicle_blocks.errorVScript

- Type: function
- Evidence Levels: CONFIRMED
- Signature: (owner, msg)

**Attributes and Metadata (JSON):**

{
  "callable": true
}

**Additional Topics:** Client-Server Communication, Vehicles

### visual_script_client.vehicle_blocks.isPlayerAccount

- Type: function
- Evidence Levels: CONFIRMED
- Signature: ()

**Attributes and Metadata (JSON):**

{
  "callable": true
}

**Additional Topics:** Client-Server Communication, Vehicles

### visual_script_client.vehicle_blocks.isPlayerAvatar

- Type: function
- Evidence Levels: CONFIRMED
- Signature: ()

**Attributes and Metadata (JSON):**

{
  "callable": true
}

**Additional Topics:** Client-Server Communication, Entities and Components, Vehicles

## Relationships

- visual_script_client.vehicle_blocks.GetVehicleDrownLevel - **INHERITS** -> visual_script.block.Block (Runtime class __bases__)
- visual_script_client.vehicle_blocks.GetVehicleDrownLevel - **INHERITS** -> visual_script.vehicle_blocks.VehicleMeta (Runtime class __bases__)
- visual_script_client.vehicle_blocks.GetVehicleDrownLevel - **DECLARES_METHOD** -> visual_script_client.vehicle_blocks.GetVehicleDrownLevel.blockAspects (Runtime class dictionary)
- visual_script_client.vehicle_blocks.GetVehicleDrownLevel - **DECLARES_METHOD** -> visual_script_client.vehicle_blocks.GetVehicleDrownLevel._getData (Runtime class dictionary)
- visual_script_client.vehicle_blocks.VehicleForwardSpeed - **INHERITS** -> visual_script.vehicle_blocks_bases.VehicleForwardSpeedBase (Runtime class __bases__)
- visual_script_client.vehicle_blocks.VehicleForwardSpeed - **DECLARES_METHOD** -> visual_script_client.vehicle_blocks.VehicleForwardSpeed._execute (Runtime class dictionary)
- visual_script_client.vehicle_blocks.VehicleForwardSpeed - **DECLARES_METHOD** -> visual_script_client.vehicle_blocks.VehicleForwardSpeed.blockAspects (Runtime class dictionary)
- visual_script_client.vehicle_blocks.GetVehicleTier - **INHERITS** -> visual_script.block.Block (Runtime class __bases__)
- visual_script_client.vehicle_blocks.GetVehicleTier - **DECLARES_METHOD** -> visual_script_client.vehicle_blocks.GetVehicleTier._execute (Runtime class dictionary)
- visual_script_client.vehicle_blocks.GetVehicleTier - **DECLARES_METHOD** -> visual_script_client.vehicle_blocks.GetVehicleTier.blockAspects (Runtime class dictionary)
- visual_script_client.vehicle_blocks.OnVehicleHit - **INHERITS** -> visual_script.tunable_event_block.TunableEventBlock (Runtime class __bases__)
- visual_script_client.vehicle_blocks.OnVehicleHit - **INHERITS** -> visual_script.vehicle_blocks.VehicleMeta (Runtime class __bases__)
- visual_script_client.vehicle_blocks.OnVehicleHit - **DECLARES_METHOD** -> visual_script_client.vehicle_blocks.OnVehicleHit.onStartScript (Runtime class dictionary)
- visual_script_client.vehicle_blocks.OnVehicleHit - **DECLARES_METHOD** -> visual_script_client.vehicle_blocks.OnVehicleHit.onFinishScript (Runtime class dictionary)
- visual_script_client.vehicle_blocks.OnVehicleHit - **DECLARES_METHOD** -> visual_script_client.vehicle_blocks.OnVehicleHit.blockAspects (Runtime class dictionary)
- visual_script_client.vehicle_blocks.OnVehicleHit - **DECLARES_METHOD** -> visual_script_client.vehicle_blocks.OnVehicleHit._OnVehicleHit__onVehicleHit (Runtime class dictionary)
- visual_script_client.vehicle_blocks.GetTankOptDevicesHPMod - **INHERITS** -> visual_script.vehicle_blocks_bases.GetTankOptDevicesHPModBase (Runtime class __bases__)
- visual_script_client.vehicle_blocks.GetTankOptDevicesHPMod - **DECLARES_METHOD** -> visual_script_client.vehicle_blocks.GetTankOptDevicesHPMod._execute (Runtime class dictionary)
- visual_script_client.vehicle_blocks.GetTankOptDevicesHPMod - **DECLARES_METHOD** -> visual_script_client.vehicle_blocks.GetTankOptDevicesHPMod.blockAspects (Runtime class dictionary)
- visual_script_client.vehicle_blocks - **IMPORTS** -> random (Runtime module namespace reference)
- visual_script_client.vehicle_blocks.GetTankOptDevicesHPModBase - **INHERITS** -> visual_script.block.Block (Runtime class __bases__)
- visual_script_client.vehicle_blocks.GetTankOptDevicesHPModBase - **INHERITS** -> visual_script.vehicle_blocks.VehicleMeta (Runtime class __bases__)
- visual_script_client.vehicle_blocks.GetTankOptDevicesHPModBase - **DECLARES_METHOD** -> visual_script_client.vehicle_blocks.GetTankOptDevicesHPModBase._execute (Runtime class dictionary)
- visual_script_client.vehicle_blocks.OnAnyVehicleDamaged - **INHERITS** -> visual_script.tunable_event_block.TunableEventBlock (Runtime class __bases__)
- visual_script_client.vehicle_blocks.OnAnyVehicleDamaged - **INHERITS** -> visual_script.vehicle_blocks.VehicleMeta (Runtime class __bases__)
- visual_script_client.vehicle_blocks.OnAnyVehicleDamaged - **DECLARES_METHOD** -> visual_script_client.vehicle_blocks.OnAnyVehicleDamaged.onFinishScript (Runtime class dictionary)
- visual_script_client.vehicle_blocks.OnAnyVehicleDamaged - **DECLARES_METHOD** -> visual_script_client.vehicle_blocks.OnAnyVehicleDamaged._OnAnyVehicleDamaged__onDamageReceived (Runtime class dictionary)
- visual_script_client.vehicle_blocks.OnAnyVehicleDamaged - **DECLARES_METHOD** -> visual_script_client.vehicle_blocks.OnAnyVehicleDamaged.blockIcon (Runtime class dictionary)
- visual_script_client.vehicle_blocks.OnAnyVehicleDamaged - **DECLARES_METHOD** -> visual_script_client.vehicle_blocks.OnAnyVehicleDamaged.blockAspects (Runtime class dictionary)
- visual_script_client.vehicle_blocks.OnAnyVehicleDamaged - **DECLARES_METHOD** -> visual_script_client.vehicle_blocks.OnAnyVehicleDamaged.onStartScript (Runtime class dictionary)
- visual_script_client.vehicle_blocks.ASPECT - **INHERITS** -> __builtin__.object (Runtime class __bases__)
- visual_script_client.vehicle_blocks.NoCrewCriticalBase - **INHERITS** -> visual_script.block.Block (Runtime class __bases__)
- visual_script_client.vehicle_blocks.NoCrewCriticalBase - **INHERITS** -> visual_script.vehicle_blocks.VehicleMeta (Runtime class __bases__)
- visual_script_client.vehicle_blocks.NoCrewCriticalBase - **DECLARES_METHOD** -> visual_script_client.vehicle_blocks.NoCrewCriticalBase._execute (Runtime class dictionary)
- visual_script_client.vehicle_blocks.OptionalDevices - **INHERITS** -> visual_script.vehicle_blocks_bases.OptionalDevicesBase (Runtime class __bases__)
- visual_script_client.vehicle_blocks.OptionalDevices - **DECLARES_METHOD** -> visual_script_client.vehicle_blocks.OptionalDevices._execute (Runtime class dictionary)
- visual_script_client.vehicle_blocks.OptionalDevices - **DECLARES_METHOD** -> visual_script_client.vehicle_blocks.OptionalDevices.blockAspects (Runtime class dictionary)
- visual_script_client.vehicle_blocks.EDITOR_TYPE - **INHERITS** -> __builtin__.object (Runtime class __bases__)
- visual_script_client.vehicle_blocks.NoCrewCritical - **INHERITS** -> visual_script.vehicle_blocks_bases.NoCrewCriticalBase (Runtime class __bases__)
- visual_script_client.vehicle_blocks.NoCrewCritical - **DECLARES_METHOD** -> visual_script_client.vehicle_blocks.NoCrewCritical._execute (Runtime class dictionary)
- visual_script_client.vehicle_blocks.NoCrewCritical - **DECLARES_METHOD** -> visual_script_client.vehicle_blocks.NoCrewCritical.blockAspects (Runtime class dictionary)
- visual_script_client.vehicle_blocks.VehicleRadioDistance - **INHERITS** -> visual_script.vehicle_blocks_bases.VehicleRadioDistanceBase (Runtime class __bases__)
- visual_script_client.vehicle_blocks.VehicleRadioDistance - **DECLARES_METHOD** -> visual_script_client.vehicle_blocks.VehicleRadioDistance._execute (Runtime class dictionary)
- visual_script_client.vehicle_blocks.VehicleRadioDistance - **DECLARES_METHOD** -> visual_script_client.vehicle_blocks.VehicleRadioDistance.blockAspects (Runtime class dictionary)
- visual_script_client.vehicle_blocks.OnAnyVehicleDestroyed - **INHERITS** -> visual_script.tunable_event_block.TunableEventBlock (Runtime class __bases__)
- visual_script_client.vehicle_blocks.OnAnyVehicleDestroyed - **INHERITS** -> visual_script.vehicle_blocks.VehicleMeta (Runtime class __bases__)
- visual_script_client.vehicle_blocks.OnAnyVehicleDestroyed - **DECLARES_METHOD** -> visual_script_client.vehicle_blocks.OnAnyVehicleDestroyed.onFinishScript (Runtime class dictionary)
- visual_script_client.vehicle_blocks.OnAnyVehicleDestroyed - **DECLARES_METHOD** -> visual_script_client.vehicle_blocks.OnAnyVehicleDestroyed.blockIcon (Runtime class dictionary)
- visual_script_client.vehicle_blocks.OnAnyVehicleDestroyed - **DECLARES_METHOD** -> visual_script_client.vehicle_blocks.OnAnyVehicleDestroyed._OnAnyVehicleDestroyed__onVehicleKilled (Runtime class dictionary)
- visual_script_client.vehicle_blocks.OnAnyVehicleDestroyed - **DECLARES_METHOD** -> visual_script_client.vehicle_blocks.OnAnyVehicleDestroyed.blockAspects (Runtime class dictionary)
- visual_script_client.vehicle_blocks.OnAnyVehicleDestroyed - **DECLARES_METHOD** -> visual_script_client.vehicle_blocks.OnAnyVehicleDestroyed.onStartScript (Runtime class dictionary)
- visual_script_client.vehicle_blocks.VehicleClass - **INHERITS** -> visual_script.vehicle_blocks_bases.VehicleClassBase (Runtime class __bases__)
- visual_script_client.vehicle_blocks.VehicleClass - **DECLARES_METHOD** -> visual_script_client.vehicle_blocks.VehicleClass._execute (Runtime class dictionary)
- visual_script_client.vehicle_blocks.VehicleClass - **DECLARES_METHOD** -> visual_script_client.vehicle_blocks.VehicleClass.blockAspects (Runtime class dictionary)
- visual_script_client.vehicle_blocks.IsInHangarBase - **INHERITS** -> visual_script.block.Block (Runtime class __bases__)
- visual_script_client.vehicle_blocks.IsInHangarBase - **DECLARES_METHOD** -> visual_script_client.vehicle_blocks.IsInHangarBase._execute (Runtime class dictionary)
- visual_script_client.vehicle_blocks.NoInnerDeviceDamaged - **INHERITS** -> visual_script.vehicle_blocks_bases.NoInnerDeviceDamagedBase (Runtime class __bases__)
- visual_script_client.vehicle_blocks.NoInnerDeviceDamaged - **DECLARES_METHOD** -> visual_script_client.vehicle_blocks.NoInnerDeviceDamaged._execute (Runtime class dictionary)
- visual_script_client.vehicle_blocks.NoInnerDeviceDamaged - **DECLARES_METHOD** -> visual_script_client.vehicle_blocks.NoInnerDeviceDamaged.blockAspects (Runtime class dictionary)
- visual_script_client.vehicle_blocks.OVERTURN_WARNING_LEVEL - **DECLARES_METHOD** -> visual_script_client.vehicle_blocks.OVERTURN_WARNING_LEVEL.isOverturned (Runtime class dictionary)
- visual_script_client.vehicle_blocks.DROWN_WARNING_LEVEL - **DECLARES_METHOD** -> visual_script_client.vehicle_blocks.DROWN_WARNING_LEVEL.isDrowning (Runtime class dictionary)
- visual_script_client.vehicle_blocks - **IMPORTS** -> EntitySync (Runtime module namespace reference)
- visual_script_client.vehicle_blocks.VehicleClipFullAndReadyBase - **INHERITS** -> visual_script.block.Block (Runtime class __bases__)
- visual_script_client.vehicle_blocks.VehicleClipFullAndReadyBase - **DECLARES_METHOD** -> visual_script_client.vehicle_blocks.VehicleClipFullAndReadyBase._execute (Runtime class dictionary)
- visual_script_client.vehicle_blocks.DrownWarningLevelEnum - **INHERITS** -> visual_script.type.VScriptEnum (Runtime class __bases__)
- visual_script_client.vehicle_blocks.DrownWarningLevelEnum - **DECLARES_METHOD** -> visual_script_client.vehicle_blocks.DrownWarningLevelEnum.slotType (Runtime class dictionary)
- visual_script_client.vehicle_blocks.DrownWarningLevelEnum - **DECLARES_METHOD** -> visual_script_client.vehicle_blocks.DrownWarningLevelEnum.vs_enum (Runtime class dictionary)
- visual_script_client.vehicle_blocks.DrownWarningLevelEnum - **DECLARES_METHOD** -> visual_script_client.vehicle_blocks.DrownWarningLevelEnum.vs_aspects (Runtime class dictionary)
- visual_script_client.vehicle_blocks - **IMPORTS** -> typing (Runtime module namespace reference)
- visual_script_client.vehicle_blocks.OnDiscreteShotDone - **INHERITS** -> visual_script.block.Block (Runtime class __bases__)
- visual_script_client.vehicle_blocks.OnDiscreteShotDone - **INHERITS** -> visual_script.vehicle_blocks.VehicleMeta (Runtime class __bases__)
- visual_script_client.vehicle_blocks.OnDiscreteShotDone - **DECLARES_METHOD** -> visual_script_client.vehicle_blocks.OnDiscreteShotDone._OnDiscreteShotDone__onDiscreteShotDone (Runtime class dictionary)
- visual_script_client.vehicle_blocks.OnDiscreteShotDone - **DECLARES_METHOD** -> visual_script_client.vehicle_blocks.OnDiscreteShotDone._OnDiscreteShotDone__subscribe (Runtime class dictionary)
- visual_script_client.vehicle_blocks.OnDiscreteShotDone - **DECLARES_METHOD** -> visual_script_client.vehicle_blocks.OnDiscreteShotDone._OnDiscreteShotDone__unsubscribe (Runtime class dictionary)
- visual_script_client.vehicle_blocks.OnDiscreteShotDone - **DECLARES_METHOD** -> visual_script_client.vehicle_blocks.OnDiscreteShotDone.blockAspects (Runtime class dictionary)
- visual_script_client.vehicle_blocks - **IMPORTS** -> OwnVehicle (Runtime module namespace reference)
- visual_script_client.vehicle_blocks.VehicleRadioDistanceBase - **INHERITS** -> visual_script.block.Block (Runtime class __bases__)
- visual_script_client.vehicle_blocks.VehicleRadioDistanceBase - **DECLARES_METHOD** -> visual_script_client.vehicle_blocks.VehicleRadioDistanceBase._execute (Runtime class dictionary)
- visual_script_client.vehicle_blocks.GetNearestAliveVehicle - **INHERITS** -> visual_script.block.Block (Runtime class __bases__)
- visual_script_client.vehicle_blocks.GetNearestAliveVehicle - **INHERITS** -> visual_script.vehicle_blocks.VehicleMeta (Runtime class __bases__)
- visual_script_client.vehicle_blocks.GetNearestAliveVehicle - **DECLARES_METHOD** -> visual_script_client.vehicle_blocks.GetNearestAliveVehicle.blockAspects (Runtime class dictionary)
- visual_script_client.vehicle_blocks.GetNearestAliveVehicle - **DECLARES_METHOD** -> visual_script_client.vehicle_blocks.GetNearestAliveVehicle._GetNearestAliveVehicle__checkVehicle (Runtime class dictionary)
- visual_script_client.vehicle_blocks.GetNearestAliveVehicle - **DECLARES_METHOD** -> visual_script_client.vehicle_blocks.GetNearestAliveVehicle._execute (Runtime class dictionary)
- visual_script_client.vehicle_blocks.GetNearestAliveVehicle - **DECLARES_METHOD** -> visual_script_client.vehicle_blocks.GetNearestAliveVehicle.initParams (Runtime class dictionary)
- visual_script_client.vehicle_blocks.GameObjectToVehicle - **INHERITS** -> visual_script.block.Block (Runtime class __bases__)
- visual_script_client.vehicle_blocks.GameObjectToVehicle - **INHERITS** -> visual_script.vehicle_blocks.VehicleMeta (Runtime class __bases__)
- visual_script_client.vehicle_blocks.GameObjectToVehicle - **DECLARES_METHOD** -> visual_script_client.vehicle_blocks.GameObjectToVehicle.blockAspects (Runtime class dictionary)
- visual_script_client.vehicle_blocks.GameObjectToVehicle - **DECLARES_METHOD** -> visual_script_client.vehicle_blocks.GameObjectToVehicle._exec (Runtime class dictionary)
- visual_script_client.vehicle_blocks.OnVehicleShot - **INHERITS** -> visual_script.tunable_event_block.TunableEventBlock (Runtime class __bases__)
- visual_script_client.vehicle_blocks.OnVehicleShot - **INHERITS** -> visual_script.vehicle_blocks.VehicleMeta (Runtime class __bases__)
- visual_script_client.vehicle_blocks.OnVehicleShot - **DECLARES_METHOD** -> visual_script_client.vehicle_blocks.OnVehicleShot.onStartScript (Runtime class dictionary)
- visual_script_client.vehicle_blocks.OnVehicleShot - **DECLARES_METHOD** -> visual_script_client.vehicle_blocks.OnVehicleShot.onFinishScript (Runtime class dictionary)
- visual_script_client.vehicle_blocks.OnVehicleShot - **DECLARES_METHOD** -> visual_script_client.vehicle_blocks.OnVehicleShot.blockAspects (Runtime class dictionary)
- visual_script_client.vehicle_blocks.OnVehicleShot - **DECLARES_METHOD** -> visual_script_client.vehicle_blocks.OnVehicleShot._OnVehicleShot__onVehicleShot (Runtime class dictionary)
- visual_script_client.vehicle_blocks.OptionalDevicesBase - **INHERITS** -> visual_script.block.Block (Runtime class __bases__)
- visual_script_client.vehicle_blocks.OptionalDevicesBase - **INHERITS** -> visual_script.vehicle_blocks.VehicleMeta (Runtime class __bases__)
- visual_script_client.vehicle_blocks.OptionalDevicesBase - **DECLARES_METHOD** -> visual_script_client.vehicle_blocks.OptionalDevicesBase._execute (Runtime class dictionary)
- visual_script_client.vehicle_blocks.GetVehicleLabel - **INHERITS** -> visual_script.block.Block (Runtime class __bases__)
- visual_script_client.vehicle_blocks.GetVehicleLabel - **INHERITS** -> visual_script.vehicle_blocks.VehicleMeta (Runtime class __bases__)
- visual_script_client.vehicle_blocks.GetVehicleLabel - **DECLARES_METHOD** -> visual_script_client.vehicle_blocks.GetVehicleLabel._getLabel (Runtime class dictionary)
- visual_script_client.vehicle_blocks.GetVehicleLabel - **DECLARES_METHOD** -> visual_script_client.vehicle_blocks.GetVehicleLabel.blockAspects (Runtime class dictionary)
- visual_script_client.vehicle_blocks.GetVehicleOverturnLevel - **INHERITS** -> visual_script.block.Block (Runtime class __bases__)
- visual_script_client.vehicle_blocks.GetVehicleOverturnLevel - **INHERITS** -> visual_script.vehicle_blocks.VehicleMeta (Runtime class __bases__)
- visual_script_client.vehicle_blocks.GetVehicleOverturnLevel - **DECLARES_METHOD** -> visual_script_client.vehicle_blocks.GetVehicleOverturnLevel.blockAspects (Runtime class dictionary)
- visual_script_client.vehicle_blocks.GetVehicleOverturnLevel - **DECLARES_METHOD** -> visual_script_client.vehicle_blocks.GetVehicleOverturnLevel._getData (Runtime class dictionary)
- visual_script_client.vehicle_blocks.NoInnerDeviceDamagedBase - **INHERITS** -> visual_script.block.Block (Runtime class __bases__)
- visual_script_client.vehicle_blocks.NoInnerDeviceDamagedBase - **INHERITS** -> visual_script.vehicle_blocks.VehicleMeta (Runtime class __bases__)
- visual_script_client.vehicle_blocks.NoInnerDeviceDamagedBase - **DECLARES_METHOD** -> visual_script_client.vehicle_blocks.NoInnerDeviceDamagedBase._execute (Runtime class dictionary)
- visual_script_client.vehicle_blocks.VehicleClipFullAndReady - **INHERITS** -> visual_script.vehicle_blocks_bases.VehicleClipFullAndReadyBase (Runtime class __bases__)
- visual_script_client.vehicle_blocks.VehicleClipFullAndReady - **DECLARES_METHOD** -> visual_script_client.vehicle_blocks.VehicleClipFullAndReady._execute (Runtime class dictionary)
- visual_script_client.vehicle_blocks.VehicleClipFullAndReady - **DECLARES_METHOD** -> visual_script_client.vehicle_blocks.VehicleClipFullAndReady.blockAspects (Runtime class dictionary)
- visual_script_client.vehicle_blocks.IItemsCache - **INHERITS** -> skeletons.gui.shared.utils.requesters.IRequester (Runtime class __bases__)
- visual_script_client.vehicle_blocks.IItemsCache - **DECLARES_PROPERTY** -> visual_script_client.vehicle_blocks.IItemsCache.waitForSync (Runtime property descriptor)
- visual_script_client.vehicle_blocks.IItemsCache - **DECLARES_PROPERTY** -> visual_script_client.vehicle_blocks.IItemsCache.items (Runtime property descriptor)
- visual_script_client.vehicle_blocks.IItemsCache - **DECLARES_PROPERTY** -> visual_script_client.vehicle_blocks.IItemsCache.compatVehiclesCache (Runtime property descriptor)
- visual_script_client.vehicle_blocks.IItemsCache - **DECLARES_METHOD** -> visual_script_client.vehicle_blocks.IItemsCache.update (Runtime class dictionary)
- visual_script_client.vehicle_blocks.IItemsCache - **DECLARES_METHOD** -> visual_script_client.vehicle_blocks.IItemsCache.fini (Runtime class dictionary)
- visual_script_client.vehicle_blocks.IItemsCache - **DECLARES_METHOD** -> visual_script_client.vehicle_blocks.IItemsCache.init (Runtime class dictionary)
- visual_script_client.vehicle_blocks.IItemsCache - **DECLARES_METHOD** -> visual_script_client.vehicle_blocks.IItemsCache.onDisconnected (Runtime class dictionary)
- visual_script_client.vehicle_blocks.VehicleCooldownEquipmentBase - **INHERITS** -> visual_script.block.Block (Runtime class __bases__)
- visual_script_client.vehicle_blocks.VehicleCooldownEquipmentBase - **DECLARES_METHOD** -> visual_script_client.vehicle_blocks.VehicleCooldownEquipmentBase._execute (Runtime class dictionary)
- visual_script_client.vehicle_blocks.IsInHangar - **INHERITS** -> visual_script.vehicle_blocks_bases.IsInHangarBase (Runtime class __bases__)
- visual_script_client.vehicle_blocks.IsInHangar - **DECLARES_METHOD** -> visual_script_client.vehicle_blocks.IsInHangar._execute (Runtime class dictionary)
- visual_script_client.vehicle_blocks.IsInHangar - **DECLARES_METHOD** -> visual_script_client.vehicle_blocks.IsInHangar.blockAspects (Runtime class dictionary)
- visual_script_client.vehicle_blocks.TunableEventBlock - **INHERITS** -> visual_script.block.Block (Runtime class __bases__)
- visual_script_client.vehicle_blocks.TunableEventBlock - **DECLARES_METHOD** -> visual_script_client.vehicle_blocks.TunableEventBlock._push (Runtime class dictionary)
- visual_script_client.vehicle_blocks.TunableEventBlock - **DECLARES_METHOD** -> visual_script_client.vehicle_blocks.TunableEventBlock.validate (Runtime class dictionary)
- visual_script_client.vehicle_blocks.TunableEventBlock - **DECLARES_METHOD** -> visual_script_client.vehicle_blocks.TunableEventBlock._isReady (Runtime class dictionary)
- visual_script_client.vehicle_blocks.TunableEventBlock - **DECLARES_METHOD** -> visual_script_client.vehicle_blocks.TunableEventBlock.eventProcessor (Runtime class dictionary)
- visual_script_client.vehicle_blocks.Block - **INHERITS** -> visual_script.block.Meta (Runtime class __bases__)
- visual_script_client.vehicle_blocks.Block - **DECLARES_METHOD** -> visual_script_client.vehicle_blocks.Block._getInitParams (Runtime class dictionary)
- visual_script_client.vehicle_blocks.Block - **DECLARES_METHOD** -> visual_script_client.vehicle_blocks.Block.isOnStartScriptCallRequired (Runtime class dictionary)
- visual_script_client.vehicle_blocks.Block - **DECLARES_METHOD** -> visual_script_client.vehicle_blocks.Block.onStartScript (Runtime class dictionary)
- visual_script_client.vehicle_blocks.Block - **DECLARES_METHOD** -> visual_script_client.vehicle_blocks.Block.blockId (Runtime class dictionary)
- visual_script_client.vehicle_blocks.Block - **DECLARES_METHOD** -> visual_script_client.vehicle_blocks.Block._makeEventInputSlot (Runtime class dictionary)
- visual_script_client.vehicle_blocks.Block - **DECLARES_METHOD** -> visual_script_client.vehicle_blocks.Block.validateAllRequired (Runtime class dictionary)
- visual_script_client.vehicle_blocks.Block - **DECLARES_METHOD** -> visual_script_client.vehicle_blocks.Block.isOnFinishScriptCallRequired (Runtime class dictionary)
- visual_script_client.vehicle_blocks.Block - **DECLARES_METHOD** -> visual_script_client.vehicle_blocks.Block.validate (Runtime class dictionary)
- visual_script_client.vehicle_blocks.Block - **DECLARES_METHOD** -> visual_script_client.vehicle_blocks.Block._writeLog (Runtime class dictionary)
- visual_script_client.vehicle_blocks.Block - **DECLARES_METHOD** -> visual_script_client.vehicle_blocks.Block._makeEventOutputSlot (Runtime class dictionary)
- visual_script_client.vehicle_blocks.Block - **DECLARES_METHOD** -> visual_script_client.vehicle_blocks.Block.planName (Runtime class dictionary)
- visual_script_client.vehicle_blocks.Block - **DECLARES_METHOD** -> visual_script_client.vehicle_blocks.Block._makeDataOutputSlot (Runtime class dictionary)
- visual_script_client.vehicle_blocks.Block - **DECLARES_METHOD** -> visual_script_client.vehicle_blocks.Block._getSlots (Runtime class dictionary)
- visual_script_client.vehicle_blocks.Block - **DECLARES_METHOD** -> visual_script_client.vehicle_blocks.Block._makeDataInputSlot (Runtime class dictionary)
- visual_script_client.vehicle_blocks.Block - **DECLARES_METHOD** -> visual_script_client.vehicle_blocks.Block.onFinishScript (Runtime class dictionary)
- visual_script_client.vehicle_blocks.Block - **DECLARES_METHOD** -> visual_script_client.vehicle_blocks.Block.captionText (Runtime class dictionary)
- visual_script_client.vehicle_blocks.VehicleCooldownEquipment - **INHERITS** -> visual_script.vehicle_blocks_bases.VehicleCooldownEquipmentBase (Runtime class __bases__)
- visual_script_client.vehicle_blocks.VehicleCooldownEquipment - **DECLARES_METHOD** -> visual_script_client.vehicle_blocks.VehicleCooldownEquipment._execute (Runtime class dictionary)
- visual_script_client.vehicle_blocks.VehicleCooldownEquipment - **DECLARES_METHOD** -> visual_script_client.vehicle_blocks.VehicleCooldownEquipment.blockAspects (Runtime class dictionary)
- visual_script_client.vehicle_blocks.GetAnyVehicle - **INHERITS** -> visual_script.block.Block (Runtime class __bases__)
- visual_script_client.vehicle_blocks.GetAnyVehicle - **INHERITS** -> visual_script.vehicle_blocks.VehicleMeta (Runtime class __bases__)
- visual_script_client.vehicle_blocks.GetAnyVehicle - **DECLARES_METHOD** -> visual_script_client.vehicle_blocks.GetAnyVehicle.blockAspects (Runtime class dictionary)
- visual_script_client.vehicle_blocks.GetAnyVehicle - **DECLARES_METHOD** -> visual_script_client.vehicle_blocks.GetAnyVehicle._execute (Runtime class dictionary)
- visual_script_client.vehicle_blocks.GetAnyVehicle - **DECLARES_METHOD** -> visual_script_client.vehicle_blocks.GetAnyVehicle._GetAnyVehicle__checkVehicle (Runtime class dictionary)
- visual_script_client.vehicle_blocks.GetAnyVehicle - **DECLARES_METHOD** -> visual_script_client.vehicle_blocks.GetAnyVehicle.initParams (Runtime class dictionary)
- visual_script_client.vehicle_blocks.VehicleRespawnComponent - **INHERITS** -> script_component.DynamicScriptComponent.DynamicScriptComponent (Runtime class __bases__)
- visual_script_client.vehicle_blocks.VehicleRespawnComponent - **DECLARES_METHOD** -> visual_script_client.vehicle_blocks.VehicleRespawnComponent._explodeVehicleBeforeRespawn (Runtime class dictionary)
- visual_script_client.vehicle_blocks.VehicleRespawnComponent - **DECLARES_METHOD** -> visual_script_client.vehicle_blocks.VehicleRespawnComponent.set_respawnState (Runtime class dictionary)
- visual_script_client.vehicle_blocks.VehicleRespawnComponent - **DECLARES_METHOD** -> visual_script_client.vehicle_blocks.VehicleRespawnComponent.waitForRespawnReadiness (Runtime class dictionary)
- visual_script_client.vehicle_blocks.VehicleRespawnComponent - **DECLARES_METHOD** -> visual_script_client.vehicle_blocks.VehicleRespawnComponent.chooseSpawnGroup (Runtime class dictionary)
- visual_script_client.vehicle_blocks.VehicleRespawnComponent - **DECLARES_METHOD** -> visual_script_client.vehicle_blocks.VehicleRespawnComponent._respawnVehicle (Runtime class dictionary)
- visual_script_client.vehicle_blocks.VehicleRespawnComponent - **DECLARES_METHOD** -> visual_script_client.vehicle_blocks.VehicleRespawnComponent.onDestroy (Runtime class dictionary)
- visual_script_client.vehicle_blocks.VehicleRespawnComponent - **DECLARES_METHOD** -> visual_script_client.vehicle_blocks.VehicleRespawnComponent.onSetSpawnTime (Runtime class dictionary)
- visual_script_client.vehicle_blocks.VehicleRespawnComponent - **DECLARES_METHOD** -> visual_script_client.vehicle_blocks.VehicleRespawnComponent._onVehicleAppeared (Runtime class dictionary)
- visual_script_client.vehicle_blocks.VehicleRespawnComponent - **DECLARES_METHOD** -> visual_script_client.vehicle_blocks.VehicleRespawnComponent.onVehicleRespawned (Runtime class dictionary)
- visual_script_client.vehicle_blocks.VehicleRespawnComponent - **DECLARES_METHOD** -> visual_script_client.vehicle_blocks.VehicleRespawnComponent.set_spawnTime (Runtime class dictionary)
- visual_script_client.vehicle_blocks.VScriptEnum - **INHERITS** -> __builtin__.object (Runtime class __bases__)
- visual_script_client.vehicle_blocks.VScriptEnum - **DECLARES_METHOD** -> visual_script_client.vehicle_blocks.VScriptEnum.slotType (Runtime class dictionary)
- visual_script_client.vehicle_blocks.VScriptEnum - **DECLARES_METHOD** -> visual_script_client.vehicle_blocks.VScriptEnum.vs_enum (Runtime class dictionary)
- visual_script_client.vehicle_blocks.VScriptEnum - **DECLARES_METHOD** -> visual_script_client.vehicle_blocks.VScriptEnum._vs_collectEnumEntries (Runtime class dictionary)
- visual_script_client.vehicle_blocks.VScriptEnum - **DECLARES_METHOD** -> visual_script_client.vehicle_blocks.VScriptEnum.vs_name (Runtime class dictionary)
- visual_script_client.vehicle_blocks.VScriptEnum - **DECLARES_METHOD** -> visual_script_client.vehicle_blocks.VScriptEnum.vs_aspects (Runtime class dictionary)
- visual_script_client.vehicle_blocks.InitParam - **INHERITS** -> __builtin__.object (Runtime class __bases__)
- visual_script_client.vehicle_blocks.IsVehicleBurning - **INHERITS** -> visual_script.block.Block (Runtime class __bases__)
- visual_script_client.vehicle_blocks.IsVehicleBurning - **INHERITS** -> visual_script.vehicle_blocks.VehicleMeta (Runtime class __bases__)
- visual_script_client.vehicle_blocks.IsVehicleBurning - **DECLARES_METHOD** -> visual_script_client.vehicle_blocks.IsVehicleBurning.blockAspects (Runtime class dictionary)
- visual_script_client.vehicle_blocks.IsVehicleBurning - **DECLARES_METHOD** -> visual_script_client.vehicle_blocks.IsVehicleBurning._exec (Runtime class dictionary)
- visual_script_client.vehicle_blocks.OnVehicleCollided - **INHERITS** -> visual_script.block.Block (Runtime class __bases__)
- visual_script_client.vehicle_blocks.OnVehicleCollided - **INHERITS** -> visual_script.vehicle_blocks.VehicleMeta (Runtime class __bases__)
- visual_script_client.vehicle_blocks.OnVehicleCollided - **DECLARES_METHOD** -> visual_script_client.vehicle_blocks.OnVehicleCollided._onVehicleCollided (Runtime class dictionary)
- visual_script_client.vehicle_blocks.OnVehicleCollided - **DECLARES_METHOD** -> visual_script_client.vehicle_blocks.OnVehicleCollided.onStartScript (Runtime class dictionary)
- visual_script_client.vehicle_blocks.OnVehicleCollided - **DECLARES_METHOD** -> visual_script_client.vehicle_blocks.OnVehicleCollided.onFinishScript (Runtime class dictionary)
- visual_script_client.vehicle_blocks.OnVehicleCollided - **DECLARES_METHOD** -> visual_script_client.vehicle_blocks.OnVehicleCollided.blockAspects (Runtime class dictionary)
- visual_script_client.vehicle_blocks.VehicleMeta - **INHERITS** -> visual_script.block.Meta (Runtime class __bases__)
- visual_script_client.vehicle_blocks.VehicleMeta - **DECLARES_METHOD** -> visual_script_client.vehicle_blocks.VehicleMeta.blockCategory (Runtime class dictionary)
- visual_script_client.vehicle_blocks.VehicleMeta - **DECLARES_METHOD** -> visual_script_client.vehicle_blocks.VehicleMeta.blockColor (Runtime class dictionary)
- visual_script_client.vehicle_blocks.VehicleMeta - **DECLARES_METHOD** -> visual_script_client.vehicle_blocks.VehicleMeta.blockIcon (Runtime class dictionary)
- visual_script_client.vehicle_blocks.OverturnWarningLevelEnum - **INHERITS** -> visual_script.type.VScriptEnum (Runtime class __bases__)
- visual_script_client.vehicle_blocks.OverturnWarningLevelEnum - **DECLARES_METHOD** -> visual_script_client.vehicle_blocks.OverturnWarningLevelEnum.slotType (Runtime class dictionary)
- visual_script_client.vehicle_blocks.OverturnWarningLevelEnum - **DECLARES_METHOD** -> visual_script_client.vehicle_blocks.OverturnWarningLevelEnum.vs_enum (Runtime class dictionary)
- visual_script_client.vehicle_blocks.OverturnWarningLevelEnum - **DECLARES_METHOD** -> visual_script_client.vehicle_blocks.OverturnWarningLevelEnum.vs_aspects (Runtime class dictionary)
- visual_script_client.vehicle_blocks.VehicleClassBase - **INHERITS** -> visual_script.block.Block (Runtime class __bases__)
- visual_script_client.vehicle_blocks.VehicleClassBase - **INHERITS** -> visual_script.vehicle_blocks.VehicleMeta (Runtime class __bases__)
- visual_script_client.vehicle_blocks.VehicleClassBase - **DECLARES_METHOD** -> visual_script_client.vehicle_blocks.VehicleClassBase._execute (Runtime class dictionary)
- visual_script_client.vehicle_blocks - **IMPORTS** -> weakref (Runtime module namespace reference)
- visual_script_client.vehicle_blocks - **IMPORTS** -> helpers.dependency (Runtime module namespace reference)
- visual_script_client.vehicle_blocks.SLOT_TYPE - **INHERITS** -> __builtin__.object (Runtime class __bases__)
- visual_script_client.vehicle_blocks.VehicleMaxSpeed - **INHERITS** -> visual_script.block.Block (Runtime class __bases__)
- visual_script_client.vehicle_blocks.VehicleMaxSpeed - **INHERITS** -> visual_script.vehicle_blocks.VehicleMeta (Runtime class __bases__)
- visual_script_client.vehicle_blocks.VehicleMaxSpeed - **DECLARES_METHOD** -> visual_script_client.vehicle_blocks.VehicleMaxSpeed._execute (Runtime class dictionary)
- visual_script_client.vehicle_blocks.VehicleMaxSpeed - **DECLARES_METHOD** -> visual_script_client.vehicle_blocks.VehicleMaxSpeed.blockAspects (Runtime class dictionary)
- visual_script_client.vehicle_blocks - **IMPORTS** -> BigWorld (Runtime module namespace reference)
- visual_script_client.vehicle_blocks.VehicleForwardSpeedBase - **INHERITS** -> visual_script.block.Block (Runtime class __bases__)
- visual_script_client.vehicle_blocks.VehicleForwardSpeedBase - **INHERITS** -> visual_script.vehicle_blocks.VehicleMeta (Runtime class __bases__)
- visual_script_client.vehicle_blocks.VehicleForwardSpeedBase - **DECLARES_METHOD** -> visual_script_client.vehicle_blocks.VehicleForwardSpeedBase._execute (Runtime class dictionary)
- visual_script_client.vehicle_blocks.GunTypeInfoBase - **INHERITS** -> visual_script.block.Block (Runtime class __bases__)
- visual_script_client.vehicle_blocks.GunTypeInfoBase - **INHERITS** -> visual_script.vehicle_blocks.VehicleMeta (Runtime class __bases__)
- visual_script_client.vehicle_blocks.GunTypeInfoBase - **DECLARES_METHOD** -> visual_script_client.vehicle_blocks.GunTypeInfoBase._execute (Runtime class dictionary)
- visual_script_client.vehicle_blocks.GunTypeInfo - **INHERITS** -> visual_script.vehicle_blocks_bases.GunTypeInfoBase (Runtime class __bases__)
- visual_script_client.vehicle_blocks.GunTypeInfo - **DECLARES_METHOD** -> visual_script_client.vehicle_blocks.GunTypeInfo._execute (Runtime class dictionary)
- visual_script_client.vehicle_blocks.GunTypeInfo - **DECLARES_METHOD** -> visual_script_client.vehicle_blocks.GunTypeInfo.blockAspects (Runtime class dictionary)
- visual_script_client.vehicle_blocks.OnAnyVehicleRespawned - **INHERITS** -> visual_script.tunable_event_block.TunableEventBlock (Runtime class __bases__)
- visual_script_client.vehicle_blocks.OnAnyVehicleRespawned - **INHERITS** -> visual_script.vehicle_blocks.VehicleMeta (Runtime class __bases__)
- visual_script_client.vehicle_blocks.OnAnyVehicleRespawned - **DECLARES_METHOD** -> visual_script_client.vehicle_blocks.OnAnyVehicleRespawned.onFinishScript (Runtime class dictionary)
- visual_script_client.vehicle_blocks.OnAnyVehicleRespawned - **DECLARES_METHOD** -> visual_script_client.vehicle_blocks.OnAnyVehicleRespawned.blockIcon (Runtime class dictionary)
- visual_script_client.vehicle_blocks.OnAnyVehicleRespawned - **DECLARES_METHOD** -> visual_script_client.vehicle_blocks.OnAnyVehicleRespawned.blockAspects (Runtime class dictionary)
- visual_script_client.vehicle_blocks.OnAnyVehicleRespawned - **DECLARES_METHOD** -> visual_script_client.vehicle_blocks.OnAnyVehicleRespawned.onStartScript (Runtime class dictionary)
- visual_script_client.vehicle_blocks.OnAnyVehicleRespawned - **DECLARES_METHOD** -> visual_script_client.vehicle_blocks.OnAnyVehicleRespawned._vehicleRespawnHandler (Runtime class dictionary)