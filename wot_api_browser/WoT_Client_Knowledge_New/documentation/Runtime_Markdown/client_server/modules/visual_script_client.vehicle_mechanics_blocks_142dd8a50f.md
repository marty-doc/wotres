# visual_script_client.vehicle_mechanics_blocks

- **Source:** REPL
- **Source Status:** CONFIRMED
- **Topic:** Client-Server Communication
- **Identifier:** REPL://module/visual_script_client.vehicle_mechanics_blocks
- **Objects:** 318
- **Updated:** 2026-12-02 11:23:38

## Objects

### visual_script_client.vehicle_mechanics_blocks

- Type: module
- Evidence Levels: CONFIRMED

**Representation:**

scripts/client/visual_script_client/vehicle_mechanics_blocks.pyc

**Attributes and Metadata (JSON):**

{
  "attribute_count": 85, 
  "attribute_names": [
    "ASPECT", 
    "AUTORELOADER_SURGE_RESTRICTION", 
    "AcceleratorStatusEnum", 
    "AutoreloaderSurgeStateEnum", 
    "BUSTLE_FEED_SWITCH_ACCESS", 
    "BigWorld", 
    "Block", 
    "BustleFeedStateEnum", 
    "ConcentrationModeStateEnum", 
    "GetTemperatureTimeLeft", 
    "HeatingZonesGunEnum", 
    "IMechanicCommandsListenerLogic", 
    "IWheeledDashListenerLogic", 
    "LowChargeShotStateEnum", 
    "OVERHEAT_GAIN_STATE", 
    "OnAccuracyStacksState", 
    "OnAutoreloaderSurgeState", 
    "OnAuxiliaryRocketLauncherState", 
    "OnBattleFuryState", 
    "OnBustleFeedState", 
    "OnChargeShotParams", 
    "OnChargeShotState", 
    "OnCombatThrottleState", 
    "OnConcentrationModeState", 
    "OnHeatingZonesGunState", 
    "OnLowChargeShotState", 
    "OnOverheatGunParams", 
    "OnOverheatGunState", 
    "OnOverheatStacksState", 
    "OnPillboxSiegeModeState", 
    "OnPowerModeState", 
    "OnPropellantGunState", 
    "OnRechargeableNitroState", 
    "OnShellCalibrationState", 
    "OnShellParamsSwitcherGunState", 
    "OnSightPointerState", 
    "OnStagedJetBoostersState", 
    "OnStanceDanceState", 
    "OnStationaryReloadState", 
    "OnSupportWeaponState", 
    "OnTargetDesignatorState", 
    "OnTemperatureGunState", 
    "OnVehicleMechanicCommand", 
    "OnWheeledDashImpulse", 
    "OnWheeledDashState", 
    "OverheatGainStateEnum", 
    "OverheatGunEnum", 
    "PhasedMechanicStateEnum", 
    "PowerModeStateEnum", 
    "PropellantGunEnum", 
    "RechargeableNitroStateEnum", 
    "SIGHT_POINTER_COMMON_CONSTANTS", 
    "SLOT_TYPE", 
    "SecondaryGunStateEnum", 
    "ServerTime", 
    "ShellParamsSwitcherGunEnum", 
    "SightPointerStateEnum", 
    "StationaryReloadEnum", 
    "StationaryReloadLockEnum", 
    "TARGET_DESIGNATOR_STATE", 
    "TargetDesignatorStateEnum", 
    "TemperatureGunEnum", 
    "VEHICLE_MECHANIC_USED_COMMANDS", 
    "VehicleMechanicEventsBlock", 
    "VehicleMechanicKeys", 
    "VehicleMechanicLifeCycleEventsBlock", 
    "VehicleMechanicStateEventsBlock", 
    "VehicleMechanicsMeta", 
    "VehicleSelectableMechanicEventsBlock", 
    "VehicleSiegeStateEnum", 
    "WheeledDashDirectionEnum", 
    "_AUTORELOADER_SURGE_RESTRICTION_TO_ERROR_KEY", 
    "_logger", 
    "absolute_import", 
    "cgf_helpers", 
    "dependencyImporter", 
    "eventHandler", 
    "logging", 
    "typing"
  ]
}

**Additional Topics:** Equipment and Consumables, Vehicles

### visual_script_client.vehicle_mechanics_blocks.ASPECT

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

**Additional Topics:** Equipment and Consumables, Vehicles

### visual_script_client.vehicle_mechanics_blocks.AUTORELOADER_SURGE_RESTRICTION

- Type: class
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "attribute_count": 26, 
  "attribute_names": [
    "ALREADY_ACTIVE", 
    "CLIP_FULL", 
    "NO_AMMO", 
    "NO_CHARGES", 
    "NO_RESTRICTION", 
    "SHORT_RELOAD_TIME", 
    "UNAVAILABLE", 
    "_member_map_", 
    "_member_names_", 
    "_member_type_", 
    "_value2member_map_", 
    "getTopPriorityRestriction"
  ], 
  "bases": [
    "enum.IntEnum"
  ]
}

**Additional Topics:** Crew and Skills, Equipment and Consumables, Vehicles

### visual_script_client.vehicle_mechanics_blocks.AUTORELOADER_SURGE_RESTRICTION._member_type_

- Type: method
- Evidence Levels: CONFIRMED

**Documentation:**

int(x=0) -> int or long
int(x, base=10) -> int or long

Convert a number or string to an integer, or return 0 if no arguments
are given.  If x is floating point, the conversion truncates towards zero.
If x is outside the integer range, the function returns a long instead.

If x is not a number or if base is given, then x must be a string or
Unicode object representing an integer literal in the given base.  The
literal can be preceded by '+' or '-' and be surrounded by whitespace.
The base defaults to 10.  Valid bases are 0 and 2-36.  Base 0 means to
interpret the base from the string as an integer literal.
>>> int('0b100', base=0)
4

**Attributes and Metadata (JSON):**

{
  "owner_class": "visual_script_client.vehicle_mechanics_blocks.AUTORELOADER_SURGE_RESTRICTION"
}

**Additional Topics:** Crew and Skills, Equipment and Consumables, Localization and Text, Vehicles

### visual_script_client.vehicle_mechanics_blocks.AUTORELOADER_SURGE_RESTRICTION.getTopPriorityRestriction

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (cls, restrictions)

**Attributes and Metadata (JSON):**

{
  "owner_class": "visual_script_client.vehicle_mechanics_blocks.AUTORELOADER_SURGE_RESTRICTION"
}

**Additional Topics:** Crew and Skills, Equipment and Consumables, Vehicles

### visual_script_client.vehicle_mechanics_blocks.AcceleratorStatusEnum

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

**Additional Topics:** Equipment and Consumables, Vehicles

### visual_script_client.vehicle_mechanics_blocks.AcceleratorStatusEnum.slotType

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (cls)

**Attributes and Metadata (JSON):**

{
  "owner_class": "visual_script_client.vehicle_mechanics_blocks.AcceleratorStatusEnum"
}

**Additional Topics:** Equipment and Consumables, Vehicles

### visual_script_client.vehicle_mechanics_blocks.AcceleratorStatusEnum.vs_aspects

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (cls)

**Attributes and Metadata (JSON):**

{
  "owner_class": "visual_script_client.vehicle_mechanics_blocks.AcceleratorStatusEnum"
}

**Additional Topics:** Equipment and Consumables, Vehicles

### visual_script_client.vehicle_mechanics_blocks.AcceleratorStatusEnum.vs_enum

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (cls)

**Attributes and Metadata (JSON):**

{
  "owner_class": "visual_script_client.vehicle_mechanics_blocks.AcceleratorStatusEnum"
}

**Additional Topics:** Equipment and Consumables, Vehicles

### visual_script_client.vehicle_mechanics_blocks.AutoreloaderSurgeStateEnum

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

**Additional Topics:** Crew and Skills, Equipment and Consumables, Vehicles

### visual_script_client.vehicle_mechanics_blocks.AutoreloaderSurgeStateEnum.slotType

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (cls)

**Attributes and Metadata (JSON):**

{
  "owner_class": "visual_script_client.vehicle_mechanics_blocks.AutoreloaderSurgeStateEnum"
}

**Additional Topics:** Crew and Skills, Equipment and Consumables, Vehicles

### visual_script_client.vehicle_mechanics_blocks.AutoreloaderSurgeStateEnum.vs_aspects

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (cls)

**Attributes and Metadata (JSON):**

{
  "owner_class": "visual_script_client.vehicle_mechanics_blocks.AutoreloaderSurgeStateEnum"
}

**Additional Topics:** Crew and Skills, Equipment and Consumables, Vehicles

### visual_script_client.vehicle_mechanics_blocks.AutoreloaderSurgeStateEnum.vs_enum

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (cls)

**Attributes and Metadata (JSON):**

{
  "owner_class": "visual_script_client.vehicle_mechanics_blocks.AutoreloaderSurgeStateEnum"
}

**Additional Topics:** Crew and Skills, Equipment and Consumables, Vehicles

### visual_script_client.vehicle_mechanics_blocks.BUSTLE_FEED_SWITCH_ACCESS

- Type: class
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "attribute_count": 8, 
  "attribute_names": [
    "DISABLED", 
    "ENABLED", 
    "LOCKED", 
    "fromData", 
    "isDisabled", 
    "isLocked"
  ], 
  "bases": []
}

**Additional Topics:** Equipment and Consumables, Vehicles

### visual_script_client.vehicle_mechanics_blocks.BUSTLE_FEED_SWITCH_ACCESS.fromData

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (isLocked=False, isDisabled=False)

**Attributes and Metadata (JSON):**

{
  "owner_class": "visual_script_client.vehicle_mechanics_blocks.BUSTLE_FEED_SWITCH_ACCESS"
}

**Additional Topics:** Equipment and Consumables, Vehicles

### visual_script_client.vehicle_mechanics_blocks.BUSTLE_FEED_SWITCH_ACCESS.isDisabled

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (status)

**Attributes and Metadata (JSON):**

{
  "owner_class": "visual_script_client.vehicle_mechanics_blocks.BUSTLE_FEED_SWITCH_ACCESS"
}

**Additional Topics:** Equipment and Consumables, Vehicles

### visual_script_client.vehicle_mechanics_blocks.BUSTLE_FEED_SWITCH_ACCESS.isLocked

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (status)

**Attributes and Metadata (JSON):**

{
  "owner_class": "visual_script_client.vehicle_mechanics_blocks.BUSTLE_FEED_SWITCH_ACCESS"
}

**Additional Topics:** Equipment and Consumables, Vehicles

### visual_script_client.vehicle_mechanics_blocks.Block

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

**Additional Topics:** Equipment and Consumables, Vehicles

### visual_script_client.vehicle_mechanics_blocks.Block._getInitParams

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "visual_script_client.vehicle_mechanics_blocks.Block"
}

**Additional Topics:** Equipment and Consumables, Vehicles

### visual_script_client.vehicle_mechanics_blocks.Block._getSlots

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "visual_script_client.vehicle_mechanics_blocks.Block"
}

**Additional Topics:** Equipment and Consumables, Vehicles

### visual_script_client.vehicle_mechanics_blocks.Block._makeDataInputSlot

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "visual_script_client.vehicle_mechanics_blocks.Block"
}

**Additional Topics:** Equipment and Consumables, Controls and Input, Vehicles

### visual_script_client.vehicle_mechanics_blocks.Block._makeDataOutputSlot

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, name, slotType, fun)

**Attributes and Metadata (JSON):**

{
  "owner_class": "visual_script_client.vehicle_mechanics_blocks.Block"
}

**Additional Topics:** Equipment and Consumables, Vehicles

### visual_script_client.vehicle_mechanics_blocks.Block._makeEventInputSlot

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, name, fun)

**Attributes and Metadata (JSON):**

{
  "owner_class": "visual_script_client.vehicle_mechanics_blocks.Block"
}

**Additional Topics:** Equipment and Consumables, Events and Handlers, Controls and Input, Vehicles

### visual_script_client.vehicle_mechanics_blocks.Block._makeEventOutputSlot

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, name)

**Attributes and Metadata (JSON):**

{
  "owner_class": "visual_script_client.vehicle_mechanics_blocks.Block"
}

**Additional Topics:** Equipment and Consumables, Events and Handlers, Vehicles

### visual_script_client.vehicle_mechanics_blocks.Block._writeLog

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, msg)

**Attributes and Metadata (JSON):**

{
  "owner_class": "visual_script_client.vehicle_mechanics_blocks.Block"
}

**Additional Topics:** Equipment and Consumables, Vehicles

### visual_script_client.vehicle_mechanics_blocks.Block.blockId

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "visual_script_client.vehicle_mechanics_blocks.Block"
}

**Additional Topics:** Equipment and Consumables, Vehicles

### visual_script_client.vehicle_mechanics_blocks.Block.captionText

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "visual_script_client.vehicle_mechanics_blocks.Block"
}

**Additional Topics:** Equipment and Consumables, Localization and Text, Vehicles

### visual_script_client.vehicle_mechanics_blocks.Block.isOnFinishScriptCallRequired

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (cls)

**Attributes and Metadata (JSON):**

{
  "owner_class": "visual_script_client.vehicle_mechanics_blocks.Block"
}

**Additional Topics:** Equipment and Consumables, Vehicles

### visual_script_client.vehicle_mechanics_blocks.Block.isOnStartScriptCallRequired

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (cls)

**Attributes and Metadata (JSON):**

{
  "owner_class": "visual_script_client.vehicle_mechanics_blocks.Block"
}

**Additional Topics:** Equipment and Consumables, Vehicles

### visual_script_client.vehicle_mechanics_blocks.Block.onFinishScript

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "visual_script_client.vehicle_mechanics_blocks.Block"
}

**Additional Topics:** Equipment and Consumables, Vehicles

### visual_script_client.vehicle_mechanics_blocks.Block.onStartScript

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "visual_script_client.vehicle_mechanics_blocks.Block"
}

**Additional Topics:** Equipment and Consumables, Vehicles

### visual_script_client.vehicle_mechanics_blocks.Block.planName

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "visual_script_client.vehicle_mechanics_blocks.Block"
}

**Additional Topics:** Equipment and Consumables, Vehicles

### visual_script_client.vehicle_mechanics_blocks.Block.validate

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "visual_script_client.vehicle_mechanics_blocks.Block"
}

**Additional Topics:** Equipment and Consumables, Security and Validation, Vehicles

### visual_script_client.vehicle_mechanics_blocks.Block.validateAllRequired

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "visual_script_client.vehicle_mechanics_blocks.Block"
}

**Additional Topics:** Equipment and Consumables, Security and Validation, Vehicles

### visual_script_client.vehicle_mechanics_blocks.BustleFeedStateEnum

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

**Additional Topics:** Equipment and Consumables, Vehicles

### visual_script_client.vehicle_mechanics_blocks.BustleFeedStateEnum.slotType

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (cls)

**Attributes and Metadata (JSON):**

{
  "owner_class": "visual_script_client.vehicle_mechanics_blocks.BustleFeedStateEnum"
}

**Additional Topics:** Equipment and Consumables, Vehicles

### visual_script_client.vehicle_mechanics_blocks.BustleFeedStateEnum.vs_aspects

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (cls)

**Attributes and Metadata (JSON):**

{
  "owner_class": "visual_script_client.vehicle_mechanics_blocks.BustleFeedStateEnum"
}

**Additional Topics:** Equipment and Consumables, Vehicles

### visual_script_client.vehicle_mechanics_blocks.BustleFeedStateEnum.vs_enum

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (cls)

**Attributes and Metadata (JSON):**

{
  "owner_class": "visual_script_client.vehicle_mechanics_blocks.BustleFeedStateEnum"
}

**Additional Topics:** Equipment and Consumables, Vehicles

### visual_script_client.vehicle_mechanics_blocks.ConcentrationModeStateEnum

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

**Additional Topics:** Battle Modes and Scenarios, Equipment and Consumables, Vehicles

### visual_script_client.vehicle_mechanics_blocks.ConcentrationModeStateEnum.slotType

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (cls)

**Attributes and Metadata (JSON):**

{
  "owner_class": "visual_script_client.vehicle_mechanics_blocks.ConcentrationModeStateEnum"
}

**Additional Topics:** Battle Modes and Scenarios, Equipment and Consumables, Vehicles

### visual_script_client.vehicle_mechanics_blocks.ConcentrationModeStateEnum.vs_aspects

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (cls)

**Attributes and Metadata (JSON):**

{
  "owner_class": "visual_script_client.vehicle_mechanics_blocks.ConcentrationModeStateEnum"
}

**Additional Topics:** Battle Modes and Scenarios, Equipment and Consumables, Vehicles

### visual_script_client.vehicle_mechanics_blocks.ConcentrationModeStateEnum.vs_enum

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (cls)

**Attributes and Metadata (JSON):**

{
  "owner_class": "visual_script_client.vehicle_mechanics_blocks.ConcentrationModeStateEnum"
}

**Additional Topics:** Battle Modes and Scenarios, Equipment and Consumables, Vehicles

### visual_script_client.vehicle_mechanics_blocks.GetTemperatureTimeLeft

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
    "visual_script.vehicle_mechanics_blocks.VehicleMechanicsMeta"
  ]
}

**Additional Topics:** Equipment and Consumables, Vehicles

### visual_script_client.vehicle_mechanics_blocks.GetTemperatureTimeLeft._execute

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "visual_script_client.vehicle_mechanics_blocks.GetTemperatureTimeLeft"
}

**Additional Topics:** Equipment and Consumables, Vehicles

### visual_script_client.vehicle_mechanics_blocks.GetTemperatureTimeLeft.blockAspects

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (cls)

**Attributes and Metadata (JSON):**

{
  "owner_class": "visual_script_client.vehicle_mechanics_blocks.GetTemperatureTimeLeft"
}

**Additional Topics:** Equipment and Consumables, Vehicles

### visual_script_client.vehicle_mechanics_blocks.HeatingZonesGunEnum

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

**Additional Topics:** Equipment and Consumables, Maps and Environment, Vehicles

### visual_script_client.vehicle_mechanics_blocks.HeatingZonesGunEnum.slotType

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (cls)

**Attributes and Metadata (JSON):**

{
  "owner_class": "visual_script_client.vehicle_mechanics_blocks.HeatingZonesGunEnum"
}

**Additional Topics:** Equipment and Consumables, Maps and Environment, Vehicles

### visual_script_client.vehicle_mechanics_blocks.HeatingZonesGunEnum.vs_aspects

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (cls)

**Attributes and Metadata (JSON):**

{
  "owner_class": "visual_script_client.vehicle_mechanics_blocks.HeatingZonesGunEnum"
}

**Additional Topics:** Equipment and Consumables, Maps and Environment, Vehicles

### visual_script_client.vehicle_mechanics_blocks.HeatingZonesGunEnum.vs_enum

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (cls)

**Attributes and Metadata (JSON):**

{
  "owner_class": "visual_script_client.vehicle_mechanics_blocks.HeatingZonesGunEnum"
}

**Additional Topics:** Equipment and Consumables, Maps and Environment, Vehicles

### visual_script_client.vehicle_mechanics_blocks.IMechanicCommandsListenerLogic

- Type: class
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "attribute_count": 5, 
  "attribute_names": [
    "onMechanicCommand"
  ], 
  "bases": [
    "__builtin__.object"
  ]
}

**Additional Topics:** Equipment and Consumables, Events and Handlers, Vehicles

### visual_script_client.vehicle_mechanics_blocks.IMechanicCommandsListenerLogic.onMechanicCommand

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, command)

**Attributes and Metadata (JSON):**

{
  "owner_class": "visual_script_client.vehicle_mechanics_blocks.IMechanicCommandsListenerLogic"
}

**Additional Topics:** Equipment and Consumables, Events and Handlers, Vehicles

### visual_script_client.vehicle_mechanics_blocks.IWheeledDashListenerLogic

- Type: class
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "attribute_count": 5, 
  "attribute_names": [
    "onImpulseStarted"
  ], 
  "bases": [
    "__builtin__.object"
  ]
}

**Additional Topics:** Equipment and Consumables, Events and Handlers, Vehicles

### visual_script_client.vehicle_mechanics_blocks.IWheeledDashListenerLogic.onImpulseStarted

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, direction)

**Attributes and Metadata (JSON):**

{
  "owner_class": "visual_script_client.vehicle_mechanics_blocks.IWheeledDashListenerLogic"
}

**Additional Topics:** Equipment and Consumables, Events and Handlers, Vehicles

### visual_script_client.vehicle_mechanics_blocks.LowChargeShotStateEnum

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

**Additional Topics:** Equipment and Consumables, Vehicles

### visual_script_client.vehicle_mechanics_blocks.LowChargeShotStateEnum.slotType

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (cls)

**Attributes and Metadata (JSON):**

{
  "owner_class": "visual_script_client.vehicle_mechanics_blocks.LowChargeShotStateEnum"
}

**Additional Topics:** Equipment and Consumables, Vehicles

### visual_script_client.vehicle_mechanics_blocks.LowChargeShotStateEnum.vs_aspects

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (cls)

**Attributes and Metadata (JSON):**

{
  "owner_class": "visual_script_client.vehicle_mechanics_blocks.LowChargeShotStateEnum"
}

**Additional Topics:** Equipment and Consumables, Vehicles

### visual_script_client.vehicle_mechanics_blocks.LowChargeShotStateEnum.vs_enum

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (cls)

**Attributes and Metadata (JSON):**

{
  "owner_class": "visual_script_client.vehicle_mechanics_blocks.LowChargeShotStateEnum"
}

**Additional Topics:** Equipment and Consumables, Vehicles

### visual_script_client.vehicle_mechanics_blocks.OVERHEAT_GAIN_STATE

- Type: class
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "attribute_count": 28, 
  "attribute_names": [
    "CHARGE_MAX", 
    "CHARGE_MIN", 
    "DT_GAIN", 
    "DT_LOOSE", 
    "DT_PROGRESS_FULL", 
    "DT_PROGRESS_ZERO", 
    "NO_SHELL_IN_CHAMBER", 
    "NULL_STATE", 
    "STACK_GAIN", 
    "STACK_LOOSE", 
    "_member_map_", 
    "_member_names_", 
    "_member_type_", 
    "_value2member_map_"
  ], 
  "bases": [
    "enum.IntEnum"
  ]
}

**Additional Topics:** Equipment and Consumables, Vehicles

### visual_script_client.vehicle_mechanics_blocks.OVERHEAT_GAIN_STATE._member_type_

- Type: method
- Evidence Levels: CONFIRMED

**Documentation:**

int(x=0) -> int or long
int(x, base=10) -> int or long

Convert a number or string to an integer, or return 0 if no arguments
are given.  If x is floating point, the conversion truncates towards zero.
If x is outside the integer range, the function returns a long instead.

If x is not a number or if base is given, then x must be a string or
Unicode object representing an integer literal in the given base.  The
literal can be preceded by '+' or '-' and be surrounded by whitespace.
The base defaults to 10.  Valid bases are 0 and 2-36.  Base 0 means to
interpret the base from the string as an integer literal.
>>> int('0b100', base=0)
4

**Attributes and Metadata (JSON):**

{
  "owner_class": "visual_script_client.vehicle_mechanics_blocks.OVERHEAT_GAIN_STATE"
}

**Additional Topics:** Equipment and Consumables, Localization and Text, Vehicles

### visual_script_client.vehicle_mechanics_blocks.OnAccuracyStacksState

- Type: class
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "attribute_count": 8, 
  "attribute_names": [
    "_getVehicleMechanicKey", 
    "_onStateObservation", 
    "_onStatePrepared", 
    "_onStateTransition"
  ], 
  "bases": [
    "visual_script_client.vehicle_mechanics_common.VehicleMechanicStateEventsBlock"
  ]
}

**Additional Topics:** Aiming and Accuracy, Equipment and Consumables, Vehicles

### visual_script_client.vehicle_mechanics_blocks.OnAccuracyStacksState._getVehicleMechanicKey

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (cls, initParams)

**Attributes and Metadata (JSON):**

{
  "owner_class": "visual_script_client.vehicle_mechanics_blocks.OnAccuracyStacksState"
}

**Additional Topics:** Aiming and Accuracy, Equipment and Consumables, Vehicles

### visual_script_client.vehicle_mechanics_blocks.OnAccuracyStacksState._onStateObservation

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, state)

**Attributes and Metadata (JSON):**

{
  "owner_class": "visual_script_client.vehicle_mechanics_blocks.OnAccuracyStacksState"
}

