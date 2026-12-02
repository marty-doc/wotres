# visual_script_client.player_blocks

- **Source:** REPL
- **Source Status:** CONFIRMED
- **Topic:** Client-Server Communication
- **Identifier:** REPL://module/visual_script_client.player_blocks
- **Objects:** 213
- **Updated:** 2026-12-02 11:23:37

## Objects

### visual_script_client.player_blocks

- Type: module
- Evidence Levels: CONFIRMED

**Representation:**

scripts/client/visual_script_client/player_blocks.pyc

**Attributes and Metadata (JSON):**

{
  "attribute_count": 70, 
  "attribute_names": [
    "ASPECT", 
    "Avatar", 
    "BigWorld", 
    "Block", 
    "CTRL_MODES", 
    "DEFAULT_GUN_INSTALLATION_INDEX", 
    "EDITOR_TYPE", 
    "EQUIPMENT_STAGES", 
    "GetPlayerEquipmentState", 
    "GetPlayerEquipments", 
    "GetPlayerGunDispersionAngles", 
    "GetPlayerGunMarkerInfo", 
    "GetPlayerShellsState", 
    "GetPlayerVehicleDeviceState", 
    "GetPlayerVehicleGun", 
    "GetPlayerVehicleTankmanState", 
    "InitParam", 
    "IsControlModeActive", 
    "Meta", 
    "OnGunMarkerPenetrationStateChanged", 
    "OnPlayerAutoAim", 
    "OnPlayerControlModeChange", 
    "OnPlayerMoveVehicle", 
    "OnPlayerSPGMode", 
    "OnPlayerShotHit", 
    "OnPlayerShotMissed", 
    "OnPlayerSnipeMode", 
    "OnPlayerUsedAOEEquipment", 
    "OnPlayerVehicleAreaTrigger", 
    "OnPlayerVehicleContinuousBurstStart", 
    "OnPlayerVehicleContinuousBurstStop", 
    "OnPlayerVehicleDetectEnemy", 
    "OnPlayerVehicleDeviceCrit", 
    "OnPlayerVehicleDiscreteShoot", 
    "OnPlayerVehicleFireEvent", 
    "OnPlayerVehicleStun", 
    "OnPlayerVehicleTankmanEvent", 
    "OnShowTracer", 
    "OnVehicleSixthSenseActivated", 
    "PlayerControlMode", 
    "PlayerEventMeta", 
    "PlayerMeta", 
    "SLOT_TYPE", 
    "Stage", 
    "TriggerListener", 
    "TriggersManager", 
    "TunableEventBlock", 
    "TunablePlayerVehicleEventBlock", 
    "VScriptEnum", 
    "absolute_import", 
    "arrayOf", 
    "buildStrKeysValue", 
    "dependencyImporter", 
    "equipment_ctrl", 
    "errorVScript", 
    "getPartName", 
    "getPartNames", 
    "getPartState", 
    "gun_marker_ctrl", 
    "helpers", 
    "isMainGunInstallation", 
    "typing", 
    "vehicles", 
    "weakref"
  ]
}

**Additional Topics:** Equipment and Consumables

### visual_script_client.player_blocks.ASPECT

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

**Additional Topics:** Equipment and Consumables

### visual_script_client.player_blocks.Block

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

**Additional Topics:** Equipment and Consumables

### visual_script_client.player_blocks.Block._getInitParams

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "visual_script_client.player_blocks.Block"
}

**Additional Topics:** Equipment and Consumables

### visual_script_client.player_blocks.Block._getSlots

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "visual_script_client.player_blocks.Block"
}

**Additional Topics:** Equipment and Consumables

### visual_script_client.player_blocks.Block._makeDataInputSlot

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "visual_script_client.player_blocks.Block"
}

**Additional Topics:** Equipment and Consumables, Controls and Input

### visual_script_client.player_blocks.Block._makeDataOutputSlot

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, name, slotType, fun)

**Attributes and Metadata (JSON):**

{
  "owner_class": "visual_script_client.player_blocks.Block"
}

**Additional Topics:** Equipment and Consumables

### visual_script_client.player_blocks.Block._makeEventInputSlot

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, name, fun)

**Attributes and Metadata (JSON):**

{
  "owner_class": "visual_script_client.player_blocks.Block"
}

**Additional Topics:** Equipment and Consumables, Events and Handlers, Controls and Input

### visual_script_client.player_blocks.Block._makeEventOutputSlot

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, name)

**Attributes and Metadata (JSON):**

{
  "owner_class": "visual_script_client.player_blocks.Block"
}

**Additional Topics:** Equipment and Consumables, Events and Handlers

### visual_script_client.player_blocks.Block._writeLog

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, msg)

**Attributes and Metadata (JSON):**

{
  "owner_class": "visual_script_client.player_blocks.Block"
}

**Additional Topics:** Equipment and Consumables

### visual_script_client.player_blocks.Block.blockId

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "visual_script_client.player_blocks.Block"
}

**Additional Topics:** Equipment and Consumables

### visual_script_client.player_blocks.Block.captionText

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "visual_script_client.player_blocks.Block"
}

**Additional Topics:** Equipment and Consumables, Localization and Text

### visual_script_client.player_blocks.Block.isOnFinishScriptCallRequired

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (cls)

**Attributes and Metadata (JSON):**

{
  "owner_class": "visual_script_client.player_blocks.Block"
}

**Additional Topics:** Equipment and Consumables

### visual_script_client.player_blocks.Block.isOnStartScriptCallRequired

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (cls)

**Attributes and Metadata (JSON):**

{
  "owner_class": "visual_script_client.player_blocks.Block"
}

**Additional Topics:** Equipment and Consumables

### visual_script_client.player_blocks.Block.onFinishScript

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "visual_script_client.player_blocks.Block"
}

**Additional Topics:** Equipment and Consumables

### visual_script_client.player_blocks.Block.onStartScript

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "visual_script_client.player_blocks.Block"
}

**Additional Topics:** Equipment and Consumables

### visual_script_client.player_blocks.Block.planName

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "visual_script_client.player_blocks.Block"
}

**Additional Topics:** Equipment and Consumables

### visual_script_client.player_blocks.Block.validate

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "visual_script_client.player_blocks.Block"
}

**Additional Topics:** Equipment and Consumables, Security and Validation

### visual_script_client.player_blocks.Block.validateAllRequired

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "visual_script_client.player_blocks.Block"
}

**Additional Topics:** Equipment and Consumables, Security and Validation

### visual_script_client.player_blocks.DEFAULT_GUN_INSTALLATION_INDEX

- Type: constant
- Evidence Levels: CONFIRMED

**Representation:**

0

**Attributes and Metadata (JSON):**

{
  "value_type": "__builtin__.int"
}

**Additional Topics:** Equipment and Consumables

### visual_script_client.player_blocks.EDITOR_TYPE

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

**Additional Topics:** Equipment and Consumables

### visual_script_client.player_blocks.EQUIPMENT_STAGES

- Type: class
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "attribute_count": 16, 
  "attribute_names": [
    "ACTIVE", 
    "ALL", 
    "COOLDOWN", 
    "DEPLOYING", 
    "EXHAUSTED", 
    "INTERRUPTED", 
    "NOT_RUNNING", 
    "PREPARING", 
    "READY", 
    "SHARED_COOLDOWN", 
    "STARTUP_COOLDOWN", 
    "UNAVAILABLE", 
    "WAIT_FOR_CHOICE", 
    "toString"
  ], 
  "bases": []
}

**Additional Topics:** Equipment and Consumables

### visual_script_client.player_blocks.EQUIPMENT_STAGES.toString

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (cls, value)

**Attributes and Metadata (JSON):**

{
  "owner_class": "visual_script_client.player_blocks.EQUIPMENT_STAGES"
}

**Additional Topics:** Equipment and Consumables

### visual_script_client.player_blocks.GetPlayerEquipmentState

- Type: class
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "attribute_count": 11, 
  "attribute_names": [
    "_canBeActivated", 
    "_equipment", 
    "_getIsReady", 
    "_getPrevStage", 
    "_getStage", 
    "_getTotalTime", 
    "_isAvailableToUse", 
    "_isEquipped"
  ], 
  "bases": [
    "visual_script.block.Block", 
    "visual_script_client.player_blocks.PlayerMeta"
  ]
}

**Additional Topics:** Equipment and Consumables

### visual_script_client.player_blocks.GetPlayerEquipmentState._canBeActivated

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "visual_script_client.player_blocks.GetPlayerEquipmentState"
}

**Additional Topics:** Equipment and Consumables

### visual_script_client.player_blocks.GetPlayerEquipmentState._equipment

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "visual_script_client.player_blocks.GetPlayerEquipmentState"
}

**Additional Topics:** Equipment and Consumables

### visual_script_client.player_blocks.GetPlayerEquipmentState._getIsReady

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "visual_script_client.player_blocks.GetPlayerEquipmentState"
}

**Additional Topics:** Equipment and Consumables

### visual_script_client.player_blocks.GetPlayerEquipmentState._getPrevStage

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "visual_script_client.player_blocks.GetPlayerEquipmentState"
}

**Additional Topics:** Equipment and Consumables

### visual_script_client.player_blocks.GetPlayerEquipmentState._getStage

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "visual_script_client.player_blocks.GetPlayerEquipmentState"
}

**Additional Topics:** Equipment and Consumables

### visual_script_client.player_blocks.GetPlayerEquipmentState._getTotalTime

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "visual_script_client.player_blocks.GetPlayerEquipmentState"
}

**Additional Topics:** Equipment and Consumables

### visual_script_client.player_blocks.GetPlayerEquipmentState._isAvailableToUse

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "visual_script_client.player_blocks.GetPlayerEquipmentState"
}

**Additional Topics:** Equipment and Consumables

### visual_script_client.player_blocks.GetPlayerEquipmentState._isEquipped

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "visual_script_client.player_blocks.GetPlayerEquipmentState"
}

**Additional Topics:** Equipment and Consumables

### visual_script_client.player_blocks.GetPlayerEquipments

- Type: class
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "attribute_count": 4, 
  "attribute_names": [
    "_getEquipments"
  ], 
  "bases": [
    "visual_script.block.Block", 
    "visual_script_client.player_blocks.PlayerMeta"
  ]
}

**Additional Topics:** Equipment and Consumables

### visual_script_client.player_blocks.GetPlayerEquipments._getEquipments

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "visual_script_client.player_blocks.GetPlayerEquipments"
}

**Additional Topics:** Equipment and Consumables

### visual_script_client.player_blocks.GetPlayerGunDispersionAngles

- Type: class
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "attribute_count": 5, 
  "attribute_names": [
    "_getCurrentDispersions", 
    "_getIdealDispersion"
  ], 
  "bases": [
    "visual_script.block.Block", 
    "visual_script_client.player_blocks.PlayerMeta"
  ]
}

**Additional Topics:** Aiming and Accuracy, Equipment and Consumables

### visual_script_client.player_blocks.GetPlayerGunDispersionAngles._getCurrentDispersions

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "visual_script_client.player_blocks.GetPlayerGunDispersionAngles"
}

**Additional Topics:** Aiming and Accuracy, Equipment and Consumables

### visual_script_client.player_blocks.GetPlayerGunDispersionAngles._getIdealDispersion

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "visual_script_client.player_blocks.GetPlayerGunDispersionAngles"
}

**Additional Topics:** Aiming and Accuracy, Equipment and Consumables

### visual_script_client.player_blocks.GetPlayerGunMarkerInfo

- Type: class
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "attribute_count": 7, 
  "attribute_names": [
    "_getDirection", 
    "_getPosition", 
    "_getSize", 
    "_markerInfo"
  ], 
  "bases": [
    "visual_script.block.Block", 
    "visual_script_client.player_blocks.PlayerMeta"
  ]
}

**Additional Topics:** Aiming and Accuracy, Equipment and Consumables, Battle Interface and HUD, Turrets and Guns

### visual_script_client.player_blocks.GetPlayerGunMarkerInfo._getDirection

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "visual_script_client.player_blocks.GetPlayerGunMarkerInfo"
}

**Additional Topics:** Aiming and Accuracy, Equipment and Consumables, Battle Interface and HUD, Turrets and Guns

### visual_script_client.player_blocks.GetPlayerGunMarkerInfo._getPosition

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "visual_script_client.player_blocks.GetPlayerGunMarkerInfo"
}

**Additional Topics:** Aiming and Accuracy, Equipment and Consumables, Battle Interface and HUD, Turrets and Guns

### visual_script_client.player_blocks.GetPlayerGunMarkerInfo._getSize

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "visual_script_client.player_blocks.GetPlayerGunMarkerInfo"
}

**Additional Topics:** Aiming and Accuracy, Equipment and Consumables, Battle Interface and HUD, Turrets and Guns

### visual_script_client.player_blocks.GetPlayerGunMarkerInfo._markerInfo

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "visual_script_client.player_blocks.GetPlayerGunMarkerInfo"
}

**Additional Topics:** Aiming and Accuracy, Equipment and Consumables, Battle Interface and HUD, Turrets and Guns

### visual_script_client.player_blocks.GetPlayerShellsState

- Type: class
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "attribute_count": 5, 
  "attribute_names": [
    "_curLoadPercentLeft", 
    "_shells"
  ], 
  "bases": [
    "visual_script.block.Block", 
    "visual_script_client.player_blocks.PlayerMeta"
  ]
}

**Additional Topics:** Ballistics and Shells, Equipment and Consumables

### visual_script_client.player_blocks.GetPlayerShellsState._curLoadPercentLeft

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "visual_script_client.player_blocks.GetPlayerShellsState"
}

**Additional Topics:** Ballistics and Shells, Equipment and Consumables

### visual_script_client.player_blocks.GetPlayerShellsState._shells

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "visual_script_client.player_blocks.GetPlayerShellsState"
}

**Additional Topics:** Ballistics and Shells, Equipment and Consumables

### visual_script_client.player_blocks.GetPlayerVehicleDeviceState

- Type: class
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "attribute_count": 6, 
  "attribute_names": [
    "_execHasDevice", 
    "_execState", 
    "blockAspects"
  ], 
  "bases": [
    "visual_script.block.Block", 
    "visual_script_client.player_blocks.PlayerMeta"
  ]
}

**Additional Topics:** Equipment and Consumables, Vehicles

