# VehicleGunRotator

- **Source:** REPL
- **Source Status:** CONFIRMED
- **Topic:** Equipment and Consumables
- **Identifier:** REPL://module/VehicleGunRotator
- **Objects:** 161
- **Updated:** 2026-12-02 10:57:10

## Objects

### VehicleGunRotator

- Type: module
- Evidence Levels: CONFIRMED

**Representation:**

scripts/client/VehicleGunRotator.pyc

**Attributes and Metadata (JSON):**

{
  "attribute_count": 37, 
  "attribute_names": [
    "AIMING_MODE", 
    "AimingSystems", 
    "BattleReplay", 
    "BigWorld", 
    "DEFAULT_GUN_INSTALLATION_INDEX", 
    "FEEDBACK_EVENT_ID", 
    "GunMarkerInfo", 
    "IBattleSessionProvider", 
    "ISettingsCore", 
    "Math", 
    "MatrixAnimator", 
    "SERVER_TICK_LENGTH", 
    "VEHICLE_SIEGE_STATE", 
    "VehicleGunRotator", 
    "VehicleMechanicKeys", 
    "absolute_import", 
    "calcGunPitchCorrection", 
    "calcPitchLimitsFromDesc", 
    "dependency", 
    "division", 
    "fmod", 
    "getLocalAimPoint", 
    "getShotAngles", 
    "getVehicleMechanicComponent", 
    "lrange", 
    "math", 
    "math_utils", 
    "namedtuple", 
    "partial", 
    "pi", 
    "weakref"
  ]
}

**Additional Topics:** Turrets and Guns, Vehicles

### VehicleGunRotator.AIMING_MODE

- Type: class
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "attribute_count": 5, 
  "attribute_names": [
    "SHOOTING", 
    "TARGET_LOCK", 
    "USER_DISABLED"
  ], 
  "bases": []
}

**Additional Topics:** Aiming and Accuracy, Battle Modes and Scenarios, Turrets and Guns, Vehicles

### VehicleGunRotator.DEFAULT_GUN_INSTALLATION_INDEX

- Type: constant
- Evidence Levels: CONFIRMED

**Representation:**

0

**Attributes and Metadata (JSON):**

{
  "value_type": "__builtin__.int"
}

**Additional Topics:** Turrets and Guns, Vehicles

### VehicleGunRotator.FEEDBACK_EVENT_ID

- Type: class
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "attribute_count": 88, 
  "attribute_names": [
    "DAMAGE_LOG_SUMMARY", 
    "DEFENDER_BONUS", 
    "DESTRUCTIBLES_DEFENDED", 
    "DESTRUCTIBLE_DAMAGED", 
    "DESTRUCTIBLE_DESTROYED", 
    "ENEMY_DAMAGED_DEVICE_PLAYER", 
    "ENEMY_DAMAGED_HP_PLAYER", 
    "ENEMY_SECTOR_CAPTURED", 
    "ENTITY_IN_FOCUS", 
    "EQUIPMENT_TIMER_EXPIRED", 
    "HIDE_VEHICLE_DAMAGES_DEVICES", 
    "ILLUMINATION_FLARE_SPOTTED_MARKER", 
    "INSPIRE_ASSIST", 
    "LS_GAMEPLAY_ACTION", 
    "LS_NO_HIT", 
    "MINIMAP_MARK_BASE", 
    "MINIMAP_MARK_CELL", 
    "MINIMAP_MARK_OBJECTIVE", 
    "MINIMAP_MARK_POSITION", 
    "MINIMAP_SHOW_MARKER", 
    "PLAYER_ASSIST_TO_KILL_ENEMY", 
    "PLAYER_ASSIST_TO_STUN_ENEMY", 
    "PLAYER_BLOCKED_CAPTURE", 
    "PLAYER_CAPTURED_BASE", 
    "PLAYER_DAMAGED_DEVICE_ENEMY", 
    "PLAYER_DAMAGED_HP_ENEMY", 
    "PLAYER_DROPPED_CAPTURE", 
    "PLAYER_KILLED_ENEMY", 
    "PLAYER_SPOTTED_ENEMY", 
    "PLAYER_STUN_ENEMIES", 
    "PLAYER_USED_ARMOR", 
    "POSTMORTEM_SUMMARY", 
    "SHOW_VEHICLE_DAMAGES_DEVICES", 
    "SMOKE_ASSIST", 
    "TARGET_DESIGNATOR_SPOTTED_MARKER", 
    "VEHICLE_ACTIVE_GUN_CHANGED", 
    "VEHICLE_AGGRESSIVE_DETECTION", 
    "VEHICLE_ALLY_SUPPORT", 
    "VEHICLE_AOE_HEAL", 
    "VEHICLE_AOE_INSPIRE", 
    "VEHICLE_ARMOR_MISSED", 
    "VEHICLE_ARMOR_PIERCED", 
    "VEHICLE_ARMOR_SCREEN_BLOCKED", 
    "VEHICLE_ATTRS_CHANGED", 
    "VEHICLE_BERSERK", 
    "VEHICLE_CONCENTRATION", 
    "VEHICLE_CRITICAL_HIT", 
    "VEHICLE_CRITICAL_HIT_CHASSIS", 
    "VEHICLE_CRITICAL_HIT_CHASSIS_PIERCED", 
    "VEHICLE_CUSTOM_MARKER", 
    "VEHICLE_DEAD", 
    "VEHICLE_DEBUFF", 
    "VEHICLE_DETECTED", 
    "VEHICLE_FAST_RECHARGE", 
    "VEHICLE_FRONTLINE_REGENERATION_KIT_ACTIVE", 
    "VEHICLE_FRONTLINE_STEALTH_RADAR_ACTIVE", 
    "VEHICLE_HAS_AMMO", 
    "VEHICLE_HEALTH", 
    "VEHICLE_HEALTH_ADDED", 
    "VEHICLE_HEAL_POINT", 
    "VEHICLE_HIT", 
    "VEHICLE_HUNTER", 
    "VEHICLE_INSPIRE", 
    "VEHICLE_JUGGERNAUT", 
    "VEHICLE_MARCH", 
    "VEHICLE_PASSIVE_ENGINEERING", 
    "VEHICLE_POINT_RECON", 
    "VEHICLE_RECOVERY_CANCELED", 
    "VEHICLE_RECOVERY_KEY_PRESSED", 
    "VEHICLE_RECOVERY_STATE_UPDATE", 
    "VEHICLE_RED_LINE", 
    "VEHICLE_REPAIR_POINT", 
    "VEHICLE_RICOCHET", 
    "VEHICLE_RISKY_ATTACK_BUFF", 
    "VEHICLE_RISKY_ATTACK_HEAL", 
    "VEHICLE_SHOW_MARKER", 
    "VEHICLE_SHOW_MESSAGE", 
    "VEHICLE_SIGHT_POINTER_SPOTTED", 
    "VEHICLE_SNIPER", 
    "VEHICLE_STUN", 
    "VEHICLE_SURE_SHOT", 
    "VEHICLE_TRACK_BLOCKED", 
    "VEHICLE_VISIBILITY_CHANGED", 
    "VEHICLE_WHEEL_BLOCKED"
  ], 
  "bases": [
    "__builtin__.object"
  ]
}

**Additional Topics:** Events and Handlers, Turrets and Guns, Vehicles

### VehicleGunRotator.GunMarkerInfo

- Type: class
- Evidence Levels: CONFIRMED

**Documentation:**

GunMarkerInfo(gunInstallationIndex, gunIndex, position, direction, size, dualAccSize, sizeOffset, collData)

**Attributes and Metadata (JSON):**

{
  "attribute_count": 20, 
  "attribute_names": [
    "_asdict", 
    "_fields", 
    "_make", 
    "_replace", 
    "collData", 
    "direction", 
    "dualAccSize", 
    "gunIndex", 
    "gunInstallationIndex", 
    "position", 
    "size", 
    "sizeOffset"
  ], 
  "bases": [
    "__builtin__.tuple"
  ]
}

**Additional Topics:** Turrets and Guns, Aiming and Accuracy, Battle Interface and HUD, Vehicles

### VehicleGunRotator.GunMarkerInfo._asdict

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (t)

**Attributes and Metadata (JSON):**

{
  "owner_class": "VehicleGunRotator.GunMarkerInfo"
}

**Additional Topics:** Turrets and Guns, Aiming and Accuracy, Battle Interface and HUD, Vehicles

### VehicleGunRotator.GunMarkerInfo._make

- Type: method
- Evidence Levels: CONFIRMED

**Documentation:**

Make a new GunMarkerInfo object from a sequence or iterable

**Attributes and Metadata (JSON):**

{
  "owner_class": "VehicleGunRotator.GunMarkerInfo"
}

**Additional Topics:** Turrets and Guns, Aiming and Accuracy, Battle Interface and HUD, Vehicles

### VehicleGunRotator.GunMarkerInfo._replace

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (_self, **kwds)

**Documentation:**

Return a new GunMarkerInfo object replacing specified fields with new values

**Attributes and Metadata (JSON):**

{
  "owner_class": "VehicleGunRotator.GunMarkerInfo"
}

**Additional Topics:** Turrets and Guns, Aiming and Accuracy, Battle Interface and HUD, Vehicles

### VehicleGunRotator.GunMarkerInfo.collData

- Type: property
- Evidence Levels: CONFIRMED

**Documentation:**

Alias for field number 7

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "VehicleGunRotator.GunMarkerInfo"
}

**Additional Topics:** Turrets and Guns, Aiming and Accuracy, Battle Interface and HUD, Vehicles

### VehicleGunRotator.GunMarkerInfo.direction

- Type: property
- Evidence Levels: CONFIRMED

**Documentation:**

Alias for field number 3

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "VehicleGunRotator.GunMarkerInfo"
}

**Additional Topics:** Turrets and Guns, Aiming and Accuracy, Battle Interface and HUD, Vehicles

### VehicleGunRotator.GunMarkerInfo.dualAccSize

- Type: property
- Evidence Levels: CONFIRMED

**Documentation:**

Alias for field number 5

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "VehicleGunRotator.GunMarkerInfo"
}

**Additional Topics:** Turrets and Guns, Aiming and Accuracy, Battle Interface and HUD, Vehicles

### VehicleGunRotator.GunMarkerInfo.gunIndex

- Type: property
- Evidence Levels: CONFIRMED

**Documentation:**

Alias for field number 1

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "VehicleGunRotator.GunMarkerInfo"
}

**Additional Topics:** Turrets and Guns, Aiming and Accuracy, Battle Interface and HUD, Vehicles

