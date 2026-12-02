# KillCamDataComponent

- **Source:** REPL
- **Source Status:** CONFIRMED
- **Topic:** Entities and Components
- **Identifier:** REPL://module/KillCamDataComponent
- **Objects:** 61
- **Updated:** 2026-12-02 10:56:55

## Objects

### KillCamDataComponent

- Type: module
- Evidence Levels: CONFIRMED

**Representation:**

scripts/client/KillCamDataComponent.pyc

**Attributes and Metadata (JSON):**

{
  "attribute_count": 26, 
  "attribute_names": [
    "BATTLE_LOG_SHELL_TYPES", 
    "BigWorld", 
    "CGF", 
    "KILL_CAM_STATUS_CODE", 
    "KillCamDataComponent", 
    "Math", 
    "Sequence", 
    "SimulatedVehicleType", 
    "StateSwitcherComponent", 
    "VehicleSequenceParamsAttachedComponent", 
    "_UNSPOTTED_MARKER_DISTANCE_FACTOR", 
    "_UNSPOTTED_PIVOT_DISTANCE_FACTOR", 
    "_logger", 
    "absolute_import", 
    "calculateSPGTrajectory", 
    "decodeGunAngles", 
    "division", 
    "first", 
    "getItemByCompactDescr", 
    "logging"
  ]
}

**Additional Topics:** Equipment and Consumables, User Interface

### KillCamDataComponent.BATTLE_LOG_SHELL_TYPES

- Type: class
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "attribute_count": 29, 
  "attribute_names": [
    "ARMOR_PIERCING", 
    "ARMOR_PIERCING_CR", 
    "ARMOR_PIERCING_HE", 
    "HE_LEGACY_NO_STUN", 
    "HE_LEGACY_STUN", 
    "HE_MODERN", 
    "HOLLOW_CHARGE", 
    "SMOKE", 
    "_member_map_", 
    "_member_names_", 
    "_member_type_", 
    "_value2member_map_", 
    "getIndex", 
    "getShellType", 
    "getType"
  ], 
  "bases": [
    "enum.IntEnum"
  ]
}

**Additional Topics:** Ballistics and Shells, Battle Logic, Equipment and Consumables, User Interface

### KillCamDataComponent.BATTLE_LOG_SHELL_TYPES._member_type_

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
  "owner_class": "KillCamDataComponent.BATTLE_LOG_SHELL_TYPES"
}

**Additional Topics:** Ballistics and Shells, Battle Logic, Equipment and Consumables, User Interface

### KillCamDataComponent.BATTLE_LOG_SHELL_TYPES.getIndex

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (cls, shellDescr)

**Attributes and Metadata (JSON):**

{
  "owner_class": "KillCamDataComponent.BATTLE_LOG_SHELL_TYPES"
}

**Additional Topics:** Ballistics and Shells, Battle Logic, Equipment and Consumables, User Interface

### KillCamDataComponent.BATTLE_LOG_SHELL_TYPES.getShellType

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "KillCamDataComponent.BATTLE_LOG_SHELL_TYPES"
}

**Additional Topics:** Ballistics and Shells, Battle Logic, Equipment and Consumables, User Interface

### KillCamDataComponent.BATTLE_LOG_SHELL_TYPES.getType

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (cls, shellDescr)

**Attributes and Metadata (JSON):**

{
  "owner_class": "KillCamDataComponent.BATTLE_LOG_SHELL_TYPES"
}

**Additional Topics:** Ballistics and Shells, Battle Logic, Equipment and Consumables, User Interface

### KillCamDataComponent.KILL_CAM_STATUS_CODE

- Type: class
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "attribute_count": 23, 
  "attribute_names": [
    "ALLY_SHOT", 
    "FOW_NOT_SUPPORTED", 
    "INCORRECT_SERVER_DATA", 
    "NO_SHOT", 
    "SUCCESS", 
    "_member_map_", 
    "_member_names_", 
    "_member_type_", 
    "_value2member_map_"
  ], 
  "bases": [
    "enum.IntEnum"
  ]
}

