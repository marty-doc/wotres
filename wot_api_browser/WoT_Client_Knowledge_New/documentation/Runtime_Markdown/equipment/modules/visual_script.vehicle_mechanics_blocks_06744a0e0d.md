# visual_script.vehicle_mechanics_blocks

- **Source:** REPL
- **Source Status:** CONFIRMED
- **Topic:** Equipment and Consumables
- **Identifier:** REPL://module/visual_script.vehicle_mechanics_blocks
- **Objects:** 136
- **Updated:** 2026-12-02 11:23:35

## Objects

### visual_script.vehicle_mechanics_blocks

- Type: module
- Evidence Levels: CONFIRMED

**Representation:**

scripts/common/visual_script/vehicle_mechanics_blocks.pyc

**Attributes and Metadata (JSON):**

{
  "attribute_count": 54, 
  "attribute_names": [
    "ASPECT", 
    "AUTORELOADER_SURGE_STATE", 
    "AcceleratorStatus", 
    "AcceleratorStatusEnum", 
    "AutoreloaderSurgeStateEnum", 
    "BUSTLE_FEED_STATE", 
    "BustleFeedStateEnum", 
    "CONCENTRATION_MODE_STATE", 
    "ConcentrationModeStateEnum", 
    "GUN_LOCK_REASONS", 
    "HEATING_ZONES_GUN_STATE", 
    "HeatingZonesGunEnum", 
    "LowChargeShotReloadingState", 
    "LowChargeShotStateEnum", 
    "OVERHEAT_GAIN_STATE", 
    "OVERHEAT_GUN_STATE", 
    "OverheatGainStateEnum", 
    "OverheatGunEnum", 
    "PHASED_MECHANIC_STATE", 
    "POWER_MODE_STATE", 
    "PROPELLANT_GUN_STATE", 
    "PhasedMechanicStateEnum", 
    "PowerModeStateEnum", 
    "PropellantGunEnum", 
    "RECHARGEABLE_NITRO_STATE", 
    "RechargeableNitroStateEnum", 
    "SECONDARY_GUN_STATE", 
    "SHELL_PARAMS_SWITCHER_STATE", 
    "SIGHT_POINTER_STATE", 
    "STATIONARY_RELOAD_STATE", 
    "SecondaryGunStateEnum", 
    "ShellParamsSwitcherGunEnum", 
    "SightPointerStateEnum", 
    "StationaryReloadEnum", 
    "StationaryReloadLockEnum", 
    "TARGET_DESIGNATOR_STATE", 
    "TEMPERATURE_GUN_STATE", 
    "TargetDesignatorStateEnum", 
    "TemperatureGunEnum", 
    "VEHICLE_SIEGE_STATE", 
    "VScriptEnum", 
    "VehicleMechanicsMeta", 
    "VehicleMeta", 
    "VehicleSiegeStateEnum", 
    "WheeledDashDirection", 
    "WheeledDashDirectionEnum", 
    "absolute_import", 
    "typing"
  ]
}

**Additional Topics:** Vehicles

### visual_script.vehicle_mechanics_blocks.ASPECT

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

### visual_script.vehicle_mechanics_blocks.AUTORELOADER_SURGE_STATE

- Type: class
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "attribute_count": 22, 
  "attribute_names": [
    "CHARGING", 
    "IN_USE", 
    "MAX_CHARGES", 
    "UNAVAILABLE", 
    "_member_map_", 
    "_member_names_", 
    "_member_type_", 
    "_value2member_map_"
  ], 
  "bases": [
    "enum.IntEnum"
  ]
}

**Additional Topics:** Crew and Skills, Vehicles

### visual_script.vehicle_mechanics_blocks.AUTORELOADER_SURGE_STATE._member_type_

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
  "owner_class": "visual_script.vehicle_mechanics_blocks.AUTORELOADER_SURGE_STATE"
}

**Additional Topics:** Crew and Skills, Localization and Text, Vehicles

### visual_script.vehicle_mechanics_blocks.AcceleratorStatus

- Type: class
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "attribute_count": 22, 
  "attribute_names": [
    "BOTH", 
    "LEFT", 
    "NONE", 
    "RIGHT", 
    "_member_map_", 
    "_member_names_", 
    "_member_type_", 
    "_value2member_map_"
  ], 
  "bases": [
    "enum.IntEnum"
  ]
}

**Additional Topics:** Vehicles

### visual_script.vehicle_mechanics_blocks.AcceleratorStatus._member_type_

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
  "owner_class": "visual_script.vehicle_mechanics_blocks.AcceleratorStatus"
}

**Additional Topics:** Localization and Text, Vehicles

### visual_script.vehicle_mechanics_blocks.AcceleratorStatusEnum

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

**Additional Topics:** Vehicles

### visual_script.vehicle_mechanics_blocks.AcceleratorStatusEnum.slotType

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (cls)

**Attributes and Metadata (JSON):**

{
  "owner_class": "visual_script.vehicle_mechanics_blocks.AcceleratorStatusEnum"
}

**Additional Topics:** Vehicles

### visual_script.vehicle_mechanics_blocks.AcceleratorStatusEnum.vs_aspects

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (cls)

**Attributes and Metadata (JSON):**

{
  "owner_class": "visual_script.vehicle_mechanics_blocks.AcceleratorStatusEnum"
}

**Additional Topics:** Vehicles

### visual_script.vehicle_mechanics_blocks.AcceleratorStatusEnum.vs_enum

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (cls)

**Attributes and Metadata (JSON):**

{
  "owner_class": "visual_script.vehicle_mechanics_blocks.AcceleratorStatusEnum"
}

**Additional Topics:** Vehicles

### visual_script.vehicle_mechanics_blocks.AutoreloaderSurgeStateEnum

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

**Additional Topics:** Crew and Skills, Vehicles

### visual_script.vehicle_mechanics_blocks.AutoreloaderSurgeStateEnum.slotType

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (cls)

**Attributes and Metadata (JSON):**

{
  "owner_class": "visual_script.vehicle_mechanics_blocks.AutoreloaderSurgeStateEnum"
}

**Additional Topics:** Crew and Skills, Vehicles

### visual_script.vehicle_mechanics_blocks.AutoreloaderSurgeStateEnum.vs_aspects

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (cls)

**Attributes and Metadata (JSON):**

{
  "owner_class": "visual_script.vehicle_mechanics_blocks.AutoreloaderSurgeStateEnum"
}

**Additional Topics:** Crew and Skills, Vehicles

### visual_script.vehicle_mechanics_blocks.AutoreloaderSurgeStateEnum.vs_enum

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (cls)

**Attributes and Metadata (JSON):**

{
  "owner_class": "visual_script.vehicle_mechanics_blocks.AutoreloaderSurgeStateEnum"
}

**Additional Topics:** Crew and Skills, Vehicles

### visual_script.vehicle_mechanics_blocks.BUSTLE_FEED_STATE

- Type: class
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "attribute_count": 8, 
  "attribute_names": [
    "ACTIVATION", 
    "ACTIVE", 
    "DEACTIVATION", 
    "INACTIVE", 
    "_STATE_TO_NAME", 
    "toString"
  ], 
  "bases": []
}

**Additional Topics:** Vehicles

### visual_script.vehicle_mechanics_blocks.BUSTLE_FEED_STATE.toString

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (cls, value)

**Attributes and Metadata (JSON):**

{
  "owner_class": "visual_script.vehicle_mechanics_blocks.BUSTLE_FEED_STATE"
}

**Additional Topics:** Vehicles

### visual_script.vehicle_mechanics_blocks.BustleFeedStateEnum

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

**Additional Topics:** Vehicles

### visual_script.vehicle_mechanics_blocks.BustleFeedStateEnum.slotType

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (cls)

**Attributes and Metadata (JSON):**

{
  "owner_class": "visual_script.vehicle_mechanics_blocks.BustleFeedStateEnum"
}

**Additional Topics:** Vehicles

### visual_script.vehicle_mechanics_blocks.BustleFeedStateEnum.vs_aspects

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (cls)

**Attributes and Metadata (JSON):**

{
  "owner_class": "visual_script.vehicle_mechanics_blocks.BustleFeedStateEnum"
}

**Additional Topics:** Vehicles

### visual_script.vehicle_mechanics_blocks.BustleFeedStateEnum.vs_enum

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (cls)

**Attributes and Metadata (JSON):**

{
  "owner_class": "visual_script.vehicle_mechanics_blocks.BustleFeedStateEnum"
}

**Additional Topics:** Vehicles

### visual_script.vehicle_mechanics_blocks.CONCENTRATION_MODE_STATE

