# ApplicationPoint

- **Source:** REPL
- **Source Status:** CONFIRMED
- **Topic:** Equipment and Consumables
- **Identifier:** REPL://module/ApplicationPoint
- **Objects:** 138
- **Updated:** 2026-12-02 10:56:35

## Objects

### ApplicationPoint

- Type: module
- Evidence Levels: CONFIRMED

**Representation:**

comp7_core/scripts/client/ApplicationPoint.pyc

**Attributes and Metadata (JSON):**

{
  "attribute_count": 38, 
  "attribute_names": [
    "AoeEffects", 
    "ApplicationPoint", 
    "AreaShow", 
    "BigWorld", 
    "CGF", 
    "CallbackDelayer", 
    "CombatSelectedArea", 
    "EffectRunner", 
    "FEEDBACK_EVENT_ID", 
    "GRAPHICS", 
    "IBattleSessionProvider", 
    "ISettingsCore", 
    "List", 
    "Math", 
    "OmniLightComponent", 
    "SoundGroups", 
    "_ApplicationPointEffect", 
    "_Comp7ApplicationPointEffect", 
    "_Comp7IlluminationFlareApplicationPointEffect", 
    "_Comp7ReconApplicationPointEffect", 
    "_Comp7RedLineApplicationPointEffect", 
    "_EQUIPMENT_APPLICATION_POINTS", 
    "_PoiArtilleryAoeApplicationPointEffect", 
    "_equipmentEffectFactory", 
    "absolute_import", 
    "avatar_getter", 
    "dependency", 
    "division", 
    "math", 
    "math_utils", 
    "vehicles", 
    "weakref"
  ]
}

### ApplicationPoint.AoeEffects

- Type: class
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "attribute_count": 7, 
  "attribute_names": [
    "ACTION", 
    "POSTSTART", 
    "START"
  ], 
  "bases": [
    "__builtin__.object"
  ]
}

**Additional Topics:** Visual Effects

### ApplicationPoint.ApplicationPoint

- Type: class
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "attribute_count": 8, 
  "attribute_names": [
    "areaColor", 
    "onEnterWorld", 
    "onLeaveWorld", 
    "prerequisites"
  ], 
  "bases": [
    "BigWorld.Entity"
  ]
}

### ApplicationPoint.ApplicationPoint.areaColor

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "ApplicationPoint.ApplicationPoint"
}

### ApplicationPoint.ApplicationPoint.onEnterWorld

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, prereqs)

**Attributes and Metadata (JSON):**

{
  "owner_class": "ApplicationPoint.ApplicationPoint"
}

### ApplicationPoint.ApplicationPoint.onLeaveWorld

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "ApplicationPoint.ApplicationPoint"
}

### ApplicationPoint.ApplicationPoint.prerequisites

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "ApplicationPoint.ApplicationPoint"
}

### ApplicationPoint.AreaShow

- Type: class
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "attribute_count": 6, 
  "attribute_names": [
    "ALWAYS", 
    "BEFORE"
  ], 
  "bases": [
    "__builtin__.object"
  ]
}

### ApplicationPoint.CallbackDelayer

- Type: class
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "attribute_count": 9, 
  "attribute_names": [
    "_CallbackDelayer__funcWrapper", 
    "clearCallbacks", 
    "delayCallback", 
    "destroy", 
    "hasDelayedCallback", 
    "stopCallback"
  ], 
  "bases": [
    "helpers.CallbackDelayer.ICallbackDelayer"
  ]
}

**Additional Topics:** Client-Server Communication, Events and Handlers, Timers and Scheduling

### ApplicationPoint.CallbackDelayer._CallbackDelayer__funcWrapper

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, func, *args, **kwargs)

**Attributes and Metadata (JSON):**

{
  "owner_class": "ApplicationPoint.CallbackDelayer"
}

**Additional Topics:** Client-Server Communication, Events and Handlers, Timers and Scheduling

### ApplicationPoint.CallbackDelayer.clearCallbacks

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "ApplicationPoint.CallbackDelayer"
}

**Additional Topics:** Client-Server Communication, Events and Handlers, Timers and Scheduling

### ApplicationPoint.CallbackDelayer.delayCallback

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, seconds, func, *args, **kwargs)

**Attributes and Metadata (JSON):**

{
  "owner_class": "ApplicationPoint.CallbackDelayer"
}

**Additional Topics:** Client-Server Communication, Events and Handlers, Timers and Scheduling

### ApplicationPoint.CallbackDelayer.destroy

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "ApplicationPoint.CallbackDelayer"
}

**Additional Topics:** Client-Server Communication, Damage and Destruction, Events and Handlers, Timers and Scheduling

### ApplicationPoint.CallbackDelayer.hasDelayedCallback

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, func)

**Attributes and Metadata (JSON):**

{
  "owner_class": "ApplicationPoint.CallbackDelayer"
}

**Additional Topics:** Client-Server Communication, Events and Handlers, Timers and Scheduling

### ApplicationPoint.CallbackDelayer.stopCallback

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, func)

**Attributes and Metadata (JSON):**

{
  "owner_class": "ApplicationPoint.CallbackDelayer"
}

**Additional Topics:** Client-Server Communication, Events and Handlers, Timers and Scheduling

### ApplicationPoint.EffectRunner

- Type: class
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "attribute_count": 14, 
  "attribute_names": [
    "GRAVITY", 
    "MAX_SHOTS", 
    "RAY_CAST_HEIGHT", 
    "SHELL_VELOCITY", 
    "SHOT_HEIGHT", 
    "_play", 
    "areaColor", 
    "playEffect", 
    "prerequisites"
  ], 
  "bases": [
    "__builtin__.object"
  ]
}

**Additional Topics:** Visual Effects

### ApplicationPoint.EffectRunner._play

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, playID, effect, targetPosition)

**Attributes and Metadata (JSON):**

{
  "owner_class": "ApplicationPoint.EffectRunner"
}

**Additional Topics:** Visual Effects

### ApplicationPoint.EffectRunner.areaColor

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "ApplicationPoint.EffectRunner"
}

**Additional Topics:** Visual Effects

### ApplicationPoint.EffectRunner.playEffect

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, effectType, position, radius)

**Attributes and Metadata (JSON):**

{
  "owner_class": "ApplicationPoint.EffectRunner"
}

**Additional Topics:** Visual Effects

### ApplicationPoint.EffectRunner.prerequisites

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "ApplicationPoint.EffectRunner"
}

**Additional Topics:** Visual Effects

### ApplicationPoint.FEEDBACK_EVENT_ID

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

**Additional Topics:** Events and Handlers

### ApplicationPoint.GRAPHICS