**Additional Topics:** Equipment and Consumables, User Interface

### KillCamDataComponent.KILL_CAM_STATUS_CODE._member_type_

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
  "owner_class": "KillCamDataComponent.KILL_CAM_STATUS_CODE"
}

**Additional Topics:** Equipment and Consumables, User Interface, Localization and Text

### KillCamDataComponent.KillCamDataComponent

- Type: class
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "attribute_count": 21, 
  "attribute_names": [
    "_KillCamDataComponent__captureKillCamSimulationData", 
    "_KillCamDataComponent__captureUnspottedVehSimulationData", 
    "_KillCamDataComponent__captureVehSimulationData", 
    "_KillCamDataComponent__collectOtherVehiclesForKillCam", 
    "_KillCamDataComponent__getAttackerData", 
    "_KillCamDataComponent__getDynAttachmentsInfo", 
    "_KillCamDataComponent__getGunAngles", 
    "_KillCamDataComponent__getTurretAndGunSpeed", 
    "_KillCamDataComponent__isRicochet", 
    "_KillCamDataComponent__killerIsSpotted", 
    "_KillCamDataComponent__setupTrajectory", 
    "_KillCamDataComponent__unpackShellData", 
    "_KillCamDataComponent__updateLateAttackerData", 
    "_KillCamDataComponent__updateSimulationData", 
    "getSimulationData", 
    "set_capturedKillCamData"
  ], 
  "bases": [
    "BigWorld.DynamicScriptComponent"
  ]
}

**Additional Topics:** Equipment and Consumables, User Interface

### KillCamDataComponent.KillCamDataComponent._KillCamDataComponent__captureKillCamSimulationData

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, vehicles, playerID)

**Attributes and Metadata (JSON):**

{
  "owner_class": "KillCamDataComponent.KillCamDataComponent"
}

**Additional Topics:** Equipment and Consumables, User Interface

### KillCamDataComponent.KillCamDataComponent._KillCamDataComponent__captureUnspottedVehSimulationData

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, vehicleID)

**Attributes and Metadata (JSON):**

{
  "owner_class": "KillCamDataComponent.KillCamDataComponent"
}

**Additional Topics:** Detection and Visibility, Equipment and Consumables, User Interface

### KillCamDataComponent.KillCamDataComponent._KillCamDataComponent__captureVehSimulationData

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, vehicle)

**Attributes and Metadata (JSON):**

{
  "owner_class": "KillCamDataComponent.KillCamDataComponent"
}

**Additional Topics:** Equipment and Consumables, User Interface

### KillCamDataComponent.KillCamDataComponent._KillCamDataComponent__collectOtherVehiclesForKillCam

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, vehicles, attackerID, playerID)

**Attributes and Metadata (JSON):**

{
  "owner_class": "KillCamDataComponent.KillCamDataComponent"
}

**Additional Topics:** Equipment and Consumables, User Interface, Vehicles

### KillCamDataComponent.KillCamDataComponent._KillCamDataComponent__getAttackerData

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "KillCamDataComponent.KillCamDataComponent"
}

**Additional Topics:** Equipment and Consumables, User Interface

### KillCamDataComponent.KillCamDataComponent._KillCamDataComponent__getDynAttachmentsInfo

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, vehicle)

**Attributes and Metadata (JSON):**

{
  "owner_class": "KillCamDataComponent.KillCamDataComponent"
}

**Additional Topics:** Equipment and Consumables, User Interface

### KillCamDataComponent.KillCamDataComponent._KillCamDataComponent__getGunAngles

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, veh)

**Attributes and Metadata (JSON):**

{
  "owner_class": "KillCamDataComponent.KillCamDataComponent"
}

**Additional Topics:** Equipment and Consumables, User Interface

### KillCamDataComponent.KillCamDataComponent._KillCamDataComponent__getTurretAndGunSpeed

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, veh)

**Attributes and Metadata (JSON):**

{
  "owner_class": "KillCamDataComponent.KillCamDataComponent"
}

**Additional Topics:** Equipment and Consumables, User Interface, Turrets and Guns, Vehicle Physics and Movement