### visual_script_client.player_blocks.GetPlayerVehicleDeviceState._execHasDevice

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "visual_script_client.player_blocks.GetPlayerVehicleDeviceState"
}

**Additional Topics:** Equipment and Consumables, Vehicles

### visual_script_client.player_blocks.GetPlayerVehicleDeviceState._execState

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "visual_script_client.player_blocks.GetPlayerVehicleDeviceState"
}

**Additional Topics:** Equipment and Consumables, Vehicles

### visual_script_client.player_blocks.GetPlayerVehicleDeviceState.blockAspects

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (cls)

**Attributes and Metadata (JSON):**

{
  "owner_class": "visual_script_client.player_blocks.GetPlayerVehicleDeviceState"
}

**Additional Topics:** Equipment and Consumables, Vehicles

### visual_script_client.player_blocks.GetPlayerVehicleGun

- Type: class
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "attribute_count": 5, 
  "attribute_names": [
    "_getGunDirection", 
    "_getGunPosition"
  ], 
  "bases": [
    "visual_script.block.Block", 
    "visual_script_client.player_blocks.PlayerMeta"
  ]
}

**Additional Topics:** Equipment and Consumables, Vehicles

### visual_script_client.player_blocks.GetPlayerVehicleGun._getGunDirection

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "visual_script_client.player_blocks.GetPlayerVehicleGun"
}

**Additional Topics:** Equipment and Consumables, Vehicles

### visual_script_client.player_blocks.GetPlayerVehicleGun._getGunPosition

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "visual_script_client.player_blocks.GetPlayerVehicleGun"
}

**Additional Topics:** Equipment and Consumables, Vehicles

### visual_script_client.player_blocks.GetPlayerVehicleTankmanState

- Type: class
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "attribute_count": 6, 
  "attribute_names": [
    "_execHasTankman", 
    "_execState", 
    "blockAspects"
  ], 
  "bases": [
    "visual_script.block.Block", 
    "visual_script_client.player_blocks.PlayerMeta"
  ]
}

**Additional Topics:** Vehicles, Equipment and Consumables

### visual_script_client.player_blocks.GetPlayerVehicleTankmanState._execHasTankman

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "visual_script_client.player_blocks.GetPlayerVehicleTankmanState"
}

**Additional Topics:** Vehicles, Equipment and Consumables

### visual_script_client.player_blocks.GetPlayerVehicleTankmanState._execState

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "visual_script_client.player_blocks.GetPlayerVehicleTankmanState"
}

**Additional Topics:** Vehicles, Equipment and Consumables

### visual_script_client.player_blocks.GetPlayerVehicleTankmanState.blockAspects

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (cls)

**Attributes and Metadata (JSON):**

{
  "owner_class": "visual_script_client.player_blocks.GetPlayerVehicleTankmanState"
}

**Additional Topics:** Vehicles, Equipment and Consumables

### visual_script_client.player_blocks.InitParam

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

**Additional Topics:** Equipment and Consumables

### visual_script_client.player_blocks.IsControlModeActive

- Type: class
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "attribute_count": 5, 
  "attribute_names": [
    "_IsControlModeActive__execute", 
    "blockAspects"
  ], 
  "bases": [
    "visual_script.block.Block", 
    "visual_script_client.player_blocks.PlayerEventMeta"
  ]
}

**Additional Topics:** Battle Modes and Scenarios, Equipment and Consumables

### visual_script_client.player_blocks.IsControlModeActive._IsControlModeActive__execute

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "visual_script_client.player_blocks.IsControlModeActive"
}

**Additional Topics:** Battle Modes and Scenarios, Equipment and Consumables

### visual_script_client.player_blocks.IsControlModeActive.blockAspects

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (cls)

**Attributes and Metadata (JSON):**

{
  "owner_class": "visual_script_client.player_blocks.IsControlModeActive"
}

**Additional Topics:** Battle Modes and Scenarios, Equipment and Consumables

### visual_script_client.player_blocks.Meta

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

**Additional Topics:** Equipment and Consumables

### visual_script_client.player_blocks.Meta.blockAspects

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (cls)

**Attributes and Metadata (JSON):**

{
  "owner_class": "visual_script_client.player_blocks.Meta"
}

**Additional Topics:** Equipment and Consumables

### visual_script_client.player_blocks.Meta.blockCategory

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (cls)

**Attributes and Metadata (JSON):**

{
  "owner_class": "visual_script_client.player_blocks.Meta"
}

**Additional Topics:** Equipment and Consumables

### visual_script_client.player_blocks.Meta.blockColor

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (cls)

**Attributes and Metadata (JSON):**

{
  "owner_class": "visual_script_client.player_blocks.Meta"
}

**Additional Topics:** Equipment and Consumables

### visual_script_client.player_blocks.Meta.blockIcon

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (cls)

**Attributes and Metadata (JSON):**

{
  "owner_class": "visual_script_client.player_blocks.Meta"
}

**Additional Topics:** Equipment and Consumables

### visual_script_client.player_blocks.Meta.blockModule

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (cls)

**Attributes and Metadata (JSON):**

{
  "owner_class": "visual_script_client.player_blocks.Meta"
}

**Additional Topics:** Equipment and Consumables

### visual_script_client.player_blocks.Meta.blockName

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (cls)

**Attributes and Metadata (JSON):**

{
  "owner_class": "visual_script_client.player_blocks.Meta"
}

**Additional Topics:** Equipment and Consumables

### visual_script_client.player_blocks.Meta.initParams

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (cls)

**Attributes and Metadata (JSON):**

{
  "owner_class": "visual_script_client.player_blocks.Meta"
}

**Additional Topics:** Equipment and Consumables

### visual_script_client.player_blocks.Meta.mode

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (cls)

**Attributes and Metadata (JSON):**

{
  "owner_class": "visual_script_client.player_blocks.Meta"
}

**Additional Topics:** Battle Modes and Scenarios, Equipment and Consumables

### visual_script_client.player_blocks.OnGunMarkerPenetrationStateChanged

- Type: class
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "attribute_count": 8, 
  "attribute_names": [
    "_EVENT_SLOT_NAMES", 
    "_callOutput", 
    "_onGunMarkerStateChanged", 
    "onFinishScript", 
    "onStartScript"
  ], 
  "bases": [
    "visual_script.tunable_event_block.TunableEventBlock", 
    "visual_script_client.player_blocks.PlayerEventMeta"
  ]
}

**Additional Topics:** Aiming and Accuracy, Equipment and Consumables, Battle Interface and HUD, Penetration and Ricochets

### visual_script_client.player_blocks.OnGunMarkerPenetrationStateChanged._callOutput

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, *args, **kwargs)

**Attributes and Metadata (JSON):**

{
  "owner_class": "visual_script_client.player_blocks.OnGunMarkerPenetrationStateChanged"
}

**Additional Topics:** Aiming and Accuracy, Equipment and Consumables, Battle Interface and HUD, Penetration and Ricochets

### visual_script_client.player_blocks.OnGunMarkerPenetrationStateChanged._onGunMarkerStateChanged

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, _, gunMarkerState, __)

**Attributes and Metadata (JSON):**

{
  "owner_class": "visual_script_client.player_blocks.OnGunMarkerPenetrationStateChanged"
}

**Additional Topics:** Aiming and Accuracy, Equipment and Consumables, Battle Interface and HUD, Penetration and Ricochets

### visual_script_client.player_blocks.OnGunMarkerPenetrationStateChanged.onFinishScript

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "visual_script_client.player_blocks.OnGunMarkerPenetrationStateChanged"
}

**Additional Topics:** Aiming and Accuracy, Equipment and Consumables, Battle Interface and HUD, Penetration and Ricochets

### visual_script_client.player_blocks.OnGunMarkerPenetrationStateChanged.onStartScript

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "visual_script_client.player_blocks.OnGunMarkerPenetrationStateChanged"
}

**Additional Topics:** Aiming and Accuracy, Equipment and Consumables, Battle Interface and HUD, Penetration and Ricochets

### visual_script_client.player_blocks.OnPlayerAutoAim

- Type: class
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "attribute_count": 9, 
  "attribute_names": [
    "_EVENT_SLOT_NAMES", 
    "_callOnEnter", 
    "_callOnExit", 
    "onFinishScript", 
    "onStartScript", 
    "onTriggerActivated", 
    "onTriggerDeactivated"
  ], 
  "bases": [
    "visual_script_client.vehicle_common.TunablePlayerVehicleEventBlock", 
    "visual_script_client.player_blocks.PlayerEventMeta", 
    "visual_script_client.vehicle_common.TriggerListener"
  ]
}

**Additional Topics:** Equipment and Consumables

### visual_script_client.player_blocks.OnPlayerAutoAim._callOnEnter

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, *args, **kwargs)

**Attributes and Metadata (JSON):**

{
  "owner_class": "visual_script_client.player_blocks.OnPlayerAutoAim"
}

**Additional Topics:** Equipment and Consumables

### visual_script_client.player_blocks.OnPlayerAutoAim._callOnExit

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, *args, **kwargs)

**Attributes and Metadata (JSON):**

{
  "owner_class": "visual_script_client.player_blocks.OnPlayerAutoAim"
}

**Additional Topics:** Equipment and Consumables

### visual_script_client.player_blocks.OnPlayerAutoAim.onFinishScript

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "visual_script_client.player_blocks.OnPlayerAutoAim"
}

**Additional Topics:** Equipment and Consumables

### visual_script_client.player_blocks.OnPlayerAutoAim.onStartScript

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "visual_script_client.player_blocks.OnPlayerAutoAim"
}

**Additional Topics:** Equipment and Consumables

### visual_script_client.player_blocks.OnPlayerAutoAim.onTriggerActivated

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, params)

**Attributes and Metadata (JSON):**

{
  "owner_class": "visual_script_client.player_blocks.OnPlayerAutoAim"
}

**Additional Topics:** Equipment and Consumables

### visual_script_client.player_blocks.OnPlayerAutoAim.onTriggerDeactivated

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, params)

**Attributes and Metadata (JSON):**

{
  "owner_class": "visual_script_client.player_blocks.OnPlayerAutoAim"
}

**Additional Topics:** Equipment and Consumables

### visual_script_client.player_blocks.OnPlayerControlModeChange

- Type: class
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "attribute_count": 13, 
  "attribute_names": [
    "_EVENT_SLOT_NAMES", 
    "_OnPlayerControlModeChange__CTRL_MODE_ANY", 
    "_OnPlayerControlModeChange__setOutputValues", 
    "_callOnEnter", 
    "_callOnExit", 
    "captionText", 
    "initParams", 
    "onFinishScript", 
    "onStartScript", 
    "onTriggerActivated"
  ], 
  "bases": [
    "visual_script.tunable_event_block.TunableEventBlock", 
    "visual_script_client.player_blocks.PlayerEventMeta", 
    "visual_script_client.vehicle_common.TriggerListener"
  ]
}

**Additional Topics:** Battle Modes and Scenarios, Equipment and Consumables

### visual_script_client.player_blocks.OnPlayerControlModeChange._OnPlayerControlModeChange__setOutputValues

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, previousMode, currentMode)

**Attributes and Metadata (JSON):**

{
  "owner_class": "visual_script_client.player_blocks.OnPlayerControlModeChange"
}

**Additional Topics:** Battle Modes and Scenarios, Equipment and Consumables

### visual_script_client.player_blocks.OnPlayerControlModeChange._callOnEnter

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, *args, **kwargs)

**Attributes and Metadata (JSON):**

{
  "owner_class": "visual_script_client.player_blocks.OnPlayerControlModeChange"
}

**Additional Topics:** Battle Modes and Scenarios, Equipment and Consumables

### visual_script_client.player_blocks.OnPlayerControlModeChange._callOnExit

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, *args, **kwargs)

**Attributes and Metadata (JSON):**

{
  "owner_class": "visual_script_client.player_blocks.OnPlayerControlModeChange"
}

**Additional Topics:** Battle Modes and Scenarios, Equipment and Consumables

### visual_script_client.player_blocks.OnPlayerControlModeChange.captionText

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "visual_script_client.player_blocks.OnPlayerControlModeChange"
}

**Additional Topics:** Battle Modes and Scenarios, Equipment and Consumables, Localization and Text

### visual_script_client.player_blocks.OnPlayerControlModeChange.initParams

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (cls)

**Attributes and Metadata (JSON):**

{
  "owner_class": "visual_script_client.player_blocks.OnPlayerControlModeChange"
}

**Additional Topics:** Battle Modes and Scenarios, Equipment and Consumables

### visual_script_client.player_blocks.OnPlayerControlModeChange.onFinishScript

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "visual_script_client.player_blocks.OnPlayerControlModeChange"
}

**Additional Topics:** Battle Modes and Scenarios, Equipment and Consumables

### visual_script_client.player_blocks.OnPlayerControlModeChange.onStartScript

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "visual_script_client.player_blocks.OnPlayerControlModeChange"
}

**Additional Topics:** Battle Modes and Scenarios, Equipment and Consumables

### visual_script_client.player_blocks.OnPlayerControlModeChange.onTriggerActivated

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, params)

**Attributes and Metadata (JSON):**

{
  "owner_class": "visual_script_client.player_blocks.OnPlayerControlModeChange"
}

**Additional Topics:** Battle Modes and Scenarios, Equipment and Consumables

### visual_script_client.player_blocks.OnPlayerMoveVehicle

- Type: class
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "attribute_count": 6, 
  "attribute_names": [
    "_EVENT_SLOT_NAMES", 
    "_processMoveCommand", 
    "onPlayerMove"
  ], 
  "bases": [
    "visual_script_client.vehicle_common.TunablePlayerVehicleEventBlock", 
    "visual_script_client.player_blocks.PlayerEventMeta"
  ]
}

**Additional Topics:** Equipment and Consumables, Vehicles

### visual_script_client.player_blocks.OnPlayerMoveVehicle._processMoveCommand

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (moveCommands, commandToCheck, slotToSet)

**Attributes and Metadata (JSON):**

{
  "owner_class": "visual_script_client.player_blocks.OnPlayerMoveVehicle"
}

**Additional Topics:** Equipment and Consumables, Platform and System Integration, Vehicles

### visual_script_client.player_blocks.OnPlayerMoveVehicle.onPlayerMove

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, *args, **kwargs)