- Type: class
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "attribute_count": 9, 
  "attribute_names": [
    "ACTIVE", 
    "COOLDOWN", 
    "DEPLOYING", 
    "DISABLED", 
    "IDLE", 
    "READY", 
    "toString"
  ], 
  "bases": []
}

**Additional Topics:** Battle Modes and Scenarios, Vehicles

### visual_script.vehicle_mechanics_blocks.CONCENTRATION_MODE_STATE.toString

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (cls, value)

**Attributes and Metadata (JSON):**

{
  "owner_class": "visual_script.vehicle_mechanics_blocks.CONCENTRATION_MODE_STATE"
}

**Additional Topics:** Battle Modes and Scenarios, Vehicles

### visual_script.vehicle_mechanics_blocks.ConcentrationModeStateEnum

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

**Additional Topics:** Battle Modes and Scenarios, Vehicles

### visual_script.vehicle_mechanics_blocks.ConcentrationModeStateEnum.slotType

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (cls)

**Attributes and Metadata (JSON):**

{
  "owner_class": "visual_script.vehicle_mechanics_blocks.ConcentrationModeStateEnum"
}

**Additional Topics:** Battle Modes and Scenarios, Vehicles

### visual_script.vehicle_mechanics_blocks.ConcentrationModeStateEnum.vs_aspects

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (cls)

**Attributes and Metadata (JSON):**

{
  "owner_class": "visual_script.vehicle_mechanics_blocks.ConcentrationModeStateEnum"
}

**Additional Topics:** Battle Modes and Scenarios, Vehicles

### visual_script.vehicle_mechanics_blocks.ConcentrationModeStateEnum.vs_enum

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (cls)

**Attributes and Metadata (JSON):**

{
  "owner_class": "visual_script.vehicle_mechanics_blocks.ConcentrationModeStateEnum"
}

**Additional Topics:** Battle Modes and Scenarios, Vehicles

### visual_script.vehicle_mechanics_blocks.GUN_LOCK_REASONS

- Type: class
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "attribute_count": 9, 
  "attribute_names": [
    "DEATH_ZONE", 
    "NONE", 
    "OVERTURN", 
    "TELEPORTING", 
    "TURRET_ROTATOR_DESTROYED", 
    "UNDER_PRESSURE", 
    "UNDER_WATER"
  ], 
  "bases": []
}

**Additional Topics:** Vehicles

### visual_script.vehicle_mechanics_blocks.HEATING_ZONES_GUN_STATE

- Type: class
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "attribute_count": 10, 
  "attribute_names": [
    "ALL", 
    "HIGH", 
    "IDLE", 
    "LOW", 
    "MEDIUM", 
    "toString"
  ], 
  "bases": [
    "__builtin__.object"
  ]
}

**Additional Topics:** Maps and Environment, Vehicles

### visual_script.vehicle_mechanics_blocks.HEATING_ZONES_GUN_STATE.toString

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (cls, value)

**Attributes and Metadata (JSON):**

{
  "owner_class": "visual_script.vehicle_mechanics_blocks.HEATING_ZONES_GUN_STATE"
}

**Additional Topics:** Maps and Environment, Vehicles

### visual_script.vehicle_mechanics_blocks.HeatingZonesGunEnum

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

**Additional Topics:** Maps and Environment, Vehicles

### visual_script.vehicle_mechanics_blocks.HeatingZonesGunEnum.slotType

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (cls)

**Attributes and Metadata (JSON):**

{
  "owner_class": "visual_script.vehicle_mechanics_blocks.HeatingZonesGunEnum"
}

**Additional Topics:** Maps and Environment, Vehicles

### visual_script.vehicle_mechanics_blocks.HeatingZonesGunEnum.vs_aspects

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (cls)

**Attributes and Metadata (JSON):**

{
  "owner_class": "visual_script.vehicle_mechanics_blocks.HeatingZonesGunEnum"
}

**Additional Topics:** Maps and Environment, Vehicles

### visual_script.vehicle_mechanics_blocks.HeatingZonesGunEnum.vs_enum

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (cls)

**Attributes and Metadata (JSON):**

{
  "owner_class": "visual_script.vehicle_mechanics_blocks.HeatingZonesGunEnum"
}

**Additional Topics:** Maps and Environment, Vehicles

### visual_script.vehicle_mechanics_blocks.LowChargeShotReloadingState

- Type: class
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "attribute_count": 11, 
  "attribute_names": [
    "ALMOST_FINISHED", 
    "EMPTY", 
    "FULL_CHARGE", 
    "INITIAL_RELOAD", 
    "LOW_CHARGE", 
    "NONE", 
    "QUICK_RELOAD"
  ], 
  "bases": [
    "__builtin__.object"
  ]
}

**Additional Topics:** Vehicles

### visual_script.vehicle_mechanics_blocks.LowChargeShotStateEnum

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

**Additional Topics:** Vehicles

### visual_script.vehicle_mechanics_blocks.LowChargeShotStateEnum.slotType

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (cls)

**Attributes and Metadata (JSON):**

{
  "owner_class": "visual_script.vehicle_mechanics_blocks.LowChargeShotStateEnum"
}

**Additional Topics:** Vehicles

### visual_script.vehicle_mechanics_blocks.LowChargeShotStateEnum.vs_aspects

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (cls)

**Attributes and Metadata (JSON):**

{
  "owner_class": "visual_script.vehicle_mechanics_blocks.LowChargeShotStateEnum"
}

**Additional Topics:** Vehicles

### visual_script.vehicle_mechanics_blocks.LowChargeShotStateEnum.vs_enum

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (cls)

**Attributes and Metadata (JSON):**

{
  "owner_class": "visual_script.vehicle_mechanics_blocks.LowChargeShotStateEnum"
}

**Additional Topics:** Vehicles

### visual_script.vehicle_mechanics_blocks.OVERHEAT_GAIN_STATE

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

**Additional Topics:** Vehicles

### visual_script.vehicle_mechanics_blocks.OVERHEAT_GAIN_STATE._member_type_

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
  "owner_class": "visual_script.vehicle_mechanics_blocks.OVERHEAT_GAIN_STATE"
}

**Additional Topics:** Localization and Text, Vehicles

### visual_script.vehicle_mechanics_blocks.OVERHEAT_GUN_STATE

- Type: class
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "attribute_count": 7, 
  "attribute_names": [
    "IDLE", 
    "OVERHEATING", 
    "WARNING"
  ], 
  "bases": [
    "__builtin__.object"
  ]
}

**Additional Topics:** Vehicles

### visual_script.vehicle_mechanics_blocks.OverheatGainStateEnum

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

**Additional Topics:** Vehicles

### visual_script.vehicle_mechanics_blocks.OverheatGainStateEnum.slotType

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (cls)

**Attributes and Metadata (JSON):**

{
  "owner_class": "visual_script.vehicle_mechanics_blocks.OverheatGainStateEnum"
}

**Additional Topics:** Vehicles

### visual_script.vehicle_mechanics_blocks.OverheatGainStateEnum.vs_aspects

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (cls)

**Attributes and Metadata (JSON):**

{
  "owner_class": "visual_script.vehicle_mechanics_blocks.OverheatGainStateEnum"
}

**Additional Topics:** Vehicles

### visual_script.vehicle_mechanics_blocks.OverheatGainStateEnum.vs_enum

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (cls)

**Attributes and Metadata (JSON):**

{
  "owner_class": "visual_script.vehicle_mechanics_blocks.OverheatGainStateEnum"
}

**Additional Topics:** Vehicles

### visual_script.vehicle_mechanics_blocks.OverheatGunEnum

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

**Additional Topics:** Vehicles

### visual_script.vehicle_mechanics_blocks.OverheatGunEnum.slotType

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (cls)

**Attributes and Metadata (JSON):**

{
  "owner_class": "visual_script.vehicle_mechanics_blocks.OverheatGunEnum"
}

**Additional Topics:** Vehicles

### visual_script.vehicle_mechanics_blocks.OverheatGunEnum.vs_aspects

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (cls)

**Attributes and Metadata (JSON):**

{
  "owner_class": "visual_script.vehicle_mechanics_blocks.OverheatGunEnum"
}

**Additional Topics:** Vehicles

### visual_script.vehicle_mechanics_blocks.OverheatGunEnum.vs_enum

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (cls)

**Attributes and Metadata (JSON):**

{
  "owner_class": "visual_script.vehicle_mechanics_blocks.OverheatGunEnum"
}

**Additional Topics:** Vehicles

### visual_script.vehicle_mechanics_blocks.PHASED_MECHANIC_STATE