### VehicleGunRotator.GunMarkerInfo.gunInstallationIndex

- Type: property
- Evidence Levels: CONFIRMED

**Documentation:**

Alias for field number 0

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "VehicleGunRotator.GunMarkerInfo"
}

**Additional Topics:** Turrets and Guns, Aiming and Accuracy, Battle Interface and HUD, Vehicles

### VehicleGunRotator.GunMarkerInfo.position

- Type: property
- Evidence Levels: CONFIRMED

**Documentation:**

Alias for field number 2

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "VehicleGunRotator.GunMarkerInfo"
}

**Additional Topics:** Turrets and Guns, Aiming and Accuracy, Battle Interface and HUD, Vehicles

### VehicleGunRotator.GunMarkerInfo.size

- Type: property
- Evidence Levels: CONFIRMED

**Documentation:**

Alias for field number 4

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "VehicleGunRotator.GunMarkerInfo"
}

**Additional Topics:** Turrets and Guns, Aiming and Accuracy, Battle Interface and HUD, Vehicles

### VehicleGunRotator.GunMarkerInfo.sizeOffset

- Type: property
- Evidence Levels: CONFIRMED

**Documentation:**

Alias for field number 6

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "VehicleGunRotator.GunMarkerInfo"
}

**Additional Topics:** Turrets and Guns, Aiming and Accuracy, Battle Interface and HUD, Vehicles

### VehicleGunRotator.IBattleSessionProvider

- Type: class
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "attribute_count": 41, 
  "attribute_names": [
    "addArenaCtrl", 
    "addHitDirection", 
    "addViewComponent", 
    "arenaVisitor", 
    "battleCache", 
    "dynamic", 
    "exit", 
    "getArenaDP", 
    "getCtx", 
    "getExitResult", 
    "handleContexChatCommand", 
    "handleShortcutChatCommand", 
    "invalidateVehicleState", 
    "invitations", 
    "isReplayPlaying", 
    "movingToRespawnBase", 
    "onBattleSessionStart", 
    "onBattleSessionStop", 
    "onUpdateObservedVehicleData", 
    "registerViewComponents", 
    "registerViewComponentsCtrl", 
    "removeArenaCtrl", 
    "removeViewComponent", 
    "repairPointAction", 
    "sendRequest", 
    "setPlayerVehicle", 
    "setVehicleHealth", 
    "shared", 
    "start", 
    "startVehicleVisual", 
    "stop", 
    "stopVehicleVisual", 
    "switchToPostmortem", 
    "switchVehicle", 
    "updateAvatarPrivateStats", 
    "updateObservedVehicleData", 
    "updateVehicleEffects", 
    "updateVehicleQuickShellChanger"
  ], 
  "bases": [
    "__builtin__.object"
  ]
}

**Additional Topics:** Battle Logic, Turrets and Guns, Vehicles

### VehicleGunRotator.IBattleSessionProvider.addArenaCtrl

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, controller)

**Attributes and Metadata (JSON):**

{
  "owner_class": "VehicleGunRotator.IBattleSessionProvider"
}

**Additional Topics:** Battle Logic, Turrets and Guns, Vehicles

### VehicleGunRotator.IBattleSessionProvider.addHitDirection

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, hitDirYaw, attackerID, damage, isBlocked, critFlags, isHighExplosive, damagedID, attackReasonID)

**Attributes and Metadata (JSON):**

{
  "owner_class": "VehicleGunRotator.IBattleSessionProvider"
}

**Additional Topics:** Battle Logic, Damage and Destruction, Turrets and Guns, Vehicles

### VehicleGunRotator.IBattleSessionProvider.addViewComponent

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, componentID, component, **kwargs)

**Attributes and Metadata (JSON):**

{
  "owner_class": "VehicleGunRotator.IBattleSessionProvider"
}

**Additional Topics:** User Interface, Battle Logic, Entities and Components, Turrets and Guns

### VehicleGunRotator.IBattleSessionProvider.arenaVisitor

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "VehicleGunRotator.IBattleSessionProvider"
}

**Additional Topics:** Battle Logic, Turrets and Guns, Vehicles

### VehicleGunRotator.IBattleSessionProvider.battleCache

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "VehicleGunRotator.IBattleSessionProvider"
}

**Additional Topics:** Battle Logic, Turrets and Guns, Vehicles

### VehicleGunRotator.IBattleSessionProvider.dynamic

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "VehicleGunRotator.IBattleSessionProvider"
}

**Additional Topics:** Battle Logic, Turrets and Guns, Vehicles

### VehicleGunRotator.IBattleSessionProvider.exit

- Type: method
- Evidence Levels: CONFIRMED
- Signature: ()

**Attributes and Metadata (JSON):**

{
  "owner_class": "VehicleGunRotator.IBattleSessionProvider"
}

**Additional Topics:** Battle Logic, Turrets and Guns, Vehicles

### VehicleGunRotator.IBattleSessionProvider.getArenaDP

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "VehicleGunRotator.IBattleSessionProvider"
}

**Additional Topics:** Battle Logic, Turrets and Guns, Vehicles

### VehicleGunRotator.IBattleSessionProvider.getCtx

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "VehicleGunRotator.IBattleSessionProvider"
}

**Additional Topics:** Battle Logic, Turrets and Guns, Vehicles

### VehicleGunRotator.IBattleSessionProvider.getExitResult

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "VehicleGunRotator.IBattleSessionProvider"
}

**Additional Topics:** Battle Logic, Turrets and Guns, Vehicles

### VehicleGunRotator.IBattleSessionProvider.handleContexChatCommand

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, key)

**Attributes and Metadata (JSON):**

{
  "owner_class": "VehicleGunRotator.IBattleSessionProvider"
}

**Additional Topics:** Battle Logic, Social Features and Communication, Turrets and Guns, Vehicles

### VehicleGunRotator.IBattleSessionProvider.handleShortcutChatCommand

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, key)

**Attributes and Metadata (JSON):**

{
  "owner_class": "VehicleGunRotator.IBattleSessionProvider"
}

**Additional Topics:** Battle Logic, Controls and Input, Social Features and Communication, Turrets and Guns

### VehicleGunRotator.IBattleSessionProvider.invalidateVehicleState

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "VehicleGunRotator.IBattleSessionProvider"
}

**Additional Topics:** Battle Logic, Security and Validation, Turrets and Guns, Vehicles

### VehicleGunRotator.IBattleSessionProvider.invitations

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "VehicleGunRotator.IBattleSessionProvider"
}

**Additional Topics:** Battle Logic, Turrets and Guns, Vehicles

### VehicleGunRotator.IBattleSessionProvider.isReplayPlaying

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "VehicleGunRotator.IBattleSessionProvider"
}

**Additional Topics:** Battle Logic, Replays and Battle Recording, Turrets and Guns, Vehicles

### VehicleGunRotator.IBattleSessionProvider.movingToRespawnBase

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "VehicleGunRotator.IBattleSessionProvider"
}

**Additional Topics:** Battle Logic, Turrets and Guns, Vehicles

### VehicleGunRotator.IBattleSessionProvider.registerViewComponents

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, *data)

**Attributes and Metadata (JSON):**

{
  "owner_class": "VehicleGunRotator.IBattleSessionProvider"
}

**Additional Topics:** User Interface, Battle Logic, Entities and Components, Turrets and Guns

### VehicleGunRotator.IBattleSessionProvider.registerViewComponentsCtrl

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, controller)

**Attributes and Metadata (JSON):**

{
  "owner_class": "VehicleGunRotator.IBattleSessionProvider"
}

**Additional Topics:** User Interface, Battle Logic, Entities and Components, Turrets and Guns

### VehicleGunRotator.IBattleSessionProvider.removeArenaCtrl

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, controller)

**Attributes and Metadata (JSON):**

{
  "owner_class": "VehicleGunRotator.IBattleSessionProvider"
}

**Additional Topics:** Battle Logic, Turrets and Guns, Vehicles

### VehicleGunRotator.IBattleSessionProvider.removeViewComponent

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, componentID)

**Attributes and Metadata (JSON):**

{
  "owner_class": "VehicleGunRotator.IBattleSessionProvider"
}

**Additional Topics:** User Interface, Battle Logic, Entities and Components, Turrets and Guns

### VehicleGunRotator.IBattleSessionProvider.repairPointAction

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, repairPointIndex, action, nextActionTime)

**Attributes and Metadata (JSON):**

{
  "owner_class": "VehicleGunRotator.IBattleSessionProvider"
}

**Additional Topics:** Battle Logic, Turrets and Guns, Vehicles

### VehicleGunRotator.IBattleSessionProvider.sendRequest

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "VehicleGunRotator.IBattleSessionProvider"
}

**Additional Topics:** Battle Logic, Client-Server Communication, Missions and Objectives, Turrets and Guns

### VehicleGunRotator.IBattleSessionProvider.setPlayerVehicle

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, vID, vDesc)

**Attributes and Metadata (JSON):**

{
  "owner_class": "VehicleGunRotator.IBattleSessionProvider"
}

**Additional Topics:** Battle Logic, Turrets and Guns, Vehicles

### VehicleGunRotator.IBattleSessionProvider.setVehicleHealth

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, isPlayerVehicle, vehicleID, newHealth, attackerID, attackReasonID)

**Attributes and Metadata (JSON):**

{
  "owner_class": "VehicleGunRotator.IBattleSessionProvider"
}

**Additional Topics:** Battle Logic, Damage and Destruction, Turrets and Guns, Vehicles

### VehicleGunRotator.IBattleSessionProvider.shared

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "VehicleGunRotator.IBattleSessionProvider"
}

**Additional Topics:** Battle Logic, Turrets and Guns, Vehicles

### VehicleGunRotator.IBattleSessionProvider.start

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, setup)

**Attributes and Metadata (JSON):**

{
  "owner_class": "VehicleGunRotator.IBattleSessionProvider"
}

**Additional Topics:** Battle Logic, Turrets and Guns, Vehicles

### VehicleGunRotator.IBattleSessionProvider.startVehicleVisual

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "VehicleGunRotator.IBattleSessionProvider"
}

**Additional Topics:** Battle Logic, Turrets and Guns, Vehicles

### VehicleGunRotator.IBattleSessionProvider.stop

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "VehicleGunRotator.IBattleSessionProvider"
}

**Additional Topics:** Battle Logic, Turrets and Guns, Vehicles

### VehicleGunRotator.IBattleSessionProvider.stopVehicleVisual

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, vehicleID, isPlayerVehicle)

**Attributes and Metadata (JSON):**

{
  "owner_class": "VehicleGunRotator.IBattleSessionProvider"
}