**Attributes and Metadata (JSON):**

{
  "owner_class": "visual_script_client.player_blocks.OnPlayerMoveVehicle"
}

**Additional Topics:** Equipment and Consumables, Vehicles

### visual_script_client.player_blocks.OnPlayerSPGMode

- Type: class
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "attribute_count": 9, 
  "attribute_names": [
    "_EVENT_SLOT_NAMES", 
    "_callOnEnterTopDown", 
    "_callOnEnterTrajectory", 
    "_callOnExit", 
    "onFinishScript", 
    "onStartScript", 
    "onTriggerActivated"
  ], 
  "bases": [
    "visual_script.tunable_event_block.TunableEventBlock", 
    "visual_script_client.player_blocks.PlayerEventMeta", 
    "visual_script_client.vehicle_common.TriggerListener"
  ]
}

**Additional Topics:** Battle Modes and Scenarios, Equipment and Consumables

### visual_script_client.player_blocks.OnPlayerSPGMode._callOnEnterTopDown

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, *args, **kwargs)

**Attributes and Metadata (JSON):**

{
  "owner_class": "visual_script_client.player_blocks.OnPlayerSPGMode"
}

**Additional Topics:** Battle Modes and Scenarios, Equipment and Consumables

### visual_script_client.player_blocks.OnPlayerSPGMode._callOnEnterTrajectory

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, *args, **kwargs)

**Attributes and Metadata (JSON):**

{
  "owner_class": "visual_script_client.player_blocks.OnPlayerSPGMode"
}

**Additional Topics:** Ballistics and Shells, Battle Modes and Scenarios, Equipment and Consumables

### visual_script_client.player_blocks.OnPlayerSPGMode._callOnExit

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, *args, **kwargs)

**Attributes and Metadata (JSON):**

{
  "owner_class": "visual_script_client.player_blocks.OnPlayerSPGMode"
}

**Additional Topics:** Battle Modes and Scenarios, Equipment and Consumables

### visual_script_client.player_blocks.OnPlayerSPGMode.onFinishScript

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "visual_script_client.player_blocks.OnPlayerSPGMode"
}

**Additional Topics:** Battle Modes and Scenarios, Equipment and Consumables

### visual_script_client.player_blocks.OnPlayerSPGMode.onStartScript

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "visual_script_client.player_blocks.OnPlayerSPGMode"
}

**Additional Topics:** Battle Modes and Scenarios, Equipment and Consumables

### visual_script_client.player_blocks.OnPlayerSPGMode.onTriggerActivated

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, params)

**Attributes and Metadata (JSON):**

{
  "owner_class": "visual_script_client.player_blocks.OnPlayerSPGMode"
}

**Additional Topics:** Battle Modes and Scenarios, Equipment and Consumables

### visual_script_client.player_blocks.OnPlayerShotHit

- Type: class
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "attribute_count": 6, 
  "attribute_names": [
    "_EVENT_SLOT_NAMES", 
    "_callOutput", 
    "onPlayerShotHit"
  ], 
  "bases": [
    "visual_script_client.vehicle_common.TunablePlayerVehicleEventBlock", 
    "visual_script_client.player_blocks.PlayerEventMeta"
  ]
}

**Additional Topics:** Equipment and Consumables

### visual_script_client.player_blocks.OnPlayerShotHit._callOutput

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, *args, **kwargs)

**Attributes and Metadata (JSON):**

{
  "owner_class": "visual_script_client.player_blocks.OnPlayerShotHit"
}

**Additional Topics:** Equipment and Consumables

### visual_script_client.player_blocks.OnPlayerShotHit.onPlayerShotHit

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, target, flags, gunInstallationIndex)

**Attributes and Metadata (JSON):**

{
  "owner_class": "visual_script_client.player_blocks.OnPlayerShotHit"
}

**Additional Topics:** Equipment and Consumables

### visual_script_client.player_blocks.OnPlayerShotMissed

- Type: class
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "attribute_count": 5, 
  "attribute_names": [
    "_EVENT_SLOT_NAMES", 
    "_callOutput", 
    "onPlayerShotMissed"
  ], 
  "bases": [
    "visual_script_client.vehicle_common.TunablePlayerVehicleEventBlock", 
    "visual_script_client.player_blocks.PlayerEventMeta"
  ]
}

**Additional Topics:** Equipment and Consumables

### visual_script_client.player_blocks.OnPlayerShotMissed._callOutput

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, *args, **kwargs)

**Attributes and Metadata (JSON):**

{
  "owner_class": "visual_script_client.player_blocks.OnPlayerShotMissed"
}

**Additional Topics:** Equipment and Consumables

### visual_script_client.player_blocks.OnPlayerShotMissed.onPlayerShotMissed

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, gunInstallationIndex)

**Attributes and Metadata (JSON):**

{
  "owner_class": "visual_script_client.player_blocks.OnPlayerShotMissed"
}

**Additional Topics:** Equipment and Consumables

### visual_script_client.player_blocks.OnPlayerSnipeMode

- Type: class
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "attribute_count": 9, 
  "attribute_names": [
    "_EVENT_SLOT_NAMES", 
    "_callOnEnter", 
    "_callOnExit", 
    "onFinishScript", 
    "onStartScript", 
    "onTriggerActivated", 
    "onTriggerDeactivated"
  ], 
  "bases": [
    "visual_script.tunable_event_block.TunableEventBlock", 
    "visual_script_client.player_blocks.PlayerEventMeta", 
    "visual_script_client.vehicle_common.TriggerListener"
  ]
}

**Additional Topics:** Battle Modes and Scenarios, Equipment and Consumables

### visual_script_client.player_blocks.OnPlayerSnipeMode._callOnEnter

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, *args, **kwargs)

**Attributes and Metadata (JSON):**

{
  "owner_class": "visual_script_client.player_blocks.OnPlayerSnipeMode"
}

**Additional Topics:** Battle Modes and Scenarios, Equipment and Consumables

### visual_script_client.player_blocks.OnPlayerSnipeMode._callOnExit

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, *args, **kwargs)

**Attributes and Metadata (JSON):**

{
  "owner_class": "visual_script_client.player_blocks.OnPlayerSnipeMode"
}

**Additional Topics:** Battle Modes and Scenarios, Equipment and Consumables

### visual_script_client.player_blocks.OnPlayerSnipeMode.onFinishScript

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "visual_script_client.player_blocks.OnPlayerSnipeMode"
}

**Additional Topics:** Battle Modes and Scenarios, Equipment and Consumables

### visual_script_client.player_blocks.OnPlayerSnipeMode.onStartScript

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "visual_script_client.player_blocks.OnPlayerSnipeMode"
}

**Additional Topics:** Battle Modes and Scenarios, Equipment and Consumables

### visual_script_client.player_blocks.OnPlayerSnipeMode.onTriggerActivated

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, params)

**Attributes and Metadata (JSON):**

{
  "owner_class": "visual_script_client.player_blocks.OnPlayerSnipeMode"
}

**Additional Topics:** Battle Modes and Scenarios, Equipment and Consumables

### visual_script_client.player_blocks.OnPlayerSnipeMode.onTriggerDeactivated

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, params)

**Attributes and Metadata (JSON):**

{
  "owner_class": "visual_script_client.player_blocks.OnPlayerSnipeMode"
}

**Additional Topics:** Battle Modes and Scenarios, Equipment and Consumables

### visual_script_client.player_blocks.OnPlayerUsedAOEEquipment

- Type: class
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "attribute_count": 5, 
  "attribute_names": [
    "_EVENT_SLOT_NAMES", 
    "onPlayerUsedAoEEquipment"
  ], 
  "bases": [
    "visual_script_client.vehicle_common.TunablePlayerVehicleEventBlock", 
    "visual_script_client.player_blocks.PlayerEventMeta"
  ]
}

**Additional Topics:** Equipment and Consumables

### visual_script_client.player_blocks.OnPlayerUsedAOEEquipment.onPlayerUsedAoEEquipment

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, *args, **kwargs)

**Attributes and Metadata (JSON):**

{
  "owner_class": "visual_script_client.player_blocks.OnPlayerUsedAOEEquipment"
}

**Additional Topics:** Equipment and Consumables

### visual_script_client.player_blocks.OnPlayerVehicleAreaTrigger

- Type: class
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "attribute_count": 7, 
  "attribute_names": [
    "_EVENT_SLOT_NAMES", 
    "_callOutput", 
    "onPlayerEnterTrigger", 
    "validate"
  ], 
  "bases": [
    "visual_script_client.vehicle_common.TunablePlayerVehicleEventBlock", 
    "visual_script_client.player_blocks.PlayerEventMeta"
  ]
}

**Additional Topics:** Equipment and Consumables, Vehicles

### visual_script_client.player_blocks.OnPlayerVehicleAreaTrigger._callOutput

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, *args, **kwargs)

**Attributes and Metadata (JSON):**

{
  "owner_class": "visual_script_client.player_blocks.OnPlayerVehicleAreaTrigger"
}

**Additional Topics:** Equipment and Consumables, Vehicles

### visual_script_client.player_blocks.OnPlayerVehicleAreaTrigger.onPlayerEnterTrigger

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, trigger, enter)

**Attributes and Metadata (JSON):**

{
  "owner_class": "visual_script_client.player_blocks.OnPlayerVehicleAreaTrigger"
}

**Additional Topics:** Equipment and Consumables, Vehicles

### visual_script_client.player_blocks.OnPlayerVehicleAreaTrigger.validate

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "visual_script_client.player_blocks.OnPlayerVehicleAreaTrigger"
}

**Additional Topics:** Equipment and Consumables, Security and Validation, Vehicles

### visual_script_client.player_blocks.OnPlayerVehicleContinuousBurstStart

- Type: class
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "attribute_count": 5, 
  "attribute_names": [
    "_EVENT_SLOT_NAMES", 
    "_callOutput", 
    "onPlayerContinuousBurstStart"
  ], 
  "bases": [
    "visual_script_client.vehicle_common.TunablePlayerVehicleEventBlock", 
    "visual_script_client.player_blocks.PlayerEventMeta"
  ]
}

**Additional Topics:** Equipment and Consumables, Vehicles

### visual_script_client.player_blocks.OnPlayerVehicleContinuousBurstStart._callOutput

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, *args, **kwargs)

**Attributes and Metadata (JSON):**

{
  "owner_class": "visual_script_client.player_blocks.OnPlayerVehicleContinuousBurstStart"
}

**Additional Topics:** Equipment and Consumables, Vehicles

### visual_script_client.player_blocks.OnPlayerVehicleContinuousBurstStart.onPlayerContinuousBurstStart

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, gunInstallationIndex)

**Attributes and Metadata (JSON):**

{
  "owner_class": "visual_script_client.player_blocks.OnPlayerVehicleContinuousBurstStart"
}

**Additional Topics:** Equipment and Consumables, Vehicles

### visual_script_client.player_blocks.OnPlayerVehicleContinuousBurstStop

- Type: class
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "attribute_count": 5, 
  "attribute_names": [
    "_EVENT_SLOT_NAMES", 
    "_callOutput", 
    "onPlayerContinuousBurstStop"
  ], 
  "bases": [
    "visual_script_client.vehicle_common.TunablePlayerVehicleEventBlock", 
    "visual_script_client.player_blocks.PlayerEventMeta"
  ]
}

**Additional Topics:** Equipment and Consumables, Vehicles

### visual_script_client.player_blocks.OnPlayerVehicleContinuousBurstStop._callOutput

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, *args, **kwargs)

**Attributes and Metadata (JSON):**

{
  "owner_class": "visual_script_client.player_blocks.OnPlayerVehicleContinuousBurstStop"
}

**Additional Topics:** Equipment and Consumables, Vehicles

### visual_script_client.player_blocks.OnPlayerVehicleContinuousBurstStop.onPlayerContinuousBurstStop

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, gunInstallationIndex)

**Attributes and Metadata (JSON):**

{
  "owner_class": "visual_script_client.player_blocks.OnPlayerVehicleContinuousBurstStop"
}

**Additional Topics:** Equipment and Consumables, Vehicles

### visual_script_client.player_blocks.OnPlayerVehicleDetectEnemy

- Type: class
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "attribute_count": 6, 
  "attribute_names": [
    "_EVENT_SLOT_NAMES", 
    "_callOutput", 
    "onPlayerDetectEnemy"
  ], 
  "bases": [
    "visual_script_client.vehicle_common.TunablePlayerVehicleEventBlock", 
    "visual_script_client.player_blocks.PlayerEventMeta"
  ]
}

**Additional Topics:** Detection and Visibility, Equipment and Consumables, Vehicles

### visual_script_client.player_blocks.OnPlayerVehicleDetectEnemy._callOutput

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, *args, **kwargs)

**Attributes and Metadata (JSON):**

{
  "owner_class": "visual_script_client.player_blocks.OnPlayerVehicleDetectEnemy"
}

**Additional Topics:** Detection and Visibility, Equipment and Consumables, Vehicles

### visual_script_client.player_blocks.OnPlayerVehicleDetectEnemy.onPlayerDetectEnemy

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, new, lost)

**Attributes and Metadata (JSON):**

{
  "owner_class": "visual_script_client.player_blocks.OnPlayerVehicleDetectEnemy"
}

**Additional Topics:** Detection and Visibility, Equipment and Consumables, Vehicles

### visual_script_client.player_blocks.OnPlayerVehicleDeviceCrit

- Type: class
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "attribute_count": 6, 
  "attribute_names": [
    "_EVENT_SLOT_NAMES", 
    "_callOutput", 
    "onPlayerVehicleDeviceEvent"
  ], 
  "bases": [
    "visual_script_client.vehicle_common.TunablePlayerVehicleEventBlock", 
    "visual_script_client.player_blocks.PlayerEventMeta"
  ]
}

**Additional Topics:** Equipment and Consumables, Vehicles

### visual_script_client.player_blocks.OnPlayerVehicleDeviceCrit._callOutput

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, *args, **kwargs)

**Attributes and Metadata (JSON):**

{
  "owner_class": "visual_script_client.player_blocks.OnPlayerVehicleDeviceCrit"
}

**Additional Topics:** Equipment and Consumables, Vehicles