### KillCamDataComponent.KillCamDataComponent._KillCamDataComponent__isRicochet

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "KillCamDataComponent.KillCamDataComponent"
}

**Additional Topics:** Equipment and Consumables, User Interface, Penetration and Ricochets

### KillCamDataComponent.KillCamDataComponent._KillCamDataComponent__killerIsSpotted

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "KillCamDataComponent.KillCamDataComponent"
}

**Additional Topics:** Detection and Visibility, Equipment and Consumables, User Interface

### KillCamDataComponent.KillCamDataComponent._KillCamDataComponent__setupTrajectory

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "KillCamDataComponent.KillCamDataComponent"
}

**Additional Topics:** Ballistics and Shells, Equipment and Consumables, User Interface

### KillCamDataComponent.KillCamDataComponent._KillCamDataComponent__unpackShellData

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, shellCompDescr)

**Attributes and Metadata (JSON):**

{
  "owner_class": "KillCamDataComponent.KillCamDataComponent"
}

**Additional Topics:** Ballistics and Shells, Equipment and Consumables, User Interface

### KillCamDataComponent.KillCamDataComponent._KillCamDataComponent__updateLateAttackerData

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "KillCamDataComponent.KillCamDataComponent"
}

**Additional Topics:** Equipment and Consumables, User Interface

### KillCamDataComponent.KillCamDataComponent._KillCamDataComponent__updateSimulationData

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "KillCamDataComponent.KillCamDataComponent"
}

**Additional Topics:** Equipment and Consumables, User Interface

### KillCamDataComponent.KillCamDataComponent.getSimulationData

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "KillCamDataComponent.KillCamDataComponent"
}

**Additional Topics:** Equipment and Consumables, User Interface

### KillCamDataComponent.KillCamDataComponent.set_capturedKillCamData

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "KillCamDataComponent.KillCamDataComponent"
}

**Additional Topics:** Equipment and Consumables, User Interface

### KillCamDataComponent.Sequence

- Type: class
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "attribute_count": 33, 
  "attribute_names": [
    "DEFAULT_LAYER_IDX", 
    "Paused", 
    "Running", 
    "State", 
    "Stopped", 
    "TRANSITION_LAYER_IDX", 
    "TRANSITION_LAYER_NAME", 
    "activeLayerIdx", 
    "activeLayerName", 
    "addPauseReaction", 
    "addStartReaction", 
    "addStopReaction", 
    "duration", 
    "getDurationByLayerName", 
    "layerNames", 
    "pause", 
    "removePauseReaction", 
    "removeStartReaction", 
    "removeStopReaction", 
    "requestLayerChange", 
    "requestLayerChangeByName", 
    "requestTime", 
    "speed", 
    "start", 
    "state", 
    "stop", 
    "syncSubSequences", 
    "time", 
    "transition"
  ], 
  "bases": [
    "CGF.IComponent"
  ]
}

**Additional Topics:** Equipment and Consumables, User Interface

### KillCamDataComponent.Sequence.State

- Type: method
- Evidence Levels: CONFIRMED

**Documentation:**

Members:

  Stopped

  Paused

  Running

**Attributes and Metadata (JSON):**

{
  "owner_class": "KillCamDataComponent.Sequence"
}

**Additional Topics:** Equipment and Consumables, User Interface

### KillCamDataComponent.Sequence.activeLayerIdx

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "KillCamDataComponent.Sequence"
}

**Additional Topics:** Equipment and Consumables, User Interface

### KillCamDataComponent.Sequence.activeLayerName

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "KillCamDataComponent.Sequence"
}

**Additional Topics:** Equipment and Consumables, User Interface

### KillCamDataComponent.Sequence.addPauseReaction

- Type: method
- Evidence Levels: CONFIRMED

**Documentation:**

addPauseReaction(self: GenericComponents.Sequence, arg0: BW::ScriptObject) -> int

**Attributes and Metadata (JSON):**

{
  "owner_class": "KillCamDataComponent.Sequence"
}

**Additional Topics:** Equipment and Consumables, User Interface