- Type: class
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "attribute_count": 10, 
  "attribute_names": [
    "ACTIVE", 
    "DEPLOYING", 
    "DISABLED", 
    "EMPTY", 
    "NOT_RUNNING", 
    "PREPARING", 
    "READY", 
    "toString"
  ], 
  "bases": []
}

**Additional Topics:** Vehicles

### visual_script.vehicle_mechanics_blocks.PHASED_MECHANIC_STATE.toString

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (cls, value)

**Attributes and Metadata (JSON):**

{
  "owner_class": "visual_script.vehicle_mechanics_blocks.PHASED_MECHANIC_STATE"
}

**Additional Topics:** Vehicles

### visual_script.vehicle_mechanics_blocks.POWER_MODE_STATE

- Type: class
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "attribute_count": 8, 
  "attribute_names": [
    "ACTIVE", 
    "ACTIVE_MODES", 
    "MAX_MODE", 
    "NOT_ACTIVE", 
    "PREPARING", 
    "STATIC_MODES"
  ], 
  "bases": []
}

**Additional Topics:** Battle Modes and Scenarios, Vehicles

### visual_script.vehicle_mechanics_blocks.PROPELLANT_GUN_STATE

- Type: class
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "attribute_count": 9, 
  "attribute_names": [
    "CHARGING", 
    "DISCHARGING", 
    "IDLE", 
    "PAUSE", 
    "STATIC_STATES", 
    "_STATE_TO_NAME", 
    "toString"
  ], 
  "bases": []
}

**Additional Topics:** Vehicles

### visual_script.vehicle_mechanics_blocks.PROPELLANT_GUN_STATE.toString

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (cls, value)

**Attributes and Metadata (JSON):**

{
  "owner_class": "visual_script.vehicle_mechanics_blocks.PROPELLANT_GUN_STATE"
}

**Additional Topics:** Vehicles

### visual_script.vehicle_mechanics_blocks.PhasedMechanicStateEnum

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

**Additional Topics:** Vehicles

### visual_script.vehicle_mechanics_blocks.PhasedMechanicStateEnum.slotType

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (cls)

**Attributes and Metadata (JSON):**

{
  "owner_class": "visual_script.vehicle_mechanics_blocks.PhasedMechanicStateEnum"
}

**Additional Topics:** Vehicles

### visual_script.vehicle_mechanics_blocks.PhasedMechanicStateEnum.vs_aspects

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (cls)

**Attributes and Metadata (JSON):**

{
  "owner_class": "visual_script.vehicle_mechanics_blocks.PhasedMechanicStateEnum"
}

**Additional Topics:** Vehicles

### visual_script.vehicle_mechanics_blocks.PhasedMechanicStateEnum.vs_enum

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (cls)

**Attributes and Metadata (JSON):**

{
  "owner_class": "visual_script.vehicle_mechanics_blocks.PhasedMechanicStateEnum"
}

**Additional Topics:** Vehicles

### visual_script.vehicle_mechanics_blocks.PowerModeStateEnum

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

**Additional Topics:** Battle Modes and Scenarios, Vehicles

### visual_script.vehicle_mechanics_blocks.PowerModeStateEnum.slotType

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (cls)

**Attributes and Metadata (JSON):**

{
  "owner_class": "visual_script.vehicle_mechanics_blocks.PowerModeStateEnum"
}

**Additional Topics:** Battle Modes and Scenarios, Vehicles

### visual_script.vehicle_mechanics_blocks.PowerModeStateEnum.vs_aspects

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (cls)

**Attributes and Metadata (JSON):**

{
  "owner_class": "visual_script.vehicle_mechanics_blocks.PowerModeStateEnum"
}

**Additional Topics:** Battle Modes and Scenarios, Vehicles

### visual_script.vehicle_mechanics_blocks.PowerModeStateEnum.vs_enum

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (cls)

**Attributes and Metadata (JSON):**

{
  "owner_class": "visual_script.vehicle_mechanics_blocks.PowerModeStateEnum"
}

**Additional Topics:** Battle Modes and Scenarios, Vehicles

### visual_script.vehicle_mechanics_blocks.PropellantGunEnum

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

**Additional Topics:** Vehicles

### visual_script.vehicle_mechanics_blocks.PropellantGunEnum.slotType

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (cls)

**Attributes and Metadata (JSON):**

{
  "owner_class": "visual_script.vehicle_mechanics_blocks.PropellantGunEnum"
}

**Additional Topics:** Vehicles

### visual_script.vehicle_mechanics_blocks.PropellantGunEnum.vs_aspects

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (cls)

**Attributes and Metadata (JSON):**

{
  "owner_class": "visual_script.vehicle_mechanics_blocks.PropellantGunEnum"
}

**Additional Topics:** Vehicles

### visual_script.vehicle_mechanics_blocks.PropellantGunEnum.vs_enum

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (cls)

**Attributes and Metadata (JSON):**

{
  "owner_class": "visual_script.vehicle_mechanics_blocks.PropellantGunEnum"
}

**Additional Topics:** Vehicles

### visual_script.vehicle_mechanics_blocks.RECHARGEABLE_NITRO_STATE

- Type: class
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "attribute_count": 13, 
  "attribute_names": [
    "ACTIVE", 
    "ACTIVE_STATES", 
    "DEPLETING", 
    "DEPLOYING", 
    "DISABLED", 
    "NOT_RUNNING", 
    "PREPARING", 
    "PRIMED", 
    "READY", 
    "READY_STATES", 
    "toString"
  ], 
  "bases": []
}

**Additional Topics:** Vehicles

### visual_script.vehicle_mechanics_blocks.RECHARGEABLE_NITRO_STATE.toString

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (cls, value)

**Attributes and Metadata (JSON):**

{
  "owner_class": "visual_script.vehicle_mechanics_blocks.RECHARGEABLE_NITRO_STATE"
}

**Additional Topics:** Vehicles

### visual_script.vehicle_mechanics_blocks.RechargeableNitroStateEnum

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

**Additional Topics:** Vehicles

### visual_script.vehicle_mechanics_blocks.RechargeableNitroStateEnum.slotType

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (cls)

**Attributes and Metadata (JSON):**

{
  "owner_class": "visual_script.vehicle_mechanics_blocks.RechargeableNitroStateEnum"
}

**Additional Topics:** Vehicles

### visual_script.vehicle_mechanics_blocks.RechargeableNitroStateEnum.vs_aspects

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (cls)

**Attributes and Metadata (JSON):**

{
  "owner_class": "visual_script.vehicle_mechanics_blocks.RechargeableNitroStateEnum"
}

**Additional Topics:** Vehicles

### visual_script.vehicle_mechanics_blocks.RechargeableNitroStateEnum.vs_enum

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (cls)

**Attributes and Metadata (JSON):**

{
  "owner_class": "visual_script.vehicle_mechanics_blocks.RechargeableNitroStateEnum"
}

**Additional Topics:** Vehicles

### visual_script.vehicle_mechanics_blocks.SECONDARY_GUN_STATE

- Type: class
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "attribute_count": 8, 
  "attribute_names": [
    "ACTIVE", 
    "COOLDOWN", 
    "DISABLED", 
    "IDLE", 
    "READY", 
    "toString"
  ], 
  "bases": []
}

**Additional Topics:** Vehicles

### visual_script.vehicle_mechanics_blocks.SECONDARY_GUN_STATE.toString

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (cls, value)

**Attributes and Metadata (JSON):**

{
  "owner_class": "visual_script.vehicle_mechanics_blocks.SECONDARY_GUN_STATE"
}

**Additional Topics:** Vehicles

### visual_script.vehicle_mechanics_blocks.SHELL_PARAMS_SWITCHER_STATE

- Type: class
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "attribute_count": 10, 
  "attribute_names": [
    "ACTIVE_STATES_ALL", 
    "CHARGED", 
    "NOT_CHARGED", 
    "SWITCHING_OFF", 
    "SWITCHING_ON", 
    "SWITCHING_STATES", 
    "_IDX_TO_NAME", 
    "toString"
  ], 
  "bases": []
}

**Additional Topics:** Ballistics and Shells, Vehicles

### visual_script.vehicle_mechanics_blocks.SHELL_PARAMS_SWITCHER_STATE.toString

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (cls, value)

**Attributes and Metadata (JSON):**

{
  "owner_class": "visual_script.vehicle_mechanics_blocks.SHELL_PARAMS_SWITCHER_STATE"
}

**Additional Topics:** Ballistics and Shells, Vehicles

### visual_script.vehicle_mechanics_blocks.SIGHT_POINTER_STATE