**Additional Topics:** Battle Logic, Turrets and Guns, Vehicles

### VehicleGunRotator.IBattleSessionProvider.switchToPostmortem

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "VehicleGunRotator.IBattleSessionProvider"
}

**Additional Topics:** Battle Logic, Turrets and Guns, Vehicles

### VehicleGunRotator.IBattleSessionProvider.switchVehicle

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, vehicleID)

**Attributes and Metadata (JSON):**

{
  "owner_class": "VehicleGunRotator.IBattleSessionProvider"
}

**Additional Topics:** Battle Logic, Turrets and Guns, Vehicles

### VehicleGunRotator.IBattleSessionProvider.updateAvatarPrivateStats

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, stats)

**Attributes and Metadata (JSON):**

{
  "owner_class": "VehicleGunRotator.IBattleSessionProvider"
}

**Additional Topics:** Battle Logic, Entities and Components, Turrets and Guns, Vehicles

### VehicleGunRotator.IBattleSessionProvider.updateObservedVehicleData

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, vID, extraData)

**Attributes and Metadata (JSON):**

{
  "owner_class": "VehicleGunRotator.IBattleSessionProvider"
}

**Additional Topics:** Battle Logic, Turrets and Guns, Vehicles

### VehicleGunRotator.IBattleSessionProvider.updateVehicleEffects

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, vehicle)

**Attributes and Metadata (JSON):**

{
  "owner_class": "VehicleGunRotator.IBattleSessionProvider"
}

**Additional Topics:** Battle Logic, Visual Effects, Turrets and Guns, Vehicles

### VehicleGunRotator.IBattleSessionProvider.updateVehicleQuickShellChanger

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, isActive)

**Attributes and Metadata (JSON):**

{
  "owner_class": "VehicleGunRotator.IBattleSessionProvider"
}

**Additional Topics:** Ballistics and Shells, Battle Logic, Turrets and Guns, Vehicles

### VehicleGunRotator.ISettingsCore

- Type: class
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "attribute_count": 29, 
  "attribute_names": [
    "applySetting", 
    "applySettings", 
    "applyStorages", 
    "clear", 
    "clearStorages", 
    "confirmChanges", 
    "fini", 
    "getApplyMethod", 
    "getSetting", 
    "init", 
    "interfaceScale", 
    "isReady", 
    "isSettingChanged", 
    "onOnceOnlyHintsChanged", 
    "onSettingsApplied", 
    "onSettingsChanged", 
    "onSettingsReady", 
    "options", 
    "packSettings", 
    "previewSetting", 
    "revertSettings", 
    "serverSettings", 
    "setOverrideSettings", 
    "storages", 
    "unsetOverrideSettings"
  ], 
  "bases": [
    "__builtin__.object"
  ]
}

**Additional Topics:** Resources and Configuration, Turrets and Guns, Vehicles, XML and Game Configuration

### VehicleGunRotator.ISettingsCore.applySetting

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, key, value)

**Attributes and Metadata (JSON):**

{
  "owner_class": "VehicleGunRotator.ISettingsCore"
}

**Additional Topics:** Resources and Configuration, Turrets and Guns, Vehicles, XML and Game Configuration

### VehicleGunRotator.ISettingsCore.applySettings

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, diff)

**Attributes and Metadata (JSON):**

{
  "owner_class": "VehicleGunRotator.ISettingsCore"
}

**Additional Topics:** Resources and Configuration, Turrets and Guns, Vehicles, XML and Game Configuration

### VehicleGunRotator.ISettingsCore.applyStorages

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "VehicleGunRotator.ISettingsCore"
}

**Additional Topics:** Resources and Configuration, Turrets and Guns, Vehicles, XML and Game Configuration

### VehicleGunRotator.ISettingsCore.clear

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "VehicleGunRotator.ISettingsCore"
}

**Additional Topics:** Resources and Configuration, Turrets and Guns, Vehicles, XML and Game Configuration

### VehicleGunRotator.ISettingsCore.clearStorages

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "VehicleGunRotator.ISettingsCore"
}

**Additional Topics:** Resources and Configuration, Turrets and Guns, Vehicles, XML and Game Configuration

### VehicleGunRotator.ISettingsCore.confirmChanges

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, confirmators)

**Attributes and Metadata (JSON):**

{
  "owner_class": "VehicleGunRotator.ISettingsCore"
}

**Additional Topics:** Resources and Configuration, Turrets and Guns, Vehicles, XML and Game Configuration

### VehicleGunRotator.ISettingsCore.fini

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "VehicleGunRotator.ISettingsCore"
}

**Additional Topics:** Resources and Configuration, Turrets and Guns, Vehicles, XML and Game Configuration

### VehicleGunRotator.ISettingsCore.getApplyMethod

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, diff)

**Attributes and Metadata (JSON):**

{
  "owner_class": "VehicleGunRotator.ISettingsCore"
}

**Additional Topics:** Resources and Configuration, Turrets and Guns, Vehicles, XML and Game Configuration

### VehicleGunRotator.ISettingsCore.getSetting

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, name)

**Attributes and Metadata (JSON):**

{
  "owner_class": "VehicleGunRotator.ISettingsCore"
}

**Additional Topics:** Resources and Configuration, Turrets and Guns, Vehicles, XML and Game Configuration

### VehicleGunRotator.ISettingsCore.init

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "VehicleGunRotator.ISettingsCore"
}

**Additional Topics:** Resources and Configuration, Turrets and Guns, Vehicles, XML and Game Configuration

### VehicleGunRotator.ISettingsCore.interfaceScale

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "VehicleGunRotator.ISettingsCore"
}

**Additional Topics:** Resources and Configuration, Turrets and Guns, Vehicles, XML and Game Configuration

### VehicleGunRotator.ISettingsCore.isReady

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "VehicleGunRotator.ISettingsCore"
}

**Additional Topics:** Resources and Configuration, Turrets and Guns, Vehicles, XML and Game Configuration

### VehicleGunRotator.ISettingsCore.isSettingChanged

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, name, value)

**Attributes and Metadata (JSON):**

{
  "owner_class": "VehicleGunRotator.ISettingsCore"
}

**Additional Topics:** Resources and Configuration, Turrets and Guns, Vehicles, XML and Game Configuration

### VehicleGunRotator.ISettingsCore.options

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "VehicleGunRotator.ISettingsCore"
}

**Additional Topics:** Resources and Configuration, Turrets and Guns, Vehicles, XML and Game Configuration

### VehicleGunRotator.ISettingsCore.packSettings

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, names)

**Attributes and Metadata (JSON):**

{
  "owner_class": "VehicleGunRotator.ISettingsCore"
}

**Additional Topics:** Resources and Configuration, Turrets and Guns, Vehicles, XML and Game Configuration

### VehicleGunRotator.ISettingsCore.previewSetting

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, name, value)

**Attributes and Metadata (JSON):**

{
  "owner_class": "VehicleGunRotator.ISettingsCore"
}

**Additional Topics:** User Interface, Resources and Configuration, Turrets and Guns, Vehicles

### VehicleGunRotator.ISettingsCore.revertSettings

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "VehicleGunRotator.ISettingsCore"
}

**Additional Topics:** Resources and Configuration, Turrets and Guns, Vehicles, XML and Game Configuration

### VehicleGunRotator.ISettingsCore.serverSettings

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "VehicleGunRotator.ISettingsCore"
}

**Additional Topics:** Client-Server Communication, Resources and Configuration, Turrets and Guns, Vehicles

### VehicleGunRotator.ISettingsCore.setOverrideSettings

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, overrideDict, disableStorages)

**Attributes and Metadata (JSON):**

{
  "owner_class": "VehicleGunRotator.ISettingsCore"
}

**Additional Topics:** Resources and Configuration, Turrets and Guns, Vehicles, XML and Game Configuration

### VehicleGunRotator.ISettingsCore.storages

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "VehicleGunRotator.ISettingsCore"
}

**Additional Topics:** Resources and Configuration, Turrets and Guns, Vehicles, XML and Game Configuration

### VehicleGunRotator.ISettingsCore.unsetOverrideSettings

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "VehicleGunRotator.ISettingsCore"
}

**Additional Topics:** Resources and Configuration, Turrets and Guns, Vehicles, XML and Game Configuration

### VehicleGunRotator.MatrixAnimator

- Type: class
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "attribute_count": 8, 
  "attribute_names": [
    "destroy", 
    "matrix", 
    "update"
  ], 
  "bases": [
    "__builtin__.object"
  ]
}

**Additional Topics:** Animation, Turrets and Guns, Vehicles

### VehicleGunRotator.MatrixAnimator.destroy

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "VehicleGunRotator.MatrixAnimator"
}

**Additional Topics:** Animation, Damage and Destruction, Turrets and Guns, Vehicles

### VehicleGunRotator.MatrixAnimator.matrix

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "VehicleGunRotator.MatrixAnimator"
}

**Additional Topics:** Animation, Turrets and Guns, Vehicles

### VehicleGunRotator.MatrixAnimator.update

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, matrix, time)

**Attributes and Metadata (JSON):**

{
  "owner_class": "VehicleGunRotator.MatrixAnimator"
}

**Additional Topics:** Animation, Turrets and Guns, Vehicles

### VehicleGunRotator.SERVER_TICK_LENGTH

- Type: constant
- Evidence Levels: CONFIRMED

**Representation:**

0.1

**Attributes and Metadata (JSON):**

{
  "value_type": "__builtin__.float"
}

**Additional Topics:** Client-Server Communication, Timers and Scheduling, Turrets and Guns, Vehicles

### VehicleGunRotator.VEHICLE_SIEGE_STATE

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

**Additional Topics:** Turrets and Guns, Vehicles

### VehicleGunRotator.VEHICLE_SIEGE_STATE.getMode

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (cls, siegeState)

**Attributes and Metadata (JSON):**

{
  "owner_class": "VehicleGunRotator.VEHICLE_SIEGE_STATE"
}

**Additional Topics:** Battle Modes and Scenarios, Turrets and Guns, Vehicles

### VehicleGunRotator.VEHICLE_SIEGE_STATE.isEnabled

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (cls, siegeState)

**Attributes and Metadata (JSON):**

{
  "owner_class": "VehicleGunRotator.VEHICLE_SIEGE_STATE"
}

**Additional Topics:** Turrets and Guns, Vehicles

### VehicleGunRotator.VEHICLE_SIEGE_STATE.toString

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (cls, siegeState)

**Attributes and Metadata (JSON):**

{
  "owner_class": "VehicleGunRotator.VEHICLE_SIEGE_STATE"
}