### KillCamDataComponent.Sequence.addStartReaction

- Type: method
- Evidence Levels: CONFIRMED

**Documentation:**

addStartReaction(self: GenericComponents.Sequence, arg0: BW::ScriptObject) -> int

**Attributes and Metadata (JSON):**

{
  "owner_class": "KillCamDataComponent.Sequence"
}

**Additional Topics:** Equipment and Consumables, User Interface

### KillCamDataComponent.Sequence.addStopReaction

- Type: method
- Evidence Levels: CONFIRMED

**Documentation:**

addStopReaction(self: GenericComponents.Sequence, arg0: BW::ScriptObject) -> int

**Attributes and Metadata (JSON):**

{
  "owner_class": "KillCamDataComponent.Sequence"
}

**Additional Topics:** Equipment and Consumables, User Interface

### KillCamDataComponent.Sequence.duration

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "KillCamDataComponent.Sequence"
}

**Additional Topics:** Equipment and Consumables, User Interface

### KillCamDataComponent.Sequence.getDurationByLayerName

- Type: method
- Evidence Levels: CONFIRMED

**Documentation:**

getDurationByLayerName(self: GenericComponents.Sequence, arg0: unicode) -> Optional[float]

**Attributes and Metadata (JSON):**

{
  "owner_class": "KillCamDataComponent.Sequence"
}

**Additional Topics:** Equipment and Consumables, User Interface, Localization and Text

### KillCamDataComponent.Sequence.layerNames

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "KillCamDataComponent.Sequence"
}

**Additional Topics:** Equipment and Consumables, User Interface

### KillCamDataComponent.Sequence.pause

- Type: method
- Evidence Levels: CONFIRMED

**Documentation:**

pause(self: GenericComponents.Sequence) -> None

**Attributes and Metadata (JSON):**

{
  "owner_class": "KillCamDataComponent.Sequence"
}

**Additional Topics:** Equipment and Consumables, User Interface

### KillCamDataComponent.Sequence.removePauseReaction

- Type: method
- Evidence Levels: CONFIRMED

**Documentation:**

removePauseReaction(self: GenericComponents.Sequence, arg0: int) -> None

**Attributes and Metadata (JSON):**

{
  "owner_class": "KillCamDataComponent.Sequence"
}

**Additional Topics:** Equipment and Consumables, User Interface

### KillCamDataComponent.Sequence.removeStartReaction

- Type: method
- Evidence Levels: CONFIRMED

**Documentation:**

removeStartReaction(self: GenericComponents.Sequence, arg0: int) -> None

**Attributes and Metadata (JSON):**

{
  "owner_class": "KillCamDataComponent.Sequence"
}

**Additional Topics:** Equipment and Consumables, User Interface

### KillCamDataComponent.Sequence.removeStopReaction

- Type: method
- Evidence Levels: CONFIRMED

**Documentation:**

removeStopReaction(self: GenericComponents.Sequence, arg0: int) -> None

**Attributes and Metadata (JSON):**

{
  "owner_class": "KillCamDataComponent.Sequence"
}

**Additional Topics:** Equipment and Consumables, User Interface

### KillCamDataComponent.Sequence.requestLayerChange

- Type: method
- Evidence Levels: CONFIRMED

**Documentation:**

requestLayerChange(self: GenericComponents.Sequence, requestedLayerIdx: int, transitionTime: float = 0.0, keyType: GenericComponents.SequenceKeyType = SequenceKeyType.Linear) -> None

**Attributes and Metadata (JSON):**

{
  "owner_class": "KillCamDataComponent.Sequence"
}

**Additional Topics:** Client-Server Communication, Equipment and Consumables, User Interface, Missions and Objectives

### KillCamDataComponent.Sequence.requestLayerChangeByName

- Type: method
- Evidence Levels: CONFIRMED

**Documentation:**

requestLayerChangeByName(self: GenericComponents.Sequence, layerName: unicode, transitionTime: float = 0.0) -> None

**Attributes and Metadata (JSON):**

{
  "owner_class": "KillCamDataComponent.Sequence"
}

