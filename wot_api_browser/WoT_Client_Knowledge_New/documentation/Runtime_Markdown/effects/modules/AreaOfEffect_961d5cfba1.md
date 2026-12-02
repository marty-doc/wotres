# AreaOfEffect

- **Source:** REPL
- **Source Status:** CONFIRMED
- **Topic:** Visual Effects
- **Identifier:** REPL://module/AreaOfEffect
- **Objects:** 106
- **Updated:** 2026-12-02 10:56:35

## Objects

### AreaOfEffect

- Type: module
- Evidence Levels: CONFIRMED

**Representation:**

scripts/client/AreaOfEffect.pyc

**Attributes and Metadata (JSON):**

{
  "attribute_count": 37, 
  "attribute_names": [
    "AnimationSequence", 
    "AoeEffects", 
    "AreaOfEffect", 
    "AreaShow", 
    "BigWorld", 
    "CGF", 
    "CombatSelectedArea", 
    "EVENT_BUS_SCOPE", 
    "EffectRunner", 
    "GRAPHICS", 
    "IBattleSessionProvider", 
    "ISettingsCore", 
    "List", 
    "MarkersManagerEvent", 
    "Math", 
    "Optional", 
    "OrderTypes", 
    "SequenceIDGenerator", 
    "absolute_import", 
    "avatar_getter", 
    "collideDynamicAndStatic", 
    "dependency", 
    "g_eventBus", 
    "getValueWithDeviationInPercent", 
    "math", 
    "math_utils", 
    "partial", 
    "random", 
    "vehicles", 
    "viewvalues", 
    "xrange"
  ]
}

**Additional Topics:** Equipment and Consumables

### AreaOfEffect.AoeEffects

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

**Additional Topics:** Equipment and Consumables

### AreaOfEffect.AreaOfEffect

- Type: class
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "attribute_count": 22, 
  "attribute_names": [
    "MAX_LAG", 
    "_AreaOfEffect__destroyAreaGO", 
    "_AreaOfEffect__onAreaGOLoaded", 
    "_AreaOfEffect__onSettingsChanged", 
    "_AreaOfEffect__settingsCore", 
    "_adjustedDelay", 
    "_areaDestroy", 
    "_direction", 
    "_isAreaVisible", 
    "_isAttackerEnemy", 
    "_isMarkersManagerReady", 
    "_onMarkersCreated", 
    "_showArea", 
    "_showMarker", 
    "areaColor", 
    "onEnterWorld", 
    "onLeaveWorld", 
    "sessionProvider"
  ], 
  "bases": [
    "BigWorld.Entity", 
    "AreaOfEffect.EffectRunner"
  ]
}

**Additional Topics:** Equipment and Consumables

### AreaOfEffect.AreaOfEffect._AreaOfEffect__destroyAreaGO

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "AreaOfEffect.AreaOfEffect"
}

**Additional Topics:** Damage and Destruction, Equipment and Consumables

### AreaOfEffect.AreaOfEffect._AreaOfEffect__onAreaGOLoaded

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, objects, queue)

**Attributes and Metadata (JSON):**

{
  "owner_class": "AreaOfEffect.AreaOfEffect"
}

**Additional Topics:** Equipment and Consumables

### AreaOfEffect.AreaOfEffect._AreaOfEffect__onSettingsChanged

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, diff)

**Attributes and Metadata (JSON):**

{
  "owner_class": "AreaOfEffect.AreaOfEffect"
}

**Additional Topics:** Equipment and Consumables, Resources and Configuration, XML and Game Configuration

### AreaOfEffect.AreaOfEffect._adjustedDelay

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "AreaOfEffect.AreaOfEffect"
}

**Additional Topics:** Equipment and Consumables, Timers and Scheduling

### AreaOfEffect.AreaOfEffect._areaDestroy

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, areaID)

**Attributes and Metadata (JSON):**

{
  "owner_class": "AreaOfEffect.AreaOfEffect"
}

**Additional Topics:** Damage and Destruction, Equipment and Consumables

### AreaOfEffect.AreaOfEffect._direction

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "AreaOfEffect.AreaOfEffect"
}

**Additional Topics:** Equipment and Consumables

### AreaOfEffect.AreaOfEffect._isAreaVisible

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "AreaOfEffect.AreaOfEffect"
}

**Additional Topics:** Equipment and Consumables

### AreaOfEffect.AreaOfEffect._isAttackerEnemy

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "AreaOfEffect.AreaOfEffect"
}

**Additional Topics:** Equipment and Consumables

### AreaOfEffect.AreaOfEffect._isMarkersManagerReady

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "AreaOfEffect.AreaOfEffect"
}

**Additional Topics:** Equipment and Consumables, Battle Interface and HUD

### AreaOfEffect.AreaOfEffect._onMarkersCreated

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, event)

**Attributes and Metadata (JSON):**

{
  "owner_class": "AreaOfEffect.AreaOfEffect"
}

**Additional Topics:** Equipment and Consumables, Battle Interface and HUD

### AreaOfEffect.AreaOfEffect._showArea

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "AreaOfEffect.AreaOfEffect"
}

**Additional Topics:** Equipment and Consumables

### AreaOfEffect.AreaOfEffect._showMarker

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "AreaOfEffect.AreaOfEffect"
}

**Additional Topics:** Equipment and Consumables, Battle Interface and HUD

### AreaOfEffect.AreaOfEffect.areaColor

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "AreaOfEffect.AreaOfEffect"
}

**Additional Topics:** Equipment and Consumables

### AreaOfEffect.AreaOfEffect.onEnterWorld

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, prereqs)

**Attributes and Metadata (JSON):**

{
  "owner_class": "AreaOfEffect.AreaOfEffect"
}

**Additional Topics:** Equipment and Consumables