**Additional Topics:** Turrets and Guns, Vehicles

### VehicleGunRotator.VehicleGunRotator

- Type: class
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "attribute_count": 82, 
  "attribute_names": [
    "ANGLE_EPS", 
    "USE_LOCK_PREDICTION", 
    "_VehicleGunRotator__AIMING_PERFECTION_DELAY", 
    "_VehicleGunRotator__AIMING_PERFECTION_RANGE", 
    "_VehicleGunRotator__INSUFFICIENT_TIME_DIFF", 
    "_VehicleGunRotator__MAX_TIME_DIFF", 
    "_VehicleGunRotator__ROTATION_TICK_LENGTH", 
    "_VehicleGunRotator__TURRET_YAW_ALLOWED_ERROR_CONST", 
    "_VehicleGunRotator__TURRET_YAW_ALLOWED_ERROR_FACTOR", 
    "_VehicleGunRotator__applyTurretYawLimits", 
    "_VehicleGunRotator__calcAngleBetweenShotPointAndMarker", 
    "_VehicleGunRotator__getCappedShotTargetInfo", 
    "_VehicleGunRotator__getGunInstallationShotsInfo", 
    "_VehicleGunRotator__getGunMarkerInfo", 
    "_VehicleGunRotator__getGunPitchLimits", 
    "_VehicleGunRotator__getGunStaticPitch", 
    "_VehicleGunRotator__getRotationWays", 
    "_VehicleGunRotator__getShotPosition", 
    "_VehicleGunRotator__getSupportMarkersInfo", 
    "_VehicleGunRotator__getTargetedEnemyForGun", 
    "_VehicleGunRotator__getTimeDiff", 
    "_VehicleGunRotator__getTurretStaticYaw", 
    "_VehicleGunRotator__getTurretYawLimits", 
    "_VehicleGunRotator__getTurretYawWithSpeedLimit", 
    "_VehicleGunRotator__isOutOfLimits", 
    "_VehicleGunRotator__onTick", 
    "_VehicleGunRotator__onVehicleFeedbackReceived", 
    "_VehicleGunRotator__rotate", 
    "_VehicleGunRotator__sessionProvider", 
    "_VehicleGunRotator__set_clientMode", 
    "_VehicleGunRotator__set_shotPointSourceFunctor", 
    "_VehicleGunRotator__set_showServerMarker", 
    "_VehicleGunRotator__set_targetLastShotPoint", 
    "_VehicleGunRotator__shotPointSourceFunctor_Default", 
    "_VehicleGunRotator__stopTrackingWithPerfection", 
    "_VehicleGunRotator__syncWithServerTurretYaw", 
    "_VehicleGunRotator__trackPointOnServer", 
    "_VehicleGunRotator__updateGunMarker", 
    "_VehicleGunRotator__updateGunMatrix", 
    "_VehicleGunRotator__updateShotPointOnServer", 
    "_VehicleGunRotator__updateTurretMatrix", 
    "applySettings", 
    "clientMode", 
    "destroy", 
    "dispersionAngle", 
    "fixShotPosition", 
    "forceGunParams", 
    "getAttachedVehicleID", 
    "getAvatarOwnVehicleStabilisedMatrix", 
    "getCurShotDispersionAngles", 
    "getCurShotPosition", 
    "getNextGunPitch", 
    "getNextTurretYaw", 
    "getShotParams", 
    "gunMatrix", 
    "gunPitch", 
    "lock", 
    "markerInfo", 
    "maxturretRotationSpeed", 
    "predictLockedTargetShotPoint", 
    "reset", 
    "setShotPosition", 
    "settingsCore", 
    "shotPointSourceFunctor", 
    "showServerMarker", 
    "start", 
    "stop", 
    "stopTrackingOnServer", 
    "switchActiveGun", 
    "targetLastShotPoint", 
    "turretMatrix", 
    "turretRotationSpeed", 
    "turretYaw", 
    "unFixShotPosition", 
    "update", 
    "updateMultiGunCollisionData", 
    "updateRotationAndGunMarker"
  ], 
  "bases": [
    "__builtin__.object"
  ]
}

**Additional Topics:** Turrets and Guns, Vehicles

### VehicleGunRotator.VehicleGunRotator._VehicleGunRotator__applyTurretYawLimits

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, diff, angle, limits)

**Attributes and Metadata (JSON):**

{
  "owner_class": "VehicleGunRotator.VehicleGunRotator"
}

**Additional Topics:** Turrets and Guns, Vehicles

### VehicleGunRotator.VehicleGunRotator._VehicleGunRotator__calcAngleBetweenShotPointAndMarker

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "VehicleGunRotator.VehicleGunRotator"
}

**Additional Topics:** Battle Interface and HUD, Turrets and Guns, Vehicles

### VehicleGunRotator.VehicleGunRotator._VehicleGunRotator__getCappedShotTargetInfo

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, shotPos, shotVec, shotDescr)

**Attributes and Metadata (JSON):**

{
  "owner_class": "VehicleGunRotator.VehicleGunRotator"
}

**Additional Topics:** Turrets and Guns, Vehicles

### VehicleGunRotator.VehicleGunRotator._VehicleGunRotator__getGunInstallationShotsInfo

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, gunInstallationIndex)

**Attributes and Metadata (JSON):**

{
  "owner_class": "VehicleGunRotator.VehicleGunRotator"
}

**Additional Topics:** Turrets and Guns, Vehicles

### VehicleGunRotator.VehicleGunRotator._VehicleGunRotator__getGunMarkerInfo

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, shotPos, shotVec, dispersionAngles, gunIndex)

**Attributes and Metadata (JSON):**

{
  "owner_class": "VehicleGunRotator.VehicleGunRotator"
}

**Additional Topics:** Turrets and Guns, Aiming and Accuracy, Battle Interface and HUD, Vehicles

### VehicleGunRotator.VehicleGunRotator._VehicleGunRotator__getGunPitchLimits

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "VehicleGunRotator.VehicleGunRotator"
}

**Additional Topics:** Turrets and Guns, Vehicles

### VehicleGunRotator.VehicleGunRotator._VehicleGunRotator__getGunStaticPitch

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "VehicleGunRotator.VehicleGunRotator"
}

**Additional Topics:** Turrets and Guns, Vehicles

### VehicleGunRotator.VehicleGunRotator._VehicleGunRotator__getRotationWays

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, curAngle, shotAngle)

**Attributes and Metadata (JSON):**

{
  "owner_class": "VehicleGunRotator.VehicleGunRotator"
}

**Additional Topics:** Turrets and Guns, Vehicles

### VehicleGunRotator.VehicleGunRotator._VehicleGunRotator__getShotPosition

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "VehicleGunRotator.VehicleGunRotator"
}

**Additional Topics:** Turrets and Guns, Vehicles

### VehicleGunRotator.VehicleGunRotator._VehicleGunRotator__getSupportMarkersInfo

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "VehicleGunRotator.VehicleGunRotator"
}

**Additional Topics:** Battle Interface and HUD, Turrets and Guns, Vehicles

### VehicleGunRotator.VehicleGunRotator._VehicleGunRotator__getTargetedEnemyForGun

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, gunShotPosition, excludeTeam)

**Attributes and Metadata (JSON):**

{
  "owner_class": "VehicleGunRotator.VehicleGunRotator"
}

**Additional Topics:** Turrets and Guns, Vehicles

### VehicleGunRotator.VehicleGunRotator._VehicleGunRotator__getTimeDiff

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "VehicleGunRotator.VehicleGunRotator"
}

**Additional Topics:** Turrets and Guns, Vehicles

### VehicleGunRotator.VehicleGunRotator._VehicleGunRotator__getTurretStaticYaw

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "VehicleGunRotator.VehicleGunRotator"
}

**Additional Topics:** Turrets and Guns, Vehicles

### VehicleGunRotator.VehicleGunRotator._VehicleGunRotator__getTurretYawLimits

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "VehicleGunRotator.VehicleGunRotator"
}

**Additional Topics:** Turrets and Guns, Vehicles

### VehicleGunRotator.VehicleGunRotator._VehicleGunRotator__getTurretYawWithSpeedLimit

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, angle, diff, limit)

**Attributes and Metadata (JSON):**

{
  "owner_class": "VehicleGunRotator.VehicleGunRotator"
}

**Additional Topics:** Turrets and Guns, Vehicles, Vehicle Physics and Movement

### VehicleGunRotator.VehicleGunRotator._VehicleGunRotator__isOutOfLimits

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, angle, limits)

**Attributes and Metadata (JSON):**

{
  "owner_class": "VehicleGunRotator.VehicleGunRotator"
}

**Additional Topics:** Turrets and Guns, Vehicles

### VehicleGunRotator.VehicleGunRotator._VehicleGunRotator__onTick

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "VehicleGunRotator.VehicleGunRotator"
}

**Additional Topics:** Timers and Scheduling, Turrets and Guns, Vehicles

### VehicleGunRotator.VehicleGunRotator._VehicleGunRotator__onVehicleFeedbackReceived

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, eventID, vehicleID, value)

**Attributes and Metadata (JSON):**

{
  "owner_class": "VehicleGunRotator.VehicleGunRotator"
}

**Additional Topics:** Turrets and Guns, Vehicles

### VehicleGunRotator.VehicleGunRotator._VehicleGunRotator__rotate

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, shotPoint, timeDiff)

**Attributes and Metadata (JSON):**

{
  "owner_class": "VehicleGunRotator.VehicleGunRotator"
}

**Additional Topics:** Turrets and Guns, Vehicles

### VehicleGunRotator.VehicleGunRotator._VehicleGunRotator__set_clientMode

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, value)

**Attributes and Metadata (JSON):**

{
  "owner_class": "VehicleGunRotator.VehicleGunRotator"
}

**Additional Topics:** Battle Modes and Scenarios, Client-Server Communication, Turrets and Guns, Vehicles

### VehicleGunRotator.VehicleGunRotator._VehicleGunRotator__set_shotPointSourceFunctor

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, value)

**Attributes and Metadata (JSON):**

{
  "owner_class": "VehicleGunRotator.VehicleGunRotator"
}

**Additional Topics:** Turrets and Guns, Vehicles

### VehicleGunRotator.VehicleGunRotator._VehicleGunRotator__set_showServerMarker

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, value)

**Attributes and Metadata (JSON):**

{
  "owner_class": "VehicleGunRotator.VehicleGunRotator"
}

**Additional Topics:** Client-Server Communication, Battle Interface and HUD, Turrets and Guns, Vehicles

### VehicleGunRotator.VehicleGunRotator._VehicleGunRotator__set_targetLastShotPoint

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, value)