### visual_script_client.player_blocks.OnPlayerVehicleDeviceCrit.onPlayerVehicleDeviceEvent

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, deviceName, isCritical, isHit)

**Attributes and Metadata (JSON):**

{
  "owner_class": "visual_script_client.player_blocks.OnPlayerVehicleDeviceCrit"
}

**Additional Topics:** Equipment and Consumables, Events and Handlers, Vehicles

### visual_script_client.player_blocks.OnPlayerVehicleDiscreteShoot

- Type: class
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "attribute_count": 5, 
  "attribute_names": [
    "_EVENT_SLOT_NAMES", 
    "_callOutput", 
    "onPlayerDiscreteShoot"
  ], 
  "bases": [
    "visual_script_client.vehicle_common.TunablePlayerVehicleEventBlock", 
    "visual_script_client.player_blocks.PlayerEventMeta"
  ]
}

**Additional Topics:** Equipment and Consumables, Vehicles

### visual_script_client.player_blocks.OnPlayerVehicleDiscreteShoot._callOutput

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, *args, **kwargs)

**Attributes and Metadata (JSON):**

{
  "owner_class": "visual_script_client.player_blocks.OnPlayerVehicleDiscreteShoot"
}

**Additional Topics:** Equipment and Consumables, Vehicles

### visual_script_client.player_blocks.OnPlayerVehicleDiscreteShoot.onPlayerDiscreteShoot

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, gunInstallationIndex)

**Attributes and Metadata (JSON):**

{
  "owner_class": "visual_script_client.player_blocks.OnPlayerVehicleDiscreteShoot"
}

**Additional Topics:** Equipment and Consumables, Vehicles

### visual_script_client.player_blocks.OnPlayerVehicleFireEvent

- Type: class
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "attribute_count": 5, 
  "attribute_names": [
    "_EVENT_SLOT_NAMES", 
    "_callOutput", 
    "onPlayerVehicleFireEvent"
  ], 
  "bases": [
    "visual_script_client.vehicle_common.TunablePlayerVehicleEventBlock", 
    "visual_script_client.player_blocks.PlayerEventMeta"
  ]
}

**Additional Topics:** Equipment and Consumables, Events and Handlers, Vehicles

### visual_script_client.player_blocks.OnPlayerVehicleFireEvent._callOutput

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, *args, **kwargs)

**Attributes and Metadata (JSON):**

{
  "owner_class": "visual_script_client.player_blocks.OnPlayerVehicleFireEvent"
}

**Additional Topics:** Equipment and Consumables, Events and Handlers, Vehicles

### visual_script_client.player_blocks.OnPlayerVehicleFireEvent.onPlayerVehicleFireEvent

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, isStart)

**Attributes and Metadata (JSON):**

{
  "owner_class": "visual_script_client.player_blocks.OnPlayerVehicleFireEvent"
}

**Additional Topics:** Equipment and Consumables, Events and Handlers, Vehicles

### visual_script_client.player_blocks.OnPlayerVehicleStun

- Type: class
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "attribute_count": 7, 
  "attribute_names": [
    "_EVENT_SLOT_NAMES", 
    "_callOutput", 
    "_reset", 
    "onStunInfoUpdated"
  ], 
  "bases": [
    "visual_script_client.vehicle_common.TunablePlayerVehicleEventBlock", 
    "visual_script_client.player_blocks.PlayerEventMeta"
  ]
}

**Additional Topics:** Equipment and Consumables, Vehicles

### visual_script_client.player_blocks.OnPlayerVehicleStun._callOutput

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, *args, **kwargs)

**Attributes and Metadata (JSON):**

{
  "owner_class": "visual_script_client.player_blocks.OnPlayerVehicleStun"
}

**Additional Topics:** Equipment and Consumables, Vehicles

### visual_script_client.player_blocks.OnPlayerVehicleStun._reset

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "visual_script_client.player_blocks.OnPlayerVehicleStun"
}

**Additional Topics:** Equipment and Consumables, Vehicles

### visual_script_client.player_blocks.OnPlayerVehicleStun.onStunInfoUpdated

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, stunInfo)

**Attributes and Metadata (JSON):**

{
  "owner_class": "visual_script_client.player_blocks.OnPlayerVehicleStun"
}

**Additional Topics:** Equipment and Consumables, Vehicles

### visual_script_client.player_blocks.OnPlayerVehicleTankmanEvent

- Type: class
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "attribute_count": 6, 
  "attribute_names": [
    "_EVENT_SLOT_NAMES", 
    "_callOutput", 
    "onPlayerVehicleTankmanEvent"
  ], 
  "bases": [
    "visual_script_client.vehicle_common.TunablePlayerVehicleEventBlock", 
    "visual_script_client.player_blocks.PlayerEventMeta"
  ]
}

**Additional Topics:** Vehicles, Equipment and Consumables, Events and Handlers

### visual_script_client.player_blocks.OnPlayerVehicleTankmanEvent._callOutput

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, *args, **kwargs)

**Attributes and Metadata (JSON):**

{
  "owner_class": "visual_script_client.player_blocks.OnPlayerVehicleTankmanEvent"
}

**Additional Topics:** Vehicles, Equipment and Consumables, Events and Handlers

### visual_script_client.player_blocks.OnPlayerVehicleTankmanEvent.onPlayerVehicleTankmanEvent

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, tankmanName, isHit)

**Attributes and Metadata (JSON):**

{
  "owner_class": "visual_script_client.player_blocks.OnPlayerVehicleTankmanEvent"
}

**Additional Topics:** Vehicles, Equipment and Consumables, Events and Handlers

### visual_script_client.player_blocks.OnShowTracer

- Type: class
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "attribute_count": 6, 
  "attribute_names": [
    "_EVENT_SLOT_NAMES", 
    "_callOutput", 
    "onShowTracer"
  ], 
  "bases": [
    "visual_script_client.vehicle_common.TunablePlayerVehicleEventBlock", 
    "visual_script_client.player_blocks.PlayerEventMeta"
  ]
}

**Additional Topics:** Visual Effects, Equipment and Consumables

### visual_script_client.player_blocks.OnShowTracer._callOutput

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, *args, **kwargs)

**Attributes and Metadata (JSON):**

{
  "owner_class": "visual_script_client.player_blocks.OnShowTracer"
}

**Additional Topics:** Visual Effects, Equipment and Consumables

### visual_script_client.player_blocks.OnShowTracer.onShowTracer

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, attacker, isRicochet, startPoint, velocity, gravity, maxShotDist, gunInstallationIndex)

**Attributes and Metadata (JSON):**

{
  "owner_class": "visual_script_client.player_blocks.OnShowTracer"
}

**Additional Topics:** Visual Effects, Equipment and Consumables

### visual_script_client.player_blocks.OnVehicleSixthSenseActivated

- Type: class
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "attribute_count": 4, 
  "attribute_names": [
    "_EVENT_SLOT_NAMES", 
    "onSixthSenceActivated"
  ], 
  "bases": [
    "visual_script_client.vehicle_common.TunablePlayerVehicleEventBlock", 
    "visual_script_client.player_blocks.PlayerEventMeta"
  ]
}

**Additional Topics:** Equipment and Consumables, Vehicles

### visual_script_client.player_blocks.OnVehicleSixthSenseActivated.onSixthSenceActivated

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, *args, **kwargs)

**Attributes and Metadata (JSON):**

{
  "owner_class": "visual_script_client.player_blocks.OnVehicleSixthSenseActivated"
}

**Additional Topics:** Equipment and Consumables, Vehicles

### visual_script_client.player_blocks.PlayerControlMode

- Type: class
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "attribute_count": 7, 
  "attribute_names": [
    "_vs_collectEnumEntries", 
    "nameToIndex", 
    "slotType", 
    "vs_aspects", 
    "vs_enum"
  ], 
  "bases": [
    "visual_script.type.VScriptEnum"
  ]
}

**Additional Topics:** Battle Modes and Scenarios, Equipment and Consumables

### visual_script_client.player_blocks.PlayerControlMode._vs_collectEnumEntries

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (cls)

**Attributes and Metadata (JSON):**

{
  "owner_class": "visual_script_client.player_blocks.PlayerControlMode"
}

**Additional Topics:** Battle Modes and Scenarios, Equipment and Consumables

### visual_script_client.player_blocks.PlayerControlMode.nameToIndex

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (cls, ctrlModeName)

**Attributes and Metadata (JSON):**

{
  "owner_class": "visual_script_client.player_blocks.PlayerControlMode"
}

**Additional Topics:** Battle Modes and Scenarios, Equipment and Consumables

### visual_script_client.player_blocks.PlayerControlMode.slotType

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (cls)

**Attributes and Metadata (JSON):**

{
  "owner_class": "visual_script_client.player_blocks.PlayerControlMode"
}

**Additional Topics:** Battle Modes and Scenarios, Equipment and Consumables

### visual_script_client.player_blocks.PlayerControlMode.vs_aspects

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (cls)

**Attributes and Metadata (JSON):**

{
  "owner_class": "visual_script_client.player_blocks.PlayerControlMode"
}

**Additional Topics:** Battle Modes and Scenarios, Equipment and Consumables

### visual_script_client.player_blocks.PlayerControlMode.vs_enum

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (cls)

**Attributes and Metadata (JSON):**

{
  "owner_class": "visual_script_client.player_blocks.PlayerControlMode"
}

**Additional Topics:** Battle Modes and Scenarios, Equipment and Consumables

### visual_script_client.player_blocks.PlayerEventMeta

- Type: class
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "attribute_count": 3, 
  "attribute_names": [
    "blockIcon"
  ], 
  "bases": [
    "visual_script_client.player_blocks.PlayerMeta"
  ]
}

**Additional Topics:** Equipment and Consumables, Events and Handlers

### visual_script_client.player_blocks.PlayerEventMeta.blockIcon

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (cls)

**Attributes and Metadata (JSON):**

{
  "owner_class": "visual_script_client.player_blocks.PlayerEventMeta"
}

**Additional Topics:** Equipment and Consumables, Events and Handlers

### visual_script_client.player_blocks.PlayerMeta

- Type: class
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "attribute_count": 7, 
  "attribute_names": [
    "_avatar", 
    "blockAspects", 
    "blockCategory", 
    "blockColor", 
    "blockIcon"
  ], 
  "bases": [
    "visual_script.block.Meta"
  ]
}

**Additional Topics:** Equipment and Consumables

### visual_script_client.player_blocks.PlayerMeta._avatar

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "visual_script_client.player_blocks.PlayerMeta"
}

**Additional Topics:** Entities and Components, Equipment and Consumables

### visual_script_client.player_blocks.PlayerMeta.blockAspects

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (cls)

**Attributes and Metadata (JSON):**

{
  "owner_class": "visual_script_client.player_blocks.PlayerMeta"
}

**Additional Topics:** Equipment and Consumables

### visual_script_client.player_blocks.PlayerMeta.blockCategory

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (cls)

**Attributes and Metadata (JSON):**

{
  "owner_class": "visual_script_client.player_blocks.PlayerMeta"
}

**Additional Topics:** Equipment and Consumables

### visual_script_client.player_blocks.PlayerMeta.blockColor

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (cls)

**Attributes and Metadata (JSON):**

{
  "owner_class": "visual_script_client.player_blocks.PlayerMeta"
}

**Additional Topics:** Equipment and Consumables

### visual_script_client.player_blocks.PlayerMeta.blockIcon

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (cls)

**Attributes and Metadata (JSON):**

{
  "owner_class": "visual_script_client.player_blocks.PlayerMeta"
}

**Additional Topics:** Equipment and Consumables

### visual_script_client.player_blocks.SLOT_TYPE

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

**Additional Topics:** Equipment and Consumables

### visual_script_client.player_blocks.Stage

- Type: class
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "attribute_count": 4, 
  "attribute_names": [
    "vs_enum", 
    "vs_name"
  ], 
  "bases": [
    "visual_script.type.VScriptEnum"
  ]
}

**Additional Topics:** Equipment and Consumables

### visual_script_client.player_blocks.Stage.vs_enum

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (cls)

**Attributes and Metadata (JSON):**

{
  "owner_class": "visual_script_client.player_blocks.Stage"
}

**Additional Topics:** Equipment and Consumables

### visual_script_client.player_blocks.Stage.vs_name

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (cls)

**Attributes and Metadata (JSON):**

{
  "owner_class": "visual_script_client.player_blocks.Stage"
}

**Additional Topics:** Equipment and Consumables

### visual_script_client.player_blocks.TriggerListener

- Type: class
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "attribute_count": 25, 
  "attribute_names": [
    "destroy", 
    "onAutoAim", 
    "onPlayerContinuousBurstStart", 
    "onPlayerContinuousBurstStop", 
    "onPlayerDetectEnemy", 
    "onPlayerDetected", 
    "onPlayerDiscreteShoot", 
    "onPlayerEnterTrigger", 
    "onPlayerMove", 
    "onPlayerShotHit", 
    "onPlayerShotMissed", 
    "onPlayerUsedAoEEquipment", 
    "onPlayerVehicleDeviceEvent", 
    "onPlayerVehicleFireEvent", 
    "onPlayerVehicleTankmanEvent", 
    "onShowTracer", 
    "onSixthSenceActivated", 
    "onStunInfoUpdated", 
    "onTriggerActivated", 
    "onTriggerDeactivated", 
    "subscribe", 
    "unsubscribe"
  ], 
  "bases": [
    "TriggersManager.ITriggerListener"
  ]
}

**Additional Topics:** Equipment and Consumables, Events and Handlers

### visual_script_client.player_blocks.TriggerListener.destroy

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "visual_script_client.player_blocks.TriggerListener"
}

**Additional Topics:** Damage and Destruction, Equipment and Consumables, Events and Handlers

### visual_script_client.player_blocks.TriggerListener.onAutoAim

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, isOn)

**Attributes and Metadata (JSON):**

{
  "owner_class": "visual_script_client.player_blocks.TriggerListener"
}

**Additional Topics:** Equipment and Consumables, Events and Handlers

### visual_script_client.player_blocks.TriggerListener.onPlayerContinuousBurstStart

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, gunInstallationIndex)

**Attributes and Metadata (JSON):**

{
  "owner_class": "visual_script_client.player_blocks.TriggerListener"
}

**Additional Topics:** Equipment and Consumables, Events and Handlers