### AreaOfEffect.AreaOfEffect.onLeaveWorld

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "AreaOfEffect.AreaOfEffect"
}

**Additional Topics:** Equipment and Consumables

### AreaOfEffect.AreaShow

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

**Additional Topics:** Equipment and Consumables

### AreaOfEffect.EVENT_BUS_SCOPE

- Type: class
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "attribute_count": 11, 
  "attribute_names": [
    "ALL", 
    "BATTLE", 
    "DEFAULT", 
    "GLOBAL", 
    "LOBBY", 
    "STATS", 
    "STRONGHOLD"
  ], 
  "bases": [
    "__builtin__.object"
  ]
}

**Additional Topics:** Equipment and Consumables, Events and Handlers

### AreaOfEffect.EffectRunner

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

**Additional Topics:** Equipment and Consumables

### AreaOfEffect.EffectRunner._play

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, playID, effect, targetPosition)

**Attributes and Metadata (JSON):**

{
  "owner_class": "AreaOfEffect.EffectRunner"
}

**Additional Topics:** Equipment and Consumables

### AreaOfEffect.EffectRunner.areaColor

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "AreaOfEffect.EffectRunner"
}

**Additional Topics:** Equipment and Consumables

### AreaOfEffect.EffectRunner.playEffect

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, effectType, position, radius)

**Attributes and Metadata (JSON):**

{
  "owner_class": "AreaOfEffect.EffectRunner"
}

**Additional Topics:** Equipment and Consumables

### AreaOfEffect.EffectRunner.prerequisites

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "AreaOfEffect.EffectRunner"
}

**Additional Topics:** Equipment and Consumables

### AreaOfEffect.GRAPHICS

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

**Additional Topics:** Equipment and Consumables, Graphics and Rendering

### AreaOfEffect.GRAPHICS.getColorSettings

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (cls)

**Attributes and Metadata (JSON):**

{
  "owner_class": "AreaOfEffect.GRAPHICS"
}

**Additional Topics:** Equipment and Consumables, Graphics and Rendering, Resources and Configuration, XML and Game Configuration

### AreaOfEffect.GRAPHICS.getCustomColorSettings

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (cls)

**Attributes and Metadata (JSON):**

{
  "owner_class": "AreaOfEffect.GRAPHICS"
}

**Additional Topics:** Equipment and Consumables, Graphics and Rendering, Resources and Configuration, XML and Game Configuration

### AreaOfEffect.GRAPHICS.getScreenConstants

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (cls)

**Attributes and Metadata (JSON):**

{
  "owner_class": "AreaOfEffect.GRAPHICS"
}

**Additional Topics:** Equipment and Consumables, User Interface, Graphics and Rendering

### AreaOfEffect.IBattleSessionProvider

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

**Additional Topics:** Battle Logic, Equipment and Consumables

### AreaOfEffect.IBattleSessionProvider.addArenaCtrl

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, controller)

**Attributes and Metadata (JSON):**

{
  "owner_class": "AreaOfEffect.IBattleSessionProvider"
}

**Additional Topics:** Battle Logic, Equipment and Consumables

### AreaOfEffect.IBattleSessionProvider.addHitDirection

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, hitDirYaw, attackerID, damage, isBlocked, critFlags, isHighExplosive, damagedID, attackReasonID)

**Attributes and Metadata (JSON):**

{
  "owner_class": "AreaOfEffect.IBattleSessionProvider"
}

**Additional Topics:** Battle Logic, Damage and Destruction, Equipment and Consumables

### AreaOfEffect.IBattleSessionProvider.addViewComponent

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, componentID, component, **kwargs)

**Attributes and Metadata (JSON):**

{
  "owner_class": "AreaOfEffect.IBattleSessionProvider"
}

**Additional Topics:** User Interface, Battle Logic, Entities and Components, Equipment and Consumables

### AreaOfEffect.IBattleSessionProvider.arenaVisitor

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "AreaOfEffect.IBattleSessionProvider"
}

**Additional Topics:** Battle Logic, Equipment and Consumables

### AreaOfEffect.IBattleSessionProvider.battleCache

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "AreaOfEffect.IBattleSessionProvider"
}

**Additional Topics:** Battle Logic, Equipment and Consumables

### AreaOfEffect.IBattleSessionProvider.dynamic

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "AreaOfEffect.IBattleSessionProvider"
}

**Additional Topics:** Battle Logic, Equipment and Consumables

### AreaOfEffect.IBattleSessionProvider.exit

- Type: method
- Evidence Levels: CONFIRMED
- Signature: ()

**Attributes and Metadata (JSON):**

{
  "owner_class": "AreaOfEffect.IBattleSessionProvider"
}

**Additional Topics:** Battle Logic, Equipment and Consumables

### AreaOfEffect.IBattleSessionProvider.getArenaDP

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "AreaOfEffect.IBattleSessionProvider"
}

**Additional Topics:** Battle Logic, Equipment and Consumables

### AreaOfEffect.IBattleSessionProvider.getCtx

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "AreaOfEffect.IBattleSessionProvider"
}

**Additional Topics:** Battle Logic, Equipment and Consumables

### AreaOfEffect.IBattleSessionProvider.getExitResult

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "AreaOfEffect.IBattleSessionProvider"
}

**Additional Topics:** Battle Logic, Equipment and Consumables

### AreaOfEffect.IBattleSessionProvider.handleContexChatCommand

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, key)

**Attributes and Metadata (JSON):**

{
  "owner_class": "AreaOfEffect.IBattleSessionProvider"
}

**Additional Topics:** Battle Logic, Equipment and Consumables, Social Features and Communication

### AreaOfEffect.IBattleSessionProvider.handleShortcutChatCommand

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, key)

**Attributes and Metadata (JSON):**

{
  "owner_class": "AreaOfEffect.IBattleSessionProvider"
}