**Additional Topics:** Aiming and Accuracy, Detection and Visibility, Equipment and Consumables, Vehicles

### visual_script_client.vehicle_mechanics_blocks.OnAccuracyStacksState._onStatePrepared

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, state)

**Attributes and Metadata (JSON):**

{
  "owner_class": "visual_script_client.vehicle_mechanics_blocks.OnAccuracyStacksState"
}

**Additional Topics:** Aiming and Accuracy, Equipment and Consumables, Vehicles

### visual_script_client.vehicle_mechanics_blocks.OnAccuracyStacksState._onStateTransition

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, prevState, newState)

**Attributes and Metadata (JSON):**

{
  "owner_class": "visual_script_client.vehicle_mechanics_blocks.OnAccuracyStacksState"
}

**Additional Topics:** Aiming and Accuracy, Equipment and Consumables, Vehicles

### visual_script_client.vehicle_mechanics_blocks.OnAutoreloaderSurgeState

- Type: class
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "attribute_count": 10, 
  "attribute_names": [
    "_OnAutoreloaderSurgeState__forwardStateToVSE", 
    "_getVehicleMechanicKey", 
    "_onStateObservation", 
    "_onStatePrepared", 
    "_onStateTransition", 
    "onMechanicComponentCatching"
  ], 
  "bases": [
    "visual_script_client.vehicle_mechanics_common.VehicleMechanicStateEventsBlock"
  ]
}

**Additional Topics:** Crew and Skills, Equipment and Consumables, Vehicles

### visual_script_client.vehicle_mechanics_blocks.OnAutoreloaderSurgeState._OnAutoreloaderSurgeState__forwardStateToVSE

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, state)

**Attributes and Metadata (JSON):**

{
  "owner_class": "visual_script_client.vehicle_mechanics_blocks.OnAutoreloaderSurgeState"
}

**Additional Topics:** Crew and Skills, Equipment and Consumables, Vehicles

### visual_script_client.vehicle_mechanics_blocks.OnAutoreloaderSurgeState._getVehicleMechanicKey

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (cls, initParams)

**Attributes and Metadata (JSON):**

{
  "owner_class": "visual_script_client.vehicle_mechanics_blocks.OnAutoreloaderSurgeState"
}

**Additional Topics:** Crew and Skills, Equipment and Consumables, Vehicles

### visual_script_client.vehicle_mechanics_blocks.OnAutoreloaderSurgeState._onStateObservation

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, state)

**Attributes and Metadata (JSON):**

{
  "owner_class": "visual_script_client.vehicle_mechanics_blocks.OnAutoreloaderSurgeState"
}

**Additional Topics:** Crew and Skills, Detection and Visibility, Equipment and Consumables, Vehicles

### visual_script_client.vehicle_mechanics_blocks.OnAutoreloaderSurgeState._onStatePrepared

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, state)

**Attributes and Metadata (JSON):**

{
  "owner_class": "visual_script_client.vehicle_mechanics_blocks.OnAutoreloaderSurgeState"
}

**Additional Topics:** Crew and Skills, Equipment and Consumables, Vehicles

### visual_script_client.vehicle_mechanics_blocks.OnAutoreloaderSurgeState._onStateTransition

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, prevState, newState)

**Attributes and Metadata (JSON):**

{
  "owner_class": "visual_script_client.vehicle_mechanics_blocks.OnAutoreloaderSurgeState"
}

**Additional Topics:** Crew and Skills, Equipment and Consumables, Vehicles

### visual_script_client.vehicle_mechanics_blocks.OnAutoreloaderSurgeState.onMechanicComponentCatching

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, component)

**Attributes and Metadata (JSON):**

{
  "owner_class": "visual_script_client.vehicle_mechanics_blocks.OnAutoreloaderSurgeState"
}

**Additional Topics:** Crew and Skills, Entities and Components, Equipment and Consumables, User Interface

### visual_script_client.vehicle_mechanics_blocks.OnAuxiliaryRocketLauncherState

- Type: class
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "attribute_count": 9, 
  "attribute_names": [
    "_OnAuxiliaryRocketLauncherState__forwardStateToVSE", 
    "_getVehicleMechanicKey", 
    "_onStateObservation", 
    "_onStatePrepared", 
    "_onStateTransition"
  ], 
  "bases": [
    "visual_script_client.vehicle_mechanics_common.VehicleMechanicStateEventsBlock"
  ]
}

**Additional Topics:** Equipment and Consumables, Vehicles

### visual_script_client.vehicle_mechanics_blocks.OnAuxiliaryRocketLauncherState._OnAuxiliaryRocketLauncherState__forwardStateToVSE

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, state)

**Attributes and Metadata (JSON):**

{
  "owner_class": "visual_script_client.vehicle_mechanics_blocks.OnAuxiliaryRocketLauncherState"
}

**Additional Topics:** Equipment and Consumables, Vehicles

### visual_script_client.vehicle_mechanics_blocks.OnAuxiliaryRocketLauncherState._getVehicleMechanicKey

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (cls, _)

**Attributes and Metadata (JSON):**

{
  "owner_class": "visual_script_client.vehicle_mechanics_blocks.OnAuxiliaryRocketLauncherState"
}

**Additional Topics:** Equipment and Consumables, Vehicles

### visual_script_client.vehicle_mechanics_blocks.OnAuxiliaryRocketLauncherState._onStateObservation

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, state)

**Attributes and Metadata (JSON):**

{
  "owner_class": "visual_script_client.vehicle_mechanics_blocks.OnAuxiliaryRocketLauncherState"
}

**Additional Topics:** Detection and Visibility, Equipment and Consumables, Vehicles

### visual_script_client.vehicle_mechanics_blocks.OnAuxiliaryRocketLauncherState._onStatePrepared

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, state)

**Attributes and Metadata (JSON):**

{
  "owner_class": "visual_script_client.vehicle_mechanics_blocks.OnAuxiliaryRocketLauncherState"
}

**Additional Topics:** Equipment and Consumables, Vehicles

### visual_script_client.vehicle_mechanics_blocks.OnAuxiliaryRocketLauncherState._onStateTransition

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, _, newState)

**Attributes and Metadata (JSON):**

{
  "owner_class": "visual_script_client.vehicle_mechanics_blocks.OnAuxiliaryRocketLauncherState"
}

**Additional Topics:** Equipment and Consumables, Vehicles

### visual_script_client.vehicle_mechanics_blocks.OnBattleFuryState

- Type: class
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "attribute_count": 10, 
  "attribute_names": [
    "_OnBattleFuryState__recacheState", 
    "_OnBattleFuryState__setSlots", 
    "_getVehicleMechanicKey", 
    "_onStateObservation", 
    "_onStatePrepared", 
    "_onStateTransition"
  ], 
  "bases": [
    "visual_script_client.vehicle_mechanics_common.VehicleMechanicStateEventsBlock"
  ]
}

**Additional Topics:** Battle Logic, Equipment and Consumables, Vehicles

### visual_script_client.vehicle_mechanics_blocks.OnBattleFuryState._OnBattleFuryState__recacheState

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, newState)

**Attributes and Metadata (JSON):**

{
  "owner_class": "visual_script_client.vehicle_mechanics_blocks.OnBattleFuryState"
}

**Additional Topics:** Battle Logic, Equipment and Consumables, Vehicles

### visual_script_client.vehicle_mechanics_blocks.OnBattleFuryState._OnBattleFuryState__setSlots

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "visual_script_client.vehicle_mechanics_blocks.OnBattleFuryState"
}

**Additional Topics:** Battle Logic, Equipment and Consumables, Vehicles

### visual_script_client.vehicle_mechanics_blocks.OnBattleFuryState._getVehicleMechanicKey

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (cls, initParams)

**Attributes and Metadata (JSON):**

{
  "owner_class": "visual_script_client.vehicle_mechanics_blocks.OnBattleFuryState"
}

**Additional Topics:** Battle Logic, Equipment and Consumables, Vehicles

### visual_script_client.vehicle_mechanics_blocks.OnBattleFuryState._onStateObservation

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, state)

**Attributes and Metadata (JSON):**

{
  "owner_class": "visual_script_client.vehicle_mechanics_blocks.OnBattleFuryState"
}

**Additional Topics:** Battle Logic, Detection and Visibility, Equipment and Consumables, Vehicles

### visual_script_client.vehicle_mechanics_blocks.OnBattleFuryState._onStatePrepared

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, state)

**Attributes and Metadata (JSON):**

{
  "owner_class": "visual_script_client.vehicle_mechanics_blocks.OnBattleFuryState"
}

**Additional Topics:** Battle Logic, Equipment and Consumables, Vehicles

### visual_script_client.vehicle_mechanics_blocks.OnBattleFuryState._onStateTransition

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, prevState, newState)

**Attributes and Metadata (JSON):**

{
  "owner_class": "visual_script_client.vehicle_mechanics_blocks.OnBattleFuryState"
}

**Additional Topics:** Battle Logic, Equipment and Consumables, Vehicles

### visual_script_client.vehicle_mechanics_blocks.OnBustleFeedState

- Type: class
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "attribute_count": 9, 
  "attribute_names": [
    "_OnBustleFeedState__forwardStateToVSE", 
    "_getVehicleMechanicKey", 
    "_onStateObservation", 
    "_onStatePrepared", 
    "_onStateTransition"
  ], 
  "bases": [
    "visual_script_client.vehicle_mechanics_common.VehicleMechanicStateEventsBlock"
  ]
}

**Additional Topics:** Equipment and Consumables, Vehicles

### visual_script_client.vehicle_mechanics_blocks.OnBustleFeedState._OnBustleFeedState__forwardStateToVSE

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, state)

**Attributes and Metadata (JSON):**

{
  "owner_class": "visual_script_client.vehicle_mechanics_blocks.OnBustleFeedState"
}

**Additional Topics:** Equipment and Consumables, Vehicles

### visual_script_client.vehicle_mechanics_blocks.OnBustleFeedState._getVehicleMechanicKey

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (cls, initParams)

**Attributes and Metadata (JSON):**

{
  "owner_class": "visual_script_client.vehicle_mechanics_blocks.OnBustleFeedState"
}

**Additional Topics:** Equipment and Consumables, Vehicles

### visual_script_client.vehicle_mechanics_blocks.OnBustleFeedState._onStateObservation

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, state)

**Attributes and Metadata (JSON):**

{
  "owner_class": "visual_script_client.vehicle_mechanics_blocks.OnBustleFeedState"
}

**Additional Topics:** Detection and Visibility, Equipment and Consumables, Vehicles

### visual_script_client.vehicle_mechanics_blocks.OnBustleFeedState._onStatePrepared

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, state)

**Attributes and Metadata (JSON):**

{
  "owner_class": "visual_script_client.vehicle_mechanics_blocks.OnBustleFeedState"
}

**Additional Topics:** Equipment and Consumables, Vehicles

### visual_script_client.vehicle_mechanics_blocks.OnBustleFeedState._onStateTransition

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, prevState, newState)

**Attributes and Metadata (JSON):**

{
  "owner_class": "visual_script_client.vehicle_mechanics_blocks.OnBustleFeedState"
}

**Additional Topics:** Equipment and Consumables, Vehicles

### visual_script_client.vehicle_mechanics_blocks.OnChargeShotParams

- Type: class
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "attribute_count": 6, 
  "attribute_names": [
    "_getVehicleMechanicKey", 
    "_onComponentParamsCollected"
  ], 
  "bases": [
    "visual_script_client.vehicle_mechanics_common.VehicleMechanicLifeCycleEventsBlock"
  ]
}

**Additional Topics:** Equipment and Consumables, Vehicles

### visual_script_client.vehicle_mechanics_blocks.OnChargeShotParams._getVehicleMechanicKey

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (cls, initParams)

**Attributes and Metadata (JSON):**

{
  "owner_class": "visual_script_client.vehicle_mechanics_blocks.OnChargeShotParams"
}

**Additional Topics:** Equipment and Consumables, Vehicles

### visual_script_client.vehicle_mechanics_blocks.OnChargeShotParams._onComponentParamsCollected

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, params)

**Attributes and Metadata (JSON):**

{
  "owner_class": "visual_script_client.vehicle_mechanics_blocks.OnChargeShotParams"
}

**Additional Topics:** Entities and Components, Equipment and Consumables, User Interface, Vehicles

### visual_script_client.vehicle_mechanics_blocks.OnChargeShotState

- Type: class
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "attribute_count": 9, 
  "attribute_names": [
    "_OnChargeShotState__updateStateParams", 
    "_getVehicleMechanicKey", 
    "_onStateObservation", 
    "_onStatePrepared", 
    "_onStateTransition"
  ], 
  "bases": [
    "visual_script_client.vehicle_mechanics_common.VehicleMechanicStateEventsBlock"
  ]
}

**Additional Topics:** Equipment and Consumables, Vehicles

### visual_script_client.vehicle_mechanics_blocks.OnChargeShotState._OnChargeShotState__updateStateParams

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, currentState)

**Attributes and Metadata (JSON):**

{
  "owner_class": "visual_script_client.vehicle_mechanics_blocks.OnChargeShotState"
}

**Additional Topics:** Equipment and Consumables, Vehicles

### visual_script_client.vehicle_mechanics_blocks.OnChargeShotState._getVehicleMechanicKey

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (cls, initParams)

**Attributes and Metadata (JSON):**

{
  "owner_class": "visual_script_client.vehicle_mechanics_blocks.OnChargeShotState"
}

**Additional Topics:** Equipment and Consumables, Vehicles

### visual_script_client.vehicle_mechanics_blocks.OnChargeShotState._onStateObservation

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, state)

**Attributes and Metadata (JSON):**

{
  "owner_class": "visual_script_client.vehicle_mechanics_blocks.OnChargeShotState"
}

**Additional Topics:** Detection and Visibility, Equipment and Consumables, Vehicles

### visual_script_client.vehicle_mechanics_blocks.OnChargeShotState._onStatePrepared

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, state)

**Attributes and Metadata (JSON):**

{
  "owner_class": "visual_script_client.vehicle_mechanics_blocks.OnChargeShotState"
}

**Additional Topics:** Equipment and Consumables, Vehicles

### visual_script_client.vehicle_mechanics_blocks.OnChargeShotState._onStateTransition

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, prevState, newState)

**Attributes and Metadata (JSON):**

{
  "owner_class": "visual_script_client.vehicle_mechanics_blocks.OnChargeShotState"
}

**Additional Topics:** Equipment and Consumables, Vehicles

### visual_script_client.vehicle_mechanics_blocks.OnCombatThrottleState

- Type: class
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "attribute_count": 8, 
  "attribute_names": [
    "_getVehicleMechanicKey", 
    "_onStateObservation", 
    "_onStatePrepared", 
    "_onStateTransition"
  ], 
  "bases": [
    "visual_script_client.vehicle_mechanics_common.VehicleMechanicStateEventsBlock"
  ]
}

**Additional Topics:** Battle Logic, Equipment and Consumables, Vehicles

### visual_script_client.vehicle_mechanics_blocks.OnCombatThrottleState._getVehicleMechanicKey

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (cls, initParams)

**Attributes and Metadata (JSON):**

{
  "owner_class": "visual_script_client.vehicle_mechanics_blocks.OnCombatThrottleState"
}

**Additional Topics:** Battle Logic, Equipment and Consumables, Vehicles

### visual_script_client.vehicle_mechanics_blocks.OnCombatThrottleState._onStateObservation

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, state)

**Attributes and Metadata (JSON):**

{
  "owner_class": "visual_script_client.vehicle_mechanics_blocks.OnCombatThrottleState"
}

**Additional Topics:** Battle Logic, Detection and Visibility, Equipment and Consumables, Vehicles

### visual_script_client.vehicle_mechanics_blocks.OnCombatThrottleState._onStatePrepared

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, state)

**Attributes and Metadata (JSON):**

{
  "owner_class": "visual_script_client.vehicle_mechanics_blocks.OnCombatThrottleState"
}

**Additional Topics:** Battle Logic, Equipment and Consumables, Vehicles

### visual_script_client.vehicle_mechanics_blocks.OnCombatThrottleState._onStateTransition

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, prevState, newState)

**Attributes and Metadata (JSON):**

{
  "owner_class": "visual_script_client.vehicle_mechanics_blocks.OnCombatThrottleState"
}

**Additional Topics:** Battle Logic, Equipment and Consumables, Vehicles

### visual_script_client.vehicle_mechanics_blocks.OnConcentrationModeState

- Type: class
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "attribute_count": 8, 
  "attribute_names": [
    "_getVehicleMechanicKey", 
    "_onStateObservation", 
    "_onStatePrepared", 
    "_onStateTransition"
  ], 
  "bases": [
    "visual_script_client.vehicle_mechanics_common.VehicleMechanicStateEventsBlock"
  ]
}

**Additional Topics:** Battle Modes and Scenarios, Equipment and Consumables, Vehicles

### visual_script_client.vehicle_mechanics_blocks.OnConcentrationModeState._getVehicleMechanicKey

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (cls, initParams)

**Attributes and Metadata (JSON):**

{
  "owner_class": "visual_script_client.vehicle_mechanics_blocks.OnConcentrationModeState"
}

**Additional Topics:** Battle Modes and Scenarios, Equipment and Consumables, Vehicles

### visual_script_client.vehicle_mechanics_blocks.OnConcentrationModeState._onStateObservation

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, state)

**Attributes and Metadata (JSON):**

{
  "owner_class": "visual_script_client.vehicle_mechanics_blocks.OnConcentrationModeState"
}

**Additional Topics:** Battle Modes and Scenarios, Detection and Visibility, Equipment and Consumables, Vehicles

### visual_script_client.vehicle_mechanics_blocks.OnConcentrationModeState._onStatePrepared

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, state)

**Attributes and Metadata (JSON):**

{
  "owner_class": "visual_script_client.vehicle_mechanics_blocks.OnConcentrationModeState"
}

**Additional Topics:** Battle Modes and Scenarios, Equipment and Consumables, Vehicles

### visual_script_client.vehicle_mechanics_blocks.OnConcentrationModeState._onStateTransition

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, prevState, newState)

**Attributes and Metadata (JSON):**

{
  "owner_class": "visual_script_client.vehicle_mechanics_blocks.OnConcentrationModeState"
}

**Additional Topics:** Battle Modes and Scenarios, Equipment and Consumables, Vehicles

### visual_script_client.vehicle_mechanics_blocks.OnHeatingZonesGunState

- Type: class
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "attribute_count": 7, 
  "attribute_names": [
    "_getVehicleMechanicKey", 
    "_onStatePrepared", 
    "_onStateTransition"
  ], 
  "bases": [
    "visual_script_client.vehicle_mechanics_common.VehicleMechanicStateEventsBlock"
  ]
}

**Additional Topics:** Equipment and Consumables, Maps and Environment, Vehicles

### visual_script_client.vehicle_mechanics_blocks.OnHeatingZonesGunState._getVehicleMechanicKey

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (cls, initParams)

**Attributes and Metadata (JSON):**

{
  "owner_class": "visual_script_client.vehicle_mechanics_blocks.OnHeatingZonesGunState"
}

**Additional Topics:** Equipment and Consumables, Maps and Environment, Vehicles

### visual_script_client.vehicle_mechanics_blocks.OnHeatingZonesGunState._onStatePrepared

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, state)

**Attributes and Metadata (JSON):**

{
  "owner_class": "visual_script_client.vehicle_mechanics_blocks.OnHeatingZonesGunState"
}

**Additional Topics:** Equipment and Consumables, Maps and Environment, Vehicles

### visual_script_client.vehicle_mechanics_blocks.OnHeatingZonesGunState._onStateTransition

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, prevState, newState)

**Attributes and Metadata (JSON):**

{
  "owner_class": "visual_script_client.vehicle_mechanics_blocks.OnHeatingZonesGunState"
}

**Additional Topics:** Equipment and Consumables, Maps and Environment, Vehicles

### visual_script_client.vehicle_mechanics_blocks.OnLowChargeShotState

- Type: class
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "attribute_count": 9, 
  "attribute_names": [
    "_OnLowChargeShotState__forwardStateToVSE", 
    "_getVehicleMechanicKey", 
    "_onStateObservation", 
    "_onStatePrepared", 
    "_onStateTransition"
  ], 
  "bases": [
    "visual_script_client.vehicle_mechanics_common.VehicleMechanicStateEventsBlock"
  ]
}

**Additional Topics:** Equipment and Consumables, Vehicles

### visual_script_client.vehicle_mechanics_blocks.OnLowChargeShotState._OnLowChargeShotState__forwardStateToVSE

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, state)

**Attributes and Metadata (JSON):**

{
  "owner_class": "visual_script_client.vehicle_mechanics_blocks.OnLowChargeShotState"
}

**Additional Topics:** Equipment and Consumables, Vehicles

### visual_script_client.vehicle_mechanics_blocks.OnLowChargeShotState._getVehicleMechanicKey

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (cls, initParams)

**Attributes and Metadata (JSON):**

{
  "owner_class": "visual_script_client.vehicle_mechanics_blocks.OnLowChargeShotState"
}

**Additional Topics:** Equipment and Consumables, Vehicles

### visual_script_client.vehicle_mechanics_blocks.OnLowChargeShotState._onStateObservation

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, state)

**Attributes and Metadata (JSON):**

{
  "owner_class": "visual_script_client.vehicle_mechanics_blocks.OnLowChargeShotState"
}

**Additional Topics:** Detection and Visibility, Equipment and Consumables, Vehicles

### visual_script_client.vehicle_mechanics_blocks.OnLowChargeShotState._onStatePrepared

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, state)

**Attributes and Metadata (JSON):**

{
  "owner_class": "visual_script_client.vehicle_mechanics_blocks.OnLowChargeShotState"
}

**Additional Topics:** Equipment and Consumables, Vehicles

### visual_script_client.vehicle_mechanics_blocks.OnLowChargeShotState._onStateTransition

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, prevState, newState)

**Attributes and Metadata (JSON):**

{
  "owner_class": "visual_script_client.vehicle_mechanics_blocks.OnLowChargeShotState"
}

**Additional Topics:** Equipment and Consumables, Vehicles

### visual_script_client.vehicle_mechanics_blocks.OnOverheatGunParams

- Type: class
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "attribute_count": 6, 
  "attribute_names": [
    "_getVehicleMechanicKey", 
    "_onComponentParamsCollected"
  ], 
  "bases": [
    "visual_script_client.vehicle_mechanics_common.VehicleMechanicLifeCycleEventsBlock"
  ]
}

**Additional Topics:** Equipment and Consumables, Vehicles

### visual_script_client.vehicle_mechanics_blocks.OnOverheatGunParams._getVehicleMechanicKey

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (cls, initParams)

**Attributes and Metadata (JSON):**

{
  "owner_class": "visual_script_client.vehicle_mechanics_blocks.OnOverheatGunParams"
}

**Additional Topics:** Equipment and Consumables, Vehicles

### visual_script_client.vehicle_mechanics_blocks.OnOverheatGunParams._onComponentParamsCollected

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, params)

**Attributes and Metadata (JSON):**

{
  "owner_class": "visual_script_client.vehicle_mechanics_blocks.OnOverheatGunParams"
}

**Additional Topics:** Entities and Components, Equipment and Consumables, User Interface, Vehicles

### visual_script_client.vehicle_mechanics_blocks.OnOverheatGunState

- Type: class
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "attribute_count": 7, 
  "attribute_names": [
    "_getVehicleMechanicKey", 
    "_onStatePrepared", 
    "_onStateTransition"
  ], 
  "bases": [
    "visual_script_client.vehicle_mechanics_common.VehicleMechanicStateEventsBlock"
  ]
}

**Additional Topics:** Equipment and Consumables, Vehicles

### visual_script_client.vehicle_mechanics_blocks.OnOverheatGunState._getVehicleMechanicKey

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (cls, initParams)

**Attributes and Metadata (JSON):**

{
  "owner_class": "visual_script_client.vehicle_mechanics_blocks.OnOverheatGunState"
}

**Additional Topics:** Equipment and Consumables, Vehicles

### visual_script_client.vehicle_mechanics_blocks.OnOverheatGunState._onStatePrepared

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, state)

**Attributes and Metadata (JSON):**

{
  "owner_class": "visual_script_client.vehicle_mechanics_blocks.OnOverheatGunState"
}

**Additional Topics:** Equipment and Consumables, Vehicles

### visual_script_client.vehicle_mechanics_blocks.OnOverheatGunState._onStateTransition

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, prevState, newState)

**Attributes and Metadata (JSON):**