- Type: class
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "attribute_count": 70, 
  "attribute_names": [
    "BORDERLESS_SIZE", 
    "BRIGHTNESS_CORRECTION", 
    "COLOR_BLIND", 
    "COLOR_FILTER_IMAGES", 
    "COLOR_FILTER_INTENSITY", 
    "COLOR_FILTER_SETTING", 
    "COLOR_GRADING_TECHNIQUE", 
    "CONTRAST_CORRECTION", 
    "CUSTOM_AA_MODE", 
    "DECOR_LEVEL", 
    "DRR_AUTOSCALER_ENABLED", 
    "DYNAMIC_FOV_ENABLED", 
    "DYNAMIC_RENDERER", 
    "EFFECTS_QUALITY", 
    "FAR_PLANE", 
    "FLORA_QUALITY", 
    "FOV", 
    "GAMMA_SETTING", 
    "GRAPHICS_QUALITY_HD_SD", 
    "GRAPHICS_QUALITY_HD_SD_HIGH", 
    "GRAPHICS_SETTINGS_LIST", 
    "HAVOK_ENABLED", 
    "HAVOK_QUALITY", 
    "IGB_HARDWARE_ACCELERATION", 
    "INCREASE_EFFECTS_CONTRAST_ENABLED", 
    "INTERFACE_SCALE", 
    "IS_SD_QUALITY", 
    "LIGHTING_QUALITY", 
    "MONITOR", 
    "MOTION_BLUR_QUALITY", 
    "MSAA_QUALITY", 
    "NATIVE_RESOLUTION", 
    "OBJECT_LOD", 
    "POST_PROCESSING_QUALITY", 
    "PRESETS", 
    "QUALITY_PRESET", 
    "REFRESH_RATE", 
    "RENDER_PIPELINE", 
    "RENDER_PIPELINE_QUALITY", 
    "RESOLUTION", 
    "SATURATION_CORRECTON", 
    "SEMITRANSPARENT_LEAVES_ENABLED", 
    "SHADER_DEBUG", 
    "SHADOWS_QUALITY", 
    "SHOW_PREBATTLE_HIGHLIGHTS", 
    "SNIPER_MODE_EFFECTS_QUALITY", 
    "SNIPER_MODE_GRASS_ENABLED", 
    "SNIPER_MODE_SWINGING_ENABLED", 
    "SNIPER_MODE_TERRAIN_TESSELLATION_ENABLED", 
    "SPEEDTREE_QUALITY", 
    "TERRAIN_QUALITY", 
    "TERRAIN_TESSELLATION_ENABLED", 
    "TESSELLATION_SUPPORTED", 
    "TEXTURE_QUALITY", 
    "TRACK_PHYSICS_QUALITY", 
    "TRIPLE_BUFFERED", 
    "VEHICLE_DUST_ENABLED", 
    "VEHICLE_TRACES_ENABLED", 
    "VERTICAL_SYNC", 
    "VIDEO_MODE", 
    "VISIBILITY_TUNNEL", 
    "WATER_QUALITY", 
    "WINDOW_MODE", 
    "WINDOW_SIZE", 
    "getColorSettings", 
    "getCustomColorSettings", 
    "getScreenConstants", 
    "presets"
  ], 
  "bases": [
    "shared_utils.CONST_CONTAINER"
  ]
}

**Additional Topics:** Graphics and Rendering

### ApplicationPoint.GRAPHICS.getColorSettings

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (cls)

**Attributes and Metadata (JSON):**

{
  "owner_class": "ApplicationPoint.GRAPHICS"
}

**Additional Topics:** Graphics and Rendering, Resources and Configuration, XML and Game Configuration

### ApplicationPoint.GRAPHICS.getCustomColorSettings

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (cls)

**Attributes and Metadata (JSON):**

{
  "owner_class": "ApplicationPoint.GRAPHICS"
}

**Additional Topics:** Graphics and Rendering, Resources and Configuration, XML and Game Configuration

### ApplicationPoint.GRAPHICS.getScreenConstants

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (cls)

**Attributes and Metadata (JSON):**

{
  "owner_class": "ApplicationPoint.GRAPHICS"
}

**Additional Topics:** User Interface, Graphics and Rendering

### ApplicationPoint.IBattleSessionProvider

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

**Additional Topics:** Battle Logic

### ApplicationPoint.IBattleSessionProvider.addArenaCtrl

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, controller)

**Attributes and Metadata (JSON):**

{
  "owner_class": "ApplicationPoint.IBattleSessionProvider"
}

**Additional Topics:** Battle Logic

### ApplicationPoint.IBattleSessionProvider.addHitDirection

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, hitDirYaw, attackerID, damage, isBlocked, critFlags, isHighExplosive, damagedID, attackReasonID)

**Attributes and Metadata (JSON):**

{
  "owner_class": "ApplicationPoint.IBattleSessionProvider"
}

**Additional Topics:** Battle Logic, Damage and Destruction

### ApplicationPoint.IBattleSessionProvider.addViewComponent

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, componentID, component, **kwargs)

**Attributes and Metadata (JSON):**

{
  "owner_class": "ApplicationPoint.IBattleSessionProvider"
}

**Additional Topics:** User Interface, Battle Logic, Entities and Components

### ApplicationPoint.IBattleSessionProvider.arenaVisitor

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "ApplicationPoint.IBattleSessionProvider"
}

**Additional Topics:** Battle Logic

### ApplicationPoint.IBattleSessionProvider.battleCache

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "ApplicationPoint.IBattleSessionProvider"
}

**Additional Topics:** Battle Logic

### ApplicationPoint.IBattleSessionProvider.dynamic

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "ApplicationPoint.IBattleSessionProvider"
}

**Additional Topics:** Battle Logic

### ApplicationPoint.IBattleSessionProvider.exit

- Type: method
- Evidence Levels: CONFIRMED
- Signature: ()

**Attributes and Metadata (JSON):**

{
  "owner_class": "ApplicationPoint.IBattleSessionProvider"
}

**Additional Topics:** Battle Logic

### ApplicationPoint.IBattleSessionProvider.getArenaDP

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "ApplicationPoint.IBattleSessionProvider"
}

**Additional Topics:** Battle Logic

### ApplicationPoint.IBattleSessionProvider.getCtx

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "ApplicationPoint.IBattleSessionProvider"
}

**Additional Topics:** Battle Logic

### ApplicationPoint.IBattleSessionProvider.getExitResult

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "ApplicationPoint.IBattleSessionProvider"
}

**Additional Topics:** Battle Logic

### ApplicationPoint.IBattleSessionProvider.handleContexChatCommand

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, key)

**Attributes and Metadata (JSON):**

{
  "owner_class": "ApplicationPoint.IBattleSessionProvider"
}

**Additional Topics:** Battle Logic, Social Features and Communication

### ApplicationPoint.IBattleSessionProvider.handleShortcutChatCommand

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, key)

**Attributes and Metadata (JSON):**

{
  "owner_class": "ApplicationPoint.IBattleSessionProvider"
}

**Additional Topics:** Battle Logic, Controls and Input, Social Features and Communication

### ApplicationPoint.IBattleSessionProvider.invalidateVehicleState

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "ApplicationPoint.IBattleSessionProvider"
}

**Additional Topics:** Battle Logic, Security and Validation, Vehicles

### ApplicationPoint.IBattleSessionProvider.invitations

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "ApplicationPoint.IBattleSessionProvider"
}

**Additional Topics:** Battle Logic

### ApplicationPoint.IBattleSessionProvider.isReplayPlaying

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "ApplicationPoint.IBattleSessionProvider"
}

**Additional Topics:** Battle Logic, Replays and Battle Recording

### ApplicationPoint.IBattleSessionProvider.movingToRespawnBase

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "ApplicationPoint.IBattleSessionProvider"
}

**Additional Topics:** Battle Logic

### ApplicationPoint.IBattleSessionProvider.registerViewComponents

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, *data)

**Attributes and Metadata (JSON):**

{
  "owner_class": "ApplicationPoint.IBattleSessionProvider"
}

**Additional Topics:** User Interface, Battle Logic, Entities and Components

### ApplicationPoint.IBattleSessionProvider.registerViewComponentsCtrl

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, controller)

**Attributes and Metadata (JSON):**

{
  "owner_class": "ApplicationPoint.IBattleSessionProvider"
}

**Additional Topics:** User Interface, Battle Logic, Entities and Components

### ApplicationPoint.IBattleSessionProvider.removeArenaCtrl

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, controller)

**Attributes and Metadata (JSON):**

{
  "owner_class": "ApplicationPoint.IBattleSessionProvider"
}

**Additional Topics:** Battle Logic

### ApplicationPoint.IBattleSessionProvider.removeViewComponent

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, componentID)

**Attributes and Metadata (JSON):**

{
  "owner_class": "ApplicationPoint.IBattleSessionProvider"
}

**Additional Topics:** User Interface, Battle Logic, Entities and Components

### ApplicationPoint.IBattleSessionProvider.repairPointAction

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, repairPointIndex, action, nextActionTime)

**Attributes and Metadata (JSON):**

{
  "owner_class": "ApplicationPoint.IBattleSessionProvider"
}

**Additional Topics:** Battle Logic

### ApplicationPoint.IBattleSessionProvider.sendRequest

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "ApplicationPoint.IBattleSessionProvider"
}

**Additional Topics:** Battle Logic, Client-Server Communication, Missions and Objectives

### ApplicationPoint.IBattleSessionProvider.setPlayerVehicle

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, vID, vDesc)

**Attributes and Metadata (JSON):**

{
  "owner_class": "ApplicationPoint.IBattleSessionProvider"
}

**Additional Topics:** Battle Logic, Vehicles