**Additional Topics:** Battle Logic, Equipment and Consumables, Controls and Input, Social Features and Communication

### AreaOfEffect.IBattleSessionProvider.invalidateVehicleState

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "AreaOfEffect.IBattleSessionProvider"
}

**Additional Topics:** Battle Logic, Equipment and Consumables, Security and Validation, Vehicles

### AreaOfEffect.IBattleSessionProvider.invitations

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "AreaOfEffect.IBattleSessionProvider"
}

**Additional Topics:** Battle Logic, Equipment and Consumables

### AreaOfEffect.IBattleSessionProvider.isReplayPlaying

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "AreaOfEffect.IBattleSessionProvider"
}

**Additional Topics:** Battle Logic, Equipment and Consumables, Replays and Battle Recording

### AreaOfEffect.IBattleSessionProvider.movingToRespawnBase

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "AreaOfEffect.IBattleSessionProvider"
}

**Additional Topics:** Battle Logic, Equipment and Consumables

### AreaOfEffect.IBattleSessionProvider.registerViewComponents

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, *data)

**Attributes and Metadata (JSON):**

{
  "owner_class": "AreaOfEffect.IBattleSessionProvider"
}

**Additional Topics:** User Interface, Battle Logic, Entities and Components, Equipment and Consumables

### AreaOfEffect.IBattleSessionProvider.registerViewComponentsCtrl

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, controller)

**Attributes and Metadata (JSON):**

{
  "owner_class": "AreaOfEffect.IBattleSessionProvider"
}

**Additional Topics:** User Interface, Battle Logic, Entities and Components, Equipment and Consumables

### AreaOfEffect.IBattleSessionProvider.removeArenaCtrl

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, controller)

**Attributes and Metadata (JSON):**

{
  "owner_class": "AreaOfEffect.IBattleSessionProvider"
}

**Additional Topics:** Battle Logic, Equipment and Consumables

### AreaOfEffect.IBattleSessionProvider.removeViewComponent

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, componentID)

**Attributes and Metadata (JSON):**

{
  "owner_class": "AreaOfEffect.IBattleSessionProvider"
}

**Additional Topics:** User Interface, Battle Logic, Entities and Components, Equipment and Consumables

### AreaOfEffect.IBattleSessionProvider.repairPointAction

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, repairPointIndex, action, nextActionTime)

**Attributes and Metadata (JSON):**

{
  "owner_class": "AreaOfEffect.IBattleSessionProvider"
}

**Additional Topics:** Battle Logic, Equipment and Consumables

### AreaOfEffect.IBattleSessionProvider.sendRequest

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "AreaOfEffect.IBattleSessionProvider"
}

**Additional Topics:** Battle Logic, Client-Server Communication, Equipment and Consumables, Missions and Objectives

### AreaOfEffect.IBattleSessionProvider.setPlayerVehicle

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, vID, vDesc)

**Attributes and Metadata (JSON):**

{
  "owner_class": "AreaOfEffect.IBattleSessionProvider"
}

**Additional Topics:** Battle Logic, Equipment and Consumables, Vehicles

### AreaOfEffect.IBattleSessionProvider.setVehicleHealth

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, isPlayerVehicle, vehicleID, newHealth, attackerID, attackReasonID)

**Attributes and Metadata (JSON):**

{
  "owner_class": "AreaOfEffect.IBattleSessionProvider"
}

**Additional Topics:** Battle Logic, Damage and Destruction, Equipment and Consumables, Vehicles

### AreaOfEffect.IBattleSessionProvider.shared

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "AreaOfEffect.IBattleSessionProvider"
}

**Additional Topics:** Battle Logic, Equipment and Consumables

### AreaOfEffect.IBattleSessionProvider.start

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, setup)

**Attributes and Metadata (JSON):**

{
  "owner_class": "AreaOfEffect.IBattleSessionProvider"
}

**Additional Topics:** Battle Logic, Equipment and Consumables

### AreaOfEffect.IBattleSessionProvider.startVehicleVisual

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "AreaOfEffect.IBattleSessionProvider"
}

**Additional Topics:** Battle Logic, Equipment and Consumables, Vehicles

### AreaOfEffect.IBattleSessionProvider.stop

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "AreaOfEffect.IBattleSessionProvider"
}

**Additional Topics:** Battle Logic, Equipment and Consumables

### AreaOfEffect.IBattleSessionProvider.stopVehicleVisual

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, vehicleID, isPlayerVehicle)

**Attributes and Metadata (JSON):**

{
  "owner_class": "AreaOfEffect.IBattleSessionProvider"
}

**Additional Topics:** Battle Logic, Equipment and Consumables, Vehicles

### AreaOfEffect.IBattleSessionProvider.switchToPostmortem

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "AreaOfEffect.IBattleSessionProvider"
}

**Additional Topics:** Battle Logic, Equipment and Consumables

### AreaOfEffect.IBattleSessionProvider.switchVehicle

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, vehicleID)

**Attributes and Metadata (JSON):**

{
  "owner_class": "AreaOfEffect.IBattleSessionProvider"
}

**Additional Topics:** Battle Logic, Equipment and Consumables, Vehicles

### AreaOfEffect.IBattleSessionProvider.updateAvatarPrivateStats

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, stats)

**Attributes and Metadata (JSON):**

{
  "owner_class": "AreaOfEffect.IBattleSessionProvider"
}

**Additional Topics:** Battle Logic, Entities and Components, Equipment and Consumables

### AreaOfEffect.IBattleSessionProvider.updateObservedVehicleData

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, vID, extraData)

**Attributes and Metadata (JSON):**

{
  "owner_class": "AreaOfEffect.IBattleSessionProvider"
}

**Additional Topics:** Battle Logic, Equipment and Consumables, Vehicles