**Attributes and Metadata (JSON):**

{
  "owner_class": "VehicleGunRotator.VehicleGunRotator"
}

**Additional Topics:** Turrets and Guns, Vehicles

### VehicleGunRotator.VehicleGunRotator._VehicleGunRotator__shotPointSourceFunctor_Default

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "VehicleGunRotator.VehicleGunRotator"
}

**Additional Topics:** Turrets and Guns, Vehicles

### VehicleGunRotator.VehicleGunRotator._VehicleGunRotator__stopTrackingWithPerfection

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "VehicleGunRotator.VehicleGunRotator"
}

**Additional Topics:** Turrets and Guns, Vehicles, Vehicle Physics and Movement

### VehicleGunRotator.VehicleGunRotator._VehicleGunRotator__syncWithServerTurretYaw

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, turretYaw)

**Attributes and Metadata (JSON):**

{
  "owner_class": "VehicleGunRotator.VehicleGunRotator"
}

**Additional Topics:** Client-Server Communication, Turrets and Guns, Vehicles

### VehicleGunRotator.VehicleGunRotator._VehicleGunRotator__trackPointOnServer

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, shotPoint)

**Attributes and Metadata (JSON):**

{
  "owner_class": "VehicleGunRotator.VehicleGunRotator"
}

**Additional Topics:** Client-Server Communication, Turrets and Guns, Vehicles, Vehicle Physics and Movement

### VehicleGunRotator.VehicleGunRotator._VehicleGunRotator__updateGunMarker

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "VehicleGunRotator.VehicleGunRotator"
}

**Additional Topics:** Turrets and Guns, Aiming and Accuracy, Battle Interface and HUD, Vehicles

### VehicleGunRotator.VehicleGunRotator._VehicleGunRotator__updateGunMatrix

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, pitch, time)

**Attributes and Metadata (JSON):**

{
  "owner_class": "VehicleGunRotator.VehicleGunRotator"
}

**Additional Topics:** Turrets and Guns, Vehicles

### VehicleGunRotator.VehicleGunRotator._VehicleGunRotator__updateShotPointOnServer

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, shotPoint)

**Attributes and Metadata (JSON):**

{
  "owner_class": "VehicleGunRotator.VehicleGunRotator"
}

**Additional Topics:** Client-Server Communication, Turrets and Guns, Vehicles

### VehicleGunRotator.VehicleGunRotator._VehicleGunRotator__updateTurretMatrix

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, yaw, time)

**Attributes and Metadata (JSON):**

{
  "owner_class": "VehicleGunRotator.VehicleGunRotator"
}

**Additional Topics:** Turrets and Guns, Vehicles

### VehicleGunRotator.VehicleGunRotator.applySettings

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, diff)

**Attributes and Metadata (JSON):**

{
  "owner_class": "VehicleGunRotator.VehicleGunRotator"
}

**Additional Topics:** Resources and Configuration, Turrets and Guns, Vehicles, XML and Game Configuration

### VehicleGunRotator.VehicleGunRotator.clientMode

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": true, 
  "owner_class": "VehicleGunRotator.VehicleGunRotator"
}

**Additional Topics:** Battle Modes and Scenarios, Client-Server Communication, Turrets and Guns, Vehicles

### VehicleGunRotator.VehicleGunRotator.destroy

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "VehicleGunRotator.VehicleGunRotator"
}

**Additional Topics:** Damage and Destruction, Turrets and Guns, Vehicles

### VehicleGunRotator.VehicleGunRotator.dispersionAngle

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "VehicleGunRotator.VehicleGunRotator"
}

**Additional Topics:** Aiming and Accuracy, Turrets and Guns, Vehicles

### VehicleGunRotator.VehicleGunRotator.fixShotPosition

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, turretYaw, gunPitch)

**Attributes and Metadata (JSON):**

{
  "owner_class": "VehicleGunRotator.VehicleGunRotator"
}

**Additional Topics:** Turrets and Guns, Vehicles

### VehicleGunRotator.VehicleGunRotator.forceGunParams

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, turretYaw, gunPitch, dispAngle)

**Attributes and Metadata (JSON):**

{
  "owner_class": "VehicleGunRotator.VehicleGunRotator"
}

**Additional Topics:** Turrets and Guns, Vehicles

### VehicleGunRotator.VehicleGunRotator.getAttachedVehicleID

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "VehicleGunRotator.VehicleGunRotator"
}

**Additional Topics:** Vehicles, Turrets and Guns

### VehicleGunRotator.VehicleGunRotator.getAvatarOwnVehicleStabilisedMatrix

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "VehicleGunRotator.VehicleGunRotator"
}

**Additional Topics:** Entities and Components, Turrets and Guns, Vehicles

### VehicleGunRotator.VehicleGunRotator.getCurShotDispersionAngles

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "VehicleGunRotator.VehicleGunRotator"
}

**Additional Topics:** Aiming and Accuracy, Turrets and Guns, Vehicles

### VehicleGunRotator.VehicleGunRotator.getCurShotPosition

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "VehicleGunRotator.VehicleGunRotator"
}

**Additional Topics:** Turrets and Guns, Vehicles

### VehicleGunRotator.VehicleGunRotator.getNextGunPitch

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, curAngle, shotAngle, timeDiff, angleLimits)

**Attributes and Metadata (JSON):**

{
  "owner_class": "VehicleGunRotator.VehicleGunRotator"
}

**Additional Topics:** Turrets and Guns, Vehicles

### VehicleGunRotator.VehicleGunRotator.getNextTurretYaw

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, curAngle, shotAngle, speedLimit, angleLimits)

**Attributes and Metadata (JSON):**

{
  "owner_class": "VehicleGunRotator.VehicleGunRotator"
}

**Additional Topics:** Turrets and Guns, Vehicles

### VehicleGunRotator.VehicleGunRotator.getShotParams

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "VehicleGunRotator.VehicleGunRotator"
}

**Additional Topics:** Turrets and Guns, Vehicles

### VehicleGunRotator.VehicleGunRotator.gunMatrix

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "VehicleGunRotator.VehicleGunRotator"
}

**Additional Topics:** Turrets and Guns, Vehicles

### VehicleGunRotator.VehicleGunRotator.gunPitch

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "VehicleGunRotator.VehicleGunRotator"
}

**Additional Topics:** Turrets and Guns, Vehicles

### VehicleGunRotator.VehicleGunRotator.lock

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, isLocked)

**Attributes and Metadata (JSON):**

{
  "owner_class": "VehicleGunRotator.VehicleGunRotator"
}

**Additional Topics:** Turrets and Guns, Vehicles

### VehicleGunRotator.VehicleGunRotator.markerInfo

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "VehicleGunRotator.VehicleGunRotator"
}

**Additional Topics:** Battle Interface and HUD, Turrets and Guns, Vehicles

### VehicleGunRotator.VehicleGunRotator.maxturretRotationSpeed

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "VehicleGunRotator.VehicleGunRotator"
}

**Additional Topics:** Turrets and Guns, Vehicles, Vehicle Physics and Movement

### VehicleGunRotator.VehicleGunRotator.predictLockedTargetShotPoint

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "VehicleGunRotator.VehicleGunRotator"
}

**Additional Topics:** Turrets and Guns, Vehicles

### VehicleGunRotator.VehicleGunRotator.reset

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "VehicleGunRotator.VehicleGunRotator"
}

**Additional Topics:** Turrets and Guns, Vehicles

### VehicleGunRotator.VehicleGunRotator.setShotPosition

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "VehicleGunRotator.VehicleGunRotator"
}

**Additional Topics:** Turrets and Guns, Vehicles

### VehicleGunRotator.VehicleGunRotator.shotPointSourceFunctor

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": true, 
  "owner_class": "VehicleGunRotator.VehicleGunRotator"
}

**Additional Topics:** Turrets and Guns, Vehicles

### VehicleGunRotator.VehicleGunRotator.showServerMarker

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": true, 
  "owner_class": "VehicleGunRotator.VehicleGunRotator"
}

**Additional Topics:** Client-Server Communication, Battle Interface and HUD, Turrets and Guns, Vehicles

### VehicleGunRotator.VehicleGunRotator.start

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "VehicleGunRotator.VehicleGunRotator"
}

**Additional Topics:** Turrets and Guns, Vehicles

### VehicleGunRotator.VehicleGunRotator.stop

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "VehicleGunRotator.VehicleGunRotator"
}

**Additional Topics:** Turrets and Guns, Vehicles

### VehicleGunRotator.VehicleGunRotator.stopTrackingOnServer

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "VehicleGunRotator.VehicleGunRotator"
}

**Additional Topics:** Client-Server Communication, Turrets and Guns, Vehicles, Vehicle Physics and Movement

### VehicleGunRotator.VehicleGunRotator.switchActiveGun

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, activeGuns)

**Attributes and Metadata (JSON):**

{
  "owner_class": "VehicleGunRotator.VehicleGunRotator"
}

**Additional Topics:** Turrets and Guns, Vehicles

### VehicleGunRotator.VehicleGunRotator.targetLastShotPoint

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": true, 
  "owner_class": "VehicleGunRotator.VehicleGunRotator"
}

**Additional Topics:** Turrets and Guns, Vehicles

### VehicleGunRotator.VehicleGunRotator.turretMatrix

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "VehicleGunRotator.VehicleGunRotator"
}

**Additional Topics:** Turrets and Guns, Vehicles

### VehicleGunRotator.VehicleGunRotator.turretRotationSpeed

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "VehicleGunRotator.VehicleGunRotator"
}

**Additional Topics:** Turrets and Guns, Vehicles, Vehicle Physics and Movement

### VehicleGunRotator.VehicleGunRotator.turretYaw

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "VehicleGunRotator.VehicleGunRotator"
}

**Additional Topics:** Turrets and Guns, Vehicles

### VehicleGunRotator.VehicleGunRotator.unFixShotPosition

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "VehicleGunRotator.VehicleGunRotator"
}

**Additional Topics:** Turrets and Guns, Vehicles

### VehicleGunRotator.VehicleGunRotator.update

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, turretYaw, gunPitch, maxTurretRotationSpeed, maxGunRotationSpeed)

**Attributes and Metadata (JSON):**

{
  "owner_class": "VehicleGunRotator.VehicleGunRotator"
}

**Additional Topics:** Turrets and Guns, Vehicles

### VehicleGunRotator.VehicleGunRotator.updateMultiGunCollisionData

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "VehicleGunRotator.VehicleGunRotator"
}

**Additional Topics:** Turrets and Guns, Vehicles