**Additional Topics:** Client-Server Communication, Equipment and Consumables, User Interface, Localization and Text

### KillCamDataComponent.Sequence.requestTime

- Type: method
- Evidence Levels: CONFIRMED

**Documentation:**

requestTime(self: GenericComponents.Sequence, arg0: float) -> None

**Attributes and Metadata (JSON):**

{
  "owner_class": "KillCamDataComponent.Sequence"
}

**Additional Topics:** Client-Server Communication, Equipment and Consumables, User Interface, Missions and Objectives

### KillCamDataComponent.Sequence.speed

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": true, 
  "owner_class": "KillCamDataComponent.Sequence"
}

**Additional Topics:** Equipment and Consumables, User Interface, Vehicle Physics and Movement

### KillCamDataComponent.Sequence.start

- Type: method
- Evidence Levels: CONFIRMED

**Documentation:**

start(self: GenericComponents.Sequence) -> None

**Attributes and Metadata (JSON):**

{
  "owner_class": "KillCamDataComponent.Sequence"
}

**Additional Topics:** Equipment and Consumables, User Interface

### KillCamDataComponent.Sequence.state

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "KillCamDataComponent.Sequence"
}

**Additional Topics:** Equipment and Consumables, User Interface

### KillCamDataComponent.Sequence.stop

- Type: method
- Evidence Levels: CONFIRMED

**Documentation:**

stop(self: GenericComponents.Sequence) -> None

**Attributes and Metadata (JSON):**

{
  "owner_class": "KillCamDataComponent.Sequence"
}

**Additional Topics:** Equipment and Consumables, User Interface

### KillCamDataComponent.Sequence.syncSubSequences

- Type: method
- Evidence Levels: CONFIRMED

**Documentation:**

syncSubSequences(self: GenericComponents.Sequence) -> None

**Attributes and Metadata (JSON):**

{
  "owner_class": "KillCamDataComponent.Sequence"
}

**Additional Topics:** Client-Server Communication, Equipment and Consumables, User Interface

### KillCamDataComponent.Sequence.time

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "KillCamDataComponent.Sequence"
}

**Additional Topics:** Equipment and Consumables, User Interface

### KillCamDataComponent.Sequence.transition

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "KillCamDataComponent.Sequence"
}

**Additional Topics:** Equipment and Consumables, User Interface

### KillCamDataComponent.SimulatedVehicleType

- Type: class
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "attribute_count": 7, 
  "attribute_names": [
    "ATTACKER", 
    "PLAYER", 
    "VEHICLE"
  ], 
  "bases": [
    "__builtin__.object"
  ]
}

**Additional Topics:** Equipment and Consumables, User Interface, Vehicles

### KillCamDataComponent.StateSwitcherComponent

- Type: class
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "attribute_count": 10, 
  "attribute_names": [
    "CRITICAL_STATE", 
    "DAMAGED_STATE", 
    "NONE_STATE", 
    "NORMAL_STATE", 
    "getState", 
    "requestState"
  ], 
  "bases": [
    "CGF.IComponent"
  ]
}

**Additional Topics:** Equipment and Consumables, User Interface

### KillCamDataComponent.StateSwitcherComponent.getState

- Type: method
- Evidence Levels: CONFIRMED

**Documentation:**

getState(self: GenericComponents.StateSwitcherComponent) -> int

**Attributes and Metadata (JSON):**

{
  "owner_class": "KillCamDataComponent.StateSwitcherComponent"
}

**Additional Topics:** Equipment and Consumables, User Interface

### KillCamDataComponent.StateSwitcherComponent.requestState

- Type: method
- Evidence Levels: CONFIRMED

**Documentation:**

requestState(self: GenericComponents.StateSwitcherComponent, arg0: int) -> None

**Attributes and Metadata (JSON):**

{
  "owner_class": "KillCamDataComponent.StateSwitcherComponent"
}

**Additional Topics:** Client-Server Communication, Equipment and Consumables, User Interface, Missions and Objectives

### KillCamDataComponent.VehicleSequenceParamsAttachedComponent