### ApplicationPoint.IBattleSessionProvider.setVehicleHealth

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, isPlayerVehicle, vehicleID, newHealth, attackerID, attackReasonID)

**Attributes and Metadata (JSON):**

{
  "owner_class": "ApplicationPoint.IBattleSessionProvider"
}

**Additional Topics:** Battle Logic, Damage and Destruction, Vehicles

### ApplicationPoint.IBattleSessionProvider.shared

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "ApplicationPoint.IBattleSessionProvider"
}

**Additional Topics:** Battle Logic

### ApplicationPoint.IBattleSessionProvider.start

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, setup)

**Attributes and Metadata (JSON):**

{
  "owner_class": "ApplicationPoint.IBattleSessionProvider"
}

**Additional Topics:** Battle Logic

### ApplicationPoint.IBattleSessionProvider.startVehicleVisual

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "ApplicationPoint.IBattleSessionProvider"
}

**Additional Topics:** Battle Logic, Vehicles

### ApplicationPoint.IBattleSessionProvider.stop

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "ApplicationPoint.IBattleSessionProvider"
}

**Additional Topics:** Battle Logic

### ApplicationPoint.IBattleSessionProvider.stopVehicleVisual

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, vehicleID, isPlayerVehicle)

**Attributes and Metadata (JSON):**

{
  "owner_class": "ApplicationPoint.IBattleSessionProvider"
}

**Additional Topics:** Battle Logic, Vehicles

### ApplicationPoint.IBattleSessionProvider.switchToPostmortem

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "ApplicationPoint.IBattleSessionProvider"
}

**Additional Topics:** Battle Logic

### ApplicationPoint.IBattleSessionProvider.switchVehicle

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, vehicleID)

**Attributes and Metadata (JSON):**

{
  "owner_class": "ApplicationPoint.IBattleSessionProvider"
}

**Additional Topics:** Battle Logic, Vehicles

### ApplicationPoint.IBattleSessionProvider.updateAvatarPrivateStats

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, stats)

**Attributes and Metadata (JSON):**

{
  "owner_class": "ApplicationPoint.IBattleSessionProvider"
}

**Additional Topics:** Battle Logic, Entities and Components

### ApplicationPoint.IBattleSessionProvider.updateObservedVehicleData

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, vID, extraData)

**Attributes and Metadata (JSON):**

{
  "owner_class": "ApplicationPoint.IBattleSessionProvider"
}

**Additional Topics:** Battle Logic, Vehicles

### ApplicationPoint.IBattleSessionProvider.updateVehicleEffects

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, vehicle)

**Attributes and Metadata (JSON):**

{
  "owner_class": "ApplicationPoint.IBattleSessionProvider"
}

**Additional Topics:** Battle Logic, Visual Effects, Vehicles

### ApplicationPoint.IBattleSessionProvider.updateVehicleQuickShellChanger

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, isActive)

**Attributes and Metadata (JSON):**

{
  "owner_class": "ApplicationPoint.IBattleSessionProvider"
}

**Additional Topics:** Ballistics and Shells, Battle Logic, Vehicles

### ApplicationPoint.ISettingsCore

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

**Additional Topics:** Resources and Configuration, XML and Game Configuration

### ApplicationPoint.ISettingsCore.applySetting

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, key, value)

**Attributes and Metadata (JSON):**

{
  "owner_class": "ApplicationPoint.ISettingsCore"
}

**Additional Topics:** Resources and Configuration, XML and Game Configuration

### ApplicationPoint.ISettingsCore.applySettings

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, diff)

**Attributes and Metadata (JSON):**

{
  "owner_class": "ApplicationPoint.ISettingsCore"
}

**Additional Topics:** Resources and Configuration, XML and Game Configuration

### ApplicationPoint.ISettingsCore.applyStorages

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "ApplicationPoint.ISettingsCore"
}

**Additional Topics:** Resources and Configuration, XML and Game Configuration

### ApplicationPoint.ISettingsCore.clear

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "ApplicationPoint.ISettingsCore"
}

**Additional Topics:** Resources and Configuration, XML and Game Configuration

### ApplicationPoint.ISettingsCore.clearStorages

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "ApplicationPoint.ISettingsCore"
}

**Additional Topics:** Resources and Configuration, XML and Game Configuration

### ApplicationPoint.ISettingsCore.confirmChanges

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, confirmators)

**Attributes and Metadata (JSON):**

{
  "owner_class": "ApplicationPoint.ISettingsCore"
}

**Additional Topics:** Resources and Configuration, XML and Game Configuration

### ApplicationPoint.ISettingsCore.fini

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "ApplicationPoint.ISettingsCore"
}

**Additional Topics:** Resources and Configuration, XML and Game Configuration

### ApplicationPoint.ISettingsCore.getApplyMethod

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, diff)

**Attributes and Metadata (JSON):**

{
  "owner_class": "ApplicationPoint.ISettingsCore"
}

**Additional Topics:** Resources and Configuration, XML and Game Configuration

### ApplicationPoint.ISettingsCore.getSetting

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, name)

**Attributes and Metadata (JSON):**

{
  "owner_class": "ApplicationPoint.ISettingsCore"
}

**Additional Topics:** Resources and Configuration, XML and Game Configuration

### ApplicationPoint.ISettingsCore.init

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "ApplicationPoint.ISettingsCore"
}

**Additional Topics:** Resources and Configuration, XML and Game Configuration

### ApplicationPoint.ISettingsCore.interfaceScale

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "ApplicationPoint.ISettingsCore"
}

**Additional Topics:** Resources and Configuration, XML and Game Configuration

### ApplicationPoint.ISettingsCore.isReady

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "ApplicationPoint.ISettingsCore"
}

**Additional Topics:** Resources and Configuration, XML and Game Configuration

### ApplicationPoint.ISettingsCore.isSettingChanged

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, name, value)

**Attributes and Metadata (JSON):**

{
  "owner_class": "ApplicationPoint.ISettingsCore"
}

**Additional Topics:** Resources and Configuration, XML and Game Configuration

### ApplicationPoint.ISettingsCore.options

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "ApplicationPoint.ISettingsCore"
}

**Additional Topics:** Resources and Configuration, XML and Game Configuration

### ApplicationPoint.ISettingsCore.packSettings

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, names)

**Attributes and Metadata (JSON):**

{
  "owner_class": "ApplicationPoint.ISettingsCore"
}

**Additional Topics:** Resources and Configuration, XML and Game Configuration

### ApplicationPoint.ISettingsCore.previewSetting

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, name, value)

**Attributes and Metadata (JSON):**

{
  "owner_class": "ApplicationPoint.ISettingsCore"
}

**Additional Topics:** User Interface, Resources and Configuration, XML and Game Configuration

### ApplicationPoint.ISettingsCore.revertSettings

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "ApplicationPoint.ISettingsCore"
}

**Additional Topics:** Resources and Configuration, XML and Game Configuration

### ApplicationPoint.ISettingsCore.serverSettings

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "ApplicationPoint.ISettingsCore"
}

**Additional Topics:** Client-Server Communication, Resources and Configuration, XML and Game Configuration

### ApplicationPoint.ISettingsCore.setOverrideSettings

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, overrideDict, disableStorages)

**Attributes and Metadata (JSON):**

{
  "owner_class": "ApplicationPoint.ISettingsCore"
}

**Additional Topics:** Resources and Configuration, XML and Game Configuration

### ApplicationPoint.ISettingsCore.storages

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "ApplicationPoint.ISettingsCore"
}

**Additional Topics:** Resources and Configuration, XML and Game Configuration

### ApplicationPoint.ISettingsCore.unsetOverrideSettings

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "ApplicationPoint.ISettingsCore"
}

**Additional Topics:** Resources and Configuration, XML and Game Configuration

### ApplicationPoint.List

- Type: class
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "attribute_count": 20, 
  "attribute_names": [
    "_abc_cache", 
    "_abc_generic_negative_cache", 
    "_abc_generic_negative_cache_version", 
    "_abc_registry", 
    "_gorg"
  ], 
  "bases": [
    "__builtin__.list", 
    "typing.MutableSequence"
  ]
}

### ApplicationPoint.List._gorg

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "ApplicationPoint.List"
}