{
  "owner_class": "visual_script_client.vehicle_mechanics_blocks.OnOverheatGunState"
}

**Additional Topics:** Equipment and Consumables, Vehicles

### visual_script_client.vehicle_mechanics_blocks.OnOverheatStacksState

- Type: class
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "attribute_count": 8, 
  "attribute_names": [
    "_getVehicleMechanicKey", 
    "_onStateObservation", 
    "_onStatePrepared", 
    "_onStateTransition"
  ], 
  "bases": [
    "visual_script_client.vehicle_mechanics_common.VehicleMechanicStateEventsBlock"
  ]
}

**Additional Topics:** Equipment and Consumables, Vehicles

### visual_script_client.vehicle_mechanics_blocks.OnOverheatStacksState._getVehicleMechanicKey

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (cls, initParams)

**Attributes and Metadata (JSON):**

{
  "owner_class": "visual_script_client.vehicle_mechanics_blocks.OnOverheatStacksState"
}

**Additional Topics:** Equipment and Consumables, Vehicles

### visual_script_client.vehicle_mechanics_blocks.OnOverheatStacksState._onStateObservation

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, state)

**Attributes and Metadata (JSON):**

{
  "owner_class": "visual_script_client.vehicle_mechanics_blocks.OnOverheatStacksState"
}

**Additional Topics:** Detection and Visibility, Equipment and Consumables, Vehicles

### visual_script_client.vehicle_mechanics_blocks.OnOverheatStacksState._onStatePrepared

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, state)

**Attributes and Metadata (JSON):**

{
  "owner_class": "visual_script_client.vehicle_mechanics_blocks.OnOverheatStacksState"
}

**Additional Topics:** Equipment and Consumables, Vehicles

### visual_script_client.vehicle_mechanics_blocks.OnOverheatStacksState._onStateTransition

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, prevState, newState)

**Attributes and Metadata (JSON):**

{
  "owner_class": "visual_script_client.vehicle_mechanics_blocks.OnOverheatStacksState"
}

**Additional Topics:** Equipment and Consumables, Vehicles

### visual_script_client.vehicle_mechanics_blocks.OnPillboxSiegeModeState

- Type: class
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "attribute_count": 8, 
  "attribute_names": [
    "_getVehicleMechanicKey", 
    "_onStateObservation", 
    "_onStatePrepared", 
    "_onStateTransition"
  ], 
  "bases": [
    "visual_script_client.vehicle_mechanics_common.VehicleMechanicStateEventsBlock"
  ]
}

**Additional Topics:** Battle Modes and Scenarios, Equipment and Consumables, Vehicles

### visual_script_client.vehicle_mechanics_blocks.OnPillboxSiegeModeState._getVehicleMechanicKey

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (cls, initParams)

**Attributes and Metadata (JSON):**

{
  "owner_class": "visual_script_client.vehicle_mechanics_blocks.OnPillboxSiegeModeState"
}

**Additional Topics:** Battle Modes and Scenarios, Equipment and Consumables, Vehicles

### visual_script_client.vehicle_mechanics_blocks.OnPillboxSiegeModeState._onStateObservation

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, state)

**Attributes and Metadata (JSON):**

{
  "owner_class": "visual_script_client.vehicle_mechanics_blocks.OnPillboxSiegeModeState"
}

**Additional Topics:** Battle Modes and Scenarios, Detection and Visibility, Equipment and Consumables, Vehicles

### visual_script_client.vehicle_mechanics_blocks.OnPillboxSiegeModeState._onStatePrepared

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, state)

**Attributes and Metadata (JSON):**

{
  "owner_class": "visual_script_client.vehicle_mechanics_blocks.OnPillboxSiegeModeState"
}

**Additional Topics:** Battle Modes and Scenarios, Equipment and Consumables, Vehicles

### visual_script_client.vehicle_mechanics_blocks.OnPillboxSiegeModeState._onStateTransition

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, _, newState)

**Attributes and Metadata (JSON):**

{
  "owner_class": "visual_script_client.vehicle_mechanics_blocks.OnPillboxSiegeModeState"
}

**Additional Topics:** Battle Modes and Scenarios, Equipment and Consumables, Vehicles

### visual_script_client.vehicle_mechanics_blocks.OnPowerModeState

- Type: class
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "attribute_count": 8, 
  "attribute_names": [
    "_getVehicleMechanicKey", 
    "_onStateObservation", 
    "_onStatePrepared", 
    "_onStateTransition"
  ], 
  "bases": [
    "visual_script_client.vehicle_mechanics_common.VehicleMechanicStateEventsBlock"
  ]
}

**Additional Topics:** Battle Modes and Scenarios, Equipment and Consumables, Vehicles

### visual_script_client.vehicle_mechanics_blocks.OnPowerModeState._getVehicleMechanicKey

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (cls, initParams)

**Attributes and Metadata (JSON):**

{
  "owner_class": "visual_script_client.vehicle_mechanics_blocks.OnPowerModeState"
}

**Additional Topics:** Battle Modes and Scenarios, Equipment and Consumables, Vehicles

### visual_script_client.vehicle_mechanics_blocks.OnPowerModeState._onStateObservation

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, state)

**Attributes and Metadata (JSON):**

{
  "owner_class": "visual_script_client.vehicle_mechanics_blocks.OnPowerModeState"
}

**Additional Topics:** Battle Modes and Scenarios, Detection and Visibility, Equipment and Consumables, Vehicles

### visual_script_client.vehicle_mechanics_blocks.OnPowerModeState._onStatePrepared

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, state)

**Attributes and Metadata (JSON):**

{
  "owner_class": "visual_script_client.vehicle_mechanics_blocks.OnPowerModeState"
}

**Additional Topics:** Battle Modes and Scenarios, Equipment and Consumables, Vehicles

### visual_script_client.vehicle_mechanics_blocks.OnPowerModeState._onStateTransition

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, prevState, newState)

**Attributes and Metadata (JSON):**

{
  "owner_class": "visual_script_client.vehicle_mechanics_blocks.OnPowerModeState"
}

**Additional Topics:** Battle Modes and Scenarios, Equipment and Consumables, Vehicles

### visual_script_client.vehicle_mechanics_blocks.OnPropellantGunState

- Type: class
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "attribute_count": 9, 
  "attribute_names": [
    "_getVehicleMechanicKey", 
    "_onStateObservation", 
    "_onStatePrepared", 
    "_onStateTransition", 
    "onStateObservation"
  ], 
  "bases": [
    "visual_script_client.vehicle_mechanics_common.VehicleMechanicStateEventsBlock"
  ]
}

**Additional Topics:** Equipment and Consumables, Vehicles

### visual_script_client.vehicle_mechanics_blocks.OnPropellantGunState._getVehicleMechanicKey

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (cls, initParams)

**Attributes and Metadata (JSON):**

{
  "owner_class": "visual_script_client.vehicle_mechanics_blocks.OnPropellantGunState"
}

**Additional Topics:** Equipment and Consumables, Vehicles

### visual_script_client.vehicle_mechanics_blocks.OnPropellantGunState._onStateObservation

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, state)

**Attributes and Metadata (JSON):**

{
  "owner_class": "visual_script_client.vehicle_mechanics_blocks.OnPropellantGunState"
}

**Additional Topics:** Detection and Visibility, Equipment and Consumables, Vehicles

### visual_script_client.vehicle_mechanics_blocks.OnPropellantGunState._onStatePrepared

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, state)

**Attributes and Metadata (JSON):**

{
  "owner_class": "visual_script_client.vehicle_mechanics_blocks.OnPropellantGunState"
}

**Additional Topics:** Equipment and Consumables, Vehicles

### visual_script_client.vehicle_mechanics_blocks.OnPropellantGunState._onStateTransition

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, prevState, newState)

**Attributes and Metadata (JSON):**

{
  "owner_class": "visual_script_client.vehicle_mechanics_blocks.OnPropellantGunState"
}

**Additional Topics:** Equipment and Consumables, Vehicles

### visual_script_client.vehicle_mechanics_blocks.OnPropellantGunState.onStateObservation

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, state)

**Attributes and Metadata (JSON):**

{
  "owner_class": "visual_script_client.vehicle_mechanics_blocks.OnPropellantGunState"
}

**Additional Topics:** Detection and Visibility, Equipment and Consumables, Vehicles

### visual_script_client.vehicle_mechanics_blocks.OnRechargeableNitroState

- Type: class
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "attribute_count": 9, 
  "attribute_names": [
    "_OnRechargeableNitroState__forwardStateToVSE", 
    "_getVehicleMechanicKey", 
    "_onStateObservation", 
    "_onStatePrepared", 
    "_onStateTransition"
  ], 
  "bases": [
    "visual_script_client.vehicle_mechanics_common.VehicleMechanicStateEventsBlock"
  ]
}

**Additional Topics:** Equipment and Consumables, Vehicles

### visual_script_client.vehicle_mechanics_blocks.OnRechargeableNitroState._OnRechargeableNitroState__forwardStateToVSE

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, state)

**Attributes and Metadata (JSON):**

{
  "owner_class": "visual_script_client.vehicle_mechanics_blocks.OnRechargeableNitroState"
}

**Additional Topics:** Equipment and Consumables, Vehicles

### visual_script_client.vehicle_mechanics_blocks.OnRechargeableNitroState._getVehicleMechanicKey

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (cls, initParams)

**Attributes and Metadata (JSON):**

{
  "owner_class": "visual_script_client.vehicle_mechanics_blocks.OnRechargeableNitroState"
}

**Additional Topics:** Equipment and Consumables, Vehicles

### visual_script_client.vehicle_mechanics_blocks.OnRechargeableNitroState._onStateObservation

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, state)

**Attributes and Metadata (JSON):**

{
  "owner_class": "visual_script_client.vehicle_mechanics_blocks.OnRechargeableNitroState"
}

**Additional Topics:** Detection and Visibility, Equipment and Consumables, Vehicles

### visual_script_client.vehicle_mechanics_blocks.OnRechargeableNitroState._onStatePrepared

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, state)

**Attributes and Metadata (JSON):**

{
  "owner_class": "visual_script_client.vehicle_mechanics_blocks.OnRechargeableNitroState"
}

**Additional Topics:** Equipment and Consumables, Vehicles

### visual_script_client.vehicle_mechanics_blocks.OnRechargeableNitroState._onStateTransition

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, prevState, newState)

**Attributes and Metadata (JSON):**

{
  "owner_class": "visual_script_client.vehicle_mechanics_blocks.OnRechargeableNitroState"
}

**Additional Topics:** Equipment and Consumables, Vehicles

### visual_script_client.vehicle_mechanics_blocks.OnShellCalibrationState

- Type: class
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "attribute_count": 6, 
  "attribute_names": [
    "_getVehicleMechanicKey", 
    "_onStateTransition"
  ], 
  "bases": [
    "visual_script_client.vehicle_mechanics_common.VehicleMechanicStateEventsBlock"
  ]
}

**Additional Topics:** Ballistics and Shells, Equipment and Consumables, Vehicles

### visual_script_client.vehicle_mechanics_blocks.OnShellCalibrationState._getVehicleMechanicKey

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (cls, initParams)

**Attributes and Metadata (JSON):**

{
  "owner_class": "visual_script_client.vehicle_mechanics_blocks.OnShellCalibrationState"
}

**Additional Topics:** Ballistics and Shells, Equipment and Consumables, Vehicles

### visual_script_client.vehicle_mechanics_blocks.OnShellCalibrationState._onStateTransition

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, prevState, newState)

**Attributes and Metadata (JSON):**

{
  "owner_class": "visual_script_client.vehicle_mechanics_blocks.OnShellCalibrationState"
}

**Additional Topics:** Ballistics and Shells, Equipment and Consumables, Vehicles

### visual_script_client.vehicle_mechanics_blocks.OnShellParamsSwitcherGunState

- Type: class
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "attribute_count": 8, 
  "attribute_names": [
    "_OnShellParamsSwitcherGunState__setState", 
    "_getVehicleMechanicKey", 
    "_onStatePrepared", 
    "_onStateTransition"
  ], 
  "bases": [
    "visual_script_client.vehicle_mechanics_common.VehicleMechanicStateEventsBlock"
  ]
}

**Additional Topics:** Ballistics and Shells, Equipment and Consumables, Vehicles

### visual_script_client.vehicle_mechanics_blocks.OnShellParamsSwitcherGunState._OnShellParamsSwitcherGunState__setState

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, state)

**Attributes and Metadata (JSON):**

{
  "owner_class": "visual_script_client.vehicle_mechanics_blocks.OnShellParamsSwitcherGunState"
}

**Additional Topics:** Ballistics and Shells, Equipment and Consumables, Vehicles

### visual_script_client.vehicle_mechanics_blocks.OnShellParamsSwitcherGunState._getVehicleMechanicKey

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (cls, initParams)

**Attributes and Metadata (JSON):**

{
  "owner_class": "visual_script_client.vehicle_mechanics_blocks.OnShellParamsSwitcherGunState"
}

**Additional Topics:** Ballistics and Shells, Equipment and Consumables, Vehicles

### visual_script_client.vehicle_mechanics_blocks.OnShellParamsSwitcherGunState._onStatePrepared

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, state)

**Attributes and Metadata (JSON):**

{
  "owner_class": "visual_script_client.vehicle_mechanics_blocks.OnShellParamsSwitcherGunState"
}

**Additional Topics:** Ballistics and Shells, Equipment and Consumables, Vehicles

### visual_script_client.vehicle_mechanics_blocks.OnShellParamsSwitcherGunState._onStateTransition

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, prevState, newState)

**Attributes and Metadata (JSON):**

{
  "owner_class": "visual_script_client.vehicle_mechanics_blocks.OnShellParamsSwitcherGunState"
}

**Additional Topics:** Ballistics and Shells, Equipment and Consumables, Vehicles

### visual_script_client.vehicle_mechanics_blocks.OnSightPointerState

- Type: class
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "attribute_count": 9, 
  "attribute_names": [
    "_OnSightPointerState__forwardStateToVSE", 
    "_getVehicleMechanicKey", 
    "_onStateObservation", 
    "_onStatePrepared", 
    "_onStateTransition"
  ], 
  "bases": [
    "visual_script_client.vehicle_mechanics_common.VehicleMechanicStateEventsBlock"
  ]
}

**Additional Topics:** Equipment and Consumables, Vehicles

### visual_script_client.vehicle_mechanics_blocks.OnSightPointerState._OnSightPointerState__forwardStateToVSE

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, state)

**Attributes and Metadata (JSON):**

{
  "owner_class": "visual_script_client.vehicle_mechanics_blocks.OnSightPointerState"
}

**Additional Topics:** Equipment and Consumables, Vehicles

### visual_script_client.vehicle_mechanics_blocks.OnSightPointerState._getVehicleMechanicKey

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (cls, initParams)

**Attributes and Metadata (JSON):**

{
  "owner_class": "visual_script_client.vehicle_mechanics_blocks.OnSightPointerState"
}

**Additional Topics:** Equipment and Consumables, Vehicles

### visual_script_client.vehicle_mechanics_blocks.OnSightPointerState._onStateObservation

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, state)

**Attributes and Metadata (JSON):**

{
  "owner_class": "visual_script_client.vehicle_mechanics_blocks.OnSightPointerState"
}

**Additional Topics:** Detection and Visibility, Equipment and Consumables, Vehicles

### visual_script_client.vehicle_mechanics_blocks.OnSightPointerState._onStatePrepared

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, state)

**Attributes and Metadata (JSON):**

{
  "owner_class": "visual_script_client.vehicle_mechanics_blocks.OnSightPointerState"
}

**Additional Topics:** Equipment and Consumables, Vehicles

### visual_script_client.vehicle_mechanics_blocks.OnSightPointerState._onStateTransition

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, _, newState)

**Attributes and Metadata (JSON):**

{
  "owner_class": "visual_script_client.vehicle_mechanics_blocks.OnSightPointerState"
}

**Additional Topics:** Equipment and Consumables, Vehicles

### visual_script_client.vehicle_mechanics_blocks.OnStagedJetBoostersState

- Type: class
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "attribute_count": 9, 
  "attribute_names": [
    "_OnStagedJetBoostersState__forwardStateToVSE", 
    "_getVehicleMechanicKey", 
    "_onStateObservation", 
    "_onStatePrepared", 
    "_onStateTransition"
  ], 
  "bases": [
    "visual_script_client.vehicle_mechanics_common.VehicleMechanicStateEventsBlock"
  ]
}

**Additional Topics:** Equipment and Consumables, Vehicles

### visual_script_client.vehicle_mechanics_blocks.OnStagedJetBoostersState._OnStagedJetBoostersState__forwardStateToVSE

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, state)

**Attributes and Metadata (JSON):**

{
  "owner_class": "visual_script_client.vehicle_mechanics_blocks.OnStagedJetBoostersState"
}

**Additional Topics:** Equipment and Consumables, Vehicles

### visual_script_client.vehicle_mechanics_blocks.OnStagedJetBoostersState._getVehicleMechanicKey

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (cls, initParams)

**Attributes and Metadata (JSON):**

{
  "owner_class": "visual_script_client.vehicle_mechanics_blocks.OnStagedJetBoostersState"
}

**Additional Topics:** Equipment and Consumables, Vehicles

### visual_script_client.vehicle_mechanics_blocks.OnStagedJetBoostersState._onStateObservation

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, state)

**Attributes and Metadata (JSON):**

{
  "owner_class": "visual_script_client.vehicle_mechanics_blocks.OnStagedJetBoostersState"
}

**Additional Topics:** Equipment and Consumables, Detection and Visibility, Vehicles

### visual_script_client.vehicle_mechanics_blocks.OnStagedJetBoostersState._onStatePrepared

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, state)

**Attributes and Metadata (JSON):**

{
  "owner_class": "visual_script_client.vehicle_mechanics_blocks.OnStagedJetBoostersState"
}

**Additional Topics:** Equipment and Consumables, Vehicles

### visual_script_client.vehicle_mechanics_blocks.OnStagedJetBoostersState._onStateTransition

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, prevState, newState)

**Attributes and Metadata (JSON):**

{
  "owner_class": "visual_script_client.vehicle_mechanics_blocks.OnStagedJetBoostersState"
}

**Additional Topics:** Equipment and Consumables, Vehicles

### visual_script_client.vehicle_mechanics_blocks.OnStanceDanceState

- Type: class
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "attribute_count": 10, 
  "attribute_names": [
    "_OnStanceDanceState__updateCurrentState", 
    "_OnStanceDanceState__updatePrevState", 
    "_getVehicleMechanicKey", 
    "_onStateObservation", 
    "_onStatePrepared", 
    "_onStateTransition"
  ], 
  "bases": [
    "visual_script_client.vehicle_mechanics_common.VehicleMechanicStateEventsBlock"
  ]
}

**Additional Topics:** Equipment and Consumables, Vehicles

### visual_script_client.vehicle_mechanics_blocks.OnStanceDanceState._OnStanceDanceState__updateCurrentState

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, state)

**Attributes and Metadata (JSON):**

{
  "owner_class": "visual_script_client.vehicle_mechanics_blocks.OnStanceDanceState"
}

**Additional Topics:** Equipment and Consumables, Vehicles

### visual_script_client.vehicle_mechanics_blocks.OnStanceDanceState._OnStanceDanceState__updatePrevState

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, state)

**Attributes and Metadata (JSON):**

{
  "owner_class": "visual_script_client.vehicle_mechanics_blocks.OnStanceDanceState"
}

**Additional Topics:** Equipment and Consumables, Vehicles

### visual_script_client.vehicle_mechanics_blocks.OnStanceDanceState._getVehicleMechanicKey

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (cls, initParams)

**Attributes and Metadata (JSON):**

{
  "owner_class": "visual_script_client.vehicle_mechanics_blocks.OnStanceDanceState"
}

**Additional Topics:** Equipment and Consumables, Vehicles

### visual_script_client.vehicle_mechanics_blocks.OnStanceDanceState._onStateObservation

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, state)

**Attributes and Metadata (JSON):**

{
  "owner_class": "visual_script_client.vehicle_mechanics_blocks.OnStanceDanceState"
}

**Additional Topics:** Detection and Visibility, Equipment and Consumables, Vehicles

### visual_script_client.vehicle_mechanics_blocks.OnStanceDanceState._onStatePrepared

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, state)

**Attributes and Metadata (JSON):**

{
  "owner_class": "visual_script_client.vehicle_mechanics_blocks.OnStanceDanceState"
}

**Additional Topics:** Equipment and Consumables, Vehicles

### visual_script_client.vehicle_mechanics_blocks.OnStanceDanceState._onStateTransition

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, prevState, newState)

**Attributes and Metadata (JSON):**

{
  "owner_class": "visual_script_client.vehicle_mechanics_blocks.OnStanceDanceState"
}

**Additional Topics:** Equipment and Consumables, Vehicles

### visual_script_client.vehicle_mechanics_blocks.OnStationaryReloadState

- Type: class
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "attribute_count": 8, 
  "attribute_names": [
    "_getVehicleMechanicKey", 
    "_onStateObservation", 
    "_onStatePrepared", 
    "_onStateTransition"
  ], 
  "bases": [
    "visual_script_client.vehicle_mechanics_common.VehicleMechanicStateEventsBlock"
  ]
}

**Additional Topics:** Equipment and Consumables, Vehicles

### visual_script_client.vehicle_mechanics_blocks.OnStationaryReloadState._getVehicleMechanicKey

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (cls, initParams)

**Attributes and Metadata (JSON):**

{
  "owner_class": "visual_script_client.vehicle_mechanics_blocks.OnStationaryReloadState"
}

**Additional Topics:** Equipment and Consumables, Vehicles

### visual_script_client.vehicle_mechanics_blocks.OnStationaryReloadState._onStateObservation

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, state)

**Attributes and Metadata (JSON):**

{
  "owner_class": "visual_script_client.vehicle_mechanics_blocks.OnStationaryReloadState"
}

**Additional Topics:** Detection and Visibility, Equipment and Consumables, Vehicles

### visual_script_client.vehicle_mechanics_blocks.OnStationaryReloadState._onStatePrepared

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, state)

**Attributes and Metadata (JSON):**

{
  "owner_class": "visual_script_client.vehicle_mechanics_blocks.OnStationaryReloadState"
}

**Additional Topics:** Equipment and Consumables, Vehicles

### visual_script_client.vehicle_mechanics_blocks.OnStationaryReloadState._onStateTransition

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, prevState, newState)

**Attributes and Metadata (JSON):**

{
  "owner_class": "visual_script_client.vehicle_mechanics_blocks.OnStationaryReloadState"
}

**Additional Topics:** Equipment and Consumables, Vehicles

### visual_script_client.vehicle_mechanics_blocks.OnSupportWeaponState

- Type: class
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "attribute_count": 8, 
  "attribute_names": [
    "_getVehicleMechanicKey", 
    "_onStateObservation", 
    "_onStatePrepared", 
    "_onStateTransition"
  ], 
  "bases": [
    "visual_script_client.vehicle_mechanics_common.VehicleMechanicStateEventsBlock"
  ]
}

**Additional Topics:** Equipment and Consumables, Vehicles

### visual_script_client.vehicle_mechanics_blocks.OnSupportWeaponState._getVehicleMechanicKey

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (cls, initParams)

**Attributes and Metadata (JSON):**

{
  "owner_class": "visual_script_client.vehicle_mechanics_blocks.OnSupportWeaponState"
}

**Additional Topics:** Equipment and Consumables, Vehicles

### visual_script_client.vehicle_mechanics_blocks.OnSupportWeaponState._onStateObservation

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, state)

**Attributes and Metadata (JSON):**

{
  "owner_class": "visual_script_client.vehicle_mechanics_blocks.OnSupportWeaponState"
}

**Additional Topics:** Detection and Visibility, Equipment and Consumables, Vehicles

### visual_script_client.vehicle_mechanics_blocks.OnSupportWeaponState._onStatePrepared

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, state)

**Attributes and Metadata (JSON):**

{
  "owner_class": "visual_script_client.vehicle_mechanics_blocks.OnSupportWeaponState"
}

**Additional Topics:** Equipment and Consumables, Vehicles

### visual_script_client.vehicle_mechanics_blocks.OnSupportWeaponState._onStateTransition

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, prevState, newState)

**Attributes and Metadata (JSON):**

{
  "owner_class": "visual_script_client.vehicle_mechanics_blocks.OnSupportWeaponState"
}

**Additional Topics:** Equipment and Consumables, Vehicles

### visual_script_client.vehicle_mechanics_blocks.OnTargetDesignatorState