- Type: class
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "attribute_count": 23, 
  "attribute_names": [
    "ACTIVE", 
    "COOLDOWN", 
    "DISABLED", 
    "PREPARING", 
    "READY", 
    "_member_map_", 
    "_member_names_", 
    "_member_type_", 
    "_value2member_map_"
  ], 
  "bases": [
    "enum.IntEnum"
  ]
}

**Additional Topics:** Vehicles

### visual_script.vehicle_mechanics_blocks.SIGHT_POINTER_STATE._member_type_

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
  "owner_class": "visual_script.vehicle_mechanics_blocks.SIGHT_POINTER_STATE"
}

**Additional Topics:** Localization and Text, Vehicles

### visual_script.vehicle_mechanics_blocks.STATIONARY_RELOAD_STATE

- Type: class
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "attribute_count": 10, 
  "attribute_names": [
    "FINISHING", 
    "FIXING_GUN", 
    "IDLE", 
    "PREPARING", 
    "RELOADING", 
    "TO_RELOADING_STATES", 
    "TRANSITION_STATES", 
    "toString"
  ], 
  "bases": []
}

**Additional Topics:** Vehicles

### visual_script.vehicle_mechanics_blocks.STATIONARY_RELOAD_STATE.toString

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (cls, value)

**Attributes and Metadata (JSON):**

{
  "owner_class": "visual_script.vehicle_mechanics_blocks.STATIONARY_RELOAD_STATE"
}

**Additional Topics:** Vehicles

### visual_script.vehicle_mechanics_blocks.SecondaryGunStateEnum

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

**Additional Topics:** Vehicles

### visual_script.vehicle_mechanics_blocks.SecondaryGunStateEnum.slotType

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (cls)

**Attributes and Metadata (JSON):**

{
  "owner_class": "visual_script.vehicle_mechanics_blocks.SecondaryGunStateEnum"
}

**Additional Topics:** Vehicles

### visual_script.vehicle_mechanics_blocks.SecondaryGunStateEnum.vs_aspects

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (cls)

**Attributes and Metadata (JSON):**

{
  "owner_class": "visual_script.vehicle_mechanics_blocks.SecondaryGunStateEnum"
}

**Additional Topics:** Vehicles

### visual_script.vehicle_mechanics_blocks.SecondaryGunStateEnum.vs_enum

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (cls)

**Attributes and Metadata (JSON):**

{
  "owner_class": "visual_script.vehicle_mechanics_blocks.SecondaryGunStateEnum"
}

**Additional Topics:** Vehicles

### visual_script.vehicle_mechanics_blocks.ShellParamsSwitcherGunEnum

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

**Additional Topics:** Ballistics and Shells, Vehicles

### visual_script.vehicle_mechanics_blocks.ShellParamsSwitcherGunEnum.slotType

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (cls)

**Attributes and Metadata (JSON):**

{
  "owner_class": "visual_script.vehicle_mechanics_blocks.ShellParamsSwitcherGunEnum"
}

**Additional Topics:** Ballistics and Shells, Vehicles

### visual_script.vehicle_mechanics_blocks.ShellParamsSwitcherGunEnum.vs_aspects

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (cls)

**Attributes and Metadata (JSON):**

{
  "owner_class": "visual_script.vehicle_mechanics_blocks.ShellParamsSwitcherGunEnum"
}

**Additional Topics:** Ballistics and Shells, Vehicles

### visual_script.vehicle_mechanics_blocks.ShellParamsSwitcherGunEnum.vs_enum

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (cls)

**Attributes and Metadata (JSON):**

{
  "owner_class": "visual_script.vehicle_mechanics_blocks.ShellParamsSwitcherGunEnum"
}

**Additional Topics:** Ballistics and Shells, Vehicles

### visual_script.vehicle_mechanics_blocks.SightPointerStateEnum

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

**Additional Topics:** Vehicles

### visual_script.vehicle_mechanics_blocks.SightPointerStateEnum.slotType

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (cls)

**Attributes and Metadata (JSON):**

{
  "owner_class": "visual_script.vehicle_mechanics_blocks.SightPointerStateEnum"
}

**Additional Topics:** Vehicles

### visual_script.vehicle_mechanics_blocks.SightPointerStateEnum.vs_aspects

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (cls)

**Attributes and Metadata (JSON):**

{
  "owner_class": "visual_script.vehicle_mechanics_blocks.SightPointerStateEnum"
}

**Additional Topics:** Vehicles

### visual_script.vehicle_mechanics_blocks.SightPointerStateEnum.vs_enum

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (cls)

**Attributes and Metadata (JSON):**

{
  "owner_class": "visual_script.vehicle_mechanics_blocks.SightPointerStateEnum"
}

**Additional Topics:** Vehicles

### visual_script.vehicle_mechanics_blocks.StationaryReloadEnum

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

**Additional Topics:** Vehicles

### visual_script.vehicle_mechanics_blocks.StationaryReloadEnum.slotType

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (cls)

**Attributes and Metadata (JSON):**

{
  "owner_class": "visual_script.vehicle_mechanics_blocks.StationaryReloadEnum"
}

**Additional Topics:** Vehicles

### visual_script.vehicle_mechanics_blocks.StationaryReloadEnum.vs_aspects

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (cls)

**Attributes and Metadata (JSON):**

{
  "owner_class": "visual_script.vehicle_mechanics_blocks.StationaryReloadEnum"
}

**Additional Topics:** Vehicles

### visual_script.vehicle_mechanics_blocks.StationaryReloadEnum.vs_enum

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (cls)

**Attributes and Metadata (JSON):**

{
  "owner_class": "visual_script.vehicle_mechanics_blocks.StationaryReloadEnum"
}

**Additional Topics:** Vehicles

### visual_script.vehicle_mechanics_blocks.StationaryReloadLockEnum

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

**Additional Topics:** Vehicles

### visual_script.vehicle_mechanics_blocks.StationaryReloadLockEnum.slotType

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (cls)

**Attributes and Metadata (JSON):**

{
  "owner_class": "visual_script.vehicle_mechanics_blocks.StationaryReloadLockEnum"
}

**Additional Topics:** Vehicles

### visual_script.vehicle_mechanics_blocks.StationaryReloadLockEnum.vs_aspects

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (cls)

**Attributes and Metadata (JSON):**

{
  "owner_class": "visual_script.vehicle_mechanics_blocks.StationaryReloadLockEnum"
}

**Additional Topics:** Vehicles

### visual_script.vehicle_mechanics_blocks.StationaryReloadLockEnum.vs_enum

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (cls)

**Attributes and Metadata (JSON):**

{
  "owner_class": "visual_script.vehicle_mechanics_blocks.StationaryReloadLockEnum"
}

**Additional Topics:** Vehicles

### visual_script.vehicle_mechanics_blocks.TARGET_DESIGNATOR_STATE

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

**Additional Topics:** Vehicles

### visual_script.vehicle_mechanics_blocks.TEMPERATURE_GUN_STATE

- Type: class
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "attribute_count": 5, 
  "attribute_names": [
    "COOLING_DELAY", 
    "COOLING_STATES", 
    "STATIC_STATES"
  ], 
  "bases": [
    "constants.TEMPERATURE_MECHANIC_STATE"
  ]
}

**Additional Topics:** Vehicles

### visual_script.vehicle_mechanics_blocks.TargetDesignatorStateEnum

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

**Additional Topics:** Vehicles

### visual_script.vehicle_mechanics_blocks.TargetDesignatorStateEnum.slotType

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (cls)

**Attributes and Metadata (JSON):**

{
  "owner_class": "visual_script.vehicle_mechanics_blocks.TargetDesignatorStateEnum"
}

**Additional Topics:** Vehicles

### visual_script.vehicle_mechanics_blocks.TargetDesignatorStateEnum.vs_aspects

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (cls)

**Attributes and Metadata (JSON):**

{
  "owner_class": "visual_script.vehicle_mechanics_blocks.TargetDesignatorStateEnum"
}

**Additional Topics:** Vehicles

### visual_script.vehicle_mechanics_blocks.TargetDesignatorStateEnum.vs_enum

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (cls)

**Attributes and Metadata (JSON):**

{
  "owner_class": "visual_script.vehicle_mechanics_blocks.TargetDesignatorStateEnum"
}

**Additional Topics:** Vehicles

### visual_script.vehicle_mechanics_blocks.TemperatureGunEnum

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

**Additional Topics:** Vehicles

### visual_script.vehicle_mechanics_blocks.TemperatureGunEnum.slotType

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (cls)

**Attributes and Metadata (JSON):**

{
  "owner_class": "visual_script.vehicle_mechanics_blocks.TemperatureGunEnum"
}

**Additional Topics:** Vehicles

### visual_script.vehicle_mechanics_blocks.TemperatureGunEnum.vs_aspects

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (cls)