### visual_script_client.player_blocks.TriggerListener.onPlayerContinuousBurstStop

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, gunInstallationIndex)

**Attributes and Metadata (JSON):**

{
  "owner_class": "visual_script_client.player_blocks.TriggerListener"
}

**Additional Topics:** Equipment and Consumables, Events and Handlers

### visual_script_client.player_blocks.TriggerListener.onPlayerDetectEnemy

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, new, lost)

**Attributes and Metadata (JSON):**

{
  "owner_class": "visual_script_client.player_blocks.TriggerListener"
}

**Additional Topics:** Detection and Visibility, Equipment and Consumables, Events and Handlers

### visual_script_client.player_blocks.TriggerListener.onPlayerDetected

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, isDetected)

**Attributes and Metadata (JSON):**

{
  "owner_class": "visual_script_client.player_blocks.TriggerListener"
}

**Additional Topics:** Detection and Visibility, Equipment and Consumables, Events and Handlers

### visual_script_client.player_blocks.TriggerListener.onPlayerDiscreteShoot

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, gunInstallationIndex)

**Attributes and Metadata (JSON):**

{
  "owner_class": "visual_script_client.player_blocks.TriggerListener"
}

**Additional Topics:** Equipment and Consumables, Events and Handlers

### visual_script_client.player_blocks.TriggerListener.onPlayerEnterTrigger

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, trigger, enter)

**Attributes and Metadata (JSON):**

{
  "owner_class": "visual_script_client.player_blocks.TriggerListener"
}

**Additional Topics:** Equipment and Consumables, Events and Handlers

### visual_script_client.player_blocks.TriggerListener.onPlayerMove

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, moveCommands)

**Attributes and Metadata (JSON):**

{
  "owner_class": "visual_script_client.player_blocks.TriggerListener"
}

**Additional Topics:** Equipment and Consumables, Events and Handlers

### visual_script_client.player_blocks.TriggerListener.onPlayerShotHit

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, target, flags, gunInstallationIndex)

**Attributes and Metadata (JSON):**

{
  "owner_class": "visual_script_client.player_blocks.TriggerListener"
}

**Additional Topics:** Equipment and Consumables, Events and Handlers

### visual_script_client.player_blocks.TriggerListener.onPlayerShotMissed

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, gunInstallationIndex)

**Attributes and Metadata (JSON):**

{
  "owner_class": "visual_script_client.player_blocks.TriggerListener"
}

**Additional Topics:** Equipment and Consumables, Events and Handlers

### visual_script_client.player_blocks.TriggerListener.onPlayerUsedAoEEquipment

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, name, position)

**Attributes and Metadata (JSON):**

{
  "owner_class": "visual_script_client.player_blocks.TriggerListener"
}

**Additional Topics:** Equipment and Consumables, Events and Handlers

### visual_script_client.player_blocks.TriggerListener.onPlayerVehicleDeviceEvent

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, deviceName, isCritical, isHit)

**Attributes and Metadata (JSON):**

{
  "owner_class": "visual_script_client.player_blocks.TriggerListener"
}

**Additional Topics:** Equipment and Consumables, Events and Handlers, Vehicles

### visual_script_client.player_blocks.TriggerListener.onPlayerVehicleFireEvent

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, isStart)

**Attributes and Metadata (JSON):**

{
  "owner_class": "visual_script_client.player_blocks.TriggerListener"
}

**Additional Topics:** Events and Handlers, Equipment and Consumables, Vehicles

### visual_script_client.player_blocks.TriggerListener.onPlayerVehicleTankmanEvent

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, tankmanName, isHit)

**Attributes and Metadata (JSON):**

{
  "owner_class": "visual_script_client.player_blocks.TriggerListener"
}

**Additional Topics:** Events and Handlers, Vehicles, Equipment and Consumables

### visual_script_client.player_blocks.TriggerListener.onShowTracer

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, attacker, isRicochet, startPoint, velocity, gravity, maxShotDist, gunInstallationIndex)

**Attributes and Metadata (JSON):**

{
  "owner_class": "visual_script_client.player_blocks.TriggerListener"
}

**Additional Topics:** Visual Effects, Equipment and Consumables, Events and Handlers

### visual_script_client.player_blocks.TriggerListener.onSixthSenceActivated

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "visual_script_client.player_blocks.TriggerListener"
}

**Additional Topics:** Equipment and Consumables, Events and Handlers

### visual_script_client.player_blocks.TriggerListener.onStunInfoUpdated

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, stunInfo)

**Attributes and Metadata (JSON):**

{
  "owner_class": "visual_script_client.player_blocks.TriggerListener"
}

**Additional Topics:** Equipment and Consumables, Events and Handlers

### visual_script_client.player_blocks.TriggerListener.onTriggerActivated

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, params)

**Attributes and Metadata (JSON):**

{
  "owner_class": "visual_script_client.player_blocks.TriggerListener"
}

**Additional Topics:** Equipment and Consumables, Events and Handlers

### visual_script_client.player_blocks.TriggerListener.onTriggerDeactivated

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, params)

**Attributes and Metadata (JSON):**

{
  "owner_class": "visual_script_client.player_blocks.TriggerListener"
}

**Additional Topics:** Equipment and Consumables, Events and Handlers

### visual_script_client.player_blocks.TriggerListener.subscribe

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "visual_script_client.player_blocks.TriggerListener"
}

**Additional Topics:** Events and Handlers, Equipment and Consumables

### visual_script_client.player_blocks.TriggerListener.unsubscribe

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "visual_script_client.player_blocks.TriggerListener"
}

**Additional Topics:** Events and Handlers, Equipment and Consumables

### visual_script_client.player_blocks.TunableEventBlock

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

**Additional Topics:** Equipment and Consumables, Events and Handlers

### visual_script_client.player_blocks.TunableEventBlock._isReady

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "visual_script_client.player_blocks.TunableEventBlock"
}

**Additional Topics:** Equipment and Consumables, Events and Handlers

### visual_script_client.player_blocks.TunableEventBlock._push

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "visual_script_client.player_blocks.TunableEventBlock"
}

**Additional Topics:** Equipment and Consumables, Events and Handlers

### visual_script_client.player_blocks.TunableEventBlock.eventProcessor

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (func)

**Attributes and Metadata (JSON):**

{
  "owner_class": "visual_script_client.player_blocks.TunableEventBlock"
}

**Additional Topics:** Equipment and Consumables, Events and Handlers, Platform and System Integration

### visual_script_client.player_blocks.TunableEventBlock.validate

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "visual_script_client.player_blocks.TunableEventBlock"
}

**Additional Topics:** Equipment and Consumables, Events and Handlers, Security and Validation

### visual_script_client.player_blocks.TunablePlayerVehicleEventBlock

- Type: class
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "attribute_count": 5, 
  "attribute_names": [
    "blockAspects", 
    "onFinishScript", 
    "onStartScript"
  ], 
  "bases": [
    "visual_script.tunable_event_block.TunableEventBlock", 
    "visual_script_client.vehicle_common.TriggerListener"
  ]
}

**Additional Topics:** Equipment and Consumables, Events and Handlers, Vehicles

### visual_script_client.player_blocks.TunablePlayerVehicleEventBlock.blockAspects

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (cls)

**Attributes and Metadata (JSON):**

{
  "owner_class": "visual_script_client.player_blocks.TunablePlayerVehicleEventBlock"
}

**Additional Topics:** Equipment and Consumables, Events and Handlers, Vehicles

### visual_script_client.player_blocks.TunablePlayerVehicleEventBlock.onFinishScript

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "visual_script_client.player_blocks.TunablePlayerVehicleEventBlock"
}

**Additional Topics:** Equipment and Consumables, Events and Handlers, Vehicles

### visual_script_client.player_blocks.TunablePlayerVehicleEventBlock.onStartScript

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "visual_script_client.player_blocks.TunablePlayerVehicleEventBlock"
}

**Additional Topics:** Equipment and Consumables, Events and Handlers, Vehicles

### visual_script_client.player_blocks.VScriptEnum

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

**Additional Topics:** Equipment and Consumables

### visual_script_client.player_blocks.VScriptEnum._vs_collectEnumEntries

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (cls)

**Attributes and Metadata (JSON):**

{
  "owner_class": "visual_script_client.player_blocks.VScriptEnum"
}

**Additional Topics:** Equipment and Consumables

### visual_script_client.player_blocks.VScriptEnum.slotType

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (cls)

**Attributes and Metadata (JSON):**

{
  "owner_class": "visual_script_client.player_blocks.VScriptEnum"
}

**Additional Topics:** Equipment and Consumables

### visual_script_client.player_blocks.VScriptEnum.vs_aspects

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (cls)

**Attributes and Metadata (JSON):**

{
  "owner_class": "visual_script_client.player_blocks.VScriptEnum"
}

**Additional Topics:** Equipment and Consumables

### visual_script_client.player_blocks.VScriptEnum.vs_enum

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (cls)

**Attributes and Metadata (JSON):**

{
  "owner_class": "visual_script_client.player_blocks.VScriptEnum"
}

**Additional Topics:** Equipment and Consumables

### visual_script_client.player_blocks.VScriptEnum.vs_name

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (cls)

**Attributes and Metadata (JSON):**

{
  "owner_class": "visual_script_client.player_blocks.VScriptEnum"
}

**Additional Topics:** Equipment and Consumables

### visual_script_client.player_blocks.arrayOf

- Type: function
- Evidence Levels: CONFIRMED
- Signature: (slotType)

**Attributes and Metadata (JSON):**

{
  "callable": true
}

**Additional Topics:** Equipment and Consumables

### visual_script_client.player_blocks.buildStrKeysValue

- Type: function
- Evidence Levels: CONFIRMED
- Signature: (*args)

**Attributes and Metadata (JSON):**

{
  "callable": true
}

**Additional Topics:** Equipment and Consumables

### visual_script_client.player_blocks.dependencyImporter

- Type: function
- Evidence Levels: CONFIRMED
- Signature: (*modules)

**Attributes and Metadata (JSON):**

{
  "callable": true
}

**Additional Topics:** Equipment and Consumables

### visual_script_client.player_blocks.errorVScript

- Type: function
- Evidence Levels: CONFIRMED
- Signature: (owner, msg)

**Attributes and Metadata (JSON):**

{
  "callable": true
}

**Additional Topics:** Equipment and Consumables

### visual_script_client.player_blocks.getPartName

- Type: function
- Evidence Levels: CONFIRMED
- Signature: (originalPartName)

**Attributes and Metadata (JSON):**

{
  "callable": true
}

**Additional Topics:** Equipment and Consumables

### visual_script_client.player_blocks.getPartNames

- Type: function
- Evidence Levels: CONFIRMED
- Signature: (originalPartName)

**Attributes and Metadata (JSON):**

{
  "callable": true
}

**Additional Topics:** Equipment and Consumables

### visual_script_client.player_blocks.getPartState

- Type: function
- Evidence Levels: CONFIRMED
- Signature: (originalPartName)

**Attributes and Metadata (JSON):**

{
  "callable": true
}

**Additional Topics:** Equipment and Consumables

### visual_script_client.player_blocks.isMainGunInstallation

- Type: function
- Evidence Levels: CONFIRMED
- Signature: (gunInstallationIndex)

**Attributes and Metadata (JSON):**

{
  "callable": true
}

**Additional Topics:** Equipment and Consumables

## Relationships