### AreaOfEffect.IBattleSessionProvider.updateVehicleEffects

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, vehicle)

**Attributes and Metadata (JSON):**

{
  "owner_class": "AreaOfEffect.IBattleSessionProvider"
}

**Additional Topics:** Battle Logic, Equipment and Consumables, Vehicles

### AreaOfEffect.IBattleSessionProvider.updateVehicleQuickShellChanger

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, isActive)

**Attributes and Metadata (JSON):**

{
  "owner_class": "AreaOfEffect.IBattleSessionProvider"
}

**Additional Topics:** Ballistics and Shells, Battle Logic, Equipment and Consumables, Vehicles

### AreaOfEffect.ISettingsCore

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

**Additional Topics:** Equipment and Consumables, Resources and Configuration, XML and Game Configuration

### AreaOfEffect.ISettingsCore.applySetting

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, key, value)

**Attributes and Metadata (JSON):**

{
  "owner_class": "AreaOfEffect.ISettingsCore"
}

**Additional Topics:** Equipment and Consumables, Resources and Configuration, XML and Game Configuration

### AreaOfEffect.ISettingsCore.applySettings

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, diff)

**Attributes and Metadata (JSON):**

{
  "owner_class": "AreaOfEffect.ISettingsCore"
}

**Additional Topics:** Equipment and Consumables, Resources and Configuration, XML and Game Configuration

### AreaOfEffect.ISettingsCore.applyStorages

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "AreaOfEffect.ISettingsCore"
}

**Additional Topics:** Equipment and Consumables, Resources and Configuration, XML and Game Configuration

### AreaOfEffect.ISettingsCore.clear

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "AreaOfEffect.ISettingsCore"
}

**Additional Topics:** Equipment and Consumables, Resources and Configuration, XML and Game Configuration

### AreaOfEffect.ISettingsCore.clearStorages

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "AreaOfEffect.ISettingsCore"
}

**Additional Topics:** Equipment and Consumables, Resources and Configuration, XML and Game Configuration

### AreaOfEffect.ISettingsCore.confirmChanges

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, confirmators)

**Attributes and Metadata (JSON):**

{
  "owner_class": "AreaOfEffect.ISettingsCore"
}

**Additional Topics:** Equipment and Consumables, Resources and Configuration, XML and Game Configuration

### AreaOfEffect.ISettingsCore.fini

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "AreaOfEffect.ISettingsCore"
}

**Additional Topics:** Equipment and Consumables, Resources and Configuration, XML and Game Configuration

### AreaOfEffect.ISettingsCore.getApplyMethod

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, diff)

**Attributes and Metadata (JSON):**

{
  "owner_class": "AreaOfEffect.ISettingsCore"
}

**Additional Topics:** Equipment and Consumables, Resources and Configuration, XML and Game Configuration

### AreaOfEffect.ISettingsCore.getSetting

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, name)

**Attributes and Metadata (JSON):**

{
  "owner_class": "AreaOfEffect.ISettingsCore"
}

**Additional Topics:** Equipment and Consumables, Resources and Configuration, XML and Game Configuration

### AreaOfEffect.ISettingsCore.init

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "AreaOfEffect.ISettingsCore"
}

**Additional Topics:** Equipment and Consumables, Resources and Configuration, XML and Game Configuration

### AreaOfEffect.ISettingsCore.interfaceScale

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "AreaOfEffect.ISettingsCore"
}

**Additional Topics:** Equipment and Consumables, Resources and Configuration, XML and Game Configuration

### AreaOfEffect.ISettingsCore.isReady

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "AreaOfEffect.ISettingsCore"
}

**Additional Topics:** Equipment and Consumables, Resources and Configuration, XML and Game Configuration

### AreaOfEffect.ISettingsCore.isSettingChanged

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, name, value)

**Attributes and Metadata (JSON):**

{
  "owner_class": "AreaOfEffect.ISettingsCore"
}

**Additional Topics:** Equipment and Consumables, Resources and Configuration, XML and Game Configuration

### AreaOfEffect.ISettingsCore.options

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "AreaOfEffect.ISettingsCore"
}

**Additional Topics:** Equipment and Consumables, Resources and Configuration, XML and Game Configuration

### AreaOfEffect.ISettingsCore.packSettings

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, names)

**Attributes and Metadata (JSON):**

{
  "owner_class": "AreaOfEffect.ISettingsCore"
}

**Additional Topics:** Equipment and Consumables, Resources and Configuration, XML and Game Configuration

### AreaOfEffect.ISettingsCore.previewSetting

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, name, value)

**Attributes and Metadata (JSON):**

{
  "owner_class": "AreaOfEffect.ISettingsCore"
}

**Additional Topics:** Equipment and Consumables, User Interface, Resources and Configuration, XML and Game Configuration

### AreaOfEffect.ISettingsCore.revertSettings

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "AreaOfEffect.ISettingsCore"
}

**Additional Topics:** Equipment and Consumables, Resources and Configuration, XML and Game Configuration

### AreaOfEffect.ISettingsCore.serverSettings

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "AreaOfEffect.ISettingsCore"
}

**Additional Topics:** Client-Server Communication, Equipment and Consumables, Resources and Configuration, XML and Game Configuration

### AreaOfEffect.ISettingsCore.setOverrideSettings

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, overrideDict, disableStorages)

**Attributes and Metadata (JSON):**

{
  "owner_class": "AreaOfEffect.ISettingsCore"
}

**Additional Topics:** Equipment and Consumables, Resources and Configuration, XML and Game Configuration

### AreaOfEffect.ISettingsCore.storages

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "AreaOfEffect.ISettingsCore"
}

**Additional Topics:** Equipment and Consumables, Resources and Configuration, XML and Game Configuration

### AreaOfEffect.ISettingsCore.unsetOverrideSettings

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "AreaOfEffect.ISettingsCore"
}