**Attributes and Metadata (JSON):**

{
  "owner_class": "visual_script.vehicle_mechanics_blocks.TemperatureGunEnum"
}

**Additional Topics:** Vehicles

### visual_script.vehicle_mechanics_blocks.TemperatureGunEnum.vs_enum

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (cls)

**Attributes and Metadata (JSON):**

{
  "owner_class": "visual_script.vehicle_mechanics_blocks.TemperatureGunEnum"
}

**Additional Topics:** Vehicles

### visual_script.vehicle_mechanics_blocks.VEHICLE_SIEGE_STATE

- Type: class
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "attribute_count": 14, 
  "attribute_names": [
    "DEFAULT_MODE", 
    "DISABLED", 
    "ENABLED", 
    "PERSISTENT", 
    "PILLBOX_ENABLED", 
    "SIEGE_MODE", 
    "SWITCHING", 
    "SWITCHING_OFF", 
    "SWITCHING_ON", 
    "getMode", 
    "isEnabled", 
    "toString"
  ], 
  "bases": []
}

**Additional Topics:** Vehicles

### visual_script.vehicle_mechanics_blocks.VEHICLE_SIEGE_STATE.getMode

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (cls, siegeState)

**Attributes and Metadata (JSON):**

{
  "owner_class": "visual_script.vehicle_mechanics_blocks.VEHICLE_SIEGE_STATE"
}

**Additional Topics:** Battle Modes and Scenarios, Vehicles

### visual_script.vehicle_mechanics_blocks.VEHICLE_SIEGE_STATE.isEnabled

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (cls, siegeState)

**Attributes and Metadata (JSON):**

{
  "owner_class": "visual_script.vehicle_mechanics_blocks.VEHICLE_SIEGE_STATE"
}

**Additional Topics:** Vehicles

### visual_script.vehicle_mechanics_blocks.VEHICLE_SIEGE_STATE.toString

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (cls, siegeState)

**Attributes and Metadata (JSON):**

{
  "owner_class": "visual_script.vehicle_mechanics_blocks.VEHICLE_SIEGE_STATE"
}

**Additional Topics:** Vehicles

### visual_script.vehicle_mechanics_blocks.VScriptEnum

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

**Additional Topics:** Vehicles

### visual_script.vehicle_mechanics_blocks.VScriptEnum._vs_collectEnumEntries

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (cls)

**Attributes and Metadata (JSON):**

{
  "owner_class": "visual_script.vehicle_mechanics_blocks.VScriptEnum"
}

**Additional Topics:** Vehicles

### visual_script.vehicle_mechanics_blocks.VScriptEnum.slotType

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (cls)

**Attributes and Metadata (JSON):**

{
  "owner_class": "visual_script.vehicle_mechanics_blocks.VScriptEnum"
}

**Additional Topics:** Vehicles

### visual_script.vehicle_mechanics_blocks.VScriptEnum.vs_aspects

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (cls)

**Attributes and Metadata (JSON):**

{
  "owner_class": "visual_script.vehicle_mechanics_blocks.VScriptEnum"
}

**Additional Topics:** Vehicles

### visual_script.vehicle_mechanics_blocks.VScriptEnum.vs_enum

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (cls)

**Attributes and Metadata (JSON):**

{
  "owner_class": "visual_script.vehicle_mechanics_blocks.VScriptEnum"
}

**Additional Topics:** Vehicles

### visual_script.vehicle_mechanics_blocks.VScriptEnum.vs_name

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (cls)

**Attributes and Metadata (JSON):**

{
  "owner_class": "visual_script.vehicle_mechanics_blocks.VScriptEnum"
}

**Additional Topics:** Vehicles

### visual_script.vehicle_mechanics_blocks.VehicleMechanicsMeta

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

**Additional Topics:** Vehicles

### visual_script.vehicle_mechanics_blocks.VehicleMechanicsMeta.blockCategory

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (cls)

**Attributes and Metadata (JSON):**

{
  "owner_class": "visual_script.vehicle_mechanics_blocks.VehicleMechanicsMeta"
}

**Additional Topics:** Vehicles

### visual_script.vehicle_mechanics_blocks.VehicleMeta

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

### visual_script.vehicle_mechanics_blocks.VehicleMeta.blockCategory

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (cls)

**Attributes and Metadata (JSON):**

{
  "owner_class": "visual_script.vehicle_mechanics_blocks.VehicleMeta"
}

**Additional Topics:** Vehicles

### visual_script.vehicle_mechanics_blocks.VehicleMeta.blockColor

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (cls)

**Attributes and Metadata (JSON):**

{
  "owner_class": "visual_script.vehicle_mechanics_blocks.VehicleMeta"
}

**Additional Topics:** Vehicles

### visual_script.vehicle_mechanics_blocks.VehicleMeta.blockIcon

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (cls)

**Attributes and Metadata (JSON):**

{
  "owner_class": "visual_script.vehicle_mechanics_blocks.VehicleMeta"
}

**Additional Topics:** Vehicles

### visual_script.vehicle_mechanics_blocks.VehicleSiegeStateEnum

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

**Additional Topics:** Vehicles

### visual_script.vehicle_mechanics_blocks.VehicleSiegeStateEnum.slotType

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (cls)

**Attributes and Metadata (JSON):**

{
  "owner_class": "visual_script.vehicle_mechanics_blocks.VehicleSiegeStateEnum"
}

**Additional Topics:** Vehicles

### visual_script.vehicle_mechanics_blocks.VehicleSiegeStateEnum.vs_aspects

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (cls)

**Attributes and Metadata (JSON):**

{
  "owner_class": "visual_script.vehicle_mechanics_blocks.VehicleSiegeStateEnum"
}

**Additional Topics:** Vehicles

### visual_script.vehicle_mechanics_blocks.VehicleSiegeStateEnum.vs_enum

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (cls)

**Attributes and Metadata (JSON):**

{
  "owner_class": "visual_script.vehicle_mechanics_blocks.VehicleSiegeStateEnum"
}

**Additional Topics:** Vehicles

### visual_script.vehicle_mechanics_blocks.WheeledDashDirection

- Type: class
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "attribute_count": 21, 
  "attribute_names": [
    "BACKWARD", 
    "FORWARD", 
    "NONE", 
    "_member_map_", 
    "_member_names_", 
    "_member_type_", 
    "_value2member_map_"
  ], 
  "bases": [
    "enum.IntEnum"
  ]
}

**Additional Topics:** Vehicles

### visual_script.vehicle_mechanics_blocks.WheeledDashDirection._member_type_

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
  "owner_class": "visual_script.vehicle_mechanics_blocks.WheeledDashDirection"
}

**Additional Topics:** Localization and Text, Vehicles

### visual_script.vehicle_mechanics_blocks.WheeledDashDirectionEnum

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

**Additional Topics:** Vehicles

### visual_script.vehicle_mechanics_blocks.WheeledDashDirectionEnum.slotType

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (cls)

**Attributes and Metadata (JSON):**

{
  "owner_class": "visual_script.vehicle_mechanics_blocks.WheeledDashDirectionEnum"
}

**Additional Topics:** Vehicles

### visual_script.vehicle_mechanics_blocks.WheeledDashDirectionEnum.vs_aspects

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (cls)

**Attributes and Metadata (JSON):**

{
  "owner_class": "visual_script.vehicle_mechanics_blocks.WheeledDashDirectionEnum"
}

**Additional Topics:** Vehicles

### visual_script.vehicle_mechanics_blocks.WheeledDashDirectionEnum.vs_enum

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (cls)

**Attributes and Metadata (JSON):**

{
  "owner_class": "visual_script.vehicle_mechanics_blocks.WheeledDashDirectionEnum"
}

**Additional Topics:** Vehicles

## Relationships