### ApplicationPoint.OmniLightComponent

- Type: class
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "attribute_count": 5, 
  "attribute_names": [
    "updateOuterRadius"
  ], 
  "bases": [
    "CGF.IComponent"
  ]
}

**Additional Topics:** Entities and Components, User Interface

### ApplicationPoint.OmniLightComponent.updateOuterRadius

- Type: method
- Evidence Levels: CONFIRMED

**Documentation:**

updateOuterRadius(self: LightComponents.OmniLightComponent, arg0: float) -> None

**Attributes and Metadata (JSON):**

{
  "owner_class": "ApplicationPoint.OmniLightComponent"
}

**Additional Topics:** Entities and Components, User Interface

### ApplicationPoint._ApplicationPointEffect

- Type: class
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "attribute_count": 11, 
  "attribute_names": [
    "_entity", 
    "_equipment", 
    "areaColor", 
    "equipment", 
    "onEnterWorld", 
    "onLeaveWorld"
  ], 
  "bases": [
    "__builtin__.object"
  ]
}

**Additional Topics:** Visual Effects

### ApplicationPoint._ApplicationPointEffect.areaColor

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "ApplicationPoint._ApplicationPointEffect"
}

**Additional Topics:** Visual Effects

### ApplicationPoint._ApplicationPointEffect.equipment

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "ApplicationPoint._ApplicationPointEffect"
}

**Additional Topics:** Visual Effects

### ApplicationPoint._ApplicationPointEffect.onEnterWorld

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "ApplicationPoint._ApplicationPointEffect"
}

**Additional Topics:** Visual Effects

### ApplicationPoint._ApplicationPointEffect.onLeaveWorld

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "ApplicationPoint._ApplicationPointEffect"
}

**Additional Topics:** Visual Effects

### ApplicationPoint._Comp7ApplicationPointEffect

- Type: class
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "attribute_count": 24, 
  "attribute_names": [
    "_VIEW_STATE_DURATION", 
    "_clearArea", 
    "_clearMarker", 
    "_createArea", 
    "_createMarker", 
    "_getAreaDuration", 
    "_getEndTime", 
    "_getFeedbackEventId", 
    "_getRadius", 
    "_getViewStateDuration", 
    "_guiSessionProvider", 
    "_isEnded", 
    "_isEnemy", 
    "_isVisible", 
    "_onAreaGOLoaded", 
    "_updateCoordinates", 
    "_updateViewState", 
    "onEnterWorld", 
    "onLeaveWorld"
  ], 
  "bases": [
    "ApplicationPoint._ApplicationPointEffect"
  ]
}

**Additional Topics:** Visual Effects

### ApplicationPoint._Comp7ApplicationPointEffect._clearArea

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "ApplicationPoint._Comp7ApplicationPointEffect"
}

**Additional Topics:** Visual Effects

### ApplicationPoint._Comp7ApplicationPointEffect._clearMarker

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "ApplicationPoint._Comp7ApplicationPointEffect"
}

**Additional Topics:** Visual Effects, Battle Interface and HUD

### ApplicationPoint._Comp7ApplicationPointEffect._createArea

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, duration)

**Attributes and Metadata (JSON):**

{
  "owner_class": "ApplicationPoint._Comp7ApplicationPointEffect"
}

**Additional Topics:** Visual Effects

### ApplicationPoint._Comp7ApplicationPointEffect._createMarker

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, duration)

**Attributes and Metadata (JSON):**

{
  "owner_class": "ApplicationPoint._Comp7ApplicationPointEffect"
}

**Additional Topics:** Visual Effects, Battle Interface and HUD

### ApplicationPoint._Comp7ApplicationPointEffect._getAreaDuration

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "ApplicationPoint._Comp7ApplicationPointEffect"
}

**Additional Topics:** Visual Effects

### ApplicationPoint._Comp7ApplicationPointEffect._getEndTime

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "ApplicationPoint._Comp7ApplicationPointEffect"
}

**Additional Topics:** Visual Effects

### ApplicationPoint._Comp7ApplicationPointEffect._getFeedbackEventId

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "ApplicationPoint._Comp7ApplicationPointEffect"
}

**Additional Topics:** Visual Effects, Events and Handlers

### ApplicationPoint._Comp7ApplicationPointEffect._getRadius

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "ApplicationPoint._Comp7ApplicationPointEffect"
}

**Additional Topics:** Visual Effects

### ApplicationPoint._Comp7ApplicationPointEffect._getViewStateDuration

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "ApplicationPoint._Comp7ApplicationPointEffect"
}

**Additional Topics:** Visual Effects, User Interface

### ApplicationPoint._Comp7ApplicationPointEffect._isEnded

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "ApplicationPoint._Comp7ApplicationPointEffect"
}

**Additional Topics:** Visual Effects

### ApplicationPoint._Comp7ApplicationPointEffect._isEnemy

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "ApplicationPoint._Comp7ApplicationPointEffect"
}

**Additional Topics:** Visual Effects

### ApplicationPoint._Comp7ApplicationPointEffect._isVisible

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "ApplicationPoint._Comp7ApplicationPointEffect"
}

**Additional Topics:** Visual Effects

### ApplicationPoint._Comp7ApplicationPointEffect._onAreaGOLoaded

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, objects, queue)

**Attributes and Metadata (JSON):**

{
  "owner_class": "ApplicationPoint._Comp7ApplicationPointEffect"
}

**Additional Topics:** Visual Effects

### ApplicationPoint._Comp7ApplicationPointEffect._updateCoordinates

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "ApplicationPoint._Comp7ApplicationPointEffect"
}

**Additional Topics:** Visual Effects

### ApplicationPoint._Comp7ApplicationPointEffect._updateViewState

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "ApplicationPoint._Comp7ApplicationPointEffect"
}

**Additional Topics:** Visual Effects, User Interface

### ApplicationPoint._Comp7ApplicationPointEffect.onEnterWorld

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, prereqs)

**Attributes and Metadata (JSON):**

{
  "owner_class": "ApplicationPoint._Comp7ApplicationPointEffect"
}

**Additional Topics:** Visual Effects

### ApplicationPoint._Comp7ApplicationPointEffect.onLeaveWorld

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "ApplicationPoint._Comp7ApplicationPointEffect"
}

**Additional Topics:** Visual Effects

### ApplicationPoint._Comp7IlluminationFlareApplicationPointEffect

- Type: class
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "attribute_count": 24, 
  "attribute_names": [
    "_APPLY_SOUND_ALLY", 
    "_APPLY_SOUND_ENEMY", 
    "_APPLY_SOUND_SELF", 
    "_END_EFFECT_OFFSET", 
    "_START_EFFECT_TIME", 
    "_activatePrefab", 
    "_clearArea", 
    "_clearMarker", 
    "_createMarker", 
    "_getAreaDuration", 
    "_getRadius", 
    "_getViewStateDuration", 
    "_isVisible", 
    "_onAreaGOLoaded", 
    "_playApplySound", 
    "_settingsCore", 
    "_showDelayedPrefab", 
    "_updateTransformTick", 
    "_updateViewState", 
    "areaColor", 
    "onEnterWorld"
  ], 
  "bases": [
    "ApplicationPoint._Comp7ApplicationPointEffect"
  ]
}

**Additional Topics:** Visual Effects

### ApplicationPoint._Comp7IlluminationFlareApplicationPointEffect._activatePrefab

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "ApplicationPoint._Comp7IlluminationFlareApplicationPointEffect"
}

**Additional Topics:** Visual Effects

### ApplicationPoint._Comp7IlluminationFlareApplicationPointEffect._clearArea

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "ApplicationPoint._Comp7IlluminationFlareApplicationPointEffect"
}

**Additional Topics:** Visual Effects

### ApplicationPoint._Comp7IlluminationFlareApplicationPointEffect._clearMarker

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "ApplicationPoint._Comp7IlluminationFlareApplicationPointEffect"
}

**Additional Topics:** Visual Effects, Battle Interface and HUD

### ApplicationPoint._Comp7IlluminationFlareApplicationPointEffect._createMarker

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, duration)

**Attributes and Metadata (JSON):**

{
  "owner_class": "ApplicationPoint._Comp7IlluminationFlareApplicationPointEffect"
}