**Additional Topics:** Equipment and Consumables, Resources and Configuration, XML and Game Configuration

### AreaOfEffect.List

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

**Additional Topics:** Equipment and Consumables

### AreaOfEffect.List._gorg

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "AreaOfEffect.List"
}

**Additional Topics:** Equipment and Consumables

### AreaOfEffect.MarkersManagerEvent

- Type: class
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "attribute_count": 5, 
  "attribute_names": [
    "MARKERS_CREATED", 
    "getMarkersManager"
  ], 
  "bases": [
    "gui.shared.event_bus.SharedEvent"
  ]
}

**Additional Topics:** Equipment and Consumables, Events and Handlers, Battle Interface and HUD

### AreaOfEffect.MarkersManagerEvent.getMarkersManager

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "AreaOfEffect.MarkersManagerEvent"
}

**Additional Topics:** Equipment and Consumables, Events and Handlers, Battle Interface and HUD

### AreaOfEffect.Optional

- Type: function
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "callable": true
}

**Additional Topics:** Equipment and Consumables

### AreaOfEffect.OrderTypes

- Type: class
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "attribute_count": 15, 
  "attribute_names": [
    "RANDOM", 
    "SEQUENTIALLY", 
    "_member_map_", 
    "_member_names_", 
    "_member_type_", 
    "_value2member_map_", 
    "values"
  ], 
  "bases": [
    "__builtin__.str", 
    "enum.Enum"
  ]
}

**Additional Topics:** Equipment and Consumables

### AreaOfEffect.OrderTypes._member_type_

- Type: method
- Evidence Levels: CONFIRMED

**Documentation:**

str(object='') -> string

Return a nice string representation of the object.
If the argument is a string, the return value is the same object.

**Attributes and Metadata (JSON):**

{
  "owner_class": "AreaOfEffect.OrderTypes"
}

**Additional Topics:** Equipment and Consumables

### AreaOfEffect.OrderTypes.values

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (cls)

**Attributes and Metadata (JSON):**

{
  "owner_class": "AreaOfEffect.OrderTypes"
}

**Additional Topics:** Equipment and Consumables

### AreaOfEffect.SequenceIDGenerator

- Type: class
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "attribute_count": 11, 
  "attribute_names": [
    "clear", 
    "currSequenceID", 
    "max", 
    "next", 
    "nextSequenceID"
  ], 
  "bases": [
    "__builtin__.object"
  ]
}

**Additional Topics:** Equipment and Consumables

### AreaOfEffect.SequenceIDGenerator.clear

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "AreaOfEffect.SequenceIDGenerator"
}

**Additional Topics:** Equipment and Consumables

### AreaOfEffect.SequenceIDGenerator.currSequenceID

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "AreaOfEffect.SequenceIDGenerator"
}

**Additional Topics:** Equipment and Consumables

### AreaOfEffect.SequenceIDGenerator.max

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "AreaOfEffect.SequenceIDGenerator"
}

**Additional Topics:** Equipment and Consumables

### AreaOfEffect.SequenceIDGenerator.next

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "AreaOfEffect.SequenceIDGenerator"
}

**Additional Topics:** Equipment and Consumables

### AreaOfEffect.SequenceIDGenerator.nextSequenceID

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "AreaOfEffect.SequenceIDGenerator"
}

**Additional Topics:** Equipment and Consumables

### AreaOfEffect.collideDynamicAndStatic

- Type: function
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "callable": true
}

**Additional Topics:** Equipment and Consumables

### AreaOfEffect.getValueWithDeviationInPercent

- Type: function
- Evidence Levels: CONFIRMED
- Signature: (value, deviation)

**Attributes and Metadata (JSON):**

{
  "callable": true
}

**Additional Topics:** Equipment and Consumables

### AreaOfEffect.partial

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

**Additional Topics:** Equipment and Consumables

### AreaOfEffect.viewvalues

- Type: function
- Evidence Levels: CONFIRMED
- Signature: (obj, **kwargs)

**Attributes and Metadata (JSON):**

{
  "callable": true
}

**Additional Topics:** Equipment and Consumables, User Interface

### AreaOfEffect.xrange

- Type: class
- Evidence Levels: CONFIRMED

**Documentation:**

xrange(stop) -> xrange object
xrange(start, stop[, step]) -> xrange object

Like range(), but instead of returning a list, returns an object that
generates the numbers in the range on demand.  For looping, this is 
slightly faster than range() and more memory efficient.

**Attributes and Metadata (JSON):**

{
  "attribute_count": 9, 
  "attribute_names": [], 
  "bases": [
    "__builtin__.object"
  ]
}

**Additional Topics:** Equipment and Consumables

## Relationships