### VehicleGunRotator.VehicleGunRotator.updateRotationAndGunMarker

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, shotPoint, timeDiff)

**Attributes and Metadata (JSON):**

{
  "owner_class": "VehicleGunRotator.VehicleGunRotator"
}

**Additional Topics:** Turrets and Guns, Aiming and Accuracy, Battle Interface and HUD, Vehicles

### VehicleGunRotator.VehicleMechanicKeys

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

**Additional Topics:** Turrets and Guns, Vehicles

### VehicleGunRotator.calcGunPitchCorrection

- Type: function
- Evidence Levels: CONFIRMED
- Signature: (turretYaw, turretPitch, gunJointPitch)

**Attributes and Metadata (JSON):**

{
  "callable": true
}

**Additional Topics:** Turrets and Guns, Vehicles

### VehicleGunRotator.calcPitchLimitsFromDesc

- Type: function
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "callable": true
}

**Additional Topics:** Turrets and Guns, Vehicles

### VehicleGunRotator.fmod

- Type: function
- Evidence Levels: CONFIRMED

**Documentation:**

fmod(x, y)

Return fmod(x, y), according to platform C.  x % y may differ.

**Attributes and Metadata (JSON):**

{
  "callable": true
}

**Additional Topics:** Platform and System Integration, Turrets and Guns, Vehicles

### VehicleGunRotator.getLocalAimPoint

- Type: function
- Evidence Levels: CONFIRMED
- Signature: (vehicleDescriptor)

**Attributes and Metadata (JSON):**

{
  "callable": true
}

**Additional Topics:** Turrets and Guns, Vehicles

### VehicleGunRotator.getShotAngles

- Type: function
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "callable": true
}

**Additional Topics:** Turrets and Guns, Vehicles

### VehicleGunRotator.getVehicleMechanicComponent

- Type: function
- Evidence Levels: CONFIRMED
- Signature: (vehicle, mechanicKey)

**Attributes and Metadata (JSON):**

{
  "callable": true
}

**Additional Topics:** Entities and Components, User Interface, Turrets and Guns, Vehicles

### VehicleGunRotator.lrange

- Type: function
- Evidence Levels: CONFIRMED

**Documentation:**

range(stop) -> list of integers
range(start, stop[, step]) -> list of integers

Return a list containing an arithmetic progression of integers.
range(i, j) returns [i, i+1, i+2, ..., j-1]; start (!) defaults to 0.
When step is given, it specifies the increment (or decrement).
For example, range(4) returns [0, 1, 2, 3].  The end point is omitted!
These are exactly the valid indices for a list of 4 elements.

**Attributes and Metadata (JSON):**

{
  "callable": true
}

**Additional Topics:** Progression and Economy, Turrets and Guns, Vehicles

### VehicleGunRotator.namedtuple

- Type: function
- Evidence Levels: CONFIRMED
- Signature: (*args, **kwargs)

**Attributes and Metadata (JSON):**

{
  "callable": true
}

**Additional Topics:** Turrets and Guns, Vehicles

### VehicleGunRotator.partial

- Type: class
- Evidence Levels: CONFIRMED

**Documentation:**

partial(func, *args, **keywords) - new function with partial application
    of the given arguments and keywords.

**Attributes and Metadata (JSON):**

{
  "attribute_count": 12, 
  "attribute_names": [
    "args", 
    "func", 
    "keywords"
  ], 
  "bases": [
    "__builtin__.object"
  ]
}

**Additional Topics:** Turrets and Guns, Vehicles

### VehicleGunRotator.pi

- Type: constant
- Evidence Levels: CONFIRMED

**Representation:**

3.14159265359

**Attributes and Metadata (JSON):**

{
  "value_type": "__builtin__.float"
}

**Additional Topics:** Turrets and Guns, Vehicles

## Relationships