**Additional Topics:** Visual Effects, Battle Interface and HUD

### ApplicationPoint._Comp7IlluminationFlareApplicationPointEffect._getAreaDuration

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "ApplicationPoint._Comp7IlluminationFlareApplicationPointEffect"
}

**Additional Topics:** Visual Effects

### ApplicationPoint._Comp7IlluminationFlareApplicationPointEffect._getRadius

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "ApplicationPoint._Comp7IlluminationFlareApplicationPointEffect"
}

**Additional Topics:** Visual Effects

### ApplicationPoint._Comp7IlluminationFlareApplicationPointEffect._getViewStateDuration

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "ApplicationPoint._Comp7IlluminationFlareApplicationPointEffect"
}

**Additional Topics:** Visual Effects, User Interface

### ApplicationPoint._Comp7IlluminationFlareApplicationPointEffect._isVisible

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "ApplicationPoint._Comp7IlluminationFlareApplicationPointEffect"
}

**Additional Topics:** Visual Effects

### ApplicationPoint._Comp7IlluminationFlareApplicationPointEffect._onAreaGOLoaded

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, objects, queue)

**Attributes and Metadata (JSON):**

{
  "owner_class": "ApplicationPoint._Comp7IlluminationFlareApplicationPointEffect"
}

**Additional Topics:** Visual Effects

### ApplicationPoint._Comp7IlluminationFlareApplicationPointEffect._playApplySound

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "ApplicationPoint._Comp7IlluminationFlareApplicationPointEffect"
}

**Additional Topics:** Sound and Audio, Visual Effects

### ApplicationPoint._Comp7IlluminationFlareApplicationPointEffect._showDelayedPrefab

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "ApplicationPoint._Comp7IlluminationFlareApplicationPointEffect"
}

**Additional Topics:** Visual Effects, Timers and Scheduling

### ApplicationPoint._Comp7IlluminationFlareApplicationPointEffect._updateTransformTick

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "ApplicationPoint._Comp7IlluminationFlareApplicationPointEffect"
}

**Additional Topics:** Visual Effects, Timers and Scheduling

### ApplicationPoint._Comp7IlluminationFlareApplicationPointEffect._updateViewState

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "ApplicationPoint._Comp7IlluminationFlareApplicationPointEffect"
}

**Additional Topics:** Visual Effects, User Interface

### ApplicationPoint._Comp7IlluminationFlareApplicationPointEffect.areaColor

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "ApplicationPoint._Comp7IlluminationFlareApplicationPointEffect"
}

**Additional Topics:** Visual Effects

### ApplicationPoint._Comp7IlluminationFlareApplicationPointEffect.onEnterWorld

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, prereqs)

**Attributes and Metadata (JSON):**

{
  "owner_class": "ApplicationPoint._Comp7IlluminationFlareApplicationPointEffect"
}

**Additional Topics:** Visual Effects

### ApplicationPoint._Comp7ReconApplicationPointEffect

- Type: class
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "attribute_count": 7, 
  "attribute_names": [
    "_COMP7_RECON_MARKER", 
    "_VIEW_STATE_DURATION", 
    "_clearMarker", 
    "_createMarker", 
    "_getFeedbackEventId"
  ], 
  "bases": [
    "ApplicationPoint._Comp7ApplicationPointEffect"
  ]
}

**Additional Topics:** Visual Effects

### ApplicationPoint._Comp7ReconApplicationPointEffect._clearMarker

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "ApplicationPoint._Comp7ReconApplicationPointEffect"
}

**Additional Topics:** Visual Effects, Battle Interface and HUD

### ApplicationPoint._Comp7ReconApplicationPointEffect._createMarker

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, duration)

**Attributes and Metadata (JSON):**

{
  "owner_class": "ApplicationPoint._Comp7ReconApplicationPointEffect"
}

**Additional Topics:** Visual Effects, Battle Interface and HUD

### ApplicationPoint._Comp7ReconApplicationPointEffect._getFeedbackEventId

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "ApplicationPoint._Comp7ReconApplicationPointEffect"
}

**Additional Topics:** Visual Effects, Events and Handlers

### ApplicationPoint._Comp7RedLineApplicationPointEffect

- Type: class
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "attribute_count": 8, 
  "attribute_names": [
    "_VIEW_STATE_DURATION", 
    "_createMarker", 
    "_getFeedbackEventId", 
    "_playEffect", 
    "onEnterWorld"
  ], 
  "bases": [
    "ApplicationPoint._Comp7ApplicationPointEffect", 
    "AreaOfEffect.EffectRunner"
  ]
}

**Additional Topics:** Visual Effects

### ApplicationPoint._Comp7RedLineApplicationPointEffect._createMarker

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, duration)

**Attributes and Metadata (JSON):**

{
  "owner_class": "ApplicationPoint._Comp7RedLineApplicationPointEffect"
}

**Additional Topics:** Visual Effects, Battle Interface and HUD

### ApplicationPoint._Comp7RedLineApplicationPointEffect._getFeedbackEventId

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "ApplicationPoint._Comp7RedLineApplicationPointEffect"
}

**Additional Topics:** Visual Effects, Events and Handlers

### ApplicationPoint._Comp7RedLineApplicationPointEffect._playEffect

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, duration)

**Attributes and Metadata (JSON):**

{
  "owner_class": "ApplicationPoint._Comp7RedLineApplicationPointEffect"
}

**Additional Topics:** Visual Effects

### ApplicationPoint._Comp7RedLineApplicationPointEffect.onEnterWorld

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, prereqs)

**Attributes and Metadata (JSON):**

{
  "owner_class": "ApplicationPoint._Comp7RedLineApplicationPointEffect"
}

**Additional Topics:** Visual Effects

### ApplicationPoint._PoiArtilleryAoeApplicationPointEffect

- Type: class
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "attribute_count": 3, 
  "attribute_names": [
    "_getRadius"
  ], 
  "bases": [
    "ApplicationPoint._Comp7RedLineApplicationPointEffect"
  ]
}

**Additional Topics:** Aiming and Accuracy, Visual Effects

### ApplicationPoint._PoiArtilleryAoeApplicationPointEffect._getRadius

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "ApplicationPoint._PoiArtilleryAoeApplicationPointEffect"
}

**Additional Topics:** Aiming and Accuracy, Visual Effects

### ApplicationPoint._equipmentEffectFactory

- Type: function
- Evidence Levels: CONFIRMED
- Signature: (entity)

**Attributes and Metadata (JSON):**

{
  "callable": true
}

**Additional Topics:** Visual Effects

## Relationships