- visual_script_client.player_blocks.GetPlayerVehicleTankmanState - **INHERITS** -> visual_script.block.Block (Runtime class __bases__)
- visual_script_client.player_blocks.GetPlayerVehicleTankmanState - **INHERITS** -> visual_script_client.player_blocks.PlayerMeta (Runtime class __bases__)
- visual_script_client.player_blocks.GetPlayerVehicleTankmanState - **DECLARES_METHOD** -> visual_script_client.player_blocks.GetPlayerVehicleTankmanState._execState (Runtime class dictionary)
- visual_script_client.player_blocks.GetPlayerVehicleTankmanState - **DECLARES_METHOD** -> visual_script_client.player_blocks.GetPlayerVehicleTankmanState.blockAspects (Runtime class dictionary)
- visual_script_client.player_blocks.GetPlayerVehicleTankmanState - **DECLARES_METHOD** -> visual_script_client.player_blocks.GetPlayerVehicleTankmanState._execHasTankman (Runtime class dictionary)
- visual_script_client.player_blocks - **IMPORTS** -> items.vehicles (Runtime module namespace reference)
- visual_script_client.player_blocks.GetPlayerVehicleDeviceState - **INHERITS** -> visual_script.block.Block (Runtime class __bases__)
- visual_script_client.player_blocks.GetPlayerVehicleDeviceState - **INHERITS** -> visual_script_client.player_blocks.PlayerMeta (Runtime class __bases__)
- visual_script_client.player_blocks.GetPlayerVehicleDeviceState - **DECLARES_METHOD** -> visual_script_client.player_blocks.GetPlayerVehicleDeviceState._execHasDevice (Runtime class dictionary)
- visual_script_client.player_blocks.GetPlayerVehicleDeviceState - **DECLARES_METHOD** -> visual_script_client.player_blocks.GetPlayerVehicleDeviceState._execState (Runtime class dictionary)
- visual_script_client.player_blocks.GetPlayerVehicleDeviceState - **DECLARES_METHOD** -> visual_script_client.player_blocks.GetPlayerVehicleDeviceState.blockAspects (Runtime class dictionary)
- visual_script_client.player_blocks.PlayerControlMode - **INHERITS** -> visual_script.type.VScriptEnum (Runtime class __bases__)
- visual_script_client.player_blocks.PlayerControlMode - **DECLARES_METHOD** -> visual_script_client.player_blocks.PlayerControlMode.slotType (Runtime class dictionary)
- visual_script_client.player_blocks.PlayerControlMode - **DECLARES_METHOD** -> visual_script_client.player_blocks.PlayerControlMode.vs_enum (Runtime class dictionary)
- visual_script_client.player_blocks.PlayerControlMode - **DECLARES_METHOD** -> visual_script_client.player_blocks.PlayerControlMode._vs_collectEnumEntries (Runtime class dictionary)
- visual_script_client.player_blocks.PlayerControlMode - **DECLARES_METHOD** -> visual_script_client.player_blocks.PlayerControlMode.nameToIndex (Runtime class dictionary)
- visual_script_client.player_blocks.PlayerControlMode - **DECLARES_METHOD** -> visual_script_client.player_blocks.PlayerControlMode.vs_aspects (Runtime class dictionary)
- visual_script_client.player_blocks.OnPlayerVehicleDeviceCrit - **INHERITS** -> visual_script_client.vehicle_common.TunablePlayerVehicleEventBlock (Runtime class __bases__)
- visual_script_client.player_blocks.OnPlayerVehicleDeviceCrit - **INHERITS** -> visual_script_client.player_blocks.PlayerEventMeta (Runtime class __bases__)
- visual_script_client.player_blocks.OnPlayerVehicleDeviceCrit - **DECLARES_METHOD** -> visual_script_client.player_blocks.OnPlayerVehicleDeviceCrit._callOutput (Runtime class dictionary)
- visual_script_client.player_blocks.OnPlayerVehicleDeviceCrit - **DECLARES_METHOD** -> visual_script_client.player_blocks.OnPlayerVehicleDeviceCrit.onPlayerVehicleDeviceEvent (Runtime class dictionary)
- visual_script_client.player_blocks - **IMPORTS** -> AvatarInputHandler.gun_marker_ctrl (Runtime module namespace reference)
- visual_script_client.player_blocks.EQUIPMENT_STAGES - **DECLARES_METHOD** -> visual_script_client.player_blocks.EQUIPMENT_STAGES.toString (Runtime class dictionary)
- visual_script_client.player_blocks.ASPECT - **INHERITS** -> __builtin__.object (Runtime class __bases__)
- visual_script_client.player_blocks.IsControlModeActive - **INHERITS** -> visual_script.block.Block (Runtime class __bases__)
- visual_script_client.player_blocks.IsControlModeActive - **INHERITS** -> visual_script_client.player_blocks.PlayerEventMeta (Runtime class __bases__)
- visual_script_client.player_blocks.IsControlModeActive - **DECLARES_METHOD** -> visual_script_client.player_blocks.IsControlModeActive.blockAspects (Runtime class dictionary)
- visual_script_client.player_blocks.IsControlModeActive - **DECLARES_METHOD** -> visual_script_client.player_blocks.IsControlModeActive._IsControlModeActive__execute (Runtime class dictionary)
- visual_script_client.player_blocks.OnPlayerVehicleContinuousBurstStart - **INHERITS** -> visual_script_client.vehicle_common.TunablePlayerVehicleEventBlock (Runtime class __bases__)
- visual_script_client.player_blocks.OnPlayerVehicleContinuousBurstStart - **INHERITS** -> visual_script_client.player_blocks.PlayerEventMeta (Runtime class __bases__)
- visual_script_client.player_blocks.OnPlayerVehicleContinuousBurstStart - **DECLARES_METHOD** -> visual_script_client.player_blocks.OnPlayerVehicleContinuousBurstStart._callOutput (Runtime class dictionary)
- visual_script_client.player_blocks.OnPlayerVehicleContinuousBurstStart - **DECLARES_METHOD** -> visual_script_client.player_blocks.OnPlayerVehicleContinuousBurstStart.onPlayerContinuousBurstStart (Runtime class dictionary)
- visual_script_client.player_blocks.PlayerEventMeta - **INHERITS** -> visual_script_client.player_blocks.PlayerMeta (Runtime class __bases__)
- visual_script_client.player_blocks.PlayerEventMeta - **DECLARES_METHOD** -> visual_script_client.player_blocks.PlayerEventMeta.blockIcon (Runtime class dictionary)
- visual_script_client.player_blocks.GetPlayerGunMarkerInfo - **INHERITS** -> visual_script.block.Block (Runtime class __bases__)
- visual_script_client.player_blocks.GetPlayerGunMarkerInfo - **INHERITS** -> visual_script_client.player_blocks.PlayerMeta (Runtime class __bases__)
- visual_script_client.player_blocks.GetPlayerGunMarkerInfo - **DECLARES_PROPERTY** -> visual_script_client.player_blocks.GetPlayerGunMarkerInfo._markerInfo (Runtime property descriptor)
- visual_script_client.player_blocks.GetPlayerGunMarkerInfo - **DECLARES_METHOD** -> visual_script_client.player_blocks.GetPlayerGunMarkerInfo._getDirection (Runtime class dictionary)
- visual_script_client.player_blocks.GetPlayerGunMarkerInfo - **DECLARES_METHOD** -> visual_script_client.player_blocks.GetPlayerGunMarkerInfo._getPosition (Runtime class dictionary)
- visual_script_client.player_blocks.GetPlayerGunMarkerInfo - **DECLARES_METHOD** -> visual_script_client.player_blocks.GetPlayerGunMarkerInfo._getSize (Runtime class dictionary)
- visual_script_client.player_blocks.OnPlayerShotHit - **INHERITS** -> visual_script_client.vehicle_common.TunablePlayerVehicleEventBlock (Runtime class __bases__)
- visual_script_client.player_blocks.OnPlayerShotHit - **INHERITS** -> visual_script_client.player_blocks.PlayerEventMeta (Runtime class __bases__)
- visual_script_client.player_blocks.OnPlayerShotHit - **DECLARES_METHOD** -> visual_script_client.player_blocks.OnPlayerShotHit._callOutput (Runtime class dictionary)
- visual_script_client.player_blocks.OnPlayerShotHit - **DECLARES_METHOD** -> visual_script_client.player_blocks.OnPlayerShotHit.onPlayerShotHit (Runtime class dictionary)
- visual_script_client.player_blocks.EDITOR_TYPE - **INHERITS** -> __builtin__.object (Runtime class __bases__)
- visual_script_client.player_blocks.OnPlayerSnipeMode - **INHERITS** -> visual_script.tunable_event_block.TunableEventBlock (Runtime class __bases__)
- visual_script_client.player_blocks.OnPlayerSnipeMode - **INHERITS** -> visual_script_client.player_blocks.PlayerEventMeta (Runtime class __bases__)
- visual_script_client.player_blocks.OnPlayerSnipeMode - **INHERITS** -> visual_script_client.vehicle_common.TriggerListener (Runtime class __bases__)
- visual_script_client.player_blocks.OnPlayerSnipeMode - **DECLARES_METHOD** -> visual_script_client.player_blocks.OnPlayerSnipeMode.onTriggerDeactivated (Runtime class dictionary)
- visual_script_client.player_blocks.OnPlayerSnipeMode - **DECLARES_METHOD** -> visual_script_client.player_blocks.OnPlayerSnipeMode.onFinishScript (Runtime class dictionary)
- visual_script_client.player_blocks.OnPlayerSnipeMode - **DECLARES_METHOD** -> visual_script_client.player_blocks.OnPlayerSnipeMode.onTriggerActivated (Runtime class dictionary)
- visual_script_client.player_blocks.OnPlayerSnipeMode - **DECLARES_METHOD** -> visual_script_client.player_blocks.OnPlayerSnipeMode._callOnEnter (Runtime class dictionary)
- visual_script_client.player_blocks.OnPlayerSnipeMode - **DECLARES_METHOD** -> visual_script_client.player_blocks.OnPlayerSnipeMode._callOnExit (Runtime class dictionary)
- visual_script_client.player_blocks.OnPlayerSnipeMode - **DECLARES_METHOD** -> visual_script_client.player_blocks.OnPlayerSnipeMode.onStartScript (Runtime class dictionary)
- visual_script_client.player_blocks.Meta - **INHERITS** -> __builtin__.object (Runtime class __bases__)
- visual_script_client.player_blocks.Meta - **DECLARES_METHOD** -> visual_script_client.player_blocks.Meta.blockCategory (Runtime class dictionary)
- visual_script_client.player_blocks.Meta - **DECLARES_METHOD** -> visual_script_client.player_blocks.Meta.blockName (Runtime class dictionary)
- visual_script_client.player_blocks.Meta - **DECLARES_METHOD** -> visual_script_client.player_blocks.Meta.blockIcon (Runtime class dictionary)
- visual_script_client.player_blocks.Meta - **DECLARES_METHOD** -> visual_script_client.player_blocks.Meta.blockAspects (Runtime class dictionary)
- visual_script_client.player_blocks.Meta - **DECLARES_METHOD** -> visual_script_client.player_blocks.Meta.mode (Runtime class dictionary)
- visual_script_client.player_blocks.Meta - **DECLARES_METHOD** -> visual_script_client.player_blocks.Meta.blockColor (Runtime class dictionary)
- visual_script_client.player_blocks.Meta - **DECLARES_METHOD** -> visual_script_client.player_blocks.Meta.blockModule (Runtime class dictionary)
- visual_script_client.player_blocks.Meta - **DECLARES_METHOD** -> visual_script_client.player_blocks.Meta.initParams (Runtime class dictionary)
- visual_script_client.player_blocks.OnPlayerSPGMode - **INHERITS** -> visual_script.tunable_event_block.TunableEventBlock (Runtime class __bases__)
- visual_script_client.player_blocks.OnPlayerSPGMode - **INHERITS** -> visual_script_client.player_blocks.PlayerEventMeta (Runtime class __bases__)
- visual_script_client.player_blocks.OnPlayerSPGMode - **INHERITS** -> visual_script_client.vehicle_common.TriggerListener (Runtime class __bases__)
- visual_script_client.player_blocks.OnPlayerSPGMode - **DECLARES_METHOD** -> visual_script_client.player_blocks.OnPlayerSPGMode.onFinishScript (Runtime class dictionary)
- visual_script_client.player_blocks.OnPlayerSPGMode - **DECLARES_METHOD** -> visual_script_client.player_blocks.OnPlayerSPGMode.onTriggerActivated (Runtime class dictionary)
- visual_script_client.player_blocks.OnPlayerSPGMode - **DECLARES_METHOD** -> visual_script_client.player_blocks.OnPlayerSPGMode._callOnExit (Runtime class dictionary)
- visual_script_client.player_blocks.OnPlayerSPGMode - **DECLARES_METHOD** -> visual_script_client.player_blocks.OnPlayerSPGMode.onStartScript (Runtime class dictionary)
- visual_script_client.player_blocks.OnPlayerSPGMode - **DECLARES_METHOD** -> visual_script_client.player_blocks.OnPlayerSPGMode._callOnEnterTrajectory (Runtime class dictionary)
- visual_script_client.player_blocks.OnPlayerSPGMode - **DECLARES_METHOD** -> visual_script_client.player_blocks.OnPlayerSPGMode._callOnEnterTopDown (Runtime class dictionary)
- visual_script_client.player_blocks.OnPlayerVehicleTankmanEvent - **INHERITS** -> visual_script_client.vehicle_common.TunablePlayerVehicleEventBlock (Runtime class __bases__)
- visual_script_client.player_blocks.OnPlayerVehicleTankmanEvent - **INHERITS** -> visual_script_client.player_blocks.PlayerEventMeta (Runtime class __bases__)
- visual_script_client.player_blocks.OnPlayerVehicleTankmanEvent - **DECLARES_METHOD** -> visual_script_client.player_blocks.OnPlayerVehicleTankmanEvent._callOutput (Runtime class dictionary)
- visual_script_client.player_blocks.OnPlayerVehicleTankmanEvent - **DECLARES_METHOD** -> visual_script_client.player_blocks.OnPlayerVehicleTankmanEvent.onPlayerVehicleTankmanEvent (Runtime class dictionary)
- visual_script_client.player_blocks.OnVehicleSixthSenseActivated - **INHERITS** -> visual_script_client.vehicle_common.TunablePlayerVehicleEventBlock (Runtime class __bases__)
- visual_script_client.player_blocks.OnVehicleSixthSenseActivated - **INHERITS** -> visual_script_client.player_blocks.PlayerEventMeta (Runtime class __bases__)
- visual_script_client.player_blocks.OnVehicleSixthSenseActivated - **DECLARES_METHOD** -> visual_script_client.player_blocks.OnVehicleSixthSenseActivated.onSixthSenceActivated (Runtime class dictionary)
- visual_script_client.player_blocks.OnPlayerControlModeChange - **INHERITS** -> visual_script.tunable_event_block.TunableEventBlock (Runtime class __bases__)
- visual_script_client.player_blocks.OnPlayerControlModeChange - **INHERITS** -> visual_script_client.player_blocks.PlayerEventMeta (Runtime class __bases__)
- visual_script_client.player_blocks.OnPlayerControlModeChange - **INHERITS** -> visual_script_client.vehicle_common.TriggerListener (Runtime class __bases__)
- visual_script_client.player_blocks.OnPlayerControlModeChange - **DECLARES_METHOD** -> visual_script_client.player_blocks.OnPlayerControlModeChange.onFinishScript (Runtime class dictionary)
- visual_script_client.player_blocks.OnPlayerControlModeChange - **DECLARES_METHOD** -> visual_script_client.player_blocks.OnPlayerControlModeChange.onTriggerActivated (Runtime class dictionary)
- visual_script_client.player_blocks.OnPlayerControlModeChange - **DECLARES_METHOD** -> visual_script_client.player_blocks.OnPlayerControlModeChange._callOnEnter (Runtime class dictionary)
- visual_script_client.player_blocks.OnPlayerControlModeChange - **DECLARES_METHOD** -> visual_script_client.player_blocks.OnPlayerControlModeChange._callOnExit (Runtime class dictionary)
- visual_script_client.player_blocks.OnPlayerControlModeChange - **DECLARES_METHOD** -> visual_script_client.player_blocks.OnPlayerControlModeChange._OnPlayerControlModeChange__setOutputValues (Runtime class dictionary)
- visual_script_client.player_blocks.OnPlayerControlModeChange - **DECLARES_METHOD** -> visual_script_client.player_blocks.OnPlayerControlModeChange.onStartScript (Runtime class dictionary)
- visual_script_client.player_blocks.OnPlayerControlModeChange - **DECLARES_METHOD** -> visual_script_client.player_blocks.OnPlayerControlModeChange.captionText (Runtime class dictionary)
- visual_script_client.player_blocks.OnPlayerControlModeChange - **DECLARES_METHOD** -> visual_script_client.player_blocks.OnPlayerControlModeChange.initParams (Runtime class dictionary)
- visual_script_client.player_blocks.TunablePlayerVehicleEventBlock - **INHERITS** -> visual_script.tunable_event_block.TunableEventBlock (Runtime class __bases__)
- visual_script_client.player_blocks.TunablePlayerVehicleEventBlock - **INHERITS** -> visual_script_client.vehicle_common.TriggerListener (Runtime class __bases__)
- visual_script_client.player_blocks.TunablePlayerVehicleEventBlock - **DECLARES_METHOD** -> visual_script_client.player_blocks.TunablePlayerVehicleEventBlock.blockAspects (Runtime class dictionary)
- visual_script_client.player_blocks.TunablePlayerVehicleEventBlock - **DECLARES_METHOD** -> visual_script_client.player_blocks.TunablePlayerVehicleEventBlock.onFinishScript (Runtime class dictionary)
- visual_script_client.player_blocks.TunablePlayerVehicleEventBlock - **DECLARES_METHOD** -> visual_script_client.player_blocks.TunablePlayerVehicleEventBlock.onStartScript (Runtime class dictionary)
- visual_script_client.player_blocks - **IMPORTS** -> typing (Runtime module namespace reference)
- visual_script_client.player_blocks.OnPlayerUsedAOEEquipment - **INHERITS** -> visual_script_client.vehicle_common.TunablePlayerVehicleEventBlock (Runtime class __bases__)
- visual_script_client.player_blocks.OnPlayerUsedAOEEquipment - **INHERITS** -> visual_script_client.player_blocks.PlayerEventMeta (Runtime class __bases__)
- visual_script_client.player_blocks.OnPlayerUsedAOEEquipment - **DECLARES_METHOD** -> visual_script_client.player_blocks.OnPlayerUsedAOEEquipment.onPlayerUsedAoEEquipment (Runtime class dictionary)
- visual_script_client.player_blocks.OnPlayerAutoAim - **INHERITS** -> visual_script_client.vehicle_common.TunablePlayerVehicleEventBlock (Runtime class __bases__)
- visual_script_client.player_blocks.OnPlayerAutoAim - **INHERITS** -> visual_script_client.player_blocks.PlayerEventMeta (Runtime class __bases__)
- visual_script_client.player_blocks.OnPlayerAutoAim - **INHERITS** -> visual_script_client.vehicle_common.TriggerListener (Runtime class __bases__)
- visual_script_client.player_blocks.OnPlayerAutoAim - **DECLARES_METHOD** -> visual_script_client.player_blocks.OnPlayerAutoAim.onTriggerDeactivated (Runtime class dictionary)
- visual_script_client.player_blocks.OnPlayerAutoAim - **DECLARES_METHOD** -> visual_script_client.player_blocks.OnPlayerAutoAim.onFinishScript (Runtime class dictionary)
- visual_script_client.player_blocks.OnPlayerAutoAim - **DECLARES_METHOD** -> visual_script_client.player_blocks.OnPlayerAutoAim.onTriggerActivated (Runtime class dictionary)
- visual_script_client.player_blocks.OnPlayerAutoAim - **DECLARES_METHOD** -> visual_script_client.player_blocks.OnPlayerAutoAim._callOnEnter (Runtime class dictionary)
- visual_script_client.player_blocks.OnPlayerAutoAim - **DECLARES_METHOD** -> visual_script_client.player_blocks.OnPlayerAutoAim._callOnExit (Runtime class dictionary)
- visual_script_client.player_blocks.OnPlayerAutoAim - **DECLARES_METHOD** -> visual_script_client.player_blocks.OnPlayerAutoAim.onStartScript (Runtime class dictionary)
- visual_script_client.player_blocks.OnPlayerVehicleDiscreteShoot - **INHERITS** -> visual_script_client.vehicle_common.TunablePlayerVehicleEventBlock (Runtime class __bases__)
- visual_script_client.player_blocks.OnPlayerVehicleDiscreteShoot - **INHERITS** -> visual_script_client.player_blocks.PlayerEventMeta (Runtime class __bases__)
- visual_script_client.player_blocks.OnPlayerVehicleDiscreteShoot - **DECLARES_METHOD** -> visual_script_client.player_blocks.OnPlayerVehicleDiscreteShoot._callOutput (Runtime class dictionary)
- visual_script_client.player_blocks.OnPlayerVehicleDiscreteShoot - **DECLARES_METHOD** -> visual_script_client.player_blocks.OnPlayerVehicleDiscreteShoot.onPlayerDiscreteShoot (Runtime class dictionary)
- visual_script_client.player_blocks - **IMPORTS** -> BigWorld (Runtime module namespace reference)
- visual_script_client.player_blocks.OnGunMarkerPenetrationStateChanged - **INHERITS** -> visual_script.tunable_event_block.TunableEventBlock (Runtime class __bases__)
- visual_script_client.player_blocks.OnGunMarkerPenetrationStateChanged - **INHERITS** -> visual_script_client.player_blocks.PlayerEventMeta (Runtime class __bases__)
- visual_script_client.player_blocks.OnGunMarkerPenetrationStateChanged - **DECLARES_METHOD** -> visual_script_client.player_blocks.OnGunMarkerPenetrationStateChanged._callOutput (Runtime class dictionary)
- visual_script_client.player_blocks.OnGunMarkerPenetrationStateChanged - **DECLARES_METHOD** -> visual_script_client.player_blocks.OnGunMarkerPenetrationStateChanged.onStartScript (Runtime class dictionary)
- visual_script_client.player_blocks.OnGunMarkerPenetrationStateChanged - **DECLARES_METHOD** -> visual_script_client.player_blocks.OnGunMarkerPenetrationStateChanged._onGunMarkerStateChanged (Runtime class dictionary)
- visual_script_client.player_blocks.OnGunMarkerPenetrationStateChanged - **DECLARES_METHOD** -> visual_script_client.player_blocks.OnGunMarkerPenetrationStateChanged.onFinishScript (Runtime class dictionary)
- visual_script_client.player_blocks.OnPlayerVehicleFireEvent - **INHERITS** -> visual_script_client.vehicle_common.TunablePlayerVehicleEventBlock (Runtime class __bases__)
- visual_script_client.player_blocks.OnPlayerVehicleFireEvent - **INHERITS** -> visual_script_client.player_blocks.PlayerEventMeta (Runtime class __bases__)
- visual_script_client.player_blocks.OnPlayerVehicleFireEvent - **DECLARES_METHOD** -> visual_script_client.player_blocks.OnPlayerVehicleFireEvent.onPlayerVehicleFireEvent (Runtime class dictionary)
- visual_script_client.player_blocks.OnPlayerVehicleFireEvent - **DECLARES_METHOD** -> visual_script_client.player_blocks.OnPlayerVehicleFireEvent._callOutput (Runtime class dictionary)
- visual_script_client.player_blocks.GetPlayerEquipmentState - **INHERITS** -> visual_script.block.Block (Runtime class __bases__)
- visual_script_client.player_blocks.GetPlayerEquipmentState - **INHERITS** -> visual_script_client.player_blocks.PlayerMeta (Runtime class __bases__)
- visual_script_client.player_blocks.GetPlayerEquipmentState - **DECLARES_METHOD** -> visual_script_client.player_blocks.GetPlayerEquipmentState._getPrevStage (Runtime class dictionary)
- visual_script_client.player_blocks.GetPlayerEquipmentState - **DECLARES_METHOD** -> visual_script_client.player_blocks.GetPlayerEquipmentState._getIsReady (Runtime class dictionary)
- visual_script_client.player_blocks.GetPlayerEquipmentState - **DECLARES_METHOD** -> visual_script_client.player_blocks.GetPlayerEquipmentState._getTotalTime (Runtime class dictionary)
- visual_script_client.player_blocks.GetPlayerEquipmentState - **DECLARES_METHOD** -> visual_script_client.player_blocks.GetPlayerEquipmentState._getStage (Runtime class dictionary)
- visual_script_client.player_blocks.GetPlayerEquipmentState - **DECLARES_METHOD** -> visual_script_client.player_blocks.GetPlayerEquipmentState._isAvailableToUse (Runtime class dictionary)
- visual_script_client.player_blocks.GetPlayerEquipmentState - **DECLARES_METHOD** -> visual_script_client.player_blocks.GetPlayerEquipmentState._canBeActivated (Runtime class dictionary)
- visual_script_client.player_blocks.GetPlayerEquipmentState - **DECLARES_METHOD** -> visual_script_client.player_blocks.GetPlayerEquipmentState._isEquipped (Runtime class dictionary)
- visual_script_client.player_blocks.GetPlayerEquipmentState - **DECLARES_PROPERTY** -> visual_script_client.player_blocks.GetPlayerEquipmentState._equipment (Runtime property descriptor)
- visual_script_client.player_blocks.PlayerMeta - **INHERITS** -> visual_script.block.Meta (Runtime class __bases__)
- visual_script_client.player_blocks.PlayerMeta - **DECLARES_METHOD** -> visual_script_client.player_blocks.PlayerMeta.blockCategory (Runtime class dictionary)
- visual_script_client.player_blocks.PlayerMeta - **DECLARES_PROPERTY** -> visual_script_client.player_blocks.PlayerMeta._avatar (Runtime property descriptor)
- visual_script_client.player_blocks.PlayerMeta - **DECLARES_METHOD** -> visual_script_client.player_blocks.PlayerMeta.blockColor (Runtime class dictionary)
- visual_script_client.player_blocks.PlayerMeta - **DECLARES_METHOD** -> visual_script_client.player_blocks.PlayerMeta.blockAspects (Runtime class dictionary)
- visual_script_client.player_blocks.PlayerMeta - **DECLARES_METHOD** -> visual_script_client.player_blocks.PlayerMeta.blockIcon (Runtime class dictionary)
- visual_script_client.player_blocks.OnPlayerVehicleContinuousBurstStop - **INHERITS** -> visual_script_client.vehicle_common.TunablePlayerVehicleEventBlock (Runtime class __bases__)
- visual_script_client.player_blocks.OnPlayerVehicleContinuousBurstStop - **INHERITS** -> visual_script_client.player_blocks.PlayerEventMeta (Runtime class __bases__)
- visual_script_client.player_blocks.OnPlayerVehicleContinuousBurstStop - **DECLARES_METHOD** -> visual_script_client.player_blocks.OnPlayerVehicleContinuousBurstStop._callOutput (Runtime class dictionary)
- visual_script_client.player_blocks.OnPlayerVehicleContinuousBurstStop - **DECLARES_METHOD** -> visual_script_client.player_blocks.OnPlayerVehicleContinuousBurstStop.onPlayerContinuousBurstStop (Runtime class dictionary)
- visual_script_client.player_blocks.OnShowTracer - **INHERITS** -> visual_script_client.vehicle_common.TunablePlayerVehicleEventBlock (Runtime class __bases__)
- visual_script_client.player_blocks.OnShowTracer - **INHERITS** -> visual_script_client.player_blocks.PlayerEventMeta (Runtime class __bases__)
- visual_script_client.player_blocks.OnShowTracer - **DECLARES_METHOD** -> visual_script_client.player_blocks.OnShowTracer._callOutput (Runtime class dictionary)
- visual_script_client.player_blocks.OnShowTracer - **DECLARES_METHOD** -> visual_script_client.player_blocks.OnShowTracer.onShowTracer (Runtime class dictionary)
- visual_script_client.player_blocks.OnPlayerVehicleStun - **INHERITS** -> visual_script_client.vehicle_common.TunablePlayerVehicleEventBlock (Runtime class __bases__)
- visual_script_client.player_blocks.OnPlayerVehicleStun - **INHERITS** -> visual_script_client.player_blocks.PlayerEventMeta (Runtime class __bases__)
- visual_script_client.player_blocks.OnPlayerVehicleStun - **DECLARES_METHOD** -> visual_script_client.player_blocks.OnPlayerVehicleStun._callOutput (Runtime class dictionary)
- visual_script_client.player_blocks.OnPlayerVehicleStun - **DECLARES_METHOD** -> visual_script_client.player_blocks.OnPlayerVehicleStun.onStunInfoUpdated (Runtime class dictionary)
- visual_script_client.player_blocks.OnPlayerVehicleStun - **DECLARES_METHOD** -> visual_script_client.player_blocks.OnPlayerVehicleStun._reset (Runtime class dictionary)
- visual_script_client.player_blocks.GetPlayerGunDispersionAngles - **INHERITS** -> visual_script.block.Block (Runtime class __bases__)
- visual_script_client.player_blocks.GetPlayerGunDispersionAngles - **INHERITS** -> visual_script_client.player_blocks.PlayerMeta (Runtime class __bases__)
- visual_script_client.player_blocks.GetPlayerGunDispersionAngles - **DECLARES_METHOD** -> visual_script_client.player_blocks.GetPlayerGunDispersionAngles._getIdealDispersion (Runtime class dictionary)
- visual_script_client.player_blocks.GetPlayerGunDispersionAngles - **DECLARES_METHOD** -> visual_script_client.player_blocks.GetPlayerGunDispersionAngles._getCurrentDispersions (Runtime class dictionary)
- visual_script_client.player_blocks.OnPlayerVehicleAreaTrigger - **INHERITS** -> visual_script_client.vehicle_common.TunablePlayerVehicleEventBlock (Runtime class __bases__)
- visual_script_client.player_blocks.OnPlayerVehicleAreaTrigger - **INHERITS** -> visual_script_client.player_blocks.PlayerEventMeta (Runtime class __bases__)
- visual_script_client.player_blocks.OnPlayerVehicleAreaTrigger - **DECLARES_METHOD** -> visual_script_client.player_blocks.OnPlayerVehicleAreaTrigger._callOutput (Runtime class dictionary)
- visual_script_client.player_blocks.OnPlayerVehicleAreaTrigger - **DECLARES_METHOD** -> visual_script_client.player_blocks.OnPlayerVehicleAreaTrigger.validate (Runtime class dictionary)
- visual_script_client.player_blocks.OnPlayerVehicleAreaTrigger - **DECLARES_METHOD** -> visual_script_client.player_blocks.OnPlayerVehicleAreaTrigger.onPlayerEnterTrigger (Runtime class dictionary)
- visual_script_client.player_blocks.GetPlayerVehicleGun - **INHERITS** -> visual_script.block.Block (Runtime class __bases__)
- visual_script_client.player_blocks.GetPlayerVehicleGun - **INHERITS** -> visual_script_client.player_blocks.PlayerMeta (Runtime class __bases__)
- visual_script_client.player_blocks.GetPlayerVehicleGun - **DECLARES_METHOD** -> visual_script_client.player_blocks.GetPlayerVehicleGun._getGunPosition (Runtime class dictionary)
- visual_script_client.player_blocks.GetPlayerVehicleGun - **DECLARES_METHOD** -> visual_script_client.player_blocks.GetPlayerVehicleGun._getGunDirection (Runtime class dictionary)
- visual_script_client.player_blocks.OnPlayerVehicleDetectEnemy - **INHERITS** -> visual_script_client.vehicle_common.TunablePlayerVehicleEventBlock (Runtime class __bases__)
- visual_script_client.player_blocks.OnPlayerVehicleDetectEnemy - **INHERITS** -> visual_script_client.player_blocks.PlayerEventMeta (Runtime class __bases__)
- visual_script_client.player_blocks.OnPlayerVehicleDetectEnemy - **DECLARES_METHOD** -> visual_script_client.player_blocks.OnPlayerVehicleDetectEnemy.onPlayerDetectEnemy (Runtime class dictionary)
- visual_script_client.player_blocks.OnPlayerVehicleDetectEnemy - **DECLARES_METHOD** -> visual_script_client.player_blocks.OnPlayerVehicleDetectEnemy._callOutput (Runtime class dictionary)
- visual_script_client.player_blocks.TunableEventBlock - **INHERITS** -> visual_script.block.Block (Runtime class __bases__)
- visual_script_client.player_blocks.TunableEventBlock - **DECLARES_METHOD** -> visual_script_client.player_blocks.TunableEventBlock._push (Runtime class dictionary)
- visual_script_client.player_blocks.TunableEventBlock - **DECLARES_METHOD** -> visual_script_client.player_blocks.TunableEventBlock.validate (Runtime class dictionary)
- visual_script_client.player_blocks.TunableEventBlock - **DECLARES_METHOD** -> visual_script_client.player_blocks.TunableEventBlock._isReady (Runtime class dictionary)
- visual_script_client.player_blocks.TunableEventBlock - **DECLARES_METHOD** -> visual_script_client.player_blocks.TunableEventBlock.eventProcessor (Runtime class dictionary)
- visual_script_client.player_blocks.GetPlayerShellsState - **INHERITS** -> visual_script.block.Block (Runtime class __bases__)
- visual_script_client.player_blocks.GetPlayerShellsState - **INHERITS** -> visual_script_client.player_blocks.PlayerMeta (Runtime class __bases__)
- visual_script_client.player_blocks.GetPlayerShellsState - **DECLARES_METHOD** -> visual_script_client.player_blocks.GetPlayerShellsState._curLoadPercentLeft (Runtime class dictionary)
- visual_script_client.player_blocks.GetPlayerShellsState - **DECLARES_METHOD** -> visual_script_client.player_blocks.GetPlayerShellsState._shells (Runtime class dictionary)
- visual_script_client.player_blocks.Block - **INHERITS** -> visual_script.block.Meta (Runtime class __bases__)
- visual_script_client.player_blocks.Block - **DECLARES_METHOD** -> visual_script_client.player_blocks.Block._getInitParams (Runtime class dictionary)
- visual_script_client.player_blocks.Block - **DECLARES_METHOD** -> visual_script_client.player_blocks.Block.isOnStartScriptCallRequired (Runtime class dictionary)
- visual_script_client.player_blocks.Block - **DECLARES_METHOD** -> visual_script_client.player_blocks.Block.onStartScript (Runtime class dictionary)
- visual_script_client.player_blocks.Block - **DECLARES_METHOD** -> visual_script_client.player_blocks.Block.blockId (Runtime class dictionary)
- visual_script_client.player_blocks.Block - **DECLARES_METHOD** -> visual_script_client.player_blocks.Block._makeEventInputSlot (Runtime class dictionary)
- visual_script_client.player_blocks.Block - **DECLARES_METHOD** -> visual_script_client.player_blocks.Block.validateAllRequired (Runtime class dictionary)
- visual_script_client.player_blocks.Block - **DECLARES_METHOD** -> visual_script_client.player_blocks.Block.isOnFinishScriptCallRequired (Runtime class dictionary)
- visual_script_client.player_blocks.Block - **DECLARES_METHOD** -> visual_script_client.player_blocks.Block.validate (Runtime class dictionary)
- visual_script_client.player_blocks.Block - **DECLARES_METHOD** -> visual_script_client.player_blocks.Block._writeLog (Runtime class dictionary)
- visual_script_client.player_blocks.Block - **DECLARES_METHOD** -> visual_script_client.player_blocks.Block._makeEventOutputSlot (Runtime class dictionary)
- visual_script_client.player_blocks.Block - **DECLARES_METHOD** -> visual_script_client.player_blocks.Block.planName (Runtime class dictionary)
- visual_script_client.player_blocks.Block - **DECLARES_METHOD** -> visual_script_client.player_blocks.Block._makeDataOutputSlot (Runtime class dictionary)
- visual_script_client.player_blocks.Block - **DECLARES_METHOD** -> visual_script_client.player_blocks.Block._getSlots (Runtime class dictionary)
- visual_script_client.player_blocks.Block - **DECLARES_METHOD** -> visual_script_client.player_blocks.Block._makeDataInputSlot (Runtime class dictionary)
- visual_script_client.player_blocks.Block - **DECLARES_METHOD** -> visual_script_client.player_blocks.Block.onFinishScript (Runtime class dictionary)
- visual_script_client.player_blocks.Block - **DECLARES_METHOD** -> visual_script_client.player_blocks.Block.captionText (Runtime class dictionary)
- visual_script_client.player_blocks - **IMPORTS** -> gui.battle_control.controllers.consumables.equipment_ctrl (Runtime module namespace reference)
- visual_script_client.player_blocks.GetPlayerEquipments - **INHERITS** -> visual_script.block.Block (Runtime class __bases__)
- visual_script_client.player_blocks.GetPlayerEquipments - **INHERITS** -> visual_script_client.player_blocks.PlayerMeta (Runtime class __bases__)
- visual_script_client.player_blocks.GetPlayerEquipments - **DECLARES_METHOD** -> visual_script_client.player_blocks.GetPlayerEquipments._getEquipments (Runtime class dictionary)
- visual_script_client.player_blocks.OnPlayerShotMissed - **INHERITS** -> visual_script_client.vehicle_common.TunablePlayerVehicleEventBlock (Runtime class __bases__)
- visual_script_client.player_blocks.OnPlayerShotMissed - **INHERITS** -> visual_script_client.player_blocks.PlayerEventMeta (Runtime class __bases__)
- visual_script_client.player_blocks.OnPlayerShotMissed - **DECLARES_METHOD** -> visual_script_client.player_blocks.OnPlayerShotMissed._callOutput (Runtime class dictionary)
- visual_script_client.player_blocks.OnPlayerShotMissed - **DECLARES_METHOD** -> visual_script_client.player_blocks.OnPlayerShotMissed.onPlayerShotMissed (Runtime class dictionary)
- visual_script_client.player_blocks.VScriptEnum - **INHERITS** -> __builtin__.object (Runtime class __bases__)
- visual_script_client.player_blocks.VScriptEnum - **DECLARES_METHOD** -> visual_script_client.player_blocks.VScriptEnum.slotType (Runtime class dictionary)
- visual_script_client.player_blocks.VScriptEnum - **DECLARES_METHOD** -> visual_script_client.player_blocks.VScriptEnum.vs_enum (Runtime class dictionary)
- visual_script_client.player_blocks.VScriptEnum - **DECLARES_METHOD** -> visual_script_client.player_blocks.VScriptEnum._vs_collectEnumEntries (Runtime class dictionary)
- visual_script_client.player_blocks.VScriptEnum - **DECLARES_METHOD** -> visual_script_client.player_blocks.VScriptEnum.vs_name (Runtime class dictionary)
- visual_script_client.player_blocks.VScriptEnum - **DECLARES_METHOD** -> visual_script_client.player_blocks.VScriptEnum.vs_aspects (Runtime class dictionary)
- visual_script_client.player_blocks.InitParam - **INHERITS** -> __builtin__.object (Runtime class __bases__)
- visual_script_client.player_blocks.TriggerListener - **INHERITS** -> TriggersManager.ITriggerListener (Runtime class __bases__)
- visual_script_client.player_blocks.TriggerListener - **DECLARES_METHOD** -> visual_script_client.player_blocks.TriggerListener.onPlayerDiscreteShoot (Runtime class dictionary)
- visual_script_client.player_blocks.TriggerListener - **DECLARES_METHOD** -> visual_script_client.player_blocks.TriggerListener.onAutoAim (Runtime class dictionary)
- visual_script_client.player_blocks.TriggerListener - **DECLARES_METHOD** -> visual_script_client.player_blocks.TriggerListener.onPlayerShotMissed (Runtime class dictionary)
- visual_script_client.player_blocks.TriggerListener - **DECLARES_METHOD** -> visual_script_client.player_blocks.TriggerListener.onTriggerActivated (Runtime class dictionary)
- visual_script_client.player_blocks.TriggerListener - **DECLARES_METHOD** -> visual_script_client.player_blocks.TriggerListener.onPlayerVehicleTankmanEvent (Runtime class dictionary)
- visual_script_client.player_blocks.TriggerListener - **DECLARES_METHOD** -> visual_script_client.player_blocks.TriggerListener.onTriggerDeactivated (Runtime class dictionary)
- visual_script_client.player_blocks.TriggerListener - **DECLARES_METHOD** -> visual_script_client.player_blocks.TriggerListener.onPlayerDetected (Runtime class dictionary)
- visual_script_client.player_blocks.TriggerListener - **DECLARES_METHOD** -> visual_script_client.player_blocks.TriggerListener.subscribe (Runtime class dictionary)
- visual_script_client.player_blocks.TriggerListener - **DECLARES_METHOD** -> visual_script_client.player_blocks.TriggerListener.unsubscribe (Runtime class dictionary)
- visual_script_client.player_blocks.TriggerListener - **DECLARES_METHOD** -> visual_script_client.player_blocks.TriggerListener.onShowTracer (Runtime class dictionary)
- visual_script_client.player_blocks.TriggerListener - **DECLARES_METHOD** -> visual_script_client.player_blocks.TriggerListener.onStunInfoUpdated (Runtime class dictionary)
- visual_script_client.player_blocks.TriggerListener - **DECLARES_METHOD** -> visual_script_client.player_blocks.TriggerListener.onPlayerContinuousBurstStop (Runtime class dictionary)
- visual_script_client.player_blocks.TriggerListener - **DECLARES_METHOD** -> visual_script_client.player_blocks.TriggerListener.onSixthSenceActivated (Runtime class dictionary)
- visual_script_client.player_blocks.TriggerListener - **DECLARES_METHOD** -> visual_script_client.player_blocks.TriggerListener.onPlayerUsedAoEEquipment (Runtime class dictionary)
- visual_script_client.player_blocks.TriggerListener - **DECLARES_METHOD** -> visual_script_client.player_blocks.TriggerListener.onPlayerVehicleFireEvent (Runtime class dictionary)
- visual_script_client.player_blocks.TriggerListener - **DECLARES_METHOD** -> visual_script_client.player_blocks.TriggerListener.onPlayerVehicleDeviceEvent (Runtime class dictionary)
- visual_script_client.player_blocks.TriggerListener - **DECLARES_METHOD** -> visual_script_client.player_blocks.TriggerListener.onPlayerContinuousBurstStart (Runtime class dictionary)
- visual_script_client.player_blocks.TriggerListener - **DECLARES_METHOD** -> visual_script_client.player_blocks.TriggerListener.onPlayerEnterTrigger (Runtime class dictionary)
- visual_script_client.player_blocks.TriggerListener - **DECLARES_METHOD** -> visual_script_client.player_blocks.TriggerListener.onPlayerDetectEnemy (Runtime class dictionary)
- visual_script_client.player_blocks.TriggerListener - **DECLARES_METHOD** -> visual_script_client.player_blocks.TriggerListener.destroy (Runtime class dictionary)
- visual_script_client.player_blocks.TriggerListener - **DECLARES_METHOD** -> visual_script_client.player_blocks.TriggerListener.onPlayerMove (Runtime class dictionary)
- visual_script_client.player_blocks.TriggerListener - **DECLARES_METHOD** -> visual_script_client.player_blocks.TriggerListener.onPlayerShotHit (Runtime class dictionary)
- visual_script_client.player_blocks - **IMPORTS** -> weakref (Runtime module namespace reference)
- visual_script_client.player_blocks.SLOT_TYPE - **INHERITS** -> __builtin__.object (Runtime class __bases__)
- visual_script_client.player_blocks - **IMPORTS** -> TriggersManager (Runtime module namespace reference)
- visual_script_client.player_blocks - **IMPORTS** -> helpers (Runtime module namespace reference)
- visual_script_client.player_blocks.OnPlayerMoveVehicle - **INHERITS** -> visual_script_client.vehicle_common.TunablePlayerVehicleEventBlock (Runtime class __bases__)
- visual_script_client.player_blocks.OnPlayerMoveVehicle - **INHERITS** -> visual_script_client.player_blocks.PlayerEventMeta (Runtime class __bases__)
- visual_script_client.player_blocks.OnPlayerMoveVehicle - **DECLARES_METHOD** -> visual_script_client.player_blocks.OnPlayerMoveVehicle._processMoveCommand (Runtime class dictionary)
- visual_script_client.player_blocks.OnPlayerMoveVehicle - **DECLARES_METHOD** -> visual_script_client.player_blocks.OnPlayerMoveVehicle.onPlayerMove (Runtime class dictionary)
- visual_script_client.player_blocks.Stage - **INHERITS** -> visual_script.type.VScriptEnum (Runtime class __bases__)
- visual_script_client.player_blocks.Stage - **DECLARES_METHOD** -> visual_script_client.player_blocks.Stage.vs_name (Runtime class dictionary)
- visual_script_client.player_blocks.Stage - **DECLARES_METHOD** -> visual_script_client.player_blocks.Stage.vs_enum (Runtime class dictionary)
- visual_script_client.player_blocks - **IMPORTS** -> Avatar (Runtime module namespace reference)