- AreaOfEffect.OrderTypes - **INHERITS** -> __builtin__.str (Runtime class __bases__)
- AreaOfEffect.OrderTypes - **INHERITS** -> enum.Enum (Runtime class __bases__)
- AreaOfEffect.OrderTypes - **DECLARES_METHOD** -> AreaOfEffect.OrderTypes._member_type_ (Runtime class dictionary)
- AreaOfEffect.OrderTypes - **DECLARES_METHOD** -> AreaOfEffect.OrderTypes.values (Runtime class dictionary)
- AreaOfEffect - **IMPORTS** -> CombatSelectedArea (Runtime module namespace reference)
- AreaOfEffect.AreaOfEffect - **INHERITS** -> BigWorld.Entity (Runtime class __bases__)
- AreaOfEffect.AreaOfEffect - **INHERITS** -> AreaOfEffect.EffectRunner (Runtime class __bases__)
- AreaOfEffect.AreaOfEffect - **DECLARES_METHOD** -> AreaOfEffect.AreaOfEffect._isAreaVisible (Runtime class dictionary)
- AreaOfEffect.AreaOfEffect - **DECLARES_METHOD** -> AreaOfEffect.AreaOfEffect._onMarkersCreated (Runtime class dictionary)
- AreaOfEffect.AreaOfEffect - **DECLARES_PROPERTY** -> AreaOfEffect.AreaOfEffect._adjustedDelay (Runtime property descriptor)
- AreaOfEffect.AreaOfEffect - **DECLARES_METHOD** -> AreaOfEffect.AreaOfEffect._AreaOfEffect__onSettingsChanged (Runtime class dictionary)
- AreaOfEffect.AreaOfEffect - **DECLARES_METHOD** -> AreaOfEffect.AreaOfEffect._areaDestroy (Runtime class dictionary)
- AreaOfEffect.AreaOfEffect - **DECLARES_PROPERTY** -> AreaOfEffect.AreaOfEffect._direction (Runtime property descriptor)
- AreaOfEffect.AreaOfEffect - **DECLARES_METHOD** -> AreaOfEffect.AreaOfEffect._showArea (Runtime class dictionary)
- AreaOfEffect.AreaOfEffect - **DECLARES_METHOD** -> AreaOfEffect.AreaOfEffect.onEnterWorld (Runtime class dictionary)
- AreaOfEffect.AreaOfEffect - **DECLARES_PROPERTY** -> AreaOfEffect.AreaOfEffect.areaColor (Runtime property descriptor)
- AreaOfEffect.AreaOfEffect - **DECLARES_METHOD** -> AreaOfEffect.AreaOfEffect._AreaOfEffect__onAreaGOLoaded (Runtime class dictionary)
- AreaOfEffect.AreaOfEffect - **DECLARES_PROPERTY** -> AreaOfEffect.AreaOfEffect._isMarkersManagerReady (Runtime property descriptor)
- AreaOfEffect.AreaOfEffect - **DECLARES_METHOD** -> AreaOfEffect.AreaOfEffect._showMarker (Runtime class dictionary)
- AreaOfEffect.AreaOfEffect - **DECLARES_METHOD** -> AreaOfEffect.AreaOfEffect.onLeaveWorld (Runtime class dictionary)
- AreaOfEffect.AreaOfEffect - **DECLARES_METHOD** -> AreaOfEffect.AreaOfEffect._isAttackerEnemy (Runtime class dictionary)
- AreaOfEffect.AreaOfEffect - **DECLARES_METHOD** -> AreaOfEffect.AreaOfEffect._AreaOfEffect__destroyAreaGO (Runtime class dictionary)
- AreaOfEffect.partial - **INHERITS** -> __builtin__.object (Runtime class __bases__)
- AreaOfEffect.xrange - **INHERITS** -> __builtin__.object (Runtime class __bases__)
- AreaOfEffect - **IMPORTS** -> random (Runtime module namespace reference)
- AreaOfEffect.List - **INHERITS** -> __builtin__.list (Runtime class __bases__)
- AreaOfEffect.List - **INHERITS** -> typing.MutableSequence (Runtime class __bases__)
- AreaOfEffect.List - **DECLARES_METHOD** -> AreaOfEffect.List._gorg (Runtime class dictionary)
- AreaOfEffect.AoeEffects - **INHERITS** -> __builtin__.object (Runtime class __bases__)
- AreaOfEffect.MarkersManagerEvent - **INHERITS** -> gui.shared.event_bus.SharedEvent (Runtime class __bases__)
- AreaOfEffect.MarkersManagerEvent - **DECLARES_METHOD** -> AreaOfEffect.MarkersManagerEvent.getMarkersManager (Runtime class dictionary)
- AreaOfEffect - **IMPORTS** -> AnimationSequence (Runtime module namespace reference)
- AreaOfEffect.GRAPHICS - **INHERITS** -> shared_utils.CONST_CONTAINER (Runtime class __bases__)
- AreaOfEffect.GRAPHICS - **DECLARES_METHOD** -> AreaOfEffect.GRAPHICS.getColorSettings (Runtime class dictionary)
- AreaOfEffect.GRAPHICS - **DECLARES_METHOD** -> AreaOfEffect.GRAPHICS.getCustomColorSettings (Runtime class dictionary)
- AreaOfEffect.GRAPHICS - **DECLARES_METHOD** -> AreaOfEffect.GRAPHICS.getScreenConstants (Runtime class dictionary)
- AreaOfEffect - **IMPORTS** -> BigWorld (Runtime module namespace reference)
- AreaOfEffect.ISettingsCore - **INHERITS** -> __builtin__.object (Runtime class __bases__)
- AreaOfEffect.ISettingsCore - **DECLARES_METHOD** -> AreaOfEffect.ISettingsCore.clearStorages (Runtime class dictionary)
- AreaOfEffect.ISettingsCore - **DECLARES_PROPERTY** -> AreaOfEffect.ISettingsCore.isReady (Runtime property descriptor)
- AreaOfEffect.ISettingsCore - **DECLARES_METHOD** -> AreaOfEffect.ISettingsCore.setOverrideSettings (Runtime class dictionary)
- AreaOfEffect.ISettingsCore - **DECLARES_METHOD** -> AreaOfEffect.ISettingsCore.revertSettings (Runtime class dictionary)
- AreaOfEffect.ISettingsCore - **DECLARES_METHOD** -> AreaOfEffect.ISettingsCore.applySetting (Runtime class dictionary)
- AreaOfEffect.ISettingsCore - **DECLARES_METHOD** -> AreaOfEffect.ISettingsCore.fini (Runtime class dictionary)
- AreaOfEffect.ISettingsCore - **DECLARES_METHOD** -> AreaOfEffect.ISettingsCore.applyStorages (Runtime class dictionary)
- AreaOfEffect.ISettingsCore - **DECLARES_PROPERTY** -> AreaOfEffect.ISettingsCore.interfaceScale (Runtime property descriptor)
- AreaOfEffect.ISettingsCore - **DECLARES_METHOD** -> AreaOfEffect.ISettingsCore.packSettings (Runtime class dictionary)
- AreaOfEffect.ISettingsCore - **DECLARES_METHOD** -> AreaOfEffect.ISettingsCore.isSettingChanged (Runtime class dictionary)
- AreaOfEffect.ISettingsCore - **DECLARES_METHOD** -> AreaOfEffect.ISettingsCore.clear (Runtime class dictionary)
- AreaOfEffect.ISettingsCore - **DECLARES_PROPERTY** -> AreaOfEffect.ISettingsCore.serverSettings (Runtime property descriptor)
- AreaOfEffect.ISettingsCore - **DECLARES_METHOD** -> AreaOfEffect.ISettingsCore.init (Runtime class dictionary)
- AreaOfEffect.ISettingsCore - **DECLARES_METHOD** -> AreaOfEffect.ISettingsCore.previewSetting (Runtime class dictionary)
- AreaOfEffect.ISettingsCore - **DECLARES_METHOD** -> AreaOfEffect.ISettingsCore.unsetOverrideSettings (Runtime class dictionary)
- AreaOfEffect.ISettingsCore - **DECLARES_METHOD** -> AreaOfEffect.ISettingsCore.getSetting (Runtime class dictionary)
- AreaOfEffect.ISettingsCore - **DECLARES_METHOD** -> AreaOfEffect.ISettingsCore.getApplyMethod (Runtime class dictionary)
- AreaOfEffect.ISettingsCore - **DECLARES_PROPERTY** -> AreaOfEffect.ISettingsCore.storages (Runtime property descriptor)
- AreaOfEffect.ISettingsCore - **DECLARES_PROPERTY** -> AreaOfEffect.ISettingsCore.options (Runtime property descriptor)
- AreaOfEffect.ISettingsCore - **DECLARES_METHOD** -> AreaOfEffect.ISettingsCore.applySettings (Runtime class dictionary)
- AreaOfEffect.ISettingsCore - **DECLARES_METHOD** -> AreaOfEffect.ISettingsCore.confirmChanges (Runtime class dictionary)
- AreaOfEffect - **IMPORTS** -> gui.battle_control.avatar_getter (Runtime module namespace reference)
- AreaOfEffect - **IMPORTS** -> math (Runtime module namespace reference)
- AreaOfEffect.EffectRunner - **INHERITS** -> __builtin__.object (Runtime class __bases__)
- AreaOfEffect.EffectRunner - **DECLARES_METHOD** -> AreaOfEffect.EffectRunner.prerequisites (Runtime class dictionary)
- AreaOfEffect.EffectRunner - **DECLARES_METHOD** -> AreaOfEffect.EffectRunner.playEffect (Runtime class dictionary)
- AreaOfEffect.EffectRunner - **DECLARES_METHOD** -> AreaOfEffect.EffectRunner._play (Runtime class dictionary)
- AreaOfEffect.EffectRunner - **DECLARES_PROPERTY** -> AreaOfEffect.EffectRunner.areaColor (Runtime property descriptor)
- AreaOfEffect.AreaShow - **INHERITS** -> __builtin__.object (Runtime class __bases__)
- AreaOfEffect - **IMPORTS** -> items.vehicles (Runtime module namespace reference)
- AreaOfEffect - **IMPORTS** -> math_utils (Runtime module namespace reference)
- AreaOfEffect - **IMPORTS** -> helpers.dependency (Runtime module namespace reference)
- AreaOfEffect - **IMPORTS** -> CGF (Runtime module namespace reference)
- AreaOfEffect - **IMPORTS** -> Math (Runtime module namespace reference)
- AreaOfEffect.IBattleSessionProvider - **INHERITS** -> __builtin__.object (Runtime class __bases__)
- AreaOfEffect.IBattleSessionProvider - **DECLARES_METHOD** -> AreaOfEffect.IBattleSessionProvider.repairPointAction (Runtime class dictionary)
- AreaOfEffect.IBattleSessionProvider - **DECLARES_METHOD** -> AreaOfEffect.IBattleSessionProvider.setPlayerVehicle (Runtime class dictionary)
- AreaOfEffect.IBattleSessionProvider - **DECLARES_METHOD** -> AreaOfEffect.IBattleSessionProvider.addViewComponent (Runtime class dictionary)
- AreaOfEffect.IBattleSessionProvider - **DECLARES_METHOD** -> AreaOfEffect.IBattleSessionProvider.updateAvatarPrivateStats (Runtime class dictionary)
- AreaOfEffect.IBattleSessionProvider - **DECLARES_PROPERTY** -> AreaOfEffect.IBattleSessionProvider.dynamic (Runtime property descriptor)
- AreaOfEffect.IBattleSessionProvider - **DECLARES_METHOD** -> AreaOfEffect.IBattleSessionProvider.removeArenaCtrl (Runtime class dictionary)
- AreaOfEffect.IBattleSessionProvider - **DECLARES_METHOD** -> AreaOfEffect.IBattleSessionProvider.getArenaDP (Runtime class dictionary)
- AreaOfEffect.IBattleSessionProvider - **DECLARES_PROPERTY** -> AreaOfEffect.IBattleSessionProvider.battleCache (Runtime property descriptor)
- AreaOfEffect.IBattleSessionProvider - **DECLARES_METHOD** -> AreaOfEffect.IBattleSessionProvider.movingToRespawnBase (Runtime class dictionary)
- AreaOfEffect.IBattleSessionProvider - **DECLARES_METHOD** -> AreaOfEffect.IBattleSessionProvider.sendRequest (Runtime class dictionary)
- AreaOfEffect.IBattleSessionProvider - **DECLARES_METHOD** -> AreaOfEffect.IBattleSessionProvider.handleContexChatCommand (Runtime class dictionary)
- AreaOfEffect.IBattleSessionProvider - **DECLARES_METHOD** -> AreaOfEffect.IBattleSessionProvider.updateVehicleEffects (Runtime class dictionary)
- AreaOfEffect.IBattleSessionProvider - **DECLARES_METHOD** -> AreaOfEffect.IBattleSessionProvider.updateObservedVehicleData (Runtime class dictionary)
- AreaOfEffect.IBattleSessionProvider - **DECLARES_PROPERTY** -> AreaOfEffect.IBattleSessionProvider.isReplayPlaying (Runtime property descriptor)
- AreaOfEffect.IBattleSessionProvider - **DECLARES_METHOD** -> AreaOfEffect.IBattleSessionProvider.start (Runtime class dictionary)
- AreaOfEffect.IBattleSessionProvider - **DECLARES_METHOD** -> AreaOfEffect.IBattleSessionProvider.exit (Runtime class dictionary)
- AreaOfEffect.IBattleSessionProvider - **DECLARES_METHOD** -> AreaOfEffect.IBattleSessionProvider.registerViewComponents (Runtime class dictionary)
- AreaOfEffect.IBattleSessionProvider - **DECLARES_PROPERTY** -> AreaOfEffect.IBattleSessionProvider.arenaVisitor (Runtime property descriptor)
- AreaOfEffect.IBattleSessionProvider - **DECLARES_METHOD** -> AreaOfEffect.IBattleSessionProvider.invalidateVehicleState (Runtime class dictionary)
- AreaOfEffect.IBattleSessionProvider - **DECLARES_METHOD** -> AreaOfEffect.IBattleSessionProvider.removeViewComponent (Runtime class dictionary)
- AreaOfEffect.IBattleSessionProvider - **DECLARES_METHOD** -> AreaOfEffect.IBattleSessionProvider.switchVehicle (Runtime class dictionary)
- AreaOfEffect.IBattleSessionProvider - **DECLARES_METHOD** -> AreaOfEffect.IBattleSessionProvider.startVehicleVisual (Runtime class dictionary)
- AreaOfEffect.IBattleSessionProvider - **DECLARES_METHOD** -> AreaOfEffect.IBattleSessionProvider.stop (Runtime class dictionary)
- AreaOfEffect.IBattleSessionProvider - **DECLARES_METHOD** -> AreaOfEffect.IBattleSessionProvider.addArenaCtrl (Runtime class dictionary)
- AreaOfEffect.IBattleSessionProvider - **DECLARES_METHOD** -> AreaOfEffect.IBattleSessionProvider.setVehicleHealth (Runtime class dictionary)
- AreaOfEffect.IBattleSessionProvider - **DECLARES_PROPERTY** -> AreaOfEffect.IBattleSessionProvider.shared (Runtime property descriptor)
- AreaOfEffect.IBattleSessionProvider - **DECLARES_METHOD** -> AreaOfEffect.IBattleSessionProvider.registerViewComponentsCtrl (Runtime class dictionary)
- AreaOfEffect.IBattleSessionProvider - **DECLARES_METHOD** -> AreaOfEffect.IBattleSessionProvider.getExitResult (Runtime class dictionary)
- AreaOfEffect.IBattleSessionProvider - **DECLARES_METHOD** -> AreaOfEffect.IBattleSessionProvider.switchToPostmortem (Runtime class dictionary)
- AreaOfEffect.IBattleSessionProvider - **DECLARES_METHOD** -> AreaOfEffect.IBattleSessionProvider.stopVehicleVisual (Runtime class dictionary)
- AreaOfEffect.IBattleSessionProvider - **DECLARES_PROPERTY** -> AreaOfEffect.IBattleSessionProvider.invitations (Runtime property descriptor)
- AreaOfEffect.IBattleSessionProvider - **DECLARES_METHOD** -> AreaOfEffect.IBattleSessionProvider.handleShortcutChatCommand (Runtime class dictionary)
- AreaOfEffect.IBattleSessionProvider - **DECLARES_METHOD** -> AreaOfEffect.IBattleSessionProvider.addHitDirection (Runtime class dictionary)
- AreaOfEffect.IBattleSessionProvider - **DECLARES_METHOD** -> AreaOfEffect.IBattleSessionProvider.getCtx (Runtime class dictionary)
- AreaOfEffect.IBattleSessionProvider - **DECLARES_METHOD** -> AreaOfEffect.IBattleSessionProvider.updateVehicleQuickShellChanger (Runtime class dictionary)
- AreaOfEffect.SequenceIDGenerator - **INHERITS** -> __builtin__.object (Runtime class __bases__)
- AreaOfEffect.SequenceIDGenerator - **DECLARES_PROPERTY** -> AreaOfEffect.SequenceIDGenerator.currSequenceID (Runtime property descriptor)
- AreaOfEffect.SequenceIDGenerator - **DECLARES_METHOD** -> AreaOfEffect.SequenceIDGenerator.max (Runtime class dictionary)
- AreaOfEffect.SequenceIDGenerator - **DECLARES_METHOD** -> AreaOfEffect.SequenceIDGenerator.clear (Runtime class dictionary)
- AreaOfEffect.SequenceIDGenerator - **DECLARES_METHOD** -> AreaOfEffect.SequenceIDGenerator.next (Runtime class dictionary)
- AreaOfEffect.SequenceIDGenerator - **DECLARES_PROPERTY** -> AreaOfEffect.SequenceIDGenerator.nextSequenceID (Runtime property descriptor)
- AreaOfEffect.EVENT_BUS_SCOPE - **INHERITS** -> __builtin__.object (Runtime class __bases__)