- Type: class
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "attribute_count": 9, 
  "attribute_names": [
    "category", 
    "domain", 
    "editorTitle"
  ], 
  "bases": [
    "__builtin__.object"
  ]
}

**Additional Topics:** Equipment and Consumables, User Interface, Vehicles

### KillCamDataComponent._UNSPOTTED_MARKER_DISTANCE_FACTOR

- Type: constant
- Evidence Levels: CONFIRMED

**Representation:**

4

**Attributes and Metadata (JSON):**

{
  "value_type": "__builtin__.int"
}

**Additional Topics:** Detection and Visibility, Equipment and Consumables, User Interface, Battle Interface and HUD

### KillCamDataComponent._UNSPOTTED_PIVOT_DISTANCE_FACTOR

- Type: constant
- Evidence Levels: CONFIRMED

**Representation:**

12

**Attributes and Metadata (JSON):**

{
  "value_type": "__builtin__.int"
}

**Additional Topics:** Detection and Visibility, Equipment and Consumables, User Interface

### KillCamDataComponent._logger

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

**Additional Topics:** Equipment and Consumables, User Interface, Logging and Diagnostics

### KillCamDataComponent.calculateSPGTrajectory

- Type: function
- Evidence Levels: CONFIRMED
- Signature: (start, end, velocity, gravity)

**Attributes and Metadata (JSON):**

{
  "callable": true
}

**Additional Topics:** Ballistics and Shells, Equipment and Consumables, User Interface

### KillCamDataComponent.decodeGunAngles

- Type: function
- Evidence Levels: CONFIRMED
- Signature: (code, pitchLimits)

**Attributes and Metadata (JSON):**

{
  "callable": true
}

**Additional Topics:** Equipment and Consumables, User Interface

### KillCamDataComponent.first

- Type: function
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "callable": true
}

**Additional Topics:** Equipment and Consumables, User Interface

### KillCamDataComponent.getItemByCompactDescr

- Type: function
- Evidence Levels: CONFIRMED
- Signature: (compactDescr)

**Attributes and Metadata (JSON):**

{
  "callable": true
}

**Additional Topics:** Equipment and Consumables, User Interface

## Relationships