- Type: class
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "attribute_count": 9, 
  "attribute_names": [
    "_OnTargetDesignatorState__updateState", 
    "_getVehicleMechanicKey", 
    "_onStateObservation", 
    "_onStatePrepared", 
    "_onStateTransition"
  ], 
  "bases": [
    "visual_script_client.vehicle_mechanics_common.VehicleMechanicStateEventsBlock"
  ]
}

**Additional Topics:** Equipment and Consumables, Vehicles

### visual_script_client.vehicle_mechanics_blocks.OnTargetDesignatorState._OnTargetDesignatorState__updateState

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, state)

**Attributes and Metadata (JSON):**

{
  "owner_class": "visual_script_client.vehicle_mechanics_blocks.OnTargetDesignatorState"
}

**Additional Topics:** Equipment and Consumables, Vehicles

### visual_script_client.vehicle_mechanics_blocks.OnTargetDesignatorState._getVehicleMechanicKey

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (cls, initParams)

**Attributes and Metadata (JSON):**

{
  "owner_class": "visual_script_client.vehicle_mechanics_blocks.OnTargetDesignatorState"
}

**Additional Topics:** Equipment and Consumables, Vehicles

### visual_script_client.vehicle_mechanics_blocks.OnTargetDesignatorState._onStateObservation

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, state)

**Attributes and Metadata (JSON):**

{
  "owner_class": "visual_script_client.vehicle_mechanics_blocks.OnTargetDesignatorState"
}

**Additional Topics:** Detection and Visibility, Equipment and Consumables, Vehicles

### visual_script_client.vehicle_mechanics_blocks.OnTargetDesignatorState._onStatePrepared

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, state)

**Attributes and Metadata (JSON):**

{
  "owner_class": "visual_script_client.vehicle_mechanics_blocks.OnTargetDesignatorState"
}

**Additional Topics:** Equipment and Consumables, Vehicles

### visual_script_client.vehicle_mechanics_blocks.OnTargetDesignatorState._onStateTransition

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, prevState, newState)

**Attributes and Metadata (JSON):**

{
  "owner_class": "visual_script_client.vehicle_mechanics_blocks.OnTargetDesignatorState"
}

**Additional Topics:** Equipment and Consumables, Vehicles

### visual_script_client.vehicle_mechanics_blocks.OnTemperatureGunState

- Type: class
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "attribute_count": 7, 
  "attribute_names": [
    "_getVehicleMechanicKey", 
    "_onStatePrepared", 
    "_onStateTransition"
  ], 
  "bases": [
    "visual_script_client.vehicle_mechanics_common.VehicleMechanicStateEventsBlock"
  ]
}

**Additional Topics:** Equipment and Consumables, Vehicles

### visual_script_client.vehicle_mechanics_blocks.OnTemperatureGunState._getVehicleMechanicKey

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (cls, initParams)

**Attributes and Metadata (JSON):**

{
  "owner_class": "visual_script_client.vehicle_mechanics_blocks.OnTemperatureGunState"
}

**Additional Topics:** Equipment and Consumables, Vehicles

### visual_script_client.vehicle_mechanics_blocks.OnTemperatureGunState._onStatePrepared

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, state)

**Attributes and Metadata (JSON):**

{
  "owner_class": "visual_script_client.vehicle_mechanics_blocks.OnTemperatureGunState"
}

**Additional Topics:** Equipment and Consumables, Vehicles

### visual_script_client.vehicle_mechanics_blocks.OnTemperatureGunState._onStateTransition

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, prevState, newState)

**Attributes and Metadata (JSON):**

{
  "owner_class": "visual_script_client.vehicle_mechanics_blocks.OnTemperatureGunState"
}

**Additional Topics:** Equipment and Consumables, Vehicles

### visual_script_client.vehicle_mechanics_blocks.OnVehicleMechanicCommand

- Type: class
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "attribute_count": 9, 
  "attribute_names": [
    "_EVENTS_NAME", 
    "_getInitParamMechanics", 
    "onMechanicCommand", 
    "onMechanicComponentCatching", 
    "onMechanicComponentReleasing"
  ], 
  "bases": [
    "visual_script_client.vehicle_mechanics_common.VehicleSelectableMechanicEventsBlock", 
    "vehicles.mechanics.mechanic_commands.mechanic_interfaces.IMechanicCommandsListenerLogic"
  ]
}

**Additional Topics:** Equipment and Consumables, Vehicles

### visual_script_client.vehicle_mechanics_blocks.OnVehicleMechanicCommand._getInitParamMechanics

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (cls)

**Attributes and Metadata (JSON):**

{
  "owner_class": "visual_script_client.vehicle_mechanics_blocks.OnVehicleMechanicCommand"
}

**Additional Topics:** Equipment and Consumables, Vehicles

### visual_script_client.vehicle_mechanics_blocks.OnVehicleMechanicCommand.onMechanicCommand

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, command)

**Attributes and Metadata (JSON):**

{
  "owner_class": "visual_script_client.vehicle_mechanics_blocks.OnVehicleMechanicCommand"
}

**Additional Topics:** Equipment and Consumables, Vehicles

### visual_script_client.vehicle_mechanics_blocks.OnVehicleMechanicCommand.onMechanicComponentCatching

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, component)

**Attributes and Metadata (JSON):**

{
  "owner_class": "visual_script_client.vehicle_mechanics_blocks.OnVehicleMechanicCommand"
}

**Additional Topics:** Entities and Components, Equipment and Consumables, User Interface, Vehicles

### visual_script_client.vehicle_mechanics_blocks.OnVehicleMechanicCommand.onMechanicComponentReleasing

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, component)

**Attributes and Metadata (JSON):**

{
  "owner_class": "visual_script_client.vehicle_mechanics_blocks.OnVehicleMechanicCommand"
}

**Additional Topics:** Entities and Components, Equipment and Consumables, User Interface, Vehicles

### visual_script_client.vehicle_mechanics_blocks.OnWheeledDashImpulse

- Type: class
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "attribute_count": 8, 
  "attribute_names": [
    "_getVehicleMechanicKey", 
    "onImpulseStarted", 
    "onMechanicComponentCatching", 
    "onMechanicComponentReleasing"
  ], 
  "bases": [
    "visual_script_client.vehicle_mechanics_common.VehicleMechanicEventsBlock", 
    "vehicles.mechanics.generic_mechanics.wheeled_dash.mechanic_interfaces.IWheeledDashListenerLogic"
  ]
}

**Additional Topics:** Equipment and Consumables, Vehicles

### visual_script_client.vehicle_mechanics_blocks.OnWheeledDashImpulse._getVehicleMechanicKey

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (cls, _)

**Attributes and Metadata (JSON):**

{
  "owner_class": "visual_script_client.vehicle_mechanics_blocks.OnWheeledDashImpulse"
}

**Additional Topics:** Equipment and Consumables, Vehicles

### visual_script_client.vehicle_mechanics_blocks.OnWheeledDashImpulse.onImpulseStarted

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, direction)

**Attributes and Metadata (JSON):**

{
  "owner_class": "visual_script_client.vehicle_mechanics_blocks.OnWheeledDashImpulse"
}

**Additional Topics:** Equipment and Consumables, Vehicles

### visual_script_client.vehicle_mechanics_blocks.OnWheeledDashImpulse.onMechanicComponentCatching

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, component)

**Attributes and Metadata (JSON):**

{
  "owner_class": "visual_script_client.vehicle_mechanics_blocks.OnWheeledDashImpulse"
}

**Additional Topics:** Entities and Components, Equipment and Consumables, User Interface, Vehicles

### visual_script_client.vehicle_mechanics_blocks.OnWheeledDashImpulse.onMechanicComponentReleasing

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, component)

**Attributes and Metadata (JSON):**

{
  "owner_class": "visual_script_client.vehicle_mechanics_blocks.OnWheeledDashImpulse"
}

**Additional Topics:** Entities and Components, Equipment and Consumables, User Interface, Vehicles

### visual_script_client.vehicle_mechanics_blocks.OnWheeledDashState

- Type: class
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "attribute_count": 9, 
  "attribute_names": [
    "_OnWheeledDashState__forwardStateToVSE", 
    "_getVehicleMechanicKey", 
    "_onStateObservation", 
    "_onStatePrepared", 
    "_onStateTransition"
  ], 
  "bases": [
    "visual_script_client.vehicle_mechanics_common.VehicleMechanicStateEventsBlock"
  ]
}

**Additional Topics:** Equipment and Consumables, Vehicles

### visual_script_client.vehicle_mechanics_blocks.OnWheeledDashState._OnWheeledDashState__forwardStateToVSE

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, state)

**Attributes and Metadata (JSON):**

{
  "owner_class": "visual_script_client.vehicle_mechanics_blocks.OnWheeledDashState"
}

**Additional Topics:** Equipment and Consumables, Vehicles

### visual_script_client.vehicle_mechanics_blocks.OnWheeledDashState._getVehicleMechanicKey

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (cls, _)

**Attributes and Metadata (JSON):**

{
  "owner_class": "visual_script_client.vehicle_mechanics_blocks.OnWheeledDashState"
}

**Additional Topics:** Equipment and Consumables, Vehicles

### visual_script_client.vehicle_mechanics_blocks.OnWheeledDashState._onStateObservation

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, state)

**Attributes and Metadata (JSON):**

{
  "owner_class": "visual_script_client.vehicle_mechanics_blocks.OnWheeledDashState"
}

**Additional Topics:** Detection and Visibility, Equipment and Consumables, Vehicles

### visual_script_client.vehicle_mechanics_blocks.OnWheeledDashState._onStatePrepared

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, state)

**Attributes and Metadata (JSON):**

{
  "owner_class": "visual_script_client.vehicle_mechanics_blocks.OnWheeledDashState"
}

**Additional Topics:** Equipment and Consumables, Vehicles

### visual_script_client.vehicle_mechanics_blocks.OnWheeledDashState._onStateTransition

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, _, newState)

**Attributes and Metadata (JSON):**

{
  "owner_class": "visual_script_client.vehicle_mechanics_blocks.OnWheeledDashState"
}

**Additional Topics:** Equipment and Consumables, Vehicles

### visual_script_client.vehicle_mechanics_blocks.OverheatGainStateEnum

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

**Additional Topics:** Equipment and Consumables, Vehicles

### visual_script_client.vehicle_mechanics_blocks.OverheatGainStateEnum.slotType

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (cls)

**Attributes and Metadata (JSON):**

{
  "owner_class": "visual_script_client.vehicle_mechanics_blocks.OverheatGainStateEnum"
}

**Additional Topics:** Equipment and Consumables, Vehicles

### visual_script_client.vehicle_mechanics_blocks.OverheatGainStateEnum.vs_aspects

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (cls)

**Attributes and Metadata (JSON):**

{
  "owner_class": "visual_script_client.vehicle_mechanics_blocks.OverheatGainStateEnum"
}

**Additional Topics:** Equipment and Consumables, Vehicles

### visual_script_client.vehicle_mechanics_blocks.OverheatGainStateEnum.vs_enum

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (cls)

**Attributes and Metadata (JSON):**

{
  "owner_class": "visual_script_client.vehicle_mechanics_blocks.OverheatGainStateEnum"
}

**Additional Topics:** Equipment and Consumables, Vehicles

### visual_script_client.vehicle_mechanics_blocks.OverheatGunEnum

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

**Additional Topics:** Equipment and Consumables, Vehicles

### visual_script_client.vehicle_mechanics_blocks.OverheatGunEnum.slotType

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (cls)

**Attributes and Metadata (JSON):**

{
  "owner_class": "visual_script_client.vehicle_mechanics_blocks.OverheatGunEnum"
}

**Additional Topics:** Equipment and Consumables, Vehicles

### visual_script_client.vehicle_mechanics_blocks.OverheatGunEnum.vs_aspects

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (cls)

**Attributes and Metadata (JSON):**

{
  "owner_class": "visual_script_client.vehicle_mechanics_blocks.OverheatGunEnum"
}

**Additional Topics:** Equipment and Consumables, Vehicles

### visual_script_client.vehicle_mechanics_blocks.OverheatGunEnum.vs_enum

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (cls)

**Attributes and Metadata (JSON):**

{
  "owner_class": "visual_script_client.vehicle_mechanics_blocks.OverheatGunEnum"
}

**Additional Topics:** Equipment and Consumables, Vehicles

### visual_script_client.vehicle_mechanics_blocks.PhasedMechanicStateEnum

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

**Additional Topics:** Equipment and Consumables, Vehicles

### visual_script_client.vehicle_mechanics_blocks.PhasedMechanicStateEnum.slotType

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (cls)

**Attributes and Metadata (JSON):**

{
  "owner_class": "visual_script_client.vehicle_mechanics_blocks.PhasedMechanicStateEnum"
}

**Additional Topics:** Equipment and Consumables, Vehicles

### visual_script_client.vehicle_mechanics_blocks.PhasedMechanicStateEnum.vs_aspects

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (cls)

**Attributes and Metadata (JSON):**

{
  "owner_class": "visual_script_client.vehicle_mechanics_blocks.PhasedMechanicStateEnum"
}

**Additional Topics:** Equipment and Consumables, Vehicles

### visual_script_client.vehicle_mechanics_blocks.PhasedMechanicStateEnum.vs_enum

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (cls)

**Attributes and Metadata (JSON):**

{
  "owner_class": "visual_script_client.vehicle_mechanics_blocks.PhasedMechanicStateEnum"
}

**Additional Topics:** Equipment and Consumables, Vehicles

### visual_script_client.vehicle_mechanics_blocks.PowerModeStateEnum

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

**Additional Topics:** Battle Modes and Scenarios, Equipment and Consumables, Vehicles

### visual_script_client.vehicle_mechanics_blocks.PowerModeStateEnum.slotType

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (cls)

**Attributes and Metadata (JSON):**

{
  "owner_class": "visual_script_client.vehicle_mechanics_blocks.PowerModeStateEnum"
}

**Additional Topics:** Battle Modes and Scenarios, Equipment and Consumables, Vehicles

### visual_script_client.vehicle_mechanics_blocks.PowerModeStateEnum.vs_aspects

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (cls)

**Attributes and Metadata (JSON):**

{
  "owner_class": "visual_script_client.vehicle_mechanics_blocks.PowerModeStateEnum"
}

**Additional Topics:** Battle Modes and Scenarios, Equipment and Consumables, Vehicles

### visual_script_client.vehicle_mechanics_blocks.PowerModeStateEnum.vs_enum

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (cls)

**Attributes and Metadata (JSON):**

{
  "owner_class": "visual_script_client.vehicle_mechanics_blocks.PowerModeStateEnum"
}

**Additional Topics:** Battle Modes and Scenarios, Equipment and Consumables, Vehicles

### visual_script_client.vehicle_mechanics_blocks.PropellantGunEnum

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

**Additional Topics:** Equipment and Consumables, Vehicles

### visual_script_client.vehicle_mechanics_blocks.PropellantGunEnum.slotType

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (cls)

**Attributes and Metadata (JSON):**

{
  "owner_class": "visual_script_client.vehicle_mechanics_blocks.PropellantGunEnum"
}

**Additional Topics:** Equipment and Consumables, Vehicles

### visual_script_client.vehicle_mechanics_blocks.PropellantGunEnum.vs_aspects

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (cls)

**Attributes and Metadata (JSON):**

{
  "owner_class": "visual_script_client.vehicle_mechanics_blocks.PropellantGunEnum"
}

**Additional Topics:** Equipment and Consumables, Vehicles

### visual_script_client.vehicle_mechanics_blocks.PropellantGunEnum.vs_enum

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (cls)

**Attributes and Metadata (JSON):**

{
  "owner_class": "visual_script_client.vehicle_mechanics_blocks.PropellantGunEnum"
}

**Additional Topics:** Equipment and Consumables, Vehicles

### visual_script_client.vehicle_mechanics_blocks.RechargeableNitroStateEnum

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

**Additional Topics:** Equipment and Consumables, Vehicles

### visual_script_client.vehicle_mechanics_blocks.RechargeableNitroStateEnum.slotType

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (cls)

**Attributes and Metadata (JSON):**

{
  "owner_class": "visual_script_client.vehicle_mechanics_blocks.RechargeableNitroStateEnum"
}

**Additional Topics:** Equipment and Consumables, Vehicles

### visual_script_client.vehicle_mechanics_blocks.RechargeableNitroStateEnum.vs_aspects

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (cls)

**Attributes and Metadata (JSON):**

{
  "owner_class": "visual_script_client.vehicle_mechanics_blocks.RechargeableNitroStateEnum"
}

**Additional Topics:** Equipment and Consumables, Vehicles

### visual_script_client.vehicle_mechanics_blocks.RechargeableNitroStateEnum.vs_enum

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (cls)

**Attributes and Metadata (JSON):**

{
  "owner_class": "visual_script_client.vehicle_mechanics_blocks.RechargeableNitroStateEnum"
}

**Additional Topics:** Equipment and Consumables, Vehicles

### visual_script_client.vehicle_mechanics_blocks.SIGHT_POINTER_COMMON_CONSTANTS

- Type: class
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "attribute_count": 6, 
  "attribute_names": [
    "ANIMATION_DELAY", 
    "MIN_ACTIVE_DURATION"
  ], 
  "bases": [
    "__builtin__.object"
  ]
}

**Additional Topics:** Equipment and Consumables, Vehicles

### visual_script_client.vehicle_mechanics_blocks.SLOT_TYPE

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

**Additional Topics:** Equipment and Consumables, Vehicles

### visual_script_client.vehicle_mechanics_blocks.SecondaryGunStateEnum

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

**Additional Topics:** Equipment and Consumables, Vehicles

### visual_script_client.vehicle_mechanics_blocks.SecondaryGunStateEnum.slotType

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (cls)

**Attributes and Metadata (JSON):**

{
  "owner_class": "visual_script_client.vehicle_mechanics_blocks.SecondaryGunStateEnum"
}

**Additional Topics:** Equipment and Consumables, Vehicles

### visual_script_client.vehicle_mechanics_blocks.SecondaryGunStateEnum.vs_aspects

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (cls)

**Attributes and Metadata (JSON):**

{
  "owner_class": "visual_script_client.vehicle_mechanics_blocks.SecondaryGunStateEnum"
}

**Additional Topics:** Equipment and Consumables, Vehicles

### visual_script_client.vehicle_mechanics_blocks.SecondaryGunStateEnum.vs_enum

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (cls)

**Attributes and Metadata (JSON):**

{
  "owner_class": "visual_script_client.vehicle_mechanics_blocks.SecondaryGunStateEnum"
}

**Additional Topics:** Equipment and Consumables, Vehicles

### visual_script_client.vehicle_mechanics_blocks.ServerTime

- Type: class
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "attribute_count": 7, 
  "attribute_names": [
    "_execValue", 
    "blockAspects", 
    "blockCategory", 
    "blockIcon"
  ], 
  "bases": [
    "visual_script.block.Block"
  ]
}

**Additional Topics:** Equipment and Consumables, Vehicles

### visual_script_client.vehicle_mechanics_blocks.ServerTime._execValue

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "visual_script_client.vehicle_mechanics_blocks.ServerTime"
}

**Additional Topics:** Equipment and Consumables, Vehicles

### visual_script_client.vehicle_mechanics_blocks.ServerTime.blockAspects

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (cls)

**Attributes and Metadata (JSON):**

{
  "owner_class": "visual_script_client.vehicle_mechanics_blocks.ServerTime"
}

**Additional Topics:** Equipment and Consumables, Vehicles

### visual_script_client.vehicle_mechanics_blocks.ServerTime.blockCategory

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (cls)

**Attributes and Metadata (JSON):**

{
  "owner_class": "visual_script_client.vehicle_mechanics_blocks.ServerTime"
}

**Additional Topics:** Equipment and Consumables, Vehicles

### visual_script_client.vehicle_mechanics_blocks.ServerTime.blockIcon

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (cls)

**Attributes and Metadata (JSON):**

{
  "owner_class": "visual_script_client.vehicle_mechanics_blocks.ServerTime"
}

**Additional Topics:** Equipment and Consumables, Vehicles

### visual_script_client.vehicle_mechanics_blocks.ShellParamsSwitcherGunEnum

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

**Additional Topics:** Ballistics and Shells, Equipment and Consumables, Vehicles

### visual_script_client.vehicle_mechanics_blocks.ShellParamsSwitcherGunEnum.slotType

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (cls)

**Attributes and Metadata (JSON):**

{
  "owner_class": "visual_script_client.vehicle_mechanics_blocks.ShellParamsSwitcherGunEnum"
}

**Additional Topics:** Ballistics and Shells, Equipment and Consumables, Vehicles

### visual_script_client.vehicle_mechanics_blocks.ShellParamsSwitcherGunEnum.vs_aspects

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (cls)

**Attributes and Metadata (JSON):**

{
  "owner_class": "visual_script_client.vehicle_mechanics_blocks.ShellParamsSwitcherGunEnum"
}

**Additional Topics:** Ballistics and Shells, Equipment and Consumables, Vehicles

### visual_script_client.vehicle_mechanics_blocks.ShellParamsSwitcherGunEnum.vs_enum

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (cls)

**Attributes and Metadata (JSON):**

{
  "owner_class": "visual_script_client.vehicle_mechanics_blocks.ShellParamsSwitcherGunEnum"
}

**Additional Topics:** Ballistics and Shells, Equipment and Consumables, Vehicles

### visual_script_client.vehicle_mechanics_blocks.SightPointerStateEnum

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

**Additional Topics:** Equipment and Consumables, Vehicles

### visual_script_client.vehicle_mechanics_blocks.SightPointerStateEnum.slotType

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (cls)

**Attributes and Metadata (JSON):**

{
  "owner_class": "visual_script_client.vehicle_mechanics_blocks.SightPointerStateEnum"
}

**Additional Topics:** Equipment and Consumables, Vehicles

### visual_script_client.vehicle_mechanics_blocks.SightPointerStateEnum.vs_aspects

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (cls)

**Attributes and Metadata (JSON):**

{
  "owner_class": "visual_script_client.vehicle_mechanics_blocks.SightPointerStateEnum"
}

**Additional Topics:** Equipment and Consumables, Vehicles

### visual_script_client.vehicle_mechanics_blocks.SightPointerStateEnum.vs_enum

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (cls)

**Attributes and Metadata (JSON):**

{
  "owner_class": "visual_script_client.vehicle_mechanics_blocks.SightPointerStateEnum"
}

**Additional Topics:** Equipment and Consumables, Vehicles

### visual_script_client.vehicle_mechanics_blocks.StationaryReloadEnum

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

**Additional Topics:** Equipment and Consumables, Vehicles

### visual_script_client.vehicle_mechanics_blocks.StationaryReloadEnum.slotType

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (cls)

**Attributes and Metadata (JSON):**

{
  "owner_class": "visual_script_client.vehicle_mechanics_blocks.StationaryReloadEnum"
}

**Additional Topics:** Equipment and Consumables, Vehicles

### visual_script_client.vehicle_mechanics_blocks.StationaryReloadEnum.vs_aspects

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (cls)

**Attributes and Metadata (JSON):**

{
  "owner_class": "visual_script_client.vehicle_mechanics_blocks.StationaryReloadEnum"
}

**Additional Topics:** Equipment and Consumables, Vehicles

### visual_script_client.vehicle_mechanics_blocks.StationaryReloadEnum.vs_enum

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (cls)

**Attributes and Metadata (JSON):**

{
  "owner_class": "visual_script_client.vehicle_mechanics_blocks.StationaryReloadEnum"
}

**Additional Topics:** Equipment and Consumables, Vehicles

### visual_script_client.vehicle_mechanics_blocks.StationaryReloadLockEnum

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

**Additional Topics:** Equipment and Consumables, Vehicles

### visual_script_client.vehicle_mechanics_blocks.StationaryReloadLockEnum.slotType

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (cls)

**Attributes and Metadata (JSON):**

{
  "owner_class": "visual_script_client.vehicle_mechanics_blocks.StationaryReloadLockEnum"
}

**Additional Topics:** Equipment and Consumables, Vehicles

### visual_script_client.vehicle_mechanics_blocks.StationaryReloadLockEnum.vs_aspects

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (cls)

**Attributes and Metadata (JSON):**

{
  "owner_class": "visual_script_client.vehicle_mechanics_blocks.StationaryReloadLockEnum"
}

**Additional Topics:** Equipment and Consumables, Vehicles

### visual_script_client.vehicle_mechanics_blocks.StationaryReloadLockEnum.vs_enum

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (cls)