- visual_script.vehicle_mechanics_blocks.AUTORELOADER_SURGE_STATE - **INHERITS** -> enum.IntEnum (Runtime class __bases__)
- visual_script.vehicle_mechanics_blocks.AUTORELOADER_SURGE_STATE - **DECLARES_METHOD** -> visual_script.vehicle_mechanics_blocks.AUTORELOADER_SURGE_STATE._member_type_ (Runtime class dictionary)
- visual_script.vehicle_mechanics_blocks.StationaryReloadLockEnum - **INHERITS** -> visual_script.type.VScriptEnum (Runtime class __bases__)
- visual_script.vehicle_mechanics_blocks.StationaryReloadLockEnum - **DECLARES_METHOD** -> visual_script.vehicle_mechanics_blocks.StationaryReloadLockEnum.slotType (Runtime class dictionary)
- visual_script.vehicle_mechanics_blocks.StationaryReloadLockEnum - **DECLARES_METHOD** -> visual_script.vehicle_mechanics_blocks.StationaryReloadLockEnum.vs_enum (Runtime class dictionary)
- visual_script.vehicle_mechanics_blocks.StationaryReloadLockEnum - **DECLARES_METHOD** -> visual_script.vehicle_mechanics_blocks.StationaryReloadLockEnum.vs_aspects (Runtime class dictionary)
- visual_script.vehicle_mechanics_blocks.OverheatGunEnum - **INHERITS** -> visual_script.type.VScriptEnum (Runtime class __bases__)
- visual_script.vehicle_mechanics_blocks.OverheatGunEnum - **DECLARES_METHOD** -> visual_script.vehicle_mechanics_blocks.OverheatGunEnum.slotType (Runtime class dictionary)
- visual_script.vehicle_mechanics_blocks.OverheatGunEnum - **DECLARES_METHOD** -> visual_script.vehicle_mechanics_blocks.OverheatGunEnum.vs_enum (Runtime class dictionary)
- visual_script.vehicle_mechanics_blocks.OverheatGunEnum - **DECLARES_METHOD** -> visual_script.vehicle_mechanics_blocks.OverheatGunEnum.vs_aspects (Runtime class dictionary)
- visual_script.vehicle_mechanics_blocks.RECHARGEABLE_NITRO_STATE - **DECLARES_METHOD** -> visual_script.vehicle_mechanics_blocks.RECHARGEABLE_NITRO_STATE.toString (Runtime class dictionary)
- visual_script.vehicle_mechanics_blocks.SHELL_PARAMS_SWITCHER_STATE - **DECLARES_METHOD** -> visual_script.vehicle_mechanics_blocks.SHELL_PARAMS_SWITCHER_STATE.toString (Runtime class dictionary)
- visual_script.vehicle_mechanics_blocks.HeatingZonesGunEnum - **INHERITS** -> visual_script.type.VScriptEnum (Runtime class __bases__)
- visual_script.vehicle_mechanics_blocks.HeatingZonesGunEnum - **DECLARES_METHOD** -> visual_script.vehicle_mechanics_blocks.HeatingZonesGunEnum.slotType (Runtime class dictionary)
- visual_script.vehicle_mechanics_blocks.HeatingZonesGunEnum - **DECLARES_METHOD** -> visual_script.vehicle_mechanics_blocks.HeatingZonesGunEnum.vs_enum (Runtime class dictionary)
- visual_script.vehicle_mechanics_blocks.HeatingZonesGunEnum - **DECLARES_METHOD** -> visual_script.vehicle_mechanics_blocks.HeatingZonesGunEnum.vs_aspects (Runtime class dictionary)
- visual_script.vehicle_mechanics_blocks.TargetDesignatorStateEnum - **INHERITS** -> visual_script.type.VScriptEnum (Runtime class __bases__)
- visual_script.vehicle_mechanics_blocks.TargetDesignatorStateEnum - **DECLARES_METHOD** -> visual_script.vehicle_mechanics_blocks.TargetDesignatorStateEnum.slotType (Runtime class dictionary)
- visual_script.vehicle_mechanics_blocks.TargetDesignatorStateEnum - **DECLARES_METHOD** -> visual_script.vehicle_mechanics_blocks.TargetDesignatorStateEnum.vs_enum (Runtime class dictionary)
- visual_script.vehicle_mechanics_blocks.TargetDesignatorStateEnum - **DECLARES_METHOD** -> visual_script.vehicle_mechanics_blocks.TargetDesignatorStateEnum.vs_aspects (Runtime class dictionary)
- visual_script.vehicle_mechanics_blocks.ASPECT - **INHERITS** -> __builtin__.object (Runtime class __bases__)
- visual_script.vehicle_mechanics_blocks.PropellantGunEnum - **INHERITS** -> visual_script.type.VScriptEnum (Runtime class __bases__)
- visual_script.vehicle_mechanics_blocks.PropellantGunEnum - **DECLARES_METHOD** -> visual_script.vehicle_mechanics_blocks.PropellantGunEnum.slotType (Runtime class dictionary)
- visual_script.vehicle_mechanics_blocks.PropellantGunEnum - **DECLARES_METHOD** -> visual_script.vehicle_mechanics_blocks.PropellantGunEnum.vs_enum (Runtime class dictionary)
- visual_script.vehicle_mechanics_blocks.PropellantGunEnum - **DECLARES_METHOD** -> visual_script.vehicle_mechanics_blocks.PropellantGunEnum.vs_aspects (Runtime class dictionary)
- visual_script.vehicle_mechanics_blocks.AcceleratorStatus - **INHERITS** -> enum.IntEnum (Runtime class __bases__)
- visual_script.vehicle_mechanics_blocks.AcceleratorStatus - **DECLARES_METHOD** -> visual_script.vehicle_mechanics_blocks.AcceleratorStatus._member_type_ (Runtime class dictionary)
- visual_script.vehicle_mechanics_blocks.HEATING_ZONES_GUN_STATE - **INHERITS** -> __builtin__.object (Runtime class __bases__)
- visual_script.vehicle_mechanics_blocks.HEATING_ZONES_GUN_STATE - **DECLARES_METHOD** -> visual_script.vehicle_mechanics_blocks.HEATING_ZONES_GUN_STATE.toString (Runtime class dictionary)
- visual_script.vehicle_mechanics_blocks.OverheatGainStateEnum - **INHERITS** -> visual_script.type.VScriptEnum (Runtime class __bases__)
- visual_script.vehicle_mechanics_blocks.OverheatGainStateEnum - **DECLARES_METHOD** -> visual_script.vehicle_mechanics_blocks.OverheatGainStateEnum.slotType (Runtime class dictionary)
- visual_script.vehicle_mechanics_blocks.OverheatGainStateEnum - **DECLARES_METHOD** -> visual_script.vehicle_mechanics_blocks.OverheatGainStateEnum.vs_enum (Runtime class dictionary)
- visual_script.vehicle_mechanics_blocks.OverheatGainStateEnum - **DECLARES_METHOD** -> visual_script.vehicle_mechanics_blocks.OverheatGainStateEnum.vs_aspects (Runtime class dictionary)
- visual_script.vehicle_mechanics_blocks.PhasedMechanicStateEnum - **INHERITS** -> visual_script.type.VScriptEnum (Runtime class __bases__)
- visual_script.vehicle_mechanics_blocks.PhasedMechanicStateEnum - **DECLARES_METHOD** -> visual_script.vehicle_mechanics_blocks.PhasedMechanicStateEnum.slotType (Runtime class dictionary)
- visual_script.vehicle_mechanics_blocks.PhasedMechanicStateEnum - **DECLARES_METHOD** -> visual_script.vehicle_mechanics_blocks.PhasedMechanicStateEnum.vs_enum (Runtime class dictionary)
- visual_script.vehicle_mechanics_blocks.PhasedMechanicStateEnum - **DECLARES_METHOD** -> visual_script.vehicle_mechanics_blocks.PhasedMechanicStateEnum.vs_aspects (Runtime class dictionary)
- visual_script.vehicle_mechanics_blocks.VehicleMechanicsMeta - **INHERITS** -> visual_script.vehicle_blocks.VehicleMeta (Runtime class __bases__)
- visual_script.vehicle_mechanics_blocks.VehicleMechanicsMeta - **DECLARES_METHOD** -> visual_script.vehicle_mechanics_blocks.VehicleMechanicsMeta.blockCategory (Runtime class dictionary)
- visual_script.vehicle_mechanics_blocks.WheeledDashDirectionEnum - **INHERITS** -> visual_script.type.VScriptEnum (Runtime class __bases__)
- visual_script.vehicle_mechanics_blocks.WheeledDashDirectionEnum - **DECLARES_METHOD** -> visual_script.vehicle_mechanics_blocks.WheeledDashDirectionEnum.slotType (Runtime class dictionary)
- visual_script.vehicle_mechanics_blocks.WheeledDashDirectionEnum - **DECLARES_METHOD** -> visual_script.vehicle_mechanics_blocks.WheeledDashDirectionEnum.vs_enum (Runtime class dictionary)
- visual_script.vehicle_mechanics_blocks.WheeledDashDirectionEnum - **DECLARES_METHOD** -> visual_script.vehicle_mechanics_blocks.WheeledDashDirectionEnum.vs_aspects (Runtime class dictionary)
- visual_script.vehicle_mechanics_blocks - **IMPORTS** -> typing (Runtime module namespace reference)
- visual_script.vehicle_mechanics_blocks.TEMPERATURE_GUN_STATE - **INHERITS** -> constants.TEMPERATURE_MECHANIC_STATE (Runtime class __bases__)
- visual_script.vehicle_mechanics_blocks.StationaryReloadEnum - **INHERITS** -> visual_script.type.VScriptEnum (Runtime class __bases__)
- visual_script.vehicle_mechanics_blocks.StationaryReloadEnum - **DECLARES_METHOD** -> visual_script.vehicle_mechanics_blocks.StationaryReloadEnum.slotType (Runtime class dictionary)
- visual_script.vehicle_mechanics_blocks.StationaryReloadEnum - **DECLARES_METHOD** -> visual_script.vehicle_mechanics_blocks.StationaryReloadEnum.vs_enum (Runtime class dictionary)
- visual_script.vehicle_mechanics_blocks.StationaryReloadEnum - **DECLARES_METHOD** -> visual_script.vehicle_mechanics_blocks.StationaryReloadEnum.vs_aspects (Runtime class dictionary)
- visual_script.vehicle_mechanics_blocks.BUSTLE_FEED_STATE - **DECLARES_METHOD** -> visual_script.vehicle_mechanics_blocks.BUSTLE_FEED_STATE.toString (Runtime class dictionary)
- visual_script.vehicle_mechanics_blocks.LowChargeShotReloadingState - **INHERITS** -> __builtin__.object (Runtime class __bases__)
- visual_script.vehicle_mechanics_blocks.OVERHEAT_GUN_STATE - **INHERITS** -> __builtin__.object (Runtime class __bases__)
- visual_script.vehicle_mechanics_blocks.PowerModeStateEnum - **INHERITS** -> visual_script.type.VScriptEnum (Runtime class __bases__)
- visual_script.vehicle_mechanics_blocks.PowerModeStateEnum - **DECLARES_METHOD** -> visual_script.vehicle_mechanics_blocks.PowerModeStateEnum.slotType (Runtime class dictionary)
- visual_script.vehicle_mechanics_blocks.PowerModeStateEnum - **DECLARES_METHOD** -> visual_script.vehicle_mechanics_blocks.PowerModeStateEnum.vs_enum (Runtime class dictionary)
- visual_script.vehicle_mechanics_blocks.PowerModeStateEnum - **DECLARES_METHOD** -> visual_script.vehicle_mechanics_blocks.PowerModeStateEnum.vs_aspects (Runtime class dictionary)
- visual_script.vehicle_mechanics_blocks.TemperatureGunEnum - **INHERITS** -> visual_script.type.VScriptEnum (Runtime class __bases__)
- visual_script.vehicle_mechanics_blocks.TemperatureGunEnum - **DECLARES_METHOD** -> visual_script.vehicle_mechanics_blocks.TemperatureGunEnum.slotType (Runtime class dictionary)
- visual_script.vehicle_mechanics_blocks.TemperatureGunEnum - **DECLARES_METHOD** -> visual_script.vehicle_mechanics_blocks.TemperatureGunEnum.vs_enum (Runtime class dictionary)
- visual_script.vehicle_mechanics_blocks.TemperatureGunEnum - **DECLARES_METHOD** -> visual_script.vehicle_mechanics_blocks.TemperatureGunEnum.vs_aspects (Runtime class dictionary)
- visual_script.vehicle_mechanics_blocks.STATIONARY_RELOAD_STATE - **DECLARES_METHOD** -> visual_script.vehicle_mechanics_blocks.STATIONARY_RELOAD_STATE.toString (Runtime class dictionary)
- visual_script.vehicle_mechanics_blocks.SECONDARY_GUN_STATE - **DECLARES_METHOD** -> visual_script.vehicle_mechanics_blocks.SECONDARY_GUN_STATE.toString (Runtime class dictionary)
- visual_script.vehicle_mechanics_blocks.AcceleratorStatusEnum - **INHERITS** -> visual_script.type.VScriptEnum (Runtime class __bases__)
- visual_script.vehicle_mechanics_blocks.AcceleratorStatusEnum - **DECLARES_METHOD** -> visual_script.vehicle_mechanics_blocks.AcceleratorStatusEnum.slotType (Runtime class dictionary)
- visual_script.vehicle_mechanics_blocks.AcceleratorStatusEnum - **DECLARES_METHOD** -> visual_script.vehicle_mechanics_blocks.AcceleratorStatusEnum.vs_enum (Runtime class dictionary)
- visual_script.vehicle_mechanics_blocks.AcceleratorStatusEnum - **DECLARES_METHOD** -> visual_script.vehicle_mechanics_blocks.AcceleratorStatusEnum.vs_aspects (Runtime class dictionary)
- visual_script.vehicle_mechanics_blocks.OVERHEAT_GAIN_STATE - **INHERITS** -> enum.IntEnum (Runtime class __bases__)
- visual_script.vehicle_mechanics_blocks.OVERHEAT_GAIN_STATE - **DECLARES_METHOD** -> visual_script.vehicle_mechanics_blocks.OVERHEAT_GAIN_STATE._member_type_ (Runtime class dictionary)
- visual_script.vehicle_mechanics_blocks.SecondaryGunStateEnum - **INHERITS** -> visual_script.type.VScriptEnum (Runtime class __bases__)
- visual_script.vehicle_mechanics_blocks.SecondaryGunStateEnum - **DECLARES_METHOD** -> visual_script.vehicle_mechanics_blocks.SecondaryGunStateEnum.slotType (Runtime class dictionary)
- visual_script.vehicle_mechanics_blocks.SecondaryGunStateEnum - **DECLARES_METHOD** -> visual_script.vehicle_mechanics_blocks.SecondaryGunStateEnum.vs_enum (Runtime class dictionary)
- visual_script.vehicle_mechanics_blocks.SecondaryGunStateEnum - **DECLARES_METHOD** -> visual_script.vehicle_mechanics_blocks.SecondaryGunStateEnum.vs_aspects (Runtime class dictionary)
- visual_script.vehicle_mechanics_blocks.VScriptEnum - **INHERITS** -> __builtin__.object (Runtime class __bases__)
- visual_script.vehicle_mechanics_blocks.VScriptEnum - **DECLARES_METHOD** -> visual_script.vehicle_mechanics_blocks.VScriptEnum.slotType (Runtime class dictionary)
- visual_script.vehicle_mechanics_blocks.VScriptEnum - **DECLARES_METHOD** -> visual_script.vehicle_mechanics_blocks.VScriptEnum.vs_enum (Runtime class dictionary)
- visual_script.vehicle_mechanics_blocks.VScriptEnum - **DECLARES_METHOD** -> visual_script.vehicle_mechanics_blocks.VScriptEnum._vs_collectEnumEntries (Runtime class dictionary)
- visual_script.vehicle_mechanics_blocks.VScriptEnum - **DECLARES_METHOD** -> visual_script.vehicle_mechanics_blocks.VScriptEnum.vs_name (Runtime class dictionary)
- visual_script.vehicle_mechanics_blocks.VScriptEnum - **DECLARES_METHOD** -> visual_script.vehicle_mechanics_blocks.VScriptEnum.vs_aspects (Runtime class dictionary)
- visual_script.vehicle_mechanics_blocks.CONCENTRATION_MODE_STATE - **DECLARES_METHOD** -> visual_script.vehicle_mechanics_blocks.CONCENTRATION_MODE_STATE.toString (Runtime class dictionary)
- visual_script.vehicle_mechanics_blocks.PROPELLANT_GUN_STATE - **DECLARES_METHOD** -> visual_script.vehicle_mechanics_blocks.PROPELLANT_GUN_STATE.toString (Runtime class dictionary)
- visual_script.vehicle_mechanics_blocks.PHASED_MECHANIC_STATE - **DECLARES_METHOD** -> visual_script.vehicle_mechanics_blocks.PHASED_MECHANIC_STATE.toString (Runtime class dictionary)
- visual_script.vehicle_mechanics_blocks.VehicleMeta - **INHERITS** -> visual_script.block.Meta (Runtime class __bases__)
- visual_script.vehicle_mechanics_blocks.VehicleMeta - **DECLARES_METHOD** -> visual_script.vehicle_mechanics_blocks.VehicleMeta.blockCategory (Runtime class dictionary)
- visual_script.vehicle_mechanics_blocks.VehicleMeta - **DECLARES_METHOD** -> visual_script.vehicle_mechanics_blocks.VehicleMeta.blockColor (Runtime class dictionary)
- visual_script.vehicle_mechanics_blocks.VehicleMeta - **DECLARES_METHOD** -> visual_script.vehicle_mechanics_blocks.VehicleMeta.blockIcon (Runtime class dictionary)
- visual_script.vehicle_mechanics_blocks.RechargeableNitroStateEnum - **INHERITS** -> visual_script.type.VScriptEnum (Runtime class __bases__)
- visual_script.vehicle_mechanics_blocks.RechargeableNitroStateEnum - **DECLARES_METHOD** -> visual_script.vehicle_mechanics_blocks.RechargeableNitroStateEnum.slotType (Runtime class dictionary)
- visual_script.vehicle_mechanics_blocks.RechargeableNitroStateEnum - **DECLARES_METHOD** -> visual_script.vehicle_mechanics_blocks.RechargeableNitroStateEnum.vs_enum (Runtime class dictionary)
- visual_script.vehicle_mechanics_blocks.RechargeableNitroStateEnum - **DECLARES_METHOD** -> visual_script.vehicle_mechanics_blocks.RechargeableNitroStateEnum.vs_aspects (Runtime class dictionary)
- visual_script.vehicle_mechanics_blocks.ConcentrationModeStateEnum - **INHERITS** -> visual_script.type.VScriptEnum (Runtime class __bases__)
- visual_script.vehicle_mechanics_blocks.ConcentrationModeStateEnum - **DECLARES_METHOD** -> visual_script.vehicle_mechanics_blocks.ConcentrationModeStateEnum.slotType (Runtime class dictionary)
- visual_script.vehicle_mechanics_blocks.ConcentrationModeStateEnum - **DECLARES_METHOD** -> visual_script.vehicle_mechanics_blocks.ConcentrationModeStateEnum.vs_enum (Runtime class dictionary)
- visual_script.vehicle_mechanics_blocks.ConcentrationModeStateEnum - **DECLARES_METHOD** -> visual_script.vehicle_mechanics_blocks.ConcentrationModeStateEnum.vs_aspects (Runtime class dictionary)
- visual_script.vehicle_mechanics_blocks.VEHICLE_SIEGE_STATE - **DECLARES_METHOD** -> visual_script.vehicle_mechanics_blocks.VEHICLE_SIEGE_STATE.isEnabled (Runtime class dictionary)
- visual_script.vehicle_mechanics_blocks.VEHICLE_SIEGE_STATE - **DECLARES_METHOD** -> visual_script.vehicle_mechanics_blocks.VEHICLE_SIEGE_STATE.getMode (Runtime class dictionary)
- visual_script.vehicle_mechanics_blocks.VEHICLE_SIEGE_STATE - **DECLARES_METHOD** -> visual_script.vehicle_mechanics_blocks.VEHICLE_SIEGE_STATE.toString (Runtime class dictionary)
- visual_script.vehicle_mechanics_blocks.SightPointerStateEnum - **INHERITS** -> visual_script.type.VScriptEnum (Runtime class __bases__)
- visual_script.vehicle_mechanics_blocks.SightPointerStateEnum - **DECLARES_METHOD** -> visual_script.vehicle_mechanics_blocks.SightPointerStateEnum.slotType (Runtime class dictionary)
- visual_script.vehicle_mechanics_blocks.SightPointerStateEnum - **DECLARES_METHOD** -> visual_script.vehicle_mechanics_blocks.SightPointerStateEnum.vs_enum (Runtime class dictionary)
- visual_script.vehicle_mechanics_blocks.SightPointerStateEnum - **DECLARES_METHOD** -> visual_script.vehicle_mechanics_blocks.SightPointerStateEnum.vs_aspects (Runtime class dictionary)
- visual_script.vehicle_mechanics_blocks.LowChargeShotStateEnum - **INHERITS** -> visual_script.type.VScriptEnum (Runtime class __bases__)
- visual_script.vehicle_mechanics_blocks.LowChargeShotStateEnum - **DECLARES_METHOD** -> visual_script.vehicle_mechanics_blocks.LowChargeShotStateEnum.slotType (Runtime class dictionary)
- visual_script.vehicle_mechanics_blocks.LowChargeShotStateEnum - **DECLARES_METHOD** -> visual_script.vehicle_mechanics_blocks.LowChargeShotStateEnum.vs_enum (Runtime class dictionary)
- visual_script.vehicle_mechanics_blocks.LowChargeShotStateEnum - **DECLARES_METHOD** -> visual_script.vehicle_mechanics_blocks.LowChargeShotStateEnum.vs_aspects (Runtime class dictionary)
- visual_script.vehicle_mechanics_blocks.ShellParamsSwitcherGunEnum - **INHERITS** -> visual_script.type.VScriptEnum (Runtime class __bases__)
- visual_script.vehicle_mechanics_blocks.ShellParamsSwitcherGunEnum - **DECLARES_METHOD** -> visual_script.vehicle_mechanics_blocks.ShellParamsSwitcherGunEnum.slotType (Runtime class dictionary)
- visual_script.vehicle_mechanics_blocks.ShellParamsSwitcherGunEnum - **DECLARES_METHOD** -> visual_script.vehicle_mechanics_blocks.ShellParamsSwitcherGunEnum.vs_enum (Runtime class dictionary)
- visual_script.vehicle_mechanics_blocks.ShellParamsSwitcherGunEnum - **DECLARES_METHOD** -> visual_script.vehicle_mechanics_blocks.ShellParamsSwitcherGunEnum.vs_aspects (Runtime class dictionary)
- visual_script.vehicle_mechanics_blocks.VehicleSiegeStateEnum - **INHERITS** -> visual_script.type.VScriptEnum (Runtime class __bases__)
- visual_script.vehicle_mechanics_blocks.VehicleSiegeStateEnum - **DECLARES_METHOD** -> visual_script.vehicle_mechanics_blocks.VehicleSiegeStateEnum.slotType (Runtime class dictionary)
- visual_script.vehicle_mechanics_blocks.VehicleSiegeStateEnum - **DECLARES_METHOD** -> visual_script.vehicle_mechanics_blocks.VehicleSiegeStateEnum.vs_enum (Runtime class dictionary)
- visual_script.vehicle_mechanics_blocks.VehicleSiegeStateEnum - **DECLARES_METHOD** -> visual_script.vehicle_mechanics_blocks.VehicleSiegeStateEnum.vs_aspects (Runtime class dictionary)
- visual_script.vehicle_mechanics_blocks.BustleFeedStateEnum - **INHERITS** -> visual_script.type.VScriptEnum (Runtime class __bases__)
- visual_script.vehicle_mechanics_blocks.BustleFeedStateEnum - **DECLARES_METHOD** -> visual_script.vehicle_mechanics_blocks.BustleFeedStateEnum.slotType (Runtime class dictionary)
- visual_script.vehicle_mechanics_blocks.BustleFeedStateEnum - **DECLARES_METHOD** -> visual_script.vehicle_mechanics_blocks.BustleFeedStateEnum.vs_enum (Runtime class dictionary)
- visual_script.vehicle_mechanics_blocks.BustleFeedStateEnum - **DECLARES_METHOD** -> visual_script.vehicle_mechanics_blocks.BustleFeedStateEnum.vs_aspects (Runtime class dictionary)
- visual_script.vehicle_mechanics_blocks.SIGHT_POINTER_STATE - **INHERITS** -> enum.IntEnum (Runtime class __bases__)
- visual_script.vehicle_mechanics_blocks.SIGHT_POINTER_STATE - **DECLARES_METHOD** -> visual_script.vehicle_mechanics_blocks.SIGHT_POINTER_STATE._member_type_ (Runtime class dictionary)
- visual_script.vehicle_mechanics_blocks.WheeledDashDirection - **INHERITS** -> enum.IntEnum (Runtime class __bases__)
- visual_script.vehicle_mechanics_blocks.WheeledDashDirection - **DECLARES_METHOD** -> visual_script.vehicle_mechanics_blocks.WheeledDashDirection._member_type_ (Runtime class dictionary)
- visual_script.vehicle_mechanics_blocks.AutoreloaderSurgeStateEnum - **INHERITS** -> visual_script.type.VScriptEnum (Runtime class __bases__)
- visual_script.vehicle_mechanics_blocks.AutoreloaderSurgeStateEnum - **DECLARES_METHOD** -> visual_script.vehicle_mechanics_blocks.AutoreloaderSurgeStateEnum.slotType (Runtime class dictionary)
- visual_script.vehicle_mechanics_blocks.AutoreloaderSurgeStateEnum - **DECLARES_METHOD** -> visual_script.vehicle_mechanics_blocks.AutoreloaderSurgeStateEnum.vs_enum (Runtime class dictionary)
- visual_script.vehicle_mechanics_blocks.AutoreloaderSurgeStateEnum - **DECLARES_METHOD** -> visual_script.vehicle_mechanics_blocks.AutoreloaderSurgeStateEnum.vs_aspects (Runtime class dictionary)