- VehicleGunRotator - **IMPORTS** -> BattleReplay (Runtime module namespace reference)
- VehicleGunRotator.partial - **INHERITS** -> __builtin__.object (Runtime class __bases__)
- VehicleGunRotator.GunMarkerInfo - **INHERITS** -> __builtin__.tuple (Runtime class __bases__)
- VehicleGunRotator.GunMarkerInfo - **DECLARES_PROPERTY** -> VehicleGunRotator.GunMarkerInfo.sizeOffset (Runtime property descriptor)
- VehicleGunRotator.GunMarkerInfo - **DECLARES_METHOD** -> VehicleGunRotator.GunMarkerInfo._make (Runtime class dictionary)
- VehicleGunRotator.GunMarkerInfo - **DECLARES_PROPERTY** -> VehicleGunRotator.GunMarkerInfo.direction (Runtime property descriptor)
- VehicleGunRotator.GunMarkerInfo - **DECLARES_METHOD** -> VehicleGunRotator.GunMarkerInfo._replace (Runtime class dictionary)
- VehicleGunRotator.GunMarkerInfo - **DECLARES_METHOD** -> VehicleGunRotator.GunMarkerInfo._asdict (Runtime class dictionary)
- VehicleGunRotator.GunMarkerInfo - **DECLARES_PROPERTY** -> VehicleGunRotator.GunMarkerInfo.size (Runtime property descriptor)
- VehicleGunRotator.GunMarkerInfo - **DECLARES_PROPERTY** -> VehicleGunRotator.GunMarkerInfo.gunInstallationIndex (Runtime property descriptor)
- VehicleGunRotator.GunMarkerInfo - **DECLARES_PROPERTY** -> VehicleGunRotator.GunMarkerInfo.dualAccSize (Runtime property descriptor)
- VehicleGunRotator.GunMarkerInfo - **DECLARES_PROPERTY** -> VehicleGunRotator.GunMarkerInfo.collData (Runtime property descriptor)
- VehicleGunRotator.GunMarkerInfo - **DECLARES_PROPERTY** -> VehicleGunRotator.GunMarkerInfo.gunIndex (Runtime property descriptor)
- VehicleGunRotator.GunMarkerInfo - **DECLARES_PROPERTY** -> VehicleGunRotator.GunMarkerInfo.position (Runtime property descriptor)
- VehicleGunRotator.VehicleGunRotator - **INHERITS** -> __builtin__.object (Runtime class __bases__)
- VehicleGunRotator.VehicleGunRotator - **DECLARES_METHOD** -> VehicleGunRotator.VehicleGunRotator._VehicleGunRotator__getTimeDiff (Runtime class dictionary)
- VehicleGunRotator.VehicleGunRotator - **DECLARES_METHOD** -> VehicleGunRotator.VehicleGunRotator.getCurShotDispersionAngles (Runtime class dictionary)
- VehicleGunRotator.VehicleGunRotator - **DECLARES_METHOD** -> VehicleGunRotator.VehicleGunRotator.getCurShotPosition (Runtime class dictionary)
- VehicleGunRotator.VehicleGunRotator - **DECLARES_PROPERTY** -> VehicleGunRotator.VehicleGunRotator.showServerMarker (Runtime property descriptor)
- VehicleGunRotator.VehicleGunRotator - **DECLARES_METHOD** -> VehicleGunRotator.VehicleGunRotator._VehicleGunRotator__getCappedShotTargetInfo (Runtime class dictionary)
- VehicleGunRotator.VehicleGunRotator - **DECLARES_METHOD** -> VehicleGunRotator.VehicleGunRotator._VehicleGunRotator__set_clientMode (Runtime class dictionary)
- VehicleGunRotator.VehicleGunRotator - **DECLARES_METHOD** -> VehicleGunRotator.VehicleGunRotator._VehicleGunRotator__getTurretYawWithSpeedLimit (Runtime class dictionary)
- VehicleGunRotator.VehicleGunRotator - **DECLARES_METHOD** -> VehicleGunRotator.VehicleGunRotator._VehicleGunRotator__isOutOfLimits (Runtime class dictionary)
- VehicleGunRotator.VehicleGunRotator - **DECLARES_METHOD** -> VehicleGunRotator.VehicleGunRotator.start (Runtime class dictionary)
- VehicleGunRotator.VehicleGunRotator - **DECLARES_METHOD** -> VehicleGunRotator.VehicleGunRotator._VehicleGunRotator__updateGunMatrix (Runtime class dictionary)
- VehicleGunRotator.VehicleGunRotator - **DECLARES_METHOD** -> VehicleGunRotator.VehicleGunRotator._VehicleGunRotator__syncWithServerTurretYaw (Runtime class dictionary)
- VehicleGunRotator.VehicleGunRotator - **DECLARES_METHOD** -> VehicleGunRotator.VehicleGunRotator.updateMultiGunCollisionData (Runtime class dictionary)
- VehicleGunRotator.VehicleGunRotator - **DECLARES_PROPERTY** -> VehicleGunRotator.VehicleGunRotator.dispersionAngle (Runtime property descriptor)
- VehicleGunRotator.VehicleGunRotator - **DECLARES_METHOD** -> VehicleGunRotator.VehicleGunRotator._VehicleGunRotator__shotPointSourceFunctor_Default (Runtime class dictionary)
- VehicleGunRotator.VehicleGunRotator - **DECLARES_PROPERTY** -> VehicleGunRotator.VehicleGunRotator.gunPitch (Runtime property descriptor)
- VehicleGunRotator.VehicleGunRotator - **DECLARES_METHOD** -> VehicleGunRotator.VehicleGunRotator._VehicleGunRotator__getTargetedEnemyForGun (Runtime class dictionary)
- VehicleGunRotator.VehicleGunRotator - **DECLARES_METHOD** -> VehicleGunRotator.VehicleGunRotator._VehicleGunRotator__updateGunMarker (Runtime class dictionary)
- VehicleGunRotator.VehicleGunRotator - **DECLARES_METHOD** -> VehicleGunRotator.VehicleGunRotator._VehicleGunRotator__calcAngleBetweenShotPointAndMarker (Runtime class dictionary)
- VehicleGunRotator.VehicleGunRotator - **DECLARES_PROPERTY** -> VehicleGunRotator.VehicleGunRotator.turretMatrix (Runtime property descriptor)
- VehicleGunRotator.VehicleGunRotator - **DECLARES_METHOD** -> VehicleGunRotator.VehicleGunRotator.unFixShotPosition (Runtime class dictionary)
- VehicleGunRotator.VehicleGunRotator - **DECLARES_METHOD** -> VehicleGunRotator.VehicleGunRotator._VehicleGunRotator__getGunMarkerInfo (Runtime class dictionary)
- VehicleGunRotator.VehicleGunRotator - **DECLARES_METHOD** -> VehicleGunRotator.VehicleGunRotator.reset (Runtime class dictionary)
- VehicleGunRotator.VehicleGunRotator - **DECLARES_METHOD** -> VehicleGunRotator.VehicleGunRotator._VehicleGunRotator__onVehicleFeedbackReceived (Runtime class dictionary)
- VehicleGunRotator.VehicleGunRotator - **DECLARES_METHOD** -> VehicleGunRotator.VehicleGunRotator.getNextGunPitch (Runtime class dictionary)
- VehicleGunRotator.VehicleGunRotator - **DECLARES_METHOD** -> VehicleGunRotator.VehicleGunRotator._VehicleGunRotator__getShotPosition (Runtime class dictionary)
- VehicleGunRotator.VehicleGunRotator - **DECLARES_METHOD** -> VehicleGunRotator.VehicleGunRotator._VehicleGunRotator__getGunStaticPitch (Runtime class dictionary)
- VehicleGunRotator.VehicleGunRotator - **DECLARES_METHOD** -> VehicleGunRotator.VehicleGunRotator.applySettings (Runtime class dictionary)
- VehicleGunRotator.VehicleGunRotator - **DECLARES_METHOD** -> VehicleGunRotator.VehicleGunRotator.getShotParams (Runtime class dictionary)
- VehicleGunRotator.VehicleGunRotator - **DECLARES_METHOD** -> VehicleGunRotator.VehicleGunRotator.getNextTurretYaw (Runtime class dictionary)
- VehicleGunRotator.VehicleGunRotator - **DECLARES_METHOD** -> VehicleGunRotator.VehicleGunRotator.getAvatarOwnVehicleStabilisedMatrix (Runtime class dictionary)
- VehicleGunRotator.VehicleGunRotator - **DECLARES_METHOD** -> VehicleGunRotator.VehicleGunRotator.lock (Runtime class dictionary)
- VehicleGunRotator.VehicleGunRotator - **DECLARES_PROPERTY** -> VehicleGunRotator.VehicleGunRotator.markerInfo (Runtime property descriptor)
- VehicleGunRotator.VehicleGunRotator - **DECLARES_PROPERTY** -> VehicleGunRotator.VehicleGunRotator.shotPointSourceFunctor (Runtime property descriptor)
- VehicleGunRotator.VehicleGunRotator - **DECLARES_METHOD** -> VehicleGunRotator.VehicleGunRotator.fixShotPosition (Runtime class dictionary)
- VehicleGunRotator.VehicleGunRotator - **DECLARES_PROPERTY** -> VehicleGunRotator.VehicleGunRotator.maxturretRotationSpeed (Runtime property descriptor)
- VehicleGunRotator.VehicleGunRotator - **DECLARES_PROPERTY** -> VehicleGunRotator.VehicleGunRotator.targetLastShotPoint (Runtime property descriptor)
- VehicleGunRotator.VehicleGunRotator - **DECLARES_METHOD** -> VehicleGunRotator.VehicleGunRotator.predictLockedTargetShotPoint (Runtime class dictionary)
- VehicleGunRotator.VehicleGunRotator - **DECLARES_METHOD** -> VehicleGunRotator.VehicleGunRotator._VehicleGunRotator__set_showServerMarker (Runtime class dictionary)
- VehicleGunRotator.VehicleGunRotator - **DECLARES_METHOD** -> VehicleGunRotator.VehicleGunRotator.updateRotationAndGunMarker (Runtime class dictionary)
- VehicleGunRotator.VehicleGunRotator - **DECLARES_PROPERTY** -> VehicleGunRotator.VehicleGunRotator.gunMatrix (Runtime property descriptor)
- VehicleGunRotator.VehicleGunRotator - **DECLARES_METHOD** -> VehicleGunRotator.VehicleGunRotator._VehicleGunRotator__getRotationWays (Runtime class dictionary)
- VehicleGunRotator.VehicleGunRotator - **DECLARES_METHOD** -> VehicleGunRotator.VehicleGunRotator._VehicleGunRotator__trackPointOnServer (Runtime class dictionary)
- VehicleGunRotator.VehicleGunRotator - **DECLARES_METHOD** -> VehicleGunRotator.VehicleGunRotator._VehicleGunRotator__updateShotPointOnServer (Runtime class dictionary)
- VehicleGunRotator.VehicleGunRotator - **DECLARES_METHOD** -> VehicleGunRotator.VehicleGunRotator._VehicleGunRotator__set_shotPointSourceFunctor (Runtime class dictionary)
- VehicleGunRotator.VehicleGunRotator - **DECLARES_METHOD** -> VehicleGunRotator.VehicleGunRotator._VehicleGunRotator__getTurretYawLimits (Runtime class dictionary)
- VehicleGunRotator.VehicleGunRotator - **DECLARES_METHOD** -> VehicleGunRotator.VehicleGunRotator._VehicleGunRotator__applyTurretYawLimits (Runtime class dictionary)
- VehicleGunRotator.VehicleGunRotator - **DECLARES_METHOD** -> VehicleGunRotator.VehicleGunRotator.destroy (Runtime class dictionary)
- VehicleGunRotator.VehicleGunRotator - **DECLARES_METHOD** -> VehicleGunRotator.VehicleGunRotator.switchActiveGun (Runtime class dictionary)
- VehicleGunRotator.VehicleGunRotator - **DECLARES_METHOD** -> VehicleGunRotator.VehicleGunRotator._VehicleGunRotator__onTick (Runtime class dictionary)
- VehicleGunRotator.VehicleGunRotator - **DECLARES_METHOD** -> VehicleGunRotator.VehicleGunRotator.stop (Runtime class dictionary)
- VehicleGunRotator.VehicleGunRotator - **DECLARES_METHOD** -> VehicleGunRotator.VehicleGunRotator.update (Runtime class dictionary)
- VehicleGunRotator.VehicleGunRotator - **DECLARES_METHOD** -> VehicleGunRotator.VehicleGunRotator.getAttachedVehicleID (Runtime class dictionary)
- VehicleGunRotator.VehicleGunRotator - **DECLARES_METHOD** -> VehicleGunRotator.VehicleGunRotator._VehicleGunRotator__getTurretStaticYaw (Runtime class dictionary)
- VehicleGunRotator.VehicleGunRotator - **DECLARES_METHOD** -> VehicleGunRotator.VehicleGunRotator.forceGunParams (Runtime class dictionary)
- VehicleGunRotator.VehicleGunRotator - **DECLARES_PROPERTY** -> VehicleGunRotator.VehicleGunRotator.clientMode (Runtime property descriptor)
- VehicleGunRotator.VehicleGunRotator - **DECLARES_METHOD** -> VehicleGunRotator.VehicleGunRotator._VehicleGunRotator__rotate (Runtime class dictionary)
- VehicleGunRotator.VehicleGunRotator - **DECLARES_METHOD** -> VehicleGunRotator.VehicleGunRotator._VehicleGunRotator__updateTurretMatrix (Runtime class dictionary)
- VehicleGunRotator.VehicleGunRotator - **DECLARES_METHOD** -> VehicleGunRotator.VehicleGunRotator._VehicleGunRotator__getSupportMarkersInfo (Runtime class dictionary)
- VehicleGunRotator.VehicleGunRotator - **DECLARES_METHOD** -> VehicleGunRotator.VehicleGunRotator._VehicleGunRotator__getGunPitchLimits (Runtime class dictionary)
- VehicleGunRotator.VehicleGunRotator - **DECLARES_PROPERTY** -> VehicleGunRotator.VehicleGunRotator.turretRotationSpeed (Runtime property descriptor)
- VehicleGunRotator.VehicleGunRotator - **DECLARES_PROPERTY** -> VehicleGunRotator.VehicleGunRotator.turretYaw (Runtime property descriptor)
- VehicleGunRotator.VehicleGunRotator - **DECLARES_METHOD** -> VehicleGunRotator.VehicleGunRotator._VehicleGunRotator__getGunInstallationShotsInfo (Runtime class dictionary)
- VehicleGunRotator.VehicleGunRotator - **DECLARES_METHOD** -> VehicleGunRotator.VehicleGunRotator.stopTrackingOnServer (Runtime class dictionary)
- VehicleGunRotator.VehicleGunRotator - **DECLARES_METHOD** -> VehicleGunRotator.VehicleGunRotator._VehicleGunRotator__set_targetLastShotPoint (Runtime class dictionary)
- VehicleGunRotator.VehicleGunRotator - **DECLARES_METHOD** -> VehicleGunRotator.VehicleGunRotator._VehicleGunRotator__stopTrackingWithPerfection (Runtime class dictionary)
- VehicleGunRotator.VehicleGunRotator - **DECLARES_METHOD** -> VehicleGunRotator.VehicleGunRotator.setShotPosition (Runtime class dictionary)
- VehicleGunRotator.FEEDBACK_EVENT_ID - **INHERITS** -> __builtin__.object (Runtime class __bases__)
- VehicleGunRotator - **IMPORTS** -> Math (Runtime module namespace reference)
- VehicleGunRotator.VehicleMechanicKeys - **INHERITS** -> __builtin__.object (Runtime class __bases__)
- VehicleGunRotator.ISettingsCore - **INHERITS** -> __builtin__.object (Runtime class __bases__)
- VehicleGunRotator.ISettingsCore - **DECLARES_METHOD** -> VehicleGunRotator.ISettingsCore.clearStorages (Runtime class dictionary)
- VehicleGunRotator.ISettingsCore - **DECLARES_PROPERTY** -> VehicleGunRotator.ISettingsCore.isReady (Runtime property descriptor)
- VehicleGunRotator.ISettingsCore - **DECLARES_METHOD** -> VehicleGunRotator.ISettingsCore.setOverrideSettings (Runtime class dictionary)
- VehicleGunRotator.ISettingsCore - **DECLARES_METHOD** -> VehicleGunRotator.ISettingsCore.revertSettings (Runtime class dictionary)
- VehicleGunRotator.ISettingsCore - **DECLARES_METHOD** -> VehicleGunRotator.ISettingsCore.applySetting (Runtime class dictionary)
- VehicleGunRotator.ISettingsCore - **DECLARES_METHOD** -> VehicleGunRotator.ISettingsCore.fini (Runtime class dictionary)
- VehicleGunRotator.ISettingsCore - **DECLARES_METHOD** -> VehicleGunRotator.ISettingsCore.applyStorages (Runtime class dictionary)
- VehicleGunRotator.ISettingsCore - **DECLARES_PROPERTY** -> VehicleGunRotator.ISettingsCore.interfaceScale (Runtime property descriptor)
- VehicleGunRotator.ISettingsCore - **DECLARES_METHOD** -> VehicleGunRotator.ISettingsCore.packSettings (Runtime class dictionary)
- VehicleGunRotator.ISettingsCore - **DECLARES_METHOD** -> VehicleGunRotator.ISettingsCore.isSettingChanged (Runtime class dictionary)
- VehicleGunRotator.ISettingsCore - **DECLARES_METHOD** -> VehicleGunRotator.ISettingsCore.clear (Runtime class dictionary)
- VehicleGunRotator.ISettingsCore - **DECLARES_PROPERTY** -> VehicleGunRotator.ISettingsCore.serverSettings (Runtime property descriptor)
- VehicleGunRotator.ISettingsCore - **DECLARES_METHOD** -> VehicleGunRotator.ISettingsCore.init (Runtime class dictionary)
- VehicleGunRotator.ISettingsCore - **DECLARES_METHOD** -> VehicleGunRotator.ISettingsCore.previewSetting (Runtime class dictionary)
- VehicleGunRotator.ISettingsCore - **DECLARES_METHOD** -> VehicleGunRotator.ISettingsCore.unsetOverrideSettings (Runtime class dictionary)
- VehicleGunRotator.ISettingsCore - **DECLARES_METHOD** -> VehicleGunRotator.ISettingsCore.getSetting (Runtime class dictionary)
- VehicleGunRotator.ISettingsCore - **DECLARES_METHOD** -> VehicleGunRotator.ISettingsCore.getApplyMethod (Runtime class dictionary)
- VehicleGunRotator.ISettingsCore - **DECLARES_PROPERTY** -> VehicleGunRotator.ISettingsCore.storages (Runtime property descriptor)
- VehicleGunRotator.ISettingsCore - **DECLARES_PROPERTY** -> VehicleGunRotator.ISettingsCore.options (Runtime property descriptor)
- VehicleGunRotator.ISettingsCore - **DECLARES_METHOD** -> VehicleGunRotator.ISettingsCore.applySettings (Runtime class dictionary)
- VehicleGunRotator.ISettingsCore - **DECLARES_METHOD** -> VehicleGunRotator.ISettingsCore.confirmChanges (Runtime class dictionary)
- VehicleGunRotator.MatrixAnimator - **INHERITS** -> __builtin__.object (Runtime class __bases__)
- VehicleGunRotator.MatrixAnimator - **DECLARES_PROPERTY** -> VehicleGunRotator.MatrixAnimator.matrix (Runtime property descriptor)
- VehicleGunRotator.MatrixAnimator - **DECLARES_METHOD** -> VehicleGunRotator.MatrixAnimator.destroy (Runtime class dictionary)
- VehicleGunRotator.MatrixAnimator - **DECLARES_METHOD** -> VehicleGunRotator.MatrixAnimator.update (Runtime class dictionary)
- VehicleGunRotator - **IMPORTS** -> helpers.dependency (Runtime module namespace reference)
- VehicleGunRotator - **IMPORTS** -> math_utils (Runtime module namespace reference)
- VehicleGunRotator - **IMPORTS** -> weakref (Runtime module namespace reference)
- VehicleGunRotator - **IMPORTS** -> AvatarInputHandler.AimingSystems (Runtime module namespace reference)
- VehicleGunRotator - **IMPORTS** -> math (Runtime module namespace reference)
- VehicleGunRotator.IBattleSessionProvider - **INHERITS** -> __builtin__.object (Runtime class __bases__)
- VehicleGunRotator.IBattleSessionProvider - **DECLARES_METHOD** -> VehicleGunRotator.IBattleSessionProvider.repairPointAction (Runtime class dictionary)
- VehicleGunRotator.IBattleSessionProvider - **DECLARES_METHOD** -> VehicleGunRotator.IBattleSessionProvider.setPlayerVehicle (Runtime class dictionary)
- VehicleGunRotator.IBattleSessionProvider - **DECLARES_METHOD** -> VehicleGunRotator.IBattleSessionProvider.addViewComponent (Runtime class dictionary)
- VehicleGunRotator.IBattleSessionProvider - **DECLARES_METHOD** -> VehicleGunRotator.IBattleSessionProvider.updateAvatarPrivateStats (Runtime class dictionary)
- VehicleGunRotator.IBattleSessionProvider - **DECLARES_PROPERTY** -> VehicleGunRotator.IBattleSessionProvider.dynamic (Runtime property descriptor)
- VehicleGunRotator.IBattleSessionProvider - **DECLARES_METHOD** -> VehicleGunRotator.IBattleSessionProvider.removeArenaCtrl (Runtime class dictionary)
- VehicleGunRotator.IBattleSessionProvider - **DECLARES_METHOD** -> VehicleGunRotator.IBattleSessionProvider.getArenaDP (Runtime class dictionary)
- VehicleGunRotator.IBattleSessionProvider - **DECLARES_PROPERTY** -> VehicleGunRotator.IBattleSessionProvider.battleCache (Runtime property descriptor)
- VehicleGunRotator.IBattleSessionProvider - **DECLARES_METHOD** -> VehicleGunRotator.IBattleSessionProvider.movingToRespawnBase (Runtime class dictionary)
- VehicleGunRotator.IBattleSessionProvider - **DECLARES_METHOD** -> VehicleGunRotator.IBattleSessionProvider.sendRequest (Runtime class dictionary)
- VehicleGunRotator.IBattleSessionProvider - **DECLARES_METHOD** -> VehicleGunRotator.IBattleSessionProvider.handleContexChatCommand (Runtime class dictionary)
- VehicleGunRotator.IBattleSessionProvider - **DECLARES_METHOD** -> VehicleGunRotator.IBattleSessionProvider.updateVehicleEffects (Runtime class dictionary)
- VehicleGunRotator.IBattleSessionProvider - **DECLARES_METHOD** -> VehicleGunRotator.IBattleSessionProvider.updateObservedVehicleData (Runtime class dictionary)
- VehicleGunRotator.IBattleSessionProvider - **DECLARES_PROPERTY** -> VehicleGunRotator.IBattleSessionProvider.isReplayPlaying (Runtime property descriptor)
- VehicleGunRotator.IBattleSessionProvider - **DECLARES_METHOD** -> VehicleGunRotator.IBattleSessionProvider.start (Runtime class dictionary)
- VehicleGunRotator.IBattleSessionProvider - **DECLARES_METHOD** -> VehicleGunRotator.IBattleSessionProvider.exit (Runtime class dictionary)
- VehicleGunRotator.IBattleSessionProvider - **DECLARES_METHOD** -> VehicleGunRotator.IBattleSessionProvider.registerViewComponents (Runtime class dictionary)
- VehicleGunRotator.IBattleSessionProvider - **DECLARES_PROPERTY** -> VehicleGunRotator.IBattleSessionProvider.arenaVisitor (Runtime property descriptor)
- VehicleGunRotator.IBattleSessionProvider - **DECLARES_METHOD** -> VehicleGunRotator.IBattleSessionProvider.invalidateVehicleState (Runtime class dictionary)
- VehicleGunRotator.IBattleSessionProvider - **DECLARES_METHOD** -> VehicleGunRotator.IBattleSessionProvider.removeViewComponent (Runtime class dictionary)
- VehicleGunRotator.IBattleSessionProvider - **DECLARES_METHOD** -> VehicleGunRotator.IBattleSessionProvider.switchVehicle (Runtime class dictionary)
- VehicleGunRotator.IBattleSessionProvider - **DECLARES_METHOD** -> VehicleGunRotator.IBattleSessionProvider.startVehicleVisual (Runtime class dictionary)
- VehicleGunRotator.IBattleSessionProvider - **DECLARES_METHOD** -> VehicleGunRotator.IBattleSessionProvider.stop (Runtime class dictionary)
- VehicleGunRotator.IBattleSessionProvider - **DECLARES_METHOD** -> VehicleGunRotator.IBattleSessionProvider.addArenaCtrl (Runtime class dictionary)
- VehicleGunRotator.IBattleSessionProvider - **DECLARES_METHOD** -> VehicleGunRotator.IBattleSessionProvider.setVehicleHealth (Runtime class dictionary)
- VehicleGunRotator.IBattleSessionProvider - **DECLARES_PROPERTY** -> VehicleGunRotator.IBattleSessionProvider.shared (Runtime property descriptor)
- VehicleGunRotator.IBattleSessionProvider - **DECLARES_METHOD** -> VehicleGunRotator.IBattleSessionProvider.registerViewComponentsCtrl (Runtime class dictionary)
- VehicleGunRotator.IBattleSessionProvider - **DECLARES_METHOD** -> VehicleGunRotator.IBattleSessionProvider.getExitResult (Runtime class dictionary)
- VehicleGunRotator.IBattleSessionProvider - **DECLARES_METHOD** -> VehicleGunRotator.IBattleSessionProvider.switchToPostmortem (Runtime class dictionary)
- VehicleGunRotator.IBattleSessionProvider - **DECLARES_METHOD** -> VehicleGunRotator.IBattleSessionProvider.stopVehicleVisual (Runtime class dictionary)
- VehicleGunRotator.IBattleSessionProvider - **DECLARES_PROPERTY** -> VehicleGunRotator.IBattleSessionProvider.invitations (Runtime property descriptor)
- VehicleGunRotator.IBattleSessionProvider - **DECLARES_METHOD** -> VehicleGunRotator.IBattleSessionProvider.handleShortcutChatCommand (Runtime class dictionary)
- VehicleGunRotator.IBattleSessionProvider - **DECLARES_METHOD** -> VehicleGunRotator.IBattleSessionProvider.addHitDirection (Runtime class dictionary)
- VehicleGunRotator.IBattleSessionProvider - **DECLARES_METHOD** -> VehicleGunRotator.IBattleSessionProvider.getCtx (Runtime class dictionary)
- VehicleGunRotator.IBattleSessionProvider - **DECLARES_METHOD** -> VehicleGunRotator.IBattleSessionProvider.updateVehicleQuickShellChanger (Runtime class dictionary)
- VehicleGunRotator - **IMPORTS** -> BigWorld (Runtime module namespace reference)
- VehicleGunRotator.VEHICLE_SIEGE_STATE - **DECLARES_METHOD** -> VehicleGunRotator.VEHICLE_SIEGE_STATE.isEnabled (Runtime class dictionary)
- VehicleGunRotator.VEHICLE_SIEGE_STATE - **DECLARES_METHOD** -> VehicleGunRotator.VEHICLE_SIEGE_STATE.getMode (Runtime class dictionary)
- VehicleGunRotator.VEHICLE_SIEGE_STATE - **DECLARES_METHOD** -> VehicleGunRotator.VEHICLE_SIEGE_STATE.toString (Runtime class dictionary)