**Attributes and Metadata (JSON):**

{
  "owner_class": "visual_script_client.vehicle_mechanics_blocks.StationaryReloadLockEnum"
}

**Additional Topics:** Equipment and Consumables, Vehicles

### visual_script_client.vehicle_mechanics_blocks.TARGET_DESIGNATOR_STATE

- Type: class
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "attribute_count": 6, 
  "attribute_names": [
    "ACTIVE", 
    "COOLDOWN", 
    "PRE_BATTLE", 
    "READY"
  ], 
  "bases": []
}

**Additional Topics:** Equipment and Consumables, Vehicles

### visual_script_client.vehicle_mechanics_blocks.TargetDesignatorStateEnum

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

**Additional Topics:** Equipment and Consumables, Vehicles

### visual_script_client.vehicle_mechanics_blocks.TargetDesignatorStateEnum.slotType

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (cls)

**Attributes and Metadata (JSON):**

{
  "owner_class": "visual_script_client.vehicle_mechanics_blocks.TargetDesignatorStateEnum"
}

**Additional Topics:** Equipment and Consumables, Vehicles

### visual_script_client.vehicle_mechanics_blocks.TargetDesignatorStateEnum.vs_aspects

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (cls)

**Attributes and Metadata (JSON):**

{
  "owner_class": "visual_script_client.vehicle_mechanics_blocks.TargetDesignatorStateEnum"
}

**Additional Topics:** Equipment and Consumables, Vehicles

### visual_script_client.vehicle_mechanics_blocks.TargetDesignatorStateEnum.vs_enum

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (cls)

**Attributes and Metadata (JSON):**

{
  "owner_class": "visual_script_client.vehicle_mechanics_blocks.TargetDesignatorStateEnum"
}

**Additional Topics:** Equipment and Consumables, Vehicles

### visual_script_client.vehicle_mechanics_blocks.TemperatureGunEnum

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

**Additional Topics:** Equipment and Consumables, Vehicles

### visual_script_client.vehicle_mechanics_blocks.TemperatureGunEnum.slotType

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (cls)

**Attributes and Metadata (JSON):**

{
  "owner_class": "visual_script_client.vehicle_mechanics_blocks.TemperatureGunEnum"
}

**Additional Topics:** Equipment and Consumables, Vehicles

### visual_script_client.vehicle_mechanics_blocks.TemperatureGunEnum.vs_aspects

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (cls)

**Attributes and Metadata (JSON):**

{
  "owner_class": "visual_script_client.vehicle_mechanics_blocks.TemperatureGunEnum"
}

**Additional Topics:** Equipment and Consumables, Vehicles

### visual_script_client.vehicle_mechanics_blocks.TemperatureGunEnum.vs_enum

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (cls)

**Attributes and Metadata (JSON):**

{
  "owner_class": "visual_script_client.vehicle_mechanics_blocks.TemperatureGunEnum"
}

**Additional Topics:** Equipment and Consumables, Vehicles

### visual_script_client.vehicle_mechanics_blocks.VehicleMechanicEventsBlock

- Type: class
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "attribute_count": 10, 
  "attribute_names": [
    "_EVENTS_NAME", 
    "_VehicleMechanicEventsBlock__subscribe", 
    "_VehicleMechanicEventsBlock__unsubscribe", 
    "_getVehicleMechanicKey", 
    "blockAspects", 
    "captionText"
  ], 
  "bases": [
    "visual_script.block.Block", 
    "visual_script.vehicle_mechanics_blocks.VehicleMechanicsMeta", 
    "events_containers.common.containers.listener.ContainersListener", 
    "gui.battle_control.controllers.vehicles_tracking.tracking_mixins.VehiclesTrackingWatcher", 
    "vehicles.mechanics.mechanic_trackers.tracker_interfaces.IVehicleMechanicsTrackerListenerLogic"
  ]
}

**Additional Topics:** Equipment and Consumables, Events and Handlers, Vehicles

### visual_script_client.vehicle_mechanics_blocks.VehicleMechanicEventsBlock._VehicleMechanicEventsBlock__subscribe

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "visual_script_client.vehicle_mechanics_blocks.VehicleMechanicEventsBlock"
}

**Additional Topics:** Events and Handlers, Equipment and Consumables, Vehicles

### visual_script_client.vehicle_mechanics_blocks.VehicleMechanicEventsBlock._VehicleMechanicEventsBlock__unsubscribe

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "visual_script_client.vehicle_mechanics_blocks.VehicleMechanicEventsBlock"
}

**Additional Topics:** Events and Handlers, Equipment and Consumables, Vehicles

### visual_script_client.vehicle_mechanics_blocks.VehicleMechanicEventsBlock._getVehicleMechanicKey

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (cls, initParams)

**Attributes and Metadata (JSON):**

{
  "owner_class": "visual_script_client.vehicle_mechanics_blocks.VehicleMechanicEventsBlock"
}

**Additional Topics:** Equipment and Consumables, Events and Handlers, Vehicles

### visual_script_client.vehicle_mechanics_blocks.VehicleMechanicEventsBlock.blockAspects

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (cls)

**Attributes and Metadata (JSON):**

{
  "owner_class": "visual_script_client.vehicle_mechanics_blocks.VehicleMechanicEventsBlock"
}

**Additional Topics:** Equipment and Consumables, Events and Handlers, Vehicles

### visual_script_client.vehicle_mechanics_blocks.VehicleMechanicEventsBlock.captionText

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "visual_script_client.vehicle_mechanics_blocks.VehicleMechanicEventsBlock"
}

**Additional Topics:** Equipment and Consumables, Events and Handlers, Localization and Text, Vehicles

### visual_script_client.vehicle_mechanics_blocks.VehicleMechanicKeys

- Type: class
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "attribute_count": 49, 
  "attribute_names": [
    "ACCURACY_STACKS", 
    "AUTORELOADER_SURGE", 
    "AUTO_LOADER_GUN", 
    "AUTO_LOADER_GUN_BOOST", 
    "AUTO_SHOOT_GUN", 
    "AUXILIARY_ROCKET_LAUNCHER", 
    "BATTLE_FURY", 
    "BUSTLE_FEED", 
    "CHARGEABLE_BURST", 
    "CHARGE_SHOT", 
    "COMBAT_THROTTLE", 
    "CONCENTRATION_MODE", 
    "CREST_MOVING", 
    "DAMAGE_MUTABLE", 
    "DUAL_ACCURACY", 
    "DUAL_GUN", 
    "EXTRA_SHOT_CLIP", 
    "HEATING_ZONES_GUN", 
    "HYDRAULIC_CHASSIS", 
    "HYDRAULIC_WHEELED_CHASSIS", 
    "IMPROVED_RAMMING", 
    "LOW_CHARGE_SHOT", 
    "MAGAZINE_GUN", 
    "OVERHEAT_GUN", 
    "OVERHEAT_STACKS", 
    "PILLBOX_SIEGE_MODE", 
    "POWER_MODE", 
    "PROPELLANT_GUN", 
    "RECHARGEABLE_NITRO", 
    "ROCKET_ACCELERATION", 
    "SHELL_CALIBRATION", 
    "SHELL_PARAMS_SWITCHER", 
    "SIEGE_MODE", 
    "SIGHT_POINTER", 
    "STAGED_JET_BOOSTERS", 
    "STANCE_DANCE", 
    "STATIONARY_RELOAD", 
    "STUN", 
    "SUPPORT_WEAPON", 
    "TARGET_DESIGNATOR", 
    "TEMPERATURE_GUN", 
    "TRACK_WITHIN_TRACK", 
    "TURBOSHAFT_ENGINE", 
    "TWIN_GUN", 
    "WHEELED_DASH"
  ], 
  "bases": [
    "__builtin__.object"
  ]
}

**Additional Topics:** Equipment and Consumables, Vehicles

### visual_script_client.vehicle_mechanics_blocks.VehicleMechanicLifeCycleEventsBlock

- Type: class
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "attribute_count": 13, 
  "attribute_names": [
    "_EVENTS_NAME", 
    "_onComponentAvatarReady", 
    "_onComponentDestroyed", 
    "_onComponentParamsCollected", 
    "onComponentAvatarReady", 
    "onComponentDestroyed", 
    "onComponentParamsCollected", 
    "onMechanicComponentCatching", 
    "onMechanicComponentReleasing"
  ], 
  "bases": [
    "visual_script_client.vehicle_mechanics_common.VehicleMechanicEventsBlock", 
    "events_containers.components.life_cycle.interfaces.IComponentLifeCycleListenerLogic"
  ]
}

**Additional Topics:** Equipment and Consumables, Events and Handlers, Vehicles

### visual_script_client.vehicle_mechanics_blocks.VehicleMechanicLifeCycleEventsBlock._onComponentAvatarReady

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, component)

**Attributes and Metadata (JSON):**

{
  "owner_class": "visual_script_client.vehicle_mechanics_blocks.VehicleMechanicLifeCycleEventsBlock"
}

**Additional Topics:** Entities and Components, Equipment and Consumables, Events and Handlers, User Interface

### visual_script_client.vehicle_mechanics_blocks.VehicleMechanicLifeCycleEventsBlock._onComponentDestroyed

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, component)

**Attributes and Metadata (JSON):**

{
  "owner_class": "visual_script_client.vehicle_mechanics_blocks.VehicleMechanicLifeCycleEventsBlock"
}

**Additional Topics:** Damage and Destruction, Entities and Components, Equipment and Consumables, Events and Handlers

### visual_script_client.vehicle_mechanics_blocks.VehicleMechanicLifeCycleEventsBlock._onComponentParamsCollected

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, params)

**Attributes and Metadata (JSON):**

{
  "owner_class": "visual_script_client.vehicle_mechanics_blocks.VehicleMechanicLifeCycleEventsBlock"
}

**Additional Topics:** Entities and Components, Equipment and Consumables, Events and Handlers, User Interface

### visual_script_client.vehicle_mechanics_blocks.VehicleMechanicLifeCycleEventsBlock.onComponentAvatarReady

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, component)

**Attributes and Metadata (JSON):**

{
  "owner_class": "visual_script_client.vehicle_mechanics_blocks.VehicleMechanicLifeCycleEventsBlock"
}

**Additional Topics:** Entities and Components, Equipment and Consumables, Events and Handlers, User Interface

### visual_script_client.vehicle_mechanics_blocks.VehicleMechanicLifeCycleEventsBlock.onComponentDestroyed

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, component)

**Attributes and Metadata (JSON):**

{
  "owner_class": "visual_script_client.vehicle_mechanics_blocks.VehicleMechanicLifeCycleEventsBlock"
}

**Additional Topics:** Damage and Destruction, Entities and Components, Equipment and Consumables, Events and Handlers

### visual_script_client.vehicle_mechanics_blocks.VehicleMechanicLifeCycleEventsBlock.onComponentParamsCollected

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, params)

**Attributes and Metadata (JSON):**

{
  "owner_class": "visual_script_client.vehicle_mechanics_blocks.VehicleMechanicLifeCycleEventsBlock"
}

**Additional Topics:** Entities and Components, Equipment and Consumables, Events and Handlers, User Interface

### visual_script_client.vehicle_mechanics_blocks.VehicleMechanicLifeCycleEventsBlock.onMechanicComponentCatching

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, component)

**Attributes and Metadata (JSON):**

{
  "owner_class": "visual_script_client.vehicle_mechanics_blocks.VehicleMechanicLifeCycleEventsBlock"
}

**Additional Topics:** Entities and Components, Equipment and Consumables, Events and Handlers, User Interface

### visual_script_client.vehicle_mechanics_blocks.VehicleMechanicLifeCycleEventsBlock.onMechanicComponentReleasing

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, component)

**Attributes and Metadata (JSON):**

{
  "owner_class": "visual_script_client.vehicle_mechanics_blocks.VehicleMechanicLifeCycleEventsBlock"
}

**Additional Topics:** Entities and Components, Equipment and Consumables, Events and Handlers, User Interface

### visual_script_client.vehicle_mechanics_blocks.VehicleMechanicStateEventsBlock

- Type: class
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "attribute_count": 13, 
  "attribute_names": [
    "_EVENTS_NAME", 
    "_onStateObservation", 
    "_onStatePrepared", 
    "_onStateTransition", 
    "onMechanicComponentCatching", 
    "onMechanicComponentReleasing", 
    "onStateObservation", 
    "onStatePrepared", 
    "onStateTransition"
  ], 
  "bases": [
    "visual_script_client.vehicle_mechanics_common.VehicleMechanicEventsBlock", 
    "vehicles.mechanics.mechanic_states.mechanic_interfaces.IMechanicStatesListenerLogic"
  ]
}

**Additional Topics:** Equipment and Consumables, Events and Handlers, Vehicles

### visual_script_client.vehicle_mechanics_blocks.VehicleMechanicStateEventsBlock._onStateObservation

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, state)

**Attributes and Metadata (JSON):**

{
  "owner_class": "visual_script_client.vehicle_mechanics_blocks.VehicleMechanicStateEventsBlock"
}

**Additional Topics:** Detection and Visibility, Equipment and Consumables, Events and Handlers, Vehicles

### visual_script_client.vehicle_mechanics_blocks.VehicleMechanicStateEventsBlock._onStatePrepared

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, state)

**Attributes and Metadata (JSON):**

{
  "owner_class": "visual_script_client.vehicle_mechanics_blocks.VehicleMechanicStateEventsBlock"
}

**Additional Topics:** Equipment and Consumables, Events and Handlers, Vehicles

### visual_script_client.vehicle_mechanics_blocks.VehicleMechanicStateEventsBlock._onStateTransition

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, prevState, newState)

**Attributes and Metadata (JSON):**

{
  "owner_class": "visual_script_client.vehicle_mechanics_blocks.VehicleMechanicStateEventsBlock"
}

**Additional Topics:** Equipment and Consumables, Events and Handlers, Vehicles

### visual_script_client.vehicle_mechanics_blocks.VehicleMechanicStateEventsBlock.onMechanicComponentCatching

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, component)

**Attributes and Metadata (JSON):**

{
  "owner_class": "visual_script_client.vehicle_mechanics_blocks.VehicleMechanicStateEventsBlock"
}

**Additional Topics:** Entities and Components, Equipment and Consumables, Events and Handlers, User Interface

### visual_script_client.vehicle_mechanics_blocks.VehicleMechanicStateEventsBlock.onMechanicComponentReleasing

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, component)

**Attributes and Metadata (JSON):**

{
  "owner_class": "visual_script_client.vehicle_mechanics_blocks.VehicleMechanicStateEventsBlock"
}

**Additional Topics:** Entities and Components, Equipment and Consumables, Events and Handlers, User Interface

### visual_script_client.vehicle_mechanics_blocks.VehicleMechanicStateEventsBlock.onStateObservation

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, state)

**Attributes and Metadata (JSON):**

{
  "owner_class": "visual_script_client.vehicle_mechanics_blocks.VehicleMechanicStateEventsBlock"
}

**Additional Topics:** Detection and Visibility, Equipment and Consumables, Events and Handlers, Vehicles

### visual_script_client.vehicle_mechanics_blocks.VehicleMechanicStateEventsBlock.onStatePrepared

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, state)

**Attributes and Metadata (JSON):**

{
  "owner_class": "visual_script_client.vehicle_mechanics_blocks.VehicleMechanicStateEventsBlock"
}

**Additional Topics:** Equipment and Consumables, Events and Handlers, Vehicles

### visual_script_client.vehicle_mechanics_blocks.VehicleMechanicStateEventsBlock.onStateTransition

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, prevState, newState)

**Attributes and Metadata (JSON):**

{
  "owner_class": "visual_script_client.vehicle_mechanics_blocks.VehicleMechanicStateEventsBlock"
}

**Additional Topics:** Equipment and Consumables, Events and Handlers, Vehicles

### visual_script_client.vehicle_mechanics_blocks.VehicleMechanicsMeta

- Type: class
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "attribute_count": 3, 
  "attribute_names": [
    "blockCategory"
  ], 
  "bases": [
    "visual_script.vehicle_blocks.VehicleMeta"
  ]
}

**Additional Topics:** Equipment and Consumables, Vehicles

### visual_script_client.vehicle_mechanics_blocks.VehicleMechanicsMeta.blockCategory

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (cls)

**Attributes and Metadata (JSON):**

{
  "owner_class": "visual_script_client.vehicle_mechanics_blocks.VehicleMechanicsMeta"
}

**Additional Topics:** Equipment and Consumables, Vehicles

### visual_script_client.vehicle_mechanics_blocks.VehicleSelectableMechanicEventsBlock

- Type: class
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "attribute_count": 6, 
  "attribute_names": [
    "_getInitParamMechanics", 
    "_getVehicleMechanicKey", 
    "initParams"
  ], 
  "bases": [
    "visual_script_client.vehicle_mechanics_common.VehicleMechanicEventsBlock"
  ]
}

**Additional Topics:** Equipment and Consumables, Events and Handlers, Vehicles

### visual_script_client.vehicle_mechanics_blocks.VehicleSelectableMechanicEventsBlock._getInitParamMechanics

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (cls)

**Attributes and Metadata (JSON):**

{
  "owner_class": "visual_script_client.vehicle_mechanics_blocks.VehicleSelectableMechanicEventsBlock"
}

**Additional Topics:** Equipment and Consumables, Events and Handlers, Vehicles

### visual_script_client.vehicle_mechanics_blocks.VehicleSelectableMechanicEventsBlock._getVehicleMechanicKey

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (cls, initParams)

**Attributes and Metadata (JSON):**

{
  "owner_class": "visual_script_client.vehicle_mechanics_blocks.VehicleSelectableMechanicEventsBlock"
}

**Additional Topics:** Equipment and Consumables, Events and Handlers, Vehicles

### visual_script_client.vehicle_mechanics_blocks.VehicleSelectableMechanicEventsBlock.initParams

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (cls)

**Attributes and Metadata (JSON):**

{
  "owner_class": "visual_script_client.vehicle_mechanics_blocks.VehicleSelectableMechanicEventsBlock"
}

**Additional Topics:** Equipment and Consumables, Events and Handlers, Vehicles

### visual_script_client.vehicle_mechanics_blocks.VehicleSiegeStateEnum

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

**Additional Topics:** Equipment and Consumables, Vehicles

### visual_script_client.vehicle_mechanics_blocks.VehicleSiegeStateEnum.slotType

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (cls)

**Attributes and Metadata (JSON):**

{
  "owner_class": "visual_script_client.vehicle_mechanics_blocks.VehicleSiegeStateEnum"
}

**Additional Topics:** Equipment and Consumables, Vehicles

### visual_script_client.vehicle_mechanics_blocks.VehicleSiegeStateEnum.vs_aspects

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (cls)

**Attributes and Metadata (JSON):**

{
  "owner_class": "visual_script_client.vehicle_mechanics_blocks.VehicleSiegeStateEnum"
}

**Additional Topics:** Equipment and Consumables, Vehicles

### visual_script_client.vehicle_mechanics_blocks.VehicleSiegeStateEnum.vs_enum

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (cls)

**Attributes and Metadata (JSON):**

{
  "owner_class": "visual_script_client.vehicle_mechanics_blocks.VehicleSiegeStateEnum"
}

**Additional Topics:** Equipment and Consumables, Vehicles

### visual_script_client.vehicle_mechanics_blocks.WheeledDashDirectionEnum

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

**Additional Topics:** Equipment and Consumables, Vehicles

### visual_script_client.vehicle_mechanics_blocks.WheeledDashDirectionEnum.slotType

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (cls)

**Attributes and Metadata (JSON):**

{
  "owner_class": "visual_script_client.vehicle_mechanics_blocks.WheeledDashDirectionEnum"
}

**Additional Topics:** Equipment and Consumables, Vehicles

### visual_script_client.vehicle_mechanics_blocks.WheeledDashDirectionEnum.vs_aspects

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (cls)

**Attributes and Metadata (JSON):**

{
  "owner_class": "visual_script_client.vehicle_mechanics_blocks.WheeledDashDirectionEnum"
}

**Additional Topics:** Equipment and Consumables, Vehicles

### visual_script_client.vehicle_mechanics_blocks.WheeledDashDirectionEnum.vs_enum

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (cls)

**Attributes and Metadata (JSON):**

{
  "owner_class": "visual_script_client.vehicle_mechanics_blocks.WheeledDashDirectionEnum"
}

**Additional Topics:** Equipment and Consumables, Vehicles

### visual_script_client.vehicle_mechanics_blocks._logger

- Type: runtime_instance
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "attribute_count": 8, 
  "attribute_names": [
    {
      "name": "disabled", 
      "type": "__builtin__.int"
    }, 
    {
      "name": "manager", 
      "type": "logging.Manager"
    }, 
    {
      "name": "propagate", 
      "type": "__builtin__.int"
    }, 
    {
      "name": "name", 
      "type": "__builtin__.str"
    }, 
    {
      "name": "filters", 
      "type": "__builtin__.list"
    }, 
    {
      "name": "handlers", 
      "type": "__builtin__.list"
    }, 
    {
      "name": "parent", 
      "type": "logging.RootLogger"
    }, 
    {
      "name": "level", 
      "type": "__builtin__.int"
    }
  ], 
  "class": "BWLogging.BWLogger"
}

**Additional Topics:** Equipment and Consumables, Logging and Diagnostics, Vehicles

### visual_script_client.vehicle_mechanics_blocks.dependencyImporter

- Type: function
- Evidence Levels: CONFIRMED
- Signature: (*modules)

**Attributes and Metadata (JSON):**

{
  "callable": true
}

**Additional Topics:** Equipment and Consumables, Vehicles

### visual_script_client.vehicle_mechanics_blocks.eventHandler

- Type: function
- Evidence Levels: CONFIRMED
- Signature: (func)

**Attributes and Metadata (JSON):**

{
  "callable": true
}

**Additional Topics:** Events and Handlers, Equipment and Consumables, Vehicles

## Relationships