- ApplicationPoint.ApplicationPoint - **INHERITS** -> BigWorld.Entity (Runtime class __bases__)
- ApplicationPoint.ApplicationPoint - **DECLARES_METHOD** -> ApplicationPoint.ApplicationPoint.onLeaveWorld (Runtime class dictionary)
- ApplicationPoint.ApplicationPoint - **DECLARES_METHOD** -> ApplicationPoint.ApplicationPoint.prerequisites (Runtime class dictionary)
- ApplicationPoint.ApplicationPoint - **DECLARES_METHOD** -> ApplicationPoint.ApplicationPoint.onEnterWorld (Runtime class dictionary)
- ApplicationPoint.ApplicationPoint - **DECLARES_PROPERTY** -> ApplicationPoint.ApplicationPoint.areaColor (Runtime property descriptor)
- ApplicationPoint - **IMPORTS** -> CombatSelectedArea (Runtime module namespace reference)
- ApplicationPoint._Comp7IlluminationFlareApplicationPointEffect - **INHERITS** -> ApplicationPoint._Comp7ApplicationPointEffect (Runtime class __bases__)
- ApplicationPoint._Comp7IlluminationFlareApplicationPointEffect - **DECLARES_METHOD** -> ApplicationPoint._Comp7IlluminationFlareApplicationPointEffect._playApplySound (Runtime class dictionary)
- ApplicationPoint._Comp7IlluminationFlareApplicationPointEffect - **DECLARES_METHOD** -> ApplicationPoint._Comp7IlluminationFlareApplicationPointEffect._clearMarker (Runtime class dictionary)
- ApplicationPoint._Comp7IlluminationFlareApplicationPointEffect - **DECLARES_METHOD** -> ApplicationPoint._Comp7IlluminationFlareApplicationPointEffect._showDelayedPrefab (Runtime class dictionary)
- ApplicationPoint._Comp7IlluminationFlareApplicationPointEffect - **DECLARES_METHOD** -> ApplicationPoint._Comp7IlluminationFlareApplicationPointEffect._updateTransformTick (Runtime class dictionary)
- ApplicationPoint._Comp7IlluminationFlareApplicationPointEffect - **DECLARES_METHOD** -> ApplicationPoint._Comp7IlluminationFlareApplicationPointEffect._getViewStateDuration (Runtime class dictionary)
- ApplicationPoint._Comp7IlluminationFlareApplicationPointEffect - **DECLARES_METHOD** -> ApplicationPoint._Comp7IlluminationFlareApplicationPointEffect._clearArea (Runtime class dictionary)
- ApplicationPoint._Comp7IlluminationFlareApplicationPointEffect - **DECLARES_METHOD** -> ApplicationPoint._Comp7IlluminationFlareApplicationPointEffect._createMarker (Runtime class dictionary)
- ApplicationPoint._Comp7IlluminationFlareApplicationPointEffect - **DECLARES_METHOD** -> ApplicationPoint._Comp7IlluminationFlareApplicationPointEffect._activatePrefab (Runtime class dictionary)
- ApplicationPoint._Comp7IlluminationFlareApplicationPointEffect - **DECLARES_METHOD** -> ApplicationPoint._Comp7IlluminationFlareApplicationPointEffect._getRadius (Runtime class dictionary)
- ApplicationPoint._Comp7IlluminationFlareApplicationPointEffect - **DECLARES_METHOD** -> ApplicationPoint._Comp7IlluminationFlareApplicationPointEffect.onEnterWorld (Runtime class dictionary)
- ApplicationPoint._Comp7IlluminationFlareApplicationPointEffect - **DECLARES_METHOD** -> ApplicationPoint._Comp7IlluminationFlareApplicationPointEffect._getAreaDuration (Runtime class dictionary)
- ApplicationPoint._Comp7IlluminationFlareApplicationPointEffect - **DECLARES_PROPERTY** -> ApplicationPoint._Comp7IlluminationFlareApplicationPointEffect.areaColor (Runtime property descriptor)
- ApplicationPoint._Comp7IlluminationFlareApplicationPointEffect - **DECLARES_METHOD** -> ApplicationPoint._Comp7IlluminationFlareApplicationPointEffect._onAreaGOLoaded (Runtime class dictionary)
- ApplicationPoint._Comp7IlluminationFlareApplicationPointEffect - **DECLARES_METHOD** -> ApplicationPoint._Comp7IlluminationFlareApplicationPointEffect._isVisible (Runtime class dictionary)
- ApplicationPoint._Comp7IlluminationFlareApplicationPointEffect - **DECLARES_METHOD** -> ApplicationPoint._Comp7IlluminationFlareApplicationPointEffect._updateViewState (Runtime class dictionary)
- ApplicationPoint.List - **INHERITS** -> __builtin__.list (Runtime class __bases__)
- ApplicationPoint.List - **INHERITS** -> typing.MutableSequence (Runtime class __bases__)
- ApplicationPoint.List - **DECLARES_METHOD** -> ApplicationPoint.List._gorg (Runtime class dictionary)
- ApplicationPoint.AoeEffects - **INHERITS** -> __builtin__.object (Runtime class __bases__)
- ApplicationPoint.CallbackDelayer - **INHERITS** -> helpers.CallbackDelayer.ICallbackDelayer (Runtime class __bases__)
- ApplicationPoint.CallbackDelayer - **DECLARES_METHOD** -> ApplicationPoint.CallbackDelayer.hasDelayedCallback (Runtime class dictionary)
- ApplicationPoint.CallbackDelayer - **DECLARES_METHOD** -> ApplicationPoint.CallbackDelayer.delayCallback (Runtime class dictionary)
- ApplicationPoint.CallbackDelayer - **DECLARES_METHOD** -> ApplicationPoint.CallbackDelayer.clearCallbacks (Runtime class dictionary)
- ApplicationPoint.CallbackDelayer - **DECLARES_METHOD** -> ApplicationPoint.CallbackDelayer._CallbackDelayer__funcWrapper (Runtime class dictionary)
- ApplicationPoint.CallbackDelayer - **DECLARES_METHOD** -> ApplicationPoint.CallbackDelayer.destroy (Runtime class dictionary)
- ApplicationPoint.CallbackDelayer - **DECLARES_METHOD** -> ApplicationPoint.CallbackDelayer.stopCallback (Runtime class dictionary)
- ApplicationPoint.OmniLightComponent - **INHERITS** -> CGF.IComponent (Runtime class __bases__)
- ApplicationPoint.OmniLightComponent - **DECLARES_METHOD** -> ApplicationPoint.OmniLightComponent.updateOuterRadius (Runtime class dictionary)
- ApplicationPoint._PoiArtilleryAoeApplicationPointEffect - **INHERITS** -> ApplicationPoint._Comp7RedLineApplicationPointEffect (Runtime class __bases__)
- ApplicationPoint._PoiArtilleryAoeApplicationPointEffect - **DECLARES_METHOD** -> ApplicationPoint._PoiArtilleryAoeApplicationPointEffect._getRadius (Runtime class dictionary)
- ApplicationPoint._Comp7ReconApplicationPointEffect - **INHERITS** -> ApplicationPoint._Comp7ApplicationPointEffect (Runtime class __bases__)
- ApplicationPoint._Comp7ReconApplicationPointEffect - **DECLARES_METHOD** -> ApplicationPoint._Comp7ReconApplicationPointEffect._createMarker (Runtime class dictionary)
- ApplicationPoint._Comp7ReconApplicationPointEffect - **DECLARES_METHOD** -> ApplicationPoint._Comp7ReconApplicationPointEffect._getFeedbackEventId (Runtime class dictionary)
- ApplicationPoint._Comp7ReconApplicationPointEffect - **DECLARES_METHOD** -> ApplicationPoint._Comp7ReconApplicationPointEffect._clearMarker (Runtime class dictionary)
- ApplicationPoint.GRAPHICS - **INHERITS** -> shared_utils.CONST_CONTAINER (Runtime class __bases__)
- ApplicationPoint.GRAPHICS - **DECLARES_METHOD** -> ApplicationPoint.GRAPHICS.getColorSettings (Runtime class dictionary)
- ApplicationPoint.GRAPHICS - **DECLARES_METHOD** -> ApplicationPoint.GRAPHICS.getCustomColorSettings (Runtime class dictionary)
- ApplicationPoint.GRAPHICS - **DECLARES_METHOD** -> ApplicationPoint.GRAPHICS.getScreenConstants (Runtime class dictionary)
- ApplicationPoint.FEEDBACK_EVENT_ID - **INHERITS** -> __builtin__.object (Runtime class __bases__)
- ApplicationPoint._Comp7RedLineApplicationPointEffect - **INHERITS** -> ApplicationPoint._Comp7ApplicationPointEffect (Runtime class __bases__)
- ApplicationPoint._Comp7RedLineApplicationPointEffect - **INHERITS** -> AreaOfEffect.EffectRunner (Runtime class __bases__)
- ApplicationPoint._Comp7RedLineApplicationPointEffect - **DECLARES_METHOD** -> ApplicationPoint._Comp7RedLineApplicationPointEffect._createMarker (Runtime class dictionary)
- ApplicationPoint._Comp7RedLineApplicationPointEffect - **DECLARES_METHOD** -> ApplicationPoint._Comp7RedLineApplicationPointEffect._playEffect (Runtime class dictionary)
- ApplicationPoint._Comp7RedLineApplicationPointEffect - **DECLARES_METHOD** -> ApplicationPoint._Comp7RedLineApplicationPointEffect._getFeedbackEventId (Runtime class dictionary)
- ApplicationPoint._Comp7RedLineApplicationPointEffect - **DECLARES_METHOD** -> ApplicationPoint._Comp7RedLineApplicationPointEffect.onEnterWorld (Runtime class dictionary)
- ApplicationPoint - **IMPORTS** -> gui.battle_control.avatar_getter (Runtime module namespace reference)
- ApplicationPoint - **IMPORTS** -> math (Runtime module namespace reference)
- ApplicationPoint.EffectRunner - **INHERITS** -> __builtin__.object (Runtime class __bases__)
- ApplicationPoint.EffectRunner - **DECLARES_METHOD** -> ApplicationPoint.EffectRunner.prerequisites (Runtime class dictionary)
- ApplicationPoint.EffectRunner - **DECLARES_METHOD** -> ApplicationPoint.EffectRunner.playEffect (Runtime class dictionary)
- ApplicationPoint.EffectRunner - **DECLARES_METHOD** -> ApplicationPoint.EffectRunner._play (Runtime class dictionary)
- ApplicationPoint.EffectRunner - **DECLARES_PROPERTY** -> ApplicationPoint.EffectRunner.areaColor (Runtime property descriptor)
- ApplicationPoint._Comp7ApplicationPointEffect - **INHERITS** -> ApplicationPoint._ApplicationPointEffect (Runtime class __bases__)
- ApplicationPoint._Comp7ApplicationPointEffect - **DECLARES_METHOD** -> ApplicationPoint._Comp7ApplicationPointEffect._updateCoordinates (Runtime class dictionary)
- ApplicationPoint._Comp7ApplicationPointEffect - **DECLARES_METHOD** -> ApplicationPoint._Comp7ApplicationPointEffect._createArea (Runtime class dictionary)
- ApplicationPoint._Comp7ApplicationPointEffect - **DECLARES_METHOD** -> ApplicationPoint._Comp7ApplicationPointEffect._isEnded (Runtime class dictionary)
- ApplicationPoint._Comp7ApplicationPointEffect - **DECLARES_METHOD** -> ApplicationPoint._Comp7ApplicationPointEffect._clearMarker (Runtime class dictionary)
- ApplicationPoint._Comp7ApplicationPointEffect - **DECLARES_METHOD** -> ApplicationPoint._Comp7ApplicationPointEffect._updateViewState (Runtime class dictionary)
- ApplicationPoint._Comp7ApplicationPointEffect - **DECLARES_METHOD** -> ApplicationPoint._Comp7ApplicationPointEffect._isEnemy (Runtime class dictionary)
- ApplicationPoint._Comp7ApplicationPointEffect - **DECLARES_METHOD** -> ApplicationPoint._Comp7ApplicationPointEffect._getViewStateDuration (Runtime class dictionary)
- ApplicationPoint._Comp7ApplicationPointEffect - **DECLARES_METHOD** -> ApplicationPoint._Comp7ApplicationPointEffect._clearArea (Runtime class dictionary)
- ApplicationPoint._Comp7ApplicationPointEffect - **DECLARES_METHOD** -> ApplicationPoint._Comp7ApplicationPointEffect._createMarker (Runtime class dictionary)
- ApplicationPoint._Comp7ApplicationPointEffect - **DECLARES_METHOD** -> ApplicationPoint._Comp7ApplicationPointEffect._getEndTime (Runtime class dictionary)
- ApplicationPoint._Comp7ApplicationPointEffect - **DECLARES_METHOD** -> ApplicationPoint._Comp7ApplicationPointEffect._getRadius (Runtime class dictionary)
- ApplicationPoint._Comp7ApplicationPointEffect - **DECLARES_METHOD** -> ApplicationPoint._Comp7ApplicationPointEffect.onEnterWorld (Runtime class dictionary)
- ApplicationPoint._Comp7ApplicationPointEffect - **DECLARES_METHOD** -> ApplicationPoint._Comp7ApplicationPointEffect._getAreaDuration (Runtime class dictionary)
- ApplicationPoint._Comp7ApplicationPointEffect - **DECLARES_METHOD** -> ApplicationPoint._Comp7ApplicationPointEffect.onLeaveWorld (Runtime class dictionary)
- ApplicationPoint._Comp7ApplicationPointEffect - **DECLARES_METHOD** -> ApplicationPoint._Comp7ApplicationPointEffect._onAreaGOLoaded (Runtime class dictionary)
- ApplicationPoint._Comp7ApplicationPointEffect - **DECLARES_METHOD** -> ApplicationPoint._Comp7ApplicationPointEffect._getFeedbackEventId (Runtime class dictionary)
- ApplicationPoint._Comp7ApplicationPointEffect - **DECLARES_METHOD** -> ApplicationPoint._Comp7ApplicationPointEffect._isVisible (Runtime class dictionary)
- ApplicationPoint.AreaShow - **INHERITS** -> __builtin__.object (Runtime class __bases__)
- ApplicationPoint - **IMPORTS** -> Math (Runtime module namespace reference)
- ApplicationPoint - **IMPORTS** -> items.vehicles (Runtime module namespace reference)
- ApplicationPoint - **IMPORTS** -> SoundGroups (Runtime module namespace reference)
- ApplicationPoint - **IMPORTS** -> math_utils (Runtime module namespace reference)
- ApplicationPoint - **IMPORTS** -> CGF (Runtime module namespace reference)
- ApplicationPoint - **IMPORTS** -> weakref (Runtime module namespace reference)
- ApplicationPoint - **IMPORTS** -> helpers.dependency (Runtime module namespace reference)
- ApplicationPoint.ISettingsCore - **INHERITS** -> __builtin__.object (Runtime class __bases__)
- ApplicationPoint.ISettingsCore - **DECLARES_METHOD** -> ApplicationPoint.ISettingsCore.clearStorages (Runtime class dictionary)
- ApplicationPoint.ISettingsCore - **DECLARES_PROPERTY** -> ApplicationPoint.ISettingsCore.isReady (Runtime property descriptor)
- ApplicationPoint.ISettingsCore - **DECLARES_METHOD** -> ApplicationPoint.ISettingsCore.setOverrideSettings (Runtime class dictionary)
- ApplicationPoint.ISettingsCore - **DECLARES_METHOD** -> ApplicationPoint.ISettingsCore.revertSettings (Runtime class dictionary)
- ApplicationPoint.ISettingsCore - **DECLARES_METHOD** -> ApplicationPoint.ISettingsCore.applySetting (Runtime class dictionary)
- ApplicationPoint.ISettingsCore - **DECLARES_METHOD** -> ApplicationPoint.ISettingsCore.fini (Runtime class dictionary)
- ApplicationPoint.ISettingsCore - **DECLARES_METHOD** -> ApplicationPoint.ISettingsCore.applyStorages (Runtime class dictionary)
- ApplicationPoint.ISettingsCore - **DECLARES_PROPERTY** -> ApplicationPoint.ISettingsCore.interfaceScale (Runtime property descriptor)
- ApplicationPoint.ISettingsCore - **DECLARES_METHOD** -> ApplicationPoint.ISettingsCore.packSettings (Runtime class dictionary)
- ApplicationPoint.ISettingsCore - **DECLARES_METHOD** -> ApplicationPoint.ISettingsCore.isSettingChanged (Runtime class dictionary)
- ApplicationPoint.ISettingsCore - **DECLARES_METHOD** -> ApplicationPoint.ISettingsCore.clear (Runtime class dictionary)
- ApplicationPoint.ISettingsCore - **DECLARES_PROPERTY** -> ApplicationPoint.ISettingsCore.serverSettings (Runtime property descriptor)
- ApplicationPoint.ISettingsCore - **DECLARES_METHOD** -> ApplicationPoint.ISettingsCore.init (Runtime class dictionary)
- ApplicationPoint.ISettingsCore - **DECLARES_METHOD** -> ApplicationPoint.ISettingsCore.previewSetting (Runtime class dictionary)
- ApplicationPoint.ISettingsCore - **DECLARES_METHOD** -> ApplicationPoint.ISettingsCore.unsetOverrideSettings (Runtime class dictionary)
- ApplicationPoint.ISettingsCore - **DECLARES_METHOD** -> ApplicationPoint.ISettingsCore.getSetting (Runtime class dictionary)
- ApplicationPoint.ISettingsCore - **DECLARES_METHOD** -> ApplicationPoint.ISettingsCore.getApplyMethod (Runtime class dictionary)
- ApplicationPoint.ISettingsCore - **DECLARES_PROPERTY** -> ApplicationPoint.ISettingsCore.storages (Runtime property descriptor)
- ApplicationPoint.ISettingsCore - **DECLARES_PROPERTY** -> ApplicationPoint.ISettingsCore.options (Runtime property descriptor)
- ApplicationPoint.ISettingsCore - **DECLARES_METHOD** -> ApplicationPoint.ISettingsCore.applySettings (Runtime class dictionary)
- ApplicationPoint.ISettingsCore - **DECLARES_METHOD** -> ApplicationPoint.ISettingsCore.confirmChanges (Runtime class dictionary)
- ApplicationPoint._ApplicationPointEffect - **INHERITS** -> __builtin__.object (Runtime class __bases__)
- ApplicationPoint._ApplicationPointEffect - **DECLARES_METHOD** -> ApplicationPoint._ApplicationPointEffect.onEnterWorld (Runtime class dictionary)
- ApplicationPoint._ApplicationPointEffect - **DECLARES_PROPERTY** -> ApplicationPoint._ApplicationPointEffect.areaColor (Runtime property descriptor)
- ApplicationPoint._ApplicationPointEffect - **DECLARES_PROPERTY** -> ApplicationPoint._ApplicationPointEffect.equipment (Runtime property descriptor)
- ApplicationPoint._ApplicationPointEffect - **DECLARES_METHOD** -> ApplicationPoint._ApplicationPointEffect.onLeaveWorld (Runtime class dictionary)
- ApplicationPoint.IBattleSessionProvider - **INHERITS** -> __builtin__.object (Runtime class __bases__)
- ApplicationPoint.IBattleSessionProvider - **DECLARES_METHOD** -> ApplicationPoint.IBattleSessionProvider.repairPointAction (Runtime class dictionary)
- ApplicationPoint.IBattleSessionProvider - **DECLARES_METHOD** -> ApplicationPoint.IBattleSessionProvider.setPlayerVehicle (Runtime class dictionary)
- ApplicationPoint.IBattleSessionProvider - **DECLARES_METHOD** -> ApplicationPoint.IBattleSessionProvider.addViewComponent (Runtime class dictionary)
- ApplicationPoint.IBattleSessionProvider - **DECLARES_METHOD** -> ApplicationPoint.IBattleSessionProvider.updateAvatarPrivateStats (Runtime class dictionary)
- ApplicationPoint.IBattleSessionProvider - **DECLARES_PROPERTY** -> ApplicationPoint.IBattleSessionProvider.dynamic (Runtime property descriptor)
- ApplicationPoint.IBattleSessionProvider - **DECLARES_METHOD** -> ApplicationPoint.IBattleSessionProvider.removeArenaCtrl (Runtime class dictionary)
- ApplicationPoint.IBattleSessionProvider - **DECLARES_METHOD** -> ApplicationPoint.IBattleSessionProvider.getArenaDP (Runtime class dictionary)
- ApplicationPoint.IBattleSessionProvider - **DECLARES_PROPERTY** -> ApplicationPoint.IBattleSessionProvider.battleCache (Runtime property descriptor)
- ApplicationPoint.IBattleSessionProvider - **DECLARES_METHOD** -> ApplicationPoint.IBattleSessionProvider.movingToRespawnBase (Runtime class dictionary)
- ApplicationPoint.IBattleSessionProvider - **DECLARES_METHOD** -> ApplicationPoint.IBattleSessionProvider.sendRequest (Runtime class dictionary)
- ApplicationPoint.IBattleSessionProvider - **DECLARES_METHOD** -> ApplicationPoint.IBattleSessionProvider.handleContexChatCommand (Runtime class dictionary)
- ApplicationPoint.IBattleSessionProvider - **DECLARES_METHOD** -> ApplicationPoint.IBattleSessionProvider.updateVehicleEffects (Runtime class dictionary)
- ApplicationPoint.IBattleSessionProvider - **DECLARES_METHOD** -> ApplicationPoint.IBattleSessionProvider.updateObservedVehicleData (Runtime class dictionary)
- ApplicationPoint.IBattleSessionProvider - **DECLARES_PROPERTY** -> ApplicationPoint.IBattleSessionProvider.isReplayPlaying (Runtime property descriptor)
- ApplicationPoint.IBattleSessionProvider - **DECLARES_METHOD** -> ApplicationPoint.IBattleSessionProvider.start (Runtime class dictionary)
- ApplicationPoint.IBattleSessionProvider - **DECLARES_METHOD** -> ApplicationPoint.IBattleSessionProvider.exit (Runtime class dictionary)
- ApplicationPoint.IBattleSessionProvider - **DECLARES_METHOD** -> ApplicationPoint.IBattleSessionProvider.registerViewComponents (Runtime class dictionary)
- ApplicationPoint.IBattleSessionProvider - **DECLARES_PROPERTY** -> ApplicationPoint.IBattleSessionProvider.arenaVisitor (Runtime property descriptor)
- ApplicationPoint.IBattleSessionProvider - **DECLARES_METHOD** -> ApplicationPoint.IBattleSessionProvider.invalidateVehicleState (Runtime class dictionary)
- ApplicationPoint.IBattleSessionProvider - **DECLARES_METHOD** -> ApplicationPoint.IBattleSessionProvider.removeViewComponent (Runtime class dictionary)
- ApplicationPoint.IBattleSessionProvider - **DECLARES_METHOD** -> ApplicationPoint.IBattleSessionProvider.switchVehicle (Runtime class dictionary)
- ApplicationPoint.IBattleSessionProvider - **DECLARES_METHOD** -> ApplicationPoint.IBattleSessionProvider.startVehicleVisual (Runtime class dictionary)
- ApplicationPoint.IBattleSessionProvider - **DECLARES_METHOD** -> ApplicationPoint.IBattleSessionProvider.stop (Runtime class dictionary)
- ApplicationPoint.IBattleSessionProvider - **DECLARES_METHOD** -> ApplicationPoint.IBattleSessionProvider.addArenaCtrl (Runtime class dictionary)
- ApplicationPoint.IBattleSessionProvider - **DECLARES_METHOD** -> ApplicationPoint.IBattleSessionProvider.setVehicleHealth (Runtime class dictionary)
- ApplicationPoint.IBattleSessionProvider - **DECLARES_PROPERTY** -> ApplicationPoint.IBattleSessionProvider.shared (Runtime property descriptor)
- ApplicationPoint.IBattleSessionProvider - **DECLARES_METHOD** -> ApplicationPoint.IBattleSessionProvider.registerViewComponentsCtrl (Runtime class dictionary)
- ApplicationPoint.IBattleSessionProvider - **DECLARES_METHOD** -> ApplicationPoint.IBattleSessionProvider.getExitResult (Runtime class dictionary)
- ApplicationPoint.IBattleSessionProvider - **DECLARES_METHOD** -> ApplicationPoint.IBattleSessionProvider.switchToPostmortem (Runtime class dictionary)
- ApplicationPoint.IBattleSessionProvider - **DECLARES_METHOD** -> ApplicationPoint.IBattleSessionProvider.stopVehicleVisual (Runtime class dictionary)
- ApplicationPoint.IBattleSessionProvider - **DECLARES_PROPERTY** -> ApplicationPoint.IBattleSessionProvider.invitations (Runtime property descriptor)
- ApplicationPoint.IBattleSessionProvider - **DECLARES_METHOD** -> ApplicationPoint.IBattleSessionProvider.handleShortcutChatCommand (Runtime class dictionary)
- ApplicationPoint.IBattleSessionProvider - **DECLARES_METHOD** -> ApplicationPoint.IBattleSessionProvider.addHitDirection (Runtime class dictionary)
- ApplicationPoint.IBattleSessionProvider - **DECLARES_METHOD** -> ApplicationPoint.IBattleSessionProvider.getCtx (Runtime class dictionary)
- ApplicationPoint.IBattleSessionProvider - **DECLARES_METHOD** -> ApplicationPoint.IBattleSessionProvider.updateVehicleQuickShellChanger (Runtime class dictionary)
- ApplicationPoint - **IMPORTS** -> BigWorld (Runtime module namespace reference)