- KillCamDataComponent.KillCamDataComponent - **INHERITS** -> BigWorld.DynamicScriptComponent (Runtime class __bases__)
- KillCamDataComponent.KillCamDataComponent - **DECLARES_METHOD** -> KillCamDataComponent.KillCamDataComponent._KillCamDataComponent__captureKillCamSimulationData (Runtime class dictionary)
- KillCamDataComponent.KillCamDataComponent - **DECLARES_METHOD** -> KillCamDataComponent.KillCamDataComponent._KillCamDataComponent__getTurretAndGunSpeed (Runtime class dictionary)
- KillCamDataComponent.KillCamDataComponent - **DECLARES_PROPERTY** -> KillCamDataComponent.KillCamDataComponent._KillCamDataComponent__killerIsSpotted (Runtime property descriptor)
- KillCamDataComponent.KillCamDataComponent - **DECLARES_METHOD** -> KillCamDataComponent.KillCamDataComponent._KillCamDataComponent__getDynAttachmentsInfo (Runtime class dictionary)
- KillCamDataComponent.KillCamDataComponent - **DECLARES_PROPERTY** -> KillCamDataComponent.KillCamDataComponent._KillCamDataComponent__isRicochet (Runtime property descriptor)
- KillCamDataComponent.KillCamDataComponent - **DECLARES_METHOD** -> KillCamDataComponent.KillCamDataComponent._KillCamDataComponent__getAttackerData (Runtime class dictionary)
- KillCamDataComponent.KillCamDataComponent - **DECLARES_METHOD** -> KillCamDataComponent.KillCamDataComponent._KillCamDataComponent__unpackShellData (Runtime class dictionary)
- KillCamDataComponent.KillCamDataComponent - **DECLARES_METHOD** -> KillCamDataComponent.KillCamDataComponent._KillCamDataComponent__updateLateAttackerData (Runtime class dictionary)
- KillCamDataComponent.KillCamDataComponent - **DECLARES_METHOD** -> KillCamDataComponent.KillCamDataComponent.set_capturedKillCamData (Runtime class dictionary)
- KillCamDataComponent.KillCamDataComponent - **DECLARES_METHOD** -> KillCamDataComponent.KillCamDataComponent.getSimulationData (Runtime class dictionary)
- KillCamDataComponent.KillCamDataComponent - **DECLARES_METHOD** -> KillCamDataComponent.KillCamDataComponent._KillCamDataComponent__captureUnspottedVehSimulationData (Runtime class dictionary)
- KillCamDataComponent.KillCamDataComponent - **DECLARES_METHOD** -> KillCamDataComponent.KillCamDataComponent._KillCamDataComponent__getGunAngles (Runtime class dictionary)
- KillCamDataComponent.KillCamDataComponent - **DECLARES_METHOD** -> KillCamDataComponent.KillCamDataComponent._KillCamDataComponent__captureVehSimulationData (Runtime class dictionary)
- KillCamDataComponent.KillCamDataComponent - **DECLARES_METHOD** -> KillCamDataComponent.KillCamDataComponent._KillCamDataComponent__updateSimulationData (Runtime class dictionary)
- KillCamDataComponent.KillCamDataComponent - **DECLARES_METHOD** -> KillCamDataComponent.KillCamDataComponent._KillCamDataComponent__collectOtherVehiclesForKillCam (Runtime class dictionary)
- KillCamDataComponent.KillCamDataComponent - **DECLARES_METHOD** -> KillCamDataComponent.KillCamDataComponent._KillCamDataComponent__setupTrajectory (Runtime class dictionary)
- KillCamDataComponent.StateSwitcherComponent - **INHERITS** -> CGF.IComponent (Runtime class __bases__)
- KillCamDataComponent.StateSwitcherComponent - **DECLARES_METHOD** -> KillCamDataComponent.StateSwitcherComponent.getState (Runtime class dictionary)
- KillCamDataComponent.StateSwitcherComponent - **DECLARES_METHOD** -> KillCamDataComponent.StateSwitcherComponent.requestState (Runtime class dictionary)
- KillCamDataComponent.BATTLE_LOG_SHELL_TYPES - **INHERITS** -> enum.IntEnum (Runtime class __bases__)
- KillCamDataComponent.BATTLE_LOG_SHELL_TYPES - **DECLARES_METHOD** -> KillCamDataComponent.BATTLE_LOG_SHELL_TYPES.getShellType (Runtime class dictionary)
- KillCamDataComponent.BATTLE_LOG_SHELL_TYPES - **DECLARES_METHOD** -> KillCamDataComponent.BATTLE_LOG_SHELL_TYPES.getType (Runtime class dictionary)
- KillCamDataComponent.BATTLE_LOG_SHELL_TYPES - **DECLARES_METHOD** -> KillCamDataComponent.BATTLE_LOG_SHELL_TYPES.getIndex (Runtime class dictionary)
- KillCamDataComponent.BATTLE_LOG_SHELL_TYPES - **DECLARES_METHOD** -> KillCamDataComponent.BATTLE_LOG_SHELL_TYPES._member_type_ (Runtime class dictionary)
- KillCamDataComponent - **IMPORTS** -> CGF (Runtime module namespace reference)
- KillCamDataComponent - **IMPORTS** -> Math (Runtime module namespace reference)
- KillCamDataComponent - **IMPORTS** -> logging (Runtime module namespace reference)
- KillCamDataComponent.Sequence - **INHERITS** -> CGF.IComponent (Runtime class __bases__)
- KillCamDataComponent.Sequence - **DECLARES_PROPERTY** -> KillCamDataComponent.Sequence.activeLayerName (Runtime property descriptor)
- KillCamDataComponent.Sequence - **DECLARES_METHOD** -> KillCamDataComponent.Sequence.syncSubSequences (Runtime class dictionary)
- KillCamDataComponent.Sequence - **DECLARES_METHOD** -> KillCamDataComponent.Sequence.addStopReaction (Runtime class dictionary)
- KillCamDataComponent.Sequence - **DECLARES_METHOD** -> KillCamDataComponent.Sequence.stop (Runtime class dictionary)
- KillCamDataComponent.Sequence - **DECLARES_PROPERTY** -> KillCamDataComponent.Sequence.layerNames (Runtime property descriptor)
- KillCamDataComponent.Sequence - **DECLARES_METHOD** -> KillCamDataComponent.Sequence.State (Runtime class dictionary)
- KillCamDataComponent.Sequence - **DECLARES_METHOD** -> KillCamDataComponent.Sequence.pause (Runtime class dictionary)
- KillCamDataComponent.Sequence - **DECLARES_METHOD** -> KillCamDataComponent.Sequence.requestLayerChangeByName (Runtime class dictionary)
- KillCamDataComponent.Sequence - **DECLARES_PROPERTY** -> KillCamDataComponent.Sequence.duration (Runtime property descriptor)
- KillCamDataComponent.Sequence - **DECLARES_PROPERTY** -> KillCamDataComponent.Sequence.speed (Runtime property descriptor)
- KillCamDataComponent.Sequence - **DECLARES_METHOD** -> KillCamDataComponent.Sequence.requestTime (Runtime class dictionary)
- KillCamDataComponent.Sequence - **DECLARES_METHOD** -> KillCamDataComponent.Sequence.addPauseReaction (Runtime class dictionary)
- KillCamDataComponent.Sequence - **DECLARES_METHOD** -> KillCamDataComponent.Sequence.removePauseReaction (Runtime class dictionary)
- KillCamDataComponent.Sequence - **DECLARES_PROPERTY** -> KillCamDataComponent.Sequence.transition (Runtime property descriptor)
- KillCamDataComponent.Sequence - **DECLARES_PROPERTY** -> KillCamDataComponent.Sequence.state (Runtime property descriptor)
- KillCamDataComponent.Sequence - **DECLARES_METHOD** -> KillCamDataComponent.Sequence.start (Runtime class dictionary)
- KillCamDataComponent.Sequence - **DECLARES_METHOD** -> KillCamDataComponent.Sequence.addStartReaction (Runtime class dictionary)
- KillCamDataComponent.Sequence - **DECLARES_METHOD** -> KillCamDataComponent.Sequence.removeStartReaction (Runtime class dictionary)
- KillCamDataComponent.Sequence - **DECLARES_PROPERTY** -> KillCamDataComponent.Sequence.time (Runtime property descriptor)
- KillCamDataComponent.Sequence - **DECLARES_METHOD** -> KillCamDataComponent.Sequence.requestLayerChange (Runtime class dictionary)
- KillCamDataComponent.Sequence - **DECLARES_METHOD** -> KillCamDataComponent.Sequence.removeStopReaction (Runtime class dictionary)
- KillCamDataComponent.Sequence - **DECLARES_PROPERTY** -> KillCamDataComponent.Sequence.activeLayerIdx (Runtime property descriptor)
- KillCamDataComponent.Sequence - **DECLARES_METHOD** -> KillCamDataComponent.Sequence.getDurationByLayerName (Runtime class dictionary)
- KillCamDataComponent.VehicleSequenceParamsAttachedComponent - **INHERITS** -> __builtin__.object (Runtime class __bases__)
- KillCamDataComponent - **EXPOSES_RUNTIME_INSTANCE** -> BWLogging.BWLogger (Instance found in module global namespace)
- KillCamDataComponent.SimulatedVehicleType - **INHERITS** -> __builtin__.object (Runtime class __bases__)
- KillCamDataComponent.KILL_CAM_STATUS_CODE - **INHERITS** -> enum.IntEnum (Runtime class __bases__)
- KillCamDataComponent.KILL_CAM_STATUS_CODE - **DECLARES_METHOD** -> KillCamDataComponent.KILL_CAM_STATUS_CODE._member_type_ (Runtime class dictionary)
- KillCamDataComponent - **IMPORTS** -> BigWorld (Runtime module namespace reference)