- visual_script_client.vehicle_mechanics_blocks.OnStagedJetBoostersState - **INHERITS** -> visual_script_client.vehicle_mechanics_common.VehicleMechanicStateEventsBlock (Runtime class __bases__)
- visual_script_client.vehicle_mechanics_blocks.OnStagedJetBoostersState - **DECLARES_METHOD** -> visual_script_client.vehicle_mechanics_blocks.OnStagedJetBoostersState._onStatePrepared (Runtime class dictionary)
- visual_script_client.vehicle_mechanics_blocks.OnStagedJetBoostersState - **DECLARES_METHOD** -> visual_script_client.vehicle_mechanics_blocks.OnStagedJetBoostersState._getVehicleMechanicKey (Runtime class dictionary)
- visual_script_client.vehicle_mechanics_blocks.OnStagedJetBoostersState - **DECLARES_METHOD** -> visual_script_client.vehicle_mechanics_blocks.OnStagedJetBoostersState._OnStagedJetBoostersState__forwardStateToVSE (Runtime class dictionary)
- visual_script_client.vehicle_mechanics_blocks.OnStagedJetBoostersState - **DECLARES_METHOD** -> visual_script_client.vehicle_mechanics_blocks.OnStagedJetBoostersState._onStateObservation (Runtime class dictionary)
- visual_script_client.vehicle_mechanics_blocks.OnStagedJetBoostersState - **DECLARES_METHOD** -> visual_script_client.vehicle_mechanics_blocks.OnStagedJetBoostersState._onStateTransition (Runtime class dictionary)
- visual_script_client.vehicle_mechanics_blocks.IMechanicCommandsListenerLogic - **INHERITS** -> __builtin__.object (Runtime class __bases__)
- visual_script_client.vehicle_mechanics_blocks.IMechanicCommandsListenerLogic - **DECLARES_METHOD** -> visual_script_client.vehicle_mechanics_blocks.IMechanicCommandsListenerLogic.onMechanicCommand (Runtime class dictionary)
- visual_script_client.vehicle_mechanics_blocks.OnAccuracyStacksState - **INHERITS** -> visual_script_client.vehicle_mechanics_common.VehicleMechanicStateEventsBlock (Runtime class __bases__)
- visual_script_client.vehicle_mechanics_blocks.OnAccuracyStacksState - **DECLARES_METHOD** -> visual_script_client.vehicle_mechanics_blocks.OnAccuracyStacksState._onStatePrepared (Runtime class dictionary)
- visual_script_client.vehicle_mechanics_blocks.OnAccuracyStacksState - **DECLARES_METHOD** -> visual_script_client.vehicle_mechanics_blocks.OnAccuracyStacksState._onStateObservation (Runtime class dictionary)
- visual_script_client.vehicle_mechanics_blocks.OnAccuracyStacksState - **DECLARES_METHOD** -> visual_script_client.vehicle_mechanics_blocks.OnAccuracyStacksState._getVehicleMechanicKey (Runtime class dictionary)
- visual_script_client.vehicle_mechanics_blocks.OnAccuracyStacksState - **DECLARES_METHOD** -> visual_script_client.vehicle_mechanics_blocks.OnAccuracyStacksState._onStateTransition (Runtime class dictionary)
- visual_script_client.vehicle_mechanics_blocks.OnOverheatGunState - **INHERITS** -> visual_script_client.vehicle_mechanics_common.VehicleMechanicStateEventsBlock (Runtime class __bases__)
- visual_script_client.vehicle_mechanics_blocks.OnOverheatGunState - **DECLARES_METHOD** -> visual_script_client.vehicle_mechanics_blocks.OnOverheatGunState._onStatePrepared (Runtime class dictionary)
- visual_script_client.vehicle_mechanics_blocks.OnOverheatGunState - **DECLARES_METHOD** -> visual_script_client.vehicle_mechanics_blocks.OnOverheatGunState._getVehicleMechanicKey (Runtime class dictionary)
- visual_script_client.vehicle_mechanics_blocks.OnOverheatGunState - **DECLARES_METHOD** -> visual_script_client.vehicle_mechanics_blocks.OnOverheatGunState._onStateTransition (Runtime class dictionary)
- visual_script_client.vehicle_mechanics_blocks.OnPropellantGunState - **INHERITS** -> visual_script_client.vehicle_mechanics_common.VehicleMechanicStateEventsBlock (Runtime class __bases__)
- visual_script_client.vehicle_mechanics_blocks.OnPropellantGunState - **DECLARES_METHOD** -> visual_script_client.vehicle_mechanics_blocks.OnPropellantGunState._onStatePrepared (Runtime class dictionary)
- visual_script_client.vehicle_mechanics_blocks.OnPropellantGunState - **DECLARES_METHOD** -> visual_script_client.vehicle_mechanics_blocks.OnPropellantGunState._onStateObservation (Runtime class dictionary)
- visual_script_client.vehicle_mechanics_blocks.OnPropellantGunState - **DECLARES_METHOD** -> visual_script_client.vehicle_mechanics_blocks.OnPropellantGunState.onStateObservation (Runtime class dictionary)
- visual_script_client.vehicle_mechanics_blocks.OnPropellantGunState - **DECLARES_METHOD** -> visual_script_client.vehicle_mechanics_blocks.OnPropellantGunState._getVehicleMechanicKey (Runtime class dictionary)
- visual_script_client.vehicle_mechanics_blocks.OnPropellantGunState - **DECLARES_METHOD** -> visual_script_client.vehicle_mechanics_blocks.OnPropellantGunState._onStateTransition (Runtime class dictionary)
- visual_script_client.vehicle_mechanics_blocks.StationaryReloadLockEnum - **INHERITS** -> visual_script.type.VScriptEnum (Runtime class __bases__)
- visual_script_client.vehicle_mechanics_blocks.StationaryReloadLockEnum - **DECLARES_METHOD** -> visual_script_client.vehicle_mechanics_blocks.StationaryReloadLockEnum.slotType (Runtime class dictionary)
- visual_script_client.vehicle_mechanics_blocks.StationaryReloadLockEnum - **DECLARES_METHOD** -> visual_script_client.vehicle_mechanics_blocks.StationaryReloadLockEnum.vs_enum (Runtime class dictionary)
- visual_script_client.vehicle_mechanics_blocks.StationaryReloadLockEnum - **DECLARES_METHOD** -> visual_script_client.vehicle_mechanics_blocks.StationaryReloadLockEnum.vs_aspects (Runtime class dictionary)
- visual_script_client.vehicle_mechanics_blocks.OnBustleFeedState - **INHERITS** -> visual_script_client.vehicle_mechanics_common.VehicleMechanicStateEventsBlock (Runtime class __bases__)
- visual_script_client.vehicle_mechanics_blocks.OnBustleFeedState - **DECLARES_METHOD** -> visual_script_client.vehicle_mechanics_blocks.OnBustleFeedState._onStatePrepared (Runtime class dictionary)
- visual_script_client.vehicle_mechanics_blocks.OnBustleFeedState - **DECLARES_METHOD** -> visual_script_client.vehicle_mechanics_blocks.OnBustleFeedState._onStateObservation (Runtime class dictionary)
- visual_script_client.vehicle_mechanics_blocks.OnBustleFeedState - **DECLARES_METHOD** -> visual_script_client.vehicle_mechanics_blocks.OnBustleFeedState._getVehicleMechanicKey (Runtime class dictionary)
- visual_script_client.vehicle_mechanics_blocks.OnBustleFeedState - **DECLARES_METHOD** -> visual_script_client.vehicle_mechanics_blocks.OnBustleFeedState._OnBustleFeedState__forwardStateToVSE (Runtime class dictionary)
- visual_script_client.vehicle_mechanics_blocks.OnBustleFeedState - **DECLARES_METHOD** -> visual_script_client.vehicle_mechanics_blocks.OnBustleFeedState._onStateTransition (Runtime class dictionary)
- visual_script_client.vehicle_mechanics_blocks.OnTemperatureGunState - **INHERITS** -> visual_script_client.vehicle_mechanics_common.VehicleMechanicStateEventsBlock (Runtime class __bases__)
- visual_script_client.vehicle_mechanics_blocks.OnTemperatureGunState - **DECLARES_METHOD** -> visual_script_client.vehicle_mechanics_blocks.OnTemperatureGunState._onStatePrepared (Runtime class dictionary)
- visual_script_client.vehicle_mechanics_blocks.OnTemperatureGunState - **DECLARES_METHOD** -> visual_script_client.vehicle_mechanics_blocks.OnTemperatureGunState._getVehicleMechanicKey (Runtime class dictionary)
- visual_script_client.vehicle_mechanics_blocks.OnTemperatureGunState - **DECLARES_METHOD** -> visual_script_client.vehicle_mechanics_blocks.OnTemperatureGunState._onStateTransition (Runtime class dictionary)
- visual_script_client.vehicle_mechanics_blocks.OnAutoreloaderSurgeState - **INHERITS** -> visual_script_client.vehicle_mechanics_common.VehicleMechanicStateEventsBlock (Runtime class __bases__)
- visual_script_client.vehicle_mechanics_blocks.OnAutoreloaderSurgeState - **DECLARES_METHOD** -> visual_script_client.vehicle_mechanics_blocks.OnAutoreloaderSurgeState._onStateObservation (Runtime class dictionary)
- visual_script_client.vehicle_mechanics_blocks.OnAutoreloaderSurgeState - **DECLARES_METHOD** -> visual_script_client.vehicle_mechanics_blocks.OnAutoreloaderSurgeState._OnAutoreloaderSurgeState__forwardStateToVSE (Runtime class dictionary)
- visual_script_client.vehicle_mechanics_blocks.OnAutoreloaderSurgeState - **DECLARES_METHOD** -> visual_script_client.vehicle_mechanics_blocks.OnAutoreloaderSurgeState._onStatePrepared (Runtime class dictionary)
- visual_script_client.vehicle_mechanics_blocks.OnAutoreloaderSurgeState - **DECLARES_METHOD** -> visual_script_client.vehicle_mechanics_blocks.OnAutoreloaderSurgeState.onMechanicComponentCatching (Runtime class dictionary)
- visual_script_client.vehicle_mechanics_blocks.OnAutoreloaderSurgeState - **DECLARES_METHOD** -> visual_script_client.vehicle_mechanics_blocks.OnAutoreloaderSurgeState._getVehicleMechanicKey (Runtime class dictionary)
- visual_script_client.vehicle_mechanics_blocks.OnAutoreloaderSurgeState - **DECLARES_METHOD** -> visual_script_client.vehicle_mechanics_blocks.OnAutoreloaderSurgeState._onStateTransition (Runtime class dictionary)
- visual_script_client.vehicle_mechanics_blocks.HeatingZonesGunEnum - **INHERITS** -> visual_script.type.VScriptEnum (Runtime class __bases__)
- visual_script_client.vehicle_mechanics_blocks.HeatingZonesGunEnum - **DECLARES_METHOD** -> visual_script_client.vehicle_mechanics_blocks.HeatingZonesGunEnum.slotType (Runtime class dictionary)
- visual_script_client.vehicle_mechanics_blocks.HeatingZonesGunEnum - **DECLARES_METHOD** -> visual_script_client.vehicle_mechanics_blocks.HeatingZonesGunEnum.vs_enum (Runtime class dictionary)
- visual_script_client.vehicle_mechanics_blocks.HeatingZonesGunEnum - **DECLARES_METHOD** -> visual_script_client.vehicle_mechanics_blocks.HeatingZonesGunEnum.vs_aspects (Runtime class dictionary)
- visual_script_client.vehicle_mechanics_blocks.OnSightPointerState - **INHERITS** -> visual_script_client.vehicle_mechanics_common.VehicleMechanicStateEventsBlock (Runtime class __bases__)
- visual_script_client.vehicle_mechanics_blocks.OnSightPointerState - **DECLARES_METHOD** -> visual_script_client.vehicle_mechanics_blocks.OnSightPointerState._onStatePrepared (Runtime class dictionary)
- visual_script_client.vehicle_mechanics_blocks.OnSightPointerState - **DECLARES_METHOD** -> visual_script_client.vehicle_mechanics_blocks.OnSightPointerState._OnSightPointerState__forwardStateToVSE (Runtime class dictionary)
- visual_script_client.vehicle_mechanics_blocks.OnSightPointerState - **DECLARES_METHOD** -> visual_script_client.vehicle_mechanics_blocks.OnSightPointerState._onStateObservation (Runtime class dictionary)
- visual_script_client.vehicle_mechanics_blocks.OnSightPointerState - **DECLARES_METHOD** -> visual_script_client.vehicle_mechanics_blocks.OnSightPointerState._getVehicleMechanicKey (Runtime class dictionary)
- visual_script_client.vehicle_mechanics_blocks.OnSightPointerState - **DECLARES_METHOD** -> visual_script_client.vehicle_mechanics_blocks.OnSightPointerState._onStateTransition (Runtime class dictionary)
- visual_script_client.vehicle_mechanics_blocks.OnChargeShotState - **INHERITS** -> visual_script_client.vehicle_mechanics_common.VehicleMechanicStateEventsBlock (Runtime class __bases__)
- visual_script_client.vehicle_mechanics_blocks.OnChargeShotState - **DECLARES_METHOD** -> visual_script_client.vehicle_mechanics_blocks.OnChargeShotState._onStatePrepared (Runtime class dictionary)
- visual_script_client.vehicle_mechanics_blocks.OnChargeShotState - **DECLARES_METHOD** -> visual_script_client.vehicle_mechanics_blocks.OnChargeShotState._onStateObservation (Runtime class dictionary)
- visual_script_client.vehicle_mechanics_blocks.OnChargeShotState - **DECLARES_METHOD** -> visual_script_client.vehicle_mechanics_blocks.OnChargeShotState._OnChargeShotState__updateStateParams (Runtime class dictionary)
- visual_script_client.vehicle_mechanics_blocks.OnChargeShotState - **DECLARES_METHOD** -> visual_script_client.vehicle_mechanics_blocks.OnChargeShotState._getVehicleMechanicKey (Runtime class dictionary)
- visual_script_client.vehicle_mechanics_blocks.OnChargeShotState - **DECLARES_METHOD** -> visual_script_client.vehicle_mechanics_blocks.OnChargeShotState._onStateTransition (Runtime class dictionary)
- visual_script_client.vehicle_mechanics_blocks.OnAuxiliaryRocketLauncherState - **INHERITS** -> visual_script_client.vehicle_mechanics_common.VehicleMechanicStateEventsBlock (Runtime class __bases__)
- visual_script_client.vehicle_mechanics_blocks.OnAuxiliaryRocketLauncherState - **DECLARES_METHOD** -> visual_script_client.vehicle_mechanics_blocks.OnAuxiliaryRocketLauncherState._onStatePrepared (Runtime class dictionary)
- visual_script_client.vehicle_mechanics_blocks.OnAuxiliaryRocketLauncherState - **DECLARES_METHOD** -> visual_script_client.vehicle_mechanics_blocks.OnAuxiliaryRocketLauncherState._getVehicleMechanicKey (Runtime class dictionary)
- visual_script_client.vehicle_mechanics_blocks.OnAuxiliaryRocketLauncherState - **DECLARES_METHOD** -> visual_script_client.vehicle_mechanics_blocks.OnAuxiliaryRocketLauncherState._onStateObservation (Runtime class dictionary)
- visual_script_client.vehicle_mechanics_blocks.OnAuxiliaryRocketLauncherState - **DECLARES_METHOD** -> visual_script_client.vehicle_mechanics_blocks.OnAuxiliaryRocketLauncherState._onStateTransition (Runtime class dictionary)
- visual_script_client.vehicle_mechanics_blocks.OnAuxiliaryRocketLauncherState - **DECLARES_METHOD** -> visual_script_client.vehicle_mechanics_blocks.OnAuxiliaryRocketLauncherState._OnAuxiliaryRocketLauncherState__forwardStateToVSE (Runtime class dictionary)
- visual_script_client.vehicle_mechanics_blocks.ASPECT - **INHERITS** -> __builtin__.object (Runtime class __bases__)
- visual_script_client.vehicle_mechanics_blocks.GetTemperatureTimeLeft - **INHERITS** -> visual_script.block.Block (Runtime class __bases__)
- visual_script_client.vehicle_mechanics_blocks.GetTemperatureTimeLeft - **INHERITS** -> visual_script.vehicle_mechanics_blocks.VehicleMechanicsMeta (Runtime class __bases__)
- visual_script_client.vehicle_mechanics_blocks.GetTemperatureTimeLeft - **DECLARES_METHOD** -> visual_script_client.vehicle_mechanics_blocks.GetTemperatureTimeLeft._execute (Runtime class dictionary)
- visual_script_client.vehicle_mechanics_blocks.GetTemperatureTimeLeft - **DECLARES_METHOD** -> visual_script_client.vehicle_mechanics_blocks.GetTemperatureTimeLeft.blockAspects (Runtime class dictionary)
- visual_script_client.vehicle_mechanics_blocks.OnWheeledDashState - **INHERITS** -> visual_script_client.vehicle_mechanics_common.VehicleMechanicStateEventsBlock (Runtime class __bases__)
- visual_script_client.vehicle_mechanics_blocks.OnWheeledDashState - **DECLARES_METHOD** -> visual_script_client.vehicle_mechanics_blocks.OnWheeledDashState._onStatePrepared (Runtime class dictionary)
- visual_script_client.vehicle_mechanics_blocks.OnWheeledDashState - **DECLARES_METHOD** -> visual_script_client.vehicle_mechanics_blocks.OnWheeledDashState._getVehicleMechanicKey (Runtime class dictionary)
- visual_script_client.vehicle_mechanics_blocks.OnWheeledDashState - **DECLARES_METHOD** -> visual_script_client.vehicle_mechanics_blocks.OnWheeledDashState._onStateObservation (Runtime class dictionary)
- visual_script_client.vehicle_mechanics_blocks.OnWheeledDashState - **DECLARES_METHOD** -> visual_script_client.vehicle_mechanics_blocks.OnWheeledDashState._onStateTransition (Runtime class dictionary)
- visual_script_client.vehicle_mechanics_blocks.OnWheeledDashState - **DECLARES_METHOD** -> visual_script_client.vehicle_mechanics_blocks.OnWheeledDashState._OnWheeledDashState__forwardStateToVSE (Runtime class dictionary)
- visual_script_client.vehicle_mechanics_blocks.OnRechargeableNitroState - **INHERITS** -> visual_script_client.vehicle_mechanics_common.VehicleMechanicStateEventsBlock (Runtime class __bases__)
- visual_script_client.vehicle_mechanics_blocks.OnRechargeableNitroState - **DECLARES_METHOD** -> visual_script_client.vehicle_mechanics_blocks.OnRechargeableNitroState._onStatePrepared (Runtime class dictionary)
- visual_script_client.vehicle_mechanics_blocks.OnRechargeableNitroState - **DECLARES_METHOD** -> visual_script_client.vehicle_mechanics_blocks.OnRechargeableNitroState._getVehicleMechanicKey (Runtime class dictionary)
- visual_script_client.vehicle_mechanics_blocks.OnRechargeableNitroState - **DECLARES_METHOD** -> visual_script_client.vehicle_mechanics_blocks.OnRechargeableNitroState._OnRechargeableNitroState__forwardStateToVSE (Runtime class dictionary)
- visual_script_client.vehicle_mechanics_blocks.OnRechargeableNitroState - **DECLARES_METHOD** -> visual_script_client.vehicle_mechanics_blocks.OnRechargeableNitroState._onStateObservation (Runtime class dictionary)
- visual_script_client.vehicle_mechanics_blocks.OnRechargeableNitroState - **DECLARES_METHOD** -> visual_script_client.vehicle_mechanics_blocks.OnRechargeableNitroState._onStateTransition (Runtime class dictionary)
- visual_script_client.vehicle_mechanics_blocks.BustleFeedStateEnum - **INHERITS** -> visual_script.type.VScriptEnum (Runtime class __bases__)
- visual_script_client.vehicle_mechanics_blocks.BustleFeedStateEnum - **DECLARES_METHOD** -> visual_script_client.vehicle_mechanics_blocks.BustleFeedStateEnum.slotType (Runtime class dictionary)
- visual_script_client.vehicle_mechanics_blocks.BustleFeedStateEnum - **DECLARES_METHOD** -> visual_script_client.vehicle_mechanics_blocks.BustleFeedStateEnum.vs_enum (Runtime class dictionary)
- visual_script_client.vehicle_mechanics_blocks.BustleFeedStateEnum - **DECLARES_METHOD** -> visual_script_client.vehicle_mechanics_blocks.BustleFeedStateEnum.vs_aspects (Runtime class dictionary)
- visual_script_client.vehicle_mechanics_blocks.OverheatGainStateEnum - **INHERITS** -> visual_script.type.VScriptEnum (Runtime class __bases__)
- visual_script_client.vehicle_mechanics_blocks.OverheatGainStateEnum - **DECLARES_METHOD** -> visual_script_client.vehicle_mechanics_blocks.OverheatGainStateEnum.slotType (Runtime class dictionary)
- visual_script_client.vehicle_mechanics_blocks.OverheatGainStateEnum - **DECLARES_METHOD** -> visual_script_client.vehicle_mechanics_blocks.OverheatGainStateEnum.vs_enum (Runtime class dictionary)
- visual_script_client.vehicle_mechanics_blocks.OverheatGainStateEnum - **DECLARES_METHOD** -> visual_script_client.vehicle_mechanics_blocks.OverheatGainStateEnum.vs_aspects (Runtime class dictionary)
- visual_script_client.vehicle_mechanics_blocks.OnHeatingZonesGunState - **INHERITS** -> visual_script_client.vehicle_mechanics_common.VehicleMechanicStateEventsBlock (Runtime class __bases__)
- visual_script_client.vehicle_mechanics_blocks.OnHeatingZonesGunState - **DECLARES_METHOD** -> visual_script_client.vehicle_mechanics_blocks.OnHeatingZonesGunState._onStatePrepared (Runtime class dictionary)
- visual_script_client.vehicle_mechanics_blocks.OnHeatingZonesGunState - **DECLARES_METHOD** -> visual_script_client.vehicle_mechanics_blocks.OnHeatingZonesGunState._getVehicleMechanicKey (Runtime class dictionary)
- visual_script_client.vehicle_mechanics_blocks.OnHeatingZonesGunState - **DECLARES_METHOD** -> visual_script_client.vehicle_mechanics_blocks.OnHeatingZonesGunState._onStateTransition (Runtime class dictionary)
- visual_script_client.vehicle_mechanics_blocks.PhasedMechanicStateEnum - **INHERITS** -> visual_script.type.VScriptEnum (Runtime class __bases__)
- visual_script_client.vehicle_mechanics_blocks.PhasedMechanicStateEnum - **DECLARES_METHOD** -> visual_script_client.vehicle_mechanics_blocks.PhasedMechanicStateEnum.slotType (Runtime class dictionary)
- visual_script_client.vehicle_mechanics_blocks.PhasedMechanicStateEnum - **DECLARES_METHOD** -> visual_script_client.vehicle_mechanics_blocks.PhasedMechanicStateEnum.vs_enum (Runtime class dictionary)
- visual_script_client.vehicle_mechanics_blocks.PhasedMechanicStateEnum - **DECLARES_METHOD** -> visual_script_client.vehicle_mechanics_blocks.PhasedMechanicStateEnum.vs_aspects (Runtime class dictionary)
- visual_script_client.vehicle_mechanics_blocks.AcceleratorStatusEnum - **INHERITS** -> visual_script.type.VScriptEnum (Runtime class __bases__)
- visual_script_client.vehicle_mechanics_blocks.AcceleratorStatusEnum - **DECLARES_METHOD** -> visual_script_client.vehicle_mechanics_blocks.AcceleratorStatusEnum.slotType (Runtime class dictionary)
- visual_script_client.vehicle_mechanics_blocks.AcceleratorStatusEnum - **DECLARES_METHOD** -> visual_script_client.vehicle_mechanics_blocks.AcceleratorStatusEnum.vs_enum (Runtime class dictionary)
- visual_script_client.vehicle_mechanics_blocks.AcceleratorStatusEnum - **DECLARES_METHOD** -> visual_script_client.vehicle_mechanics_blocks.AcceleratorStatusEnum.vs_aspects (Runtime class dictionary)
- visual_script_client.vehicle_mechanics_blocks.VehicleMechanicsMeta - **INHERITS** -> visual_script.vehicle_blocks.VehicleMeta (Runtime class __bases__)
- visual_script_client.vehicle_mechanics_blocks.VehicleMechanicsMeta - **DECLARES_METHOD** -> visual_script_client.vehicle_mechanics_blocks.VehicleMechanicsMeta.blockCategory (Runtime class dictionary)
- visual_script_client.vehicle_mechanics_blocks.AUTORELOADER_SURGE_RESTRICTION - **INHERITS** -> enum.IntEnum (Runtime class __bases__)
- visual_script_client.vehicle_mechanics_blocks.AUTORELOADER_SURGE_RESTRICTION - **DECLARES_METHOD** -> visual_script_client.vehicle_mechanics_blocks.AUTORELOADER_SURGE_RESTRICTION._member_type_ (Runtime class dictionary)
- visual_script_client.vehicle_mechanics_blocks.AUTORELOADER_SURGE_RESTRICTION - **DECLARES_METHOD** -> visual_script_client.vehicle_mechanics_blocks.AUTORELOADER_SURGE_RESTRICTION.getTopPriorityRestriction (Runtime class dictionary)
- visual_script_client.vehicle_mechanics_blocks.OnVehicleMechanicCommand - **INHERITS** -> visual_script_client.vehicle_mechanics_common.VehicleSelectableMechanicEventsBlock (Runtime class __bases__)
- visual_script_client.vehicle_mechanics_blocks.OnVehicleMechanicCommand - **INHERITS** -> vehicles.mechanics.mechanic_commands.mechanic_interfaces.IMechanicCommandsListenerLogic (Runtime class __bases__)
- visual_script_client.vehicle_mechanics_blocks.OnVehicleMechanicCommand - **DECLARES_METHOD** -> visual_script_client.vehicle_mechanics_blocks.OnVehicleMechanicCommand._getInitParamMechanics (Runtime class dictionary)
- visual_script_client.vehicle_mechanics_blocks.OnVehicleMechanicCommand - **DECLARES_METHOD** -> visual_script_client.vehicle_mechanics_blocks.OnVehicleMechanicCommand.onMechanicComponentReleasing (Runtime class dictionary)
- visual_script_client.vehicle_mechanics_blocks.OnVehicleMechanicCommand - **DECLARES_METHOD** -> visual_script_client.vehicle_mechanics_blocks.OnVehicleMechanicCommand.onMechanicComponentCatching (Runtime class dictionary)
- visual_script_client.vehicle_mechanics_blocks.OnVehicleMechanicCommand - **DECLARES_METHOD** -> visual_script_client.vehicle_mechanics_blocks.OnVehicleMechanicCommand.onMechanicCommand (Runtime class dictionary)
- visual_script_client.vehicle_mechanics_blocks.SIGHT_POINTER_COMMON_CONSTANTS - **INHERITS** -> __builtin__.object (Runtime class __bases__)
- visual_script_client.vehicle_mechanics_blocks.WheeledDashDirectionEnum - **INHERITS** -> visual_script.type.VScriptEnum (Runtime class __bases__)
- visual_script_client.vehicle_mechanics_blocks.WheeledDashDirectionEnum - **DECLARES_METHOD** -> visual_script_client.vehicle_mechanics_blocks.WheeledDashDirectionEnum.slotType (Runtime class dictionary)
- visual_script_client.vehicle_mechanics_blocks.WheeledDashDirectionEnum - **DECLARES_METHOD** -> visual_script_client.vehicle_mechanics_blocks.WheeledDashDirectionEnum.vs_enum (Runtime class dictionary)
- visual_script_client.vehicle_mechanics_blocks.WheeledDashDirectionEnum - **DECLARES_METHOD** -> visual_script_client.vehicle_mechanics_blocks.WheeledDashDirectionEnum.vs_aspects (Runtime class dictionary)
- visual_script_client.vehicle_mechanics_blocks - **EXPOSES_RUNTIME_INSTANCE** -> BWLogging.BWLogger (Instance found in module global namespace)
- visual_script_client.vehicle_mechanics_blocks.OnBattleFuryState - **INHERITS** -> visual_script_client.vehicle_mechanics_common.VehicleMechanicStateEventsBlock (Runtime class __bases__)
- visual_script_client.vehicle_mechanics_blocks.OnBattleFuryState - **DECLARES_METHOD** -> visual_script_client.vehicle_mechanics_blocks.OnBattleFuryState._getVehicleMechanicKey (Runtime class dictionary)
- visual_script_client.vehicle_mechanics_blocks.OnBattleFuryState - **DECLARES_METHOD** -> visual_script_client.vehicle_mechanics_blocks.OnBattleFuryState._onStateTransition (Runtime class dictionary)
- visual_script_client.vehicle_mechanics_blocks.OnBattleFuryState - **DECLARES_METHOD** -> visual_script_client.vehicle_mechanics_blocks.OnBattleFuryState._onStatePrepared (Runtime class dictionary)
- visual_script_client.vehicle_mechanics_blocks.OnBattleFuryState - **DECLARES_METHOD** -> visual_script_client.vehicle_mechanics_blocks.OnBattleFuryState._OnBattleFuryState__recacheState (Runtime class dictionary)
- visual_script_client.vehicle_mechanics_blocks.OnBattleFuryState - **DECLARES_METHOD** -> visual_script_client.vehicle_mechanics_blocks.OnBattleFuryState._onStateObservation (Runtime class dictionary)
- visual_script_client.vehicle_mechanics_blocks.OnBattleFuryState - **DECLARES_METHOD** -> visual_script_client.vehicle_mechanics_blocks.OnBattleFuryState._OnBattleFuryState__setSlots (Runtime class dictionary)
- visual_script_client.vehicle_mechanics_blocks.BUSTLE_FEED_SWITCH_ACCESS - **DECLARES_METHOD** -> visual_script_client.vehicle_mechanics_blocks.BUSTLE_FEED_SWITCH_ACCESS.fromData (Runtime class dictionary)
- visual_script_client.vehicle_mechanics_blocks.BUSTLE_FEED_SWITCH_ACCESS - **DECLARES_METHOD** -> visual_script_client.vehicle_mechanics_blocks.BUSTLE_FEED_SWITCH_ACCESS.isDisabled (Runtime class dictionary)
- visual_script_client.vehicle_mechanics_blocks.BUSTLE_FEED_SWITCH_ACCESS - **DECLARES_METHOD** -> visual_script_client.vehicle_mechanics_blocks.BUSTLE_FEED_SWITCH_ACCESS.isLocked (Runtime class dictionary)
- visual_script_client.vehicle_mechanics_blocks.OnConcentrationModeState - **INHERITS** -> visual_script_client.vehicle_mechanics_common.VehicleMechanicStateEventsBlock (Runtime class __bases__)
- visual_script_client.vehicle_mechanics_blocks.OnConcentrationModeState - **DECLARES_METHOD** -> visual_script_client.vehicle_mechanics_blocks.OnConcentrationModeState._onStatePrepared (Runtime class dictionary)
- visual_script_client.vehicle_mechanics_blocks.OnConcentrationModeState - **DECLARES_METHOD** -> visual_script_client.vehicle_mechanics_blocks.OnConcentrationModeState._onStateObservation (Runtime class dictionary)
- visual_script_client.vehicle_mechanics_blocks.OnConcentrationModeState - **DECLARES_METHOD** -> visual_script_client.vehicle_mechanics_blocks.OnConcentrationModeState._getVehicleMechanicKey (Runtime class dictionary)
- visual_script_client.vehicle_mechanics_blocks.OnConcentrationModeState - **DECLARES_METHOD** -> visual_script_client.vehicle_mechanics_blocks.OnConcentrationModeState._onStateTransition (Runtime class dictionary)
- visual_script_client.vehicle_mechanics_blocks - **IMPORTS** -> typing (Runtime module namespace reference)
- visual_script_client.vehicle_mechanics_blocks.OnShellParamsSwitcherGunState - **INHERITS** -> visual_script_client.vehicle_mechanics_common.VehicleMechanicStateEventsBlock (Runtime class __bases__)
- visual_script_client.vehicle_mechanics_blocks.OnShellParamsSwitcherGunState - **DECLARES_METHOD** -> visual_script_client.vehicle_mechanics_blocks.OnShellParamsSwitcherGunState._onStatePrepared (Runtime class dictionary)
- visual_script_client.vehicle_mechanics_blocks.OnShellParamsSwitcherGunState - **DECLARES_METHOD** -> visual_script_client.vehicle_mechanics_blocks.OnShellParamsSwitcherGunState._getVehicleMechanicKey (Runtime class dictionary)
- visual_script_client.vehicle_mechanics_blocks.OnShellParamsSwitcherGunState - **DECLARES_METHOD** -> visual_script_client.vehicle_mechanics_blocks.OnShellParamsSwitcherGunState._OnShellParamsSwitcherGunState__setState (Runtime class dictionary)
- visual_script_client.vehicle_mechanics_blocks.OnShellParamsSwitcherGunState - **DECLARES_METHOD** -> visual_script_client.vehicle_mechanics_blocks.OnShellParamsSwitcherGunState._onStateTransition (Runtime class dictionary)
- visual_script_client.vehicle_mechanics_blocks.VehicleSelectableMechanicEventsBlock - **INHERITS** -> visual_script_client.vehicle_mechanics_common.VehicleMechanicEventsBlock (Runtime class __bases__)
- visual_script_client.vehicle_mechanics_blocks.VehicleSelectableMechanicEventsBlock - **DECLARES_METHOD** -> visual_script_client.vehicle_mechanics_blocks.VehicleSelectableMechanicEventsBlock._getInitParamMechanics (Runtime class dictionary)
- visual_script_client.vehicle_mechanics_blocks.VehicleSelectableMechanicEventsBlock - **DECLARES_METHOD** -> visual_script_client.vehicle_mechanics_blocks.VehicleSelectableMechanicEventsBlock._getVehicleMechanicKey (Runtime class dictionary)
- visual_script_client.vehicle_mechanics_blocks.VehicleSelectableMechanicEventsBlock - **DECLARES_METHOD** -> visual_script_client.vehicle_mechanics_blocks.VehicleSelectableMechanicEventsBlock.initParams (Runtime class dictionary)
- visual_script_client.vehicle_mechanics_blocks.RechargeableNitroStateEnum - **INHERITS** -> visual_script.type.VScriptEnum (Runtime class __bases__)
- visual_script_client.vehicle_mechanics_blocks.RechargeableNitroStateEnum - **DECLARES_METHOD** -> visual_script_client.vehicle_mechanics_blocks.RechargeableNitroStateEnum.slotType (Runtime class dictionary)
- visual_script_client.vehicle_mechanics_blocks.RechargeableNitroStateEnum - **DECLARES_METHOD** -> visual_script_client.vehicle_mechanics_blocks.RechargeableNitroStateEnum.vs_enum (Runtime class dictionary)
- visual_script_client.vehicle_mechanics_blocks.RechargeableNitroStateEnum - **DECLARES_METHOD** -> visual_script_client.vehicle_mechanics_blocks.RechargeableNitroStateEnum.vs_aspects (Runtime class dictionary)
- visual_script_client.vehicle_mechanics_blocks.StationaryReloadEnum - **INHERITS** -> visual_script.type.VScriptEnum (Runtime class __bases__)
- visual_script_client.vehicle_mechanics_blocks.StationaryReloadEnum - **DECLARES_METHOD** -> visual_script_client.vehicle_mechanics_blocks.StationaryReloadEnum.slotType (Runtime class dictionary)
- visual_script_client.vehicle_mechanics_blocks.StationaryReloadEnum - **DECLARES_METHOD** -> visual_script_client.vehicle_mechanics_blocks.StationaryReloadEnum.vs_enum (Runtime class dictionary)
- visual_script_client.vehicle_mechanics_blocks.StationaryReloadEnum - **DECLARES_METHOD** -> visual_script_client.vehicle_mechanics_blocks.StationaryReloadEnum.vs_aspects (Runtime class dictionary)
- visual_script_client.vehicle_mechanics_blocks.IWheeledDashListenerLogic - **INHERITS** -> __builtin__.object (Runtime class __bases__)
- visual_script_client.vehicle_mechanics_blocks.IWheeledDashListenerLogic - **DECLARES_METHOD** -> visual_script_client.vehicle_mechanics_blocks.IWheeledDashListenerLogic.onImpulseStarted (Runtime class dictionary)
- visual_script_client.vehicle_mechanics_blocks.VehicleMechanicKeys - **INHERITS** -> __builtin__.object (Runtime class __bases__)
- visual_script_client.vehicle_mechanics_blocks.OnSupportWeaponState - **INHERITS** -> visual_script_client.vehicle_mechanics_common.VehicleMechanicStateEventsBlock (Runtime class __bases__)
- visual_script_client.vehicle_mechanics_blocks.OnSupportWeaponState - **DECLARES_METHOD** -> visual_script_client.vehicle_mechanics_blocks.OnSupportWeaponState._onStatePrepared (Runtime class dictionary)
- visual_script_client.vehicle_mechanics_blocks.OnSupportWeaponState - **DECLARES_METHOD** -> visual_script_client.vehicle_mechanics_blocks.OnSupportWeaponState._onStateObservation (Runtime class dictionary)
- visual_script_client.vehicle_mechanics_blocks.OnSupportWeaponState - **DECLARES_METHOD** -> visual_script_client.vehicle_mechanics_blocks.OnSupportWeaponState._getVehicleMechanicKey (Runtime class dictionary)
- visual_script_client.vehicle_mechanics_blocks.OnSupportWeaponState - **DECLARES_METHOD** -> visual_script_client.vehicle_mechanics_blocks.OnSupportWeaponState._onStateTransition (Runtime class dictionary)
- visual_script_client.vehicle_mechanics_blocks.OnWheeledDashImpulse - **INHERITS** -> visual_script_client.vehicle_mechanics_common.VehicleMechanicEventsBlock (Runtime class __bases__)
- visual_script_client.vehicle_mechanics_blocks.OnWheeledDashImpulse - **INHERITS** -> vehicles.mechanics.generic_mechanics.wheeled_dash.mechanic_interfaces.IWheeledDashListenerLogic (Runtime class __bases__)
- visual_script_client.vehicle_mechanics_blocks.OnWheeledDashImpulse - **DECLARES_METHOD** -> visual_script_client.vehicle_mechanics_blocks.OnWheeledDashImpulse.onMechanicComponentReleasing (Runtime class dictionary)
- visual_script_client.vehicle_mechanics_blocks.OnWheeledDashImpulse - **DECLARES_METHOD** -> visual_script_client.vehicle_mechanics_blocks.OnWheeledDashImpulse.onMechanicComponentCatching (Runtime class dictionary)
- visual_script_client.vehicle_mechanics_blocks.OnWheeledDashImpulse - **DECLARES_METHOD** -> visual_script_client.vehicle_mechanics_blocks.OnWheeledDashImpulse._getVehicleMechanicKey (Runtime class dictionary)
- visual_script_client.vehicle_mechanics_blocks.OnWheeledDashImpulse - **DECLARES_METHOD** -> visual_script_client.vehicle_mechanics_blocks.OnWheeledDashImpulse.onImpulseStarted (Runtime class dictionary)
- visual_script_client.vehicle_mechanics_blocks.TargetDesignatorStateEnum - **INHERITS** -> visual_script.type.VScriptEnum (Runtime class __bases__)
- visual_script_client.vehicle_mechanics_blocks.TargetDesignatorStateEnum - **DECLARES_METHOD** -> visual_script_client.vehicle_mechanics_blocks.TargetDesignatorStateEnum.slotType (Runtime class dictionary)
- visual_script_client.vehicle_mechanics_blocks.TargetDesignatorStateEnum - **DECLARES_METHOD** -> visual_script_client.vehicle_mechanics_blocks.TargetDesignatorStateEnum.vs_enum (Runtime class dictionary)
- visual_script_client.vehicle_mechanics_blocks.TargetDesignatorStateEnum - **DECLARES_METHOD** -> visual_script_client.vehicle_mechanics_blocks.TargetDesignatorStateEnum.vs_aspects (Runtime class dictionary)
- visual_script_client.vehicle_mechanics_blocks.OnCombatThrottleState - **INHERITS** -> visual_script_client.vehicle_mechanics_common.VehicleMechanicStateEventsBlock (Runtime class __bases__)
- visual_script_client.vehicle_mechanics_blocks.OnCombatThrottleState - **DECLARES_METHOD** -> visual_script_client.vehicle_mechanics_blocks.OnCombatThrottleState._onStatePrepared (Runtime class dictionary)
- visual_script_client.vehicle_mechanics_blocks.OnCombatThrottleState - **DECLARES_METHOD** -> visual_script_client.vehicle_mechanics_blocks.OnCombatThrottleState._onStateObservation (Runtime class dictionary)
- visual_script_client.vehicle_mechanics_blocks.OnCombatThrottleState - **DECLARES_METHOD** -> visual_script_client.vehicle_mechanics_blocks.OnCombatThrottleState._getVehicleMechanicKey (Runtime class dictionary)
- visual_script_client.vehicle_mechanics_blocks.OnCombatThrottleState - **DECLARES_METHOD** -> visual_script_client.vehicle_mechanics_blocks.OnCombatThrottleState._onStateTransition (Runtime class dictionary)
- visual_script_client.vehicle_mechanics_blocks.ServerTime - **INHERITS** -> visual_script.block.Block (Runtime class __bases__)
- visual_script_client.vehicle_mechanics_blocks.ServerTime - **DECLARES_METHOD** -> visual_script_client.vehicle_mechanics_blocks.ServerTime.blockCategory (Runtime class dictionary)
- visual_script_client.vehicle_mechanics_blocks.ServerTime - **DECLARES_METHOD** -> visual_script_client.vehicle_mechanics_blocks.ServerTime._execValue (Runtime class dictionary)
- visual_script_client.vehicle_mechanics_blocks.ServerTime - **DECLARES_METHOD** -> visual_script_client.vehicle_mechanics_blocks.ServerTime.blockAspects (Runtime class dictionary)
- visual_script_client.vehicle_mechanics_blocks.ServerTime - **DECLARES_METHOD** -> visual_script_client.vehicle_mechanics_blocks.ServerTime.blockIcon (Runtime class dictionary)
- visual_script_client.vehicle_mechanics_blocks.VehicleSiegeStateEnum - **INHERITS** -> visual_script.type.VScriptEnum (Runtime class __bases__)
- visual_script_client.vehicle_mechanics_blocks.VehicleSiegeStateEnum - **DECLARES_METHOD** -> visual_script_client.vehicle_mechanics_blocks.VehicleSiegeStateEnum.slotType (Runtime class dictionary)
- visual_script_client.vehicle_mechanics_blocks.VehicleSiegeStateEnum - **DECLARES_METHOD** -> visual_script_client.vehicle_mechanics_blocks.VehicleSiegeStateEnum.vs_enum (Runtime class dictionary)
- visual_script_client.vehicle_mechanics_blocks.VehicleSiegeStateEnum - **DECLARES_METHOD** -> visual_script_client.vehicle_mechanics_blocks.VehicleSiegeStateEnum.vs_aspects (Runtime class dictionary)
- visual_script_client.vehicle_mechanics_blocks.OnOverheatGunParams - **INHERITS** -> visual_script_client.vehicle_mechanics_common.VehicleMechanicLifeCycleEventsBlock (Runtime class __bases__)
- visual_script_client.vehicle_mechanics_blocks.OnOverheatGunParams - **DECLARES_METHOD** -> visual_script_client.vehicle_mechanics_blocks.OnOverheatGunParams._onComponentParamsCollected (Runtime class dictionary)
- visual_script_client.vehicle_mechanics_blocks.OnOverheatGunParams - **DECLARES_METHOD** -> visual_script_client.vehicle_mechanics_blocks.OnOverheatGunParams._getVehicleMechanicKey (Runtime class dictionary)
- visual_script_client.vehicle_mechanics_blocks.OnPillboxSiegeModeState - **INHERITS** -> visual_script_client.vehicle_mechanics_common.VehicleMechanicStateEventsBlock (Runtime class __bases__)
- visual_script_client.vehicle_mechanics_blocks.OnPillboxSiegeModeState - **DECLARES_METHOD** -> visual_script_client.vehicle_mechanics_blocks.OnPillboxSiegeModeState._onStatePrepared (Runtime class dictionary)
- visual_script_client.vehicle_mechanics_blocks.OnPillboxSiegeModeState - **DECLARES_METHOD** -> visual_script_client.vehicle_mechanics_blocks.OnPillboxSiegeModeState._onStateObservation (Runtime class dictionary)
- visual_script_client.vehicle_mechanics_blocks.OnPillboxSiegeModeState - **DECLARES_METHOD** -> visual_script_client.vehicle_mechanics_blocks.OnPillboxSiegeModeState._getVehicleMechanicKey (Runtime class dictionary)
- visual_script_client.vehicle_mechanics_blocks.OnPillboxSiegeModeState - **DECLARES_METHOD** -> visual_script_client.vehicle_mechanics_blocks.OnPillboxSiegeModeState._onStateTransition (Runtime class dictionary)
- visual_script_client.vehicle_mechanics_blocks.OnStationaryReloadState - **INHERITS** -> visual_script_client.vehicle_mechanics_common.VehicleMechanicStateEventsBlock (Runtime class __bases__)
- visual_script_client.vehicle_mechanics_blocks.OnStationaryReloadState - **DECLARES_METHOD** -> visual_script_client.vehicle_mechanics_blocks.OnStationaryReloadState._onStatePrepared (Runtime class dictionary)
- visual_script_client.vehicle_mechanics_blocks.OnStationaryReloadState - **DECLARES_METHOD** -> visual_script_client.vehicle_mechanics_blocks.OnStationaryReloadState._onStateObservation (Runtime class dictionary)
- visual_script_client.vehicle_mechanics_blocks.OnStationaryReloadState - **DECLARES_METHOD** -> visual_script_client.vehicle_mechanics_blocks.OnStationaryReloadState._getVehicleMechanicKey (Runtime class dictionary)
- visual_script_client.vehicle_mechanics_blocks.OnStationaryReloadState - **DECLARES_METHOD** -> visual_script_client.vehicle_mechanics_blocks.OnStationaryReloadState._onStateTransition (Runtime class dictionary)
- visual_script_client.vehicle_mechanics_blocks.OnChargeShotParams - **INHERITS** -> visual_script_client.vehicle_mechanics_common.VehicleMechanicLifeCycleEventsBlock (Runtime class __bases__)
- visual_script_client.vehicle_mechanics_blocks.OnChargeShotParams - **DECLARES_METHOD** -> visual_script_client.vehicle_mechanics_blocks.OnChargeShotParams._onComponentParamsCollected (Runtime class dictionary)
- visual_script_client.vehicle_mechanics_blocks.OnChargeShotParams - **DECLARES_METHOD** -> visual_script_client.vehicle_mechanics_blocks.OnChargeShotParams._getVehicleMechanicKey (Runtime class dictionary)
- visual_script_client.vehicle_mechanics_blocks.PowerModeStateEnum - **INHERITS** -> visual_script.type.VScriptEnum (Runtime class __bases__)
- visual_script_client.vehicle_mechanics_blocks.PowerModeStateEnum - **DECLARES_METHOD** -> visual_script_client.vehicle_mechanics_blocks.PowerModeStateEnum.slotType (Runtime class dictionary)
- visual_script_client.vehicle_mechanics_blocks.PowerModeStateEnum - **DECLARES_METHOD** -> visual_script_client.vehicle_mechanics_blocks.PowerModeStateEnum.vs_enum (Runtime class dictionary)
- visual_script_client.vehicle_mechanics_blocks.PowerModeStateEnum - **DECLARES_METHOD** -> visual_script_client.vehicle_mechanics_blocks.PowerModeStateEnum.vs_aspects (Runtime class dictionary)
- visual_script_client.vehicle_mechanics_blocks.TemperatureGunEnum - **INHERITS** -> visual_script.type.VScriptEnum (Runtime class __bases__)
- visual_script_client.vehicle_mechanics_blocks.TemperatureGunEnum - **DECLARES_METHOD** -> visual_script_client.vehicle_mechanics_blocks.TemperatureGunEnum.slotType (Runtime class dictionary)
- visual_script_client.vehicle_mechanics_blocks.TemperatureGunEnum - **DECLARES_METHOD** -> visual_script_client.vehicle_mechanics_blocks.TemperatureGunEnum.vs_enum (Runtime class dictionary)
- visual_script_client.vehicle_mechanics_blocks.TemperatureGunEnum - **DECLARES_METHOD** -> visual_script_client.vehicle_mechanics_blocks.TemperatureGunEnum.vs_aspects (Runtime class dictionary)
- visual_script_client.vehicle_mechanics_blocks.VehicleMechanicStateEventsBlock - **INHERITS** -> visual_script_client.vehicle_mechanics_common.VehicleMechanicEventsBlock (Runtime class __bases__)
- visual_script_client.vehicle_mechanics_blocks.VehicleMechanicStateEventsBlock - **INHERITS** -> vehicles.mechanics.mechanic_states.mechanic_interfaces.IMechanicStatesListenerLogic (Runtime class __bases__)
- visual_script_client.vehicle_mechanics_blocks.VehicleMechanicStateEventsBlock - **DECLARES_METHOD** -> visual_script_client.vehicle_mechanics_blocks.VehicleMechanicStateEventsBlock.onMechanicComponentReleasing (Runtime class dictionary)
- visual_script_client.vehicle_mechanics_blocks.VehicleMechanicStateEventsBlock - **DECLARES_METHOD** -> visual_script_client.vehicle_mechanics_blocks.VehicleMechanicStateEventsBlock.onMechanicComponentCatching (Runtime class dictionary)
- visual_script_client.vehicle_mechanics_blocks.VehicleMechanicStateEventsBlock - **DECLARES_METHOD** -> visual_script_client.vehicle_mechanics_blocks.VehicleMechanicStateEventsBlock._onStatePrepared (Runtime class dictionary)
- visual_script_client.vehicle_mechanics_blocks.VehicleMechanicStateEventsBlock - **DECLARES_METHOD** -> visual_script_client.vehicle_mechanics_blocks.VehicleMechanicStateEventsBlock.onStateTransition (Runtime class dictionary)
- visual_script_client.vehicle_mechanics_blocks.VehicleMechanicStateEventsBlock - **DECLARES_METHOD** -> visual_script_client.vehicle_mechanics_blocks.VehicleMechanicStateEventsBlock.onStateObservation (Runtime class dictionary)
- visual_script_client.vehicle_mechanics_blocks.VehicleMechanicStateEventsBlock - **DECLARES_METHOD** -> visual_script_client.vehicle_mechanics_blocks.VehicleMechanicStateEventsBlock._onStateObservation (Runtime class dictionary)
- visual_script_client.vehicle_mechanics_blocks.VehicleMechanicStateEventsBlock - **DECLARES_METHOD** -> visual_script_client.vehicle_mechanics_blocks.VehicleMechanicStateEventsBlock._onStateTransition (Runtime class dictionary)
- visual_script_client.vehicle_mechanics_blocks.VehicleMechanicStateEventsBlock - **DECLARES_METHOD** -> visual_script_client.vehicle_mechanics_blocks.VehicleMechanicStateEventsBlock.onStatePrepared (Runtime class dictionary)
- visual_script_client.vehicle_mechanics_blocks.OnShellCalibrationState - **INHERITS** -> visual_script_client.vehicle_mechanics_common.VehicleMechanicStateEventsBlock (Runtime class __bases__)
- visual_script_client.vehicle_mechanics_blocks.OnShellCalibrationState - **DECLARES_METHOD** -> visual_script_client.vehicle_mechanics_blocks.OnShellCalibrationState._getVehicleMechanicKey (Runtime class dictionary)
- visual_script_client.vehicle_mechanics_blocks.OnShellCalibrationState - **DECLARES_METHOD** -> visual_script_client.vehicle_mechanics_blocks.OnShellCalibrationState._onStateTransition (Runtime class dictionary)
- visual_script_client.vehicle_mechanics_blocks.OnOverheatStacksState - **INHERITS** -> visual_script_client.vehicle_mechanics_common.VehicleMechanicStateEventsBlock (Runtime class __bases__)
- visual_script_client.vehicle_mechanics_blocks.OnOverheatStacksState - **DECLARES_METHOD** -> visual_script_client.vehicle_mechanics_blocks.OnOverheatStacksState._onStatePrepared (Runtime class dictionary)
- visual_script_client.vehicle_mechanics_blocks.OnOverheatStacksState - **DECLARES_METHOD** -> visual_script_client.vehicle_mechanics_blocks.OnOverheatStacksState._onStateObservation (Runtime class dictionary)
- visual_script_client.vehicle_mechanics_blocks.OnOverheatStacksState - **DECLARES_METHOD** -> visual_script_client.vehicle_mechanics_blocks.OnOverheatStacksState._getVehicleMechanicKey (Runtime class dictionary)
- visual_script_client.vehicle_mechanics_blocks.OnOverheatStacksState - **DECLARES_METHOD** -> visual_script_client.vehicle_mechanics_blocks.OnOverheatStacksState._onStateTransition (Runtime class dictionary)
- visual_script_client.vehicle_mechanics_blocks.Block - **INHERITS** -> visual_script.block.Meta (Runtime class __bases__)
- visual_script_client.vehicle_mechanics_blocks.Block - **DECLARES_METHOD** -> visual_script_client.vehicle_mechanics_blocks.Block._getInitParams (Runtime class dictionary)
- visual_script_client.vehicle_mechanics_blocks.Block - **DECLARES_METHOD** -> visual_script_client.vehicle_mechanics_blocks.Block.isOnStartScriptCallRequired (Runtime class dictionary)
- visual_script_client.vehicle_mechanics_blocks.Block - **DECLARES_METHOD** -> visual_script_client.vehicle_mechanics_blocks.Block.onStartScript (Runtime class dictionary)
- visual_script_client.vehicle_mechanics_blocks.Block - **DECLARES_METHOD** -> visual_script_client.vehicle_mechanics_blocks.Block.blockId (Runtime class dictionary)
- visual_script_client.vehicle_mechanics_blocks.Block - **DECLARES_METHOD** -> visual_script_client.vehicle_mechanics_blocks.Block._makeEventInputSlot (Runtime class dictionary)
- visual_script_client.vehicle_mechanics_blocks.Block - **DECLARES_METHOD** -> visual_script_client.vehicle_mechanics_blocks.Block.validateAllRequired (Runtime class dictionary)
- visual_script_client.vehicle_mechanics_blocks.Block - **DECLARES_METHOD** -> visual_script_client.vehicle_mechanics_blocks.Block.isOnFinishScriptCallRequired (Runtime class dictionary)
- visual_script_client.vehicle_mechanics_blocks.Block - **DECLARES_METHOD** -> visual_script_client.vehicle_mechanics_blocks.Block.validate (Runtime class dictionary)
- visual_script_client.vehicle_mechanics_blocks.Block - **DECLARES_METHOD** -> visual_script_client.vehicle_mechanics_blocks.Block._writeLog (Runtime class dictionary)
- visual_script_client.vehicle_mechanics_blocks.Block - **DECLARES_METHOD** -> visual_script_client.vehicle_mechanics_blocks.Block._makeEventOutputSlot (Runtime class dictionary)
- visual_script_client.vehicle_mechanics_blocks.Block - **DECLARES_METHOD** -> visual_script_client.vehicle_mechanics_blocks.Block.planName (Runtime class dictionary)
- visual_script_client.vehicle_mechanics_blocks.Block - **DECLARES_METHOD** -> visual_script_client.vehicle_mechanics_blocks.Block._makeDataOutputSlot (Runtime class dictionary)
- visual_script_client.vehicle_mechanics_blocks.Block - **DECLARES_METHOD** -> visual_script_client.vehicle_mechanics_blocks.Block._getSlots (Runtime class dictionary)
- visual_script_client.vehicle_mechanics_blocks.Block - **DECLARES_METHOD** -> visual_script_client.vehicle_mechanics_blocks.Block._makeDataInputSlot (Runtime class dictionary)
- visual_script_client.vehicle_mechanics_blocks.Block - **DECLARES_METHOD** -> visual_script_client.vehicle_mechanics_blocks.Block.onFinishScript (Runtime class dictionary)
- visual_script_client.vehicle_mechanics_blocks.Block - **DECLARES_METHOD** -> visual_script_client.vehicle_mechanics_blocks.Block.captionText (Runtime class dictionary)
- visual_script_client.vehicle_mechanics_blocks.ShellParamsSwitcherGunEnum - **INHERITS** -> visual_script.type.VScriptEnum (Runtime class __bases__)
- visual_script_client.vehicle_mechanics_blocks.ShellParamsSwitcherGunEnum - **DECLARES_METHOD** -> visual_script_client.vehicle_mechanics_blocks.ShellParamsSwitcherGunEnum.slotType (Runtime class dictionary)
- visual_script_client.vehicle_mechanics_blocks.ShellParamsSwitcherGunEnum - **DECLARES_METHOD** -> visual_script_client.vehicle_mechanics_blocks.ShellParamsSwitcherGunEnum.vs_enum (Runtime class dictionary)
- visual_script_client.vehicle_mechanics_blocks.ShellParamsSwitcherGunEnum - **DECLARES_METHOD** -> visual_script_client.vehicle_mechanics_blocks.ShellParamsSwitcherGunEnum.vs_aspects (Runtime class dictionary)
- visual_script_client.vehicle_mechanics_blocks.PropellantGunEnum - **INHERITS** -> visual_script.type.VScriptEnum (Runtime class __bases__)
- visual_script_client.vehicle_mechanics_blocks.PropellantGunEnum - **DECLARES_METHOD** -> visual_script_client.vehicle_mechanics_blocks.PropellantGunEnum.slotType (Runtime class dictionary)
- visual_script_client.vehicle_mechanics_blocks.PropellantGunEnum - **DECLARES_METHOD** -> visual_script_client.vehicle_mechanics_blocks.PropellantGunEnum.vs_enum (Runtime class dictionary)
- visual_script_client.vehicle_mechanics_blocks.PropellantGunEnum - **DECLARES_METHOD** -> visual_script_client.vehicle_mechanics_blocks.PropellantGunEnum.vs_aspects (Runtime class dictionary)
- visual_script_client.vehicle_mechanics_blocks.OVERHEAT_GAIN_STATE - **INHERITS** -> enum.IntEnum (Runtime class __bases__)
- visual_script_client.vehicle_mechanics_blocks.OVERHEAT_GAIN_STATE - **DECLARES_METHOD** -> visual_script_client.vehicle_mechanics_blocks.OVERHEAT_GAIN_STATE._member_type_ (Runtime class dictionary)
- visual_script_client.vehicle_mechanics_blocks - **IMPORTS** -> logging (Runtime module namespace reference)
- visual_script_client.vehicle_mechanics_blocks.SecondaryGunStateEnum - **INHERITS** -> visual_script.type.VScriptEnum (Runtime class __bases__)
- visual_script_client.vehicle_mechanics_blocks.SecondaryGunStateEnum - **DECLARES_METHOD** -> visual_script_client.vehicle_mechanics_blocks.SecondaryGunStateEnum.slotType (Runtime class dictionary)
- visual_script_client.vehicle_mechanics_blocks.SecondaryGunStateEnum - **DECLARES_METHOD** -> visual_script_client.vehicle_mechanics_blocks.SecondaryGunStateEnum.vs_enum (Runtime class dictionary)
- visual_script_client.vehicle_mechanics_blocks.SecondaryGunStateEnum - **DECLARES_METHOD** -> visual_script_client.vehicle_mechanics_blocks.SecondaryGunStateEnum.vs_aspects (Runtime class dictionary)
- visual_script_client.vehicle_mechanics_blocks.OnPowerModeState - **INHERITS** -> visual_script_client.vehicle_mechanics_common.VehicleMechanicStateEventsBlock (Runtime class __bases__)
- visual_script_client.vehicle_mechanics_blocks.OnPowerModeState - **DECLARES_METHOD** -> visual_script_client.vehicle_mechanics_blocks.OnPowerModeState._onStatePrepared (Runtime class dictionary)
- visual_script_client.vehicle_mechanics_blocks.OnPowerModeState - **DECLARES_METHOD** -> visual_script_client.vehicle_mechanics_blocks.OnPowerModeState._getVehicleMechanicKey (Runtime class dictionary)
- visual_script_client.vehicle_mechanics_blocks.OnPowerModeState - **DECLARES_METHOD** -> visual_script_client.vehicle_mechanics_blocks.OnPowerModeState._onStateObservation (Runtime class dictionary)
- visual_script_client.vehicle_mechanics_blocks.OnPowerModeState - **DECLARES_METHOD** -> visual_script_client.vehicle_mechanics_blocks.OnPowerModeState._onStateTransition (Runtime class dictionary)
- visual_script_client.vehicle_mechanics_blocks - **IMPORTS** -> cgf_common.cgf_helpers (Runtime module namespace reference)
- visual_script_client.vehicle_mechanics_blocks.OnStanceDanceState - **INHERITS** -> visual_script_client.vehicle_mechanics_common.VehicleMechanicStateEventsBlock (Runtime class __bases__)
- visual_script_client.vehicle_mechanics_blocks.OnStanceDanceState - **DECLARES_METHOD** -> visual_script_client.vehicle_mechanics_blocks.OnStanceDanceState._OnStanceDanceState__updateCurrentState (Runtime class dictionary)
- visual_script_client.vehicle_mechanics_blocks.OnStanceDanceState - **DECLARES_METHOD** -> visual_script_client.vehicle_mechanics_blocks.OnStanceDanceState._onStateObservation (Runtime class dictionary)
- visual_script_client.vehicle_mechanics_blocks.OnStanceDanceState - **DECLARES_METHOD** -> visual_script_client.vehicle_mechanics_blocks.OnStanceDanceState._onStatePrepared (Runtime class dictionary)
- visual_script_client.vehicle_mechanics_blocks.OnStanceDanceState - **DECLARES_METHOD** -> visual_script_client.vehicle_mechanics_blocks.OnStanceDanceState._OnStanceDanceState__updatePrevState (Runtime class dictionary)
- visual_script_client.vehicle_mechanics_blocks.OnStanceDanceState - **DECLARES_METHOD** -> visual_script_client.vehicle_mechanics_blocks.OnStanceDanceState._getVehicleMechanicKey (Runtime class dictionary)
- visual_script_client.vehicle_mechanics_blocks.OnStanceDanceState - **DECLARES_METHOD** -> visual_script_client.vehicle_mechanics_blocks.OnStanceDanceState._onStateTransition (Runtime class dictionary)
- visual_script_client.vehicle_mechanics_blocks.VehicleMechanicLifeCycleEventsBlock - **INHERITS** -> visual_script_client.vehicle_mechanics_common.VehicleMechanicEventsBlock (Runtime class __bases__)
- visual_script_client.vehicle_mechanics_blocks.VehicleMechanicLifeCycleEventsBlock - **INHERITS** -> events_containers.components.life_cycle.interfaces.IComponentLifeCycleListenerLogic (Runtime class __bases__)
- visual_script_client.vehicle_mechanics_blocks.VehicleMechanicLifeCycleEventsBlock - **DECLARES_METHOD** -> visual_script_client.vehicle_mechanics_blocks.VehicleMechanicLifeCycleEventsBlock.onComponentAvatarReady (Runtime class dictionary)
- visual_script_client.vehicle_mechanics_blocks.VehicleMechanicLifeCycleEventsBlock - **DECLARES_METHOD** -> visual_script_client.vehicle_mechanics_blocks.VehicleMechanicLifeCycleEventsBlock.onMechanicComponentReleasing (Runtime class dictionary)
- visual_script_client.vehicle_mechanics_blocks.VehicleMechanicLifeCycleEventsBlock - **DECLARES_METHOD** -> visual_script_client.vehicle_mechanics_blocks.VehicleMechanicLifeCycleEventsBlock._onComponentAvatarReady (Runtime class dictionary)
- visual_script_client.vehicle_mechanics_blocks.VehicleMechanicLifeCycleEventsBlock - **DECLARES_METHOD** -> visual_script_client.vehicle_mechanics_blocks.VehicleMechanicLifeCycleEventsBlock._onComponentParamsCollected (Runtime class dictionary)
- visual_script_client.vehicle_mechanics_blocks.VehicleMechanicLifeCycleEventsBlock - **DECLARES_METHOD** -> visual_script_client.vehicle_mechanics_blocks.VehicleMechanicLifeCycleEventsBlock.onMechanicComponentCatching (Runtime class dictionary)
- visual_script_client.vehicle_mechanics_blocks.VehicleMechanicLifeCycleEventsBlock - **DECLARES_METHOD** -> visual_script_client.vehicle_mechanics_blocks.VehicleMechanicLifeCycleEventsBlock._onComponentDestroyed (Runtime class dictionary)
- visual_script_client.vehicle_mechanics_blocks.VehicleMechanicLifeCycleEventsBlock - **DECLARES_METHOD** -> visual_script_client.vehicle_mechanics_blocks.VehicleMechanicLifeCycleEventsBlock.onComponentDestroyed (Runtime class dictionary)
- visual_script_client.vehicle_mechanics_blocks.VehicleMechanicLifeCycleEventsBlock - **DECLARES_METHOD** -> visual_script_client.vehicle_mechanics_blocks.VehicleMechanicLifeCycleEventsBlock.onComponentParamsCollected (Runtime class dictionary)
- visual_script_client.vehicle_mechanics_blocks.ConcentrationModeStateEnum - **INHERITS** -> visual_script.type.VScriptEnum (Runtime class __bases__)
- visual_script_client.vehicle_mechanics_blocks.ConcentrationModeStateEnum - **DECLARES_METHOD** -> visual_script_client.vehicle_mechanics_blocks.ConcentrationModeStateEnum.slotType (Runtime class dictionary)
- visual_script_client.vehicle_mechanics_blocks.ConcentrationModeStateEnum - **DECLARES_METHOD** -> visual_script_client.vehicle_mechanics_blocks.ConcentrationModeStateEnum.vs_enum (Runtime class dictionary)
- visual_script_client.vehicle_mechanics_blocks.ConcentrationModeStateEnum - **DECLARES_METHOD** -> visual_script_client.vehicle_mechanics_blocks.ConcentrationModeStateEnum.vs_aspects (Runtime class dictionary)
- visual_script_client.vehicle_mechanics_blocks.SLOT_TYPE - **INHERITS** -> __builtin__.object (Runtime class __bases__)
- visual_script_client.vehicle_mechanics_blocks.SightPointerStateEnum - **INHERITS** -> visual_script.type.VScriptEnum (Runtime class __bases__)
- visual_script_client.vehicle_mechanics_blocks.SightPointerStateEnum - **DECLARES_METHOD** -> visual_script_client.vehicle_mechanics_blocks.SightPointerStateEnum.slotType (Runtime class dictionary)
- visual_script_client.vehicle_mechanics_blocks.SightPointerStateEnum - **DECLARES_METHOD** -> visual_script_client.vehicle_mechanics_blocks.SightPointerStateEnum.vs_enum (Runtime class dictionary)
- visual_script_client.vehicle_mechanics_blocks.SightPointerStateEnum - **DECLARES_METHOD** -> visual_script_client.vehicle_mechanics_blocks.SightPointerStateEnum.vs_aspects (Runtime class dictionary)
- visual_script_client.vehicle_mechanics_blocks.LowChargeShotStateEnum - **INHERITS** -> visual_script.type.VScriptEnum (Runtime class __bases__)
- visual_script_client.vehicle_mechanics_blocks.LowChargeShotStateEnum - **DECLARES_METHOD** -> visual_script_client.vehicle_mechanics_blocks.LowChargeShotStateEnum.slotType (Runtime class dictionary)
- visual_script_client.vehicle_mechanics_blocks.LowChargeShotStateEnum - **DECLARES_METHOD** -> visual_script_client.vehicle_mechanics_blocks.LowChargeShotStateEnum.vs_enum (Runtime class dictionary)
- visual_script_client.vehicle_mechanics_blocks.LowChargeShotStateEnum - **DECLARES_METHOD** -> visual_script_client.vehicle_mechanics_blocks.LowChargeShotStateEnum.vs_aspects (Runtime class dictionary)
- visual_script_client.vehicle_mechanics_blocks - **IMPORTS** -> BigWorld (Runtime module namespace reference)
- visual_script_client.vehicle_mechanics_blocks.VehicleMechanicEventsBlock - **INHERITS** -> visual_script.block.Block (Runtime class __bases__)
- visual_script_client.vehicle_mechanics_blocks.VehicleMechanicEventsBlock - **INHERITS** -> visual_script.vehicle_mechanics_blocks.VehicleMechanicsMeta (Runtime class __bases__)
- visual_script_client.vehicle_mechanics_blocks.VehicleMechanicEventsBlock - **INHERITS** -> events_containers.common.containers.listener.ContainersListener (Runtime class __bases__)
- visual_script_client.vehicle_mechanics_blocks.VehicleMechanicEventsBlock - **INHERITS** -> gui.battle_control.controllers.vehicles_tracking.tracking_mixins.VehiclesTrackingWatcher (Runtime class __bases__)
- visual_script_client.vehicle_mechanics_blocks.VehicleMechanicEventsBlock - **INHERITS** -> vehicles.mechanics.mechanic_trackers.tracker_interfaces.IVehicleMechanicsTrackerListenerLogic (Runtime class __bases__)
- visual_script_client.vehicle_mechanics_blocks.VehicleMechanicEventsBlock - **DECLARES_METHOD** -> visual_script_client.vehicle_mechanics_blocks.VehicleMechanicEventsBlock._getVehicleMechanicKey (Runtime class dictionary)
- visual_script_client.vehicle_mechanics_blocks.VehicleMechanicEventsBlock - **DECLARES_METHOD** -> visual_script_client.vehicle_mechanics_blocks.VehicleMechanicEventsBlock.blockAspects (Runtime class dictionary)
- visual_script_client.vehicle_mechanics_blocks.VehicleMechanicEventsBlock - **DECLARES_METHOD** -> visual_script_client.vehicle_mechanics_blocks.VehicleMechanicEventsBlock._VehicleMechanicEventsBlock__unsubscribe (Runtime class dictionary)
- visual_script_client.vehicle_mechanics_blocks.VehicleMechanicEventsBlock - **DECLARES_METHOD** -> visual_script_client.vehicle_mechanics_blocks.VehicleMechanicEventsBlock.captionText (Runtime class dictionary)
- visual_script_client.vehicle_mechanics_blocks.VehicleMechanicEventsBlock - **DECLARES_METHOD** -> visual_script_client.vehicle_mechanics_blocks.VehicleMechanicEventsBlock._VehicleMechanicEventsBlock__subscribe (Runtime class dictionary)
- visual_script_client.vehicle_mechanics_blocks.OverheatGunEnum - **INHERITS** -> visual_script.type.VScriptEnum (Runtime class __bases__)
- visual_script_client.vehicle_mechanics_blocks.OverheatGunEnum - **DECLARES_METHOD** -> visual_script_client.vehicle_mechanics_blocks.OverheatGunEnum.slotType (Runtime class dictionary)
- visual_script_client.vehicle_mechanics_blocks.OverheatGunEnum - **DECLARES_METHOD** -> visual_script_client.vehicle_mechanics_blocks.OverheatGunEnum.vs_enum (Runtime class dictionary)
- visual_script_client.vehicle_mechanics_blocks.OverheatGunEnum - **DECLARES_METHOD** -> visual_script_client.vehicle_mechanics_blocks.OverheatGunEnum.vs_aspects (Runtime class dictionary)
- visual_script_client.vehicle_mechanics_blocks.OnTargetDesignatorState - **INHERITS** -> visual_script_client.vehicle_mechanics_common.VehicleMechanicStateEventsBlock (Runtime class __bases__)
- visual_script_client.vehicle_mechanics_blocks.OnTargetDesignatorState - **DECLARES_METHOD** -> visual_script_client.vehicle_mechanics_blocks.OnTargetDesignatorState._onStatePrepared (Runtime class dictionary)
- visual_script_client.vehicle_mechanics_blocks.OnTargetDesignatorState - **DECLARES_METHOD** -> visual_script_client.vehicle_mechanics_blocks.OnTargetDesignatorState._onStateObservation (Runtime class dictionary)
- visual_script_client.vehicle_mechanics_blocks.OnTargetDesignatorState - **DECLARES_METHOD** -> visual_script_client.vehicle_mechanics_blocks.OnTargetDesignatorState._OnTargetDesignatorState__updateState (Runtime class dictionary)
- visual_script_client.vehicle_mechanics_blocks.OnTargetDesignatorState - **DECLARES_METHOD** -> visual_script_client.vehicle_mechanics_blocks.OnTargetDesignatorState._getVehicleMechanicKey (Runtime class dictionary)
- visual_script_client.vehicle_mechanics_blocks.OnTargetDesignatorState - **DECLARES_METHOD** -> visual_script_client.vehicle_mechanics_blocks.OnTargetDesignatorState._onStateTransition (Runtime class dictionary)
- visual_script_client.vehicle_mechanics_blocks.OnLowChargeShotState - **INHERITS** -> visual_script_client.vehicle_mechanics_common.VehicleMechanicStateEventsBlock (Runtime class __bases__)
- visual_script_client.vehicle_mechanics_blocks.OnLowChargeShotState - **DECLARES_METHOD** -> visual_script_client.vehicle_mechanics_blocks.OnLowChargeShotState._onStatePrepared (Runtime class dictionary)
- visual_script_client.vehicle_mechanics_blocks.OnLowChargeShotState - **DECLARES_METHOD** -> visual_script_client.vehicle_mechanics_blocks.OnLowChargeShotState._getVehicleMechanicKey (Runtime class dictionary)
- visual_script_client.vehicle_mechanics_blocks.OnLowChargeShotState - **DECLARES_METHOD** -> visual_script_client.vehicle_mechanics_blocks.OnLowChargeShotState._OnLowChargeShotState__forwardStateToVSE (Runtime class dictionary)
- visual_script_client.vehicle_mechanics_blocks.OnLowChargeShotState - **DECLARES_METHOD** -> visual_script_client.vehicle_mechanics_blocks.OnLowChargeShotState._onStateObservation (Runtime class dictionary)
- visual_script_client.vehicle_mechanics_blocks.OnLowChargeShotState - **DECLARES_METHOD** -> visual_script_client.vehicle_mechanics_blocks.OnLowChargeShotState._onStateTransition (Runtime class dictionary)
- visual_script_client.vehicle_mechanics_blocks.AutoreloaderSurgeStateEnum - **INHERITS** -> visual_script.type.VScriptEnum (Runtime class __bases__)
- visual_script_client.vehicle_mechanics_blocks.AutoreloaderSurgeStateEnum - **DECLARES_METHOD** -> visual_script_client.vehicle_mechanics_blocks.AutoreloaderSurgeStateEnum.slotType (Runtime class dictionary)
- visual_script_client.vehicle_mechanics_blocks.AutoreloaderSurgeStateEnum - **DECLARES_METHOD** -> visual_script_client.vehicle_mechanics_blocks.AutoreloaderSurgeStateEnum.vs_enum (Runtime class dictionary)
- visual_script_client.vehicle_mechanics_blocks.AutoreloaderSurgeStateEnum - **DECLARES_METHOD** -> visual_script_client.vehicle_mechanics_blocks.AutoreloaderSurgeStateEnum.vs_aspects (Runtime class dictionary)